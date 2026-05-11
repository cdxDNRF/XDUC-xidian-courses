"""
步骤（3）：Intracellular Edge 权重计算

Intracellular Edge 的权重（边代价）定义为：
  1 - MinMax( abs( Spearman相关系数 ) )

其中 Spearman 相关系数指的是 Intracellular Edge 所连接的两个基因的表达水平之间
的 Spearman 相关系数。相关性越高，边权越小（表示"距离"越近）。

计算方法：
  1. 对表达矩阵按行做秩变换（处理平局），使用 pandas rank (method='average')
  2. 在秩矩阵上计算 Pearson 相关系数 = Spearman 相关系数 (numpy.corrcoef + BLAS加速)
  3. 取绝对值，提取上三角值做 Min-Max 标准化
  4. weight = 1 - 归一化值

输入（加载步骤一输出）：
  - output/cache/{cancer}_{cell_type}_前1000高变基因表达矩阵.parquet

输出（步骤三）：
  - output/cache/{cancer}_{cell_type}_胞内边_带权.parquet
"""

import os
import sys
import numpy as np
import pandas as pd
from tqdm import tqdm

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from config import CANCER_TYPES, CELL_TYPES, TOP_N_GENES, CACHE_DIR
from utils import minmax_normalize, make_node_id, ensure_dir


def compute_spearman_corr(df_expr):
    """高效计算Spearman相关系数矩阵

    方法：先对每行做秩变换，然后用 numpy 的 Pearson 相关系数（BLAS加速）
    即可得到 Spearman 相关系数。

    参数:
        df_expr: DataFrame, 行为基因 (1000), 列为细胞 (N_cells)

    返回:
        numpy array (1000, 1000): Spearman 相关系数矩阵
    """
    # 对每行（每个基因）的表达式做秩变换
    # axis=1 表示沿列方向（每个基因跨细胞的秩）
    expr_ranked = df_expr.rank(axis=1, method='average').values
    # 在秩矩阵上计算 Pearson 相关系数 = Spearman 相关系数
    corr_matrix = np.corrcoef(expr_ranked)
    return corr_matrix


def build_intracellular_weighted_edges(df_expr, gene_list, cell_type):
    """为一个细胞类型构建完整的Intracellular带权边列表

    参数:
        df_expr:    top1000表达矩阵 (1000基因 × N细胞)
        gene_list:  基因名列表
        cell_type:  细胞类型 ("CancerCell" 或 "TCell")

    返回:
        DataFrame: node1, node2, weight, abs_spearman_corr
    """
    print(f"    计算 Spearman 相关系数矩阵 ({TOP_N_GENES}×{TOP_N_GENES})...")
    spearman_corr = compute_spearman_corr(df_expr)

    # 取绝对值
    abs_corr = np.abs(spearman_corr)

    # 提取上三角（不含对角线）
    triu_i, triu_j = np.triu_indices(TOP_N_GENES, k=1)
    upper_vals = abs_corr[triu_i, triu_j]

    print(f"    上三角相关系数值: {len(upper_vals):,} 个")
    print(f"    abs(Spearman) 范围: [{upper_vals.min():.4f}, {upper_vals.max():.4f}]")

    # Min-Max 标准化
    normalized = minmax_normalize(upper_vals)

    # 边权 = 1 - 归一化相关系数（相关性越高权重越小）
    weights = 1.0 - normalized

    print(f"    边权范围: [{weights.min():.4f}, {weights.max():.4f}]")

    # 构建边列表DataFrame
    edge_data = {
        "node1": [make_node_id(gene_list[i], cell_type) for i in triu_i],
        "node2": [make_node_id(gene_list[j], cell_type) for j in triu_j],
        "weight": weights,
        "abs_spearman_corr": upper_vals,
    }
    edge_df = pd.DataFrame(edge_data)
    return edge_df


def step3_compute_intracellular_weights_for_cancer(cancer_type):
    """对一种癌症计算所有Intracellular Edge权重

    返回:
        dict: {cell_type: edge_DataFrame}
    """
    print(f"\n{'='*60}")
    print(f"步骤（3）：处理 {cancer_type}")
    print(f"{'='*60}")

    result = {}
    for cell_type in CELL_TYPES:
        # 加载步骤（1）输出的 top1000 表达矩阵
        expr_path = os.path.join(CACHE_DIR, f"{cancer_type}_{cell_type}_前1000高变基因表达矩阵.parquet")
        print(f"\n  加载表达矩阵: {expr_path}")
        df_expr = pd.read_parquet(expr_path)
        n_genes, n_cells = df_expr.shape
        print(f"  基因数: {n_genes}, 细胞数: {n_cells}")

        # 构建带权边
        gene_list = df_expr.index.tolist()
        edge_df = build_intracellular_weighted_edges(df_expr, gene_list, cell_type)

        # 保存
        edge_path = os.path.join(CACHE_DIR, f"{cancer_type}_{cell_type}_胞内边_带权.parquet")
        edge_df.to_parquet(edge_path, index=False)
        print(f"  Intracellular 带权边已保存 ({len(edge_df):,} 条): {edge_path}")

        result[cell_type] = edge_df

    return result


def main():
    """主函数：对所有癌症执行步骤（3）"""
    ensure_dir(CACHE_DIR)
    print("=" * 60)
    print("步骤（3）：Intracellular Edge 权重计算")
    print(f"权重公式: 1 - MinMax( abs(Spearman相关系数) )")
    print("=" * 60)

    all_results = {}
    for cancer_type in tqdm(CANCER_TYPES, desc="处理癌症类型"):
        all_results[cancer_type] = step3_compute_intracellular_weights_for_cancer(cancer_type)

    # --- 汇总输出 ---
    print(f"\n{'='*60}")
    print("步骤（3）完成汇总:")
    print(f"{'='*60}")
    for cancer in CANCER_TYPES:
        for ct in CELL_TYPES:
            n_edges = len(all_results[cancer][ct])
            print(f"  [{cancer}] {ct}: {n_edges:,} 条Intracellular边")


if __name__ == "__main__":
    main()
