"""
步骤（6）：细胞通讯信号通路可视化

针对每种癌症，展示其MST中Intercellular Edges及其向两端延展的5阶邻居，
作为最终识别的癌细胞-T细胞通讯信号通路。

可视化方案：
  - 合并所有Intercellular Edge的5阶邻居子图
  - CancerCell节点 = 红色/粉色调
  - TCell节点 = 蓝色调
  - Intercellular Edge = 突出红色粗线
  - Intracellular Edge = 灰色细线
  - 高连接度基因标注标签

输入（加载步骤五输出）：
  - output/cache/{cancer}_最小生成树.graphml

输出（步骤六）：
  - output/figures/{cancer}_通讯信号通路.png
"""

import os
import sys
import numpy as np
import pandas as pd
import networkx as nx
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from tqdm import tqdm

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from config import CANCER_TYPES, K_HOP_NEIGHBORS, CACHE_DIR, FIGURES_DIR, RANDOM_SEED
from utils import (get_intercellular_edges_from_mst, get_k_hop_neighbors,
                   parse_node_id, ensure_dir)

np.random.seed(RANDOM_SEED)


def build_communication_subgraph(G_mst):
    """从MST中提取通讯信号通路子图

    找到所有Intercellular边，双向提取5阶邻居，合并为完整的通讯子图。

    返回:
        subgraph, inter_edge_list, hub_genes
    """
    # 识别MST中的Intercellular边
    inter_edges = get_intercellular_edges_from_mst(G_mst)
    print(f"  MST中Intercellular边数: {len(inter_edges)}")

    if len(inter_edges) == 0:
        print("  警告：MST中无Intercellular边！")
        return None, [], []

    # 合并所有Intercellular边的5阶邻居
    all_neighbor_nodes = set()
    for u, v in inter_edges:
        all_neighbor_nodes.update(get_k_hop_neighbors(G_mst, [u], K_HOP_NEIGHBORS))
        all_neighbor_nodes.update(get_k_hop_neighbors(G_mst, [v], K_HOP_NEIGHBORS))

    print(f"  通讯子图节点数: {len(all_neighbor_nodes)}")
    subgraph = G_mst.subgraph(all_neighbor_nodes).copy()

    # 识别子图中的Intercellular边（跨细胞类型的边）
    sub_inter_edges = []
    for u, v, data in subgraph.edges(data=True):
        g1, ct1 = parse_node_id(u)
        g2, ct2 = parse_node_id(v)
        if ct1 != ct2:
            sub_inter_edges.append((u, v))

    print(f"  子图中Intercellular边数: {len(sub_inter_edges)}")

    # 识别hub基因（子图内部度数前10的节点）
    degree_dict = dict(subgraph.degree())
    hub_genes = sorted(degree_dict.items(), key=lambda x: x[1], reverse=True)[:10]
    hub_gene_names = {parse_node_id(n)[0] for n, _ in hub_genes}

    # 所有配体/受体基因（Intercellular边两端的基因）
    lr_genes = set()
    for u, v in sub_inter_edges:
        lr_genes.add(parse_node_id(u)[0])
        lr_genes.add(parse_node_id(v)[0])

    # 标签基因 = hub基因 ∪ 配体/受体基因（优先标注）
    label_genes = hub_gene_names | lr_genes

    return subgraph, sub_inter_edges, label_genes


def draw_communication_pathway(subgraph, inter_edges, label_genes, cancer_type):
    """绘制通讯信号通路图

    参数:
        subgraph:     通讯子图
        inter_edges:  子图中的Intercellular边列表
        label_genes:  需要标注标签的基因名集合
        cancer_type:  癌症类型名称（用于标题）
    """
    if subgraph is None or subgraph.number_of_nodes() == 0:
        print(f"  跳过 {cancer_type}：无通讯子图可绘制")
        return

    n_nodes = subgraph.number_of_nodes()

    # --- 节点颜色和大小 ---
    node_colors = []
    node_sizes = []
    node_labels = {}
    for node in subgraph.nodes():
        gene, ct = parse_node_id(node)
        if ct == "CancerCell":
            node_colors.append("#E74C3C")  # 红色
        else:
            node_colors.append("#3498DB")  # 蓝色

        # 度数越大的节点越大
        deg = subgraph.degree(node)
        node_sizes.append(max(20, min(200, deg * 15 + 10)))

        # 只标注关键基因
        if gene in label_genes:
            node_labels[node] = gene

    # --- 边样式 ---
    edge_colors = []
    edge_widths = []
    edge_alphas = []
    for u, v in subgraph.edges():
        g1, ct1 = parse_node_id(u)
        g2, ct2 = parse_node_id(v)
        if ct1 != ct2:
            edge_colors.append("#C0392B")  # 突出红色 Intercellular
            edge_widths.append(2.5)
            edge_alphas.append(0.9)
        else:
            edge_colors.append("#BDC3C7")  # 灰色 Intracellular
            edge_widths.append(0.5)
            edge_alphas.append(0.4)

    # --- 布局 ---
    # 使用bipartite布局：CancerCell放左，TCell放右
    fig, ax = plt.subplots(1, 1, figsize=(22, 18), dpi=150)

    try:
        # 尝试二分图布局
        pos = nx.bipartite_layout(subgraph,
                                  [n for n in subgraph.nodes() if "CancerCell" in n],
                                  align="horizontal")
    except Exception:
        # 如果不是二分图，使用spring布局
        pos = nx.spring_layout(subgraph, seed=RANDOM_SEED, k=2.0, iterations=100)

    # --- 绘图 ---
    nx.draw_networkx_edges(subgraph, pos, ax=ax,
                           edge_color=edge_colors, width=edge_widths,
                           alpha=edge_alphas, arrows=False)

    nx.draw_networkx_nodes(subgraph, pos, ax=ax,
                           node_color=node_colors, node_size=node_sizes,
                           alpha=0.85, linewidths=0.5, edgecolors="white")

    # 标签（仅关键基因）
    if node_labels:
        nx.draw_networkx_labels(subgraph, pos, labels=node_labels,
                                font_size=6, font_weight="bold",
                                font_family="sans-serif",
                                bbox=dict(boxstyle="round,pad=0.2",
                                          facecolor="white", edgecolor="gray",
                                          alpha=0.8))

    # --- 图例 ---
    legend_elements = [
        Line2D([0], [0], marker='o', color='w', markerfacecolor='#E74C3C',
               markersize=12, label='CancerCell 基因节点'),
        Line2D([0], [0], marker='o', color='w', markerfacecolor='#3498DB',
               markersize=12, label='TCell 基因节点'),
        Line2D([0], [0], color='#C0392B', lw=2.5, label='Intercellular Edge (通讯桥)'),
        Line2D([0], [0], color='#BDC3C7', lw=1, label='Intracellular Edge (胞内连接)'),
    ]
    ax.legend(handles=legend_elements, loc='upper right', fontsize=10,
              framealpha=0.9)

    # --- 标注癌症类型 ---
    cancer_display = cancer_type.replace("Tumor", " Tumor")
    ax.set_title(f"{cancer_display}: Cell-Cell Communication Pathway\n"
                 f"(Intercellular Edges + {K_HOP_NEIGHBORS}-hop Neighbors, "
                 f"{n_nodes} nodes)",
                 fontsize=16, fontweight="bold")
    ax.axis('off')
    plt.tight_layout()

    # --- 保存 ---
    output_path = os.path.join(FIGURES_DIR, f"{cancer_type}_通讯信号通路.png")
    fig.savefig(output_path, dpi=300, bbox_inches="tight", facecolor="white")
    plt.close(fig)
    print(f"  通讯通路图已保存: {output_path}")

    # --- 额外：保存Intercellular边两端的子通路（逐边的详细视图）---
    _draw_per_edge_pathways(subgraph, cancer_type, pos if pos else None)


def _draw_per_edge_pathways(subgraph, cancer_type, base_pos=None):
    """为每条Intercellular边绘制独立的5阶邻居子通路（可选详细视图）"""
    # 此处仅绘制合并视图（上述函数已覆盖），单边详细视图可根据需要扩展
    pass


def step6_visualize_for_cancer(cancer_type):
    """对一种癌症执行通讯通路可视化"""
    print(f"\n{'='*60}")
    print(f"步骤（6）：处理 {cancer_type}")
    print(f"{'='*60}")

    # 加载MST
    graphml_path = os.path.join(CACHE_DIR, f"{cancer_type}_最小生成树.graphml")
    print(f"  加载MST: {graphml_path}")
    G_mst = nx.read_graphml(graphml_path)

    print(f"  MST: {G_mst.number_of_nodes()} 节点, {G_mst.number_of_edges()} 边")

    # 构建通讯子图
    subgraph, inter_edges, label_genes = build_communication_subgraph(G_mst)

    # 绘制
    draw_communication_pathway(subgraph, inter_edges, label_genes, cancer_type)

    return subgraph


def main():
    """主函数：对所有癌症执行步骤（6）"""
    ensure_dir(FIGURES_DIR)
    print("=" * 60)
    print("步骤（6）：细胞通讯信号通路可视化")
    print(f"展示Intercellular Edges及其{K_HOP_NEIGHBORS}阶邻居子图")
    print("=" * 60)

    all_subgraphs = {}
    for cancer_type in tqdm(CANCER_TYPES, desc="处理癌症类型"):
        all_subgraphs[cancer_type] = step6_visualize_for_cancer(cancer_type)

    print(f"\n{'='*60}")
    print("步骤（6）完成汇总:")
    print(f"  输出图像目录: {FIGURES_DIR}")
    for cancer in CANCER_TYPES:
        sg = all_subgraphs[cancer]
        if sg is not None:
            n_nodes = sg.number_of_nodes()
            n_inter = sum(1 for u, v in sg.edges()
                         if parse_node_id(u)[1] != parse_node_id(v)[1])
            print(f"  [{cancer}] 子图: {n_nodes} 节点, "
                  f"{sg.number_of_edges()} 边, {n_inter} 跨细胞边")


if __name__ == "__main__":
    main()
