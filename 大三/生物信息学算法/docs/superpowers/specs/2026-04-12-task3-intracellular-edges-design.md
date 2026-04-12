# 任务 3：细胞内边权计算设计文档

## 1. 目标

本设计文档仅覆盖实验任务 3：计算细胞内边权重（Intracellular Edges）。

在任务 1-2 已完成的基础上，本轮目标是：

- 读取 `LungTumor` 的癌细胞与 T 细胞 HVG 子矩阵。
- 分别计算两组 HVG 基因之间的 Spearman 相关系数。
- 对相关系数取绝对值。
- 分别基于各自的相关强度池执行 MinMax 归一化。
- 按 `weight = 1 - MinMax(|rho|)` 生成细胞内边列表。

本轮输出将作为后续全图构建和 MST 提取的直接输入之一。

## 2. 范围

### 2.1 本轮实现

- 从 `results/task1_2/` 读取：
  - `lung_cancer_hvg_matrix.csv`
  - `lung_tcell_hvg_matrix.csv`
- 分别为 `CancerCell` 和 `TCell` 计算基因两两之间的 Spearman 相关性。
- 仅保留无向边所需的唯一基因对。
- 为每条边保存原始相关强度与最终权重。
- 输出面向后续构图的边列表文件。

### 2.2 本轮不实现

- 配体-受体匹配与细胞间边计算。
- 全图合并。
- 节点后缀 `/CancerCell`、`/TCell` 的最终命名绑定。
- MST 提取与可视化。

## 3. 输入来源

任务 3 直接复用任务 1-2 的结果文件，不重新计算 HVG。

输入文件：

- `results/task1_2/lung_cancer_hvg_matrix.csv`
- `results/task1_2/lung_tcell_hvg_matrix.csv`

文件约束：

- 行表示基因。
- 列表示单细胞。
- 第一列为基因名索引。
- 每个矩阵默认包含 1000 个基因；如果任务 1-2 因有效基因数不足而少于 1000，则任务 3 应自动适配。

## 4. 输出设计

输出目录建议为：

- `results/task3/`

输出文件：

- `cancer_intracellular_edges.csv`
- `tcell_intracellular_edges.csv`
- `summary.txt`

其中边列表文件建议包含以下字段：

- `source`
- `target`
- `spearman`
- `spearman_abs`
- `weight`

字段含义：

- `source` 和 `target` 为基因名。
- `spearman` 为原始 Spearman 相关系数，可正可负。
- `spearman_abs` 为 `|rho|`。
- `weight` 为 MinMax 归一化后的图边代价，越小表示相关性越强。

`summary.txt` 至少记录：

- Cancer 边数
- TCell 边数
- 各自基因数
- 各自 `|rho|` 的最小值与最大值

## 5. 核心算法设计

### 5.1 相关矩阵计算方式

推荐流程：

1. 读取 HVG 子矩阵。
2. 转置为“行=细胞，列=基因”的结构。
3. 使用 pandas 或 scipy 计算基因列之间的 Spearman 相关矩阵。
4. 得到对称矩阵后，仅提取上三角区域对应的唯一基因对。

选择这一方案的原因：

- 逻辑直接。
- 便于人工核查完整相关矩阵是否合理。
- 最终仍然输出边列表，更适合后续构图与 MST。

### 5.2 唯一边提取规则

为了构造无向图，需要避免重复边和自环：

- 不保留 `(gene_i, gene_i)` 这类自环。
- 对 `(gene_i, gene_j)` 与 `(gene_j, gene_i)` 只保留一个。
- 实现上通过遍历相关矩阵上三角区域完成。

### 5.3 权重定义

对每条边先计算：

- `spearman = rho`
- `spearman_abs = abs(rho)`

然后分别对 Cancer 与 TCell 各自的 `spearman_abs` 边集合做 MinMax 归一化：

- `normalized = (x - min_x) / (max_x - min_x)`
- `weight = 1 - normalized`

该定义保证：

- 相关性越强，`spearman_abs` 越大，`weight` 越小。
- 后续 MST 更容易保留强相关边。

## 6. 归一化隔离规则

这是本实验的重要约束：

- `CancerCell` 的细胞内边只使用 `CancerCell` 自身全部 `spearman_abs` 值做 MinMax。
- `TCell` 的细胞内边只使用 `TCell` 自身全部 `spearman_abs` 值做 MinMax。
- 两组之间绝不混合归一化。
- 未来任务 4 的细胞间边也必须单独建立自己的归一化池。

换言之，本轮至少存在两个独立归一化池：

- Cancer intracellular pool
- TCell intracellular pool

## 7. 边界情况处理

### 7.1 常数基因

若某个基因在所有细胞中的表达恒定，Spearman 相关可能返回 `NaN`。处理策略：

- 保留该基因参与流程，但对产生的 `NaN` 相关边不进入输出边列表。
- 在摘要中可记录被过滤的 `NaN` 边数量。

### 7.2 全部相关强度相同

若某一组的所有 `spearman_abs` 完全相同，则 `max_x == min_x`，常规 MinMax 会除零。处理策略：

- 将该组所有边的 `normalized` 视为 `1.0`
- 从而 `weight = 0.0`

理由：

- 在这种情况下所有边强度完全一致，不需要人为制造差异。

### 7.3 输入矩阵为空或基因数不足

- 若 HVG 矩阵为空，直接报错停止。
- 若基因数少于 2，则无法形成边，也应报错并给出明确提示。

## 8. 实现结构建议

继续沿用当前轻量结构，在现有 `utils.py` 和 `main.py` 基础上扩展。

### 8.1 `utils.py`

新增职责建议包括：

- 读取带索引的 HVG 矩阵输出文件。
- 计算 Spearman 相关矩阵。
- 从上三角提取唯一边。
- 对边表执行 MinMax 归一化。
- 导出任务 3 结果。

### 8.2 `main.py`

可以采用两种做法之一：

- 在当前 `main.py` 中新增“执行到任务 3”的顺序流程。
- 或新增独立入口，例如 `task3_main.py`。

推荐在当前阶段新增独立入口文件，原因是：

- 任务 1-2 与任务 3 可以分别运行。
- 更容易在实验报告中展示分步结果。
- 不会让 `main.py` 过早承担过多职责。

## 9. 推荐方案比较

### 方案 A：完整相关矩阵 + 上三角提边列表

优点：

- 实现直接。
- 便于调试。
- 与数学定义贴合。

缺点：

- 中间会生成完整相关矩阵，占用一定内存。

### 方案 B：逐对基因直接计算并写边

优点：

- 输出目标明确。

缺点：

- 实现复杂。
- 纯 Python 双重循环通常更慢。

### 方案 C：只输出完整矩阵

优点：

- 最容易检查。

缺点：

- 不适合直接用于后续构图。

本轮采用方案 A。

## 10. 测试与验证

建议验证分为两层：

### 10.1 小样例测试

使用小型人工矩阵验证：

- 相关矩阵维度正确。
- 边数应为 `n * (n - 1) / 2`。
- `weight` 单调反映 `spearman_abs` 强弱。
- `NaN` 边会被过滤。
- 当 `max == min` 时不会报错。

### 10.2 真实数据运行验证

对 `LungTumor` 执行任务 3 后，应检查：

- Cancer 和 TCell 均成功输出边列表。
- 两个边文件非空。
- `weight` 取值位于 `[0, 1]`。
- 强相关边对应更小权重。

## 11. 成功标准

当以下条件全部满足时，任务 3 视为设计达标：

- 能从任务 1-2 的 HVG 输出文件直接读取输入。
- 能分别生成 Cancer 与 TCell 的细胞内边列表。
- 能正确使用 `1 - MinMax(|rho|)` 定义权重。
- 能保证 Cancer 与 TCell 的归一化池完全隔离。
- 输出文件能直接衔接任务 5 的图构建步骤。
