# Task 5 Graph And MST Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Build the task 5 pipeline that merges intracellular and intercellular edge tables into one composite graph, applies cell-type-qualified node naming, extracts a minimum spanning forest, and exports graph-level analysis files.

**Architecture:** Extend `utils.py` with graph-facing helpers that standardize the four edge files into one schema, suffix node names with cell types, build a `networkx.Graph()` while resolving duplicate undirected edges by minimum weight, extract the minimum spanning forest, and export graph and summary outputs. Keep execution isolated in `task5_main.py` so tasks 3, 4, and 5 remain independently rerunnable and easy to verify against the experiment workflow.

**Tech Stack:** Python 3.x, pandas, numpy, scipy, networkx, pytest

---

## File Structure

- Modify: `d:\桌面\XDUCS-courses\大三\生物信息学算法\requirements.txt`
- Modify: `d:\桌面\XDUCS-courses\大三\生物信息学算法\utils.py`
- Create: `d:\桌面\XDUCS-courses\大三\生物信息学算法\task5_main.py`
- Modify: `d:\桌面\XDUCS-courses\大三\生物信息学算法\tests\test_utils.py`
- Create: `d:\桌面\XDUCS-courses\大三\生物信息学算法\results\task5\` at runtime if missing

## File Responsibilities

- `requirements.txt`: add the graph library dependency.
- `utils.py`: normalize task 3 and task 4 edges into one graph schema, build the graph, extract the minimum spanning forest, sort top intercellular edges, and write task 5 result files plus summary output.
- `task5_main.py`: read task 3 and task 4 outputs, call the graph helpers, and export task 5 results.
- `tests/test_utils.py`: verify node suffixing, duplicate-edge resolution, non-connected graph handling, MST extraction, and top-10 intercellular ranking.

### Task 1: Add Task 5 Test Coverage

**Files:**
- Modify: `d:\桌面\XDUCS-courses\大三\生物信息学算法\tests\test_utils.py`
- Modify: `d:\桌面\XDUCS-courses\大三\生物信息学算法\requirements.txt`
- Test: `d:\桌面\XDUCS-courses\大三\生物信息学算法\tests\test_utils.py`

- [ ] **Step 1: Write failing tests for intracellular and intercellular edge standardization**

```python
def test_standardize_intracellular_edges_adds_cell_suffixes() -> None:
    edges_df = pd.DataFrame(
        {
            "source": ["GeneA"],
            "target": ["GeneB"],
            "weight": [0.2],
        }
    )

    standardized_df = standardize_intracellular_edges(edges_df, cell_type="CancerCell")

    assert standardized_df["source"].iloc[0] == "GeneA/CancerCell"
    assert standardized_df["target"].iloc[0] == "GeneB/CancerCell"
    assert standardized_df["edge_type"].iloc[0] == "intracellular"
    assert standardized_df["cell_type"].iloc[0] == "CancerCell"


def test_standardize_intercellular_edges_uses_source_and_target_cell_types() -> None:
    edges_df = pd.DataFrame(
        {
            "source": ["LigA"],
            "target": ["RecT"],
            "ligand": ["LigA"],
            "receptor": ["RecT"],
            "source_cell_type": ["CancerCell"],
            "target_cell_type": ["TCell"],
            "weight": [0.1],
        }
    )

    standardized_df = standardize_intercellular_edges(edges_df)

    assert standardized_df["source"].iloc[0] == "LigA/CancerCell"
    assert standardized_df["target"].iloc[0] == "RecT/TCell"
    assert standardized_df["edge_type"].iloc[0] == "intercellular"
```

- [ ] **Step 2: Run the test file to verify it fails**

Run: `python -m pytest tests/test_utils.py -v`
Expected: FAIL because `standardize_intracellular_edges` and `standardize_intercellular_edges` do not exist yet

- [ ] **Step 3: Add the graph dependency to `requirements.txt`**

```text
pandas>=2.2
numpy>=1.26
scipy>=1.13
networkx>=3.3
pytest>=8.0
```

- [ ] **Step 4: Install dependencies and rerun the tests**

Run: `python -m pip install -r requirements.txt`
Expected: `networkx` is installed or already satisfied

Run: `python -m pytest tests/test_utils.py -v`
Expected: FAIL only for missing task 5 helper functions

- [ ] **Step 5: Commit the test scaffold**

```bash
git add requirements.txt tests/test_utils.py
git commit -m "test: add task5 graph normalization coverage"
```

### Task 2: Implement Edge Standardization Helpers

**Files:**
- Modify: `d:\桌面\XDUCS-courses\大三\生物信息学算法\utils.py`
- Test: `d:\桌面\XDUCS-courses\大三\生物信息学算法\tests\test_utils.py`

- [ ] **Step 1: Add one failing test for preserving ligand-receptor metadata**

```python
def test_standardize_intercellular_edges_preserves_ligand_receptor_columns() -> None:
    edges_df = pd.DataFrame(
        {
            "source": ["LigA"],
            "target": ["RecT"],
            "ligand": ["LigA"],
            "receptor": ["RecT"],
            "source_cell_type": ["CancerCell"],
            "target_cell_type": ["TCell"],
            "weight": [0.1],
        }
    )

    standardized_df = standardize_intercellular_edges(edges_df)

    assert standardized_df["ligand"].iloc[0] == "LigA"
    assert standardized_df["receptor"].iloc[0] == "RecT"
```

- [ ] **Step 2: Run the single test to verify it fails**

Run: `python -m pytest tests/test_utils.py::test_standardize_intercellular_edges_preserves_ligand_receptor_columns -v`
Expected: FAIL because `standardize_intercellular_edges` does not exist yet

- [ ] **Step 3: Implement graph edge standardization helpers**

```python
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
        ["source", "target", "weight", "edge_type", "cell_type", "ligand", "receptor", "source_cell_type", "target_cell_type"]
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
        ["source", "target", "weight", "edge_type", "cell_type", "ligand", "receptor", "source_cell_type", "target_cell_type"]
    ]
```

- [ ] **Step 4: Run the utility tests**

Run: `python -m pytest tests/test_utils.py -v`
Expected: PASS for edge standardization tests, FAIL only for still-missing graph construction helpers

- [ ] **Step 5: Commit the standardization helpers**

```bash
git add utils.py tests/test_utils.py requirements.txt
git commit -m "feat: add task5 edge standardization helpers"
```

### Task 3: Implement Graph Construction With Duplicate Resolution

**Files:**
- Modify: `d:\桌面\XDUCS-courses\大三\生物信息学算法\utils.py`
- Modify: `d:\桌面\XDUCS-courses\大三\生物信息学算法\tests\test_utils.py`
- Test: `d:\桌面\XDUCS-courses\大三\生物信息学算法\tests\test_utils.py`

- [ ] **Step 1: Add failing tests for duplicate-edge resolution and graph stats**

```python
def test_build_composite_graph_keeps_lower_weight_for_duplicate_undirected_edges() -> None:
    graph_edges_df = pd.DataFrame(
        [
            {"source": "GeneA/CancerCell", "target": "GeneB/CancerCell", "weight": 0.5, "edge_type": "intracellular", "cell_type": "CancerCell", "ligand": pd.NA, "receptor": pd.NA, "source_cell_type": pd.NA, "target_cell_type": pd.NA},
            {"source": "GeneB/CancerCell", "target": "GeneA/CancerCell", "weight": 0.2, "edge_type": "intracellular", "cell_type": "CancerCell", "ligand": pd.NA, "receptor": pd.NA, "source_cell_type": pd.NA, "target_cell_type": pd.NA},
        ]
    )

    graph = build_composite_graph(graph_edges_df)

    assert graph.number_of_edges() == 1
    assert graph["GeneA/CancerCell"]["GeneB/CancerCell"]["weight"] == 0.2


def test_summarize_graph_returns_node_edge_and_component_counts() -> None:
    graph_edges_df = pd.DataFrame(
        [
            {"source": "GeneA/CancerCell", "target": "GeneB/CancerCell", "weight": 0.2, "edge_type": "intracellular", "cell_type": "CancerCell", "ligand": pd.NA, "receptor": pd.NA, "source_cell_type": pd.NA, "target_cell_type": pd.NA},
            {"source": "GeneC/TCell", "target": "GeneD/TCell", "weight": 0.3, "edge_type": "intracellular", "cell_type": "TCell", "ligand": pd.NA, "receptor": pd.NA, "source_cell_type": pd.NA, "target_cell_type": pd.NA},
        ]
    )

    graph = build_composite_graph(graph_edges_df)
    summary = summarize_graph(graph)

    assert summary["node_count"] == 4
    assert summary["edge_count"] == 2
    assert summary["component_count"] == 2
```

- [ ] **Step 2: Run the tests to verify they fail**

Run: `python -m pytest tests/test_utils.py -v`
Expected: FAIL because `build_composite_graph` and `summarize_graph` do not exist yet

- [ ] **Step 3: Implement graph construction helpers**

```python
import networkx as nx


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
```

- [ ] **Step 4: Run the utility tests**

Run: `python -m pytest tests/test_utils.py -v`
Expected: PASS for graph construction tests, FAIL only for still-missing MST/export helpers

- [ ] **Step 5: Commit the graph construction helpers**

```bash
git add utils.py tests/test_utils.py
git commit -m "feat: add task5 graph construction helpers"
```

### Task 4: Implement Minimum Spanning Forest Extraction And Output Helpers

**Files:**
- Modify: `d:\桌面\XDUCS-courses\大三\生物信息学算法\utils.py`
- Modify: `d:\桌面\XDUCS-courses\大三\生物信息学算法\tests\test_utils.py`
- Test: `d:\桌面\XDUCS-courses\大三\生物信息学算法\tests\test_utils.py`

- [ ] **Step 1: Add failing tests for MSF extraction and top intercellular ranking**

```python
def test_extract_minimum_spanning_forest_returns_n_minus_components_edges() -> None:
    graph_edges_df = pd.DataFrame(
        [
            {"source": "GeneA/CancerCell", "target": "GeneB/CancerCell", "weight": 0.2, "edge_type": "intracellular", "cell_type": "CancerCell", "ligand": pd.NA, "receptor": pd.NA, "source_cell_type": pd.NA, "target_cell_type": pd.NA},
            {"source": "GeneB/CancerCell", "target": "GeneC/CancerCell", "weight": 0.5, "edge_type": "intracellular", "cell_type": "CancerCell", "ligand": pd.NA, "receptor": pd.NA, "source_cell_type": pd.NA, "target_cell_type": pd.NA},
            {"source": "GeneA/CancerCell", "target": "GeneC/CancerCell", "weight": 0.8, "edge_type": "intracellular", "cell_type": "CancerCell", "ligand": pd.NA, "receptor": pd.NA, "source_cell_type": pd.NA, "target_cell_type": pd.NA},
        ]
    )

    graph = build_composite_graph(graph_edges_df)
    msf = extract_minimum_spanning_forest(graph)

    assert msf.number_of_edges() == 2


def test_get_top_intercellular_edges_returns_sorted_top_n() -> None:
    graph_edges_df = pd.DataFrame(
        [
            {"source": "LigA/CancerCell", "target": "RecT/TCell", "weight": 0.3, "edge_type": "intercellular", "cell_type": pd.NA, "ligand": "LigA", "receptor": "RecT", "source_cell_type": "CancerCell", "target_cell_type": "TCell"},
            {"source": "LigB/CancerCell", "target": "RecX/TCell", "weight": 0.1, "edge_type": "intercellular", "cell_type": pd.NA, "ligand": "LigB", "receptor": "RecX", "source_cell_type": "CancerCell", "target_cell_type": "TCell"},
            {"source": "GeneA/CancerCell", "target": "GeneB/CancerCell", "weight": 0.2, "edge_type": "intracellular", "cell_type": "CancerCell", "ligand": pd.NA, "receptor": pd.NA, "source_cell_type": pd.NA, "target_cell_type": pd.NA},
        ]
    )

    top_edges_df = get_top_intercellular_edges(graph_edges_df, top_n=1)

    assert len(top_edges_df) == 1
    assert top_edges_df["ligand"].iloc[0] == "LigB"
```

- [ ] **Step 2: Run the tests to verify they fail**

Run: `python -m pytest tests/test_utils.py -v`
Expected: FAIL because `extract_minimum_spanning_forest` and `get_top_intercellular_edges` do not exist yet

- [ ] **Step 3: Implement MSF extraction and export helpers**

```python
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
```

- [ ] **Step 4: Run the full utility tests**

Run: `python -m pytest tests/test_utils.py -v`
Expected: PASS for task 5 utility tests

- [ ] **Step 5: Commit the MST and export helpers**

```bash
git add utils.py tests/test_utils.py
git commit -m "feat: add task5 mst and export helpers"
```

### Task 5: Build The Real Task 5 Runner

**Files:**
- Create: `d:\桌面\XDUCS-courses\大三\生物信息学算法\task5_main.py`
- Modify: `d:\桌面\XDUCS-courses\大三\生物信息学算法\utils.py`
- Test: manual run against real task 3 and task 4 outputs

- [ ] **Step 1: Add a smoke test that composes the task 5 helper chain**

```python
def test_task5_helpers_compose_into_graph_outputs() -> None:
    cancer_intracellular_df = pd.DataFrame({"source": ["GeneA"], "target": ["GeneB"], "weight": [0.2]})
    tcell_intracellular_df = pd.DataFrame({"source": ["GeneC"], "target": ["GeneD"], "weight": [0.3]})
    cancer_to_t_df = pd.DataFrame(
        {
            "source": ["LigA"],
            "target": ["RecT"],
            "ligand": ["LigA"],
            "receptor": ["RecT"],
            "source_cell_type": ["CancerCell"],
            "target_cell_type": ["TCell"],
            "weight": [0.1],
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
            "weight": [0.4],
        }
    )

    full_graph_edges_df = pd.concat(
        [
            standardize_intracellular_edges(cancer_intracellular_df, "CancerCell"),
            standardize_intracellular_edges(tcell_intracellular_df, "TCell"),
            standardize_intercellular_edges(cancer_to_t_df),
            standardize_intercellular_edges(t_to_cancer_df),
        ],
        ignore_index=True,
    )
    graph = build_composite_graph(full_graph_edges_df)
    msf = extract_minimum_spanning_forest(graph)
    msf_edges_df = graph_to_edge_dataframe(msf)

    assert graph.number_of_nodes() >= 4
    assert len(msf_edges_df) > 0
```

- [ ] **Step 2: Run the smoke test to verify the chain works**

Run: `python -m pytest tests/test_utils.py::test_task5_helpers_compose_into_graph_outputs -v`
Expected: PASS after Task 4

- [ ] **Step 3: Implement `task5_main.py`**

```python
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
```

- [ ] **Step 4: Run the real task 5 pipeline**

Run: `python task5_main.py`
Expected: creates `results/task5/full_graph_edges.csv`, `results/task5/mst_edges.csv`, `results/task5/top10_intercellular_edges.csv`, and `results/task5/summary.txt` without traceback

- [ ] **Step 5: Commit the task 5 runner**

```bash
git add task5_main.py utils.py
git commit -m "feat: run task5 graph and mst pipeline"
```

### Task 6: Final Verification And Handoff

**Files:**
- Verify outputs: `d:\桌面\XDUCS-courses\大三\生物信息学算法\results\task5\`
- Modify if needed: `d:\桌面\XDUCS-courses\大三\生物信息学算法\utils.py`
- Modify if needed: `d:\桌面\XDUCS-courses\大三\生物信息学算法\task5_main.py`

- [ ] **Step 1: Run the complete validation commands**

```bash
python -m pytest tests/test_utils.py -v
python task5_main.py
```

Expected: all tests PASS, task 5 completes successfully, and all expected files exist under `results/task5/`

- [ ] **Step 2: Inspect the task 5 summary for the required fields**

```text
Node count: ...
Edge count: ...
Component count: ...
MSF edge count: ...
MSF intercellular edge count: ...
Graph intercellular edge count: ...
```

- [ ] **Step 3: Confirm the output respects task 5 scope**

```text
- Uses task 3 and task 4 outputs directly
- Applies `/CancerCell` and `/TCell` node suffixes
- Outputs a minimum spanning forest when graph is disconnected
- Uses full-graph intercellular edges for the top-10 ranking
```

- [ ] **Step 4: If verification exposes issues, make the minimal fix and rerun the exact failed command**

```bash
python -m pytest tests/test_utils.py -v
python task5_main.py
```

- [ ] **Step 5: Commit the verified task 5 baseline**

```bash
git add requirements.txt utils.py tests/test_utils.py task5_main.py results/task5
git commit -m "chore: verify task5 graph and mst outputs"
```

## Self-Review Checklist

- Spec coverage:
  - Node suffix naming is covered by Task 2 and Task 5.
  - Duplicate-edge minimum-weight resolution is covered by Task 3.
  - MSF extraction is covered by Task 4 and Task 5.
  - Top-10 intercellular ranking from the full graph is covered by Task 4 and Task 5.
  - Task 5 output files and summary export are covered by Task 4 and Task 5.
- Placeholder scan:
  - No `TODO`, `TBD`, or unresolved references remain.
- Type consistency:
  - The plan consistently uses `standardize_intracellular_edges`, `standardize_intercellular_edges`, `build_composite_graph`, `summarize_graph`, `extract_minimum_spanning_forest`, `graph_to_edge_dataframe`, `get_top_intercellular_edges`, `write_task5_summary`, and `export_task5_results`.
