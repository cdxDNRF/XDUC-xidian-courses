from __future__ import annotations

from pathlib import Path

import pandas as pd

from utils import (
    enrich_top_intercellular_edges,
    export_task6_results,
    filter_mst_intercellular_edges,
    plot_top_intercellular_bar,
    plot_top_intercellular_subgraph,
    write_task6_summary,
)


BASE_DIR = Path(__file__).resolve().parent
TASK5_DIR = BASE_DIR / "results" / "task5"
OUTPUT_DIR = BASE_DIR / "results" / "task6"


def main() -> None:
    top_edges_df = pd.read_csv(TASK5_DIR / "top10_intercellular_edges.csv")
    mst_edges_df = pd.read_csv(TASK5_DIR / "mst_edges.csv")

    analysis_df = enrich_top_intercellular_edges(top_edges_df)
    mst_intercellular_df = filter_mst_intercellular_edges(mst_edges_df)

    export_task6_results(
        output_dir=OUTPUT_DIR,
        top10_analysis_df=analysis_df,
        mst_intercellular_df=mst_intercellular_df,
    )
    plot_top_intercellular_bar(analysis_df, OUTPUT_DIR / "top10_intercellular_bar.png")
    plot_top_intercellular_subgraph(analysis_df, OUTPUT_DIR / "top10_intercellular_subgraph.png")
    write_task6_summary(
        summary_path=OUTPUT_DIR / "summary.txt",
        top_edge_count=len(analysis_df),
        mst_intercellular_edge_count=len(mst_intercellular_df),
        best_pair_label=analysis_df["pair_label"].iloc[0] if not analysis_df.empty else "N/A",
        cancer_to_t_count=int((analysis_df["direction"] == "CancerCell -> TCell").sum()),
        t_to_cancer_count=int((analysis_df["direction"] == "TCell -> CancerCell").sum()),
    )

    print("Task 6 completed successfully.")
    print(f"Top intercellular edge count: {len(analysis_df)}")
    print(f"MST intercellular edge count: {len(mst_intercellular_df)}")
    print(f"Results written to: {OUTPUT_DIR}")


if __name__ == "__main__":
    main()
