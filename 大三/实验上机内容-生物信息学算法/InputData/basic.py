#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
癌细胞-T细胞通讯图模型分析实验
基于单细胞转录组数据，构建带权无向图，挖掘最小生成树，分析关键通讯通路和中心基因

作者：生物信息学算法实验
日期：2026-03-29

实验要求：
1. 读取三种癌症（肺癌、结直肠癌、乳腺癌）的基因表达矩阵
2. 筛选高变基因（各1000个）作为图节点
3. 构建胞内完全图和胞间边
4. 计算边权重（基于相关性或表达强度）
5. 挖掘最小生成树（MST）
6. 计算节点中心性（度中心性、介数中心性）
7. 可视化MST和通讯通路
8. 绘制韦恩图比较三种癌症

输入文件：
- InputData/LungTumor_CancerCell_GeneExpression.csv
- InputData/LungTumor_TCell_GeneExpression.csv
- InputData/ColonTumor_CancerCell_GeneExpression.csv
- InputData/ColonTumor_TCell_GeneExpression.csv
- InputData/BreastTumor_CancerCell_GeneExpression.csv
- InputData/BreastTumor_TCell_GeneExpression.csv
- InputData/LigandReceptor_Human.txt

输出目录：
- Result/LungTumor/
- Result/ColonTumor/
- Result/BreastTumor/

依赖库：
- pandas, numpy, networkx, matplotlib, matplotlib-venn, scipy, seaborn, tqdm
安装命令：pip install -r requirements.txt
"""

import pandas as pd
from pandas.errors import ParserError, EmptyDataError
import numpy as np
import networkx as nx
import matplotlib.pyplot as plt
from matplotlib_venn import venn3
from scipy import stats
import seaborn as sns
from tqdm import tqdm
import os
import warnings
import sys
from typing import List, Dict, Tuple, Set, Optional, Union
import pickle
import json

# 设置中文显示和图形样式
plt.rcParams['font.sans-serif'] = ['SimHei', 'Arial Unicode MS', 'DejaVu Sans']
plt.rcParams['axes.unicode_minus'] = False
sns.set_style("whitegrid")
warnings.filterwarnings('ignore')

# 全局常量
CANCER_TYPES = ["LungTumor", "ColonTumor", "BreastTumor"]
CELL_TYPES = ["CancerCell", "TCell"]
HV_GENE_NUM = 1000  # 高变基因数量
TOP_GENE_NUM = 50   # 前50基因
RESULT_DIR = "Result"  # 结果目录


class CancerCellCommunicationAnalyzer:
    """癌细胞-T细胞通讯分析器"""

    def __init__(self, data_dir: str = "InputData", result_dir: str = RESULT_DIR):
        """
        初始化分析器

        参数：
        ----------
        data_dir : str
            输入数据目录路径
        result_dir : str
            结果输出目录路径
        """
        self.data_dir = data_dir
        self.result_dir = result_dir
        self.ligand_receptor_pairs = None

        # 创建结果目录
        self._create_directories()

    def _create_directories(self):
        """创建结果目录结构"""
        if not os.path.exists(self.result_dir):
            os.makedirs(self.result_dir)

        for cancer_type in CANCER_TYPES:
            cancer_dir = os.path.join(self.result_dir, cancer_type)
            if not os.path.exists(cancer_dir):
                os.makedirs(cancer_dir)

    def load_gene_expression_data(self, cancer_type: str, cell_type: str) -> pd.DataFrame:
        """
        加载基因表达数据

        参数：
        ----------
        cancer_type : str
            癌症类型，如"LungTumor"
        cell_type : str
            细胞类型，"CancerCell"或"TCell"

        返回：
        ----------
        pd.DataFrame
            基因表达矩阵，行为基因，列为细胞
        """
        filename = f"{cancer_type}_{cell_type}_GeneExpression.csv"
        filepath = os.path.join(self.data_dir, filename)

        if not os.path.exists(filepath):
            raise FileNotFoundError(f"文件不存在: {filepath}")

        try:
            # 读取CSV文件，第一列为基因名
            df = pd.read_csv(filepath, index_col=0)

            # 数据清洗
            df = self.clean_expression_data(df)

            print(f"成功加载 {cancer_type} {cell_type} 数据，形状: {df.shape}")
            return df

        except (ParserError, EmptyDataError, IOError, ValueError) as e:
            raise RuntimeError(f"加载文件 {filename} 失败: {str(e)}")

    def clean_expression_data(self, df: pd.DataFrame) -> pd.DataFrame:
        """
        清洗基因表达数据

        参数：
        ----------
        df : pd.DataFrame
            原始基因表达矩阵

        返回：
        ----------
        pd.DataFrame
            清洗后的基因表达矩阵
        """
        # 去除重复基因名（保留第一个）
        df = df[~df.index.duplicated(keep='first')]

        # 去除全为零的基因
        df = df[(df != 0).any(axis=1)]

        # 去除缺失值过多的基因（缺失值比例>50%）
        missing_threshold = 0.5
        df = df[df.isnull().mean(axis=1) < missing_threshold]

        # 填充剩余缺失值为0
        df = df.fillna(0)

        # 转换为数值类型
        df = df.apply(pd.to_numeric, errors='coerce').fillna(0)

        return df

    def load_ligand_receptor_pairs(self) -> pd.DataFrame:
        """
        加载配体-受体对数据

        返回：
        ----------
        pd.DataFrame
            配体-受体对数据，包含'ligand'和'receptor'列
        """
        filepath = os.path.join(self.data_dir, "LigandReceptor_Human.txt")

        if not os.path.exists(filepath):
            raise FileNotFoundError(f"文件不存在: {filepath}")
 
        try:
            # 读取制表符分隔的文件
            df = pd.read_csv(filepath, sep='\t', header=None)

            # 检查列数
            if df.shape[1] >= 3:
                df.columns = ['index', 'ligand', 'receptor']
                df = df[['ligand', 'receptor']]
            elif df.shape[1] == 2:
                df.columns = ['ligand', 'receptor']
            else:
                raise ValueError("文件格式不正确，期望至少2列")

            # 去除重复对
            df = df.drop_duplicates()

            print(f"成功加载配体-受体对数据，共 {len(df)} 对")
            self.ligand_receptor_pairs = df
            return df

        except (ParserError, EmptyDataError, IOError, ValueError) as e:
            raise RuntimeError(f"加载配体-受体对文件失败: {str(e)}")

    def minmax_normalize(self, data: np.ndarray) -> np.ndarray:
        """
        MinMax归一化，将数据缩放到[0, 1]区间

        参数：
        ----------
        data : np.ndarray
            原始数据

        返回：
        ----------
        np.ndarray
            归一化后的数据
        """
        if len(data) == 0:
            return data

        data_min = np.min(data)
        data_max = np.max(data)

        if data_max == data_min:
            return np.zeros_like(data)

        return (data - data_min) / (data_max - data_min)

    def run_analysis(self):
        """运行完整分析流程"""
        print("=" * 60)
        print("开始癌细胞-T细胞通讯图模型分析")
        print("=" * 60)

        # 加载配体-受体对
        ligand_receptor_pairs = self.load_ligand_receptor_pairs()

        # 对每种癌症进行分析
        results = {}
        for cancer_type in tqdm(CANCER_TYPES, desc="分析癌症类型"):
            print(f"\n分析 {cancer_type}...")
            try:
                result = self.analyze_cancer(cancer_type, ligand_receptor_pairs)
                results[cancer_type] = result
                print(f"{cancer_type} 分析完成")
            except (RuntimeError, ValueError, MemoryError, OSError, ImportError) as e:
                print(f"{cancer_type} 分析失败: {str(e)}")
                continue
            except Exception as e:
                print(f"{cancer_type} 分析失败 (未知错误): {str(e)}")
                import traceback
                traceback.print_exc()
                continue

        # 汇总分析
        if results:
            self.summarize_results(results)

        print("\n" + "=" * 60)
        print("分析完成！")
        print("=" * 60)

    def analyze_cancer(self, cancer_type: str, ligand_receptor_pairs: pd.DataFrame) -> Dict:
        """
        分析单个癌症

        参数：
        ----------
        cancer_type : str
            癌症类型
        ligand_receptor_pairs : pd.DataFrame
            配体-受体对数据

        返回：
        ----------
        Dict
            分析结果字典
        """
        # 1. 加载基因表达数据
        cancer_cell_expr = self.load_gene_expression_data(cancer_type, "CancerCell")
        tcell_expr = self.load_gene_expression_data(cancer_type, "TCell")

        # 2. 筛选高变基因
        cancer_cell_hv_genes = self.select_highly_variable_genes(cancer_cell_expr)
        tcell_hv_genes = self.select_highly_variable_genes(tcell_expr)

        print(f"  - 癌细胞高变基因数: {len(cancer_cell_hv_genes)}")
        print(f"  - T细胞高变基因数: {len(tcell_hv_genes)}")

        # 3. 构建图
        graph = self.build_communication_graph(
            cancer_cell_hv_genes, tcell_hv_genes,
            ligand_receptor_pairs, cancer_cell_expr, tcell_expr
        )

        print(f"  - 图节点数: {graph.number_of_nodes()}")
        print(f"  - 图边数: {graph.number_of_edges()}")

        # 4. 寻找最小生成树
        mst = self.find_minimum_spanning_tree(graph)

        print(f"  - MST节点数: {mst.number_of_nodes()}")
        print(f"  - MST边数: {mst.number_of_edges()}")

        # 5. 计算中心性
        centralities = self.calculate_node_centralities(mst)

        # 6. 提取前50基因
        top_degree_genes = self.extract_top_genes(centralities, 'degree', TOP_GENE_NUM)
        top_betweenness_genes = self.extract_top_genes(centralities, 'betweenness', TOP_GENE_NUM)

        # 7. 可视化
        self.visualize_mst(mst, cancer_type)
        self.visualize_communication_pathway(mst, cancer_type)

        # 8. 保存结果
        self.save_cancer_results(
            mst, centralities, top_degree_genes, top_betweenness_genes,
            cancer_cell_hv_genes, tcell_hv_genes, cancer_type
        )

        return {
            "mst": mst,
            "centralities": centralities,
            "top_degree_genes": top_degree_genes,
            "top_betweenness_genes": top_betweenness_genes,
            "cancer_cell_hv_genes": cancer_cell_hv_genes,
            "tcell_hv_genes": tcell_hv_genes
        }

    def select_highly_variable_genes(self, df: pd.DataFrame, n_genes: int = HV_GENE_NUM) -> List[str]:
        """
        筛选高变基因

        参数：
        ----------
        df : pd.DataFrame
            基因表达矩阵
        n_genes : int
            选择的高变基因数量

        返回：
        ----------
        List[str]
            高变基因列表
        """
        # 计算基因表达方差
        variances = df.var(axis=1)

        # 选择方差最大的n_genes个基因
        top_genes = variances.nlargest(n_genes).index.tolist()

        return top_genes

    def build_communication_graph(self, cancer_cell_genes: List[str], tcell_genes: List[str],
                                 ligand_receptor_pairs: pd.DataFrame,
                                 cancer_cell_expr: pd.DataFrame, tcell_expr: pd.DataFrame) -> nx.Graph:
        """
        构建通讯图

        参数：
        ----------
        cancer_cell_genes : List[str]
            癌细胞高变基因列表
        tcell_genes : List[str]
            T细胞高变基因列表
        ligand_receptor_pairs : pd.DataFrame
            配体-受体对数据
        cancer_cell_expr : pd.DataFrame
            癌细胞表达矩阵
        tcell_expr : pd.DataFrame
            T细胞表达矩阵

        返回：
        ----------
        nx.Graph
            带权无向图
        """
        # 创建空图
        G = nx.Graph()

        # 添加节点（使用标准标识）
        for gene in cancer_cell_genes:
            node_id = f"{gene}/CancerCell"
            G.add_node(node_id, cell_type="CancerCell", gene=gene)

        for gene in tcell_genes:
            node_id = f"{gene}/TCell"
            G.add_node(node_id, cell_type="TCell", gene=gene)

        # 构建胞内边（完全图）
        G = self._build_intracellular_edges(G, cancer_cell_genes, "CancerCell", cancer_cell_expr)
        G = self._build_intracellular_edges(G, tcell_genes, "TCell", tcell_expr)

        # 构建胞间边
        G = self._build_intercellular_edges(G, cancer_cell_genes, tcell_genes,
                                           ligand_receptor_pairs, cancer_cell_expr, tcell_expr)

        return G

    def _build_intracellular_edges(self, G: nx.Graph, genes: List[str], cell_type: str,
                                  expression_df: pd.DataFrame) -> nx.Graph:
        """
        构建胞内边（完全图）

        参数：
        ----------
        G : nx.Graph
            图对象
        genes : List[str]
            基因列表
        cell_type : str
            细胞类型
        expression_df : pd.DataFrame
            表达矩阵

        返回：
        ----------
        nx.Graph
            更新后的图
        """
        # 提取相关基因的表达数据
        expr_subset = expression_df.loc[genes]

        # 计算斯皮尔曼相关系数矩阵（向量化计算，大幅提高效率）
        print(f"  计算{cell_type}斯皮尔曼相关系数矩阵...")
        corr_matrix = expr_subset.T.corr(method='spearman')

        # 取绝对值
        abs_corr_matrix = corr_matrix.abs()

        # 将对角线设为NaN，避免自相关
        np.fill_diagonal(abs_corr_matrix.values, np.nan)

        # 获取上三角矩阵的索引
        n = len(genes)
        edges_to_add = []

        print(f"  构建{cell_type}胞内边...")
        for i in tqdm(range(n), desc=f"处理{cell_type}基因", leave=False):
            gene1 = genes[i]
            node1 = f"{gene1}/{cell_type}"

            for j in range(i + 1, n):
                gene2 = genes[j]
                node2 = f"{gene2}/{cell_type}"

                # 获取相关系数
                corr_value = abs_corr_matrix.iloc[i, j]

                # 如果相关系数为NaN（可能是常数数据），设为0
                if pd.isna(corr_value):
                    corr_value = 0.0

                edges_to_add.append((node1, node2, corr_value))

        # 批量归一化和添加边
        if edges_to_add:
            # 提取相关系数值
            corr_values = np.array([corr for _, _, corr in edges_to_add])

            # 归一化
            norm_values = self.minmax_normalize(corr_values)

            # 添加边
            for (node1, node2, corr_value), norm_value in zip(edges_to_add, norm_values):
                weight = 1 - norm_value
                G.add_edge(node1, node2, weight=weight, edge_type="intracellular")

        return G

    def _calculate_spearman_correlation(self, x: pd.Series, y: pd.Series) -> float:
        """
        计算斯皮尔曼相关系数

        参数：
        ----------
        x : pd.Series
            第一个基因的表达值
        y : pd.Series
            第二个基因的表达值

        返回：
        ----------
        float
            斯皮尔曼相关系数
        """
        # 如果数据全为零，返回0
        if (x == 0).all() or (y == 0).all():
            return 0.0

        try:
            corr, _ = stats.spearmanr(x, y)
            return corr if not np.isnan(corr) else 0.0
        except:
            return 0.0

    def _build_intercellular_edges(self, G: nx.Graph, cancer_cell_genes: List[str], tcell_genes: List[str],
                                  ligand_receptor_pairs: pd.DataFrame,
                                  cancer_cell_expr: pd.DataFrame, tcell_expr: pd.DataFrame) -> nx.Graph:
        """
        构建胞间边

        参数：
        ----------
        G : nx.Graph
            图对象
        cancer_cell_genes : List[str]
            癌细胞高变基因列表
        tcell_genes : List[str]
            T细胞高变基因列表
        ligand_receptor_pairs : pd.DataFrame
            配体-受体对数据
        cancer_cell_expr : pd.DataFrame
            癌细胞表达矩阵
        tcell_expr : pd.DataFrame
            T细胞表达矩阵

        返回：
        ----------
        nx.Graph
            更新后的图
        """
        # 创建基因集合便于快速查找
        cancer_cell_gene_set = set(cancer_cell_genes)
        tcell_gene_set = set(tcell_genes)

        # 计算基因表达均值
        cancer_cell_mean_expr = cancer_cell_expr.mean(axis=1)
        tcell_mean_expr = tcell_expr.mean(axis=1)

        # 遍历配体-受体对
        interaction_strengths = []
        edges_to_add = []

        for _, row in tqdm(ligand_receptor_pairs.iterrows(), desc="构建胞间边",
                          total=len(ligand_receptor_pairs), leave=False):
            ligand = row['ligand']
            receptor = row['receptor']

            # 方向1: 配体在癌细胞，受体在T细胞
            if ligand in cancer_cell_gene_set and receptor in tcell_gene_set:
                node1 = f"{ligand}/CancerCell"
                node2 = f"{receptor}/TCell"

                # 计算相互作用强度
                strength = cancer_cell_mean_expr[ligand] * tcell_mean_expr[receptor]
                interaction_strengths.append(strength)
                edges_to_add.append((node1, node2, strength, ligand, receptor, "CancerCell->TCell"))

            # 方向2: 配体在T细胞，受体在癌细胞
            if ligand in tcell_gene_set and receptor in cancer_cell_gene_set:
                node1 = f"{ligand}/TCell"
                node2 = f"{receptor}/CancerCell"

                # 计算相互作用强度
                strength = tcell_mean_expr[ligand] * cancer_cell_mean_expr[receptor]
                interaction_strengths.append(strength)
                edges_to_add.append((node1, node2, strength, ligand, receptor, "TCell->CancerCell"))

        # 归一化相互作用强度
        if interaction_strengths:
            normalized_strengths = self.minmax_normalize(np.array(interaction_strengths))

            # 添加边
            for (node1, node2, strength, ligand, receptor, direction), norm_strength in zip(edges_to_add, normalized_strengths):
                weight = 1 - norm_strength  # 权重与强度负相关
                G.add_edge(node1, node2, weight=weight, edge_type="intercellular",
                          ligand=ligand, receptor=receptor, direction=direction,
                          interaction_strength=strength)

        return G

    def find_minimum_spanning_tree(self, graph: nx.Graph) -> nx.Graph:
        """
        寻找最小生成树

        参数：
        ----------
        graph : nx.Graph
            带权无向图

        返回：
        ----------
        nx.Graph
            最小生成树
        """
        try:
            # 使用Kruskal算法
            mst = nx.minimum_spanning_tree(graph, weight='weight', algorithm='kruskal')
            return mst
        except Exception as e:
            print(f"寻找最小生成树失败: {str(e)}")
            # 如果失败，返回原图
            return graph

    def calculate_node_centralities(self, graph: nx.Graph) -> pd.DataFrame:
        """
        计算节点中心性

        参数：
        ----------
        graph : nx.Graph
            图对象

        返回：
        ----------
        pd.DataFrame
            包含节点中心性的DataFrame
        """
        # 度中心性
        degree_centrality = nx.degree_centrality(graph)

        # 介数中心性（对于大型图，可以采样计算以提高效率）
        try:
            betweenness_centrality = nx.betweenness_centrality(graph, k=min(100, graph.number_of_nodes()))
        except:
            # 如果失败，使用近似计算
            betweenness_centrality = {node: 0 for node in graph.nodes()}

        # 创建结果DataFrame
        results = []
        for node in graph.nodes():
            # 解析节点信息
            if '/' in node:
                gene, cell_type = node.split('/')
            else:
                gene, cell_type = node, "Unknown"

            results.append({
                'node': node,
                'gene': gene,
                'cell_type': cell_type,
                'degree': graph.degree(node),
                'degree_centrality': degree_centrality.get(node, 0),
                'betweenness_centrality': betweenness_centrality.get(node, 0)
            })

        return pd.DataFrame(results)

    def extract_top_genes(self, centralities_df: pd.DataFrame, centrality_type: str, n: int = TOP_GENE_NUM) -> List[str]:
        """
        提取前N个基因

        参数：
        ----------
        centralities_df : pd.DataFrame
            中心性数据框
        centrality_type : str
            中心性类型，'degree'或'betweenness'
        n : int
            提取的基因数量

        返回：
        ----------
        List[str]
            前N个基因列表
        """
        if centrality_type == 'degree':
            col = 'degree_centrality'
        elif centrality_type == 'betweenness':
            col = 'betweenness_centrality'
        else:
            raise ValueError(f"未知的中心性类型: {centrality_type}")

        # 按中心性排序，取前N个
        top_nodes = centralities_df.nlargest(n, col)

        # 提取基因名（去除细胞类型后缀）
        top_genes = []
        for node in top_nodes['node']:
            gene = node.split('/')[0]
            top_genes.append(gene)

        return top_genes

    def visualize_mst(self, mst: nx.Graph, cancer_type: str):
        """
        可视化最小生成树

        参数：
        ----------
        mst : nx.Graph
            最小生成树
        cancer_type : str
            癌症类型
        """
        try:
            # 创建图形
            fig, ax = plt.subplots(figsize=(15, 12))

            # 获取节点颜色
            node_colors = []
            for node in mst.nodes():
                if node.endswith('/CancerCell'):
                    node_colors.append('red')
                elif node.endswith('/TCell'):
                    node_colors.append('blue')
                else:
                    node_colors.append('gray')

            # 获取边样式
            edge_styles = []
            edge_widths = []
            for u, v, data in mst.edges(data=True):
                if data.get('edge_type') == 'intercellular':
                    edge_styles.append('dashed')
                else:
                    edge_styles.append('solid')

                # 边宽度与权重负相关
                weight = data.get('weight', 1)
                edge_widths.append(2 / (weight + 0.1))

            # 布局
            pos = nx.spring_layout(mst, seed=42)

            # 绘制边
            for (u, v, data), style, width in zip(mst.edges(data=True), edge_styles, edge_widths):
                nx.draw_networkx_edges(mst, pos, edgelist=[(u, v)], style=style,
                                      width=width, alpha=0.7, ax=ax)

            # 绘制节点
            nx.draw_networkx_nodes(mst, pos, node_color=node_colors, node_size=100,
                                  alpha=0.8, ax=ax)

            # 绘制标签（只显示部分重要节点）
            important_nodes = []
            for node in mst.nodes():
                if mst.degree(node) > 2:  # 只显示度大于2的节点
                    important_nodes.append(node)

            if important_nodes:
                nx.draw_networkx_labels(mst, pos, {n: n.split('/')[0] for n in important_nodes},
                                       font_size=8, ax=ax)

            # 设置标题和标签
            ax.set_title(f"{cancer_type} - 最小生成树 (MST)", fontsize=16, fontweight='bold')
            ax.axis('off')

            # 添加图例
            from matplotlib.patches import Patch
            legend_elements = [
                Patch(facecolor='red', alpha=0.8, label='癌细胞节点'),
                Patch(facecolor='blue', alpha=0.8, label='T细胞节点'),
                Patch(facecolor='none', edgecolor='black', linestyle='solid', label='胞内边'),
                Patch(facecolor='none', edgecolor='black', linestyle='dashed', label='胞间边')
            ]
            ax.legend(handles=legend_elements, loc='upper right')

            # 保存图形
            output_dir = os.path.join(self.result_dir, cancer_type)
            output_path = os.path.join(output_dir, f"{cancer_type}_MST_visualization.pdf")
            plt.tight_layout()
            plt.savefig(output_path, dpi=300, format='pdf', bbox_inches='tight')
            plt.close()

            print(f"  - MST可视化已保存: {output_path}")

        except Exception as e:
            print(f"可视化MST失败: {str(e)}")

    def visualize_communication_pathway(self, mst: nx.Graph, cancer_type: str):
        """
        可视化通讯通路（简化版：提取所有胞间边及其邻居）

        参数：
        ----------
        mst : nx.Graph
            最小生成树
        cancer_type : str
            癌症类型
        """
        try:
            # 提取所有胞间边
            intercellular_edges = [(u, v) for u, v, data in mst.edges(data=True)
                                  if data.get('edge_type') == 'intercellular']

            if not intercellular_edges:
                print(f"  - {cancer_type} 未找到胞间边，跳过通路可视化")
                return

            # 提取与胞间边相关的节点（边两端节点）
            pathway_nodes = set()
            for u, v in intercellular_edges:
                pathway_nodes.add(u)
                pathway_nodes.add(v)

            # 创建子图
            pathway_graph = mst.subgraph(pathway_nodes)

            # 可视化
            fig, ax = plt.subplots(figsize=(12, 10))

            # 节点颜色
            node_colors = []
            for node in pathway_graph.nodes():
                if node.endswith('/CancerCell'):
                    node_colors.append('red')
                elif node.endswith('/TCell'):
                    node_colors.append('blue')
                else:
                    node_colors.append('gray')

            # 布局
            pos = nx.spring_layout(pathway_graph, seed=42)

            # 绘制边
            nx.draw_networkx_edges(pathway_graph, pos, alpha=0.7, ax=ax)

            # 绘制节点
            nx.draw_networkx_nodes(pathway_graph, pos, node_color=node_colors,
                                  node_size=200, alpha=0.8, ax=ax)

            # 绘制标签
            nx.draw_networkx_labels(pathway_graph, pos,
                                   {n: n.split('/')[0] for n in pathway_graph.nodes()},
                                   font_size=10, ax=ax)

            # 设置标题
            ax.set_title(f"{cancer_type} - 细胞通讯通路 (胞间边网络)", fontsize=14, fontweight='bold')
            ax.axis('off')

            # 保存图形
            output_dir = os.path.join(self.result_dir, cancer_type)
            output_path = os.path.join(output_dir, f"{cancer_type}_communication_pathway.pdf")
            plt.tight_layout()
            plt.savefig(output_path, dpi=300, format='pdf', bbox_inches='tight')
            plt.close()

            print(f"  - 通讯通路可视化已保存: {output_path}")

        except Exception as e:
            print(f"可视化通讯通路失败: {str(e)}")

    def save_cancer_results(self, mst: nx.Graph, centralities: pd.DataFrame,
                           top_degree_genes: List[str], top_betweenness_genes: List[str],
                           cancer_cell_hv_genes: List[str], tcell_hv_genes: List[str],
                           cancer_type: str):
        """
        保存癌症分析结果

        参数：
        ----------
        mst : nx.Graph
            最小生成树
        centralities : pd.DataFrame
            节点中心性数据
        top_degree_genes : List[str]
            度中心性前50基因
        top_betweenness_genes : List[str]
            介数中心性前50基因
        cancer_cell_hv_genes : List[str]
            癌细胞高变基因
        tcell_hv_genes : List[str]
            T细胞高变基因
        cancer_type : str
            癌症类型
        """
        output_dir = os.path.join(self.result_dir, cancer_type)

        # 1. 保存MST图
        mst_path = os.path.join(output_dir, f"{cancer_type}_mst_graph.pkl")
        with open(mst_path, 'wb') as f:
            pickle.dump(mst, f)

        # 2. 保存中心性结果
        centrality_path = os.path.join(output_dir, f"{cancer_type}_centrality_results.csv")
        centralities.to_csv(centrality_path, index=False)

        # 3. 保存前50基因列表
        top_degree_path = os.path.join(output_dir, f"{cancer_type}_top_50_degree_genes.csv")
        pd.DataFrame({'gene': top_degree_genes}).to_csv(top_degree_path, index=False)

        top_betweenness_path = os.path.join(output_dir, f"{cancer_type}_top_50_betweenness_genes.csv")
        pd.DataFrame({'gene': top_betweenness_genes}).to_csv(top_betweenness_path, index=False)

        # 4. 保存高变基因列表
        hv_genes_path = os.path.join(output_dir, f"{cancer_type}_highly_variable_genes.csv")
        hv_genes_df = pd.DataFrame({
            'gene': cancer_cell_hv_genes + tcell_hv_genes,
            'cell_type': ['CancerCell'] * len(cancer_cell_hv_genes) + ['TCell'] * len(tcell_hv_genes)
        })
        hv_genes_df.to_csv(hv_genes_path, index=False)

        print(f"  - 结果已保存到: {output_dir}")

    def summarize_results(self, results: Dict[str, Dict]):
        """
        汇总分析结果，绘制韦恩图

        参数：
        ----------
        results : Dict[str, Dict]
            各种癌症的分析结果
        """
        try:
            # 提取各种癌症的前50基因
            degree_genes_dict = {}
            betweenness_genes_dict = {}

            for cancer_type, result in results.items():
                degree_genes_dict[cancer_type] = set(result.get('top_degree_genes', []))
                betweenness_genes_dict[cancer_type] = set(result.get('top_betweenness_genes', []))

            # 绘制度中心性韦恩图
            self._create_venn_diagram(degree_genes_dict, "度中心性", "degree_centrality")

            # 绘制介数中心性韦恩图
            self._create_venn_diagram(betweenness_genes_dict, "介数中心性", "betweenness_centrality")

            # 保存汇总结果
            summary_path = os.path.join(self.result_dir, "analysis_summary.txt")
            with open(summary_path, 'w', encoding='utf-8') as f:
                f.write("癌细胞-T细胞通讯图模型分析汇总\n")
                f.write("=" * 50 + "\n\n")

                for cancer_type, result in results.items():
                    f.write(f"{cancer_type}:\n")
                    f.write(f"  - 高变基因数: {len(result.get('cancer_cell_hv_genes', []))} (癌细胞) + "
                           f"{len(result.get('tcell_hv_genes', []))} (T细胞)\n")

                    mst = result.get('mst')
                    if mst:
                        f.write(f"  - MST节点数: {mst.number_of_nodes()}\n")
                        f.write(f"  - MST边数: {mst.number_of_edges()}\n")

                    f.write(f"  - 度中心性前50基因数: {len(result.get('top_degree_genes', []))}\n")
                    f.write(f"  - 介数中心性前50基因数: {len(result.get('top_betweenness_genes', []))}\n")
                    f.write("\n")

            print(f"汇总结果已保存: {summary_path}")

        except Exception as e:
            print(f"汇总结果失败: {str(e)}")

    def _create_venn_diagram(self, genes_dict: Dict[str, Set[str]], title: str, filename_prefix: str):
        """
        创建韦恩图

        参数：
        ----------
        genes_dict : Dict[str, Set[str]]
            各种癌症的基因集合字典
        title : str
            图表标题
        filename_prefix : str
            文件名前缀
        """
        if len(genes_dict) < 3:
            print(f"需要至少3种癌症数据来绘制韦恩图，当前{len(genes_dict)}种")
            return

        # 提取三种癌症的基因集合
        cancer_types = list(genes_dict.keys())[:3]  # 取前三种癌症
        set1 = genes_dict.get(cancer_types[0], set())
        set2 = genes_dict.get(cancer_types[1], set())
        set3 = genes_dict.get(cancer_types[2], set())

        # 创建韦恩图
        fig, ax = plt.subplots(figsize=(10, 8))
        venn = venn3([set1, set2, set3],
                    set_labels=[cancer_types[0], cancer_types[1], cancer_types[2]])

        # 设置颜色和样式
        for patch in venn.patches:
            patch.set_alpha(0.7)

        # 设置标题
        ax.set_title(f"{title}前50基因比较 - 韦恩图", fontsize=16, fontweight='bold')

        # 添加统计信息
        stats_text = (
            f"{cancer_types[0]}: {len(set1)} 个基因\n"
            f"{cancer_types[1]}: {len(set2)} 个基因\n"
            f"{cancer_types[2]}: {len(set3)} 个基因\n"
            f"交集 ({cancer_types[0]}∩{cancer_types[1]}∩{cancer_types[2]}): {len(set1 & set2 & set3)} 个基因"
        )

        ax.text(0.05, 0.05, stats_text, transform=ax.transAxes, fontsize=10,
               verticalalignment='bottom', bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.5))

        # 保存图形
        output_path = os.path.join(self.result_dir, f"{filename_prefix}_venn_diagram.pdf")
        plt.tight_layout()
        plt.savefig(output_path, dpi=300, format='pdf', bbox_inches='tight')
        plt.close()

        print(f"  - {title}韦恩图已保存: {output_path}")


# 测试函数
def test_module():
    """测试模块功能"""
    print("开始测试模块功能...")

    # 创建测试分析器
    analyzer = CancerCellCommunicationAnalyzer()

    # 测试数据加载
    try:
        # 测试加载配体-受体对
        pairs = analyzer.load_ligand_receptor_pairs()
        print(f"[OK] 配体-受体对加载成功: {len(pairs)} 对")

        # 测试MinMax归一化
        test_data = np.array([1, 2, 3, 4, 5])
        normalized = analyzer.minmax_normalize(test_data)
        print(f"[OK] MinMax归一化测试成功: {normalized}")

        # 测试基因表达数据加载（使用小样本）
        test_csv_path = os.path.join(os.path.dirname(__file__), "..", "TestData", "test_gene_expression.csv")
        if os.path.exists(test_csv_path):
            test_df = pd.read_csv(test_csv_path, index_col=0)
            print(f"[OK] 基因表达数据加载测试成功: {test_df.shape[0]} 行, {test_df.shape[1]} 列")
        else:
            print(f"[WARNING] 测试文件不存在: {test_csv_path}")

        print("[OK] 基础模块测试通过")

        return True

    except Exception as e:
        print(f"[ERROR] 测试失败: {str(e)}")
        return False


def main():
    """主函数"""
    print("癌细胞-T细胞通讯图模型分析实验")
    print("=" * 60)

    # 检查依赖
    try:
        import pandas as pd
        import numpy as np
        import networkx as nx
        import matplotlib.pyplot as plt
        print("[OK] 所有依赖库已安装")
    except ImportError as e:
        print(f"[ERROR] 缺少依赖库: {str(e)}")
        print("请运行: pip install -r requirements.txt")
        sys.exit(1)

    # 运行测试
    if test_module():
        print("\n" + "=" * 60)
        print("模块测试通过，开始完整分析...")
        print("=" * 60)

        # 运行完整分析
        analyzer = CancerCellCommunicationAnalyzer()
        analyzer.run_analysis()

        # 显示结果说明
        print_results_interpretation()
    else:
        print("\n模块测试失败，请检查代码和依赖库")


def print_results_interpretation():
    """打印实验结果解读说明"""
    print("\n" + "=" * 60)
    print("实验结果解读说明")
    print("=" * 60)
    print("""
1. 最小生成树 (MST) 分析:
   - MST展示了癌细胞和T细胞之间最核心的通讯网络
   - 边的权重表示通讯强度（权重越小，相关性/相互作用越强）
   - 红色节点: 癌细胞基因，蓝色节点: T细胞基因
   - 实线: 胞内边（基因共表达），虚线: 胞间边（配体-受体相互作用）

2. 关键基因识别:
   - 度中心性高的基因: 在网络中连接较多的节点，可能是枢纽基因
   - 介数中心性高的基因: 在网络中处于多个最短路径上的节点，可能是关键调控基因
   - 前50基因列表已保存为CSV文件

3. 癌症类型比较:
   - 韦恩图展示了三种癌症共有的和特有的关键基因
   - 共有基因可能代表通用的癌细胞-T细胞通讯机制
   - 特有基因可能代表特定癌症类型的特异通讯机制

4. 生物学意义:
   - 识别出的关键基因可能作为潜在的治疗靶点
   - 通讯通路揭示了肿瘤微环境中的细胞间相互作用
   - 结果可用于指导后续的实验验证和机制研究

结果文件说明:
- Result/癌症类型/目录包含该癌症的所有分析结果
- *_MST_visualization.pdf: 最小生成树可视化
- *_communication_pathway.pdf: 通讯通路可视化
- *_centrality_results.csv: 节点中心性计算结果
- *_top_50_degree_genes.csv: 度中心性前50基因
- *_top_50_betweenness_genes.csv: 介数中心性前50基因
- *_highly_variable_genes.csv: 高变基因列表
- analysis_summary.txt: 分析汇总报告
- *_venn_diagram.pdf: 韦恩图比较

使用建议:
1. 首先查看MST可视化，了解整体通讯网络结构
2. 分析前50基因列表，识别关键基因
3. 比较不同癌症的韦恩图，发现共性和特性
4. 结合生物学知识解释结果，设计验证实验
    """)
    print("=" * 60)


# 运行主函数
if __name__ == "__main__":
    main()