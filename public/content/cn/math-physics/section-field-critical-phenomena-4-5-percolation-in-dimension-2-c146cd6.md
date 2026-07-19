---
id: section-field-critical-phenomena-4-5-percolation-in-dimension-2-c146cd6
lang: cn
name: 二维渗流
name_other: Percolation in Dimension 2
name_cn: 二维渗流
name_en: Percolation in Dimension 2
kind: section
kind_label: 原文章节
branch: math-physics
branch_name: 数学物理
summary: 本节围绕“二维渗流”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“临界现象的概率模型”以及数学物理知识体系中的位置。
summary_cn: 本节围绕“二维渗流”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“临界现象的概率模型”以及数学物理知识体系中的位置。
summary_en: Within “Probabilistic Models of Critical Phenomena,” this section develops the topic's definitions, questions,
  examples, and conceptual relationships for “Percolation in Dimension 2.” It is indexed as part of Mathematical Physics and
  connected to the source hierarchy and every explicit cross-reference detected in the book.
intuition: ''
objects:
- 临界指数与Schramm-Loewner
- Evolution
- 标度 limit
- exploration 过程
- Crossing Probabilities
- conformally invariant
- any
- crossing
- 概率论
- 非
key_ideas: []
questions:
- 物理规律对应什么数学结构？
- 对称性带来哪些守恒量？
- 怎样严格化物理预测？
section: IV.25 §4.5
book_page: 664
book_page_end: 666
pdf_page: 687
pdf_page_end: 689
author: Gordon Slade
status: null
status_cn: null
status_en: null
level: 4
value: 1.9200000000000002
color: '#f97316'
keywords:
- 二维渗流
- Percolation in Dimension 2
- IV.25 §4.5
- 临界现象的概率模型
- Probabilistic Models of Critical Phenomena
- 临界指数与Schramm-Loewner
- Evolution
- 标度 limit
- exploration 过程
- Crossing Probabilities
- conformally invariant
- any
- crossing
- 概率论
- 非
source_synopsis_en: ''
outline: []
parent: section-field-critical-phenomena-4-percolation-6a94afc
parent_article: field-critical-phenomena
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: c3f3a2456b762530543e1caf5b1104ccdf719a3efb3b4cdad352cdef93f9e30c
source_character_count: 6064
content_path: cn/math-physics/section-field-critical-phenomena-4-5-percolation-in-dimension-2-c146cd6.md
relations:
- target: section-field-critical-phenomena-4-percolation-6a94afc
  type: belongs_to
  label: 归属
  note: “二维渗流”是“渗流”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: section-field-stochastic-processes-1-historical-introduction-d1039de
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“二维渗流”显式引用“Historical Introduction（IV.24 §1）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 688
  count: 1
  evidence_en:
  - limit is described by a newly discovered stochastic process [IV.24 §1] called the Schramm-Loewner evolution (SLE) with
    parameter six, or SLE 6 for short. The
- target: result-uniformization
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“二维渗流”显式引用“一致化定理（V.34）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 688
  count: 1
  evidence_en:
  - preserves angles, as shown in figure 7. The remarkable riemann mapping theorem [V.34] states that any two simply connected
    regions that are not the
math_content_version: 0.5.0
source_catalog_id: section-field-critical-phenomena-4-5-percolation-in-dimension-2-c146cd6
definition_count: 1
theory_statement_count: 6
formula_count: 1
concept_marker_count: 10
expanded_reference_count: 2
formula_confidence:
  low: 1
---

# 二维渗流

> English: **Percolation in Dimension 2**

## 概览

本节围绕“二维渗流”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“临界现象的概率模型”以及数学物理知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**数学物理**
- 原书位置：**IV.25 §4.5**
- 书中页码：**664**
- PDF 页码：**687**
- 作者：**Gordon Slade**
- 所属文章：**临界现象的概率模型** / Probabilistic Models of Critical Phenomena

## 核心问题

- 物理规律对应什么数学结构？
- 对称性带来哪些守恒量？
- 怎样严格化物理预测？

## 直接联系

- **归属** → **渗流**：“二维渗流”是“渗流”之下的原文章节节点。
- **书内交叉引用** → **历史引言**：原书在“二维渗流”中显式指向“历史引言”（聚合 1 次）。
- **书内交叉引用** → **一致化定理**：原书在“二维渗流”中显式指向“一致化定理”（聚合 1 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# Percolation in Dimension 2：完整数学理论卡

> English: **Percolation in Dimension 2**

## 来源与覆盖

- **原书位置:** IV.25 §4.5
- **数学分支:** math-physics
- **定义陈述:** 1
- **理论陈述:** 6
- **公式:** 1
- **概念标记:** 10
- **显式引用:** 2

## 严谨定义与定义性陈述

### D1. conformally invariant

- **英文术语:** conformally invariant
- **证据位置:** PDF p.687-689; confidence `medium`

**中文结构化表述：** “conformally invariant”的严格含义由下列英文陈述给出。

**原文严谨表述：**

> The statement that the critical crossing probability is s Side = 1 Figure 8 For the equilateral triangle of unit side length, Cardy’s formula asserts that the limiting critical crossing probability shown is simply the length s. conformally invariant means that if one region with two specified boundary arcs is mapped to another region by a conformal transformation, then the critical crossing probability between the images of the arcs in the new region is identical to the crossing probability of the original region.


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. equation-or-identity · PDF p.687 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
\gamma =^{43} \delta =^{91} \nu =^{4} \eta =
```

- **原始转写:** `γ =43δ =91ν =4η =`
- **英文上下文:** ment, that the critical exponents exist and take the remarkable values 24. β =
- **转写说明:** expression appears truncated


## 定理、命题与理论陈述

### T1. 定理 · PDF p.687-689 · `high`

**中文导读：** 这是“Percolation in Dimension 2”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> The remarkable riemann mapping theorem [V.34] states that any two simply connected regions that are not the entire plane are related by a conformal transformation.

### T2. 公式性陈述 · PDF p.687-689 · `medium`

**中文导读：** 这是“Percolation in Dimension 2”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> The statement that the critical crossing probability is s Side = 1 Figure 8 For the equilateral triangle of unit side length, Cardy’s formula asserts that the limiting critical crossing probability shown is simply the length s. conformally invariant means that if one region with two specified boundary arcs is mapped to another region by a conformal transformation, then the critical crossing probability between the images of the arcs in the new region is identical to the crossing probability of the original region.

### T3. 公式性陈述 · PDF p.687-689 · `medium`

**中文导读：** 这是“Percolation in Dimension 2”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> (Note that the underlying lattice is not transformed; this is what makes the prediction so striking.) The third prediction is Cardy’s explicit formula for critical crossing probabilities.

### T4. 公式性陈述 · PDF p.687-689 · `medium`

**中文导读：** 这是“Percolation in Dimension 2”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Assuming conformal invariance, it is only necessary to give the formula for one region.

### T5. 公式性陈述 · PDF p.687-689 · `medium`

**中文导读：** 这是“Percolation in Dimension 2”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> For an equilateral triangle, Cardy’s formula is particularly simple (see figure 8).

### T6. 公式性陈述 · PDF p.687-689 · `medium`

**中文导读：** 这是“Percolation in Dimension 2”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Using the special symmetries of this particular model, Smirnov proved that the limiting critical crossing probabilities exist, that they are conformally invariant, and that they obey Cardy’s formula.


## 数学概念清单

- **临界指数与Schramm-Loewner — Critical Exponents and Schramm-Loewner** · PDF p.687
- **Evolution — Evolution** · PDF p.687
- **标度 limit — scaling limit** · PDF p.687
- **exploration 过程 — exploration process** · PDF p.687
- **Crossing Probabilities — Crossing Probabilities** · PDF p.688
- **conformally invariant — conformally invariant** · PDF p.688
- **any — any** · PDF p.688
- **crossing — crossing** · PDF p.688
- **概率论 — probability** · PDF p.688
- **非 — not** · PDF p.689

## 展开的原书交叉引用

### R1. Historical Introduction (IV.24 §1)

- **对应英文:** Historical Introduction
- **图谱节点:** `section-field-stochastic-processes-1-historical-introduction-d1039de`
- **出现次数:** 1
- **证据 PDF 页:** 688
> 原文在 PDF 第 688 页显式引用“Historical Introduction（IV.24 §1）”。

### R2. 一致化定理 (V.34)

- **对应英文:** The Uniformization Theorem
- **图谱节点:** `result-uniformization`
- **出现次数:** 1
- **证据 PDF 页:** 688
> 原文在 PDF 第 688 页显式引用“一致化定理（V.34）”。


## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
