---
id: section-field-stochastic-processes-5-1-harmonic-functions-c02ddc1
lang: cn
name: 调和函数
name_other: Harmonic Functions
name_cn: 调和函数
name_en: Harmonic Functions
kind: section
kind_label: 原文章节
branch: probability
branch_name: 概率与统计
summary: 本节围绕“调和函数”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“随机过程”以及概率与统计知识体系中的位置。
summary_cn: 本节围绕“调和函数”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“随机过程”以及概率与统计知识体系中的位置。
summary_en: Within “Stochastic Processes,” this section develops the topic's definitions, questions, examples, and conceptual
  relationships for “Harmonic Functions.” It is indexed as part of Probability & Statistics and connected to the source hierarchy
  and every explicit cross-reference detected in the book.
intuition: ''
objects:
- harmonic
- last
- Dirichlet prob
- lem
- stopping
- time
- strong Markov 性质
key_ideas: []
questions:
- 事件发生的概率多大？
- 平均与波动如何刻画？
- 数据能支持什么推断？
section: IV.24 §5.1
book_page: 652
book_page_end: 654
pdf_page: 675
pdf_page_end: 677
author: Jean-François Le Gall
status: null
status_cn: null
status_en: null
level: 4
value: 1.9200000000000002
color: '#60a5fa'
keywords:
- 调和函数
- Harmonic Functions
- IV.24 §5.1
- 随机过程
- Stochastic Processes
- harmonic
- last
- Dirichlet prob
- lem
- stopping
- time
- strong Markov 性质
source_synopsis_en: ''
outline: []
parent: section-field-stochastic-processes-5-brownian-motion-and-analysis-7d7b3fc
parent_article: field-stochastic-processes
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: 11a6a06e26c50319cf740f0f6c3ac8a1cf8ff0094a0966a04f092ede234bdd24
source_character_count: 4977
content_path: cn/probability/section-field-stochastic-processes-5-1-harmonic-functions-c02ddc1.md
relations:
- target: section-field-stochastic-processes-5-brownian-motion-and-analysis-7d7b3fc
  type: belongs_to
  label: 归属
  note: “调和函数”是“布朗运动与分析”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
math_content_version: 0.5.0
source_catalog_id: section-field-stochastic-processes-5-1-harmonic-functions-c02ddc1
definition_count: 3
theory_statement_count: 2
formula_count: 4
concept_marker_count: 7
expanded_reference_count: 0
formula_confidence:
  high: 4
---

# 调和函数

> English: **Harmonic Functions**

## 概览

本节围绕“调和函数”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“随机过程”以及概率与统计知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**概率与统计**
- 原书位置：**IV.24 §5.1**
- 书中页码：**652**
- PDF 页码：**675**
- 作者：**Jean-François Le Gall**
- 所属文章：**随机过程** / Stochastic Processes

## 核心问题

- 事件发生的概率多大？
- 平均与波动如何刻画？
- 数据能支持什么推断？

## 直接联系

- **归属** → **布朗运动与分析**：“调和函数”是“布朗运动与分析”之下的原文章节节点。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# Harmonic Functions：完整数学理论卡

> English: **Harmonic Functions**

## 来源与覆盖

- **原书位置:** IV.24 §5.1
- **数学分支:** probability
- **定义陈述:** 3
- **理论陈述:** 2
- **公式:** 4
- **概念标记:** 7
- **显式引用:** 0

## 严谨定义与定义性陈述

### D1. harmonic

- **英文术语:** harmonic
- **证据位置:** PDF p.675-677; confidence `high`

**中文结构化表述：** 当满足以下条件时，称该对象为“harmonic”： the average value of h over any closed ball contained in U, or equivalently the average value over the boundary of any such ball, is equal to its value at the center of the ball。

**原文严谨表述：**

> A continuous function h defined on an open subset U of R d is called harmonic if the average value of h over any closed ball contained in U, or equivalently the average value over the boundary of any such ball, is equal to its value at the center of the ball.

### D2. harmonic

- **英文术语:** harmonic
- **证据位置:** PDF p.675-677; confidence `medium`

**中文结构化表述：** harmonic 的充要条件为：it is twice continuously differentiable and Δ h = 0。

**原文严谨表述：**

> A basic result of analysis is that h is harmonic if and only if it is twice continuously differentiable and Δ h = 0.

### D3. Definition 3

- **英文术语:** Definition 3
- **证据位置:** PDF p.675-677; confidence `medium`

**中文结构化表述：** “”的严格含义由下列英文陈述给出。

**原文严谨表述：**

> Informally, this means that T does not depend on what the Brownian motion does after T.


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. equation-or-identity · PDF p.675 · `high`

$$
\Delta h = 0.
$$

- **原始转写:** `Δh = 0.`
- **英文上下文:** if it is twice continuously differentiable and Δh = 0.
- **转写说明:** clean mathematical typography

### F2. mathematical-expression · PDF p.676 · `high`

$$
h(B_{t})
$$

- **原始转写:** `h(Bt)`
- **英文上下文:** gale. It follows from this that h(Bt) is a martingale if
- **转写说明:** clean mathematical typography

### F3. mathematical-expression · PDF p.676 · `high`

$$
B_{t}-B_{T}
$$

- **原始转写:** `Bt-BT`
- **英文上下文:** T < t, the value of Bt-BT is independent of Bs for s ⩽T.
- **转写说明:** clean mathematical typography

### F4. inequality · PDF p.676 · `high`

$$
s \le T.
$$

- **原始转写:** `s ⩽T.`
- **英文上下文:** T < t, the value of Bt-BT is independent of Bs for s ⩽T.
- **转写说明:** clean mathematical typography


## 定理、命题与理论陈述

### T1. 理论陈述 · PDF p.675-677 · `medium`

**中文导读：** 这是“Harmonic Functions”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Recall that the Markov property of a Brownian motion states that, given a fixed time T and another time t with T < t, the value of B t - B T is independent of B s for s ⩽ T.

### T2. 理论陈述 · PDF p.675-677 · `medium`

**中文导读：** 这是“Harmonic Functions”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> It may seem that we are applying this principle in the argument above, taking T to be the first time that the Brownian motion reaches the boundary of the ball.


## 数学概念清单

- **harmonic — harmonic** · PDF p.675
- **last — last** · PDF p.676
- **Dirichlet prob — Dirichlet prob-** · PDF p.676
- **lem — lem** · PDF p.676
- **stopping — stopping** · PDF p.676
- **time — time** · PDF p.676
- **strong Markov 性质 — strong Markov property** · PDF p.676

## 展开的原书交叉引用

本条目没有检测到显式方括号交叉引用。

## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
