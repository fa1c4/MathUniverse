---
id: section-field-stochastic-processes-7-random-trees-d8272a9
lang: cn
name: 随机树
name_other: Random Trees
name_cn: 随机树
name_en: Random Trees
kind: section
kind_label: 原文章节
branch: probability
branch_name: 概率与统计
summary: 本节围绕“随机树”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“随机过程”以及概率与统计知识体系中的位置。
summary_cn: 本节围绕“随机树”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“随机过程”以及概率与统计知识体系中的位置。
summary_en: Within “Stochastic Processes,” this section develops the topic's definitions, questions, examples, and conceptual
  relationships for “Random Trees.” It is indexed as part of Probability & Statistics and connected to the source hierarchy
  and every explicit cross-reference detected in the book.
intuition: ''
objects:
- be
- Brownian excursion
- rescaled height
- 临界 phenom
- ena
- Annals
- 概率论
- Annales Scien
- tifiques de L’École Normale Supérieure (3
- 概率 Measures的收敛
- Analy中的布朗运动与Martingales
- sis
- Brown的理论上的Investigations
- 相变
- ian Movement
- 连续 Martingales与
- 布朗运动
- Multidimensional
- Diffusion Processes
- 数学的Journal
- Technology的物理 Massachusetts Institute
- θ N
key_ideas: []
questions:
- 事件发生的概率多大？
- 平均与波动如何刻画？
- 数据能支持什么推断？
section: IV.24 §7
book_page: 655
book_page_end: 657
pdf_page: 678
pdf_page_end: 680
author: Jean-François Le Gall
status: null
status_cn: null
status_en: null
level: 3
value: 2.45
color: '#60a5fa'
keywords:
- 随机树
- Random Trees
- IV.24 §7
- 随机过程
- Stochastic Processes
- be
- Brownian excursion
- rescaled height
- 临界 phenom
- ena
- Annals
- 概率论
- Annales Scien
- tifiques de L’École Normale Supérieure (3
- 概率 Measures的收敛
- Analy中的布朗运动与Martingales
- sis
- Brown的理论上的Investigations
- 相变
- ian Movement
- 连续 Martingales与
- 布朗运动
- Multidimensional
- Diffusion Processes
- 数学的Journal
- Technology的物理 Massachusetts Institute
- θ N
source_synopsis_en: ''
outline: []
parent: field-stochastic-processes
parent_article: field-stochastic-processes
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: 221011b2fed3bdbd28ded0b4051ad5c5ee3c90d2f6aa989c6ce0de84abc8b622
source_character_count: 8270
content_path: cn/probability/section-field-stochastic-processes-7-random-trees-d8272a9.md
relations:
- target: field-stochastic-processes
  type: belongs_to
  label: 归属
  note: “随机树”是“随机过程”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: section-field-critical-phenomena-2-branching-processes-7211a94
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“随机树”显式引用“Branching Processes（IV.25 §2）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 678
  count: 1
  evidence_en:
  - than 1. A particular case of this process is discussed in [IV.25 §2].) The genealogical tree, which we shall denote by
    θ , is
- target: section-field-critical-phenomena-5-the-ising-model-a7cdf25
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“随机树”显式引用“The Ising Model（IV.25 §5）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 678
  count: 1
  evidence_en:
  - stochastic Loewner evolution (commonly abbreviated to SLE) processes, which are discussed in [IV.25 §5]). These are expected
    to describe the asymptotic behavior of a
math_content_version: 0.5.0
source_catalog_id: section-field-stochastic-processes-7-random-trees-d8272a9
definition_count: 2
theory_statement_count: 3
formula_count: 7
concept_marker_count: 22
expanded_reference_count: 2
formula_confidence:
  high: 7
---

# 随机树

> English: **Random Trees**

## 概览

本节围绕“随机树”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“随机过程”以及概率与统计知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**概率与统计**
- 原书位置：**IV.24 §7**
- 书中页码：**655**
- PDF 页码：**678**
- 作者：**Jean-François Le Gall**
- 所属文章：**随机过程** / Stochastic Processes

## 核心问题

- 事件发生的概率多大？
- 平均与波动如何刻画？
- 数据能支持什么推断？

## 直接联系

- **归属** → **随机过程**：“随机树”是“随机过程”之下的原文章节节点。
- **书内交叉引用** → **分枝过程**：原书在“随机树”中显式指向“分枝过程”（聚合 1 次）。
- **书内交叉引用** → **伊辛模型**：原书在“随机树”中显式指向“伊辛模型”（聚合 1 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# Random Trees：完整数学理论卡

> English: **Random Trees**

## 来源与覆盖

- **原书位置:** IV.24 §7
- **数学分支:** probability
- **定义陈述:** 2
- **理论陈述:** 3
- **公式:** 7
- **概念标记:** 22
- **显式引用:** 2

## 严谨定义与定义性陈述

### D1. Definition 1

- **英文术语:** Definition 1
- **证据位置:** PDF p.678-680; confidence `high`

**中文结构化表述：** 原文将该对象命名为“”；严格条件见英文陈述。

**原文严谨表述：**

> It is called the Galton-Watson tree with offspring distribution μ.

### D2. θ N

- **英文术语:** θ n
- **证据位置:** PDF p.678-680; confidence `high`

**中文结构化表述：** 原文将该对象命名为“θ N”；严格条件见英文陈述。

**原文严谨表述：**

> The conditioned tree is called θ n.


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. mathematical-expression · PDF p.679 · `high`

$$
-(k+1)
$$

- **原始转写:** `-(k+1)`
- **英文上下文:** having k children is 2-(k+1), it is not hard to prove that
- **转写说明:** clean mathematical typography

### F2. equation-or-identity · PDF p.679 · `high`

$$
x = x_{2}
$$

- **原始转写:** `x = x2`
- **英文上下文:** x = x1 and x = x2, where x1 is the point where it
- **转写说明:** clean mathematical typography

### F3. equation-or-identity · PDF p.679 · `high`

$$
x = x_{1}
$$

- **原始转写:** `x = x1`
- **英文上下文:** x = x1 and x = x2, where x1 is the point where it
- **转写说明:** clean mathematical typography

### F4. mathematical-expression · PDF p.679 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
/\sqrt{}x_{2} -x_{1}
```

- **原始转写:** `/√x2 -x1`
- **英文上下文:** priately, by dividing by 1/√x2 -x1. Also, if the path
- **转写说明:** clean mathematical typography

### F5. definition · PDF p.679 · `high`

$$
T(\theta ^{n}) = 2n.
$$

- **原始转写:** `T(θn) = 2n.`
- **英文上下文:** the event that θ has exactly n edges. The conditioned tree is called θn. It is a random tree with n edges, so IV. Branches of Mathematics
- **转写说明:** clean mathematical typography

### F6. mathematical-expression · PDF p.680 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
\sigma /2\sqrt{}n
```

- **原始转写:** `σ/2√n`
- **英文上下文:** tree to be its original height multiplied by σ/2√n. The
- **转写说明:** clean mathematical typography

### F7. equation-or-identity · PDF p.680 · `high`

$$
(_{k = 1}4x^{2}k^{2} -1) \exp(-2k^{2}x^{2}).
$$

- **原始转写:** `k=1(4x2k2-1) exp(-2k2x2).`
- **英文上下文:** ∞ \sum small, but actually vanishes. The above are three examples of critical phenom-
- **转写说明:** clean mathematical typography


## 定理、命题与理论陈述

### T1. 定理 · PDF p.678-680 · `high`

**中文导读：** 这是“Random Trees”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> A famous theorem of Aldous gives the asymptotic behavior of the contour function C θ n as n →∞ for general offspring distributions, and it turns out to be very closely related to a linear Brownian motion.

### T2. 定理 · PDF p.678-680 · `high`

**中文导读：** 这是“Random Trees”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Aldous’s theorem states that the limiting distribution of the contour function C θ n (rescaled in time by √ 2 n, the factor 1 / 2 n and in space by the factor 1 / like the rescaling in section 3) is a Brownian excursion.

### T3. 定理 · PDF p.678-680 · `high`

**中文导读：** 这是“Random Trees”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Many interesting functions of the tree can be rewritten in terms of the contour function and by Aldous’s theorem they will converge to similar functions of the Brownian excursion, whose distribution can be computed explicitly with the help of stochastic calculus.


## 数学概念清单

- **be — be** · PDF p.679
- **Brownian excursion — Brownian excursion** · PDF p.679
- **rescaled height — rescaled height** · PDF p.680
- **临界 phenom — critical phenom-** · PDF p.680
- **ena — ena** · PDF p.680
- **Annals — Annals of** · PDF p.680
- **概率论 — Probability** · PDF p.680
- **Annales Scien — Annales Scien-** · PDF p.680
- **tifiques de L’École Normale Supérieure (3 — tifiques de l’École Normale Supérieure (3** · PDF p.680
- **概率 Measures的收敛 — Convergence of Probability Measures** · PDF p.680
- **Analy中的布朗运动与Martingales — Brownian Motion and Martingales in Analy-** · PDF p.680
- **sis — sis** · PDF p.680
- **Brown的理论上的Investigations — Investigations on the Theory of the Brown-** · PDF p.680
- **相变 — phase transitions** · PDF p.680
- **ian Movement — ian Movement** · PDF p.680
- **连续 Martingales与 — Continuous Martingales and** · PDF p.680
- **布朗运动 — Brownian Motion** · PDF p.680
- **Multidimensional — Multidimensional** · PDF p.680
- **Diffusion Processes — Diffusion Processes** · PDF p.680
- **数学的Journal — Journal of Mathematical** · PDF p.680
- **Technology的物理 Massachusetts Institute — Physics Massachusetts Institute of Technology** · PDF p.680
- **θ N — θ n** · PDF p.678

## 展开的原书交叉引用

### R1. Branching Processes (IV.25 §2)

- **对应英文:** Branching Processes
- **图谱节点:** `section-field-critical-phenomena-2-branching-processes-7211a94`
- **出现次数:** 1
- **证据 PDF 页:** 678
> 原文在 PDF 第 678 页显式引用“Branching Processes（IV.25 §2）”。

### R2. The Ising Model (IV.25 §5)

- **对应英文:** The Ising Model
- **图谱节点:** `section-field-critical-phenomena-5-the-ising-model-a7cdf25`
- **出现次数:** 1
- **证据 PDF 页:** 678
> 原文在 PDF 第 678 页显式引用“The Ising Model（IV.25 §5）”。


## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
