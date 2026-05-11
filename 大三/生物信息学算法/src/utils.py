"""
公共工具函数：MinMax标准化、数据加载、BFS子图提取、图操作等
"""

import os
import sys
import numpy as np
import pandas as pd
import networkx as nx
from collections import deque

# 将 src 目录加入搜索路径
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from config import INPUT_DIR, LR_FILE, CANCER_TYPES


def load_expression_matrix(cancer_type, cell_type):
    """加载基因表达矩阵CSV文件

    参数:
        cancer_type: 癌症类型 (LungTumor / ColonTumor / BreastTumor)
        cell_type:   细胞类型 (CancerCell / TCell)

    返回:
        DataFrame, 行为基因名, 列为细胞名
    """
    filename = f"{cancer_type}_{cell_type}_GeneExpression.csv"
    filepath = os.path.join(INPUT_DIR, filename)
    df = pd.read_csv(filepath, index_col=0)
    # 去掉行首尾的引号（部分CSV可能包含）
    df.index = df.index.str.strip('"').str.strip("'")
    df.columns = df.columns.str.strip('"').str.strip("'")
    return df


def load_ligand_receptor_pairs():
    """加载配体-受体相互作用文件

    返回:
        DataFrame, 含 ligand 和 receptor 两列
    """
    lr_df = pd.read_csv(LR_FILE, sep="\t", names=["ligand", "receptor"])
    lr_df["ligand"] = lr_df["ligand"].str.strip()
    lr_df["receptor"] = lr_df["receptor"].str.strip()
    return lr_df


def minmax_normalize(values):
    """Min-Max标准化（最小-最大归一化）

    参数:
        values: numpy array

    返回:
        numpy array, 归一化到 [0, 1] 区间
        若所有值相同，返回全0.5数组
    """
    vmin, vmax = values.min(), values.max()
    if vmax == vmin:
        return np.full_like(values, 0.5, dtype=np.float64)
    return (values - vmin) / (vmax - vmin)


def make_node_id(gene_name, cell_type):
    """生成节点标识符，格式: 基因名/CellType"""
    return f"{gene_name}/{cell_type}"


def parse_node_id(node_id):
    """解析节点标识符，返回 (基因名, 细胞类型)"""
    if "/" in node_id:
        gene, cell_type = node_id.rsplit("/", 1)
        return gene, cell_type
    return node_id, ""


def get_k_hop_neighbors(G, start_nodes, k=5):
    """从起始节点集合出发，获取k阶内的所有邻居节点

    参数:
        G:           networkx 图
        start_nodes: 起始节点列表
        k:           扩展阶数

    返回:
        节点集合
    """
    visited = set(start_nodes)
    queue = deque([(n, 0) for n in start_nodes])
    while queue:
        node, depth = queue.popleft()
        if depth >= k:
            continue
        for neighbor in G.neighbors(node):
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append((neighbor, depth + 1))
    return visited


def extract_subgraph(G, start_nodes, k=5):
    """提取从起始节点出发k阶邻居的子图

    返回:
        networkx 子图
    """
    nodes = get_k_hop_neighbors(G, start_nodes, k)
    return G.subgraph(nodes).copy()


def get_intercellular_edges_from_mst(G_mst):
    """从MST中提取所有跨细胞类型的Intercellular边（已在MST中的）

    返回:
        列表，每个元素为 (node1, node2)
    """
    inter_edges = []
    for u, v in G_mst.edges():
        _, ct1 = parse_node_id(u)
        _, ct2 = parse_node_id(v)
        if ct1 != ct2:
            inter_edges.append((u, v))
    return inter_edges


def ensure_dir(path):
    """确保目录存在"""
    os.makedirs(path, exist_ok=True)
