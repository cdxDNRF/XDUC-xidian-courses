"""
步骤（5）：最小生成树识别

构建跨细胞类型的带权无向图，使用 Prim 算法识别最小生成树(MST)。

图结构：
  - 节点：CancerCell 的 1000 个基因节点 + TCell 的 1000 个基因节点 = 2000 节点
  - 边：Intracellular Edge (约 100万条) + Intercellular Edge (约数百条)
  - 权重：步骤(3)和步骤(4)已计算

MST 应有 1999 条边（2000 节点连通图）。

输入（加载步骤一、三、四输出）：
  - output/cache/{cancer}_{cell_type}_节点列表.csv
  - output/cache/{cancer}_{cell_type}_胞内边_带权.parquet
  - output/cache/{cancer}_细胞间边_带权.parquet

输出（步骤五）：
  - output/cache/{cancer}_最小生成树.graphml     (MST图，networkx格式)
  - output/cache/{cancer}_最小生成树_边列表.csv
  - output/cache/{cancer}_最小生成树_统计.txt
"""

import os
import sys
import numpy as np
import pandas as pd
import networkx as nx
from scipy.sparse.csgraph import minimum_spanning_tree
from tqdm import tqdm

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from config import CANCER_TYPES, CELL_TYPES, TOP_N_GENES, CACHE_DIR
from utils import ensure_dir


def build_adjacency_matrix(cancer_type):
    """构建跨细胞类型的2000×2000稠密邻接矩阵

    节点索引映射:
      - CancerCell: 0 ~ 999
      - TCell:      1000 ~ 1999

    返回:
        adj_matrix:      numpy array (2000, 2000), 未连接边为 np.inf
        node_id_to_idx:   {node_id: index} 映射
        idx_to_node_id:  [node_id] 列表
    """
    N = TOP_N_GENES
    total_nodes = 2 * N
    adj_matrix = np.full((total_nodes, total_nodes), np.inf, dtype=np.float64)
    np.fill_diagonal(adj_matrix, 0.0)

    # --- 建立节点索引映射 ---
    node_id_to_idx = {}
    idx_to_node_id = []
    for i, ct in enumerate(CELL_TYPES):
        node_path = os.path.join(CACHE_DIR, f"{cancer_type}_{ct}_节点列表.csv")
        node_df = pd.read_csv(node_path)
        for _, row in node_df.iterrows():
            nid = row["node_id"]
            idx = len(idx_to_node_id)
            node_id_to_idx[nid] = idx
            idx_to_node_id.append(nid)
            if len(idx_to_node_id) % 500 == 0:
                pass  # 仅进度跟踪

    print(f"  总节点数: {len(idx_to_node_id)}")
    print(f"  CancerCell: {sum(1 for n in idx_to_node_id if 'CancerCell' in n)} 节点")
    print(f"  TCell:      {sum(1 for n in idx_to_node_id if 'TCell' in n)} 节点")

    # --- 填充 Intracellular 边权重（向量化批量填充）---
    for ct in CELL_TYPES:
        edge_path = os.path.join(CACHE_DIR, f"{cancer_type}_{ct}_胞内边_带权.parquet")
        print(f"  加载Intracellular边: {edge_path}")
        edge_df = pd.read_parquet(edge_path)

        # 向量化：一次性构建所有索引并批量赋值
        idx_i = np.array([node_id_to_idx.get(n, -1) for n in edge_df["node1"].values])
        idx_j = np.array([node_id_to_idx.get(n, -1) for n in edge_df["node2"].values])
        weights = edge_df["weight"].values
        valid = (idx_i >= 0) & (idx_j >= 0)
        idx_i, idx_j, weights = idx_i[valid], idx_j[valid], weights[valid]
        adj_matrix[idx_i, idx_j] = weights
        adj_matrix[idx_j, idx_i] = weights  # 对称填充
        print(f"    填充了 {len(weights):,} 条{ct} Intracellular边")

    # --- 填充 Intercellular 边权重（向量化批量填充）---
    inter_path = os.path.join(CACHE_DIR, f"{cancer_type}_细胞间边_带权.parquet")
    if os.path.exists(inter_path):
        print(f"  加载Intercellular边: {inter_path}")
        inter_df = pd.read_parquet(inter_path)
        if len(inter_df) > 0:
            idx_i = np.array([node_id_to_idx.get(n, -1) for n in inter_df["node1"].values])
            idx_j = np.array([node_id_to_idx.get(n, -1) for n in inter_df["node2"].values])
            weights = inter_df["weight"].values
            valid = (idx_i >= 0) & (idx_j >= 0)
            idx_i, idx_j, weights = idx_i[valid], idx_j[valid], weights[valid]
            adj_matrix[idx_i, idx_j] = weights
            adj_matrix[idx_j, idx_i] = weights
            print(f"  填充了 {len(weights)} 条Intercellular边")
    else:
        print(f"  警告: Intercellular边文件不存在: {inter_path}")

    return adj_matrix, node_id_to_idx, idx_to_node_id


def step5_build_mst_for_cancer(cancer_type):
    """对一种癌症构建MST

    返回:
        nx.Graph: MST图
    """
    print(f"\n{'='*60}")
    print(f"步骤（5）：处理 {cancer_type}")
    print(f"{'='*60}")

    # --- 构建邻接矩阵 ---
    print("\n  构建 2000×2000 邻接矩阵...")
    adj_matrix, node_id_to_idx, idx_to_node_id = build_adjacency_matrix(cancer_type)
    total_nodes = len(idx_to_node_id)

    # --- 检查连通性 ---
    finite_edges = np.isfinite(adj_matrix).sum() - total_nodes  # 减去对角线
    print(f"  图中有限权重边数: {finite_edges:,}")

    # --- 计算 MST ---
    print(f"\n  计算最小生成树 (Prim算法)...")
    mst_sparse = minimum_spanning_tree(adj_matrix)

    # 提取MST中的边
    mst_coo = mst_sparse.tocoo()
    mst_edges = []
    mst_total_weight = 0.0
    for i, j, w in zip(mst_coo.row, mst_coo.col, mst_coo.data):
        if i < j and np.isfinite(w):  # 只取上三角，且排除inf
            mst_edges.append({
                "node1": idx_to_node_id[i],
                "node2": idx_to_node_id[j],
                "weight": w,
            })
            mst_total_weight += w

    print(f"  MST边数: {len(mst_edges)}")
    print(f"  MST总权重: {mst_total_weight:.6f}")
    print(f"  期望边数 (V-1): {total_nodes - 1}")

    # 检查连通性警告
    if len(mst_edges) < total_nodes - 1:
        print(f"  警告：MST边数({len(mst_edges)}) < V-1({total_nodes - 1})，图可能不连通！")
        print(f"  连通分量数估计: {total_nodes - len(mst_edges)}")

    # --- 保存MST边列表 ---
    mst_df = pd.DataFrame(mst_edges)
    mst_csv_path = os.path.join(CACHE_DIR, f"{cancer_type}_最小生成树_边列表.csv")
    mst_df.to_csv(mst_csv_path, index=False)
    print(f"\n  MST边列表已保存: {mst_csv_path}")

    # --- 构建 networkx 图 ---
    print("  构建networkx图...")
    G_mst = nx.Graph()
    for _, edge in tqdm(mst_df.iterrows(), total=len(mst_df), desc="    添加MST边"):
        # 解析节点信息
        n1 = edge["node1"]
        n2 = edge["node2"]
        cell_type1 = "CancerCell" if "CancerCell" in n1 else "TCell"
        cell_type2 = "CancerCell" if "CancerCell" in n2 else "TCell"
        gene1 = n1.rsplit("/", 1)[0]
        gene2 = n2.rsplit("/", 1)[0]

        G_mst.add_node(n1, gene=gene1, cell_type=cell_type1)
        G_mst.add_node(n2, gene=gene2, cell_type=cell_type2)
        G_mst.add_edge(n1, n2, weight=edge["weight"],
                       is_intercellular=(cell_type1 != cell_type2),
                       gene1=gene1, gene2=gene2)

    # --- 保存图 ---
    graphml_path = os.path.join(CACHE_DIR, f"{cancer_type}_最小生成树.graphml")
    nx.write_graphml(G_mst, graphml_path)
    print(f"  MST图已保存: {graphml_path}")

    # --- 统计信息 ---
    inter_edges_in_mst = sum(1 for _, _, d in G_mst.edges(data=True) if d.get("is_intercellular", False))
    intra_edges_in_mst = len(mst_edges) - inter_edges_in_mst
    stats = {
        "cancer_type": cancer_type,
        "n_nodes": G_mst.number_of_nodes(),
        "n_edges_mst": G_mst.number_of_edges(),
        "mst_total_weight": mst_total_weight,
        "n_intercellular_in_mst": inter_edges_in_mst,
        "n_intracellular_in_mst": intra_edges_in_mst,
        "n_cancercell_nodes": sum(1 for _, d in G_mst.nodes(data=True) if d.get("cell_type") == "CancerCell"),
        "n_tcell_nodes": sum(1 for _, d in G_mst.nodes(data=True) if d.get("cell_type") == "TCell"),
    }
    stats_path = os.path.join(CACHE_DIR, f"{cancer_type}_最小生成树_统计.txt")
    with open(stats_path, "w", encoding="utf-8") as f:
        for k, v in stats.items():
            f.write(f"{k}: {v}\n")
    print(f"  统计信息已保存: {stats_path}")
    print(f"  MST中Intercellular边: {inter_edges_in_mst}")
    print(f"  MST中Intracellular边:  {intra_edges_in_mst}")

    return G_mst


def main():
    """主函数：对所有癌症执行步骤（5）"""
    ensure_dir(CACHE_DIR)
    print("=" * 60)
    print("步骤（5）：最小生成树识别")
    print("=" * 60)

    all_msts = {}
    for cancer_type in tqdm(CANCER_TYPES, desc="处理癌症类型"):
        all_msts[cancer_type] = step5_build_mst_for_cancer(cancer_type)

    # --- 汇总输出 ---
    print(f"\n{'='*60}")
    print("步骤（5）完成汇总:")
    print(f"{'='*60}")
    for cancer in CANCER_TYPES:
        G = all_msts[cancer]
        inter_edges = [e for e in G.edges(data=True) if e[2].get("is_intercellular")]
        print(f"  [{cancer}]")
        print(f"    节点数: {G.number_of_nodes()}")
        print(f"    MST边数: {G.number_of_edges()}")
        print(f"    Intercellular边(MST中): {len(inter_edges)}")


if __name__ == "__main__":
    main()
