#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
癌细胞-T细胞通讯图模型分析测试脚本
测试basic.py中的各个模块功能
"""

import sys
import os
import tempfile
import shutil

# 添加当前目录到路径
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

try:
    import pandas as pd
    import numpy as np
    import networkx as nx
    print("✓ 基础依赖库已安装")
except ImportError as e:
    print(f"✗ 缺少依赖库: {e}")
    print("请运行: pip install -r requirements.txt")
    sys.exit(1)

# 导入分析器类
try:
    from InputData.basic import CancerCellCommunicationAnalyzer
    print("✓ 成功导入分析器类")
except ImportError as e:
    print(f"✗ 导入分析器类失败: {e}")
    sys.exit(1)


def test_minmax_normalize():
    """测试MinMax归一化函数"""
    print("\n1. 测试MinMax归一化函数...")
    analyzer = CancerCellCommunicationAnalyzer()

    # 测试数据
    test_data = np.array([1, 2, 3, 4, 5])
    result = analyzer.minmax_normalize(test_data)
    expected = np.array([0.0, 0.25, 0.5, 0.75, 1.0])

    if np.allclose(result, expected):
        print("  ✓ MinMax归一化测试通过")
        return True
    else:
        print(f"  ✗ MinMax归一化测试失败: 得到 {result}, 期望 {expected}")
        return False


def test_highly_variable_genes():
    """测试高变基因筛选函数"""
    print("\n2. 测试高变基因筛选函数...")
    analyzer = CancerCellCommunicationAnalyzer()

    # 创建测试数据
    np.random.seed(42)
    n_genes = 100
    n_cells = 50

    # 创建一些高方差基因和一些低方差基因
    data = np.zeros((n_genes, n_cells))
    for i in range(n_genes):
        if i < 10:  # 前10个基因方差高
            data[i] = np.random.normal(i * 10, 5, n_cells)
        else:  # 其他基因方差低
            data[i] = np.random.normal(0, 0.1, n_cells)

    genes = [f"Gene_{i}" for i in range(n_genes)]
    df = pd.DataFrame(data, index=genes)

    # 测试筛选
    n_select = 10
    selected_genes = analyzer.select_highly_variable_genes(df, n_genes=n_select)

    # 检查是否筛选了正确数量的基因
    if len(selected_genes) == n_select:
        print(f"  ✓ 成功筛选 {n_select} 个高变基因")

        # 检查是否确实选择了方差最高的基因
        variances = df.var(axis=1)
        top_variances = variances.nlargest(n_select).index.tolist()

        if set(selected_genes) == set(top_variances):
            print("  ✓ 筛选的基因与方差最高的基因一致")
            return True
        else:
            print("  ✗ 筛选的基因与方差最高的基因不一致")
            return False
    else:
        print(f"  ✗ 筛选基因数量错误: 得到 {len(selected_genes)}, 期望 {n_select}")
        return False


def test_spearman_correlation():
    """测试斯皮尔曼相关系数计算"""
    print("\n3. 测试斯皮尔曼相关系数计算...")
    analyzer = CancerCellCommunicationAnalyzer()

    # 创建测试数据
    np.random.seed(42)
    n = 100

    # 完全正相关
    x = pd.Series(np.arange(n))
    y = pd.Series(np.arange(n) * 2 + 1)
    corr1 = analyzer._calculate_spearman_correlation(x, y)

    # 完全负相关
    y2 = pd.Series(np.arange(n, 0, -1))
    corr2 = analyzer._calculate_spearman_correlation(x, y2)

    # 随机数据
    y3 = pd.Series(np.random.randn(n))
    corr3 = analyzer._calculate_spearman_correlation(x, y3)

    print(f"  ✓ 完全正相关: {corr1:.4f} (应接近1)")
    print(f"  ✓ 完全负相关: {corr2:.4f} (应接近-1)")
    print(f"  ✓ 随机相关: {corr3:.4f} (应接近0)")

    # 检查结果是否合理
    if abs(corr1 - 1.0) < 0.01 and abs(corr2 + 1.0) < 0.01 and abs(corr3) < 0.5:
        print("  ✓ 斯皮尔曼相关系数计算测试通过")
        return True
    else:
        print("  ✗ 斯皮尔曼相关系数计算测试失败")
        return False


def test_graph_building():
    """测试图构建功能"""
    print("\n4. 测试图构建功能...")
    analyzer = CancerCellCommunicationAnalyzer()

    # 创建小规模测试数据
    cancer_genes = ["Gene_A", "Gene_B", "Gene_C"]
    tcell_genes = ["Gene_D", "Gene_E"]

    # 创建表达矩阵
    np.random.seed(42)
    cancer_expr = pd.DataFrame(
        np.random.randn(len(cancer_genes), 5),
        index=cancer_genes
    )
    tcell_expr = pd.DataFrame(
        np.random.randn(len(tcell_genes), 5),
        index=tcell_genes
    )

    # 创建配体-受体对
    ligand_receptor = pd.DataFrame({
        'ligand': ['Gene_A', 'Gene_D'],
        'receptor': ['Gene_D', 'Gene_A']
    })

    try:
        # 构建图
        graph = analyzer.build_communication_graph(
            cancer_genes, tcell_genes, ligand_receptor,
            cancer_expr, tcell_expr
        )

        print(f"  ✓ 成功构建图: {graph.number_of_nodes()} 节点, {graph.number_of_edges()} 边")

        # 检查节点
        expected_nodes = {
            'Gene_A/CancerCell', 'Gene_B/CancerCell', 'Gene_C/CancerCell',
            'Gene_D/TCell', 'Gene_E/TCell'
        }
        actual_nodes = set(graph.nodes())

        if actual_nodes == expected_nodes:
            print("  ✓ 所有节点正确添加")
        else:
            print(f"  ✗ 节点不正确: 得到 {actual_nodes}, 期望 {expected_nodes}")
            return False

        # 检查边类型
        intracellular_edges = [(u, v) for u, v, data in graph.edges(data=True)
                              if data.get('edge_type') == 'intracellular']
        intercellular_edges = [(u, v) for u, v, data in graph.edges(data=True)
                              if data.get('edge_type') == 'intercellular']

        print(f"  ✓ 胞内边: {len(intracellular_edges)} 条")
        print(f"  ✓ 胞间边: {len(intercellular_edges)} 条")

        # 检查权重
        for u, v, data in graph.edges(data=True):
            if 'weight' not in data:
                print(f"  ✗ 边 {u}-{v} 缺少权重")
                return False

        print("  ✓ 所有边都有权重")
        return True

    except Exception as e:
        print(f"  ✗ 图构建测试失败: {e}")
        import traceback
        traceback.print_exc()
        return False


def test_mst_finding():
    """测试最小生成树查找"""
    print("\n5. 测试最小生成树查找...")
    analyzer = CancerCellCommunicationAnalyzer()

    # 创建简单图
    G = nx.Graph()
    G.add_edge('A', 'B', weight=1.0)
    G.add_edge('B', 'C', weight=2.0)
    G.add_edge('A', 'C', weight=3.0)
    G.add_edge('C', 'D', weight=1.5)
    G.add_edge('B', 'D', weight=2.5)

    try:
        mst = analyzer.find_minimum_spanning_tree(G)

        print(f"  ✓ 成功找到MST: {mst.number_of_nodes()} 节点, {mst.number_of_edges()} 边")

        # 检查MST属性
        if mst.number_of_edges() == mst.number_of_nodes() - 1:
            print("  ✓ MST边数正确 (n-1)")
        else:
            print(f"  ✗ MST边数不正确: 得到 {mst.number_of_edges()}, 期望 {mst.number_of_nodes() - 1}")
            return False

        # 计算总权重
        total_weight = sum(data['weight'] for _, _, data in mst.edges(data=True))
        print(f"  ✓ MST总权重: {total_weight:.4f}")

        return True

    except Exception as e:
        print(f"  ✗ MST查找测试失败: {e}")
        return False


def test_centrality_calculation():
    """测试中心性计算"""
    print("\n6. 测试中心性计算...")
    analyzer = CancerCellCommunicationAnalyzer()

    # 创建星型图
    G = nx.Graph()
    center = 'Center'
    G.add_node(center, cell_type='CancerCell', gene='Center')

    for i in range(5):
        node = f'Node_{i}'
        G.add_node(node, cell_type='TCell', gene=f'Gene_{i}')
        G.add_edge(center, node, weight=1.0)

    try:
        centralities = analyzer.calculate_node_centralities(G)

        print(f"  ✓ 成功计算中心性: {len(centralities)} 个节点")

        # 检查列
        expected_cols = ['node', 'gene', 'cell_type', 'degree', 'degree_centrality', 'betweenness_centrality']
        missing_cols = [col for col in expected_cols if col not in centralities.columns]

        if not missing_cols:
            print("  ✓ 所有必需的列都存在")
        else:
            print(f"  ✗ 缺少列: {missing_cols}")
            return False

        # 检查中心节点是否有最高的度中心性
        center_row = centralities[centralities['node'] == center]
        if not center_row.empty:
            center_degree = center_row.iloc[0]['degree_centrality']
            max_degree = centralities['degree_centrality'].max()

            if abs(center_degree - max_degree) < 0.001:
                print("  ✓ 中心节点有最高的度中心性")
            else:
                print(f"  ✗ 中心节点度中心性不正确: {center_degree}, 最大值: {max_degree}")
                return False
        else:
            print("  ✗ 未找到中心节点")
            return False

        return True

    except Exception as e:
        print(f"  ✗ 中心性计算测试失败: {e}")
        return False


def test_top_genes_extraction():
    """测试前N基因提取"""
    print("\n7. 测试前N基因提取...")
    analyzer = CancerCellCommunicationAnalyzer()

    # 创建测试数据
    data = []
    for i in range(100):
        data.append({
            'node': f'Gene_{i}/CancerCell',
            'gene': f'Gene_{i}',
            'cell_type': 'CancerCell',
            'degree': i % 10 + 1,
            'degree_centrality': i / 100.0,  # 递增的度中心性
            'betweenness_centrality': (100 - i) / 100.0  # 递减的介数中心性
        })

    centralities_df = pd.DataFrame(data)

    try:
        # 测试度中心性
        top_degree = analyzer.extract_top_genes(centralities_df, 'degree', n=10)
        print(f"  ✓ 成功提取度中心性前10基因: {len(top_degree)} 个")

        # 检查是否正确提取了度中心性最高的基因
        expected_top_degree = centralities_df.nlargest(10, 'degree_centrality')['gene'].tolist()
        if top_degree == expected_top_degree:
            print("  ✓ 度中心性前10基因正确")
        else:
            print(f"  ✗ 度中心性前10基因不正确")
            print(f"     得到: {top_degree}")
            print(f"     期望: {expected_top_degree}")
            return False

        # 测试介数中心性
        top_betweenness = analyzer.extract_top_genes(centralities_df, 'betweenness', n=10)
        print(f"  ✓ 成功提取介数中心性前10基因: {len(top_betweenness)} 个")

        expected_top_betweenness = centralities_df.nlargest(10, 'betweenness_centrality')['gene'].tolist()
        if top_betweenness == expected_top_betweenness:
            print("  ✓ 介数中心性前10基因正确")
            return True
        else:
            print(f"  ✗ 介数中心性前10基因不正确")
            return False

    except Exception as e:
        print(f"  ✗ 前N基因提取测试失败: {e}")
        return False


def run_all_tests():
    """运行所有测试"""
    print("=" * 60)
    print("开始运行癌细胞-T细胞通讯分析测试")
    print("=" * 60)

    test_results = []

    # 运行各个测试
    test_results.append(test_minmax_normalize())
    test_results.append(test_highly_variable_genes())
    test_results.append(test_spearman_correlation())
    test_results.append(test_graph_building())
    test_results.append(test_mst_finding())
    test_results.append(test_centrality_calculation())
    test_results.append(test_top_genes_extraction())

    # 统计结果
    passed = sum(test_results)
    total = len(test_results)

    print("\n" + "=" * 60)
    print(f"测试完成: {passed}/{total} 通过")
    print("=" * 60)

    if passed == total:
        print("✓ 所有测试通过！")
        return True
    else:
        print("✗ 部分测试失败，请检查代码")
        return False


if __name__ == "__main__":
    success = run_all_tests()
    sys.exit(0 if success else 1)