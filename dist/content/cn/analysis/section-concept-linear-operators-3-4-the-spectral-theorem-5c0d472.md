---
id: section-concept-linear-operators-3-4-the-spectral-theorem-5c0d472
lang: cn
name: 谱定理
name_other: The Spectral Theorem
name_cn: 谱定理
name_en: The Spectral Theorem
kind: section
kind_label: 原文章节
branch: analysis
branch_name: 分析
summary: 本节围绕“谱定理”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“线性算子及其性质”以及分析知识体系中的位置。
summary_cn: 本节围绕“谱定理”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“线性算子及其性质”以及分析知识体系中的位置。
summary_en: Within “Linear Operators and Their Properties,” this section situates a major result or conjecture and its role
  in the surrounding theory for “The Spectral Theorem.” It is indexed as part of Analysis and connected to the source hierarchy
  and every explicit cross-reference detected in the book.
intuition: ''
objects:
- inverse
- 正态
key_ideas: []
questions:
- 极限是否存在？
- 误差能否被控制？
- 函数或算子的谱揭示什么？
section: III.50 §3.4
book_page: 240
book_page_end: 240
pdf_page: 263
pdf_page_end: 263
author: null
status: null
status_cn: null
status_en: null
level: 4
value: 1.9200000000000002
color: '#fb7185'
keywords:
- 谱定理
- The Spectral Theorem
- III.50 §3.4
- 线性算子及其性质
- Linear Operators and Their Properties
- inverse
- 正态
source_synopsis_en: ''
outline: []
parent: section-concept-linear-operators-3-properties-of-operators-defined-on-a-hilbert-spa-0053464
parent_article: concept-linear-operators
content_status: deep-source-theory-card
translation_quality: curated
source_kind: theorem
source_sha256: 7f9aac3c203b114ed9e15d0f727321efcf1255549c5dfd1527d5d54120d28213
source_character_count: 1097
content_path: cn/analysis/section-concept-linear-operators-3-4-the-spectral-theorem-5c0d472.md
relations:
- target: section-concept-linear-operators-3-properties-of-operators-defined-on-a-hilbert-spa-0053464
  type: belongs_to
  label: 归属
  note: “谱定理”是“希尔伯特空间上算子的性质”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: concept-hilbert-spaces
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“谱定理”显式引用“希尔伯特空间（III.37）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 263
  count: 1
  evidence_en:
  - dimensional space H , then the spectral theorem asserts that H has an orthonormal basis [III.37] of eigenvectors of T
    . In other words, there is a basis of H consisting
- target: concept-measures
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“谱定理”显式引用“测度（III.55）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 263
  count: 1
  evidence_en:
  - tions that are square-integrable with respect to some measure [III.55], and the map φTφ - 1 is a multiplier on H ′ .
math_content_version: 0.5.0
source_catalog_id: section-concept-linear-operators-3-4-the-spectral-theorem-5c0d472
definition_count: 1
theory_statement_count: 5
formula_count: 1
concept_marker_count: 2
expanded_reference_count: 2
formula_confidence:
  high: 1
---

# 谱定理

> English: **The Spectral Theorem**

## 概览

本节围绕“谱定理”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“线性算子及其性质”以及分析知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**分析**
- 原书位置：**III.50 §3.4**
- 书中页码：**240**
- PDF 页码：**263**
- 所属文章：**线性算子及其性质** / Linear Operators and Their Properties

## 核心问题

- 极限是否存在？
- 误差能否被控制？
- 函数或算子的谱揭示什么？

## 直接联系

- **归属** → **希尔伯特空间上算子的性质**：“谱定理”是“希尔伯特空间上算子的性质”之下的原文章节节点。
- **书内交叉引用** → **希尔伯特空间**：原书在“谱定理”中显式指向“希尔伯特空间”（聚合 1 次）。
- **书内交叉引用** → **测度**：原书在“谱定理”中显式指向“测度”（聚合 1 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# The Spectral Theorem：完整数学理论卡

> English: **The Spectral Theorem**

## 来源与覆盖

- **原书位置:** III.50 §3.4
- **数学分支:** analysis
- **定义陈述:** 1
- **理论陈述:** 5
- **公式:** 1
- **概念标记:** 2
- **显式引用:** 2

## 严谨定义与定义性陈述

### D1. 正态

- **英文术语:** normal
- **证据位置:** PDF p.263; confidence `high`

**中文结构化表述：** 原文将该对象命名为“正态”；严格条件见英文陈述。

**原文严谨表述：**

> An operator with this property is called normal.


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. mathematical-expression · PDF p.263 · `high`

$$
\phi T\phi ^{- 1}
$$

- **原始转写:** `φTφ-1`
- **英文上下文:** measure [III.55], and the map φTφ-1is a multiplier
- **转写说明:** clean mathematical typography


## 定理、命题与理论陈述

### T1. 定理 · PDF p.263 · `high`

**中文导读：** 这是“The Spectral Theorem”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> 3.4 The Spectral Theorem Notice that the adjoint of a unitary operator is the inverse of that operator.

### T2. 定理 · PDF p.263 · `high`

**中文导读：** 这是“The Spectral Theorem”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Normal operators are important because of the famous spectral theorem.

### T3. 定理 · PDF p.263 · `high`

**中文导读：** 这是“The Spectral Theorem”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> If T is a normal operator on a finitedimensional space H, then the spectral theorem asserts that H has an orthonormal basis [III.37] of eigenvectors of T.

### T4. 定理 · PDF p.263 · `high`

**中文导读：** 这是“The Spectral Theorem”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> This is an extremely useful theorem in linear algebra.

### T5. 定理 · PDF p.263 · `high`

**中文导读：** 这是“The Spectral Theorem”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> In general, if T is a normal operator on a Hilbert space H, then the spectral theorem tells us that there is something like a “basis” for H, with respect to which T is a multiplier.


## 数学概念清单

- **inverse — inverse** · PDF p.263
- **正态 — normal** · PDF p.263

## 展开的原书交叉引用

### R1. 希尔伯特空间 (III.37)

- **对应英文:** Hilbert Spaces
- **图谱节点:** `concept-hilbert-spaces`
- **出现次数:** 1
- **证据 PDF 页:** 263
> 原文在 PDF 第 263 页显式引用“希尔伯特空间（III.37）”。

### R2. 测度 (III.55)

- **对应英文:** Measures
- **图谱节点:** `concept-measures`
- **出现次数:** 1
- **证据 PDF 页:** 263
> 原文在 PDF 第 263 页显式引用“测度（III.55）”。


## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
