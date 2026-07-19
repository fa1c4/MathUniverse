---
id: section-field-critical-phenomena-3-2-the-phase-transition-471bad0
lang: cn
name: 相变
name_other: The Phase Transition
name_cn: 相变
name_en: The Phase Transition
kind: section
kind_label: 原文章节
branch: math-physics
branch_name: 数学物理
summary: 本节围绕“相变”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“临界现象的概率模型”以及数学物理知识体系中的位置。
summary_cn: 本节围绕“相变”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“临界现象的概率模型”以及数学物理知识体系中的位置。
summary_en: Within “Probabilistic Models of Critical Phenomena,” this section develops the topic's definitions, questions,
  examples, and conceptual relationships for “The Phase Transition.” It is indexed as part of Mathematical Physics and connected
  to the source hierarchy and every explicit cross-reference detected in the book.
intuition: ''
objects:
- path
- connected
- component
- cluster
- degree
- neighbors
- limiting
- 分布
- subcritical 相
- supercriti
- cal 相
key_ideas: []
questions:
- 物理规律对应什么数学结构？
- 对称性带来哪些守恒量？
- 怎样严格化物理预测？
section: IV.25 §3.2
book_page: 660
book_page_end: 661
pdf_page: 683
pdf_page_end: 684
author: Gordon Slade
status: null
status_cn: null
status_en: null
level: 4
value: 1.9200000000000002
color: '#f97316'
keywords:
- 相变
- The Phase Transition
- IV.25 §3.2
- 临界现象的概率模型
- Probabilistic Models of Critical Phenomena
- path
- connected
- component
- cluster
- degree
- neighbors
- limiting
- 分布
- subcritical 相
- supercriti
- cal 相
source_synopsis_en: ''
outline: []
parent: section-field-critical-phenomena-3-random-graphs-2984feb
parent_article: field-critical-phenomena
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: 46858e73aea62c2b78e2a603e1cf3038606c4f09cd29ccbdd1f18baf982c258b
source_character_count: 4191
content_path: cn/math-physics/section-field-critical-phenomena-3-2-the-phase-transition-471bad0.md
relations:
- target: section-field-critical-phenomena-3-random-graphs-2984feb
  type: belongs_to
  label: 归属
  note: “相变”是“随机图”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
math_content_version: 0.5.0
source_catalog_id: section-field-critical-phenomena-3-2-the-phase-transition-471bad0
definition_count: 4
theory_statement_count: 2
formula_count: 17
concept_marker_count: 11
expanded_reference_count: 0
formula_confidence:
  medium: 3
  high: 14
---

# 相变

> English: **The Phase Transition**

## 概览

本节围绕“相变”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“临界现象的概率模型”以及数学物理知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**数学物理**
- 原书位置：**IV.25 §3.2**
- 书中页码：**660**
- PDF 页码：**683**
- 作者：**Gordon Slade**
- 所属文章：**临界现象的概率模型** / Probabilistic Models of Critical Phenomena

## 核心问题

- 物理规律对应什么数学结构？
- 对称性带来哪些守恒量？
- 怎样严格化物理预测？

## 直接联系

- **归属** → **随机图**：“相变”是“随机图”之下的原文章节节点。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# The Phase Transition：完整数学理论卡

> English: **The Phase Transition**

## 来源与覆盖

- **原书位置:** IV.25 §3.2
- **数学分支:** math-physics
- **定义陈述:** 4
- **理论陈述:** 2
- **公式:** 17
- **概念标记:** 11
- **显式引用:** 0

## 严谨定义与定义性陈述

### D1. connected

- **英文术语:** connected
- **证据位置:** PDF p.683-684; confidence `medium`

**中文结构化表述：** “connected”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> (If the vertices are represented by points and the edges by lines, then a path is a way of getting from x to y by traveling along the lines.) If x and y are joined by a path, then they are said to be connected.

### D2. connected

- **英文术语:** connected
- **证据位置:** PDF p.683-684; confidence `medium`

**中文结构化表述：** “connected”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> Branches of Mathematics from 1, the value it takes when no edges are present and every cluster consists of a single vertex, to n, when there is just one connected cluster consisting of all the vertices.

### D3. neighbors

- **英文术语:** neighbors
- **证据位置:** PDF p.683-684; confidence `medium`

**中文结构化表述：** “neighbors”的严格含义由下列英文陈述给出。

**原文严谨表述：**

> This means the number of neighbors of x, that is, other vertices that are directly linked to x by a single edge.

### D4. subcritical 相

- **英文术语:** subcritical phase
- **证据位置:** PDF p.683-684; confidence `high`

**中文结构化表述：** 原文将该对象命名为“subcritical 相”；严格条件见英文陈述。

**原文严谨表述：**

> The small clusters present for p < p c correspond to what is called a subcritical phase, whereas in the so-called supercritical phase, where p > p c, there is a “giant cluster” whose size is of the same order of magnitude as the entire graph (see figure 4).


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. mathematical-expression · PDF p.683 · `medium`

$$
p(n -1).
$$

- **原始转写:** `p(n -1).`
- **英文上下文:** so the expected degree of any given vertex is p(n -1).
- **转写说明:** fragment, residual prose, or long multi-line expression

### F2. mathematical-expression · PDF p.683 · `medium`

$$
/(n-1)
$$

- **原始转写:** `/(n-1)`
- **英文上下文:** When p is less than 1/(n-1), each vertex has, on aver-
- **转写说明:** fragment, residual prose, or long multi-line expression

### F3. mathematical-expression · PDF p.683 · `medium`

$$
1/(n -1)
$$

- **原始转写:** `1/(n -1)`
- **英文上下文:** 1/(n -1), it has, again on average, more than one. This
- **转写说明:** fragment, residual prose, or long multi-line expression

### F4. equation-or-identity · PDF p.683 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
= 1/(n-1)
```

- **原始转写:** `= 1/(n-1)`
- **英文上下文:** suggests that pc = 1/(n-1) will be a critical value, with
- **转写说明:** clean mathematical typography

### F5. mathematical-expression · PDF p.683 · `high`

$$
(1 + \varepsilon )
$$

- **原始转写:** `(1 + ε)`
- **英文上下文:** write p = pc(1 + ε), with ε a fixed number between
- **转写说明:** clean mathematical typography

### F6. equation-or-identity · PDF p.683 · `high`

$$
-1 \text{and} +1, \text{then} \varepsilon = p(n -1) -1. \text{since} p(n -1)
$$

- **原始转写:** `-1 and +1, then ε = p(n -1) -1. Since p(n -1)`
- **英文上下文:** This is indeed the case. If we set pc = 1/(n -1) and write p = pc(1 + ε), with ε a fixed number between the average degree of each vertex, ε is a measure of how much the average degree differs from 1. Erd˝os and
- **转写说明:** clean mathematical typography

### F7. inequality · PDF p.683 · `high`

$$
An2\varepsilon ^{- 2 2 / 3} \log n ififif \varepsilon \varepsilon < \varepsilon > = 0 0 0,.,
$$

- **原始转写:** `An2ε-22/3log nififif ε ε < ε > = 0 0 0,.,`
- **英文上下文:** to infinity, ⎧ The A in the above formula is not a constant but a certain random variable that is independent of n (the dis-
- **转写说明:** clean mathematical typography

### F8. limit · PDF p.683 · `high`

$$
an^{2 / 3}
$$

- **原始转写:** `an2/3`
- **英文上下文:** an2/3and bn2/3. To put it another way, A is the limiting
- **转写说明:** clean mathematical typography

### F9. limit · PDF p.683 · `high`

$$
bn^{2 / 3}
$$

- **原始转写:** `bn2/3`
- **英文上下文:** an2/3and bn2/3. To put it another way, A is the limiting
- **转写说明:** clean mathematical typography

### F10. probability · PDF p.683 · `high`

$$
n^{- 2 / 3} N
$$

- **原始转写:** `n-2/3N`
- **英文上下文:** distribution of the quantity n-2/3N when ε = 0.
- **转写说明:** clean mathematical typography

### F11. probability · PDF p.683 · `high`

$$
\varepsilon = 0.
$$

- **原始转写:** `ε = 0.`
- **英文上下文:** distribution of the quantity n-2/3N when ε = 0.
- **转写说明:** clean mathematical typography

### F12. mathematical-expression · PDF p.683 · `high`

$$
n, n^{2 / 3}
$$

- **原始转写:** `n, n2/3`
- **英文上下文:** the functions log n, n2/3, and n, for large n. The small
- **转写说明:** clean mathematical typography

### F13. mathematical-expression · PDF p.684 · `high`

$$
n^{1 / 3}
$$

- **原始转写:** `n1/3`
- **英文上下文:** is independent of n when ε < 0, grows like n1/3when
- **转写说明:** clean mathematical typography

### F14. inequality · PDF p.684 · `high`

$$
\varepsilon > 0.
$$

- **原始转写:** `ε > 0.`
- **英文上下文:** of magnitude n as the entire system—when ε > 0.
- **转写说明:** clean mathematical typography

### F15. probability · PDF p.684 · `high`

$$
P_{k}(p)
$$

- **原始转写:** `Pk(p)`
- **英文上下文:** let Pk(p) denote the probability that the cluster con-
- **转写说明:** clean mathematical typography

### F16. mathematical-expression · PDF p.684 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
, P_{k}(p)
```

- **原始转写:** `, Pk(p)`
- **英文上下文:** ever, at the critical point p = pc, Pk(p) decays like
- **转写说明:** clean mathematical typography

### F17. equation-or-identity · PDF p.684 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
= (1/n)
```

- **原始转写:** `= (1/n)`
- **英文上下文:** has a sharp threshold, at pconn = (1/n) log n, in the
- **转写说明:** clean mathematical typography


## 定理、命题与理论陈述

### T1. 公式性陈述 · PDF p.683-684 · `medium`

**中文导读：** 这是“The Phase Transition”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> The A in the above formula is not a constant but a certain random variable that is independent of n (the distribution of which we have not specified here).

### T2. 公式性陈述 · PDF p.683-684 · `medium`

**中文导读：** 这是“The Phase Transition”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> When ε = 0 and n is large, the formula will tell us, for any a < b, the approximate probability that N lies between an 2 / 3 and bn 2 / 3.


## 数学概念清单

- **path — path** · PDF p.683
- **connected — connected** · PDF p.683
- **component — component** · PDF p.683
- **cluster — cluster** · PDF p.683
- **degree — degree** · PDF p.683
- **neighbors — neighbors** · PDF p.683
- **limiting — limiting** · PDF p.683
- **分布 — distribution** · PDF p.683
- **subcritical 相 — subcritical phase** · PDF p.683
- **supercriti — supercriti-** · PDF p.683
- **cal 相 — cal phase** · PDF p.683

## 展开的原书交叉引用

本条目没有检测到显式方括号交叉引用。

## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
