---
id: section-result-mostow-3-mostow-s-theorem-f7e0b23
lang: cn
name: Mostow 定理
name_other: Mostow’s Theorem
name_cn: Mostow 定理
name_en: Mostow’s Theorem
kind: section
kind_label: 原文章节
branch: geometry
branch_name: 几何
summary: 本节围绕“Mostow 定理”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“Mostow 强刚性定理”以及几何知识体系中的位置。
summary_cn: 本节围绕“Mostow 定理”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“Mostow 强刚性定理”以及几何知识体系中的位置。
summary_en: Within “Mostow’s Strong Rigidity Theorem,” this section situates a major result or conjecture and its role in
  the surrounding theory for “Mostow’s Theorem.” It is indexed as part of Geometry and connected to the source hierarchy and
  every explicit cross-reference detected in the book.
intuition: ''
objects:
- cocompact
- locally
- symmetric
- central 对称性
- symmetric 空间
- Actes du CongrèS International des
- Mathématiciens，Nice，1970
- the的Proceedings
- Mathematicians，Vancouver的International Congress
- Locally Symmet的Strong Rigidity
- ric 空间
- Three-Dimensional 几何与
- 拓扑
- verified
- much
key_ideas: []
questions:
- 空间局部与整体怎样连接？
- 曲率如何控制形状？
- 几何对象如何分类？
section: V.23 §3
book_page: 712
book_page_end: 713
pdf_page: 735
pdf_page_end: 736
author: David Fisher
status: null
status_cn: null
status_en: null
level: 3
value: 2.45
color: '#38bdf8'
keywords:
- Mostow 定理
- Mostow’s Theorem
- V.23 §3
- Mostow 强刚性定理
- Mostow’s Strong Rigidity Theorem
- cocompact
- locally
- symmetric
- central 对称性
- symmetric 空间
- Actes du CongrèS International des
- Mathématiciens，Nice，1970
- the的Proceedings
- Mathematicians，Vancouver的International Congress
- Locally Symmet的Strong Rigidity
- ric 空间
- Three-Dimensional 几何与
- 拓扑
- verified
- much
source_synopsis_en: ''
outline: []
parent: result-mostow
parent_article: result-mostow
content_status: deep-source-theory-card
translation_quality: curated
source_kind: theorem
source_sha256: 29205f468d29bb70ab7c4f78bd9914b4c09ac4c36107e032a22ea51caa8f61bd
source_character_count: 6730
content_path: cn/geometry/section-result-mostow-3-mostow-s-theorem-f7e0b23.md
relations:
- target: result-mostow
  type: belongs_to
  label: 归属
  note: “Mostow 定理”是“Mostow 强刚性定理”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: section-field-differential-topology-2-4-dimension-3-178532b
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“Mostow 定理”显式引用“Dimension 3（IV.7 §2.4）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 735
  count: 1
  evidence_en:
  - sions, where “most” manifolds are hyperbolic by the geometrization theorem [IV.7 §2.4]. Here we shall concentrate less
    on the existence of
- target: section-field-algebraic-topology-2-homotopy-groups-5b70090
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“Mostow 定理”显式引用“同伦群（IV.6 §2）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 735
  count: 1
  evidence_en:
  - 'completely determines the group Γ up to isomorphism: it is just the fundamental group [IV.6 §2] of M . The result we
    have just stated tells us that this purely topo-'
- target: section-concept-lie-theory-1-lie-groups-cacc2b5
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“Mostow 定理”显式引用“Lie Groups（III.48 §1）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 736
  count: 1
  evidence_en:
  - etry groups are exactly the semisimple lie groups [III.48 §1]. We will not say precisely what these are, but they include
    the classical matrix groups such as SL n ( R ) ,
math_content_version: 0.5.0
source_catalog_id: section-result-mostow-3-mostow-s-theorem-f7e0b23
definition_count: 3
theory_statement_count: 8
formula_count: 8
concept_marker_count: 15
expanded_reference_count: 3
formula_confidence:
  high: 7
  medium: 1
---

# Mostow 定理

> English: **Mostow’s Theorem**

## 概览

本节围绕“Mostow 定理”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“Mostow 强刚性定理”以及几何知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**几何**
- 原书位置：**V.23 §3**
- 书中页码：**712**
- PDF 页码：**735**
- 作者：**David Fisher**
- 所属文章：**Mostow 强刚性定理** / Mostow's Strong Rigidity Theorem

## 核心问题

- 空间局部与整体怎样连接？
- 曲率如何控制形状？
- 几何对象如何分类？

## 直接联系

- **归属** → **Mostow 强刚性定理**：“Mostow 定理”是“Mostow 强刚性定理”之下的原文章节节点。
- **书内交叉引用** → **三维**：原书在“Mostow 定理”中显式指向“三维”（聚合 1 次）。
- **书内交叉引用** → **同伦群**：原书在“Mostow 定理”中显式指向“同伦群”（聚合 1 次）。
- **书内交叉引用** → **李群**：原书在“Mostow 定理”中显式指向“李群”（聚合 1 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# Mostow’s Theorem：完整数学理论卡

> English: **Mostow’s Theorem**

## 来源与覆盖

- **原书位置:** V.23 §3
- **数学分支:** geometry
- **定义陈述:** 3
- **理论陈述:** 8
- **公式:** 8
- **概念标记:** 15
- **显式引用:** 3

## 严谨定义与定义性陈述

### D1. Definition 1

- **英文术语:** Definition 1
- **证据位置:** PDF p.735-736; confidence `medium`

**中文结构化表述：** “”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> What does this result mean?

### D2. locally

- **英文术语:** locally
- **证据位置:** PDF p.735-736; confidence `medium`

**中文结构化表述：** “locally”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> Given a manifold with a metric, we say that it is locally V.24.

### D3. cocompact

- **英文术语:** cocompact
- **证据位置:** PDF p.735-736; confidence `medium`

**中文结构化表述：** “cocompact”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> In general, given a Lie group G and a discrete subgroup Γ, we say that Γ is a cocompact lattice if there is a compact fundamental domain for Γ in G.


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. mathematical-expression · PDF p.735 · `high`

$$
H^{n}/Γ
$$

- **原始转写:** `Hn/Γ`
- **英文上下文:** Hn/Γ, then how many ways are there of giving X this
- **转写说明:** clean mathematical typography

### F2. equation-or-identity · PDF p.735 · `high`

$$
XK = G
$$

- **原始转写:** `XK = G`
- **英文上下文:** that XK = G. For instance, Z2is a cocompact subset of
- **转写说明:** clean mathematical typography

### F3. equation-or-identity · PDF p.735 · `high`

$$
\mathbb{R}^{2} =\mathbb{Z}^{2}+[0, 1]^{2}
$$

- **原始转写:** `R2= Z2+[0, 1]2`
- **英文上下文:** R2because R2= Z2+[0, 1]2and the closed unit square
- **转写说明:** clean mathematical typography

### F4. mathematical-expression · PDF p.735 · `high`

$$
[0, 1]^{2}
$$

- **原始转写:** `[0, 1]2`
- **英文上下文:** [0, 1]2is compact.) As we have seen, when n = 2 there
- **转写说明:** clean mathematical typography

### F5. matrix · PDF p.736 · `high`

$$
(_{n}\mathbb{R}),
$$

- **原始转写:** `n(R),`
- **英文上下文:** they include the classical matrix groups such as SLn(R),
- **转写说明:** clean mathematical typography

### F6. mathematical-expression · PDF p.736 · `high`

$$
(_{n}\mathbb{C})
$$

- **原始转写:** `n(C)`
- **英文上下文:** SLn(C), and Spn(R). Other examples, which can also be
- **转写说明:** clean mathematical typography

### F7. mathematical-expression · PDF p.736 · `high`

$$
(_{n}\mathbb{R})
$$

- **原始转写:** `n(R)`
- **英文上下文:** SLn(C), and Spn(R). Other examples, which can also be
- **转写说明:** clean mathematical typography

### F8. mathematical-expression · PDF p.736 · `medium`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
Γ \G/K
```

- **原始转写:** `Γ \G/K`
- **英文上下文:** symmetric space is a quotient Γ \G/K, where G is the
- **转写说明:** fragment, residual prose, or long multi-line expression


## 定理、命题与理论陈述

### T1. 定理 · PDF p.735-736 · `high`

**中文导读：** 这是“Mostow’s Theorem”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Mostow’s Theorem Thinking about the last two sets of examples leads to a natural question: what about compact three-dimensional hyperbolic manifolds?

### T2. 定理 · PDF p.735-736 · `high`

**中文导读：** 这是“Mostow’s Theorem”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> There are also many other examples of compact hyperbolic manifolds, particularly in three dimensions, where “most” manifolds are hyperbolic by the geometrization theorem [IV.7 §2.4].

### T3. 定理 · PDF p.735-736 · `high`

**中文导读：** 这是“Mostow’s Theorem”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> This is a special case of Mostow’s rigidity theorem.

### T4. 定理 · PDF p.735-736 · `high`

**中文导读：** 这是“Mostow’s Theorem”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> The full Mostow rigidity theorem concerns objects called compact locally symmetric manifolds.

### T5. 理论陈述 · PDF p.735-736 · `medium`

**中文导读：** 这是“Mostow’s Theorem”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> The work of cartan [VI.69] shows that the resulting isometry groups are exactly the semisimple lie groups [III.48 §1].

### T6. 定理 · PDF p.735-736 · `high`

**中文导读：** 这是“Mostow’s Theorem”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Cartan’s theorem has the consequence that any compact locally symmetric space is a quotient Γ \ G/K, where G is the isometry group of the universal cover and K is the (necessarily compact) set of isometries that fix a specified point.

### T7. 定理 · PDF p.735-736 · `high`

**中文导读：** 这是“Mostow’s Theorem”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Mostow’s theorem says the same here as it said for H n /Γ : given such a manifold, there is only one way to realize it as Γ \ G/K.

### T8. 定理 · PDF p.735-736 · `high`

**中文导读：** 这是“Mostow’s Theorem”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Another point worth making is that Mostow’s proof is at least as surprising as his theorem.


## 数学概念清单

- **cocompact — cocompact** · PDF p.735
- **locally — locally** · PDF p.735
- **symmetric — symmetric** · PDF p.736
- **central 对称性 — central symmetry** · PDF p.736
- **symmetric 空间 — symmetric space** · PDF p.736
- **Actes du CongrèS International des — Actes du Congrès International des** · PDF p.736
- **Mathématiciens，Nice，1970 — Mathématiciens, Nice, 1970** · PDF p.736
- **the的Proceedings — Proceedings of the** · PDF p.736
- **Mathematicians，Vancouver的International Congress — International Congress of Mathematicians, Vancouver** · PDF p.736
- **Locally Symmet的Strong Rigidity — Strong Rigidity of Locally Symmet-** · PDF p.736
- **ric 空间 — ric Spaces** · PDF p.736
- **Three-Dimensional 几何与 — Three-Dimensional Geometry and** · PDF p.736
- **拓扑 — Topology** · PDF p.736
- **verified — verified** · PDF p.736
- **much — much** · PDF p.736

## 展开的原书交叉引用

### R1. Lie Groups (III.48 §1)

- **对应英文:** Lie Groups
- **图谱节点:** `section-concept-lie-theory-1-lie-groups-cacc2b5`
- **出现次数:** 1
- **证据 PDF 页:** 736
> 原文在 PDF 第 736 页显式引用“Lie Groups（III.48 §1）”。

### R2. 同伦群 (IV.6 §2)

- **对应英文:** Homotopy Groups
- **图谱节点:** `section-field-algebraic-topology-2-homotopy-groups-5b70090`
- **出现次数:** 1
- **证据 PDF 页:** 735
> 原文在 PDF 第 735 页显式引用“同伦群（IV.6 §2）”。

### R3. Dimension 3 (IV.7 §2.4)

- **对应英文:** Dimension 3
- **图谱节点:** `section-field-differential-topology-2-4-dimension-3-178532b`
- **出现次数:** 1
- **证据 PDF 页:** 735
> 原文在 PDF 第 735 页显式引用“Dimension 3（IV.7 §2.4）”。


## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
