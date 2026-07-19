---
id: concept-exp-log
lang: cn
name: 指数函数与对数函数
name_other: Exponential and Logarithmic Functions
name_cn: 指数函数与对数函数
name_en: Exponential and Logarithmic Functions
kind: concept
kind_label: 数学概念
branch: analysis
branch_name: 分析
summary: 把加法与乘法互相转换，并描述连续增长、衰减和尺度。
summary_cn: 把加法与乘法互相转换，并描述连续增长、衰减和尺度。
summary_en: Exponential and Logarithmic Functions is presented as a central concept associated with Analysis. The knowledge
  card records its mathematical role, motivating questions, representative structure, and links to neighboring topics.
intuition: ''
objects:
- functional 方程
- increasing
- 估计
- Taylor series
- compounded
- then
- a的powers
- 幂运算
- 数 M
- 2 3 / 2 √ be 8
key_ideas: []
questions:
- 极限是否存在？
- 误差能否被控制？
section: III.25
book_page: 199
book_page_end: 202
pdf_page: 222
pdf_page_end: 225
author: null
status: null
status_cn: null
status_en: null
level: 2
value: 3.2
color: '#fb7185'
keywords:
- 指数函数与对数函数
- Exponential and Logarithmic Functions
- III.25
- 分析
- Analysis
- functional 方程
- increasing
- 估计
- Taylor series
- compounded
- then
- a的powers
- 幂运算
- 数 M
- 2 3 / 2 √ be 8
source_synopsis_en: Exponential and Logarithmic Functions is presented as a central concept associated with Analysis. The
  knowledge card records its mathematical role, motivating questions, representative structure, and links to neighboring topics.
outline:
- number: '1'
  title_en: Exponentiation
  title_cn: 幂运算
  pdf_page: 222
  book_page: 199
- number: '2'
  title_en: The Exponential Function
  title_cn: 指数函数
  pdf_page: 223
  book_page: 200
- number: '3'
  title_en: Extending the Definition to Complex Numbers
  title_cn: 将定义推广到复数
  pdf_page: 224
  book_page: 201
- number: '4'
  title_en: The Logarithm Function
  title_cn: 对数函数
  pdf_page: 225
  book_page: 202
parent: null
parent_article: null
content_status: deep-source-theory-card
translation_quality: curated
source_kind: null
source_sha256: 191ee37d3acfaa920450fdf735f0dd06722b61dbdead3e016260ef5a7e6486c7
source_character_count: null
content_path: cn/analysis/concept-exp-log.md
relations:
- target: branch-analysis
  type: belongs_to
  label: 归属
  note: 指数函数与对数函数在本图中主要归入分析。
  directed: true
  weight: 0.55
  hidden: true
  layer: curated
- target: concept-c-star-algebras
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“指数函数与对数函数”显式引用“C* 代数（III.12）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 225
  count: 1
  evidence_en:
  - iting arguments. So, for example, if x is an element of a banach algebra [III.12] A , then exp (x) makes sense. (Here,
    the power series definition is the easiest, though
- target: section-article-i-3-some-fundamental-mathematical-definitions-5-2-continuity-64b0827
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“指数函数与对数函数”显式引用“连续性（I.3 §5.2）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 223
  count: 1
  evidence_en:
  - f(s) is less than f(t) . Alternatively, one can assume that f is continuous [I.3 §5.2]. Let us see how the first property
    can in principle be
math_content_version: 0.5.0
source_catalog_id: concept-exp-log
definition_count: 9
theory_statement_count: 10
formula_count: 63
concept_marker_count: 10
expanded_reference_count: 2
formula_confidence:
  high: 40
  low: 17
  medium: 6
---

# 指数函数与对数函数

> English: **Exponential and Logarithmic Functions**

## 概览

把加法与乘法互相转换，并描述连续增长、衰减和尺度。

## 知识地图坐标

- 类型：**数学概念**
- 分支：**分析**
- 原书位置：**III.25**
- 书中页码：**199**
- PDF 页码：**222**

## 核心问题

- 极限是否存在？
- 误差能否被控制？

## 原文章节结构

- **1 幂运算** （PDF p.222）
- **2 指数函数** （PDF p.223）
- **3 将定义推广到复数** （PDF p.224）
- **4 对数函数** （PDF p.225）

## 直接联系

- **归属** → **分析**：指数函数与对数函数在本图中主要归入分析。
- **书内交叉引用** → **C* 代数**：原书在“指数函数与对数函数”中显式指向“C* 代数”（聚合 1 次）。
- **书内交叉引用** → **连续性**：原书在“指数函数与对数函数”中显式指向“连续性”（聚合 1 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# 指数函数与对数函数：完整数学理论卡

> English: **The Exponential and Logarithmic Functions**

## 来源与覆盖

- **原书位置:** III.25
- **数学分支:** analysis
- **定义陈述:** 9
- **理论陈述:** 10
- **公式:** 63
- **概念标记:** 10
- **显式引用:** 2

## 严谨定义与定义性陈述

### D1. a的powers

- **英文术语:** the powers of a
- **证据位置:** PDF p.222-225; confidence `high`

**中文结构化表述：** 原文将该对象命名为“a的powers”；严格条件见英文陈述。

**原文严谨表述：**

> This product is called “ a to the m,” and numbers of the form a m are called the powers of a.

### D2. 幂运算

- **英文术语:** exponentiation
- **证据位置:** PDF p.222-225; confidence `medium`

**中文结构化表述：** “幂运算”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> The process of raising a number to a power is known as exponentiation.

### D3. 数 M

- **英文术语:** number m
- **证据位置:** PDF p.222-225; confidence `high`

**中文结构化表述：** 当满足以下条件时，称该对象为“数 M”： one looks at a small example and temporarily reverts to the old, cumbersome notation。

**原文严谨表述：**

> (The number m is called the exponent.) A fundamental fact about exponentiation is the following identity: a m + n = a m · a n This says that exponentiation “turns addition into multiplication.” It is easy to see why this identity must be true if one looks at a small example and temporarily reverts to the old, cumbersome notation.

### D4. 2 3 / 2 √ be 8

- **英文术语:** 2 3 / 2 to √ be 8
- **证据位置:** PDF p.222-225; confidence `medium`

**中文结构化表述：** “2 3 / 2 √ be 8”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> It turns out to be convenient to take 2 3 / 2 to be positive, so we define 2 3 / 2 to √ be 8.

### D5. Definition 5

- **英文术语:** Definition 5
- **证据位置:** PDF p.222-225; confidence `high`

**中文结构化表述：** “”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> It follows that as we choose fractions p/q and r/s that are closer and closer together, so the resulting numbers 2 p/q and 2 r/s converge to some √ 2. limit, and this limit we call 2 The Exponential Function One of the hallmarks of a truly important concept in mathematics is that it can be defined in many different but equivalent ways.

### D6. Definition 6

- **英文术语:** Definition 6
- **证据位置:** PDF p.222-225; confidence `medium`

**中文结构化表述：** “”的严格含义由下列英文陈述给出。

**原文严谨表述：**

> There is yet another way to define the exponential 2 should function, and this one comes much closer to telling us what it really means.

### D7. then

- **英文术语:** then
- **证据位置:** PDF p.222-225; confidence `medium`

**中文结构化表述：** “then”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> If x is any real number, then n) n also converges to a limit, and this we define (1 + x to be exp (x).

### D8. then

- **英文术语:** then
- **证据位置:** PDF p.222-225; confidence `medium`

**中文结构化表述：** “then”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> Here is a sketch of an argument that shows that if we define exp (x) in this way, then we obtain the main property that we need if our definition is to be a good one, namely exp (x) exp (y) = exp (x + y).

### D9. Definition 9

- **英文术语:** Definition 9
- **证据位置:** PDF p.222-225; confidence `medium`

**中文结构化表述：** “”的严格含义由下列英文陈述给出。

**原文严谨表述：**

> Because the vertical line through 1 is tangent to the circle, this means that the number is very close indeed to a number that lies on the circle and has argument π/n (since the argument of a number on the circle is the length of the circular arc from 1 to that number, and in this case the circular arc is almost straight).


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. equation-or-identity · PDF p.222 · `high`

$$
a^{m + n} = a^{m} \cdot a^{n}
$$

- **原始转写:** `am+n= am· an`
- **英文上下文:** Functions Exponentiation 27= 2 × 2 × 2 × 2 × 2 × 2 × 2 = (2 × 2 × 2) × (2 × 2 × 2 × 2)
- **转写说明:** clean mathematical typography

### F2. equation-or-identity · PDF p.222 · `high`

$$
2^{7} === 2 ( 22_{3} \times \times \times 2 2 2 \times \times _{4} 2. 2 \times ) \times 2 \times (2 2 \times \times 2 2 \times \times 2 2 \times 2)
$$

- **原始转写:** `27=== 2 (223 × ×× 2 2 2 × ×4 2. 2 ×) × 2 × (2 2 × × 2 2 × × 2 2 × 2)`
- **英文上下文:** Exponentiation am+n= am· an
- **转写说明:** clean mathematical typography

### F3. inequality · PDF p.223 · `high`

$$
.4 <
$$

- **原始转写:** `.4 <`
- **英文上下文:** √ 2 < 1.5 the order property tells 2 should lie between 27/5 and 23/2, and in gen-
- **转写说明:** clean mathematical typography

### F4. inequality · PDF p.223 · `high`

$$
2 < 1.
$$

- **原始转写:** `2 < 1.`
- **英文上下文:** 2 < 1.5 the order property tells
- **转写说明:** clean mathematical typography

### F5. inequality · PDF p.223 · `high`

$$
2 < r/s
$$

- **原始转写:** `2 < r/s`
- **英文上下文:** √ 2 should lie between eral that if p/q < 2p/qand 2r/s. It can be shown that if two rational num-
- **转写说明:** clean mathematical typography

### F6. inequality · PDF p.223 · `high`

$$
p/q <
$$

- **原始转写:** `p/q <`
- **英文上下文:** 2 should lie between 2 < r/s then 2 2p/qand 2r/s. It can be shown that if two rational numbers p/q and r/s are very close to each other, then 2p/q
- **转写说明:** clean mathematical typography

### F7. definition · PDF p.223 · `high`

$$
Therefore, 22_{3 / 2}^{3 / 2} \cdot 2^{3 / 2} = 2^{3 / 2 + 3 / 2} = 2^{3} = 8.
$$

- **原始转写:** `Therefore, 223/32/2· 23/2= 23/2+3/2= 23= 8.`
- **英文上下文:** ble choice for what 23/2should be. If the fundamental property is to be preserved, then we must have 8. It turns out to be convenient to take 23/2to be positive, so we define 23/2to
- **转写说明:** clean mathematical typography

### F8. equation-or-identity · PDF p.223 · `high`

$$
2 = 2^{1} = 2^{1 + 0} = 2^{1} \cdot 2^{0} = 2 \cdot 2^{0}.
$$

- **原始转写:** `2 = 21= 21+0= 21· 20= 2 · 20.`
- **英文上下文:** to be 1: if we wish to keep the fundamental property, then Dividing both sides by 2 gives the answer 20= 1. What we are doing with these kinds of arguments
- **转写说明:** clean mathematical typography

### F9. equation-or-identity · PDF p.223 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
=^{0} 1.
```

- **原始转写:** `0= 1.`
- **英文上下文:** Dividing both sides by 2 gives the answer 20= 1.
- **转写说明:** clean mathematical typography

### F10. equation-or-identity · PDF p.223 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
(x) =
```

- **原始转写:** `(x) =`
- **英文上下文:** not the best, is that exp(x) = ex, where e is a number
- **转写说明:** expression appears truncated

### F11. equation-or-identity · PDF p.223 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
f(t + u) =
```

- **原始转写:** `f(t + u) =`
- **英文上下文:** we are given is the fundamental property f(t + u) =
- **转写说明:** expression appears truncated

### F12. equation-or-identity · PDF p.223 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
f(1) =
```

- **原始转写:** `f(1) =`
- **英文上下文:** f (t)f (u) together with one value, f(1) = 2, to get us
- **转写说明:** expression appears truncated

### F13. equation-or-identity · PDF p.223 · `high`

$$
f^{\\text{prime}}(x) = f(x)
$$

- **原始转写:** `f′(x) = f(x)`
- **英文上下文:** of the differential equation f′(x) = f(x) that satisfies
- **转写说明:** clean mathematical typography

### F14. equation-or-identity · PDF p.223 · `high`

$$
f(0) = 1.
$$

- **原始转写:** `f(0) = 1.`
- **英文上下文:** the initial condition f(0) = 1.
- **转写说明:** clean mathematical typography

### F15. mathematical-expression · PDF p.223 · `medium`

$$
f(0)
$$

- **原始转写:** `f(0)`
- **英文上下文:** tive. For instance, to show that f(0) should be 1, we
- **转写说明:** fragment, residual prose, or long multi-line expression

### F16. equation-or-identity · PDF p.223 · `high`

$$
f(0)f(1) = f(1)
$$

- **原始转写:** `f(0)f(1) = f(1)`
- **英文上下文:** note that f(0)f(1) = f(1), and we have already shown
- **转写说明:** clean mathematical typography

### F17. mathematical-expression · PDF p.223 · `medium`

$$
f (3/2)
$$

- **原始转写:** `f (3/2)`
- **英文上下文:** √ 8. The rest of the proof is in a similar spirit to these arguments, and the conclusion is that f(p/q) must be the qth root of 2p. More gener-
- **转写说明:** fragment, residual prose, or long multi-line expression

### F18. limit · PDF p.223 · `high`

$$
+ x^{3}
$$

- **原始转写:** `+ x3`
- **英文上下文:** chosen in textbooks, is as the limit of a power series: exp(x) = 1 + x +x2 3!+ · · ·, known as the Taylor series of exp(x). It is not immedi-
- **转写说明:** clean mathematical typography

### F19. definition · PDF p.223 · `high`

$$
(x) = 1 + x +x^{2}
$$

- **原始转写:** `(x) = 1 + x +x2`
- **英文上下文:** A third way to define exp(x), and one that is often chosen in textbooks, is as the limit of a power series: 2!+ x3 3!+ · · ·,
- **转写说明:** clean mathematical typography

### F20. definition · PDF p.223 · `high`

$$
+ \cdot \cdot \cdot,
$$

- **原始转写:** `+ · · ·,`
- **英文上下文:** exp(x) = 1 + x +x2 2!+ x3 known as the Taylor series of exp(x). It is not immediately obvious that the right-hand side of this definition
- **转写说明:** clean mathematical typography

### F21. equation-or-identity · PDF p.223 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
(x+y) =
```

- **原始转写:** `(x+y) =`
- **英文上下文:** yields the basic properties exp(x+y) = exp(x) exp(y),
- **转写说明:** expression appears truncated

### F22. definition · PDF p.223 · `high`

$$
(0) = 1, \text{and} (d/dx) \exp(x) = \exp(x).
$$

- **原始转写:** `(0) = 1, and (d/dx) exp(x) = exp(x).`
- **英文上下文:** ex. However, with a bit of work one can verify that it yields the basic properties exp(x+y) = exp(x) exp(y), There is yet another way to define the exponential function, and this one comes much closer to telling us
- **转写说明:** clean mathematical typography

### F23. mathematical-expression · PDF p.224 · `high`

$$
(1.1)^{10}
$$

- **原始转写:** `(1.1)10`
- **英文上下文:** with is $100 times (1.1)10, since each year it multiplies
- **转写说明:** clean mathematical typography

### F24. definition · PDF p.224 · `high`

$$
1 + z +z^{2}
$$

- **原始转写:** `1 + z +z2`
- **英文上下文:** Extending the Definition to Complex Numbers 2!+ z3 3!+ · · ·.
- **转写说明:** clean mathematical typography

### F25. mathematical-expression · PDF p.224 · `high`

$$
+ z^{3}
$$

- **原始转写:** `+ z3`
- **英文上下文:** Complex Numbers 1 + z +z2 3!+ · · ·. 1 -θ2
- **转写说明:** clean mathematical typography

### F26. mathematical-expression · PDF p.224 · `high`

$$
+ \cdot \cdot \cdot.
$$

- **原始转写:** `+ · · ·.`
- **英文上下文:** 1 + z +z2 2!+ z3 1 -θ2 2!+ θ4
- **转写说明:** clean mathematical typography

### F27. mathematical-expression · PDF p.224 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
)_{120}^{120}
```

- **原始转写:** `120)120`
- **英文上下文:** 120)120, which is approximately 2.707. If you
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F28. mathematical-expression · PDF p.224 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
(1 +
```

- **原始转写:** `(1 +`
- **英文上下文:** we obtain 120)120, which is approximately 2.707. If you compounded it daily, you could increase this to approximately 2.718, which is suspiciously close to e. In fact,
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F29. mathematical-expression · PDF p.224 · `high`

$$
+ \theta ^{5}
$$

- **原始转写:** `+ θ5`
- **英文上下文:** 2!+ θ4 θ -θ3 4!+ · · · + i,
- **转写说明:** clean mathematical typography

### F30. mathematical-expression · PDF p.224 · `high`

$$
1 -\theta ^{2}
$$

- **原始转写:** `1 -θ2`
- **英文上下文:** 2!+ z3 3!+ · · ·. 2!+ θ4 θ -θ3
- **转写说明:** clean mathematical typography

### F31. mathematical-expression · PDF p.224 · `high`

$$
+ \theta ^{4}
$$

- **原始转写:** `+ θ4`
- **英文上下文:** 3!+ · · ·. 1 -θ2 θ -θ3 3!+ θ5
- **转写说明:** clean mathematical typography

### F32. mathematical-expression · PDF p.224 · `high`

$$
\theta -\theta ^{3}
$$

- **原始转写:** `θ -θ3`
- **英文上下文:** 1 -θ2 2!+ θ4 3!+ θ5 4!+ · · · + i
- **转写说明:** clean mathematical typography

### F33. mathematical-expression · PDF p.224 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
+ \cdot \cdot \cdot +
```

- **原始转写:** `+ · · · +`
- **英文上下文:** θ -θ3 3!+ θ5, 5!-· · ·
- **转写说明:** expression appears truncated

### F34. mathematical-expression · PDF p.224 · `medium`

$$
-\cdot \cdot \cdot
$$

- **原始转写:** `-· · ·`
- **英文上下文:** 4!+ · · · + i,
- **转写说明:** fragment, residual prose, or long multi-line expression

### F35. definition · PDF p.224 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
(1 +^{1}
```

- **原始转写:** `(1 +1`
- **英文上下文:** e can be defined as the limit, as n tends to infinity, of and sin(θ), tells us that exp(iθ) = cos(θ) + i sin(θ), n)n. the formula for the point with argument θ on the unit
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F36. mathematical-expression · PDF p.224 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
)_{n}^{n}.
```

- **原始转写:** `n)n.`
- **英文上下文:** and sin(θ), tells us that exp(iθ) = cos(θ) + i sin(θ), the number (1 +1 the formula for the point with argument θ on the unit It is not instantly obvious that this expression really
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F37. limit · PDF p.224 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
(\pi ) = -1 and \sin(\pi ) = 0).
```

- **原始转写:** `(π) = -1 and sin(π) = 0).`
- **英文上下文:** n)m as n tends to infinity is 1, while for any of (1 +1 fixed n, the limit as m tends to infinity is ∞. When it This formula is so striking that one feels that it ought
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F38. definition · PDF p.224 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
(1 +^{x}
```

- **原始转写:** `(1 +x`
- **英文上下文:** algebraic manipulations. And indeed there is a good n)n also converges to a limit, and this we define n tends to infinity. Let us concentrate just on the case Here is a sketch of an argument that shows that if
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F39. definition · PDF p.224 · `medium`

$$
(x).
$$

- **原始转写:** `(x).`
- **英文上下文:** algebraic manipulations. And indeed there is a good n)n also converges to a limit, and this we define n tends to infinity. Let us concentrate just on the case Here is a sketch of an argument that shows that if
- **转写说明:** fragment, residual prose, or long multi-line expression

### F40. definition · PDF p.224 · `high`

$$
(1 + z/n)^{n}
$$

- **原始转写:** `(1 + z/n)n`
- **英文上下文:** idea and define exp(z) to be the limit of (1 + z/n)nas
- **转写说明:** clean mathematical typography

### F41. equation-or-identity · PDF p.224 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
(y) =
```

- **原始转写:** `(y) =`
- **英文上下文:** one, namely exp(x) exp(y) = exp(x + y). Let us take
- **转写说明:** expression appears truncated

### F42. mathematical-expression · PDF p.224 · `high`

$$
(x + y)
$$

- **原始转写:** `(x + y)`
- **英文上下文:** one, namely exp(x) exp(y) = exp(x + y). Let us take
- **转写说明:** clean mathematical typography

### F43. mathematical-expression · PDF p.224 · `high`

$$
1 +x
$$

- **原始转写:** `1 +x`
- **英文上下文:** n 1 +y, 1 + iπ/n? On the Argand diagram this number is very
- **转写说明:** clean mathematical typography

### F44. mathematical-expression · PDF p.224 · `high`

$$
1 +y
$$

- **原始转写:** `1 +y`
- **英文上下文:** n 1 +x,
- **转写说明:** clean mathematical typography

### F45. mathematical-expression · PDF p.224 · `high`

$$
n+ xy
$$

- **原始转写:** `n+ xy`
- **英文上下文:** the number is very close indeed to a number that lies on n+ y 1 +x.
- **转写说明:** clean mathematical typography

### F46. mathematical-expression · PDF p.224 · `high`

$$
n+ y
$$

- **原始转写:** `n+ y`
- **英文上下文:** n the number is very close indeed to a number that lies on n+ xy 1 +x
- **转写说明:** clean mathematical typography

### F47. mathematical-expression · PDF p.224 · `medium`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
y/n is smaller than 1 + x/n + xy/n + y/n_{2}, and + xy/n (1 +^{2} xy/nto 1 +_{2} x/n)_{n} +
```

- **原始转写:** `y/n is smaller than 1 + x/n + xy/n + y/n2, and + xy/n (1 +2 xy/nto 1 +2 x/n)n +`
- **英文上下文:** n2 of a number on the circle is the length of the circular arc is almost straight). Therefore, multiplication by 1 + be shown to converge to 1 (as here the increase in n
- **转写说明:** fragment, residual prose, or long multi-line expression

### F48. mathematical-expression · PDF p.224 · `high`

$$
1 +x + y
$$

- **原始转写:** `1 +x + y`
- **英文上下文:** argument can be used to justify the formula exp(iθ) = n cos(θ) + i sin(θ)..
- **转写说明:** clean mathematical typography

### F49. mathematical-expression · PDF p.224 · `high`

$$
(\theta ) + i \sin(\theta ).
$$

- **原始转写:** `(θ) + i sin(θ).`
- **英文上下文:** n 1 +x + y.
- **转写说明:** clean mathematical typography

### F50. equation-or-identity · PDF p.225 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
(z + w) =
```

- **原始转写:** `(z + w) =`
- **英文上下文:** We know already that exp(z + w) = exp(z) exp(w), so
- **转写说明:** expression appears truncated

### F51. definition · PDF p.225 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
\exp(b) (s) + \log(t). Write s = \exp(a) and t =
```

- **原始转写:** `exp(b)(s) + log(t). Write s = exp(a) and t =`
- **英文上下文:** Mathematical Concepts Let us use the first definition of log to see why log(st) The result follows. In general, the properties of log closely follow those
- **转写说明:** expression appears truncated

### F52. mathematical-expression · PDF p.225 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
(w) -1)/w
```

- **原始转写:** `(w) -1)/w`
- **英文上下文:** zero of exp(z)(exp(w) -1)/w. It is therefore enough
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F53. definition · PDF p.225 · `high`

$$
\log(st)(s) = === a \log \log a, \log +(( b.\exp\exp(t)(a)(a = + b \exp b)), \text{and}(b))
$$

- **原始转写:** `log(st)(s) = === a log log a, log +((b.expexp(t)(a)(a = + b exp b)), and(b))`
- **英文上下文:** Mathematical Concepts Let us use the first definition of log to see why log(st) The result follows. In general, the properties of log closely follow those
- **转写说明:** clean mathematical typography

### F54. mathematical-expression · PDF p.225 · `high`

$$
(1 + w/n)^{n}
$$

- **原始转写:** `(1 + w/n)n`
- **英文上下文:** a large n and consider (1 + w/n)n. It is not hard to
- **转写说明:** clean mathematical typography

### F55. definition · PDF p.225 · `high`

$$
1 + w when w
$$

- **原始转写:** `1 + w when w`
- **英文上下文:** small, then the interest on the interest is negligible. This, in essence, is why (1 + w/n)nis approximately One can extend the definition of the exponential function yet further. The main ingredients one needs
- **转写说明:** clean mathematical typography

### F56. definition · PDF p.225 · `high`

$$
(1) = 2\pi
$$

- **原始转写:** `(1) = 2π`
- **英文上下文:** what is log(1)? Normally we would like to say 0, but we could, perversely, say that 1 = e2πiand claim that Because of this difficulty, there is no single best way to define the logarithmic function on the entire com-
- **转写说明:** clean mathematical typography

### F57. inequality · PDF p.225 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
\le \theta < 2\pi ,
```

- **原始转写:** `⩽θ < 2π,`
- **英文上下文:** vention is to write z = reiθwith r > 0 and 0 ⩽θ < 2π,
- **转写说明:** clean mathematical typography

### F58. equation-or-identity · PDF p.225 · `high`

$$
t = \exp(u).
$$

- **原始转写:** `t = exp(u).`
- **英文上下文:** exp. That is, if t is a positive real number, then the statement u = log(t) is equivalent to the (ii) Let t be a positive real number. Then t
- **转写说明:** clean mathematical typography

### F59. equation-or-identity · PDF p.225 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
(t) =
```

- **原始转写:** `(t) =`
- **英文上下文:** dx x. 2x2 + 1 3x3 -· · ·.
- **转写说明:** expression appears truncated

### F60. definition · PDF p.225 · `high`

$$
x_{2}^{2} +\frac{1}{3}x^{3} -\cdot \cdot \cdot.
$$

- **原始转写:** `2x2 + 13x3 -· · ·.`
- **英文上下文:** x. log(t) = (iii) If |x| < 1 then log(1 + x) = x -1 This defines log(t) for 0 < t < 2. If t ⩾2 then
- **转写说明:** clean mathematical typography

### F61. definition · PDF p.225 · `high`

$$
|x| < 1 \text{then} \log(1 + x) = x -^{1}
$$

- **原始转写:** `|x| < 1 then log(1 + x) = x -1`
- **英文上下文:** 2x2 + 1 3x3 -· · ·. This defines log(t) for 0 < t < 2. If t ⩾2 then log(t) can be defined as -log(1/t).
- **转写说明:** clean mathematical typography

### F62. definition · PDF p.225 · `medium`

$$
(1/t).
$$

- **原始转写:** `(1/t).`
- **英文上下文:** log(t) can be defined as -log(1/t).
- **转写说明:** fragment, residual prose, or long multi-line expression

### F63. equation-or-identity · PDF p.225 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
(st) =
```

- **原始转写:** `(st) =`
- **英文上下文:** functional equation for exp, namely log(st) = log(s) +
- **转写说明:** expression appears truncated


## 定理、命题与理论陈述

### T1. 公式性陈述 · PDF p.222-225 · `medium`

**中文导读：** 这是“指数函数与对数函数”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> (The number m is called the exponent.) A fundamental fact about exponentiation is the following identity: a m + n = a m · a n This says that exponentiation “turns addition into multiplication.” It is easy to see why this identity must be true if one looks at a small example and temporarily reverts to the old, cumbersome notation.

### T2. 理论陈述 · PDF p.222-225 · `medium`

**中文导读：** 这是“指数函数与对数函数”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> A similar argument shows that 2 0 should be defined to be 1: if we wish to keep the fundamental property, then 2 = 2 1 = 2 1 + 0 = 2 1 · 2 0 = 2 · 2 0.

### T3. 理论陈述 · PDF p.222-225 · `medium`

**中文导读：** 这是“指数函数与对数函数”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Let us see how the first property can in principle be √ 2.

### T4. 理论陈述 · PDF p.222-225 · `medium`

**中文导读：** 这是“指数函数与对数函数”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> It can be shown that if two rational numbers p/q and r/s are very close to each other, then 2 p/q and 2 r/s are also close.

### T5. 理论陈述 · PDF p.222-225 · `medium`

**中文导读：** 这是“指数函数与对数函数”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Here is a sketch of an argument that shows that if we define exp (x) in this way, then we obtain the main property that we need if our definition is to be a good one, namely exp (x) exp (y) = exp (x + y).

### T6. 公式性陈述 · PDF p.222-225 · `medium`

**中文导读：** 这是“指数函数与对数函数”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Setting z = i θ, for a real number θ, and splitting the resulting expression into its real and imaginary parts, we obtain 1 - θ 2 2! + θ 4 θ - θ 3 3! + θ 5 4! + · · · + i, 5! -· · · which, using the power-series expansions for cos (θ) and sin (θ), tells us that exp (i θ) = cos (θ) + i sin (θ), the formula for the point with argument θ on the unit circle in the complex plane.

### T7. 公式性陈述 · PDF p.222-225 · `medium`

**中文导读：** 这是“指数函数与对数函数”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> In particular, if we take θ = π, we obtain the famous formula e i π = - 1 (since cos (π) = - 1 and sin (π) = 0).

### T8. 公式性陈述 · PDF p.222-225 · `medium`

**中文导读：** 这是“指数函数与对数函数”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> This formula is so striking that one feels that it ought to hold for a good reason, rather than being a mere fact that one notices after carrying out some formal algebraic manipulations.

### T9. 公式性陈述 · PDF p.222-225 · `medium`

**中文导读：** 这是“指数函数与对数函数”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> The same argument can be used to justify the formula exp (i θ) = cos (θ) + i sin (θ).

### T10. 定理 · PDF p.222-225 · `high`

**中文导读：** 这是“指数函数与对数函数”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Remarkably, this difficulty, far from being a blow to mathematics, is an entirely positive phenomenon that lies behind several remarkable theorems in complex analysis, such as Cauchy’s residue theorem, which allows one to evaluate very general path integrals.


## 数学概念清单

- **functional 方程 — functional equation** · PDF p.223
- **increasing — increasing** · PDF p.223
- **估计 — estimates** · PDF p.223
- **Taylor series — Taylor series** · PDF p.223
- **compounded — compounded** · PDF p.224
- **then — then** · PDF p.225
- **a的powers — the powers of a** · PDF p.222
- **幂运算 — exponentiation** · PDF p.222
- **数 M — number m** · PDF p.222
- **2 3 / 2 √ be 8 — 2 3 / 2 to √ be 8** · PDF p.222

## 展开的原书交叉引用

### R1. 连续性 (I.3 §5.2)

- **对应英文:** Continuity
- **图谱节点:** `section-article-i-3-some-fundamental-mathematical-definitions-5-2-continuity-64b0827`
- **出现次数:** 1
- **证据 PDF 页:** 223
> 原文在 PDF 第 223 页显式引用“连续性（I.3 §5.2）”。

### R2. C* 代数 (III.12)

- **对应英文:** C*-Algebras
- **图谱节点:** `concept-c-star-algebras`
- **出现次数:** 1
- **证据 PDF 页:** 225
> 原文在 PDF 第 225 页显式引用“C* 代数（III.12）”。


## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
