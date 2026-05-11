"""
步骤（1）：基因筛选与完全图构建

针对每种癌症，计算每个基因在每种细胞类型中表达水平的方差，
筛选前1000个表达高变基因作为节点，分别构建癌细胞和T细胞的无向完全图。

输入：
  - InputData/{CancerType}_{CellType}_GeneExpression.csv (6个文件)

输出（步骤一）：
  - output/cache/{cancer}_{cell_type}_前1000高变基因表达矩阵.parquet
  - output/cache/{cancer}_{cell_type}_节点列表.csv
  - output/cache/{cancer}_{cell_type}_基因集合.csv（供步骤二加载）
"""

import os
import sys
import numpy as np
import pandas as pd
from tqdm import tqdm

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from config import CANCER_TYPES, CELL_TYPES, TOP_N_GENES, CACHE_DIR
from utils import load_expression_matrix, make_node_id, ensure_dir


def step1_select_genes_for_cancer(cancer_type):
    """对一种癌症执行基因筛选与节点列表生成

    参数:
        cancer_type: 癌症类型名称

    返回:
        dict: 包含该癌症的 top1000 基因列表、节点列表等信息
    """
    print(f"\n{'='*60}")
    print(f"步骤（1）：处理 {cancer_type}")
    print(f"{'='*60}")

    result = {}
    for cell_type in CELL_TYPES:
        print(f"\n  加载 {cell_type} 表达矩阵...")
        df = load_expression_matrix(cancer_type, cell_type)
        n_genes, n_cells = df.shape
        print(f"  基因数: {n_genes}, 细胞数: {n_cells}")

        # --- 计算每个基因的方差（跨所有细胞）---
        print(f"  计算基因表达方差...")
        variances = df.var(axis=1, ddof=1)

        # --- 筛选前1000个高变基因 ---
        print(f"  筛选方差最大的前 {TOP_N_GENES} 个基因...")
        top_indices = np.argsort(variances.values)[-TOP_N_GENES:]
        top_genes = variances.index[top_indices].tolist()
        top_variances = variances.iloc[top_indices]

        # 保存 top1000 基因的表达矩阵
        df_top = df.loc[top_genes]
        expr_path = os.path.join(CACHE_DIR, f"{cancer_type}_{cell_type}_前1000高变基因表达矩阵.parquet")
        df_top.to_parquet(expr_path, index=True)
        print(f"  Top1000 表达矩阵已保存: {expr_path}")

        # --- 构建节点列表 ---
        # 节点标识符格式: "基因名/CancerCell" 或 "基因名/TCell"
        node_list = pd.DataFrame({
            "node_id": [make_node_id(g, cell_type) for g in top_genes],
            "gene": top_genes,
            "cell_type": cell_type,
            "variance": top_variances.values,
        })
        node_path = os.path.join(CACHE_DIR, f"{cancer_type}_{cell_type}_节点列表.csv")
        node_list.to_csv(node_path, index=False)
        print(f"  节点列表已保存 ({len(node_list)} 个节点): {node_path}")

        # --- 保存基因集合（仅基因名，用于步骤2的LR交集匹配）---
        gene_set = pd.DataFrame({"gene": top_genes})
        gene_set_path = os.path.join(CACHE_DIR, f"{cancer_type}_{cell_type}_基因集合.csv")
        gene_set.to_csv(gene_set_path, index=False)

        # --- 完全图边结构信息 ---
        # 注意：完整边结构（C(1000,2) ≈ 499,500 条边）不存储在磁盘
        # 步骤（3）中直接利用表达矩阵计算Spearman相关系数后生成带权边
        # 此处仅记录边的数量作为文档说明
        n_edges = TOP_N_GENES * (TOP_N_GENES - 1) // 2
        print(f"  完全图边数 (无向): {n_edges:,} 条")

        # --- 汇总方差统计 ---
        print(f"  方差范围: [{variances.min():.4f}, {variances.max():.4f}]")
        print(f"  前1000基因方差阈值: {top_variances.min():.4f}")

        result[cell_type] = {
            "n_genes": n_genes,
            "n_cells": n_cells,
            "top_genes": top_genes,
            "node_list": node_list,
            "n_intracellular_edges": n_edges,
        }

    return result


def main():
    """主函数：对所有癌症执行步骤（1）"""
    ensure_dir(CACHE_DIR)
    print("=" * 60)
    print("步骤（1）：基因筛选与完全图构建")
    print(f"筛选参数: top {TOP_N_GENES} 高变基因")
    print("=" * 60)

    all_results = {}
    for cancer_type in tqdm(CANCER_TYPES, desc="处理癌症类型"):
        all_results[cancer_type] = step1_select_genes_for_cancer(cancer_type)

    # --- 汇总输出 ---
    print(f"\n{'='*60}")
    print("步骤（1）完成汇总:")
    print(f"{'='*60}")
    for cancer in CANCER_TYPES:
        cc = all_results[cancer]["CancerCell"]
        tc = all_results[cancer]["TCell"]
        print(f"\n  [{cancer}]")
        print(f"    CancerCell: {cc['n_cells']} 细胞, {cc['n_genes']} 基因 "
              f"→ {len(cc['top_genes'])} 高变基因节点, {cc['n_intracellular_edges']:,} 条胞内边")
        print(f"    TCell:      {tc['n_cells']} 细胞, {tc['n_genes']} 基因 "
              f"→ {len(tc['top_genes'])} 高变基因节点, {tc['n_intracellular_edges']:,} 条胞内边")


if __name__ == "__main__":
    main()
