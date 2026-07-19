---
id: section-field-critical-phenomena-2-1-the-critical-point-370851b
lang: cn
name: 临界点
name_other: The Critical Point
name_cn: 临界点
name_en: The Critical Point
kind: section
kind_label: 原文章节
branch: math-physics
branch_name: 数学物理
summary: 本节围绕“临界点”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“临界现象的概率模型”以及数学物理知识体系中的位置。
summary_cn: 本节围绕“临界点”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“临界现象的概率模型”以及数学物理知识体系中的位置。
summary_en: Within “Probabilistic Models of Critical Phenomena,” this section develops the topic's definitions, questions,
  examples, and conceptual relationships for “The Critical Point.” It is indexed as part of Mathematical Physics and connected
  to the source hierarchy and every explicit cross-reference detected in the book.
intuition: ''
objects:
- subcritical
- supercritical
- 临界指数
- universal
key_ideas: []
questions:
- 物理规律对应什么数学结构？
- 对称性带来哪些守恒量？
- 怎样严格化物理预测？
section: IV.25 §2.1
book_page: 658
book_page_end: 659
pdf_page: 681
pdf_page_end: 682
author: Gordon Slade
status: null
status_cn: null
status_en: null
level: 4
value: 1.9200000000000002
color: '#f97316'
keywords:
- 临界点
- The Critical Point
- IV.25 §2.1
- 临界现象的概率模型
- Probabilistic Models of Critical Phenomena
- subcritical
- supercritical
- 临界指数
- universal
source_synopsis_en: ''
outline: []
parent: section-field-critical-phenomena-2-branching-processes-7211a94
parent_article: field-critical-phenomena
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: 2602ef22be2d417d24200ff60bb68975579f0289c1378bc6e0f93da09388c6d3
source_character_count: 3198
content_path: cn/math-physics/section-field-critical-phenomena-2-1-the-critical-point-370851b.md
relations:
- target: section-field-critical-phenomena-2-branching-processes-7211a94
  type: belongs_to
  label: 归属
  note: “临界点”是“分枝过程”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
math_content_version: 0.5.0
source_catalog_id: section-field-critical-phenomena-2-1-the-critical-point-370851b
definition_count: 1
theory_statement_count: 2
formula_count: 13
concept_marker_count: 4
expanded_reference_count: 0
formula_confidence:
  high: 10
  low: 3
---

# 临界点

> English: **The Critical Point**

## 概览

本节围绕“临界点”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“临界现象的概率模型”以及数学物理知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**数学物理**
- 原书位置：**IV.25 §2.1**
- 书中页码：**658**
- PDF 页码：**681**
- 作者：**Gordon Slade**
- 所属文章：**临界现象的概率模型** / Probabilistic Models of Critical Phenomena

## 核心问题

- 物理规律对应什么数学结构？
- 对称性带来哪些守恒量？
- 怎样严格化物理预测？

## 直接联系

- **归属** → **分枝过程**：“临界点”是“分枝过程”之下的原文章节节点。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# The Critical Point：完整数学理论卡

> English: **The Critical Point**

## 来源与覆盖

- **原书位置:** IV.25 §2.1
- **数学分支:** math-physics
- **定义陈述:** 1
- **理论陈述:** 2
- **公式:** 13
- **概念标记:** 4
- **显式引用:** 0

## 严谨定义与定义性陈述

### D1. Definition 1

- **英文术语:** Definition 1
- **证据位置:** PDF p.681-682; confidence `medium`

**中文结构化表述：** “”的严格含义由下列英文陈述给出。

**原文严谨表述：**

> P k (p c) ∼ The symbol “ ∼ ” denotes asymptotic behavior, and means that the ratio of the leftand right-hand sides in the above formula goes to 1 as k goes to infinity. √ In other words, P k (p c) behaves essentially like 2 / πk when k is large.


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. inequality · PDF p.681 · `high`

$$
p \le ^{1}
$$

- **原始转写:** `p ⩽1`
- **英文上下文:** survival probability is given by ⎧ ⎪⎪⎨ 2,
- **转写说明:** clean mathematical typography

### F2. equation-or-identity · PDF p.681 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
\theta (p) =
```

- **原始转写:** `θ(p) =`
- **英文上下文:** ⎪⎪⎨ 2, ⎪⎪⎩ if p ⩾1
- **转写说明:** expression appears truncated

### F3. inequality · PDF p.681 · `high`

$$
p_{2} (2p -1) p \ge ^{1}
$$

- **原始转写:** `p2 (2p -1) p ⩾1`
- **英文上下文:** θ(p) = ⎪⎪⎩ 2. The value p = pc =1
- **转写说明:** clean mathematical typography

### F4. equation-or-identity · PDF p.681 · `high`

$$
p = p_{c} =^{1}
$$

- **原始转写:** `p = pc =1`
- **英文上下文:** p2 (2p -1) 2. 2is a critical value, at which the graph of θ(p) has a kink (see figure 2). The interval
- **转写说明:** clean mathematical typography

### F5. probability · PDF p.681 · `high`

$$
P_{k}(p)
$$

- **原始转写:** `Pk(p)`
- **英文上下文:** one could ask for the probability Pk(p) that the num-
- **转写说明:** clean mathematical typography

### F6. limit · PDF p.681 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
, P_{k}(p)
```

- **原始转写:** `, Pk(p)`
- **英文上下文:** ticular, when p > pc, Pk(p) approaches a positive limit
- **转写说明:** clean mathematical typography

### F7. mathematical-expression · PDF p.682 · `high`

$$
P_{k}(p_{c}) ∼
$$

- **原始转写:** `Pk(pc) ∼`
- **英文上下文:** √ πk. twofold branching, and will change for a branching The symbol “∼” denotes asymptotic behavior, and
- **转写说明:** clean mathematical typography

### F8. mathematical-expression · PDF p.682 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
P_{k}(p
```

- **原始转写:** `Pk(p`
- **英文上下文:** In other words, Pk(pc) behaves essentially like 2/
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F9. probability · PDF p.682 · `high`

$$
p_{c}. When p =^{1}
$$

- **原始转写:** `pc. When p =1`
- **英文上下文:** nential decay of Pk(pc) for p < pc and the square-root probability of at least k descendants, and for the aver- 4, family trees larger than 100 age family size must all be modified and will involve
- **转写说明:** clean mathematical typography

### F10. inequality · PDF p.682 · `high`

$$
\chi (p) = 1 -2p p <^{1}
$$

- **原始转写:** `χ(p) =1 -2p p <1`
- **英文上下文:** ⎧ ⎪⎨ ⎪⎩ if p ⩾1
- **转写说明:** clean mathematical typography

### F11. inequality · PDF p.682 · `high`

$$
p \ge ^{1}
$$

- **原始转写:** `p ⩾1`
- **英文上下文:** χ(p) = ⎪⎩ 2. ∞
- **转写说明:** clean mathematical typography

### F12. equation-or-identity · PDF p.682 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
\beta = 1, \delta =
```

- **原始转写:** `β = 1, δ =`
- **英文上下文:** values are β = 1, δ = 2, and γ = 1. They are called
- **转写说明:** expression appears truncated

### F13. mathematical-expression · PDF p.682 · `high`

$$
P_{k}(p_{c}).
$$

- **原始转写:** `Pk(pc).`
- **英文上下文:** duce. Related exponents will appear below in other critical point, reflects the slowness of the square-root models. χ
- **转写说明:** clean mathematical typography


## 定理、命题与理论陈述

### T1. 公式性陈述 · PDF p.681-682 · `medium`

**中文导读：** 这是“The Critical Point”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> P k (p c) ∼ The symbol “ ∼ ” denotes asymptotic behavior, and means that the ratio of the leftand right-hand sides in the above formula goes to 1 as k goes to infinity. √ In other words, P k (p c) behaves essentially like 2 / πk when k is large.

### T2. 理论陈述 · PDF p.681-682 · `medium`

**中文导读：** 这是“The Critical Point”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> A calculation shows that ⎧ ⎪⎨ if p < 1 2, 1 - 2 p χ(p) = ⎪⎩ if p ⩾ 1 2. ∞ In particular, the average family size becomes infinite at the same critical value p c = 1 2 above which the probability of an infinite family ceases to be zero.


## 数学概念清单

- **subcritical — subcritical** · PDF p.681
- **supercritical — supercritical** · PDF p.681
- **临界指数 — critical exponents** · PDF p.682
- **universal — universal** · PDF p.682

## 展开的原书交叉引用

本条目没有检测到显式方括号交叉引用。

## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
