---
id: section-application-algorithm-design-6-web-search-and-eigenvectors-c730121
lang: cn
name: Web 搜索与特征向量
name_other: Web Search and Eigenvectors
name_cn: Web 搜索与特征向量
name_en: Web Search and Eigenvectors
kind: section
kind_label: 原文章节
branch: applications
branch_name: 跨学科应用
summary: 本节围绕“Web 搜索与特征向量”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“算法设计的数学”以及跨学科应用知识体系中的位置。
summary_cn: 本节围绕“Web 搜索与特征向量”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“算法设计的数学”以及跨学科应用知识体系中的位置。
summary_en: Within “The Mathematics of Algorithm Design,” this section develops the topic's definitions, questions, examples,
  and conceptual relationships for “Web Search and Eigenvectors.” It is indexed as part of Applications & Interdisciplinary
  Mathematics and connected to the source hierarchy and every explicit cross-reference detected in the book.
intuition: ''
objects:
- 搜索 engines
- ranking
- 定义
- link 分析
- 新 York Times
- Financial Times
- authority weight
- hub weight
- PageRank
- weight
- view
- each page under consideration的matrix M 一 row与一 column
key_ideas: []
questions:
- 现实系统如何建模？
- 模型的假设和误差是什么？
- 数学结构如何产生可操作结论？
section: VII.5 §6
book_page: 875
book_page_end: 877
pdf_page: 898
pdf_page_end: 900
author: Jon Kleinberg
status: null
status_cn: null
status_en: null
level: 3
value: 2.45
color: '#84cc16'
keywords:
- Web 搜索与特征向量
- Web Search and Eigenvectors
- VII.5 §6
- 算法设计的数学
- The Mathematics of Algorithm Design
- 搜索 engines
- ranking
- 定义
- link 分析
- 新 York Times
- Financial Times
- authority weight
- hub weight
- PageRank
- weight
- view
- each page under consideration的matrix M 一 row与一 column
source_synopsis_en: ''
outline: []
parent: application-algorithm-design
parent_article: application-algorithm-design
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: ee8be4f3febee1ac0ebe583c691776715841f3dc7ec4262b3d25e9870e273872
source_character_count: 7291
content_path: cn/applications/section-application-algorithm-design-6-web-search-and-eigenvectors-c730121.md
relations:
- target: application-algorithm-design
  type: belongs_to
  label: 归属
  note: “Web 搜索与特征向量”是“算法设计的数学”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: section-article-i-3-some-fundamental-mathematical-definitions-4-3-eigenvalues-and-eigenvectors-49008f3
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“Web 搜索与特征向量”显式引用“Eigenvalues and Eigenvectors（I.3 §4.3）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 899
  count: 1
  evidence_en:
  - as an algorithm for computing the principal eigenvector [I.3 §4.3] of a particular matrix; this both establishes the convergence
    of the process and characterizes
math_content_version: 0.5.0
source_catalog_id: section-application-algorithm-design-6-web-search-and-eigenvectors-c730121
definition_count: 3
theory_statement_count: 1
formula_count: 2
concept_marker_count: 12
expanded_reference_count: 1
formula_confidence:
  low: 2
---

# Web 搜索与特征向量

> English: **Web Search and Eigenvectors**

## 概览

本节围绕“Web 搜索与特征向量”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“算法设计的数学”以及跨学科应用知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**跨学科应用**
- 原书位置：**VII.5 §6**
- 书中页码：**875**
- PDF 页码：**898**
- 作者：**Jon Kleinberg**
- 所属文章：**算法设计的数学** / Mathematics of Algorithm Design

## 核心问题

- 现实系统如何建模？
- 模型的假设和误差是什么？
- 数学结构如何产生可操作结论？

## 直接联系

- **归属** → **算法设计的数学**：“Web 搜索与特征向量”是“算法设计的数学”之下的原文章节节点。
- **书内交叉引用** → **特征值与特征向量**：原书在“Web 搜索与特征向量”中显式指向“特征值与特征向量”（聚合 1 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# Web Search and Eigenvectors：完整数学理论卡

> English: **Web Search and Eigenvectors**

## 来源与覆盖

- **原书位置:** VII.5 §6
- **数学分支:** applications
- **定义陈述:** 3
- **理论陈述:** 1
- **公式:** 2
- **概念标记:** 12
- **显式引用:** 1

## 严谨定义与定义性陈述

### D1. ranking

- **英文术语:** ranking
- **证据位置:** PDF p.898-900; confidence `medium`

**中文结构化表述：** “ranking”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> For the search engine ranking problem, on the other hand, formalizing the goal is a large part of the challenge—what do we mean by the “best” page on a topic?

### D2. 定义

- **英文术语:** definition
- **证据位置:** PDF p.898-900; confidence `medium`

**中文结构化表述：** “定义”的严格含义由下列英文陈述给出。

**原文严谨表述：**

> In other words, an algorithm to rank Web pages is really providing a definition of the quality of a Web page as well as the means to evaluate this definition.

### D3. each page under consideration的matrix M 一 row与一 column

- **英文术语:** a matrix M with one row and one column for each page under consideration
- **证据位置:** PDF p.898-900; confidence `medium`

**中文结构化表述：** “each page under consideration的matrix M 一 row与一 column”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> Suppose we define a matrix M with one row and one column for each page under consideration; the (i, j) entry equals 1 if page i links to page j, and it equals 0 otherwise.


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. matrix · PDF p.899 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
a = (M^{T}(M(M^{T}(M \cdot \cdot \cdot (M^{T}(Ma_{0})) \cdot \cdot \cdot )))) =
```

- **原始转写:** `a = (MT(M(MT(M · · · (MT(Ma0)) · · ·)))) =`
- **英文上下文:** the transpose of the matrix M.) Running these updates n times each from starting vectors a0 and h0, we (MTM)na0. This is the power-iteration method for computing the principal eigenvector of MTM, in which
- **转写说明:** expression appears truncated

### F2. mathematical-expression · PDF p.899 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
M)^{n}a_{0}
```

- **原始转写:** `M)na0`
- **英文上下文:** (MTM)na0. This is the power-iteration method for
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters


## 定理、命题与理论陈述

### T1. 理论陈述 · PDF p.898-900 · `medium`

**中文导读：** 这是“Web Search and Eigenvectors”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> The Influence of Mathematics “principle of repeated improvement” uses the information contained in a set of page-quality estimates to produce a more refined set of estimates.


## 数学概念清单

- **搜索 engines — search engines** · PDF p.899
- **ranking — ranking** · PDF p.899
- **定义 — definition** · PDF p.899
- **link 分析 — link analysis** · PDF p.899
- **新 York Times — The New York Times** · PDF p.899
- **Financial Times — The Financial Times** · PDF p.899
- **authority weight — authority weight** · PDF p.899
- **hub weight — hub weight** · PDF p.899
- **PageRank — PageRank** · PDF p.900
- **weight — weight** · PDF p.900
- **view — view** · PDF p.900
- **each page under consideration的matrix M 一 row与一 column — a matrix M with one row and one column for each page under consideration** · PDF p.898

## 展开的原书交叉引用

### R1. Eigenvalues and Eigenvectors (I.3 §4.3)

- **对应英文:** Eigenvalues and Eigenvectors
- **图谱节点:** `section-article-i-3-some-fundamental-mathematical-definitions-4-3-eigenvalues-and-eigenvectors-49008f3`
- **出现次数:** 1
- **证据 PDF 页:** 899
> 原文在 PDF 第 899 页显式引用“Eigenvalues and Eigenvectors（I.3 §4.3）”。


## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
