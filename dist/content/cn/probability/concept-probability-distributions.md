---
id: concept-probability-distributions
lang: cn
name: 概率分布
name_other: Probability Distributions
name_cn: 概率分布
name_en: Probability Distributions
kind: concept
kind_label: 数学概念
branch: probability
branch_name: 概率与统计
summary: 描述随机变量可能取值及其概率或密度。
summary_cn: 描述随机变量可能取值及其概率或密度。
summary_en: Probability Distributions is presented as a central concept associated with Probability & Statistics. The knowledge
  card records its mathematical role, motivating questions, representative structure, and links to neighboring topics.
intuition: ''
objects:
- heads
- James Norris
- sample 空间
- 概率分布
- binomial 分布
- 几何分布
- uniform 分布
- Bernoulli 分布
- parameter
- Poisson 分布
- 点
- subsets
- something
- every
- 概率空间
- 概率 measure
- density
- 概率 density
- 随机变量
- expo
- nential 分布 parameter
- 分布
- memorylessness
- independent
- 含义
- expectation
- variance
- event
- 标准偏差
- 数
key_ideas: []
questions:
- 事件发生的概率多大？
- 平均与波动如何刻画？
section: III.71
book_page: 263
book_page_end: 267
pdf_page: 286
pdf_page_end: 290
author: James Norris
status: null
status_cn: null
status_en: null
level: 2
value: 3.2
color: '#60a5fa'
keywords:
- 概率分布
- Probability Distributions
- III.71
- 概率与统计
- Probability & Statistics
- heads
- James Norris
- sample 空间
- binomial 分布
- 几何分布
- uniform 分布
- Bernoulli 分布
- parameter
- Poisson 分布
- 点
- subsets
- something
- every
- 概率空间
- 概率 measure
- density
- 概率 density
- 随机变量
- expo
- nential 分布 parameter
- 分布
- memorylessness
- independent
- 含义
- expectation
- variance
- event
- 标准偏差
- 数
- sample average
- 大 num的weak law
- bers
- 大数的strong law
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
source_synopsis_en: Probability Distributions is presented as a central concept associated with Probability & Statistics.
  The knowledge card records its mathematical role, motivating questions, representative structure, and links to neighboring
  topics.
outline:
- number: '1'
  title_en: Discrete Distributions
  title_cn: 离散分布
  pdf_page: 286
  book_page: 263
- number: '2'
  title_en: Probability Spaces
  title_cn: 概率空间
  pdf_page: 287
  book_page: 264
- number: '3'
  title_en: Continuous Probability Distributions
  title_cn: 连续型概率分布
  pdf_page: 287
  book_page: 264
- number: '4'
  title_en: Random Variables, Mean, and Variance
  title_cn: 随机变量、均值与方差
  pdf_page: 288
  book_page: 265
- number: '5'
  title_en: The Normal Distribution and the Central Limit Theorem
  title_cn: 正态分布与中心极限定理
  pdf_page: 289
  book_page: 266
parent: null
parent_article: null
content_status: deep-source-theory-card
translation_quality: curated
source_kind: null
source_sha256: fb9553c5a83769444324ab84afd9c146ca447e3870edd7d354129bfa7f8368ba
source_character_count: null
content_path: cn/probability/concept-probability-distributions.md
relations:
- target: branch-probability
  type: belongs_to
  label: 归属
  note: 概率分布在本图中主要归入概率与统计。
  directed: true
  weight: 0.55
  hidden: true
  layer: curated
- target: concept-countability
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“概率分布”显式引用“可数集与不可数集（III.11）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 287
  count: 1
  evidence_en:
  - be important that this should be true not just for finite unions but even for countably infinite [III.11] ones as well.
    (Related to this point is the fact that one does
- target: concept-exp-log
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“概率分布”显式引用“指数函数与对数函数（III.25）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 288
  count: 1
  evidence_en:
  - that have this property are exponential functions [III.25], that is, functions of the form G(t) = e - λt for some positive
    λ . Since 1 - G(t) represents the proba-
- target: concept-fourier-transform
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“概率分布”显式引用“傅里叶变换（III.27）”，聚合 1 次。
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
- target: concept-measures
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“概率分布”显式引用“测度（III.55）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 287
  count: 1
  evidence_en:
  - not attempt to define P (A) for every subset A of Ω but just for measurable subsets [III.55]. For our purposes, III. Mathematical
    Concepts
math_content_version: 0.5.0
source_catalog_id: concept-probability-distributions
definition_count: 22
theory_statement_count: 12
formula_count: 79
concept_marker_count: 45
expanded_reference_count: 4
formula_confidence:
  medium: 12
  high: 47
  low: 20
---

# 概率分布

> English: **Probability Distributions**

## 概览

描述随机变量可能取值及其概率或密度。

## 知识地图坐标

- 类型：**数学概念**
- 分支：**概率与统计**
- 原书位置：**III.71**
- 书中页码：**263**
- PDF 页码：**286**
- 作者：**James Norris**

## 核心问题

- 事件发生的概率多大？
- 平均与波动如何刻画？

## 原文章节结构

- **1 离散分布** （PDF p.286）
- **2 概率空间** （PDF p.287）
- **3 连续型概率分布** （PDF p.287）
- **4 随机变量、均值与方差** （PDF p.288）
- **5 正态分布与中心极限定理** （PDF p.289）

## 直接联系

- **归属** → **概率与统计**：概率分布在本图中主要归入概率与统计。
- **书内交叉引用** → **可数集与不可数集**：原书在“概率分布”中显式指向“可数集与不可数集”（聚合 1 次）。
- **书内交叉引用** → **指数函数与对数函数**：原书在“概率分布”中显式指向“指数函数与对数函数”（聚合 1 次）。
- **书内交叉引用** → **傅里叶变换**：原书在“概率分布”中显式指向“傅里叶变换”（聚合 1 次）。
- **书内交叉引用** → **测度**：原书在“概率分布”中显式指向“测度”（聚合 1 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# 概率分布：完整数学理论卡

> English: **Probability Distributions**

## 来源与覆盖

- **原书位置:** III.71
- **数学分支:** probability
- **定义陈述:** 22
- **理论陈述:** 12
- **公式:** 79
- **概念标记:** 45
- **显式引用:** 4

## 严谨定义与定义性陈述

### D1. binomial 分布

- **英文术语:** binomial distribution
- **证据位置:** PDF p.286-290; confidence `high`

**中文结构化表述：** 原文将该对象命名为“binomial 分布”；严格条件见英文陈述。

**原文严谨表述：**

> So, the probability n p k (1 - p) n - k. of having exactly k successes is p k = k This is called the binomial distribution with parameters n and p.

### D2. 几何分布

- **英文术语:** geometric distribution
- **证据位置:** PDF p.286-290; confidence `high`

**中文结构化表述：** 原文将该对象命名为“几何分布”；严格条件见英文陈述。

**原文严谨表述：**

> It is called the geometric distribution of parameter p.

### D3. sample 空间

- **英文术语:** sample space
- **证据位置:** PDF p.286-290; confidence `medium`

**中文结构化表述：** “sample 空间”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> The obvious sample space to take consists of a circular disk, the points of which represent where the dart lands.

### D4. 概率分布

- **英文术语:** probability distribution
- **证据位置:** PDF p.286-290; confidence `medium`

**中文结构化表述：** “概率分布”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> The function P itself is known as a probability measure or probability distribution.

### D5. nential 分布 parameter

- **英文术语:** nential distribution with parameter
- **证据位置:** PDF p.286-290; confidence `high`

**中文结构化表述：** 原文将该对象命名为“nential 分布 parameter”；严格条件见英文陈述。

**原文严谨表述：**

> Probability Distributions [a, b], we now calculate b b λ e - λx d x = e - λa - e - λb. f (x) d x = a a The resulting probability distribution is called the exponential distribution with parameter λ.

### D6. 概率空间

- **英文术语:** probability space
- **证据位置:** PDF p.286-290; confidence `high`

**中文结构化表述：** “概率空间”按英文陈述中的等式、集合或公理条件定义。

**原文严谨表述：**

> Random Variables, Mean, and Variance Given a probability space, an event is defined to be a (sufficiently nice) subset of that space.

### D7. 随机变量

- **英文术语:** random variable
- **证据位置:** PDF p.286-290; confidence `high`

**中文结构化表述：** 原文将该对象命名为“随机变量”；严格条件见英文陈述。

**原文严谨表述：**

> P (X = k) = p k = k A function like this is called a random variable.

### D8. 随机变量

- **英文术语:** random variable
- **证据位置:** PDF p.286-290; confidence `medium`

**中文结构化表述：** “随机变量”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> Associated with a random variable X are two important numbers that begin to characterize it, called the mean or expectation E (X) and the variance var (X).

### D9. 含义

- **英文术语:** mean
- **证据位置:** PDF p.286-290; confidence `medium`

**中文结构化表述：** “含义”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> The mean tells us how big X is on average.

### D10. 标准偏差

- **英文术语:** standard deviation
- **证据位置:** PDF p.286-290; confidence `medium`

**中文结构化表述：** “标准偏差”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> The variance, or more precisely its square root, ∫ var (X), tells us how far the standard deviation σ = away X lies, typically, from its mean.

### D11. 含义

- **英文术语:** mean
- **证据位置:** PDF p.286-290; confidence `medium`

**中文结构化表述：** “含义”的严格含义由下列英文陈述给出。

**原文严谨表述：**

> This gives you some useful information, but by no means a complete picture of how the marks are distributed.

### D12. 概率分布

- **英文术语:** probability distribution
- **证据位置:** PDF p.286-290; confidence `medium`

**中文结构化表述：** “概率分布”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> To model this situation let the sample space Ω consist of the hundred people and let the probability distribution be the uniform distribution.

### D13. variance

- **英文术语:** variance
- **证据位置:** PDF p.286-290; confidence `medium`

**中文结构化表述：** “variance”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> Then in the first situation, the variance will be small, since almost everybody’s mark is close to the mean of 75%; whereas in the second it is close to 25 2 = 625, since almost everybody’s mark was about 25 away from the mean.

### D14. sample average

- **英文术语:** sample average
- **证据位置:** PDF p.286-290; confidence `medium`

**中文结构化表述：** “sample average”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> It follows that if all the X i have the same distribution with mean μ and variance σ 2, then the variance of the sample average ¯ X = n - 1 (X 1 + · · · + X n) is n - 2 (nσ 2) = σ 2 /n, which tends to zero as n tends to infinity.

### D15. sample average

- **英文术语:** sample average
- **证据位置:** PDF p.286-290; confidence `medium`

**中文结构化表述：** “sample average”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> Thus, the sample average “converges in probability” to the mean μ.

### D16. 数

- **英文术语:** numbers
- **证据位置:** PDF p.286-290; confidence `high`

**中文结构化表述：** 原文将该对象命名为“数”；严格条件见英文陈述。

**原文严谨表述：**

> This result is called the weak law of large numbers.

### D17. 点

- **英文术语:** points
- **证据位置:** PDF p.286-290; confidence `medium`

**中文结构化表述：** “点”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> If n is large and you plot the formula k points (k, p k) on a graph, then you will notice that they lie in a bell-shaped curve that has a sharp peak around the mean np.

### D18. 标准偏差

- **英文术语:** standard deviation
- **证据位置:** PDF p.286-290; confidence `medium`

**中文结构化表述：** “标准偏差”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> To put this differently, if you toss a biased coin a large number of times, then the number of heads, minus its mean and divided by its standard deviation, is close to a standard normal random variable. √ 2 π) e - x 2 / 2 occurs in a huge variety The function (1 / of mathematical contexts, from probability theory to fourier analysis [III.27] to quantum mechanics.

### D19. 分布

- **英文术语:** distribution
- **证据位置:** PDF p.286-290; confidence `medium`

**中文结构化表述：** “分布”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> We could model this as the result of adding two independent normal distributions at right angles to each other: one for the x -coordinate and one for the y -coordinate (each having mean 0 and variance 1, say).

### D20. Definition 20

- **英文术语:** Definition 20
- **证据位置:** PDF p.286-290; confidence `high`

**中文结构化表述：** 原文将该对象命名为“”；严格条件见英文陈述。

**原文严谨表述：**

> (This is why it is called “rotationally invariant.”) This very appealing property holds in more dimensions as well.

### D21. variance

- **英文术语:** variance
- **证据位置:** PDF p.286-290; confidence `medium`

**中文结构化表述：** “variance”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> (with finite mean μ and nonzero finite variance σ 2), we have √ lim n →∞ P (X 1 + · · · + X n ⩽ nμ + nσx) x 2 π e - y 2 / 2 d y √ = -∞ for every real number x.

### D22. variance

- **英文术语:** variance
- **证据位置:** PDF p.286-290; confidence `medium`

**中文结构化表述：** “variance”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> This rescales X 1 +· · ·+ X n to have mean 0 and variance 1, and the probability ⩽ x.


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. probability · PDF p.286 · `medium`

$$
{0, 1, 2,..., n}
$$

- **原始转写:** `{0, 1, 2,..., n}`
- **英文上下文:** space the set {0, 1, 2,..., n}. The probability that the
- **转写说明:** fragment, residual prose, or long multi-line expression

### F2. mathematical-expression · PDF p.286 · `medium`

$$
k!(n -k)!,
$$

- **原始转写:** `k!(n -k)!,`
- **英文上下文:** n n! = k
- **转写说明:** fragment, residual prose, or long multi-line expression

### F3. mathematical-expression · PDF p.286 · `high`

$$
2^{- n}.
$$

- **原始转写:** `2-n.`
- **英文上下文:** n k
- **转写说明:** clean mathematical typography

### F4. probability · PDF p.286 · `high`

$$
p^{k}(1 -p)^{n - k}
$$

- **原始转写:** `pk(1 -p)n-k`
- **英文上下文:** and n -k failures is pk(1 -p)n-k. So, the probability
- **转写说明:** clean mathematical typography

### F5. mathematical-expression · PDF p.286 · `high`

$$
p^{k}(1 -p)^{n - k}.
$$

- **原始转写:** `pk(1 -p)n-k.`
- **英文上下文:** n k 2. Notice that our sample space is now the set of
- **转写说明:** clean mathematical typography

### F6. mathematical-expression · PDF p.286 · `medium`

$$
{0, 1}
$$

- **原始转写:** `{0, 1}`
- **英文上下文:** heads, we could use the set {0, 1} instead: after one
- **转写说明:** fragment, residual prose, or long multi-line expression

### F7. equation-or-identity · PDF p.286 · `high`

$$
p_{k} = (1-p)^{k - 1} p.
$$

- **原始转写:** `pk = (1-p)k-1p.`
- **英文上下文:** k-1 failures followed by a success is pk = (1-p)k-1p.
- **转写说明:** clean mathematical typography

### F8. probability · PDF p.286 · `high`

$$
\frac{\infty}{k}_{= 1} p_{k}
$$

- **原始转写:** `∞k=1pk`
- **英文上下文:** If Ω is a set of size n, then the uniform distribution to 1 is requiring that a certain infinite series (the series ability of 1/n to each element of Ω. However, it is often Now let us imagine a somewhat more complicated
- **转写说明:** clean mathematical typography

### F9. probability · PDF p.287 · `high`

$$
p = \lambda /n.
$$

- **原始转写:** `p = λ/n.`
- **英文上下文:** each with probability p of success. That is, we have the binomial distribution with parameters n and p, where Notice that as n gets larger, p gets smaller. Also, the approximations just made become better and better. It
- **转写说明:** clean mathematical typography

### F10. definition · PDF p.287 · `high`

$$
\lambda ^{- \lambda k}/k
$$

- **原始转写:** `-λλk/k`
- **英文上下文:** converge to pk = e-λλk/k!. These numbers define a dis-
- **转写说明:** clean mathematical typography

### F11. mathematical-expression · PDF p.287 · `medium`

$$
[0, 1]
$$

- **原始转写:** `[0, 1]`
- **英文上下文:** the interval [0, 1]. We would like to capture the idea
- **转写说明:** fragment, residual prose, or long multi-line expression

### F12. probability · PDF p.287 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
])_{2} =_{1 / 3} 1 dx = 1
```

- **原始转写:** `2]) =1/31 dx = 1`
- **英文上下文:** integral P([1 3, 1 6. More generally, the probability associated with an interval [a, b] will just
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F13. mathematical-expression · PDF p.287 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
P([^{1}
```

- **原始转写:** `P([1`
- **英文上下文:** 2] say, by calculating the 1/2 3, 1 1/31 dx = 1
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F14. mathematical-expression · PDF p.287 · `high`

$$
P(A)+P(B)
$$

- **原始转写:** `P(A)+P(B)`
- **英文上下文:** then P(A∪B) should be P(A)+P(B). From this it follows
- **转写说明:** clean mathematical typography

### F15. mathematical-expression · PDF p.287 · `medium`

$$
P(A\cup B)
$$

- **原始转写:** `P(A∪B)`
- **英文上下文:** then P(A∪B) should be P(A)+P(B). From this it follows
- **转写说明:** fragment, residual prose, or long multi-line expression

### F16. mathematical-expression · PDF p.287 · `high`

$$
P(A_{1} \cup \cdot \cdot \cdot \cup A_{n})
$$

- **原始转写:** `P(A1 ∪· · ·∪An)`
- **英文上下文:** must be 1). Also, if A and B are disjoint subsets of Ω, then P(A∪B) should be P(A)+P(B). From this it follows is equal to P(A1)+· · ·+P(An). Actually, it turns out to be important that this should be true not just for finite
- **转写说明:** clean mathematical typography

### F17. mathematical-expression · PDF p.287 · `high`

$$
P(A_{1})+\cdot \cdot \cdot +P(A_{n})
$$

- **原始转写:** `P(A1)+· · ·+P(An)`
- **英文上下文:** is equal to P(A1)+· · ·+P(An). Actually, it turns out to
- **转写说明:** clean mathematical typography

### F18. mathematical-expression · PDF p.287 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
,^{- \lambda x}
```

- **原始转写:** `-λx,`
- **英文上下文:** stant λ. Consider the density function f(x) = λe-λx,
- **转写说明:** clean mathematical typography

### F19. equation-or-identity · PDF p.287 · `high`

$$
f(x) = \lambda
$$

- **原始转写:** `f(x) = λ`
- **英文上下文:** stant λ. Consider the density function f(x) = λe-λx,
- **转写说明:** clean mathematical typography

### F20. probability · PDF p.288 · `medium`

$$
[a, b]
$$

- **原始转写:** `[a, b]`
- **英文上下文:** Probability Distributions number of 1s in the sequence ω. We then write b
- **转写说明:** fragment, residual prose, or long multi-line expression

### F21. mathematical-expression · PDF p.288 · `high`

$$
p^{k}(1 -p)^{n - k}.
$$

- **原始转写:** `pk(1 -p)n-k.`
- **英文上下文:** n P(X = k) = pk = k
- **转写说明:** clean mathematical typography

### F22. equation-or-identity · PDF p.288 · `high`

$$
\lambda e^{- \lambda x} dx = e^{- \lambda a} -e^{- \lambda b}.
$$

- **原始转写:** `λe-λxdx = e-λa-e-λb.`
- **英文上下文:** b f (x) dx = a
- **转写说明:** clean mathematical typography

### F23. equation-or-identity · PDF p.288 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
P(X = k) = p_{k} =
```

- **原始转写:** `P(X = k) = pk =`
- **英文上下文:** n pk(1 -p)n-k. k P(A) = P(X ∈A) = P({ω ∈Ω : X(ω) ∈A}).
- **转写说明:** expression appears truncated

### F24. equation-or-identity · PDF p.288 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
f (x) dx =
```

- **原始转写:** `f (x) dx =`
- **英文上下文:** b λe-λxdx = e-λa-e-λb. a
- **转写说明:** expression appears truncated

### F25. equation-or-identity · PDF p.288 · `high`

$$
P(A) = P(X \in A) = P({\omega \in \Omega : X(\omega ) \in A}).
$$

- **原始转写:** `P(A) = P(X ∈A) = P({ω ∈Ω : X(ω) ∈A}).`
- **英文上下文:** P(X = k) = pk = k \sum
- **转写说明:** clean mathematical typography

### F26. mathematical-expression · PDF p.288 · `high`

$$
G(s + t)/G(s)
$$

- **原始转写:** `G(s + t)/G(s)`
- **英文上下文:** G(s + t)/G(s), so this has to equal G(t). Equivalently,
- **转写说明:** clean mathematical typography

### F27. probability · PDF p.288 · `high`

$$
G(s + t) = G(s)G(t)
$$

- **原始转写:** `G(s + t) = G(s)G(t)`
- **英文上下文:** G(s + t)/G(s), so this has to equal G(t). Equivalently, the distribution of X would not provide the answer, whereas our richer model of regarding X as a function that have this property are exponential functions
- **转写说明:** clean mathematical typography

### F28. equation-or-identity · PDF p.288 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
G(t) =
```

- **原始转写:** `G(t) =`
- **英文上下文:** [III.25], that is, functions of the form G(t) = e-λtfor
- **转写说明:** expression appears truncated

### F29. mathematical-expression · PDF p.288 · `high`

$$
X_{i}(\omega ) \in A_{i}
$$

- **原始转写:** `Xi(ω) ∈Ai`
- **英文上下文:** say, meaning that the subset of Ω where Xi(ω) ∈Ai
- **转写说明:** clean mathematical typography

### F30. probability · PDF p.288 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
P(X_{1} \in
```

- **原始转写:** `P(X1 ∈`
- **英文上下文:** for all i has probability given by the product P(X1 ∈
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F31. mathematical-expression · PDF p.288 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
A_{1}) \times \cdot \cdot \cdot \times P(X_{n} \in A_{n})
```

- **原始转写:** `A1) × · · · × P(Xn ∈An)`
- **英文上下文:** 0f (x) dx, from which it is easy to deduce that equal f (x) = λe-λx. Ai.
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F32. equation-or-identity · PDF p.288 · `high`

$$
f (x) = \lambda e^{- \lambda x}.
$$

- **原始转写:** `f (x) = λe-λx.`
- **英文上下文:** equal A1) × · · · × P(Xn ∈An) for all possible sets of values Ai. We shall come to the third, and most important, dis-
- **转写说明:** clean mathematical typography

### F33. definition · PDF p.288 · `high`

$$
P(X = k) = p_{k}
$$

- **原始转写:** `P(X = k) = pk`
- **英文上下文:** tion of X. If X takes integer values, with distribution Given a probability space, an event is defined to be a (sufficiently nice) subset of that space. For example, if the probability space is the interval [0, 1] with the uni-
- **转写说明:** clean mathematical typography

### F34. mathematical-expression · PDF p.288 · `high`

$$
(k -\mu )^{2}p_{k},
$$

- **原始转写:** `(k -μ)2pk,`
- **英文上下文:** \sum E(X) = kpk,
- **转写说明:** clean mathematical typography

### F35. equation-or-identity · PDF p.288 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
E(X) =
```

- **原始转写:** `E(X) =`
- **英文上下文:** \sum (k -μ)2pk, kpk, var(X) =
- **转写说明:** expression appears truncated

### F36. equation-or-identity · PDF p.288 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
(X) =
```

- **原始转写:** `(X) =`
- **英文上下文:** E(X) = kpk, k
- **转写说明:** expression appears truncated

### F37. probability · PDF p.288 · `medium`

$$
[0, 1]
$$

- **原始转写:** `[0, 1]`
- **英文上下文:** the probability space is the interval [0, 1] with the uni-
- **转写说明:** fragment, residual prose, or long multi-line expression

### F38. probability · PDF p.288 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
,_{2} 1]
```

- **原始转写:** `2, 1]`
- **英文上下文:** the probability space is the interval [0, 1] with the uniform distribution, then the interval [1 where μ = E(X). The mean tells us how big X is on represents a randomly chosen number between 0 and
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F39. equation-or-identity · PDF p.288 · `high`

$$
\mu = E(X)
$$

- **原始转写:** `μ = E(X)`
- **英文上下文:** where μ = E(X). The mean tells us how big X is on
- **转写说明:** clean mathematical typography

### F40. equation-or-identity · PDF p.288 · `high`

$$
(X) = E(X^{2}) -E(X)^{2}.
$$

- **原始转写:** `(X) = E(X2) -E(X)2.`
- **英文上下文:** \int var(X), tells us how far
- **转写说明:** clean mathematical typography

### F41. mathematical-expression · PDF p.288 · `high`

$$
p^{k}(1 -p)^{n - k}
$$

- **原始转写:** `pk(1 -p)n-k`
- **英文上下文:** n heads is pk = ple take an exam and you are told that their average
- **转写说明:** clean mathematical typography

### F42. equation-or-identity · PDF p.288 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
p_{k} =
```

- **原始转写:** `pk =`
- **英文上下文:** n pk(1 -p)n-k, and we described that ple take an exam and you are told that their average k
- **转写说明:** expression appears truncated

### F43. probability · PDF p.288 · `medium`

$$
{0, 1, 2,..., n}.
$$

- **原始转写:** `{0, 1, 2,..., n}.`
- **英文上下文:** as a distribution on the sample space {0, 1, 2,..., n}.
- **转写说明:** fragment, residual prose, or long multi-line expression

### F44. mathematical-expression · PDF p.289 · `high`

$$
p^{k}(1 -p)^{n - k}
$$

- **原始转写:** `pk(1 -p)n-k`
- **英文上下文:** pk(1 -p)n-k. If n is large and you plot the
- **转写说明:** clean mathematical typography

### F45. mathematical-expression · PDF p.289 · `high`

$$
(k, p_{k})
$$

- **原始转写:** `(k, pk)`
- **英文上下文:** points (k, pk) on a graph, then you will notice that they
- **转写说明:** clean mathematical typography

### F46. definition · PDF p.289 · `medium`

$$
np(1 -p)
$$

- **原始转写:** `np(1 -p)`
- **英文上下文:** \int order of magnitude of the distribution. Let us assume for simplicity that np is an integer, and define a new probability distribution
- **转写说明:** fragment, residual prose, or long multi-line expression

### F47. definition · PDF p.289 · `high`

$$
q_{k} by q_{k} = p_{k + np}
$$

- **原始转写:** `qk by qk = pk+np`
- **英文上下文:** of the distribution. Let us assume for simplicity that np is an integer, and define a new probability distribution you now rescale the graph, compressing horizontally \int
- **转写说明:** clean mathematical typography

### F48. definition · PDF p.289 · `high`

$$
(k, q_{k})
$$

- **原始转写:** `(k, qk)`
- **英文上下文:** of the distribution. Let us assume for simplicity that np is an integer, and define a new probability distribution you now rescale the graph, compressing horizontally \int
- **转写说明:** clean mathematical typography

### F49. mathematical-expression · PDF p.289 · `high`

$$
2\pi e^{- x 2 / 2}.
$$

- **原始转写:** `2πe-x2/2.`
- **英文上下文:** the same factor, then the points will all lie close to the graph of √ f(x) =
- **转写说明:** clean mathematical typography

### F50. probability · PDF p.289 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
f(x) =
```

- **原始转写:** `f(x) =`
- **英文上下文:** 2πe-x2/2. √ This is the density function of a famous distribution known as the standard normal distribution on R. It is
- **转写说明:** expression appears truncated

### F51. equation-or-identity · PDF p.289 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
, then_{2} E(X) =
```

- **原始转写:** `2, then E(X) =`
- **英文上下文:** ber of heads in n tosses, that is, if X is binomially distributed with parameters n and1 2n. The variance of X is1
- **转写说明:** expression appears truncated

### F52. probability · PDF p.289 · `high`

$$
\sigma =^{1}
$$

- **原始转写:** `σ =1`
- **英文上下文:** with which to measure the spread of the distribution √n. This allows us to see that X/n is close to 2with probability close to 1 for large n, in accordance with experience.
- **转写说明:** clean mathematical typography

### F53. probability · PDF p.289 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
(X_{1}+\cdot \cdot \cdot +X_{n}) = var(X_{1})+\cdot \cdot \cdot +
```

- **原始转写:** `(X1+· · ·+Xn) = var(X1)+· · ·+`
- **英文上下文:** with experience. More generally, if X1, X2,..., Xn are independent ranvar(Xn). It follows that if all the Xi have the same distribution with mean μ and variance σ2, then the vari-
- **转写说明:** expression appears truncated

### F54. mathematical-expression · PDF p.289 · `high`

$$
(X_{n})
$$

- **原始转写:** `(Xn)`
- **英文上下文:** var(Xn). It follows that if all the Xi have the same dis-
- **转写说明:** clean mathematical typography

### F55. probability · PDF p.289 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
2\pi )e^{- x 2 / 2}
```

- **原始转写:** `2π)e-x2/2`
- **英文上下文:** a standard normal random variable. √ The function (1/ of mathematical contexts, from probability theory to
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F56. transform · PDF p.289 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
(1/
```

- **原始转写:** `(1/`
- **英文上下文:** √ 2π)e-x2/2occurs in a huge variety of mathematical contexts, from probability theory to fourier analysis [III.27] to quantum mechanics. Why
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F57. equation-or-identity · PDF p.289 · `high`

$$
X = n^{- 1} (X_{1} + \cdot \cdot \cdot + X_{n})
$$

- **原始转写:** `X = n-1(X1 + · · · + Xn)`
- **英文上下文:** tribution with mean μ and variance σ2, then the variance of the sample average¯ n-2(nσ2) = σ2/n, which tends to zero as n tends to infinity. This observation can be used to prove that, for
- **转写说明:** clean mathematical typography

### F58. equation-or-identity · PDF p.289 · `high`

$$
n^{- 2} (n\sigma ^{2}) = \sigma ^{2}/n
$$

- **原始转写:** `n-2(nσ2) = σ2/n`
- **英文上下文:** n-2(nσ2) = σ2/n, which tends to zero as n tends to
- **转写说明:** clean mathematical typography

### F59. probability · PDF p.289 · `medium`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
X -\mu |
```

- **原始转写:** `X -μ|`
- **英文上下文:** infinity. This observation can be used to prove that, for any ϵ > 0, the probability that |¯ tends to zero as n tends to infinity. Thus, the sample average “converges in probability” to the mean μ.
- **转写说明:** fragment, residual prose, or long multi-line expression

### F60. mathematical-expression · PDF p.289 · `high`

$$
-x^{2}/2
$$

- **原始转写:** `-x2/2`
- **英文上下文:** (1/2π)e-x2/2e-y2/2, which can conveniently be written
- **转写说明:** clean mathematical typography

### F61. mathematical-expression · PDF p.289 · `high`

$$
-y^{2}/2
$$

- **原始转写:** `-y2/2`
- **英文上下文:** (1/2π)e-x2/2e-y2/2, which can conveniently be written
- **转写说明:** clean mathematical typography

### F62. mathematical-expression · PDF p.289 · `medium`

$$
(1/2\pi )
$$

- **原始转写:** `(1/2π)`
- **英文上下文:** (1/2π)e-x2/2e-y2/2, which can conveniently be written
- **转写说明:** fragment, residual prose, or long multi-line expression

### F63. mathematical-expression · PDF p.289 · `medium`

$$
-r 2/2
$$

- **原始转写:** `-r 2/2`
- **英文上下文:** as (1/2π)e-r 2/2, where r denotes the length of (x, y).
- **转写说明:** fragment, residual prose, or long multi-line expression

### F64. inequality · PDF p.290 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
P_{n \to \infty}(X_{1} + \cdot \cdot \cdot + X_{n} \le n\mu +
```

- **原始转写:** `n→∞P(X1 + · · · + Xn ⩽nμ +`
- **英文上下文:** to add one “point at infinity” for each possible slope lim nσx) that a line can have. With an appropriate topology, this
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F65. mathematical-expression · PDF p.290 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
n\sigma x)
```

- **原始转写:** `nσx)`
- **英文上下文:** lim n→∞P(X1 + · · · + Xn ⩽nμ + that a line can have. With an appropriate topology, this x
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F66. definition · PDF p.290 · `high`

$$
2_{-\infty}\pi e^{- y 2 / 2} dy
$$

- **原始转写:** `-∞2πe-y2/2 dy`
- **英文上下文:** x defines the projective plane as a compactification for every real number x. The expected value of X1 + Taking the third definition, a line in the projective
- **转写说明:** clean mathematical typography

### F67. mathematical-expression · PDF p.290 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
\sqrt{}n\sigma ,
```

- **原始转写:** `√nσ,`
- **英文上下文:** · · · + Xn is nμ and its standard deviation is√nσ,
- **转写说明:** clean mathematical typography

### F68. mathematical-expression · PDF p.290 · `high`

$$
\cdot \cdot \cdot + X_{n}
$$

- **原始转写:** `· · · + Xn`
- **英文上下文:** · · · + Xn is nμ and its standard deviation is√nσ,
- **转写说明:** clean mathematical typography

### F69. probability · PDF p.290 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
(X_{1} +\cdot \cdot \cdot +X_{n} -n\mu )/\sqrt{}n\sigma
```

- **原始转写:** `(X1 +· · ·+Xn -nμ)/√nσ`
- **英文上下文:** so another way of thinking about this is to let Yn = site points identified. It is then not hard to see that any two lines meet in exactly one point (since any to have mean 0 and variance 1, and the probability
- **转写说明:** clean mathematical typography

### F70. probability · PDF p.290 · `high`

$$
X_{1} +\cdot \cdot \cdot +X_{n}
$$

- **原始转写:** `X1 +· · ·+Xn`
- **英文上下文:** so another way of thinking about this is to let Yn = site points identified. It is then not hard to see that any two lines meet in exactly one point (since any to have mean 0 and variance 1, and the probability
- **转写说明:** clean mathematical typography

### F71. limit · PDF p.290 · `high`

$$
(z_{1}, z_{2},..., z_{n + 1} )
$$

- **原始转写:** `(z1, z2,..., zn+1)`
- **英文上下文:** plex projective n-space is the set of all points of the of heights of adults in a given town, have a familiar A useful application of the central limit theorem λ is a nonzero complex scalar. This is the set of all
- **转写说明:** clean mathematical typography

### F72. limit · PDF p.290 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
(z_{1}, z_{2}, . . . , z_{n + 1} ) z^{i} is 0, with
```

- **原始转写:** `(z1, z2,..., zn+1) zi is 0, with`
- **英文上下文:** plex projective n-space is the set of all points of the of heights of adults in a given town, have a familiar A useful application of the central limit theorem λ is a nonzero complex scalar. This is the set of all
- **转写说明:** clean mathematical typography

### F73. limit · PDF p.290 · `high`

$$
(\lambda z_{1}, \lambda z_{2},..., \lambda z_{n + 1} )
$$

- **原始转写:** `(λz1, λz2,..., λzn+1)`
- **英文上下文:** plex projective n-space is the set of all points of the of heights of adults in a given town, have a familiar A useful application of the central limit theorem λ is a nonzero complex scalar. This is the set of all
- **转写说明:** clean mathematical typography

### F74. mathematical-expression · PDF p.290 · `high`

$$
\mathbb{C}^{n + 1}
$$

- **原始转写:** `Cn+1`
- **英文上下文:** “complex lines” in Cn+1that pass through the origin.
- **转写说明:** clean mathematical typography

### F75. mathematical-expression · PDF p.290 · `high`

$$
Y_{1} + \cdot \cdot \cdot + Y_{n}
$$

- **原始转写:** `Y1 + · · · + Yn`
- **英文上下文:** then we can write X as a sum Y1 + · · · + Yn, where
- **转写说明:** clean mathematical typography

### F76. mathematical-expression · PDF p.290 · `high`

$$
2\pi e^{- y 2 / 2} dy.
$$

- **原始转写:** `2πe-y2/2 dy.`
- **英文上下文:** A quadratic form is a homogeneous polynomial of √ n→∞P(X ⩽1 2n + 1
- **转写说明:** clean mathematical typography

### F77. inequality · PDF p.290 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
P_{n \to \infty}(X \le ^{1}
```

- **原始转写:** `n→∞P(X ⩽1`
- **英文上下文:** √ 2πe-y2/2 dy. 2n + 1
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F78. equation-or-identity · PDF p.290 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
n_{2} + 1 nx) =_{-\infty}
```

- **原始转写:** `2n + 1nx) =-∞`
- **英文上下文:** 2πe-y2/2 dy. n→∞P(X ⩽1 an example is q(x1, x2, x3) = x2 the coefficients 1, -3, and 4 are integers, but the idea
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F79. equation-or-identity · PDF p.290 · `high`

$$
q(x_{1}, x_{2}, x_{3}) = x^{2}
$$

- **原始转写:** `q(x1, x2, x3) = x2`
- **英文上下文:** degree 2 in some finite set of unknowns x1, x2,..., xn: -∞ the coefficients 1, -3, and 4 are integers, but the idea generalizes straightforwardly from Z to any ring R.
- **转写说明:** clean mathematical typography


## 定理、命题与理论陈述

### T1. 公式性陈述 · PDF p.286-290 · `medium`

**中文导读：** 这是“概率分布”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Therefore, this formula gives us the distribution of the number of experiments up to the first success.

### T2. 公式性陈述 · PDF p.286-290 · `medium`

**中文导读：** 这是“概率分布”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> If X is a random variable and it takes values in a set Y, then the distribution of X is the function P defined on subsets of Y by the formula P(A) = P (X ∈ A) = P ({ω ∈ Ω : X(ω) ∈ A}).

### T3. 公式性陈述 · PDF p.286-290 · `medium`

**中文导读：** 这是“概率分布”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> It is not hard to derive the following useful alternative formula for the variance: var (X) = E (X 2) - E (X) 2.

### T4. 理论陈述 · PDF p.286-290 · `high`

**中文导读：** 这是“概率分布”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> This result is called the weak law of large numbers.

### T5. 理论陈述 · PDF p.286-290 · `high`

**中文导读：** 这是“概率分布”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> There is also a strong law of large numbers, which states that, with probability 1, the sample average of the first n variables converges to μ as n tends to infinity.

### T6. 理论陈述 · PDF p.286-290 · `high`

**中文导读：** 这是“概率分布”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> As its name suggests, the strong law is stronger than the weak law, in the sense that the weak law can be deduced from the strong law.

### T7. 定理 · PDF p.286-290 · `high`

**中文导读：** 这是“概率分布”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Mathematical Concepts The Normal Distribution and the Central Limit Theorem As we have seen, for the binomial distribution with parameters n and p, the probability p k is given by the n p k (1 - p) n - k.

### T8. 公式性陈述 · PDF p.286-290 · `medium`

**中文导读：** 这是“概率分布”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> If n is large and you plot the formula k points (k, p k) on a graph, then you will notice that they lie in a bell-shaped curve that has a sharp peak around the mean np.

### T9. 公式性陈述 · PDF p.286-290 · `medium`

**中文导读：** 这是“概率分布”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> If we do this, then the twodimensional “density function” is given by the formula (1 / 2 π) e - x 2 / 2 e - y 2 / 2, which can conveniently be written as (1 / 2 π) e - r 2 / 2, where r denotes the length of (x, y).

### T10. 定理 · PDF p.286-290 · `high`

**中文导读：** 这是“概率分布”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> The central limit theorem states that, for any sequence of independent and identically distributed random variables X 1, X 2,...

### T11. 定理 · PDF p.286-290 · `high`

**中文导读：** 这是“概率分布”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> A useful application of the central limit theorem is to simplify what look like impossibly complicated calculations.

### T12. 定理 · PDF p.286-290 · `high`

**中文导读：** 这是“概率分布”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Then, by the central limit theorem, x √ 2 π e - y 2 / 2 d y. n →∞ P (X ⩽ 1 2 n + 1 √ lim nx) = -∞ III.72 Projective Space


## 数学概念清单

- **heads — of heads** · PDF p.286
- **James Norris — James Norris** · PDF p.286
- **sample 空间 — sample space** · PDF p.286
- **概率分布 — probability distribution** · PDF p.286
- **binomial 分布 — binomial distribution** · PDF p.286
- **几何分布 — geometric distribution** · PDF p.286
- **uniform 分布 — uniform distribution** · PDF p.286
- **Bernoulli 分布 — Bernoulli distribution with** · PDF p.286
- **parameter — parameter** · PDF p.286
- **Poisson 分布 — Poisson distribution** · PDF p.287
- **点 — points** · PDF p.287
- **subsets — subsets** · PDF p.287
- **something — something** · PDF p.287
- **every — every** · PDF p.287
- **概率空间 — probability space** · PDF p.287
- **概率 measure — probability measure** · PDF p.287
- **density — density** · PDF p.287
- **概率 density — probability density** · PDF p.287
- **随机变量 — random variable** · PDF p.288
- **expo — expo-** · PDF p.288
- **nential 分布 parameter — nential distribution with parameter** · PDF p.288
- **分布 — distribution** · PDF p.288
- **memorylessness — memorylessness** · PDF p.288
- **independent — independent** · PDF p.288
- **含义 — mean** · PDF p.288
- **expectation — expectation** · PDF p.288
- **variance — variance** · PDF p.288
- **event — event** · PDF p.288
- **标准偏差 — standard deviation** · PDF p.288
- **数 — numbers** · PDF p.288
- **sample average — sample average** · PDF p.289
- **大 num的weak law — weak law of large num-** · PDF p.289
- **bers — bers** · PDF p.289
- **大数的strong law — strong law of large numbers** · PDF p.289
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

### R1. 可数集与不可数集 (III.11)

- **对应英文:** Countable and Uncountable Sets
- **图谱节点:** `concept-countability`
- **出现次数:** 1
- **证据 PDF 页:** 287
> 原文在 PDF 第 287 页显式引用“可数集与不可数集（III.11）”。

### R2. 指数函数与对数函数 (III.25)

- **对应英文:** The Exponential and Logarithmic Functions
- **图谱节点:** `concept-exp-log`
- **出现次数:** 1
- **证据 PDF 页:** 288
> 原文在 PDF 第 288 页显式引用“指数函数与对数函数（III.25）”。

### R3. 傅里叶变换 (III.27)

- **对应英文:** The Fourier Transform
- **图谱节点:** `concept-fourier-transform`
- **出现次数:** 1
- **证据 PDF 页:** 289
> 原文在 PDF 第 289 页显式引用“傅里叶变换（III.27）”。

### R4. 测度 (III.55)

- **对应英文:** Measures
- **图谱节点:** `concept-measures`
- **出现次数:** 1
- **证据 PDF 页:** 287
> 原文在 PDF 第 287 页显式引用“测度（III.55）”。


## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
