---
id: concept-buildings
lang: cn
name: 建筑
name_other: Buildings
name_cn: 建筑
name_en: Buildings
kind: concept
kind_label: 数学概念
branch: geometry
branch_name: 几何
summary: 由群的子结构拼成的高度对称组合—几何空间，尤其用于研究代数群。
summary_cn: 由群的子结构拼成的高度对称组合—几何空间，尤其用于研究代数群。
summary_en: Buildings is presented as a central concept associated with Geometry. The knowledge card records its mathematical
  role, motivating questions, representative structure, and links to neighboring topics.
intuition: ''
objects:
- Mark Ronan
- 群
- Lie type
- 建筑
- 抽象 simplicial 复
- vertices
- edges
- faces
- chambers
- apartments
- spherical
- affine buildings
key_ideas: []
questions:
- 空间局部与整体怎样连接？
- 曲率如何控制形状？
section: III.5
book_page: 161
book_page_end: 163
pdf_page: 184
pdf_page_end: 186
author: Mark Ronan
status: null
status_cn: null
status_en: null
level: 2
value: 3.2
color: '#38bdf8'
keywords:
- 建筑
- Buildings
- III.5
- 几何
- Geometry
- Mark Ronan
- 群
- Lie type
- 抽象 simplicial 复
- vertices
- edges
- faces
- chambers
- apartments
- spherical
- affine buildings
source_synopsis_en: Buildings is presented as a central concept associated with Geometry. The knowledge card records its mathematical
  role, motivating questions, representative structure, and links to neighboring topics.
outline: []
parent: null
parent_article: null
content_status: deep-source-theory-card
translation_quality: curated
source_kind: null
source_sha256: 905ed4c527fd6c86b7ca30fdb82bd4e6c1ba1f73f7f7fa3c57550a1e27dc1a83
source_character_count: null
content_path: cn/geometry/concept-buildings.md
relations:
- target: branch-geometry
  type: belongs_to
  label: 归属
  note: 建筑在本图中主要归入几何。
  directed: true
  weight: 0.55
  hidden: true
  layer: curated
- target: result-finite-simple-groups
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“建筑”显式引用“有限单群分类（V.7）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 185
  count: 1
  evidence_en:
  - 'finite simple groups are of Lie type: see the classification of finite simple groups [V.7]. A geometric theory underlying
    the classical groups had been devel-'
- target: concept-determinants
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“建筑”显式引用“行列式（III.15）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 184
  count: 1
  evidence_en:
  - can be written as an n × n matrix whose determinant [III.15] is nonzero. This group and its subgroups are of great interest
    in mathematics, and can be studied “geo-
- target: concept-graphs
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“建筑”显式引用“图（III.34）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 185
  count: 1
  evidence_en:
  - can be thought of as a higher-dimensional analogue of a graph [III.34]. It consists of a collection of points called vertices
    ; as in a graph, some pairs of vertices form
- target: concept-lie-theory
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“建筑”显式引用“李理论（III.48）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 184
  count: 1
  evidence_en:
  - 'Lie groups and their classification are discussed in lie theory [III.48]: the simple Lie groups comprise the classical
    groups, which fall into one of four families,'
- target: concept-local-global-number
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“建筑”显式引用“数论中的局部与整体（III.51）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 185
  count: 1
  evidence_en:
  - such buildings arise in a natural way from groups, such as GL n (K) , where K is a p -adic field [III.51]. For such fields
    there are two buildings, one spherical and one
- target: section-article-i-3-some-fundamental-mathematical-definitions-6-7-projective-geometry-137b1a2
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“建筑”显式引用“Projective Geometry（I.3 §6.7）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 184
  count: 1
  evidence_en:
  - 'unique role and is fixed by the group, we use the projective space [I.3 §6.7] associated with V : the points of projective
    space are the one-dimensional subspaces'
math_content_version: 0.5.0
source_catalog_id: concept-buildings
definition_count: 7
theory_statement_count: 1
formula_count: 4
concept_marker_count: 12
expanded_reference_count: 6
formula_confidence:
  high: 3
  medium: 1
---

# 建筑

> English: **Buildings**

## 概览

由群的子结构拼成的高度对称组合—几何空间，尤其用于研究代数群。

## 知识地图坐标

- 类型：**数学概念**
- 分支：**几何**
- 原书位置：**III.5**
- 书中页码：**161**
- PDF 页码：**184**
- 作者：**Mark Ronan**

## 核心问题

- 空间局部与整体怎样连接？
- 曲率如何控制形状？

## 直接联系

- **归属** → **几何**：建筑在本图中主要归入几何。
- **书内交叉引用** → **有限单群分类**：原书在“建筑”中显式指向“有限单群分类”（聚合 1 次）。
- **书内交叉引用** → **行列式**：原书在“建筑”中显式指向“行列式”（聚合 1 次）。
- **书内交叉引用** → **图**：原书在“建筑”中显式指向“图”（聚合 1 次）。
- **书内交叉引用** → **李理论**：原书在“建筑”中显式指向“李理论”（聚合 1 次）。
- **书内交叉引用** → **数论中的局部与整体**：原书在“建筑”中显式指向“数论中的局部与整体”（聚合 1 次）。
- **书内交叉引用** → **射影几何**：原书在“建筑”中显式指向“射影几何”（聚合 1 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# 建筑：完整数学理论卡

> English: **Buildings**

## 来源与覆盖

- **原书位置:** III.5
- **数学分支:** geometry
- **定义陈述:** 7
- **理论陈述:** 1
- **公式:** 4
- **概念标记:** 12
- **显式引用:** 6

## 严谨定义与定义性陈述

### D1. Definition 1

- **英文术语:** Definition 1
- **证据位置:** PDF p.184-186; confidence `medium`

**中文结构化表述：** “”采用英文陈述中给出的记号。

**原文严谨表述：**

> If n is the dimension of the vector space and K is the field of scalars, then it is denoted by GL n (K), and if we pick a basis for the vector space, then each group element can be written as an n × n matrix whose determinant [III.15] is nonzero.

### D2. Definition 2

- **英文术语:** Definition 2
- **证据位置:** PDF p.184-186; confidence `medium`

**中文结构化表述：** “”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> For example, SL n (K) consists of all linear transformations of determinant 1.

### D3. 群

- **英文术语:** groups of
- **证据位置:** PDF p.184-186; confidence `medium`

**中文结构化表述：** “群”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> The group O (n) consists of all linear transformations α of an n -dimensional real inner-product space such that ⟨ αv, αw ⟩= ⟨ v, w ⟩ for any two vectors v and w (or in matrix terms all real matrices A such that AA T = I); more generally, one can define many similar subgroups of GL n (K) by taking all linear maps that preserve certain forms, such as bilinear or sesquilinear forms.

### D4. Definition 4

- **英文术语:** Definition 4
- **证据位置:** PDF p.184-186; confidence `medium`

**中文结构化表述：** “”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> These subgroups are called classical groups.

### D5. vertices

- **英文术语:** vertices
- **证据位置:** PDF p.184-186; confidence `medium`

**中文结构化表述：** “vertices”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> It consists of a collection of points called vertices; as in a graph, some pairs of vertices form edges; however, it is then possible for triples of vertices to form two-dimensional faces, and for sets of k vertices to form (k - 1) -dimensional “simplexes.” (The geometrical meaning of the word “simplex” is a convex hull of a finite set of points in general position: for instance, a three-dimensional simplex is a tetrahedron.) All faces of simplexes must also be included, so for example three vertices cannot form a two-dimensional face unless each pair is joined by an edge.

### D6. chambers

- **英文术语:** chambers
- **证据位置:** PDF p.184-186; confidence `medium`

**中文结构化表述：** “chambers”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> These simplexes are called chambers.

### D7. apartments

- **英文术语:** apartments
- **证据位置:** PDF p.184-186; confidence `medium`

**中文结构化表述：** “apartments”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> This surface is topologically equivalent to a sphere, as are all apartments of this building: such buildings are called spherical.


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. mathematical-expression · PDF p.185 · `high`

$$
A_{n - 1}.
$$

- **原始转写:** `An-1.`
- **英文上下文:** the groups GLn(K) and SLn(K), which are of type An-1.
- **转写说明:** clean mathematical typography

### F2. mathematical-expression · PDF p.185 · `high`

$$
A \cap A^{\\text{prime}}
$$

- **原始转写:** `A ∩A′`
- **英文上下文:** ments, then A ∩A′is convex and there is an isomor-
- **转写说明:** clean mathematical typography

### F3. mathematical-expression · PDF p.185 · `medium`

$$
(k -1)
$$

- **原始转写:** `(k -1)`
- **英文上下文:** vertices to form (k -1)-dimensional “simplexes.” (The
- **转写说明:** fragment, residual prose, or long multi-line expression

### F4. mathematical-expression · PDF p.185 · `high`

$$
A_{n - 1}
$$

- **原始转写:** `An-1`
- **英文上下文:** To form the building of type An-1, we start by taking
- **转写说明:** clean mathematical typography


## 定理、命题与理论陈述

### T1. 定理 · PDF p.184-186 · `high`

**中文导读：** 这是“建筑”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Once the building has been constructed (and a construction can be given in a surprisingly simple manner), a theorem of Tits on the existence of automorphisms shows that the groups themselves must exist.


## 数学概念清单

- **Mark Ronan — Mark Ronan** · PDF p.184
- **群 — groups of** · PDF p.185
- **Lie type — Lie type** · PDF p.185
- **建筑 — buildings** · PDF p.185
- **抽象 simplicial 复 — abstract simplicial complex** · PDF p.185
- **vertices — vertices** · PDF p.185
- **edges — edges** · PDF p.185
- **faces — faces** · PDF p.185
- **chambers — chambers** · PDF p.185
- **apartments — apartments** · PDF p.185
- **spherical — spherical** · PDF p.185
- **affine buildings — affine buildings** · PDF p.185

## 展开的原书交叉引用

### R1. Projective Geometry (I.3 §6.7)

- **对应英文:** Projective Geometry
- **图谱节点:** `section-article-i-3-some-fundamental-mathematical-definitions-6-7-projective-geometry-137b1a2`
- **出现次数:** 1
- **证据 PDF 页:** 184
> 原文在 PDF 第 184 页显式引用“Projective Geometry（I.3 §6.7）”。

### R2. 行列式 (III.15)

- **对应英文:** Determinants
- **图谱节点:** `concept-determinants`
- **出现次数:** 1
- **证据 PDF 页:** 184
> 原文在 PDF 第 184 页显式引用“行列式（III.15）”。

### R3. 图 (III.34)

- **对应英文:** Graphs
- **图谱节点:** `concept-graphs`
- **出现次数:** 1
- **证据 PDF 页:** 185
> 原文在 PDF 第 185 页显式引用“图（III.34）”。

### R4. 李理论 (III.48)

- **对应英文:** Lie Theory
- **图谱节点:** `concept-lie-theory`
- **出现次数:** 1
- **证据 PDF 页:** 184
> 原文在 PDF 第 184 页显式引用“李理论（III.48）”。

### R5. 数论中的局部与整体 (III.51)

- **对应英文:** Local and Global in Number Theory
- **图谱节点:** `concept-local-global-number`
- **出现次数:** 1
- **证据 PDF 页:** 185
> 原文在 PDF 第 185 页显式引用“数论中的局部与整体（III.51）”。

### R6. 有限单群分类 (V.7)

- **对应英文:** The Classification of Finite Simple Groups
- **图谱节点:** `result-finite-simple-groups`
- **出现次数:** 1
- **证据 PDF 页:** 185
> 原文在 PDF 第 185 页显式引用“有限单群分类（V.7）”。


## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
