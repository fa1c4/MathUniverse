---
id: section-field-algebraic-numbers-6-binary-quadratic-forms-and-the-unique-factorizat-1dac0a6
lang: cn
name: 二元二次型与唯一分解性质
name_other: Binary Quadratic Forms and the Unique Factorization Property
name_cn: 二元二次型与唯一分解性质
name_en: Binary Quadratic Forms and the Unique Factorization Property
kind: section
kind_label: 原文章节
branch: number-theory
branch_name: 数论
summary: 本节围绕“二元二次型与唯一分解性质”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“代数数论”以及数论知识体系中的位置。
summary_cn: 本节围绕“二元二次型与唯一分解性质”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“代数数论”以及数论知识体系中的位置。
summary_en: Within “Algebraic Numbers,” this section develops the topic's definitions, questions, examples, and conceptual
  relationships for “Binary Quadratic Forms and the Unique Factorization Property.” It is indexed as part of Number Theory
  and connected to the source hierarchy and every explicit cross-reference detected in the book.
intuition: ''
objects:
- obstructions
- Disquisitiones Arithmeticae
- equivalent
- missing
- greatest common divisor
- 数的几何
- inequivalence
- 变量
- norm 二次 form
- were
key_ideas: []
questions:
- 整数解是否存在？
- 素数如何分布？
- 局部信息能否决定整体解？
section: IV.1 §6
book_page: 320
book_page_end: 322
pdf_page: 343
pdf_page_end: 345
author: Barry Mazur
status: null
status_cn: null
status_en: null
level: 3
value: 2.45
color: '#facc15'
keywords:
- 二元二次型与唯一分解性质
- Binary Quadratic Forms and the Unique Factorization Property
- IV.1 §6
- 代数数论
- Algebraic Numbers
- obstructions
- Disquisitiones Arithmeticae
- equivalent
- missing
- greatest common divisor
- 数的几何
- inequivalence
- 变量
- norm 二次 form
- were
source_synopsis_en: ''
outline: []
parent: field-algebraic-numbers
parent_article: field-algebraic-numbers
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: 5b634546e10d391150e91c463fc99ef73531c03594026a1ddf16f246baa8d3d9
source_character_count: 9443
content_path: cn/number-theory/section-field-algebraic-numbers-6-binary-quadratic-forms-and-the-unique-factorizat-1dac0a6.md
relations:
- target: field-algebraic-numbers
  type: belongs_to
  label: 归属
  note: “二元二次型与唯一分解性质”是“代数数论”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: concept-euclidean-algorithm
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“二元二次型与唯一分解性质”显式引用“欧几里得算法与连分数（III.22）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 344
  count: 1
  evidence_en:
  - are not entering into here, but see euclid’s algorithm [III.22]) tells us that what is missing is some element γ in R
    - 23 that is both a linear combination of the num-
math_content_version: 0.5.0
source_catalog_id: section-field-algebraic-numbers-6-binary-quadratic-forms-and-the-unique-factorizat-1dac0a6
definition_count: 2
theory_statement_count: 5
formula_count: 42
concept_marker_count: 10
expanded_reference_count: 1
formula_confidence:
  low: 8
  high: 33
  medium: 1
---

# 二元二次型与唯一分解性质

> English: **Binary Quadratic Forms and the Unique Factorization Property**

## 概览

本节围绕“二元二次型与唯一分解性质”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“代数数论”以及数论知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**数论**
- 原书位置：**IV.1 §6**
- 书中页码：**320**
- PDF 页码：**343**
- 作者：**Barry Mazur**
- 所属文章：**代数数论** / Algebraic Numbers

## 核心问题

- 整数解是否存在？
- 素数如何分布？
- 局部信息能否决定整体解？

## 直接联系

- **归属** → **代数数论**：“二元二次型与唯一分解性质”是“代数数论”之下的原文章节节点。
- **书内交叉引用** → **欧几里得算法与连分数**：原书在“二元二次型与唯一分解性质”中显式指向“欧几里得算法与连分数”（聚合 1 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# Binary Quadratic Forms and the Unique Factorization Property：完整数学理论卡

> English: **Binary Quadratic Forms and the Unique Factorization Property**

## 来源与覆盖

- **原书位置:** IV.1 §6
- **数学分支:** number-theory
- **定义陈述:** 2
- **理论陈述:** 5
- **公式:** 42
- **概念标记:** 10
- **显式引用:** 1

## 严谨定义与定义性陈述

### D1. 变量

- **英文术语:** variables
- **证据位置:** PDF p.343-345; confidence `medium`

**中文结构化表述：** “变量”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> So when we talk of “essentially different” binary quadratic forms of discriminant D we mean that we cannot turn one into the other by this kind of change of variables.

### D2. equivalent

- **英文术语:** equivalent
- **证据位置:** PDF p.343-345; confidence `medium`

**中文结构化表述：** equivalent 的充要条件为：every homogeneous quadratic form aX 2 + bXY + cY 2 with discriminant equal to the fundamental discriminant of R d is equivalent to the fundamental quadratic form of R d 。

**原文严谨表述：**

> The unique factorization principle is valid in R d if and only if every homogeneous quadratic form aX 2 + bXY + cY 2 with discriminant equal to the fundamental discriminant of R d is equivalent to the fundamental quadratic form of R d.


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. mathematical-expression · PDF p.343 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
aX^{2} + bXY +
```

- **原始转写:** `aX2+ bXY +`
- **英文上下文:** tially different” binary quadratic forms aX2+ bXY +
- **转写说明:** expression appears truncated

### F2. definition · PDF p.343 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
aX^{2} + bXY + cY^{2} is b^{2} -4ac
```

- **原始转写:** `aX2+ bXY + cY2is b2-4ac`
- **英文上下文:** cY2there are with discriminant equal to the fundamental discriminant D of Rd. (Recall that the discriminant unless d ≡1 mod 4, in which case it equals d.) In order to define a binary quadratic form aX2+
- **转写说明:** clean mathematical typography

### F3. definition · PDF p.343 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
aX^{2} +
```

- **原始转写:** `aX2+`
- **英文上下文:** In order to define a binary quadratic form aX2+
- **转写说明:** expression appears truncated

### F4. mathematical-expression · PDF p.343 · `high`

$$
bXY + cY^{2}
$$

- **原始转写:** `bXY + cY2`
- **英文上下文:** bXY + cY2of discriminant D, what you need to pro-
- **转写说明:** clean mathematical typography

### F5. definition · PDF p.343 · `high`

$$
b^{2}-4ac = D
$$

- **原始转写:** `b2-4ac = D`
- **英文上下文:** b2-4ac = D. Given such a form, one can use it to define
- **转写说明:** clean mathematical typography

### F6. mathematical-expression · PDF p.343 · `high`

$$
a(X -Y)^{2} + b(X -Y)Y + cY^{2},
$$

- **原始转写:** `a(X -Y)2+ b(X -Y)Y + cY2,`
- **英文上下文:** other ones. For example, if we make a small linear change of the variables, replacing X by X -Y and keep- That is, we get a new binary quadratic form whose triplet of coefficients is (a, b-2a, c -b+a), and which
- **转写说明:** clean mathematical typography

### F7. mathematical-expression · PDF p.343 · `high`

$$
aX^{2} + (b -2a)XY + (c -b + a)Y^{2}.
$$

- **原始转写:** `aX2+ (b -2a)XY + (c -b + a)Y2.`
- **英文上下文:** other ones. For example, if we make a small linear change of the variables, replacing X by X -Y and keep- That is, we get a new binary quadratic form whose triplet of coefficients is (a, b-2a, c -b+a), and which
- **转写说明:** clean mathematical typography

### F8. mathematical-expression · PDF p.343 · `high`

$$
(a, b-2a, c -b+a)
$$

- **原始转写:** `(a, b-2a, c -b+a)`
- **英文上下文:** triplet of coefficients is (a, b-2a, c -b+a), and which
- **转写说明:** clean mathematical typography

### F9. equation-or-identity · PDF p.343 · `high`

$$
rv -su = \pm 1,
$$

- **原始转写:** `rv -su = ±1,`
- **英文上下文:** one chooses integers r, s, u, v such that rv -su = ±1,
- **转写说明:** clean mathematical typography

### F10. equation-or-identity · PDF p.343 · `high`

$$
rX + sY, Y^{\\text{prime}} = uX + vY
$$

- **原始转写:** `rX + sY, Y′= uX + vY`
- **英文上下文:** rX + sY, Y′= uX + vY, and simplifies the resulting
- **转写说明:** clean mathematical typography

### F11. equation-or-identity · PDF p.343 · `high`

$$
rv -su = \pm
$$

- **原始转写:** `rv -su = ±`
- **英文上下文:** dition rv -su = ±1 guarantees that by a similar oper-
- **转写说明:** clean mathematical typography

### F12. mathematical-expression · PDF p.344 · `high`

$$
X^{2} +XY +6Y^{2}
$$

- **原始转写:** `X2+XY +6Y2`
- **英文上下文:** ger smaller than 2a. Can you check that X2+XY +6Y2
- **转写说明:** clean mathematical typography

### F13. mathematical-expression · PDF p.344 · `high`

$$
X^{2} + XY + 3Y^{2}
$$

- **原始转写:** `X2+ XY + 3Y2`
- **英文上下文:** and 2X2+ XY + 3Y2are inequivalent?
- **转写说明:** clean mathematical typography

### F14. mathematical-expression · PDF p.344 · `high`

$$
R_{- 23}
$$

- **原始转写:** `R-23`
- **英文上下文:** general theory that R-23 does not have the unique fac-
- **转写说明:** clean mathematical typography

### F15. mathematical-expression · PDF p.344 · `high`

$$
aX^{2} + bXY + cY^{2}
$$

- **原始转写:** `aX2+ bXY + cY2`
- **英文上下文:** with some particular quadratic form aX2+ bXY + cY2
- **转写说明:** clean mathematical typography

### F16. equation-or-identity · PDF p.344 · `high`

$$
\tau _{- 23} \cdot \tau \frac{\\text{prime} }{-}_{23} = 2 \cdot 3,
$$

- **原始转写:** `τ-23 · τ-′23= 2 · 3,`
- **英文上下文:** represented by your quadratic form. Also the “example” linear change of variables X ↦X -Y, Y ↦Y will -23= 2 · 3 is that all the α · τ-23 + β · 2
- **转写说明:** clean mathematical typography

### F17. equation-or-identity · PDF p.344 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
D = b^{2} -4ac =
```

- **原始转写:** `D = b2-4ac =`
- **英文上下文:** of your choice with discriminant D = b2-4ac =
- **转写说明:** expression appears truncated

### F18. mathematical-expression · PDF p.344 · `high`

$$
\tau _{- 23} \cdot \tau ^{\\text{prime}}
$$

- **原始转写:** `τ-23 · τ′`
- **英文上下文:** tension in the equation τ-23 · τ′
- **转写说明:** clean mathematical typography

### F19. equation-or-identity · PDF p.344 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
=_{- 23} 2 \cdot
```

- **原始转写:** `-23= 2 ·`
- **英文上下文:** τ-23 · τ′ -23= 2 · 3, α · τ-23 + β · 2 -23u + 2v)
- **转写说明:** expression appears truncated

### F20. mathematical-expression · PDF p.344 · `high`

$$
2X^{2} + XY + 3Y^{2}
$$

- **原始转写:** `2X2+ XY + 3Y2`
- **英文上下文:** 2X2+ XY + 3Y2. For example, can you see that the
- **转写说明:** clean mathematical typography

### F21. mathematical-expression · PDF p.344 · `high`

$$
X^{2} + 3XY + 8Y^{2}
$$

- **原始转写:** `X2+ 3XY + 8Y2`
- **英文上下文:** binary quadratic form X2+ 3XY + 8Y2is equivalent
- **转写说明:** clean mathematical typography

### F22. mathematical-expression · PDF p.344 · `high`

$$
\tau _{- 23}
$$

- **原始转写:** `τ-23`
- **英文上下文:** bers τ-23 and 2 (with coefficients in the ring R-23) and
- **转写说明:** clean mathematical typography

### F23. mathematical-expression · PDF p.344 · `high`

$$
R_{- 23},
$$

- **原始转写:** `R-23,`
- **英文上下文:** also a common divisor of τ-23 and 2 in the ring R-23,
- **转写说明:** clean mathematical typography

### F24. mathematical-expression · PDF p.344 · `high`

$$
\tau _{- 23} /\gamma
$$

- **原始转写:** `τ-23/γ`
- **英文上下文:** i.e., such that τ-23/γ and 2/γ are both in R-23. There is
- **转写说明:** clean mathematical typography

### F25. equation-or-identity · PDF p.344 · `high`

$$
N(\tau _{- 23} ) = 6
$$

- **原始转写:** `N(τ-23) = 6`
- **英文上下文:** no such element, for its norm must divide N(τ-23) = 6
- **转写说明:** clean mathematical typography

### F26. equation-or-identity · PDF p.344 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
N(2) =
```

- **原始转写:** `N(2) =`
- **英文上下文:** and N(2) = 4, and therefore be equal to 2, which can
- **转写说明:** expression appears truncated

### F27. inequality · PDF p.344 · `high`

$$
a, b, c \ge
$$

- **原始转写:** `a, b, c ⩾`
- **英文上下文:** a, b, c ⩾0. (You may also have to multiply the whole
- **转写说明:** clean mathematical typography

### F28. mathematical-expression · PDF p.344 · `high`

$$
\alpha \cdot \tau _{- 23} + \beta \cdot 2
$$

- **原始转写:** `α · τ-23 + β · 2`
- **英文上下文:** -23= 2 · 3, -23= 2 · 3 is that all the -23u + 2v) = 6u2+ 2uv + 4v2.
- **转写说明:** clean mathematical typography

### F29. mathematical-expression · PDF p.344 · `low`

$$
u\cdot \tau _{- 23} +v\cdot
$$

- **原始转写:** `u·τ-23+v·`
- **英文上下文:** u·τ-23+v·2, where u and v are ordinary integers. Now
- **转写说明:** expression appears truncated

### F30. mathematical-expression · PDF p.344 · `high`

$$
(b_{4}^{2} + 23)
$$

- **原始转写:** `4(b2 + 23)`
- **英文上下文:** 4(b2 + 23). At this point the aim is to build up a
- **转写说明:** clean mathematical typography

### F31. equation-or-identity · PDF p.344 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
N(u \cdot \tau _{- 23} + v \cdot 2) = (\tau _{- 23} u + 2v)(\tau ^{′}
```

- **原始转写:** `N(u · τ-23 + v · 2) = (τ-23u + 2v)(τ′`
- **英文上下文:** coefficients u, v: keep a and c within bounds as well). A big clue, and aid, here is that for any pair of relatively prime integers x, y if you evaluate your quadratic form aX2+bXY +cY2at
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F32. mathematical-expression · PDF p.344 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
u_{- 23} + 2v)
```

- **原始转写:** `-23u + 2v)`
- **英文上下文:** -23= 2 · 3 is that all the α · τ-23 + β · 2 = 6u2+ 2uv + 4v2. 6U2+ 2UV + 4V2= 2 · (3U2+ UV + 2V2).
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F33. equation-or-identity · PDF p.344 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
= 6u^{2} + 2uv + 4v^{2}.
```

- **原始转写:** `= 6u2+ 2uv + 4v2.`
- **英文上下文:** α · τ-23 + β · 2 -23u + 2v) 6U2+ 2UV + 4V2= 2 · (3U2+ UV + 2V2).
- **转写说明:** clean mathematical typography

### F34. equation-or-identity · PDF p.344 · `high`

$$
a^{\\text{prime}}= ax^{2}+bxy+cy^{2},
$$

- **原始转写:** `a′= ax2+bxy+cy2,`
- **英文上下文:** here is that for any pair of relatively prime integers x, y if you evaluate your quadratic form aX2+bXY +cY2at Viewing the u and the v as variables, and dubbing them you can find, for appropriate b′and c′, a quadratic form
- **转写说明:** clean mathematical typography

### F35. equation-or-identity · PDF p.344 · `high`

$$
(X, Y) = (x, y)
$$

- **原始转写:** `(X, Y) = (x, y)`
- **英文上下文:** here is that for any pair of relatively prime integers x, y if you evaluate your quadratic form aX2+bXY +cY2at Viewing the u and the v as variables, and dubbing them you can find, for appropriate b′and c′, a quadratic form
- **转写说明:** clean mathematical typography

### F36. mathematical-expression · PDF p.344 · `high`

$$
a^{\\text{prime}}X^{2} +b^{\\text{prime}}XY +c^{\\text{prime}}Y^{2}
$$

- **原始转写:** `a′X2+b′XY +c′Y2`
- **英文上下文:** a′X2+b′XY +c′Y2equivalent to yours, with first coef-
- **转写说明:** clean mathematical typography

### F37. equation-or-identity · PDF p.344 · `high`

$$
6U^{2} + 2UV + 4V^{2} = 2 \cdot (3U^{2} + UV + 2V^{2}).
$$

- **原始转写:** `6U2+ 2UV + 4V2= 2 · (3U2+ UV + 2V2).`
- **英文上下文:** -23u + 2v) = 6u2+ 2uv + 4v2.
- **转写说明:** clean mathematical typography

### F38. mathematical-expression · PDF p.344 · `medium`

$$
X \mapsto X -Y, Y \mapsto Y
$$

- **原始转写:** `X ↦X -Y, Y ↦Y`
- **英文上下文:** ple” linear change of variables X ↦X -Y, Y ↦Y will
- **转写说明:** fragment, residual prose, or long multi-line expression

### F39. equation-or-identity · PDF p.345 · `high`

$$
u \cdot \tau _{- 23} + v \cdot 2 = \gamma \cdot (r\tau _{- 23} + s) = r\gamma \tau _{- 23} + s\gamma.
$$

- **原始转写:** `u · τ-23 + v · 2 = γ · (rτ-23 + s) = rγτ-23 + sγ.`
- **英文上下文:** there would be a pair of ordinary integers (r, s) such that Taking norms, as above, we would get N(γ · (rτ-23 + s)) = N(rγτ-23 + sγ)
- **转写说明:** clean mathematical typography

### F40. equation-or-identity · PDF p.345 · `high`

$$
N(\gamma \cdot (r\tau ^{- 23} + s)) == N(r\gamma \tau N(\gamma )(6^{-}r\frac{23}{2} ++ rs s\gamma ) + s_{2}).
$$

- **原始转写:** `N(γ · (rτ-23 + s)) == N(rγτ N(γ)(6-r232 ++ rs sγ) + s2).`
- **英文上下文:** u · τ-23 + v · 2 = γ · (rτ-23 + s) = rγτ-23 + sγ. Taking norms, as above, we would get Again, thinking of r and s as variables and renaming them R and S we would have the corresponding norm
- **转写说明:** clean mathematical typography

### F41. equation-or-identity · PDF p.345 · `high`

$$
N(\gamma ) \cdot (6R^{2} + RS + S^{2}) = 2 \cdot (6R^{2} + RS + S^{2}).
$$

- **原始转写:** `N(γ) · (6R2+ RS + S2) = 2 · (6R2+ RS + S2).`
- **英文上下文:** them R and S we would have the corresponding norm quadratic form: Given the above facts—dependent, of course, on the contrary-to-fact hypothesis that there is a γ as above—
- **转写说明:** clean mathematical typography

### F42. mathematical-expression · PDF p.345 · `high`

$$
\cdot (3U^{2} +UV +2V^{2}) \text{and} 2\cdot (6R^{2}+RS +S^{2})
$$

- **原始转写:** `·(3U2+UV +2V2) and 2·(6R2+RS +S2)`
- **英文上下文:** variables from (U, V) to (R, S) and back that would establish an equivalence between the two quadratic these quadratic forms are not equivalent! Their inequivalence therefore shows that the putative γ does not
- **转写说明:** clean mathematical typography


## 定理、命题与理论陈述

### T1. 理论陈述 · PDF p.343-345 · `medium`

**中文导读：** 这是“Binary Quadratic Forms and the Unique Factorization Property”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Binary Quadratic Forms and the Unique Factorization Property The principle of unique factorization is an all-important fact for the ring of ordinary integers Z.

### T2. 理论陈述 · PDF p.343-345 · `medium`

**中文导读：** 这是“Binary Quadratic Forms and the Unique Factorization Property”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> The question of whether this principle does or does not hold for a given ring R d is central to the algebraic number theory.

### T3. 理论陈述 · PDF p.343-345 · `medium`

**中文导读：** 这是“Binary Quadratic Forms and the Unique Factorization Property”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> The condition rv - su = ± 1 guarantees that by a similar operation we can get back to our original binary quadratic form, and also that the new binary quadratic form has the same discriminant D as the old one.

### T4. 理论陈述 · PDF p.343-345 · `medium`

**中文导读：** 这是“Binary Quadratic Forms and the Unique Factorization Property”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> The unique factorization principle is valid in R d if and only if every homogeneous quadratic form aX 2 + bXY + cY 2 with discriminant equal to the fundamental discriminant of R d is equivalent to the fundamental quadratic form of R d.

### T5. 理论陈述 · PDF p.343-345 · `medium`

**中文导读：** 这是“Binary Quadratic Forms and the Unique Factorization Property”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Their inequivalence therefore shows that the putative γ does not exist and factorization in the ring R - 23 is not unique.


## 数学概念清单

- **obstructions — obstructions** · PDF p.343
- **Disquisitiones Arithmeticae — Disquisitiones Arithmeticae** · PDF p.343
- **equivalent — equivalent** · PDF p.343
- **missing — missing** · PDF p.344
- **greatest common divisor — greatest common divisor** · PDF p.344
- **数的几何 — geometry of numbers** · PDF p.344
- **inequivalence — inequivalence** · PDF p.344
- **变量 — variables** · PDF p.344
- **norm 二次 form — norm quadratic form** · PDF p.344
- **were — were** · PDF p.345

## 展开的原书交叉引用

### R1. 欧几里得算法与连分数 (III.22)

- **对应英文:** The Euclidean Algorithm and Continued Fractions
- **图谱节点:** `concept-euclidean-algorithm`
- **出现次数:** 1
- **证据 PDF 页:** 344
> 原文在 PDF 第 344 页显式引用“欧几里得算法与连分数（III.22）”。


## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
