# Report Word Style Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Reformat `实验报告.md` into a more submission-ready, Word-like course report while preserving all validated experimental results and conclusions.

**Architecture:** Keep this change intentionally narrow: only rewrite the structure and wording inside `实验报告.md`, using the existing measured outputs and conclusions as fixed inputs. Improve the report by adding a more formal title page layout, abstract and keywords, clearer chapter hierarchy, stronger transition language, and removal of chat-style tail notes.

**Tech Stack:** Markdown

---

## File Structure

- Modify: `d:\桌面\XDUCS-courses\大三\生物信息学算法\实验报告.md`

## File Responsibilities

- `实验报告.md`: hold the final Word-style report text with formal structure, preserved results, and submission-ready wording.

### Task 1: Rewrite The Report Structure

**Files:**
- Modify: `d:\桌面\XDUCS-courses\大三\生物信息学算法\实验报告.md`

- [ ] **Step 1: Back up the existing report content in memory and identify the sections to preserve**

```text
- Preserve all reported numeric results from tasks 1-6
- Preserve formulas and main conclusions
- Preserve appendix file references
- Remove chat-tail text like “可以继续”
```

- [ ] **Step 2: Replace the current opening with a more formal title-page style block**

```markdown
# 基于图模型与最小生成树的癌细胞-T细胞通讯分析实验报告

课程名称：生物信息学算法

实验题目：基于图模型与最小生成树的癌细胞-T细胞通讯分析

姓名：__________

学号：__________

班级：__________

指导教师：__________

实验日期：__________
```

- [ ] **Step 3: Add abstract and keywords sections before the main body**

```markdown
## 摘要
[将现有摘要内容改写为 1 段正式摘要]

## 关键词
单细胞转录组；癌细胞；T细胞；配体-受体；图模型；最小生成树
```

- [ ] **Step 4: Rewrite the chapter headings into a more formal report hierarchy**

```markdown
## 一、实验目的
## 二、实验原理
## 三、实验数据与实验环境
## 四、实验方法与步骤
## 五、实验结果
## 六、结果分析与讨论
## 七、实验结论
## 八、附录
```

- [ ] **Step 5: Commit the structural rewrite**

```bash
git add 实验报告.md
git commit -m "docs: restructure report into word-style format"
```

### Task 2: Polish The Body Wording Without Changing Results

**Files:**
- Modify: `d:\桌面\XDUCS-courses\大三\生物信息学算法\实验报告.md`

- [ ] **Step 1: Rewrite the method and result transitions into formal report language**

```text
- Use phrases such as “实验结果表明”“由上述结果可知”“进一步分析可得”
- Keep all values unchanged
- Keep formulas unchanged
```

- [ ] **Step 2: Rewrite the discussion section into more formal academic prose**

```text
- Explain the difference between strongest intercellular edges and MST-retained intercellular edges
- Keep the discussion grounded in the existing outputs
- Avoid adding unsupported biological claims
```

- [ ] **Step 3: Remove remaining chat-oriented wording at the end of the file**

```text
- Delete “可以继续”
- Delete tool-offer style bullets
- Keep only report-facing appendix guidance
```

- [ ] **Step 4: Read the final file and verify consistency**

Run: read `实验报告.md`
Expected: the report reads like a course submission, with unchanged numeric results and no chat-style text

- [ ] **Step 5: Commit the wording polish**

```bash
git add 实验报告.md
git commit -m "docs: polish report wording for submission"
```

### Task 3: Final Verification

**Files:**
- Verify: `d:\桌面\XDUCS-courses\大三\生物信息学算法\实验报告.md`

- [ ] **Step 1: Check the final report still contains the required measured results**

```text
- Cancer matrix shape: 42113 x 300
- TCell matrix shape: 42113 x 100
- Ligand-receptor pairs: 1942
- Cancer/TCell HVG count: 1000 / 1000
- Cancer/TCell intracellular edges: 499500 / 499500
- Intercellular edges: 20, 7, total 27
- Graph node/edge counts: 2000 / 999027
- MSF edge count: 1999
- Best pair: HLA-A -> APLP2
```

- [ ] **Step 2: Check the final report now contains Word-style structural elements**

```text
- Title-page style opening
- Abstract
- Keywords
- Formal chapter headings
- No chat-style tail notes
```

- [ ] **Step 3: Run diagnostics on the Markdown file**

Run: diagnostics for `实验报告.md`
Expected: no formatting diagnostics

- [ ] **Step 4: If the review finds issues, make the minimal wording fix and reread the file**

```text
- Fix only structure or phrasing issues
- Do not alter validated results
```

- [ ] **Step 5: Commit the verified report**

```bash
git add 实验报告.md
git commit -m "docs: finalize word-style experiment report"
```

## Self-Review Checklist

- Spec coverage:
  - Title-page-like layout is covered by Task 1.
  - Abstract and keywords are covered by Task 1.
  - Formal wording improvements are covered by Task 2.
  - Removal of chat-tail text is covered by Task 2.
  - Final result-preservation verification is covered by Task 3.
- Placeholder scan:
  - No `TODO`, `TBD`, or unresolved references remain.
- Type consistency:
  - The plan consistently modifies only `实验报告.md` and preserves the measured experimental outputs.
