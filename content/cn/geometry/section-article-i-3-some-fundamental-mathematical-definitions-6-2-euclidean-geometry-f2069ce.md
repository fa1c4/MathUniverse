---
id: section-article-i-3-some-fundamental-mathematical-definitions-6-2-euclidean-geometry-f2069ce
lang: cn
name: 欧氏几何
name_other: Euclidean Geometry
name_cn: 欧氏几何
name_en: Euclidean Geometry
kind: section
kind_label: 原文章节
branch: geometry
branch_name: 几何
summary: 本节围绕“欧氏几何”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“若干基础数学定义”以及几何知识体系中的位置。
summary_cn: 本节围绕“欧氏几何”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“若干基础数学定义”以及几何知识体系中的位置。
summary_en: Within “Some Fundamental Mathematical Definitions,” this section develops the topic's definitions, questions,
  examples, and conceptual relationships for “Euclidean Geometry.” It is indexed as part of Geometry and connected to the
  source hierarchy and every explicit cross-reference detected in the book.
intuition: ''
objects:
- affine
key_ideas: []
questions:
- 空间局部与整体怎样连接？
- 曲率如何控制形状？
- 几何对象如何分类？
section: I.3 §6.2
book_page: 39
book_page_end: 39
pdf_page: 62
pdf_page_end: 62
author: null
status: null
status_cn: null
status_en: null
level: 4
value: 1.9200000000000002
color: '#38bdf8'
keywords:
- 欧氏几何
- Euclidean Geometry
- I.3 §6.2
- 若干基础数学定义
- Some Fundamental Mathematical Definitions
- affine
source_synopsis_en: ''
outline: []
parent: section-article-i-3-some-fundamental-mathematical-definitions-6-what-is-geometry-66d1c14
parent_article: overview-fundamental-definitions
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: 718800060a64371e7091b0c08f669dcd59fcb955ac5fc7642af39b979998f1f0
source_character_count: 2108
content_path: cn/geometry/section-article-i-3-some-fundamental-mathematical-definitions-6-2-euclidean-geometry-f2069ce.md
relations:
- target: section-article-i-3-some-fundamental-mathematical-definitions-6-what-is-geometry-66d1c14
  type: belongs_to
  label: 归属
  note: “欧氏几何”是“什么是几何？”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: core-euclidean-geometry
  type: explains
  label: 解释
  note: 原文章节“欧氏几何”直接解释或展开知识节点“欧氏几何”。
  directed: true
  weight: 0.78
  hidden: false
  layer: source-alignment
- target: concept-determinants
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“欧氏几何”显式引用“行列式（III.15）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 62
  count: 1
  evidence_en:
  - always the same as d(x, y) . It is a rotation if its determinant [III.15] is 1. The only other possibility for the determinant
    of a distance-preserving map is - 1. Maps
- target: concept-metric-spaces
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“欧氏几何”显式引用“度量空间（III.56）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 62
  count: 1
  evidence_en:
  - rally generalizes the Pythagorean formula. See metric spaces [III.56] for more details.) It turns out that every such
    transformation can be
math_content_version: 0.5.0
source_catalog_id: section-article-i-3-some-fundamental-mathematical-definitions-6-2-euclidean-geometry-f2069ce
definition_count: 0
theory_statement_count: 2
formula_count: 1
concept_marker_count: 1
expanded_reference_count: 2
formula_confidence:
  high: 1
---

# 欧氏几何

> English: **Euclidean Geometry**

## 概览

本节围绕“欧氏几何”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“若干基础数学定义”以及几何知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**几何**
- 原书位置：**I.3 §6.2**
- 书中页码：**39**
- PDF 页码：**62**
- 所属文章：**若干基础数学定义** / Some Fundamental Mathematical Definitions

## 核心问题

- 空间局部与整体怎样连接？
- 曲率如何控制形状？
- 几何对象如何分类？

## 直接联系

- **归属** → **什么是几何？**：“欧氏几何”是“什么是几何？”之下的原文章节节点。
- **解释** → **欧氏几何**：原文章节“欧氏几何”直接解释或展开知识节点“欧氏几何”。
- **书内交叉引用** → **行列式**：原书在“欧氏几何”中显式指向“行列式”（聚合 1 次）。
- **书内交叉引用** → **度量空间**：原书在“欧氏几何”中显式指向“度量空间”（聚合 1 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# 欧氏几何：完整数学理论卡

> English: **Euclidean Geometry**

## 来源与覆盖

- **原书位置:** I.3 §6.2
- **数学分支:** geometry
- **定义陈述:** 0
- **理论陈述:** 2
- **公式:** 1
- **概念标记:** 1
- **显式引用:** 2

## 严谨定义与定义性陈述

本条目未检测到显式定义句；请结合下方理论陈述与公式阅读。

## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. mathematical-expression · PDF p.62 · `high`

$$
x \mapsto Tx + b
$$

- **原始转写:** `x ↦Tx + b`
- **英文上下文:** the form x ↦Tx + b, where b is a fixed vector and T
- **转写说明:** clean mathematical typography


## 定理、命题与理论陈述

### T1. 定理 · PDF p.62 · `high`

**中文导读：** 这是“欧氏几何”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> For example, the theorem that the three angles of a triangle add up to 180 ◦ belongs to Euclidean geometry.

### T2. 公式性陈述 · PDF p.62 · `medium`

**中文导读：** 这是“欧氏几何”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> (In dimensions greater than 3, distance is defined in a way that naturally generalizes the Pythagorean formula.


## 数学概念清单

- **affine — affine** · PDF p.62

## 展开的原书交叉引用

### R1. 行列式 (III.15)

- **对应英文:** Determinants
- **图谱节点:** `concept-determinants`
- **出现次数:** 1
- **证据 PDF 页:** 62
> 原文在 PDF 第 62 页显式引用“行列式（III.15）”。

### R2. 度量空间 (III.56)

- **对应英文:** Metric Spaces
- **图谱节点:** `concept-metric-spaces`
- **出现次数:** 1
- **证据 PDF 页:** 62
> 原文在 PDF 第 62 页显式引用“度量空间（III.56）”。


## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
