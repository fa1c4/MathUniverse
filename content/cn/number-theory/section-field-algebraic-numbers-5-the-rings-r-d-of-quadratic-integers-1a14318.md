---
id: section-field-algebraic-numbers-5-the-rings-r-d-of-quadratic-integers-1a14318
lang: cn
name: 二次整数环 R_d
name_other: The Rings R d of Quadratic Integers
name_cn: 二次整数环 R_d
name_en: The Rings R d of Quadratic Integers
kind: section
kind_label: 原文章节
branch: number-theory
branch_name: 数论
summary: 本节围绕“二次整数环 R_d”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“代数数论”以及数论知识体系中的位置。
summary_cn: 本节围绕“二次整数环 R_d”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“代数数论”以及数论知识体系中的位置。
summary_en: Within “Algebraic Numbers,” this section develops the topic's definitions, questions, examples, and conceptual
  relationships for “The Rings R d of Quadratic Integers.” It is indexed as part of Number Theory and connected to the source
  hierarchy and every explicit cross-reference detected in the book.
intuition: ''
objects:
- funda
- mental 二次 form
- 基本 discriminant
- 基本 unit
- product αα ′
key_ideas: []
questions:
- 整数解是否存在？
- 素数如何分布？
- 局部信息能否决定整体解？
section: IV.1 §5
book_page: 319
book_page_end: 320
pdf_page: 342
pdf_page_end: 343
author: Barry Mazur
status: null
status_cn: null
status_en: null
level: 3
value: 2.45
color: '#facc15'
keywords:
- 二次整数环 R_d
- The Rings R d of Quadratic Integers
- IV.1 §5
- 代数数论
- Algebraic Numbers
- funda
- mental 二次 form
- 基本 discriminant
- 基本 unit
- product αα ′
source_synopsis_en: ''
outline: []
parent: field-algebraic-numbers
parent_article: field-algebraic-numbers
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: b78b86429ee676e51f654e165577e814f6c5303e0e253f5e5b4399964d6da2a6
source_character_count: 4555
content_path: cn/number-theory/section-field-algebraic-numbers-5-the-rings-r-d-of-quadratic-integers-1a14318.md
relations:
- target: field-algebraic-numbers
  type: belongs_to
  label: 归属
  note: “二次整数环 R_d”是“代数数论”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: section-article-i-3-some-fundamental-mathematical-definitions-4-1-homomorphisms-isomorphisms-and-automorphisms-6e68d91
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“二次整数环 R_d”显式引用“Homomorphisms, Isomorphisms, and Automorphisms（I.3 §4.1）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 342
  count: 1
  evidence_en:
  - √ phism [I.3 §4.1], defined on the ring R d . It sends d to
math_content_version: 0.5.0
source_catalog_id: section-field-algebraic-numbers-5-the-rings-r-d-of-quadratic-integers-1a14318
definition_count: 5
theory_statement_count: 4
formula_count: 16
concept_marker_count: 5
expanded_reference_count: 1
formula_confidence:
  high: 11
  low: 5
---

# 二次整数环 R_d

> English: **The Rings R d of Quadratic Integers**

## 概览

本节围绕“二次整数环 R_d”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“代数数论”以及数论知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**数论**
- 原书位置：**IV.1 §5**
- 书中页码：**319**
- PDF 页码：**342**
- 作者：**Barry Mazur**
- 所属文章：**代数数论** / Algebraic Numbers

## 核心问题

- 整数解是否存在？
- 素数如何分布？
- 局部信息能否决定整体解？

## 直接联系

- **归属** → **代数数论**：“二次整数环 R_d”是“代数数论”之下的原文章节节点。
- **书内交叉引用** → **同态、同构与自同构**：原书在“二次整数环 R_d”中显式指向“同态、同构与自同构”（聚合 1 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# The Rings R d of Quadratic Integers：完整数学理论卡

> English: **The Rings R d of Quadratic Integers**

## 来源与覆盖

- **原书位置:** IV.1 §5
- **数学分支:** number-theory
- **定义陈述:** 5
- **理论陈述:** 4
- **公式:** 16
- **概念标记:** 5
- **显式引用:** 1

## 严谨定义与定义性陈述

### D1. product αα ′

- **英文术语:** the product αα ′
- **证据位置:** PDF p.342-343; confidence `high`

**中文结构化表述：** “product αα ′”按英文陈述中的等式、集合或公理条件定义。

**原文严谨表述：**

> The most telling integer quantity attached to a number α = x + yτ d in R d is its norm N(α), which is defined to be the product αα ′.

### D2. Definition 2

- **英文术语:** Definition 2
- **证据位置:** PDF p.342-343; confidence `medium`

**中文结构化表述：** 的充要条件为：N(α) = αα ′ = ± 1; in other words, the units are given by the integral solutions to the equations X 2 - dY 2 = ± 1 (11) or X 2 + XY - 1 4 (d - 1)Y 2 = ± 1 (12) following the two cases。

**原文严谨表述：**

> In fact, an element α ∈ R d is a unit if and only if N(α) = αα ′ = ± 1; in other words, the units are given by the integral solutions to the equations X 2 - dY 2 = ± 1 (11) or X 2 + XY - 1 4 (d - 1)Y 2 = ± 1 (12) following the two cases.

### D3. 基本 unit

- **英文术语:** fundamental unit
- **证据位置:** PDF p.342-343; confidence `high`

**中文结构化表述：** 原文将该对象命名为“基本 unit”；严格条件见英文陈述。

**原文严谨表述：**

> The ones that are greater than 1 are powers of a smallest such unit, ε d, and this is called the fundamental unit.

### D4. 基本 unit

- **英文术语:** fundamental unit
- **证据位置:** PDF p.342-343; confidence `medium`

**中文结构化表述：** “基本 unit”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> For example, when d = 2 the fundamental unit, ε 2, √ 2, and when d = 5 it is the golden mean, ε 5 = is 1 + √ 2 (1 + 5).

### D5. Definition 5

- **英文术语:** Definition 5
- **证据位置:** PDF p.342-343; confidence `medium`

**中文结构化表述：** “”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> For example, taking powers of the golden mean, we get √ √ ε 5 = 1 5 = 1 ε 2 2 (1 + 5), 2 (3 + 5), √ √ 5 = 1 ε 3 ε 4 5 = 2 + 5, 2 (7 + 3 5), √ 5 = 1 ε 5 2 (11 + 5 5), all of which are units in R 5.


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. equation-or-identity · PDF p.342 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
= -_{2}^{d}\tau (1^{d} +, whiled)
```

- **原始转写:** `d= -2τ(1d +, whiled)`
- **英文上下文:** √ d, so obviously τ′ d= 1
- **转写说明:** clean mathematical typography

### F2. equation-or-identity · PDF p.342 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
=_{d} 1 d) = 1 -\tau _{d}
```

- **原始转写:** `d= 1d) = 1 -τd`
- **英文上下文:** d) √
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F3. mathematical-expression · PDF p.342 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
(_{2}1 - \alpha \mapsto \alpha ^{′}
```

- **原始转写:** `2(1 - α ↦α′`
- **英文上下文:** d) √
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F4. equation-or-identity · PDF p.342 · `high`

$$
(d_{4}-1)y^{2} when \tau _{d} = 1
$$

- **原始转写:** `4(d-1)y2 when τd = 1`
- **英文上下文:** √ d and x2+xy-1 2(1+
- **转写说明:** clean mathematical typography

### F5. mathematical-expression · PDF p.342 · `high`

$$
d \text{and} x^{2}+xy-^{1}
$$

- **原始转写:** `d and x2+xy-1`
- **英文上下文:** √ 4(d-1)y2 when τd = 1 2(1+ d).
- **转写说明:** clean mathematical typography

### F6. mathematical-expression · PDF p.342 · `high`

$$
(_{2}1+ d).
$$

- **原始转写:** `2(1+d).`
- **英文上下文:** 4(d-1)y2 when τd = 1 d and x2+xy-1 X2-dY2= ±1 (11)
- **转写说明:** clean mathematical typography

### F7. equation-or-identity · PDF p.342 · `high`

$$
X^{2} -dY^{2} = \pm 1
$$

- **原始转写:** `X2-dY2= ±1`
- **英文上下文:** 2(1+ d). (11) X2+ XY -1
- **转写说明:** clean mathematical typography

### F8. equation-or-identity · PDF p.342 · `high`

$$
X^{2} + XY -\frac{1}{4}(d -1)Y 2 = \pm 1
$$

- **原始转写:** `X2+ XY -14(d -1)Y 2 = ±1`
- **英文上下文:** X2-dY2= ±1 (11) (12)
- **转写说明:** clean mathematical typography

### F9. inequality · PDF p.343 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
(if d < -
```

- **原始转写:** `(if d < -`
- **英文上下文:** (if d < -3 the only ones are ±1) but when d is positive,
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F10. mathematical-expression · PDF p.343 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
(_{2}1 +
```

- **原始转写:** `2(1 +`
- **英文上下文:** is 1 + √ 5). Since any power of a unit is again a unit, we immediately have a machine for producing infinitely
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F11. equation-or-identity · PDF p.343 · `high`

$$
\varepsilon _{5} =\frac{1}{2}(1 + 5),_{2} (3 + 5),
$$

- **原始转写:** `ε5 =12(1 +5),2(3 +5),`
- **英文上下文:** √
- **转写说明:** clean mathematical typography

### F12. equation-or-identity · PDF p.343 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
=_{5} 2 +
```

- **原始转写:** `5= 2 +`
- **英文上下文:** ε3 ε4 5, 2(7 + 3
- **转写说明:** expression appears truncated

### F13. mathematical-expression · PDF p.343 · `high`

$$
(_{2}7 + 3 5),
$$

- **原始转写:** `2(7 + 35),`
- **英文上下文:** 5= 2 + 5, √ 5= 1
- **转写说明:** clean mathematical typography

### F14. mathematical-expression · PDF p.343 · `high`

$$
(_{2}11 + 5 5),
$$

- **原始转写:** `2(11 + 55),`
- **英文上下文:** 5= 1 ε5 all of which are units in R5. The study of these fundamental units was already under way in the twelfth
- **转写说明:** clean mathematical typography

### F15. inequality · PDF p.343 · `high`

$$
\varepsilon _{d} < (4e^{2}d)
$$

- **原始转写:** `εd < (4e2d)`
- **英文上下文:** √ d (for a proof of it along with a historical discussion of such estimates, see chapters 3 and 8 in Narkiewicz (1973)). There are examples of d
- **转写说明:** clean mathematical typography

### F16. inequality · PDF p.343 · `high`

$$
\varepsilon _{d} > d^{d \eta}.
$$

- **原始转写:** `εd > ddη.`
- **英文上下文:** η and an infinity of square-free d for which εd > ddη.
- **转写说明:** clean mathematical typography


## 定理、命题与理论陈述

### T1. 公式性陈述 · PDF p.342-343 · `medium`

**中文导读：** 这是“The Rings R d of Quadratic Integers”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> This equals x 2 - dy 2 when √ √ 4 (d - 1)y 2 when τ d = 1 d and x 2 + xy - 1 2 (1 + d). τ d = The norm turns out to be multiplicative, meaning that N(αβ) = N(α)N(β), as you can directly check by multiplying out the formula for the norm of each factor and comparing with the norm of the product.

### T2. 理论陈述 · PDF p.342-343 · `medium`

**中文导读：** 这是“The Rings R d of Quadratic Integers”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> This shows that (x, y) is a solution to whichever of equation (11) or (12) is appropriate.

### T3. 定理 · PDF p.342-343 · `high`

**中文导读：** 这是“The Rings R d of Quadratic Integers”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> For example, there is a deep theorem of Hua (1942) that tells √ d (for a proof of it along with a us that ε d < (4 e 2 d) historical discussion of such estimates, see chapters 3 and 8 in Narkiewicz (1973)).

### T4. 定理 · PDF p.342-343 · `high`

**中文导读：** 这是“The Rings R d of Quadratic Integers”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> This follows from a famous theorem of Brauer (1947) and Siegel (1935); for a proof of the Brauer-Siegel theorem, see theorem 8.2 of chapter 8 in Narkiewicz (1973) or Lang (1970).)


## 数学概念清单

- **funda — funda-** · PDF p.343
- **mental 二次 form — mental quadratic form** · PDF p.343
- **基本 discriminant — fundamental discriminant** · PDF p.343
- **基本 unit — fundamental unit** · PDF p.343
- **product αα ′ — the product αα ′** · PDF p.342

## 展开的原书交叉引用

### R1. Homomorphisms, Isomorphisms, and Automorphisms (I.3 §4.1)

- **对应英文:** Homomorphisms, Isomorphisms, and Automorphisms
- **图谱节点:** `section-article-i-3-some-fundamental-mathematical-definitions-4-1-homomorphisms-isomorphisms-and-automorphisms-6e68d91`
- **出现次数:** 1
- **证据 PDF 页:** 342
> 原文在 PDF 第 342 页显式引用“Homomorphisms, Isomorphisms, and Automorphisms（I.3 §4.1）”。


## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
