"""
步骤（4）：Intercellular Edge 权重计算

Intercellular Edge 的权重（边代价）定义为：
  1 - MinMax( 配体基因和受体基因分别在两种细胞类型所有细胞中表达的均值的乘积 )

该定义使得 Intercellular Edge 所连接的配体基因和受体基因的表达水平越高，边权越小。

输入（加载步骤一、二输出）：
  - output/cache/{cancer}_{cell_type}_前1000高变基因表达矩阵.parquet (计算均值)
  - output/cache/{cancer}_细胞间边_原始列表.csv (步骤二输出)

输出（步骤四）：
  - output/cache/{cancer}_细胞间边_带权.parquet
"""

import os
import sys
import numpy as np
import pandas as pd
from tqdm import tqdm

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from config import CANCER_TYPES, CELL_TYPES, CACHE_DIR
from utils import minmax_normalize, parse_node_id, ensure_dir


def step4_compute_intercellular_weights_for_cancer(cancer_type):
    """对一种癌症计算所有Intercellular Edge权重

    返回:
        DataFrame: 带权Intercellular边列表
    """
    print(f"\n{'='*60}")
    print(f"步骤（4）：处理 {cancer_type}")
    print(f"{'='*60}")

    # --- 加载表达矩阵并计算每个基因的均值 ---
    gene_means = {}  # key: 基因名, value: 均值
    for cell_type in CELL_TYPES:
        expr_path = os.path.join(CACHE_DIR, f"{cancer_type}_{cell_type}_前1000高变基因表达矩阵.parquet")
        print(f"  加载表达矩阵: {expr_path}")
        df_expr = pd.read_parquet(expr_path)
        # 每个基因在对应细胞类型所有细胞中表达的均值
        means = df_expr.mean(axis=1)
        for gene, mean_val in means.items():
            gene_means[gene] = mean_val
        print(f"  {cell_type}: {len(means)} 个基因的均值已计算")
        print(f"  均值范围: [{means.min():.4f}, {means.max():.4f}]")

    # --- 加载步骤（2）的Intercellular边列表 ---
    edges_path = os.path.join(CACHE_DIR, f"{cancer_type}_细胞间边_原始列表.csv")
    print(f"\n  加载Intercellular边列表: {edges_path}")
    edge_df = pd.read_csv(edges_path)
    print(f"  共 {len(edge_df)} 条Intercellular边")

    if len(edge_df) == 0:
        print("  警告：无Intercellular边，跳过权重计算")
        empty_df = pd.DataFrame(columns=["node1", "node2", "weight", "ligand_mean", "receptor_mean", "product"])
        empty_path = os.path.join(CACHE_DIR, f"{cancer_type}_细胞间边_带权.parquet")
        empty_df.to_parquet(empty_path, index=False)
        return empty_df

    # --- 计算每条边的 product = mean(配体基因) × mean(受体基因) ---
    products = []
    for _, row in tqdm(edge_df.iterrows(), total=len(edge_df), desc="  计算边权"):
        # 解析基因名
        gene1, ct1 = parse_node_id(row["node1"])
        gene2, ct2 = parse_node_id(row["node2"])

        # 获取均值
        mean1 = gene_means.get(gene1, 0.0)
        mean2 = gene_means.get(gene2, 0.0)

        product = mean1 * mean2
        products.append({
            "node1": row["node1"],
            "node2": row["node2"],
            "ligand_gene": row.get("ligand_gene", gene1),
            "receptor_gene": row.get("receptor_gene", gene2),
            "direction": row.get("direction", ""),
            "mean1": mean1,
            "mean2": mean2,
            "product": product,
        })

    prod_df = pd.DataFrame(products)
    product_values = prod_df["product"].values

    print(f"  表达均值乘积范围: [{product_values.min():.4f}, {product_values.max():.4f}]")

    # --- Min-Max 标准化 ---
    normalized = minmax_normalize(product_values)

    # --- 边权 = 1 - 归一化后值 ---
    weights = 1.0 - normalized

    print(f"  边权范围: [{weights.min():.4f}, {weights.max():.4f}]")

    # --- 构建输出 ---
    result_df = prod_df[["node1", "node2", "ligand_gene", "receptor_gene", "direction"]].copy()
    result_df["mean_ligand"] = prod_df["mean1"]
    result_df["mean_receptor"] = prod_df["mean2"]
    result_df["product"] = prod_df["product"]
    result_df["weight"] = weights

    # 保存
    output_path = os.path.join(CACHE_DIR, f"{cancer_type}_细胞间边_带权.parquet")
    result_df.to_parquet(output_path, index=False)
    print(f"  Intercellular 带权边已保存 ({len(result_df)} 条): {output_path}")

    return result_df


def main():
    """主函数：对所有癌症执行步骤（4）"""
    ensure_dir(CACHE_DIR)
    print("=" * 60)
    print("步骤（4）：Intercellular Edge 权重计算")
    print("权重公式: 1 - MinMax( mean(配体基因) × mean(受体基因) )")
    print("=" * 60)

    all_results = {}
    for cancer_type in tqdm(CANCER_TYPES, desc="处理癌症类型"):
        all_results[cancer_type] = step4_compute_intercellular_weights_for_cancer(cancer_type)

    # --- 汇总输出 ---
    print(f"\n{'='*60}")
    print("步骤（4）完成汇总:")
    print(f"{'='*60}")
    for cancer in CANCER_TYPES:
        n_edges = len(all_results[cancer])
        print(f"  [{cancer}] Intercellular带权边数: {n_edges}")


if __name__ == "__main__":
    main()
