---
id: section-field-stochastic-processes-3-from-random-walks-to-brownian-motion-960d52b
lang: cn
name: 从随机游走到布朗运动
name_other: From Random Walks to Brownian Motion
name_cn: 从随机游走到布朗运动
name_en: From Random Walks to Brownian Motion
kind: section
kind_label: 原文章节
branch: probability
branch_name: 概率与统计
summary: 本节围绕“从随机游走到布朗运动”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“随机过程”以及概率与统计知识体系中的位置。
summary_cn: 本节围绕“从随机游走到布朗运动”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“随机过程”以及概率与统计知识体系中的位置。
summary_en: Within “Stochastic Processes,” this section develops the topic's definitions, questions, examples, and conceptual
  relationships for “From Random Walks to Brownian Motion.” It is indexed as part of Probability & Statistics and connected
  to the source hierarchy and every explicit cross-reference detected in the book.
intuition: ''
objects:
- discrete-time
- 线性
- 布朗运动 starting 在
- Paul Lévy’s arcsine law
- rotational invariance
key_ideas: []
questions:
- 事件发生的概率多大？
- 平均与波动如何刻画？
- 数据能支持什么推断？
section: IV.24 §3
book_page: 649
book_page_end: 651
pdf_page: 672
pdf_page_end: 674
author: Jean-François Le Gall
status: null
status_cn: null
status_en: null
level: 3
value: 2.45
color: '#60a5fa'
keywords:
- 从随机游走到布朗运动
- From Random Walks to Brownian Motion
- IV.24 §3
- 随机过程
- Stochastic Processes
- discrete-time
- 线性
- 布朗运动 starting 在
- Paul Lévy’s arcsine law
- rotational invariance
source_synopsis_en: ''
outline: []
parent: field-stochastic-processes
parent_article: field-stochastic-processes
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: 280791c62831c01cec8ffd1eb9fb8df3b197384cb71ad04a6d15177d29dafb86
source_character_count: 7729
content_path: cn/probability/section-field-stochastic-processes-3-from-random-walks-to-brownian-motion-960d52b.md
relations:
- target: field-stochastic-processes
  type: belongs_to
  label: 归属
  note: “从随机游走到布朗运动”是“随机过程”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: section-concept-probability-distributions-3-continuous-probability-distributions-e38f592
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“从随机游走到布朗运动”显式引用“Continuous Probability Distributions（III.71 §3）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 673
  count: 1
  evidence_en:
  - deduction from the basic fact that the density function [III.71 §3] of a vector made up of d independent one-dimensional
    Gaussian random variables is
- target: concept-hilbert-spaces
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“从随机游走到布朗运动”显式引用“希尔伯特空间（III.37）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 673
  count: 1
  evidence_en:
  - That is, if we choose a different orthonormal basis [III.37] as our coordinate system, then we obtain the same stochastic
    process. The proof of this is a simple
- target: field-critical-phenomena
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“从随机游走到布朗运动”显式引用“临界现象的概率模型（IV.25）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 673
  count: 1
  evidence_en:
  - models. (See the introduction to probabilistic models of critical phenomena [IV.25] for a discussion of universality.)
math_content_version: 0.5.0
source_catalog_id: section-field-stochastic-processes-3-from-random-walks-to-brownian-motion-960d52b
definition_count: 4
theory_statement_count: 1
formula_count: 17
concept_marker_count: 5
expanded_reference_count: 3
formula_confidence:
  high: 10
  medium: 4
  low: 3
---

# 从随机游走到布朗运动

> English: **From Random Walks to Brownian Motion**

## 概览

本节围绕“从随机游走到布朗运动”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“随机过程”以及概率与统计知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**概率与统计**
- 原书位置：**IV.24 §3**
- 书中页码：**649**
- PDF 页码：**672**
- 作者：**Jean-François Le Gall**
- 所属文章：**随机过程** / Stochastic Processes

## 核心问题

- 事件发生的概率多大？
- 平均与波动如何刻画？
- 数据能支持什么推断？

## 直接联系

- **归属** → **随机过程**：“从随机游走到布朗运动”是“随机过程”之下的原文章节节点。
- **书内交叉引用** → **连续型概率分布**：原书在“从随机游走到布朗运动”中显式指向“连续型概率分布”（聚合 1 次）。
- **书内交叉引用** → **希尔伯特空间**：原书在“从随机游走到布朗运动”中显式指向“希尔伯特空间”（聚合 1 次）。
- **书内交叉引用** → **临界现象的概率模型**：原书在“从随机游走到布朗运动”中显式指向“临界现象的概率模型”（聚合 1 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# From Random Walks to Brownian Motion：完整数学理论卡

> English: **From Random Walks to Brownian Motion**

## 来源与覆盖

- **原书位置:** IV.24 §3
- **数学分支:** probability
- **定义陈述:** 4
- **理论陈述:** 1
- **公式:** 17
- **概念标记:** 5
- **显式引用:** 3

## 严谨定义与定义性陈述

### D1. Definition 1

- **英文术语:** Definition 1
- **证据位置:** PDF p.672-674; confidence `medium`

**中文结构化表述：** “”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> (In other words, B 0 (ω) = x for every ω in the underlying probability space.) • The sample paths are continuous. • Given any s < t the distribution of B t - B s is Gaussian with mean 0 and variance t - s. • Moreover, B t - B s is independent of the process up to time s.

### D2. Definition 2

- **英文术语:** Definition 2
- **证据位置:** PDF p.672-674; confidence `medium`

**中文结构化表述：** “”的严格含义由下列英文陈述给出。

**原文严谨表述：**

> We have not yet said what it means for the rescaled random walks S (n) to “converge” to Brownian motion.

### D3. Paul Lévy’s arcsine law

- **英文术语:** Paul Lévy’s arcsine law
- **证据位置:** PDF p.672-674; confidence `high`

**中文结构化表述：** 原文将该对象命名为“Paul Lévy’s arcsine law”；严格条件见英文陈述。

**原文严谨表述：**

> The probability distribution for X is known explicitly, and is called Paul Lévy’s arcsine law : b d x ∫ P[a ⩽ X ⩽ b] = x(1 - x). π a Perhaps surprisingly, X is more likely to be close to 0 or 1 than to 1 2.

### D4. Definition 4

- **英文术语:** Definition 4
- **证据位置:** PDF p.672-674; confidence `medium`

**中文结构化表述：** “”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> A typical result is that if each individual step has mean 0 (as is the case when we have + 1 or - 1 with probability 1 2) and finite variance, then the limiting process will always be a simple rescaling of Brownian motion.


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. inequality · PDF p.672 · `high`

$$
(B_{t})_{t \ge 0}
$$

- **原始转写:** `(Bt)t⩾0`
- **英文上下文:** Brownian motion starting at x is a collection (Bt)t⩾0
- **转写说明:** clean mathematical typography

### F2. equation-or-identity · PDF p.672 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
• B_{0} = x
```

- **原始转写:** `• B0 = x`
- **英文上下文:** • B0 = x. (In other words, B0(ω) = x for every ω in
- **转写说明:** clean mathematical typography

### F3. equation-or-identity · PDF p.672 · `high`

$$
B_{0}(\omega ) = x
$$

- **原始转写:** `B0(ω) = x`
- **英文上下文:** • B0 = x. (In other words, B0(ω) = x for every ω in
- **转写说明:** clean mathematical typography

### F4. probability · PDF p.672 · `high`

$$
B_{t} -B_{s}
$$

- **原始转写:** `Bt -Bs`
- **英文上下文:** • Given any s < t the distribution of Bt -Bs is
- **转写说明:** clean mathematical typography

### F5. mathematical-expression · PDF p.672 · `medium`

$$
t -s.
$$

- **原始转写:** `t -s.`
- **英文上下文:** Gaussian with mean 0 and variance t -s.
- **转写说明:** fragment, residual prose, or long multi-line expression

### F6. mathematical-expression · PDF p.672 · `medium`

$$
[0, 1]
$$

- **原始转写:** `[0, 1]`
- **英文上下文:** obtain the graph of a random function S(n)from [0, 1]
- **转写说明:** fragment, residual prose, or long multi-line expression

### F7. mathematical-expression · PDF p.672 · `high`

$$
S^{(n)} (1)
$$

- **原始转写:** `S(n)(1)`
- **英文上下文:** to R, and the standard deviation of S(n)(1) will be 1.
- **转写说明:** clean mathematical typography

### F8. mathematical-expression · PDF p.673 · `high`

$$
d^{- x 2 / 2}x.
$$

- **原始转写:** `-x2/2dx.`
- **英文上下文:** to b √ 2π
- **转写说明:** clean mathematical typography

### F9. mathematical-expression · PDF p.673 · `high`

$$
S^{(n)} (t)
$$

- **原始转写:** `S(n)(t)`
- **英文上下文:** times t between 0 and 1 for which S(n)(t) is positive, or
- **转写说明:** clean mathematical typography

### F10. mathematical-expression · PDF p.673 · `medium`

$$
x(1 -x).
$$

- **原始转写:** `x(1 -x).`
- **英文上下文:** \int P[a ⩽X ⩽b] = π a
- **转写说明:** fragment, residual prose, or long multi-line expression

### F11. inequality · PDF p.673 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
P[a \le X \le b] =
```

- **原始转写:** `P[a ⩽X ⩽b] =`
- **英文上下文:** dx \int x(1 -x). π
- **转写说明:** expression appears truncated

### F12. mathematical-expression · PDF p.673 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
\frac{2}{d}^{1 +\cdot \cdot \cdot + x )/ 2} .
```

- **原始转写:** `1+···+xd2)/2.`
- **英文上下文:** one-dimensional Gaussian random variables is (2π)d/2 e-(x2 Since the quantity x2 1+ · · · + x2
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F13. mathematical-expression · PDF p.673 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
(2\pi )^{d/ 2} e^{- (x 2}
```

- **原始转写:** `(2π)d/2 e-(x2`
- **英文上下文:** tion [III.71 §3] of a vector made up of d independent one-dimensional Gaussian random variables is 1+···+x2 d)/2.
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F14. mathematical-expression · PDF p.673 · `high`

$$
+ \cdot \cdot \cdot +_{1} x^{2}
$$

- **原始转写:** `1+ · · · + x2`
- **英文上下文:** d)/2. Since the quantity x2 dis just the square of the distance from 0 to (x1,..., xd), the density does
- **转写说明:** clean mathematical typography

### F15. mathematical-expression · PDF p.673 · `high`

$$
(x_{1},..., x_{d})
$$

- **原始转写:** `(x1,..., xd)`
- **英文上下文:** the distance from 0 to (x1,..., xd), the density does
- **转写说明:** clean mathematical typography

### F16. mathematical-expression · PDF p.674 · `high`

$$
f(x_{n}) -f(x_{0}),
$$

- **原始转写:** `f(xn) -f(x0),`
- **英文上下文:** about 1, this is a significant fraction of f(xn) -f(x0),
- **转写说明:** clean mathematical typography

### F17. mathematical-expression · PDF p.674 · `medium`

$$
[0, 1].
$$

- **原始转写:** `[0, 1].`
- **英文上下文:** motion over the time interval [0, 1].
- **转写说明:** fragment, residual prose, or long multi-line expression


## 定理、命题与理论陈述

### T1. 理论陈述 · PDF p.672-674 · `high`

**中文导读：** 这是“From Random Walks to Brownian Motion”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> The probability distribution for X is known explicitly, and is called Paul Lévy’s arcsine law : b d x ∫ P[a ⩽ X ⩽ b] = x(1 - x). π a Perhaps surprisingly, X is more likely to be close to 0 or 1 than to 1 2.


## 数学概念清单

- **discrete-time — discrete-time** · PDF p.672
- **线性 — linear** · PDF p.672
- **布朗运动 starting 在 — Brownian motion starting at** · PDF p.672
- **Paul Lévy’s arcsine law — Paul Lévy’s arcsine law** · PDF p.673
- **rotational invariance — rotational invariance** · PDF p.673

## 展开的原书交叉引用

### R1. 希尔伯特空间 (III.37)

- **对应英文:** Hilbert Spaces
- **图谱节点:** `concept-hilbert-spaces`
- **出现次数:** 1
- **证据 PDF 页:** 673
> 原文在 PDF 第 673 页显式引用“希尔伯特空间（III.37）”。

### R2. Continuous Probability Distributions (III.71 §3)

- **对应英文:** Continuous Probability Distributions
- **图谱节点:** `section-concept-probability-distributions-3-continuous-probability-distributions-e38f592`
- **出现次数:** 1
- **证据 PDF 页:** 673
> 原文在 PDF 第 673 页显式引用“Continuous Probability Distributions（III.71 §3）”。

### R3. 临界现象的概率模型 (IV.25)

- **对应英文:** Probabilistic Models of Critical Phenomena
- **图谱节点:** `field-critical-phenomena`
- **出现次数:** 1
- **证据 PDF 页:** 673
> 原文在 PDF 第 673 页显式引用“临界现象的概率模型（IV.25）”。


## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
