---
id: concept-representations
lang: cn
name: 表示
name_other: Representations
name_cn: 表示
name_en: Representations
kind: concept
kind_label: 数学概念
branch: algebra
branch_name: 代数
summary: 把抽象群或代数的元素实现为向量空间上的线性变换。
summary_cn: 把抽象群或代数的元素实现为向量空间上的线性变换。
summary_en: Representations is presented as a central concept associated with Algebra. The knowledge card records its mathematical
  role, motivating questions, representative structure, and links to neighboring topics.
intuition: ''
objects:
- extrinsic
- ambient
- 线性表示
- 空间
- intrinsic
- atlas
- 映射
- charts
- irreducible
key_ideas: []
questions:
- 对象具有怎样的结构？
- 怎样分类对称性？
section: III.77
book_page: 279
book_page_end: 279
pdf_page: 302
pdf_page_end: 302
author: null
status: null
status_cn: null
status_en: null
level: 2
value: 3.2
color: '#f472b6'
keywords:
- 表示
- Representations
- III.77
- 代数
- Algebra
- extrinsic
- ambient
- 线性表示
- 空间
- intrinsic
- atlas
- 映射
- charts
- irreducible
source_synopsis_en: Representations is presented as a central concept associated with Algebra. The knowledge card records
  its mathematical role, motivating questions, representative structure, and links to neighboring topics.
outline: []
parent: null
parent_article: null
content_status: deep-source-theory-card
translation_quality: curated
source_kind: null
source_sha256: 7ab2739c622c475bc542cb940675be54d80c5b9d669db441efd52ab6d84eb97f
source_character_count: null
content_path: cn/algebra/concept-representations.md
relations:
- target: branch-algebra
  type: belongs_to
  label: 归属
  note: 表示在本图中主要归入代数。
  directed: true
  weight: 0.55
  hidden: true
  layer: curated
- target: section-article-i-3-some-fundamental-mathematical-definitions-2-1-groups-0aca589
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“表示”显式引用“Groups（I.3 §2.1）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 302
  count: 1
  evidence_en:
  - Representations A linear representation of a finite group [I.3 §2.1] G is a way of associating a linear map T g , from
    some vec-
- target: section-concept-lie-theory-1-lie-groups-cacc2b5
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“表示”显式引用“Lie Groups（III.48 §1）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 302
  count: 1
  evidence_en:
  - as well, and are particularly important in the case of lie groups [III.48 §1]. Since Lie groups have a differentiable
    structure, the representations of interest are
- target: concept-permutation-groups
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“表示”显式引用“置换群（III.68）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 302
  count: 1
  evidence_en:
  - in a particularly efficient way. For example, the alternating group [III.68] A 5 , which has sixty elements, is isomorphic
    to the group of rotational symmetries of
- target: field-representation-theory
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“表示”显式引用“表示论（IV.9）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 302
  count: 1
  evidence_en:
  - Representations are discussed in much greater detail in representation theory [IV.9]. See also operator algebras [IV.15
    §2].
- target: section-article-i-3-some-fundamental-mathematical-definitions-2-3-vector-spaces-106b051
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“表示”显式引用“Vector Spaces（I.3 §2.3）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 302
  count: 1
  evidence_en:
  - a way of associating a linear map T g , from some vector space [I.3 §2.3] V to itself, with each element g of G . Of course,
    this association must reflect the group
- target: section-field-operator-algebras-2-von-neumann-algebras-8260e56
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“表示”显式引用“冯·诺伊曼代数（IV.15 §2）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 302
  count: 1
  evidence_en:
  - in representation theory [IV.9]. See also operator algebras [IV.15 §2].
math_content_version: 0.5.0
source_catalog_id: concept-representations
definition_count: 0
theory_statement_count: 1
formula_count: 0
concept_marker_count: 9
expanded_reference_count: 6
formula_confidence: {}
---

# 表示

> English: **Representations**

## 概览

把抽象群或代数的元素实现为向量空间上的线性变换。

## 知识地图坐标

- 类型：**数学概念**
- 分支：**代数**
- 原书位置：**III.77**
- 书中页码：**279**
- PDF 页码：**302**

## 核心问题

- 对象具有怎样的结构？
- 怎样分类对称性？

## 直接联系

- **归属** → **代数**：表示在本图中主要归入代数。
- **书内交叉引用** → **群**：原书在“表示”中显式指向“群”（聚合 1 次）。
- **书内交叉引用** → **李群**：原书在“表示”中显式指向“李群”（聚合 1 次）。
- **书内交叉引用** → **置换群**：原书在“表示”中显式指向“置换群”（聚合 1 次）。
- **书内交叉引用** → **表示论**：原书在“表示”中显式指向“表示论”（聚合 1 次）。
- **书内交叉引用** → **向量空间**：原书在“表示”中显式指向“向量空间”（聚合 1 次）。
- **书内交叉引用** → **冯·诺伊曼代数**：原书在“表示”中显式指向“冯·诺伊曼代数”（聚合 1 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# 表示：完整数学理论卡

> English: **Representations**

## 来源与覆盖

- **原书位置:** III.77
- **数学分支:** algebra
- **定义陈述:** 0
- **理论陈述:** 1
- **公式:** 0
- **概念标记:** 9
- **显式引用:** 6

## 严谨定义与定义性陈述

本条目未检测到显式定义句；请结合下方理论陈述与公式阅读。

## 完整公式与数学表达式

本条目未检测到可稳定转写的公式。

## 定理、命题与理论陈述

### T1. 公式性陈述 · PDF p.302 · `medium`

**中文导读：** 这是“表示”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Of course, this association must reflect the group structure of G , so T g T h should equal T gh , and if e is the identity of G , then T e should be the identity map on V .


## 数学概念清单

- **extrinsic — extrinsic** · PDF p.302
- **ambient — ambient** · PDF p.302
- **线性表示 — linear representation** · PDF p.302
- **空间 — space** · PDF p.302
- **intrinsic — intrinsic** · PDF p.302
- **atlas — atlas** · PDF p.302
- **映射 — maps** · PDF p.302
- **charts — charts** · PDF p.302
- **irreducible — irreducible** · PDF p.302

## 展开的原书交叉引用

### R1. Groups (I.3 §2.1)

- **对应英文:** Groups
- **图谱节点:** `section-article-i-3-some-fundamental-mathematical-definitions-2-1-groups-0aca589`
- **出现次数:** 1
- **证据 PDF 页:** 302
> 原文在 PDF 第 302 页显式引用“Groups（I.3 §2.1）”。

### R2. Vector Spaces (I.3 §2.3)

- **对应英文:** Vector Spaces
- **图谱节点:** `section-article-i-3-some-fundamental-mathematical-definitions-2-3-vector-spaces-106b051`
- **出现次数:** 1
- **证据 PDF 页:** 302
> 原文在 PDF 第 302 页显式引用“Vector Spaces（I.3 §2.3）”。

### R3. Lie Groups (III.48 §1)

- **对应英文:** Lie Groups
- **图谱节点:** `section-concept-lie-theory-1-lie-groups-cacc2b5`
- **出现次数:** 1
- **证据 PDF 页:** 302
> 原文在 PDF 第 302 页显式引用“Lie Groups（III.48 §1）”。

### R4. 置换群 (III.68)

- **对应英文:** Permutation Groups
- **图谱节点:** `concept-permutation-groups`
- **出现次数:** 1
- **证据 PDF 页:** 302
> 原文在 PDF 第 302 页显式引用“置换群（III.68）”。

### R5. 冯·诺伊曼代数 (IV.15 §2)

- **对应英文:** Von Neumann Algebras
- **图谱节点:** `section-field-operator-algebras-2-von-neumann-algebras-8260e56`
- **出现次数:** 1
- **证据 PDF 页:** 302
> 原文在 PDF 第 302 页显式引用“冯·诺伊曼代数（IV.15 §2）”。

### R6. 表示论 (IV.9)

- **对应英文:** Representation Theory
- **图谱节点:** `field-representation-theory`
- **出现次数:** 1
- **证据 PDF 页:** 302
> 原文在 PDF 第 302 页显式引用“表示论（IV.9）”。


## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
