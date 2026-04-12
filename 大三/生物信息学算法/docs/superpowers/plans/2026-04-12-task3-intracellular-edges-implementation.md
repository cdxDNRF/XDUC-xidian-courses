# Task 3 Intracellular Edges Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Build the task 3 pipeline that reads the HVG matrices from task 1-2, computes intracellular Spearman correlations for `CancerCell` and `TCell`, converts them into edge lists, and applies separate MinMax-based weights.

**Architecture:** Keep task 3 isolated from the existing task 1-2 runner by extending `utils.py` with reusable HVG loading, edge extraction, and normalization helpers, then adding a separate `task3_main.py` entrypoint that reads the task 1-2 outputs and writes task 3 results. Add focused tests around correlation extraction, `NaN` filtering, and independent normalization behavior so the graph-facing edge tables are trustworthy before running on the real dataset.

**Tech Stack:** Python 3.x, pandas, numpy, scipy, pytest

---

## File Structure

- Modify: `d:\桌面\XDUCS-courses\大三\生物信息学算法\requirements.txt`
- Modify: `d:\桌面\XDUCS-courses\大三\生物信息学算法\utils.py`
- Create: `d:\桌面\XDUCS-courses\大三\生物信息学算法\task3_main.py`
- Modify: `d:\桌面\XDUCS-courses\大三\生物信息学算法\tests\test_utils.py`
- Create: `d:\桌面\XDUCS-courses\大三\生物信息学算法\results\task3\` at runtime if missing

## File Responsibilities

- `requirements.txt`: add the scientific dependency needed for Spearman computation.
- `utils.py`: load saved HVG matrices, compute Spearman matrices, extract upper-triangle edge lists, normalize edge weights, export task 3 files, and write a task 3 summary.
- `task3_main.py`: orchestrate the task 3 run from `results/task1_2/` into `results/task3/`.
- `tests/test_utils.py`: verify correctness of the new task 3 helpers with tiny synthetic matrices.

### Task 1: Add Task 3 Test Coverage

**Files:**
- Modify: `d:\桌面\XDUCS-courses\大三\生物信息学算法\tests\test_utils.py`
- Modify: `d:\桌面\XDUCS-courses\大三\生物信息学算法\requirements.txt`
- Test: `d:\桌面\XDUCS-courses\大三\生物信息学算法\tests\test_utils.py`

- [ ] **Step 1: Write the failing tests for task 3 helpers**

```python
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


def test_load_saved_hvg_matrix_restores_gene_index(tmp_path: Path) -> None:
    csv_path = tmp_path / "hvg.csv"
    csv_path.write_text(
        "gene,cell_1,cell_2\nGeneA,1,2\nGeneB,3,4\n",
        encoding="utf-8",
    )

    matrix = load_saved_hvg_matrix(csv_path)

    assert matrix.index.tolist() == ["GeneA", "GeneB"]
    assert matrix.columns.tolist() == ["cell_1", "cell_2"]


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
```

- [ ] **Step 2: Run the targeted tests to verify they fail**

Run: `python -m pytest tests/test_utils.py -v`
Expected: FAIL with import or attribute errors for missing task 3 helper functions

- [ ] **Step 3: Add `scipy` to the dependency manifest**

```text
pandas>=2.2
numpy>=1.26
scipy>=1.13
pytest>=8.0
```

- [ ] **Step 4: Install dependencies and rerun the failing tests**

Run: `python -m pip install -r requirements.txt`
Expected: `scipy` is installed or already satisfied

Run: `python -m pytest tests/test_utils.py -v`
Expected: FAIL only because the new task 3 helper functions are not implemented yet

- [ ] **Step 5: Commit the test updates**

```bash
git add requirements.txt tests/test_utils.py
git commit -m "test: add task3 intracellular edge coverage"
```

### Task 2: Implement HVG Loading and Correlation Utilities

**Files:**
- Modify: `d:\桌面\XDUCS-courses\大三\生物信息学算法\utils.py`
- Test: `d:\桌面\XDUCS-courses\大三\生物信息学算法\tests\test_utils.py`

- [ ] **Step 1: Add one failing test for correlation shape and index preservation**

```python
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
```

- [ ] **Step 2: Run the single test to verify it fails**

Run: `python -m pytest tests/test_utils.py::test_compute_spearman_correlation_matrix_returns_gene_by_gene_matrix -v`
Expected: FAIL because `compute_spearman_correlation_matrix` does not exist yet

- [ ] **Step 3: Implement the task 3 matrix helpers in `utils.py`**

```python
import numpy as np


def load_saved_hvg_matrix(file_path: str | Path) -> pd.DataFrame:
    matrix = pd.read_csv(file_path, index_col=0)
    if matrix.empty:
        raise ValueError("Saved HVG matrix is empty")
    matrix.index = pd.Index([str(gene).strip() for gene in matrix.index])
    matrix = matrix.apply(pd.to_numeric, errors="raise")
    if len(matrix.index) < 2:
        raise ValueError("At least 2 genes are required to form intracellular edges")
    return matrix


def compute_spearman_correlation_matrix(matrix: pd.DataFrame) -> pd.DataFrame:
    transposed = matrix.transpose()
    correlation_df = transposed.corr(method="spearman")
    return correlation_df
```

- [ ] **Step 4: Run the tests covering HVG loading and correlation matrix generation**

Run: `python -m pytest tests/test_utils.py -v`
Expected: PASS for matrix loading and correlation shape tests, FAIL only for still-missing edge/summary helpers

- [ ] **Step 5: Commit the matrix utility helpers**

```bash
git add utils.py tests/test_utils.py requirements.txt
git commit -m "feat: add task3 correlation matrix helpers"
```

### Task 3: Implement Edge Extraction and Independent Normalization

**Files:**
- Modify: `d:\桌面\XDUCS-courses\大三\生物信息学算法\utils.py`
- Modify: `d:\桌面\XDUCS-courses\大三\生物信息学算法\tests\test_utils.py`
- Test: `d:\桌面\XDUCS-courses\大三\生物信息学算法\tests\test_utils.py`

- [ ] **Step 1: Add a failing test that checks stronger correlations get lower weights**

```python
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
```

- [ ] **Step 2: Run the single test to verify it fails**

Run: `python -m pytest tests/test_utils.py::test_apply_minmax_weights_maps_stronger_edges_to_lower_weights -v`
Expected: FAIL because `apply_minmax_weights` is not implemented yet

- [ ] **Step 3: Implement edge extraction and MinMax weighting**

```python
def extract_intracellular_edges(correlation_df: pd.DataFrame) -> tuple[pd.DataFrame, int]:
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
```

- [ ] **Step 4: Run the utility test suite**

Run: `python -m pytest tests/test_utils.py -v`
Expected: PASS for all edge extraction and weighting tests

- [ ] **Step 5: Commit the edge helpers**

```bash
git add utils.py tests/test_utils.py
git commit -m "feat: add task3 intracellular edge weighting"
```

### Task 4: Implement Task 3 Export and Summary Output

**Files:**
- Modify: `d:\桌面\XDUCS-courses\大三\生物信息学算法\utils.py`
- Modify: `d:\桌面\XDUCS-courses\大三\生物信息学算法\tests\test_utils.py`
- Test: `d:\桌面\XDUCS-courses\大三\生物信息学算法\tests\test_utils.py`

- [ ] **Step 1: Add a failing test for task 3 export layout**

```python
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
```

- [ ] **Step 2: Run the test to verify it fails**

Run: `python -m pytest tests/test_utils.py::test_export_task3_results_writes_edge_files -v`
Expected: FAIL because `export_task3_results` does not exist yet

- [ ] **Step 3: Implement export and summary helpers**

```python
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
```

- [ ] **Step 4: Run the full utility tests**

Run: `python -m pytest tests/test_utils.py -v`
Expected: PASS for all tests including task 3 export and summary coverage

- [ ] **Step 5: Commit the task 3 output helpers**

```bash
git add utils.py tests/test_utils.py
git commit -m "feat: export task3 intracellular edge outputs"
```

### Task 5: Build the Real Task 3 Runner

**Files:**
- Create: `d:\桌面\XDUCS-courses\大三\生物信息学算法\task3_main.py`
- Modify: `d:\桌面\XDUCS-courses\大三\生物信息学算法\utils.py`
- Test: manual run against real task 1-2 outputs

- [ ] **Step 1: Add a smoke test that composes the task 3 helpers**

```python
def test_task3_helpers_compose_into_edge_outputs(tmp_path: Path) -> None:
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
```

- [ ] **Step 2: Run the smoke test to verify the helper chain works**

Run: `python -m pytest tests/test_utils.py::test_task3_helpers_compose_into_edge_outputs -v`
Expected: PASS after Task 4

- [ ] **Step 3: Implement `task3_main.py`**

```python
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
```

- [ ] **Step 4: Run the real task 3 pipeline**

Run: `python task3_main.py`
Expected: creates `results/task3/cancer_intracellular_edges.csv`, `results/task3/tcell_intracellular_edges.csv`, and `results/task3/summary.txt` without traceback

- [ ] **Step 5: Commit the task 3 runner**

```bash
git add task3_main.py utils.py
git commit -m "feat: run task3 intracellular edge pipeline"
```

### Task 6: Final Verification and Handoff

**Files:**
- Verify outputs: `d:\桌面\XDUCS-courses\大三\生物信息学算法\results\task3\`
- Modify if needed: `d:\桌面\XDUCS-courses\大三\生物信息学算法\utils.py`
- Modify if needed: `d:\桌面\XDUCS-courses\大三\生物信息学算法\task3_main.py`

- [ ] **Step 1: Run the complete validation commands**

```bash
python -m pytest tests/test_utils.py -v
python task3_main.py
```

Expected: all tests PASS, task 3 finishes successfully, and all expected files exist under `results/task3/`

- [ ] **Step 2: Inspect the task 3 summary for the required fields**

```text
Cancer gene count: ...
TCell gene count: ...
Cancer edge count: ...
TCell edge count: ...
Cancer NaN edge count: ...
TCell NaN edge count: ...
Cancer abs rho range: ... to ...
TCell abs rho range: ... to ...
```

- [ ] **Step 3: Confirm the output respects task 3 scope**

```text
- Contains only intracellular edge lists
- No ligand-receptor matching
- No `/CancerCell` or `/TCell` suffix binding yet
- No MST code
```

- [ ] **Step 4: If verification exposes issues, make the minimal fix and rerun the exact failed command**

```bash
python -m pytest tests/test_utils.py -v
python task3_main.py
```

- [ ] **Step 5: Commit the verified task 3 baseline**

```bash
git add requirements.txt utils.py tests/test_utils.py task3_main.py results/task3
git commit -m "chore: verify task3 intracellular outputs"
```

## Self-Review Checklist

- Spec coverage:
  - HVG matrix reuse is covered by Task 2 and Task 5.
  - Spearman matrix computation is covered by Task 2.
  - Unique upper-triangle edge extraction is covered by Task 3.
  - Separate MinMax normalization is covered by Task 3 and validated again in Task 6.
  - Task 3 outputs and summary files are covered by Task 4 and Task 5.
- Placeholder scan:
  - No `TODO`, `TBD`, or unresolved references remain.
- Type consistency:
  - The plan consistently uses `load_saved_hvg_matrix`, `compute_spearman_correlation_matrix`, `extract_intracellular_edges`, `apply_minmax_weights`, `export_task3_results`, and `write_task3_summary`.
