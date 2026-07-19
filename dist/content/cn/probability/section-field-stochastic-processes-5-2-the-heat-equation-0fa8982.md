---
id: section-field-stochastic-processes-5-2-the-heat-equation-0fa8982
lang: cn
name: 热方程
name_other: The Heat Equation
name_cn: 热方程
name_en: The Heat Equation
kind: section
kind_label: 原文章节
branch: probability
branch_name: 概率与统计
summary: 本节围绕“热方程”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“随机过程”以及概率与统计知识体系中的位置。
summary_cn: 本节围绕“热方程”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“随机过程”以及概率与统计知识体系中的位置。
summary_en: Within “Stochastic Processes,” this section develops the topic's definitions, questions, examples, and conceptual
  relationships for “The Heat Equation.” It is indexed as part of Probability & Statistics and connected to the source hierarchy
  and every explicit cross-reference detected in the book.
intuition: ''
objects:
- f(B t的expected 值
key_ideas: []
questions:
- 事件发生的概率多大？
- 平均与波动如何刻画？
- 数据能支持什么推断？
section: IV.24 §5.2
book_page: 654
book_page_end: 654
pdf_page: 677
pdf_page_end: 677
author: Jean-François Le Gall
status: null
status_cn: null
status_en: null
level: 4
value: 1.9200000000000002
color: '#60a5fa'
keywords:
- 热方程
- The Heat Equation
- IV.24 §5.2
- 随机过程
- Stochastic Processes
- f(B t的expected 值
source_synopsis_en: ''
outline: []
parent: section-field-stochastic-processes-5-brownian-motion-and-analysis-7d7b3fc
parent_article: field-stochastic-processes
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: 6e0402b101ea24aa1a51b18d46798cf98959e0f90543a341101e3528c2be42f6
source_character_count: 2343
content_path: cn/probability/section-field-stochastic-processes-5-2-the-heat-equation-0fa8982.md
relations:
- target: section-field-stochastic-processes-5-brownian-motion-and-analysis-7d7b3fc
  type: belongs_to
  label: 归属
  note: “热方程”是“布朗运动与分析”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: concept-heat-equation
  type: explains
  label: 解释
  note: 原文章节“热方程”直接解释或展开知识节点“热方程”。
  directed: true
  weight: 0.78
  hidden: false
  layer: source-alignment
- target: concept-heat-equation
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“热方程”显式引用“热方程（III.36）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 677
  count: 1
  evidence_en:
  - perature distribution at time 0, then the heat equation [III.36] models what happens to the temperature at subsequent
    times. To find a solution to this equation
math_content_version: 0.5.0
source_catalog_id: section-field-stochastic-processes-5-2-the-heat-equation-0fa8982
definition_count: 3
theory_statement_count: 3
formula_count: 8
concept_marker_count: 1
expanded_reference_count: 1
formula_confidence:
  high: 8
---

# 热方程

> English: **The Heat Equation**

## 概览

本节围绕“热方程”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“随机过程”以及概率与统计知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**概率与统计**
- 原书位置：**IV.24 §5.2**
- 书中页码：**654**
- PDF 页码：**677**
- 作者：**Jean-François Le Gall**
- 所属文章：**随机过程** / Stochastic Processes

## 核心问题

- 事件发生的概率多大？
- 平均与波动如何刻画？
- 数据能支持什么推断？

## 直接联系

- **归属** → **布朗运动与分析**：“热方程”是“布朗运动与分析”之下的原文章节节点。
- **解释** → **热方程**：原文章节“热方程”直接解释或展开知识节点“热方程”。
- **书内交叉引用** → **热方程**：原书在“热方程”中显式指向“热方程”（聚合 1 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# The Heat Equation：完整数学理论卡

> English: **The Heat Equation**

## 来源与覆盖

- **原书位置:** IV.24 §5.2
- **数学分支:** probability
- **定义陈述:** 3
- **理论陈述:** 3
- **公式:** 8
- **概念标记:** 1
- **显式引用:** 1

## 严谨定义与定义性陈述

### D1. Definition 1

- **英文术语:** Definition 1
- **证据位置:** PDF p.677; confidence `high`

**中文结构化表述：** “”的严格含义由下列英文陈述给出。

**原文严谨表述：**

> To find a solution to this equation with initial value f means to find a continuous function u(t, x), defined for every t ⩾ 0 and x ∈ R d, that solves the partial differential equation ∂u ∂t = 1 2 Δ u whenever t > 0, and that satisfies the condition u(0, x) = f(x) for every x.

### D2. f(B t的expected 值

- **英文术语:** the expected value of f(B t
- **证据位置:** PDF p.677; confidence `high`

**中文结构化表述：** “f(B t的expected 值”按英文陈述中的等式、集合或公理条件定义。

**原文严谨表述：**

> (The factor 1 2 in this equation is not important but it makes the probabilistic interpretation easier to express.) The heat equation also has a simple solution in terms of Brownian motion: u(t, x) is defined to be the expected value of f(B t) when B t is a Brownian motion that starts at x.

### D3. Definition 3

- **英文术语:** Definition 3
- **证据位置:** PDF p.677; confidence `medium`

**中文结构化表述：** “”的严格含义由下列英文陈述给出。

**原文严谨表述：**

> This means that we specify an initial value f(x) for the temperature of each point x ∈ U and stipulate that the temperature at the boundary is kept at 0.


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. definition · PDF p.677 · `high`

$$
x \in \mathbb{R}^{d}
$$

- **原始转写:** `x ∈Rd`
- **英文上下文:** u(t, x), defined for every t ⩾0 and x ∈Rd, that solves
- **转写说明:** clean mathematical typography

### F2. definition · PDF p.677 · `high`

$$
\partial u\partial t= 1
$$

- **原始转写:** `∂u∂t= 1`
- **英文上下文:** u(t, x), defined for every t ⩾0 and x ∈Rd, that solves the partial differential equation 2Δu whenever t
- **转写说明:** clean mathematical typography

### F3. equation-or-identity · PDF p.677 · `high`

$$
u(0, x) = f(x)
$$

- **原始转写:** `u(0, x) = f(x)`
- **英文上下文:** > 0, and that satisfies the condition 2in this equation is not important but it makes the probabilistic
- **转写说明:** clean mathematical typography

### F4. mathematical-expression · PDF p.677 · `high`

$$
f(B_{t})
$$

- **原始转写:** `f(Bt)`
- **英文上下文:** expected value of f(Bt) when Bt is a Brownian motion
- **转写说明:** clean mathematical typography

### F5. equation-or-identity · PDF p.677 · `high`

$$
x \in U, u(t, x) = 0
$$

- **原始转写:** `x ∈U, u(t, x) = 0`
- **英文上下文:** late that the temperature at the boundary is kept at 0. In other words, we want to find a function u(t, x) for every time t ⩾0 and every x in the boundary of U, and u satisfies the heat equation inside U. In
- **转写说明:** clean mathematical typography

### F6. mathematical-expression · PDF p.677 · `high`

$$
(B_{t})
$$

- **原始转写:** `(Bt)`
- **英文上下文:** Brownian motion (Bt) starting at x. Let gt = f(Bt) if
- **转写说明:** clean mathematical typography

### F7. equation-or-identity · PDF p.677 · `high`

$$
g_{t} = f(B_{t})
$$

- **原始转写:** `gt = f(Bt)`
- **英文上下文:** Brownian motion (Bt) starting at x. Let gt = f(Bt) if
- **转写说明:** clean mathematical typography

### F8. equation-or-identity · PDF p.677 · `high`

$$
g_{t} = 0
$$

- **原始转写:** `gt = 0`
- **英文上下文:** it has not left U at any time before t, and let gt = 0
- **转写说明:** clean mathematical typography


## 定理、命题与理论陈述

### T1. 公式性陈述 · PDF p.677 · `medium`

**中文导读：** 这是“The Heat Equation”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> The preceding probabilistic representation is quite easy to derive since one can write down an explicit formula for the expectation of f(B t) in terms of the Gaussian density function.

### T2. 公式性陈述 · PDF p.677 · `medium`

**中文导读：** 这是“The Heat Equation”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Given this formula, all we have to do is differentiate it and check that the equation is satisfied.

### T3. 公式性陈述 · PDF p.677 · `medium`

**中文导读：** 这是“The Heat Equation”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> However, the connection between Brownian motion and the heat equation is much deeper, and in many other cases there is a probabilistic representation for a solution but no explicit formula.


## 数学概念清单

- **f(B t的expected 值 — the expected value of f(B t** · PDF p.677

## 展开的原书交叉引用

### R1. 热方程 (III.36)

- **对应英文:** The Heat Equation
- **图谱节点:** `concept-heat-equation`
- **出现次数:** 1
- **证据 PDF 页:** 677
> 原文在 PDF 第 677 页显式引用“热方程（III.36）”。


## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
