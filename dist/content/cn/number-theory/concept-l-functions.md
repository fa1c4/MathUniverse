---
id: concept-l-functions
lang: cn
name: L 函数
name_other: L-Functions
name_cn: L 函数
name_en: L-Functions
kind: concept
kind_label: 数学概念
branch: number-theory
branch_name: 数论
summary: 由算术数据构造的复解析函数，其零点和特殊值编码深刻数论信息。
summary_cn: 由算术数据构造的复解析函数，其零点和特殊值编码深刻数论信息。
summary_en: L-Functions is presented as a central concept associated with Number Theory. The knowledge card records its mathematical
  role, motivating questions, representative structure, and links to neighboring topics.
intuition: ''
objects:
- Kevin Buzzard
- 一
- Dirichlet series
- 函数
- Euler product
- multiplicative
- 复
- any
- meromorphic continua
- tion
- 非
- functional 方程
key_ideas: []
questions:
- 整数解是否存在？
- 素数如何分布？
section: III.47
book_page: 228
book_page_end: 229
pdf_page: 251
pdf_page_end: 252
author: Kevin Buzzard
status: null
status_cn: null
status_en: null
level: 2
value: 3.2
color: '#facc15'
keywords:
- L 函数
- L-Functions
- III.47
- 数论
- Number Theory
- Kevin Buzzard
- 一
- Dirichlet series
- 函数
- Euler product
- multiplicative
- 复
- any
- meromorphic continua
- tion
- 非
- functional 方程
source_synopsis_en: L-Functions is presented as a central concept associated with Number Theory. The knowledge card records
  its mathematical role, motivating questions, representative structure, and links to neighboring topics.
outline:
- number: '1'
  title_en: How Can We “Package” a Sequence of Numbers?
  title_cn: 如何“封装”一个数列？
  pdf_page: 251
  book_page: 228
- number: '2'
  title_en: What Good Properties Might L(s) Have?
  title_cn: L(s) 可能具有哪些良好性质？
  pdf_page: 251
  book_page: 228
- number: '3'
  title_en: What Is the Point of L -Functions?
  title_cn: L-函数有何意义？
  pdf_page: 252
  book_page: 229
parent: null
parent_article: null
content_status: deep-source-theory-card
translation_quality: curated
source_kind: null
source_sha256: da862da4c238b54eb6e8d8adf6a6d280a499b3c9961662bb2cba2fafdd5a1614
source_character_count: null
content_path: cn/number-theory/concept-l-functions.md
relations:
- target: branch-number-theory
  type: belongs_to
  label: 归属
  note: L 函数在本图中主要归入数论。
  directed: true
  weight: 0.55
  hidden: true
  layer: curated
- target: result-bsd
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“L 函数”显式引用“Birch–Swinnerton-Dyer 猜想（V.4）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 252
  count: 1
  evidence_en:
  - its L -function. One basic example of this phenomenon is the birch-swinnerton-dyer conjecture [V.4], a weak form of which
    states that the L -function associ-
- target: concept-elliptic-curves
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“L 函数”显式引用“椭圆曲线（III.21）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 252
  count: 1
  evidence_en:
  - (1) defines an elliptic curve [III.21], and associated with it there is a natural sequence a 1 , a 2 , . . . (where a
    n is
- target: result-fermat-last
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“L 函数”显式引用“费马大定理（V.10）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 252
  count: 1
  evidence_en:
  - of Wiles, Taylor, and others that grew out of the proof of fermat’s last theorem [V.10]. What Is the Point of L -Functions?
- target: section-field-arithmetic-geometry-5-1-from-fermat-to-birch-swinnerton-dyer-868d138
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“L 函数”显式引用“From Fermat to Birch-Swinnerton-Dyer（IV.5 §5.1）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 252
  count: 1
  evidence_en:
  - at least when n is prime—see arithmetic geometry [IV.5 §5.1] for more details). However, it was an open problem for years
    to establish the existence of a mero-
- target: concept-generating-functions
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“L 函数”显式引用“生成函数（III.32）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 251
  count: 1
  evidence_en:
  - One standard technique is to use a generating function [III.32], but here is another way, which has proved very fruitful
    in number theory and elsewhere. Given a
- target: section-article-i-3-some-fundamental-mathematical-definitions-5-6-holomorphic-functions-bc85223
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“L 函数”显式引用“Holomorphic Functions（I.3 §5.6）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 251
  count: 1
  evidence_en:
  - sufficiently large real part. Moreover, it defines a holomorphic function [I.3 §5.6] in the region of the complex plane
    where the sum converges. For example, the
- target: result-pnt-rh
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“L 函数”显式引用“素数定理与黎曼猜想（V.26）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 252
  count: 1
  evidence_en:
  - we should briefly mention the riemann hypothesis [V.26], a conjecture which states that, once one has extended ζ(s) to
    a function on the whole complex
- target: section-field-analytic-number-theory-4-primes-in-arithmetic-progressions-7c0f611
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“L 函数”显式引用“Primes in Arithmetic Progressions（IV.2 §4）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 252
  count: 1
  evidence_en:
  - are infinitely many primes in a general arithmetic progression (see analytic number theory [IV.2 §4]). In fact, although
    the Riemann hypothesis is still an open
- target: section-field-analytic-number-theory-3-the-analysis-in-analytic-number-theory-2e2ebee
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“L 函数”显式引用“The “Analysis” in Analytic Number Theory（IV.2 §3）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 251
  count: 1
  evidence_en:
  - a n = 1 for all n , then the resulting function L(s) is the famous riemann zeta function [IV.2 §3] ζ(s) = 1 - s + 2 -
    s + 3 - s + · · · , which converges when s > 1 and
math_content_version: 0.5.0
source_catalog_id: concept-l-functions
definition_count: 5
theory_statement_count: 5
formula_count: 25
concept_marker_count: 12
expanded_reference_count: 9
formula_confidence:
  high: 13
  low: 8
  medium: 4
---

# L 函数

> English: **L-Functions**

## 概览

由算术数据构造的复解析函数，其零点和特殊值编码深刻数论信息。

## 知识地图坐标

- 类型：**数学概念**
- 分支：**数论**
- 原书位置：**III.47**
- 书中页码：**228**
- PDF 页码：**251**
- 作者：**Kevin Buzzard**

## 核心问题

- 整数解是否存在？
- 素数如何分布？

## 原文章节结构

- **1 如何“封装”一个数列？** （PDF p.251）
- **2 L(s) 可能具有哪些良好性质？** （PDF p.251）
- **3 L-函数有何意义？** （PDF p.252）

## 直接联系

- **归属** → **数论**：L 函数在本图中主要归入数论。
- **书内交叉引用** → **Birch–Swinnerton-Dyer 猜想**：原书在“L 函数”中显式指向“Birch–Swinnerton-Dyer 猜想”（聚合 1 次）。
- **书内交叉引用** → **椭圆曲线**：原书在“L 函数”中显式指向“椭圆曲线”（聚合 1 次）。
- **书内交叉引用** → **费马大定理**：原书在“L 函数”中显式指向“费马大定理”（聚合 1 次）。
- **书内交叉引用** → **从费马到伯奇–斯温纳顿-戴尔**：原书在“L 函数”中显式指向“从费马到伯奇–斯温纳顿-戴尔”（聚合 1 次）。
- **书内交叉引用** → **生成函数**：原书在“L 函数”中显式指向“生成函数”（聚合 1 次）。
- **书内交叉引用** → **全纯函数**：原书在“L 函数”中显式指向“全纯函数”（聚合 1 次）。
- **书内交叉引用** → **素数定理与黎曼猜想**：原书在“L 函数”中显式指向“素数定理与黎曼猜想”（聚合 1 次）。
- **书内交叉引用** → **算术级数中的素数**：原书在“L 函数”中显式指向“算术级数中的素数”（聚合 1 次）。
- **书内交叉引用** → **解析数论中的“分析”**：原书在“L 函数”中显式指向“解析数论中的“分析””（聚合 1 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# L 函数：完整数学理论卡

> English: **L-Functions**

## 来源与覆盖

- **原书位置:** III.47
- **数学分支:** number-theory
- **定义陈述:** 5
- **理论陈述:** 5
- **公式:** 25
- **概念标记:** 12
- **显式引用:** 9

## 严谨定义与定义性陈述

### D1. Dirichlet series

- **英文术语:** Dirichlet series
- **证据位置:** PDF p.251-252; confidence `medium`

**中文结构化表述：** “Dirichlet series”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> Given a sequence a 1, a 2, a 3,..., we define the Dirichlet series L(s) = a 1 1 s + a 2 2 s + a 3 3 s + · · · ∑ a n /n s. = n ⩾ 1 Here, s could be a positive integer, or a real number, for example.

### D2. multiplicative

- **英文术语:** multiplicative
- **证据位置:** PDF p.251-252; confidence `medium`

**中文结构化表述：** “multiplicative”的严格含义由下列英文陈述给出。

**原文严谨表述：**

> The existence of such an expansion is closely related to, but a little stronger than, the property that the sequence a 1, a 2,... should a m a n be multiplicative, which means that a mn = whenever m and n are coprime.

### D3. tion

- **英文术语:** tion
- **证据位置:** PDF p.251-252; confidence `medium`

**中文结构化表述：** “tion”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> This phenomenon is known as meromorphic continuation of the zeta function.

### D4. functional 方程

- **英文术语:** functional equation
- **证据位置:** PDF p.251-252; confidence `high`

**中文结构化表述：** 原文将该对象命名为“functional 方程”；严格条件见英文陈述。

**原文严谨表述：**

> This relation is called the functional equation of the zeta function, and any Dirichlet series worthy of the name L -function should also have an analogous property.

### D5. 函数

- **英文术语:** -function
- **证据位置:** PDF p.251-252; confidence `medium`

**中文结构化表述：** 函数 的充要条件为：(1) has infinitely many solutions such that both x and y are rational numbers。

**原文严谨表述：**

> One basic example of this phenomenon is the birch-swinnerton-dyer conjecture [V.4], a weak form of which states that the L -function associated with equation (1) should vanish at s = 1 if and only if (1) has infinitely many solutions such that both x and y are rational numbers.


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. equation-or-identity · PDF p.251 · `high`

$$
\zeta (2) = \pi ^{2}/6,
$$

- **原始转写:** `ζ(2) = π2/6,`
- **英文上下文:** III. Mathematical Concepts among others (there is one for each even number): ζ(4) = π4/90, 691π12
- **转写说明:** clean mathematical typography

### F2. equation-or-identity · PDF p.251 · `high`

$$
\zeta (4) = \pi ^{4}/90,
$$

- **原始转写:** `ζ(4) = π4/90,`
- **英文上下文:** among others (there is one for each even number): ζ(2) = π2/6, 691π12 638 512 875.
- **转写说明:** clean mathematical typography

### F3. equation-or-identity · PDF p.251 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
\zeta (12) =
```

- **原始转写:** `ζ(12) =`
- **英文上下文:** 691π12 638 512 875. Thus, even a sequence as simple as 1, 1, 1,... leads us to some natural questions that cry out to be answered.
- **转写说明:** expression appears truncated

### F4. mathematical-expression · PDF p.251 · `medium`

$$
L-function of X.
$$

- **原始转写:** `L-function of X.`
- **英文上下文:** that the associated Dirichlet series L(s) shares the good properties of the zeta function, then L(s) will be called What Good Properties Might L(s) Have? One can check that the zeta function can also be
- **转写说明:** fragment, residual prose, or long multi-line expression

### F5. equation-or-identity · PDF p.251 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
\zeta (s) =
```

- **原始转写:** `ζ(s) =`
- **英文上下文:** expressed as an infinite product over primes ζ(s) =
- **转写说明:** expression appears truncated

### F6. mathematical-expression · PDF p.251 · `high`

$$
2, 6.023 \times 10^{23},....
$$

- **原始转写:** `2, 6.023 × 1023,....`
- **英文上下文:** Suppose we are given a sequence of numbers such as √ π, How can we package up this sequence into one object
- **转写说明:** clean mathematical typography

### F7. mathematical-expression · PDF p.251 · `high`

$$
(_{p}1 -p^{- s} )^{- 1}
$$

- **原始转写:** `p(1 -p-s)-1`
- **英文上下文:** p(1 -p-s)-1. The product is usually referred to as
- **转写说明:** clean mathematical typography

### F8. definition · PDF p.251 · `high`

$$
1_{s} + a^{2}
$$

- **原始转写:** `1s + a2`
- **英文上下文:** sequence a1, a2, a3,..., we define the Dirichlet series L(s) =a1 2s + a3 3s + · · ·
- **转写说明:** clean mathematical typography

### F9. definition · PDF p.251 · `high`

$$
L(s) =a^{1}
$$

- **原始转写:** `L(s) =a1`
- **英文上下文:** very fruitful in number theory and elsewhere. Given a sequence a1, a2, a3,..., we define the Dirichlet series 1s + a2 2s + a3
- **转写说明:** clean mathematical typography

### F10. mathematical-expression · PDF p.251 · `high`

$$
2_{s} + a^{3}
$$

- **原始转写:** `2s + a3`
- **英文上下文:** L(s) =a1 1s + a2 3s + · · · \sum
- **转写说明:** clean mathematical typography

### F11. inequality · PDF p.251 · `low`

$$
a_{n \ge 1 n}/n^{s}.3^{s} + \cdot \cdot \cdot
$$

- **原始转写:** `n⩾1an/ns.3s + · · ·`
- **英文上下文:** 1s + a2 2s + a3 Here, s could be a positive integer, or a real number, for example. As long as our sequence a1, a2,... does not
- **转写说明:** expression appears truncated

### F12. inequality · PDF p.251 · `high`

$$
(s) >
$$

- **原始转写:** `(s) >`
- **英文上下文:** every s such that Re(s) > 1. A standard fact about the
- **转写说明:** clean mathematical typography

### F13. mathematical-expression · PDF p.251 · `medium`

$$
s \ne 1.
$$

- **原始转写:** `s ≠1.`
- **英文上下文:** morphic function of s for any complex number s ≠1.
- **转写说明:** fragment, residual prose, or long multi-line expression

### F14. mathematical-expression · PDF p.251 · `low`

$$
+x +x^{2}+x^{3}+\cdot \cdot \cdot
$$

- **原始转写:** `+x +x2+x3+· · ·`
- **英文上下文:** infinite sum 1+x +x2+x3+· · · converges only when
- **转写说明:** expression appears truncated

### F15. equation-or-identity · PDF p.251 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
\zeta (s) =
```

- **原始转写:** `ζ(s) =`
- **英文上下文:** the famous riemann zeta function [IV.2 §3] ζ(s) =
- **转写说明:** expression appears truncated

### F16. mathematical-expression · PDF p.251 · `low`

$$
1^{- s} + 2^{- s} + 3^{- s} + \cdot \cdot \cdot
$$

- **原始转写:** `1-s+ 2-s+ 3-s+ · · ·`
- **英文上下文:** an = 1 for all n, then the resulting function L(s) is the famous riemann zeta function [IV.2 §3] ζ(s) = was shown by Euler to satisfy the following identities, III. Mathematical Concepts
- **转写说明:** expression appears truncated

### F17. mathematical-expression · PDF p.251 · `medium`

$$
/(1 -x)
$$

- **原始转写:** `/(1 -x)`
- **英文上下文:** |x| < 1 but, when rewritten as 1/(1 -x), has a natural
- **转写说明:** fragment, residual prose, or long multi-line expression

### F18. inequality · PDF p.251 · `high`

$$
|x| <
$$

- **原始转写:** `|x| <`
- **英文上下文:** |x| < 1 but, when rewritten as 1/(1 -x), has a natural
- **转写说明:** clean mathematical typography

### F19. inequality · PDF p.252 · `high`

$$
(s) < 1
$$

- **原始转写:** `(s) < 1`
- **英文上下文:** plane, the complex numbers s such that 0 < Re(s) < 1
- **转写说明:** clean mathematical typography

### F20. mathematical-expression · PDF p.252 · `medium`

$$
\zeta (1 -s).
$$

- **原始转写:** `ζ(1 -s).`
- **英文上下文:** a relatively simple formula relating ζ(s) and ζ(1 -s).
- **转写说明:** fragment, residual prose, or long multi-line expression

### F21. mathematical-expression · PDF p.252 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
a_{1}, a_{2}, . . . .)
```

- **原始转写:** `a1, a2,....)`
- **英文上下文:** the time of writing it remains open. is the Dirichlet series associated with the series of III.48 There are many examples of Dirichlet series arising
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F22. mathematical-expression · PDF p.252 · `high`

$$
x^{3} + Ax + B
$$

- **原始转写:** `x3+ Ax + B`
- **英文上下文:** x3+ Ax + B are distinct, then the equation
- **转写说明:** clean mathematical typography

### F23. equation-or-identity · PDF p.252 · `high`

$$
y^{2} = x^{3} + Ax + B
$$

- **原始转写:** `y2= x3+ Ax + B`
- **英文上下文:** and the symmetries of a given mathematical structure form a group. Some mathematical structures are so (1) symmetrical that they have not just a finite number
- **转写说明:** clean mathematical typography

### F24. equation-or-identity · PDF p.252 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
R_{\theta}R_{\varphi} =
```

- **原始转写:** `RθRϕ =`
- **英文上下文:** by θ, then the group operation is given by RθRϕ =
- **转写说明:** expression appears truncated

### F25. mathematical-expression · PDF p.252 · `high`

$$
R_{\theta + \varphi}
$$

- **原始转写:** `Rθ+ϕ`
- **英文上下文:** Rθ+ϕ, where R2π is understood to equal R0, the identity
- **转写说明:** clean mathematical typography


## 定理、命题与理论陈述

### T1. 猜想 · PDF p.251-252 · `high`

**中文导读：** 这是“L 函数”条目中的猜想。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> While on the subject of meromorphic continuation, we should briefly mention the riemann hypothesis [V.26], a conjecture which states that, once one has extended ζ(s) to a function on the whole complex plane, the complex numbers s such that 0 < Re (s) < 1 and ζ(s) = 0 all have real part equal to 1 2.

### T2. 公式性陈述 · PDF p.251-252 · `medium`

**中文导读：** 这是“L 函数”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> The final property we shall emphasize is that there is a relatively simple formula relating ζ(s) and ζ(1 - s).

### T3. 定理 · PDF p.251-252 · `high`

**中文导读：** 这是“L 函数”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> However, it was an open problem for years to establish the existence of a meromorphic continuation of the associated Dirichlet series L(s) to the complex plane: it is now known to exist (and indeed to have no poles) as a consequence of the work of Wiles, Taylor, and others that grew out of the proof of fermat’s last theorem [V.10].

### T4. 猜想 · PDF p.251-252 · `high`

**中文导读：** 这是“L 函数”条目中的猜想。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> One basic example of this phenomenon is the birch-swinnerton-dyer conjecture [V.4], a weak form of which states that the L -function associated with equation (1) should vanish at s = 1 if and only if (1) has infinitely many solutions such that both x and y are rational numbers.

### T5. 猜想 · PDF p.251-252 · `high`

**中文导读：** 这是“L 函数”条目中的猜想。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Much is known about this conjecture, and it has been vastly generalized by work of Deligne, Belinson, Bloch, and Kato.


## 数学概念清单

- **Kevin Buzzard — Kevin Buzzard** · PDF p.251
- **一 — one** · PDF p.251
- **Dirichlet series — Dirichlet series** · PDF p.251
- **函数 — -function** · PDF p.251
- **Euler product — Euler product** · PDF p.251
- **multiplicative — multiplicative** · PDF p.251
- **复 — complex** · PDF p.251
- **any — any** · PDF p.251
- **meromorphic continua — meromorphic continua-** · PDF p.251
- **tion — tion** · PDF p.251
- **非 — not** · PDF p.252
- **functional 方程 — functional equation** · PDF p.252

## 展开的原书交叉引用

### R1. Holomorphic Functions (I.3 §5.6)

- **对应英文:** Holomorphic Functions
- **图谱节点:** `section-article-i-3-some-fundamental-mathematical-definitions-5-6-holomorphic-functions-bc85223`
- **出现次数:** 1
- **证据 PDF 页:** 251
> 原文在 PDF 第 251 页显式引用“Holomorphic Functions（I.3 §5.6）”。

### R2. 椭圆曲线 (III.21)

- **对应英文:** Elliptic Curves
- **图谱节点:** `concept-elliptic-curves`
- **出现次数:** 1
- **证据 PDF 页:** 252
> 原文在 PDF 第 252 页显式引用“椭圆曲线（III.21）”。

### R3. 生成函数 (III.32)

- **对应英文:** Generating Functions
- **图谱节点:** `concept-generating-functions`
- **出现次数:** 1
- **证据 PDF 页:** 251
> 原文在 PDF 第 251 页显式引用“生成函数（III.32）”。

### R4. The “Analysis” in Analytic Number Theory (IV.2 §3)

- **对应英文:** The “Analysis” in Analytic Number Theory
- **图谱节点:** `section-field-analytic-number-theory-3-the-analysis-in-analytic-number-theory-2e2ebee`
- **出现次数:** 1
- **证据 PDF 页:** 251
> 原文在 PDF 第 251 页显式引用“The “Analysis” in Analytic Number Theory（IV.2 §3）”。

### R5. Primes in Arithmetic Progressions (IV.2 §4)

- **对应英文:** Primes in Arithmetic Progressions
- **图谱节点:** `section-field-analytic-number-theory-4-primes-in-arithmetic-progressions-7c0f611`
- **出现次数:** 1
- **证据 PDF 页:** 252
> 原文在 PDF 第 252 页显式引用“Primes in Arithmetic Progressions（IV.2 §4）”。

### R6. From Fermat to Birch-Swinnerton-Dyer (IV.5 §5.1)

- **对应英文:** From Fermat to Birch-Swinnerton-Dyer
- **图谱节点:** `section-field-arithmetic-geometry-5-1-from-fermat-to-birch-swinnerton-dyer-868d138`
- **出现次数:** 1
- **证据 PDF 页:** 252
> 原文在 PDF 第 252 页显式引用“From Fermat to Birch-Swinnerton-Dyer（IV.5 §5.1）”。

### R7. 费马大定理 (V.10)

- **对应英文:** Fermat’s Last Theorem
- **图谱节点:** `result-fermat-last`
- **出现次数:** 1
- **证据 PDF 页:** 252
> 原文在 PDF 第 252 页显式引用“费马大定理（V.10）”。

### R8. 素数定理与黎曼猜想 (V.26)

- **对应英文:** The Prime Number Theorem and the Riemann Hypothesis
- **图谱节点:** `result-pnt-rh`
- **出现次数:** 1
- **证据 PDF 页:** 252
> 原文在 PDF 第 252 页显式引用“素数定理与黎曼猜想（V.26）”。

### R9. Birch-Swinnerton-Dyer 猜想 (V.4)

- **对应英文:** The Birch-Swinnerton-Dyer Conjecture
- **图谱节点:** `result-bsd`
- **出现次数:** 1
- **证据 PDF 页:** 252
> 原文在 PDF 第 252 页显式引用“Birch-Swinnerton-Dyer 猜想（V.4）”。


## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
