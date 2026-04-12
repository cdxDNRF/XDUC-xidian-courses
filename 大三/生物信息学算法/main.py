from __future__ import annotations

from pathlib import Path

from utils import (
    export_task1_2_results,
    load_expression_matrix,
    load_ligand_receptor_table,
    select_top_variable_genes,
    write_summary,
)


BASE_DIR = Path(__file__).resolve().parent
INPUT_DIR = BASE_DIR / "InputData"
OUTPUT_DIR = BASE_DIR / "results" / "task1_2"
TOP_N = 1000


def main() -> None:
    cancer_path = INPUT_DIR / "LungTumor_CancerCell_GeneExpression.csv"
    tcell_path = INPUT_DIR / "LungTumor_TCell_GeneExpression.csv"
    lr_path = INPUT_DIR / "LigandReceptor_Human.txt"

    cancer_matrix = load_expression_matrix(cancer_path)
    tcell_matrix = load_expression_matrix(tcell_path)
    lr_table = load_ligand_receptor_table(lr_path)

    cancer_all_variance_df, cancer_top_variance_df, cancer_hvg_matrix = select_top_variable_genes(
        cancer_matrix,
        top_n=TOP_N,
    )
    tcell_all_variance_df, tcell_top_variance_df, tcell_hvg_matrix = select_top_variable_genes(
        tcell_matrix,
        top_n=TOP_N,
    )

    export_task1_2_results(
        output_dir=OUTPUT_DIR,
        cancer_all_variance_df=cancer_all_variance_df,
        tcell_all_variance_df=tcell_all_variance_df,
        cancer_top_variance_df=cancer_top_variance_df,
        tcell_top_variance_df=tcell_top_variance_df,
        cancer_hvg_matrix=cancer_hvg_matrix,
        tcell_hvg_matrix=tcell_hvg_matrix,
    )
    write_summary(
        summary_path=OUTPUT_DIR / "summary.txt",
        dataset_name="LungTumor",
        cancer_shape=cancer_matrix.shape,
        tcell_shape=tcell_matrix.shape,
        ligand_receptor_pairs=len(lr_table),
        cancer_hvg_count=len(cancer_top_variance_df),
        tcell_hvg_count=len(tcell_top_variance_df),
    )

    print("Task 1-2 completed successfully.")
    print(f"Cancer matrix shape: {cancer_matrix.shape}")
    print(f"TCell matrix shape: {tcell_matrix.shape}")
    print(f"Ligand-receptor pairs: {len(lr_table)}")
    print(f"Results written to: {OUTPUT_DIR}")


if __name__ == "__main__":
    main()
