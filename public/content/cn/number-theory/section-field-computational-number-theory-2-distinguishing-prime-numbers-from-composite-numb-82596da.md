---
id: section-field-computational-number-theory-2-distinguishing-prime-numbers-from-composite-numb-82596da
lang: cn
name: 区分素数与合数
name_other: Distinguishing Prime Numbers from Composite Numbers
name_cn: 区分素数与合数
name_en: Distinguishing Prime Numbers from Composite Numbers
kind: section
kind_label: 原文章节
branch: number-theory
branch_name: 数论
summary: 本节围绕“区分素数与合数”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“计算数论”以及数论知识体系中的位置。
summary_cn: 本节围绕“区分素数与合数”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“计算数论”以及数论知识体系中的位置。
summary_en: Within “Computational Number Theory,” this section develops the topic's definitions, questions, examples, and
  conceptual relationships for “Distinguishing Prime Numbers from Composite Numbers.” It is indexed as part of Number Theory
  and connected to the source hierarchy and every explicit cross-reference detected in the book.
intuition: ''
objects:
- cannot
- strong Fer
- every
- mat congruence
- Carmichael 数
- 概率
- 是
- prime
- use
- this “powermod” 算法
key_ideas: []
questions:
- 整数解是否存在？
- 素数如何分布？
- 局部信息能否决定整体解？
section: IV.3 §2
book_page: 349
book_page_end: 353
pdf_page: 372
pdf_page_end: 376
author: Carl Pomerance
status: null
status_cn: null
status_en: null
level: 3
value: 2.45
color: '#facc15'
keywords:
- 区分素数与合数
- Distinguishing Prime Numbers from Composite Numbers
- IV.3 §2
- 计算数论
- Computational Number Theory
- cannot
- strong Fer
- every
- mat congruence
- Carmichael 数
- 概率
- 是
- prime
- use
- this “powermod” 算法
source_synopsis_en: ''
outline: []
parent: field-computational-number-theory
parent_article: field-computational-number-theory
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: 591285851d2abb56a4cee9303e072dda76906c658cfc38a6f6e201bf410c7cf4
source_character_count: 19296
content_path: cn/number-theory/section-field-computational-number-theory-2-distinguishing-prime-numbers-from-composite-numb-82596da.md
relations:
- target: field-computational-number-theory
  type: belongs_to
  label: 归属
  note: “区分素数与合数”是“计算数论”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: concept-elliptic-curves
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“区分素数与合数”显式引用“椭圆曲线（III.21）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 376
  count: 1
  evidence_en:
  - just too tough. For example, using the arithmetic of elliptic curves [III.21] we can come up with bona fide proofs of
    primality for huge numbers. This algorithm
- target: concept-modular-arithmetic
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“区分素数与合数”显式引用“模算术（III.58）”，聚合 2 次。
  directed: true
  weight: 0.48
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 373
  count: 2
  evidence_en:
  - ( mod n) . (The meaning of this and similar statements is explained in modular arithmetic [III.58].) This cannot hold
    when n is composite, for if p is a prime
  - compute a ! mod b . How about fermat’s little theorem [III.58]? Note that 2 7 = 128, which is 2 more than a multiple of
    7. Or
- target: result-pnt-rh
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“区分素数与合数”显式引用“素数定理与黎曼猜想（V.26）”，聚合 2 次。
  directed: true
  weight: 0.48
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 375
  count: 2
  evidence_en:
  - to log n log log n there are about log n primes (via the prime number theorem [V.26] discussed later in this article);
    so, heuristically, the probability that n is com-
  - his proof assumes a generalization of the riemann hypothesis [V.26]. (We discuss the Riemann hypothesis below; the generalization
    that Miller assumes is
- target: section-field-algebraic-numbers-13-roots-of-unity-06b6cc5
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“区分素数与合数”显式引用“Roots of Unity（IV.1 §13）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 376
  count: 1
  evidence_en:
  - certain regular n -gons with straightedge and compass (see algebraic numbers [IV.1 §13]). It was indeed satisfying to
    us to bring in a famous tool of Gauss to say
math_content_version: 0.5.0
source_catalog_id: section-field-computational-number-theory-2-distinguishing-prime-numbers-from-composite-numb-82596da
definition_count: 3
theory_statement_count: 23
formula_count: 45
concept_marker_count: 10
expanded_reference_count: 4
formula_confidence:
  low: 12
  high: 27
  medium: 6
---

# 区分素数与合数

> English: **Distinguishing Prime Numbers from Composite Numbers**

## 概览

本节围绕“区分素数与合数”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“计算数论”以及数论知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**数论**
- 原书位置：**IV.3 §2**
- 书中页码：**349**
- PDF 页码：**372**
- 作者：**Carl Pomerance**
- 所属文章：**计算数论** / Computational Number Theory

## 核心问题

- 整数解是否存在？
- 素数如何分布？
- 局部信息能否决定整体解？

## 直接联系

- **归属** → **计算数论**：“区分素数与合数”是“计算数论”之下的原文章节节点。
- **书内交叉引用** → **椭圆曲线**：原书在“区分素数与合数”中显式指向“椭圆曲线”（聚合 1 次）。
- **书内交叉引用** → **模算术**：原书在“区分素数与合数”中显式指向“模算术”（聚合 2 次）。
- **书内交叉引用** → **素数定理与黎曼猜想**：原书在“区分素数与合数”中显式指向“素数定理与黎曼猜想”（聚合 2 次）。
- **书内交叉引用** → **单位根**：原书在“区分素数与合数”中显式指向“单位根”（聚合 1 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# Distinguishing Prime Numbers from Composite Numbers：完整数学理论卡

> English: **Distinguishing Prime Numbers from Composite Numbers**

## 来源与覆盖

- **原书位置:** IV.3 §2
- **数学分支:** number-theory
- **定义陈述:** 3
- **理论陈述:** 23
- **公式:** 45
- **概念标记:** 10
- **显式引用:** 4

## 严谨定义与定义性陈述

### D1. 是

- **英文术语:** are
- **证据位置:** PDF p.372-376; confidence `medium`

**中文结构化表述：** “是”的严格含义由下列英文陈述给出。

**原文严谨表述：**

> The next possibility, 17, has a square that is greater than 269, which means that if 269 were a multiple of 17, then it would also have to be a multiple of some number less than 17.

### D2. this “powermod” 算法

- **英文术语:** this the “powermod” algorithm
- **证据位置:** PDF p.372-376; confidence `medium`

**中文结构化表述：** “this “powermod” 算法”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> We call this the “powermod” algorithm.

### D3. Carmichael 数

- **英文术语:** Carmichael numbers
- **证据位置:** PDF p.372-376; confidence `medium`

**中文结构化表述：** “Carmichael 数”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> These numbers n are called Carmichael numbers, and unfortunately (from the point of view of testing primality) there are infinitely many of them, a result due to Alford, Granville, and me.


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. mathematical-expression · PDF p.373 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
a^{n} \equiv a (
```

- **原始转写:** `an≡a (`
- **英文上下文:** an≡a (mod n). If computing a large factorial modulo
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F2. mathematical-expression · PDF p.373 · `high`

$$
\equiv ^{91}2r^{2}
$$

- **原始转写:** `91≡2r2`
- **英文上下文:** a remainder r1, say, then 291≡2r2
- **转写说明:** clean mathematical typography

### F3. mathematical-expression · PDF p.373 · `high`

$$
(_{1}\operatorname{mod} 91)
$$

- **原始转写:** `1(mod 91)`
- **英文上下文:** that if we had already computed 245mod 91, obtaining a remainder r1, say, then 291≡2r2 it is just a short additional calculation to get to our goal, yet the power 45 is only half as big. How to continue
- **转写说明:** clean mathematical typography

### F4. mathematical-expression · PDF p.373 · `high`

$$
\equiv ^{45}2r^{2}
$$

- **原始转写:** `45≡2r2`
- **英文上下文:** less than half of 45. If 222mod 91 = r2, then 245≡2r2
- **转写说明:** clean mathematical typography

### F5. equation-or-identity · PDF p.373 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
= 720,
```

- **原始转写:** `= 720,`
- **英文上下文:** of Wilson might just fit the bill. Note that 6! = 720,
- **转写说明:** clean mathematical typography

### F6. mathematical-expression · PDF p.373 · `medium`

$$
(n -1)
$$

- **原始转写:** `(n -1)`
- **英文上下文:** theorem asserts that if n is prime, then (n -1)! ≡-1
- **转写说明:** fragment, residual prose, or long multi-line expression

### F7. mathematical-expression · PDF p.373 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
\equiv -1 (
```

- **原始转写:** `≡-1 (`
- **英文上下文:** 268! ≡-1 (mod 269), as we have already seen that
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F8. mathematical-expression · PDF p.373 · `high`

$$
2^{1} \equiv 2, 2^{2} \equiv 4, 2^{5} \equiv 32, 2^{11} \equiv 46,
$$

- **原始转写:** `21≡2,22≡4,25≡32,211≡46,`
- **英文上下文:** So, let us try to illustrate Fermat’s little theorem, taking a = 2 and n = 91. Our sequence of powers is 222≡23, 245≡57,
- **转写说明:** clean mathematical typography

### F9. mathematical-expression · PDF p.373 · `high`

$$
2^{22} \equiv 23, 2^{45} \equiv 57, 2^{91} \equiv 37,
$$

- **原始转写:** `222≡23,245≡57,291≡37,`
- **英文上下文:** 25≡32, 211≡46, where each congruence is modulo 91, and each term in the sequence is found by squaring the prior one mod 91
- **转写说明:** clean mathematical typography

### F10. mathematical-expression · PDF p.374 · `high`

$$
\equiv ^{91}3
$$

- **原始转写:** `91≡3`
- **英文上下文:** 2 to 3. The answer you should come to is that 391≡3
- **转写说明:** clean mathematical typography

### F11. equation-or-identity · PDF p.374 · `high`

$$
n -1 = 2^{s}t
$$

- **原始转写:** `n -1 = 2st`
- **英文上下文:** not divisible by n. Write n -1 = 2st, where t is odd.
- **转写说明:** clean mathematical typography

### F12. mathematical-expression · PDF p.374 · `high`

$$
a^{2 i t} \equiv -1 (\operatorname{mod} n)
$$

- **原始转写:** `a2it≡-1 (mod n)`
- **英文上下文:** argue heuristically that they continue to behave as if either at≡1 (mod n) or
- **转写说明:** clean mathematical typography

### F13. mathematical-expression · PDF p.374 · `high`

$$
a^{t} \equiv 1 (\operatorname{mod} n)
$$

- **原始转写:** `at≡1 (mod n)`
- **英文上下文:** (Of course, for this particular number, it is obviously argue heuristically that they continue to behave as if a2it≡-1 (mod n) or
- **转写说明:** clean mathematical typography

### F14. equation-or-identity · PDF p.374 · `high`

$$
n = 561,
$$

- **原始转写:** `n = 561,`
- **英文上下文:** tive side, there are some composites, such as n = 561,
- **转写说明:** clean mathematical typography

### F15. equation-or-identity · PDF p.374 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
i = 0, 1, . . . , s -
```

- **原始转写:** `i = 0, 1,..., s -`
- **英文上下文:** for some i = 0, 1,..., s -1. Call this the strong Fer-
- **转写说明:** expression appears truncated

### F16. inequality · PDF p.374 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
a with 1 \le a \le n -1.
```

- **原始转写:** `a with 1 ⩽a ⩽n -1.`
- **英文上下文:** if one were to choose randomly among all pairs a, n for which an≡a (mod n), with a < n and n bounded If you want only to be able to distinguish between by a large number x, almost certainly (as x grows) you
- **转写说明:** clean mathematical typography

### F17. mathematical-expression · PDF p.374 · `medium`

$$
[1, n -1]
$$

- **原始转写:** `[1, n -1]`
- **英文上下文:** a at random from [1, n -1], and begin trying to verify
- **转写说明:** fragment, residual prose, or long multi-line expression

### F18. mathematical-expression · PDF p.374 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
x^{2} \equiv 1 (
```

- **原始转写:** `x2≡1 (`
- **英文上下文:** tions to the congruence x2≡1 (mod n), namely ±1.
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F19. inequality · PDF p.374 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
\le a \le n-
```

- **原始转写:** `⩽a ⩽n-`
- **英文上下文:** we pick some number a with 1 ⩽a ⩽n-1 and discover
- **转写说明:** expression appears truncated

### F20. mathematical-expression · PDF p.374 · `high`

$$
a^{n - 1} \equiv 1 (\operatorname{mod} n)
$$

- **原始转写:** `an-1≡1 (mod n)`
- **英文上下文:** is less than one chance in a trillion. Thus we have a we pick some number a with 1 ⩽a ⩽n-1 and discover remarkable probabilistic test for primality. If it tells us x2= an-1≡1 (mod n); so, by the simple property
- **转写说明:** clean mathematical typography

### F21. equation-or-identity · PDF p.374 · `high`

$$
x = a^{(n - 1 )/ 2}
$$

- **原始转写:** `x = a(n-1)/2`
- **英文上下文:** is less than one chance in a trillion. Thus we have a we pick some number a with 1 ⩽a ⩽n-1 and discover remarkable probabilistic test for primality. If it tells us x2= an-1≡1 (mod n); so, by the simple property
- **转写说明:** clean mathematical typography

### F22. equation-or-identity · PDF p.374 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
x^{2} = a^{n - 1} \equiv 1 (
```

- **原始转写:** `x2= an-1≡1 (`
- **英文上下文:** x2= an-1≡1 (mod n); so, by the simple property
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F23. mathematical-expression · PDF p.374 · `high`

$$
a^{(n - 1 )/ 2}
$$

- **原始转写:** `a(n-1)/2`
- **英文上下文:** be ±1. Therefore, if we calculate a(n-1)/2and discover
- **转写说明:** clean mathematical typography

### F24. equation-or-identity · PDF p.374 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
a = 2, n =
```

- **原始转写:** `a = 2, n =`
- **英文上下文:** Let us try this idea with a = 2, n = 561. We
- **转写说明:** expression appears truncated

### F25. mathematical-expression · PDF p.374 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
\equiv ^{560}1 (
```

- **原始转写:** `560≡1 (`
- **英文上下文:** know already that 2560≡1 (mod 561), so what is
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F26. mathematical-expression · PDF p.374 · `high`

$$
\equiv ^{140}67
$$

- **原始转写:** `140≡67`
- **英文上下文:** root of 1 and computing this we find that 2140≡67
- **转写说明:** clean mathematical typography

### F27. mathematical-expression · PDF p.375 · `high`

$$
(x + 1)^{7}
$$

- **原始转写:** `(x + 1)7`
- **英文上下文:** 0 (mod n). For example, (x + 1)7is equal to
- **转写说明:** clean mathematical typography

### F28. mathematical-expression · PDF p.375 · `high`

$$
x^{7} + 7x^{6} + 21x^{5} + 35x^{4} + 35x^{3} + 21x^{2} + 7x + 1,
$$

- **原始转写:** `x7+ 7x6+ 21x5+ 35x4+ 35x3+ 21x2+ 7x + 1,`
- **英文上下文:** Branches of Mathematics 0 (mod n). For example, (x + 1)7is equal to and we see each internal coefficient is a multiple of 7. Thus, we have (x + 1)7≡x7+ 1 (mod 7). (Two poly-
- **转写说明:** clean mathematical typography

### F29. mathematical-expression · PDF p.375 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
(x + 1)^{7} \equiv x^{7} + 1 (
```

- **原始转写:** `(x + 1)7≡x7+ 1 (`
- **英文上下文:** Thus, we have (x + 1)7≡x7+ 1 (mod 7). (Two poly-
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F30. mathematical-expression · PDF p.375 · `high`

$$
(x + a)^{n} \equiv x^{n} + a^{n} \equiv x^{n} + a (\operatorname{mod} n).
$$

- **原始转写:** `(x + a)n≡xn+ an≡xn+ a (mod n).`
- **英文上下文:** and a is any integer, then via this binomial-theorem idea and Fermat’s little theorem we have It is an easy exercise to show that this congruence in the simple case a = 1 is actually equivalent to primality.
- **转写说明:** clean mathematical typography

### F31. mathematical-expression · PDF p.375 · `high`

$$
n^{- 4 / 3}
$$

- **原始转写:** `n-4/3`
- **英文上下文:** posite, but that none of these primes help us to prove it, is about 4-log n< n-4/3. Since the infinite sum converges, perhaps a stopping point of log n log log n is sufficient, at least for large n.
- **转写说明:** clean mathematical typography

### F32. inequality · PDF p.375 · `high`

$$
< n^{n - 4 / 3}
$$

- **原始转写:** `n< n-4/3`
- **英文上下文:** is about 4-log n< n-4/3. Since the infinite sum
- **转写说明:** clean mathematical typography

### F33. mathematical-expression · PDF p.375 · `medium`

$$
g(x) \equiv h(x) (\operatorname{mod} f(x))
$$

- **原始转写:** `g(x) ≡h(x) (mod f(x))`
- **英文上下文:** nomial by another to find a quotient and a remainder, just as we do with integers. It makes sense, for ing that g(x) and h(x) leave the same remainder when divided by f(x). We will write g(x) ≡h(x)
- **转写说明:** fragment, residual prose, or long multi-line expression

### F34. mathematical-expression · PDF p.375 · `medium`

$$
g(x) \equiv h(x)
$$

- **原始转写:** `g(x) ≡h(x)`
- **英文上下文:** example, to say that g(x) ≡h(x) (mod f(x)), meaning that g(x) and h(x) leave the same remainder (mod n, f (x)) if the remainders upon division by f (x) are congruent mod n. As with the powermod algo-
- **转写说明:** fragment, residual prose, or long multi-line expression

### F35. mathematical-expression · PDF p.375 · `medium`

$$
f(x)
$$

- **原始转写:** `f(x)`
- **英文上下文:** example, to say that g(x) ≡h(x) (mod f(x)), meaning that g(x) and h(x) leave the same remainder (mod n, f (x)) if the remainders upon division by f (x) are congruent mod n. As with the powermod algo-
- **转写说明:** fragment, residual prose, or long multi-line expression

### F36. inequality · PDF p.375 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
a \le 2(
```

- **原始转写:** `a ⩽2(`
- **英文上下文:** holds for every positive integer a ⩽2(log n)2, then n
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F37. mathematical-expression · PDF p.375 · `high`

$$
g(x)^{n} (\operatorname{mod} n, f (x))
$$

- **原始转写:** `g(x)n(mod n, f (x))`
- **英文上下文:** are congruent mod n. As with the powermod algorithm for integer congruences, we can quickly compute not too big. This is exactly what Agrawal et al. propose. They have an auxiliary polynomial f(x) of not-too-high
- **转写说明:** clean mathematical typography

### F38. mathematical-expression · PDF p.375 · `high`

$$
(x + a)^{n} \equiv x^{n} + a (\operatorname{mod} n, f (x))
$$

- **原始转写:** `(x + a)n≡xn+ a (mod n, f (x))`
- **英文上下文:** They have an auxiliary polynomial f(x) of not-too-high degree such that, if for each a = 1, 2,..., B, for a not-too-high bound B, then n must be in a set that contains the primes and
- **转写说明:** clean mathematical typography

### F39. equation-or-identity · PDF p.375 · `high`

$$
a = 1, 2,..., B
$$

- **原始转写:** `a = 1, 2,..., B`
- **英文上下文:** for each a = 1, 2,..., B, for a not-too-high bound B,
- **转写说明:** clean mathematical typography

### F40. mathematical-expression · PDF p.375 · `high`

$$
(x + a)^{n}
$$

- **原始转写:** `(x + a)n`
- **英文上下文:** consider the polynomial (x + a)nand expand it in the
- **转写说明:** clean mathematical typography

### F41. mathematical-expression · PDF p.375 · `medium`

$$
(n -j)
$$

- **原始转写:** `(n -j)`
- **英文上下文:** has the coefficient n!/(j!(n -j)!) for some j between
- **转写说明:** fragment, residual prose, or long multi-line expression

### F42. mathematical-expression · PDF p.375 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
n)^{10 . 5}
```

- **原始转写:** `n)10.5`
- **英文上下文:** about (log n)10.5for the algorithm. Using a numeri-
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F43. mathematical-expression · PDF p.375 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
n)^{7 . 5}
```

- **原始转写:** `n)7.5`
- **英文上下文:** to (log n)7.5. Recently, Lenstra and I presented a not-so-
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F44. mathematical-expression · PDF p.376 · `high`

$$
n^{1 / 2},
$$

- **原始转写:** `n1/2,`
- **英文上下文:** what miraculously, one can take the integers up to n1/2,
- **转写说明:** clean mathematical typography

### F45. mathematical-expression · PDF p.376 · `high`

$$
n^{1 / 4}
$$

- **原始转写:** `n1/4`
- **英文上下文:** break them into n1/4subintervals of length n1/4, and
- **转写说明:** clean mathematical typography


## 定理、命题与理论陈述

### T1. 理论陈述 · PDF p.372-376 · `medium`

**中文导读：** 这是“Distinguishing Prime Numbers from Composite Numbers”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> What we would like is a simply computed criterion that primes satisfy and composites do not, or vice versa.

### T2. 定理 · PDF p.372-376 · `high`

**中文导读：** 这是“Distinguishing Prime Numbers from Composite Numbers”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> An old theorem of Wilson might just fit the bill.

### T3. 定理 · PDF p.372-376 · `high`

**中文导读：** 这是“Distinguishing Prime Numbers from Composite Numbers”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Wilson’s theorem asserts that if n is prime, then (n - 1)! ≡- 1 (mod n).

### T4. 理论陈述 · PDF p.372-376 · `medium`

**中文导读：** 这是“Distinguishing Prime Numbers from Composite Numbers”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Thus, we have an ironclad criterion for primality.

### T5. 理论陈述 · PDF p.372-376 · `medium`

**中文导读：** 这是“Distinguishing Prime Numbers from Composite Numbers”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> However, the Wilson criterion does not meet the standard of being simply computed, since we know no especially rapid way of computing factorials modulo another number.

### T6. 定理 · PDF p.372-376 · `high`

**中文导读：** 这是“Distinguishing Prime Numbers from Composite Numbers”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> It is hard to prove that something cannot be done, and in fact there is no theorem that says we cannot compute a! mod b in polynomial time.

### T7. 定理 · PDF p.372-376 · `high`

**中文导读：** 这是“Distinguishing Prime Numbers from Composite Numbers”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> So, Wilson’s theorem initially seems promising, but in fact it is no help at all unless we can find a fast way to compute a! mod b.

### T8. 定理 · PDF p.372-376 · `high`

**中文导读：** 这是“Distinguishing Prime Numbers from Composite Numbers”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> How about fermat’s little theorem [III.58]?

### T9. 定理 · PDF p.372-376 · `high`

**中文导读：** 这是“Distinguishing Prime Numbers from Composite Numbers”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> So, let us try to illustrate Fermat’s little theorem, taking a = 2 and n = 91.

### T10. 定理 · PDF p.372-376 · `high`

**中文导读：** 这是“Distinguishing Prime Numbers from Composite Numbers”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Wait a second: does Fermat’s little theorem not say that we are supposed to get 2 for the final residue?

### T11. 理论陈述 · PDF p.372-376 · `medium`

**中文导读：** 这是“Distinguishing Prime Numbers from Composite Numbers”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Computational Number Theory Quite remarkably, here is an example of a computation that proves that n is composite, yet it does not reveal any nontrivial factorization!

### T12. 定理 · PDF p.372-376 · `high`

**中文导读：** 这是“Distinguishing Prime Numbers from Composite Numbers”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> The answer you should come to is that 3 91 ≡ 3 (mod 91) : that is, the congruence for Fermat’s little theorem holds.

### T13. 定理 · PDF p.372-376 · `high`

**中文导读：** 这是“Distinguishing Prime Numbers from Composite Numbers”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> So, as it stands, Fermat’s little theorem can sometimes be used to recognize composites, but it cannot be used to recognize primes.

### T14. 定理 · PDF p.372-376 · `high`

**中文导读：** 这是“Distinguishing Prime Numbers from Composite Numbers”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> There are two interesting further points to be made regarding Fermat’s little theorem.

### T15. 定理 · PDF p.372-376 · `high`

**中文导读：** 这是“Distinguishing Prime Numbers from Composite Numbers”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> It is possible to combine Fermat’s little theorem with another elementary property of (odd) prime numbers.

### T16. 理论陈述 · PDF p.372-376 · `medium`

**中文导读：** 这是“Distinguishing Prime Numbers from Composite Numbers”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> So now we have found a square root of 1 that is not ± 1, which proves that 561 is composite.

### T17. 理论陈述 · PDF p.372-376 · `medium`

**中文导读：** 这是“Distinguishing Prime Numbers from Composite Numbers”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Here is the general principle that we have illustrated.

### T18. 定理 · PDF p.372-376 · `high`

**中文导读：** 这是“Distinguishing Prime Numbers from Composite Numbers”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Indeed, if n were composite, the Monier-Rabin theorem says that the chance that the strong Fermat congruence would hold for twenty random bases is at most 4 - 20, which is less than one chance in a trillion.

### T19. 定理 · PDF p.372-376 · `high`

**中文导读：** 这是“Distinguishing Prime Numbers from Composite Numbers”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Up to log n log log n there are about log n primes (via the prime number theorem [V.26] discussed later in this article); so, heuristically, the probability that n is composite, but that none of these primes help us to prove it, is about 4 - log n < n - 4 / 3.

### T20. 定理 · PDF p.372-376 · `high`

**中文导读：** 这是“Distinguishing Prime Numbers from Composite Numbers”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Their idea begins with a combination of the binomial theorem and Fermat’s little theorem.

### T21. 定理 · PDF p.372-376 · `high`

**中文导读：** 这是“Distinguishing Prime Numbers from Composite Numbers”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Given an integer a, consider the polynomial (x + a) n and expand it in the usual way through the binomial theorem.

### T22. 定理 · PDF p.372-376 · `high`

**中文导读：** 这是“Distinguishing Prime Numbers from Composite Numbers”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> (Two polynomials are congruent mod n if corresponding coefficients are congruent mod n.) In general, if n is prime and a is any integer, then via this binomial-theorem idea and Fermat’s little theorem we have (x + a) n ≡ x n + a n ≡ x n + a (mod n).

### T23. 理论陈述 · PDF p.372-376 · `medium`

**中文导读：** 这是“Distinguishing Prime Numbers from Composite Numbers”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> It is an easy exercise to show that this congruence in the simple case a = 1 is actually equivalent to primality. n - 4 / 3 But as with the Wilson criterion we know no way of quickly verifying that all these coefficients are indeed divisible by n.


## 数学概念清单

- **cannot — cannot** · PDF p.373
- **strong Fer — strong Fer-** · PDF p.374
- **every — every** · PDF p.374
- **mat congruence — mat congruence** · PDF p.374
- **Carmichael 数 — Carmichael numbers** · PDF p.374
- **概率 — probabilistic** · PDF p.374
- **是 — are** · PDF p.375
- **prime — prime** · PDF p.375
- **use — use** · PDF p.375
- **this “powermod” 算法 — this the “powermod” algorithm** · PDF p.372

## 展开的原书交叉引用

### R1. 模算术 (III.58)

- **对应英文:** Modular Arithmetic
- **图谱节点:** `concept-modular-arithmetic`
- **出现次数:** 2
- **证据 PDF 页:** 373
> 原文在 PDF 第 373 页显式引用“模算术（III.58）”。

### R2. 素数定理与黎曼猜想 (V.26)

- **对应英文:** The Prime Number Theorem and the Riemann Hypothesis
- **图谱节点:** `result-pnt-rh`
- **出现次数:** 2
- **证据 PDF 页:** 375
> 原文在 PDF 第 375 页显式引用“素数定理与黎曼猜想（V.26）”。

### R3. 椭圆曲线 (III.21)

- **对应英文:** Elliptic Curves
- **图谱节点:** `concept-elliptic-curves`
- **出现次数:** 1
- **证据 PDF 页:** 376
> 原文在 PDF 第 376 页显式引用“椭圆曲线（III.21）”。

### R4. Roots of Unity (IV.1 §13)

- **对应英文:** Roots of Unity
- **图谱节点:** `section-field-algebraic-numbers-13-roots-of-unity-06b6cc5`
- **出现次数:** 1
- **证据 PDF 页:** 376
> 原文在 PDF 第 376 页显式引用“Roots of Unity（IV.1 §13）”。


## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
