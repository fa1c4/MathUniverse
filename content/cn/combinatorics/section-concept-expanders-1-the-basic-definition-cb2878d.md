---
id: section-concept-expanders-1-the-basic-definition-cb2878d
lang: cn
name: 基本定义
name_other: The Basic Definition
name_cn: 基本定义
name_en: The Basic Definition
kind: section
kind_label: 原文章节
branch: combinatorics
branch_name: 组合数学
summary: 本节围绕“基本定义”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“扩展图”以及组合数学知识体系中的位置。
summary_cn: 本节围绕“基本定义”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“扩展图”以及组合数学知识体系中的位置。
summary_en: Within “Expanders,” this section develops the topic's definitions, questions, examples, and conceptual relationships
  for “The Basic Definition.” It is indexed as part of Combinatorics and connected to the source hierarchy and every explicit
  cross-reference detected in the book.
intuition: ''
objects:
- expander
- degree的regular
- 扩展图的family
key_ideas: []
questions:
- 对象有多少个？
- 满足约束的最大结构是什么？
- 随机结构通常长什么样？
section: III.24 §1
book_page: 196
book_page_end: 197
pdf_page: 219
pdf_page_end: 220
author: Avi Wigderson
status: null
status_cn: null
status_en: null
level: 3
value: 2.45
color: '#34d399'
keywords:
- 基本定义
- The Basic Definition
- III.24 §1
- 扩展图
- Expanders
- expander
- degree的regular
- 扩展图的family
source_synopsis_en: ''
outline: []
parent: concept-expanders
parent_article: concept-expanders
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: 2bcd803e71065ace1307406381038d358518becf1589f8d03a6284bb9571663f
source_character_count: 1388
content_path: cn/combinatorics/section-concept-expanders-1-the-basic-definition-cb2878d.md
relations:
- target: concept-expanders
  type: belongs_to
  label: 归属
  note: “基本定义”是“扩展图”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: concept-graphs
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“基本定义”显式引用“图（III.34）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 219
  count: 1
  evidence_en:
  - The Basic Definition An expander is a special sort of graph [III.34] that has remarkable properties and many applications.
    Roughly
math_content_version: 0.5.0
source_catalog_id: section-concept-expanders-1-the-basic-definition-cb2878d
definition_count: 3
theory_statement_count: 0
formula_count: 1
concept_marker_count: 3
expanded_reference_count: 1
formula_confidence:
  high: 1
---

# 基本定义

> English: **The Basic Definition**

## 概览

本节围绕“基本定义”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“扩展图”以及组合数学知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**组合数学**
- 原书位置：**III.24 §1**
- 书中页码：**196**
- PDF 页码：**219**
- 作者：**Avi Wigderson**
- 所属文章：**扩展图** / Expanders

## 核心问题

- 对象有多少个？
- 满足约束的最大结构是什么？
- 随机结构通常长什么样？

## 直接联系

- **归属** → **扩展图**：“基本定义”是“扩展图”之下的原文章节节点。
- **书内交叉引用** → **图**：原书在“基本定义”中显式指向“图”（聚合 1 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# The Basic Definition：完整数学理论卡

> English: **The Basic Definition**

## 来源与覆盖

- **原书位置:** III.24 §1
- **数学分支:** combinatorics
- **定义陈述:** 3
- **理论陈述:** 0
- **公式:** 1
- **概念标记:** 3
- **显式引用:** 1

## 严谨定义与定义性陈述

### D1. expander

- **英文术语:** -expander
- **证据位置:** PDF p.219-220; confidence `medium`

**中文结构化表述：** “expander”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> More precisely, we say that a graph with n vertices is a c -expander if for every m ⩽ 1 2 n and every set S of m vertices there are at least cm edges between S and the complement of S.

### D2. degree的regular

- **英文术语:** regular of degree
- **证据位置:** PDF p.219-220; confidence `medium`

**中文结构化表述：** “degree的regular”的严格含义由下列英文陈述给出。

**原文严谨表述：**

> We shall concentrate on the important special case where G is regular of degree d for some fixed constant d that is independent of the number n of vertices: this means that every vertex is joined to exactly d others.

### D3. 扩展图的family

- **英文术语:** family of expanders
- **证据位置:** PDF p.219-220; confidence `medium`

**中文结构化表述：** “扩展图的family”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> As this comment suggests, we are usually interested not in single graphs but in infinite families of graphs: we say that an infinite family of d -regular graphs is a family of expanders if there is a constant c > 0 such that each graph in the family is a c -expander.


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. inequality · PDF p.219 · `high`

$$
m \le ^{1}
$$

- **原始转写:** `m ⩽1`
- **英文上下文:** many edges to its complement. More precisely, we say that a graph with n vertices is a c-expander if for every 2n and every set S of m vertices there are at least cm edges between S and the complement of S.
- **转写说明:** clean mathematical typography


## 定理、命题与理论陈述

本条目未检测到显式定理性陈述。

## 数学概念清单

- **expander — -expander** · PDF p.219
- **degree的regular — regular of degree** · PDF p.219
- **扩展图的family — family of expanders** · PDF p.219

## 展开的原书交叉引用

### R1. 图 (III.34)

- **对应英文:** Graphs
- **图谱节点:** `concept-graphs`
- **出现次数:** 1
- **证据 PDF 页:** 219
> 原文在 PDF 第 219 页显式引用“图（III.34）”。


## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
