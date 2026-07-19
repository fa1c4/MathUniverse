---
id: section-application-biology-9-phylogenetics-and-graph-theory-f42e967
lang: cn
name: 系统发育学与图论
name_other: Phylogenetics and Graph Theory
name_cn: 系统发育学与图论
name_en: Phylogenetics and Graph Theory
kind: section
kind_label: 原文章节
branch: applications
branch_name: 跨学科应用
summary: 本节围绕“系统发育学与图论”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“数学生物学”以及跨学科应用知识体系中的位置。
summary_cn: 本节围绕“系统发育学与图论”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“数学生物学”以及跨学科应用知识体系中的位置。
summary_en: Within “Mathematical Biology,” this section develops the topic's definitions, questions, examples, and conceptual
  relationships for “Phylogenetics and Graph Theory.” It is indexed as part of Applications & Interdisciplinary Mathematics
  and connected to the source hierarchy and every explicit cross-reference detected in the book.
intuition: ''
objects:
- tree
- 根
- rooted
- leaves
- rooted phylogenetic
- tree
- character
- convex
- 相容
- perfect phylogeny 问题
- Screening
- Cancer：理论，分析与设计
key_ideas: []
questions:
- 现实系统如何建模？
- 模型的假设和误差是什么？
- 数学结构如何产生可操作结论？
section: VII.2 §9
book_page: 846
book_page_end: 847
pdf_page: 869
pdf_page_end: 870
author: Michael C. Reed
status: null
status_cn: null
status_en: null
level: 3
value: 2.45
color: '#84cc16'
keywords:
- 系统发育学与图论
- Phylogenetics and Graph Theory
- VII.2 §9
- 数学生物学
- Mathematical Biology
- tree
- 根
- rooted
- leaves
- rooted phylogenetic
- character
- convex
- 相容
- perfect phylogeny 问题
- Screening
- Cancer：理论，分析与设计
source_synopsis_en: ''
outline: []
parent: application-biology
parent_article: application-biology
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: 4bf3e7469dc004f3cdc8743dac27aa9d88fb853a4392ebdf3c84c201ab4e4576
source_character_count: 5315
content_path: cn/applications/section-application-biology-9-phylogenetics-and-graph-theory-f42e967.md
relations:
- target: application-biology
  type: belongs_to
  label: 归属
  note: “系统发育学与图论”是“数学生物学”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: concept-graphs
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“系统发育学与图论”显式引用“图（III.34）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 869
  count: 1
  evidence_en:
  - natural when thinking about such questions to draw directed graphs [III.34] in which the vertices, V , are species (past
    or present) and an edge from species ν 1
math_content_version: 0.5.0
source_catalog_id: section-application-biology-9-phylogenetics-and-graph-theory-f42e967
definition_count: 8
theory_statement_count: 0
formula_count: 4
concept_marker_count: 12
expanded_reference_count: 1
formula_confidence:
  high: 4
---

# 系统发育学与图论

> English: **Phylogenetics and Graph Theory**

## 概览

本节围绕“系统发育学与图论”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“数学生物学”以及跨学科应用知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**跨学科应用**
- 原书位置：**VII.2 §9**
- 书中页码：**846**
- PDF 页码：**869**
- 作者：**Michael C. Reed**
- 所属文章：**数学生物学** / Mathematical Biology

## 核心问题

- 现实系统如何建模？
- 模型的假设和误差是什么？
- 数学结构如何产生可操作结论？

## 直接联系

- **归属** → **数学生物学**：“系统发育学与图论”是“数学生物学”之下的原文章节节点。
- **书内交叉引用** → **图**：原书在“系统发育学与图论”中显式指向“图”（聚合 1 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# Phylogenetics and Graph Theory：完整数学理论卡

> English: **Phylogenetics and Graph Theory**

## 来源与覆盖

- **原书位置:** VII.2 §9
- **数学分支:** applications
- **定义陈述:** 8
- **理论陈述:** 0
- **公式:** 4
- **概念标记:** 12
- **显式引用:** 1

## 严谨定义与定义性陈述

### D1. tree

- **英文术语:** tree
- **证据位置:** PDF p.869-870; confidence `high`

**中文结构化表述：** 原文将该对象命名为“tree”；严格条件见英文陈述。

**原文严谨表述：**

> A connected graph with no cycles is called a tree.

### D2. rooted

- **英文术语:** rooted
- **证据位置:** PDF p.869-870; confidence `high`

**中文结构化表述：** 当满足以下条件时，称该对象为“rooted”： we distinguish a particular vertex, ρ, and call it the root, then the tree is called rooted 。

**原文严谨表述：**

> If we distinguish a particular vertex, ρ, and call it the root, then the tree is called rooted.

### D3. leaves

- **英文术语:** leaves
- **证据位置:** PDF p.869-870; confidence `medium`

**中文结构化表述：** “leaves”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> The vertices of the tree that have degree one (i.e., have only one attached edge) are called leaves.

### D4. Definition 4

- **英文术语:** Definition 4
- **证据位置:** PDF p.869-870; confidence `medium`

**中文结构化表述：** “”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> We say that ν 1 ⩽ ν 2 if the path from ρ to ν 2 contains ν 1 (see figure 2).

### D5. rooted phylogenetic

- **英文术语:** rooted phylogenetic
- **证据位置:** PDF p.869-870; confidence `high`

**中文结构化表述：** 原文将该对象命名为“rooted phylogenetic”；严格条件见英文陈述。

**原文严谨表述：**

> Such a tree is called a rooted phylogenetic X -tree.

### D6. character

- **英文术语:** character
- **证据位置:** PDF p.869-870; confidence `high`

**中文结构化表述：** 当满足以下条件时，称该对象为“character”： f can be extended to a function f ¯ from V to C in such a way that for every c ∈ C, the subset f ¯ - 1 (c) of V is a connected subgraph of the tree。

**原文严谨表述：**

> A character is called convex if f can be extended to a function f ¯ from V to C in such a way that for every c ∈ C, the subset f ¯ - 1 (c) of V is a connected subgraph of the tree.

### D7. 相容

- **英文术语:** compatible
- **证据位置:** PDF p.869-870; confidence `high`

**中文结构化表述：** 当满足以下条件时，称该对象为“相容”： there exists a phylogenetic tree on which they are all convex。

**原文严谨表述：**

> A collection of characters is called compatible if there exists a phylogenetic tree on which they are all convex.

### D8. perfect phylogeny 问题

- **英文术语:** perfect phylogeny problem
- **证据位置:** PDF p.869-870; confidence `high`

**中文结构化表述：** 当满足以下条件时，称该对象为“perfect phylogeny 问题”： this is the case and finding an algorithm for constructing such a tree (or a minimal such tree) is called the perfect phylogeny problem 。

**原文严谨表述：**

> Determining when this is the case and finding an algorithm for constructing such a tree (or a minimal such tree) is called the perfect phylogeny problem.


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. mathematical-expression · PDF p.869 · `high`

$$
(c)^{- 1}
$$

- **原始转写:** `-1(c)`
- **英文上下文:** subset f¯-1(c) of V is a connected subgraph of the tree.
- **转写说明:** clean mathematical typography

### F2. inequality · PDF p.869 · `high`

$$
\nu _{1} \le \nu _{2}
$$

- **原始转写:** `ν1 ⩽ν2`
- **英文上下文:** tex ν. We say that ν1 ⩽ν2 if the path from ρ to ν2
- **转写说明:** clean mathematical typography

### F3. mathematical-expression · PDF p.870 · `high`

$$
x, y \in X
$$

- **原始转写:** `x, y ∈X`
- **英文上下文:** VII.2. Mathematical Biology on the discussion with the surgical team with immedilike an algorithm to construct the tree and the weights.
- **转写说明:** clean mathematical typography

### F4. equation-or-identity · PDF p.870 · `high`

$$
\delta (x, y) = d_{w} (x, y)
$$

- **原始转写:** `δ(x, y) = dw(x, y)`
- **英文上下文:** VII.2. Mathematical Biology on the discussion with the surgical team with immedilike an algorithm to construct the tree and the weights.
- **转写说明:** clean mathematical typography


## 定理、命题与理论陈述

本条目未检测到显式定理性陈述。

## 数学概念清单

- **tree — tree** · PDF p.869
- **根 — root** · PDF p.869
- **rooted — rooted** · PDF p.869
- **leaves — leaves** · PDF p.869
- **rooted phylogenetic — rooted phylogenetic** · PDF p.869
- **tree — -tree** · PDF p.869
- **character — character** · PDF p.869
- **convex — convex** · PDF p.869
- **相容 — compatible** · PDF p.869
- **perfect phylogeny 问题 — perfect phylogeny problem** · PDF p.869
- **Screening — Screening for** · PDF p.870
- **Cancer：理论，分析与设计 — Cancer: Theory, Analysis and Design** · PDF p.870

## 展开的原书交叉引用

### R1. 图 (III.34)

- **对应英文:** Graphs
- **图谱节点:** `concept-graphs`
- **出现次数:** 1
- **证据 PDF 页:** 869
> 原文在 PDF 第 869 页显式引用“图（III.34）”。


## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
