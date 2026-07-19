---
id: section-field-critical-phenomena-6-the-random-cluster-model-a50a68d
lang: cn
name: 随机簇模型
name_other: The Random-Cluster Model
name_cn: 随机簇模型
name_en: The Random-Cluster Model
kind: section
kind_label: 原文章节
branch: math-physics
branch_name: 数学物理
summary: 本节围绕“随机簇模型”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“临界现象的概率模型”以及数学物理知识体系中的位置。
summary_cn: 本节围绕“随机簇模型”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“临界现象的概率模型”以及数学物理知识体系中的位置。
summary_en: Within “Probabilistic Models of Critical Phenomena,” this section develops the topic's definitions, questions,
  examples, and conceptual relationships for “The Random-Cluster Model.” It is indexed as part of Mathematical Physics and
  connected to the source hierarchy and every explicit cross-reference detected in the book.
intuition: ''
objects:
- random-cluster 模型
- Potts 模型
key_ideas: []
questions:
- 物理规律对应什么数学结构？
- 对称性带来哪些守恒量？
- 怎样严格化物理预测？
section: IV.25 §6
book_page: 669
book_page_end: 669
pdf_page: 692
pdf_page_end: 692
author: Gordon Slade
status: null
status_cn: null
status_en: null
level: 3
value: 2.45
color: '#f97316'
keywords:
- 随机簇模型
- The Random-Cluster Model
- IV.25 §6
- 临界现象的概率模型
- Probabilistic Models of Critical Phenomena
- random-cluster 模型
- Potts 模型
source_synopsis_en: ''
outline: []
parent: field-critical-phenomena
parent_article: field-critical-phenomena
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: ff26eee660f05a22c739c8efaafb85898dc4791700775fbdccc769a982aa3135
source_character_count: 3262
content_path: cn/math-physics/section-field-critical-phenomena-6-the-random-cluster-model-a50a68d.md
relations:
- target: field-critical-phenomena
  type: belongs_to
  label: 归属
  note: “随机簇模型”是“临界现象的概率模型”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
math_content_version: 0.5.0
source_catalog_id: section-field-critical-phenomena-6-the-random-cluster-model-a50a68d
definition_count: 2
theory_statement_count: 1
formula_count: 8
concept_marker_count: 2
expanded_reference_count: 0
formula_confidence:
  high: 5
  medium: 3
---

# 随机簇模型

> English: **The Random-Cluster Model**

## 概览

本节围绕“随机簇模型”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“临界现象的概率模型”以及数学物理知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**数学物理**
- 原书位置：**IV.25 §6**
- 书中页码：**669**
- PDF 页码：**692**
- 作者：**Gordon Slade**
- 所属文章：**临界现象的概率模型** / Probabilistic Models of Critical Phenomena

## 核心问题

- 物理规律对应什么数学结构？
- 对称性带来哪些守恒量？
- 怎样严格化物理预测？

## 直接联系

- **归属** → **临界现象的概率模型**：“随机簇模型”是“临界现象的概率模型”之下的原文章节节点。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# The Random-Cluster Model：完整数学理论卡

> English: **The Random-Cluster Model**

## 来源与覆盖

- **原书位置:** IV.25 §6
- **数学分支:** math-physics
- **定义陈述:** 2
- **理论陈述:** 1
- **公式:** 8
- **概念标记:** 2
- **显式引用:** 0

## 严谨定义与定义性陈述

### D1. Definition 1

- **英文术语:** Definition 1
- **证据位置:** PDF p.692; confidence `medium`

**中文结构化表述：** “”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> A percolation configuration consists of a random subgraph of a given graph (usually a lattice as in the examples earlier), with edges included independently with probability p.

### D2. Definition 2

- **英文术语:** Definition 2
- **证据位置:** PDF p.692; confidence `medium`

**中文结构化表述：** “”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> A configuration of the Ising model consists of an assignment of values ± 1 to spins at the vertices of a graph (again usually a lattice), with these spins influenced by energy and temperature.


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. inequality · PDF p.692 · `high`

$$
q > 0,
$$

- **原始转写:** `q > 0,`
- **英文上下文:** its partition function. Given any real number q > 0,
- **转写说明:** clean mathematical typography

### F2. probability · PDF p.692 · `high`

$$
p^{| S |} (1 -p)^{| G \ S |} q^{n(S)}
$$

- **原始转写:** `p|S|(1 -p)|G\S|qn(S)`
- **英文上下文:** edge. Instead, the probability associated with a config- In spite of these differences, in around 1970 Fortuin and Kasteleyn had the insight to observe that the two ticular, for the choice q = 1, the random-cluster model
- **转写说明:** clean mathematical typography

### F3. equation-or-identity · PDF p.692 · `high`

$$
P(\sigma ) =Z1e^{- E(\sigma )/T},
$$

- **原始转写:** `P(σ) =Z1e-E(σ)/T,`
- **英文上下文:** to a Boltzmann factor, namely the random-cluster model. The latter provides a unified for the Ising and Potts models. where the partition function Z is once again there to
- **转写说明:** clean mathematical typography

### F4. mathematical-expression · PDF p.692 · `high`

$$
p_{S \subset G}^{| S |} (1 -p)^{| G \ S |} q^{n(S)}.
$$

- **原始转写:** `S⊂Gp|S|(1 -p)|G\S|qn(S).`
- **英文上下文:** as \sum lation of critical exponents has been carried out for site In this formula, the sum is over all subgraphs S that can
- **转写说明:** clean mathematical typography

### F5. mathematical-expression · PDF p.692 · `medium`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
G, |S|
```

- **原始转写:** `G, |S|`
- **英文上下文:** be obtained by deleting edges from G, |S| is the number
- **转写说明:** fragment, residual prose, or long multi-line expression

### F6. mathematical-expression · PDF p.692 · `medium`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
S, |G\S|
```

- **原始转写:** `S, |G\S|`
- **英文上下文:** of edges in S, |G\S| is the number of edges deleted from
- **转写说明:** fragment, residual prose, or long multi-line expression

### F7. mathematical-expression · PDF p.692 · `medium`

$$
S, n(S)
$$

- **原始转写:** `S, n(S)`
- **英文上下文:** G to obtain S, n(S) is the number of distinct connected
- **转写说明:** fragment, residual prose, or long multi-line expression

### F8. equation-or-identity · PDF p.692 · `high`

$$
p = 1 -e^{- 1 /T}.
$$

- **原始转写:** `p = 1 -e-1/T.`
- **英文上下文:** clusters of S, and p is related to the temperature by not yet a general theorem. In the physically most interesting case of dimen- The restriction that q be an integer greater than or
- **转写说明:** clean mathematical typography


## 定理、命题与理论陈述

### T1. 公式性陈述 · PDF p.692 · `medium`

**中文导读：** 这是“The Random-Cluster Model”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> S ⊂ G In this formula, the sum is over all subgraphs S that can be obtained by deleting edges from G, | S | is the number of edges in S, | G \ S | is the number of edges deleted from G to obtain S, n(S) is the number of distinct connected clusters of S, and p is related to the temperature by p = 1 - e - 1 /T.


## 数学概念清单

- **random-cluster 模型 — random-cluster model** · PDF p.692
- **Potts 模型 — Potts model** · PDF p.692

## 展开的原书交叉引用

本条目没有检测到显式方括号交叉引用。

## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
