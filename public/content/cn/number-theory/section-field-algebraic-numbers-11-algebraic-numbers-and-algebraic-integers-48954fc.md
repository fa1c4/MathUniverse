---
id: section-field-algebraic-numbers-11-algebraic-numbers-and-algebraic-integers-48954fc
lang: cn
name: 代数数与代数整数
name_other: Algebraic Numbers and Algebraic Integers
name_cn: 代数数与代数整数
name_en: Algebraic Numbers and Algebraic Integers
kind: section
kind_label: 原文章节
branch: number-theory
branch_name: 数论
summary: 本节围绕“代数数与代数整数”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“代数数论”以及数论知识体系中的位置。
summary_cn: 本节围绕“代数数与代数整数”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“代数数论”以及数论知识体系中的位置。
summary_en: Within “Algebraic Numbers,” this section develops the topic's definitions, questions, examples, and conceptual
  relationships for “Algebraic Numbers and Algebraic Integers.” It is indexed as part of Number Theory and connected to the
  source hierarchy and every explicit cross-reference detected in the book.
intuition: ''
objects:
- remain prime
- split
- monic
- 根
- alge
- braic 数
- 代数
- 整数
key_ideas: []
questions:
- 整数解是否存在？
- 素数如何分布？
- 局部信息能否决定整体解？
section: IV.1 §11
book_page: 325
book_page_end: 326
pdf_page: 348
pdf_page_end: 349
author: Barry Mazur
status: null
status_cn: null
status_en: null
level: 3
value: 2.45
color: '#facc15'
keywords:
- 代数数与代数整数
- Algebraic Numbers and Algebraic Integers
- IV.1 §11
- 代数数论
- Algebraic Numbers
- remain prime
- split
- monic
- 根
- alge
- braic 数
- 代数
- 整数
source_synopsis_en: ''
outline: []
parent: field-algebraic-numbers
parent_article: field-algebraic-numbers
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: a792163c3699924b43fa303509e88177b32f2ab68693fce91b36ccbda48770dc
source_character_count: 2701
content_path: cn/number-theory/section-field-algebraic-numbers-11-algebraic-numbers-and-algebraic-integers-48954fc.md
relations:
- target: field-algebraic-numbers
  type: belongs_to
  label: 归属
  note: “代数数与代数整数”是“代数数论”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: result-fundamental-algebra
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“代数数与代数整数”显式引用“代数基本定理（V.13）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 349
  count: 1
  evidence_en:
  - we say that Θ is a root of the polynomial P(X) . the fundamental theorem of algebra [V.13], initially proved by Gauss,
    guarantees that any such polyno-
math_content_version: 0.5.0
source_catalog_id: section-field-algebraic-numbers-11-algebraic-numbers-and-algebraic-integers-48954fc
definition_count: 4
theory_statement_count: 3
formula_count: 8
concept_marker_count: 8
expanded_reference_count: 1
formula_confidence:
  high: 6
  low: 2
---

# 代数数与代数整数

> English: **Algebraic Numbers and Algebraic Integers**

## 概览

本节围绕“代数数与代数整数”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“代数数论”以及数论知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**数论**
- 原书位置：**IV.1 §11**
- 书中页码：**325**
- PDF 页码：**348**
- 作者：**Barry Mazur**
- 所属文章：**代数数论** / Algebraic Numbers

## 核心问题

- 整数解是否存在？
- 素数如何分布？
- 局部信息能否决定整体解？

## 直接联系

- **归属** → **代数数论**：“代数数与代数整数”是“代数数论”之下的原文章节节点。
- **书内交叉引用** → **代数基本定理**：原书在“代数数与代数整数”中显式指向“代数基本定理”（聚合 1 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# Algebraic Numbers and Algebraic Integers：完整数学理论卡

> English: **Algebraic Numbers and Algebraic Integers**

## 来源与覆盖

- **原书位置:** IV.1 §11
- **数学分支:** number-theory
- **定义陈述:** 4
- **理论陈述:** 3
- **公式:** 8
- **概念标记:** 8
- **显式引用:** 1

## 严谨定义与定义性陈述

### D1. monic

- **英文术语:** monic
- **证据位置:** PDF p.348-349; confidence `medium`

**中文结构化表述：** “monic”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> By a monic polynomial, we mean a polynomial of the form P(X) = X n + a 1 X n - 1 + · · · + a n - 1 X + a n, i.e., a polynomial of degree n such that the coefficient of X n is 1.

### D2. 根

- **英文术语:** root
- **证据位置:** PDF p.348-349; confidence `medium`

**中文结构化表述：** “根”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> If P(X) = X n + a 1 X n - 1 + · · · + a n - 1 X + a n is such a polynomial, and if Θ is a complex number such that P(Θ) = 0, or, equivalently, if Θ satisfies the polynomial equation Θ n + a 1 Θ n - 1 + · · · + a n - 1 Θ + a n = 0, we say that Θ is a root of the polynomial P(X). the fundamental theorem of algebra [V.13], initially proved by Gauss, guarantees that any such polynomial of degree n factors into a product of n linear polynomials.

### D3. braic 数

- **英文术语:** braic number
- **证据位置:** PDF p.348-349; confidence `high`

**中文结构化表述：** 当满足以下条件时，称该对象为“braic 数”： Θ is a root of such a polynomial P(X) = X n + a 1 X n - 1 +· · ·+ a n - 1 X + a n and if in addition the coefficients a i are rational numbers, then Θ is called an algebraic number 。

**原文严谨表述：**

> If Θ is a root of such a polynomial P(X) = X n + a 1 X n - 1 +· · ·+ a n - 1 X + a n and if in addition the coefficients a i are rational numbers, then Θ is called an algebraic number.

### D4. 代数

- **英文术语:** algebraic
- **证据位置:** PDF p.348-349; confidence `high`

**中文结构化表述：** 原文将该对象命名为“代数”；严格条件见英文陈述。

**原文严谨表述：**

> Branches of Mathematics but are in fact integers, then Θ is called an algebraic integer.


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. mathematical-expression · PDF p.349 · `high`

$$
j(\tau _{- 23} )
$$

- **原始转写:** `j(τ-23)`
- **英文上下文:** number j(τ-23) is a root of the monic polynomial
- **转写说明:** clean mathematical typography

### F2. mathematical-expression · PDF p.349 · `high`

$$
X^{3} + 3 491 750X^{2} -5 151 296 875+ 12 771 880 859 375X.
$$

- **原始转写:** `X3+ 3 491 750X2-5 151 296 875+ 12 771 880 859 375X.`
- **英文上下文:** a (random) particular case of that theorem, the complex number j(τ-23) is a root of the monic polynomial An exercise: show that any algebraic number can be expressed as an algebraic integer divided by an ordi-
- **转写说明:** clean mathematical typography

### F3. equation-or-identity · PDF p.349 · `high`

$$
P(X) = X^{n} + a_{1}X^{n - 1} + \cdot \cdot \cdot + a_{n - 1} X + a_{n},
$$

- **原始转写:** `P(X) = Xn+ a1Xn-1+ · · · + an-1X + an,`
- **英文上下文:** By a monic polynomial, we mean a polynomial of the form i.e., a polynomial of degree n such that the coefficient of Xnis 1. In general, the other coefficients are just
- **转写说明:** clean mathematical typography

### F4. equation-or-identity · PDF p.349 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
P(X) = X^{n} +
```

- **原始转写:** `P(X) = Xn+`
- **英文上下文:** assumed to be complex numbers. If P(X) = Xn+
- **转写说明:** expression appears truncated

### F5. mathematical-expression · PDF p.349 · `high`

$$
a_{1}X^{n - 1} + \cdot \cdot \cdot + a_{n - 1} X + a_{n}
$$

- **原始转写:** `a1Xn-1+ · · · + an-1X + an`
- **英文上下文:** of Xnis 1. In general, the other coefficients are just assumed to be complex numbers. If P(X) = Xn+ if Θ is a complex number such that P(Θ) = 0, or, equivalently, if Θ satisfies the polynomial equation
- **转写说明:** clean mathematical typography

### F6. equation-or-identity · PDF p.349 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
P(Θ) =
```

- **原始转写:** `P(Θ) =`
- **英文上下文:** if Θ is a complex number such that P(Θ) = 0, or,
- **转写说明:** expression appears truncated

### F7. equation-or-identity · PDF p.349 · `high`

$$
Θ^{n} + a_{1}Θ^{n - 1} + \cdot \cdot \cdot + a_{n - 1} Θ + a_{n} = 0,
$$

- **原始转写:** `Θn+ a1Θn-1+ · · · + an-1Θ + an = 0,`
- **英文上下文:** if Θ is a complex number such that P(Θ) = 0, or, equivalently, if Θ satisfies the polynomial equation we say that Θ is a root of the polynomial P(X). the fundamental theorem of algebra [V.13], initially
- **转写说明:** clean mathematical typography

### F8. equation-or-identity · PDF p.349 · `high`

$$
P(X) = (X -Θ_{1})(X -Θ_{2}) \cdot \cdot \cdot (X -Θ_{n})
$$

- **原始转写:** `P(X) = (X -Θ1)(X -Θ2) · · · (X -Θn)`
- **英文上下文:** mial of degree n factors into a product of n linear polynomials. That is, for some complex numbers Θ1, Θ2,..., Θn that are in fact precisely the roots of the polynomial P(X).
- **转写说明:** clean mathematical typography


## 定理、命题与理论陈述

### T1. 定理 · PDF p.348-349 · `high`

**中文导读：** 这是“Algebraic Numbers and Algebraic Integers”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> If P(X) = X n + a 1 X n - 1 + · · · + a n - 1 X + a n is such a polynomial, and if Θ is a complex number such that P(Θ) = 0, or, equivalently, if Θ satisfies the polynomial equation Θ n + a 1 Θ n - 1 + · · · + a n - 1 Θ + a n = 0, we say that Θ is a root of the polynomial P(X). the fundamental theorem of algebra [V.13], initially proved by Gauss, guarantees that any such polynomial of degree n factors into a product of n linear polynomials.

### T2. 定理 · PDF p.348-349 · `high`

**中文导读：** 这是“Algebraic Numbers and Algebraic Integers”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> For an example of a different sort, we have already mentioned the theorem that the values of the j -function on complex quadratic irrational integers are algebraic integers.

### T3. 定理 · PDF p.348-349 · `high`

**中文导读：** 这是“Algebraic Numbers and Algebraic Integers”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> For a (random) particular case of that theorem, the complex number j(τ - 23) is a root of the monic polynomial X 3 + 3 491 750 X 2 - 5 151 296 875 X + 12 771 880 859 375.


## 数学概念清单

- **remain prime — remain prime** · PDF p.349
- **split — split** · PDF p.349
- **monic — monic** · PDF p.349
- **根 — root** · PDF p.349
- **alge — alge-** · PDF p.349
- **braic 数 — braic number** · PDF p.349
- **代数 — algebraic** · PDF p.349
- **整数 — integer** · PDF p.349

## 展开的原书交叉引用

### R1. 代数基本定理 (V.13)

- **对应英文:** The Fundamental Theorem of Algebra
- **图谱节点:** `result-fundamental-algebra`
- **出现次数:** 1
- **证据 PDF 页:** 349
> 原文在 PDF 第 349 页显式引用“代数基本定理（V.13）”。


## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
