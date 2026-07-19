---
id: section-result-fixed-point-2-brouwer-s-fixed-point-theorem-db5a451
lang: cn
name: 布劳威尔不动点定理
name_other: Brouwer’s Fixed Point Theorem
name_cn: 布劳威尔不动点定理
name_en: Brouwer’s Fixed Point Theorem
kind: section
kind_label: 原文章节
branch: topology
branch_name: 拓扑
summary: 本节围绕“布劳威尔不动点定理”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“不动点定理”以及拓扑知识体系中的位置。
summary_cn: 本节围绕“布劳威尔不动点定理”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“不动点定理”以及拓扑知识体系中的位置。
summary_en: Within “Fixed Point Theorems,” this section situates a major result or conjecture and its role in the surrounding
  theory for “Brouwer’s Fixed Point Theorem.” It is indexed as part of Topology and connected to the source hierarchy and
  every explicit cross-reference detected in the book.
intuition: ''
objects:
- retraction
- degree
- stochastic
- 矩阵
- Kaku
- tani 不动点定理
- subsets
key_ideas: []
questions:
- 两个空间是否可连续变形为彼此？
- 怎样构造可计算的不变量？
- 局部结构如何拼成整体？
section: V.11 §2
book_page: 693
book_page_end: 695
pdf_page: 716
pdf_page_end: 718
author: null
status: null
status_cn: null
status_en: null
level: 3
value: 2.45
color: '#2dd4bf'
keywords:
- 布劳威尔不动点定理
- Brouwer’s Fixed Point Theorem
- V.11 §2
- 不动点定理
- Fixed Point Theorems
- retraction
- degree
- stochastic
- 矩阵
- Kaku
- tani 不动点定理
- subsets
source_synopsis_en: ''
outline: []
parent: result-fixed-point
parent_article: result-fixed-point
content_status: deep-source-theory-card
translation_quality: curated
source_kind: theorem
source_sha256: 5d7f6202587591a5367db5d3ee6240f57a3fe1c9105c7c5ab12cb38821923f71
source_character_count: 6071
content_path: cn/topology/section-result-fixed-point-2-brouwer-s-fixed-point-theorem-db5a451.md
relations:
- target: result-fixed-point
  type: belongs_to
  label: 归属
  note: “布劳威尔不动点定理”是“不动点定理”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: concept-categories
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“布劳威尔不动点定理”显式引用“范畴（III.8）”，聚合 2 次。
  directed: true
  weight: 0.48
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 717
  count: 2
  evidence_en:
  - identity maps go to identity maps. (That is, there is a functor [III.8] from the category [III.8] of topological spaces
    and continuous maps to the category of groups
- target: section-article-i-3-some-fundamental-mathematical-definitions-4-3-eigenvalues-and-eigenvectors-49008f3
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“布劳威尔不动点定理”显式引用“Eigenvalues and Eigenvectors（I.3 §4.3）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 717
  count: 1
  evidence_en:
  - Brouwer’s fixed point theorem can be used to show that every such matrix has an eigenvector [I.3 §4.3] with nonnegative
    entries and eigenvalue 1. The proof is
- target: section-field-algebraic-topology-4-homology-groups-and-the-cohomology-ring-66693a7
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“布劳威尔不动点定理”显式引用“Homology Groups and the Cohomology Ring（IV.6 §4）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 717
  count: 1
  evidence_en:
  - A second proof uses basic tools from algebraic topology. The first homology group [IV.6 §4] of the disk D is trivial,
    since every curve in the disk can be shrunk
- target: section-article-i-3-some-fundamental-mathematical-definitions-4-1-homomorphisms-isomorphisms-and-automorphisms-6e68d91
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“布劳威尔不动点定理”显式引用“Homomorphisms, Isomorphisms, and Automorphisms（I.3 §4.1）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 717
  count: 1
  evidence_en:
  - maps between topological spaces give rise to homomorphisms [I.3 §4.1] between their homology groups, in such a way that
    compositions go to compositions and
math_content_version: 0.5.0
source_catalog_id: section-result-fixed-point-2-brouwer-s-fixed-point-theorem-db5a451
definition_count: 2
theory_statement_count: 12
formula_count: 19
concept_marker_count: 7
expanded_reference_count: 4
formula_confidence:
  high: 12
  medium: 6
  low: 1
---

# 布劳威尔不动点定理

> English: **Brouwer’s Fixed Point Theorem**

## 概览

本节围绕“布劳威尔不动点定理”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“不动点定理”以及拓扑知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**拓扑**
- 原书位置：**V.11 §2**
- 书中页码：**693**
- PDF 页码：**716**
- 所属文章：**不动点定理** / Fixed Point Theorems

## 核心问题

- 两个空间是否可连续变形为彼此？
- 怎样构造可计算的不变量？
- 局部结构如何拼成整体？

## 直接联系

- **归属** → **不动点定理**：“布劳威尔不动点定理”是“不动点定理”之下的原文章节节点。
- **书内交叉引用** → **范畴**：原书在“布劳威尔不动点定理”中显式指向“范畴”（聚合 2 次）。
- **书内交叉引用** → **特征值与特征向量**：原书在“布劳威尔不动点定理”中显式指向“特征值与特征向量”（聚合 1 次）。
- **书内交叉引用** → **同调群与上同调环**：原书在“布劳威尔不动点定理”中显式指向“同调群与上同调环”（聚合 1 次）。
- **书内交叉引用** → **同态、同构与自同构**：原书在“布劳威尔不动点定理”中显式指向“同态、同构与自同构”（聚合 1 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# Brouwer’s Fixed Point Theorem：完整数学理论卡

> English: **Brouwer’s Fixed Point Theorem**

## 来源与覆盖

- **原书位置:** V.11 §2
- **数学分支:** topology
- **定义陈述:** 2
- **理论陈述:** 12
- **公式:** 19
- **概念标记:** 7
- **显式引用:** 4

## 严谨定义与定义性陈述

### D1. retraction

- **英文术语:** retraction
- **证据位置:** PDF p.716-718; confidence `high`

**中文结构化表述：** 原文将该对象命名为“retraction”；严格条件见英文陈述。

**原文严谨表述：**

> Such a function is called a retraction from D to ∂D.

### D2. Definition 2

- **英文术语:** Definition 2
- **证据位置:** PDF p.716-718; confidence `medium`

**中文结构化表述：** “”的严格含义由下列英文陈述给出。

**原文严谨表述：**

> (That is, there is a functor [III.8] from the category [III.8] of topological spaces and continuous maps to the category of groups and group homomorphisms.) This means that there must be homomorphisms φ : Z →{0} and ψ : {0} → Z such that ψ ◦ φ is the identity on Z, which is obviously impossible.


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. inequality · PDF p.716 · `high`

$$
+ \cdot \cdot \cdot +_{1} x\frac{2}{n}\le
$$

- **原始转写:** `1+ · · · + xn2⩽`
- **英文上下文:** follow a straight path from f(x) to x and continue on Brouwer’s Fixed Point Theorem
- **转写说明:** clean mathematical typography

### F2. mathematical-expression · PDF p.717 · `high`

$$
h : \partial D \to D
$$

- **原始转写:** `h : ∂D →D`
- **英文上下文:** ∂D, then we can find continuous maps h : ∂D →D and
- **转写说明:** clean mathematical typography

### F3. mathematical-expression · PDF p.717 · `high`

$$
g : D \to \partial D
$$

- **原始转写:** `g : D →∂D`
- **英文上下文:** g : D →∂D such that g ◦h is the identity on ∂D. (We
- **转写说明:** clean mathematical typography

### F4. mathematical-expression · PDF p.717 · `high`

$$
\phi :\mathbb{Z} \to {0}
$$

- **原始转写:** `φ : Z →{0}`
- **英文上下文:** must be homomorphisms φ : Z →{0} and ψ : {0} →Z
- **转写说明:** clean mathematical typography

### F5. mathematical-expression · PDF p.717 · `high`

$$
\psi : {0} \to \mathbb{Z}
$$

- **原始转写:** `ψ : {0} →Z`
- **英文上下文:** must be homomorphisms φ : Z →{0} and ψ : {0} →Z
- **转写说明:** clean mathematical typography

### F6. equation-or-identity · PDF p.717 · `high`

$$
f(x) \ne x
$$

- **原始转写:** `f(x) ̸= x`
- **英文上下文:** only because) f(x) ̸= x. If x is already on the boundary
- **转写说明:** clean mathematical typography

### F7. equation-or-identity · PDF p.717 · `high`

$$
g(x) = x
$$

- **原始转写:** `g(x) = x`
- **英文上下文:** of D, then g(x) = x. So we have a continuous function
- **转写说明:** clean mathematical typography

### F8. definition · PDF p.717 · `high`

$$
x \in \partial D
$$

- **原始转写:** `x ∈∂D`
- **英文上下文:** only because) f(x) ̸= x. If x is already on the boundary of D, then g(x) = x. So we have a continuous function a function is called a retraction from D to ∂D. It seems highly unlikely that a continuous retraction
- **转写说明:** clean mathematical typography

### F9. mathematical-expression · PDF p.717 · `high`

$$
g_{t}(\theta )
$$

- **原始转写:** `gt(θ)`
- **英文上下文:** ical point in this circle as teiθ. Let us write gt(θ) for
- **转写说明:** clean mathematical typography

### F10. mathematical-expression · PDF p.717 · `medium`

$$
(n -1)
$$

- **原始转写:** `(n -1)`
- **英文上下文:** ing, an (n -1)-dimensional simplex. (For example, if
- **转写说明:** fragment, residual prose, or long multi-line expression

### F11. equation-or-identity · PDF p.717 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
\pi , g_{t}(\theta ) =
```

- **原始转写:** `π, gt(θ) =`
- **英文上下文:** θ goes from 0 to 2π, gt(θ) = eiθgoes once around
- **转写说明:** expression appears truncated

### F12. mathematical-expression · PDF p.717 · `medium`

$$
(1, 0, 0),
$$

- **原始转写:** `(1, 0, 0),`
- **英文上下文:** n = 3, this set is a triangle in R3with vertices (1, 0, 0),
- **转写说明:** fragment, residual prose, or long multi-line expression

### F13. matrix · PDF p.717 · `medium`

$$
(0, 0, 1)
$$

- **原始转写:** `(0, 0, 1)`
- **英文上下文:** (0, 1, 0), and (0, 0, 1).) If A is a stochastic matrix and
- **转写说明:** fragment, residual prose, or long multi-line expression

### F14. matrix · PDF p.717 · `medium`

$$
(0, 1, 0)
$$

- **原始转写:** `(0, 1, 0)`
- **英文上下文:** (0, 1, 0), and (0, 0, 1).) If A is a stochastic matrix and
- **转写说明:** fragment, residual prose, or long multi-line expression

### F15. mathematical-expression · PDF p.717 · `high`

$$
\pi, g_{t}(\theta )
$$

- **原始转写:** `π, gt(θ)`
- **英文上下文:** a single point, so as θ goes from 0 to 2π, gt(θ) is
- **转写说明:** clean mathematical typography

### F16. mathematical-expression · PDF p.717 · `medium`

$$
g(0)
$$

- **原始转写:** `g(0)`
- **英文上下文:** just the constant point g(0), which does not go around
- **转写说明:** fragment, residual prose, or long multi-line expression

### F17. mathematical-expression · PDF p.717 · `medium`

$$
x \mapsto Ax
$$

- **原始转写:** `x ↦Ax`
- **英文上下文:** the map x ↦Ax is continuous, Brouwer’s theorem
- **转写说明:** fragment, residual prose, or long multi-line expression

### F18. equation-or-identity · PDF p.717 · `high`

$$
Ax = x
$$

- **原始转写:** `Ax = x`
- **英文上下文:** gives us an x such that Ax = x: this is the required
- **转写说明:** clean mathematical typography

### F19. mathematical-expression · PDF p.718 · `high`

$$
x \in f (x)
$$

- **原始转写:** `x ∈f (x)`
- **英文上下文:** x ∈f (x). Brouwer’s theorem is the special case where
- **转写说明:** clean mathematical typography


## 定理、命题与理论陈述

### T1. 定理 · PDF p.716-718 · `high`

**中文导读：** 这是“Brouwer’s Fixed Point Theorem”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> The fixed point theorem we have just proved is the onedimensional version of Brouwer’s fixed point theorem, which states that if B n is the unit ball of R n (that is, the set of all (x 1,..., x n) such that x 2 1 + · · · + x 2 n ⩽ 1) and f is a continuous function from B n to B n, then f must have a fixed point.

### T2. 定理 · PDF p.716-718 · `high`

**中文导读：** 这是“Brouwer’s Fixed Point Theorem”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> If we can prove that it cannot, then we will have contradicted the assumption that there is a continuous function from D to D with no fixed point, and thereby have proved Brouwer’s fixed point theorem in two dimensions.

### T3. 公式性陈述 · PDF p.716-718 · `medium`

**中文导读：** 这是“Brouwer’s Fixed Point Theorem”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> If there is a continuous retraction g from D to ∂D, then we can find continuous maps h : ∂D → D and g : D → ∂D such that g ◦ h is the identity on ∂D.

### T4. 公式性陈述 · PDF p.716-718 · `medium`

**中文导读：** 这是“Brouwer’s Fixed Point Theorem”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> (We let h be the map that takes a point of ∂D to itself and we let g be the continuous retraction.) Now continuous maps between topological spaces give rise to homomorphisms [I.3 §4.1] between their homology groups, in such a way that compositions go to compositions and identity maps go to identity maps.

### T5. 公式性陈述 · PDF p.716-718 · `medium`

**中文导读：** 这是“Brouwer’s Fixed Point Theorem”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> (That is, there is a functor [III.8] from the category [III.8] of topological spaces and continuous maps to the category of groups and group homomorphisms.) This means that there must be homomorphisms φ : Z →{0} and ψ : {0} → Z such that ψ ◦ φ is the identity on Z, which is obviously impossible.

### T6. 定理 · PDF p.716-718 · `high`

**中文导读：** 这是“Brouwer’s Fixed Point Theorem”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Both proofs generalize to higher dimensions: the second straightforwardly (once one knows how to compute homology groups of spheres), and the first via the notion of the degree of a continuous map from the n - sphere to itself, which is a higher-dimensional analogue of the notion of the number of times a map from the circle to itself “goes around the circle.” Brouwer’s fixed point theorem has many applications.

### T7. 定理 · PDF p.716-718 · `high`

**中文导读：** 这是“Brouwer’s Fixed Point Theorem”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Brouwer’s fixed point theorem can be used to show that every such matrix has an eigenvector [I.3 §4.3] with nonnegative entries and eigenvalue 1.

### T8. 定理 · PDF p.716-718 · `high`

**中文导读：** 这是“Brouwer’s Fixed Point Theorem”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Since the map x ↦ A x is continuous, Brouwer’s theorem gives us an x such that A x = x : this is the required eigenvector.

### T9. 定理 · PDF p.716-718 · `high`

**中文导读：** 这是“Brouwer’s Fixed Point Theorem”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> An extension of Brouwer’s theorem, called the Kakutani fixed point theorem, was used by John Nash to establish the existence of a “social equilibrium,” a state of affairs in which no household can individually improve its well-being by altering the amount that it consumes of various items.

### T10. 定理 · PDF p.716-718 · `high`

**中文导读：** 这是“Brouwer’s Fixed Point Theorem”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Kakutani’s theorem concerns functions that take points in a closed ball B n not to other points in B n but to subsets of B n.

### T11. 定理 · PDF p.716-718 · `high`

**中文导读：** 这是“Brouwer’s Fixed Point Theorem”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Fixed Point Theorems the theorem says that there must be some x such that x ∈ f (x).

### T12. 定理 · PDF p.716-718 · `high`

**中文导读：** 这是“Brouwer’s Fixed Point Theorem”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Brouwer’s theorem is the special case where each f (x) is a set with just one element.


## 数学概念清单

- **retraction — retraction** · PDF p.717
- **degree — degree** · PDF p.717
- **stochastic — stochastic** · PDF p.717
- **矩阵 — matrix** · PDF p.717
- **Kaku — Kaku-** · PDF p.717
- **tani 不动点定理 — tani fixed point theorem** · PDF p.717
- **subsets — subsets** · PDF p.717

## 展开的原书交叉引用

### R1. 范畴 (III.8)

- **对应英文:** Categories
- **图谱节点:** `concept-categories`
- **出现次数:** 2
- **证据 PDF 页:** 717
> 原文在 PDF 第 717 页显式引用“范畴（III.8）”。

### R2. Homomorphisms, Isomorphisms, and Automorphisms (I.3 §4.1)

- **对应英文:** Homomorphisms, Isomorphisms, and Automorphisms
- **图谱节点:** `section-article-i-3-some-fundamental-mathematical-definitions-4-1-homomorphisms-isomorphisms-and-automorphisms-6e68d91`
- **出现次数:** 1
- **证据 PDF 页:** 717
> 原文在 PDF 第 717 页显式引用“Homomorphisms, Isomorphisms, and Automorphisms（I.3 §4.1）”。

### R3. Eigenvalues and Eigenvectors (I.3 §4.3)

- **对应英文:** Eigenvalues and Eigenvectors
- **图谱节点:** `section-article-i-3-some-fundamental-mathematical-definitions-4-3-eigenvalues-and-eigenvectors-49008f3`
- **出现次数:** 1
- **证据 PDF 页:** 717
> 原文在 PDF 第 717 页显式引用“Eigenvalues and Eigenvectors（I.3 §4.3）”。

### R4. Homology Groups and the Cohomology Ring (IV.6 §4)

- **对应英文:** Homology Groups and the Cohomology Ring
- **图谱节点:** `section-field-algebraic-topology-4-homology-groups-and-the-cohomology-ring-66693a7`
- **出现次数:** 1
- **证据 PDF 页:** 717
> 原文在 PDF 第 717 页显式引用“Homology Groups and the Cohomology Ring（IV.6 §4）”。


## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
