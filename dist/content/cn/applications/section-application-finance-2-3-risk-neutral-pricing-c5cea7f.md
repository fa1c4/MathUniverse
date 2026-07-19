---
id: section-application-finance-2-3-risk-neutral-pricing-c5cea7f
lang: cn
name: 风险中性定价
name_other: Risk-Neutral Pricing
name_cn: 风险中性定价
name_en: Risk-Neutral Pricing
kind: section
kind_label: 原文章节
branch: applications
branch_name: 跨学科应用
summary: 本节围绕“风险中性定价”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“货币与金融数学”以及跨学科应用知识体系中的位置。
summary_cn: 本节围绕“风险中性定价”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“货币与金融数学”以及跨学科应用知识体系中的位置。
summary_en: Within “The Mathematics of Money,” this section develops the topic's definitions, questions, examples, and conceptual
  relationships for “Risk-Neutral Pricing.” It is indexed as part of Applications & Interdisciplinary Mathematics and connected
  to the source hierarchy and every explicit cross-reference detected in the book.
intuition: ''
objects:
- 风险中性定价
- discounted prices
- equivalent
- risk neutral
- only
- vari
- ance gamma 模型
key_ideas: []
questions:
- 现实系统如何建模？
- 模型的假设和误差是什么？
- 数学结构如何产生可操作结论？
section: VII.9 §2.3
book_page: 912
book_page_end: 913
pdf_page: 935
pdf_page_end: 936
author: Mark Joshi
status: null
status_cn: null
status_en: null
level: 4
value: 1.9200000000000002
color: '#84cc16'
keywords:
- 风险中性定价
- Risk-Neutral Pricing
- VII.9 §2.3
- 货币与金融数学
- The Mathematics of Money
- discounted prices
- equivalent
- risk neutral
- only
- vari
- ance gamma 模型
source_synopsis_en: ''
outline: []
parent: section-application-finance-2-derivatives-pricing-1553829
parent_article: application-finance
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: fe16fe37c90e604671eab8fd4c9b9b2f0bc2a170c2b72aa5e7ca052b6933d008
source_character_count: 4371
content_path: cn/applications/section-application-finance-2-3-risk-neutral-pricing-c5cea7f.md
relations:
- target: section-application-finance-2-derivatives-pricing-1553829
  type: belongs_to
  label: 归属
  note: “风险中性定价”是“衍生品定价”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: section-field-stochastic-processes-4-ito-s-formula-and-martingales-8688c12
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“风险中性定价”显式引用“Itô’s Formula and Martingales（IV.24 §4）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 935
  count: 1
  evidence_en:
  - 'the ultimate unfair game: the player can only make money. By contrast, a martingale [IV.24 §4] encapsulates the notion
    of a fair game: it is a random process'
- target: section-concept-probability-distributions-2-probability-spaces-de71a72
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“风险中性定价”显式引用“Probability Spaces（III.71 §2）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 935
  count: 1
  evidence_en:
  - 'introducing martingales into the analysis: by changing the probability measure [III.71 §2] that one uses. If you look
    back at the definition of arbitrage, you'
math_content_version: 0.5.0
source_catalog_id: section-application-finance-2-3-risk-neutral-pricing-c5cea7f
definition_count: 5
theory_statement_count: 4
formula_count: 2
concept_marker_count: 7
expanded_reference_count: 2
formula_confidence:
  high: 2
---

# 风险中性定价

> English: **Risk-Neutral Pricing**

## 概览

本节围绕“风险中性定价”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“货币与金融数学”以及跨学科应用知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**跨学科应用**
- 原书位置：**VII.9 §2.3**
- 书中页码：**912**
- PDF 页码：**935**
- 作者：**Mark Joshi**
- 所属文章：**货币与金融数学** / Mathematics of Money

## 核心问题

- 现实系统如何建模？
- 模型的假设和误差是什么？
- 数学结构如何产生可操作结论？

## 直接联系

- **归属** → **衍生品定价**：“风险中性定价”是“衍生品定价”之下的原文章节节点。
- **书内交叉引用** → **Itô 公式与鞅**：原书在“风险中性定价”中显式指向“Itô 公式与鞅”（聚合 1 次）。
- **书内交叉引用** → **概率空间**：原书在“风险中性定价”中显式指向“概率空间”（聚合 1 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# Risk-Neutral Pricing：完整数学理论卡

> English: **Risk-Neutral Pricing**

## 来源与覆盖

- **原书位置:** VII.9 §2.3
- **数学分支:** applications
- **定义陈述:** 5
- **理论陈述:** 4
- **公式:** 2
- **概念标记:** 7
- **显式引用:** 2

## 严谨定义与定义性陈述

### D1. Definition 1

- **英文术语:** Definition 1
- **证据位置:** PDF p.935-936; confidence `medium`

**中文结构化表述：** “”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> After all, why buy shares if their mean return is no better than that of a bond that carries no risk?

### D2. equivalent

- **英文术语:** equivalent
- **证据位置:** PDF p.935-936; confidence `medium`

**中文结构化表述：** “equivalent”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> Two measures with the same sets of measure zero are said to be equivalent.

### D3. Definition 3

- **英文术语:** Definition 3
- **证据位置:** PDF p.935-936; confidence `medium`

**中文结构化表述：** “”的严格含义由下列英文陈述给出。

**原文严谨表述：**

> This means that we can change the term μ.

### D4. Definition 4

- **英文术语:** Definition 4
- **证据位置:** PDF p.935-936; confidence `medium`

**中文结构化表述：** “”的严格含义由下列英文陈述给出。

**原文严谨表述：**

> (The extra 2 σ 2 in the drift comes from the concavity of the coor- - 1 dinate change to log-space.) This means that the expectation has been taken in such a way that shares do not carry any greater return, on average, than bonds.

### D5. risk neutral

- **英文术语:** risk neutral
- **证据位置:** PDF p.935-936; confidence `medium`

**中文结构化表述：** 原文将该对象命名为“risk neutral”；严格条件见英文陈述。

**原文严谨表述：**

> (An investor who does not demand such compensation is said to be risk neutral.) However, now that we are measuring expectations differently, we have managed to build an equivalent model in which this is no longer the case.


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. equation-or-identity · PDF p.935 · `high`

$$
\mu = r -^{1}
$$

- **原始转写:** `μ = r -1`
- **英文上下文:** A good value to choose turns out to be μ = r -1
- **转写说明:** clean mathematical typography

### F2. equation-or-identity · PDF p.936 · `high`

$$
E(S/B_{t}) = S/B_{0}
$$

- **原始转写:** `E(S/Bt) = S/B0`
- **英文上下文:** With this value of μ, one has ian motion with drift. In particular, market crashes (8) occur. For example, in October 1987 the stock market
- **转写说明:** clean mathematical typography


## 定理、命题与理论陈述

### T1. 定理 · PDF p.935-936 · `high`

**中文导读：** 这是“Risk-Neutral Pricing”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> A theorem of Girsanov says that if you change the drift of a Brownian motion, then the measure that you derive from it will be equivalent to the measure you had before.

### T2. 理论陈述 · PDF p.935-936 · `medium`

**中文导读：** 这是“Risk-Neutral Pricing”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Of course, this merely shows that the price is nonarbitrageable, rather than that it is the only nonarbitrageable price.

### T3. 理论陈述 · PDF p.935-936 · `medium`

**中文导读：** 这是“Risk-Neutral Pricing”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> However, work by Harrison and Kreps (1979) and by Harrison and Pliska (1981) shows that if a system of prices is nonarbitrageable, then there must be an equivalent martingale measure.

### T4. 定理 · PDF p.935-936 · `high`

**中文导读：** 这是“Risk-Neutral Pricing”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Not surprisingly, a theorem from pure mathematics, the Feynman- Kac theorem, joins the two approaches together by stating that certain second-order linear partial differential equations can be solved by taking expectations of diffusive processes.


## 数学概念清单

- **风险中性定价 — risk-neutral pricing** · PDF p.935
- **discounted prices — discounted prices** · PDF p.935
- **equivalent — equivalent** · PDF p.935
- **risk neutral — risk neutral** · PDF p.936
- **only — only** · PDF p.936
- **vari — vari-** · PDF p.936
- **ance gamma 模型 — ance gamma model** · PDF p.936

## 展开的原书交叉引用

### R1. Probability Spaces (III.71 §2)

- **对应英文:** Probability Spaces
- **图谱节点:** `section-concept-probability-distributions-2-probability-spaces-de71a72`
- **出现次数:** 1
- **证据 PDF 页:** 935
> 原文在 PDF 第 935 页显式引用“Probability Spaces（III.71 §2）”。

### R2. Itô’s Formula and Martingales (IV.24 §4)

- **对应英文:** Itô’s Formula and Martingales
- **图谱节点:** `section-field-stochastic-processes-4-ito-s-formula-and-martingales-8688c12`
- **出现次数:** 1
- **证据 PDF 页:** 935
> 原文在 PDF 第 935 页显式引用“Itô’s Formula and Martingales（IV.24 §4）”。


## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
