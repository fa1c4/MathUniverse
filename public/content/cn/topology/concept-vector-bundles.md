---
id: concept-vector-bundles
lang: cn
name: 向量丛
name_other: Vector Bundles
name_cn: 向量丛
name_en: Vector Bundles
kind: concept
kind_label: 数学概念
branch: topology
branch_name: 拓扑
summary: 在空间每一点附着一个向量空间，并局部像直积但整体可能扭曲。
summary_cn: 在空间每一点附着一个向量空间，并局部像直积但整体可能扭曲。
summary_en: Vector Bundles is presented as a central concept associated with Topology. The knowledge card records its mathematical
  role, motivating questions, representative structure, and links to neighboring topics.
intuition: ''
objects:
- 局部 triviality
- trivial bundle
key_ideas: []
questions:
- 两个空间是否可连续变形为彼此？
- 怎样构造可计算的不变量？
section: III.96
book_page: 313
book_page_end: 313
pdf_page: 336
pdf_page_end: 336
author: null
status: null
status_cn: null
status_en: null
level: 2
value: 3.2
color: '#2dd4bf'
keywords:
- 向量丛
- Vector Bundles
- III.96
- 拓扑
- Topology
- 局部 triviality
- trivial bundle
source_synopsis_en: Vector Bundles is presented as a central concept associated with Topology. The knowledge card records
  its mathematical role, motivating questions, representative structure, and links to neighboring topics.
outline: []
parent: null
parent_article: null
content_status: deep-source-theory-card
translation_quality: curated
source_kind: null
source_sha256: f69d81085511714b776b047a83dab4ee414876f20169086c61289de4fd6056e1
source_character_count: null
content_path: cn/topology/concept-vector-bundles.md
relations:
- target: branch-topology
  type: belongs_to
  label: 归属
  note: 向量丛在本图中主要归入拓扑。
  directed: true
  weight: 0.55
  hidden: true
  layer: curated
- target: concept-topological-spaces
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“向量丛”显式引用“拓扑空间（III.90）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 336
  count: 1
  evidence_en:
  - Let X be a topological space [III.90]. A vector bundle over X is, roughly speaking, a way of associating a
- target: section-field-algebraic-topology-5-vector-bundles-and-characteristic-classes-fb52129
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“向量丛”显式引用“Vector Bundles and Characteristic Classes（IV.6 §5）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 336
  count: 1
  evidence_en:
  - bundles. For this reason, vector bundles are central to algebraic topology. See algebraic topology [IV.6 §5] for more
    details.
math_content_version: 0.5.0
source_catalog_id: concept-vector-bundles
definition_count: 2
theory_statement_count: 0
formula_count: 0
concept_marker_count: 2
expanded_reference_count: 2
formula_confidence: {}
---

# 向量丛

> English: **Vector Bundles**

## 概览

在空间每一点附着一个向量空间，并局部像直积但整体可能扭曲。

## 知识地图坐标

- 类型：**数学概念**
- 分支：**拓扑**
- 原书位置：**III.96**
- 书中页码：**313**
- PDF 页码：**336**

## 核心问题

- 两个空间是否可连续变形为彼此？
- 怎样构造可计算的不变量？

## 直接联系

- **归属** → **拓扑**：向量丛在本图中主要归入拓扑。
- **书内交叉引用** → **拓扑空间**：原书在“向量丛”中显式指向“拓扑空间”（聚合 1 次）。
- **书内交叉引用** → **向量丛与特征类**：原书在“向量丛”中显式指向“向量丛与特征类”（聚合 1 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# 向量丛：完整数学理论卡

> English: **Vector Bundles**

## 来源与覆盖

- **原书位置:** III.96
- **数学分支:** topology
- **定义陈述:** 2
- **理论陈述:** 0
- **公式:** 0
- **概念标记:** 2
- **显式引用:** 2

## 严谨定义与定义性陈述

### D1. 局部 triviality

- **英文术语:** local triviality
- **证据位置:** PDF p.336; confidence `high`

**中文结构化表述：** 原文将该对象命名为“局部 triviality”；严格条件见英文陈述。

**原文严谨表述：**

> Moreover, for every sufficiently small region U of X , the inverse image of U is homeomorphic to R n × U (this property is called local triviality ).

### D2. trivial bundle

- **英文术语:** the trivial bundle
- **证据位置:** PDF p.336; confidence `high`

**中文结构化表述：** 原文将该对象命名为“trivial bundle”；严格条件见英文陈述。

**原文严谨表述：**

> The most obvious vector bundle of rank n over X is the space R n × X with the map p(v, x) = x ; this is called the trivial bundle .


## 完整公式与数学表达式

本条目未检测到可稳定转写的公式。

## 定理、命题与理论陈述

本条目未检测到显式定理性陈述。

## 数学概念清单

- **局部 triviality — local triviality** · PDF p.336
- **trivial bundle — the trivial bundle** · PDF p.336

## 展开的原书交叉引用

### R1. 拓扑空间 (III.90)

- **对应英文:** Topological Spaces
- **图谱节点:** `concept-topological-spaces`
- **出现次数:** 1
- **证据 PDF 页:** 336
> 原文在 PDF 第 336 页显式引用“拓扑空间（III.90）”。

### R2. Vector Bundles and Characteristic Classes (IV.6 §5)

- **对应英文:** Vector Bundles and Characteristic Classes
- **图谱节点:** `section-field-algebraic-topology-5-vector-bundles-and-characteristic-classes-fb52129`
- **出现次数:** 1
- **证据 PDF 页:** 336
> 原文在 PDF 第 336 页显式引用“Vector Bundles and Characteristic Classes（IV.6 §5）”。


## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
