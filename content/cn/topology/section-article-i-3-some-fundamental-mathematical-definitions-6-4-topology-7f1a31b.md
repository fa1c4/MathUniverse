---
id: section-article-i-3-some-fundamental-mathematical-definitions-6-4-topology-7f1a31b
lang: cn
name: 拓扑
name_other: Topology
name_cn: 拓扑
name_en: Topology
kind: section
kind_label: 原文章节
branch: topology
branch_name: 拓扑
summary: 本节围绕“拓扑”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“若干基础数学定义”以及拓扑知识体系中的位置。
summary_cn: 本节围绕“拓扑”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“若干基础数学定义”以及拓扑知识体系中的位置。
summary_en: Within “Some Fundamental Mathematical Definitions,” this section develops the topic's definitions, questions,
  examples, and conceptual relationships for “Topology.” It is indexed as part of Topology and connected to the source hierarchy
  and every explicit cross-reference detected in the book.
intuition: ''
objects:
- equivalent
- 等价性 classes
- homeomorphic
- 非
key_ideas: []
questions:
- 两个空间是否可连续变形为彼此？
- 怎样构造可计算的不变量？
- 局部结构如何拼成整体？
section: I.3 §6.4
book_page: 40
book_page_end: 40
pdf_page: 63
pdf_page_end: 63
author: null
status: null
status_cn: null
status_en: null
level: 4
value: 1.9200000000000002
color: '#2dd4bf'
keywords:
- 拓扑
- Topology
- I.3 §6.4
- 若干基础数学定义
- Some Fundamental Mathematical Definitions
- equivalent
- 等价性 classes
- homeomorphic
- 非
source_synopsis_en: ''
outline: []
parent: section-article-i-3-some-fundamental-mathematical-definitions-6-what-is-geometry-66d1c14
parent_article: overview-fundamental-definitions
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: 45922e07086e7610433dd13a75e38284812ec739d13319258d0adc32b3f213ad
source_character_count: 1872
content_path: cn/topology/section-article-i-3-some-fundamental-mathematical-definitions-6-4-topology-7f1a31b.md
relations:
- target: section-article-i-3-some-fundamental-mathematical-definitions-6-what-is-geometry-66d1c14
  type: belongs_to
  label: 归属
  note: “拓扑”是“什么是几何？”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: field-algebraic-topology
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“拓扑”显式引用“代数拓扑（IV.6）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 63
  count: 1
  evidence_en:
  - lem, see invariants [I.4 §2.2], algebraic topology [IV.6], and differential topology [IV.7].
- target: field-differential-topology
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“拓扑”显式引用“微分拓扑（IV.7）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 63
  count: 1
  evidence_en:
  - lem, see invariants [I.4 §2.2], algebraic topology [IV.6], and differential topology [IV.7].
- target: section-article-i-4-the-general-goals-of-mathematical-research-2-2-equivalence-nonequivalence-and-invariants-eb8f0ae
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“拓扑”显式引用“Equivalence, Nonequivalence, and Invariants（I.4 §2.2）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 63
  count: 1
  evidence_en:
  - into a rigorous argument. For more on this kind of problem, see invariants [I.4 §2.2], algebraic topology [IV.6], and
    differential topology [IV.7].
- target: section-core-axiom-2-3-relations-a58f68b
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“拓扑”显式引用“Relations（I.2 §2.3）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 63
  count: 1
  evidence_en:
  - precise using the notion of equivalence relations [I.2 §2.3]. Indeed, let G be a group of transformations of R n . We
    might think of an n -dimensional “shape” as
math_content_version: 0.5.0
source_catalog_id: section-article-i-3-some-fundamental-mathematical-definitions-6-4-topology-7f1a31b
definition_count: 3
theory_statement_count: 0
formula_count: 0
concept_marker_count: 4
expanded_reference_count: 4
formula_confidence: {}
---

# 拓扑

> English: **Topology**

## 概览

本节围绕“拓扑”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“若干基础数学定义”以及拓扑知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**拓扑**
- 原书位置：**I.3 §6.4**
- 书中页码：**40**
- PDF 页码：**63**
- 所属文章：**若干基础数学定义** / Some Fundamental Mathematical Definitions

## 核心问题

- 两个空间是否可连续变形为彼此？
- 怎样构造可计算的不变量？
- 局部结构如何拼成整体？

## 直接联系

- **归属** → **什么是几何？**：“拓扑”是“什么是几何？”之下的原文章节节点。
- **书内交叉引用** → **代数拓扑**：原书在“拓扑”中显式指向“代数拓扑”（聚合 1 次）。
- **书内交叉引用** → **微分拓扑**：原书在“拓扑”中显式指向“微分拓扑”（聚合 1 次）。
- **书内交叉引用** → **等价、不等价与不变量**：原书在“拓扑”中显式指向“等价、不等价与不变量”（聚合 1 次）。
- **书内交叉引用** → **关系**：原书在“拓扑”中显式指向“关系”（聚合 1 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# 拓扑：完整数学理论卡

> English: **Topology**

## 来源与覆盖

- **原书位置:** I.3 §6.4
- **数学分支:** topology
- **定义陈述:** 3
- **理论陈述:** 0
- **公式:** 0
- **概念标记:** 4
- **显式引用:** 4

## 严谨定义与定义性陈述

### D1. equivalent

- **英文术语:** equivalent
- **证据位置:** PDF p.63; confidence `medium`

**中文结构化表述：** “equivalent”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> So in that case we say that the two shapes are equivalent .

### D2. equivalent

- **英文术语:** equivalent
- **证据位置:** PDF p.63; confidence `medium`

**中文结构化表述：** equivalent 的充要条件为：they are congruent in the usual sense, whereas in two-dimensional affine geometry all parallelograms are equivalent, as are all ellipses。

**原文严谨表述：**

> For example, two shapes are equivalent in Euclidean geometry if and only if they are congruent in the usual sense, whereas in two-dimensional affine geometry all parallelograms are equivalent, as are all ellipses.

### D3. 非

- **英文术语:** not
- **证据位置:** PDF p.63; confidence `medium`

**中文结构化表述：** “非”的严格含义由下列英文陈述给出。

**原文严谨表述：**

> For example, it may seem obvious that a sphere (this means the surface of a ball rather than the solid ball) cannot be continuously deformed into a torus (the shape of the surface of a doughnut of the kind that has a hole in it), since they are fundamentally different shapes—one has a “hole” and the other does not.


## 完整公式与数学表达式

本条目未检测到可稳定转写的公式。

## 定理、命题与理论陈述

本条目未检测到显式定理性陈述。

## 数学概念清单

- **equivalent — equivalent** · PDF p.63
- **等价性 classes — equivalence classes** · PDF p.63
- **homeomorphic — homeomorphic** · PDF p.63
- **非 — not** · PDF p.63

## 展开的原书交叉引用

### R1. Relations (I.2 §2.3)

- **对应英文:** Relations
- **图谱节点:** `section-core-axiom-2-3-relations-a58f68b`
- **出现次数:** 1
- **证据 PDF 页:** 63
> 原文在 PDF 第 63 页显式引用“Relations（I.2 §2.3）”。

### R2. Equivalence, Nonequivalence, and Invariants (I.4 §2.2)

- **对应英文:** Equivalence, Nonequivalence, and Invariants
- **图谱节点:** `section-article-i-4-the-general-goals-of-mathematical-research-2-2-equivalence-nonequivalence-and-invariants-eb8f0ae`
- **出现次数:** 1
- **证据 PDF 页:** 63
> 原文在 PDF 第 63 页显式引用“Equivalence, Nonequivalence, and Invariants（I.4 §2.2）”。

### R3. 代数拓扑 (IV.6)

- **对应英文:** Algebraic Topology
- **图谱节点:** `field-algebraic-topology`
- **出现次数:** 1
- **证据 PDF 页:** 63
> 原文在 PDF 第 63 页显式引用“代数拓扑（IV.6）”。

### R4. 微分拓扑 (IV.7)

- **对应英文:** Differential Topology
- **图谱节点:** `field-differential-topology`
- **出现次数:** 1
- **证据 PDF 页:** 63
> 原文在 PDF 第 63 页显式引用“微分拓扑（IV.7）”。


## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
