---
id: section-field-set-theory-2-the-theory-of-transfinite-numbers-befe379
lang: cn
name: 超限数理论
name_other: The Theory of Transfinite Numbers
name_cn: 超限数理论
name_en: The Theory of Transfinite Numbers
kind: section
kind_label: 原文章节
branch: foundations
branch_name: 基础、逻辑与集合
summary: 本节围绕“超限数理论”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“集合论”以及基础、逻辑与集合知识体系中的位置。
summary_cn: 本节围绕“超限数理论”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“集合论”以及基础、逻辑与集合知识体系中的位置。
summary_en: Within “Set Theory,” this section develops the topic's definitions, questions, examples, and conceptual relationships
  for “The Theory of Transfinite Numbers.” It is indexed as part of Foundations, Logic & Set Theory and connected to the source
  hierarchy and every explicit cross-reference detected in the book.
intuition: ''
objects:
- 代数
- cardinality
- subset
- smaller cardinality
- index
- 序数
- ordering
- cardi
- nal
- well-ordered 集合
- limit ordinal
- order isomorphic
- Cartesian product
- 有限
- 连续统假设
- 导数
- 二
- perfect 集合
- being ordinal 数
key_ideas: []
questions:
- 哪些命题能够被证明？
- 公理之间是否相容或独立？
- 无限对象应如何组织？
section: IV.22 §2
book_page: 616
book_page_end: 619
pdf_page: 639
pdf_page_end: 642
author: Joan Bagaria
status: null
status_cn: null
status_en: null
level: 3
value: 2.45
color: '#a78bfa'
keywords:
- 超限数理论
- The Theory of Transfinite Numbers
- IV.22 §2
- 集合论
- Set Theory
- 代数
- cardinality
- subset
- smaller cardinality
- index
- 序数
- ordering
- cardi
- nal
- well-ordered 集合
- limit ordinal
- order isomorphic
- Cartesian product
- 有限
- 连续统假设
- 导数
- 二
- perfect 集合
- being ordinal 数
source_synopsis_en: ''
outline: []
parent: field-set-theory
parent_article: field-set-theory
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: 0c7757392f3cb84a21a69ccaf7941755954a68a95d2a8a770b8c5b7797f632f1
source_character_count: 15793
content_path: cn/foundations/section-field-set-theory-2-the-theory-of-transfinite-numbers-befe379.md
relations:
- target: field-set-theory
  type: belongs_to
  label: 归属
  note: “超限数理论”是“集合论”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: concept-countability
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“超限数理论”显式引用“可数集与不可数集（III.11）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 639
  count: 1
  evidence_en:
  - 'ferent kinds of infinite set: countable and uncountable [III.11]. A countable set is one that can be put into one-to-one
    correspondence with the natural numbers.'
- target: concept-irrational-transcendental
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“超限数理论”显式引用“无理数与超越数（III.41）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 639
  count: 1
  evidence_en:
  - can be of different sizes. This also provided a new proof of the existence of transcendental numbers [III.41]. Recall
    that a real number is called algebraic if it is the
math_content_version: 0.5.0
source_catalog_id: section-field-set-theory-2-the-theory-of-transfinite-numbers-befe379
definition_count: 16
theory_statement_count: 1
formula_count: 42
concept_marker_count: 19
expanded_reference_count: 2
formula_confidence:
  high: 28
  low: 6
  medium: 8
---

# 超限数理论

> English: **The Theory of Transfinite Numbers**

## 概览

本节围绕“超限数理论”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“集合论”以及基础、逻辑与集合知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**基础、逻辑与集合**
- 原书位置：**IV.22 §2**
- 书中页码：**616**
- PDF 页码：**639**
- 作者：**Joan Bagaria**
- 所属文章：**集合论** / Set Theory

## 核心问题

- 哪些命题能够被证明？
- 公理之间是否相容或独立？
- 无限对象应如何组织？

## 直接联系

- **归属** → **集合论**：“超限数理论”是“集合论”之下的原文章节节点。
- **书内交叉引用** → **可数集与不可数集**：原书在“超限数理论”中显式指向“可数集与不可数集”（聚合 1 次）。
- **书内交叉引用** → **无理数与超越数**：原书在“超限数理论”中显式指向“无理数与超越数”（聚合 1 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# The Theory of Transfinite Numbers：完整数学理论卡

> English: **The Theory of Transfinite Numbers**

## 来源与覆盖

- **原书位置:** IV.22 §2
- **数学分支:** foundations
- **定义陈述:** 16
- **理论陈述:** 1
- **公式:** 42
- **概念标记:** 19
- **显式引用:** 2

## 严谨定义与定义性陈述

### D1. 代数

- **英文术语:** algebraic
- **证据位置:** PDF p.639-642; confidence `high`

**中文结构化表述：** 当满足以下条件时，称该对象为“代数”： it is the solution of some polynomial equation a n X n + a n - 1 X n - 1 + · · · + a 1 X + a 0 = 0, where the coefficients a i are integers (and a n √ 2, 4, and the golden ratio, 0)。

**原文严谨表述：**

> Recall that a real number is called algebraic if it is the solution of some polynomial equation a n X n + a n - 1 X n - 1 + · · · + a 1 X + a 0 = 0, where the coefficients a i are integers (and a n √ 2, 4, and the golden ratio, 0).

### D2. 代数

- **英文术语:** algebraic
- **证据位置:** PDF p.639-642; confidence `medium`

**中文结构化表述：** “代数”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> What does it mean to say that there are “more” real numbers than algebraic ones, when there are infinitely many of both?

### D3. cardinality

- **英文术语:** cardinality
- **证据位置:** PDF p.639-642; confidence `medium`

**中文结构化表述：** “cardinality”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> For instance, if we define a one-to-one correspondence between N and Z by taking 0, 1, 2, 3, 4, 5, 6, 7,... to 0, 1, - 1, 2, - 2, 3, - 3,..., then we have not only shown that N and Z have the same cardinality, but also used the obvious ordering on N to define an ordering on Z.

### D4. 有限

- **英文术语:** finite
- **证据位置:** PDF p.639-642; confidence `medium`

**中文结构化表述：** “有限”采用英文陈述中给出的记号。

**原文严谨表述：**

> This is the first infinite ordinal number, which Cantor denoted by ω.

### D5. limit ordinal

- **英文术语:** limit ordinal
- **证据位置:** PDF p.639-642; confidence `medium`

**中文结构化表述：** “limit ordinal”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> We say that ω is a limit ordinal.

### D6. limit ordinal

- **英文术语:** limit ordinal
- **证据位置:** PDF p.639-642; confidence `medium`

**中文结构化表述：** “limit ordinal”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> What we mean by “passing to the limit” is “assigning a new ordinal number to the position in the ordinal sequence that comes straight after all the ordinals obtained so far.” For example, after all the ordinals ω · n + m comes the next limit ordinal, which we write as ω · ω, or ω 2, and we obtain ω 2, ω 2 + 1,..., ω 2 + ω,..., ω 2 + ω · n,..., ω 2 · n,....

### D7. limit ordinal

- **英文术语:** limit ordinal
- **证据位置:** PDF p.639-642; confidence `medium`

**中文结构化表述：** “limit ordinal”采用英文陈述中给出的记号。

**原文严谨表述：**

> 0,1,2,3,4,5,6,..., n,.......... + 1 Figure 1 ω and ω + 1 have the same cardinality. ω ω ωω,... comes the limit ordinal denoted by ε 0.

### D8. well-ordered 集合

- **英文术语:** well-ordered set
- **证据位置:** PDF p.639-642; confidence `medium`

**中文结构化表述：** “well-ordered 集合”的严格含义由下列英文陈述给出。

**原文严谨表述：**

> A critically important property of this ordering is that each ordinal is a well-ordered set, which means that every nonempty subset of it has a least element.

### D9. 序数

- **英文术语:** ordinals
- **证据位置:** PDF p.639-642; confidence `medium`

**中文结构化表述：** “序数”采用英文陈述中给出的记号。

**原文严谨表述：**

> Two important examples of such ordinals are ω, the first infinite ordinal, and the set of all countable ordinals, which Cantor denoted by ω 1.

### D10. 有限

- **英文术语:** finite
- **证据位置:** PDF p.639-642; confidence `medium`

**中文结构化表述：** “有限”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> (If this seems paradoxical, consider the ordinal ω : it is infinite, but all its elements are finite.) Therefore, it is also a cardinal number, and when we consider this aspect of it rather than its order structure we call it ℵ 1, again following Cantor.

### D11. nal

- **英文术语:** nal
- **证据位置:** PDF p.639-642; confidence `medium`

**中文结构化表述：** “nal”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> Similarly, when we think of ω as a cardinal, we call it ℵ 0.

### D12. nal

- **英文术语:** nal
- **证据位置:** PDF p.639-642; confidence `high`

**中文结构化表述：** 原文将该对象命名为“nal”；严格条件见英文陈述。

**原文严谨表述：**

> As an ordinal it is called ω 2 and as a cardinal it is called ℵ 2.

### D13. Cartesian product

- **英文术语:** Cartesian product
- **证据位置:** PDF p.639-642; confidence `high`

**中文结构化表述：** 原文将该对象命名为“Cartesian product”；严格条件见英文陈述。

**原文严谨表述：**

> (For this set, which is called the Cartesian product, we do not need A and B to be disjoint.) The point of these definitions is that they apply just as well to infinite cardinal numbers: just replace m and n in the above definitions by two infinite cardinals κ and λ.

### D14. Cartesian product

- **英文术语:** Cartesian product
- **证据位置:** PDF p.639-642; confidence `high`

**中文结构化表述：** “Cartesian product”按英文陈述中的等式、集合或公理条件定义。

**原文严谨表述：**

> If κ and λ are two cardinals, then κ λ is defined as the cardinality of the Cartesian product of λ copies of any set of cardinality κ.

### D15. Definition 15

- **英文术语:** Definition 15
- **证据位置:** PDF p.639-642; confidence `medium`

**中文结构化表述：** “”的严格含义由下列英文陈述给出。

**原文严谨表述：**

> Thus, 2 ℵ 0 is uncountable, which means that it is greater than or equal to ℵ 1.

### D16. perfect 集合

- **英文术语:** perfect sets
- **证据位置:** PDF p.639-642; confidence `medium`

**中文结构化表述：** “perfect 集合”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> Such sets are called perfect sets and it is not too hard to show that they are either empty or have cardinality 2 ℵ 0.


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. equation-or-identity · PDF p.639 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
= r_{0}.
```

- **原始转写:** `= r0.`
- **英文上下文:** inal proof. Suppose, aiming for a contradiction, that r0, r1, r2,... is an enumeration of R. Let a0 Choose the least k such that a0 < rk and put b0 = rk. Given an and bn, choose the least l such that an <
- **转写说明:** clean mathematical typography

### F2. equation-or-identity · PDF p.639 · `high`

$$
b_{0} = r_{k}.
$$

- **原始转写:** `b0 = rk.`
- **英文上下文:** Choose the least k such that a0 < rk and put b0 = rk.
- **转写说明:** clean mathematical typography

### F3. inequality · PDF p.639 · `high`

$$
a_{0} < r_{k}
$$

- **原始转写:** `a0 < rk`
- **英文上下文:** Choose the least k such that a0 < rk and put b0 = rk.
- **转写说明:** clean mathematical typography

### F4. inequality · PDF p.639 · `high`

$$
r_{l} < b_{n}
$$

- **原始转写:** `rl < bn`
- **英文上下文:** rl < bn, and put an+1 = rl. And choose the least m
- **转写说明:** clean mathematical typography

### F5. equation-or-identity · PDF p.639 · `high`

$$
a_{n + 1} = r_{l}
$$

- **原始转写:** `an+1 = rl`
- **英文上下文:** rl < bn, and put an+1 = rl. And choose the least m
- **转写说明:** clean mathematical typography

### F6. inequality · PDF p.639 · `high`

$$
a_{n + 1} < r_{m} < b_{n}
$$

- **原始转写:** `an+1 < rm < bn`
- **英文上下文:** Given an and bn, choose the least l such that an < rl < bn, and put an+1 = rl. And choose the least m let a be the limit of the an. Then a is a real number different from rn, for all n, contradicting our assump-
- **转写说明:** clean mathematical typography

### F7. limit · PDF p.639 · `high`

$$
b_{n + 1} = r_{m}
$$

- **原始转写:** `bn+1 = rm`
- **英文上下文:** Given an and bn, choose the least l such that an < rl < bn, and put an+1 = rl. And choose the least m let a be the limit of the an. Then a is a real number different from rn, for all n, contradicting our assump-
- **转写说明:** clean mathematical typography

### F8. inequality · PDF p.639 · `high`

$$
a_{0} < a_{1} < a_{2} < \cdot \cdot \cdot < b_{2} < b_{1} < b_{0}
$$

- **原始转写:** `a0 < a1 < a2 < · · · < b2 < b1 < b0`
- **英文上下文:** Given an and bn, choose the least l such that an < rl < bn, and put an+1 = rl. And choose the least m let a be the limit of the an. Then a is a real number different from rn, for all n, contradicting our assump-
- **转写说明:** clean mathematical typography

### F9. definition · PDF p.639 · `high`

$$
a_{n}X^{n} + a_{n - 1} X^{n - 1} + \cdot \cdot \cdot + a_{1}X + a_{0} = 0,
$$

- **原始转写:** `anXn+ an-1Xn-1+ · · · + a1X + a0 = 0,`
- **英文上下文:** Recall that a real number is called algebraic if it is the solution of some polynomial equation where the coefficients ai are integers (and an √
- **转写说明:** clean mathematical typography

### F10. mathematical-expression · PDF p.639 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
(_{2}1 +
```

- **原始转写:** `2(1 +`
- **英文上下文:** 0). Thus, numbers like √ 5), are algebraic. A transcendental number is one that is not algebraic.
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F11. inequality · PDF p.639 · `high`

$$
\mathbb{R}^{n}, n \ge
$$

- **原始转写:** `Rn, n ⩾`
- **英文上下文:** between any two of the sets Rn, n ⩾1, and even RN,
- **转写说明:** clean mathematical typography

### F12. mathematical-expression · PDF p.639 · `medium`

$$
{1, 2,..., n}
$$

- **原始转写:** `{1, 2,..., n}`
- **英文上下文:** about the set {1, 2,..., n}. Sometimes all we care about
- **转写说明:** fragment, residual prose, or long multi-line expression

### F13. mathematical-expression · PDF p.639 · `high`

$$
|a_{n}| + |a_{n - 1} | + \cdot \cdot \cdot + |a_{0}| + n
$$

- **原始转写:** `|an| + |an-1| + · · · + |a0| + n`
- **英文上下文:** numbers. Given a polynomial equation as above, let the number be called its index. It is easy to see that for every k > 0 there are only a finite number of equations of index
- **转写说明:** clean mathematical typography

### F14. equation-or-identity · PDF p.639 · `high`

$$
X = 0,
$$

- **原始转写:** `X = 0,`
- **英文上下文:** 3 with strictly positive an, namely, X2= 0, 2X = 0,
- **转写说明:** clean mathematical typography

### F15. equation-or-identity · PDF p.639 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
X +1 =
```

- **原始转写:** `X +1 =`
- **英文上下文:** X +1 = 0, and X -1 = 0, which have as solutions 0, -1,
- **转写说明:** expression appears truncated

### F16. equation-or-identity · PDF p.639 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
X -1 =
```

- **原始转写:** `X -1 =`
- **英文上下文:** X +1 = 0, and X -1 = 0, which have as solutions 0, -1,
- **转写说明:** expression appears truncated

### F17. mathematical-expression · PDF p.640 · `medium`

$$
0, 1, -1, 2, -2, 3, -3,...
$$

- **原始转写:** `0, 1, -1, 2, -2, 3, -3,...`
- **英文上下文:** 0, 1, -1, 2, -2, 3, -3,..., then we have not only shown
- **转写说明:** fragment, residual prose, or long multi-line expression

### F18. mathematical-expression · PDF p.640 · `medium`

$$
[0, 1]
$$

- **原始转写:** `[0, 1]`
- **英文上下文:** the unit interval [0, 1]. Cantor’s argument given above
- **转写说明:** fragment, residual prose, or long multi-line expression

### F19. mathematical-expression · PDF p.640 · `medium`

$$
{0, 1,..., n -1}
$$

- **原始转写:** `{0, 1,..., n -1}`
- **英文上下文:** ber n is identified with the set {0, 1,..., n -1} (which
- **转写说明:** fragment, residual prose, or long multi-line expression

### F20. mathematical-expression · PDF p.640 · `high`

$$
{0, 1, 2, 3,..., \omega, \omega + 1, \omega + 2}
$$

- **原始转写:** `{0, 1, 2, 3,..., ω, ω + 1, ω + 2}`
- **英文上下文:** has cardinality n) and the ordinal ω + 3 is identified finite ordinals come in: they are a continuation of the sequence 0, 1, 2, 3,... “beyond infinity,” and they can of ordinals in this way, then the ordering on the set of
- **转写说明:** clean mathematical typography

### F21. mathematical-expression · PDF p.640 · `medium`

$$
{0, 1, 2,... } \text{and} {0, 1, 2,..., \omega }
$$

- **原始转写:** `{0, 1, 2,...} and {0, 1, 2,..., ω}`
- **英文上下文:** sequence of ordinal numbers begins as follows: ordinals ω and ω + 1 are different but the correspond- 0, 1, 2, 3, 4, 5, 6, 7,..., ω, ω + 1, ω + 2, ω + 3,.... cardinality, as figure 1 shows. In fact, all sets that can be
- **转写说明:** fragment, residual prose, or long multi-line expression

### F22. limit · PDF p.640 · `high`

$$
0, 1, 2, 3, 4, 5, 6, 7,..., \omega, \omega + 1, \omega + 2, \omega + 3,....
$$

- **原始转写:** `0, 1, 2, 3, 4, 5, 6, 7,..., ω, ω + 1, ω + 2, ω + 3,....`
- **英文上下文:** ordinals ω and ω + 1 are different but the corresponding sets {0, 1, 2,...} and {0, 1, 2,..., ω} have the same cardinality, as figure 1 shows. In fact, all sets that can be After this comes the next limit ordinal, which it seems
- **转写说明:** clean mathematical typography

### F23. mathematical-expression · PDF p.640 · `medium`

$$
\omega \cdot 2.
$$

- **原始转写:** `ω · 2.`
- **英文上下文:** natural to call ω + ω, and which we can write as ω · 2.
- **转写说明:** fragment, residual prose, or long multi-line expression

### F24. mathematical-expression · PDF p.640 · `high`

$$
\omega \cdot 2, \omega \cdot 2 + 1, \omega \cdot 2 + 2,..., \omega \cdot n,..., \omega \cdot n + m,....
$$

- **原始转写:** `ω · 2, ω · 2 + 1, ω · 2 + 2,..., ω · n,..., ω · n + m,....`
- **英文上下文:** The sequence continues as nals different? The point is that although two sets such as {0, 1, 2,...} and {0, 1, 2,..., ω} have the same cardi- As this discussion indicates, there are two basic rules
- **转写说明:** clean mathematical typography

### F25. inequality · PDF p.640 · `high`

$$
\phi (x) < \phi (y)
$$

- **原始转写:** `φ(x) < φ(y)`
- **英文上下文:** φ(x) < φ(y) whenever x < y. Thus, they are the same
- **转写说明:** clean mathematical typography

### F26. limit · PDF p.640 · `high`

$$
\omega \cdot n + m
$$

- **原始转写:** `ω · n + m`
- **英文上下文:** ω · n + m comes the next limit ordinal, which we write
- **转写说明:** clean mathematical typography

### F27. limit · PDF p.640 · `high`

$$
\omega \cdot \omega, \text{or} \omega ^{2}
$$

- **原始转写:** `ω · ω, or ω2`
- **英文上下文:** ω · n + m comes the next limit ordinal, which we write nal number is that it is an ordinal number that is bigof such ordinals are ω, the first infinite ordinal, and the set of all countable ordinals, which Cantor denoted
- **转写说明:** clean mathematical typography

### F28. limit · PDF p.640 · `high`

$$
\omega ^{2}, \omega ^{2} + 1,..., \omega ^{2} + \omega,..., \omega ^{2} + \omega \cdot n,..., \omega ^{2} \cdot n,....
$$

- **原始转写:** `ω2, ω2+ 1,..., ω2+ ω,..., ω2+ ω · n,..., ω2· n,....`
- **英文上下文:** ω · n + m comes the next limit ordinal, which we write nal number is that it is an ordinal number that is bigof such ordinals are ω, the first infinite ordinal, and the set of all countable ordinals, which Cantor denoted
- **转写说明:** clean mathematical typography

### F29. limit · PDF p.640 · `high`

$$
\omega ^{3}, \omega ^{3} + 1,..., \omega ^{3} + \omega,..., \omega ^{3} + \omega ^{2},..., \omega ^{3} \cdot n,....
$$

- **原始转写:** `ω3, ω3+ 1,..., ω3+ ω,..., ω3+ ω2,..., ω3· n,....`
- **英文上下文:** Eventually, we reach ω3and the sequence continues as by ω1. The second of these is the first uncountable ordinal: uncountable since it cannot include itself as The next limit ordinal is ω4, and so on. The first limit
- **转写说明:** clean mathematical typography

### F30. mathematical-expression · PDF p.641 · `medium`

$$
{0, 1}
$$

- **原始转写:** `{0, 1}`
- **英文上下文:** of functions from N to the set {0, 1}. If f is such a
- **转写说明:** fragment, residual prose, or long multi-line expression

### F31. equation-or-identity · PDF p.641 · `high`

$$
x =_{n \in \mathbb{N}} f (n)2^{- (n + 1 )},
$$

- **原始转写:** `x =n∈Nf (n)2-(n+1),`
- **英文上下文:** expansion of the number \sum which belongs to the closed interval [0, 1]. (The power is 2-(n+1)rather than 2-nbecause we are using the con-
- **转写说明:** clean mathematical typography

### F32. mathematical-expression · PDF p.641 · `high`

$$
-(n+1)
$$

- **原始转写:** `-(n+1)`
- **英文上下文:** is 2-(n+1)rather than 2-nbecause we are using the con-
- **转写说明:** clean mathematical typography

### F33. mathematical-expression · PDF p.641 · `high`

$$
\aleph _{0}, \aleph _{1},..., \aleph _{\omega}, \aleph _{\omega + 1},..., \aleph _{\omega \omega},...,
$$

- **原始转写:** `ℵ0, ℵ1,..., ℵω, ℵω+1,..., ℵωω,...,`
- **英文上下文:** also produce the sequence of infinite, or transfinite, cardinals: ℵω1,..., ℵω2,..., ℵωω,.... Given two natural numbers, we can calculate their
- **转写说明:** clean mathematical typography

### F34. mathematical-expression · PDF p.641 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
{0} \cup {1,^{1}
```

- **原始转写:** `{0} ∪{1,1`
- **英文上下文:** can find a small neighborhood around x that contains no other points in X. For example, if X is the 2, 1 3,...}, then all points in X are isolated
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F35. mathematical-expression · PDF p.641 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
, . . ._{3} }
```

- **原始转写:** `3,...}`
- **英文上下文:** 3,...}, then all points in X are isolated
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F36. mathematical-expression · PDF p.641 · `medium`

$$
{0}.
$$

- **原始转写:** `{0}.`
- **英文上下文:** except for 0, so the derivative of X is the set {0}.
- **转写说明:** fragment, residual prose, or long multi-line expression

### F37. equation-or-identity · PDF p.641 · `high`

$$
X^{0} = X
$$

- **原始转写:** `X0= X`
- **英文上下文:** repeatedly. If we set X0= X, then we obtain a sequence
- **转写说明:** clean mathematical typography

### F38. mathematical-expression · PDF p.641 · `high`

$$
X^{n + 1}
$$

- **原始转写:** `Xn+1`
- **英文上下文:** X0⊇X1⊇X2⊇· · ·, where Xn+1is the derivative
- **转写说明:** clean mathematical typography

### F39. mathematical-expression · PDF p.641 · `low`

$$
X^{0} \supseteq X^{1} \supseteq X^{2} \supseteq \cdot \cdot \cdot
$$

- **原始转写:** `X0⊇X1⊇X2⊇· · ·`
- **英文上下文:** X0⊇X1⊇X2⊇· · ·, where Xn+1is the derivative
- **转写说明:** expression appears truncated

### F40. definition · PDF p.641 · `high`

$$
X^{\omega + 1}
$$

- **原始转写:** `Xω+1`
- **英文上下文:** we do that, then we can define Xω+1to be the deriva-
- **转写说明:** clean mathematical typography

### F41. definition · PDF p.641 · `high`

$$
\aleph _{\alpha} + \aleph _{\beta} = \aleph _{\alpha}\aleph _{\beta} = \max(\aleph _{\alpha}, \aleph _{\beta}) = \aleph _{\max (\alpha,\beta )}.
$$

- **原始转写:** `ℵα + ℵβ = ℵαℵβ = max(ℵα, ℵβ) = ℵmax(α,β).`
- **英文上下文:** nals is very simple, however. It turns out that for all transfinite cardinals ℵα and ℵβ, However, it is also possible to define cardinal exponentiation, and for this the picture changes completely.
- **转写说明:** clean mathematical typography

### F42. equation-or-identity · PDF p.641 · `high`

$$
X^{\alpha} = X^{\alpha + 1}
$$

- **原始转写:** `Xα= Xα+1`
- **英文上下文:** that Xα= Xα+1. It is easy to show that each Xβin the
- **转写说明:** clean mathematical typography


## 定理、命题与理论陈述

### T1. 理论陈述 · PDF p.639-642 · `medium`

**中文导读：** 这是“The Theory of Transfinite Numbers”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Cantor’s argument given above shows that no matter how we assign numbers in this interval to the numbers 0, 1, 2, 3, etc., we will run out of natural numbers before we have counted all points.


## 数学概念清单

- **代数 — algebraic** · PDF p.639
- **cardinality — cardinality** · PDF p.639
- **subset — subset** · PDF p.639
- **smaller cardinality — smaller cardinality** · PDF p.639
- **index — index** · PDF p.639
- **序数 — ordinals** · PDF p.639
- **ordering — ordering** · PDF p.639
- **cardi — cardi-** · PDF p.639
- **nal — nal** · PDF p.639
- **well-ordered 集合 — well-ordered set** · PDF p.640
- **limit ordinal — limit ordinal** · PDF p.640
- **order isomorphic — order isomorphic** · PDF p.640
- **Cartesian product — Cartesian product** · PDF p.641
- **有限 — finite** · PDF p.641
- **连续统假设 — continuum hypothesis** · PDF p.641
- **导数 — derivative** · PDF p.641
- **二 — two** · PDF p.641
- **perfect 集合 — perfect sets** · PDF p.642
- **being ordinal 数 — being an ordinal number** · PDF p.642

## 展开的原书交叉引用

### R1. 可数集与不可数集 (III.11)

- **对应英文:** Countable and Uncountable Sets
- **图谱节点:** `concept-countability`
- **出现次数:** 1
- **证据 PDF 页:** 639
> 原文在 PDF 第 639 页显式引用“可数集与不可数集（III.11）”。

### R2. 无理数与超越数 (III.41)

- **对应英文:** Irrational and Transcendental Numbers
- **图谱节点:** `concept-irrational-transcendental`
- **出现次数:** 1
- **证据 PDF 页:** 639
> 原文在 PDF 第 639 页显式引用“无理数与超越数（III.41）”。


## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
