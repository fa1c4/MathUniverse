---
id: section-concept-probability-distributions-5-the-normal-distribution-and-the-central-limit-th-f28336a
lang: cn
name: 正态分布与中心极限定理
name_other: The Normal Distribution and the Central Limit Theorem
name_cn: 正态分布与中心极限定理
name_en: The Normal Distribution and the Central Limit Theorem
kind: section
kind_label: 原文章节
branch: probability
branch_name: 概率与统计
summary: 本节围绕“正态分布与中心极限定理”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“概率分布”以及概率与统计知识体系中的位置。
summary_cn: 本节围绕“正态分布与中心极限定理”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“概率分布”以及概率与统计知识体系中的位置。
summary_en: Within “Probability Distributions,” this section situates a major result or conjecture and its role in the surrounding
  theory for “The Normal Distribution and the Central Limit Theorem.” It is indexed as part of Probability & Statistics and
  connected to the source hierarchy and every explicit cross-reference detected in the book.
intuition: ''
objects:
- 标准正态分布
- Gaussian 分布
- rotational invariance
- only
- 中心极限定理
- 直线
- 什么
- ever
- com
- plex 射影
- 空间
key_ideas: []
questions:
- 事件发生的概率多大？
- 平均与波动如何刻画？
- 数据能支持什么推断？
section: III.71 §5
book_page: 266
book_page_end: 267
pdf_page: 289
pdf_page_end: 290
author: James Norris
status: null
status_cn: null
status_en: null
level: 3
value: 2.45
color: '#60a5fa'
keywords:
- 正态分布与中心极限定理
- The Normal Distribution and the Central Limit Theorem
- III.71 §5
- 概率分布
- Probability Distributions
- 标准正态分布
- Gaussian 分布
- rotational invariance
- only
- 中心极限定理
- 直线
- 什么
- ever
- com
- plex 射影
- 空间
source_synopsis_en: ''
outline: []
parent: concept-probability-distributions
parent_article: concept-probability-distributions
content_status: deep-source-theory-card
translation_quality: curated
source_kind: theorem
source_sha256: 3666935694b8f75833f9ecebce6afe1ef0336e502f56dc67a6696dddce655787
source_character_count: 4459
content_path: cn/probability/section-concept-probability-distributions-5-the-normal-distribution-and-the-central-limit-th-f28336a.md
relations:
- target: concept-probability-distributions
  type: belongs_to
  label: 归属
  note: “正态分布与中心极限定理”是“概率分布”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: concept-fourier-transform
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“正态分布与中心极限定理”显式引用“傅里叶变换（III.27）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 289
  count: 1
  evidence_en:
  - of mathematical contexts, from probability theory to fourier analysis [III.27] to quantum mechanics. Why should this be?
    The answer, as it is for many such ques-
math_content_version: 0.5.0
source_catalog_id: section-concept-probability-distributions-5-the-normal-distribution-and-the-central-limit-th-f28336a
definition_count: 6
theory_statement_count: 6
formula_count: 29
concept_marker_count: 11
expanded_reference_count: 1
formula_confidence:
  high: 19
  medium: 3
  low: 7
---

# 正态分布与中心极限定理

> English: **The Normal Distribution and the Central Limit Theorem**

## 概览

本节围绕“正态分布与中心极限定理”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“概率分布”以及概率与统计知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**概率与统计**
- 原书位置：**III.71 §5**
- 书中页码：**266**
- PDF 页码：**289**
- 作者：**James Norris**
- 所属文章：**概率分布** / Probability Distributions

## 核心问题

- 事件发生的概率多大？
- 平均与波动如何刻画？
- 数据能支持什么推断？

## 直接联系

- **归属** → **概率分布**：“正态分布与中心极限定理”是“概率分布”之下的原文章节节点。
- **书内交叉引用** → **傅里叶变换**：原书在“正态分布与中心极限定理”中显式指向“傅里叶变换”（聚合 1 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# The Normal Distribution and the Central Limit Theorem：完整数学理论卡

> English: **The Normal Distribution and the Central Limit Theorem**

## 来源与覆盖

- **原书位置:** III.71 §5
- **数学分支:** probability
- **定义陈述:** 6
- **理论陈述:** 6
- **公式:** 29
- **概念标记:** 11
- **显式引用:** 1

## 严谨定义与定义性陈述

### D1. Definition 1

- **英文术语:** Definition 1
- **证据位置:** PDF p.289-290; confidence `medium`

**中文结构化表述：** “”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> If n is large and you plot the formula k points (k, p k) on a graph, then you will notice that they lie in a bell-shaped curve that has a sharp peak around the mean np.

### D2. Definition 2

- **英文术语:** Definition 2
- **证据位置:** PDF p.289-290; confidence `medium`

**中文结构化表述：** “”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> To put this differently, if you toss a biased coin a large number of times, then the number of heads, minus its mean and divided by its standard deviation, is close to a standard normal random variable. √ 2 π) e - x 2 / 2 occurs in a huge variety The function (1 / of mathematical contexts, from probability theory to fourier analysis [III.27] to quantum mechanics.

### D3. Definition 3

- **英文术语:** Definition 3
- **证据位置:** PDF p.289-290; confidence `medium`

**中文结构化表述：** “”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> We could model this as the result of adding two independent normal distributions at right angles to each other: one for the x -coordinate and one for the y -coordinate (each having mean 0 and variance 1, say).

### D4. Definition 4

- **英文术语:** Definition 4
- **证据位置:** PDF p.289-290; confidence `high`

**中文结构化表述：** 原文将该对象命名为“”；严格条件见英文陈述。

**原文严谨表述：**

> (This is why it is called “rotationally invariant.”) This very appealing property holds in more dimensions as well.

### D5. ever

- **英文术语:** ever
- **证据位置:** PDF p.289-290; confidence `medium`

**中文结构化表述：** “ever”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> (with finite mean μ and nonzero finite variance σ 2), we have √ lim n →∞ P (X 1 + · · · + X n ⩽ nμ + nσx) x 2 π e - y 2 / 2 d y √ = -∞ for every real number x.

### D6. Definition 6

- **英文术语:** Definition 6
- **证据位置:** PDF p.289-290; confidence `medium`

**中文结构化表述：** “”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> This rescales X 1 +· · ·+ X n to have mean 0 and variance 1, and the probability ⩽ x.


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. mathematical-expression · PDF p.289 · `high`

$$
p^{k}(1 -p)^{n - k}
$$

- **原始转写:** `pk(1 -p)n-k`
- **英文上下文:** pk(1 -p)n-k. If n is large and you plot the
- **转写说明:** clean mathematical typography

### F2. mathematical-expression · PDF p.289 · `high`

$$
(k, p_{k})
$$

- **原始转写:** `(k, pk)`
- **英文上下文:** points (k, pk) on a graph, then you will notice that they
- **转写说明:** clean mathematical typography

### F3. definition · PDF p.289 · `medium`

$$
np(1 -p)
$$

- **原始转写:** `np(1 -p)`
- **英文上下文:** \int order of magnitude of the distribution. Let us assume for simplicity that np is an integer, and define a new probability distribution
- **转写说明:** fragment, residual prose, or long multi-line expression

### F4. definition · PDF p.289 · `high`

$$
q_{k} by q_{k} = p_{k + np}
$$

- **原始转写:** `qk by qk = pk+np`
- **英文上下文:** of the distribution. Let us assume for simplicity that np is an integer, and define a new probability distribution you now rescale the graph, compressing horizontally \int
- **转写说明:** clean mathematical typography

### F5. definition · PDF p.289 · `high`

$$
(k, q_{k})
$$

- **原始转写:** `(k, qk)`
- **英文上下文:** of the distribution. Let us assume for simplicity that np is an integer, and define a new probability distribution you now rescale the graph, compressing horizontally \int
- **转写说明:** clean mathematical typography

### F6. mathematical-expression · PDF p.289 · `high`

$$
2\pi e^{- x 2 / 2}.
$$

- **原始转写:** `2πe-x2/2.`
- **英文上下文:** the same factor, then the points will all lie close to the graph of √ f(x) =
- **转写说明:** clean mathematical typography

### F7. probability · PDF p.289 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
f(x) =
```

- **原始转写:** `f(x) =`
- **英文上下文:** 2πe-x2/2. √ This is the density function of a famous distribution known as the standard normal distribution on R. It is
- **转写说明:** expression appears truncated

### F8. probability · PDF p.289 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
2\pi )e^{- x 2 / 2}
```

- **原始转写:** `2π)e-x2/2`
- **英文上下文:** a standard normal random variable. √ The function (1/ of mathematical contexts, from probability theory to
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F9. transform · PDF p.289 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
(1/
```

- **原始转写:** `(1/`
- **英文上下文:** √ 2π)e-x2/2occurs in a huge variety of mathematical contexts, from probability theory to fourier analysis [III.27] to quantum mechanics. Why
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F10. mathematical-expression · PDF p.289 · `high`

$$
-x^{2}/2
$$

- **原始转写:** `-x2/2`
- **英文上下文:** (1/2π)e-x2/2e-y2/2, which can conveniently be written
- **转写说明:** clean mathematical typography

### F11. mathematical-expression · PDF p.289 · `high`

$$
-y^{2}/2
$$

- **原始转写:** `-y2/2`
- **英文上下文:** (1/2π)e-x2/2e-y2/2, which can conveniently be written
- **转写说明:** clean mathematical typography

### F12. mathematical-expression · PDF p.289 · `medium`

$$
(1/2\pi )
$$

- **原始转写:** `(1/2π)`
- **英文上下文:** (1/2π)e-x2/2e-y2/2, which can conveniently be written
- **转写说明:** fragment, residual prose, or long multi-line expression

### F13. mathematical-expression · PDF p.289 · `medium`

$$
-r 2/2
$$

- **原始转写:** `-r 2/2`
- **英文上下文:** as (1/2π)e-r 2/2, where r denotes the length of (x, y).
- **转写说明:** fragment, residual prose, or long multi-line expression

### F14. inequality · PDF p.290 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
P_{n \to \infty}(X_{1} + \cdot \cdot \cdot + X_{n} \le n\mu +
```

- **原始转写:** `n→∞P(X1 + · · · + Xn ⩽nμ +`
- **英文上下文:** to add one “point at infinity” for each possible slope lim nσx) that a line can have. With an appropriate topology, this
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F15. mathematical-expression · PDF p.290 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
n\sigma x)
```

- **原始转写:** `nσx)`
- **英文上下文:** lim n→∞P(X1 + · · · + Xn ⩽nμ + that a line can have. With an appropriate topology, this x
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F16. definition · PDF p.290 · `high`

$$
2_{-\infty}\pi e^{- y 2 / 2} dy
$$

- **原始转写:** `-∞2πe-y2/2 dy`
- **英文上下文:** x defines the projective plane as a compactification for every real number x. The expected value of X1 + Taking the third definition, a line in the projective
- **转写说明:** clean mathematical typography

### F17. mathematical-expression · PDF p.290 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
\sqrt{}n\sigma ,
```

- **原始转写:** `√nσ,`
- **英文上下文:** · · · + Xn is nμ and its standard deviation is√nσ,
- **转写说明:** clean mathematical typography

### F18. mathematical-expression · PDF p.290 · `high`

$$
\cdot \cdot \cdot + X_{n}
$$

- **原始转写:** `· · · + Xn`
- **英文上下文:** · · · + Xn is nμ and its standard deviation is√nσ,
- **转写说明:** clean mathematical typography

### F19. probability · PDF p.290 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
(X_{1} +\cdot \cdot \cdot +X_{n} -n\mu )/\sqrt{}n\sigma
```

- **原始转写:** `(X1 +· · ·+Xn -nμ)/√nσ`
- **英文上下文:** so another way of thinking about this is to let Yn = site points identified. It is then not hard to see that any two lines meet in exactly one point (since any to have mean 0 and variance 1, and the probability
- **转写说明:** clean mathematical typography

### F20. probability · PDF p.290 · `high`

$$
X_{1} +\cdot \cdot \cdot +X_{n}
$$

- **原始转写:** `X1 +· · ·+Xn`
- **英文上下文:** so another way of thinking about this is to let Yn = site points identified. It is then not hard to see that any two lines meet in exactly one point (since any to have mean 0 and variance 1, and the probability
- **转写说明:** clean mathematical typography

### F21. limit · PDF p.290 · `high`

$$
(z_{1}, z_{2},..., z_{n + 1} )
$$

- **原始转写:** `(z1, z2,..., zn+1)`
- **英文上下文:** plex projective n-space is the set of all points of the of heights of adults in a given town, have a familiar A useful application of the central limit theorem λ is a nonzero complex scalar. This is the set of all
- **转写说明:** clean mathematical typography

### F22. limit · PDF p.290 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
(z_{1}, z_{2}, . . . , z_{n + 1} ) z^{i} is 0, with
```

- **原始转写:** `(z1, z2,..., zn+1) zi is 0, with`
- **英文上下文:** plex projective n-space is the set of all points of the of heights of adults in a given town, have a familiar A useful application of the central limit theorem λ is a nonzero complex scalar. This is the set of all
- **转写说明:** clean mathematical typography

### F23. limit · PDF p.290 · `high`

$$
(\lambda z_{1}, \lambda z_{2},..., \lambda z_{n + 1} )
$$

- **原始转写:** `(λz1, λz2,..., λzn+1)`
- **英文上下文:** plex projective n-space is the set of all points of the of heights of adults in a given town, have a familiar A useful application of the central limit theorem λ is a nonzero complex scalar. This is the set of all
- **转写说明:** clean mathematical typography

### F24. mathematical-expression · PDF p.290 · `high`

$$
\mathbb{C}^{n + 1}
$$

- **原始转写:** `Cn+1`
- **英文上下文:** “complex lines” in Cn+1that pass through the origin.
- **转写说明:** clean mathematical typography

### F25. mathematical-expression · PDF p.290 · `high`

$$
Y_{1} + \cdot \cdot \cdot + Y_{n}
$$

- **原始转写:** `Y1 + · · · + Yn`
- **英文上下文:** then we can write X as a sum Y1 + · · · + Yn, where
- **转写说明:** clean mathematical typography

### F26. mathematical-expression · PDF p.290 · `high`

$$
2\pi e^{- y 2 / 2} dy.
$$

- **原始转写:** `2πe-y2/2 dy.`
- **英文上下文:** A quadratic form is a homogeneous polynomial of √ n→∞P(X ⩽1 2n + 1
- **转写说明:** clean mathematical typography

### F27. inequality · PDF p.290 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
P_{n \to \infty}(X \le ^{1}
```

- **原始转写:** `n→∞P(X ⩽1`
- **英文上下文:** √ 2πe-y2/2 dy. 2n + 1
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F28. equation-or-identity · PDF p.290 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
n_{2} + 1 nx) =_{-\infty}
```

- **原始转写:** `2n + 1nx) =-∞`
- **英文上下文:** 2πe-y2/2 dy. n→∞P(X ⩽1 an example is q(x1, x2, x3) = x2 the coefficients 1, -3, and 4 are integers, but the idea
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F29. equation-or-identity · PDF p.290 · `high`

$$
q(x_{1}, x_{2}, x_{3}) = x^{2}
$$

- **原始转写:** `q(x1, x2, x3) = x2`
- **英文上下文:** degree 2 in some finite set of unknowns x1, x2,..., xn: -∞ the coefficients 1, -3, and 4 are integers, but the idea generalizes straightforwardly from Z to any ring R.
- **转写说明:** clean mathematical typography


## 定理、命题与理论陈述

### T1. 定理 · PDF p.289-290 · `high`

**中文导读：** 这是“The Normal Distribution and the Central Limit Theorem”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> the Central Limit Theorem As we have seen, for the binomial distribution with parameters n and p, the probability p k is given by the n p k (1 - p) n - k.

### T2. 公式性陈述 · PDF p.289-290 · `medium`

**中文导读：** 这是“The Normal Distribution and the Central Limit Theorem”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> If n is large and you plot the formula k points (k, p k) on a graph, then you will notice that they lie in a bell-shaped curve that has a sharp peak around the mean np.

### T3. 公式性陈述 · PDF p.289-290 · `medium`

**中文导读：** 这是“The Normal Distribution and the Central Limit Theorem”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> If we do this, then the twodimensional “density function” is given by the formula (1 / 2 π) e - x 2 / 2 e - y 2 / 2, which can conveniently be written as (1 / 2 π) e - r 2 / 2, where r denotes the length of (x, y).

### T4. 定理 · PDF p.289-290 · `high`

**中文导读：** 这是“The Normal Distribution and the Central Limit Theorem”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> The central limit theorem states that, for any sequence of independent and identically distributed random variables X 1, X 2,...

### T5. 定理 · PDF p.289-290 · `high`

**中文导读：** 这是“The Normal Distribution and the Central Limit Theorem”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> A useful application of the central limit theorem is to simplify what look like impossibly complicated calculations.

### T6. 定理 · PDF p.289-290 · `high`

**中文导读：** 这是“The Normal Distribution and the Central Limit Theorem”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Then, by the central limit theorem, x √ 2 π e - y 2 / 2 d y. n →∞ P (X ⩽ 1 2 n + 1 √ lim nx) = -∞ III.72 Projective Space


## 数学概念清单

- **标准正态分布 — standard normal distribution** · PDF p.289
- **Gaussian 分布 — Gaussian distribution** · PDF p.289
- **rotational invariance — rotational invariance** · PDF p.289
- **only — only** · PDF p.289
- **中心极限定理 — central limit theorem** · PDF p.290
- **直线 — line** · PDF p.290
- **什么 — what-** · PDF p.290
- **ever — ever** · PDF p.290
- **com — com-** · PDF p.290
- **plex 射影 — plex projective** · PDF p.290
- **空间 — space** · PDF p.290

## 展开的原书交叉引用

### R1. 傅里叶变换 (III.27)

- **对应英文:** The Fourier Transform
- **图谱节点:** `concept-fourier-transform`
- **出现次数:** 1
- **证据 PDF 页:** 289
> 原文在 PDF 第 289 页显式引用“傅里叶变换（III.27）”。


## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
