---
id: section-concept-euclidean-algorithm-1-the-euclidean-algorithm-6ee2976
lang: cn
name: 欧几里得算法
name_other: The Euclidean Algorithm
name_cn: 欧几里得算法
name_en: The Euclidean Algorithm
kind: section
kind_label: 原文章节
branch: number-theory
branch_name: 数论
summary: 本节围绕“欧几里得算法”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“欧几里得算法与连分数”以及数论知识体系中的位置。
summary_cn: 本节围绕“欧几里得算法”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“欧几里得算法与连分数”以及数论知识体系中的位置。
summary_en: Within “The Euclidean Algorithm and Continued Fractions,” this section focuses on computation, algorithms, efficiency,
  or constructive procedures for “The Euclidean Algorithm.” It is indexed as part of Number Theory and connected to the source
  hierarchy and every explicit cross-reference detected in the book.
intuition: ''
objects:
- highest
key_ideas: []
questions:
- 整数解是否存在？
- 素数如何分布？
- 局部信息能否决定整体解？
section: III.22 §1
book_page: 191
book_page_end: 192
pdf_page: 214
pdf_page_end: 215
author: Keith Ball
status: null
status_cn: null
status_en: null
level: 3
value: 2.45
color: '#facc15'
keywords:
- 欧几里得算法
- The Euclidean Algorithm
- III.22 §1
- 欧几里得算法与连分数
- The Euclidean Algorithm and Continued Fractions
- highest
source_synopsis_en: ''
outline: []
parent: concept-euclidean-algorithm
parent_article: concept-euclidean-algorithm
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: dbf5248dbd003f986a52394f9946fce735d9f0ba3c401d5ad127d5e422599aa7
source_character_count: 2563
content_path: cn/number-theory/section-concept-euclidean-algorithm-1-the-euclidean-algorithm-6ee2976.md
relations:
- target: concept-euclidean-algorithm
  type: belongs_to
  label: 归属
  note: “欧几里得算法”是“欧几里得算法与连分数”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: result-fundamental-arithmetic
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“欧几里得算法”显式引用“算术基本定理（V.14）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 214
  count: 1
  evidence_en:
  - the fundamental theorem of arithmetic [V.14], which states that every integer can be factored into
math_content_version: 0.5.0
source_catalog_id: section-concept-euclidean-algorithm-1-the-euclidean-algorithm-6ee2976
definition_count: 1
theory_statement_count: 8
formula_count: 6
concept_marker_count: 1
expanded_reference_count: 1
formula_confidence:
  high: 5
  medium: 1
---

# 欧几里得算法

> English: **The Euclidean Algorithm**

## 概览

本节围绕“欧几里得算法”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“欧几里得算法与连分数”以及数论知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**数论**
- 原书位置：**III.22 §1**
- 书中页码：**191**
- PDF 页码：**214**
- 作者：**Keith Ball**
- 所属文章：**欧几里得算法与连分数** / Euclidean Algorithm and Continued Fractions

## 核心问题

- 整数解是否存在？
- 素数如何分布？
- 局部信息能否决定整体解？

## 直接联系

- **归属** → **欧几里得算法与连分数**：“欧几里得算法”是“欧几里得算法与连分数”之下的原文章节节点。
- **书内交叉引用** → **算术基本定理**：原书在“欧几里得算法”中显式指向“算术基本定理”（聚合 1 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# The Euclidean Algorithm：完整数学理论卡

> English: **The Euclidean Algorithm**

## 来源与覆盖

- **原书位置:** III.22 §1
- **数学分支:** number-theory
- **定义陈述:** 1
- **理论陈述:** 8
- **公式:** 6
- **概念标记:** 1
- **显式引用:** 1

## 严谨定义与定义性陈述

### D1. highest

- **英文术语:** highest
- **证据位置:** PDF p.214-215; confidence `medium`

**中文结构化表述：** “highest”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> The usual proof depends upon what is known as the Euclidean algorithm, which constructs the highest common factor (h, say) of two numbers m and n.


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. equation-or-identity · PDF p.214 · `high`

$$
m = q_{1}n + r_{1}.
$$

- **原始转写:** `m = q1n + r1.`
- **英文上下文:** Keith Ball The Euclidean Algorithm (1) n = q2r1 + r2.
- **转写说明:** clean mathematical typography

### F2. equation-or-identity · PDF p.214 · `high`

$$
n = q_{2}r_{1} + r_{2}.
$$

- **原始转写:** `n = q2r1 + r2.`
- **英文上下文:** m = q1n + r1. (1) (2) 165 = 2 × 70 + 25,
- **转写说明:** clean mathematical typography

### F3. equation-or-identity · PDF p.214 · `high`

$$
165207025 = = = = 2 4 2 1 \times \times \times \times 5 70 20 25 + + + + 0 25 5 20.,,,
$$

- **原始转写:** `165207025 = = = = 2 4 2 1 × × × × 5 70 20 25 + + + + 0 25 5 20.,,,`
- **英文上下文:** n = q2r1 + r2. (2) (6)
- **转写说明:** clean mathematical typography

### F4. equation-or-identity · PDF p.215 · `high`

$$
5 = 25 -20 = 25 -(70 -2 \times 25) = 3 \times 25 -70.
$$

- **原始转写:** `5 = 25 -20 = 25 -(70 -2 × 25) = 3 × 25 -70.`
- **英文上下文:** 20 can be written as a combination of 70 and 25 we can write 5 in terms of 70 and 25: Continuing back up the algorithm we can express 25 in terms of 165 and 70 and conclude that
- **转写说明:** clean mathematical typography

### F5. equation-or-identity · PDF p.215 · `high`

$$
5 = 3 \times (165 -2 \times 70) -70 = 3 \times 165 -7 \times 70.
$$

- **原始转写:** `5 = 3 × (165 -2 × 70) -70 = 3 × 165 -7 × 70.`
- **英文上下文:** Continuing back up the algorithm we can express 25 in terms of 165 and 70 and conclude that This shows that 5 is the highest common factor of 165 and 70 because any factor of 165 and 70 would
- **转写说明:** clean mathematical typography

### F6. mathematical-expression · PDF p.215 · `medium`

$$
\times 165 -7 \times
$$

- **原始转写:** `× 165 -7 ×`
- **英文上下文:** automatically be a factor of 3 × 165 -7 × 70: that is, a
- **转写说明:** fragment, residual prose, or long multi-line expression


## 定理、命题与理论陈述

### T1. 定理 · PDF p.214-215 · `high`

**中文导读：** 这是“The Euclidean Algorithm”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> the fundamental theorem of arithmetic [V.14], which states that every integer can be factored into primes in a unique way, has been known since antiquity.

### T2. 理论陈述 · PDF p.214-215 · `medium`

**中文导读：** 这是“The Euclidean Algorithm”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> In doing so, it shows that h can be written in the form am + bn for some pair of integers a, b (not necessarily positive).

### T3. 理论陈述 · PDF p.214-215 · `medium`

**中文导读：** 这是“The Euclidean Algorithm”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> (6) The process guarantees that the last nonzero remainder, 5 in this case, is the highest common factor of m and n.

### T4. 理论陈述 · PDF p.214-215 · `medium`

**中文导读：** 这是“The Euclidean Algorithm”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> On the one hand, the last line shows that 5 is a factor of the previous remainder 20.

### T5. 理论陈述 · PDF p.214-215 · `medium`

**中文导读：** 这是“The Euclidean Algorithm”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Now the last-butone line shows that 5 is also a factor of the remainder 25 that occurred one step earlier, because 25 is expressed as a combination of 20 and 5.

### T6. 理论陈述 · PDF p.214-215 · `medium`

**中文导读：** 这是“The Euclidean Algorithm”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> On the other hand, the last-but-one line shows that 5 can be written as a combination of 25 and 20 with integer coefficients.

### T7. 理论陈述 · PDF p.214-215 · `medium`

**中文导读：** 这是“The Euclidean Algorithm”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Since the previous line shows that 20 can be written as a combination of 70 and 25 we can write 5 in terms of 70 and 25: 5 = 25 - 20 = 25 - (70 - 2 × 25) = 3 × 25 - 70.

### T8. 理论陈述 · PDF p.214-215 · `medium`

**中文导读：** 这是“The Euclidean Algorithm”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> This shows that 5 is the highest common factor of 165 and 70 because any factor of 165 and 70 would automatically be a factor of 3 × 165 - 7 × 70: that is, a factor of 5.


## 数学概念清单

- **highest — highest** · PDF p.215

## 展开的原书交叉引用

### R1. 算术基本定理 (V.14)

- **对应英文:** The Fundamental Theorem of Arithmetic
- **图谱节点:** `result-fundamental-arithmetic`
- **出现次数:** 1
- **证据 PDF 页:** 214
> 原文在 PDF 第 214 页显式引用“算术基本定理（V.14）”。


## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
