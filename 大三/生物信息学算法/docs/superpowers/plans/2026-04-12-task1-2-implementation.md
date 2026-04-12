# Task 1-2 Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Build the first working iteration of the cancer-T cell communication pipeline that loads `LungTumor` expression data and the ligand-receptor table, then selects the top 1000 high-variance genes for `CancerCell` and `TCell` separately.

**Architecture:** Keep the implementation intentionally small: `utils.py` contains all file I/O, validation, variance ranking, and output-writing helpers, while `main.py` orchestrates one dataset run from inputs to exported results. Add one focused test file that uses tiny synthetic files to verify parsing, variance ranking, and edge-case handling without depending on the large real datasets.

**Tech Stack:** Python 3.x, pandas, numpy, pytest

---

## File Structure

- Create: `d:\桌面\XDUCS-courses\大三\生物信息学算法\requirements.txt`
- Create: `d:\桌面\XDUCS-courses\大三\生物信息学算法\utils.py`
- Create: `d:\桌面\XDUCS-courses\大三\生物信息学算法\main.py`
- Create: `d:\桌面\XDUCS-courses\大三\生物信息学算法\tests\test_utils.py`
- Create: `d:\桌面\XDUCS-courses\大三\生物信息学算法\results\task1_2\` at runtime if missing

## File Responsibilities

- `requirements.txt`: pin the small dependency set needed for tasks 1-2 and tests.
- `utils.py`: implement data loading, validation, HVG ranking, and result export helpers.
- `main.py`: define dataset paths for `LungTumor`, call the helpers, and print a readable summary.
- `tests/test_utils.py`: verify `utils.py` behavior against small synthetic inputs.

### Task 1: Add Focused Utility Tests

**Files:**
- Create: `d:\桌面\XDUCS-courses\大三\生物信息学算法\tests\test_utils.py`
- Create: `d:\桌面\XDUCS-courses\大三\生物信息学算法\requirements.txt`
- Test: `d:\桌面\XDUCS-courses\大三\生物信息学算法\tests\test_utils.py`

- [ ] **Step 1: Write the failing test**

```python
from pathlib import Path

import pandas as pd
import pytest

from utils import load_expression_matrix, load_ligand_receptor_table, select_top_variable_genes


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
```

- [ ] **Step 2: Run test to verify it fails**

Run: `python -m pytest tests/test_utils.py -v`
Expected: FAIL with `ModuleNotFoundError: No module named 'utils'`

- [ ] **Step 3: Add the dependency manifest needed for implementation and tests**

```text
pandas>=2.2
numpy>=1.26
pytest>=8.0
```

- [ ] **Step 4: Run test again to confirm the failure is now only missing implementation**

Run: `python -m pytest tests/test_utils.py -v`
Expected: FAIL with import or attribute errors for missing functions in `utils.py`

- [ ] **Step 5: Commit the test scaffold**

```bash
git add requirements.txt tests/test_utils.py
git commit -m "test: add utilities coverage for task 1-2"
```

### Task 2: Implement Data Loading and HVG Ranking Utilities

**Files:**
- Create: `d:\桌面\XDUCS-courses\大三\生物信息学算法\utils.py`
- Modify: `d:\桌面\XDUCS-courses\大三\生物信息学算法\tests\test_utils.py`
- Test: `d:\桌面\XDUCS-courses\大三\生物信息学算法\tests\test_utils.py`

- [ ] **Step 1: Write one more failing test for summary export behavior**

```python
def test_write_summary_creates_human_readable_report(tmp_path: Path) -> None:
    from utils import write_summary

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
```

- [ ] **Step 2: Run test to verify it fails**

Run: `python -m pytest tests/test_utils.py::test_write_summary_creates_human_readable_report -v`
Expected: FAIL with `ImportError` or `AttributeError` because `write_summary` does not exist yet

- [ ] **Step 3: Implement `utils.py` with the minimal working helpers**

```python
from __future__ import annotations

from pathlib import Path

import pandas as pd


def load_expression_matrix(file_path: str | Path) -> pd.DataFrame:
    matrix = pd.read_csv(file_path, index_col=0)
    matrix.index = matrix.index.astype(str).str.strip()

    if matrix.index.isnull().any() or (matrix.index == "").any():
        raise ValueError("Gene names cannot be empty")

    if matrix.index.duplicated().any():
        raise ValueError("Duplicate gene names found")

    matrix = matrix.apply(pd.to_numeric, errors="raise")
    return matrix


def load_ligand_receptor_table(file_path: str | Path) -> pd.DataFrame:
    table = pd.read_csv(file_path, sep="\t", header=None)
    if table.shape[1] != 2:
        raise ValueError("Ligand-receptor file must contain exactly 2 columns")

    table.columns = ["ligand", "receptor"]
    return table


def select_top_variable_genes(
    matrix: pd.DataFrame, top_n: int = 1000
) -> tuple[pd.DataFrame, pd.DataFrame, pd.DataFrame]:
    variances = matrix.var(axis=1)
    ranked = variances.sort_values(ascending=False)
    top_ranked = ranked.head(min(top_n, len(ranked)))

    all_variance_df = ranked.rename("variance").reset_index()
    all_variance_df.columns = ["gene", "variance"]

    top_variance_df = top_ranked.rename("variance").reset_index()
    top_variance_df.columns = ["gene", "variance"]

    hvg_matrix = matrix.loc[top_ranked.index].copy()
    return all_variance_df, top_variance_df, hvg_matrix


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
```

- [ ] **Step 4: Run the utility tests to verify they pass**

Run: `python -m pytest tests/test_utils.py -v`
Expected: PASS for all utility tests

- [ ] **Step 5: Commit the utility implementation**

```bash
git add utils.py tests/test_utils.py requirements.txt
git commit -m "feat: implement data loading and hvg utilities"
```

### Task 3: Add Result Export Helpers for Task 1-2 Outputs

**Files:**
- Modify: `d:\桌面\XDUCS-courses\大三\生物信息学算法\utils.py`
- Modify: `d:\桌面\XDUCS-courses\大三\生物信息学算法\tests\test_utils.py`
- Test: `d:\桌面\XDUCS-courses\大三\生物信息学算法\tests\test_utils.py`

- [ ] **Step 1: Write the failing test for result export layout**

```python
def test_export_task1_2_results_writes_expected_files(tmp_path: Path) -> None:
    from utils import export_task1_2_results

    top_variance_df = pd.DataFrame(
        {"gene": ["GeneA", "GeneB"], "variance": [4.0, 1.0]}
    )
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
```

- [ ] **Step 2: Run the single test to verify it fails**

Run: `python -m pytest tests/test_utils.py::test_export_task1_2_results_writes_expected_files -v`
Expected: FAIL because `export_task1_2_results` does not exist yet

- [ ] **Step 3: Implement the result export helper**

```python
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
    cancer_hvg_matrix.to_csv(output_dir / "lung_cancer_hvg_matrix.csv")
    tcell_hvg_matrix.to_csv(output_dir / "lung_tcell_hvg_matrix.csv")
```

- [ ] **Step 4: Run the full utility test suite**

Run: `python -m pytest tests/test_utils.py -v`
Expected: PASS for all tests including export coverage

- [ ] **Step 5: Commit the export helpers**

```bash
git add utils.py tests/test_utils.py
git commit -m "feat: add task 1-2 result export helpers"
```

### Task 4: Implement the End-to-End Runner for `LungTumor`

**Files:**
- Create: `d:\桌面\XDUCS-courses\大三\生物信息学算法\main.py`
- Modify: `d:\桌面\XDUCS-courses\大三\生物信息学算法\utils.py`
- Test: manual run against real data

- [ ] **Step 1: Add a smoke test that proves the export building blocks compose correctly**

```python
def test_run_task1_2_pipeline_creates_summary_and_outputs(tmp_path: Path) -> None:
    from utils import export_task1_2_results, write_summary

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
```

- [ ] **Step 2: Run the smoke test to verify current helpers are enough**

Run: `python -m pytest tests/test_utils.py::test_run_task1_2_pipeline_creates_summary_and_outputs -v`
Expected: PASS after Task 3, confirming the orchestration building blocks are ready

- [ ] **Step 3: Implement `main.py` to run the real dataset**

```python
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
        cancer_matrix, top_n=TOP_N
    )
    tcell_all_variance_df, tcell_top_variance_df, tcell_hvg_matrix = select_top_variable_genes(
        tcell_matrix, top_n=TOP_N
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
```

- [ ] **Step 4: Run the real pipeline and verify outputs**

Run: `python main.py`
Expected: Prints dataset summary and creates these files under `results/task1_2/`: `lung_cancer_top1000_genes.csv`, `lung_tcell_top1000_genes.csv`, `lung_cancer_gene_variance.csv`, `lung_tcell_gene_variance.csv`, `lung_cancer_hvg_matrix.csv`, `lung_tcell_hvg_matrix.csv`, `summary.txt`

- [ ] **Step 5: Commit the orchestrator**

```bash
git add main.py utils.py
git commit -m "feat: run lungtumor task 1-2 pipeline"
```

### Task 5: Final Verification and Handoff

**Files:**
- Modify if needed: `d:\桌面\XDUCS-courses\大三\生物信息学算法\main.py`
- Modify if needed: `d:\桌面\XDUCS-courses\大三\生物信息学算法\utils.py`
- Verify outputs: `d:\桌面\XDUCS-courses\大三\生物信息学算法\results\task1_2\`

- [ ] **Step 1: Run the full checks**

```bash
python -m pytest tests/test_utils.py -v
python main.py
```

Expected: all tests PASS, the script completes without traceback, and the `results/task1_2/` directory contains all expected CSV and summary files

- [ ] **Step 2: Inspect the summary file for the required fields**

```text
Dataset: LungTumor
Cancer matrix shape: ...
TCell matrix shape: ...
Ligand-receptor pairs: ...
Cancer HVG count: ...
TCell HVG count: ...
```

- [ ] **Step 3: Confirm scope boundaries are still correct**

```text
- No Spearman correlation code
- No MinMax normalization code
- No MST code
- No BreastTumor or ColonTumor batch execution
```

- [ ] **Step 4: If verification exposes issues, make the minimal fix and rerun the exact failed command**

```bash
python -m pytest tests/test_utils.py -v
python main.py
```

- [ ] **Step 5: Commit the verified task 1-2 baseline**

```bash
git add main.py utils.py tests/test_utils.py requirements.txt results/task1_2
git commit -m "chore: verify task 1-2 baseline outputs"
```

## Self-Review Checklist

- Spec coverage:
  - Data loading is covered by Task 2 and Task 4.
  - HVG ranking is covered by Task 1, Task 2, and Task 4.
  - Output files and summary export are covered by Task 3 and Task 4.
  - Runtime validation of task boundaries is covered by Task 5.
- Placeholder scan:
  - No `TODO`, `TBD`, or unresolved references remain.
- Type consistency:
  - The plan consistently uses `load_expression_matrix`, `load_ligand_receptor_table`, `select_top_variable_genes`, `export_task1_2_results`, and `write_summary`.
  - `select_top_variable_genes` always returns `all_variance_df`, `top_variance_df`, and `hvg_matrix` in that order.
