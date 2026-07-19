---
id: concept-fft
lang: cn
name: 快速傅里叶变换
name_other: Fast Fourier Transform
name_cn: 快速傅里叶变换
name_en: Fast Fourier Transform
kind: concept
kind_label: 数学概念
branch: computation
branch_name: 计算、算法与数值
summary: 以近线性复杂度计算离散傅里叶变换的算法族。
summary_cn: 以近线性复杂度计算离散傅里叶变换的算法族。
summary_en: Fast Fourier Transform is presented as a central concept associated with Computation, Algorithms & Numerics. The
  knowledge card records its mathematical role, motivating questions, representative structure, and links to neighboring topics.
intuition: ''
objects:
- discretize
- 离散傅里叶变换
- inverse
- convolution
key_ideas: []
questions:
- 问题是否可计算？
- 算法需要多少时间和空间？
section: III.26
book_page: 202
book_page_end: 204
pdf_page: 225
pdf_page_end: 227
author: null
status: null
status_cn: null
status_en: null
level: 2
value: 3.2
color: '#8b5cf6'
keywords:
- 快速傅里叶变换
- Fast Fourier Transform
- III.26
- 计算、算法与数值
- Computation, Algorithms & Numerics
- discretize
- 离散傅里叶变换
- inverse
- convolution
source_synopsis_en: Fast Fourier Transform is presented as a central concept associated with Computation, Algorithms & Numerics.
  The knowledge card records its mathematical role, motivating questions, representative structure, and links to neighboring
  topics.
outline: []
parent: null
parent_article: null
content_status: deep-source-theory-card
translation_quality: curated
source_kind: null
source_sha256: fd1469b513e9e80801d8450e5a69d6ce219b4a4f555f41152614b5d95ac8e079
source_character_count: null
content_path: cn/computation/concept-fft.md
relations:
- target: branch-computation
  type: belongs_to
  label: 归属
  note: 快速傅里叶变换在本图中主要归入计算、算法与数值。
  directed: true
  weight: 0.55
  hidden: true
  layer: curated
- target: concept-fourier-transform
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“快速傅里叶变换”显式引用“傅里叶变换（III.27）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 225
  count: 1
  evidence_en:
  - about f by calculating its Fourier coefficients (see the fourier transform [III.27] for a discussion of why). This is
    true for both theoretical and practical reasons,
- target: concept-modular-arithmetic
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“快速傅里叶变换”显式引用“模算术（III.58）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 226
  count: 1
  evidence_en:
  - belonging to the group Z N of integers mod N (see modular arithmetic [III.58]). Let us change our notation to one that
    reflects this. Given a function g defined on
- target: concept-quantum-computation
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“快速傅里叶变换”显式引用“量子计算（III.74）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 227
  count: 1
  evidence_en:
  - 'very surprising application is to quantum computation [III.74]: a famous result of Peter Shor is that one can use a quantum
    computer to factorize large integers'
math_content_version: 0.5.0
source_catalog_id: concept-fft
definition_count: 4
theory_statement_count: 4
formula_count: 28
concept_marker_count: 4
expanded_reference_count: 3
formula_confidence:
  high: 22
  medium: 4
  low: 2
---

# 快速傅里叶变换

> English: **Fast Fourier Transform**

## 概览

以近线性复杂度计算离散傅里叶变换的算法族。

## 知识地图坐标

- 类型：**数学概念**
- 分支：**计算、算法与数值**
- 原书位置：**III.26**
- 书中页码：**202**
- PDF 页码：**225**

## 核心问题

- 问题是否可计算？
- 算法需要多少时间和空间？

## 直接联系

- **归属** → **计算、算法与数值**：快速傅里叶变换在本图中主要归入计算、算法与数值。
- **书内交叉引用** → **傅里叶变换**：原书在“快速傅里叶变换”中显式指向“傅里叶变换”（聚合 1 次）。
- **书内交叉引用** → **模算术**：原书在“快速傅里叶变换”中显式指向“模算术”（聚合 1 次）。
- **书内交叉引用** → **量子计算**：原书在“快速傅里叶变换”中显式指向“量子计算”（聚合 1 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# 快速傅里叶变换：完整数学理论卡

> English: **The Fast Fourier Transform**

## 来源与覆盖

- **原书位置:** III.26
- **数学分支:** computation
- **定义陈述:** 4
- **理论陈述:** 4
- **公式:** 28
- **概念标记:** 4
- **显式引用:** 3

## 严谨定义与定义性陈述

### D1. 离散傅里叶变换

- **英文术语:** discrete Fourier transform
- **证据位置:** PDF p.225-227; confidence `high`

**中文结构化表述：** “离散傅里叶变换”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> Given a function g defined on Z N we define the discrete Fourier transform of g to be the function ˆ g, also defined on Z N, which is given by the formula g(r) ˆ = N - 1 ∑ g(n)ω - rn, (1) n ∈ Z N where we are writing ω for e 2 π i /N, so that ω - rn = e - 2 π i rn/N.

### D2. convolution

- **英文术语:** convolution
- **证据位置:** PDF p.225-227; confidence `high`

**中文结构化表述：** “convolution”按英文陈述中的等式、集合或公理条件定义。

**原文严谨表述：**

> Another calculation that becomes easy is the convolution of two sequences, which is defined as follows.

### D3. convolution

- **英文术语:** convolution
- **证据位置:** PDF p.225-227; confidence `high`

**中文结构化表述：** “convolution”按英文陈述中的等式、集合或公理条件定义。

**原文严谨表述：**

> If a = (a 0, a 1, a 2,..., a m) and b = (b 0, b 1, b 2,..., b n) are two sequences, then their convolution is the sequence c = (c 0, c 1, c 2,..., c m + n), where each c r is defined to be a 0 b r + a 1 b r - 1 + · · · + a r b 0.

### D4. Definition 4

- **英文术语:** Definition 4
- **证据位置:** PDF p.225-227; confidence `medium`

**中文结构化表述：** “”采用英文陈述中给出的记号。

**原文严谨表述：**

> This sequence is denoted by a ∗ b.


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. mathematical-expression · PDF p.225 · `high`

$$
:\mathbb{R} \to \mathbb{R}
$$

- **原始转写:** `: R →R`
- **英文上下文:** : R →R is a periodic function with period 1,
- **转写说明:** clean mathematical typography

### F2. transform · PDF p.226 · `high`

$$
g(0) + \omega ^{- 2 r} g(2) + \omega ^{- 4 r} g(4) + \omega ^{- 6 r} g(6)
$$

- **原始转写:** `g(0) + ω-2rg(2) + ω-4rg(4) + ω-6rg(6)`
- **英文上下文:** + ω-r(g(1) + ω-2rg(3) + ω-4rg(5) + ω-6rg(7)), important properties of Fourier transforms is that they g(1) + ω-2rg(3) + ω-4rg(5) + ω-6rg(7) F(N) = 2F(N/2) + CN.
- **转写说明:** clean mathematical typography

### F3. transform · PDF p.226 · `high`

$$
f (r)^ = f(x)e^{- 2 \pi i rx} dx.
$$

- **原始转写:** `f (r)^ =f(x)e-2πirxdx.`
- **英文上下文:** The rth Fourier coefficient of f is given by the formula and If we do not have an explicit formula for the integral
- **转写说明:** clean mathematical typography

### F4. transform · PDF p.226 · `high`

$$
g(1) + \omega ^{- 2 r} g(3) + \omega ^{- 4 r} g(5) + \omega ^{- 6 r} g(7)
$$

- **原始转写:** `g(1) + ω-2rg(3) + ω-4rg(5) + ω-6rg(7)`
- **英文上下文:** important properties of Fourier transforms is that they g(0) + ω-2rg(2) + ω-4rg(4) + ω-6rg(6) F(N) = 2F(N/2) + CN.
- **转写说明:** clean mathematical typography

### F5. inequality · PDF p.226 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
\le n \le 3,
```

- **原始转写:** `⩽n ⩽3,`
- **英文上下文:** For instance, if we set h(n) = g(2n) for 0 ⩽n ⩽3,
- **转写说明:** clean mathematical typography

### F6. equation-or-identity · PDF p.226 · `high`

$$
h(n) = g(2n)
$$

- **原始转写:** `h(n) = g(2n)`
- **英文上下文:** For instance, if we set h(n) = g(2n) for 0 ⩽n ⩽3,
- **转写说明:** clean mathematical typography

### F7. definition · PDF p.226 · `high`

$$
h(0) + \psi ^{- r} h(1) + \psi ^{- 2 r} h(2) + \psi ^{- 3 r} h(3)
$$

- **原始转写:** `h(0) + ψ-rh(1) + ψ-2rh(2) + ψ-3rh(3)`
- **英文上下文:** and write ψ for ω2= e2πi/4, then the first expression integral numerically, and a natural way to do that is to discretize it: that is, turn it into a sum of the form think of h as being defined on Z4, then this is precisely
- **转写说明:** clean mathematical typography

### F8. definition · PDF p.226 · `high`

$$
N^{- 1} \int\frac{N}{n}\frac{-}{=}\frac{1}{0}f(n/N)e^{- 2 \pi i rn/N}. \text{if} f
$$

- **原始转写:** `N-1Nn=-01f(n/N)e-2πirn/N. If f`
- **英文上下文:** to discretize it: that is, turn it into a sum of the form think of h as being defined on Z4, then this is precisely the formula for h(r)^. lating and r is not too big, then this should be a good
- **转写说明:** clean mathematical typography

### F9. mathematical-expression · PDF p.226 · `medium`

$$
h(r)^.
$$

- **原始转写:** `h(r)^.`
- **英文上下文:** the formula for h(r)^.
- **转写说明:** fragment, residual prose, or long multi-line expression

### F10. equation-or-identity · PDF p.226 · `high`

$$
F(N) = 2F(N/2) + CN.
$$

- **原始转写:** `F(N) = 2F(N/2) + CN.`
- **英文上下文:** g(0) + ω-2rg(2) + ω-4rg(4) + ω-6rg(6) g(1) + ω-2rg(3) + ω-4rg(5) + ω-6rg(7)
- **转写说明:** clean mathematical typography

### F11. transform · PDF p.226 · `high`

$$
g(r)^ = N^{- 1} \sum
$$

- **原始转写:** `g(r)^ = N-1 \sum`
- **英文上下文:** The interpretation of this is that in order to work out the formula the N values of the transform of a function on ZN, it is g(n)ω-rn,
- **转写说明:** clean mathematical typography

### F12. transform · PDF p.226 · `high`

$$
g(n)\omega _{n \in \mathbb{Z} N}^{- rn},
$$

- **原始转写:** `n∈ZNg(n)ω-rn,`
- **英文上下文:** g(r)^ = N-1 \sum the N values of the transform of a function on ZN, it is on ZN/2 and work out N linear combinations, each of where we are writing ω for e2πi/N, so that ω-rn=
- **转写说明:** clean mathematical typography

### F13. mathematical-expression · PDF p.226 · `high`

$$
\mathbb{Z}_{N/ 2}
$$

- **原始转写:** `ZN/2`
- **英文上下文:** on ZN/2 and work out N linear combinations, each of
- **转写说明:** clean mathematical typography

### F14. equation-or-identity · PDF p.226 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
\omega ^{- rn} =
```

- **原始转写:** `ω-rn=`
- **英文上下文:** where we are writing ω for e2πi/N, so that ω-rn=
- **转写说明:** expression appears truncated

### F15. mathematical-expression · PDF p.226 · `medium`

$$
F(N/2)
$$

- **原始转写:** `F(N/2)`
- **英文上下文:** If N is a power of 2, then we can iterate this: F(N/2)
- **转写说明:** fragment, residual prose, or long multi-line expression

### F16. mathematical-expression · PDF p.226 · `high`

$$
F(N/4) + CN/
$$

- **原始转写:** `F(N/4) + CN/`
- **英文上下文:** will be at most 2F(N/4) + CN/2, and so on. It is not
- **转写说明:** clean mathematical typography

### F17. transform · PDF p.226 · `medium`

$$
f (n/N).
$$

- **原始转写:** `f (n/N).`
- **英文上下文:** tional change is that we have written g(n) instead of hard to show as a result that F(N) is at most CN log N for some constant C, a considerable improvement on The discrete Fourier transform can be thought of
- **转写说明:** fragment, residual prose, or long multi-line expression

### F18. matrix · PDF p.226 · `high`

$$
N^{- 1} \omega ^{- rn}
$$

- **原始转写:** `N-1ω-rn`
- **英文上下文:** function g) by an N × N matrix (with entries N-1ω-rn
- **转写说明:** clean mathematical typography

### F19. definition · PDF p.226 · `high`

$$
g(0) + \omega ^{- r} g(1) + \omega ^{- 2 r} g(2) + \cdot \cdot \cdot + \omega ^{- 7 r} g(7)
$$

- **原始转写:** `g(0) + ω-rg(1) + ω-2rg(2) + · · · + ω-7rg(7)`
- **英文上下文:** are then lated in a similar way. Another calculation that becomes easy is the convolution of two sequences, which is defined as follows. If a = (a0, a1, a2,..., am) and b =
- **转写说明:** clean mathematical typography

### F20. equation-or-identity · PDF p.226 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
a = (a_{0}, a_{1}, a_{2}, . . . , a_{m} ) and b =
```

- **原始转写:** `a = (a0, a1, a2,..., am) and b =`
- **英文上下文:** g(0) + ω-rg(1) + ω-2rg(2) + · · · + ω-7rg(7) easy is the convolution of two sequences, which is for each r between 0 and 7. Now a sum like this can be (b0, b1, b2,..., bn) are two sequences, then their convo-
- **转写说明:** expression appears truncated

### F21. mathematical-expression · PDF p.226 · `high`

$$
(b_{0}, b_{1}, b_{2},..., b_{n})
$$

- **原始转写:** `(b0, b1, b2,..., bn)`
- **英文上下文:** (b0, b1, b2,..., bn) are two sequences, then their convo-
- **转写说明:** clean mathematical typography

### F22. equation-or-identity · PDF p.226 · `high`

$$
each c_{r} c = (c_{0}, c_{1}, c_{2},..., c_{m + n} ), \text{where}
$$

- **原始转写:** `each cr c = (c0, c1, c2,..., cm+n), where`
- **英文上下文:** (b0, b1, b2,..., bn) are two sequences, then their convorewritten as g(0) + ω-2rg(2) + ω-4rg(4) + ω-6rg(6) This sequence is denoted by a ∗b. One of the most
- **转写说明:** clean mathematical typography

### F23. mathematical-expression · PDF p.226 · `high`

$$
a_{0}b_{r} + a_{1}b_{r - 1} + \cdot \cdot \cdot + a_{r} b_{0}.
$$

- **原始转写:** `a0br + a1br-1 + · · · + ar b0.`
- **英文上下文:** (b0, b1, b2,..., bn) are two sequences, then their convorewritten as g(0) + ω-2rg(2) + ω-4rg(4) + ω-6rg(6) This sequence is denoted by a ∗b. One of the most
- **转写说明:** clean mathematical typography

### F24. definition · PDF p.226 · `high`

$$
g(+0 \omega ) +^{-} \omega ^{r}(g(^{- 2 r}1g() +2 \omega ) +^{-} \omega ^{2 r -}g(^{4 r}3g() +4 \omega ) +^{-} \omega ^{4 r -}g(^{6 r}5g() +6 \omega )^{- 6 r} g(7)),
$$

- **原始转写:** `g(+0 ω) +- ωr(g(-2r1g() +2 ω) +- ω2r-g(4r3g() +4 ω) +- ω4r-g(6r5g() +6 ω)-6rg(7)),`
- **英文上下文:** lution is the sequence c = (c0, c1, c2,..., cm+n), where each cr is defined to be a0br + a1br-1 + · · · + ar b0. important properties of Fourier transforms is that they g(0) + ω-2rg(2) + ω-4rg(4) + ω-6rg(6)
- **转写说明:** clean mathematical typography

### F25. mathematical-expression · PDF p.227 · `medium`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
r \mapsto a(r)^ b(r)^
```

- **原始转写:** `r ↦a(r)^b(r)^`
- **英文上下文:** function r ↦a(r)^b(r)^. Therefore, to work out a∗b we
- **转写说明:** fragment, residual prose, or long multi-line expression

### F26. mathematical-expression · PDF p.227 · `high`

$$
a_{0} + a_{1}x + \cdot \cdot \cdot + a_{m} x^{m}
$$

- **原始转写:** `a0 + a1x + · · · + amxm`
- **英文上下文:** convolutions is quick. This immediately leads to a quick way of multiplyb0+b1x+· · ·+bnxntogether, since the coefficients of the product are given by the sequence c = a ∗b. If all
- **转写说明:** clean mathematical typography

### F27. mathematical-expression · PDF p.227 · `high`

$$
b_{0}+b_{1}x+\cdot \cdot \cdot +b_{n}x^{n}
$$

- **原始转写:** `b0+b1x+· · ·+bnxn`
- **英文上下文:** b0+b1x+· · ·+bnxntogether, since the coefficients of
- **转写说明:** clean mathematical typography

### F28. equation-or-identity · PDF p.227 · `high`

$$
c = a \ast b
$$

- **原始转写:** `c = a ∗b`
- **英文上下文:** the product are given by the sequence c = a ∗b. If all
- **转写说明:** clean mathematical typography


## 定理、命题与理论陈述

### T1. 公式性陈述 · PDF p.225-227 · `medium`

**中文导读：** 这是“快速傅里叶变换”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> The Fast Fourier Transform The r th Fourier coefficient of f is given by the formula f(x) e - 2 π i rx d x. f (r) ˆ = If we do not have an explicit formula for the integral (as would be the case, for instance, if f were derived from some physical signal rather than a mathematical formula), then we will want to approximate this integral numerically, and a natural way to do that is to discretize it: that is, turn it into a sum of the form N - 1 N - 1 n = 0 f(n/N) e - 2 π i rn/N.

### T2. 公式性陈述 · PDF p.225-227 · `medium`

**中文导读：** 这是“快速傅里叶变换”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Given a function g defined on Z N we define the discrete Fourier transform of g to be the function ˆ g, also defined on Z N, which is given by the formula g(r) ˆ = N - 1 ∑ g(n)ω - rn, (1) n ∈ Z N where we are writing ω for e 2 π i /N, so that ω - rn = e - 2 π i rn/N.

### T3. 公式性陈述 · PDF p.225-227 · `medium`

**中文导读：** 这是“快速傅里叶变换”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> If we think of h as being defined on Z 4, then this is precisely the formula for h(r) ˆ.

### T4. 公式性陈述 · PDF p.225-227 · `medium`

**中文导读：** 这是“快速傅里叶变换”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> A simple example is the inverse Fourier transform, which has a formula very similar to that of the Fourier transform and can therefore be calculated in a similar way.


## 数学概念清单

- **discretize — discretize** · PDF p.226
- **离散傅里叶变换 — discrete Fourier transform** · PDF p.226
- **inverse — inverse** · PDF p.226
- **convolution — convolution** · PDF p.226

## 展开的原书交叉引用

### R1. 傅里叶变换 (III.27)

- **对应英文:** The Fourier Transform
- **图谱节点:** `concept-fourier-transform`
- **出现次数:** 1
- **证据 PDF 页:** 225
> 原文在 PDF 第 225 页显式引用“傅里叶变换（III.27）”。

### R2. 模算术 (III.58)

- **对应英文:** Modular Arithmetic
- **图谱节点:** `concept-modular-arithmetic`
- **出现次数:** 1
- **证据 PDF 页:** 226
> 原文在 PDF 第 226 页显式引用“模算术（III.58）”。

### R3. 量子计算 (III.74)

- **对应英文:** Quantum Computation
- **图谱节点:** `concept-quantum-computation`
- **出现次数:** 1
- **证据 PDF 页:** 227
> 原文在 PDF 第 227 页显式引用“量子计算（III.74）”。


## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
