from pathlib import Path

import pandas as pd
import pytest

from utils import (
    apply_intercellular_weights,
    apply_minmax_weights,
    build_intercellular_edges,
    build_composite_graph,
    compute_gene_mean_expression,
    compute_spearman_correlation_matrix,
    export_task4_results,
    export_task5_results,
    export_task6_results,
    export_task3_results,
    export_task1_2_results,
    filter_mst_intercellular_edges,
    extract_minimum_spanning_forest,
    extract_intracellular_edges,
    enrich_top_intercellular_edges,
    get_top_intercellular_edges,
    graph_to_edge_dataframe,
    load_expression_matrix,
    load_hvg_gene_list,
    load_ligand_receptor_table,
    load_saved_hvg_matrix,
    select_top_variable_genes,
    standardize_intercellular_edges,
    standardize_intracellular_edges,
    summarize_graph,
    write_task4_summary,
    write_task5_summary,
    write_task6_summary,
    plot_top_intercellular_bar,
    plot_top_intercellular_subgraph,
    write_task3_summary,
    write_summary,
)


def test_load_expression_matrix_uses_first_column_as_gene_index(tmp_path: Path) -> None:
    csv_path = tmp_path / "expr.csv"
    csv_path.write_text(
        ',cell_a,cell_b,cell_c\n'
        'Gene1,1,3,2\n'
        'Gene2,5,5,5\n',
        encoding="utf-8",
    )

    matrix = load_expression_matrix(csv_path)

    assert list(matrix.index) == ["Gene1", "Gene2"]
    assert list(matrix.columns) == ["cell_a", "cell_b", "cell_c"]
    assert matrix.loc["Gene1", "cell_b"] == 3


def test_load_ligand_receptor_table_assigns_expected_column_names(tmp_path: Path) -> None:
    txt_path = tmp_path / "lr.txt"
    txt_path.write_text("LIG1\tREC1\nLIG2\tREC2\n", encoding="utf-8")

    table = load_ligand_receptor_table(txt_path)

    assert list(table.columns) == ["ligand", "receptor"]
    assert table.iloc[1].to_dict() == {"ligand": "LIG2", "receptor": "REC2"}


def test_select_top_variable_genes_returns_sorted_variance_and_submatrix() -> None:
    matrix = pd.DataFrame(
        {
            "cell_1": [1, 5, 3],
            "cell_2": [9, 5, 4],
            "cell_3": [2, 5, 8],
        },
        index=["GeneA", "GeneB", "GeneC"],
    )

    all_variance_df, top_variance_df, hvg_matrix = select_top_variable_genes(matrix, top_n=2)

    assert all_variance_df["gene"].tolist() == ["GeneA", "GeneC", "GeneB"]
    assert top_variance_df["gene"].tolist() == ["GeneA", "GeneC"]
    assert hvg_matrix.index.tolist() == ["GeneA", "GeneC"]
    assert all_variance_df["variance"].is_monotonic_decreasing


def test_select_top_variable_genes_returns_all_genes_when_top_n_exceeds_rows() -> None:
    matrix = pd.DataFrame(
        {"cell_1": [1, 2], "cell_2": [3, 4]},
        index=["GeneA", "GeneB"],
    )

    all_variance_df, top_variance_df, hvg_matrix = select_top_variable_genes(matrix, top_n=1000)

    assert all_variance_df["gene"].tolist() == ["GeneA", "GeneB"]
    assert top_variance_df["gene"].tolist() == ["GeneA", "GeneB"]
    assert hvg_matrix.shape == (2, 2)


def test_load_expression_matrix_rejects_duplicate_gene_names(tmp_path: Path) -> None:
    csv_path = tmp_path / "duplicate.csv"
    csv_path.write_text(
        ',cell_a,cell_b\n'
        'Gene1,1,2\n'
        'Gene1,3,4\n',
        encoding="utf-8",
    )

    with pytest.raises(ValueError, match="Duplicate gene names"):
        load_expression_matrix(csv_path)


def test_write_summary_creates_human_readable_report(tmp_path: Path) -> None:
    summary_path = tmp_path / "summary.txt"
    write_summary(
        summary_path=summary_path,
        dataset_name="LungTumor",
        cancer_shape=(3, 2),
        tcell_shape=(4, 2),
        ligand_receptor_pairs=2,
        cancer_hvg_count=3,
        tcell_hvg_count=4,
    )

    content = summary_path.read_text(encoding="utf-8")

    assert "Dataset: LungTumor" in content
    assert "Cancer matrix shape: 3 x 2" in content
    assert "TCell HVG count: 4" in content


def test_export_task1_2_results_writes_expected_files(tmp_path: Path) -> None:
    top_variance_df = pd.DataFrame({"gene": ["GeneA", "GeneB"], "variance": [4.0, 1.0]})
    all_variance_df = pd.DataFrame(
        {"gene": ["GeneA", "GeneB", "GeneC"], "variance": [4.0, 1.0, 0.0]}
    )
    hvg_matrix = pd.DataFrame(
        {"cell_1": [1, 2], "cell_2": [3, 4]},
        index=["GeneA", "GeneB"],
    )

    export_task1_2_results(
        output_dir=tmp_path,
        cancer_all_variance_df=all_variance_df,
        tcell_all_variance_df=all_variance_df,
        cancer_top_variance_df=top_variance_df,
        tcell_top_variance_df=top_variance_df,
        cancer_hvg_matrix=hvg_matrix,
        tcell_hvg_matrix=hvg_matrix,
    )

    assert (tmp_path / "lung_cancer_top1000_genes.csv").exists()
    assert (tmp_path / "lung_tcell_top1000_genes.csv").exists()
    assert (tmp_path / "lung_cancer_gene_variance.csv").exists()
    assert (tmp_path / "lung_tcell_gene_variance.csv").exists()
    assert (tmp_path / "lung_cancer_hvg_matrix.csv").exists()
    assert (tmp_path / "lung_tcell_hvg_matrix.csv").exists()


def test_run_task1_2_pipeline_creates_summary_and_outputs(tmp_path: Path) -> None:
    output_dir = tmp_path / "results"
    output_dir.mkdir()

    top_variance_df = pd.DataFrame({"gene": ["GeneA"], "variance": [1.0]})
    all_variance_df = pd.DataFrame({"gene": ["GeneA"], "variance": [1.0]})
    hvg_matrix = pd.DataFrame({"cell_1": [1]}, index=["GeneA"])

    export_task1_2_results(
        output_dir=output_dir,
        cancer_all_variance_df=all_variance_df,
        tcell_all_variance_df=all_variance_df,
        cancer_top_variance_df=top_variance_df,
        tcell_top_variance_df=top_variance_df,
        cancer_hvg_matrix=hvg_matrix,
        tcell_hvg_matrix=hvg_matrix,
    )
    write_summary(
        summary_path=output_dir / "summary.txt",
        dataset_name="LungTumor",
        cancer_shape=(1, 1),
        tcell_shape=(1, 1),
        ligand_receptor_pairs=1,
        cancer_hvg_count=1,
        tcell_hvg_count=1,
    )

    assert (output_dir / "summary.txt").exists()


def test_load_saved_hvg_matrix_restores_gene_index(tmp_path: Path) -> None:
    csv_path = tmp_path / "hvg.csv"
    csv_path.write_text(
        "gene,cell_1,cell_2\nGeneA,1,2\nGeneB,3,4\n",
        encoding="utf-8",
    )

    matrix = load_saved_hvg_matrix(csv_path)

    assert matrix.index.tolist() == ["GeneA", "GeneB"]
    assert matrix.columns.tolist() == ["cell_1", "cell_2"]


def test_compute_spearman_correlation_matrix_returns_gene_by_gene_matrix() -> None:
    matrix = pd.DataFrame(
        {
            "cell_1": [1, 2, 3],
            "cell_2": [2, 3, 1],
            "cell_3": [3, 1, 2],
        },
        index=["GeneA", "GeneB", "GeneC"],
    )

    correlation_df = compute_spearman_correlation_matrix(matrix)

    assert correlation_df.shape == (3, 3)
    assert correlation_df.index.tolist() == ["GeneA", "GeneB", "GeneC"]
    assert correlation_df.columns.tolist() == ["GeneA", "GeneB", "GeneC"]


def test_extract_intracellular_edges_keeps_unique_pairs_and_filters_nan() -> None:
    correlation_df = pd.DataFrame(
        [
            [1.0, 0.5, float("nan")],
            [0.5, 1.0, -0.25],
            [float("nan"), -0.25, 1.0],
        ],
        index=["GeneA", "GeneB", "GeneC"],
        columns=["GeneA", "GeneB", "GeneC"],
    )

    edges_df, nan_edge_count = extract_intracellular_edges(correlation_df)

    assert edges_df[["source", "target"]].values.tolist() == [
        ["GeneA", "GeneB"],
        ["GeneB", "GeneC"],
    ]
    assert edges_df["spearman"].tolist() == [0.5, -0.25]
    assert edges_df["spearman_abs"].tolist() == [0.5, 0.25]
    assert nan_edge_count == 1


def test_apply_minmax_weights_returns_zero_when_all_strengths_match() -> None:
    edges_df = pd.DataFrame(
        {
            "source": ["GeneA", "GeneA"],
            "target": ["GeneB", "GeneC"],
            "spearman": [0.7, -0.7],
            "spearman_abs": [0.7, 0.7],
        }
    )

    weighted_df, min_abs, max_abs = apply_minmax_weights(edges_df)

    assert weighted_df["weight"].tolist() == [0.0, 0.0]
    assert min_abs == 0.7
    assert max_abs == 0.7


def test_apply_minmax_weights_maps_stronger_edges_to_lower_weights() -> None:
    edges_df = pd.DataFrame(
        {
            "source": ["GeneA", "GeneA", "GeneB"],
            "target": ["GeneB", "GeneC", "GeneC"],
            "spearman": [0.9, 0.3, -0.6],
            "spearman_abs": [0.9, 0.3, 0.6],
        }
    )

    weighted_df, _, _ = apply_minmax_weights(edges_df)

    assert weighted_df.loc[weighted_df["target"] == "GeneB", "weight"].iloc[0] == 0.0
    assert weighted_df.loc[weighted_df["target"] == "GeneC", "weight"].iloc[0] == 1.0


def test_export_task3_results_writes_edge_files(tmp_path: Path) -> None:
    weighted_edges = pd.DataFrame(
        {
            "source": ["GeneA"],
            "target": ["GeneB"],
            "spearman": [0.5],
            "spearman_abs": [0.5],
            "weight": [0.0],
        }
    )

    export_task3_results(
        output_dir=tmp_path,
        cancer_edges_df=weighted_edges,
        tcell_edges_df=weighted_edges,
    )

    assert (tmp_path / "cancer_intracellular_edges.csv").exists()
    assert (tmp_path / "tcell_intracellular_edges.csv").exists()


def test_write_task3_summary_includes_edge_counts(tmp_path: Path) -> None:
    summary_path = tmp_path / "summary.txt"
    write_task3_summary(
        summary_path=summary_path,
        cancer_gene_count=3,
        tcell_gene_count=4,
        cancer_edge_count=2,
        tcell_edge_count=5,
        cancer_nan_edge_count=1,
        tcell_nan_edge_count=0,
        cancer_min_abs=0.2,
        cancer_max_abs=0.9,
        tcell_min_abs=0.1,
        tcell_max_abs=0.8,
    )

    content = summary_path.read_text(encoding="utf-8")

    assert "Cancer gene count: 3" in content
    assert "Cancer edge count: 2" in content
    assert "TCell abs rho range: 0.1 to 0.8" in content


def test_task3_helpers_compose_into_edge_outputs() -> None:
    matrix = pd.DataFrame(
        {
            "cell_1": [1, 2, 3],
            "cell_2": [2, 3, 1],
            "cell_3": [3, 1, 2],
        },
        index=["GeneA", "GeneB", "GeneC"],
    )

    correlation_df = compute_spearman_correlation_matrix(matrix)
    edges_df, nan_edge_count = extract_intracellular_edges(correlation_df)
    weighted_df, min_abs, max_abs = apply_minmax_weights(edges_df)

    assert nan_edge_count == 0
    assert len(weighted_df) == 3
    assert 0.0 <= min_abs <= max_abs <= 1.0


def test_load_hvg_gene_list_returns_gene_names(tmp_path: Path) -> None:
    csv_path = tmp_path / "genes.csv"
    csv_path.write_text(
        "gene,variance\nGeneA,3.0\nGeneB,2.0\n",
        encoding="utf-8",
    )

    genes = load_hvg_gene_list(csv_path)

    assert genes == {"GeneA", "GeneB"}


def test_load_hvg_gene_list_rejects_empty_file(tmp_path: Path) -> None:
    csv_path = tmp_path / "genes.csv"
    csv_path.write_text("gene,variance\n", encoding="utf-8")

    with pytest.raises(ValueError, match="HVG gene list is empty"):
        load_hvg_gene_list(csv_path)


def test_compute_gene_mean_expression_returns_series_by_gene() -> None:
    matrix = pd.DataFrame(
        {
            "cell_1": [1, 2],
            "cell_2": [3, 4],
        },
        index=["GeneA", "GeneB"],
    )

    mean_series = compute_gene_mean_expression(matrix)

    assert mean_series.to_dict() == {"GeneA": 2.0, "GeneB": 3.0}


def test_build_intercellular_edges_creates_bidirectional_matches() -> None:
    lr_df = pd.DataFrame(
        {
            "ligand": ["LigA", "LigT", "OtherLig"],
            "receptor": ["RecT", "RecC", "OtherRec"],
        }
    )
    cancer_hvg = {"LigA", "RecC"}
    tcell_hvg = {"LigT", "RecT"}
    cancer_means = pd.Series({"LigA": 2.0, "RecC": 5.0})
    tcell_means = pd.Series({"LigT": 3.0, "RecT": 7.0})

    cancer_to_t_df, t_to_cancer_df = build_intercellular_edges(
        lr_df=lr_df,
        cancer_hvg_genes=cancer_hvg,
        tcell_hvg_genes=tcell_hvg,
        cancer_gene_means=cancer_means,
        tcell_gene_means=tcell_means,
    )

    assert cancer_to_t_df[["ligand", "receptor"]].values.tolist() == [["LigA", "RecT"]]
    assert t_to_cancer_df[["ligand", "receptor"]].values.tolist() == [["LigT", "RecC"]]
    assert cancer_to_t_df["product"].iloc[0] == 14.0
    assert t_to_cancer_df["product"].iloc[0] == 15.0


def test_build_intercellular_edges_returns_empty_tables_when_no_hvg_match() -> None:
    lr_df = pd.DataFrame({"ligand": ["LigA"], "receptor": ["RecT"]})
    cancer_means = pd.Series({"LigA": 2.0})
    tcell_means = pd.Series({"RecT": 3.0})

    cancer_to_t_df, t_to_cancer_df = build_intercellular_edges(
        lr_df=lr_df,
        cancer_hvg_genes={"OtherGene"},
        tcell_hvg_genes={"AnotherGene"},
        cancer_gene_means=cancer_means,
        tcell_gene_means=tcell_means,
    )

    assert list(cancer_to_t_df.columns) == [
        "source",
        "target",
        "ligand",
        "receptor",
        "source_cell_type",
        "target_cell_type",
        "ligand_mean",
        "receptor_mean",
        "product",
    ]
    assert cancer_to_t_df.empty
    assert t_to_cancer_df.empty


def test_apply_intercellular_weights_uses_one_shared_pool() -> None:
    cancer_to_t_df = pd.DataFrame(
        {
            "source": ["LigA"],
            "target": ["RecT"],
            "ligand": ["LigA"],
            "receptor": ["RecT"],
            "source_cell_type": ["CancerCell"],
            "target_cell_type": ["TCell"],
            "ligand_mean": [2.0],
            "receptor_mean": [5.0],
            "product": [10.0],
        }
    )
    t_to_cancer_df = pd.DataFrame(
        {
            "source": ["LigT"],
            "target": ["RecC"],
            "ligand": ["LigT"],
            "receptor": ["RecC"],
            "source_cell_type": ["TCell"],
            "target_cell_type": ["CancerCell"],
            "ligand_mean": [1.0],
            "receptor_mean": [2.0],
            "product": [2.0],
        }
    )

    weighted_c_to_t_df, weighted_t_to_c_df, min_product, max_product = apply_intercellular_weights(
        cancer_to_t_df,
        t_to_cancer_df,
    )

    assert weighted_c_to_t_df["weight"].iloc[0] == 0.0
    assert weighted_t_to_c_df["weight"].iloc[0] == 1.0
    assert min_product == 2.0
    assert max_product == 10.0


def test_export_task4_results_writes_directional_files(tmp_path: Path) -> None:
    edge_df = pd.DataFrame(
        {
            "source": ["LigA"],
            "target": ["RecT"],
            "ligand": ["LigA"],
            "receptor": ["RecT"],
            "source_cell_type": ["CancerCell"],
            "target_cell_type": ["TCell"],
            "ligand_mean": [2.0],
            "receptor_mean": [5.0],
            "product": [10.0],
            "weight": [0.0],
        }
    )

    export_task4_results(
        output_dir=tmp_path,
        cancer_to_t_df=edge_df,
        t_to_cancer_df=edge_df,
    )

    assert (tmp_path / "cancer_to_t_intercellular_edges.csv").exists()
    assert (tmp_path / "t_to_cancer_intercellular_edges.csv").exists()


def test_write_task4_summary_includes_required_fields(tmp_path: Path) -> None:
    summary_path = tmp_path / "summary.txt"
    write_task4_summary(
        summary_path=summary_path,
        cancer_to_t_edge_count=2,
        t_to_cancer_edge_count=3,
        total_intercellular_edges=5,
        min_product=0.0,
        max_product=10.0,
    )

    content = summary_path.read_text(encoding="utf-8")

    assert "Cancer to T edge count: 2" in content
    assert "T to Cancer edge count: 3" in content
    assert "Intercellular product range: 0.0 to 10.0" in content


def test_task4_helpers_compose_into_weighted_directional_edges() -> None:
    lr_df = pd.DataFrame({"ligand": ["LigA", "LigT"], "receptor": ["RecT", "RecC"]})
    cancer_means = pd.Series({"LigA": 2.0, "RecC": 5.0})
    tcell_means = pd.Series({"LigT": 3.0, "RecT": 7.0})

    cancer_to_t_df, t_to_cancer_df = build_intercellular_edges(
        lr_df=lr_df,
        cancer_hvg_genes={"LigA", "RecC"},
        tcell_hvg_genes={"LigT", "RecT"},
        cancer_gene_means=cancer_means,
        tcell_gene_means=tcell_means,
    )
    weighted_c_to_t_df, weighted_t_to_c_df, min_product, max_product = apply_intercellular_weights(
        cancer_to_t_df,
        t_to_cancer_df,
    )

    assert len(weighted_c_to_t_df) == 1
    assert len(weighted_t_to_c_df) == 1
    assert min_product <= max_product


def test_standardize_intracellular_edges_adds_cell_suffixes() -> None:
    edges_df = pd.DataFrame(
        {
            "source": ["GeneA"],
            "target": ["GeneB"],
            "weight": [0.2],
        }
    )

    standardized_df = standardize_intracellular_edges(edges_df, cell_type="CancerCell")

    assert standardized_df["source"].iloc[0] == "GeneA/CancerCell"
    assert standardized_df["target"].iloc[0] == "GeneB/CancerCell"
    assert standardized_df["edge_type"].iloc[0] == "intracellular"
    assert standardized_df["cell_type"].iloc[0] == "CancerCell"


def test_standardize_intercellular_edges_uses_source_and_target_cell_types() -> None:
    edges_df = pd.DataFrame(
        {
            "source": ["LigA"],
            "target": ["RecT"],
            "ligand": ["LigA"],
            "receptor": ["RecT"],
            "source_cell_type": ["CancerCell"],
            "target_cell_type": ["TCell"],
            "weight": [0.1],
        }
    )

    standardized_df = standardize_intercellular_edges(edges_df)

    assert standardized_df["source"].iloc[0] == "LigA/CancerCell"
    assert standardized_df["target"].iloc[0] == "RecT/TCell"
    assert standardized_df["edge_type"].iloc[0] == "intercellular"


def test_standardize_intercellular_edges_preserves_ligand_receptor_columns() -> None:
    edges_df = pd.DataFrame(
        {
            "source": ["LigA"],
            "target": ["RecT"],
            "ligand": ["LigA"],
            "receptor": ["RecT"],
            "source_cell_type": ["CancerCell"],
            "target_cell_type": ["TCell"],
            "weight": [0.1],
        }
    )

    standardized_df = standardize_intercellular_edges(edges_df)

    assert standardized_df["ligand"].iloc[0] == "LigA"
    assert standardized_df["receptor"].iloc[0] == "RecT"


def test_build_composite_graph_keeps_lower_weight_for_duplicate_undirected_edges() -> None:
    graph_edges_df = pd.DataFrame(
        [
            {
                "source": "GeneA/CancerCell",
                "target": "GeneB/CancerCell",
                "weight": 0.5,
                "edge_type": "intracellular",
                "cell_type": "CancerCell",
                "ligand": pd.NA,
                "receptor": pd.NA,
                "source_cell_type": pd.NA,
                "target_cell_type": pd.NA,
            },
            {
                "source": "GeneB/CancerCell",
                "target": "GeneA/CancerCell",
                "weight": 0.2,
                "edge_type": "intracellular",
                "cell_type": "CancerCell",
                "ligand": pd.NA,
                "receptor": pd.NA,
                "source_cell_type": pd.NA,
                "target_cell_type": pd.NA,
            },
        ]
    )

    graph = build_composite_graph(graph_edges_df)

    assert graph.number_of_edges() == 1
    assert graph["GeneA/CancerCell"]["GeneB/CancerCell"]["weight"] == 0.2


def test_summarize_graph_returns_node_edge_and_component_counts() -> None:
    graph_edges_df = pd.DataFrame(
        [
            {
                "source": "GeneA/CancerCell",
                "target": "GeneB/CancerCell",
                "weight": 0.2,
                "edge_type": "intracellular",
                "cell_type": "CancerCell",
                "ligand": pd.NA,
                "receptor": pd.NA,
                "source_cell_type": pd.NA,
                "target_cell_type": pd.NA,
            },
            {
                "source": "GeneC/TCell",
                "target": "GeneD/TCell",
                "weight": 0.3,
                "edge_type": "intracellular",
                "cell_type": "TCell",
                "ligand": pd.NA,
                "receptor": pd.NA,
                "source_cell_type": pd.NA,
                "target_cell_type": pd.NA,
            },
        ]
    )

    graph = build_composite_graph(graph_edges_df)
    summary = summarize_graph(graph)

    assert summary["node_count"] == 4
    assert summary["edge_count"] == 2
    assert summary["component_count"] == 2


def test_extract_minimum_spanning_forest_returns_n_minus_components_edges() -> None:
    graph_edges_df = pd.DataFrame(
        [
            {
                "source": "GeneA/CancerCell",
                "target": "GeneB/CancerCell",
                "weight": 0.2,
                "edge_type": "intracellular",
                "cell_type": "CancerCell",
                "ligand": pd.NA,
                "receptor": pd.NA,
                "source_cell_type": pd.NA,
                "target_cell_type": pd.NA,
            },
            {
                "source": "GeneB/CancerCell",
                "target": "GeneC/CancerCell",
                "weight": 0.5,
                "edge_type": "intracellular",
                "cell_type": "CancerCell",
                "ligand": pd.NA,
                "receptor": pd.NA,
                "source_cell_type": pd.NA,
                "target_cell_type": pd.NA,
            },
            {
                "source": "GeneA/CancerCell",
                "target": "GeneC/CancerCell",
                "weight": 0.8,
                "edge_type": "intracellular",
                "cell_type": "CancerCell",
                "ligand": pd.NA,
                "receptor": pd.NA,
                "source_cell_type": pd.NA,
                "target_cell_type": pd.NA,
            },
        ]
    )

    graph = build_composite_graph(graph_edges_df)
    msf = extract_minimum_spanning_forest(graph)

    assert msf.number_of_edges() == 2


def test_get_top_intercellular_edges_returns_sorted_top_n() -> None:
    graph_edges_df = pd.DataFrame(
        [
            {
                "source": "LigA/CancerCell",
                "target": "RecT/TCell",
                "weight": 0.3,
                "edge_type": "intercellular",
                "cell_type": pd.NA,
                "ligand": "LigA",
                "receptor": "RecT",
                "source_cell_type": "CancerCell",
                "target_cell_type": "TCell",
            },
            {
                "source": "LigB/CancerCell",
                "target": "RecX/TCell",
                "weight": 0.1,
                "edge_type": "intercellular",
                "cell_type": pd.NA,
                "ligand": "LigB",
                "receptor": "RecX",
                "source_cell_type": "CancerCell",
                "target_cell_type": "TCell",
            },
            {
                "source": "GeneA/CancerCell",
                "target": "GeneB/CancerCell",
                "weight": 0.2,
                "edge_type": "intracellular",
                "cell_type": "CancerCell",
                "ligand": pd.NA,
                "receptor": pd.NA,
                "source_cell_type": pd.NA,
                "target_cell_type": pd.NA,
            },
        ]
    )

    top_edges_df = get_top_intercellular_edges(graph_edges_df, top_n=1)

    assert len(top_edges_df) == 1
    assert top_edges_df["ligand"].iloc[0] == "LigB"


def test_write_task5_summary_includes_required_fields(tmp_path: Path) -> None:
    summary_path = tmp_path / "summary.txt"
    write_task5_summary(
        summary_path=summary_path,
        node_count=5,
        edge_count=4,
        component_count=2,
        msf_edge_count=3,
        msf_intercellular_edge_count=1,
        graph_intercellular_edge_count=2,
    )

    content = summary_path.read_text(encoding="utf-8")

    assert "Node count: 5" in content
    assert "Component count: 2" in content
    assert "Graph intercellular edge count: 2" in content


def test_export_task5_results_writes_expected_files(tmp_path: Path) -> None:
    edge_df = pd.DataFrame(
        {
            "source": ["GeneA/CancerCell"],
            "target": ["GeneB/CancerCell"],
            "weight": [0.2],
            "edge_type": ["intracellular"],
        }
    )

    export_task5_results(
        output_dir=tmp_path,
        full_graph_edges_df=edge_df,
        mst_edges_df=edge_df,
        top10_intercellular_edges_df=edge_df,
    )

    assert (tmp_path / "full_graph_edges.csv").exists()
    assert (tmp_path / "mst_edges.csv").exists()
    assert (tmp_path / "top10_intercellular_edges.csv").exists()


def test_task5_helpers_compose_into_graph_outputs() -> None:
    cancer_intracellular_df = pd.DataFrame({"source": ["GeneA"], "target": ["GeneB"], "weight": [0.2]})
    tcell_intracellular_df = pd.DataFrame({"source": ["GeneC"], "target": ["GeneD"], "weight": [0.3]})
    cancer_to_t_df = pd.DataFrame(
        {
            "source": ["LigA"],
            "target": ["RecT"],
            "ligand": ["LigA"],
            "receptor": ["RecT"],
            "source_cell_type": ["CancerCell"],
            "target_cell_type": ["TCell"],
            "weight": [0.1],
        }
    )
    t_to_cancer_df = pd.DataFrame(
        {
            "source": ["LigT"],
            "target": ["RecC"],
            "ligand": ["LigT"],
            "receptor": ["RecC"],
            "source_cell_type": ["TCell"],
            "target_cell_type": ["CancerCell"],
            "weight": [0.4],
        }
    )

    full_graph_edges_df = pd.concat(
        [
            standardize_intracellular_edges(cancer_intracellular_df, "CancerCell"),
            standardize_intracellular_edges(tcell_intracellular_df, "TCell"),
            standardize_intercellular_edges(cancer_to_t_df),
            standardize_intercellular_edges(t_to_cancer_df),
        ],
        ignore_index=True,
    )
    graph = build_composite_graph(full_graph_edges_df)
    msf = extract_minimum_spanning_forest(graph)
    msf_edges_df = graph_to_edge_dataframe(msf)

    assert graph.number_of_nodes() >= 4
    assert len(msf_edges_df) > 0


def test_enrich_top_intercellular_edges_adds_rank_direction_and_pair_label() -> None:
    top_edges_df = pd.DataFrame(
        {
            "ligand": ["LigB", "LigA"],
            "receptor": ["RecB", "RecA"],
            "weight": [0.1, 0.3],
            "source_cell_type": ["CancerCell", "TCell"],
            "target_cell_type": ["TCell", "CancerCell"],
        }
    )

    analysis_df = enrich_top_intercellular_edges(top_edges_df)

    assert analysis_df["rank"].tolist() == [1, 2]
    assert analysis_df["direction"].tolist() == ["CancerCell -> TCell", "TCell -> CancerCell"]
    assert analysis_df["pair_label"].tolist() == ["LigB -> RecB", "LigA -> RecA"]


def test_filter_mst_intercellular_edges_keeps_only_intercellular_rows() -> None:
    mst_edges_df = pd.DataFrame(
        {
            "source": ["A", "B"],
            "target": ["C", "D"],
            "edge_type": ["intercellular", "intracellular"],
            "weight": [0.1, 0.2],
        }
    )

    intercellular_df = filter_mst_intercellular_edges(mst_edges_df)

    assert len(intercellular_df) == 1
    assert intercellular_df["edge_type"].iloc[0] == "intercellular"


def test_filter_mst_intercellular_edges_returns_empty_table_when_no_match() -> None:
    mst_edges_df = pd.DataFrame(
        {
            "source": ["A"],
            "target": ["B"],
            "edge_type": ["intracellular"],
            "weight": [0.2],
        }
    )

    intercellular_df = filter_mst_intercellular_edges(mst_edges_df)

    assert intercellular_df.empty
    assert list(intercellular_df.columns) == ["source", "target", "edge_type", "weight"]


def test_write_task6_summary_includes_counts_and_best_pair(tmp_path: Path) -> None:
    summary_path = tmp_path / "summary.txt"
    write_task6_summary(
        summary_path=summary_path,
        top_edge_count=3,
        mst_intercellular_edge_count=1,
        best_pair_label="LigA -> RecT",
        cancer_to_t_count=2,
        t_to_cancer_count=1,
    )

    content = summary_path.read_text(encoding="utf-8")

    assert "Top intercellular edge count: 3" in content
    assert "Best pair: LigA -> RecT" in content
    assert "CancerCell -> TCell count: 2" in content


def test_plot_top_intercellular_bar_creates_png(tmp_path: Path) -> None:
    analysis_df = pd.DataFrame(
        {
            "pair_label": ["LigA -> RecT", "LigB -> RecC"],
            "weight": [0.1, 0.2],
        }
    )
    output_path = tmp_path / "bar.png"

    plot_top_intercellular_bar(analysis_df, output_path)

    assert output_path.exists()
    assert output_path.stat().st_size > 0


def test_plot_top_intercellular_subgraph_creates_png(tmp_path: Path) -> None:
    analysis_df = pd.DataFrame(
        {
            "source": ["LigA/CancerCell"],
            "target": ["RecT/TCell"],
            "weight": [0.1],
            "source_cell_type": ["CancerCell"],
            "target_cell_type": ["TCell"],
        }
    )
    output_path = tmp_path / "subgraph.png"

    plot_top_intercellular_subgraph(analysis_df, output_path)

    assert output_path.exists()
    assert output_path.stat().st_size > 0


def test_export_task6_results_writes_expected_files(tmp_path: Path) -> None:
    analysis_df = pd.DataFrame({"rank": [1], "pair_label": ["LigA -> RecT"], "weight": [0.1]})
    mst_intercellular_df = pd.DataFrame({"source": ["LigA/CancerCell"], "target": ["RecT/TCell"]})

    export_task6_results(
        output_dir=tmp_path,
        top10_analysis_df=analysis_df,
        mst_intercellular_df=mst_intercellular_df,
    )

    assert (tmp_path / "top10_intercellular_analysis.csv").exists()
    assert (tmp_path / "mst_intercellular_edges.csv").exists()


def test_task6_helpers_compose_into_report_artifacts(tmp_path: Path) -> None:
    top_edges_df = pd.DataFrame(
        {
            "source": ["LigA/CancerCell"],
            "target": ["RecT/TCell"],
            "ligand": ["LigA"],
            "receptor": ["RecT"],
            "weight": [0.1],
            "source_cell_type": ["CancerCell"],
            "target_cell_type": ["TCell"],
        }
    )
    mst_edges_df = pd.DataFrame(
        {
            "source": ["LigA/CancerCell"],
            "target": ["RecT/TCell"],
            "edge_type": ["intercellular"],
            "weight": [0.1],
        }
    )

    analysis_df = enrich_top_intercellular_edges(top_edges_df)
    mst_intercellular_df = filter_mst_intercellular_edges(mst_edges_df)

    export_task6_results(
        output_dir=tmp_path,
        top10_analysis_df=analysis_df,
        mst_intercellular_df=mst_intercellular_df,
    )
    plot_top_intercellular_bar(analysis_df, tmp_path / "bar.png")
    plot_top_intercellular_subgraph(analysis_df, tmp_path / "subgraph.png")

    assert (tmp_path / "top10_intercellular_analysis.csv").exists()
    assert (tmp_path / "bar.png").exists()
    assert (tmp_path / "subgraph.png").exists()
