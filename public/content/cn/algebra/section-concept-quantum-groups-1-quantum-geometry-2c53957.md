---
id: section-concept-quantum-groups-1-quantum-geometry-2c53957
lang: cn
name: 量子几何
name_other: Quantum Geometry
name_cn: 量子几何
name_en: Quantum Geometry
kind: section
kind_label: 原文章节
branch: algebra
branch_name: 代数
summary: 本节围绕“量子几何”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“量子群”以及代数知识体系中的位置。
summary_cn: 本节围绕“量子几何”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“量子群”以及代数知识体系中的位置。
summary_en: Within “Quantum Groups,” this section develops the topic's definitions, questions, examples, and conceptual relationships
  for “Quantum Geometry.” It is indexed as part of Algebra and connected to the source hierarchy and every explicit cross-reference
  detected in the book.
intuition: ''
objects: []
key_ideas: []
questions:
- 对象具有怎样的结构？
- 怎样分类对称性？
- 不同结构何时同构？
section: III.75 §1
book_page: 272
book_page_end: 273
pdf_page: 295
pdf_page_end: 296
author: Shahn Majid
status: null
status_cn: null
status_en: null
level: 3
value: 2.45
color: '#f472b6'
keywords:
- 量子几何
- Quantum Geometry
- III.75 §1
- 量子群
- Quantum Groups
source_synopsis_en: ''
outline: []
parent: concept-quantum-groups
parent_article: concept-quantum-groups
content_status: structural-paraphrase
translation_quality: curated
source_kind: section
source_sha256: 3e145721dd5ad459e34800f6b5c21de9ee7730e5a7bc5b629ed0809ab5cc28a0
source_character_count: 8312
content_path: cn/algebra/section-concept-quantum-groups-1-quantum-geometry-2c53957.md
relations:
- target: concept-quantum-groups
  type: belongs_to
  label: 归属
  note: “量子几何”是“量子群”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: section-field-arithmetic-geometry-3-2-coordinate-rings-8d197d3
  type: cross_reference
  label: 书内交叉引用
  note: 原书在“量子几何”中显式指向“坐标环”（聚合 1 次）。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 295
  count: 1
- target: concept-curvature
  type: cross_reference
  label: 书内交叉引用
  note: 原书在“量子几何”中显式指向“曲率”（聚合 1 次）。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 296
  count: 1
- target: concept-differential-forms
  type: cross_reference
  label: 书内交叉引用
  note: 原书在“量子几何”中显式指向“微分形式与积分”（聚合 1 次）。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 296
  count: 1
- target: concept-duality
  type: cross_reference
  label: 书内交叉引用
  note: 原书在“量子几何”中显式指向“对偶性”（聚合 1 次）。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 295
  count: 1
- target: section-field-algebraic-topology-4-homology-groups-and-the-cohomology-ring-66693a7
  type: cross_reference
  label: 书内交叉引用
  note: 原书在“量子几何”中显式指向“同调群与上同调环”（聚合 1 次）。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 296
  count: 1
- target: section-concept-rings-ideals-modules-2-ideals-df68032
  type: cross_reference
  label: 书内交叉引用
  note: 原书在“量子几何”中显式指向“理想”（聚合 1 次）。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 295
  count: 1
- target: section-concept-lie-theory-1-lie-groups-cacc2b5
  type: cross_reference
  label: 书内交叉引用
  note: 原书在“量子几何”中显式指向“李群”（聚合 1 次）。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 295
  count: 1
- target: section-field-operator-algebras-5-noncommutative-geometry-65f1726
  type: cross_reference
  label: 书内交叉引用
  note: 原书在“量子几何”中显式指向“非交换几何”（聚合 1 次）。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 295
  count: 1
- target: section-article-i-3-some-fundamental-mathematical-definitions-3-3-quotients-95f999b
  type: cross_reference
  label: 书内交叉引用
  note: 原书在“量子几何”中显式指向“商”（聚合 1 次）。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 295
  count: 1
- target: concept-tensor-products
  type: cross_reference
  label: 书内交叉引用
  note: 原书在“量子几何”中显式指向“张量积”（聚合 1 次）。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 295
  count: 1
- target: concept-varieties
  type: cross_reference
  label: 书内交叉引用
  note: 原书在“量子几何”中显式指向“代数簇”（聚合 1 次）。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 295
  count: 1
---

# 量子几何

> English: **Quantum Geometry**

## 概览

本节围绕“量子几何”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“量子群”以及代数知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**代数**
- 原书位置：**III.75 §1**
- 书中页码：**272**
- PDF 页码：**295**
- 作者：**Shahn Majid**
- 所属文章：**量子群** / Quantum Groups

## 核心问题

- 对象具有怎样的结构？
- 怎样分类对称性？
- 不同结构何时同构？

## 直接联系

- **归属** → **量子群**：“量子几何”是“量子群”之下的原文章节节点。
- **书内交叉引用** → **坐标环**：原书在“量子几何”中显式指向“坐标环”（聚合 1 次）。
- **书内交叉引用** → **曲率**：原书在“量子几何”中显式指向“曲率”（聚合 1 次）。
- **书内交叉引用** → **微分形式与积分**：原书在“量子几何”中显式指向“微分形式与积分”（聚合 1 次）。
- **书内交叉引用** → **对偶性**：原书在“量子几何”中显式指向“对偶性”（聚合 1 次）。
- **书内交叉引用** → **同调群与上同调环**：原书在“量子几何”中显式指向“同调群与上同调环”（聚合 1 次）。
- **书内交叉引用** → **理想**：原书在“量子几何”中显式指向“理想”（聚合 1 次）。
- **书内交叉引用** → **李群**：原书在“量子几何”中显式指向“李群”（聚合 1 次）。
- **书内交叉引用** → **非交换几何**：原书在“量子几何”中显式指向“非交换几何”（聚合 1 次）。
- **书内交叉引用** → **商**：原书在“量子几何”中显式指向“商”（聚合 1 次）。
- **书内交叉引用** → **张量积**：原书在“量子几何”中显式指向“张量积”（聚合 1 次）。
- **书内交叉引用** → **代数簇**：原书在“量子几何”中显式指向“代数簇”（聚合 1 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。
