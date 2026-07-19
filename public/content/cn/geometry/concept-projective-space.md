---
id: concept-projective-space
lang: cn
name: 射影空间
name_other: Projective Space
name_cn: 射影空间
name_en: Projective Space
kind: concept
kind_label: 数学概念
branch: geometry
branch_name: 几何
summary: 把同一直线方向上的非零向量视为同一点，并自然加入无穷远点。
summary_cn: 把同一直线方向上的非零向量视为同一点，并自然加入无穷远点。
summary_en: Projective Space is presented as a central concept associated with Geometry. The knowledge card records its mathematical
  role, motivating questions, representative structure, and links to neighboring topics.
intuition: ''
objects:
- real 射影 plane
- homogeneous coordinates
- 射影 plane中的third 定义，直线
key_ideas: []
questions:
- 空间局部与整体怎样连接？
- 曲率如何控制形状？
section: III.72
book_page: 267
book_page_end: 267
pdf_page: 290
pdf_page_end: 290
author: null
status: null
status_cn: null
status_en: null
level: 2
value: 3.2
color: '#38bdf8'
keywords:
- 射影空间
- Projective Space
- III.72
- 几何
- Geometry
- real 射影 plane
- homogeneous coordinates
- 射影 plane中的third 定义，直线
source_synopsis_en: Projective Space is presented as a central concept associated with Geometry. The knowledge card records
  its mathematical role, motivating questions, representative structure, and links to neighboring topics.
outline: []
parent: null
parent_article: null
content_status: deep-source-theory-card
translation_quality: curated
source_kind: null
source_sha256: 72d3628dec5d034c59e1335332d09f23a14fd2b92283fa5dd7fb61c2b89f50aa
source_character_count: null
content_path: cn/geometry/concept-projective-space.md
relations:
- target: branch-geometry
  type: belongs_to
  label: 归属
  note: 射影空间在本图中主要归入几何。
  directed: true
  weight: 0.55
  hidden: true
  layer: curated
- target: concept-compactness
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“射影空间”显式引用“紧致性与紧化（III.9）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 290
  count: 1
  evidence_en:
  - defines the projective plane as a compactification [III.9] of the Euclidean plane. Taking the third definition, a line
    in the projective
- target: section-article-i-3-some-fundamental-mathematical-definitions-6-7-projective-geometry-137b1a2
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“射影空间”显式引用“Projective Geometry（I.3 §6.7）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 290
  count: 1
  evidence_en:
  - See some fundamental mathematical definitions [I.3 §6.7] for more details about projective geometry. III.73
- target: section-article-i-3-some-fundamental-mathematical-definitions-3-3-quotients-95f999b
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“射影空间”显式引用“Quotients（I.3 §3.3）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 290
  count: 1
  evidence_en:
  - the unit sphere to be equivalent and to take the quotient [I.3 §3.3] of the unit sphere by this equivalence relation [I.2
    §2.3]. A fourth way to define the projec-
- target: section-core-axiom-2-3-relations-a58f68b
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“射影空间”显式引用“Relations（I.2 §2.3）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 290
  count: 1
  evidence_en:
  - tient [I.3 §3.3] of the unit sphere by this equivalence relation [I.2 §2.3]. A fourth way to define the projective plane
    is to start with the usual Euclidean plane and
math_content_version: 0.5.0
source_catalog_id: concept-projective-space
definition_count: 1
theory_statement_count: 0
formula_count: 1
concept_marker_count: 3
expanded_reference_count: 4
formula_confidence:
  medium: 1
---

# 射影空间

> English: **Projective Space**

## 概览

把同一直线方向上的非零向量视为同一点，并自然加入无穷远点。

## 知识地图坐标

- 类型：**数学概念**
- 分支：**几何**
- 原书位置：**III.72**
- 书中页码：**267**
- PDF 页码：**290**

## 核心问题

- 空间局部与整体怎样连接？
- 曲率如何控制形状？

## 直接联系

- **归属** → **几何**：射影空间在本图中主要归入几何。
- **书内交叉引用** → **紧致性与紧化**：原书在“射影空间”中显式指向“紧致性与紧化”（聚合 1 次）。
- **书内交叉引用** → **射影几何**：原书在“射影空间”中显式指向“射影几何”（聚合 1 次）。
- **书内交叉引用** → **商**：原书在“射影空间”中显式指向“商”（聚合 1 次）。
- **书内交叉引用** → **关系**：原书在“射影空间”中显式指向“关系”（聚合 1 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# 射影空间：完整数学理论卡

> English: **Projective Space**

## 来源与覆盖

- **原书位置:** III.72
- **数学分支:** geometry
- **定义陈述:** 1
- **理论陈述:** 0
- **公式:** 1
- **概念标记:** 3
- **显式引用:** 4

## 严谨定义与定义性陈述

### D1. 射影 plane中的third 定义，直线

- **英文术语:** third definition, a line in the projective plane
- **证据位置:** PDF p.290; confidence `high`

**中文结构化表述：** “射影 plane中的third 定义，直线”按英文陈述中的等式、集合或公理条件定义。

**原文严谨表述：**

> Taking the third definition, a line in the projective plane is defined to be a great circle with its opposite points identified.


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. mathematical-expression · PDF p.290 · `medium`

$$
(x, y, z) \text{and} (\lambda x, \lambda y, \lambda z)
$$

- **原始转写:** `(x, y, z) and (λx, λy, λz)`
- **英文上下文:** y, and z are equal to 0, with the convention that if λ is Here are two theorems about quadratic forms. Quadratic Forms Ben Green
- **转写说明:** fragment, residual prose, or long multi-line expression


## 定理、命题与理论陈述

本条目未检测到显式定理性陈述。

## 数学概念清单

- **real 射影 plane — real projective plane** · PDF p.290
- **homogeneous coordinates — homogeneous coordinates** · PDF p.290
- **射影 plane中的third 定义，直线 — third definition, a line in the projective plane** · PDF p.290

## 展开的原书交叉引用

### R1. Relations (I.2 §2.3)

- **对应英文:** Relations
- **图谱节点:** `section-core-axiom-2-3-relations-a58f68b`
- **出现次数:** 1
- **证据 PDF 页:** 290
> 原文在 PDF 第 290 页显式引用“Relations（I.2 §2.3）”。

### R2. Quotients (I.3 §3.3)

- **对应英文:** Quotients
- **图谱节点:** `section-article-i-3-some-fundamental-mathematical-definitions-3-3-quotients-95f999b`
- **出现次数:** 1
- **证据 PDF 页:** 290
> 原文在 PDF 第 290 页显式引用“Quotients（I.3 §3.3）”。

### R3. Projective Geometry (I.3 §6.7)

- **对应英文:** Projective Geometry
- **图谱节点:** `section-article-i-3-some-fundamental-mathematical-definitions-6-7-projective-geometry-137b1a2`
- **出现次数:** 1
- **证据 PDF 页:** 290
> 原文在 PDF 第 290 页显式引用“Projective Geometry（I.3 §6.7）”。

### R4. 紧致性与紧化 (III.9)

- **对应英文:** Compactness and Compactification
- **图谱节点:** `concept-compactness`
- **出现次数:** 1
- **证据 PDF 页:** 290
> 原文在 PDF 第 290 页显式引用“紧致性与紧化（III.9）”。


## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
