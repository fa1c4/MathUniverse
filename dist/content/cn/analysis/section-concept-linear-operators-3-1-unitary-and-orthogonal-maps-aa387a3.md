---
id: section-concept-linear-operators-3-1-unitary-and-orthogonal-maps-aa387a3
lang: cn
name: 酉映射与正交映射
name_other: Unitary and Orthogonal Maps
name_cn: 酉映射与正交映射
name_en: Unitary and Orthogonal Maps
kind: section
kind_label: 原文章节
branch: analysis
branch_name: 分析
summary: 本节围绕“酉映射与正交映射”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“线性算子及其性质”以及分析知识体系中的位置。
summary_cn: 本节围绕“酉映射与正交映射”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“线性算子及其性质”以及分析知识体系中的位置。
summary_en: Within “Linear Operators and Their Properties,” this section develops the topic's definitions, questions, examples,
  and conceptual relationships for “Unitary and Orthogonal Maps.” It is indexed as part of Analysis and connected to the source
  hierarchy and every explicit cross-reference detected in the book.
intuition: ''
objects:
- preserve
- isometry
- unitary
key_ideas: []
questions:
- 极限是否存在？
- 误差能否被控制？
- 函数或算子的谱揭示什么？
section: III.50 §3.1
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
- 酉映射与正交映射
- Unitary and Orthogonal Maps
- III.50 §3.1
- 线性算子及其性质
- Linear Operators and Their Properties
- preserve
- isometry
- unitary
source_synopsis_en: ''
outline: []
parent: section-concept-linear-operators-3-properties-of-operators-defined-on-a-hilbert-spa-0053464
parent_article: concept-linear-operators
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: f2013895e0e6f3173bbce5adf0c7bfa70ed9ddd0693b0d15dd135392929ac506
source_character_count: 911
content_path: cn/analysis/section-concept-linear-operators-3-1-unitary-and-orthogonal-maps-aa387a3.md
relations:
- target: section-concept-linear-operators-3-properties-of-operators-defined-on-a-hilbert-spa-0053464
  type: belongs_to
  label: 归属
  note: “酉映射与正交映射”是“希尔伯特空间上算子的性质”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: section-concept-lie-theory-1-lie-groups-cacc2b5
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“酉映射与正交映射”显式引用“Lie Groups（III.48 §1）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 263
  count: 1
  evidence_en:
  - tary maps form a group. If H is n dimensional, then this group is an important lie group [III.48 §1] called U(n) . If
    H is a real Hilbert space (as opposed to a com-
math_content_version: 0.5.0
source_catalog_id: section-concept-linear-operators-3-1-unitary-and-orthogonal-maps-aa387a3
definition_count: 1
theory_statement_count: 1
formula_count: 1
concept_marker_count: 3
expanded_reference_count: 1
formula_confidence:
  high: 1
---

# 酉映射与正交映射

> English: **Unitary and Orthogonal Maps**

## 概览

本节围绕“酉映射与正交映射”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“线性算子及其性质”以及分析知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**分析**
- 原书位置：**III.50 §3.1**
- 书中页码：**240**
- PDF 页码：**263**
- 所属文章：**线性算子及其性质** / Linear Operators and Their Properties

## 核心问题

- 极限是否存在？
- 误差能否被控制？
- 函数或算子的谱揭示什么？

## 直接联系

- **归属** → **希尔伯特空间上算子的性质**：“酉映射与正交映射”是“希尔伯特空间上算子的性质”之下的原文章节节点。
- **书内交叉引用** → **李群**：原书在“酉映射与正交映射”中显式指向“李群”（聚合 1 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# Unitary and Orthogonal Maps：完整数学理论卡

> English: **Unitary and Orthogonal Maps**

## 来源与覆盖

- **原书位置:** III.50 §3.1
- **数学分支:** analysis
- **定义陈述:** 1
- **理论陈述:** 1
- **公式:** 1
- **概念标记:** 3
- **显式引用:** 1

## 严谨定义与定义性陈述

### D1. unitary

- **英文术语:** unitary
- **证据位置:** PDF p.263; confidence `high`

**中文结构化表述：** 当满足以下条件时，称该对象为“unitary”： H is a real Hilbert space (as opposed to a complex one), then the word “orthogonal” is used instead of “unitary” and the corresponding Lie group is called O(n) 。

**原文严谨表述：**

> If H is a real Hilbert space (as opposed to a complex one), then the word “orthogonal” is used instead of “unitary” and the corresponding Lie group is called O(n).


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. equation-or-identity · PDF p.263 · `high`

$$
∥Tx∥= ∥x∥
$$

- **原始转写:** `∥Tx∥= ∥x∥`
- **英文上下文:** that ∥Tx∥= ∥x∥for every x, and therefore that T is
- **转写说明:** clean mathematical typography


## 定理、命题与理论陈述

### T1. 理论陈述 · PDF p.263 · `medium`

**中文导读：** 这是“Unitary and Orthogonal Maps”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> In particular, this implies that ∥ Tx ∥= ∥ x ∥ for every x, and therefore that T is an isometry (that is, a map that preserves distances).


## 数学概念清单

- **preserve — preserve** · PDF p.263
- **isometry — isometry** · PDF p.263
- **unitary — unitary** · PDF p.263

## 展开的原书交叉引用

### R1. Lie Groups (III.48 §1)

- **对应英文:** Lie Groups
- **图谱节点:** `section-concept-lie-theory-1-lie-groups-cacc2b5`
- **出现次数:** 1
- **证据 PDF 页:** 263
> 原文在 PDF 第 263 页显式引用“Lie Groups（III.48 §1）”。


## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
