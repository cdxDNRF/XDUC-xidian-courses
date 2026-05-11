"""
步骤（8）：关键基因分析 — 介数中心性（Betweenness Centrality）

比较三种癌症之间最小生成树中节点"介数中心性"前50名的异同，以韦恩图展示。

介数中心性：衡量节点作为MST中其他节点对之间最短路径"桥梁"的程度。
在MST中，高介数中心性节点是连接不同区域的关键枢纽（bottleneck）。

介数中心性公式（归一化）：
  C_B(v) = 2 / ((n-1)(n-2)) * sum_{s≠v≠t} (σ_st(v) / σ_st)

其中 σ_st 是节点s到t的最短路径数（MST中恒为1），
σ_st(v) 是通过v的最短路径数。

输入（加载步骤五输出）：
  - output/cache/{cancer}_最小生成树.graphml

输出（步骤八）：
  - output/figures/介数中心性_韦恩图.png
  - output/results/{cancer}_介数中心性_前{TOP_K_CENTRALITY}名.csv
  - output/results/介数中心性_全部结果.csv
"""

import os
import sys
import numpy as np
import pandas as pd
import networkx as nx
import matplotlib.pyplot as plt
from matplotlib_venn import venn3
from tqdm import tqdm

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from config import CANCER_TYPES, TOP_K_CENTRALITY, CACHE_DIR, FIGURES_DIR, RESULTS_DIR
from utils import parse_node_id, ensure_dir


def compute_betweenness_top_genes(G_mst, cancer_type, top_k=TOP_K_CENTRALITY):
    """计算MST中介数中心性前K名的基因

    参数:
        G_mst:       MST图
        cancer_type: 癌症类型名称
        top_k:       取前K名

    返回:
        DataFrame: 含 node_id, gene, cell_type, betweenness 列
    """
    print(f"    计算介数中心性 ({G_mst.number_of_nodes()} 节点)...")
    # 对于树结构，介数中心性计算更加高效
    betweenness = nx.betweenness_centrality(G_mst, normalized=True)

    records = []
    for node, bc in betweenness.items():
        gene, ct = parse_node_id(node)
        records.append({
            "node_id": node,
            "gene": gene,
            "cell_type": ct,
            "betweenness": bc,
            "cancer_type": cancer_type,
        })

    df = pd.DataFrame(records)
    df = df.sort_values("betweenness", ascending=False).reset_index(drop=True)
    return df


def step8_analyze_betweenness_centrality(all_msts):
    """分析三种癌症的介数中心性并绘制韦恩图"""
    print("=" * 60)
    print("步骤（8）：介数中心性韦恩图分析")
    print("=" * 60)

    top_gene_sets = {}
    all_bc_dfs = []

    for cancer_type in CANCER_TYPES:
        print(f"\n  分析 {cancer_type}...")
        G_mst = all_msts[cancer_type]
        bc_df = compute_betweenness_top_genes(G_mst, cancer_type)
        all_bc_dfs.append(bc_df)

        # 取前K名
        top_k_df = bc_df.head(TOP_K_CENTRALITY)
        top_genes = set(top_k_df["gene"].tolist())
        top_gene_sets[cancer_type] = top_genes

        print(f"    最高介数中心性: {bc_df.iloc[0]['betweenness']:.6f}")
        print(f"    前{TOP_K_CENTRALITY}名范围: "
              f"[{top_k_df.iloc[-1]['betweenness']:.6f}, "
              f"{top_k_df.iloc[0]['betweenness']:.6f}]")
        print(f"    CancerCell节点在前{TOP_K_CENTRALITY}中: "
              f"{(top_k_df['cell_type'] == 'CancerCell').sum()}")
        print(f"    TCell节点在前{TOP_K_CENTRALITY}中: "
              f"{(top_k_df['cell_type'] == 'TCell').sum()}")

        # 保存各癌症前K名
        topk_path = os.path.join(RESULTS_DIR, f"{cancer_type}_介数中心性_前{TOP_K_CENTRALITY}名.csv")
        top_k_df.to_csv(topk_path, index=False)
        print(f"    前{TOP_K_CENTRALITY}名已保存: {topk_path}")

    # --- 保存全部节点的介数中心性 ---
    full_df = pd.concat(all_bc_dfs, ignore_index=True)
    full_path = os.path.join(RESULTS_DIR, "介数中心性_全部结果.csv")
    full_df.to_csv(full_path, index=False)
    print(f"\n  全部介数中心性数据已保存: {full_path}")

    # --- 绘制韦恩图 ---
    print("\n  绘制介数中心性韦恩图...")
    draw_betweenness_venn(top_gene_sets, all_bc_dfs)

    # --- 打印集合间关系 ---
    print_venn_details(top_gene_sets)


def draw_betweenness_venn(top_gene_sets, all_bc_dfs):
    """绘制三集合韦恩图"""
    fig, ax = plt.subplots(1, 1, figsize=(10, 8), dpi=150)

    set_labels = [c.replace("Tumor", "\nTumor") for c in CANCER_TYPES]
    cancer_short = {c: c.replace("Tumor", " Tumor") for c in CANCER_TYPES}

    venn = venn3(subsets=[top_gene_sets[c] for c in CANCER_TYPES],
                 set_labels=set_labels,
                 ax=ax)

    # 设置颜色
    colors = ["#E74C3C", "#3498DB", "#2ECC71"]
    if venn.get_patch_by_id("100"):
        venn.get_patch_by_id("100").set_color(colors[0])
        venn.get_patch_by_id("100").set_alpha(0.5)
    if venn.get_patch_by_id("010"):
        venn.get_patch_by_id("010").set_color(colors[1])
        venn.get_patch_by_id("010").set_alpha(0.5)
    if venn.get_patch_by_id("001"):
        venn.get_patch_by_id("001").set_color(colors[2])
        venn.get_patch_by_id("001").set_alpha(0.5)

    ax.set_title(f"Betweenness Centrality Top {TOP_K_CENTRALITY} Genes\n"
                 f"Across Three Cancer Types (MST)",
                 fontsize=14, fontweight="bold")

    # --- 添加文字说明 ---
    text_info = ""
    for i, cancer in enumerate(CANCER_TYPES):
        top_genes = top_gene_sets[cancer]
        others = set()
        for j, c2 in enumerate(CANCER_TYPES):
            if j != i:
                others |= top_gene_sets[c2]
        unique = top_genes - others
        text_info += f"{cancer_short[cancer]}: {len(top_genes)} genes"
        if len(unique) > 0:
            text_info += f" ({len(unique)} unique)"
        text_info += "\n"

    common_all = top_gene_sets[CANCER_TYPES[0]]
    for c in CANCER_TYPES[1:]:
        common_all &= top_gene_sets[c]
    text_info += f"\nCommon to all 3: {len(common_all)} genes"

    ax.text(0.02, -0.15, text_info.strip(), transform=ax.transAxes,
            fontsize=9, verticalalignment='top',
            bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.5))

    plt.tight_layout()
    output_path = os.path.join(FIGURES_DIR, "介数中心性_韦恩图.png")
    fig.savefig(output_path, dpi=300, bbox_inches="tight", facecolor="white")
    plt.close(fig)
    print(f"  韦恩图已保存: {output_path}")


def print_venn_details(top_gene_sets):
    """打印韦恩图各区域的详细统计"""
    sets = [top_gene_sets[c] for c in CANCER_TYPES]

    only_0 = sets[0] - sets[1] - sets[2]
    only_1 = sets[1] - sets[0] - sets[2]
    only_2 = sets[2] - sets[0] - sets[1]
    common_01 = (sets[0] & sets[1]) - sets[2]
    common_02 = (sets[0] & sets[2]) - sets[1]
    common_12 = (sets[1] & sets[2]) - sets[0]
    common_all = sets[0] & sets[1] & sets[2]

    print(f"\n  韦恩图各区域统计:")
    print(f"    {CANCER_TYPES[0]}独有:              {len(only_0)}")
    print(f"    {CANCER_TYPES[1]}独有:              {len(only_1)}")
    print(f"    {CANCER_TYPES[2]}独有:              {len(only_2)}")
    print(f"    {CANCER_TYPES[0]}+{CANCER_TYPES[1]}共有:   {len(common_01)}")
    print(f"    {CANCER_TYPES[0]}+{CANCER_TYPES[2]}共有:   {len(common_02)}")
    print(f"    {CANCER_TYPES[1]}+{CANCER_TYPES[2]}共有:   {len(common_12)}")
    print(f"    三种癌症共有:         {len(common_all)}")


def main():
    """主函数：对所有癌症执行步骤（8）"""
    ensure_dir(FIGURES_DIR)
    ensure_dir(RESULTS_DIR)

    # 加载三种癌症的MST图
    all_msts = {}
    for cancer_type in CANCER_TYPES:
        graphml_path = os.path.join(CACHE_DIR, f"{cancer_type}_最小生成树.graphml")
        print(f"加载MST: {graphml_path}")
        G_mst = nx.read_graphml(graphml_path)
        print(f"  {cancer_type}: {G_mst.number_of_nodes()} 节点, "
              f"{G_mst.number_of_edges()} 边")
        all_msts[cancer_type] = G_mst

    step8_analyze_betweenness_centrality(all_msts)


if __name__ == "__main__":
    main()
