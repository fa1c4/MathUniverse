---
id: section-field-stochastic-processes-2-coin-tossing-and-random-walks-10c931c
lang: cn
name: 抛硬币与随机游走
name_other: Coin Tossing and Random Walks
name_cn: 抛硬币与随机游走
name_en: Coin Tossing and Random Walks
kind: section
kind_label: 原文章节
branch: probability
branch_name: 概率与统计
summary: 本节围绕“抛硬币与随机游走”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“随机过程”以及概率与统计知识体系中的位置。
summary_cn: 本节围绕“抛硬币与随机游走”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“随机过程”以及概率与统计知识体系中的位置。
summary_en: Within “Stochastic Processes,” this section develops the topic's definitions, questions, examples, and conceptual
  relationships for “Coin Tossing and Random Walks.” It is indexed as part of Probability & Statistics and connected to the
  source hierarchy and every explicit cross-reference detected in the book.
intuition: ''
objects:
- 随机游走
key_ideas: []
questions:
- 事件发生的概率多大？
- 平均与波动如何刻画？
- 数据能支持什么推断？
section: IV.24 §2
book_page: 648
book_page_end: 649
pdf_page: 671
pdf_page_end: 672
author: Jean-François Le Gall
status: null
status_cn: null
status_en: null
level: 3
value: 2.45
color: '#60a5fa'
keywords:
- 抛硬币与随机游走
- Coin Tossing and Random Walks
- IV.24 §2
- 随机过程
- Stochastic Processes
- 随机游走
source_synopsis_en: ''
outline: []
parent: field-stochastic-processes
parent_article: field-stochastic-processes
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: ded914527b744685853e87da0007298ed033489d063dc4e65d7cbabf5c2eb51d
source_character_count: 3151
content_path: cn/probability/section-field-stochastic-processes-2-coin-tossing-and-random-walks-10c931c.md
relations:
- target: field-stochastic-processes
  type: belongs_to
  label: 归属
  note: “抛硬币与随机游走”是“随机过程”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: section-concept-probability-distributions-1-discrete-distributions-bf41d00
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“抛硬币与随机游走”显式引用“Discrete Distributions（III.71 §1）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 671
  count: 1
  evidence_en:
  - of this kind depends in a very simple way on the wellknown binomial distribution [III.71 §1]. (To be pre- IV.
- target: section-concept-probability-distributions-4-random-variables-mean-and-variance-b470cd0
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“抛硬币与随机游走”显式引用“Random Variables, Mean, and Variance（III.71 §4）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 671
  count: 1
  evidence_en:
  - 'to divide by √ n is that √ n is the standard deviation [III.71 §4] of S n . This one can think of as its “typical size”:
    thus, when we divide by it, the “renormalized”'
- target: section-concept-probability-distributions-5-the-normal-distribution-and-the-central-limit-th-f28336a
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“抛硬币与随机游走”显式引用“The Normal Distribution and the Central Limit Theorem（III.71 §5）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 671
  count: 1
  evidence_en:
  - To see what “correspondingly” means here, we appeal to the central limit theorem [III.71 §5], which tells us about the
    limiting behavior of the distribution
math_content_version: 0.5.0
source_catalog_id: section-field-stochastic-processes-2-coin-tossing-and-random-walks-10c931c
definition_count: 2
theory_statement_count: 2
formula_count: 13
concept_marker_count: 1
expanded_reference_count: 3
formula_confidence:
  low: 2
  high: 11
---

# 抛硬币与随机游走

> English: **Coin Tossing and Random Walks**

## 概览

本节围绕“抛硬币与随机游走”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“随机过程”以及概率与统计知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**概率与统计**
- 原书位置：**IV.24 §2**
- 书中页码：**648**
- PDF 页码：**671**
- 作者：**Jean-François Le Gall**
- 所属文章：**随机过程** / Stochastic Processes

## 核心问题

- 事件发生的概率多大？
- 平均与波动如何刻画？
- 数据能支持什么推断？

## 直接联系

- **归属** → **随机过程**：“抛硬币与随机游走”是“随机过程”之下的原文章节节点。
- **书内交叉引用** → **离散分布**：原书在“抛硬币与随机游走”中显式指向“离散分布”（聚合 1 次）。
- **书内交叉引用** → **随机变量、均值与方差**：原书在“抛硬币与随机游走”中显式指向“随机变量、均值与方差”（聚合 1 次）。
- **书内交叉引用** → **正态分布与中心极限定理**：原书在“抛硬币与随机游走”中显式指向“正态分布与中心极限定理”（聚合 1 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# Coin Tossing and Random Walks：完整数学理论卡

> English: **Coin Tossing and Random Walks**

## 来源与覆盖

- **原书位置:** IV.24 §2
- **数学分支:** probability
- **定义陈述:** 2
- **理论陈述:** 2
- **公式:** 13
- **概念标记:** 1
- **显式引用:** 3

## 严谨定义与定义性陈述

### D1. Definition 1

- **英文术语:** Definition 1
- **证据位置:** PDF p.671-672; confidence `medium`

**中文结构化表述：** “”的严格含义由下列英文陈述给出。

**原文严谨表述：**

> To see what “correspondingly” means here, we appeal to the central limit theorem [III.71 §5], which tells us about the limiting behavior of the distribution of S n when n gets large.

### D2. Definition 2

- **英文术语:** Definition 2
- **证据位置:** PDF p.671-672; confidence `medium`

**中文结构化表述：** “”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> That is, the limiting behavior of the distribution of (1 / √ n)S n is Gaussian with mean 0 and standard deviation 1.


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. probability · PDF p.671 · `low`

$$
2_{- n}
$$

- **原始转写:** `2-n`
- **英文上下文:** cise, the binomial distribution tells you that the probability that the number of heads after n tosses is k is which is also a sum of n of the εi, so the distribution of Sm+n -Sm is the same as that of Sn. Note too that it
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F2. probability · PDF p.671 · `high`

$$
k, \text{then} S_{n} = k -(n -k) = 2k -n
$$

- **原始转写:** `k, then Sn = k -(n -k) = 2k -n`
- **英文上下文:** cise, the binomial distribution tells you that the probability that the number of heads after n tosses is k is which is also a sum of n of the εi, so the distribution of Sm+n -Sm is the same as that of Sn. Note too that it
- **转写说明:** clean mathematical typography

### F3. inequality · PDF p.671 · `high`

$$
m > 0 \text{then} S_{m + n} -S_{m} = \varepsilon _{m + 1} +\cdot \cdot \cdot +\varepsilon _{m + n},
$$

- **原始转写:** `m > 0 then Sm+n -Sm = εm+1 +· · ·+εm+n,`
- **英文上下文:** cise, the binomial distribution tells you that the probability that the number of heads after n tosses is k is which is also a sum of n of the εi, so the distribution of Sm+n -Sm is the same as that of Sn. Note too that it
- **转写说明:** clean mathematical typography

### F4. mathematical-expression · PDF p.671 · `high`

$$
S_{m + n} -S_{m}
$$

- **原始转写:** `Sm+n -Sm`
- **英文上下文:** of Sm+n -Sm is the same as that of Sn. Note too that it
- **转写说明:** clean mathematical typography

### F5. probability · PDF p.671 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
(1/\sqrt{}n)S_{n}
```

- **原始转写:** `(1/√n)Sn`
- **英文上下文:** distribution of (1/√n)Sn: the reason it is appropriate
- **转写说明:** clean mathematical typography

### F6. mathematical-expression · PDF p.671 · `high`

$$
S_{n - 1}
$$

- **原始转写:** `Sn-1`
- **英文上下文:** that S0 must be 0 and that Sn and Sn-1 always differ
- **转写说明:** clean mathematical typography

### F7. inequality · PDF p.671 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
a < (1/\sqrt{}n)S_{n} < b
```

- **原始转写:** `a < (1/√n)Sn < b`
- **英文上下文:** The precise information that the central limit theorem gives us is that for any real numbers a and b with √ 2π
- **转写说明:** clean mathematical typography

### F8. inequality · PDF p.671 · `high`

$$
a < b
$$

- **原始转写:** `a < b`
- **英文上下文:** The precise information that the central limit theorem gives us is that for any real numbers a and b with √ 2π
- **转写说明:** clean mathematical typography

### F9. limit · PDF p.671 · `high`

$$
d^{- x 2 / 2}x
$$

- **原始转写:** `-x2/2dx`
- **英文上下文:** The precise information that the central limit theorem gives us is that for any real numbers a and b with √ 2π
- **转写说明:** clean mathematical typography

### F10. probability · PDF p.671 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
S_{m + n} -
```

- **原始转写:** `Sm+n -`
- **英文上下文:** standard deviation 1. Since the distribution of Sm+n -
- **转写说明:** expression appears truncated

### F11. probability · PDF p.671 · `high`

$$
S_{n} = \varepsilon _{1} + \cdot \cdot \cdot + \varepsilon _{n}
$$

- **原始转写:** `Sn = ε1 + · · · + εn`
- **英文上下文:** can write Sn = ε1 + · · · + εn. The distribution of sums
- **转写说明:** clean mathematical typography

### F12. probability · PDF p.671 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
(1/\sqrt{}n)(S_{m + n} -S_{m} )
```

- **原始转写:** `(1/√n)(Sm+n -Sm)`
- **英文上下文:** Sm is the same as that of Sn (as we saw earlier), this also tells us the limiting behavior of the distribution of
- **转写说明:** clean mathematical typography

### F13. equation-or-identity · PDF p.672 · `high`

$$
n = 100.
$$

- **原始转写:** `n = 100.`
- **英文上下文:** Figure 2 The rescaled random walk S(n)for n = 100.
- **转写说明:** clean mathematical typography


## 定理、命题与理论陈述

### T1. 定理 · PDF p.671-672 · `high`

**中文导读：** 这是“Coin Tossing and Random Walks”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> To see what “correspondingly” means here, we appeal to the central limit theorem [III.71 §5], which tells us about the limiting behavior of the distribution of S n when n gets large.

### T2. 定理 · PDF p.671-672 · `high`

**中文导读：** 这是“Coin Tossing and Random Walks”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> The precise information that the central limit theorem gives us is that for any real numbers a and b with a < b, the probability that a < (1 / √ n)S n < b tends to b e - x 2 / 2 d x √ 2 π a as n tends to ∞.


## 数学概念清单

- **随机游走 — random walks** · PDF p.671

## 展开的原书交叉引用

### R1. Discrete Distributions (III.71 §1)

- **对应英文:** Discrete Distributions
- **图谱节点:** `section-concept-probability-distributions-1-discrete-distributions-bf41d00`
- **出现次数:** 1
- **证据 PDF 页:** 671
> 原文在 PDF 第 671 页显式引用“Discrete Distributions（III.71 §1）”。

### R2. Random Variables, Mean, and Variance (III.71 §4)

- **对应英文:** Random Variables, Mean, and Variance
- **图谱节点:** `section-concept-probability-distributions-4-random-variables-mean-and-variance-b470cd0`
- **出现次数:** 1
- **证据 PDF 页:** 671
> 原文在 PDF 第 671 页显式引用“Random Variables, Mean, and Variance（III.71 §4）”。

### R3. The Normal Distribution and the Central Limit Theorem (III.71 §5)

- **对应英文:** The Normal Distribution and the Central Limit Theorem
- **图谱节点:** `section-concept-probability-distributions-5-the-normal-distribution-and-the-central-limit-th-f28336a`
- **出现次数:** 1
- **证据 PDF 页:** 671
> 原文在 PDF 第 671 页显式引用“The Normal Distribution and the Central Limit Theorem（III.71 §5）”。


## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
