---
id: result-central-limit
lang: cn
name: 中心极限定理
name_other: Central Limit Theorem
name_cn: 中心极限定理
name_en: Central Limit Theorem
kind: theorem
kind_label: 定理
branch: probability
branch_name: 概率与统计
summary: 在广泛条件下，许多独立随机变量的标准化和趋近正态分布。
summary_cn: 在广泛条件下，许多独立随机变量的标准化和趋近正态分布。
summary_en: This result entry situates Central Limit Theorem in its mathematical setting. It records whether the item is a
  theorem, conjecture, paradox, or problem, why it matters, and which concepts and fields it connects.
intuition: ''
objects: []
key_ideas: []
questions:
- 事件发生的概率多大？
- 平均与波动如何刻画？
section: V.6
book_page: 687
book_page_end: 687
pdf_page: 710
pdf_page_end: 710
author: null
status: 已证明
status_cn: 已证明
status_en: Proved
level: 3
value: 5.5
color: '#60a5fa'
keywords:
- 中心极限定理
- Central Limit Theorem
- V.6
- 概率与统计
- Probability & Statistics
source_synopsis_en: This result entry situates Central Limit Theorem in its mathematical setting. It records whether the item
  is a theorem, conjecture, paradox, or problem, why it matters, and which concepts and fields it connects.
outline: []
parent: null
parent_article: null
content_status: deep-source-theory-card
translation_quality: curated
source_kind: null
source_sha256: 62dd5653df3a18bce42fc3aa5e9a646197f38908fd754e4779af9d7dc7082da9
source_character_count: null
content_path: cn/probability/result-central-limit.md
relations:
- target: branch-probability
  type: belongs_to
  label: 归属
  note: 中心极限定理主要属于概率与统计。
  directed: true
  weight: 0.55
  hidden: true
  layer: curated
- target: concept-measures
  type: theorem_about
  label: 定理/问题涉及
  note: 该定理、猜想或问题直接涉及这一对象或分支。
  directed: true
  weight: 1.25
  hidden: false
  layer: curated
- target: concept-probability-distributions
  type: theorem_about
  label: 定理/问题涉及
  note: 该定理、猜想或问题直接涉及这一对象或分支。
  directed: true
  weight: 1.25
  hidden: false
  layer: curated
- target: field-stochastic-processes
  type: theorem_about
  label: 定理/问题涉及
  note: 该定理、猜想或问题直接涉及这一对象或分支。
  directed: true
  weight: 1.25
  hidden: false
  layer: curated
- target: section-concept-probability-distributions-5-the-normal-distribution-and-the-central-limit-th-f28336a
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“中心极限定理”显式引用“The Normal Distribution and the Central Limit Theorem（III.71 §5）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 710
  count: 1
  evidence_en:
  - and variance. Details may be found in probability distributions [III.71 §5]. V.7
math_content_version: 0.5.0
source_catalog_id: result-central-limit
definition_count: 4
theory_statement_count: 2
formula_count: 0
concept_marker_count: 0
expanded_reference_count: 1
formula_confidence: {}
---

# 中心极限定理

> English: **Central Limit Theorem**

## 概览

在广泛条件下，许多独立随机变量的标准化和趋近正态分布。

## 知识地图坐标

- 类型：**定理**
- 分支：**概率与统计**
- 原书位置：**V.6**
- 书中页码：**687**
- PDF 页码：**710**

## 核心问题

- 事件发生的概率多大？
- 平均与波动如何刻画？

## 直接联系

- **归属** → **概率与统计**：中心极限定理主要属于概率与统计。
- **定理/问题涉及** → **测度**：该定理、猜想或问题直接涉及这一对象或分支。
- **定理/问题涉及** → **概率分布**：该定理、猜想或问题直接涉及这一对象或分支。
- **定理/问题涉及** → **随机过程**：该定理、猜想或问题直接涉及这一对象或分支。
- **书内交叉引用** → **正态分布与中心极限定理**：原书在“中心极限定理”中显式指向“正态分布与中心极限定理”（聚合 1 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# 中心极限定理：完整数学理论卡

> English: **The Central Limit Theorem**

## 来源与覆盖

- **原书位置:** V.6
- **数学分支:** probability
- **定义陈述:** 4
- **理论陈述:** 2
- **公式:** 0
- **概念标记:** 0
- **显式引用:** 1

## 严谨定义与定义性陈述

### D1. Definition 1

- **英文术语:** Definition 1
- **证据位置:** PDF p.710; confidence `medium`

**中文结构化表述：** “”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> Suppose also that they have mean 0 and variance 1.

### D2. Definition 2

- **英文术语:** Definition 2
- **证据位置:** PDF p.710; confidence `medium`

**中文结构化表述：** “”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> Then X 1 + · · · + X n has mean 0 and variance n .

### D3. Definition 3

- **英文术语:** Definition 3
- **证据位置:** PDF p.710; confidence `medium`

**中文结构化表述：** “”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> (The variance is n because the X i are independent.) Therefore, Y n = (X 1 + · · · + X n )/ √ n has mean 0 and variance 1.

### D4. Definition 4

- **英文术语:** Definition 4
- **证据位置:** PDF p.710; confidence `medium`

**中文结构化表述：** “”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> It is easy to deduce from this a similar result for random variables with any finite mean and variance.


## 完整公式与数学表达式

本条目未检测到可稳定转写的公式。

## 定理、命题与理论陈述

### T1. 定理 · PDF p.710 · `high`

**中文导读：** 这是“中心极限定理”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> The Central Limit Theorem The central limit theorem is a fundamental result in probability concerning sums of independent random variables.

### T2. 定理 · PDF p.710 · `high`

**中文导读：** 这是“中心极限定理”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> The central limit theorem states that, regardless of the distribution of the X i , the random variable Y n converges to a standard normal distribution.


## 数学概念清单

未检测到独立的斜体定义标记。

## 展开的原书交叉引用

### R1. The Normal Distribution and the Central Limit Theorem (III.71 §5)

- **对应英文:** The Normal Distribution and the Central Limit Theorem
- **图谱节点:** `section-concept-probability-distributions-5-the-normal-distribution-and-the-central-limit-th-f28336a`
- **出现次数:** 1
- **证据 PDF 页:** 710
> 原文在 PDF 第 710 页显式引用“The Normal Distribution and the Central Limit Theorem（III.71 §5）”。


## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
