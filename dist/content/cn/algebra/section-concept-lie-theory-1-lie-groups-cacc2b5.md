---
id: section-concept-lie-theory-1-lie-groups-cacc2b5
lang: cn
name: 李群
name_other: Lie Groups
name_cn: 李群
name_en: Lie Groups
kind: section
kind_label: 原文章节
branch: algebra
branch_name: 代数
summary: 本节围绕“李群”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“李理论”以及代数知识体系中的位置。
summary_cn: 本节围绕“李群”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“李理论”以及代数知识体系中的位置。
summary_en: Within “Lie Theory,” this section develops the topic's definitions, questions, examples, and conceptual relationships
  for “Lie Groups.” It is indexed as part of Algebra and connected to the source hierarchy and every explicit cross-reference
  detected in the book.
intuition: ''
objects:
- Lie 群
- connected
- 线性
- 一般线性群
- 特殊 lin
- ear 群
- orthogonal
- 群
- 特殊 orthogonal 群
- Euclidean 群
- unitary 群
- 辛群
key_ideas: []
questions:
- 对象具有怎样的结构？
- 怎样分类对称性？
- 不同结构何时同构？
section: III.48 §1
book_page: 229
book_page_end: 231
pdf_page: 252
pdf_page_end: 254
author: Mark Ronan
status: null
status_cn: null
status_en: null
level: 3
value: 2.45
color: '#f472b6'
keywords:
- 李群
- Lie Groups
- III.48 §1
- 李理论
- Lie Theory
- Lie 群
- connected
- 线性
- 一般线性群
- 特殊 lin
- ear 群
- orthogonal
- 群
- 特殊 orthogonal 群
- Euclidean 群
- unitary 群
- 辛群
source_synopsis_en: ''
outline: []
parent: concept-lie-theory
parent_article: concept-lie-theory
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: 4c470aff21db69f1aba29c6271cce51844f1a597548ede2b7b8a76b2baace557
source_character_count: 6642
content_path: cn/algebra/section-concept-lie-theory-1-lie-groups-cacc2b5.md
relations:
- target: concept-lie-theory
  type: belongs_to
  label: 归属
  note: “李群”是“李理论”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: concept-determinants
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“李群”显式引用“行列式（III.15）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 253
  count: 1
  evidence_en:
  - transformations that preserve volume and orientation (or equivalently those with determinant [III.15] equal to 1). If
    instead we retain the linear transformations
- target: result-quintic
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“李群”显式引用“五次方程不可根式求解（V.21）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 253
  count: 1
  evidence_en:
  - Lie groups were introduced by sophus lie [VI.53] in order to create an analogue of galois theory [V.21] for differential
    equations. Lie groups that consist of
- target: section-article-i-3-some-fundamental-mathematical-definitions-6-9-manifolds-and-differential-geometry-43c7fd5
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“李群”显式引用“Manifolds and Differential Geometry（I.3 §6.9）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 253
  count: 1
  evidence_en:
  - proper definition of Lie groups in their full generality, one needs the concept of a smooth manifold [I.3 §6.9]. However,
    for simplicity we shall mostly restrict atten-
- target: section-article-i-3-some-fundamental-mathematical-definitions-6-7-projective-geometry-137b1a2
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“李群”显式引用“Projective Geometry（I.3 §6.7）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 253
  count: 1
  evidence_en:
  - equivalent to the three-dimensional projective space [I.3 §6.7] RP 3 . The group SO ( 2 ) , by comparison, is much simpler,
    and is topologically equivalent to a circle.
- target: concept-division-algebras
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“李群”显式引用“四元数、八元数与赋范除代数（III.76）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 253
  count: 1
  evidence_en:
  - analogues of O (n) and U (n) over the quaternions [III.76]. These are all manifestly linear Lie groups except for E (n)
    , and in fact it is not difficult to describe a linear
- target: concept-topological-spaces
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“李群”显式引用“拓扑空间（III.90）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 253
  count: 1
  evidence_en:
  - 'ing all such pairs of points together. This tells us what SO ( 3 ) looks like as a topological space [III.90]: it is
    equivalent to the three-dimensional projective space'
math_content_version: 0.5.0
source_catalog_id: section-concept-lie-theory-1-lie-groups-cacc2b5
definition_count: 8
theory_statement_count: 2
formula_count: 5
concept_marker_count: 12
expanded_reference_count: 6
formula_confidence:
  high: 4
  medium: 1
---

# 李群

> English: **Lie Groups**

## 概览

本节围绕“李群”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“李理论”以及代数知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**代数**
- 原书位置：**III.48 §1**
- 书中页码：**229**
- PDF 页码：**252**
- 作者：**Mark Ronan**
- 所属文章：**李理论** / Lie Theory

## 核心问题

- 对象具有怎样的结构？
- 怎样分类对称性？
- 不同结构何时同构？

## 直接联系

- **归属** → **李理论**：“李群”是“李理论”之下的原文章节节点。
- **书内交叉引用** → **行列式**：原书在“李群”中显式指向“行列式”（聚合 1 次）。
- **书内交叉引用** → **五次方程不可根式求解**：原书在“李群”中显式指向“五次方程不可根式求解”（聚合 1 次）。
- **书内交叉引用** → **流形与微分几何**：原书在“李群”中显式指向“流形与微分几何”（聚合 1 次）。
- **书内交叉引用** → **射影几何**：原书在“李群”中显式指向“射影几何”（聚合 1 次）。
- **书内交叉引用** → **四元数、八元数与赋范除代数**：原书在“李群”中显式指向“四元数、八元数与赋范除代数”（聚合 1 次）。
- **书内交叉引用** → **拓扑空间**：原书在“李群”中显式指向“拓扑空间”（聚合 1 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# Lie Groups：完整数学理论卡

> English: **Lie Groups**

## 来源与覆盖

- **原书位置:** III.48 §1
- **数学分支:** algebra
- **定义陈述:** 8
- **理论陈述:** 2
- **公式:** 5
- **概念标记:** 12
- **显式引用:** 6

## 严谨定义与定义性陈述

### D1. 群

- **英文术语:** group
- **证据位置:** PDF p.252-254; confidence `medium`

**中文结构化表述：** “群”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> One of the simplest “continuous” groups is the group SO (2), which consists of all rotations of the plane R 2 about the origin.

### D2. 群

- **英文术语:** group
- **证据位置:** PDF p.252-254; confidence `medium`

**中文结构化表述：** “群”的严格含义由下列英文陈述给出。

**原文严谨表述：**

> Roughly speaking, this means that it is a group in which one can meaningfully define the concept of a smooth curve (that is, a curve that is not just continuous but differentiable as well).

### D3. Lie 群

- **英文术语:** Lie group
- **证据位置:** PDF p.252-254; confidence `medium`

**中文结构化表述：** 当满足以下条件时，称该对象为“Lie 群”： they can, the Lie group is said to be connected 。

**原文严谨表述：**

> (The most obvious such path would be given in parametric form by R (1 - t)θ + tϕ, as t goes from 0 to 1.) It is not always the case that every pair of points in a Lie group can be connected by a path: when they can, the Lie group is said to be connected.

### D4. Lie 群

- **英文术语:** Lie group
- **证据位置:** PDF p.252-254; confidence `medium`

**中文结构化表述：** “Lie 群”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> An example of a Lie group that is not connected is O (2), which consists of SO (2) together with all reflections of the plane about lines through the origin.

### D5. Lie 群

- **英文术语:** Lie group
- **证据位置:** PDF p.252-254; confidence `high`

**中文结构化表述：** “Lie 群”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> Lie groups that consist of invertible linear transformations of R n or C n, like the examples above, are called linear Lie groups, and they are an important subclass.

### D6. Lie 群

- **英文术语:** Lie group
- **证据位置:** PDF p.252-254; confidence `medium`

**中文结构化表述：** “Lie 群”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> For linear Lie groups it is fairly easy to work out what terms such as “continuous,” “differentiable,” or “smooth” should mean.

### D7. 一般线性群

- **英文术语:** general linear group
- **证据位置:** PDF p.252-254; confidence `high`

**中文结构化表述：** “一般线性群”按英文陈述中的等式、集合或公理条件定义。

**原文严谨表述：**

> For instance, the general linear group GL n (R) is defined to be the group of all invertible linear transformations from R n to R n.

### D8. Lie 群

- **英文术语:** Lie group
- **证据位置:** PDF p.252-254; confidence `medium`

**中文结构化表述：** “Lie 群”的严格含义由下列英文陈述给出。

**原文严谨表述：**

> Many important examples of Lie groups are finite dimensional, which roughly means that they can be described using a finite number of continuous parameters.


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. mathematical-expression · PDF p.253 · `high`

$$
(_{n}\mathbb{C})
$$

- **原始转写:** `n(C)`
- **英文上下文:** GLn(C) is the group of all invertible complex-linear
- **转写说明:** clean mathematical typography

### F2. mathematical-expression · PDF p.253 · `medium`

$$
(2n)
$$

- **原始转写:** `(2n)`
- **英文上下文:** There are also the symplectic groups Sp(2n), which are
- **转写说明:** fragment, residual prose, or long multi-line expression

### F3. mathematical-expression · PDF p.253 · `high`

$$
R_{( 1 - t)\theta + t\varphi}
$$

- **原始转写:** `R(1-t)θ+tϕ`
- **英文上下文:** be given in parametric form by R(1-t)θ+tϕ, as t goes
- **转写说明:** clean mathematical typography

### F4. definition · PDF p.253 · `high`

$$
(_{n}\mathbb{R})
$$

- **原始转写:** `n(R)`
- **英文上下文:** instance, the general linear group GLn(R) is defined to
- **转写说明:** clean mathematical typography

### F5. mathematical-expression · PDF p.253 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
(_{n}\mathbb{R}) \cap
```

- **原始转写:** `n(R) ∩`
- **英文上下文:** to equal SLn(R) ∩O(n). The Euclidean group E(n) of
- **转写说明:** clean mathematical typography


## 定理、命题与理论陈述

### T1. 公式性陈述 · PDF p.252-254 · `medium`

**中文导读：** 这是“Lie Groups”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> If we write R θ for the counterclockwise rotation by θ, then the group operation is given by R θ R ϕ = R θ + ϕ, where R 2 π is understood to equal R 0, the identity element of the group.

### T2. 公式性陈述 · PDF p.252-254 · `medium`

**中文导读：** 这是“Lie Groups”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> With O itself we associate the identity map, so the only ambiguity is that a rotation through π radians is associated with two opposite points P and P ′ on the surface of B.


## 数学概念清单

- **Lie 群 — Lie group** · PDF p.253
- **connected — connected** · PDF p.253
- **线性 — linear** · PDF p.253
- **一般线性群 — general linear group** · PDF p.253
- **特殊 lin — special lin-** · PDF p.253
- **ear 群 — ear group** · PDF p.253
- **orthogonal — orthogonal** · PDF p.253
- **群 — group** · PDF p.253
- **特殊 orthogonal 群 — special orthogonal group** · PDF p.253
- **Euclidean 群 — Euclidean group** · PDF p.253
- **unitary 群 — unitary group** · PDF p.253
- **辛群 — symplectic groups** · PDF p.253

## 展开的原书交叉引用

### R1. Projective Geometry (I.3 §6.7)

- **对应英文:** Projective Geometry
- **图谱节点:** `section-article-i-3-some-fundamental-mathematical-definitions-6-7-projective-geometry-137b1a2`
- **出现次数:** 1
- **证据 PDF 页:** 253
> 原文在 PDF 第 253 页显式引用“Projective Geometry（I.3 §6.7）”。

### R2. Manifolds and Differential Geometry (I.3 §6.9)

- **对应英文:** Manifolds and Differential Geometry
- **图谱节点:** `section-article-i-3-some-fundamental-mathematical-definitions-6-9-manifolds-and-differential-geometry-43c7fd5`
- **出现次数:** 1
- **证据 PDF 页:** 253
> 原文在 PDF 第 253 页显式引用“Manifolds and Differential Geometry（I.3 §6.9）”。

### R3. 行列式 (III.15)

- **对应英文:** Determinants
- **图谱节点:** `concept-determinants`
- **出现次数:** 1
- **证据 PDF 页:** 253
> 原文在 PDF 第 253 页显式引用“行列式（III.15）”。

### R4. 四元数、八元数与赋范除代数 (III.76)

- **对应英文:** Quaternions, Octonions, and Normed Division Algebras
- **图谱节点:** `concept-division-algebras`
- **出现次数:** 1
- **证据 PDF 页:** 253
> 原文在 PDF 第 253 页显式引用“四元数、八元数与赋范除代数（III.76）”。

### R5. 拓扑空间 (III.90)

- **对应英文:** Topological Spaces
- **图谱节点:** `concept-topological-spaces`
- **出现次数:** 1
- **证据 PDF 页:** 253
> 原文在 PDF 第 253 页显式引用“拓扑空间（III.90）”。

### R6. 五次方程不可根式求解 (V.21)

- **对应英文:** The Insolubility of the Quintic
- **图谱节点:** `result-quintic`
- **出现次数:** 1
- **证据 PDF 页:** 253
> 原文在 PDF 第 253 页显式引用“五次方程不可根式求解（V.21）”。


## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
