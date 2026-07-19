---
id: section-field-algebraic-numbers-9-representations-of-prime-numbers-by-binary-quadr-7dead8b
lang: cn
name: 用二元二次型表示素数
name_other: Representations of Prime Numbers by Binary Quadratic Forms
name_cn: 用二元二次型表示素数
name_en: Representations of Prime Numbers by Binary Quadratic Forms
kind: section
kind_label: 原文章节
branch: number-theory
branch_name: 数论
summary: 本节围绕“用二元二次型表示素数”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“代数数论”以及数论知识体系中的位置。
summary_cn: 本节围绕“用二元二次型表示素数”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“代数数论”以及数论知识体系中的位置。
summary_en: Within “Algebraic Numbers,” this section develops the topic's definitions, questions, examples, and conceptual
  relationships for “Representations of Prime Numbers by Binary Quadratic Forms.” It is indexed as part of Number Theory and
  connected to the source hierarchy and every explicit cross-reference detected in the book.
intuition: ''
objects:
- splitting law
key_ideas: []
questions:
- 整数解是否存在？
- 素数如何分布？
- 局部信息能否决定整体解？
section: IV.1 §9
book_page: 325
book_page_end: 325
pdf_page: 348
pdf_page_end: 348
author: Barry Mazur
status: null
status_cn: null
status_en: null
level: 3
value: 2.45
color: '#facc15'
keywords:
- 用二元二次型表示素数
- Representations of Prime Numbers by Binary Quadratic Forms
- IV.1 §9
- 代数数论
- Algebraic Numbers
- splitting law
source_synopsis_en: ''
outline: []
parent: field-algebraic-numbers
parent_article: field-algebraic-numbers
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: e97cdac18cd0530edfb4c363bac5bc45143538e15dd07f9a652de13aca5f3a20
source_character_count: 2497
content_path: cn/number-theory/section-field-algebraic-numbers-9-representations-of-prime-numbers-by-binary-quadr-7dead8b.md
relations:
- target: field-algebraic-numbers
  type: belongs_to
  label: 归属
  note: “用二元二次型表示素数”是“代数数论”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
math_content_version: 0.5.0
source_catalog_id: section-field-algebraic-numbers-9-representations-of-prime-numbers-by-binary-quadr-7dead8b
definition_count: 2
theory_statement_count: 3
formula_count: 9
concept_marker_count: 1
expanded_reference_count: 0
formula_confidence:
  high: 8
  low: 1
---

# 用二元二次型表示素数

> English: **Representations of Prime Numbers by Binary Quadratic Forms**

## 概览

本节围绕“用二元二次型表示素数”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“代数数论”以及数论知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**数论**
- 原书位置：**IV.1 §9**
- 书中页码：**325**
- PDF 页码：**348**
- 作者：**Barry Mazur**
- 所属文章：**代数数论** / Algebraic Numbers

## 核心问题

- 整数解是否存在？
- 素数如何分布？
- 局部信息能否决定整体解？

## 直接联系

- **归属** → **代数数论**：“用二元二次型表示素数”是“代数数论”之下的原文章节节点。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# Representations of Prime Numbers by Binary Quadratic Forms：完整数学理论卡

> English: **Representations of Prime Numbers by Binary Quadratic Forms**

## 来源与覆盖

- **原书位置:** IV.1 §9
- **数学分支:** number-theory
- **定义陈述:** 2
- **理论陈述:** 3
- **公式:** 9
- **概念标记:** 1
- **显式引用:** 0

## 严谨定义与定义性陈述

### D1. Definition 1

- **英文术语:** Definition 1
- **证据位置:** PDF p.348; confidence `medium`

**中文结构化表述：** 的充要条件为：p = 2 or p is of the form 4 k + 1。

**原文严谨表述：**

> (For example, 1 2 + 10 2 is the only way of expressing the prime number 101 as the sum of two squares.) Moreover, a prime number p can be expressed as a sum of two squares if and only if p = 2 or p is of the form 4 k + 1.

### D2. splitting law

- **英文术语:** splitting law
- **证据位置:** PDF p.348; confidence `medium`

**中文结构化表述：** splitting law 的充要条件为：p is congruent to 1 mod 4。

**原文严谨表述：**

> That any prime number p of the form 4 k + 1 admits such an expression as a sum of two squares follows from the splitting law for primes p in the ring of Gaussian integers: an odd prime number p is a norm, and hence splits into the product of two distinct primes, in the ring of Gaussian integers if and only if p is congruent to 1 mod 4.


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. equation-or-identity · PDF p.348 · `high`

$$
p = a^{2}+b^{2}
$$

- **原始转写:** `p = a2+b2`
- **英文上下文:** may be expressed as a sum of two squares, p = a2+b2
- **转写说明:** clean mathematical typography

### F2. mathematical-expression · PDF p.348 · `high`

$$
c, m+c, 2m+c,...
$$

- **原始转写:** `c, m+c, 2m+c,...`
- **英文上下文:** that there are infinitely many primes in the arithmetic may be expressed as a sum of two squares, p = a2+b2 with 0 < a ⩽b, then it has only one such expression. are relatively prime. A more precise version of his result
- **转写说明:** clean mathematical typography

### F3. inequality · PDF p.348 · `high`

$$
< a \le b
$$

- **原始转写:** `< a ⩽b`
- **英文上下文:** with 0 < a ⩽b, then it has only one such expression.
- **转写说明:** clean mathematical typography

### F4. mathematical-expression · PDF p.348 · `high`

$$
+^{2}10^{2}
$$

- **原始转写:** `2+102`
- **英文上下文:** (For example, 12+102is the only way of expressing the
- **转写说明:** clean mathematical typography

### F5. equation-or-identity · PDF p.348 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
a^{2} + b^{2} = (a + ib)(a -ib), with i =
```

- **原始转写:** `a2+ b2= (a + ib)(a -ib), with i =`
- **英文上下文:** our query: for q equal either to 4 or to an odd prime, √ -1, then we can let A(x) be the number of primes ℓ< x that are quad-
- **转写说明:** expression appears truncated

### F6. mathematical-expression · PDF p.348 · `high`

$$
a^{2} + b^{2}
$$

- **原始转写:** `a2+ b2`
- **英文上下文:** view a2+ b2as the norm of the (conjugate) elements
- **转写说明:** clean mathematical typography

### F7. equation-or-identity · PDF p.348 · `high`

$$
q. Let D(x) = A(x) -B(x)
$$

- **原始转写:** `q. Let D(x) = A(x) -B(x)`
- **英文上下文:** of primes ℓ< x that are quadratic nonresidues modprime number that admits an expression as a sum of squares, p = a2+ b2, it follows that each of the eledoes D(x) look like?
- **转写说明:** clean mathematical typography

### F8. mathematical-expression · PDF p.348 · `high`

$$
j(\tau _{d})
$$

- **原始转写:** `j(τd)`
- **英文上下文:** Now that we have seen the algebraic integers j(τd) for
- **转写说明:** clean mathematical typography

### F9. equation-or-identity · PDF p.348 · `high`

$$
p = (a + ib)(a -ib)
$$

- **原始转写:** `p = (a + ib)(a -ib)`
- **英文上下文:** In other words, whenever p = a2+ b2, then ric sums, we have a few hints that, as with ordinary integers, the deep structure of these rings of quadratic integers may be better understood within a larger context
- **转写说明:** clean mathematical typography


## 定理、命题与理论陈述

### T1. 定理 · PDF p.348 · `high`

**中文导读：** 这是“Representations of Prime Numbers by Binary Quadratic Forms”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> My favorite elementary example of this type is the theorem due to fermat [VI.12] that if a prime number p may be expressed as a sum of two squares, p = a 2 + b 2 with 0 < a ⩽ b, then it has only one such expression.

### T2. 定理 · PDF p.348 · `high`

**中文导读：** 这是“Representations of Prime Numbers by Binary Quadratic Forms”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> The uniqueness part of Fermat’s theorem then follows from (in fact, it is readily seen to be equivalent to) the unique factorization property of the ring R - 1 of Gaussian integers.

### T3. 理论陈述 · PDF p.348 · `high`

**中文导读：** 这是“Representations of Prime Numbers by Binary Quadratic Forms”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> That any prime number p of the form 4 k + 1 admits such an expression as a sum of two squares follows from the splitting law for primes p in the ring of Gaussian integers: an odd prime number p is a norm, and hence splits into the product of two distinct primes, in the ring of Gaussian integers if and only if p is congruent to 1 mod 4.


## 数学概念清单

- **splitting law — splitting law** · PDF p.348

## 展开的原书交叉引用

本条目没有检测到显式方括号交叉引用。

## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
