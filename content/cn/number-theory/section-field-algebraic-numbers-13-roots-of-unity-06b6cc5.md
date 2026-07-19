---
id: section-field-algebraic-numbers-13-roots-of-unity-06b6cc5
lang: cn
name: 单位根
name_other: Roots of Unity
name_cn: 单位根
name_en: Roots of Unity
kind: section
kind_label: 原文章节
branch: number-theory
branch_name: 数论
summary: 本节围绕“单位根”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“代数数论”以及数论知识体系中的位置。
summary_cn: 本节围绕“单位根”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“代数数论”以及数论知识体系中的位置。
summary_en: Within “Algebraic Numbers,” this section develops the topic's definitions, questions, examples, and conceptual
  relationships for “Roots of Unity.” It is indexed as part of Number Theory and connected to the source hierarchy and every
  explicit cross-reference detected in the book.
intuition: ''
objects:
- 单位根
- Fermat prime
- unit measure
- circular unit
- quad
- ratic residue modulo
- 二次 Gauss sums
key_ideas: []
questions:
- 整数解是否存在？
- 素数如何分布？
- 局部信息能否决定整体解？
section: IV.1 §13
book_page: 327
book_page_end: 328
pdf_page: 350
pdf_page_end: 351
author: Barry Mazur
status: null
status_cn: null
status_en: null
level: 3
value: 2.45
color: '#facc15'
keywords:
- 单位根
- Roots of Unity
- IV.1 §13
- 代数数论
- Algebraic Numbers
- Fermat prime
- unit measure
- circular unit
- quad
- ratic residue modulo
- 二次 Gauss sums
source_synopsis_en: ''
outline: []
parent: field-algebraic-numbers
parent_article: field-algebraic-numbers
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: 03b71dbf26dcfa0a5bb873e34738249e36f2c8767c3b0432b2d09fd17f3bb9d0
source_character_count: 4952
content_path: cn/number-theory/section-field-algebraic-numbers-13-roots-of-unity-06b6cc5.md
relations:
- target: field-algebraic-numbers
  type: belongs_to
  label: 归属
  note: “单位根”是“代数数论”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
math_content_version: 0.5.0
source_catalog_id: section-field-algebraic-numbers-13-roots-of-unity-06b6cc5
definition_count: 4
theory_statement_count: 8
formula_count: 23
concept_marker_count: 7
expanded_reference_count: 0
formula_confidence:
  high: 18
  low: 3
  medium: 2
---

# 单位根

> English: **Roots of Unity**

## 概览

本节围绕“单位根”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“代数数论”以及数论知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**数论**
- 原书位置：**IV.1 §13**
- 书中页码：**327**
- PDF 页码：**350**
- 作者：**Barry Mazur**
- 所属文章：**代数数论** / Algebraic Numbers

## 核心问题

- 整数解是否存在？
- 素数如何分布？
- 局部信息能否决定整体解？

## 直接联系

- **归属** → **代数数论**：“单位根”是“代数数论”之下的原文章节节点。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# Roots of Unity：完整数学理论卡

> English: **Roots of Unity**

## 来源与覆盖

- **原书位置:** IV.1 §13
- **数学分支:** number-theory
- **定义陈述:** 4
- **理论陈述:** 8
- **公式:** 23
- **概念标记:** 7
- **显式引用:** 0

## 严谨定义与定义性陈述

### D1. Definition 1

- **英文术语:** Definition 1
- **证据位置:** PDF p.350-351; confidence `medium`

**中文结构化表述：** “”的严格含义由下列英文陈述给出。

**原文严谨表述：**

> By contrast, ζ 7 cannot be expressed solely in terms of the arithmetical operations and square roots (it is the root of a quadratic equation with coefficients that are rational expressions in the roots of the irreducible cubic polynomial X 3 - 7 3 X + 27), which already suggests that the regular heptagon might fail to be constructible by the standard classical means—and indeed it does fail without some act of “angle trisection.” (In principle, though, the reader can work out an expression for ζ 7 in terms of square roots and cube roots by means of the information provided in the parenthetical phrase above, together with equation (14).) Gauss showed that if n > 2 is a prime number then the regular n -gon is…

### D2. Definition 2

- **英文术语:** Definition 2
- **证据位置:** PDF p.350-351; confidence `medium`

**中文结构化表述：** “”的严格含义由下列英文陈述给出。

**原文严谨表述：**

> So, for example, the 11-gon and 13-gon are not constructible by classical means, but since ζ 17 is expressible as nested rational expressions of square roots, the 17-gon is, famously, constructible.

### D3. circular unit

- **英文术语:** circular unit
- **证据位置:** PDF p.350-351; confidence `high`

**中文结构化表述：** 原文将该对象命名为“circular unit”；严格条件见英文陈述。

**原文严谨表述：**

> (See below: it is called a circular unit.) This satisfies the elegant formula c d = ε h d d, (15) which establishes yet another explicit test of unique factorization: the equality c d = ε d is a “litmus” requirement for the unique factorization principle to hold in R d.

### D4. circular unit

- **英文术语:** circular unit
- **证据位置:** PDF p.350-351; confidence `high`

**中文结构化表述：** “circular unit”按英文陈述中的等式、集合或公理条件定义。

**原文严谨表述：**

> To see the connection between, say, formula (6) and (16) note that when p = 5, the left-hand side of √ 5 and the right-hand side is (16) is = 2 cos 2 5 π - 2 cos 4 ζ 5 - ζ 2 5 - ζ - 2 + ζ - 1 As for the circular unit c p, it is defined to be (p - 1)/ 2 (p - 1)/ 2 p) σ p (a) = (ζ a p - ζ - a sin (πa/p) σ p (a), a = 1 a = 1 and this leads to further formulas.


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. equation-or-identity · PDF p.350 · `high`

$$
\zeta \zeta \frac{3}{4} = =\frac{1}{2}(1 + i 3),
$$

- **原始转写:** `ζζ34 = =12(1 + i3),`
- **英文上下文:** as well as the real number x as in the example we have √ +
- **转写说明:** clean mathematical typography

### F2. equation-or-identity · PDF p.350 · `high`

$$
\zeta \zeta _{5 6} = = -^{1}\frac{1}{2}(15 + -1) + i^{1}
$$

- **原始转写:** `ζζ56 = = -112(15 + -1) + i1`
- **英文上下文:** √, 3) 3X +
- **转写说明:** clean mathematical typography

### F3. mathematical-expression · PDF p.350 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
X_{3} +
```

- **原始转写:** `3X +`
- **英文上下文:** 2(1 + i 3) cd = εhd d,
- **转写说明:** expression appears truncated

### F4. mathematical-expression · PDF p.350 · `high`

$$
)_{n} \cdot \cdot \cdot (X -\zeta ^{n - 1}
$$

- **原始转写:** `n) · · · (X -ζn-1`
- **英文上下文:** the regular n-gon is classically constructible if and only Xn-1 = (X -1)(X -ζn)(X -ζ2). n
- **转写说明:** clean mathematical typography

### F5. equation-or-identity · PDF p.350 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
X^{n} -1 = (X -1)(X -\zeta _{n})(X -\zeta ^{2}
```

- **原始转写:** `Xn-1 = (X -1)(X -ζn)(X -ζ2`
- **英文上下文:** Gauss showed that if n > 2 is a prime number then the regular n-gon is classically constructible if and only n) · · · (X -ζn-1).
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F6. equation-or-identity · PDF p.350 · `high`

$$
c_{d} = \varepsilon ^{h d}
$$

- **原始转写:** `cd = εhd`
- **英文上下文:** 3) 3X + d, (15)
- **转写说明:** clean mathematical typography

### F7. equation-or-identity · PDF p.350 · `high`

$$
c_{d} = \varepsilon _{d}
$$

- **原始转写:** `cd = εd`
- **英文上下文:** factorization: the equality cd = εd is a “litmus” require-
- **转写说明:** clean mathematical typography

### F8. mathematical-expression · PDF p.350 · `medium`

$$
1 -x/
$$

- **原始转写:** `1 -x/`
- **英文上下文:** 1 -x/4 (again using a straightedge and compass). The
- **转写说明:** fragment, residual prose, or long multi-line expression

### F9. definition · PDF p.350 · `high`

$$
\sigma _{p}(a)
$$

- **原始转写:** `σp(a)`
- **英文上下文:** ible by p. Then define σp(a) to be +1 if a is a quad-
- **转写说明:** clean mathematical typography

### F10. integral · PDF p.351 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
\pm i^{(p - 1 )/ 2} \intp = \zeta _{p} + \sigma _{p}(2)\zeta ^{2}
```

- **原始转写:** `±i(p-1)/2\intp = ζp + σp(2)ζ2`
- **英文上下文:** simple trigonometric sums of (1) and (6) generalize to quadratic Gauss sums: p+ σp(3)ζ3 p+ · · ·
- **转写说明:** clean mathematical typography

### F11. mathematical-expression · PDF p.351 · `low`

$$
+_{p} \sigma _{p}(3)\zeta \frac{3}{p}+ \cdot \cdot \cdot
$$

- **原始转写:** `p+ σp(3)ζp3+ · · ·`
- **英文上下文:** quadratic Gauss sums: ±i(p-1)/2\intp = ζp + σp(2)ζ2 + σp(p -2)ζp-2 + σp(p -1)ζp-1
- **转写说明:** expression appears truncated

### F12. mathematical-expression · PDF p.351 · `high`

$$
+ \sigma _{p}(p -1)\zeta ^{p - 1}
$$

- **原始转写:** `+ σp(p -1)ζp-1`
- **英文上下文:** p+ · · · + σp(p -2)ζp-2 p
- **转写说明:** clean mathematical typography

### F13. mathematical-expression · PDF p.351 · `high`

$$
+ \sigma _{p}(p -2)\zeta ^{p - 2}
$$

- **原始转写:** `+ σp(p -2)ζp-2`
- **英文上下文:** p+ σp(3)ζ3 p+ · · · + σp(p -1)ζp-1 p
- **转写说明:** clean mathematical typography

### F14. mathematical-expression · PDF p.351 · `high`

$$
\pi _{5} -2 \cos 4
$$

- **原始转写:** `5π -2 cos 4`
- **英文上下文:** (16) is = 2 cos2 ζ5 -ζ2 5-ζ-2
- **转写说明:** clean mathematical typography

### F15. definition · PDF p.351 · `high`

$$
\zeta _{5} -\zeta \frac{2}{5}-\zeta ^{- 2} + \zeta ^{- 1}
$$

- **原始转写:** `ζ5 -ζ52-ζ-2+ ζ-1`
- **英文上下文:** = 2 cos2 5π -2 cos 4 5π. As for the circular unit cp, it is defined to be
- **转写说明:** clean mathematical typography

### F16. definition · PDF p.351 · `high`

$$
(\zeta \frac{a}{p}-\zeta \frac{-}{p}^{a})^{\sigma p (a)} =^{(p - 1 )/ 2}
$$

- **原始转写:** `(ζpa-ζp-a)σp(a) =(p-1)/2`
- **英文上下文:** As for the circular unit cp, it is defined to be (p-1)/2 sin(πa/p)σp(a), a=1
- **转写说明:** clean mathematical typography

### F17. definition · PDF p.351 · `medium`

$$
(p-1)/2
$$

- **原始转写:** `(p-1)/2`
- **英文上下文:** 5π. As for the circular unit cp, it is defined to be (p-1)/2
- **转写说明:** fragment, residual prose, or long multi-line expression

### F18. mathematical-expression · PDF p.351 · `high`

$$
(\pi a/p)^{\sigma p (a)},
$$

- **原始转写:** `(πa/p)σp(a),`
- **英文上下文:** (ζa p-ζ-a a=1
- **转写说明:** clean mathematical typography

### F19. equation-or-identity · PDF p.351 · `high`

$$
a=1
$$

- **原始转写:** `a=1`
- **英文上下文:** p-ζ-a sin(πa/p)σp(a), a=1 and this leads to further formulas. For example, when
- **转写说明:** clean mathematical typography

### F20. equation-or-identity · PDF p.351 · `high`

$$
p = 5, we have \varepsilon _{p} = \tau _{5} =^{1}
$$

- **原始转写:** `p = 5, we have εp = τ5 =1`
- **英文上下文:** and this leads to further formulas. For example, when √ 2(1 + 5), and since h5 = 1,
- **转写说明:** clean mathematical typography

### F21. equation-or-identity · PDF p.351 · `high`

$$
h_{5} = 1,
$$

- **原始转写:** `h5 = 1,`
- **英文上下文:** √ p = 5, we have εp = τ5 =1 formula (6) for p = 5 tells us that
- **转写说明:** clean mathematical typography

### F22. mathematical-expression · PDF p.351 · `high`

$$
(_{2}1 + 5)
$$

- **原始转写:** `2(1 +5)`
- **英文上下文:** √ p = 5, we have εp = τ5 =1 formula (6) for p = 5 tells us that
- **转写说明:** clean mathematical typography

### F23. equation-or-identity · PDF p.351 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
=\zeta \frac{5}{5} --\zeta \zeta \frac{-}{-}\frac{1}{2}
```

- **原始转写:** `=ζ55 --ζζ--12`
- **英文上下文:** √ sin1 sin2 5π
- **转写说明:** clean mathematical typography


## 定理、命题与理论陈述

### T1. 理论陈述 · PDF p.350-351 · `medium`

**中文导读：** 这是“Roots of Unity”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> It can be shown that compass and straightedge constructions allow us, in effect, to extract square roots, so whenever ζ n can be given as an expression built out of just square roots and the usual arithmetical operations, we have, implicitly, a ruler-and-compass construction of the regular n -gon, and conversely.

### T2. 定理 · PDF p.350-351 · `high`

**中文导读：** 这是“Roots of Unity”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> The Pythagorean theorem gives us that the third side of that triangle is of length √ x.

### T3. 理论陈述 · PDF p.350-351 · `medium`

**中文导读：** 这是“Roots of Unity”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> By contrast, ζ 7 cannot be expressed solely in terms of the arithmetical operations and square roots (it is the root of a quadratic equation with coefficients that are rational expressions in the roots of the irreducible cubic polynomial X 3 - 7 3 X + 27), which already suggests that the regular heptagon might fail to be constructible by the standard classical means—and indeed it does fail without some act of “angle trisection.” (In principle, though, the reader can work out an expression for ζ 7 in terms of square roots and cube roots by means of the information provided in the parenthetical phrase above, together with equation (14).) Gauss showed that if n > 2 is a prime number then the regular n -gon is…

### T4. 公式性陈述 · PDF p.350-351 · `medium`

**中文导读：** 这是“Roots of Unity”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> More mysteriously, the elusive fundamental units ε d (for d positive), for which there is no known formula, are intimately related to a unit c d in R d which is an explicit rational expression of roots of unity.

### T5. 公式性陈述 · PDF p.350-351 · `medium`

**中文导读：** 这是“Roots of Unity”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> (See below: it is called a circular unit.) This satisfies the elegant formula c d = ε h d d, (15) which establishes yet another explicit test of unique factorization: the equality c d = ε d is a “litmus” requirement for the unique factorization principle to hold in R d.

### T6. 公式性陈述 · PDF p.350-351 · `medium`

**中文导读：** 这是“Roots of Unity”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> The simple trigonometric sums of (1) and (6) generalize to quadratic Gauss sums : ± i (p - 1)/ 2 ∫ p = ζ p + σ p (2)ζ 2 p + σ p (3)ζ 3 p + · · · + σ p (p - 2)ζ p - 2 + σ p (p - 1)ζ p - 1 p This formula is not too hard to prove, apart from determining which sign is correct in the initial ±, but after considerable efforts Gauss managed to work this out too.

### T7. 公式性陈述 · PDF p.350-351 · `medium`

**中文导读：** 这是“Roots of Unity”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> To see the connection between, say, formula (6) and (16) note that when p = 5, the left-hand side of √ 5 and the right-hand side is (16) is = 2 cos 2 5 π - 2 cos 4 ζ 5 - ζ 2 5 - ζ - 2 + ζ - 1 As for the circular unit c p, it is defined to be (p - 1)/ 2 (p - 1)/ 2 p) σ p (a) = (ζ a p - ζ - a sin (πa/p) σ p (a), a = 1 a = 1 and this leads to further formulas.

### T8. 公式性陈述 · PDF p.350-351 · `medium`

**中文导读：** 这是“Roots of Unity”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> For example, when √ p = 5, we have ε p = τ 5 = 1 2 (1 + 5), and since h 5 = 1, formula (6) for p = 5 tells us that √ sin 1 = ζ 5 - ζ - 1 5 π 1 +. = ζ 2 5 - ζ - 2 sin 2 5 π


## 数学概念清单

- **单位根 — roots of unity** · PDF p.350
- **Fermat prime — Fermat prime** · PDF p.350
- **unit measure — unit measure** · PDF p.350
- **circular unit — circular unit** · PDF p.350
- **quad — quad-** · PDF p.350
- **ratic residue modulo — ratic residue modulo** · PDF p.350
- **二次 Gauss sums — quadratic Gauss sums** · PDF p.351

## 展开的原书交叉引用

本条目没有检测到显式方括号交叉引用。

## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
