from __future__ import annotations

from pathlib import Path

from utils import (
    apply_intercellular_weights,
    build_intercellular_edges,
    compute_gene_mean_expression,
    export_task4_results,
    load_expression_matrix,
    load_hvg_gene_list,
    load_ligand_receptor_table,
    write_task4_summary,
)


BASE_DIR = Path(__file__).resolve().parent
INPUT_DIR = BASE_DIR / "InputData"
TASK1_2_DIR = BASE_DIR / "results" / "task1_2"
OUTPUT_DIR = BASE_DIR / "results" / "task4"


def main() -> None:
    cancer_matrix = load_expression_matrix(INPUT_DIR / "LungTumor_CancerCell_GeneExpression.csv")
    tcell_matrix = load_expression_matrix(INPUT_DIR / "LungTumor_TCell_GeneExpression.csv")
    lr_df = load_ligand_receptor_table(INPUT_DIR / "LigandReceptor_Human.txt")

    cancer_hvg_genes = load_hvg_gene_list(TASK1_2_DIR / "lung_cancer_top1000_genes.csv")
    tcell_hvg_genes = load_hvg_gene_list(TASK1_2_DIR / "lung_tcell_top1000_genes.csv")

    cancer_gene_means = compute_gene_mean_expression(cancer_matrix)
    tcell_gene_means = compute_gene_mean_expression(tcell_matrix)

    cancer_to_t_df, t_to_cancer_df = build_intercellular_edges(
        lr_df=lr_df,
        cancer_hvg_genes=cancer_hvg_genes,
        tcell_hvg_genes=tcell_hvg_genes,
        cancer_gene_means=cancer_gene_means,
        tcell_gene_means=tcell_gene_means,
    )

    weighted_c_to_t_df, weighted_t_to_c_df, min_product, max_product = apply_intercellular_weights(
        cancer_to_t_df,
        t_to_cancer_df,
    )

    export_task4_results(
        output_dir=OUTPUT_DIR,
        cancer_to_t_df=weighted_c_to_t_df,
        t_to_cancer_df=weighted_t_to_c_df,
    )
    write_task4_summary(
        summary_path=OUTPUT_DIR / "summary.txt",
        cancer_to_t_edge_count=len(weighted_c_to_t_df),
        t_to_cancer_edge_count=len(weighted_t_to_c_df),
        total_intercellular_edges=len(weighted_c_to_t_df) + len(weighted_t_to_c_df),
        min_product=min_product,
        max_product=max_product,
    )

    print("Task 4 completed successfully.")
    print(f"Cancer to T edges: {len(weighted_c_to_t_df)}")
    print(f"T to Cancer edges: {len(weighted_t_to_c_df)}")
    print(f"Results written to: {OUTPUT_DIR}")


if __name__ == "__main__":
    main()
