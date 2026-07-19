---
id: section-concept-probability-distributions-4-random-variables-mean-and-variance-b470cd0
lang: cn
name: 随机变量、均值与方差
name_other: Random Variables, Mean, and Variance
name_cn: 随机变量、均值与方差
name_en: Random Variables, Mean, and Variance
kind: section
kind_label: 原文章节
branch: probability
branch_name: 概率与统计
summary: 本节围绕“随机变量、均值与方差”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“概率分布”以及概率与统计知识体系中的位置。
summary_cn: 本节围绕“随机变量、均值与方差”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“概率分布”以及概率与统计知识体系中的位置。
summary_en: Within “Probability Distributions,” this section develops the topic's definitions, questions, examples, and conceptual
  relationships for “Random Variables, Mean, and Variance.” It is indexed as part of Probability & Statistics and connected
  to the source hierarchy and every explicit cross-reference detected in the book.
intuition: ''
objects:
- event
- 标准偏差
- 数
- sample average
- 大 num的weak law
- bers
- 大数的strong law
- 随机变量
key_ideas: []
questions:
- 事件发生的概率多大？
- 平均与波动如何刻画？
- 数据能支持什么推断？
section: III.71 §4
book_page: 265
book_page_end: 266
pdf_page: 288
pdf_page_end: 289
author: James Norris
status: null
status_cn: null
status_en: null
level: 3
value: 2.45
color: '#60a5fa'
keywords:
- 随机变量、均值与方差
- Random Variables, Mean, and Variance
- III.71 §4
- 概率分布
- Probability Distributions
- event
- 标准偏差
- 数
- sample average
- 大 num的weak law
- bers
- 大数的strong law
- 随机变量
source_synopsis_en: ''
outline: []
parent: concept-probability-distributions
parent_article: concept-probability-distributions
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: 43cafecbaef3495a549ba22fb2e8bd019561f38c34c8ec201d2164c2e8cb7fee
source_character_count: 6033
content_path: cn/probability/section-concept-probability-distributions-4-random-variables-mean-and-variance-b470cd0.md
relations:
- target: concept-probability-distributions
  type: belongs_to
  label: 归属
  note: “随机变量、均值与方差”是“概率分布”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
math_content_version: 0.5.0
source_catalog_id: section-concept-probability-distributions-4-random-variables-mean-and-variance-b470cd0
definition_count: 11
theory_statement_count: 5
formula_count: 21
concept_marker_count: 8
expanded_reference_count: 0
formula_confidence:
  high: 11
  low: 7
  medium: 3
---

# 随机变量、均值与方差

> English: **Random Variables, Mean, and Variance**

## 概览

本节围绕“随机变量、均值与方差”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“概率分布”以及概率与统计知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**概率与统计**
- 原书位置：**III.71 §4**
- 书中页码：**265**
- PDF 页码：**288**
- 作者：**James Norris**
- 所属文章：**概率分布** / Probability Distributions

## 核心问题

- 事件发生的概率多大？
- 平均与波动如何刻画？
- 数据能支持什么推断？

## 直接联系

- **归属** → **概率分布**：“随机变量、均值与方差”是“概率分布”之下的原文章节节点。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# Random Variables, Mean, and Variance：完整数学理论卡

> English: **Random Variables, Mean, and Variance**

## 来源与覆盖

- **原书位置:** III.71 §4
- **数学分支:** probability
- **定义陈述:** 11
- **理论陈述:** 5
- **公式:** 21
- **概念标记:** 8
- **显式引用:** 0

## 严谨定义与定义性陈述

### D1. event

- **英文术语:** event
- **证据位置:** PDF p.288-289; confidence `high`

**中文结构化表述：** “event”按英文陈述中的等式、集合或公理条件定义。

**原文严谨表述：**

> Given a probability space, an event is defined to be a (sufficiently nice) subset of that space.

### D2. 随机变量

- **英文术语:** a random variable
- **证据位置:** PDF p.288-289; confidence `high`

**中文结构化表述：** 原文将该对象命名为“随机变量”；严格条件见英文陈述。

**原文严谨表述：**

> P (X = k) = p k = k A function like this is called a random variable.

### D3. 数

- **英文术语:** numbers
- **证据位置:** PDF p.288-289; confidence `medium`

**中文结构化表述：** “数”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> Associated with a random variable X are two important numbers that begin to characterize it, called the mean or expectation E (X) and the variance var (X).

### D4. Definition 4

- **英文术语:** Definition 4
- **证据位置:** PDF p.288-289; confidence `medium`

**中文结构化表述：** “”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> The mean tells us how big X is on average.

### D5. 标准偏差

- **英文术语:** standard deviation
- **证据位置:** PDF p.288-289; confidence `medium`

**中文结构化表述：** “标准偏差”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> The variance, or more precisely its square root, ∫ var (X), tells us how far the standard deviation σ = away X lies, typically, from its mean.

### D6. Definition 6

- **英文术语:** Definition 6
- **证据位置:** PDF p.288-289; confidence `medium`

**中文结构化表述：** “”的严格含义由下列英文陈述给出。

**原文严谨表述：**

> This gives you some useful information, but by no means a complete picture of how the marks are distributed.

### D7. Definition 7

- **英文术语:** Definition 7
- **证据位置:** PDF p.288-289; confidence `medium`

**中文结构化表述：** “”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> To model this situation let the sample space Ω consist of the hundred people and let the probability distribution be the uniform distribution.

### D8. Definition 8

- **英文术语:** Definition 8
- **证据位置:** PDF p.288-289; confidence `medium`

**中文结构化表述：** “”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> Then in the first situation, the variance will be small, since almost everybody’s mark is close to the mean of 75%; whereas in the second it is close to 25 2 = 625, since almost everybody’s mark was about 25 away from the mean.

### D9. sample average

- **英文术语:** sample average
- **证据位置:** PDF p.288-289; confidence `medium`

**中文结构化表述：** “sample average”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> It follows that if all the X i have the same distribution with mean μ and variance σ 2, then the variance of the sample average ¯ X = n - 1 (X 1 + · · · + X n) is n - 2 (nσ 2) = σ 2 /n, which tends to zero as n tends to infinity.

### D10. sample average

- **英文术语:** sample average
- **证据位置:** PDF p.288-289; confidence `medium`

**中文结构化表述：** “sample average”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> Thus, the sample average “converges in probability” to the mean μ.

### D11. 数

- **英文术语:** numbers
- **证据位置:** PDF p.288-289; confidence `high`

**中文结构化表述：** 原文将该对象命名为“数”；严格条件见英文陈述。

**原文严谨表述：**

> This result is called the weak law of large numbers.


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. mathematical-expression · PDF p.288 · `high`

$$
p^{k}(1 -p)^{n - k}.
$$

- **原始转写:** `pk(1 -p)n-k.`
- **英文上下文:** n P(X = k) = pk = k
- **转写说明:** clean mathematical typography

### F2. equation-or-identity · PDF p.288 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
P(X = k) = p_{k} =
```

- **原始转写:** `P(X = k) = pk =`
- **英文上下文:** n pk(1 -p)n-k. k P(A) = P(X ∈A) = P({ω ∈Ω : X(ω) ∈A}).
- **转写说明:** expression appears truncated

### F3. equation-or-identity · PDF p.288 · `high`

$$
P(A) = P(X \in A) = P({\omega \in \Omega : X(\omega ) \in A}).
$$

- **原始转写:** `P(A) = P(X ∈A) = P({ω ∈Ω : X(ω) ∈A}).`
- **英文上下文:** P(X = k) = pk = k \sum
- **转写说明:** clean mathematical typography

### F4. definition · PDF p.288 · `high`

$$
P(X = k) = p_{k}
$$

- **原始转写:** `P(X = k) = pk`
- **英文上下文:** tion of X. If X takes integer values, with distribution Given a probability space, an event is defined to be a (sufficiently nice) subset of that space. For example, if the probability space is the interval [0, 1] with the uni-
- **转写说明:** clean mathematical typography

### F5. mathematical-expression · PDF p.288 · `high`

$$
(k -\mu )^{2}p_{k},
$$

- **原始转写:** `(k -μ)2pk,`
- **英文上下文:** \sum E(X) = kpk,
- **转写说明:** clean mathematical typography

### F6. equation-or-identity · PDF p.288 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
E(X) =
```

- **原始转写:** `E(X) =`
- **英文上下文:** \sum (k -μ)2pk, kpk, var(X) =
- **转写说明:** expression appears truncated

### F7. equation-or-identity · PDF p.288 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
(X) =
```

- **原始转写:** `(X) =`
- **英文上下文:** E(X) = kpk, k
- **转写说明:** expression appears truncated

### F8. probability · PDF p.288 · `medium`

$$
[0, 1]
$$

- **原始转写:** `[0, 1]`
- **英文上下文:** the probability space is the interval [0, 1] with the uni-
- **转写说明:** fragment, residual prose, or long multi-line expression

### F9. probability · PDF p.288 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
,_{2} 1]
```

- **原始转写:** `2, 1]`
- **英文上下文:** the probability space is the interval [0, 1] with the uniform distribution, then the interval [1 where μ = E(X). The mean tells us how big X is on represents a randomly chosen number between 0 and
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F10. equation-or-identity · PDF p.288 · `high`

$$
\mu = E(X)
$$

- **原始转写:** `μ = E(X)`
- **英文上下文:** where μ = E(X). The mean tells us how big X is on
- **转写说明:** clean mathematical typography

### F11. equation-or-identity · PDF p.288 · `high`

$$
(X) = E(X^{2}) -E(X)^{2}.
$$

- **原始转写:** `(X) = E(X2) -E(X)2.`
- **英文上下文:** \int var(X), tells us how far
- **转写说明:** clean mathematical typography

### F12. mathematical-expression · PDF p.288 · `high`

$$
p^{k}(1 -p)^{n - k}
$$

- **原始转写:** `pk(1 -p)n-k`
- **英文上下文:** n heads is pk = ple take an exam and you are told that their average
- **转写说明:** clean mathematical typography

### F13. equation-or-identity · PDF p.288 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
p_{k} =
```

- **原始转写:** `pk =`
- **英文上下文:** n pk(1 -p)n-k, and we described that ple take an exam and you are told that their average k
- **转写说明:** expression appears truncated

### F14. probability · PDF p.288 · `medium`

$$
{0, 1, 2,..., n}.
$$

- **原始转写:** `{0, 1, 2,..., n}.`
- **英文上下文:** as a distribution on the sample space {0, 1, 2,..., n}.
- **转写说明:** fragment, residual prose, or long multi-line expression

### F15. equation-or-identity · PDF p.289 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
, then_{2} E(X) =
```

- **原始转写:** `2, then E(X) =`
- **英文上下文:** ber of heads in n tosses, that is, if X is binomially distributed with parameters n and1 2n. The variance of X is1
- **转写说明:** expression appears truncated

### F16. probability · PDF p.289 · `high`

$$
\sigma =^{1}
$$

- **原始转写:** `σ =1`
- **英文上下文:** with which to measure the spread of the distribution √n. This allows us to see that X/n is close to 2with probability close to 1 for large n, in accordance with experience.
- **转写说明:** clean mathematical typography

### F17. probability · PDF p.289 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
(X_{1}+\cdot \cdot \cdot +X_{n}) = var(X_{1})+\cdot \cdot \cdot +
```

- **原始转写:** `(X1+· · ·+Xn) = var(X1)+· · ·+`
- **英文上下文:** with experience. More generally, if X1, X2,..., Xn are independent ranvar(Xn). It follows that if all the Xi have the same distribution with mean μ and variance σ2, then the vari-
- **转写说明:** expression appears truncated

### F18. mathematical-expression · PDF p.289 · `high`

$$
(X_{n})
$$

- **原始转写:** `(Xn)`
- **英文上下文:** var(Xn). It follows that if all the Xi have the same dis-
- **转写说明:** clean mathematical typography

### F19. equation-or-identity · PDF p.289 · `high`

$$
X = n^{- 1} (X_{1} + \cdot \cdot \cdot + X_{n})
$$

- **原始转写:** `X = n-1(X1 + · · · + Xn)`
- **英文上下文:** tribution with mean μ and variance σ2, then the variance of the sample average¯ n-2(nσ2) = σ2/n, which tends to zero as n tends to infinity. This observation can be used to prove that, for
- **转写说明:** clean mathematical typography

### F20. equation-or-identity · PDF p.289 · `high`

$$
n^{- 2} (n\sigma ^{2}) = \sigma ^{2}/n
$$

- **原始转写:** `n-2(nσ2) = σ2/n`
- **英文上下文:** n-2(nσ2) = σ2/n, which tends to zero as n tends to
- **转写说明:** clean mathematical typography

### F21. probability · PDF p.289 · `medium`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
X -\mu |
```

- **原始转写:** `X -μ|`
- **英文上下文:** infinity. This observation can be used to prove that, for any ϵ > 0, the probability that |¯ tends to zero as n tends to infinity. Thus, the sample average “converges in probability” to the mean μ.
- **转写说明:** fragment, residual prose, or long multi-line expression


## 定理、命题与理论陈述

### T1. 公式性陈述 · PDF p.288-289 · `medium`

**中文导读：** 这是“Random Variables, Mean, and Variance”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> If X is a random variable and it takes values in a set Y, then the distribution of X is the function P defined on subsets of Y by the formula P(A) = P (X ∈ A) = P ({ω ∈ Ω : X(ω) ∈ A}).

### T2. 公式性陈述 · PDF p.288-289 · `medium`

**中文导读：** 这是“Random Variables, Mean, and Variance”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> It is not hard to derive the following useful alternative formula for the variance: var (X) = E (X 2) - E (X) 2.

### T3. 理论陈述 · PDF p.288-289 · `high`

**中文导读：** 这是“Random Variables, Mean, and Variance”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> This result is called the weak law of large numbers.

### T4. 理论陈述 · PDF p.288-289 · `high`

**中文导读：** 这是“Random Variables, Mean, and Variance”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> There is also a strong law of large numbers, which states that, with probability 1, the sample average of the first n variables converges to μ as n tends to infinity.

### T5. 理论陈述 · PDF p.288-289 · `high`

**中文导读：** 这是“Random Variables, Mean, and Variance”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> As its name suggests, the strong law is stronger than the weak law, in the sense that the weak law can be deduced from the strong law.


## 数学概念清单

- **event — event** · PDF p.288
- **标准偏差 — standard deviation** · PDF p.288
- **数 — numbers** · PDF p.288
- **sample average — sample average** · PDF p.289
- **大 num的weak law — weak law of large num-** · PDF p.289
- **bers — bers** · PDF p.289
- **大数的strong law — strong law of large numbers** · PDF p.289
- **随机变量 — a random variable** · PDF p.288

## 展开的原书交叉引用

本条目没有检测到显式方括号交叉引用。

## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
