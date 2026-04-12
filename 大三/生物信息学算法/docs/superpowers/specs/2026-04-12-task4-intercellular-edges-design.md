# 任务 4：细胞间边权计算设计文档

## 1. 目标

本设计文档仅覆盖实验任务 4：计算细胞间边权重（Intercellular Edges）。

在任务 1-3 已完成的基础上，本轮目标是：

- 利用配体-受体数据库在 `CancerCell` 与 `TCell` 之间匹配潜在通讯边。
- 同时计算两个方向的细胞间通讯：
  - `Cancer ligand -> T receptor`
  - `T ligand -> Cancer receptor`
- 基于两端基因在各自细胞群中的平均表达计算边强度。
- 使用 `weight = 1 - MinMax(product)` 将强通讯边映射为更小的图边代价。

本轮输出将作为任务 5 全图合并和 MST 提取的另一类核心输入。

## 2. 范围

### 2.1 本轮实现

- 读取任务 1-2 的 HVG 结果。
- 读取原始 `CancerCell` 与 `TCell` 表达矩阵。
- 读取配体-受体数据库。
- 在 HVG 集合约束下匹配双向细胞间边。
- 计算配体均值、受体均值及乘积。
- 对全部细胞间候选边共用一个 Intercellular MinMax 归一化池。
- 输出双向边列表文件与摘要文件。

### 2.2 本轮不实现

- 细胞内边重新计算。
- 节点后缀 `/CancerCell`、`/TCell` 的最终命名绑定。
- 全图合并。
- MST 计算。
- 可视化。

## 3. 输入来源

任务 4 同时依赖原始输入文件与任务 1-2 输出文件。

### 3.1 原始输入

- `InputData/LungTumor_CancerCell_GeneExpression.csv`
- `InputData/LungTumor_TCell_GeneExpression.csv`
- `InputData/LigandReceptor_Human.txt`

### 3.2 任务 1-2 输出

- `results/task1_2/lung_cancer_top1000_genes.csv`
- `results/task1_2/lung_tcell_top1000_genes.csv`

其中：

- 原始表达矩阵用于计算基因在对应细胞群中的平均表达。
- HVG 基因列表用于限制任务 4 的候选节点集合，使之与任务 3 和后续任务 5 的图节点体系保持一致。

## 4. 核心设计决策

### 4.1 双向都算

本轮默认同时构建两类细胞间边：

- `Cancer ligand -> T receptor`
- `T ligand -> Cancer receptor`

这样做的原因是：

- 通讯方向更完整。
- 后续可以在 MST 或结果分析阶段再筛关键方向。
- 避免在任务 4 阶段过早丢失信息。

### 4.2 只在 HVG 集合内匹配

候选边只保留满足以下条件的配体-受体对：

- `Cancer -> T` 方向：ligand 必须出现在 `Cancer HVG`，receptor 必须出现在 `TCell HVG`
- `T -> Cancer` 方向：ligand 必须出现在 `TCell HVG`，receptor 必须出现在 `Cancer HVG`

这样做的原因是：

- 与任务 3 的节点集合一致。
- 后续任务 5 构图时无需再做额外交集。
- 保持整张复合图的节点总量受控。

### 4.3 表达均值回到原始矩阵计算

虽然边的节点集合由 HVG 约束，但表达均值仍从原始表达矩阵读取，而不是从 HVG 子矩阵推导。

这样做的原因是：

- 原始矩阵本来就包含这些 HVG 基因。
- 表达均值定义上应基于对应细胞群全部细胞，而不是任务 3 的中间边结果。
- 能保持与实验题目中 `Mean_ligand * Mean_receptor` 的定义一致。

## 5. 输出设计

输出目录建议为：

- `results/task4/`

输出文件建议至少包含：

- `cancer_to_t_intercellular_edges.csv`
- `t_to_cancer_intercellular_edges.csv`
- `summary.txt`

每个边文件建议包含以下字段：

- `source`
- `target`
- `ligand`
- `receptor`
- `source_cell_type`
- `target_cell_type`
- `ligand_mean`
- `receptor_mean`
- `product`
- `weight`

字段说明：

- `source`、`target` 暂时保留原始基因名。
- `ligand`、`receptor` 明确保留数据库角色，便于后续结果解释。
- `source_cell_type`、`target_cell_type` 用于区分方向。
- `product = ligand_mean * receptor_mean`
- `weight` 为归一化后的图边代价，越小表示通讯越强。

`summary.txt` 至少记录：

- `Cancer -> T` 边数
- `T -> Cancer` 边数
- Intercellular 候选边总数
- `product` 的最小值与最大值

## 6. 核心算法设计

### 6.1 基因均值计算

先分别基于原始表达矩阵计算：

- `cancer_gene_mean[gene] = gene 在所有 CancerCell 列中的平均表达`
- `tcell_gene_mean[gene] = gene 在所有 TCell 列中的平均表达`

这一步只做一次，后续边构造直接查表。

### 6.2 配体-受体匹配

遍历 `LigandReceptor_Human.txt` 中的每一对 `(ligand, receptor)`：

- 若 ligand 属于 `Cancer HVG` 且 receptor 属于 `TCell HVG`，则生成一条 `Cancer -> T` 候选边。
- 若 ligand 属于 `TCell HVG` 且 receptor 属于 `Cancer HVG`，则生成一条 `T -> Cancer` 候选边。

同一个数据库条目可能同时命中两个方向，也可能只命中一个方向。

### 6.3 边强度定义

对每条候选边计算：

- `ligand_mean`
- `receptor_mean`
- `product = ligand_mean * receptor_mean`

题意中细胞间边权的基础分数即为该乘积，因此：

- `product` 越大，潜在通讯越强。
- 后续归一化后应得到更小的 `weight`。

### 6.4 权重定义

对所有细胞间候选边的 `product` 建立一个统一的 Intercellular 归一化池：

- `normalized = (x - min_x) / (max_x - min_x)`
- `weight = 1 - normalized`

这意味着：

- `Cancer -> T` 和 `T -> Cancer` 两个方向共享同一个 Intercellular MinMax 池。
- 细胞间边与任务 3 的细胞内边严格隔离，绝不混合归一化。

## 7. 归一化规则

本轮至少应明确存在三个不同层次的权重池：

- Cancer intracellular pool
- TCell intracellular pool
- Intercellular pool

其中：

- 任务 3 已分别实现前两个池。
- 任务 4 只负责第三个池。

严禁出现以下错误做法：

- 将 `Cancer -> T` 单独归一化、`T -> Cancer` 再单独归一化。
- 将任务 3 的 `spearman_abs` 与任务 4 的 `product` 混在一起归一化。

## 8. 边界情况处理

### 8.1 找不到匹配的配体-受体对

若在 HVG 约束下某个方向完全没有匹配边：

- 不直接报错。
- 对应方向输出空表头文件。
- 在摘要中明确记录边数为 0。

### 8.2 全部乘积相同

若全部细胞间候选边的 `product` 完全相同，则 `max_x == min_x`。处理策略：

- 将全部边的 `weight` 设为 `0.0`

理由：

- 所有候选边强度一致，不需要人为拉开差异。

### 8.3 均值为 0

如果 ligand 或 receptor 的平均表达为 0，则：

- `product = 0`
- 该边仍然保留在输出中

这样做的原因是：

- 它仍是一个合法的数据库匹配边，只是强度很弱。
- 后续排序或 MST 过程中自然会因权重大而不占优。

## 9. 实现结构建议

继续沿用轻量结构，在现有代码基础上扩展。

### 9.1 `utils.py`

新增职责建议包括：

- 读取任务 1-2 导出的 HVG 基因列表。
- 计算原始表达矩阵的基因均值。
- 根据配体-受体表和 HVG 集合构造双向细胞间边。
- 对全部细胞间边执行统一 MinMax 归一化。
- 导出任务 4 结果。

### 9.2 入口文件

推荐新增独立入口：

- `task4_main.py`

原因：

- 保持任务 1、任务 3、任务 4 可独立重复运行。
- 更方便实验报告中分步骤展示。
- 避免现有 `main.py` 和 `task3_main.py` 的职责继续膨胀。

## 10. 推荐方案比较

### 方案 A：HVG 集合内双向匹配，并用原始矩阵均值

优点：

- 与现有节点体系一致。
- 后续构图最顺畅。
- 实现逻辑清楚。

缺点：

- 会丢失不在 HVG 中的部分配体-受体边。

### 方案 B：原始矩阵全量匹配，再和图节点做交集

优点：

- 更接近先全量分析再裁剪。

缺点：

- 实现更绕。
- 结果最终仍要回到 HVG 节点集合。

### 方案 C：原始矩阵全量匹配，不受 HVG 约束

优点：

- 细胞间边最全。

缺点：

- 与任务 3 的节点体系脱节。
- 任务 5 合图会显著复杂化。

本轮采用方案 A。

## 11. 测试与验证

建议验证分为两层：

### 11.1 小样例测试

用小型人工矩阵与小型配体-受体表验证：

- 双向边能被正确识别。
- `ligand_mean` 与 `receptor_mean` 计算正确。
- `product` 计算正确。
- 空方向边可正常导出。
- 全部乘积相同时不会报错。

### 11.2 真实数据运行验证

对 `LungTumor` 执行任务 4 后，应检查：

- 两个方向的边文件均成功生成。
- 文件字段完整。
- `weight` 位于 `[0, 1]`。
- `product` 越大的边，`weight` 越小。

## 12. 成功标准

当以下条件全部满足时，任务 4 视为设计达标：

- 能从原始表达矩阵与任务 1-2 HVG 输出共同生成细胞间边。
- 能同时输出 `Cancer -> T` 与 `T -> Cancer` 两个方向的边表。
- 能正确使用 `Mean_ligand * Mean_receptor` 计算边强度。
- 能确保两个方向共用一个 Intercellular 归一化池。
- 能确保细胞间边与细胞内边严格分离归一化。
- 输出文件能直接衔接任务 5 的图合并步骤。
