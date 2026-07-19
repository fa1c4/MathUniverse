---
id: section-field-differential-topology-1-smooth-manifolds-389d81d
lang: cn
name: 光滑流形
name_other: Smooth Manifolds
name_cn: 光滑流形
name_en: Smooth Manifolds
kind: section
kind_label: 原文章节
branch: topology
branch_name: 拓扑
summary: 本节围绕“光滑流形”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“微分拓扑”以及拓扑知识体系中的位置。
summary_cn: 本节围绕“光滑流形”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“微分拓扑”以及拓扑知识体系中的位置。
summary_en: Within “Differential Topology,” this section develops the topic's definitions, questions, examples, and conceptual
  relationships for “Smooth Manifolds.” It is indexed as part of Topology and connected to the source hierarchy and every
  explicit cross-reference detected in the book.
intuition: ''
objects:
- coordinate chart
- coordinate 系统
- 二
- 转变函数
- topological 流形
- differen
- smooth 结构
- tiable
- smooth 流形
- differentiable
- give
- 相同 smooth 结构
- dif
- ferentiable
- 相同
key_ideas: []
questions:
- 两个空间是否可连续变形为彼此？
- 怎样构造可计算的不变量？
- 局部结构如何拼成整体？
section: IV.7 §1
book_page: 396
book_page_end: 398
pdf_page: 419
pdf_page_end: 421
author: C. H. Taubes
status: null
status_cn: null
status_en: null
level: 3
value: 2.45
color: '#2dd4bf'
keywords:
- 光滑流形
- Smooth Manifolds
- IV.7 §1
- 微分拓扑
- Differential Topology
- coordinate chart
- coordinate 系统
- 二
- 转变函数
- topological 流形
- differen
- smooth 结构
- tiable
- smooth 流形
- differentiable
- give
- 相同 smooth 结构
- dif
- ferentiable
- 相同
source_synopsis_en: ''
outline: []
parent: field-differential-topology
parent_article: field-differential-topology
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: a565c5051e33d8ce8909fab89d7827d3318f2a1fd6abde42982037bba604ee6c
source_character_count: 8612
content_path: cn/topology/section-field-differential-topology-1-smooth-manifolds-389d81d.md
relations:
- target: field-differential-topology
  type: belongs_to
  label: 归属
  note: “光滑流形”是“微分拓扑”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: section-article-i-3-some-fundamental-mathematical-definitions-5-3-differentiation-fb9ce5a
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“光滑流形”显式引用“Differentiation（I.3 §5.3）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 420
  count: 1
  evidence_en:
  - R d , the function g(y) = f(φ - 1 (y)) (which is defined on a region of R d ) is differentiable [I.3 §5.3]. Calculus is
    impossible on a manifold if it does not admit charts
- target: concept-topological-spaces
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“光滑流形”显式引用“拓扑空间（III.90）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 419
  count: 1
  evidence_en:
  - region relate to those of the other. The transition function is a homeomorphism [III.90] between the regions φ(M ∩ N)
    and ψ(M ∩ N) .
math_content_version: 0.5.0
source_catalog_id: section-field-differential-topology-1-smooth-manifolds-389d81d
definition_count: 8
theory_statement_count: 1
formula_count: 18
concept_marker_count: 15
expanded_reference_count: 2
formula_confidence:
  high: 16
  medium: 1
  low: 1
---

# 光滑流形

> English: **Smooth Manifolds**

## 概览

本节围绕“光滑流形”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“微分拓扑”以及拓扑知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**拓扑**
- 原书位置：**IV.7 §1**
- 书中页码：**396**
- PDF 页码：**419**
- 作者：**C. H. Taubes**
- 所属文章：**微分拓扑** / Differential Topology

## 核心问题

- 两个空间是否可连续变形为彼此？
- 怎样构造可计算的不变量？
- 局部结构如何拼成整体？

## 直接联系

- **归属** → **微分拓扑**：“光滑流形”是“微分拓扑”之下的原文章节节点。
- **书内交叉引用** → **微分**：原书在“光滑流形”中显式指向“微分”（聚合 1 次）。
- **书内交叉引用** → **拓扑空间**：原书在“光滑流形”中显式指向“拓扑空间”（聚合 1 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# Smooth Manifolds：完整数学理论卡

> English: **Smooth Manifolds**

## 来源与覆盖

- **原书位置:** IV.7 §1
- **数学分支:** topology
- **定义陈述:** 8
- **理论陈述:** 1
- **公式:** 18
- **概念标记:** 15
- **显式引用:** 2

## 严谨定义与定义性陈述

### D1. Definition 1

- **英文术语:** Definition 1
- **证据位置:** PDF p.419-421; confidence `medium`

**中文结构化表述：** “”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> What does it mean to say that a neighborhood “looks like a portion of standard Euclidean space”?

### D2. Definition 2

- **英文术语:** Definition 2
- **证据位置:** PDF p.419-421; confidence `medium`

**中文结构化表述：** “”的严格含义由下列英文陈述给出。

**原文严谨表述：**

> It means that there is a “nice” one-to-one map φ from the neighborhood into R d (with its usual notion of distance).

### D3. coordinate 系统

- **英文术语:** coordinate system
- **证据位置:** PDF p.419-421; confidence `high`

**中文结构化表述：** 当满足以下条件时，称该对象为“coordinate 系统”： we do this, then the function φ is called a coordinate chart of the neighborhood, and any chosen basis for the linear functions on the Euclidean space is called a coordinate system 。

**原文严谨表述：**

> If we do this, then the function φ is called a coordinate chart of the neighborhood, and any chosen basis for the linear functions on the Euclidean space is called a coordinate system.

### D4. 转变函数

- **英文术语:** transition function
- **证据位置:** PDF p.419-421; confidence `high`

**中文结构化表述：** 原文将该对象命名为“转变函数”；严格条件见英文陈述。

**原文严谨表述：**

> This composition of maps is called a transition function, and it tells you how the coordinates from one of the charts on the intersecting region relate to those of the other.

### D5. 转变函数

- **英文术语:** transition function
- **证据位置:** PDF p.419-421; confidence `high`

**中文结构化表述：** 当满足以下条件时，称该对象为“转变函数”： a manifold has a collection of charts for which all the transition functions are infinitely differentiable, then it is said to have a smooth structure, and it is called a smooth manifold 。

**原文严谨表述：**

> If a manifold has a collection of charts for which all the transition functions are infinitely differentiable, then it is said to have a smooth structure, and it is called a smooth manifold.

### D6. coordinate chart

- **英文术语:** coordinate chart
- **证据位置:** PDF p.419-421; confidence `high`

**中文结构化表述：** 当满足以下条件时，称该对象为“coordinate chart”：, given any of its coordinate charts φ : N → R d, the function g(y) = f(φ - 1 (y)) (which is defined on a region of R d) is differentiable [I.3 §5.3]。

**原文严谨表述：**

> A function f, defined on a manifold, is said to be differentiable if, given any of its coordinate charts φ : N → R d, the function g(y) = f(φ - 1 (y)) (which is defined on a region of R d) is differentiable [I.3 §5.3].

### D7. 转变函数

- **英文术语:** transition function
- **证据位置:** PDF p.419-421; confidence `high`

**中文结构化表述：** “转变函数”按英文陈述中的等式、集合或公理条件定义。

**原文严谨表述：**

> (Here the cube root of a negative number x is defined to be minus the cube root of - x.) What is the transition function between these two charts?

### D8. Definition 8

- **英文术语:** Definition 8
- **证据位置:** PDF p.419-421; confidence `medium`

**中文结构化表述：** “”的严格含义由下列英文陈述给出。

**原文严谨表述：**

> To see what this means, let us call the sets of charts K and L.


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. mathematical-expression · PDF p.419 · `high`

$$
\phi : M \to \mathbb{R}^{d}
$$

- **原始转写:** `φ : M →Rd`
- **英文上下文:** intersect, and suppose that functions φ : M →Rdand
- **转写说明:** clean mathematical typography

### F2. mathematical-expression · PDF p.419 · `high`

$$
\psi : N \to \mathbb{R}^{d}
$$

- **原始转写:** `ψ : N →Rd`
- **英文上下文:** ψ : N →Rdare used to give them each a coordinate
- **转写说明:** clean mathematical typography

### F3. mathematical-expression · PDF p.419 · `high`

$$
\phi (M \cap N) \text{and} \psi (M \cap N) of\mathbb{R}^{d}
$$

- **原始转写:** `φ(M ∩N) and ψ(M ∩N) of Rd`
- **英文上下文:** chart. Then the intersection M ∩N is given two coordinate charts, and this gives us an identification between a point x in the first region, the corresponding point in the second is ψ(φ-1(x)). This composition of maps
- **转写说明:** clean mathematical typography

### F4. mathematical-expression · PDF p.419 · `high`

$$
\psi (\phi ^{- 1} (x))
$$

- **原始转写:** `ψ(φ-1(x))`
- **英文上下文:** in the second is ψ(φ-1(x)). This composition of maps
- **转写说明:** clean mathematical typography

### F5. mathematical-expression · PDF p.419 · `medium`

$$
\phi (M \cap N) \text{and} \psi (M \cap N).
$$

- **原始转写:** `φ(M ∩N) and ψ(M ∩N).`
- **英文上下文:** region relate to those of the other. The transition function is a homeomorphism [III.90] between the regions
- **转写说明:** fragment, residual prose, or long multi-line expression

### F6. equation-or-identity · PDF p.420 · `high`

$$
h(s) = s
$$

- **原始转写:** `h(s) = s`
- **英文上下文:** h(s) = s, and let us work out the corresponding func-
- **转写说明:** clean mathematical typography

### F7. mathematical-expression · PDF p.420 · `high`

$$
\psi \phi ^{- 1}
$$

- **原始转写:** `ψφ-1`
- **英文上下文:** Euclidean region and use the transition function ψφ-1
- **转写说明:** clean mathematical typography

### F8. equation-or-identity · PDF p.420 · `high`

$$
\psi (x) = x^{1 / 3}, so f(x) = h(x^{1 / 3} ) = x^{1 / 3}.
$$

- **原始转写:** `ψ(x) = x1/3, so f(x) = h(x1/3) = x1/3.`
- **英文上下文:** be the value of h at the point s corresponding to x. to map it to the second one. It is possible that the image will again be a rectangular grid, but in general it will be somewhat distorted. An illustration is given in figure 2.
- **转写说明:** clean mathematical typography

### F9. equation-or-identity · PDF p.420 · `high`

$$
t = \phi (x) = x
$$

- **原始转写:** `t = φ(x) = x`
- **英文上下文:** to the point t = φ(x) = x in the first region, the cor-
- **转写说明:** clean mathematical typography

### F10. equation-or-identity · PDF p.420 · `high`

$$
g(t) = t^{1 / 3}.
$$

- **原始转写:** `g(t) = t1/3.`
- **英文上下文:** responding function on the first region is g(t) = t1/3.
- **转写说明:** clean mathematical typography

### F11. mathematical-expression · PDF p.420 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
\phi : N \to
```

- **原始转写:** `φ : N →`
- **英文上下文:** ferentiable if, given any of its coordinate charts φ : N →
- **转写说明:** clean mathematical typography

### F12. equation-or-identity · PDF p.420 · `high`

$$
g(y) = f(\phi ^{- 1} (y))
$$

- **原始转写:** `g(y) = f(φ-1(y))`
- **英文上下文:** First, F is invertible and both F and F-1are continferentiable if, given any of its coordinate charts φ : N → uous. Second, the composition of F with any funcon a region of Rd) is differentiable [I.3 §5.3]. Calculus
- **转写说明:** clean mathematical typography

### F13. definition · PDF p.420 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
\phi (x) = x.)
```

- **原始转写:** `φ(x) = x.)`
- **英文上下文:** tion φ to be defined by the simple formula φ(x) = x.)
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F14. mathematical-expression · PDF p.420 · `high`

$$
x^{1 / 3}
$$

- **原始转写:** `x1/3`
- **英文上下文:** The second represents x by the point x1/3. (Here the
- **转写说明:** clean mathematical typography

### F15. mathematical-expression · PDF p.420 · `high`

$$
x \mapsto x^{1 / 3}
$$

- **原始转写:** `x ↦x1/3`
- **英文上下文:** the function x ↦x1/3is not φ-differentiable but it is
- **转写说明:** clean mathematical typography

### F16. equation-or-identity · PDF p.420 · `high`

$$
\phi ^{- 1} (t) = t
$$

- **原始转写:** `φ-1(t) = t`
- **英文上下文:** region of R used for the first chart, then φ-1(t) = t, so
- **转写说明:** clean mathematical typography

### F17. equation-or-identity · PDF p.420 · `high`

$$
\psi (\phi ^{- 1} (t)) = \psi (t) = t^{1 / 3}
$$

- **原始转写:** `ψ(φ-1(t)) = ψ(t) = t1/3`
- **英文上下文:** region of R used for the first chart, then φ-1(t) = t, so structure for the line, since any ψ-differentiable function becomes φ-differentiable once you compose it with the self-map F : t ↦t3.
- **转写说明:** clean mathematical typography

### F18. mathematical-expression · PDF p.420 · `high`

$$
F : t \mapsto t^{3}.
$$

- **原始转写:** `F : t ↦t3.`
- **英文上下文:** with the self-map F : t ↦t3.
- **转写说明:** clean mathematical typography


## 定理、命题与理论陈述

### T1. 公式性陈述 · PDF p.419-421 · `medium`

**中文导读：** 这是“Smooth Manifolds”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> (Formally speaking, one is taking the function φ to be defined by the simple formula φ(x) = x.) The second represents x by the point x 1 / 3.


## 数学概念清单

- **coordinate chart — coordinate chart** · PDF p.419
- **coordinate 系统 — coordinate system** · PDF p.419
- **二 — two** · PDF p.419
- **转变函数 — transition function** · PDF p.419
- **topological 流形 — topological manifold** · PDF p.420
- **differen — differen-** · PDF p.420
- **smooth 结构 — smooth structure** · PDF p.420
- **tiable — tiable** · PDF p.420
- **smooth 流形 — smooth manifold** · PDF p.420
- **differentiable — differentiable** · PDF p.420
- **give — give the** · PDF p.420
- **相同 smooth 结构 — same smooth structure** · PDF p.420
- **dif — dif-** · PDF p.420
- **ferentiable — ferentiable** · PDF p.420
- **相同 — same** · PDF p.420

## 展开的原书交叉引用

### R1. Differentiation (I.3 §5.3)

- **对应英文:** Differentiation
- **图谱节点:** `section-article-i-3-some-fundamental-mathematical-definitions-5-3-differentiation-fb9ce5a`
- **出现次数:** 1
- **证据 PDF 页:** 420
> 原文在 PDF 第 420 页显式引用“Differentiation（I.3 §5.3）”。

### R2. 拓扑空间 (III.90)

- **对应英文:** Topological Spaces
- **图谱节点:** `concept-topological-spaces`
- **出现次数:** 1
- **证据 PDF 页:** 419
> 原文在 PDF 第 419 页显式引用“拓扑空间（III.90）”。


## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
