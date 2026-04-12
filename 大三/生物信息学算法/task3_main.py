from __future__ import annotations

from pathlib import Path

from utils import (
    apply_minmax_weights,
    compute_spearman_correlation_matrix,
    export_task3_results,
    extract_intracellular_edges,
    load_saved_hvg_matrix,
    write_task3_summary,
)


BASE_DIR = Path(__file__).resolve().parent
TASK1_2_DIR = BASE_DIR / "results" / "task1_2"
OUTPUT_DIR = BASE_DIR / "results" / "task3"


def main() -> None:
    cancer_matrix = load_saved_hvg_matrix(TASK1_2_DIR / "lung_cancer_hvg_matrix.csv")
    tcell_matrix = load_saved_hvg_matrix(TASK1_2_DIR / "lung_tcell_hvg_matrix.csv")

    cancer_correlation_df = compute_spearman_correlation_matrix(cancer_matrix)
    tcell_correlation_df = compute_spearman_correlation_matrix(tcell_matrix)

    cancer_edges_df, cancer_nan_edge_count = extract_intracellular_edges(cancer_correlation_df)
    tcell_edges_df, tcell_nan_edge_count = extract_intracellular_edges(tcell_correlation_df)

    cancer_weighted_df, cancer_min_abs, cancer_max_abs = apply_minmax_weights(cancer_edges_df)
    tcell_weighted_df, tcell_min_abs, tcell_max_abs = apply_minmax_weights(tcell_edges_df)

    export_task3_results(
        output_dir=OUTPUT_DIR,
        cancer_edges_df=cancer_weighted_df,
        tcell_edges_df=tcell_weighted_df,
    )
    write_task3_summary(
        summary_path=OUTPUT_DIR / "summary.txt",
        cancer_gene_count=len(cancer_matrix),
        tcell_gene_count=len(tcell_matrix),
        cancer_edge_count=len(cancer_weighted_df),
        tcell_edge_count=len(tcell_weighted_df),
        cancer_nan_edge_count=cancer_nan_edge_count,
        tcell_nan_edge_count=tcell_nan_edge_count,
        cancer_min_abs=cancer_min_abs,
        cancer_max_abs=cancer_max_abs,
        tcell_min_abs=tcell_min_abs,
        tcell_max_abs=tcell_max_abs,
    )

    print("Task 3 completed successfully.")
    print(f"Cancer intracellular edges: {len(cancer_weighted_df)}")
    print(f"TCell intracellular edges: {len(tcell_weighted_df)}")
    print(f"Results written to: {OUTPUT_DIR}")


if __name__ == "__main__":
    main()
