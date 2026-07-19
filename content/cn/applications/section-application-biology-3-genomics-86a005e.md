---
id: section-application-biology-3-genomics-86a005e
lang: cn
name: 基因组学
name_other: Genomics
name_cn: 基因组学
name_en: Genomics
kind: section
kind_label: 原文章节
branch: applications
branch_name: 跨学科应用
summary: 本节围绕“基因组学”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“数学生物学”以及跨学科应用知识体系中的位置。
summary_cn: 本节围绕“基因组学”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“数学生物学”以及跨学科应用知识体系中的位置。
summary_en: Within “Mathematical Biology,” this section develops the topic's definitions, questions, examples, and conceptual
  relationships for “Genomics.” It is indexed as part of Applications & Interdisciplinary Mathematics and connected to the
  source hierarchy and every explicit cross-reference detected in the book.
intuition: ''
objects:
- 两个不同 ways
- lengths
- restric
- tion mapping 问题
- double digest 问题
key_ideas: []
questions:
- 现实系统如何建模？
- 模型的假设和误差是什么？
- 数学结构如何产生可操作结论？
section: VII.2 §3
book_page: 838
book_page_end: 840
pdf_page: 861
pdf_page_end: 863
author: Michael C. Reed
status: null
status_cn: null
status_en: null
level: 3
value: 2.45
color: '#84cc16'
keywords:
- 基因组学
- Genomics
- VII.2 §3
- 数学生物学
- Mathematical Biology
- 两个不同 ways
- lengths
- restric
- tion mapping 问题
- double digest 问题
source_synopsis_en: ''
outline: []
parent: application-biology
parent_article: application-biology
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: b32f4aef36805cd0003a7ebfdd1f37a1913a33fec78abf1e7874701c332cce47
source_character_count: 7069
content_path: cn/applications/section-application-biology-3-genomics-86a005e.md
relations:
- target: application-biology
  type: belongs_to
  label: 归属
  note: “基因组学”是“数学生物学”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: concept-graphs
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“基因组学”显式引用“图（III.34）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 862
  count: 1
  evidence_en:
  - 'tion mapping problem is really a problem in graph theory [III.34]: the vertices of the graph correspond to the sets A
    i or B j , and there is an edge between A i'
- target: concept-metric-spaces
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“基因组学”显式引用“度量空间（III.56）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 863
  count: 1
  evidence_en:
  - Naively, one could just compare a i with b i and define a metric [III.56] like d( { a i } , { b i } ) = δ(a i , b i )
    . How-
math_content_version: 0.5.0
source_catalog_id: section-application-biology-3-genomics-86a005e
definition_count: 1
theory_statement_count: 0
formula_count: 9
concept_marker_count: 5
expanded_reference_count: 2
formula_confidence:
  high: 8
  low: 1
---

# 基因组学

> English: **Genomics**

## 概览

本节围绕“基因组学”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“数学生物学”以及跨学科应用知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**跨学科应用**
- 原书位置：**VII.2 §3**
- 书中页码：**838**
- PDF 页码：**861**
- 作者：**Michael C. Reed**
- 所属文章：**数学生物学** / Mathematical Biology

## 核心问题

- 现实系统如何建模？
- 模型的假设和误差是什么？
- 数学结构如何产生可操作结论？

## 直接联系

- **归属** → **数学生物学**：“基因组学”是“数学生物学”之下的原文章节节点。
- **书内交叉引用** → **图**：原书在“基因组学”中显式指向“图”（聚合 1 次）。
- **书内交叉引用** → **度量空间**：原书在“基因组学”中显式指向“度量空间”（聚合 1 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# Genomics：完整数学理论卡

> English: **Genomics**

## 来源与覆盖

- **原书位置:** VII.2 §3
- **数学分支:** applications
- **定义陈述:** 1
- **理论陈述:** 0
- **公式:** 9
- **概念标记:** 5
- **显式引用:** 2

## 严谨定义与定义性陈述

### D1. double digest 问题

- **英文术语:** double digest problem
- **证据位置:** PDF p.861-863; confidence `high`

**中文结构化表述：** 原文将该对象命名为“double digest 问题”；严格条件见英文陈述。

**原文严谨表述：**

> This is called the double digest problem.


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. mathematical-expression · PDF p.862 · `high`

$$
A_{i} \cap B_{j}
$$

- **原始转写:** `Ai ∩Bj`
- **英文上下文:** which Bj: that is, which of the intersections Ai ∩Bj are
- **转写说明:** clean mathematical typography

### F2. equation-or-identity · PDF p.862 · `high`

$$
B_{j} \text{if} A_{i} \cap B_{j} \ne \varnothing.
$$

- **原始转写:** `Bj if Ai ∩Bj ̸= ∅.`
- **英文上下文:** to the sets Ai or Bj, and there is an edge between Ai processes can introduce errors, so one is left with a very large number of sequenced fragments with known error rates for the letters. These need to be compared
- **转写说明:** clean mathematical typography

### F3. mathematical-expression · PDF p.862 · `high`

$$
\times 10^{9}
$$

- **原始转写:** `× 109`
- **英文上下文:** length approximately 3 × 109over a four-letter alpha-
- **转写说明:** clean mathematical typography

### F4. mathematical-expression · PDF p.863 · `high`

$$
{a_{i}}^{1000}
$$

- **原始转写:** `{ai}1000`
- **英文上下文:** problems are, consider a sequence {ai}1000
- **转写说明:** clean mathematical typography

### F5. equation-or-identity · PDF p.863 · `high`

$$
i=1
$$

- **原始转写:** `i=1`
- **英文上下文:** problems are, consider a sequence {ai}1000 of one thousand letters from our four-letter alphabet. We wish to say how similar it is to another sequence {bi}1000
- **转写说明:** clean mathematical typography

### F6. mathematical-expression · PDF p.863 · `high`

$$
{b_{i}}^{1000}
$$

- **原始转写:** `{bi}1000`
- **英文上下文:** to say how similar it is to another sequence {bi}1000
- **转写说明:** clean mathematical typography

### F7. definition · PDF p.863 · `high`

$$
._{i = 1}
$$

- **原始转写:** `i=1.`
- **英文上下文:** thousand letters from our four-letter alphabet. We wish to say how similar it is to another sequence {bi}1000 Naively, one could just compare ai with bi and define a metric [III.56] like d({ai}, {bi}) =
- **转写说明:** clean mathematical typography

### F8. definition · PDF p.863 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
d({a_{i}}, {b_{i}}) =
```

- **原始转写:** `d({ai}, {bi}) =`
- **英文上下文:** i=1. Naively, one could just compare ai with bi and define δ(ai, bi). However, DNA sequences have evolved typically by inser-
- **转写说明:** expression appears truncated

### F9. definition · PDF p.863 · `high`

$$
\delta (a_{i}, b_{i})
$$

- **原始转写:** `δ(ai, bi)`
- **英文上下文:** Naively, one could just compare ai with bi and define a metric [III.56] like d({ai}, {bi}) = ever, DNA sequences have evolved typically by insertions and deletions as well as by substitutions. Thus
- **转写说明:** clean mathematical typography


## 定理、命题与理论陈述

本条目未检测到显式定理性陈述。

## 数学概念清单

- **两个不同 ways — two different ways** · PDF p.862
- **lengths — lengths** · PDF p.862
- **restric — restric-** · PDF p.862
- **tion mapping 问题 — tion mapping problem** · PDF p.862
- **double digest 问题 — double digest problem** · PDF p.862

## 展开的原书交叉引用

### R1. 图 (III.34)

- **对应英文:** Graphs
- **图谱节点:** `concept-graphs`
- **出现次数:** 1
- **证据 PDF 页:** 862
> 原文在 PDF 第 862 页显式引用“图（III.34）”。

### R2. 度量空间 (III.56)

- **对应英文:** Metric Spaces
- **图谱节点:** `concept-metric-spaces`
- **出现次数:** 1
- **证据 PDF 页:** 863
> 原文在 PDF 第 863 页显式引用“度量空间（III.56）”。


## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
