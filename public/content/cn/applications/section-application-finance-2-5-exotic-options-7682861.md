---
id: section-application-finance-2-5-exotic-options-7682861
lang: cn
name: 奇异期权
name_other: Exotic Options
name_cn: 奇异期权
name_en: Exotic Options
kind: section
kind_label: 原文章节
branch: applications
branch_name: 跨学科应用
summary: 本节围绕“奇异期权”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“货币与金融数学”以及跨学科应用知识体系中的位置。
summary_cn: 本节围绕“奇异期权”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“货币与金融数学”以及跨学科应用知识体系中的位置。
summary_en: Within “The Mathematics of Money,” this section develops the topic's definitions, questions, examples, and conceptual
  relationships for “Exotic Options.” It is indexed as part of Applications & Interdisciplinary Mathematics and connected
  to the source hierarchy and every explicit cross-reference detected in the book.
intuition: ''
objects:
- Asian option
key_ideas: []
questions:
- 现实系统如何建模？
- 模型的假设和误差是什么？
- 数学结构如何产生可操作结论？
section: VII.9 §2.5
book_page: 913
book_page_end: 914
pdf_page: 936
pdf_page_end: 937
author: Mark Joshi
status: null
status_cn: null
status_en: null
level: 4
value: 1.9200000000000002
color: '#84cc16'
keywords:
- 奇异期权
- Exotic Options
- VII.9 §2.5
- 货币与金融数学
- The Mathematics of Money
- Asian option
source_synopsis_en: ''
outline: []
parent: section-application-finance-2-derivatives-pricing-1553829
parent_article: application-finance
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: 2d7a41f5c0d5d0dcd4502702fb4413c20c37ba892143b8c1bfd57f483693ca6b
source_character_count: 2397
content_path: cn/applications/section-application-finance-2-5-exotic-options-7682861.md
relations:
- target: section-application-finance-2-derivatives-pricing-1553829
  type: belongs_to
  label: 归属
  note: “奇异期权”是“衍生品定价”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: section-concept-probability-distributions-5-the-normal-distribution-and-the-central-limit-th-f28336a
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“奇异期权”显式引用“The Normal Distribution and the Central Limit Theorem（III.71 §5）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 937
  count: 1
  evidence_en:
  - and computes their average. It follows from the central limit theorem [III.71 §5] that the error after N draws is approximately
    distributed as a normal distri-
math_content_version: 0.5.0
source_catalog_id: section-application-finance-2-5-exotic-options-7682861
definition_count: 1
theory_statement_count: 2
formula_count: 2
concept_marker_count: 1
expanded_reference_count: 1
formula_confidence:
  high: 2
---

# 奇异期权

> English: **Exotic Options**

## 概览

本节围绕“奇异期权”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“货币与金融数学”以及跨学科应用知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**跨学科应用**
- 原书位置：**VII.9 §2.5**
- 书中页码：**913**
- PDF 页码：**936**
- 作者：**Mark Joshi**
- 所属文章：**货币与金融数学** / Mathematics of Money

## 核心问题

- 现实系统如何建模？
- 模型的假设和误差是什么？
- 数学结构如何产生可操作结论？

## 直接联系

- **归属** → **衍生品定价**：“奇异期权”是“衍生品定价”之下的原文章节节点。
- **书内交叉引用** → **正态分布与中心极限定理**：原书在“奇异期权”中显式指向“正态分布与中心极限定理”（聚合 1 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# Exotic Options：完整数学理论卡

> English: **Exotic Options**

## 来源与覆盖

- **原书位置:** VII.9 §2.5
- **数学分支:** applications
- **定义陈述:** 1
- **理论陈述:** 2
- **公式:** 2
- **概念标记:** 1
- **显式引用:** 1

## 严谨定义与定义性陈述

### D1. Definition 1

- **英文术语:** Definition 1
- **证据位置:** PDF p.936-937; confidence `medium`

**中文结构化表述：** “”的严格含义由下列英文陈述给出。

**原文严谨表述：**

> However, these tend to be the exception rather than the rule, and this means that one must resort to numerical techniques.


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. mathematical-expression · PDF p.937 · `high`

$$
f(X_{i})
$$

- **原始转写:** `f(Xi)`
- **英文上下文:** pendent samples Xi of X, calculates f(Xi) for each one
- **转写说明:** clean mathematical typography

### F2. mathematical-expression · PDF p.937 · `high`

$$
N^{- 1 / 2}
$$

- **原始转写:** `N-1/2`
- **英文上下文:** bution with variance equal to N-1/2times the variance
- **转写说明:** clean mathematical typography


## 定理、命题与理论陈述

### T1. 理论陈述 · PDF p.936-937 · `high`

**中文导读：** 这是“Exotic Options”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> The basis of this method is very simple: both intuitively and (via the law of large numbers) mathematically, an expectation is the long-run average of a series of independent samples of a random variable X.

### T2. 定理 · PDF p.936-937 · `high`

**中文导读：** 这是“Exotic Options”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> It follows from the central limit theorem [III.71 §5] that the error after N draws is approximately distributed as a normal distribution with variance equal to N - 1 / 2 times the variance of f (X).


## 数学概念清单

- **Asian option — Asian option** · PDF p.937

## 展开的原书交叉引用

### R1. The Normal Distribution and the Central Limit Theorem (III.71 §5)

- **对应英文:** The Normal Distribution and the Central Limit Theorem
- **图谱节点:** `section-concept-probability-distributions-5-the-normal-distribution-and-the-central-limit-th-f28336a`
- **出现次数:** 1
- **证据 PDF 页:** 937
> 原文在 PDF 第 937 页显式引用“The Normal Distribution and the Central Limit Theorem（III.71 §5）”。


## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
