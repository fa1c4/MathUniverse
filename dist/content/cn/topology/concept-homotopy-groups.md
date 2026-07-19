---
id: concept-homotopy-groups
lang: cn
name: 同伦群
name_other: Homotopy Groups
name_cn: 同伦群
name_en: Homotopy Groups
kind: concept
kind_label: 数学概念
branch: topology
branch_name: 拓扑
summary: 用球面到空间的连续映射分类高维洞，通常比同调更精细。
summary_cn: 用球面到空间的连续映射分类高维洞，通常比同调更精细。
summary_en: Homotopy Groups is presented as a central concept associated with Topology. The knowledge card records its mathematical
  role, motivating questions, representative structure, and links to neighboring topics.
intuition: ''
objects:
- loop
- base 点
- homotopic
- ideal classes
key_ideas: []
questions:
- 两个空间是否可连续变形为彼此？
- 怎样构造可计算的不变量？
section: III.39
book_page: 221
book_page_end: 221
pdf_page: 244
pdf_page_end: 244
author: null
status: null
status_cn: null
status_en: null
level: 2
value: 3.2
color: '#2dd4bf'
keywords:
- 同伦群
- Homotopy Groups
- III.39
- 拓扑
- Topology
- loop
- base 点
- homotopic
- ideal classes
source_synopsis_en: Homotopy Groups is presented as a central concept associated with Topology. The knowledge card records
  its mathematical role, motivating questions, representative structure, and links to neighboring topics.
outline: []
parent: null
parent_article: null
content_status: deep-source-theory-card
translation_quality: curated
source_kind: null
source_sha256: ae1f63b3fba1ef736e089ad38a0efc6a3a72e97943beb12efee572c1182b7a3c
source_character_count: null
content_path: cn/topology/concept-homotopy-groups.md
relations:
- target: branch-topology
  type: belongs_to
  label: 归属
  note: 同伦群在本图中主要归入拓扑。
  directed: true
  weight: 0.55
  hidden: true
  layer: curated
- target: section-field-algebraic-topology-2-homotopy-groups-5b70090
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“同伦群”显式引用“同伦群（IV.6 §2）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 244
  count: 1
  evidence_en:
  - groups, which are described in algebraic topology [IV.6 §§2, 3]. III.40
- target: section-core-axiom-2-3-relations-a58f68b
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“同伦群”显式引用“Relations（I.2 §2.3）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 244
  count: 1
  evidence_en:
  - they go around the origin the same number of times. Homotopy is an equivalence relation [I.2 §2.3], and the equivalence
    classes of paths with base point x
- target: section-field-geometric-group-theory-7-topological-group-theory-3c389ff
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“同伦群”显式引用“Topological Group Theory（IV.10 §7）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 244
  count: 1
  evidence_en:
  - very important invariant (see for instance geometric and combinatorial group theory [IV.10 §7]); it is the first in a
    sequence of higher-dimensional homotopy
- target: concept-topological-spaces
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“同伦群”显式引用“拓扑空间（III.90）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 244
  count: 1
  evidence_en:
  - If X is a topological space [III.90], then a loop in X is a path that begins and ends at the same point; or, more
math_content_version: 0.5.0
source_catalog_id: concept-homotopy-groups
definition_count: 3
theory_statement_count: 0
formula_count: 2
concept_marker_count: 4
expanded_reference_count: 4
formula_confidence:
  high: 2
---

# 同伦群

> English: **Homotopy Groups**

## 概览

用球面到空间的连续映射分类高维洞，通常比同调更精细。

## 知识地图坐标

- 类型：**数学概念**
- 分支：**拓扑**
- 原书位置：**III.39**
- 书中页码：**221**
- PDF 页码：**244**

## 核心问题

- 两个空间是否可连续变形为彼此？
- 怎样构造可计算的不变量？

## 直接联系

- **归属** → **拓扑**：同伦群在本图中主要归入拓扑。
- **书内交叉引用** → **同伦群**：原书在“同伦群”中显式指向“同伦群”（聚合 1 次）。
- **书内交叉引用** → **关系**：原书在“同伦群”中显式指向“关系”（聚合 1 次）。
- **书内交叉引用** → **拓扑群论**：原书在“同伦群”中显式指向“拓扑群论”（聚合 1 次）。
- **书内交叉引用** → **拓扑空间**：原书在“同伦群”中显式指向“拓扑空间”（聚合 1 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# 同伦群：完整数学理论卡

> English: **Homotopy Groups**

## 来源与覆盖

- **原书位置:** III.39
- **数学分支:** topology
- **定义陈述:** 3
- **理论陈述:** 0
- **公式:** 2
- **概念标记:** 4
- **显式引用:** 4

## 严谨定义与定义性陈述

### D1. base 点

- **英文术语:** base point
- **证据位置:** PDF p.244; confidence `high`

**中文结构化表述：** 原文将该对象命名为“base 点”；严格条件见英文陈述。

**原文严谨表述：**

> The point where the path begins and ends is called the base point.

### D2. base 点

- **英文术语:** base point
- **证据位置:** PDF p.244; confidence `medium`

**中文结构化表述：** “base 点”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> If two loops have the same base point, they are called homotopic if one can be continuously deformed to the other, with all the intermediate paths living in X and beginning and ending at the given base point.

### D3. base 点

- **英文术语:** base point
- **证据位置:** PDF p.244; confidence `medium`

**中文结构化表述：** “base 点”采用英文陈述中给出的记号。

**原文严谨表述：**

> Homotopy is an equivalence relation [I.2 §2.3], and the equivalence classes of paths with base point x form the fundamental group of X, relative to x, which is denoted by π 1 (X, x).


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. mathematical-expression · PDF p.244 · `high`

$$
f : [0, 1] \to X
$$

- **原始转写:** `f : [0, 1] →X`
- **英文上下文:** formally, a continuous function f : [0, 1] →X such that
- **转写说明:** clean mathematical typography

### F2. equation-or-identity · PDF p.244 · `high`

$$
f (0) = f (1)
$$

- **原始转写:** `f (0) = f (1)`
- **英文上下文:** f (0) = f (1). The point where the path begins and ends
- **转写说明:** clean mathematical typography


## 定理、命题与理论陈述

本条目未检测到显式定理性陈述。

## 数学概念清单

- **loop — loop** · PDF p.244
- **base 点 — base point** · PDF p.244
- **homotopic — homotopic** · PDF p.244
- **ideal classes — ideal classes** · PDF p.244

## 展开的原书交叉引用

### R1. Relations (I.2 §2.3)

- **对应英文:** Relations
- **图谱节点:** `section-core-axiom-2-3-relations-a58f68b`
- **出现次数:** 1
- **证据 PDF 页:** 244
> 原文在 PDF 第 244 页显式引用“Relations（I.2 §2.3）”。

### R2. 拓扑空间 (III.90)

- **对应英文:** Topological Spaces
- **图谱节点:** `concept-topological-spaces`
- **出现次数:** 1
- **证据 PDF 页:** 244
> 原文在 PDF 第 244 页显式引用“拓扑空间（III.90）”。

### R3. Topological Group Theory (IV.10 §7)

- **对应英文:** Topological Group Theory
- **图谱节点:** `section-field-geometric-group-theory-7-topological-group-theory-3c389ff`
- **出现次数:** 1
- **证据 PDF 页:** 244
> 原文在 PDF 第 244 页显式引用“Topological Group Theory（IV.10 §7）”。

### R4. 同伦群 (IV.6 §2)

- **对应英文:** Homotopy Groups
- **图谱节点:** `section-field-algebraic-topology-2-homotopy-groups-5b70090`
- **出现次数:** 1
- **证据 PDF 页:** 244
> 原文在 PDF 第 244 页显式引用“同伦群（IV.6 §2）”。


## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
