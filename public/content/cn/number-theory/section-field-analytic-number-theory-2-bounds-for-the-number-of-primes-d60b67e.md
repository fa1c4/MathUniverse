---
id: section-field-analytic-number-theory-2-bounds-for-the-number-of-primes-d60b67e
lang: cn
name: 素数个数的界
name_other: Bounds for the Number of Primes
name_cn: 素数个数的界
name_en: Bounds for the Number of Primes
kind: section
kind_label: 原文章节
branch: number-theory
branch_name: 数论
summary: 本节围绕“素数个数的界”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“解析数论”以及数论知识体系中的位置。
summary_cn: 本节围绕“素数个数的界”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“解析数论”以及数论知识体系中的位置。
summary_en: Within “Analytic Number Theory,” this section develops the topic's definitions, questions, examples, and conceptual
  relationships for “Bounds for the Number of Primes.” It is indexed as part of Number Theory and connected to the source
  hierarchy and every explicit cross-reference detected in the book.
intuition: ''
objects:
- 所有
- absolutely convergent
- its
- inclusion
- exclusion 原理
- 能够
- 会非
key_ideas: []
questions:
- 整数解是否存在？
- 素数如何分布？
- 局部信息能否决定整体解？
section: IV.2 §2
book_page: 333
book_page_end: 336
pdf_page: 356
pdf_page_end: 359
author: Andrew Granville
status: null
status_cn: null
status_en: null
level: 3
value: 2.45
color: '#facc15'
keywords:
- 素数个数的界
- Bounds for the Number of Primes
- IV.2 §2
- 解析数论
- Analytic Number Theory
- 所有
- absolutely convergent
- its
- inclusion
- exclusion 原理
- 能够
- 会非
source_synopsis_en: ''
outline: []
parent: field-analytic-number-theory
parent_article: field-analytic-number-theory
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: ce7b63748703f5374bfc4ddf917e6f1bee18dfa5dbdacab33de79505f22fc16d
source_character_count: 13469
content_path: cn/number-theory/section-field-analytic-number-theory-2-bounds-for-the-number-of-primes-d60b67e.md
relations:
- target: field-analytic-number-theory
  type: belongs_to
  label: 归属
  note: “素数个数的界”是“解析数论”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: section-concept-probability-distributions-4-random-variables-mean-and-variance-b470cd0
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“素数个数的界”显式引用“Random Variables, Mean, and Variance（III.71 §4）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 358
  count: 1
  evidence_en:
  - let X 3 , X 4 , . . . be an infinite sequence of random variables [III.71 §4] taking the values 0 or 1, and let the variable
    X n equal 1 with probability 1 / log n (so that
- target: section-concept-probability-distributions-5-the-normal-distribution-and-the-central-limit-th-f28336a
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“素数个数的界”显式引用“The Normal Distribution and the Central Limit Theorem（III.71 §5）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 359
  count: 1
  evidence_en:
  - '[III.71 §5] one can prove that, with probability 1, there are'
math_content_version: 0.5.0
source_catalog_id: section-field-analytic-number-theory-2-bounds-for-the-number-of-primes-d60b67e
definition_count: 2
theory_statement_count: 14
formula_count: 50
concept_marker_count: 7
expanded_reference_count: 2
formula_confidence:
  high: 29
  medium: 4
  low: 17
---

# 素数个数的界

> English: **Bounds for the Number of Primes**

## 概览

本节围绕“素数个数的界”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“解析数论”以及数论知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**数论**
- 原书位置：**IV.2 §2**
- 书中页码：**333**
- PDF 页码：**356**
- 作者：**Andrew Granville**
- 所属文章：**解析数论** / Analytic Number Theory

## 核心问题

- 整数解是否存在？
- 素数如何分布？
- 局部信息能否决定整体解？

## 直接联系

- **归属** → **解析数论**：“素数个数的界”是“解析数论”之下的原文章节节点。
- **书内交叉引用** → **随机变量、均值与方差**：原书在“素数个数的界”中显式指向“随机变量、均值与方差”（聚合 1 次）。
- **书内交叉引用** → **正态分布与中心极限定理**：原书在“素数个数的界”中显式指向“正态分布与中心极限定理”（聚合 1 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# Bounds for the Number of Primes：完整数学理论卡

> English: **Bounds for the Number of Primes**

## 来源与覆盖

- **原书位置:** IV.2 §2
- **数学分支:** number-theory
- **定义陈述:** 2
- **理论陈述:** 14
- **公式:** 50
- **概念标记:** 7
- **显式引用:** 2

## 严谨定义与定义性陈述

### D1. 所有

- **英文术语:** all
- **证据位置:** PDF p.356-359; confidence `medium`

**中文结构化表述：** “所有”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> After deleting every second integer up to x other than 2 (which we call “sieving by 2”) one is left with roughly half the integers up to x; after sieving by 3, one is left with roughly two thirds of those that had remained; continuing like this we expect to have about 1 - 1 x (4) p p ⩽ y integers left by the time we have sieved with all the primes up to y.

### D2. Definition 2

- **英文术语:** Definition 2
- **证据位置:** PDF p.356-359; confidence `medium`

**中文结构化表述：** 的充要条件为：it is true with probability 1 for his random sequences。

**原文严谨表述：**

> Cramér’s suggestion was that any statement about the distribution of 1s in the sequence that represents the primes will be true if and only if it is true with probability 1 for his random sequences.


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. mathematical-expression · PDF p.356 · `high`

$$
\cdot \cdot \cdot _{2} p^{a k}
$$

- **原始转写:** `2· · · pak`
- **英文上下文:** and p1p2 · · · pk+1, and hence their difference, 1, which is impossible. 1pa2 :
- **转写说明:** clean mathematical typography

### F2. inequality · PDF p.356 · `high`

$$
n\ge 1
$$

- **原始转写:** `n⩾1`
- **英文上下文:** \sum ns 2· · · pak
- **转写说明:** clean mathematical typography

### F3. mathematical-expression · PDF p.356 · `high`

$$
(p_{2}^{a 1} \cdot \cdot \cdot p\frac{a}{k}^{k})^{s}
$$

- **原始转写:** `(pa12· · · pkak)s`
- **英文上下文:** n⩾1 \sum a1,a2,...,ak⩾0
- **转写说明:** clean mathematical typography

### F4. inequality · PDF p.356 · `high`

$$
a_{1},a_{2},...,a_{k}\ge 0
$$

- **原始转写:** `a1,a2,...,ak⩾0`
- **英文上下文:** 1pa2 k)s \sum
- **转写说明:** clean mathematical typography

### F5. mathematical-expression · PDF p.356 · `medium`

$$
\cdot \cdot \cdot
$$

- **原始转写:** `· · ·`
- **英文上下文:** \sum (pa1 (pa2
- **转写说明:** fragment, residual prose, or long multi-line expression

### F6. mathematical-expression · PDF p.356 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
(p^{a 1}
```

- **原始转写:** `(pa1`
- **英文上下文:** \sum · · · (pa2 (pak
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F7. mathematical-expression · PDF p.356 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
(p^{a k}
```

- **原始转写:** `(pak`
- **英文上下文:** (pa1 (pa2 1)s 2)s
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F8. mathematical-expression · PDF p.356 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
(p^{a 2}
```

- **原始转写:** `(pa2`
- **英文上下文:** · · · (pa1 (pak 1)s
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F9. mathematical-expression · PDF p.356 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
)_{2}^{s}
```

- **原始转写:** `2)s`
- **英文上下文:** (pak 1)s k)s a1⩾0
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F10. mathematical-expression · PDF p.356 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
)_{1}^{s}
```

- **原始转写:** `1)s`
- **英文上下文:** (pa2 (pak 2)s k)s
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F11. mathematical-expression · PDF p.356 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
)_{k}^{s}
```

- **原始转写:** `k)s`
- **英文上下文:** 1)s 2)s a1⩾0 a2⩾0
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F12. inequality · PDF p.356 · `high`

$$
a_{1}\ge 0
$$

- **原始转写:** `a1⩾0`
- **英文上下文:** 2)s k)s a2⩾0 ak⩾0
- **转写说明:** clean mathematical typography

### F13. inequality · PDF p.356 · `high`

$$
a_{2}\ge 0
$$

- **原始转写:** `a2⩾0`
- **英文上下文:** k)s a1⩾0 ak⩾0 -1
- **转写说明:** clean mathematical typography

### F14. inequality · PDF p.356 · `high`

$$
a_{k}\ge 0
$$

- **原始转写:** `ak⩾0`
- **英文上下文:** a1⩾0 a2⩾0 -1 k
- **转写说明:** clean mathematical typography

### F15. equation-or-identity · PDF p.356 · `high`

$$
j=1
$$

- **原始转写:** `j=1`
- **英文上下文:**. pjs > 1)
- **转写说明:** clean mathematical typography

### F16. inequality · PDF p.356 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
\int^{n + 1}\frac{N}{n}\frac{-}{=}\frac{1}{1}(1/n) \ge
```

- **原始转写:** `n+1Nn=-11(1/n) ⩾`
- **英文上下文:** > 1) 1(1/t) dt = log N n-s
- **转写说明:** clean mathematical typography

### F17. inequality · PDF p.356 · `high`

$$
(1/n) \ge
$$

- **原始转写:** `(1/n) ⩾`
- **英文上下文:** why the left-hand side is infinite when s = 1, note that infinitely many primes. Their beautiful proof by contradiction goes as follows. Suppose that there are only ing, and therefore
- **转写说明:** clean mathematical typography

### F18. equation-or-identity · PDF p.356 · `high`

$$
(_{1}1/t) dt = \log N
$$

- **原始转写:** `1(1/t) dt = log N`
- **英文上下文:** N-1 n=1(1/n) ⩾ n-s -1
- **转写说明:** clean mathematical typography

### F19. mathematical-expression · PDF p.356 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
\infty as N \to \infty .)
```

- **原始转写:** `∞as N →∞.)`
- **英文上下文:** ing, and therefore finitely many primes, say k of them, which we will denote by p1, p2,..., pk. What are the prime factors of During the proof above, we gave a formula for
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F20. mathematical-expression · PDF p.356 · `high`

$$
n^{- s}
$$

- **原始转写:** `n-s`
- **英文上下文:** n=1(1/n) ⩾ 1(1/t) dt = log N -1 \sum
- **转写说明:** clean mathematical typography

### F21. mathematical-expression · PDF p.356 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
p_{1}p_{2} \cdot \cdot \cdot p_{k} +
```

- **原始转写:** `p1p2 · · · pk +`
- **英文上下文:** p1p2 · · · pk + 1? Since this number is greater than 1 it
- **转写说明:** expression appears truncated

### F22. mathematical-expression · PDF p.356 · `high`

$$
p_{1}p_{2} \cdot \cdot \cdot p_{k}
$$

- **原始转写:** `p1p2 · · · pk`
- **英文上下文:** pj for some j (since all primes are contained among it in the obvious way without that assumption: and p1p2 · · · pk+1, and hence their difference, 1, which is impossible.
- **转写说明:** clean mathematical typography

### F23. inequality · PDF p.356 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
n_{n \ge 1}s =
```

- **原始转写:** `n⩾1ns =`
- **英文上下文:**. (1) n a positive integer
- **转写说明:** expression appears truncated

### F24. inequality · PDF p.357 · `high`

$$
p\le y
$$

- **原始转写:** `p⩽y`
- **英文上下文:** (4) p integers left by the time we have sieved with all the primes up to y. Once y = √x the undeleted integers
- **转写说明:** clean mathematical typography

### F25. equation-or-identity · PDF p.357 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
y = \sqrt{}x
```

- **原始转写:** `y = √x`
- **英文上下文:** primes up to y. Once y = √x the undeleted integers
- **转写说明:** clean mathematical typography

### F26. mathematical-expression · PDF p.357 · `medium`

$$
s -1,
$$

- **原始转写:** `s -1,`
- **英文上下文:** ∞ dt ts = so it diverges as s →1+. We deduce that
- **转写说明:** fragment, residual prose, or long multi-line expression

### F27. equation-or-identity · PDF p.357 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
ts =
```

- **原始转写:** `ts =`
- **英文上下文:** dt s -1, so it diverges as s →1+. We deduce that
- **转写说明:** expression appears truncated

### F28. equation-or-identity · PDF p.357 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
x when y = \sqrt{}x
```

- **原始转写:** `x when y = √x`
- **英文上下文:** has a prime factor no bigger than its square root. So, is (4) a good approximation for the number of primes up To answer this question, we need to be more precise (2)
- **转写说明:** clean mathematical typography

### F29. mathematical-expression · PDF p.357 · `high`

$$
s \to 1^{+}
$$

- **原始转写:** `s →1+`
- **英文上下文:** so it diverges as s →1+. We deduce that
- **转写说明:** clean mathematical typography

### F30. equation-or-identity · PDF p.357 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
= 0.
```

- **原始转写:** `= 0.`
- **英文上下文:** 1 -1 p p prime
- **转写说明:** clean mathematical typography

### F31. equation-or-identity · PDF p.357 · `high`

$$
p= \infty.
$$

- **原始转写:** `p= ∞.`
- **英文上下文:** then find that \sum p prime So how numerous are the primes? One way to get an
- **转写说明:** clean mathematical typography

### F32. inequality · PDF p.357 · `high`

$$
1_{n \ge 1}/n^{2}
$$

- **原始转写:** `n⩾11/n2`
- **英文上下文:** n⩾11/n2 converges, so the primes are, in this sense,
- **转写说明:** clean mathematical typography

### F33. mathematical-expression · PDF p.357 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
y \approx \sqrt{}x
```

- **原始转写:** `y ≈√x`
- **英文上下文:** y ≈√x. Thus it is not clear whether (4) can be used
- **转写说明:** clean mathematical typography

### F34. inequality · PDF p.357 · `high`

$$
1_{n \ge 1}/n^{s}
$$

- **原始转写:** `n⩾11/ns`
- **英文上下文:** more numerous than the squares. This argument works if we replace the power 2 by any s > 1, since then, as we have just observed, the sum 1/(s -1) and in particular converges. In fact, since
- **转写说明:** clean mathematical typography

### F35. mathematical-expression · PDF p.357 · `medium`

$$
1/(s -1)
$$

- **原始转写:** `1/(s -1)`
- **英文上下文:** 1/(s -1) and in particular converges. In fact, since
- **转写说明:** fragment, residual prose, or long multi-line expression

### F36. inequality · PDF p.357 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
1_{n \ge 1}/n(
```

- **原始转写:** `n⩾11/n(`
- **英文上下文:** n⩾11/n(log n)2 converges, we see that the primes
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F37. inequality · PDF p.357 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
n)^{2} : n \ge 1}
```

- **原始转写:** `n)2: n ⩾1}`
- **英文上下文:** bers {n(log n)2: n ⩾1}, and hence there are infinitely
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F38. mathematical-expression · PDF p.357 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
x)^{2}.
```

- **原始转写:** `x)2.`
- **英文上下文:** than or equal to x is at least x/(log x)2.
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F39. inequality · PDF p.357 · `high`

$$
(_{p \le y}1 -1/p)
$$

- **原始转写:** `p⩽y(1 -1/p)`
- **英文上下文:** expression in (4). Now, by (2), we know that as y gets larger and larger the product fore, for any small positive number ε we can find a
- **转写说明:** clean mathematical typography

### F40. inequality · PDF p.357 · `high`

$$
(_{p \le y}1 -1/p) < \varepsilon /
$$

- **原始转写:** `p⩽y(1 -1/p) < ε/`
- **英文上下文:** the product fore, for any small positive number ε we can find a y such that this product is at least 1/2, the product is at least 1/2k.
- **转写说明:** clean mathematical typography

### F41. mathematical-expression · PDF p.357 · `high`

$$
/2^{k}.
$$

- **原始转写:** `/2k.`
- **英文上下文:** this product is at least 1/2, the product is at least 1/2k.
- **转写说明:** clean mathematical typography

### F42. inequality · PDF p.357 · `high`

$$
x \ge 2^{2 k}
$$

- **原始转写:** `x ⩾22k`
- **英文上下文:** Hence, for any x ⩾22kour error term, 2k, is no bigger
- **转写说明:** clean mathematical typography

### F43. mathematical-expression · PDF p.358 · `medium`

$$
t-\pi (x)
$$

- **原始转写:** `t-π(x)`
- **英文上下文:** x dt π(x) = #{primes ⩽x} 5 761 455
- **转写说明:** fragment, residual prose, or long multi-line expression

### F44. inequality · PDF p.358 · `high`

$$
\pi (x) = \#{\text{primes} \le x}
$$

- **原始转写:** `π(x) = #{primes ⩽x}`
- **英文上下文:** dt log t-π(x) 5 761 455 50 847 534
- **转写说明:** clean mathematical typography

### F45. mathematical-expression · PDF p.358 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
\sqrt{}x.
```

- **原始转写:** `√x.`
- **英文上下文:** central one it appears that the difference is something this assumption is false. This is one of the main reasons that it is hard to estimate the number of primes In the 1930s, Harald Cramér, the great probabil-
- **转写说明:** clean mathematical typography

### F46. equation-or-identity · PDF p.358 · `high`

$$
n_{n = 2}\approx
$$

- **原始转写:** `n=2 n≈`
- **英文上下文:** dt log t. ing about Xm itself. Cramér’s suggestion was that any Let us compare this prediction (rounded to the nearest
- **转写说明:** clean mathematical typography

### F47. mathematical-expression · PDF p.359 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
x \log x)
```

- **原始转写:** `x log x)`
- **英文上下文:** dt log t+ O(1s among the first x terms in our sequence. The model tells us that the same should be true of the sequence
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F48. mathematical-expression · PDF p.359 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
t+ O(
```

- **原始转写:** `t+ O(`
- **英文上下文:** √ dt x log x) 1s among the first x terms in our sequence. The model
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F49. mathematical-expression · PDF p.359 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
x \log x),
```

- **原始转写:** `x log x),`
- **英文上下文:** dt log t+ O(#{primes up to x} = just as the table suggests.
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F50. equation-or-identity · PDF p.359 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
x} =
```

- **原始转写:** `x} =`
- **英文上下文:** log t+ O(x log x), just as the table suggests. The Gauss-Cramér model provides a beautiful way
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters


## 定理、命题与理论陈述

### T1. 理论陈述 · PDF p.356-359 · `medium`

**中文导读：** 这是“Bounds for the Number of Primes”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Many people dislike this proof, since it does not actually exhibit infinitely many primes: it merely shows that there cannot be finitely many.

### T2. 定理 · PDF p.356-359 · `high`

**中文导读：** 这是“Bounds for the Number of Primes”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> As we have mentioned, the fundamental theorem of arithmetic implies that there is a one-to-one correspondence between the set of all integers and the set of products of the primes, which, if 2 · · · p a k those are the only primes, is the set {p a 1 1 p a 2 : k a 1, a 2,..., a k ⩾ 0}.

### T3. 理论陈述 · PDF p.356-359 · `medium`

**中文导读：** 这是“Bounds for the Number of Primes”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> But, as Euler observed, this implies that a sum involving the elements of the first set should equal the analogous sum involving the elements of the second set: ∑ n s n ⩾ 1 n a positive integer ∑ = 2 · · · p a k (p a 1 1 p a 2 k) s a 1,a 2,...,a k ⩾ 0 ∑ ∑ ∑ · · · = (p a 1 (p a 2 (p a k 1) s 2) s k) s a 1 ⩾ 0 a 2 ⩾ 0 a k ⩾ 0 - 1 k 1 -. = p j s j = 1 The last equality holds because each sum in the secondlast line is the sum of a geometric progression.

### T4. 公式性陈述 · PDF p.356-359 · `medium`

**中文导读：** 这是“Bounds for the Number of Primes”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> (To see why the left-hand side is infinite when s = 1, note that n + 1 (1 /n) ⩾ (1 /t) d t since the function 1 /t is decreasn N N - 1 ing, and therefore n = 1 (1 /n) ⩾ 1 (1 /t) d t = log N which tends to ∞ as N →∞.) n - s During the proof above, we gave a formula for under the false assumption that there are only finitely many primes.

### T5. 公式性陈述 · PDF p.356-359 · `medium`

**中文导读：** 这是“Bounds for the Number of Primes”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> (1) n s = p s p prime n ⩾ 1 n a positive integer Now, however, we need to be a little careful about whether the two sides of the formula converge.

### T6. 公式性陈述 · PDF p.356-359 · `medium`

**中文导读：** 这是“Bounds for the Number of Primes”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> It is safe to write down such a formula when both sides are absolutely convergent, and this is true when s > 1.

### T7. 公式性陈述 · PDF p.356-359 · `medium`

**中文导读：** 这是“Bounds for the Number of Primes”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> To answer this question, we need to be more precise (2) about what the formula in (4) is estimating.

### T8. 理论陈述 · PDF p.356-359 · `medium`

**中文导读：** 这是“Bounds for the Number of Primes”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> The so-called inclusion- (3) exclusion principle can be used to show that the approximation given in (4) is accurate to within 2 k, where k is the number of primes less than or equal to y.

### T9. 理论陈述 · PDF p.356-359 · `medium`

**中文导读：** 这是“Bounds for the Number of Primes”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Analytic Number Theory Even though the error term in the inclusion-exclusion principle is too large for us to use that method to estimate (4) when y = √ x, we can still hope that (4) is a good approximation for the number of primes up to x : perhaps a different argument would give us a much smaller error term.

### T10. 公式性陈述 · PDF p.356-359 · `medium`

**中文导读：** 这是“Bounds for the Number of Primes”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Table 1 shows the actual numbers of primes up to various powers of 10 together with the difference between these numbers and what Gauss’s formula gives.

### T11. 猜想 · PDF p.356-359 · `medium`

**中文导读：** 这是“Bounds for the Number of Primes”条目中的猜想。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Cramér’s idea is to suppose that this sequence, which represents the primes, has the same properties as a “typical” sequence of 0s and 1s, and to use this principle to make precise conjectures about the primes.

### T12. 公式性陈述 · PDF p.356-359 · `medium`

**中文导读：** 这是“Bounds for the Number of Primes”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> However, it is possible to formulate a general principle that takes account of such examples.

### T13. 定理 · PDF p.356-359 · `high`

**中文导读：** 这是“Bounds for the Number of Primes”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> With the help of the central limit theorem [III.71 §5] one can prove that, with probability 1, there are x √ d t log t + O(x log x) 1s among the first x terms in our sequence.

### T14. 定理 · PDF p.356-359 · `high`

**中文导读：** 这是“Bounds for the Number of Primes”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> So far, our discussion of the primes has concentrated on upper and lower bounds that follow from their basic definition and a few elementary properties— notably the fundamental theorem of arithmetic.


## 数学概念清单

- **所有 — all** · PDF p.356
- **absolutely convergent — absolutely convergent** · PDF p.357
- **its — its** · PDF p.357
- **inclusion — inclusion-** · PDF p.357
- **exclusion 原理 — exclusion principle** · PDF p.357
- **能够 — can** · PDF p.357
- **会非 — does not** · PDF p.358

## 展开的原书交叉引用

### R1. Random Variables, Mean, and Variance (III.71 §4)

- **对应英文:** Random Variables, Mean, and Variance
- **图谱节点:** `section-concept-probability-distributions-4-random-variables-mean-and-variance-b470cd0`
- **出现次数:** 1
- **证据 PDF 页:** 358
> 原文在 PDF 第 358 页显式引用“Random Variables, Mean, and Variance（III.71 §4）”。

### R2. The Normal Distribution and the Central Limit Theorem (III.71 §5)

- **对应英文:** The Normal Distribution and the Central Limit Theorem
- **图谱节点:** `section-concept-probability-distributions-5-the-normal-distribution-and-the-central-limit-th-f28336a`
- **出现次数:** 1
- **证据 PDF 页:** 359
> 原文在 PDF 第 359 页显式引用“The Normal Distribution and the Central Limit Theorem（III.71 §5）”。


## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
