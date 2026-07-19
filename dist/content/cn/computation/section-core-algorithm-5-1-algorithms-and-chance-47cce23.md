---
id: section-core-algorithm-5-1-algorithms-and-chance-47cce23
lang: cn
name: 算法与随机性
name_other: Algorithms and Chance
name_cn: 算法与随机性
name_en: Algorithms and Chance
kind: section
kind_label: 原文章节
branch: computation
branch_name: 计算、算法与数值
summary: 本节围绕“算法与随机性”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“算法的发展”以及计算、算法与数值知识体系中的位置。
summary_cn: 本节围绕“算法与随机性”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“算法的发展”以及计算、算法与数值知识体系中的位置。
summary_en: Within “Algorithms,” this section focuses on computation, algorithms, efficiency, or constructive procedures for
  “Algorithms and Chance.” It is indexed as part of Computation, Algorithms & Numerics and connected to the source hierarchy
  and every explicit cross-reference detected in the book.
intuition: ''
objects:
- Pseudorandom 数
- actually
key_ideas: []
questions:
- 问题是否可计算？
- 算法需要多少时间和空间？
- 近似误差是否稳定？
section: II.4 §5.1
book_page: 115
book_page_end: 116
pdf_page: 138
pdf_page_end: 139
author: Jean-Luc Chabert
status: null
status_cn: null
status_en: null
level: 4
value: 1.9200000000000002
color: '#8b5cf6'
keywords:
- 算法与随机性
- Algorithms and Chance
- II.4 §5.1
- 算法的发展
- Algorithms
- Pseudorandom 数
- actually
source_synopsis_en: ''
outline: []
parent: section-core-algorithm-5-modern-aspects-of-algorithms-b4f61e2
parent_article: history-algorithms
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: dde1c3cd98363b9f2ff040791560773e9665c45e6b2287d03be4120f5c386b7a
source_character_count: 5593
content_path: cn/computation/section-core-algorithm-5-1-algorithms-and-chance-47cce23.md
relations:
- target: section-core-algorithm-5-modern-aspects-of-algorithms-b4f61e2
  type: belongs_to
  label: 归属
  note: “算法与随机性”是“算法的现代面貌”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: section-field-computational-number-theory-2-distinguishing-prime-numbers-from-composite-numb-82596da
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“算法与随机性”显式引用“Distinguishing Prime Numbers from Composite Numbers（IV.3 §2）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 139
  count: 1
  evidence_en:
  - “pseudorandom generators” can be found there. (See also computational number theory [IV.3 §2] for an account of a famous
    randomized algorithm for testing
- target: concept-quantum-computation
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“算法与随机性”显式引用“量子计算（III.74）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 138
  count: 1
  evidence_en:
  - 'of the notion of a quantum algorithm : for more about this, see quantum computation [III.74]. The following simple example
    illustrates how chance'
- target: section-field-computational-complexity-6-randomized-computation-e94e90f
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“算法与随机性”显式引用“Randomized Computation（IV.20 §6）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 139
  count: 1
  evidence_en:
  - randomness are discussed in depth in computational complexity [IV.20 §§6, 7], and a formal definition of “pseudorandom
    generators” can be found there. (See
math_content_version: 0.5.0
source_catalog_id: section-core-algorithm-5-1-algorithms-and-chance-47cce23
definition_count: 2
theory_statement_count: 1
formula_count: 1
concept_marker_count: 2
expanded_reference_count: 3
formula_confidence:
  high: 1
---

# 算法与随机性

> English: **Algorithms and Chance**

## 概览

本节围绕“算法与随机性”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“算法的发展”以及计算、算法与数值知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**计算、算法与数值**
- 原书位置：**II.4 §5.1**
- 书中页码：**115**
- PDF 页码：**138**
- 作者：**Jean-Luc Chabert**
- 所属文章：**算法的发展** / Algorithms

## 核心问题

- 问题是否可计算？
- 算法需要多少时间和空间？
- 近似误差是否稳定？

## 直接联系

- **归属** → **算法的现代面貌**：“算法与随机性”是“算法的现代面貌”之下的原文章节节点。
- **书内交叉引用** → **区分素数与合数**：原书在“算法与随机性”中显式指向“区分素数与合数”（聚合 1 次）。
- **书内交叉引用** → **量子计算**：原书在“算法与随机性”中显式指向“量子计算”（聚合 1 次）。
- **书内交叉引用** → **随机化计算**：原书在“算法与随机性”中显式指向“随机化计算”（聚合 1 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# Algorithms and Chance：完整数学理论卡

> English: **Algorithms and Chance**

## 来源与覆盖

- **原书位置:** II.4 §5.1
- **数学分支:** computation
- **定义陈述:** 2
- **理论陈述:** 1
- **公式:** 1
- **概念标记:** 2
- **显式引用:** 3

## 严谨定义与定义性陈述

### D1. actually

- **英文术语:** actually
- **证据位置:** PDF p.138-139; confidence `medium`

**中文结构化表述：** “actually”的严格含义由下列英文陈述给出。

**原文严谨表述：**

> If one is trying to decide whether a sequence of zeros and ones is actually random— that is, produced by some means such as tossing a coin—then we will be very suspicious of a sequence if we can identify an algorithm that produces the same sequence.

### D2. Definition 2

- **英文术语:** Definition 2
- **证据位置:** PDF p.138-139; confidence `medium`

**中文结构化表述：** “”的严格含义由下列英文陈述给出。

**原文严谨表述：**

> The Origins of Modern Mathematics it is not only the case that the limit of the frequency of ones is 1 2, but also that the same is true for any subsequence that can be extracted “by means of a reasonable procedure.” In 1940 Church made this more precise by translating “by means of a reasonable procedure” into “by means of a recursive function.” However, even this condition is too weak: there are such sequences that do not satisfy the “law of the iterated logarithm” (something that a random sequence would satisfy).


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. mathematical-expression · PDF p.139 · `high`

$$
(n + 1)
$$

- **原始转写:** `(n + 1)`
- **英文上下文:** the (n + 1)st to the 3nth. One then repeats the pro-
- **转写说明:** clean mathematical typography


## 定理、命题与理论陈述

### T1. 理论陈述 · PDF p.138-139 · `high`

**中文导读：** 这是“Algorithms and Chance”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> The Origins of Modern Mathematics it is not only the case that the limit of the frequency of ones is 1 2, but also that the same is true for any subsequence that can be extracted “by means of a reasonable procedure.” In 1940 Church made this more precise by translating “by means of a reasonable procedure” into “by means of a recursive function.” However, even this condition is too weak: there are such sequences that do not satisfy the “law of the iterated logarithm” (something that a random sequence would satisfy).


## 数学概念清单

- **Pseudorandom 数 — Pseudorandom Numbers** · PDF p.138
- **actually — actually** · PDF p.139

## 展开的原书交叉引用

### R1. 量子计算 (III.74)

- **对应英文:** Quantum Computation
- **图谱节点:** `concept-quantum-computation`
- **出现次数:** 1
- **证据 PDF 页:** 138
> 原文在 PDF 第 138 页显式引用“量子计算（III.74）”。

### R2. Randomized Computation (IV.20 §6)

- **对应英文:** Randomized Computation
- **图谱节点:** `section-field-computational-complexity-6-randomized-computation-e94e90f`
- **出现次数:** 1
- **证据 PDF 页:** 139
> 原文在 PDF 第 139 页显式引用“Randomized Computation（IV.20 §6）”。

### R3. Distinguishing Prime Numbers from Composite Numbers (IV.3 §2)

- **对应英文:** Distinguishing Prime Numbers from Composite Numbers
- **图谱节点:** `section-field-computational-number-theory-2-distinguishing-prime-numbers-from-composite-numb-82596da`
- **出现次数:** 1
- **证据 PDF 页:** 139
> 原文在 PDF 第 139 页显式引用“Distinguishing Prime Numbers from Composite Numbers（IV.3 §2）”。


## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
