---
id: section-article-i-3-some-fundamental-mathematical-definitions-6-8-lorentz-geometry-6e96ef0
lang: cn
name: 洛伦兹几何
name_other: Lorentz Geometry
name_cn: 洛伦兹几何
name_en: Lorentz Geometry
kind: section
kind_label: 原文章节
branch: geometry
branch_name: 几何
summary: 本节围绕“洛伦兹几何”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“若干基础数学定义”以及几何知识体系中的位置。
summary_cn: 本节围绕“洛伦兹几何”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“若干基础数学定义”以及几何知识体系中的位置。
summary_en: Within “Some Fundamental Mathematical Definitions,” this section develops the topic's definitions, questions,
  examples, and conceptual relationships for “Lorentz Geometry.” It is indexed as part of Geometry and connected to the source
  hierarchy and every explicit cross-reference detected in the book.
intuition: ''
objects:
- spacelike
key_ideas: []
questions:
- 空间局部与整体怎样连接？
- 曲率如何控制形状？
- 几何对象如何分类？
section: I.3 §6.8
book_page: 43
book_page_end: 44
pdf_page: 66
pdf_page_end: 67
author: null
status: null
status_cn: null
status_en: null
level: 4
value: 1.9200000000000002
color: '#38bdf8'
keywords:
- 洛伦兹几何
- Lorentz Geometry
- I.3 §6.8
- 若干基础数学定义
- Some Fundamental Mathematical Definitions
- spacelike
source_synopsis_en: ''
outline: []
parent: section-article-i-3-some-fundamental-mathematical-definitions-6-what-is-geometry-66d1c14
parent_article: overview-fundamental-definitions
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: 48ed11f9a9df399469ef0af4f3789f3246db98618afb0f19b62ca7360f2c2999
source_character_count: 1830
content_path: cn/geometry/section-article-i-3-some-fundamental-mathematical-definitions-6-8-lorentz-geometry-6e96ef0.md
relations:
- target: section-article-i-3-some-fundamental-mathematical-definitions-6-what-is-geometry-66d1c14
  type: belongs_to
  label: 归属
  note: “洛伦兹几何”是“什么是几何？”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: field-general-relativity
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“洛伦兹几何”显式引用“广义相对论与爱因斯坦方程（IV.13）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 67
  count: 1
  evidence_en:
  - ity, see general relativity and the einstein equations [IV.13]. 6.9
math_content_version: 0.5.0
source_catalog_id: section-article-i-3-some-fundamental-mathematical-definitions-6-8-lorentz-geometry-6e96ef0
definition_count: 1
theory_statement_count: 1
formula_count: 1
concept_marker_count: 1
expanded_reference_count: 1
formula_confidence:
  high: 1
---

# 洛伦兹几何

> English: **Lorentz Geometry**

## 概览

本节围绕“洛伦兹几何”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“若干基础数学定义”以及几何知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**几何**
- 原书位置：**I.3 §6.8**
- 书中页码：**43**
- PDF 页码：**66**
- 所属文章：**若干基础数学定义** / Some Fundamental Mathematical Definitions

## 核心问题

- 空间局部与整体怎样连接？
- 曲率如何控制形状？
- 几何对象如何分类？

## 直接联系

- **归属** → **什么是几何？**：“洛伦兹几何”是“什么是几何？”之下的原文章节节点。
- **书内交叉引用** → **广义相对论与爱因斯坦方程**：原书在“洛伦兹几何”中显式指向“广义相对论与爱因斯坦方程”（聚合 1 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# Lorentz Geometry：完整数学理论卡

> English: **Lorentz Geometry**

## 来源与覆盖

- **原书位置:** I.3 §6.8
- **数学分支:** geometry
- **定义陈述:** 1
- **理论陈述:** 1
- **公式:** 1
- **概念标记:** 1
- **显式引用:** 1

## 严谨定义与定义性陈述

### D1. spacelike

- **英文术语:** spacelike
- **证据位置:** PDF p.66-67; confidence `high`

**中文结构化表述：** 当满足以下条件时，称该对象为“spacelike”： - t 2 + x 2 + y 2 + z 2 > 0, and timelike if - t 2 + x 2 + y 2 + z 2 < 0。

**原文严谨表述：**

> (The transpose of a matrix A is the matrix B defined by B ij = A ji.) A point (t, x, y, z) is said to be spacelike if - t 2 + x 2 + y 2 + z 2 > 0, and timelike if - t 2 + x 2 + y 2 + z 2 < 0.


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. mathematical-expression · PDF p.66 · `high`

$$
-(t -t^{\\text{prime}})^{2} + (x -x^{\\text{prime}})^{2} + (y -y^{\\text{prime}})^{2} + (z -z^{\\text{prime}})^{2},
$$

- **原始转写:** `-(t -t′)2+ (x -x′)2+ (y -y′)2+ (z -z′)2,`
- **英文上下文:** fore be thought of as a function from the projective Lorentz Geometry
- **转写说明:** clean mathematical typography


## 定理、命题与理论陈述

### T1. 公式性陈述 · PDF p.66-67 · `medium`

**中文导读：** 这是“Lorentz Geometry”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> A Lorentz transformation is a linear map from R 4 to R 4 that preserves these “generalized distances.” Letting g be the linear map that sends (t, x, y, z) to (- t, x, y, z) and letting G be the corresponding matrix (which has - 1, 1, 1, 1 down the diagonal and 0 everywhere else), we can define a Lorentz transformation abstractly as one whose matrix Λ satisfies Λ T GΛ = G, where I is the 4 × 4 identity matrix and Λ T is the transpose of Λ.


## 数学概念清单

- **spacelike — spacelike** · PDF p.66

## 展开的原书交叉引用

### R1. 广义相对论与爱因斯坦方程 (IV.13)

- **对应英文:** General Relativity and the Einstein Equations
- **图谱节点:** `field-general-relativity`
- **出现次数:** 1
- **证据 PDF 页:** 67
> 原文在 PDF 第 67 页显式引用“广义相对论与爱因斯坦方程（IV.13）”。


## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
