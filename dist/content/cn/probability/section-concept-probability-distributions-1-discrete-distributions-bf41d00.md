---
id: section-concept-probability-distributions-1-discrete-distributions-bf41d00
lang: cn
name: 离散分布
name_other: Discrete Distributions
name_cn: 离散分布
name_en: Discrete Distributions
kind: section
kind_label: 原文章节
branch: probability
branch_name: 概率与统计
summary: 本节围绕“离散分布”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“概率分布”以及概率与统计知识体系中的位置。
summary_cn: 本节围绕“离散分布”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“概率分布”以及概率与统计知识体系中的位置。
summary_en: Within “Probability Distributions,” this section develops the topic's definitions, questions, examples, and conceptual
  relationships for “Discrete Distributions.” It is indexed as part of Probability & Statistics and connected to the source
  hierarchy and every explicit cross-reference detected in the book.
intuition: ''
objects:
- sample 空间
- 概率分布
- binomial 分布
- 几何分布
- uniform 分布
- Bernoulli 分布
- parameter
- Poisson 分布
key_ideas: []
questions:
- 事件发生的概率多大？
- 平均与波动如何刻画？
- 数据能支持什么推断？
section: III.71 §1
book_page: 263
book_page_end: 264
pdf_page: 286
pdf_page_end: 287
author: James Norris
status: null
status_cn: null
status_en: null
level: 3
value: 2.45
color: '#60a5fa'
keywords:
- 离散分布
- Discrete Distributions
- III.71 §1
- 概率分布
- Probability Distributions
- sample 空间
- binomial 分布
- 几何分布
- uniform 分布
- Bernoulli 分布
- parameter
- Poisson 分布
source_synopsis_en: ''
outline: []
parent: concept-probability-distributions
parent_article: concept-probability-distributions
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: d2e5b3571bf682d4af9523b37505cb6d975972b13bc236dd9ac0e48838631de6
source_character_count: 5466
content_path: cn/probability/section-concept-probability-distributions-1-discrete-distributions-bf41d00.md
relations:
- target: concept-probability-distributions
  type: belongs_to
  label: 归属
  note: “离散分布”是“概率分布”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
math_content_version: 0.5.0
source_catalog_id: section-concept-probability-distributions-1-discrete-distributions-bf41d00
definition_count: 2
theory_statement_count: 1
formula_count: 9
concept_marker_count: 8
expanded_reference_count: 0
formula_confidence:
  medium: 2
  high: 7
---

# 离散分布

> English: **Discrete Distributions**

## 概览

本节围绕“离散分布”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“概率分布”以及概率与统计知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**概率与统计**
- 原书位置：**III.71 §1**
- 书中页码：**263**
- PDF 页码：**286**
- 作者：**James Norris**
- 所属文章：**概率分布** / Probability Distributions

## 核心问题

- 事件发生的概率多大？
- 平均与波动如何刻画？
- 数据能支持什么推断？

## 直接联系

- **归属** → **概率分布**：“离散分布”是“概率分布”之下的原文章节节点。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# Discrete Distributions：完整数学理论卡

> English: **Discrete Distributions**

## 来源与覆盖

- **原书位置:** III.71 §1
- **数学分支:** probability
- **定义陈述:** 2
- **理论陈述:** 1
- **公式:** 9
- **概念标记:** 8
- **显式引用:** 0

## 严谨定义与定义性陈述

### D1. binomial 分布

- **英文术语:** binomial distribution
- **证据位置:** PDF p.286-287; confidence `high`

**中文结构化表述：** 原文将该对象命名为“binomial 分布”；严格条件见英文陈述。

**原文严谨表述：**

> So, the probability n p k (1 - p) n - k. of having exactly k successes is p k = k This is called the binomial distribution with parameters n and p.

### D2. 几何分布

- **英文术语:** geometric distribution
- **证据位置:** PDF p.286-287; confidence `high`

**中文结构化表述：** 原文将该对象命名为“几何分布”；严格条件见英文陈述。

**原文严谨表述：**

> It is called the geometric distribution of parameter p.


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. mathematical-expression · PDF p.286 · `medium`

$$
k!(n -k)!,
$$

- **原始转写:** `k!(n -k)!,`
- **英文上下文:** n n! = k
- **转写说明:** fragment, residual prose, or long multi-line expression

### F2. mathematical-expression · PDF p.286 · `high`

$$
2^{- n}.
$$

- **原始转写:** `2-n.`
- **英文上下文:** n k
- **转写说明:** clean mathematical typography

### F3. probability · PDF p.286 · `high`

$$
p^{k}(1 -p)^{n - k}
$$

- **原始转写:** `pk(1 -p)n-k`
- **英文上下文:** and n -k failures is pk(1 -p)n-k. So, the probability
- **转写说明:** clean mathematical typography

### F4. mathematical-expression · PDF p.286 · `high`

$$
p^{k}(1 -p)^{n - k}.
$$

- **原始转写:** `pk(1 -p)n-k.`
- **英文上下文:** n k 2. Notice that our sample space is now the set of
- **转写说明:** clean mathematical typography

### F5. mathematical-expression · PDF p.286 · `medium`

$$
{0, 1}
$$

- **原始转写:** `{0, 1}`
- **英文上下文:** heads, we could use the set {0, 1} instead: after one
- **转写说明:** fragment, residual prose, or long multi-line expression

### F6. equation-or-identity · PDF p.286 · `high`

$$
p_{k} = (1-p)^{k - 1} p.
$$

- **原始转写:** `pk = (1-p)k-1p.`
- **英文上下文:** k-1 failures followed by a success is pk = (1-p)k-1p.
- **转写说明:** clean mathematical typography

### F7. probability · PDF p.286 · `high`

$$
\frac{\infty}{k}_{= 1} p_{k}
$$

- **原始转写:** `∞k=1pk`
- **英文上下文:** If Ω is a set of size n, then the uniform distribution to 1 is requiring that a certain infinite series (the series ability of 1/n to each element of Ω. However, it is often Now let us imagine a somewhat more complicated
- **转写说明:** clean mathematical typography

### F8. probability · PDF p.287 · `high`

$$
p = \lambda /n.
$$

- **原始转写:** `p = λ/n.`
- **英文上下文:** each with probability p of success. That is, we have the binomial distribution with parameters n and p, where Notice that as n gets larger, p gets smaller. Also, the approximations just made become better and better. It
- **转写说明:** clean mathematical typography

### F9. definition · PDF p.287 · `high`

$$
\lambda ^{- \lambda k}/k
$$

- **原始转写:** `-λλk/k`
- **英文上下文:** converge to pk = e-λλk/k!. These numbers define a dis-
- **转写说明:** clean mathematical typography


## 定理、命题与理论陈述

### T1. 公式性陈述 · PDF p.286-287 · `medium`

**中文导读：** 这是“Discrete Distributions”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Therefore, this formula gives us the distribution of the number of experiments up to the first success.


## 数学概念清单

- **sample 空间 — sample space** · PDF p.286
- **概率分布 — probability distribution** · PDF p.286
- **binomial 分布 — binomial distribution** · PDF p.286
- **几何分布 — geometric distribution** · PDF p.286
- **uniform 分布 — uniform distribution** · PDF p.286
- **Bernoulli 分布 — Bernoulli distribution with** · PDF p.286
- **parameter — parameter** · PDF p.286
- **Poisson 分布 — Poisson distribution** · PDF p.287

## 展开的原书交叉引用

本条目没有检测到显式方括号交叉引用。

## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
