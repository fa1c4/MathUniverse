---
id: section-field-computational-complexity-6-4-weak-random-sources-ff10f2a
lang: cn
name: 弱随机源
name_other: Weak Random Sources
name_cn: 弱随机源
name_en: Weak Random Sources
kind: section
kind_label: 原文章节
branch: computation
branch_name: 计算、算法与数值
summary: 本节围绕“弱随机源”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“计算复杂性”以及计算、算法与数值知识体系中的位置。
summary_cn: 本节围绕“弱随机源”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“计算复杂性”以及计算、算法与数值知识体系中的位置。
summary_en: Within “Computational Complexity,” this section develops the topic's definitions, questions, examples, and conceptual
  relationships for “Weak Random Sources.” It is indexed as part of Computation, Algorithms & Numerics and connected to the
  source hierarchy and every explicit cross-reference detected in the book.
intuition: ''
objects:
- randomness extractors
- one-way 函数
- aver
- age
key_ideas: []
questions:
- 问题是否可计算？
- 算法需要多少时间和空间？
- 近似误差是否稳定？
section: IV.20 §6.4
book_page: 599
book_page_end: 599
pdf_page: 622
pdf_page_end: 622
author: Oded Goldreich and Avi Wigderson
status: null
status_cn: null
status_en: null
level: 4
value: 1.9200000000000002
color: '#8b5cf6'
keywords:
- 弱随机源
- Weak Random Sources
- IV.20 §6.4
- 计算复杂性
- Computational Complexity
- randomness extractors
- one-way 函数
- aver
- age
source_synopsis_en: ''
outline: []
parent: section-field-computational-complexity-6-randomized-computation-e94e90f
parent_article: field-computational-complexity
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: d101cef3690135c39b4fc8e1e07670c2ac41fd6b48600eba3d27def6aa93b6fd
source_character_count: 2936
content_path: cn/computation/section-field-computational-complexity-6-4-weak-random-sources-ff10f2a.md
relations:
- target: section-field-computational-complexity-6-randomized-computation-e94e90f
  type: belongs_to
  label: 归属
  note: “弱随机源”是“随机化计算”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
math_content_version: 0.5.0
source_catalog_id: section-field-computational-complexity-6-4-weak-random-sources-ff10f2a
definition_count: 3
theory_statement_count: 2
formula_count: 2
concept_marker_count: 4
expanded_reference_count: 0
formula_confidence:
  high: 1
  medium: 1
---

# 弱随机源

> English: **Weak Random Sources**

## 概览

本节围绕“弱随机源”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“计算复杂性”以及计算、算法与数值知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**计算、算法与数值**
- 原书位置：**IV.20 §6.4**
- 书中页码：**599**
- PDF 页码：**622**
- 作者：**Oded Goldreich and Avi Wigderson**
- 所属文章：**计算复杂性** / Computational Complexity

## 核心问题

- 问题是否可计算？
- 算法需要多少时间和空间？
- 近似误差是否稳定？

## 直接联系

- **归属** → **随机化计算**：“弱随机源”是“随机化计算”之下的原文章节节点。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# Weak Random Sources：完整数学理论卡

> English: **Weak Random Sources**

## 来源与覆盖

- **原书位置:** IV.20 §6.4
- **数学分支:** computation
- **定义陈述:** 3
- **理论陈述:** 2
- **公式:** 2
- **概念标记:** 4
- **显式引用:** 0

## 严谨定义与定义性陈述

### D1. randomness extractors

- **英文术语:** randomness extractors
- **证据位置:** PDF p.622; confidence `medium`

**中文结构化表述：** “randomness extractors”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> Algorithms that convert imperfect randomness into a stream of almost completely independent and unbiased bits are called randomness extractors, and near optimal ones have been constructed.

### D2. Definition 2

- **英文术语:** Definition 2
- **证据位置:** PDF p.622; confidence `medium`

**中文结构化表述：** “”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> A simple solution consists of tossing the coin twice, outputting 1 if the result is Heads followed by Tails and 0 if the result is Tails followed by Heads, and otherwise continuing to the next attempt.

### D3. Definition 3

- **英文术语:** Definition 3
- **证据位置:** PDF p.622; confidence `medium`

**中文结构化表述：** “”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> Here a good solution consists of tossing all coins and outputting the parity of the number of Heads.


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. inequality · PDF p.622 · `high`

$$
< p <_{3} 2
$$

- **原始转写:** `3< p < 2`
- **英文上下文:** age. For example, for factoring it is believed that the are in possession of a biased coin that has probability 3, but you do 3, 2
- **转写说明:** clean mathematical typography

### F2. mathematical-expression · PDF p.622 · `medium`

$$
P \ne NP
$$

- **原始转写:** `P ≠NP`
- **英文上下文:** If P ≠NP, as almost everybody believes, then there
- **转写说明:** fragment, residual prose, or long multi-line expression


## 定理、命题与理论陈述

### T1. 理论陈述 · PDF p.622 · `medium`

**中文导读：** 这是“Weak Random Sources”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> It can be shown that the outcome will be 1 with a probability that is exponentially (in n) close to 1 2.

### T2. 理论陈述 · PDF p.622 · `medium`

**中文导读：** 这是“Weak Random Sources”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> It can be shown that in this case you cannot do better than simply outputting the outcome of the first coin.


## 数学概念清单

- **randomness extractors — randomness extractors** · PDF p.622
- **one-way 函数 — one-way functions** · PDF p.622
- **aver — on aver-** · PDF p.622
- **age — age** · PDF p.622

## 展开的原书交叉引用

本条目没有检测到显式方括号交叉引用。

## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
