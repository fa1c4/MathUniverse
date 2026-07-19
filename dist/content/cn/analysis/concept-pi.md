---
id: concept-pi
lang: cn
name: 圆周率 π
name_other: Pi
name_cn: 圆周率 π
name_en: Pi
kind: concept
kind_label: 数学概念
branch: analysis
branch_name: 分析
summary: 圆周长与直径之比，也是分析、几何、概率和数论中反复出现的常数。
summary_cn: 圆周长与直径之比，也是分析、几何、概率和数论中反复出现的常数。
summary_en: Pi is presented as a central concept associated with Analysis. The knowledge card records its mathematical role,
  motivating questions, representative structure, and links to neighboring topics.
intuition: ''
objects:
- rotationally invariant
- 非
- 正态
- base
- total 数
- N th Fourier coefficient N 公式 π f(x) e i nx D x
key_ideas: []
questions:
- 极限是否存在？
- 误差能否被控制？
section: III.70
book_page: 261
book_page_end: 263
pdf_page: 284
pdf_page_end: 286
author: null
status: null
status_cn: null
status_en: null
level: 2
value: 3.2
color: '#fb7185'
keywords:
- 圆周率 π
- Pi
- III.70
- 分析
- Analysis
- rotationally invariant
- 非
- 正态
- base
- total 数
- N th Fourier coefficient N 公式 π f(x) e i nx D x
source_synopsis_en: Pi is presented as a central concept associated with Analysis. The knowledge card records its mathematical
  role, motivating questions, representative structure, and links to neighboring topics.
outline: []
parent: null
parent_article: null
content_status: deep-source-theory-card
translation_quality: curated
source_kind: null
source_sha256: 6ffe2c1a9a9370b7fe261424483f88aa38140ff52e330597986f702c9ab29066
source_character_count: null
content_path: cn/analysis/concept-pi.md
relations:
- target: branch-analysis
  type: belongs_to
  label: 归属
  note: 圆周率 π在本图中主要归入分析。
  directed: true
  weight: 0.55
  hidden: true
  layer: curated
- target: concept-fourier-transform
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“圆周率 π”显式引用“傅里叶变换（III.27）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 284
  count: 1
  evidence_en:
  - 'the same quantity. In this case, one can use a basic fact from fourier analysis [III.27], known as Plancherel’s identity
    , which states the following. If f : R → C is a'
- target: concept-irrational-transcendental
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“圆周率 π”显式引用“无理数与超越数（III.41）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 285
  count: 1
  evidence_en:
  - 'maticians is that a number as natural as π turns out to be irrational , and also transcendental [III.41]. However, this
    is not surprising at all: the defining prop-'
- target: section-method-experimental-math-7-the-computation-of-d35bea8
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“圆周率 π”显式引用“The Computation of π（VIII.5 §7）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 285
  count: 1
  evidence_en:
  - 'is 8. (See mathematics: an experimental science [VIII.5 §7] for a further discussion of this formula.) A fact that seems
    paradoxical to many nonmathe-'
- target: section-concept-probability-distributions-5-the-normal-distribution-and-the-central-limit-th-f28336a
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“圆周率 π”显式引用“The Normal Distribution and the Central Limit Theorem（III.71 §5）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 285
  count: 1
  evidence_en:
  - front of e - x 2 / 2 to make it into the famous normal distribution [III.71 §5]. (Why should π come into it? One can give
    several reasons. One is that the function
- target: concept-trigonometric-functions
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“圆周率 π”显式引用“三角函数（III.92）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 285
  count: 1
  evidence_en:
  - sin x = 0. (For more on sin x , see trigonometric functions [III.92].) d x
math_content_version: 0.5.0
source_catalog_id: concept-pi
definition_count: 2
theory_statement_count: 11
formula_count: 34
concept_marker_count: 6
expanded_reference_count: 5
formula_confidence:
  high: 28
  medium: 2
  low: 4
---

# 圆周率 π

> English: **Pi**

## 概览

圆周长与直径之比，也是分析、几何、概率和数论中反复出现的常数。

## 知识地图坐标

- 类型：**数学概念**
- 分支：**分析**
- 原书位置：**III.70**
- 书中页码：**261**
- PDF 页码：**284**

## 核心问题

- 极限是否存在？
- 误差能否被控制？

## 直接联系

- **归属** → **分析**：圆周率 π在本图中主要归入分析。
- **书内交叉引用** → **傅里叶变换**：原书在“圆周率 π”中显式指向“傅里叶变换”（聚合 1 次）。
- **书内交叉引用** → **无理数与超越数**：原书在“圆周率 π”中显式指向“无理数与超越数”（聚合 1 次）。
- **书内交叉引用** → **π 的计算**：原书在“圆周率 π”中显式指向“π 的计算”（聚合 1 次）。
- **书内交叉引用** → **正态分布与中心极限定理**：原书在“圆周率 π”中显式指向“正态分布与中心极限定理”（聚合 1 次）。
- **书内交叉引用** → **三角函数**：原书在“圆周率 π”中显式指向“三角函数”（聚合 1 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# 圆周率 π：完整数学理论卡

> English: **π**

## 来源与覆盖

- **原书位置:** III.70
- **数学分支:** analysis
- **定义陈述:** 2
- **理论陈述:** 11
- **公式:** 34
- **概念标记:** 6
- **显式引用:** 5

## 严谨定义与定义性陈述

### D1. 非

- **英文术语:** not
- **证据位置:** PDF p.284-286; confidence `medium`

**中文结构化表述：** “非”的严格含义由下列英文陈述给出。

**原文严谨表述：**

> (As it happens, 32 is conjectured to be an important critical exponent in statistical physics, which means that it can be singled out as an interesting number, though still nothing like as fundamental as 2.) Everybody agrees that π is one of the most important numbers in mathematics, and it is easy to justify this assessment by the criterion of the previous paragraph, because π has an abundance of properties—so many that when π appears unexpectedly in a calculation, one is not unduly surprised.

### D2. N th Fourier coefficient N 公式 π f(x) e i nx D x

- **英文术语:** its n th Fourier coefficient a n by the formula π f(x) e i nx d x
- **证据位置:** PDF p.284-286; confidence `medium`

**中文结构化表述：** “N th Fourier coefficient N 公式 π f(x) e i nx D x”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> If f : R → C is a periodic function with period 2 π, and for every integer n (positive or negative) we define its n th Fourier coefficient a n by the formula π f(x) e i nx d x, a n = 2 π - π then π ∞ ∑ | f(x) | 2 d x = | a n | 2.


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. equation-or-identity · PDF p.284 · `high`

$$
25+ \cdot \cdot \cdot = \pi ^{2}
$$

- **原始转写:** `25+ · · · = π2`
- **英文上下文:** ∞ \sum 4+ 1 9+ 1
- **转写说明:** clean mathematical typography

### F2. mathematical-expression · PDF p.284 · `high`

$$
16+ 1
$$

- **原始转写:** `16+ 1`
- **英文上下文:** 16+ 1
- **转写说明:** clean mathematical typography

### F3. equation-or-identity · PDF p.284 · `high`

$$
n_{n = 1 2} = 1 + 1
$$

- **原始转写:** `n=1n2 = 1 + 1`
- **英文上下文:** 9+ 1 16+ 1
- **转写说明:** clean mathematical typography

### F4. mathematical-expression · PDF p.285 · `medium`

$$
9-\cdot \cdot \cdot
$$

- **原始转写:** `9-· · ·`
- **英文上下文:**. 4= ∞ √
- **转写说明:** fragment, residual prose, or long multi-line expression

### F5. equation-or-identity · PDF p.285 · `high`

$$
a_{n} =_{- \pi} f(x)e^{i nx} dx,
$$

- **原始转写:** `an =-πf(x)einxdx,`
- **英文上下文:** coefficient an by the formula π then
- **转写说明:** clean mathematical typography

### F6. equation-or-identity · PDF p.285 · `high`

$$
2\pi =_{-\infty}^{- x 2 / 2} dx.
$$

- **原始转写:** `2π =-∞-x2/2dx.`
- **英文上下文:** ∞ √ \sum
- **转写说明:** clean mathematical typography

### F7. equation-or-identity · PDF p.285 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
|f(x)|^{2}dx =
```

- **原始转写:** `|f(x)|2dx =`
- **英文上下文:** ∞ \sum |an|2. 2π
- **转写说明:** expression appears truncated

### F8. mathematical-expression · PDF p.285 · `high`

$$
|a_{n}|^{2}.
$$

- **原始转写:** `|an|2.`
- **英文上下文:** \sum |f(x)|2dx = 2π -π
- **转写说明:** clean mathematical typography

### F9. mathematical-expression · PDF p.285 · `high`

$$
8k + 1-8k + 4
$$

- **原始转写:** `8k + 1-8k + 4`
- **英文上下文:** \sum (vi) π = k=0.
- **转写说明:** clean mathematical typography

### F10. equation-or-identity · PDF p.285 · `high`

$$
n=-\infty
$$

- **原始转写:** `n=-∞`
- **英文上下文:** 2π -π If you now take as f the function that is 1 whenever x is between (2n -1
- **转写说明:** clean mathematical typography

### F11. equation-or-identity · PDF p.285 · `high`

$$
k=0
$$

- **原始转写:** `k=0`
- **英文上下文:** 16k 8k + 4. 8k + 5-
- **转写说明:** clean mathematical typography

### F12. mathematical-expression · PDF p.285 · `high`

$$
8k + 5-8k + 6
$$

- **原始转写:** `8k + 5-8k + 6`
- **英文上下文:** k=0. The integrals on the right-hand sides of the second and third properties above are expressions for half
- **转写说明:** clean mathematical typography

### F13. mathematical-expression · PDF p.285 · `high`

$$
)\pi _{2} \text{and} (2n + 1
$$

- **原始转写:** `2)π and (2n + 1`
- **英文上下文:** If you now take as f the function that is 1 whenever x is between (2n -1 2)π for some integer n, and 0 otherwise, then you find that the left-hand side
- **转写说明:** clean mathematical typography

### F14. mathematical-expression · PDF p.285 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
(2n -^{1}
```

- **原始转写:** `(2n -1`
- **英文上下文:** n=-∞ If you now take as f the function that is 1 whenever x 2)π and (2n + 1 2)π for some integer
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F15. equation-or-identity · PDF p.285 · `high`

$$
|a_{0}|^{2} =^{1}
$$

- **原始转写:** `|a0|2=1`
- **英文上下文:** works out as1 2. You also find, after a small calculation, and that |an|2= 0 whenever n is even and nonzero. Therefore,
- **转写说明:** clean mathematical typography

### F16. equation-or-identity · PDF p.285 · `high`

$$
|a_{n}|^{2} = 1/(\pi n)^{2} when n
$$

- **原始转写:** `|an|2= 1/(πn)2when n`
- **英文上下文:** works out as1 2. You also find, after a small calculation, and that |an|2= 0 whenever n is even and nonzero. Therefore,
- **转写说明:** clean mathematical typography

### F17. equation-or-identity · PDF p.285 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
|a_{n}|^{2} =
```

- **原始转写:** `|an|2=`
- **英文上下文:** and that |an|2= 0 whenever n is even and nonzero.
- **转写说明:** expression appears truncated

### F18. equation-or-identity · PDF p.285 · `high`

$$
n^{2} = (-n)^{2}
$$

- **原始转写:** `n2= (-n)2`
- **英文上下文:** Bearing in mind that n2= (-n)2, we can deduce easily
- **转写说明:** clean mathematical typography

### F19. mathematical-expression · PDF p.285 · `high`

$$
-x^{2}/2
$$

- **原始转写:** `-x2/2`
- **英文上下文:** front of e-x2/2to make it into the famous normal
- **转写说明:** clean mathematical typography

### F20. equation-or-identity · PDF p.285 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
= 1 +1
```

- **原始转写:** `= 1 +1`
- **英文上下文:** that π2 32 + 1 52 + 1
- **转写说明:** clean mathematical typography

### F21. mathematical-expression · PDF p.285 · `high`

$$
3_{2} + 1
$$

- **原始转写:** `32 + 1`
- **英文上下文:** 32 + 1
- **转写说明:** clean mathematical typography

### F22. mathematical-expression · PDF p.285 · `high`

$$
5_{2} + 1
$$

- **原始转写:** `52 + 1`
- **英文上下文:** 52 + 1
- **转写说明:** clean mathematical typography

### F23. mathematical-expression · PDF p.285 · `high`

$$
7_{2} + \cdot \cdot \cdot.
$$

- **原始转写:** `72 + · · ·.`
- **英文上下文:** 32 + 1 52 + 1 This closely resembles the identity we were trying to prove, which we can get by noticing that the right-hand
- **转写说明:** clean mathematical typography

### F24. mathematical-expression · PDF p.285 · `high`

$$
-(x^{2}+y^{2})/2
$$

- **原始转写:** `-(x2+y2)/2`
- **英文上下文:** function f(x, y) = e-(x2+y2)/2is rotationally invariant,
- **转写说明:** clean mathematical typography

### F25. equation-or-identity · PDF p.285 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
f(x, y) =
```

- **原始转写:** `f(x, y) =`
- **英文上下文:** function f(x, y) = e-(x2+y2)/2is rotationally invariant,
- **转写说明:** expression appears truncated

### F26. mathematical-expression · PDF p.285 · `high`

$$
1_{n}/n^{2} -_{n} 1/(2n)^{2}
$$

- **原始转写:** `n1/n2 -n1/(2n)2`
- **英文上下文:** This closely resembles the identity we were trying to prove, which we can get by noticing that the right-hand n1/n2. Therefore, quarters of
- **转写说明:** clean mathematical typography

### F27. equation-or-identity · PDF p.285 · `high`

$$
1_{n}/n^{2} = \pi ^{2}/6.
$$

- **原始转写:** `n1/n2 = π2/6.`
- **英文上下文:** This closely resembles the identity we were trying to prove, which we can get by noticing that the right-hand n1/n2. Therefore, quarters of
- **转写说明:** clean mathematical typography

### F28. mathematical-expression · PDF p.285 · `high`

$$
1_{n}/n^{2}
$$

- **原始转写:** `n1/n2`
- **英文上下文:** side is equal to n1/n2 = π2/6. quarters of Now we have a reason for the appearance of π: it
- **转写说明:** clean mathematical typography

### F29. mathematical-expression · PDF p.285 · `high`

$$
/16^{k}
$$

- **原始转写:** `/16k`
- **英文上下文:** The presence of the factor 1/16kleads to a way of calcu-
- **转写说明:** clean mathematical typography

### F30. mathematical-expression · PDF p.285 · `high`

$$
+ x^{5}
$$

- **原始转写:** `+ x5`
- **英文上下文:** the power series x -x3 5!-· · ·. Then π is the smallest positive number x such that
- **转写说明:** clean mathematical typography

### F31. definition · PDF p.285 · `high`

$$
x -x^{3}
$$

- **原始转写:** `x -x3`
- **英文上下文:** (i) Define a function sin x to be equal to the sum of the power series 3!+ x5 5!-· · ·.
- **转写说明:** clean mathematical typography

### F32. mathematical-expression · PDF p.285 · `medium`

$$
-\cdot \cdot \cdot.
$$

- **原始转写:** `-· · ·.`
- **英文上下文:** x -x3 3!+ x5 Then π is the smallest positive number x such that sin x = 0. (For more on sin x, see trigonometric
- **转写说明:** fragment, residual prose, or long multi-line expression

### F33. mathematical-expression · PDF p.285 · `high`

$$
1 -x^{2}.
$$

- **原始转写:** `1 -x2.`
- **英文上下文:** √ (ii) π = -1 \int
- **转写说明:** clean mathematical typography

### F34. mathematical-expression · PDF p.285 · `high`

$$
1 -x^{2} dx.
$$

- **原始转写:** `1 -x2dx.`
- **英文上下文:** \int (iii)π 2= -1
- **转写说明:** clean mathematical typography


## 定理、命题与理论陈述

### T1. 猜想 · PDF p.284-286 · `medium`

**中文导读：** 这是“圆周率 π”条目中的猜想。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> (As it happens, 32 is conjectured to be an important critical exponent in statistical physics, which means that it can be singled out as an interesting number, though still nothing like as fundamental as 2.) Everybody agrees that π is one of the most important numbers in mathematics, and it is easy to justify this assessment by the criterion of the previous paragraph, because π has an abundance of properties—so many that when π appears unexpectedly in a calculation, one is not unduly surprised.

### T2. 定理 · PDF p.284-286 · `high`

**中文导读：** 这是“圆周率 π”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> For example, the following is a famous theorem of euler [VI.19]: ∞ ∑ 25 + · · · = π 2 4 + 1 9 + 1 16 + 1 n 2 = 1 + 1 6. n = 1 What on earth, one might wonder, has π to do with adding up reciprocals of squares?

### T3. 理论陈述 · PDF p.284-286 · `medium`

**中文导读：** 这是“圆周率 π”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> This is a perfectly legitimate question, but the idea that there could in principle be a connection is not, to an experienced mathematician, a surprise.

### T4. 公式性陈述 · PDF p.284-286 · `medium`

**中文导读：** 这是“圆周率 π”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> A very common way to prove mathematical identities is to show that the two sides of the identity are different ways of evaluating the same quantity.

### T5. 公式性陈述 · PDF p.284-286 · `medium`

**中文导读：** 这是“圆周率 π”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> In this case, one can use a basic fact from fourier analysis [III.27], known as Plancherel’s identity, which states the following.

### T6. 公式性陈述 · PDF p.284-286 · `medium`

**中文导读：** 这是“圆周率 π”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> If f : R → C is a periodic function with period 2 π, and for every integer n (positive or negative) we define its n th Fourier coefficient a n by the formula π f(x) e i nx d x, a n = 2 π - π then π ∞ ∑ | f(x) | 2 d x = | a n | 2.

### T7. 公式性陈述 · PDF p.284-286 · `medium`

**中文导读：** 这是“圆周率 π”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> This closely resembles the identity we were trying to prove, which we can get by noticing that the right-hand n 1 /n 2 - n 1 /(2 n) 2, which is three side is equal to n 1 /n 2 = π 2 / 6. n 1 /n 2.

### T8. 公式性陈述 · PDF p.284-286 · `medium`

**中文导读：** 这是“圆周率 π”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Therefore, quarters of Now we have a reason for the appearance of π : it comes up in the formula for the Fourier coefficients.

### T9. 公式性陈述 · PDF p.284-286 · `medium`

**中文导读：** 这是“圆周率 π”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Another fundamental property of e - x 2 / 2 is that the function f(x, y) = e - (x 2 + y 2)/ 2 is rotationally invariant, and rotations involve circles, which involve π.) The last formula above is a remarkable recent discovery of David Bailey, Peter Borwein, and Simon Plouffe.

### T10. 公式性陈述 · PDF p.284-286 · `medium`

**中文导读：** 这是“圆周率 π”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> (See mathematics: an experimental science [VIII.5 §7] for a further discussion of this formula.) A fact that seems paradoxical to many nonmathematicians is that a number as natural as π turns out to be irrational, and also transcendental [III.41].

### T11. 猜想 · PDF p.284-286 · `high`

**中文导读：** 这是“圆周率 π”条目中的猜想。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> However, this conjecture seems to be very hard, and it has not even been proved that the decimal expansion of π contains all the digits from 0 to 9 infinitely often.


## 数学概念清单

- **rotationally invariant — rotationally invariant** · PDF p.285
- **非 — not** · PDF p.285
- **正态 — normal** · PDF p.285
- **base — to base** · PDF p.285
- **total 数 — total number** · PDF p.286
- **N th Fourier coefficient N 公式 π f(x) e i nx D x — its n th Fourier coefficient a n by the formula π f(x) e i nx d x** · PDF p.284

## 展开的原书交叉引用

### R1. 傅里叶变换 (III.27)

- **对应英文:** The Fourier Transform
- **图谱节点:** `concept-fourier-transform`
- **出现次数:** 1
- **证据 PDF 页:** 284
> 原文在 PDF 第 284 页显式引用“傅里叶变换（III.27）”。

### R2. 无理数与超越数 (III.41)

- **对应英文:** Irrational and Transcendental Numbers
- **图谱节点:** `concept-irrational-transcendental`
- **出现次数:** 1
- **证据 PDF 页:** 285
> 原文在 PDF 第 285 页显式引用“无理数与超越数（III.41）”。

### R3. The Normal Distribution and the Central Limit Theorem (III.71 §5)

- **对应英文:** The Normal Distribution and the Central Limit Theorem
- **图谱节点:** `section-concept-probability-distributions-5-the-normal-distribution-and-the-central-limit-th-f28336a`
- **出现次数:** 1
- **证据 PDF 页:** 285
> 原文在 PDF 第 285 页显式引用“The Normal Distribution and the Central Limit Theorem（III.71 §5）”。

### R4. 三角函数 (III.92)

- **对应英文:** Trigonometric Functions
- **图谱节点:** `concept-trigonometric-functions`
- **出现次数:** 1
- **证据 PDF 页:** 285
> 原文在 PDF 第 285 页显式引用“三角函数（III.92）”。

### R5. The Computation of π (VIII.5 §7)

- **对应英文:** The Computation of π
- **图谱节点:** `section-method-experimental-math-7-the-computation-of-d35bea8`
- **出现次数:** 1
- **证据 PDF 页:** 285
> 原文在 PDF 第 285 页显式引用“The Computation of π（VIII.5 §7）”。


## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
