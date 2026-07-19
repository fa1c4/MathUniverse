---
id: section-core-algorithm-2-1-euclid-s-algorithm-iteration-52a829a
lang: cn
name: 欧几里得算法：迭代
name_other: 'Euclid’s Algorithm: Iteration'
name_cn: 欧几里得算法：迭代
name_en: 'Euclid’s Algorithm: Iteration'
kind: section
kind_label: 原文章节
branch: computation
branch_name: 计算、算法与数值
summary: 本节围绕“欧几里得算法：迭代”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“算法的发展”以及计算、算法与数值知识体系中的位置。
summary_cn: 本节围绕“欧几里得算法：迭代”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“算法的发展”以及计算、算法与数值知识体系中的位置。
summary_en: 'Within “Algorithms,” this section focuses on computation, algorithms, efficiency, or constructive procedures
  for “Euclid’s Algorithm: Iteration.” It is indexed as part of Computation, Algorithms & Numerics and connected to the source
  hierarchy and every explicit cross-reference detected in the book.'
intuition: ''
objects:
- Alternate Subtractions
- well-ordering 原理
- Euclidean Divisions
- Euclidean division
- quotient
- remain
- der
- Generalizations
- Gaussian
- 整数
- Elements
- greatest common divisor
key_ideas: []
questions:
- 问题是否可计算？
- 算法需要多少时间和空间？
- 近似误差是否稳定？
section: II.4 §2.1
book_page: 107
book_page_end: 108
pdf_page: 130
pdf_page_end: 131
author: Jean-Luc Chabert
status: null
status_cn: null
status_en: null
level: 4
value: 1.9200000000000002
color: '#8b5cf6'
keywords:
- 欧几里得算法：迭代
- 'Euclid’s Algorithm: Iteration'
- II.4 §2.1
- 算法的发展
- Algorithms
- Alternate Subtractions
- well-ordering 原理
- Euclidean Divisions
- Euclidean division
- quotient
- remain
- der
- Generalizations
- Gaussian
- 整数
- Elements
- greatest common divisor
source_synopsis_en: ''
outline: []
parent: section-core-algorithm-2-three-historical-examples-712c042
parent_article: history-algorithms
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: fd30be8044e380c83f83c96e014d84b2d1d9f8842f9d04e98f9df65d73f7d546
source_character_count: 6526
content_path: cn/computation/section-core-algorithm-2-1-euclid-s-algorithm-iteration-52a829a.md
relations:
- target: section-core-algorithm-2-three-historical-examples-712c042
  type: belongs_to
  label: 归属
  note: “欧几里得算法：迭代”是“三个历史实例”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: section-field-computational-complexity-2-efficiency-and-complexity-6dcd541
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“欧几里得算法：迭代”显式引用“Efficiency and Complexity（IV.20 §2）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 131
  count: 1
  evidence_en:
  - 'important in practice: the second approach gives rise to a polynomial-time algorithm [IV.20 §2], while the time taken
    by the first is exponentially long.'
- target: concept-euclidean-algorithm
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“欧几里得算法：迭代”显式引用“欧几里得算法与连分数（III.22）”，聚合 2 次。
  directed: true
  weight: 0.48
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 130
  - 131
  count: 2
  evidence_en:
  - trate the nature of algorithms is euclid’s algorithm [III.22], which goes back to the third century b.c.e. It is a procedure
    described by euclid [VI.2] to determine
  - ratio a/b is a rational number. This observation leads to the concept of continued fractions [III.22], which are discussed
    in part III. They were not studied explic-
- target: section-concept-rings-ideals-modules-1-rings-f9476d9
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“欧几里得算法：迭代”显式引用“Rings（III.81 §1）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 131
  count: 1
  evidence_en:
  - tion, and multiplication. For example, there is a variant of it that applies to the ring [III.81 §1] Z [i] of Gaussian
    integers , that is, numbers of the form a + b i, where a
math_content_version: 0.5.0
source_catalog_id: section-core-algorithm-2-1-euclid-s-algorithm-iteration-52a829a
definition_count: 5
theory_statement_count: 3
formula_count: 8
concept_marker_count: 12
expanded_reference_count: 3
formula_confidence:
  medium: 1
  high: 6
  low: 1
---

# 欧几里得算法：迭代

> English: **Euclid’s Algorithm: Iteration**

## 概览

本节围绕“欧几里得算法：迭代”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“算法的发展”以及计算、算法与数值知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**计算、算法与数值**
- 原书位置：**II.4 §2.1**
- 书中页码：**107**
- PDF 页码：**130**
- 作者：**Jean-Luc Chabert**
- 所属文章：**算法的发展** / Algorithms

## 核心问题

- 问题是否可计算？
- 算法需要多少时间和空间？
- 近似误差是否稳定？

## 直接联系

- **归属** → **三个历史实例**：“欧几里得算法：迭代”是“三个历史实例”之下的原文章节节点。
- **书内交叉引用** → **效率与复杂性**：原书在“欧几里得算法：迭代”中显式指向“效率与复杂性”（聚合 1 次）。
- **书内交叉引用** → **欧几里得算法与连分数**：原书在“欧几里得算法：迭代”中显式指向“欧几里得算法与连分数”（聚合 2 次）。
- **书内交叉引用** → **环**：原书在“欧几里得算法：迭代”中显式指向“环”（聚合 1 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# Euclid’s Algorithm: Iteration：完整数学理论卡

> English: **Euclid’s Algorithm: Iteration**

## 来源与覆盖

- **原书位置:** II.4 §2.1
- **数学分支:** computation
- **定义陈述:** 5
- **理论陈述:** 3
- **公式:** 8
- **概念标记:** 12
- **显式引用:** 3

## 严谨定义与定义性陈述

### D1. greatest common divisor

- **英文术语:** greatest common divisor
- **证据位置:** PDF p.130-131; confidence `high`

**中文结构化表述：** “greatest common divisor”按英文陈述中的等式、集合或公理条件定义。

**原文严谨表述：**

> (Sometimes the greatest common divisor is known as the highest common factor (hcf).) When one first meets the concept of the greatest common divisor of a and b, it is usually defined to be the largest positive integer that is a divisor (or factor) of both a and b.

### D2. Definition 2

- **英文术语:** Definition 2
- **证据位置:** PDF p.130-131; confidence `medium`

**中文结构化表述：** 的充要条件为：it is a common divisor of a - b and b, which implies that the gcd of a and b is the same as the gcd of a - b and b 。

**原文严谨表述：**

> It is based on two simple observations: (i) if a = b then the gcd of a and b is b (or a); (ii) d is a common divisor of a and b if and only if it is a common divisor of a - b and b, which implies that the gcd of a and b is the same as the gcd of a - b and b.

### D3. Definition 3

- **英文术语:** Definition 3
- **证据位置:** PDF p.130-131; confidence `medium`

**中文结构化表述：** “”的严格含义由下列英文陈述给出。

**原文严谨表述：**

> Since the iterative procedure just described produces exactly such a strictly decreasing sequence, the iterations must eventually stop, which means that at some point a k and b k will be equal, and that value is thus the gcd of a and b (see figure 1).

### D4. quotient

- **英文术语:** quotient
- **证据位置:** PDF p.130-131; confidence `high`

**中文结构化表述：** 当满足以下条件时，称该对象为“quotient”： a and b are two positive integers then there are (unique) integers q and r such that 0 ⩽ r < b. a = bq + r and The number q is called the quotient and r is the remainder 。

**原文严谨表述：**

> The basic fact underlying this procedure is that if a and b are two positive integers then there are (unique) integers q and r such that 0 ⩽ r < b. a = bq + r and The number q is called the quotient and r is the remainder.

### D5. Definition 5

- **英文术语:** Definition 5
- **证据位置:** PDF p.130-131; confidence `medium`

**中文结构化表述：** 的充要条件为：the ratio a/b is a rational number。

**原文严谨表述：**

> It is easy to check that the process will stop if and only if the ratio a/b is a rational number.


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. mathematical-expression · PDF p.130 · `medium`

$$
a -b \text{and} b.
$$

- **原始转写:** `a -b and b.`
- **英文上下文:** is a common divisor of a -b and b, which implies that the gcd of a and b is the same as the gcd of
- **转写说明:** fragment, residual prose, or long multi-line expression

### F2. mathematical-expression · PDF p.130 · `high`

$$
a_{1} -b_{1}
$$

- **原始转写:** `a1 -b1`
- **英文上下文:** we replace a1 by a1 -b1 and reorganize the numbers
- **转写说明:** clean mathematical typography

### F3. mathematical-expression · PDF p.131 · `high`

$$
(r, r_{1})
$$

- **原始转写:** `(r, r1)`
- **英文上下文:** (r, r1), where r1 is the remainder in the division of b
- **转写说明:** clean mathematical typography

### F4. inequality · PDF p.131 · `high`

$$
0 \le b \le
$$

- **原始转写:** `0 ≤b ≤`
- **英文上下文:** a and b integers no yes
- **转写说明:** clean mathematical typography

### F5. inequality · PDF p.131 · `high`

$$
b > r > r_{1} > r_{2} \ge
$$

- **原始转写:** `b > r > r1 > r2 ⩾`
- **英文上下文:** decreasing (b > r > r1 > r2 ⩾0), so the process stops
- **转写说明:** clean mathematical typography

### F6. inequality · PDF p.131 · `low`

$$
a_{0} > a_{1} > a_{2} > \cdot \cdot \cdot
$$

- **原始转写:** `a0 > a1 > a2 > · · ·`
- **英文上下文:** as the well-ordering principle. (iii) A strictly decreasing sequence of positive integers Since the iterative procedure just described produces exactly such a strictly decreasing sequence, the itera-
- **转写说明:** expression appears truncated

### F7. equation-or-identity · PDF p.131 · `high`

$$
A = BQ+R
$$

- **原始转写:** `A = BQ+R`
- **英文上下文:** nomials Q and R such that A = BQ+R and either R = 0
- **转写说明:** clean mathematical typography

### F8. inequality · PDF p.131 · `high`

$$
0 \le r < b.
$$

- **原始转写:** `0 ⩽r < b.`
- **英文上下文:** procedure is that if a and b are two positive integers then there are (unique) integers q and r such that a = bq + r and
- **转写说明:** clean mathematical typography


## 定理、命题与理论陈述

### T1. 理论陈述 · PDF p.130-131 · `medium`

**中文导读：** 这是“Euclid’s Algorithm: Iteration”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> It is based on two simple observations: (i) if a = b then the gcd of a and b is b (or a); (ii) d is a common divisor of a and b if and only if it is a common divisor of a - b and b, which implies that the gcd of a and b is the same as the gcd of a - b and b.

### T2. 理论陈述 · PDF p.130-131 · `medium`

**中文导读：** 这是“Euclid’s Algorithm: Iteration”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> It is the following fundamental fact about the positive integers, sometimes known as the well-ordering principle.

### T3. 理论陈述 · PDF p.130-131 · `medium`

**中文导读：** 这是“Euclid’s Algorithm: Iteration”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> As Euclid noticed (Elements, Book X, proposition 2), one may also carry out the procedure on pairs of numbers a and b that are not necessarily integers.


## 数学概念清单

- **Alternate Subtractions — Alternate Subtractions** · PDF p.130
- **well-ordering 原理 — well-ordering principle** · PDF p.131
- **Euclidean Divisions — Euclidean Divisions** · PDF p.131
- **Euclidean division — Euclidean division** · PDF p.131
- **quotient — quotient** · PDF p.131
- **remain — remain-** · PDF p.131
- **der — der** · PDF p.131
- **Generalizations — Generalizations** · PDF p.131
- **Gaussian — Gaussian** · PDF p.131
- **整数 — integers** · PDF p.131
- **Elements — Elements** · PDF p.131
- **greatest common divisor — greatest common divisor** · PDF p.130

## 展开的原书交叉引用

### R1. 欧几里得算法与连分数 (III.22)

- **对应英文:** The Euclidean Algorithm and Continued Fractions
- **图谱节点:** `concept-euclidean-algorithm`
- **出现次数:** 2
- **证据 PDF 页:** 130, 131
> 原文在 PDF 第 130 页显式引用“欧几里得算法与连分数（III.22）”。
> 原文在 PDF 第 131 页显式引用“欧几里得算法与连分数（III.22）”。

### R2. Rings (III.81 §1)

- **对应英文:** Rings
- **图谱节点:** `section-concept-rings-ideals-modules-1-rings-f9476d9`
- **出现次数:** 1
- **证据 PDF 页:** 131
> 原文在 PDF 第 131 页显式引用“Rings（III.81 §1）”。

### R3. Efficiency and Complexity (IV.20 §2)

- **对应英文:** Efficiency and Complexity
- **图谱节点:** `section-field-computational-complexity-2-efficiency-and-complexity-6dcd541`
- **出现次数:** 1
- **证据 PDF 页:** 131
> 原文在 PDF 第 131 页显式引用“Efficiency and Complexity（IV.20 §2）”。


## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
