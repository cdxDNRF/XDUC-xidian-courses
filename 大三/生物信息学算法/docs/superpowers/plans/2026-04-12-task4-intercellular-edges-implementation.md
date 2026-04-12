# Task 4 Intercellular Edges Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Build the task 4 pipeline that reads HVG gene lists plus raw Cancer/TCell expression matrices, matches bidirectional ligand-receptor pairs inside the HVG-constrained node set, and exports normalized intercellular edge lists.

**Architecture:** Extend `utils.py` with focused helpers for loading HVG gene lists, computing per-cell-type gene means from raw matrices, constructing `Cancer -> T` and `T -> Cancer` edge tables from the ligand-receptor database, and applying one shared intercellular MinMax pool across both directions. Keep execution isolated in a dedicated `task4_main.py` entrypoint so tasks 1, 3, and 4 remain independently rerunnable and easy to verify in the experiment workflow.

**Tech Stack:** Python 3.x, pandas, numpy, scipy, pytest

---

## File Structure

- Modify: `d:\桌面\XDUCS-courses\大三\生物信息学算法\utils.py`
- Create: `d:\桌面\XDUCS-courses\大三\生物信息学算法\task4_main.py`
- Modify: `d:\桌面\XDUCS-courses\大三\生物信息学算法\tests\test_utils.py`
- Reuse: `d:\桌面\XDUCS-courses\大三\生物信息学算法\requirements.txt`
- Create: `d:\桌面\XDUCS-courses\大三\生物信息学算法\results\task4\` at runtime if missing

## File Responsibilities

- `utils.py`: load HVG gene lists, compute gene means, construct directional intercellular edge tables, apply one shared MinMax normalization pool, export task 4 outputs, and write a task 4 summary.
- `task4_main.py`: orchestrate raw input loading plus task 1-2 output reuse, run both intercellular directions, normalize them together, and export the final files.
- `tests/test_utils.py`: verify directional matching, mean/product computation, shared normalization, zero-edge directions, and task 4 export behavior.

### Task 1: Add Task 4 Test Coverage

**Files:**
- Modify: `d:\桌面\XDUCS-courses\大三\生物信息学算法\tests\test_utils.py`
- Test: `d:\桌面\XDUCS-courses\大三\生物信息学算法\tests\test_utils.py`

- [ ] **Step 1: Write failing tests for HVG gene list loading and gene means**

```python
def test_load_hvg_gene_list_returns_gene_names(tmp_path: Path) -> None:
    csv_path = tmp_path / "genes.csv"
    csv_path.write_text(
        "gene,variance\nGeneA,3.0\nGeneB,2.0\n",
        encoding="utf-8",
    )

    genes = load_hvg_gene_list(csv_path)

    assert genes == {"GeneA", "GeneB"}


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
```

- [ ] **Step 2: Run the test file to verify it fails**

Run: `python -m pytest tests/test_utils.py -v`
Expected: FAIL because `load_hvg_gene_list` and `compute_gene_mean_expression` do not exist yet

- [ ] **Step 3: Add directional matching tests**

```python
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
```

- [ ] **Step 4: Run the test file again to confirm failures remain implementation-only**

Run: `python -m pytest tests/test_utils.py -v`
Expected: FAIL only for missing task 4 helper functions

- [ ] **Step 5: Commit the task 4 tests**

```bash
git add tests/test_utils.py
git commit -m "test: add task4 intercellular edge coverage"
```

### Task 2: Implement HVG Gene List Loading and Mean Computation

**Files:**
- Modify: `d:\桌面\XDUCS-courses\大三\生物信息学算法\utils.py`
- Test: `d:\桌面\XDUCS-courses\大三\生物信息学算法\tests\test_utils.py`

- [ ] **Step 1: Add one failing test for empty HVG list handling**

```python
def test_load_hvg_gene_list_rejects_empty_file(tmp_path: Path) -> None:
    csv_path = tmp_path / "genes.csv"
    csv_path.write_text("gene,variance\n", encoding="utf-8")

    with pytest.raises(ValueError, match="HVG gene list is empty"):
        load_hvg_gene_list(csv_path)
```

- [ ] **Step 2: Run the single test to verify it fails**

Run: `python -m pytest tests/test_utils.py::test_load_hvg_gene_list_rejects_empty_file -v`
Expected: FAIL because `load_hvg_gene_list` is not implemented yet

- [ ] **Step 3: Implement the task 4 loading helpers**

```python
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
```

- [ ] **Step 4: Run the utility tests**

Run: `python -m pytest tests/test_utils.py -v`
Expected: PASS for HVG gene list and mean computation tests, FAIL only for still-missing directional edge helpers

- [ ] **Step 5: Commit the loading helpers**

```bash
git add utils.py tests/test_utils.py
git commit -m "feat: add task4 hvg loading helpers"
```

### Task 3: Implement Bidirectional Intercellular Edge Construction

**Files:**
- Modify: `d:\桌面\XDUCS-courses\大三\生物信息学算法\utils.py`
- Modify: `d:\桌面\XDUCS-courses\大三\生物信息学算法\tests\test_utils.py`
- Test: `d:\桌面\XDUCS-courses\大三\生物信息学算法\tests\test_utils.py`

- [ ] **Step 1: Add a failing test for empty directional outputs**

```python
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
```

- [ ] **Step 2: Run the targeted test to verify it fails**

Run: `python -m pytest tests/test_utils.py::test_build_intercellular_edges_returns_empty_tables_when_no_hvg_match -v`
Expected: FAIL because `build_intercellular_edges` does not exist yet

- [ ] **Step 3: Implement bidirectional edge construction**

```python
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

        if ligand in cancer_hvg_genes and receptor in tcell_hvg_genes:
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

        if ligand in tcell_hvg_genes and receptor in cancer_hvg_genes:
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
```

- [ ] **Step 4: Run the test suite**

Run: `python -m pytest tests/test_utils.py -v`
Expected: PASS for directional matching tests, FAIL only for missing shared-normalization and export helpers

- [ ] **Step 5: Commit the edge construction helpers**

```bash
git add utils.py tests/test_utils.py
git commit -m "feat: add task4 bidirectional edge builder"
```

### Task 4: Implement Shared Intercellular Normalization and Output Helpers

**Files:**
- Modify: `d:\桌面\XDUCS-courses\大三\生物信息学算法\utils.py`
- Modify: `d:\桌面\XDUCS-courses\大三\生物信息学算法\tests\test_utils.py`
- Test: `d:\桌面\XDUCS-courses\大三\生物信息学算法\tests\test_utils.py`

- [ ] **Step 1: Add failing tests for shared normalization and export**

```python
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
```

- [ ] **Step 2: Run the tests to verify they fail**

Run: `python -m pytest tests/test_utils.py -v`
Expected: FAIL because `apply_intercellular_weights` and `export_task4_results` do not exist yet

- [ ] **Step 3: Implement shared normalization, export, and summary helpers**

```python
def apply_intercellular_weights(
    cancer_to_t_df: pd.DataFrame,
    t_to_cancer_df: pd.DataFrame,
) -> tuple[pd.DataFrame, pd.DataFrame, float, float]:
    combined_df = pd.concat([cancer_to_t_df, t_to_cancer_df], ignore_index=True)
    if combined_df.empty:
        weighted_columns = list(cancer_to_t_df.columns) + ["weight"]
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
            weighted_df["weight"] = pd.Series(dtype=float)
            return weighted_df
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
```

- [ ] **Step 4: Run the full tests**

Run: `python -m pytest tests/test_utils.py -v`
Expected: PASS for all task 4 utility tests

- [ ] **Step 5: Commit the task 4 output helpers**

```bash
git add utils.py tests/test_utils.py
git commit -m "feat: add task4 shared normalization helpers"
```

### Task 5: Build the Real Task 4 Runner

**Files:**
- Create: `d:\桌面\XDUCS-courses\大三\生物信息学算法\task4_main.py`
- Modify: `d:\桌面\XDUCS-courses\大三\生物信息学算法\utils.py`
- Test: manual run against real inputs

- [ ] **Step 1: Add a smoke test that composes the task 4 helpers**

```python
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
```

- [ ] **Step 2: Run the smoke test to verify the chain works**

Run: `python -m pytest tests/test_utils.py::test_task4_helpers_compose_into_weighted_directional_edges -v`
Expected: PASS after Task 4

- [ ] **Step 3: Implement `task4_main.py`**

```python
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
```

- [ ] **Step 4: Run the real task 4 pipeline**

Run: `python task4_main.py`
Expected: creates `results/task4/cancer_to_t_intercellular_edges.csv`, `results/task4/t_to_cancer_intercellular_edges.csv`, and `results/task4/summary.txt` without traceback

- [ ] **Step 5: Commit the task 4 runner**

```bash
git add task4_main.py utils.py
git commit -m "feat: run task4 intercellular edge pipeline"
```

### Task 6: Final Verification and Handoff

**Files:**
- Verify outputs: `d:\桌面\XDUCS-courses\大三\生物信息学算法\results\task4\`
- Modify if needed: `d:\桌面\XDUCS-courses\大三\生物信息学算法\utils.py`
- Modify if needed: `d:\桌面\XDUCS-courses\大三\生物信息学算法\task4_main.py`

- [ ] **Step 1: Run the complete validation commands**

```bash
python -m pytest tests/test_utils.py -v
python task4_main.py
```

Expected: all tests PASS, task 4 completes successfully, and all expected files exist under `results/task4/`

- [ ] **Step 2: Inspect the task 4 summary for the required fields**

```text
Cancer to T edge count: ...
T to Cancer edge count: ...
Total intercellular edge count: ...
Intercellular product range: ... to ...
```

- [ ] **Step 3: Confirm the output respects task 4 scope**

```text
- Contains only intercellular edge lists
- Uses HVG-constrained matching
- Uses one shared intercellular normalization pool
- No MST code
```

- [ ] **Step 4: If verification exposes issues, make the minimal fix and rerun the exact failed command**

```bash
python -m pytest tests/test_utils.py -v
python task4_main.py
```

- [ ] **Step 5: Commit the verified task 4 baseline**

```bash
git add utils.py tests/test_utils.py task4_main.py results/task4
git commit -m "chore: verify task4 intercellular outputs"
```

## Self-Review Checklist

- Spec coverage:
  - Raw matrix mean computation is covered by Task 2 and Task 5.
  - HVG-constrained bidirectional matching is covered by Task 3 and Task 5.
  - Shared intercellular normalization is covered by Task 4 and validated again in Task 6.
  - Directional output files and summary export are covered by Task 4 and Task 5.
- Placeholder scan:
  - No `TODO`, `TBD`, or unresolved references remain.
- Type consistency:
  - The plan consistently uses `load_hvg_gene_list`, `compute_gene_mean_expression`, `build_intercellular_edges`, `apply_intercellular_weights`, `export_task4_results`, and `write_task4_summary`.
