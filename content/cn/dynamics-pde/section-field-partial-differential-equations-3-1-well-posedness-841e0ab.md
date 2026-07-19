---
id: section-field-partial-differential-equations-3-1-well-posedness-841e0ab
lang: cn
name: 适定性
name_other: Well-Posedness
name_cn: 适定性
name_en: Well-Posedness
kind: section
kind_label: 原文章节
branch: dynamics-pde
branch_name: 微分方程与动力系统
summary: 本节围绕“适定性”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“偏微分方程”以及微分方程与动力系统知识体系中的位置。
summary_cn: 本节围绕“适定性”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“偏微分方程”以及微分方程与动力系统知识体系中的位置。
summary_en: Within “Partial Differential Equations,” this section develops the topic's definitions, questions, examples, and
  conceptual relationships for “Well-Posedness.” It is indexed as part of Differential Equations & Dynamics and connected
  to the source hierarchy and every explicit cross-reference detected in the book.
intuition: ''
objects:
- Dirac
- 分布
- Ill-posedness
key_ideas: []
questions:
- 解是否存在且唯一？
- 长期行为是否稳定？
- 奇性或混沌何时出现？
section: IV.12 §3.1
book_page: 473
book_page_end: 473
pdf_page: 496
pdf_page_end: 496
author: Sergiu Klainerman
status: null
status_cn: null
status_en: null
level: 4
value: 1.9200000000000002
color: '#fb923c'
keywords:
- 适定性
- Well-Posedness
- IV.12 §3.1
- 偏微分方程
- Partial Differential Equations
- Dirac
- 分布
- Ill-posedness
source_synopsis_en: ''
outline: []
parent: section-field-partial-differential-equations-3-general-ideas-cfb2146
parent_article: field-partial-differential-equations
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: 24a64d1b720ce0a01233dcfd64db20ccf341f4baf1a1c3e117f4bcf832145818
source_character_count: 1278
content_path: cn/dynamics-pde/section-field-partial-differential-equations-3-1-well-posedness-841e0ab.md
relations:
- target: section-field-partial-differential-equations-3-general-ideas-cfb2146
  type: belongs_to
  label: 归属
  note: “适定性”是“一般思想”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
math_content_version: 0.5.0
source_catalog_id: section-field-partial-differential-equations-3-1-well-posedness-841e0ab
definition_count: 0
theory_statement_count: 1
formula_count: 8
concept_marker_count: 3
expanded_reference_count: 0
formula_confidence:
  high: 7
  low: 1
---

# 适定性

> English: **Well-Posedness**

## 概览

本节围绕“适定性”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“偏微分方程”以及微分方程与动力系统知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**微分方程与动力系统**
- 原书位置：**IV.12 §3.1**
- 书中页码：**473**
- PDF 页码：**496**
- 作者：**Sergiu Klainerman**
- 所属文章：**偏微分方程** / Partial Differential Equations

## 核心问题

- 解是否存在且唯一？
- 长期行为是否稳定？
- 奇性或混沌何时出现？

## 直接联系

- **归属** → **一般思想**：“适定性”是“一般思想”之下的原文章节节点。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# Well-Posedness：完整数学理论卡

> English: **Well-Posedness**

## 来源与覆盖

- **原书位置:** IV.12 §3.1
- **数学分支:** dynamics-pde
- **定义陈述:** 0
- **理论陈述:** 1
- **公式:** 8
- **概念标记:** 3
- **显式引用:** 0

## 严谨定义与定义性陈述

本条目未检测到显式定义句；请结合下方理论陈述与公式阅读。

## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. equation-or-identity · PDF p.496 · `high`

$$
(-\partial _{t} + \Delta )E_{d} = \delta _{0}
$$

- **原始转写:** `(-∂t + Δ)Ed = δ0`
- **英文上下文:** the equation (-∂t + Δ)Ed = δ0, where δ0 is the Dirac
- **转写说明:** clean mathematical typography

### F2. probability · PDF p.496 · `high`

$$
\mathbb{R}^{1 + d}
$$

- **原始转写:** `R1+d`
- **英文上下文:** distribution in R1+dsupported at the origin. That is,
- **转写说明:** clean mathematical typography

### F3. definition · PDF p.496 · `high`

$$
\delta _{0}(\phi ) = \phi (0, 0), \forall \phi \in C^{\infty}
$$

- **原始转写:** `δ0(φ) = φ(0, 0), ∀φ ∈C∞`
- **英文上下文:** distribution in R1+dsupported at the origin. That is, Recall that these are problems that admit unique solutions for given smooth initial or boundary conditions, fundamental solution can be defined for the Poisson,
- **转写说明:** clean mathematical typography

### F4. equation-or-identity · PDF p.496 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
\partial _{t} -\Delta u =
```

- **原始转写:** `∂t -Δu =`
- **英文上下文:** ∂t -Δu = 0 in one space dimension, with initial con-
- **转写说明:** expression appears truncated

### F5. definition · PDF p.496 · `high`

$$
u(0, x) = u_{0}
$$

- **原始转写:** `u(0, x) = u0`
- **英文上下文:** dition u(0, x) = u0. Define ^u(t, ξ) to be the Fourier
- **转写说明:** clean mathematical typography

### F6. mathematical-expression · PDF p.496 · `high`

$$
-t|\xi |^{2}
$$

- **原始转写:** `-t|ξ|2`
- **英文上下文:** results in the formula ^u(t, ξ) = ^u0(ξ)e-t|ξ|2. Thus, with
- **转写说明:** clean mathematical typography

### F7. equation-or-identity · PDF p.496 · `high`

$$
u(t, \xi ) = ^u_{0}(\xi )
$$

- **原始转写:** `u(t, ξ) = ^u0(ξ)`
- **英文上下文:** results in the formula ^u(t, ξ) = ^u0(ξ)e-t|ξ|2. Thus, with
- **转写说明:** clean mathematical typography

### F8. mathematical-expression · PDF p.496 · `high`

$$
\mathbb{R}^{1 + d}.
$$

- **原始转写:** `R1+d.`
- **英文上下文:** ment of topological methods for dealing with global properties of 10. That is, any function that is smooth and has compact support elliptic PDEs. Explicit Representations and Fundamental
- **转写说明:** clean mathematical typography


## 定理、命题与理论陈述

### T1. 定理 · PDF p.496 · `high`

**中文导读：** 这是“Well-Posedness”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> The first step in the study of a nonlinear evolution equation is a proof of a local-in-time existence and uniqueness theorem, similar to the one for ODEs.


## 数学概念清单

- **Dirac — Dirac** · PDF p.496
- **分布 — distribution** · PDF p.496
- **Ill-posedness — Ill-posedness** · PDF p.496

## 展开的原书交叉引用

本条目没有检测到显式方括号交叉引用。

## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
