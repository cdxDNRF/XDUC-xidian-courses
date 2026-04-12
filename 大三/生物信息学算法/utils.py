from __future__ import annotations

from pathlib import Path

import matplotlib
import networkx as nx
import pandas as pd

matplotlib.use("Agg")
import matplotlib.pyplot as plt


def load_expression_matrix(file_path: str | Path) -> pd.DataFrame:
    file_path = Path(file_path)
    if not file_path.exists():
        raise FileNotFoundError(f"Expression matrix file not found: {file_path}")

    matrix = pd.read_csv(file_path, index_col=0)
    matrix.index = pd.Index(
        ["" if pd.isna(gene_name) else str(gene_name).strip() for gene_name in matrix.index]
    )

    if len(matrix.index) == 0:
        raise ValueError("Expression matrix is empty")

    if (matrix.index == "").any():
        raise ValueError("Gene names cannot be empty")

    if matrix.index.duplicated().any():
        raise ValueError("Duplicate gene names found")

    matrix = matrix.apply(pd.to_numeric, errors="raise")
    return matrix


def load_ligand_receptor_table(file_path: str | Path) -> pd.DataFrame:
    file_path = Path(file_path)
    if not file_path.exists():
        raise FileNotFoundError(f"Ligand-receptor file not found: {file_path}")

    table = pd.read_csv(file_path, sep="\t", header=None)
    if table.shape[1] != 2:
        raise ValueError("Ligand-receptor file must contain exactly 2 columns")

    table.columns = ["ligand", "receptor"]
    table = table.apply(
        lambda column: column.map(lambda value: "" if pd.isna(value) else str(value).strip())
    )

    if (table["ligand"] == "").any() or (table["receptor"] == "").any():
        raise ValueError("Ligand-receptor entries cannot be empty")

    return table


def select_top_variable_genes(
    matrix: pd.DataFrame, top_n: int = 1000
) -> tuple[pd.DataFrame, pd.DataFrame, pd.DataFrame]:
    if matrix.empty:
        raise ValueError("Expression matrix is empty")

    variances = matrix.var(axis=1)
    ranked = variances.sort_values(ascending=False, kind="mergesort")
    top_ranked = ranked.head(min(top_n, len(ranked)))

    all_variance_df = ranked.rename("variance").reset_index()
    all_variance_df.columns = ["gene", "variance"]

    top_variance_df = top_ranked.rename("variance").reset_index()
    top_variance_df.columns = ["gene", "variance"]

    hvg_matrix = matrix.loc[top_ranked.index].copy()
    return all_variance_df, top_variance_df, hvg_matrix


def export_task1_2_results(
    output_dir: str | Path,
    cancer_all_variance_df: pd.DataFrame,
    tcell_all_variance_df: pd.DataFrame,
    cancer_top_variance_df: pd.DataFrame,
    tcell_top_variance_df: pd.DataFrame,
    cancer_hvg_matrix: pd.DataFrame,
    tcell_hvg_matrix: pd.DataFrame,
) -> None:
    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)

    cancer_top_variance_df.to_csv(output_dir / "lung_cancer_top1000_genes.csv", index=False)
    tcell_top_variance_df.to_csv(output_dir / "lung_tcell_top1000_genes.csv", index=False)
    cancer_all_variance_df.to_csv(output_dir / "lung_cancer_gene_variance.csv", index=False)
    tcell_all_variance_df.to_csv(output_dir / "lung_tcell_gene_variance.csv", index=False)
    cancer_hvg_matrix.to_csv(output_dir / "lung_cancer_hvg_matrix.csv", index_label="gene")
    tcell_hvg_matrix.to_csv(output_dir / "lung_tcell_hvg_matrix.csv", index_label="gene")


def write_summary(
    summary_path: str | Path,
    dataset_name: str,
    cancer_shape: tuple[int, int],
    tcell_shape: tuple[int, int],
    ligand_receptor_pairs: int,
    cancer_hvg_count: int,
    tcell_hvg_count: int,
) -> None:
    summary_lines = [
        f"Dataset: {dataset_name}",
        f"Cancer matrix shape: {cancer_shape[0]} x {cancer_shape[1]}",
        f"TCell matrix shape: {tcell_shape[0]} x {tcell_shape[1]}",
        f"Ligand-receptor pairs: {ligand_receptor_pairs}",
        f"Cancer HVG count: {cancer_hvg_count}",
        f"TCell HVG count: {tcell_hvg_count}",
    ]
    Path(summary_path).write_text("\n".join(summary_lines) + "\n", encoding="utf-8")


def load_saved_hvg_matrix(file_path: str | Path) -> pd.DataFrame:
    file_path = Path(file_path)
    if not file_path.exists():
        raise FileNotFoundError(f"Saved HVG matrix file not found: {file_path}")

    matrix = pd.read_csv(file_path, index_col=0)
    if matrix.empty:
        raise ValueError("Saved HVG matrix is empty")

    matrix.index = pd.Index(
        ["" if pd.isna(gene_name) else str(gene_name).strip() for gene_name in matrix.index]
    )

    if (matrix.index == "").any():
        raise ValueError("Gene names cannot be empty")

    if matrix.index.duplicated().any():
        raise ValueError("Duplicate gene names found")

    matrix = matrix.apply(pd.to_numeric, errors="raise")
    if len(matrix.index) < 2:
        raise ValueError("At least 2 genes are required to form intracellular edges")

    return matrix


def compute_spearman_correlation_matrix(matrix: pd.DataFrame) -> pd.DataFrame:
    if matrix.empty:
        raise ValueError("Expression matrix is empty")

    transposed = matrix.transpose()
    return transposed.corr(method="spearman")


def extract_intracellular_edges(correlation_df: pd.DataFrame) -> tuple[pd.DataFrame, int]:
    if correlation_df.empty:
        raise ValueError("Correlation matrix is empty")

    records: list[dict[str, float | str]] = []
    nan_edge_count = 0
    genes = correlation_df.index.tolist()

    for row_idx in range(len(genes)):
        for col_idx in range(row_idx + 1, len(genes)):
            spearman_value = correlation_df.iat[row_idx, col_idx]
            if pd.isna(spearman_value):
                nan_edge_count += 1
                continue

            records.append(
                {
                    "source": genes[row_idx],
                    "target": genes[col_idx],
                    "spearman": float(spearman_value),
                    "spearman_abs": abs(float(spearman_value)),
                }
            )

    edges_df = pd.DataFrame.from_records(
        records,
        columns=["source", "target", "spearman", "spearman_abs"],
    )
    return edges_df, nan_edge_count


def apply_minmax_weights(edges_df: pd.DataFrame) -> tuple[pd.DataFrame, float, float]:
    if edges_df.empty:
        raise ValueError("Intracellular edge table is empty")

    min_abs = float(edges_df["spearman_abs"].min())
    max_abs = float(edges_df["spearman_abs"].max())
    weighted_df = edges_df.copy()

    if max_abs == min_abs:
        weighted_df["weight"] = 0.0
        return weighted_df, min_abs, max_abs

    weighted_df["weight"] = 1.0 - (
        (weighted_df["spearman_abs"] - min_abs) / (max_abs - min_abs)
    )
    return weighted_df, min_abs, max_abs


def export_task3_results(
    output_dir: str | Path,
    cancer_edges_df: pd.DataFrame,
    tcell_edges_df: pd.DataFrame,
) -> None:
    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)

    cancer_edges_df.to_csv(output_dir / "cancer_intracellular_edges.csv", index=False)
    tcell_edges_df.to_csv(output_dir / "tcell_intracellular_edges.csv", index=False)


def write_task3_summary(
    summary_path: str | Path,
    cancer_gene_count: int,
    tcell_gene_count: int,
    cancer_edge_count: int,
    tcell_edge_count: int,
    cancer_nan_edge_count: int,
    tcell_nan_edge_count: int,
    cancer_min_abs: float,
    cancer_max_abs: float,
    tcell_min_abs: float,
    tcell_max_abs: float,
) -> None:
    summary_lines = [
        f"Cancer gene count: {cancer_gene_count}",
        f"TCell gene count: {tcell_gene_count}",
        f"Cancer edge count: {cancer_edge_count}",
        f"TCell edge count: {tcell_edge_count}",
        f"Cancer NaN edge count: {cancer_nan_edge_count}",
        f"TCell NaN edge count: {tcell_nan_edge_count}",
        f"Cancer abs rho range: {cancer_min_abs} to {cancer_max_abs}",
        f"TCell abs rho range: {tcell_min_abs} to {tcell_max_abs}",
    ]
    Path(summary_path).write_text("\n".join(summary_lines) + "\n", encoding="utf-8")


def load_hvg_gene_list(file_path: str | Path) -> set[str]:
    file_path = Path(file_path)
    if not file_path.exists():
        raise FileNotFoundError(f"HVG gene list file not found: {file_path}")

    genes_df = pd.read_csv(file_path)
    if "gene" not in genes_df.columns:
        raise ValueError("HVG gene list must contain a 'gene' column")

    genes = {
        str(gene).strip()
        for gene in genes_df["gene"].tolist()
        if pd.notna(gene) and str(gene).strip()
    }
    if not genes:
        raise ValueError("HVG gene list is empty")

    return genes


def compute_gene_mean_expression(matrix: pd.DataFrame) -> pd.Series:
    if matrix.empty:
        raise ValueError("Expression matrix is empty")

    return matrix.mean(axis=1)


def build_intercellular_edges(
    lr_df: pd.DataFrame,
    cancer_hvg_genes: set[str],
    tcell_hvg_genes: set[str],
    cancer_gene_means: pd.Series,
    tcell_gene_means: pd.Series,
) -> tuple[pd.DataFrame, pd.DataFrame]:
    columns = [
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
    cancer_to_t_records: list[dict[str, object]] = []
    t_to_cancer_records: list[dict[str, object]] = []

    for record in lr_df.itertuples(index=False):
        ligand = str(record.ligand)
        receptor = str(record.receptor)

        if (
            ligand in cancer_hvg_genes
            and receptor in tcell_hvg_genes
            and ligand in cancer_gene_means.index
            and receptor in tcell_gene_means.index
        ):
            ligand_mean = float(cancer_gene_means.loc[ligand])
            receptor_mean = float(tcell_gene_means.loc[receptor])
            cancer_to_t_records.append(
                {
                    "source": ligand,
                    "target": receptor,
                    "ligand": ligand,
                    "receptor": receptor,
                    "source_cell_type": "CancerCell",
                    "target_cell_type": "TCell",
                    "ligand_mean": ligand_mean,
                    "receptor_mean": receptor_mean,
                    "product": ligand_mean * receptor_mean,
                }
            )

        if (
            ligand in tcell_hvg_genes
            and receptor in cancer_hvg_genes
            and ligand in tcell_gene_means.index
            and receptor in cancer_gene_means.index
        ):
            ligand_mean = float(tcell_gene_means.loc[ligand])
            receptor_mean = float(cancer_gene_means.loc[receptor])
            t_to_cancer_records.append(
                {
                    "source": ligand,
                    "target": receptor,
                    "ligand": ligand,
                    "receptor": receptor,
                    "source_cell_type": "TCell",
                    "target_cell_type": "CancerCell",
                    "ligand_mean": ligand_mean,
                    "receptor_mean": receptor_mean,
                    "product": ligand_mean * receptor_mean,
                }
            )

    cancer_to_t_df = pd.DataFrame.from_records(cancer_to_t_records, columns=columns)
    t_to_cancer_df = pd.DataFrame.from_records(t_to_cancer_records, columns=columns)
    return cancer_to_t_df, t_to_cancer_df


def apply_intercellular_weights(
    cancer_to_t_df: pd.DataFrame,
    t_to_cancer_df: pd.DataFrame,
) -> tuple[pd.DataFrame, pd.DataFrame, float, float]:
    combined_df = pd.concat([cancer_to_t_df, t_to_cancer_df], ignore_index=True)
    weighted_columns = list(cancer_to_t_df.columns)
    if "weight" not in weighted_columns:
        weighted_columns.append("weight")

    if combined_df.empty:
        return (
            pd.DataFrame(columns=weighted_columns),
            pd.DataFrame(columns=weighted_columns),
            0.0,
            0.0,
        )

    min_product = float(combined_df["product"].min())
    max_product = float(combined_df["product"].max())

    def _weight(df: pd.DataFrame) -> pd.DataFrame:
        weighted_df = df.copy()
        if weighted_df.empty:
            return pd.DataFrame(columns=weighted_columns)
        if max_product == min_product:
            weighted_df["weight"] = 0.0
            return weighted_df

        weighted_df["weight"] = 1.0 - (
            (weighted_df["product"] - min_product) / (max_product - min_product)
        )
        return weighted_df

    return _weight(cancer_to_t_df), _weight(t_to_cancer_df), min_product, max_product


def export_task4_results(
    output_dir: str | Path,
    cancer_to_t_df: pd.DataFrame,
    t_to_cancer_df: pd.DataFrame,
) -> None:
    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)

    cancer_to_t_df.to_csv(output_dir / "cancer_to_t_intercellular_edges.csv", index=False)
    t_to_cancer_df.to_csv(output_dir / "t_to_cancer_intercellular_edges.csv", index=False)


def write_task4_summary(
    summary_path: str | Path,
    cancer_to_t_edge_count: int,
    t_to_cancer_edge_count: int,
    total_intercellular_edges: int,
    min_product: float,
    max_product: float,
) -> None:
    summary_lines = [
        f"Cancer to T edge count: {cancer_to_t_edge_count}",
        f"T to Cancer edge count: {t_to_cancer_edge_count}",
        f"Total intercellular edge count: {total_intercellular_edges}",
        f"Intercellular product range: {min_product} to {max_product}",
    ]
    Path(summary_path).write_text("\n".join(summary_lines) + "\n", encoding="utf-8")


def standardize_intracellular_edges(edges_df: pd.DataFrame, cell_type: str) -> pd.DataFrame:
    standardized_df = edges_df.copy()
    standardized_df["source"] = standardized_df["source"].map(lambda gene: f"{gene}/{cell_type}")
    standardized_df["target"] = standardized_df["target"].map(lambda gene: f"{gene}/{cell_type}")
    standardized_df["edge_type"] = "intracellular"
    standardized_df["cell_type"] = cell_type
    standardized_df["ligand"] = pd.Series([pd.NA] * len(standardized_df), dtype="object")
    standardized_df["receptor"] = pd.Series([pd.NA] * len(standardized_df), dtype="object")
    standardized_df["source_cell_type"] = pd.Series([pd.NA] * len(standardized_df), dtype="object")
    standardized_df["target_cell_type"] = pd.Series([pd.NA] * len(standardized_df), dtype="object")
    return standardized_df[
        [
            "source",
            "target",
            "weight",
            "edge_type",
            "cell_type",
            "ligand",
            "receptor",
            "source_cell_type",
            "target_cell_type",
        ]
    ]


def standardize_intercellular_edges(edges_df: pd.DataFrame) -> pd.DataFrame:
    standardized_df = edges_df.copy()
    standardized_df["source"] = standardized_df.apply(
        lambda row: f"{row['source']}/{row['source_cell_type']}",
        axis=1,
    )
    standardized_df["target"] = standardized_df.apply(
        lambda row: f"{row['target']}/{row['target_cell_type']}",
        axis=1,
    )
    standardized_df["edge_type"] = "intercellular"
    standardized_df["cell_type"] = pd.Series([pd.NA] * len(standardized_df), dtype="object")
    return standardized_df[
        [
            "source",
            "target",
            "weight",
            "edge_type",
            "cell_type",
            "ligand",
            "receptor",
            "source_cell_type",
            "target_cell_type",
        ]
    ]


def build_composite_graph(graph_edges_df: pd.DataFrame) -> nx.Graph:
    if graph_edges_df.empty:
        raise ValueError("Graph edge table is empty")

    graph = nx.Graph()
    for record in graph_edges_df.to_dict(orient="records"):
        source = record["source"]
        target = record["target"]
        edge_attributes = {key: value for key, value in record.items() if key not in {"source", "target"}}

        if graph.has_edge(source, target):
            existing_weight = graph[source][target]["weight"]
            if record["weight"] < existing_weight:
                graph[source][target].update(edge_attributes)
            continue

        graph.add_edge(source, target, **edge_attributes)

    return graph


def summarize_graph(graph: nx.Graph) -> dict[str, int]:
    return {
        "node_count": graph.number_of_nodes(),
        "edge_count": graph.number_of_edges(),
        "component_count": nx.number_connected_components(graph),
    }


def extract_minimum_spanning_forest(graph: nx.Graph) -> nx.Graph:
    if graph.number_of_edges() == 0:
        raise ValueError("Graph has no edges")

    return nx.minimum_spanning_tree(graph, weight="weight")


def graph_to_edge_dataframe(graph: nx.Graph) -> pd.DataFrame:
    records: list[dict[str, object]] = []
    for source, target, attributes in graph.edges(data=True):
        records.append(
            {
                "source": source,
                "target": target,
                **attributes,
            }
        )

    return pd.DataFrame.from_records(records)


def get_top_intercellular_edges(graph_edges_df: pd.DataFrame, top_n: int = 10) -> pd.DataFrame:
    intercellular_df = graph_edges_df.loc[graph_edges_df["edge_type"] == "intercellular"].copy()
    return intercellular_df.sort_values(by="weight", ascending=True).head(top_n)


def write_task5_summary(
    summary_path: str | Path,
    node_count: int,
    edge_count: int,
    component_count: int,
    msf_edge_count: int,
    msf_intercellular_edge_count: int,
    graph_intercellular_edge_count: int,
) -> None:
    summary_lines = [
        f"Node count: {node_count}",
        f"Edge count: {edge_count}",
        f"Component count: {component_count}",
        f"MSF edge count: {msf_edge_count}",
        f"MSF intercellular edge count: {msf_intercellular_edge_count}",
        f"Graph intercellular edge count: {graph_intercellular_edge_count}",
    ]
    Path(summary_path).write_text("\n".join(summary_lines) + "\n", encoding="utf-8")


def export_task5_results(
    output_dir: str | Path,
    full_graph_edges_df: pd.DataFrame,
    mst_edges_df: pd.DataFrame,
    top10_intercellular_edges_df: pd.DataFrame,
) -> None:
    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)

    full_graph_edges_df.to_csv(output_dir / "full_graph_edges.csv", index=False)
    mst_edges_df.to_csv(output_dir / "mst_edges.csv", index=False)
    top10_intercellular_edges_df.to_csv(output_dir / "top10_intercellular_edges.csv", index=False)


def enrich_top_intercellular_edges(top_edges_df: pd.DataFrame) -> pd.DataFrame:
    analysis_df = top_edges_df.sort_values(by="weight", ascending=True).reset_index(drop=True).copy()
    analysis_df["rank"] = range(1, len(analysis_df) + 1)
    analysis_df["direction"] = (
        analysis_df["source_cell_type"].astype(str)
        + " -> "
        + analysis_df["target_cell_type"].astype(str)
    )
    analysis_df["pair_label"] = analysis_df["ligand"].astype(str) + " -> " + analysis_df["receptor"].astype(str)
    return analysis_df


def filter_mst_intercellular_edges(mst_edges_df: pd.DataFrame) -> pd.DataFrame:
    return mst_edges_df.loc[mst_edges_df["edge_type"] == "intercellular"].copy()


def write_task6_summary(
    summary_path: str | Path,
    top_edge_count: int,
    mst_intercellular_edge_count: int,
    best_pair_label: str,
    cancer_to_t_count: int,
    t_to_cancer_count: int,
) -> None:
    summary_lines = [
        f"Top intercellular edge count: {top_edge_count}",
        f"MST intercellular edge count: {mst_intercellular_edge_count}",
        f"Best pair: {best_pair_label}",
        f"CancerCell -> TCell count: {cancer_to_t_count}",
        f"TCell -> CancerCell count: {t_to_cancer_count}",
    ]
    Path(summary_path).write_text("\n".join(summary_lines) + "\n", encoding="utf-8")


def plot_top_intercellular_bar(analysis_df: pd.DataFrame, output_path: str | Path) -> None:
    output_path = Path(output_path)
    output_path.parent.mkdir(parents=True, exist_ok=True)

    plt.figure(figsize=(12, 6))
    plt.bar(analysis_df["pair_label"], analysis_df["weight"])
    plt.xticks(rotation=45, ha="right")
    plt.ylabel("weight")
    plt.title("Top Intercellular Edges")
    plt.tight_layout()
    plt.savefig(output_path, dpi=200)
    plt.close()


def plot_top_intercellular_subgraph(analysis_df: pd.DataFrame, output_path: str | Path) -> None:
    output_path = Path(output_path)
    output_path.parent.mkdir(parents=True, exist_ok=True)

    graph = nx.Graph()
    for row in analysis_df.itertuples(index=False):
        graph.add_edge(row.source, row.target, weight=row.weight)

    positions = nx.spring_layout(graph, seed=42)
    node_colors = [
        "#d62728" if str(node).endswith("/CancerCell") else "#1f77b4"
        for node in graph.nodes()
    ]

    plt.figure(figsize=(10, 8))
    nx.draw_networkx(
        graph,
        pos=positions,
        with_labels=True,
        node_color=node_colors,
        node_size=1400,
        font_size=8,
    )
    edge_labels = {
        (source, target): f"{attributes['weight']:.4f}"
        for source, target, attributes in graph.edges(data=True)
    }
    nx.draw_networkx_edge_labels(graph, pos=positions, edge_labels=edge_labels, font_size=8)
    plt.tight_layout()
    plt.savefig(output_path, dpi=200)
    plt.close()


def export_task6_results(
    output_dir: str | Path,
    top10_analysis_df: pd.DataFrame,
    mst_intercellular_df: pd.DataFrame,
) -> None:
    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)
    top10_analysis_df.to_csv(output_dir / "top10_intercellular_analysis.csv", index=False)
    mst_intercellular_df.to_csv(output_dir / "mst_intercellular_edges.csv", index=False)
