---
id: section-field-differential-topology-2-4-dimension-3-178532b
lang: cn
name: 三维
name_other: Dimension 3
name_cn: 三维
name_en: Dimension 3
kind: section
kind_label: 原文章节
branch: topology
branch_name: 拓扑
summary: 本节围绕“三维”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“微分拓扑”以及拓扑知识体系中的位置。
summary_cn: 本节围绕“三维”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“微分拓扑”以及拓扑知识体系中的位置。
summary_en: Within “Differential Topology,” this section develops the topic's definitions, questions, examples, and conceptual
  relationships for “Dimension 3.” It is indexed as part of Topology and connected to the source hierarchy and every explicit
  cross-reference detected in the book.
intuition: ''
objects:
- hyper
- bolic 几何
- 几何结构
- Euclid
- ean
- spherical
- hyperbolic
- 欧氏几何
- 几何
- geometrization 猜想
- 模型空间
- isometry 群
- 离散
- equivalent
- link
- every
- 若干
- link上的surgery
- Poincaré
- 猜想
- simply connected
- 非
key_ideas: []
questions:
- 两个空间是否可连续变形为彼此？
- 怎样构造可计算的不变量？
- 局部结构如何拼成整体？
section: IV.7 §2.4
book_page: 401
book_page_end: 403
pdf_page: 424
pdf_page_end: 426
author: C. H. Taubes
status: null
status_cn: null
status_en: null
level: 4
value: 1.9200000000000002
color: '#2dd4bf'
keywords:
- 三维
- Dimension 3
- IV.7 §2.4
- 微分拓扑
- Differential Topology
- hyper
- bolic 几何
- 几何结构
- Euclid
- ean
- spherical
- hyperbolic
- 欧氏几何
- 几何
- geometrization 猜想
- 模型空间
- isometry 群
- 离散
- equivalent
- link
- every
- 若干
- link上的surgery
- Poincaré
- 猜想
- simply connected
- 非
source_synopsis_en: ''
outline: []
parent: section-field-differential-topology-2-what-is-known-about-manifolds-57eaf31
parent_article: field-differential-topology
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: c81c627a9bbc134db76375fe0e1d79c4e5afdcad984a0f499a91bb47156790a6
source_character_count: 14550
content_path: cn/topology/section-field-differential-topology-2-4-dimension-3-178532b.md
relations:
- target: section-field-differential-topology-2-what-is-known-about-manifolds-57eaf31
  type: belongs_to
  label: 归属
  note: “三维”是“关于流形，我们知道什么？”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: section-article-i-3-some-fundamental-mathematical-definitions-6-2-euclidean-geometry-f2069ce
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“三维”显式引用“欧氏几何（I.3 §6.2）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 424
  count: 1
  evidence_en:
  - bolic geometry in some fundamental mathematical definitions [I.3 §§6.2, 6.5, 6.6].) As was remarked above, there are very
    many geo-
- target: section-concept-lie-theory-1-lie-groups-cacc2b5
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“三维”显式引用“Lie Groups（III.48 §1）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 425
  count: 1
  evidence_en:
  - that are maximally symmetric. The other five are associated with various lie groups [III.48 §1], as are the listed three.
- target: section-core-axiom-2-3-relations-a58f68b
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“三维”显式引用“Relations（I.2 §2.3）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 425
  count: 1
  evidence_en:
  - this notion of equivalence is a genuine equivalence relation [I.2 §2.3]. The equivalence classes are then in one-to-one
    correspondence with the points of the
math_content_version: 0.5.0
source_catalog_id: section-field-differential-topology-2-4-dimension-3-178532b
definition_count: 8
theory_statement_count: 7
formula_count: 12
concept_marker_count: 22
expanded_reference_count: 3
formula_confidence:
  high: 9
  low: 2
  medium: 1
---

# 三维

> English: **Dimension 3**

## 概览

本节围绕“三维”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“微分拓扑”以及拓扑知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**拓扑**
- 原书位置：**IV.7 §2.4**
- 书中页码：**401**
- PDF 页码：**424**
- 作者：**C. H. Taubes**
- 所属文章：**微分拓扑** / Differential Topology

## 核心问题

- 两个空间是否可连续变形为彼此？
- 怎样构造可计算的不变量？
- 局部结构如何拼成整体？

## 直接联系

- **归属** → **关于流形，我们知道什么？**：“三维”是“关于流形，我们知道什么？”之下的原文章节节点。
- **书内交叉引用** → **欧氏几何**：原书在“三维”中显式指向“欧氏几何”（聚合 1 次）。
- **书内交叉引用** → **李群**：原书在“三维”中显式指向“李群”（聚合 1 次）。
- **书内交叉引用** → **关系**：原书在“三维”中显式指向“关系”（聚合 1 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# Dimension 3：完整数学理论卡

> English: **Dimension 3**

## 来源与覆盖

- **原书位置:** IV.7 §2.4
- **数学分支:** topology
- **定义陈述:** 8
- **理论陈述:** 7
- **公式:** 12
- **概念标记:** 22
- **显式引用:** 3

## 严谨定义与定义性陈述

### D1. ean

- **英文术语:** ean
- **证据位置:** PDF p.424-426; confidence `medium`

**中文结构化表述：** “ean”的严格含义由下列英文陈述给出。

**原文严谨表述：**

> Roughly speaking, this means a rule for defining the lengths of paths on the manifold.

### D2. 欧氏几何

- **英文术语:** Euclidean geometry
- **证据位置:** PDF p.424-426; confidence `high`

**中文结构化表述：** 原文将该对象命名为“欧氏几何”；严格条件见英文陈述。

**原文严谨表述：**

> For this reason it is called the Euclidean geometry for the ball.

### D3. spherical

- **英文术语:** spherical
- **证据位置:** PDF p.424-426; confidence `high`

**中文结构化表述：** 原文将该对象命名为“spherical”；严格条件见英文陈述。

**原文严谨表述：**

> The second defines what is called spherical geometry because the distance between any two points is the angle between certain corresponding points in the sphere of radius 1 in (n + 1) -dimensional Euclidean space.

### D4. bolic 几何

- **英文术语:** bolic geometry
- **证据位置:** PDF p.424-426; confidence `high`

**中文结构化表述：** 原文将该对象命名为“bolic 几何”；严格条件见英文陈述。

**原文严谨表述：**

> The third distance function defines what is called the hyperbolic geometry on the ball.

### D5. ean

- **英文术语:** ean
- **证据位置:** PDF p.424-426; confidence `medium`

**中文结构化表述：** “ean”的严格含义由下列英文陈述给出。

**原文严谨表述：**

> To be more precise, suppose that I am defining a coordinate system in a small neighborhood N of x by means of a function φ : N → R d.

### D6. 几何结构

- **英文术语:** geometric structure
- **证据位置:** PDF p.424-426; confidence `medium`

**中文结构化表述：** 当满足以下条件时，称该对象为“几何结构”： the structure on the ball is Euclidean, spherical, or hyperbolic, respectively。

**原文严谨表述：**

> In particular, a geometric structure is said to be Euclidean, spherical, or hyperbolic when the structure on the ball is Euclidean, spherical, or hyperbolic, respectively.

### D7. 几何结构

- **英文术语:** geometric structure
- **证据位置:** PDF p.424-426; confidence `high`

**中文结构化表述：** 原文将该对象命名为“几何结构”；严格条件见英文陈述。

**原文严谨表述：**

> Branches of Mathematics group of self-maps is called the isometry group for the given geometric structure.

### D8. 离散

- **英文术语:** discrete
- **证据位置:** PDF p.424-426; confidence `high`

**中文结构化表述：** 当满足以下条件时，称该对象为“离散”： every point in the subgroup is isolated, meaning that it belongs to a neighborhood that contains no other points from the subgroup.) This compact manifold is obtained as follows。

**原文严谨表述：**

> (A subgroup is called discrete if every point in the subgroup is isolated, meaning that it belongs to a neighborhood that contains no other points from the subgroup.) This compact manifold is obtained as follows.


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. mathematical-expression · PDF p.424 · `high`

$$
(n + 1)
$$

- **原始转写:** `(n + 1)`
- **英文上下文:** the sphere of radius 1 in (n + 1)-dimensional Euclid-
- **转写说明:** clean mathematical typography

### F2. mathematical-expression · PDF p.424 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
(n + 1)-
```

- **原始转写:** `(n + 1)-`
- **英文上下文:** ean space. The correspondence comes from an (n + 1)-
- **转写说明:** expression appears truncated

### F3. mathematical-expression · PDF p.424 · `high`

$$
\phi : N \to \mathbb{R}^{d}
$$

- **原始转写:** `φ : N →Rd`
- **英文上下文:** function φ : N →Rd. If I can always do this in such a
- **转写说明:** clean mathematical typography

### F4. definition · PDF p.424 · `medium`

$$
|x(t)˙ | dt;
$$

- **原始转写:** `|x(t)˙| dt;`
- **英文上下文:** ⎪⎪⎪⎪⎪⎪⎪⎪⎪⎬ φ(y), defined in terms of the structure S on the ball, length = then I will say that the manifold has structure of type S.
- **转写说明:** fragment, residual prose, or long multi-line expression

### F5. mathematical-expression · PDF p.424 · `high`

$$
||x(t)x(t)˙˙ ||_{4 4} ||x(t)x(t)||_{2}^{2} d dtt.;
$$

- **原始转写:** `||x(t)x(t)˙˙||44||x(t)x(t)||22 d dtt.;`
- **英文上下文:** length = then I will say that the manifold has structure of type S. 1 -1 For example, the sphere in any dimension has a
- **转写说明:** clean mathematical typography

### F6. mathematical-expression · PDF p.424 · `high`

$$
t \to x(t).
$$

- **原始转写:** `t →x(t).`
- **英文上下文:** spherical geometric structure (as it should!). As it turns out, every two-dimensional manifold has a geometric structure that is either spherical, Euclidean, or hyper- The first of these geometric structures leads to the
- **转写说明:** clean mathematical typography

### F7. equation-or-identity · PDF p.425 · `high`

$$
Tx = y.
$$

- **原始转写:** `Tx = y.`
- **英文上下文:** etry T, belonging to the subgroup, such that Tx = y.
- **转写说明:** clean mathematical typography

### F8. mathematical-expression · PDF p.425 · `high`

$$
t + 2n\pi
$$

- **原始转写:** `t + 2nπ`
- **英文上下文:** are all the numbers of the form t + 2nπ, where n is an
- **转写说明:** clean mathematical typography

### F9. mathematical-expression · PDF p.425 · `high`

$$
{t + 2n\pi : n \in \mathbb{Z}}
$$

- **原始转写:** `{t + 2nπ : n ∈Z}`
- **英文上下文:** class of t is {t + 2nπ : n ∈Z}. One can associate with
- **转写说明:** clean mathematical typography

### F10. equation-or-identity · PDF p.425 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
(x, y) = (
```

- **原始转写:** `(x, y) = (`
- **英文上下文:** this equivalence class the point (x, y) = (cos t, sin t)
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F11. mathematical-expression · PDF p.425 · `high`

$$
t + 2\pi
$$

- **原始转写:** `t + 2π`
- **英文上下文:** ing, if you regard each t as equivalent to t + 2π, then
- **转写说明:** clean mathematical typography

### F12. mathematical-expression · PDF p.425 · `high`

$$
1+x^{2}+y^{2}+z^{2}
$$

- **原始转写:** `1+x2+y2+z2`
- **英文上下文:** 1+x2+y2+z2. In all of the eight cases, the model space
- **转写说明:** clean mathematical typography


## 定理、命题与理论陈述

### T1. 猜想 · PDF p.424-426 · `high`

**中文导读：** 这是“Dimension 3”条目中的猜想。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> In particular, he made what was known as the geometrization conjecture, which says, roughly speaking, that every three-dimensional manifold is made up of “nice” pieces: Every smooth three-dimensional manifold can be cut in a canonical fashion along a predetermined set of twodimensional spheres and one-holed tori so that each of the resulting parts has precisely one of a list of eight possible geometric structures.

### T2. 猜想 · PDF p.424-426 · `high`

**中文导读：** 这是“Dimension 3”条目中的猜想。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Since its proof by Perelman, the geometrization conjecture has come to be known as the geometrization theorem.

### T3. 定理 · PDF p.424-426 · `high`

**中文导读：** 这是“Dimension 3”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> As a result, the geometrization theorem turns the classification issue for manifolds into a question that group theory can answer.

### T4. 猜想 · PDF p.424-426 · `high`

**中文导读：** 这是“Dimension 3”条目中的猜想。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Even before Perelman’s work there was a tremendous amount of evidence for the validity of the geometrization conjecture, much of it supplied by Thurston.

### T5. 猜想 · PDF p.424-426 · `high`

**中文导读：** 这是“Dimension 3”条目中的猜想。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> In any event, here is a taste of Thurston’s evidence for his geometrization conjecture.

### T6. 猜想 · PDF p.424-426 · `high`

**中文导读：** 这是“Dimension 3”条目中的猜想。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Given any link, all but finitely many of the three-dimensional manifolds you can produce from it by surgery satisfy the conclusions of the geometrization conjecture.

### T7. 猜想 · PDF p.424-426 · `high`

**中文导读：** 这是“Dimension 3”条目中的猜想。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> By the way, Perelman’s proof of the geometrization theorem gives as a special case a proof of the Poincaré conjecture, proposed by Poincaré in 1904.


## 数学概念清单

- **hyper — hyper-** · PDF p.424
- **bolic 几何 — bolic geometry** · PDF p.424
- **几何结构 — geometric structure** · PDF p.424
- **Euclid — Euclid-** · PDF p.424
- **ean — ean** · PDF p.424
- **spherical — spherical** · PDF p.424
- **hyperbolic — hyperbolic** · PDF p.424
- **欧氏几何 — Euclidean geometry** · PDF p.424
- **几何 — geometry** · PDF p.424
- **geometrization 猜想 — geometrization conjecture** · PDF p.425
- **模型空间 — model space** · PDF p.425
- **isometry 群 — isometry group** · PDF p.425
- **离散 — discrete** · PDF p.425
- **equivalent — equivalent** · PDF p.425
- **link — link** · PDF p.425
- **every — every** · PDF p.426
- **若干 — some** · PDF p.426
- **link上的surgery — surgery on a link** · PDF p.426
- **Poincaré — Poincaré** · PDF p.426
- **猜想 — conjecture** · PDF p.426
- **simply connected — simply connected** · PDF p.426
- **非 — not** · PDF p.426

## 展开的原书交叉引用

### R1. Relations (I.2 §2.3)

- **对应英文:** Relations
- **图谱节点:** `section-core-axiom-2-3-relations-a58f68b`
- **出现次数:** 1
- **证据 PDF 页:** 425
> 原文在 PDF 第 425 页显式引用“Relations（I.2 §2.3）”。

### R2. 欧氏几何 (I.3 §6.2)

- **对应英文:** Euclidean Geometry
- **图谱节点:** `section-article-i-3-some-fundamental-mathematical-definitions-6-2-euclidean-geometry-f2069ce`
- **出现次数:** 1
- **证据 PDF 页:** 424
> 原文在 PDF 第 424 页显式引用“欧氏几何（I.3 §6.2）”。

### R3. Lie Groups (III.48 §1)

- **对应英文:** Lie Groups
- **图谱节点:** `section-concept-lie-theory-1-lie-groups-cacc2b5`
- **出现次数:** 1
- **证据 PDF 页:** 425
> 原文在 PDF 第 425 页显式引用“Lie Groups（III.48 §1）”。


## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
