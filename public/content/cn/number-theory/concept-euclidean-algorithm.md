---
id: concept-euclidean-algorithm
lang: cn
name: 欧几里得算法与连分数
name_other: Euclidean Algorithm and Continued Fractions
name_cn: 欧几里得算法与连分数
name_en: Euclidean Algorithm and Continued Fractions
kind: concept
kind_label: 数学概念
branch: number-theory
branch_name: 数论
summary: 用余数递推求最大公因数，并以连分数给出实数的最佳有理逼近。
summary_cn: 用余数递推求最大公因数，并以连分数给出实数的最佳有理逼近。
summary_en: Euclidean Algorithm and Continued Fractions is presented as a central concept associated with Number Theory. The
  knowledge card records its mathematical role, motivating questions, representative structure, and links to neighboring topics.
intuition: ''
objects:
- Keith Ball
- highest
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
section: III.22
book_page: 191
book_page_end: 193
pdf_page: 214
pdf_page_end: 216
author: Keith Ball
status: null
status_cn: null
status_en: null
level: 2
value: 3.2
color: '#facc15'
keywords:
- 欧几里得算法与连分数
- Euclidean Algorithm and Continued Fractions
- III.22
- 数论
- Number Theory
- Keith Ball
- highest
- continued fraction
- partial 商
- best
- 多项式
- rational 函数
- golden ratio
- 数 φ
source_synopsis_en: Euclidean Algorithm and Continued Fractions is presented as a central concept associated with Number Theory.
  The knowledge card records its mathematical role, motivating questions, representative structure, and links to neighboring
  topics.
outline:
- number: '1'
  title_en: The Euclidean Algorithm
  title_cn: 欧几里得算法
  pdf_page: 214
  book_page: 191
- number: '2'
  title_en: Continued Fractions for Numbers
  title_cn: 数的连分数
  pdf_page: 215
  book_page: 192
- number: '3'
  title_en: Continued Fractions for Functions
  title_cn: 函数的连分数
  pdf_page: 216
  book_page: 193
parent: null
parent_article: null
content_status: deep-source-theory-card
translation_quality: curated
source_kind: null
source_sha256: 18ae63cb2fe9e60f3d44acb5ea97bb508375f3051e46cb8e6d5ac5225e15def2
source_character_count: null
content_path: cn/number-theory/concept-euclidean-algorithm.md
relations:
- target: branch-number-theory
  type: belongs_to
  label: 归属
  note: 欧几里得算法与连分数在本图中主要归入数论。
  directed: true
  weight: 0.55
  hidden: true
  layer: curated
- target: concept-exp-log
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“欧几里得算法与连分数”显式引用“指数函数与对数函数（III.25）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 216
  count: 1
  evidence_en:
  - ics are most easily described using infinite sums. For example, the exponential function [III.25] has the infinite series
- target: result-fundamental-arithmetic
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“欧几里得算法与连分数”显式引用“算术基本定理（V.14）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 214
  count: 1
  evidence_en:
  - The Euclidean Algorithm the fundamental theorem of arithmetic [V.14], which states that every integer can be factored
    into
- target: concept-number-fields
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“欧几里得算法与连分数”显式引用“数域（III.63）”，聚合 1 次。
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
source_catalog_id: concept-euclidean-algorithm
definition_count: 4
theory_statement_count: 10
formula_count: 47
concept_marker_count: 9
expanded_reference_count: 3
formula_confidence:
  high: 29
  low: 11
  medium: 7
---

# 欧几里得算法与连分数

> English: **Euclidean Algorithm and Continued Fractions**

## 概览

用余数递推求最大公因数，并以连分数给出实数的最佳有理逼近。

## 知识地图坐标

- 类型：**数学概念**
- 分支：**数论**
- 原书位置：**III.22**
- 书中页码：**191**
- PDF 页码：**214**
- 作者：**Keith Ball**

## 核心问题

- 整数解是否存在？
- 素数如何分布？

## 原文章节结构

- **1 欧几里得算法** （PDF p.214）
- **2 数的连分数** （PDF p.215）
- **3 函数的连分数** （PDF p.216）

## 直接联系

- **归属** → **数论**：欧几里得算法与连分数在本图中主要归入数论。
- **书内交叉引用** → **指数函数与对数函数**：原书在“欧几里得算法与连分数”中显式指向“指数函数与对数函数”（聚合 1 次）。
- **书内交叉引用** → **算术基本定理**：原书在“欧几里得算法与连分数”中显式指向“算术基本定理”（聚合 1 次）。
- **书内交叉引用** → **数域**：原书在“欧几里得算法与连分数”中显式指向“数域”（聚合 1 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# 欧几里得算法与连分数：完整数学理论卡

> English: **The Euclidean Algorithm and Continued Fractions**

## 来源与覆盖

- **原书位置:** III.22
- **数学分支:** number-theory
- **定义陈述:** 4
- **理论陈述:** 10
- **公式:** 47
- **概念标记:** 9
- **显式引用:** 3

## 严谨定义与定义性陈述

### D1. highest

- **英文术语:** highest
- **证据位置:** PDF p.214-216; confidence `medium`

**中文结构化表述：** “highest”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> The usual proof depends upon what is known as the Euclidean algorithm, which constructs the highest common factor (h, say) of two numbers m and n.

### D2. continued fraction

- **英文术语:** continued fraction
- **证据位置:** PDF p.214-216; confidence `high`

**中文结构化表述：** 当满足以下条件时，称该对象为“continued fraction”： the algorithm stops after k steps, then we can put these expressions together to get what is called the continued fraction for m/n : m n = q 1 +. q 2 + q 3 +... + 1 q k For example, 70 = 2 + 。

**原文严谨表述：**

> If the algorithm stops after k steps, then we can put these expressions together to get what is called the continued fraction for m/n : m n = q 1 +. q 2 + q 3 +... + 1 q k For example, 70 = 2 +.

### D3. partial 商

- **英文术语:** partial quotients
- **证据位置:** PDF p.214-216; confidence `medium`

**中文结构化表述：** “partial 商”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> The numbers 3, 7, 15, and so on, that appear in the fraction are called the partial quotients of π.

### D4. 数 φ

- **英文术语:** the number φ
- **证据位置:** PDF p.214-216; confidence `medium`

**中文结构化表述：** “数 φ”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> If we call the number φ, then φ - 1 is 1 /(1 + 1 /(1 +...)).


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
/70 = 2.35714...
$$

- **原始转写:** `/70 = 2.35714...`
- **英文上下文:** from the ratio 165/70 = 2.35714... without refer-
- **转写说明:** clean mathematical typography

### F5. equation-or-identity · PDF p.215 · `high`

$$
1/0.35714... = 2.
$$

- **原始转写:** `1/0.35714... = 2.`
- **英文上下文:** 1/0.35714... = 2.8. Again we subtract offthe largest
- **转写说明:** clean mathematical typography

### F6. equation-or-identity · PDF p.215 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
/0.25 =
```

- **原始转写:** `/0.25 =`
- **英文上下文:** rocal of 0.8 is 1.25, so q3 = 1 and then, finally, 1/0.25 =
- **转写说明:** expression appears truncated

### F7. equation-or-identity · PDF p.215 · `high`

$$
5 = 25 -20 = 25 -(70 -2 \times 25) = 3 \times 25 -70.
$$

- **原始转写:** `5 = 25 -20 = 25 -(70 -2 × 25) = 3 × 25 -70.`
- **英文上下文:** 20 can be written as a combination of 70 and 25 we can write 5 in terms of 70 and 25: Continuing back up the algorithm we can express 25 in terms of 165 and 70 and conclude that
- **转写说明:** clean mathematical typography

### F8. equation-or-identity · PDF p.215 · `high`

$$
\pi = 3.14159265...
$$

- **原始转写:** `π = 3.14159265...`
- **英文上下文:** is π = 3.14159265..., we start by subtracting 3, then
- **转写说明:** clean mathematical typography

### F9. mathematical-expression · PDF p.215 · `medium`

$$
/0.14159...
$$

- **原始转写:** `/0.14159...`
- **英文上下文:** take the reciprocal of what is left: 1/0.14159...
- **转写说明:** fragment, residual prose, or long multi-line expression

### F10. equation-or-identity · PDF p.215 · `high`

$$
5 = 3 \times (165 -2 \times 70) -70 = 3 \times 165 -7 \times 70.
$$

- **原始转写:** `5 = 3 × (165 -2 × 70) -70 = 3 × 165 -7 × 70.`
- **英文上下文:** Continuing back up the algorithm we can express 25 in terms of 165 and 70 and conclude that This shows that 5 is the highest common factor of 165 and 70 because any factor of 165 and 70 would
- **转写说明:** clean mathematical typography

### F11. mathematical-expression · PDF p.215 · `medium`

$$
\times 165 -7 \times
$$

- **原始转写:** `× 165 -7 ×`
- **英文上下文:** automatically be a factor of 3 × 165 -7 × 70: that is, a
- **转写说明:** fragment, residual prose, or long multi-line expression

### F12. equation-or-identity · PDF p.215 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
\pi = 3 +
```

- **原始转写:** `π = 3 +`
- **英文上下文:**. (7) 7 + 15+
- **转写说明:** expression appears truncated

### F13. mathematical-expression · PDF p.215 · `high`

$$
1+...
$$

- **原始转写:** `1+...`
- **英文上下文:** 1+...
- **转写说明:** clean mathematical typography

### F14. equation-or-identity · PDF p.215 · `high`

$$
n= q_{1} + 1
$$

- **原始转写:** `n= q1 + 1`
- **英文上下文:** the ratio m/n. The equation (1) can be written n= q1 + r1 m F,
- **转写说明:** clean mathematical typography

### F15. equation-or-identity · PDF p.215 · `high`

$$
n= q_{1} + r^{1}
$$

- **原始转写:** `n= q1 + r1`
- **英文上下文:** of integers m and n could be encoded in a formula for the ratio m/n. The equation (1) can be written n= q1 + 1 m
- **转写说明:** clean mathematical typography

### F16. equation-or-identity · PDF p.215 · `high`

$$
3 + 1/7 = 22/
$$

- **原始转写:** `3 + 1/7 = 22/`
- **英文上下文:** 3 + 1/7 = 22/7; at the second level we get the approx-
- **转写说明:** clean mathematical typography

### F17. equation-or-identity · PDF p.215 · `high`

$$
+ 1/(7 + 1/15) = 333/
$$

- **原始转写:** `+ 1/(7 + 1/15) = 333/`
- **英文上下文:** imation 3 + 1/(7 + 1/15) = 333/106. The truncations
- **转写说明:** clean mathematical typography

### F18. equation-or-identity · PDF p.215 · `high`

$$
F = n/r_{1}
$$

- **原始转写:** `F = n/r1`
- **英文上下文:** where F = n/r1. Now equation (2) expresses F as
- **转写说明:** clean mathematical typography

### F19. equation-or-identity · PDF p.215 · `high`

$$
F = q_{2} +r^{2}
$$

- **原始转写:** `F = q2 +r2`
- **英文上下文:** F, where F = n/r1. Now equation (2) expresses F as. r1
- **转写说明:** clean mathematical typography

### F20. mathematical-expression · PDF p.215 · `medium`

$$
3, 22/7, 333/106, 355/113,....
$$

- **原始转写:** `3, 22/7, 333/106, 355/113,....`
- **英文上下文:** at different levels thus generate a sequence of rational approximations: the sequence for π begins Whatever positive real number x we start with, the sequence of continued-fraction approximations will
- **转写说明:** fragment, residual prose, or long multi-line expression

### F21. mathematical-expression · PDF p.215 · `high`

$$
r_{1}/r_{2}
$$

- **原始转写:** `r1/r2`
- **英文上下文:** sion for r1/r2 and so on. If the algorithm stops after
- **转写说明:** clean mathematical typography

### F22. definition · PDF p.215 · `high`

$$
n= q^{1} +q_{2} +_{q 3 +}... +_{1}
$$

- **原始转写:** `n= q1 +q2 +q3+... + 1`
- **英文上下文:** get what is called the continued fraction for m/n: m qk For example,
- **转写说明:** clean mathematical typography

### F23. equation-or-identity · PDF p.215 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
70 = 2 +
```

- **原始转写:** `70= 2 +`
- **英文上下文:** qk For example,. 2 +
- **转写说明:** expression appears truncated

### F24. mathematical-expression · PDF p.216 · `medium`

$$
x -p/q
$$

- **原始转写:** `x -p/q`
- **英文上下文:** x -p/q cannot be too large relative to the size of the
- **转写说明:** fragment, residual prose, or long multi-line expression

### F25. inequality · PDF p.216 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
\le 1
```

- **原始转写:** `⩽1`
- **英文上下文:** denominator q; specifically, it is always true that example, the exponential function [III.25] has the x -p infinite series
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F26. mathematical-expression · PDF p.216 · `low`

$$
x -p
$$

- **原始转写:** `x -p`
- **英文上下文:** example, the exponential function [III.25] has the ⩽1 infinite series q2.
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F27. mathematical-expression · PDF p.216 · `high`

$$
2 + \cdot \cdot \cdot + x^{n}
$$

- **原始转写:** `2+ · · · + xn`
- **英文上下文:** Continued Fractions for Functions ex= 1 + x +x2 n!+ · · ·. x
- **转写说明:** clean mathematical typography

### F28. equation-or-identity · PDF p.216 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
=^{x} 1 + x +x^{2}
```

- **原始转写:** `x= 1 + x +x2`
- **英文上下文:** stood. They present a major challenge to mathematics. Continued Fractions for Functions 2+ · · · + xn n!+ · · ·.
- **转写说明:** clean mathematical typography

### F29. mathematical-expression · PDF p.216 · `high`

$$
n!+ \cdot \cdot \cdot.
$$

- **原始转写:** `n!+ · · ·.`
- **英文上下文:** ex= 1 + x +x2 2+ · · · + xn x,
- **转写说明:** clean mathematical typography

### F30. mathematical-expression · PDF p.216 · `medium`

$$
(p -1/2)/q
$$

- **原始转写:** `(p -1/2)/q`
- **英文上下文:** can guarantee is that x lies between (p -1/2)/q and
- **转写说明:** fragment, residual prose, or long multi-line expression

### F31. mathematical-expression · PDF p.216 · `high`

$$
(p + 1/2)/q
$$

- **原始转写:** `(p + 1/2)/q`
- **英文上下文:** (p + 1/2)/q. So the error could be as large as 1/(2q),
- **转写说明:** clean mathematical typography

### F32. mathematical-expression · PDF p.216 · `medium`

$$
/(2q),
$$

- **原始转写:** `/(2q),`
- **英文上下文:** (p + 1/2)/q. So the error could be as large as 1/(2q),
- **转写说明:** fragment, residual prose, or long multi-line expression

### F33. mathematical-expression · PDF p.216 · `high`

$$
/(q^{2})
$$

- **原始转写:** `/(q2)`
- **英文上下文:** which is much bigger than 1/(q2) if q is a large integer.
- **转写说明:** clean mathematical typography

### F34. mathematical-expression · PDF p.216 · `high`

$$
...^{5 -}
$$

- **原始转写:** `5-...`
- **英文上下文:** 5-...
- **转写说明:** clean mathematical typography

### F35. mathematical-expression · PDF p.216 · `medium`

$$
\pi \approx 355/
$$

- **原始转写:** `π ≈355/`
- **英文上下文:** For example, the approximation π ≈355/113 that we
- **转写说明:** fragment, residual prose, or long multi-line expression

### F36. mathematical-expression · PDF p.216 · `high`

$$
/(292 + 1/(1 +...)).
$$

- **原始转写:** `/(292 + 1/(1 +...)).`
- **英文上下文:** fraction much by ignoring the tail 1/(292 + 1/(1 +...)).
- **转写说明:** clean mathematical typography

### F37. mathematical-expression · PDF p.216 · `high`

$$
...^{1 +}
$$

- **原始转写:** `1+...`
- **英文上下文:** 1+...
- **转写说明:** clean mathematical typography

### F38. mathematical-expression · PDF p.216 · `high`

$$
3 -x^{2}.
$$

- **原始转写:** `3 -x2.`
- **英文上下文:** 3x x tan x ≈ 1 -x2/3=
- **转写说明:** clean mathematical typography

### F39. equation-or-identity · PDF p.216 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
x \approx 1 -x^{2}/3=
```

- **原始转写:** `x ≈1 -x2/3=`
- **英文上下文:** x 3 -x2. The Euler and Navier-Stokes Equations
- **转写说明:** expression appears truncated

### F40. mathematical-expression · PDF p.216 · `high`

$$
/(1 + 1/(1 +...))
$$

- **原始转写:** `/(1 + 1/(1 +...))`
- **英文上下文:** number φ, then φ -1 is 1/(1 + 1/(1 +...)). The recip-
- **转写说明:** clean mathematical typography

### F41. equation-or-identity · PDF p.216 · `high`

$$
\phi -1= \phi,
$$

- **原始转写:** `φ -1= φ,`
- **英文上下文:** (9) for φ. Hence two whole numbers. The proof was found by Johann Lambert in the 1760s. He used the continued fraction to show that if x is a rational number (other than 0),
- **转写说明:** clean mathematical typography

### F42. equation-or-identity · PDF p.216 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
\phi ^{2} -\phi =
```

- **原始转写:** `φ2-φ =`
- **英文上下文:** which in turn implies that φ2-φ = 1. The roots of
- **转写说明:** expression appears truncated

### F43. equation-or-identity · PDF p.216 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
\pi /4 =
```

- **原始转写:** `π/4 =`
- **英文上下文:** then tan x is not. But tan π/4 = 1 (which certainly is
- **转写说明:** expression appears truncated

### F44. equation-or-identity · PDF p.216 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
5)/2 = 1.618 . . .
```

- **原始转写:** `5)/2 = 1.618...`
- **英文上下文:** √ then tan x is not. But tan π/4 = 1 (which certainly is this quadratic equation are (1 +
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F45. mathematical-expression · PDF p.216 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
(1 -
```

- **原始转写:** `(1 -`
- **英文上下文:** rational), so π/4 cannot be. 5)/2 = -0.618.... Since the number we are trying to find is positive, it is the first of these roots: the III.23
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F46. equation-or-identity · PDF p.216 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
5)/2 = -0.618 . . .
```

- **原始转写:** `5)/2 = -0.618...`
- **英文上下文:** 5)/2 = -0.618.... Since the number we are try-
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F47. equation-or-identity · PDF p.216 · `high`

$$
x^{2} -x -1 = 0,
$$

- **原始转写:** `x2-x -1 = 0,`
- **英文上下文:** the positive solution of the equation x2-x -1 = 0,
- **转写说明:** clean mathematical typography


## 定理、命题与理论陈述

### T1. 定理 · PDF p.214-216 · `high`

**中文导读：** 这是“欧几里得算法与连分数”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Continued Fractions Keith Ball The Euclidean Algorithm the fundamental theorem of arithmetic [V.14], which states that every integer can be factored into primes in a unique way, has been known since antiquity.

### T2. 理论陈述 · PDF p.214-216 · `medium`

**中文导读：** 这是“欧几里得算法与连分数”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> In doing so, it shows that h can be written in the form am + bn for some pair of integers a, b (not necessarily positive).

### T3. 理论陈述 · PDF p.214-216 · `medium`

**中文导读：** 这是“欧几里得算法与连分数”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> (6) The process guarantees that the last nonzero remainder, 5 in this case, is the highest common factor of m and n.

### T4. 理论陈述 · PDF p.214-216 · `medium`

**中文导读：** 这是“欧几里得算法与连分数”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> On the one hand, the last line shows that 5 is a factor of the previous remainder 20.

### T5. 理论陈述 · PDF p.214-216 · `medium`

**中文导读：** 这是“欧几里得算法与连分数”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Now the last-butone line shows that 5 is also a factor of the remainder 25 that occurred one step earlier, because 25 is expressed as a combination of 20 and 5.

### T6. 理论陈述 · PDF p.214-216 · `medium`

**中文导读：** 这是“欧几里得算法与连分数”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> On the other hand, the last-but-one line shows that 5 can be written as a combination of 25 and 20 with integer coefficients.

### T7. 理论陈述 · PDF p.214-216 · `medium`

**中文导读：** 这是“欧几里得算法与连分数”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Since the previous line shows that 20 can be written as a combination of 70 and 25 we can write 5 in terms of 70 and 25: 5 = 25 - 20 = 25 - (70 - 2 × 25) = 3 × 25 - 70.

### T8. 理论陈述 · PDF p.214-216 · `medium`

**中文导读：** 这是“欧几里得算法与连分数”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> This shows that 5 is the highest common factor of 165 and 70 because any factor of 165 and 70 would automatically be a factor of 3 × 165 - 7 × 70: that is, a factor of 5.

### T9. 公式性陈述 · PDF p.214-216 · `medium`

**中文导读：** 这是“欧几里得算法与连分数”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Continued Fractions for Numbers During the 1500 years following Euclid, it was realized by mathematicians of the Indian and Arabic schools that the application of the Euclidean algorithm to a pair of integers m and n could be encoded in a formula for the ratio m/n.

### T10. 理论陈述 · PDF p.214-216 · `medium`

**中文导读：** 这是“欧几里得算法与连分数”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Hence φ - 1 = φ, which in turn implies that φ 2 - φ = 1.


## 数学概念清单

- **Keith Ball — Keith Ball** · PDF p.214
- **highest — highest** · PDF p.215
- **continued fraction — continued fraction** · PDF p.215
- **partial 商 — partial quotients** · PDF p.215
- **best — best** · PDF p.216
- **多项式 — polynomial** · PDF p.216
- **rational 函数 — rational functions** · PDF p.216
- **golden ratio — golden ratio** · PDF p.216
- **数 φ — the number φ** · PDF p.214

## 展开的原书交叉引用

### R1. 指数函数与对数函数 (III.25)

- **对应英文:** The Exponential and Logarithmic Functions
- **图谱节点:** `concept-exp-log`
- **出现次数:** 1
- **证据 PDF 页:** 216
> 原文在 PDF 第 216 页显式引用“指数函数与对数函数（III.25）”。

### R2. 数域 (III.63)

- **对应英文:** Number Fields
- **图谱节点:** `concept-number-fields`
- **出现次数:** 1
- **证据 PDF 页:** 216
> 原文在 PDF 第 216 页显式引用“数域（III.63）”。

### R3. 算术基本定理 (V.14)

- **对应英文:** The Fundamental Theorem of Arithmetic
- **图谱节点:** `result-fundamental-arithmetic`
- **出现次数:** 1
- **证据 PDF 页:** 214
> 原文在 PDF 第 214 页显式引用“算术基本定理（V.14）”。


## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
