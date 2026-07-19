---
id: section-concept-euclidean-algorithm-2-continued-fractions-for-numbers-24aa1ce
lang: cn
name: 数的连分数
name_other: Continued Fractions for Numbers
name_cn: 数的连分数
name_en: Continued Fractions for Numbers
kind: section
kind_label: 原文章节
branch: number-theory
branch_name: 数论
summary: 本节围绕“数的连分数”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“欧几里得算法与连分数”以及数论知识体系中的位置。
summary_cn: 本节围绕“数的连分数”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“欧几里得算法与连分数”以及数论知识体系中的位置。
summary_en: Within “The Euclidean Algorithm and Continued Fractions,” this section develops the topic's definitions, questions,
  examples, and conceptual relationships for “Continued Fractions for Numbers.” It is indexed as part of Number Theory and
  connected to the source hierarchy and every explicit cross-reference detected in the book.
intuition: ''
objects:
- continued fraction
- partial 商
- best
- 多项式
- rational 函数
- golden ratio
- 数 φ
key_ideas: []
questions:
- 整数解是否存在？
- 素数如何分布？
- 局部信息能否决定整体解？
section: III.22 §2
book_page: 192
book_page_end: 193
pdf_page: 215
pdf_page_end: 216
author: Keith Ball
status: null
status_cn: null
status_en: null
level: 3
value: 2.45
color: '#facc15'
keywords:
- 数的连分数
- Continued Fractions for Numbers
- III.22 §2
- 欧几里得算法与连分数
- The Euclidean Algorithm and Continued Fractions
- continued fraction
- partial 商
- best
- 多项式
- rational 函数
- golden ratio
- 数 φ
source_synopsis_en: ''
outline: []
parent: concept-euclidean-algorithm
parent_article: concept-euclidean-algorithm
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: 17c6ac99ffdbf04ae55ddd8f870467c6054c4e4830c8bc4dd3f04aeea8b26768
source_character_count: 5713
content_path: cn/number-theory/section-concept-euclidean-algorithm-2-continued-fractions-for-numbers-24aa1ce.md
relations:
- target: concept-euclidean-algorithm
  type: belongs_to
  label: 归属
  note: “数的连分数”是“欧几里得算法与连分数”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: concept-number-fields
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“数的连分数”显式引用“数域（III.63）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 216
  count: 1
  evidence_en:
  - century and is closely related to the existence of units in quadratic number fields [III.63]. Continued Fractions for
    Functions
math_content_version: 0.5.0
source_catalog_id: section-concept-euclidean-algorithm-2-continued-fractions-for-numbers-24aa1ce
definition_count: 3
theory_statement_count: 2
formula_count: 35
concept_marker_count: 7
expanded_reference_count: 1
formula_confidence:
  high: 19
  low: 10
  medium: 6
---

# 数的连分数

> English: **Continued Fractions for Numbers**

## 概览

本节围绕“数的连分数”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“欧几里得算法与连分数”以及数论知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**数论**
- 原书位置：**III.22 §2**
- 书中页码：**192**
- PDF 页码：**215**
- 作者：**Keith Ball**
- 所属文章：**欧几里得算法与连分数** / Euclidean Algorithm and Continued Fractions

## 核心问题

- 整数解是否存在？
- 素数如何分布？
- 局部信息能否决定整体解？

## 直接联系

- **归属** → **欧几里得算法与连分数**：“数的连分数”是“欧几里得算法与连分数”之下的原文章节节点。
- **书内交叉引用** → **数域**：原书在“数的连分数”中显式指向“数域”（聚合 1 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# Continued Fractions for Numbers：完整数学理论卡

> English: **Continued Fractions for Numbers**

## 来源与覆盖

- **原书位置:** III.22 §2
- **数学分支:** number-theory
- **定义陈述:** 3
- **理论陈述:** 2
- **公式:** 35
- **概念标记:** 7
- **显式引用:** 1

## 严谨定义与定义性陈述

### D1. continued fraction

- **英文术语:** continued fraction
- **证据位置:** PDF p.215-216; confidence `high`

**中文结构化表述：** 当满足以下条件时，称该对象为“continued fraction”： the algorithm stops after k steps, then we can put these expressions together to get what is called the continued fraction for m/n : m n = q 1 +. q 2 + q 3 +... + 1 q k For example, 70 = 2 + 。

**原文严谨表述：**

> If the algorithm stops after k steps, then we can put these expressions together to get what is called the continued fraction for m/n : m n = q 1 +. q 2 + q 3 +... + 1 q k For example, 70 = 2 +.

### D2. partial 商

- **英文术语:** partial quotients
- **证据位置:** PDF p.215-216; confidence `medium`

**中文结构化表述：** “partial 商”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> The numbers 3, 7, 15, and so on, that appear in the fraction are called the partial quotients of π.

### D3. 数 φ

- **英文术语:** the number φ
- **证据位置:** PDF p.215-216; confidence `medium`

**中文结构化表述：** “数 φ”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> If we call the number φ, then φ - 1 is 1 /(1 + 1 /(1 +...)).


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. equation-or-identity · PDF p.215 · `high`

$$
/70 = 2.35714...
$$

- **原始转写:** `/70 = 2.35714...`
- **英文上下文:** from the ratio 165/70 = 2.35714... without refer-
- **转写说明:** clean mathematical typography

### F2. equation-or-identity · PDF p.215 · `high`

$$
1/0.35714... = 2.
$$

- **原始转写:** `1/0.35714... = 2.`
- **英文上下文:** 1/0.35714... = 2.8. Again we subtract offthe largest
- **转写说明:** clean mathematical typography

### F3. equation-or-identity · PDF p.215 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
/0.25 =
```

- **原始转写:** `/0.25 =`
- **英文上下文:** rocal of 0.8 is 1.25, so q3 = 1 and then, finally, 1/0.25 =
- **转写说明:** expression appears truncated

### F4. equation-or-identity · PDF p.215 · `high`

$$
\pi = 3.14159265...
$$

- **原始转写:** `π = 3.14159265...`
- **英文上下文:** is π = 3.14159265..., we start by subtracting 3, then
- **转写说明:** clean mathematical typography

### F5. mathematical-expression · PDF p.215 · `medium`

$$
/0.14159...
$$

- **原始转写:** `/0.14159...`
- **英文上下文:** take the reciprocal of what is left: 1/0.14159...
- **转写说明:** fragment, residual prose, or long multi-line expression

### F6. equation-or-identity · PDF p.215 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
\pi = 3 +
```

- **原始转写:** `π = 3 +`
- **英文上下文:**. (7) 7 + 15+
- **转写说明:** expression appears truncated

### F7. mathematical-expression · PDF p.215 · `high`

$$
1+...
$$

- **原始转写:** `1+...`
- **英文上下文:** 1+...
- **转写说明:** clean mathematical typography

### F8. equation-or-identity · PDF p.215 · `high`

$$
n= q_{1} + 1
$$

- **原始转写:** `n= q1 + 1`
- **英文上下文:** the ratio m/n. The equation (1) can be written n= q1 + r1 m F,
- **转写说明:** clean mathematical typography

### F9. equation-or-identity · PDF p.215 · `high`

$$
n= q_{1} + r^{1}
$$

- **原始转写:** `n= q1 + r1`
- **英文上下文:** of integers m and n could be encoded in a formula for the ratio m/n. The equation (1) can be written n= q1 + 1 m
- **转写说明:** clean mathematical typography

### F10. equation-or-identity · PDF p.215 · `high`

$$
3 + 1/7 = 22/
$$

- **原始转写:** `3 + 1/7 = 22/`
- **英文上下文:** 3 + 1/7 = 22/7; at the second level we get the approx-
- **转写说明:** clean mathematical typography

### F11. equation-or-identity · PDF p.215 · `high`

$$
+ 1/(7 + 1/15) = 333/
$$

- **原始转写:** `+ 1/(7 + 1/15) = 333/`
- **英文上下文:** imation 3 + 1/(7 + 1/15) = 333/106. The truncations
- **转写说明:** clean mathematical typography

### F12. equation-or-identity · PDF p.215 · `high`

$$
F = n/r_{1}
$$

- **原始转写:** `F = n/r1`
- **英文上下文:** where F = n/r1. Now equation (2) expresses F as
- **转写说明:** clean mathematical typography

### F13. equation-or-identity · PDF p.215 · `high`

$$
F = q_{2} +r^{2}
$$

- **原始转写:** `F = q2 +r2`
- **英文上下文:** F, where F = n/r1. Now equation (2) expresses F as. r1
- **转写说明:** clean mathematical typography

### F14. mathematical-expression · PDF p.215 · `medium`

$$
3, 22/7, 333/106, 355/113,....
$$

- **原始转写:** `3, 22/7, 333/106, 355/113,....`
- **英文上下文:** at different levels thus generate a sequence of rational approximations: the sequence for π begins Whatever positive real number x we start with, the sequence of continued-fraction approximations will
- **转写说明:** fragment, residual prose, or long multi-line expression

### F15. mathematical-expression · PDF p.215 · `high`

$$
r_{1}/r_{2}
$$

- **原始转写:** `r1/r2`
- **英文上下文:** sion for r1/r2 and so on. If the algorithm stops after
- **转写说明:** clean mathematical typography

### F16. definition · PDF p.215 · `high`

$$
n= q^{1} +q_{2} +_{q 3 +}... +_{1}
$$

- **原始转写:** `n= q1 +q2 +q3+... + 1`
- **英文上下文:** get what is called the continued fraction for m/n: m qk For example,
- **转写说明:** clean mathematical typography

### F17. equation-or-identity · PDF p.215 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
70 = 2 +
```

- **原始转写:** `70= 2 +`
- **英文上下文:** qk For example,. 2 +
- **转写说明:** expression appears truncated

### F18. mathematical-expression · PDF p.216 · `medium`

$$
x -p/q
$$

- **原始转写:** `x -p/q`
- **英文上下文:** x -p/q cannot be too large relative to the size of the
- **转写说明:** fragment, residual prose, or long multi-line expression

### F19. inequality · PDF p.216 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
\le 1
```

- **原始转写:** `⩽1`
- **英文上下文:** denominator q; specifically, it is always true that example, the exponential function [III.25] has the x -p infinite series
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F20. mathematical-expression · PDF p.216 · `low`

$$
x -p
$$

- **原始转写:** `x -p`
- **英文上下文:** example, the exponential function [III.25] has the ⩽1 infinite series q2.
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F21. mathematical-expression · PDF p.216 · `medium`

$$
(p -1/2)/q
$$

- **原始转写:** `(p -1/2)/q`
- **英文上下文:** can guarantee is that x lies between (p -1/2)/q and
- **转写说明:** fragment, residual prose, or long multi-line expression

### F22. mathematical-expression · PDF p.216 · `high`

$$
(p + 1/2)/q
$$

- **原始转写:** `(p + 1/2)/q`
- **英文上下文:** (p + 1/2)/q. So the error could be as large as 1/(2q),
- **转写说明:** clean mathematical typography

### F23. mathematical-expression · PDF p.216 · `medium`

$$
/(2q),
$$

- **原始转写:** `/(2q),`
- **英文上下文:** (p + 1/2)/q. So the error could be as large as 1/(2q),
- **转写说明:** fragment, residual prose, or long multi-line expression

### F24. mathematical-expression · PDF p.216 · `high`

$$
/(q^{2})
$$

- **原始转写:** `/(q2)`
- **英文上下文:** which is much bigger than 1/(q2) if q is a large integer.
- **转写说明:** clean mathematical typography

### F25. mathematical-expression · PDF p.216 · `medium`

$$
\pi \approx 355/
$$

- **原始转写:** `π ≈355/`
- **英文上下文:** For example, the approximation π ≈355/113 that we
- **转写说明:** fragment, residual prose, or long multi-line expression

### F26. mathematical-expression · PDF p.216 · `high`

$$
/(292 + 1/(1 +...)).
$$

- **原始转写:** `/(292 + 1/(1 +...)).`
- **英文上下文:** fraction much by ignoring the tail 1/(292 + 1/(1 +...)).
- **转写说明:** clean mathematical typography

### F27. mathematical-expression · PDF p.216 · `high`

$$
...^{1 +}
$$

- **原始转写:** `1+...`
- **英文上下文:** 1+...
- **转写说明:** clean mathematical typography

### F28. mathematical-expression · PDF p.216 · `high`

$$
/(1 + 1/(1 +...))
$$

- **原始转写:** `/(1 + 1/(1 +...))`
- **英文上下文:** number φ, then φ -1 is 1/(1 + 1/(1 +...)). The recip-
- **转写说明:** clean mathematical typography

### F29. equation-or-identity · PDF p.216 · `high`

$$
\phi -1= \phi,
$$

- **原始转写:** `φ -1= φ,`
- **英文上下文:** (9) for φ. Hence two whole numbers. The proof was found by Johann Lambert in the 1760s. He used the continued fraction to show that if x is a rational number (other than 0),
- **转写说明:** clean mathematical typography

### F30. equation-or-identity · PDF p.216 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
\phi ^{2} -\phi =
```

- **原始转写:** `φ2-φ =`
- **英文上下文:** which in turn implies that φ2-φ = 1. The roots of
- **转写说明:** expression appears truncated

### F31. equation-or-identity · PDF p.216 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
\pi /4 =
```

- **原始转写:** `π/4 =`
- **英文上下文:** then tan x is not. But tan π/4 = 1 (which certainly is
- **转写说明:** expression appears truncated

### F32. equation-or-identity · PDF p.216 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
5)/2 = 1.618 . . .
```

- **原始转写:** `5)/2 = 1.618...`
- **英文上下文:** √ then tan x is not. But tan π/4 = 1 (which certainly is this quadratic equation are (1 +
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F33. mathematical-expression · PDF p.216 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
(1 -
```

- **原始转写:** `(1 -`
- **英文上下文:** rational), so π/4 cannot be. 5)/2 = -0.618.... Since the number we are trying to find is positive, it is the first of these roots: the III.23
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F34. equation-or-identity · PDF p.216 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
5)/2 = -0.618 . . .
```

- **原始转写:** `5)/2 = -0.618...`
- **英文上下文:** 5)/2 = -0.618.... Since the number we are try-
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F35. equation-or-identity · PDF p.216 · `high`

$$
x^{2} -x -1 = 0,
$$

- **原始转写:** `x2-x -1 = 0,`
- **英文上下文:** the positive solution of the equation x2-x -1 = 0,
- **转写说明:** clean mathematical typography


## 定理、命题与理论陈述

### T1. 公式性陈述 · PDF p.215-216 · `medium`

**中文导读：** 这是“Continued Fractions for Numbers”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> During the 1500 years following Euclid, it was realized by mathematicians of the Indian and Arabic schools that the application of the Euclidean algorithm to a pair of integers m and n could be encoded in a formula for the ratio m/n.

### T2. 理论陈述 · PDF p.215-216 · `medium`

**中文导读：** 这是“Continued Fractions for Numbers”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Hence φ - 1 = φ, which in turn implies that φ 2 - φ = 1.


## 数学概念清单

- **continued fraction — continued fraction** · PDF p.215
- **partial 商 — partial quotients** · PDF p.215
- **best — best** · PDF p.216
- **多项式 — polynomial** · PDF p.216
- **rational 函数 — rational functions** · PDF p.216
- **golden ratio — golden ratio** · PDF p.216
- **数 φ — the number φ** · PDF p.215

## 展开的原书交叉引用

### R1. 数域 (III.63)

- **对应英文:** Number Fields
- **图谱节点:** `concept-number-fields`
- **出现次数:** 1
- **证据 PDF 页:** 216
> 原文在 PDF 第 216 页显式引用“数域（III.63）”。


## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
