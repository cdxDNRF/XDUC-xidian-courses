# Task 6 Analysis And Visualization Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Build the task 6 pipeline that analyzes the top intercellular communication edges, extracts intercellular edges retained in the minimum spanning forest, and exports report-ready tables plus static visualizations.

**Architecture:** Extend `utils.py` with small analysis helpers for enriching the top-10 intercellular table, filtering MST intercellular edges, generating a bar chart, and drawing a local subgraph using only the nodes involved in the top-ranked edges. Keep task 6 isolated in `task6_main.py` so the analysis and visualization layer remains separate from the graph-construction logic in task 5 and can be rerun independently.

**Tech Stack:** Python 3.x, pandas, numpy, scipy, networkx, matplotlib, pytest

---

## File Structure

- Modify: `d:\桌面\XDUCS-courses\大三\生物信息学算法\requirements.txt`
- Modify: `d:\桌面\XDUCS-courses\大三\生物信息学算法\utils.py`
- Create: `d:\桌面\XDUCS-courses\大三\生物信息学算法\task6_main.py`
- Modify: `d:\桌面\XDUCS-courses\大三\生物信息学算法\tests\test_utils.py`
- Create: `d:\桌面\XDUCS-courses\大三\生物信息学算法\results\task6\` at runtime if missing

## File Responsibilities

- `requirements.txt`: add the plotting dependency used for static PNG output.
- `utils.py`: enrich top intercellular edges, filter MST intercellular edges, write summary text, render the bar chart, and render the local subgraph figure.
- `task6_main.py`: orchestrate reading task 5 outputs, generating task 6 tables, and saving the report-ready plots.
- `tests/test_utils.py`: verify ranking enrichment, MST intercellular filtering, summary generation, and figure file creation on tiny synthetic data.

### Task 1: Add Task 6 Test Coverage

**Files:**
- Modify: `d:\桌面\XDUCS-courses\大三\生物信息学算法\tests\test_utils.py`
- Modify: `d:\桌面\XDUCS-courses\大三\生物信息学算法\requirements.txt`
- Test: `d:\桌面\XDUCS-courses\大三\生物信息学算法\tests\test_utils.py`

- [ ] **Step 1: Write failing tests for top-10 enrichment and MST intercellular filtering**

```python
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
```

- [ ] **Step 2: Run the test file to verify it fails**

Run: `python -m pytest tests/test_utils.py -v`
Expected: FAIL because `enrich_top_intercellular_edges` and `filter_mst_intercellular_edges` do not exist yet

- [ ] **Step 3: Add the plotting dependency to `requirements.txt`**

```text
pandas>=2.2
numpy>=1.26
scipy>=1.13
networkx>=3.3
matplotlib>=3.9
pytest>=8.0
```

- [ ] **Step 4: Install dependencies and rerun the tests**

Run: `python -m pip install -r requirements.txt`
Expected: `matplotlib` is installed or already satisfied

Run: `python -m pytest tests/test_utils.py -v`
Expected: FAIL only for the missing task 6 helper functions

- [ ] **Step 5: Commit the task 6 test scaffold**

```bash
git add requirements.txt tests/test_utils.py
git commit -m "test: add task6 analysis coverage"
```

### Task 2: Implement Analysis Table Helpers

**Files:**
- Modify: `d:\桌面\XDUCS-courses\大三\生物信息学算法\utils.py`
- Test: `d:\桌面\XDUCS-courses\大三\生物信息学算法\tests\test_utils.py`

- [ ] **Step 1: Add one failing test for empty MST intercellular output**

```python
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
```

- [ ] **Step 2: Run the single test to verify it fails**

Run: `python -m pytest tests/test_utils.py::test_filter_mst_intercellular_edges_returns_empty_table_when_no_match -v`
Expected: FAIL because `filter_mst_intercellular_edges` does not exist yet

- [ ] **Step 3: Implement the analysis table helpers**

```python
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
```

- [ ] **Step 4: Run the utility tests**

Run: `python -m pytest tests/test_utils.py -v`
Expected: PASS for task 6 table-analysis tests, FAIL only for still-missing plotting and summary helpers

- [ ] **Step 5: Commit the analysis table helpers**

```bash
git add utils.py tests/test_utils.py requirements.txt
git commit -m "feat: add task6 analysis table helpers"
```

### Task 3: Implement Summary And Plotting Helpers

**Files:**
- Modify: `d:\桌面\XDUCS-courses\大三\生物信息学算法\utils.py`
- Modify: `d:\桌面\XDUCS-courses\大三\生物信息学算法\tests\test_utils.py`
- Test: `d:\桌面\XDUCS-courses\大三\生物信息学算法\tests\test_utils.py`

- [ ] **Step 1: Add failing tests for summary output and image generation**

```python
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
```

- [ ] **Step 2: Run the tests to verify they fail**

Run: `python -m pytest tests/test_utils.py -v`
Expected: FAIL because `write_task6_summary` and `plot_top_intercellular_bar` do not exist yet

- [ ] **Step 3: Implement summary and bar-chart helpers**

```python
import matplotlib.pyplot as plt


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
    plt.figure(figsize=(12, 6))
    plt.bar(analysis_df["pair_label"], analysis_df["weight"])
    plt.xticks(rotation=45, ha="right")
    plt.ylabel("weight")
    plt.title("Top Intercellular Edges")
    plt.tight_layout()
    plt.savefig(output_path, dpi=200)
    plt.close()
```

- [ ] **Step 4: Run the utility tests**

Run: `python -m pytest tests/test_utils.py -v`
Expected: PASS for summary and bar-chart tests, FAIL only for the still-missing subgraph helper

- [ ] **Step 5: Commit the summary and bar-chart helpers**

```bash
git add utils.py tests/test_utils.py requirements.txt
git commit -m "feat: add task6 summary and bar chart helpers"
```

### Task 4: Implement Local Subgraph Figure And Result Export

**Files:**
- Modify: `d:\桌面\XDUCS-courses\大三\生物信息学算法\utils.py`
- Modify: `d:\桌面\XDUCS-courses\大三\生物信息学算法\tests\test_utils.py`
- Test: `d:\桌面\XDUCS-courses\大三\生物信息学算法\tests\test_utils.py`

- [ ] **Step 1: Add failing tests for local subgraph generation and task 6 export**

```python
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
```

- [ ] **Step 2: Run the tests to verify they fail**

Run: `python -m pytest tests/test_utils.py -v`
Expected: FAIL because `plot_top_intercellular_subgraph` and `export_task6_results` do not exist yet

- [ ] **Step 3: Implement the subgraph and export helpers**

```python
def plot_top_intercellular_subgraph(analysis_df: pd.DataFrame, output_path: str | Path) -> None:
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
```

- [ ] **Step 4: Run the full utility tests**

Run: `python -m pytest tests/test_utils.py -v`
Expected: PASS for all task 6 utility tests

- [ ] **Step 5: Commit the subgraph and export helpers**

```bash
git add utils.py tests/test_utils.py
git commit -m "feat: add task6 visualization helpers"
```

### Task 5: Build The Real Task 6 Runner

**Files:**
- Create: `d:\桌面\XDUCS-courses\大三\生物信息学算法\task6_main.py`
- Modify: `d:\桌面\XDUCS-courses\大三\生物信息学算法\utils.py`
- Test: manual run against task 5 outputs

- [ ] **Step 1: Add a smoke test that composes the task 6 helper chain**

```python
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
```

- [ ] **Step 2: Run the smoke test to verify the chain works**

Run: `python -m pytest tests/test_utils.py::test_task6_helpers_compose_into_report_artifacts -v`
Expected: PASS after Task 4

- [ ] **Step 3: Implement `task6_main.py`**

```python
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
```

- [ ] **Step 4: Run the real task 6 pipeline**

Run: `python task6_main.py`
Expected: creates `results/task6/top10_intercellular_analysis.csv`, `results/task6/mst_intercellular_edges.csv`, `results/task6/top10_intercellular_bar.png`, `results/task6/top10_intercellular_subgraph.png`, and `results/task6/summary.txt` without traceback

- [ ] **Step 5: Commit the task 6 runner**

```bash
git add task6_main.py utils.py
git commit -m "feat: run task6 analysis and visualization pipeline"
```

### Task 6: Final Verification And Handoff

**Files:**
- Verify outputs: `d:\桌面\XDUCS-courses\大三\生物信息学算法\results\task6\`
- Modify if needed: `d:\桌面\XDUCS-courses\大三\生物信息学算法\utils.py`
- Modify if needed: `d:\桌面\XDUCS-courses\大三\生物信息学算法\task6_main.py`

- [ ] **Step 1: Run the complete validation commands**

```bash
python -m pytest tests/test_utils.py -v
python task6_main.py
```

Expected: all tests PASS, task 6 completes successfully, and all expected files exist under `results/task6/`

- [ ] **Step 2: Inspect the task 6 summary for the required fields**

```text
Top intercellular edge count: ...
MST intercellular edge count: ...
Best pair: ...
CancerCell -> TCell count: ...
TCell -> CancerCell count: ...
```

- [ ] **Step 3: Confirm the output respects task 6 scope**

```text
- Uses task 5 outputs directly
- Focuses on top-10 intercellular edges as the main analysis object
- Uses MST intercellular edges as supplemental analysis
- Produces two static PNG figures
```

- [ ] **Step 4: If verification exposes issues, make the minimal fix and rerun the exact failed command**

```bash
python -m pytest tests/test_utils.py -v
python task6_main.py
```

- [ ] **Step 5: Commit the verified task 6 baseline**

```bash
git add requirements.txt utils.py tests/test_utils.py task6_main.py results/task6
git commit -m "chore: verify task6 analysis outputs"
```

## Self-Review Checklist

- Spec coverage:
  - Top-10 edge enrichment is covered by Task 2 and Task 5.
  - MST intercellular edge filtering is covered by Task 2 and Task 5.
  - Bar chart generation is covered by Task 3 and Task 5.
  - Local subgraph visualization is covered by Task 4 and Task 5.
  - Task 6 outputs and summary export are covered by Task 3, Task 4, and Task 5.
- Placeholder scan:
  - No `TODO`, `TBD`, or unresolved references remain.
- Type consistency:
  - The plan consistently uses `enrich_top_intercellular_edges`, `filter_mst_intercellular_edges`, `write_task6_summary`, `plot_top_intercellular_bar`, `plot_top_intercellular_subgraph`, and `export_task6_results`.
