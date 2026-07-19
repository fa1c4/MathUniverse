---
id: section-concept-calabi-yau-2-complex-manifolds-and-hermitian-structure-1c581d6
lang: cn
name: 复流形与厄米结构
name_other: Complex Manifolds and Hermitian Structure
name_cn: 复流形与厄米结构
name_en: Complex Manifolds and Hermitian Structure
kind: section
kind_label: 原文章节
branch: math-physics
branch_name: 数学物理
summary: 本节围绕“复流形与厄米结构”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“卡拉比–丘流形”以及数学物理知识体系中的位置。
summary_cn: 本节围绕“复流形与厄米结构”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“卡拉比–丘流形”以及数学物理知识体系中的位置。
summary_en: Within “Calabi-Yau Manifolds,” this section develops the topic's definitions, questions, examples, and conceptual
  relationships for “Complex Manifolds and Hermitian Structure.” It is indexed as part of Mathematical Physics and connected
  to the source hierarchy and every explicit cross-reference detected in the book.
intuition: ''
objects:
- Kähler
- real
- “厄米 metric
key_ideas: []
questions:
- 物理规律对应什么数学结构？
- 对称性带来哪些守恒量？
- 怎样严格化物理预测？
section: III.6 §2
book_page: 163
book_page_end: 163
pdf_page: 186
pdf_page_end: 186
author: Eric Zaslow
status: null
status_cn: null
status_en: null
level: 3
value: 2.45
color: '#f97316'
keywords:
- 复流形与厄米结构
- Complex Manifolds and Hermitian Structure
- III.6 §2
- 卡拉比–丘流形
- Calabi-Yau Manifolds
- Kähler
- real
- “厄米 metric
source_synopsis_en: ''
outline: []
parent: concept-calabi-yau
parent_article: concept-calabi-yau
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: 933c389bb35f27bd83c89f8049db2c081f5fa00bad04fbac2b9dcd50f52ed7f0
source_character_count: 1061
content_path: cn/math-physics/section-concept-calabi-yau-2-complex-manifolds-and-hermitian-structure-1c581d6.md
relations:
- target: concept-calabi-yau
  type: belongs_to
  label: 归属
  note: “复流形与厄米结构”是“卡拉比–丘流形”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: concept-hilbert-spaces
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“复流形与厄米结构”显式引用“希尔伯特空间（III.37）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 186
  count: 1
  evidence_en:
  - On complex vector spaces it is natural to consider Hermitian inner products [III.37] represented by hermitian matrices
    [III.50 §3] g a b ¯ with respect to a basis
- target: section-concept-linear-operators-3-properties-of-operators-defined-on-a-hilbert-spa-0053464
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“复流形与厄米结构”显式引用“Properties of Operators Defined on a Hilbert Space（III.50 §3）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 186
  count: 1
  evidence_en:
  - Hermitian inner products [III.37] represented by hermitian matrices [III.50 §3] g a b ¯ with respect to a basis e a .
    On complex manifolds, a Hermitian inner product
math_content_version: 0.5.0
source_catalog_id: section-concept-calabi-yau-2-complex-manifolds-and-hermitian-structure-1c581d6
definition_count: 1
theory_statement_count: 0
formula_count: 1
concept_marker_count: 3
expanded_reference_count: 2
formula_confidence:
  high: 1
---

# 复流形与厄米结构

> English: **Complex Manifolds and Hermitian Structure**

## 概览

本节围绕“复流形与厄米结构”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“卡拉比–丘流形”以及数学物理知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**数学物理**
- 原书位置：**III.6 §2**
- 书中页码：**163**
- PDF 页码：**186**
- 作者：**Eric Zaslow**
- 所属文章：**卡拉比–丘流形** / Calabi–Yau Manifolds

## 核心问题

- 物理规律对应什么数学结构？
- 对称性带来哪些守恒量？
- 怎样严格化物理预测？

## 直接联系

- **归属** → **卡拉比–丘流形**：“复流形与厄米结构”是“卡拉比–丘流形”之下的原文章节节点。
- **书内交叉引用** → **希尔伯特空间**：原书在“复流形与厄米结构”中显式指向“希尔伯特空间”（聚合 1 次）。
- **书内交叉引用** → **希尔伯特空间上算子的性质**：原书在“复流形与厄米结构”中显式指向“希尔伯特空间上算子的性质”（聚合 1 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# Complex Manifolds and Hermitian Structure：完整数学理论卡

> English: **Complex Manifolds and Hermitian Structure**

## 来源与覆盖

- **原书位置:** III.6 §2
- **数学分支:** math-physics
- **定义陈述:** 1
- **理论陈述:** 0
- **公式:** 1
- **概念标记:** 3
- **显式引用:** 2

## 严谨定义与定义性陈述

### D1. “厄米 metric

- **英文术语:** a “Hermitian metric
- **证据位置:** PDF p.186; confidence `high`

**中文结构化表述：** 原文将该对象命名为““厄米 metric”；严格条件见英文陈述。

**原文严谨表述：**

> On complex manifolds, a Hermitian inner product on the tangent spaces is called a “Hermitian metric,” and is represented in a coordinate basis by a Hermitian matrix g a b ¯, which depends on position.


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. equation-or-identity · PDF p.186 · `high`

$$
z = (z^{1},..., z^{n})
$$

- **原始转写:** `z = (z1,..., zn)`
- **英文上下文:** that one can find complex coordinates z = (z1,..., zn)
- **转写说明:** clean mathematical typography


## 定理、命题与理论陈述

本条目未检测到显式定理性陈述。

## 数学概念清单

- **Kähler — Kähler** · PDF p.186
- **real — real** · PDF p.186
- **“厄米 metric — a “Hermitian metric** · PDF p.186

## 展开的原书交叉引用

### R1. 希尔伯特空间 (III.37)

- **对应英文:** Hilbert Spaces
- **图谱节点:** `concept-hilbert-spaces`
- **出现次数:** 1
- **证据 PDF 页:** 186
> 原文在 PDF 第 186 页显式引用“希尔伯特空间（III.37）”。

### R2. Properties of Operators Defined on a Hilbert Space (III.50 §3)

- **对应英文:** Properties of Operators Defined on a Hilbert Space
- **图谱节点:** `section-concept-linear-operators-3-properties-of-operators-defined-on-a-hilbert-spa-0053464`
- **出现次数:** 1
- **证据 PDF 页:** 186
> 原文在 PDF 第 186 页显式引用“Properties of Operators Defined on a Hilbert Space（III.50 §3）”。


## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
