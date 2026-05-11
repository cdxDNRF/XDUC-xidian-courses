"""
步骤（2）：Intercellular Edge 构建

依据1942个配体-受体相互作用，连接癌细胞类型的无向完全图与T细胞类型的无向完全图。
用来连接这两个无向完全图的边称为 Intercellular Edge。

对于每个配体-受体相互作用，可能存在2条Intercellular Edge：
  - "配体基因名/CancerCell — 受体基因名/TCell"
  - "配体基因名/TCell — 受体基因名/CancerCell"

输入（加载步骤一输出）：
  - LigandReceptor_Human.txt
  - output/cache/{cancer}_{cell_type}_基因集合.csv

输出（步骤二）：
  - output/cache/{cancer}_细胞间边_原始列表.csv
  - output/cache/{cancer}_细胞间边_统计.csv
"""

import os
import sys
import pandas as pd
from tqdm import tqdm

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from config import CANCER_TYPES, CACHE_DIR
from utils import load_ligand_receptor_pairs, make_node_id, ensure_dir


def step2_build_intercellular_edges_for_cancer(cancer_type, lr_df):
    """对一种癌症构建Intercellular Edge列表

    参数:
        cancer_type: 癌症类型名称
        lr_df:       配体-受体DataFrame (ligand, receptor)

    返回:
        边列表DataFrame
    """
    print(f"\n{'='*60}")
    print(f"步骤（2）：处理 {cancer_type}")
    print(f"{'='*60}")

    # --- 加载步骤（1）输出的基因集合 ---
    cancer_genes = set(pd.read_csv(
        os.path.join(CACHE_DIR, f"{cancer_type}_CancerCell_基因集合.csv")
    )["gene"].tolist())
    tcell_genes = set(pd.read_csv(
        os.path.join(CACHE_DIR, f"{cancer_type}_TCell_基因集合.csv")
    )["gene"].tolist())
    print(f"  CancerCell top1000 基因数: {len(cancer_genes)}")
    print(f"  TCell top1000 基因数:      {len(tcell_genes)}")

    # --- 获取所有唯一配体和受体基因 ---
    all_ligands = set(lr_df["ligand"].unique())
    all_receptors = set(lr_df["receptor"].unique())
    print(f"  LR文件中唯一配体基因数:   {len(all_ligands)}")
    print(f"  LR文件中唯一受体基因数:   {len(all_receptors)}")

    # --- 计算交集：哪些LR基因在top1000中 ---
    cancer_ligands = cancer_genes & all_ligands
    cancer_receptors = cancer_genes & all_receptors
    tcell_ligands = tcell_genes & all_ligands
    tcell_receptors = tcell_genes & all_receptors
    print(f"  CancerCell中配体基因数: {len(cancer_ligands)}")
    print(f"  CancerCell中受体基因数: {len(cancer_receptors)}")
    print(f"  TCell中配体基因数:      {len(tcell_ligands)}")
    print(f"  TCell中受体基因数:      {len(tcell_receptors)}")

    # --- 遍历LR对，生成Intercellular Edge ---
    edges = []
    skipped = 0
    for _, row in tqdm(lr_df.iterrows(), total=len(lr_df), desc="  匹配LR对"):
        ligand = row["ligand"]
        receptor = row["receptor"]

        # 方向1: 配体在CancerCell表达，受体在TCell表达
        # → "配体/CancerCell -- 受体/TCell"
        dir1_added = False
        if ligand in cancer_ligands and receptor in tcell_receptors:
            node1 = make_node_id(ligand, "CancerCell")
            node2 = make_node_id(receptor, "TCell")
            edges.append({
                "node1": node1, "node2": node2,
                "ligand_gene": ligand, "receptor_gene": receptor,
                "direction": "Ligand:CancerCell -> Receptor:TCell"
            })
            dir1_added = True

        # 方向2: 配体在TCell表达，受体在CancerCell表达
        # → "配体/TCell -- 受体/CancerCell"
        if ligand in tcell_ligands and receptor in cancer_receptors:
            node1 = make_node_id(ligand, "TCell")
            node2 = make_node_id(receptor, "CancerCell")
            edges.append({
                "node1": node1, "node2": node2,
                "ligand_gene": ligand, "receptor_gene": receptor,
                "direction": "Ligand:TCell -> Receptor:CancerCell"
            })

        if not dir1_added and ligand not in tcell_ligands:
            skipped += 0
        elif not dir1_added and receptor not in cancer_receptors:
            skipped += 0

    # --- 构建DataFrame并去重 ---
    edge_df = pd.DataFrame(edges)
    if len(edge_df) > 0:
        # 去重（同一个node1-node2对可能由不同LR对生成，但只需保留一次）
        # 注意：我们保留所有LR对信息，但去重是去(node1, node2)重复
        edge_df_unique = edge_df.drop_duplicates(subset=["node1", "node2"]).reset_index(drop=True)
        print(f"  LR匹配产生的边总数: {len(edge_df)}")
        print(f"  去重后Intercellular边数: {len(edge_df_unique)}")
    else:
        edge_df_unique = edge_df
        print(f"  Intercellular边数: 0（警告：无匹配的LR对！）")

    # --- 保存边列表 ---
    edge_path = os.path.join(CACHE_DIR, f"{cancer_type}_细胞间边_原始列表.csv")
    edge_df_unique.to_csv(edge_path, index=False)
    print(f"  Intercellular边列表已保存: {edge_path}")

    # --- 统计信息 ---
    n_dir1 = len(edge_df_unique[edge_df_unique["direction"].str.contains("Ligand:CancerCell")]) if len(edge_df_unique) > 0 else 0
    n_dir2 = len(edge_df_unique[edge_df_unique["direction"].str.contains("Ligand:TCell")]) if len(edge_df_unique) > 0 else 0
    stats = {
        "cancer_type": cancer_type,
        "n_cancer_ligands": len(cancer_ligands),
        "n_cancer_receptors": len(cancer_receptors),
        "n_tcell_ligands": len(tcell_ligands),
        "n_tcell_receptors": len(tcell_receptors),
        "n_intercellular_edges_total": len(edge_df),
        "n_intercellular_edges_unique": len(edge_df_unique),
        "n_dir1_ligand_cancer_receptor_tcell": n_dir1,
        "n_dir2_ligand_tcell_receptor_cancer": n_dir2,
    }
    stats_df = pd.DataFrame([stats])
    stats_path = os.path.join(CACHE_DIR, f"{cancer_type}_细胞间边_统计.csv")
    stats_df.to_csv(stats_path, index=False)
    print(f"  统计信息已保存: {stats_path}")

    return edge_df_unique


def main():
    """主函数：对所有癌症执行步骤（2）"""
    ensure_dir(CACHE_DIR)
    print("=" * 60)
    print("步骤（2）：Intercellular Edge 构建")
    print("=" * 60)

    # 加载LR文件（所有癌症共用）
    print("\n加载配体-受体相互作用文件...")
    lr_df = load_ligand_receptor_pairs()
    print(f"共加载 {len(lr_df)} 对配体-受体关系")

    all_edges = {}
    for cancer_type in tqdm(CANCER_TYPES, desc="处理癌症类型"):
        all_edges[cancer_type] = step2_build_intercellular_edges_for_cancer(cancer_type, lr_df)

    # --- 汇总输出 ---
    print(f"\n{'='*60}")
    print("步骤（2）完成汇总:")
    print(f"{'='*60}")
    for cancer in CANCER_TYPES:
        n_edges = len(all_edges[cancer])
        print(f"  [{cancer}] Intercellular边数: {n_edges}")


if __name__ == "__main__":
    main()
