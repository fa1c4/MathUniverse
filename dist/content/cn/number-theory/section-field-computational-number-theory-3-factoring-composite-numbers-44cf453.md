---
id: section-field-computational-number-theory-3-factoring-composite-numbers-44cf453
lang: cn
name: 合数分解
name_other: Factoring Composite Numbers
name_cn: 合数分解
name_en: Factoring Composite Numbers
kind: section
kind_label: 原文章节
branch: number-theory
branch_name: 数论
summary: 本节围绕“合数分解”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“计算数论”以及数论知识体系中的位置。
summary_cn: 本节围绕“合数分解”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“计算数论”以及数论知识体系中的位置。
summary_en: Within “Computational Number Theory,” this section develops the topic's definitions, questions, examples, and
  conceptual relationships for “Factoring Composite Numbers.” It is indexed as part of Number Theory and connected to the
  source hierarchy and every explicit cross-reference detected in the book.
intuition: ''
objects:
- 光滑数
- exponent vec
- tor
- 椭圆曲线
- 方法
- Scientific
- American
- 数域 sieve
key_ideas: []
questions:
- 整数解是否存在？
- 素数如何分布？
- 局部信息能否决定整体解？
section: IV.3 §3
book_page: 353
book_page_end: 356
pdf_page: 376
pdf_page_end: 379
author: Carl Pomerance
status: null
status_cn: null
status_en: null
level: 3
value: 2.45
color: '#facc15'
keywords:
- 合数分解
- Factoring Composite Numbers
- IV.3 §3
- 计算数论
- Computational Number Theory
- 光滑数
- exponent vec
- tor
- 椭圆曲线
- 方法
- Scientific
- American
- 数域 sieve
source_synopsis_en: ''
outline: []
parent: field-computational-number-theory
parent_article: field-computational-number-theory
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: e0375671862a2249a40ac9a0efb9a644dd6963fb32215b24a97b9eb7b51e8b12
source_character_count: 16516
content_path: cn/number-theory/section-field-computational-number-theory-3-factoring-composite-numbers-44cf453.md
relations:
- target: field-computational-number-theory
  type: belongs_to
  label: 归属
  note: “合数分解”是“计算数论”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: concept-elliptic-curves
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“合数分解”显式引用“椭圆曲线（III.21）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 379
  count: 1
  evidence_en:
  - importance here are theorems of Hasse and Deuring. An elliptic curve [III.21] mod p (for p > 3) can be taken as the set
    of solutions to the congruence y 2 ≡
- target: concept-euclidean-algorithm
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“合数分解”显式引用“欧几里得算法与连分数（III.22）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 376
  count: 1
  evidence_en:
  - Nevertheless, we do have our tricks. Part of the landscape is euclid’s algorithm [III.22] for computing the greatest common
    divisor (GCD) of two numbers. One
- target: section-article-i-3-some-fundamental-mathematical-definitions-2-1-groups-0aca589
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“合数分解”显式引用“Groups（I.3 §2.1）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 378
  count: 1
  evidence_en:
  - What is going on here is that corresponding to the prime p we have the multiplicative group [I.3 §2.1] of the p - 1 nonzero
    residues mod p . Furthermore, when
- target: application-cryptography
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“合数分解”显式引用“数学与密码学（VII.7）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 376
  count: 1
  evidence_en:
  - merce on the Internet. (See mathematics and cryptography [VII.7] for an account of why.) This is a very important application
    of mathematics, but also an odd
- target: section-article-i-3-some-fundamental-mathematical-definitions-6-7-projective-geometry-137b1a2
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“合数分解”显式引用“Projective Geometry（I.3 §6.7）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 379
  count: 1
  evidence_en:
  - (x 1 , y 1 , 1 ) . (This is the mod p version of classical projective geometry [I.3 §6.7].) Say we work mod n and compute
    the point kP = (x k , y k , z k ) . Then the candi-
- target: result-mordell
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“合数分解”显式引用“曲线上的有理点与 Mordell 猜想（V.29）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 379
  count: 1
  evidence_en:
  - as the identity (see rational points on curves and the mordell conjecture [V.29]). Hasse, in a result later generalized
    by weil [VI.93] with his famous proof
- target: result-weil
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“合数分解”显式引用“Weil 猜想（V.35）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 379
  count: 1
  evidence_en:
  - always lies between p + 1 - 2 √ p and p + 1 + 2 √ p (see the weil conjectures [V.35])). And Deuring proved that every
    number in this range is indeed associated
math_content_version: 0.5.0
source_catalog_id: section-field-computational-number-theory-3-factoring-composite-numbers-44cf453
definition_count: 0
theory_statement_count: 8
formula_count: 49
concept_marker_count: 8
expanded_reference_count: 7
formula_confidence:
  high: 29
  medium: 5
  low: 15
---

# 合数分解

> English: **Factoring Composite Numbers**

## 概览

本节围绕“合数分解”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“计算数论”以及数论知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**数论**
- 原书位置：**IV.3 §3**
- 书中页码：**353**
- PDF 页码：**376**
- 作者：**Carl Pomerance**
- 所属文章：**计算数论** / Computational Number Theory

## 核心问题

- 整数解是否存在？
- 素数如何分布？
- 局部信息能否决定整体解？

## 直接联系

- **归属** → **计算数论**：“合数分解”是“计算数论”之下的原文章节节点。
- **书内交叉引用** → **椭圆曲线**：原书在“合数分解”中显式指向“椭圆曲线”（聚合 1 次）。
- **书内交叉引用** → **欧几里得算法与连分数**：原书在“合数分解”中显式指向“欧几里得算法与连分数”（聚合 1 次）。
- **书内交叉引用** → **群**：原书在“合数分解”中显式指向“群”（聚合 1 次）。
- **书内交叉引用** → **数学与密码学**：原书在“合数分解”中显式指向“数学与密码学”（聚合 1 次）。
- **书内交叉引用** → **射影几何**：原书在“合数分解”中显式指向“射影几何”（聚合 1 次）。
- **书内交叉引用** → **曲线上的有理点与 Mordell 猜想**：原书在“合数分解”中显式指向“曲线上的有理点与 Mordell 猜想”（聚合 1 次）。
- **书内交叉引用** → **Weil 猜想**：原书在“合数分解”中显式指向“Weil 猜想”（聚合 1 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# Factoring Composite Numbers：完整数学理论卡

> English: **Factoring Composite Numbers**

## 来源与覆盖

- **原书位置:** IV.3 §3
- **数学分支:** number-theory
- **定义陈述:** 0
- **理论陈述:** 8
- **公式:** 49
- **概念标记:** 8
- **显式引用:** 7

## 严谨定义与定义性陈述

本条目未检测到显式定义句；请结合下方理论陈述与公式阅读。

## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. equation-or-identity · PDF p.376 · `high`

$$
8051 = 90^{2} -7^{2} = (90 -7)(90 + 7)
$$

- **原始转写:** `8051 = 902-72= (90 -7)(90 + 7)`
- **英文上下文:** 8051 = 902-72= (90 -7)(90 + 7), from which
- **转写说明:** clean mathematical typography

### F2. equation-or-identity · PDF p.376 · `high`

$$
n = u^{2} -v^{2},
$$

- **原始转写:** `n = u2 -v2,`
- **英文上下文:** scape is euclid’s algorithm [III.22] for computing the trial division. 2(a + b) and v = 1
- **转写说明:** clean mathematical typography

### F3. equation-or-identity · PDF p.376 · `high`

$$
u =^{1}
$$

- **原始转写:** `u =1`
- **英文上下文:** Indeed, if n has the nontrivial factorization ab, then let important application of mathematics, but also an odd one, and not something to brag about, since it depends and a = u + v, b = u -v. This method works very well
- **转写说明:** clean mathematical typography

### F4. equation-or-identity · PDF p.376 · `high`

$$
(a_{2} + b) \text{and} v = 1
$$

- **原始转写:** `2(a + b) and v = 1`
- **英文上下文:** trial division. 2(a -b), so that n = u2 -v2,
- **转写说明:** clean mathematical typography

### F5. mathematical-expression · PDF p.376 · `high`

$$
(a_{2} -b)
$$

- **原始转写:** `2(a -b)`
- **英文上下文:** scape is euclid’s algorithm [III.22] for computing the trial division. 2(a + b) and v = 1
- **转写说明:** clean mathematical typography

### F6. equation-or-identity · PDF p.376 · `high`

$$
a = u + v, b = u -v
$$

- **原始转写:** `a = u + v, b = u -v`
- **英文上下文:** and a = u + v, b = u -v. This method works very well
- **转写说明:** clean mathematical typography

### F7. mathematical-expression · PDF p.376 · `high`

$$
n^{1 / 2}
$$

- **原始转写:** `n1/2`
- **英文上下文:** if n has a divisor very close to n1/2, as n = 8051 does,
- **转写说明:** clean mathematical typography

### F8. mathematical-expression · PDF p.377 · `high`

$$
\cdot \cdot \cdot _{2} p^{a k}
$$

- **原始转写:** `2· · · pak`
- **英文上下文:** these numbers has product a square. The proof has us associate with each of these numbers, which can be written in the form pa1 1pa2
- **转写说明:** clean mathematical typography

### F9. mathematical-expression · PDF p.377 · `high`

$$
(a_{1}, a_{2},..., a_{k})
$$

- **原始转写:** `(a1, a2,..., ak)`
- **英文上下文:** tor (a1, a2,..., ak). Since squares are detected by all
- **转写说明:** clean mathematical typography

### F10. equation-or-identity · PDF p.377 · `high`

$$
414342\frac{2}{2}_{2}---164916491649 = = = 32 115 200,,,
$$

- **原始转写:** `414342222---164916491649 = = = 32 115 200,,,`
- **英文上下文:** a square, and so be able to use Fermat’s method. Let’s try it:... Well, no squares yet, which is not surprising, since the
- **转写说明:** clean mathematical typography

### F11. equation-or-identity · PDF p.377 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
= 2^{5}3^{0}5^{0}
```

- **原始转写:** `= 253050`
- **英文上下文:** third numbers, which are 32 = 253050and 200 =
- **转写说明:** clean mathematical typography

### F12. mathematical-expression · PDF p.377 · `medium`

$$
(5, 0, 0)
$$

- **原始转写:** `(5, 0, 0)`
- **英文上下文:** 233052, have exponent vectors (5, 0, 0) and (3, 0, 2),
- **转写说明:** fragment, residual prose, or long multi-line expression

### F13. mathematical-expression · PDF p.377 · `medium`

$$
(3, 0, 2),
$$

- **原始转写:** `(3, 0, 2),`
- **英文上下文:** 233052, have exponent vectors (5, 0, 0) and (3, 0, 2),
- **转写说明:** fragment, residual prose, or long multi-line expression

### F14. equation-or-identity · PDF p.377 · `high`

$$
\cdot 200 = 80^{2}
$$

- **原始转写:** `·200 = 802`
- **英文上下文:** square? Yes they do, 32·200 = 802. So, multiplying the
- **转写说明:** clean mathematical typography

### F15. mathematical-expression · PDF p.377 · `medium`

$$
(1, 0, 0)
$$

- **原始转写:** `(1, 0, 0)`
- **英文上下文:** which reduce to (1, 0, 0) and (1, 0, 0), so we see that
- **转写说明:** fragment, residual prose, or long multi-line expression

### F16. mathematical-expression · PDF p.377 · `medium`

$$
(0, 0, 0)
$$

- **原始转写:** `(0, 0, 0)`
- **英文上下文:** the sum of them is (0, 0, 0), which indicates that we
- **转写说明:** fragment, residual prose, or long multi-line expression

### F17. mathematical-expression · PDF p.377 · `high`

$$
(41 \cdot 43)^{2} \equiv 80^{2} (\operatorname{mod} 1649).
$$

- **原始转写:** `(41 · 43)2≡802(mod 1649).`
- **英文上下文:** first and third lines, and treating them as congruences mod 1649, we have That is, we have a pair u, v with u2≡v2(mod 1649). This is not quite the same as having u2-v2= 1649, but
- **转写说明:** clean mathematical typography

### F18. mathematical-expression · PDF p.377 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
u^{2} \equiv v^{2} (
```

- **原始转写:** `u2≡v2(`
- **英文上下文:** That is, we have a pair u, v with u2≡v2(mod 1649).
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F19. equation-or-identity · PDF p.377 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
u^{2}-v^{2} =
```

- **原始转写:** `u2-v2=`
- **英文上下文:** This is not quite the same as having u2-v2= 1649, but
- **转写说明:** expression appears truncated

### F20. mathematical-expression · PDF p.377 · `high`

$$
j^{2} -n
$$

- **原始转写:** `j2-n`
- **英文上下文:** numbers in the sequence j2-n, forms the expo-
- **转写说明:** clean mathematical typography

### F21. equation-or-identity · PDF p.377 · `high`

$$
u^{2}-v^{2} = (u -v)(u + v).
$$

- **原始转写:** `u2-v2= (u -v)(u + v).`
- **英文上下文:** That is, we have a pair u, v with u2≡v2(mod 1649). This is not quite the same as having u2-v2= 1649, but Now maybe 1649 divides one of these factors, but if it does not, then it is split between them, and so a
- **转写说明:** clean mathematical typography

### F22. matrix · PDF p.377 · `high`

$$
f (j)_{j \in M}
$$

- **原始转写:** `j∈Mf (j)`
- **英文上下文:** nent vectors mod 2, and then uses a matrix to find a nonempty subset which adds up to the 0-vector, which then corresponds to a set M for which square.
- **转写说明:** clean mathematical typography

### F23. mathematical-expression · PDF p.377 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
u -v (or u + v
```

- **原始转写:** `u -v (or u + v`
- **英文上下文:** computation of the GCD of u -v (or u + v) with
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F24. equation-or-identity · PDF p.377 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
u = 41\cdot 43 \equiv 114 (
```

- **原始转写:** `u = 41·43 ≡114 (`
- **英文上下文:** u = 41·43 ≡114 (mod 1649), and so we see instantly
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F25. equation-or-identity · PDF p.377 · `high`

$$
f(j) = j^{2} -n.
$$

- **原始转写:** `f(j) = j2-n.`
- **英文上下文:** in with the search for smooth values of f(j) = j2-n.
- **转写说明:** clean mathematical typography

### F26. mathematical-expression · PDF p.377 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
u ̸\equiv \pm v (
```

- **原始转写:** `u ̸≡±v (`
- **英文上下文:** that u ̸≡±v (mod 1649), so we are in business. The
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F27. equation-or-identity · PDF p.377 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
-80 =
```

- **原始转写:** `-80 =`
- **英文上下文:** GCD of 114 -80 = 34 with 1649 is 17. Dividing, we see
- **转写说明:** expression appears truncated

### F28. equation-or-identity · PDF p.377 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
= 17 \cdot
```

- **原始转写:** `= 17 ·`
- **英文上下文:** that 1649 = 17 · 97, and we are done.
- **转写说明:** expression appears truncated

### F29. equation-or-identity · PDF p.377 · `high`

$$
n = 1649
$$

- **原始转写:** `n = 1649`
- **英文上下文:** Can we generalize this? In trying to factor n = 1649
- **转写说明:** clean mathematical typography

### F30. equation-or-identity · PDF p.377 · `high`

$$
f(j) = j^{2} -n
$$

- **原始转写:** `f(j) = j2-n`
- **英文上下文:** nomial f(j) = j2-n for j starting just above√n, and
- **转写说明:** clean mathematical typography

### F31. mathematical-expression · PDF p.377 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
j^{2} \equiv f(j) (
```

- **原始转写:** `j2≡f(j) (`
- **英文上下文:** viewed these as congruences j2≡f(j) (mod n). Then
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F32. mathematical-expression · PDF p.377 · `high`

$$
\frac{\in M}{\in M}_{j j}f(j)j equal
$$

- **原始转写:** `j∈Mj∈Mf(j)j equal`
- **英文上下文:** viewed these as congruences j2≡f(j) (mod n). Then we found a set M of numbers j with split n via the GCD of u -v and n. There is another lesson that we can learn from our
- **转写说明:** clean mathematical typography

### F33. mathematical-expression · PDF p.377 · `high`

$$
u^{2} \equiv v^{2} (\operatorname{mod} n). \text{since} u \not\equiv \pm v (\operatorname{mod} n)
$$

- **原始转写:** `u2≡v2(mod n). Since u ̸≡±v (mod n)`
- **英文上下文:** viewed these as congruences j2≡f(j) (mod n). Then we found a set M of numbers j with split n via the GCD of u -v and n. There is another lesson that we can learn from our
- **转写说明:** clean mathematical typography

### F34. mathematical-expression · PDF p.378 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
u^{k} \equiv 1 (
```

- **原始转写:** `uk≡1 (`
- **英文上下文:** orem there are many numbers u with uk≡1 (mod p)
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F35. mathematical-expression · PDF p.378 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
u^{k} ̸\equiv 1 (
```

- **原始转写:** `uk̸≡1 (`
- **英文上下文:** and uk̸≡1 (mod q). Say you have one of these, and let
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F36. mathematical-expression · PDF p.378 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
n)^{2 / 3} ),
```

- **原始转写:** `n)2/3),`
- **英文上下文:** conjectured time complexity of the type prime p we have the multiplicative group [I.3 §2.1] of the p -1 nonzero residues mod p. Furthermore, when for a value of c slightly below 2. For composite numbers
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F37. mathematical-expression · PDF p.378 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
(c(\log n)^{1 / 3} (
```

- **原始转写:** `(c(log n)1/3(`
- **英文上下文:** conjectured time complexity of the type prime p we have the multiplicative group [I.3 §2.1] of the p -1 nonzero residues mod p. Furthermore, when for a value of c slightly below 2. For composite numbers
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F38. mathematical-expression · PDF p.379 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
x^{3} + ax + b (
```

- **原始转写:** `x3+ ax + b (`
- **英文上下文:** x3+ ax + b (mod p), for given integers a, b with
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F39. mathematical-expression · PDF p.379 · `high`

$$
x^{3} + ax + b
$$

- **原始转写:** `x3+ ax + b`
- **英文上下文:** the property that x3+ ax + b does not have repeated
- **转写说明:** clean mathematical typography

### F40. mathematical-expression · PDF p.379 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
p + 1 + 2\sqrt{}p
```

- **原始转写:** `p + 1 + 2√p`
- **英文上下文:** always lies between p + 1 -2√p and p + 1 + 2√p (see
- **转写说明:** clean mathematical typography

### F41. mathematical-expression · PDF p.379 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
p + 1 -2\sqrt{}p
```

- **原始转写:** `p + 1 -2√p`
- **英文上下文:** always lies between p + 1 -2√p and p + 1 + 2√p (see
- **转写说明:** clean mathematical typography

### F42. mathematical-expression · PDF p.379 · `high`

$$
+_{1} ax_{1} + b
$$

- **原始转写:** `1+ ax1 + b`
- **英文上下文:** choose b so that y2 1is congruent to x3 (mod n). This gives us the curve with coefficients a, b and a point P = (x1, y1) on the curve. One can then
- **转写说明:** clean mathematical typography

### F43. equation-or-identity · PDF p.379 · `high`

$$
P = (x_{1}, y_{1})
$$

- **原始转写:** `P = (x1, y1)`
- **英文上下文:** and a point P = (x1, y1) on the curve. One can then
- **转写说明:** clean mathematical typography

### F44. mathematical-expression · PDF p.379 · `high`

$$
y^{2}z \equiv x^{3} + axz^{2} + bz^{3} (\operatorname{mod} p).
$$

- **原始转写:** `y2z ≡x3+ axz2+ bz3(mod p).`
- **英文上下文:** To see where m comes from it is convenient to consider the curve projectively: we take solutions (x, y, z) The triple (cx, cy, cz) when c ̸= 0 is considered to be the same as (x, y, z). The mysterious point at infinity
- **转写说明:** clean mathematical typography

### F45. mathematical-expression · PDF p.379 · `medium`

$$
(0, 1, 0)
$$

- **原始转写:** `(0, 1, 0)`
- **英文上下文:** is now demystified; it is just (0, 1, 0). And our point P is
- **转写说明:** fragment, residual prose, or long multi-line expression

### F46. mathematical-expression · PDF p.379 · `high`

$$
(x_{1}, y_{1}, 1)
$$

- **原始转写:** `(x1, y1, 1)`
- **英文上下文:** (x1, y1, 1). (This is the mod p version of classical pro-
- **转写说明:** clean mathematical typography

### F47. equation-or-identity · PDF p.379 · `high`

$$
kP = (x_{k}, y_{k}, z_{k})
$$

- **原始转写:** `kP = (xk, yk, zk)`
- **英文上下文:** compute the point kP = (xk, yk, zk). Then the candi-
- **转写说明:** clean mathematical typography

### F48. mathematical-expression · PDF p.379 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
z_{k} \equiv 0 (
```

- **原始转写:** `zk ≡0 (`
- **英文上下文:** point at infinity mod p, then zk ≡0 (mod p), and if it
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F49. mathematical-expression · PDF p.379 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
z_{k} ̸\equiv 0 (
```

- **原始转写:** `zk ̸≡0 (`
- **英文上下文:** is not the point at infinity mod q, then zk ̸≡0 (mod q).
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters


## 定理、命题与理论陈述

### T1. 理论陈述 · PDF p.376-379 · `high`

**中文导读：** 这是“Factoring Composite Numbers”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Our experience with certain factoring algorithms is now so overwhelming that a scientist might claim that a physical law is involved.

### T2. 定理 · PDF p.376-379 · `high`

**中文导读：** 这是“Factoring Composite Numbers”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> It is an easy theorem that some nonempty subset of these numbers has product a square.

### T3. 定理 · PDF p.376-379 · `high`

**中文导读：** 这是“Factoring Composite Numbers”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Unfortunately, we do not have a theorem that tells us, but we IV.3.

### T4. 定理 · PDF p.376-379 · `high`

**中文导读：** 这是“Factoring Composite Numbers”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> First of all, by Fermat’s little theorem there are many numbers u with u k ≡ 1 (mod p) and u k ̸≡ 1 (mod q).

### T5. 公式性陈述 · PDF p.376-379 · `medium`

**中文导读：** 这是“Factoring Composite Numbers”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> We are exploiting the fact that u k is the group identity mod p, but not mod q.

### T6. 猜想 · PDF p.376-379 · `high`

**中文导读：** 这是“Factoring Composite Numbers”条目中的猜想。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> A fairly simple addition law (but not as simple as adding coordinatewise!) makes the elliptic curve into a group, with the point at infinity as the identity (see rational points on curves and the mordell conjecture [V.29]).

### T7. 猜想 · PDF p.376-379 · `high`

**中文导读：** 这是“Factoring Composite Numbers”条目中的猜想。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> We conjecture that the expected time for the elliptic curve method to find the least prime factor p of n is about exp 2 log p log log p arithmetic operations mod n.

### T8. 猜想 · PDF p.376-379 · `high`

**中文导读：** 这是“Factoring Composite Numbers”条目中的猜想。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> What is holding us back from proving this conjecture is not lack of knowledge about elliptic curves, but rather lack of knowledge of the distribution of smooth numbers.


## 数学概念清单

- **光滑数 — smooth numbers** · PDF p.377
- **exponent vec — exponent vec-** · PDF p.377
- **tor — tor** · PDF p.377
- **椭圆曲线 — elliptic curve** · PDF p.378
- **方法 — method** · PDF p.378
- **Scientific — Scientific** · PDF p.378
- **American — American** · PDF p.378
- **数域 sieve — number field sieve** · PDF p.378

## 展开的原书交叉引用

### R1. Groups (I.3 §2.1)

- **对应英文:** Groups
- **图谱节点:** `section-article-i-3-some-fundamental-mathematical-definitions-2-1-groups-0aca589`
- **出现次数:** 1
- **证据 PDF 页:** 378
> 原文在 PDF 第 378 页显式引用“Groups（I.3 §2.1）”。

### R2. Projective Geometry (I.3 §6.7)

- **对应英文:** Projective Geometry
- **图谱节点:** `section-article-i-3-some-fundamental-mathematical-definitions-6-7-projective-geometry-137b1a2`
- **出现次数:** 1
- **证据 PDF 页:** 379
> 原文在 PDF 第 379 页显式引用“Projective Geometry（I.3 §6.7）”。

### R3. 椭圆曲线 (III.21)

- **对应英文:** Elliptic Curves
- **图谱节点:** `concept-elliptic-curves`
- **出现次数:** 1
- **证据 PDF 页:** 379
> 原文在 PDF 第 379 页显式引用“椭圆曲线（III.21）”。

### R4. 欧几里得算法与连分数 (III.22)

- **对应英文:** The Euclidean Algorithm and Continued Fractions
- **图谱节点:** `concept-euclidean-algorithm`
- **出现次数:** 1
- **证据 PDF 页:** 376
> 原文在 PDF 第 376 页显式引用“欧几里得算法与连分数（III.22）”。

### R5. 曲线上的有理点与 Mordell 猜想 (V.29)

- **对应英文:** Rational Points on Curves and the Mordell Conjecture
- **图谱节点:** `result-mordell`
- **出现次数:** 1
- **证据 PDF 页:** 379
> 原文在 PDF 第 379 页显式引用“曲线上的有理点与 Mordell 猜想（V.29）”。

### R6. Weil 猜想 (V.35)

- **对应英文:** The Weil Conjectures
- **图谱节点:** `result-weil`
- **出现次数:** 1
- **证据 PDF 页:** 379
> 原文在 PDF 第 379 页显式引用“Weil 猜想（V.35）”。

### R7. 数学与密码学 (VII.7)

- **对应英文:** Mathematics and Cryptography
- **图谱节点:** `application-cryptography`
- **出现次数:** 1
- **证据 PDF 页:** 376
> 原文在 PDF 第 376 页显式引用“数学与密码学（VII.7）”。


## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
