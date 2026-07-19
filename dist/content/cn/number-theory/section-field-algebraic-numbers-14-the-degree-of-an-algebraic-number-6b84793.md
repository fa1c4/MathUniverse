---
id: section-field-algebraic-numbers-14-the-degree-of-an-algebraic-number-6b84793
lang: cn
name: 代数数的次数
name_other: The Degree of an Algebraic Number
name_cn: 代数数的次数
name_en: The Degree of an Algebraic Number
kind: section
kind_label: 原文章节
branch: number-theory
branch_name: 数论
summary: 本节围绕“代数数的次数”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“代数数论”以及数论知识体系中的位置。
summary_cn: 本节围绕“代数数的次数”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“代数数论”以及数论知识体系中的位置。
summary_en: Within “Algebraic Numbers,” this section develops the topic's definitions, questions, examples, and conceptual
  relationships for “The Degree of an Algebraic Number.” It is indexed as part of Number Theory and connected to the source
  hierarchy and every explicit cross-reference detected in the book.
intuition: ''
objects:
- degree
- minimal 多项式
- irreducible
- be
key_ideas: []
questions:
- 整数解是否存在？
- 素数如何分布？
- 局部信息能否决定整体解？
section: IV.1 §14
book_page: 328
book_page_end: 328
pdf_page: 351
pdf_page_end: 351
author: Barry Mazur
status: null
status_cn: null
status_en: null
level: 3
value: 2.45
color: '#facc15'
keywords:
- 代数数的次数
- The Degree of an Algebraic Number
- IV.1 §14
- 代数数论
- Algebraic Numbers
- degree
- minimal 多项式
- irreducible
- be
source_synopsis_en: ''
outline: []
parent: field-algebraic-numbers
parent_article: field-algebraic-numbers
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: 27e1166ae20fb789c74ac42f975cbed8f6bd22f8f8c45be3c66863150653443f
source_character_count: 3189
content_path: cn/number-theory/section-field-algebraic-numbers-14-the-degree-of-an-algebraic-number-6b84793.md
relations:
- target: field-algebraic-numbers
  type: belongs_to
  label: 归属
  note: “代数数的次数”是“代数数论”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
math_content_version: 0.5.0
source_catalog_id: section-field-algebraic-numbers-14-the-degree-of-an-algebraic-number-6b84793
definition_count: 2
theory_statement_count: 2
formula_count: 10
concept_marker_count: 4
expanded_reference_count: 0
formula_confidence:
  high: 9
  low: 1
---

# 代数数的次数

> English: **The Degree of an Algebraic Number**

## 概览

本节围绕“代数数的次数”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“代数数论”以及数论知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**数论**
- 原书位置：**IV.1 §14**
- 书中页码：**328**
- PDF 页码：**351**
- 作者：**Barry Mazur**
- 所属文章：**代数数论** / Algebraic Numbers

## 核心问题

- 整数解是否存在？
- 素数如何分布？
- 局部信息能否决定整体解？

## 直接联系

- **归属** → **代数数论**：“代数数的次数”是“代数数论”之下的原文章节节点。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# The Degree of an Algebraic Number：完整数学理论卡

> English: **The Degree of an Algebraic Number**

## 来源与覆盖

- **原书位置:** IV.1 §14
- **数学分支:** number-theory
- **定义陈述:** 2
- **理论陈述:** 2
- **公式:** 10
- **概念标记:** 4
- **显式引用:** 0

## 严谨定义与定义性陈述

### D1. Definition 1

- **英文术语:** Definition 1
- **证据位置:** PDF p.351; confidence `medium`

**中文结构化表述：** 的充要条件为：A is not a perfect square。

**原文严谨表述：**

> As the reader may like to verify, this fact implies the result attributed to Theaetetus above, that √ A is irrational if and only if A is not a perfect square.

### D2. degree

- **英文术语:** degree
- **证据位置:** PDF p.351; confidence `high`

**中文结构化表述：** “degree”按英文陈述中的等式、集合或公理条件定义。

**原文严谨表述：**

> Branches of Mathematics The degree of an algebraic number Θ is defined to be the smallest degree, n, of any polynomial relation Θ n + a 1 Θ n - 1 + · · · + a n - 1 Θ + a n = 0 that Θ satisfies, where the coefficients a i are rational numbers.


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. definition · PDF p.351 · `high`

$$
Θ^{n} + a_{1}Θ^{n - 1} + \cdot \cdot \cdot + a_{n - 1} Θ + a_{n} = 0 that Θ
$$

- **原始转写:** `Θn+ a1Θn-1+ · · · + an-1Θ + an = 0 that Θ`
- **英文上下文:** The degree of an algebraic number Θ is defined to be the smallest degree, n, of any polynomial relation where the coefficients ai are rational numbers. The corresponding polynomial, P(X) = Xn+ a1Xn-1+ · · · +
- **转写说明:** clean mathematical typography

### F2. equation-or-identity · PDF p.351 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
P(X) = X^{n} + a_{1}X^{n - 1} + \cdot \cdot \cdot +
```

- **原始转写:** `P(X) = Xn+ a1Xn-1+ · · · +`
- **英文上下文:** Θn+ a1Θn-1+ · · · + an-1Θ + an = 0 that Θ satisfies, where the coefficients ai are rational numbers. The cor-. an-1X + an is unique, since if there were two of them
- **转写说明:** expression appears truncated

### F3. mathematical-expression · PDF p.351 · `high`

$$
a_{n - 1} X + a_{n}
$$

- **原始转写:** `an-1X + an`
- **英文上下文:** an-1X + an is unique, since if there were two of them
- **转写说明:** clean mathematical typography

### F4. mathematical-expression · PDF p.351 · `high`

$$
P^{\\text{prime}}(X)
$$

- **原始转写:** `P′(X)`
- **英文上下文:** a nontrivial factor with its derivative, P′(X). Since the
- **转写说明:** clean mathematical typography

### F5. equation-or-identity · PDF p.351 · `high`

$$
Θ = C/D
$$

- **原始转写:** `Θ = C/D`
- **英文上下文:** write Θ = C/D as a fraction in lowest terms. If Θ
- **转写说明:** clean mathematical typography

### F6. mathematical-expression · PDF p.351 · `high`

$$
Θ^{n} + a_{1}Θ^{n - 1} + \cdot \cdot \cdot + a_{n}
$$

- **原始转写:** `Θn+ a1Θn-1+ · · · + an`
- **英文上下文:** is also an algebraic integer, then it is the root of a monic polynomial with rational integer coefficients, Multiplying through by Dnwe get Cn+ a1Cn-1D + · · · + an-1CDn-1+ anDn= 0,
- **转写说明:** clean mathematical typography

### F7. equation-or-identity · PDF p.351 · `high`

$$
XX^{p} --11= X^{p - 1} + X^{p - 2} + \cdot \cdot \cdot + X + 1,
$$

- **原始转写:** `XXp --11= Xp-1 + Xp-2 + · · · + X + 1,`
- **英文上下文:** For example, if p is prime, the minimal polynomial of ζp is Algebraic Numbers as Ciphers Determined by Their Minimal Polynomials
- **转写说明:** clean mathematical typography

### F8. equation-or-identity · PDF p.351 · `high`

$$
(C/D)^{n} + a_{1}(C/D)^{n - 1} + \cdot \cdot \cdot + a_{n - 1} (C/D) + a_{n} = 0.
$$

- **原始转写:** `(C/D)n+ a1(C/D)n-1+ · · · + an-1(C/D) + an = 0.`
- **英文上下文:** is also an algebraic integer, then it is the root of a monic polynomial with rational integer coefficients, Multiplying through by Dnwe get Cn+ a1Cn-1D + · · · + an-1CDn-1+ anDn= 0,
- **转写说明:** clean mathematical typography

### F9. equation-or-identity · PDF p.351 · `high`

$$
\phi (p) = p -1.
$$

- **原始转写:** `φ(p) = p -1.`
- **英文上下文:** For example, if p is prime, the minimal polynomial of ζp is Algebraic Numbers as Ciphers Determined by Their Minimal Polynomials
- **转写说明:** clean mathematical typography

### F10. equation-or-identity · PDF p.351 · `high`

$$
C^{n} + a_{1}C^{n - 1} D + \cdot \cdot \cdot + a_{n - 1} CD^{n - 1} + a_{n}D^{n} = 0,
$$

- **原始转写:** `Cn+ a1Cn-1D + · · · + an-1CDn-1+ anDn= 0,`
- **英文上下文:** (C/D)n+ a1(C/D)n-1+ · · · + an-1(C/D) + an = 0. Multiplying through by Dnwe get where all terms are (ordinary) integers, and all but the first one is divisible by D. If D > 1 then it has some
- **转写说明:** clean mathematical typography


## 定理、命题与理论陈述

### T1. 理论陈述 · PDF p.351 · `medium`

**中文导读：** 这是“The Degree of an Algebraic Number”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Since the terms add up to zero, it follows that p divides C n, which implies that p divides C, which contradicts the assertion that the fraction C/D is in its lowest terms.

### T2. 理论陈述 · PDF p.351 · `medium`

**中文导读：** 这是“The Degree of an Algebraic Number”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> (If P(X) had multiple roots, then a little elementary calculus shows that it would share a nontrivial factor with its derivative, P ′ (X).


## 数学概念清单

- **degree — degree** · PDF p.351
- **minimal 多项式 — minimal polynomial** · PDF p.351
- **irreducible — irreducible** · PDF p.351
- **be — be** · PDF p.351

## 展开的原书交叉引用

本条目没有检测到显式方括号交叉引用。

## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
