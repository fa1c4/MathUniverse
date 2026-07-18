---
id: concept-orbifolds
lang: cn
name: 轨形
name_other: Orbifolds
name_cn: 轨形
name_en: Orbifolds
kind: concept
kind_label: 数学概念
branch: geometry
branch_name: 几何
summary: 局部像欧氏空间除以有限群作用的广义流形，允许有限商奇点。
summary_cn: 局部像欧氏空间除以有限群作用的广义流形，允许有限商奇点。
summary_en: Orbifolds is presented as a central concept associated with Geometry. The knowledge card records its mathematical
  role, motivating questions, representative structure, and links to neighboring topics.
intuition: ''
objects:
- orbifold
key_ideas: []
questions:
- 空间局部与整体怎样连接？
- 曲率如何控制形状？
section: III.65
book_page: 257
book_page_end: 258
pdf_page: 280
pdf_page_end: 281
author: null
status: null
status_cn: null
status_en: null
level: 2
value: 3.2
color: '#38bdf8'
keywords:
- 轨形
- Orbifolds
- III.65
- 几何
- Geometry
- orbifold
source_synopsis_en: Orbifolds is presented as a central concept associated with Geometry. The knowledge card records its mathematical
  role, motivating questions, representative structure, and links to neighboring topics.
outline: []
parent: null
parent_article: null
content_status: deep-source-theory-card
translation_quality: curated
source_kind: null
source_sha256: b9d07ef52913786a9745bb399a4c57bf91eca3d7a503eeedadef79d47dd85059
source_character_count: null
content_path: cn/geometry/concept-orbifolds.md
relations:
- target: branch-geometry
  type: belongs_to
  label: 归属
  note: 轨形在本图中主要归入几何。
  directed: true
  weight: 0.55
  hidden: true
  layer: curated
- target: section-article-i-3-some-fundamental-mathematical-definitions-6-9-manifolds-and-differential-geometry-43c7fd5
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“轨形”显式引用“Manifolds and Differential Geometry（I.3 §6.9）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 281
  count: 1
  evidence_en:
  - '[I.3 §6.9]. For instance, if the group consists of all translations by an integer vector, then two points (x, y) and'
- target: section-field-mirror-symmetry-7-orbifolds-and-nongeometric-phases-5ff1f05
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“轨形”显式引用“Orbifolds and Nongeometric Phases（IV.16 §7）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 281
  count: 1
  evidence_en:
  - braic geometry [IV.4 §7] and also mirror symmetry [IV.16 §7].
- target: section-article-i-3-some-fundamental-mathematical-definitions-3-3-quotients-95f999b
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“轨形”显式引用“Quotients（I.3 §3.3）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 280
  count: 1
  evidence_en:
  - If you take a quotient [I.3 §3.3] of the plane R 2 by a group of symmetries, then you may obtain a manifold
- target: section-field-algebraic-geometry-7-varieties-schemes-orbifolds-and-stacks-004e613
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“轨形”显式引用“Varieties, Schemes, Orbifolds, and Stacks（IV.4 §7）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 281
  count: 1
  evidence_en:
  - and can therefore have a few singularities. See algebraic geometry [IV.4 §7] and also mirror symmetry [IV.16 §7].
math_content_version: 0.5.0
source_catalog_id: concept-orbifolds
definition_count: 1
theory_statement_count: 0
formula_count: 0
concept_marker_count: 1
expanded_reference_count: 4
formula_confidence: {}
---

# 轨形

> English: **Orbifolds**

## 概览

局部像欧氏空间除以有限群作用的广义流形，允许有限商奇点。

## 知识地图坐标

- 类型：**数学概念**
- 分支：**几何**
- 原书位置：**III.65**
- 书中页码：**257**
- PDF 页码：**280**

## 核心问题

- 空间局部与整体怎样连接？
- 曲率如何控制形状？

## 直接联系

- **归属** → **几何**：轨形在本图中主要归入几何。
- **书内交叉引用** → **流形与微分几何**：原书在“轨形”中显式指向“流形与微分几何”（聚合 1 次）。
- **书内交叉引用** → **轨形与非几何相**：原书在“轨形”中显式指向“轨形与非几何相”（聚合 1 次）。
- **书内交叉引用** → **商**：原书在“轨形”中显式指向“商”（聚合 1 次）。
- **书内交叉引用** → **簇、概形、轨形与栈**：原书在“轨形”中显式指向“簇、概形、轨形与栈”（聚合 1 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# 轨形：完整数学理论卡

> English: **Orbifolds**

## 来源与覆盖

- **原书位置:** III.65
- **数学分支:** geometry
- **定义陈述:** 1
- **理论陈述:** 0
- **公式:** 0
- **概念标记:** 1
- **显式引用:** 4

## 严谨定义与定义性陈述

### D1. Definition 1

- **英文术语:** Definition 1
- **证据位置:** PDF p.280-281; confidence `high`

**中文结构化表述：** 的充要条件为：z - x and w - y are both integers, and the quotient space is a torus。

**原文严谨表述：**

> For instance, if the group consists of all translations by an integer vector, then two points (x, y) and (z, w) are equivalent if and only if z - x and w - y are both integers, and the quotient space is a torus.


## 完整公式与数学表达式

本条目未检测到可稳定转写的公式。

## 定理、命题与理论陈述

本条目未检测到显式定理性陈述。

## 数学概念清单

- **orbifold — orbifold** · PDF p.281

## 展开的原书交叉引用

### R1. Quotients (I.3 §3.3)

- **对应英文:** Quotients
- **图谱节点:** `section-article-i-3-some-fundamental-mathematical-definitions-3-3-quotients-95f999b`
- **出现次数:** 1
- **证据 PDF 页:** 280
> 原文在 PDF 第 280 页显式引用“Quotients（I.3 §3.3）”。

### R2. Manifolds and Differential Geometry (I.3 §6.9)

- **对应英文:** Manifolds and Differential Geometry
- **图谱节点:** `section-article-i-3-some-fundamental-mathematical-definitions-6-9-manifolds-and-differential-geometry-43c7fd5`
- **出现次数:** 1
- **证据 PDF 页:** 281
> 原文在 PDF 第 281 页显式引用“Manifolds and Differential Geometry（I.3 §6.9）”。

### R3. Orbifolds and Nongeometric Phases (IV.16 §7)

- **对应英文:** Orbifolds and Nongeometric Phases
- **图谱节点:** `section-field-mirror-symmetry-7-orbifolds-and-nongeometric-phases-5ff1f05`
- **出现次数:** 1
- **证据 PDF 页:** 281
> 原文在 PDF 第 281 页显式引用“Orbifolds and Nongeometric Phases（IV.16 §7）”。

### R4. Varieties, Schemes, Orbifolds, and Stacks (IV.4 §7)

- **对应英文:** Varieties, Schemes, Orbifolds, and Stacks
- **图谱节点:** `section-field-algebraic-geometry-7-varieties-schemes-orbifolds-and-stacks-004e613`
- **出现次数:** 1
- **证据 PDF 页:** 281
> 原文在 PDF 第 281 页显式引用“Varieties, Schemes, Orbifolds, and Stacks（IV.4 §7）”。


## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
