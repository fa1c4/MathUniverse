---
id: section-field-computational-complexity-3-3-the-big-conjecture-82bfa99
lang: cn
name: 大猜想
name_other: The Big Conjecture
name_cn: 大猜想
name_en: The Big Conjecture
kind: section
kind_label: 原文章节
branch: computation
branch_name: 计算、算法与数值
summary: 本节围绕“大猜想”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“计算复杂性”以及计算、算法与数值知识体系中的位置。
summary_cn: 本节围绕“大猜想”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“计算复杂性”以及计算、算法与数值知识体系中的位置。
summary_en: Within “Computational Complexity,” this section situates a major result or conjecture and its role in the surrounding
  theory for “The Big Conjecture.” It is indexed as part of Computation, Algorithms & Numerics and connected to the source
  hierarchy and every explicit cross-reference detected in the book.
intuition: ''
objects:
- 高效 ver的是否存在性
- 若干集合 implies 存在性的ification procedure
- it的高效 decision procedure
- nondeterministic machine
- fictitious
key_ideas: []
questions:
- 问题是否可计算？
- 算法需要多少时间和空间？
- 近似误差是否稳定？
section: IV.20 §3.3
book_page: 581
book_page_end: 582
pdf_page: 604
pdf_page_end: 605
author: Oded Goldreich and Avi Wigderson
status: null
status_cn: null
status_en: null
level: 4
value: 1.9200000000000002
color: '#8b5cf6'
keywords:
- 大猜想
- The Big Conjecture
- IV.20 §3.3
- 计算复杂性
- Computational Complexity
- 高效 ver的是否存在性
- 若干集合 implies 存在性的ification procedure
- it的高效 decision procedure
- nondeterministic machine
- fictitious
source_synopsis_en: ''
outline: []
parent: section-field-computational-complexity-3-the-p-versus-np-question-013dc38
parent_article: field-computational-complexity
content_status: deep-source-theory-card
translation_quality: curated
source_kind: conjecture
source_sha256: 5610c4352359800f7b022c172601cb7218e6b86ed1445d4bc8ee756cabb46e90
source_character_count: 3442
content_path: cn/computation/section-field-computational-complexity-3-3-the-big-conjecture-82bfa99.md
relations:
- target: section-field-computational-complexity-3-the-p-versus-np-question-013dc38
  type: belongs_to
  label: 归属
  note: “大猜想”是“P 与 NP 问题”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
math_content_version: 0.5.0
source_catalog_id: section-field-computational-complexity-3-3-the-big-conjecture-82bfa99
definition_count: 0
theory_statement_count: 4
formula_count: 1
concept_marker_count: 5
expanded_reference_count: 0
formula_confidence:
  medium: 1
---

# 大猜想

> English: **The Big Conjecture**

## 概览

本节围绕“大猜想”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“计算复杂性”以及计算、算法与数值知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**计算、算法与数值**
- 原书位置：**IV.20 §3.3**
- 书中页码：**581**
- PDF 页码：**604**
- 作者：**Oded Goldreich and Avi Wigderson**
- 所属文章：**计算复杂性** / Computational Complexity

## 核心问题

- 问题是否可计算？
- 算法需要多少时间和空间？
- 近似误差是否稳定？

## 直接联系

- **归属** → **P 与 NP 问题**：“大猜想”是“P 与 NP 问题”之下的原文章节节点。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# The Big Conjecture：完整数学理论卡

> English: **The Big Conjecture**

## 来源与覆盖

- **原书位置:** IV.20 §3.3
- **数学分支:** computation
- **定义陈述:** 0
- **理论陈述:** 4
- **公式:** 1
- **概念标记:** 5
- **显式引用:** 0

## 严谨定义与定义性陈述

本条目未检测到显式定义句；请结合下方理论陈述与公式阅读。

## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. mathematical-expression · PDF p.604 · `medium`

$$
P \ne NP
$$

- **原始转写:** `P ≠NP`
- **英文上下文:** The P ≠NP conjecture is certainly the most impor-
- **转写说明:** fragment, residual prose, or long multi-line expression


## 定理、命题与理论陈述

### T1. 猜想 · PDF p.604-605 · `high`

**中文导读：** 这是“The Big Conjecture”条目中的猜想。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> So the big conjecture is that P does not equal NP.

### T2. 猜想 · PDF p.604-605 · `high`

**中文导读：** 这是“The Big Conjecture”条目中的猜想。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> This conjecture is strongly supported by our intuition, which has been developed over many centuries of dealing with search and decision problems in a wide variety of human activities.

### T3. 猜想 · PDF p.604-605 · `high`

**中文导读：** 这是“The Big Conjecture”条目中的猜想。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Further empirical evidence in favor of the conjecture is given by the fact that there are literally thousands of NP problems, from many mathematical and scientific disciplines, that are not known to be solvable in polynomial time, despite the fact that researchers have tried very hard to discover efficient procedures for solving them.

### T4. 猜想 · PDF p.604-605 · `high`

**中文导读：** 这是“The Big Conjecture”条目中的猜想。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> The P ≠ NP conjecture is certainly the most important open problem in computer science, and one of the most significant in all of mathematics.


## 数学概念清单

- **高效 ver的是否存在性 — whether the existence of an efficient ver-** · PDF p.604
- **若干集合 implies 存在性的ification procedure — ification procedure for some set implies the existence of** · PDF p.604
- **it的高效 decision procedure — an efficient decision procedure for it** · PDF p.604
- **nondeterministic machine — nondeterministic machine** · PDF p.604
- **fictitious — fictitious** · PDF p.604

## 展开的原书交叉引用

本条目没有检测到显式方括号交叉引用。

## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
