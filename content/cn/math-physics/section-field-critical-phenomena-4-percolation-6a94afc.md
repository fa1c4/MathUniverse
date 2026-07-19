---
id: section-field-critical-phenomena-4-percolation-6a94afc
lang: cn
name: 渗流
name_other: Percolation
name_cn: 渗流
name_en: Percolation
kind: section
kind_label: 原文章节
branch: math-physics
branch_name: 数学物理
summary: 本节围绕“渗流”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“临界现象的概率模型”以及数学物理知识体系中的位置。
summary_cn: 本节围绕“渗流”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“临界现象的概率模型”以及数学物理知识体系中的位置。
summary_en: Within “Probabilistic Models of Critical Phenomena,” this section develops the topic's definitions, questions,
  examples, and conceptual relationships for “Percolation.” It is indexed as part of Mathematical Physics and connected to
  the source hierarchy and every explicit cross-reference detected in the book.
intuition: ''
objects:
- porosity parameter
key_ideas: []
questions:
- 物理规律对应什么数学结构？
- 对称性带来哪些守恒量？
- 怎样严格化物理预测？
section: IV.25 §4
book_page: 662
book_page_end: 662
pdf_page: 685
pdf_page_end: 685
author: Gordon Slade
status: null
status_cn: null
status_en: null
level: 3
value: 2.45
color: '#f97316'
keywords:
- 渗流
- Percolation
- IV.25 §4
- 临界现象的概率模型
- Probabilistic Models of Critical Phenomena
- porosity parameter
source_synopsis_en: ''
outline: []
parent: field-critical-phenomena
parent_article: field-critical-phenomena
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: 80b6455a549e3bc66ec675f0fefbed61a1907cd395ab36fda3e826668c64d3b1
source_character_count: 2430
content_path: cn/math-physics/section-field-critical-phenomena-4-percolation-6a94afc.md
relations:
- target: field-critical-phenomena
  type: belongs_to
  label: 归属
  note: “渗流”是“临界现象的概率模型”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
math_content_version: 0.5.0
source_catalog_id: section-field-critical-phenomena-4-percolation-6a94afc
definition_count: 1
theory_statement_count: 0
formula_count: 6
concept_marker_count: 1
expanded_reference_count: 0
formula_confidence:
  high: 3
  medium: 3
---

# 渗流

> English: **Percolation**

## 概览

本节围绕“渗流”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“临界现象的概率模型”以及数学物理知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**数学物理**
- 原书位置：**IV.25 §4**
- 书中页码：**662**
- PDF 页码：**685**
- 作者：**Gordon Slade**
- 所属文章：**临界现象的概率模型** / Probabilistic Models of Critical Phenomena

## 核心问题

- 物理规律对应什么数学结构？
- 对称性带来哪些守恒量？
- 怎样严格化物理预测？

## 直接联系

- **归属** → **临界现象的概率模型**：“渗流”是“临界现象的概率模型”之下的原文章节节点。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# Percolation：完整数学理论卡

> English: **Percolation**

## 来源与覆盖

- **原书位置:** IV.25 §4
- **数学分支:** math-physics
- **定义陈述:** 1
- **理论陈述:** 0
- **公式:** 6
- **概念标记:** 1
- **显式引用:** 0

## 严谨定义与定义性陈述

### D1. Definition 1

- **英文术语:** Definition 1
- **证据位置:** PDF p.685; confidence `medium`

**中文结构化表述：** “”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> A d -dimensional medium can be modeled with the help of the infinite d -dimensional lattice Z d, which consists of all points x of the form (x 1,..., x d), where each x i is an integer.


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. equation-or-identity · PDF p.685 · `high`

$$
p = 1.
$$

- **原始转写:** `p = 1.`
- **英文上下文:** For d = 1, percolation will not occur unless p = 1.
- **转写说明:** clean mathematical typography

### F2. inequality · PDF p.685 · `high`

$$
d \ge 2.
$$

- **原始转写:** `d ⩾2.`
- **英文上下文:** pied is pm, and if p < 1, then this goes to zero as m goes to infinity. The situation is quite different for 4.1 The Phase Transition
- **转写说明:** clean mathematical typography

### F3. mathematical-expression · PDF p.685 · `high`

$$
(x_{1},..., x_{d})
$$

- **原始转写:** `(x1,..., xd)`
- **英文上下文:** (x1,..., xd), where each xi is an integer. This set can
- **转写说明:** clean mathematical typography

### F4. mathematical-expression · PDF p.685 · `medium`

$$
(2, 3)
$$

- **原始转写:** `(2, 3)`
- **英文上下文:** for example, in Z2the neighbors of (2, 3) are the four
- **转写说明:** fragment, residual prose, or long multi-line expression

### F5. mathematical-expression · PDF p.685 · `medium`

$$
(2, 4)
$$

- **原始转写:** `(2, 4)`
- **英文上下文:** points (1, 3), (3, 3), (2, 2), and (2, 4).) One thinks of the
- **转写说明:** fragment, residual prose, or long multi-line expression

### F6. mathematical-expression · PDF p.685 · `medium`

$$
(1, 3), (3, 3), (2, 2)
$$

- **原始转写:** `(1, 3), (3, 3), (2, 2)`
- **英文上下文:** points (1, 3), (3, 3), (2, 2), and (2, 4).) One thinks of the
- **转写说明:** fragment, residual prose, or long multi-line expression


## 定理、命题与理论陈述

本条目未检测到显式定理性陈述。

## 数学概念清单

- **porosity parameter — porosity parameter** · PDF p.685

## 展开的原书交叉引用

本条目没有检测到显式方括号交叉引用。

## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
