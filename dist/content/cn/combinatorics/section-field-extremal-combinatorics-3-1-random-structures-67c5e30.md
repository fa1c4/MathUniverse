---
id: section-field-extremal-combinatorics-3-1-random-structures-67c5e30
lang: cn
name: 随机结构
name_other: Random Structures
name_cn: 随机结构
name_en: Random Structures
kind: section
kind_label: 原文章节
branch: combinatorics
branch_name: 组合数学
summary: 本节围绕“随机结构”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“极值与概率组合”以及组合数学知识体系中的位置。
summary_cn: 本节围绕“随机结构”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“极值与概率组合”以及组合数学知识体系中的位置。
summary_en: Within “Extremal and Probabilistic Combinatorics,” this section develops the topic's definitions, questions, examples,
  and conceptual relationships for “Random Structures.” It is indexed as part of Combinatorics and connected to the source
  hierarchy and every explicit cross-reference detected in the book.
intuition: ''
objects:
- second moment
- 方法
- monotone
- giant component
- 相变
- 一
key_ideas: []
questions:
- 对象有多少个？
- 满足约束的最大结构是什么？
- 随机结构通常长什么样？
section: IV.19 §3.1
book_page: 572
book_page_end: 573
pdf_page: 595
pdf_page_end: 596
author: Noga Alon and Michael Krivelevich
status: null
status_cn: null
status_en: null
level: 4
value: 1.9200000000000002
color: '#34d399'
keywords:
- 随机结构
- Random Structures
- IV.19 §3.1
- 极值与概率组合
- Extremal and Probabilistic Combinatorics
- second moment
- 方法
- monotone
- giant component
- 相变
- 一
source_synopsis_en: ''
outline: []
parent: section-field-extremal-combinatorics-3-probabilistic-combinatorics-234d8d1
parent_article: field-extremal-combinatorics
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: 625d4448192b5ec11df227c99035f4ec4a5a0c683ec1cfdd3d4011f184802b1f
source_character_count: 3979
content_path: cn/combinatorics/section-field-extremal-combinatorics-3-1-random-structures-67c5e30.md
relations:
- target: section-field-extremal-combinatorics-3-probabilistic-combinatorics-234d8d1
  type: belongs_to
  label: 归属
  note: “随机结构”是“概率组合学”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: field-critical-phenomena
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“随机结构”显式引用“临界现象的概率模型（IV.25）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 596
  count: 1
  evidence_en:
  - discussed in probabilistic models of critical phenomena [IV.25]. A result of Friedgut shows that the phase transition
    for a graph property that is “global,”
math_content_version: 0.5.0
source_catalog_id: section-field-extremal-combinatorics-3-1-random-structures-67c5e30
definition_count: 2
theory_statement_count: 2
formula_count: 6
concept_marker_count: 6
expanded_reference_count: 1
formula_confidence:
  high: 5
  medium: 1
---

# 随机结构

> English: **Random Structures**

## 概览

本节围绕“随机结构”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“极值与概率组合”以及组合数学知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**组合数学**
- 原书位置：**IV.19 §3.1**
- 书中页码：**572**
- PDF 页码：**595**
- 作者：**Noga Alon and Michael Krivelevich**
- 所属文章：**极值与概率组合** / Extremal and Probabilistic Combinatorics

## 核心问题

- 对象有多少个？
- 满足约束的最大结构是什么？
- 随机结构通常长什么样？

## 直接联系

- **归属** → **概率组合学**：“随机结构”是“概率组合学”之下的原文章节节点。
- **书内交叉引用** → **临界现象的概率模型**：原书在“随机结构”中显式指向“临界现象的概率模型”（聚合 1 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# Random Structures：完整数学理论卡

> English: **Random Structures**

## 来源与覆盖

- **原书位置:** IV.19 §3.1
- **数学分支:** combinatorics
- **定义陈述:** 2
- **理论陈述:** 2
- **公式:** 6
- **概念标记:** 6
- **显式引用:** 1

## 严谨定义与定义性陈述

### D1. monotone

- **英文术语:** monotone
- **证据位置:** PDF p.595-596; confidence `medium`

**中文结构化表述：** “monotone”的严格含义由下列英文陈述给出。

**原文严谨表述：**

> A striking discovery of Erd˝os and Rényi was that many properties of graphs “emerge very suddenly.” Some examples are “contains a Hamilton cycle,” “is not planar,” and “is connected.” These properties are all monotone, which means that if a graph G has the property and you add an edge to G, then the resulting graph still has the property.

### D2. Definition 2

- **英文术语:** Definition 2
- **证据位置:** PDF p.595-596; confidence `medium`

**中文结构化表述：** “”的严格含义由下列英文陈述给出。

**原文严谨表述：**

> Another interesting early discovery in the study of random graphs was that many of the basic parameters of graphs are highly “concentrated.” A striking example that illustrates what this means is the fact that, for any fixed value of p and for most values of n, almost all graphs G(n, p) have the same clique number.


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. inequality · PDF p.596 · `high`

$$
r(n) < n^{\alpha}
$$

- **原始转写:** `r(n) < nα`
- **英文上下文:** valued function r(n) < nα, there exists a function
- **转写说明:** clean mathematical typography

### F2. probability · PDF p.596 · `high`

$$
p =^{1}
$$

- **原始转写:** `p =1`
- **英文上下文:** ber of G(n, p), even in the most basic and important the random graph G(n, p) has it. Because the property is monotone, f(p) increases as p increases. What occur with equal probability), remains an intriguing
- **转写说明:** clean mathematical typography

### F3. inequality · PDF p.596 · `high`

$$
R(k, k) > n
$$

- **原始转写:** `R(k, k) > n`
- **英文上下文:** then R(k, k) > n. That is, there is a red/blue coloring
- **转写说明:** clean mathematical typography

### F4. equation-or-identity · PDF p.596 · `high`

$$
n = ⌊2^{k/ 2} ⌋
$$

- **原始转写:** `n = ⌊2k/2⌋`
- **英文上下文:** blue. Notice that the number n = ⌊2k/2⌋satisfies the
- **转写说明:** clean mathematical typography

### F5. mathematical-expression · PDF p.596 · `high`

$$
r + 1.
$$

- **原始转写:** `r + 1.`
- **英文上下文:** number is almost certainly equal either to r or to r + 1.
- **转写说明:** clean mathematical typography

### F6. mathematical-expression · PDF p.596 · `medium`

$$
(1/p)
$$

- **原始转写:** `(1/p)`
- **英文上下文:** In both cases, r is roughly 2 log n/ log(1/p). The proof
- **转写说明:** fragment, residual prose, or long multi-line expression


## 定理、命题与理论陈述

### T1. 理论陈述 · PDF p.595-596 · `medium`

**中文导读：** 这是“Random Structures”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> A result of Friedgut shows that the phase transition for a graph property that is “global,” in a sense that can be made precise, is sharper than the one for a “local” property.

### T2. 理论陈述 · PDF p.595-596 · `medium`

**中文导读：** 这是“Random Structures”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> In particular, it can be shown that for every α < 1 2 and every integervalued function r(n) < n α, there exists a function p(n) such that the chromatic number of G(n, p(n)) is precisely r(n) almost surely.


## 数学概念清单

- **second moment — second moment** · PDF p.596
- **方法 — method** · PDF p.596
- **monotone — monotone** · PDF p.596
- **giant component — giant component** · PDF p.596
- **相变 — phase transitions** · PDF p.596
- **一 — one** · PDF p.596

## 展开的原书交叉引用

### R1. 临界现象的概率模型 (IV.25)

- **对应英文:** Probabilistic Models of Critical Phenomena
- **图谱节点:** `field-critical-phenomena`
- **出现次数:** 1
- **证据 PDF 页:** 596
> 原文在 PDF 第 596 页显式引用“临界现象的概率模型（IV.25）”。


## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
