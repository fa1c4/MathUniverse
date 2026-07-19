---
id: section-core-algorithm-3-3-turing-machines-a7f3df0
lang: cn
name: 图灵机
name_other: Turing Machines
name_cn: 图灵机
name_en: Turing Machines
kind: section
kind_label: 原文章节
branch: algebra
branch_name: 代数
summary: 本节围绕“图灵机”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“算法的发展”以及代数知识体系中的位置。
summary_cn: 本节围绕“图灵机”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“算法的发展”以及代数知识体系中的位置。
summary_en: Within “Algorithms,” this section develops the topic's definitions, questions, examples, and conceptual relationships
  for “Turing Machines.” It is indexed as part of Algebra and connected to the source hierarchy and every explicit cross-reference
  detected in the book.
intuition: ''
objects:
- Turing machine
- Entscheidungsproblem
- decision 问题
key_ideas: []
questions:
- 对象具有怎样的结构？
- 怎样分类对称性？
- 不同结构何时同构？
section: II.4 §3.3
book_page: 113
book_page_end: 113
pdf_page: 136
pdf_page_end: 136
author: Jean-Luc Chabert
status: null
status_cn: null
status_en: null
level: 4
value: 1.9200000000000002
color: '#f472b6'
keywords:
- 图灵机
- Turing Machines
- II.4 §3.3
- 算法的发展
- Algorithms
- Turing machine
- Entscheidungsproblem
- decision 问题
source_synopsis_en: ''
outline: []
parent: section-core-algorithm-3-does-an-algorithm-always-exist-6cdeae7
parent_article: history-algorithms
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: 184f9dfe68c5ac949638d0a1f2eb1bc71af4c7c187c206989d0019545f66c5ee
source_character_count: 1927
content_path: cn/algebra/section-core-algorithm-3-3-turing-machines-a7f3df0.md
relations:
- target: section-core-algorithm-3-does-an-algorithm-always-exist-6cdeae7
  type: belongs_to
  label: 归属
  note: “图灵机”是“算法总是存在吗？”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: section-field-computational-complexity-1-algorithms-and-computation-d53e029
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“图灵机”显式引用“Algorithms and Computation（IV.20 §1）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 136
  count: 1
  evidence_en:
  - sible. A description of Turing machines can be found in computational complexity [IV.20 §1]. Turing introduced his machines
    in response to a
- target: result-halting
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“图灵机”显式引用“停机问题不可解（V.20）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 136
  count: 1
  evidence_en:
  - question was no. His argument is outlined in the insolubility of the halting problem [V.20]. Properties of Algorithms
math_content_version: 0.5.0
source_catalog_id: section-core-algorithm-3-3-turing-machines-a7f3df0
definition_count: 2
theory_statement_count: 0
formula_count: 5
concept_marker_count: 3
expanded_reference_count: 2
formula_confidence:
  medium: 3
  high: 1
  low: 1
---

# 图灵机

> English: **Turing Machines**

## 概览

本节围绕“图灵机”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“算法的发展”以及代数知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**代数**
- 原书位置：**II.4 §3.3**
- 书中页码：**113**
- PDF 页码：**136**
- 作者：**Jean-Luc Chabert**
- 所属文章：**算法的发展** / Algorithms

## 核心问题

- 对象具有怎样的结构？
- 怎样分类对称性？
- 不同结构何时同构？

## 直接联系

- **归属** → **算法总是存在吗？**：“图灵机”是“算法总是存在吗？”之下的原文章节节点。
- **书内交叉引用** → **算法与计算**：原书在“图灵机”中显式指向“算法与计算”（聚合 1 次）。
- **书内交叉引用** → **停机问题不可解**：原书在“图灵机”中显式指向“停机问题不可解”（聚合 1 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# Turing Machines：完整数学理论卡

> English: **Turing Machines**

## 来源与覆盖

- **原书位置:** II.4 §3.3
- **数学分支:** algebra
- **定义陈述:** 2
- **理论陈述:** 0
- **公式:** 5
- **概念标记:** 3
- **显式引用:** 2

## 严谨定义与定义性陈述

### D1. Turing machine

- **英文术语:** Turing machine
- **证据位置:** PDF p.136; confidence `medium`

**中文结构化表述：** “Turing machine”的严格含义由下列英文陈述给出。

**原文严谨表述：**

> The primitive architecture of Turing machines does not make them any less powerful: it merely means that in practice they would be too cumbersome to program or to implement in hardware.

### D2. Turing machine

- **英文术语:** Turing machine
- **证据位置:** PDF p.136; confidence `high`

**中文结构化表述：** “Turing machine”的严格含义由下列英文陈述给出。

**原文严谨表述：**

> In order to think about this, Turing needed a precise notion of what constituted a “mechanical process.” Once he had defined Turing machines, he was able to show by means of a fairly straightforward diagonal argument that the answer to Hilbert’s question was no.


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. mathematical-expression · PDF p.136 · `medium`

$$
3 \cdot \cdot \cdot (n -1) \cdot n
$$

- **原始转写:** `3 · · · (n -1) · n`
- **英文上下文:** 3 · · · (n -1) · n. An obvious way of doing it is to note
- **转写说明:** fragment, residual prose, or long multi-line expression

### F2. recurrence · PDF p.136 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
= n \cdot (n -1)
```

- **原始转写:** `= n · (n -1)`
- **英文上下文:** the recurrence relation n! = n · (n -1)! and the ini-
- **转写说明:** clean mathematical typography

### F3. equation-or-identity · PDF p.136 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
(n) =
```

- **原始转写:** `(n) =`
- **英文上下文:** the result of a procedure that leads to n!, then fact(n) =
- **转写说明:** expression appears truncated

### F4. mathematical-expression · PDF p.136 · `medium`

$$
(n -1)
$$

- **原始转写:** `(n -1)`
- **英文上下文:** n × fact(n -1), which would be a recursive procedure.
- **转写说明:** fragment, residual prose, or long multi-line expression

### F5. mathematical-expression · PDF p.136 · `medium`

$$
(n-2)
$$

- **原始转写:** `(n-2)`
- **英文上下文:** fices to know how to obtain (n-2)!, and so on. Since one
- **转写说明:** fragment, residual prose, or long multi-line expression


## 定理、命题与理论陈述

本条目未检测到显式定理性陈述。

## 数学概念清单

- **Turing machine — Turing machine** · PDF p.136
- **Entscheidungsproblem — Entscheidungsproblem** · PDF p.136
- **decision 问题 — decision problem** · PDF p.136

## 展开的原书交叉引用

### R1. Algorithms and Computation (IV.20 §1)

- **对应英文:** Algorithms and Computation
- **图谱节点:** `section-field-computational-complexity-1-algorithms-and-computation-d53e029`
- **出现次数:** 1
- **证据 PDF 页:** 136
> 原文在 PDF 第 136 页显式引用“Algorithms and Computation（IV.20 §1）”。

### R2. 停机问题不可解 (V.20)

- **对应英文:** The Insolubility of the Halting Problem
- **图谱节点:** `result-halting`
- **出现次数:** 1
- **证据 PDF 页:** 136
> 原文在 PDF 第 136 页显式引用“停机问题不可解（V.20）”。


## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
