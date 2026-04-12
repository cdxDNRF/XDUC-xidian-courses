from __future__ import annotations

from pathlib import Path

import pandas as pd

from utils import (
    build_composite_graph,
    export_task5_results,
    extract_minimum_spanning_forest,
    get_top_intercellular_edges,
    graph_to_edge_dataframe,
    standardize_intercellular_edges,
    standardize_intracellular_edges,
    summarize_graph,
    write_task5_summary,
)


BASE_DIR = Path(__file__).resolve().parent
TASK3_DIR = BASE_DIR / "results" / "task3"
TASK4_DIR = BASE_DIR / "results" / "task4"
OUTPUT_DIR = BASE_DIR / "results" / "task5"


def main() -> None:
    cancer_intracellular_df = pd.read_csv(TASK3_DIR / "cancer_intracellular_edges.csv")
    tcell_intracellular_df = pd.read_csv(TASK3_DIR / "tcell_intracellular_edges.csv")
    cancer_to_t_df = pd.read_csv(TASK4_DIR / "cancer_to_t_intercellular_edges.csv")
    t_to_cancer_df = pd.read_csv(TASK4_DIR / "t_to_cancer_intercellular_edges.csv")

    full_graph_edges_df = pd.concat(
        [
            standardize_intracellular_edges(cancer_intracellular_df, cell_type="CancerCell"),
            standardize_intracellular_edges(tcell_intracellular_df, cell_type="TCell"),
            standardize_intercellular_edges(cancer_to_t_df),
            standardize_intercellular_edges(t_to_cancer_df),
        ],
        ignore_index=True,
    )

    graph = build_composite_graph(full_graph_edges_df)
    graph_summary = summarize_graph(graph)
    msf = extract_minimum_spanning_forest(graph)
    mst_edges_df = graph_to_edge_dataframe(msf)
    top10_intercellular_edges_df = get_top_intercellular_edges(full_graph_edges_df, top_n=10)

    export_task5_results(
        output_dir=OUTPUT_DIR,
        full_graph_edges_df=full_graph_edges_df,
        mst_edges_df=mst_edges_df,
        top10_intercellular_edges_df=top10_intercellular_edges_df,
    )
    write_task5_summary(
        summary_path=OUTPUT_DIR / "summary.txt",
        node_count=graph_summary["node_count"],
        edge_count=graph_summary["edge_count"],
        component_count=graph_summary["component_count"],
        msf_edge_count=len(mst_edges_df),
        msf_intercellular_edge_count=int((mst_edges_df["edge_type"] == "intercellular").sum()),
        graph_intercellular_edge_count=int((full_graph_edges_df["edge_type"] == "intercellular").sum()),
    )

    print("Task 5 completed successfully.")
    print(f"Node count: {graph_summary['node_count']}")
    print(f"Edge count: {graph_summary['edge_count']}")
    print(f"Component count: {graph_summary['component_count']}")
    print(f"Results written to: {OUTPUT_DIR}")


if __name__ == "__main__":
    main()
