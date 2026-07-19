---
id: section-field-differential-topology-2-2-dimension-1-d5afcb8
lang: cn
name: 一维
name_other: Dimension 1
name_cn: 一维
name_en: Dimension 1
kind: section
kind_label: 原文章节
branch: topology
branch_name: 拓扑
summary: 本节围绕“一维”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“微分拓扑”以及拓扑知识体系中的位置。
summary_cn: 本节围绕“一维”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“微分拓扑”以及拓扑知识体系中的位置。
summary_en: Within “Differential Topology,” this section develops the topic's definitions, questions, examples, and conceptual
  relationships for “Dimension 1.” It is indexed as part of Topology and connected to the source hierarchy and every explicit
  cross-reference detected in the book.
intuition: ''
objects:
- orientable
- intrinsic
- 亏格
key_ideas: []
questions:
- 两个空间是否可连续变形为彼此？
- 怎样构造可计算的不变量？
- 局部结构如何拼成整体？
section: IV.7 §2.2
book_page: 398
book_page_end: 399
pdf_page: 421
pdf_page_end: 422
author: C. H. Taubes
status: null
status_cn: null
status_en: null
level: 4
value: 1.9200000000000002
color: '#2dd4bf'
keywords:
- 一维
- Dimension 1
- IV.7 §2.2
- 微分拓扑
- Differential Topology
- orientable
- intrinsic
- 亏格
source_synopsis_en: ''
outline: []
parent: section-field-differential-topology-2-what-is-known-about-manifolds-57eaf31
parent_article: field-differential-topology
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: 52378ab679fae7f6c4473a187b0fa134574c818d332b27d70afd9f853b99d722
source_character_count: 4082
content_path: cn/topology/section-field-differential-topology-2-2-dimension-1-d5afcb8.md
relations:
- target: section-field-differential-topology-2-what-is-known-about-manifolds-57eaf31
  type: belongs_to
  label: 归属
  note: “一维”是“关于流形，我们知道什么？”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: concept-knot-polynomials
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“一维”显式引用“结多项式（III.44）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 422
  count: 1
  evidence_en:
  - 'tion of knots in 3-space is a fascinating, vibrant topic in its own right: see knot polynomials [III.44].) How is it
    proved that there is only one smooth struc-'
math_content_version: 0.5.0
source_catalog_id: section-field-differential-topology-2-2-dimension-1-d5afcb8
definition_count: 0
theory_statement_count: 2
formula_count: 3
concept_marker_count: 3
expanded_reference_count: 1
formula_confidence:
  low: 1
  medium: 2
---

# 一维

> English: **Dimension 1**

## 概览

本节围绕“一维”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“微分拓扑”以及拓扑知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**拓扑**
- 原书位置：**IV.7 §2.2**
- 书中页码：**398**
- PDF 页码：**421**
- 作者：**C. H. Taubes**
- 所属文章：**微分拓扑** / Differential Topology

## 核心问题

- 两个空间是否可连续变形为彼此？
- 怎样构造可计算的不变量？
- 局部结构如何拼成整体？

## 直接联系

- **归属** → **关于流形，我们知道什么？**：“一维”是“关于流形，我们知道什么？”之下的原文章节节点。
- **书内交叉引用** → **结多项式**：原书在“一维”中显式指向“结多项式”（聚合 1 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# Dimension 1：完整数学理论卡

> English: **Dimension 1**

## 来源与覆盖

- **原书位置:** IV.7 §2.2
- **数学分支:** topology
- **定义陈述:** 0
- **理论陈述:** 2
- **公式:** 3
- **概念标记:** 3
- **显式引用:** 1

## 严谨定义与定义性陈述

本条目未检测到显式定义句；请结合下方理论陈述与公式阅读。

## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. equation-or-identity · PDF p.421 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
x^{2} + y^{2} =
```

- **原始转写:** `x2+ y2=`
- **英文上下文:** all points (x, y) with x2+ y2= 1. This can be cov-
- **转写说明:** expression appears truncated

### F2. mathematical-expression · PDF p.421 · `medium`

$$
(1, 0)
$$

- **原始转写:** `(1, 0)`
- **英文上下文:** from the positive x-axis. For example, the point (1, 0)
- **转写说明:** fragment, residual prose, or long multi-line expression

### F3. mathematical-expression · PDF p.421 · `medium`

$$
(-1, 0)
$$

- **原始转写:** `(-1, 0)`
- **英文上下文:** has angle 0, and the point (-1, 0) has angle π. In order
- **转写说明:** fragment, residual prose, or long multi-line expression


## 定理、命题与理论陈述

### T1. 公式性陈述 · PDF p.421-422 · `medium`

**中文导读：** 这是“Dimension 1”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> The transition function on V 1 is the identity map, since the U 1 angle of any given point in V 1 is the same as its U 2 angle.

### T2. 公式性陈述 · PDF p.421-422 · `medium`

**中文导读：** 这是“Dimension 1”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Thus, the transition function on V 2 is not the identity map but the map that adds 2 π to the coordinate function.


## 数学概念清单

- **orientable — orientable** · PDF p.422
- **intrinsic — intrinsic** · PDF p.422
- **亏格 — genus** · PDF p.422

## 展开的原书交叉引用

### R1. 结多项式 (III.44)

- **对应英文:** Knot Polynomials
- **图谱节点:** `concept-knot-polynomials`
- **出现次数:** 1
- **证据 PDF 页:** 422
> 原文在 PDF 第 422 页显式引用“结多项式（III.44）”。


## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
