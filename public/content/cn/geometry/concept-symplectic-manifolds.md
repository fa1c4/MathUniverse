---
id: concept-symplectic-manifolds
lang: cn
name: 辛流形
name_other: Symplectic Manifolds
name_cn: 辛流形
name_en: Symplectic Manifolds
kind: concept
kind_label: 数学概念
branch: geometry
branch_name: 几何
summary: 带闭合非退化二形式的偶维流形，是哈密顿力学的自然相空间。
summary_cn: 带闭合非退化二形式的偶维流形，是哈密顿力学的自然相空间。
summary_en: Symplectic Manifolds is presented as a central concept associated with Geometry. The knowledge card records its
  mathematical role, motivating questions, representative structure, and links to neighboring topics.
intuition: ''
objects:
- Gabriel P. Paternain
- 标准辛 form
- 辛
- 线性变换
- bilinear
- antisymmetric
- nondegenerate
- Darboux’s 定理
- smooth
- diffeomorphism
- Jacobian matrix
- canonical 变换
- Liouville’s theo
- momentum
- rem
- 相 plane
- vector 域
- evolution 映射
- area preserving
- 发散自由
- Hamiltonian
- man
- ifold
- 局部模型
- infinitesimal
- tangent vectors
- closed
- Kähler 流形
- 复流形
- 复流形
key_ideas: []
questions:
- 空间局部与整体怎样连接？
- 曲率如何控制形状？
section: III.88
book_page: 297
book_page_end: 301
pdf_page: 320
pdf_page_end: 324
author: Gabriel P. Paternain
status: null
status_cn: null
status_en: null
level: 2
value: 3.2
color: '#38bdf8'
keywords:
- 辛流形
- Symplectic Manifolds
- III.88
- 几何
- Geometry
- Gabriel P. Paternain
- 标准辛 form
- 辛
- 线性变换
- bilinear
- antisymmetric
- nondegenerate
- Darboux’s 定理
- smooth
- diffeomorphism
- Jacobian matrix
- canonical 变换
- Liouville’s theo
- momentum
- rem
- 相 plane
- vector 域
- evolution 映射
- area preserving
- 发散自由
- Hamiltonian
- man
- ifold
- 局部模型
- infinitesimal
- tangent vectors
- closed
- Kähler 流形
- 复流形
- 经典 Me的数学方法
- chanics
- 引言 Symplec
- tic 拓扑
source_synopsis_en: Symplectic Manifolds is presented as a central concept associated with Geometry. The knowledge card records
  its mathematical role, motivating questions, representative structure, and links to neighboring topics.
outline:
- number: '1'
  title_en: Symplectic Linear Algebra
  title_cn: 辛线性代数
  pdf_page: 320
  book_page: 297
- number: '2.1'
  title_en: Hamilton’s Equations
  title_cn: 哈密顿方程
  pdf_page: 321
  book_page: 298
- number: '2.2'
  title_en: Gromov’s Nonsqueezing Theorem
  title_cn: 格罗莫夫非挤压定理
  pdf_page: 322
  book_page: 299
- number: '3'
  title_en: Symplectic Manifolds
  title_cn: 辛流形
  pdf_page: 323
  book_page: 300
parent: null
parent_article: null
content_status: deep-source-theory-card
translation_quality: curated
source_kind: null
source_sha256: c76a6bda422cb801e2b256e00ed75bd2cef9f63ec3e254c650f12de8127f3897
source_character_count: null
content_path: cn/geometry/concept-symplectic-manifolds.md
relations:
- target: branch-geometry
  type: belongs_to
  label: 归属
  note: 辛流形在本图中主要归入几何。
  directed: true
  weight: 0.55
  hidden: true
  layer: curated
- target: field-mirror-symmetry
  type: dual_view
  label: 镜像对应
  note: 镜像对称把一侧的辛几何与另一侧的复几何对应。
  directed: true
  weight: 1.0
  hidden: false
  layer: curated
- target: concept-determinants
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“辛流形”显式引用“行列式（III.15）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 321
  count: 1
  evidence_en:
  - show that symplectic matrices A ∈ Sp ( 2 n) always have determinant [III.15] 1, and are thus volume preserving. However,
    the converse does not hold when n ⩾ 2.
- target: concept-differential-forms
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“辛流形”显式引用“微分形式与积分（III.16）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 323
  count: 1
  evidence_en:
  - plectic diffeomorphisms. In the language of differential forms [III.16], the map p ↦ ω p is an antisymmetric nondegenerate
    2-form, which can then be used
- target: field-differential-topology
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“辛流形”显式引用“微分拓扑（IV.7）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 323
  count: 1
  evidence_en:
  - Symplectic Manifolds Recall from differential topology [IV.7] that a manifold of dimension d is a topological space [III.90]
- target: section-article-i-3-some-fundamental-mathematical-definitions-5-3-differentiation-fb9ce5a
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“辛流形”显式引用“Differentiation（I.3 §5.3）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 322
  count: 1
  evidence_en:
  - (6) where ∇ H is the usual gradient [I.3 §5.3] of H and J was defined in (2). From (6), (1), and the antisymmetry
- target: result-ergodic
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“辛流形”显式引用“遍历定理（V.9）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 322
  count: 1
  evidence_en:
  - century and it was a driving force in the development of ergodic theory [V.9], which studies recurrence properties of
    measure-preserving transformations.
- target: section-article-i-3-some-fundamental-mathematical-definitions-6-2-euclidean-geometry-f2069ce
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“辛流形”显式引用“欧氏几何（I.3 §6.2）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 320
  count: 1
  evidence_en:
  - Just as riemannian geometry [I.3 §6.10] is based on euclidean geometry [I.3 §6.2], symplectic geometry is based on the
    geometry of the so-called linear
- target: section-article-i-3-some-fundamental-mathematical-definitions-5-6-holomorphic-functions-bc85223
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“辛流形”显式引用“Holomorphic Functions（I.3 §5.6）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 323
  count: 1
  evidence_en:
  - 'distance scales looks like regions of C n , with the transition functions required to be holomorphic [I.3 §5.6]. (A smooth
    map f : U ⊂ C n → C n is said to be holomor-'
- target: section-concept-lie-theory-1-lie-groups-cacc2b5
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“辛流形”显式引用“Lie Groups（III.48 §1）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 321
  count: 1
  evidence_en:
  - transformations of ( R 2 n , ω 0 ) is one of the classical lie groups [III.48 §1] and is denoted by Sp ( 2 n) . One can
    show that symplectic matrices A ∈ Sp ( 2 n) always have
- target: concept-projective-space
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“辛流形”显式引用“射影空间（III.72）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 323
  count: 1
  evidence_en:
  - tic manifolds include riemann surfaces [III.79], complex projective space [III.72], and cotangent bundles [IV.6 §5]. However,
    it is a wide open problem to deter-
- target: concept-riemann-surfaces
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“辛流形”显式引用“黎曼曲面（III.79）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 323
  count: 1
  evidence_en:
  - ger coordinates. Other important examples of symplectic manifolds include riemann surfaces [III.79], complex projective
    space [III.72], and cotangent bundles
- target: section-article-i-3-some-fundamental-mathematical-definitions-6-10-riemannian-metrics-47fe301
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“辛流形”显式引用“Riemannian Metrics（I.3 §6.10）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 320
  count: 1
  evidence_en:
  - Symplectic Linear Algebra Just as riemannian geometry [I.3 §6.10] is based on euclidean geometry [I.3 §6.2], symplectic
    geom-
- target: concept-topological-spaces
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“辛流形”显式引用“拓扑空间（III.90）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 323
  count: 1
  evidence_en:
  - Recall from differential topology [IV.7] that a manifold of dimension d is a topological space [III.90] such that each
    point has a neighborhood that is home-
- target: section-field-algebraic-topology-5-vector-bundles-and-characteristic-classes-fb52129
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“辛流形”显式引用“Vector Bundles and Characteristic Classes（IV.6 §5）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 323
  count: 1
  evidence_en:
  - plex projective space [III.72], and cotangent bundles [IV.6 §5]. However, it is a wide open problem to determine, given
    a compact manifold, whether it can be
math_content_version: 0.5.0
source_catalog_id: concept-symplectic-manifolds
definition_count: 10
theory_statement_count: 11
formula_count: 77
concept_marker_count: 34
expanded_reference_count: 13
formula_confidence:
  high: 60
  low: 11
  medium: 6
---

# 辛流形

> English: **Symplectic Manifolds**

## 概览

带闭合非退化二形式的偶维流形，是哈密顿力学的自然相空间。

## 知识地图坐标

- 类型：**数学概念**
- 分支：**几何**
- 原书位置：**III.88**
- 书中页码：**297**
- PDF 页码：**320**
- 作者：**Gabriel P. Paternain**

## 核心问题

- 空间局部与整体怎样连接？
- 曲率如何控制形状？

## 原文章节结构

- **1 辛线性代数** （PDF p.320）
- **2.1 哈密顿方程** （PDF p.321）
- **2.2 格罗莫夫非挤压定理** （PDF p.322）
- **3 辛流形** （PDF p.323）

## 直接联系

- **归属** → **几何**：辛流形在本图中主要归入几何。
- **镜像对应** → **镜像对称**：镜像对称把一侧的辛几何与另一侧的复几何对应。
- **书内交叉引用** → **行列式**：原书在“辛流形”中显式指向“行列式”（聚合 1 次）。
- **书内交叉引用** → **微分形式与积分**：原书在“辛流形”中显式指向“微分形式与积分”（聚合 1 次）。
- **书内交叉引用** → **微分拓扑**：原书在“辛流形”中显式指向“微分拓扑”（聚合 1 次）。
- **书内交叉引用** → **微分**：原书在“辛流形”中显式指向“微分”（聚合 1 次）。
- **书内交叉引用** → **遍历定理**：原书在“辛流形”中显式指向“遍历定理”（聚合 1 次）。
- **书内交叉引用** → **欧氏几何**：原书在“辛流形”中显式指向“欧氏几何”（聚合 1 次）。
- **书内交叉引用** → **全纯函数**：原书在“辛流形”中显式指向“全纯函数”（聚合 1 次）。
- **书内交叉引用** → **李群**：原书在“辛流形”中显式指向“李群”（聚合 1 次）。
- **书内交叉引用** → **射影空间**：原书在“辛流形”中显式指向“射影空间”（聚合 1 次）。
- **书内交叉引用** → **黎曼曲面**：原书在“辛流形”中显式指向“黎曼曲面”（聚合 1 次）。
- **书内交叉引用** → **黎曼度量**：原书在“辛流形”中显式指向“黎曼度量”（聚合 1 次）。
- **书内交叉引用** → **拓扑空间**：原书在“辛流形”中显式指向“拓扑空间”（聚合 1 次）。
- **书内交叉引用** → **向量丛与特征类**：原书在“辛流形”中显式指向“向量丛与特征类”（聚合 1 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# 辛流形：完整数学理论卡

> English: **Symplectic Manifolds**

## 来源与覆盖

- **原书位置:** III.88
- **数学分支:** geometry
- **定义陈述:** 10
- **理论陈述:** 11
- **公式:** 77
- **概念标记:** 34
- **显式引用:** 13

## 严谨定义与定义性陈述

### D1. 线性变换

- **英文术语:** linear transformation
- **证据位置:** PDF p.320-324; confidence `high`

**中文结构化表述：** 线性变换 的充要条件为：A T JA = J, where A T is the transpose of A 。

**原文严谨表述：**

> A linear map A : R 2 n → R 2 n that preserves the product ω 0 of any two vectors (that is, ω 0 (Av, Av ′) = ω 0 (v, v ′) for all v, v ′ ∈ R 2 n) is called a symplectic linear transformation; equivalently, a 2 n × 2 n matrix A is symplectic if and only if A T JA = J, where A T is the transpose of A.

### D2. 线性变换

- **英文术语:** linear transformation
- **证据位置:** PDF p.320-324; confidence `medium`

**中文结构化表述：** “线性变换”采用英文陈述中给出的记号。

**原文严谨表述：**

> The set of all symplectic linear transformations of (R 2 n, ω 0) is one of the classical lie groups [III.48 §1] and is denoted by Sp (2 n).

### D3. nondegenerate

- **英文术语:** nondegenerate
- **证据位置:** PDF p.320-324; confidence `medium`

**中文结构化表述：** “nondegenerate”的严格含义由下列英文陈述给出。

**原文严谨表述：**

> Finally, it is nondegenerate, which means that for every nonzero v there is a nonzero v ′ such that ω 0 (v, v ′) ≠ 0.

### D4. smooth

- **英文术语:** smooth
- **证据位置:** PDF p.320-324; confidence `high`

**中文结构化表述：** 当满足以下条件时，称该对象为“smooth”： it has continuous partial derivatives of all orders。

**原文严谨表述：**

> Recall that a map φ : (1) U → R 2 n is called smooth if it has continuous partial derivatives of all orders.

### D5. 线性变换

- **英文术语:** linear transformation
- **证据位置:** PDF p.320-324; confidence `medium`

**中文结构化表述：** 当满足以下条件时，称该对象为“线性变换”：, for every x ∈ U, the Jacobian matrix φ ′ (x) of first derivatives of φ is a symplectic linear transformation。

**原文严谨表述：**

> (2) A smooth nonlinear map φ : U → R 2 n is said to be symplectic if, for every x ∈ U, the Jacobian matrix φ ′ (x) of first derivatives of φ is a symplectic linear transformation.

### D6. 线性变换

- **英文术语:** linear transformation
- **证据位置:** PDF p.320-324; confidence `medium`

**中文结构化表述：** “线性变换”的严格含义由下列英文陈述给出。

**原文严谨表述：**

> Since symplectic linear transformations have determinant 1, we can conclude using several-variable calculus that a symplectic map is always locally volume preserving and locally invertible; roughly speaking, this means that the map φ : A → φ(A) is invertible whenever A is a sufficiently small subset of U, and φ(A) has the same volume as A.

### D7. vector 域

- **英文术语:** vector field
- **证据位置:** PDF p.320-324; confidence `medium`

**中文结构化表述：** “vector 域”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> If we define the momentum p as p = ml 2 q ˙, then we may transform this second-order differential equation into a first-order system in the phase plane R 2, namely d d t (q, p) = X(q, p), (3) R 2 is given by R 2 where the vector field X : → the formula X(q, p) = (p/ml 2, - mgl sin q).

### D8. 辛

- **英文术语:** symplectic
- **证据位置:** PDF p.320-324; confidence `medium`

**中文结构化表述：** “辛”的严格含义由下列英文陈述给出。

**原文严谨表述：**

> This means that we are looking for a symplectic map φ : U → V such that φ is a homeomorphism onto its image.

### D9. smooth

- **英文术语:** smooth
- **证据位置:** PDF p.320-324; confidence `medium`

**中文结构化表述：** “smooth”的严格含义由下列英文陈述给出。

**原文严谨表述：**

> This means that if ψ : U → R d and ϕ : V → R d are coordinate charts, then the transition function ψ ◦ ϕ - 1 between the open sets ϕ(U ∩ V) and ψ(U ∩ V) is smooth.

### D10. 复流形

- **英文术语:** complex manifold
- **证据位置:** PDF p.320-324; confidence `medium`

**中文结构化表述：** 当满足以下条件时，称该对象为“复流形”： each coordinate component of f(z 1,..., z n) is holomorphic in each variable z k.) On a complex manifold we can multiply tangent vectors by i。

**原文严谨表述：**

> (A smooth map f : U ⊂ C n → C n is said to be holomorphic if each coordinate component of f(z 1,..., z n) is holomorphic in each variable z k.) On a complex manifold we can multiply tangent vectors by i.


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. equation-or-identity · PDF p.320 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
= (q, p) and v^{′} = (q^{′}, p^{′})
```

- **原始转写:** `= (q, p) and v′= (q′, p′)`
- **英文上下文:** Gabriel P. Paternain Symplectic Linear Algebra
- **转写说明:** clean mathematical typography

### F2. equation-or-identity · PDF p.320 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
\omega _{0}(v, v^{′}) =
```

- **原始转写:** `ω0(v, v′) =`
- **英文上下文:** q = pq′-qp′. p′ p
- **转写说明:** expression appears truncated

### F3. equation-or-identity · PDF p.320 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
= pq^{′}-qp^{′}.
```

- **原始转写:** `= pq′-qp′.`
- **英文上下文:** q′ q ω0(v, v′) = det p′
- **转写说明:** clean mathematical typography

### F4. mathematical-expression · PDF p.321 · `high`

$$
(\mathbb{R}^{2 n}, \omega _{0})
$$

- **原始转写:** `(R2n, ω0)`
- **英文上下文:** Thus (R2n, ω0) is essentially the “only” linear symplec-
- **转写说明:** clean mathematical typography

### F5. mathematical-expression · PDF p.321 · `high`

$$
\mathbb{R}^{n} \times \mathbb{R}^{n}
$$

- **原始转写:** `Rn×Rn`
- **英文上下文:** If we split R2nup as Rn×Rn, then we can write a vec-
- **转写说明:** clean mathematical typography

### F6. equation-or-identity · PDF p.321 · `high`

$$
v = (q, p)
$$

- **原始转写:** `v = (q, p)`
- **英文上下文:** tor v in R2nas v = (q, p), where q and p each belong to
- **转写说明:** clean mathematical typography

### F7. mathematical-expression · PDF p.321 · `high`

$$
\omega _{0} :\mathbb{R}^{2 n} \times \mathbb{R}^{2 n} \to \mathbb{R}
$$

- **原始转写:** `ω0 : R2n× R2n→R`
- **英文上下文:** Rn. The standard symplectic form ω0 : R2n× R2n→R
- **转写说明:** clean mathematical typography

### F8. definition · PDF p.321 · `high`

$$
\omega _{0}(v, v^{\\text{prime}}) = p \cdot q^{\\text{prime}}-q \cdot p^{\\text{prime}},
$$

- **原始转写:** `ω0(v, v′) = p · q′-q · p′,`
- **英文上下文:** Rn. The standard symplectic form ω0 : R2n× R2n→R is defined by the formula where “·” denotes the usual inner product in Rn. Geometrically, ω0(v, v′) can be interpreted as the sum of
- **转写说明:** clean mathematical typography

### F9. mathematical-expression · PDF p.321 · `high`

$$
\omega _{0}(v, v^{\\text{prime}})
$$

- **原始转写:** `ω0(v, v′)`
- **英文上下文:** metrically, ω0(v, v′) can be interpreted as the sum of
- **转写说明:** clean mathematical typography

### F10. mathematical-expression · PDF p.321 · `high`

$$
U \subset \mathbb{R}^{2 n}
$$

- **原始转写:** `U ⊂R2n`
- **英文上下文:** Let U ⊂R2nbe an open set. Recall that a map φ :
- **转写说明:** clean mathematical typography

### F11. matrix · PDF p.321 · `high`

$$
\omega _{0}(v, v^{\\text{prime}}) = v^{\\text{prime}}\cdot Jv,
$$

- **原始转写:** `ω0(v, v′) = v′· Jv,`
- **英文上下文:** projections of v and v′to the qipi-planes. In terms of matrices, we can write where J is the 2n × 2n matrix
- **转写说明:** clean mathematical typography

### F12. definition · PDF p.321 · `high`

$$
U \to \mathbb{R}^{2 n}
$$

- **原始转写:** `U →R2n`
- **英文上下文:** U →R2nis called smooth if it has continuous partial
- **转写说明:** clean mathematical typography

### F13. matrix · PDF p.321 · `medium`

$$
n \times 2n
$$

- **原始转写:** `n × 2n`
- **英文上下文:** where J is the 2n × 2n matrix
- **转写说明:** fragment, residual prose, or long multi-line expression

### F14. matrix · PDF p.321 · `high`

$$
J = -I
$$

- **原始转写:** `J =-I`
- **英文上下文:** I and I is the n × n identity matrix. A linear map A : R2n→R2nthat preserves the prod-
- **转写说明:** clean mathematical typography

### F15. mathematical-expression · PDF p.321 · `high`

$$
\phi : U \to \mathbb{R}^{2 n}
$$

- **原始转写:** `φ : U →R2n`
- **英文上下文:** A smooth nonlinear map φ : U →R2nis said to
- **转写说明:** clean mathematical typography

### F16. mathematical-expression · PDF p.321 · `high`

$$
\phi ^{\\text{prime}}(x)
$$

- **原始转写:** `φ′(x)`
- **英文上下文:** φ′(x) of first derivatives of φ is a symplectic linear
- **转写说明:** clean mathematical typography

### F17. mathematical-expression · PDF p.321 · `high`

$$
A :\mathbb{R}^{2 n} \to \mathbb{R}^{2 n}
$$

- **原始转写:** `A : R2n→R2n`
- **英文上下文:** A linear map A : R2n→R2nthat preserves the prod-
- **转写说明:** clean mathematical typography

### F18. equation-or-identity · PDF p.321 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
\omega _{0}(Av, Av^{′}) =
```

- **原始转写:** `ω0(Av, Av′) =`
- **英文上下文:** uct ω0 of any two vectors (that is, ω0(Av, Av′) =
- **转写说明:** expression appears truncated

### F19. definition · PDF p.321 · `high`

$$
v, v^{\\text{prime}} \in \mathbb{R}^{2 n}
$$

- **原始转写:** `v, v′∈R2n`
- **英文上下文:** ω0(v, v′) for all v, v′∈R2n) is called a symplectic
- **转写说明:** clean mathematical typography

### F20. equation-or-identity · PDF p.321 · `high`

$$
JA = J
$$

- **原始转写:** `JA = J`
- **英文上下文:** A is symplectic if and only if ATJA = J, where AT
- **转写说明:** clean mathematical typography

### F21. mathematical-expression · PDF p.321 · `high`

$$
A \to \phi (A)
$$

- **原始转写:** `A →φ(A)`
- **英文上下文:** A →φ(A) is invertible whenever A is a sufficiently
- **转写说明:** clean mathematical typography

### F22. mathematical-expression · PDF p.321 · `medium`

$$
(2n)
$$

- **原始转写:** `(2n)`
- **英文上下文:** groups [III.48 §1] and is denoted by Sp(2n). One can
- **转写说明:** fragment, residual prose, or long multi-line expression

### F23. inequality · PDF p.321 · `high`

$$
n \ge 2.
$$

- **原始转写:** `n ⩾2.`
- **英文上下文:** ing. However, the converse does not hold when n ⩾2.
- **转写说明:** clean mathematical typography

### F24. mathematical-expression · PDF p.321 · `high`

$$
(q_{1}, q_{2}, p_{1}, p_{2}) \mapsto (aq_{1}, q_{2}/a, ap_{1}, p_{2}/a)
$$

- **原始转写:** `(q1, q2, p1, p2) ↦(aq1, q2/a, ap1, p2/a)`
- **英文上下文:** ing. However, the converse does not hold when n ⩾2. For instance, if n = 2, the linear map has determinant 1 for any a ≠0, but it is symplectic only if a2= 1.
- **转写说明:** clean mathematical typography

### F25. equation-or-identity · PDF p.321 · `high`

$$
a^{2} = 1.
$$

- **原始转写:** `a2= 1.`
- **英文上下文:** (q1, q2, p1, p2) ↦(aq1, q2/a, ap1, p2/a) has determinant 1 for any a ≠0, but it is symplectic The standard symplectic form ω0 has three properties worth noting. First, it is bilinear: the expression
- **转写说明:** clean mathematical typography

### F26. equation-or-identity · PDF p.321 · `high`

$$
\omega _{0}(v, v^{\\text{prime}}) = -\omega _{0}(v^{\\text{prime}}, v)
$$

- **原始转写:** `ω0(v, v′) = -ω0(v′, v)`
- **英文上下文:** ω0(v, v′) varies linearly in v when v′is held fixed, and vice versa. Second, it is antisymmetric: we have ular ω0(v, v) = 0. Finally, it is nondegenerate, which means that for every nonzero v there is a nonzero
- **转写说明:** clean mathematical typography

### F27. equation-or-identity · PDF p.321 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
\omega _{0}(v, v) =
```

- **原始转写:** `ω0(v, v) =`
- **英文上下文:** ular ω0(v, v) = 0. Finally, it is nondegenerate, which
- **转写说明:** expression appears truncated

### F28. mathematical-expression · PDF p.321 · `high`

$$
\omega _{0}(v, v^{\\text{prime}}) \ne
$$

- **原始转写:** `ω0(v, v′) ≠`
- **英文上下文:** v′such that ω0(v, v′) ≠0. The standard symplectic
- **转写说明:** clean mathematical typography

### F29. mathematical-expression · PDF p.321 · `high`

$$
t_{2} + g
$$

- **原始转写:** `t2 + g`
- **英文上下文:** at time t. The equation of motion is d2q lsin q = 0,
- **转写说明:** clean mathematical typography

### F30. equation-or-identity · PDF p.321 · `high`

$$
l\sin q = 0,
$$

- **原始转写:** `lsin q = 0,`
- **英文上下文:** d2q dt2 + g
- **转写说明:** clean mathematical typography

### F31. equation-or-identity · PDF p.322 · `high`

$$
p = ml^{2}q
$$

- **原始转写:** `p = ml2q`
- **英文上下文:** the momentum p as p = ml2q˙, then we may trans-
- **转写说明:** clean mathematical typography

### F32. transform · PDF p.322 · `high`

$$
t (q, p) = X(q, p),
$$

- **原始转写:** `t (q, p) = X(q, p),`
- **英文上下文:** properties of measure-preserving transformations. d (3) Symplectic maps or canonical transformations play
- **转写说明:** clean mathematical typography

### F33. equation-or-identity · PDF p.322 · `high`

$$
X(q, p) = (p/ml^{2}, -mgl \sin q)
$$

- **原始转写:** `X(q, p) = (p/ml2, -mgl sin q)`
- **英文上下文:** → one to replace a complicated system by an equivalent system that is simpler to analyze. to (3) with initial condition (q(0), p(0)). Then for any
- **转写说明:** clean mathematical typography

### F34. mathematical-expression · PDF p.322 · `high`

$$
(q(0), p(0)) \in \mathbb{R}^{2}
$$

- **原始转写:** `(q(0), p(0)) ∈R2`
- **英文上下文:** → one to replace a complicated system by an equivalent system that is simpler to analyze. to (3) with initial condition (q(0), p(0)). Then for any
- **转写说明:** clean mathematical typography

### F35. mathematical-expression · PDF p.322 · `medium`

$$
(q(t), p(t))
$$

- **原始转写:** `(q(t), p(t))`
- **英文上下文:** → one to replace a complicated system by an equivalent system that is simpler to analyze. to (3) with initial condition (q(0), p(0)). Then for any
- **转写说明:** fragment, residual prose, or long multi-line expression

### F36. mathematical-expression · PDF p.322 · `medium`

$$
(q(0), p(0))
$$

- **原始转写:** `(q(0), p(0))`
- **英文上下文:** to (3) with initial condition (q(0), p(0)). Then for any
- **转写说明:** fragment, residual prose, or long multi-line expression

### F37. mathematical-expression · PDF p.322 · `high`

$$
\mathbb{R}^{2} \to \mathbb{R}^{2}
$$

- **原始转写:** `R2→R2`
- **英文上下文:** 2.2 fixed time t we obtain an evolution map (or flow) φt : What is the difference between a symplectic map and a has the remarkable property of being area preserving.
- **转写说明:** clean mathematical typography

### F38. equation-or-identity · PDF p.322 · `high`

$$
\phi _{t}(q(0), p(0)) = (q(t), p(t))
$$

- **原始转写:** `φt(q(0), p(0)) = (q(t), p(t))`
- **英文上下文:** 2.2 fixed time t we obtain an evolution map (or flow) φt : What is the difference between a symplectic map and a has the remarkable property of being area preserving.
- **转写说明:** clean mathematical typography

### F39. equation-or-identity · PDF p.322 · `high`

$$
p (-mgl \sin q) = 0.
$$

- **原始转写:** `p (-mgl sin q) = 0.`
- **英文上下文:** ml2 + d other using a symplectic map. This means that we are dq looking for a symplectic map φ : U →V such that φ
- **转写说明:** clean mathematical typography

### F40. mathematical-expression · PDF p.322 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
ml2 +
```

- **原始转写:** `ml2 +`
- **英文上下文:** d p other using a symplectic map. This means that we are dp (-mgl sin q) = 0.
- **转写说明:** expression appears truncated

### F41. mathematical-expression · PDF p.322 · `high`

$$
\phi : U \to V
$$

- **原始转写:** `φ : U →V`
- **英文上下文:** looking for a symplectic map φ : U →V such that φ
- **转写说明:** clean mathematical typography

### F42. mathematical-expression · PDF p.322 · `high`

$$
(\mathbb{R}^{2}, \omega _{0}).
$$

- **原始转写:** `(R2, ω0).`
- **英文上下文:** is a homeomorphism onto its image. We know such a In fact, for every time t, φt is a symplectic map on φ must be volume preserving, so we clearly have the restriction that the volume of U should be at most
- **转写说明:** clean mathematical typography

### F43. inequality · PDF p.322 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
B(R) = {x \in \mathbb{R}^{2 n} : |x| <
```

- **原始转写:** `B(R) = {x ∈R2n: |x| <`
- **英文上下文:** the volume of V, but is this restriction all that matwith finitely many degrees of freedom can be reformulated in a similar fashion, so that the evolution R}, which has radius R and center at the origin, and
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F44. inequality · PDF p.322 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
+_{1} q\frac{2}{2}< r 2},
```

- **原始转写:** `1+ q22< r 2},`
- **英文上下文:** Gromov’s Nonsqueezing Theorem C(r) = {(q, p) ∈R2n: q2 Z(r) = {(q, p) ∈R2n: q2 1+ p2
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F45. equation-or-identity · PDF p.322 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
C(r) = {(q, p) \in \mathbb{R}^{2 n} : q^{2}
```

- **原始转写:** `C(r) = {(q, p) ∈R2n: q2`
- **英文上下文:** are volume preserving. The preservation of volume by Gromov’s Nonsqueezing Theorem 1+ q2 2< r 2},
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F46. mathematical-expression · PDF p.322 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
H :\mathbb{R}^{2 n} \to
```

- **原始转写:** `H : R2n→`
- **英文上下文:** 170 years ago. Given any smooth function H : R2n→
- **转写说明:** clean mathematical typography

### F47. equation-or-identity · PDF p.322 · `high`

$$
t = \partial H
$$

- **原始转写:** `t= ∂H`
- **英文上下文:** symplectic map dqi, i = 1,..., n,
- **转写说明:** clean mathematical typography

### F48. equation-or-identity · PDF p.322 · `high`

$$
i = 1,..., n,
$$

- **原始转写:** `i = 1,..., n,`
- **英文上下文:** dt= ∂H, (4) (q, p) ↦(aq1, aq2, q3,..., qn, p1/a, p2/a, p3,..., pn)
- **转写说明:** clean mathematical typography

### F49. mathematical-expression · PDF p.322 · `high`

$$
(q, p) \mapsto (aq_{1}, aq_{2}, q_{3},..., q_{n}, p_{1}/a, p_{2}/a, p_{3},..., p_{n})
$$

- **原始转写:** `(q, p) ↦(aq1, aq2, q3,..., qn, p1/a, p2/a, p3,..., pn)`
- **英文上下文:** i = 1,..., n, (4) ∂pi will do the trick when a is sufficiently small and pos-
- **转写说明:** clean mathematical typography

### F50. equation-or-identity · PDF p.322 · `high`

$$
dt = -\partial p\partial H^{i}
$$

- **原始转写:** `dt= -∂p∂Hi`
- **英文上下文:** (4) (q, p) ↦(aq1, aq2, q3,..., qn, p1/a, p2/a, p3,..., pn) dpi,
- **转写说明:** clean mathematical typography

### F51. equation-or-identity · PDF p.322 · `high`

$$
\partial q_{i} i = 1,..., n,
$$

- **原始转写:** `∂qii = 1,..., n,`
- **英文上下文:** dpi, instead we consider the infinite-volume cylinder will (under some mild growth assumptions on H, which
- **转写说明:** clean mathematical typography

### F52. inequality · PDF p.322 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
+_{1} p\frac{2}{1}< r 2}.
```

- **原始转写:** `1+ p12< r 2}.`
- **英文上下文:** 2< r 2}, Z(r) = {(q, p) ∈R2n: q2
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F53. equation-or-identity · PDF p.322 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
Z(r) = {(q, p) \in \mathbb{R}^{2 n} : q^{2}
```

- **原始转写:** `Z(r) = {(q, p) ∈R2n: q2`
- **英文上下文:** 1+ q2 2< r 2}, 1+ p2 1< r 2}.
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F54. mathematical-expression · PDF p.322 · `high`

$$
(\mathbb{R}^{2 n}, \omega _{0})
$$

- **原始转写:** `(R2n, ω0)`
- **英文上下文:** R2n→R2n, which are symplectic maps on (R2n, ω0) for
- **转写说明:** clean mathematical typography

### F55. mathematical-expression · PDF p.322 · `high`

$$
\mathbb{R}^{2 n} \to \mathbb{R}^{2 n}
$$

- **原始转写:** `R2n→R2n`
- **英文上下文:** R2n→R2n, which are symplectic maps on (R2n, ω0) for
- **转写说明:** clean mathematical typography

### F56. mathematical-expression · PDF p.322 · `high`

$$
(q, p) \mapsto (aq_{1}, q_{2}/a, q_{3},..., q_{n}, ap_{1}, p_{2}/a, p_{3},..., p_{n}).
$$

- **原始转写:** `(q, p) ↦(aq1, q2/a, q3,..., qn, ap1, p2/a, p3,..., pn).`
- **英文上下文:** We could try with a similar linear map like every time t. To see the connection with the symplectic form ω0, observe that we may rewrite (4) and (5) in the following equivalent form:
- **转写说明:** clean mathematical typography

### F57. equation-or-identity · PDF p.322 · `high`

$$
t= J\nabla H(x),
$$

- **原始转写:** `t= J∇H(x),`
- **英文上下文:** and for a small it embeds B(R) into Z(r). However, it dx (6) is symplectic only if a = 1, so it will give a symplectic
- **转写说明:** clean mathematical typography

### F58. mathematical-expression · PDF p.322 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
\omega _{0}(\phi ^{′}
```

- **原始转写:** `ω0(φ′`
- **英文上下文:** theorem of Gromov from 1985 asserts that it is not is symplectic for every t (the main trick is to compute t(x)v, φ′ t(x)v′) in t and check
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F59. mathematical-expression · PDF p.322 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
(x)v, \phi _{t}\frac{′}{t}(x)v^{′}) in t
```

- **原始转写:** `t(x)v, φ′t(x)v′) in t`
- **英文上下文:** is symplectic for every t (the main trick is to compute the derivative of ω0(φ′ possible to find such a map. that it equals zero).
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F60. transform · PDF p.323 · `high`

$$
J :\mathbb{R}^{2 n} \to \mathbb{R}^{2 n}
$$

- **原始转写:** `J : R2n→R2n`
- **英文上下文:** then the linear transformation J : R2n→R2nbecomes
- **转写说明:** clean mathematical typography

### F61. mathematical-expression · PDF p.323 · `high`

$$
\psi : U \to \mathbb{R}^{d}
$$

- **原始转写:** `ψ : U →Rd`
- **英文上下文:** tions” are smooth. This means that if ψ : U →Rdand
- **转写说明:** clean mathematical typography

### F62. mathematical-expression · PDF p.323 · `high`

$$
\varphi : V \to \mathbb{R}^{d}
$$

- **原始转写:** `ϕ : V →Rd`
- **英文上下文:** ϕ : V →Rdare coordinate charts, then the transition
- **转写说明:** clean mathematical typography

### F63. transform · PDF p.323 · `high`

$$
J : (z_{1},..., z_{n}) \mapsto (iz_{1},..., iz_{n}).
$$

- **原始转写:** `J : (z1,..., zn) ↦(iz1,..., izn).`
- **英文上下文:** then the linear transformation J : R2n→R2nbecomes the operation of multiplication by i: Thus the identity (1) relates the symplectic structure (as given by ω0), the complex structure (as given by J),
- **转写说明:** clean mathematical typography

### F64. mathematical-expression · PDF p.323 · `high`

$$
\psi ◦\varphi ^{- 1}
$$

- **原始转写:** `ψ ◦ϕ-1`
- **英文上下文:** function ψ ◦ϕ-1between the open sets ϕ(U ∩V) and
- **转写说明:** clean mathematical typography

### F65. mathematical-expression · PDF p.323 · `medium`

$$
\varphi (U \cap V)
$$

- **原始转写:** `ϕ(U ∩V)`
- **英文上下文:** function ψ ◦ϕ-1between the open sets ϕ(U ∩V) and
- **转写说明:** fragment, residual prose, or long multi-line expression

### F66. definition · PDF p.323 · `medium`

$$
\psi (U \cap V)
$$

- **原始转写:** `ψ(U ∩V)`
- **英文上下文:** ϕ : V →Rdare coordinate charts, then the transition function ψ ◦ϕ-1between the open sets ϕ(U ∩V) and A symplectic manifold is defined similarly, but now the local model is the linear symplectic space (R2n, ω0).
- **转写说明:** fragment, residual prose, or long multi-line expression

### F67. mathematical-expression · PDF p.323 · `high`

$$
(\mathbb{R}^{2 n}, \omega _{0}).
$$

- **原始转写:** `(R2n, ω0).`
- **英文上下文:** the local model is the linear symplectic space (R2n, ω0).
- **转写说明:** clean mathematical typography

### F68. mathematical-expression · PDF p.323 · `high`

$$
f : U \subset \mathbb{C}^{n} \to \mathbb{C}^{n}
$$

- **原始转写:** `f : U ⊂Cn→Cn`
- **英文上下文:** (A smooth map f : U ⊂Cn→Cnis said to be holomor-
- **转写说明:** clean mathematical typography

### F69. mathematical-expression · PDF p.323 · `high`

$$
f(z_{1},..., z_{n})
$$

- **原始转写:** `f(z1,..., zn)`
- **英文上下文:** phic if each coordinate component of f(z1,..., zn) is
- **转写说明:** clean mathematical typography

### F70. mathematical-expression · PDF p.323 · `high`

$$
(\mathbb{R}^{2 n}, \omega _{0})
$$

- **原始转写:** `(R2n, ω0)`
- **英文上下文:** Of course, any open set in (R2n, ω0) is a symplectic
- **转写说明:** clean mathematical typography

### F71. equation-or-identity · PDF p.323 · `high`

$$
v_{p} = -v
$$

- **原始转写:** `pv = -v`
- **英文上下文:** fold we can multiply tangent vectors by i. This gives us at each point p ∈M a linear map Jp such that J2 for all tangent vectors v at p. A Kähler manifold is a complex manifold M with a symplectic structure ω
- **转写说明:** clean mathematical typography

### F72. mathematical-expression · PDF p.323 · `high`

$$
x, y \in \mathbb{R}^{2 n}
$$

- **原始转写:** `x, y ∈R2n`
- **英文上下文:** points x, y ∈R2nare equivalent if x -y has inte-
- **转写说明:** clean mathematical typography

### F73. mathematical-expression · PDF p.323 · `high`

$$
g_{p}(v, v^{\\text{prime}})
$$

- **原始转写:** `gp(v, v′)`
- **英文上下文:** an inner product gp(v, v′) of any two tangent vectors
- **转写说明:** clean mathematical typography

### F74. equation-or-identity · PDF p.323 · `high`

$$
\omega _{p}(v, v^{\\text{prime}}) = g_{p}(v^{\\text{prime}}, J_{p}v).
$$

- **原始转写:** `ωp(v, v′) = gp(v′, Jpv).`
- **英文上下文:** v, v′at p); these two structures are linked together by the analogue of (1), namely Examples of Kähler manifolds include complex vector spaces Cn, Riemann surfaces, and complex projective
- **转写说明:** clean mathematical typography

### F75. mathematical-expression · PDF p.323 · `high`

$$
\omega _{0}(v, v^{\\text{prime}})
$$

- **原始转写:** `ω0(v, v′)`
- **英文上下文:** “area” ω0(v, v′) to any parallelogram in the space R2n.
- **转写说明:** clean mathematical typography

### F76. mathematical-expression · PDF p.323 · `high`

$$
\omega _{p}(v, v^{\\text{prime}})
$$

- **原始转写:** `ωp(v, v′)`
- **英文上下文:** area ωp(v, v′), but only to infinitesimal parallelograms
- **转写说明:** clean mathematical typography

### F77. mathematical-expression · PDF p.323 · `high`

$$
p \mapsto \omega _{p}
$$

- **原始转写:** `p ↦ωp`
- **英文上下文:** tial forms [III.16], the map p ↦ωp is an antisym-
- **转写说明:** clean mathematical typography


## 定理、命题与理论陈述

### T1. 公式性陈述 · PDF p.320-324 · `medium`

**中文导读：** 这是“辛流形”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Symplectic Linear Algebra Just as riemannian geometry [I.3 §6.10] is based on euclidean geometry [I.3 §6.2], symplectic geometry is based on the geometry of the so-called linear symplectic space (R 2 n, ω 0). = (q, p) and v ′ = (q ′, p ′) Given two vectors v in the plane R 2, the signed area ω 0 (v, v ′) of the parallelogram spanned by v and v ′ is given by the formula q ′ q = pq ′ - qp ′. ω 0 (v, v ′) = det p ′ p It can also be written using matrices and inner products as ω 0 (v, v ′) = v ′ · Jv, where J is the 2 × 2 matrix J =. - 1 If a linear transformation A : R 2 → R 2 is area preserving and orientation preserving, then ω 0 (Av, Av ′) = ω 0 (v, v ′) for every v and v ′.

### T2. 公式性陈述 · PDF p.320-324 · `medium`

**中文导读：** 这是“辛流形”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> The standard symplectic form ω 0 : R 2 n × R 2 n → R is defined by the formula ω 0 (v, v ′) = p · q ′ - q · p ′, where “ · ” denotes the usual inner product in R n.

### T3. 公式性陈述 · PDF p.320-324 · `medium`

**中文导读：** 这是“辛流形”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> In terms of matrices, we can write ω 0 (v, v ′) = v ′ · Jv, where J is the 2 n × 2 n matrix I J = - I and I is the n × n identity matrix.

### T4. 定理 · PDF p.320-324 · `high`

**中文导读：** 这是“辛流形”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> (This is a special case of Darboux’s theorem.) Thus (R 2 n, ω 0) is essentially the “only” linear symplectic geometry in 2 n dimensions.

### T5. 定理 · PDF p.320-324 · `high`

**中文导读：** 这是“辛流形”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> In fact, Gromov’s nonsqueezing theorem (see below) shows how striking this difference can be.

### T6. 公式性陈述 · PDF p.320-324 · `medium`

**中文导读：** 这是“辛流形”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> If we define the momentum p as p = ml 2 q ˙, then we may transform this second-order differential equation into a first-order system in the phase plane R 2, namely d d t (q, p) = X(q, p), (3) R 2 is given by R 2 where the vector field X : → the formula X(q, p) = (p/ml 2, - mgl sin q).

### T7. 定理 · PDF p.320-324 · `high`

**中文导读：** 这是“辛流形”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> The preservation of volume by Hamiltonian systems (a result known as Liouville’s theorem) attracted considerable attention in the nineteenth century and it was a driving force in the development of ergodic theory [V.9], which studies recurrence properties of measure-preserving transformations.

### T8. 定理 · PDF p.320-324 · `high`

**中文导读：** 这是“辛流形”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> 2.2 Gromov’s Nonsqueezing Theorem What is the difference between a symplectic map and a volume-preserving map?

### T9. 定理 · PDF p.320-324 · `high`

**中文导读：** 这是“辛流形”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> One is tempted to think that if R > r, then there should still be a nonlinear symplectic embedding squeezing B(R) into Z(r), but a remarkable theorem of Gromov from 1985 asserts that it is not possible to find such a map.

### T10. 定理 · PDF p.320-324 · `high`

**中文导读：** 这是“辛流形”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Mathematical Concepts sical theorem of Darboux asserts that this abstract definition is equivalent to the more concrete definition using coordinate charts.

### T11. 公式性陈述 · PDF p.320-324 · `medium`

**中文导读：** 这是“辛流形”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Thus the identity (1) relates the symplectic structure (as given by ω 0), the complex structure (as given by J), and the Riemannian structure (as given by the dot product “ · ”).


## 数学概念清单

- **Gabriel P. Paternain — Gabriel P. Paternain** · PDF p.320
- **标准辛 form — standard symplectic form** · PDF p.321
- **辛 — symplectic** · PDF p.321
- **线性变换 — linear transformation** · PDF p.321
- **bilinear — bilinear** · PDF p.321
- **antisymmetric — antisymmetric** · PDF p.321
- **nondegenerate — nondegenerate** · PDF p.321
- **Darboux’s 定理 — Darboux’s theorem** · PDF p.321
- **smooth — smooth** · PDF p.321
- **diffeomorphism — diffeomorphism** · PDF p.321
- **Jacobian matrix — Jacobian matrix** · PDF p.321
- **canonical 变换 — canonical transformations** · PDF p.321
- **Liouville’s theo — Liouville’s theo-** · PDF p.322
- **momentum — momentum** · PDF p.322
- **rem — rem** · PDF p.322
- **相 plane — phase plane** · PDF p.322
- **vector 域 — vector field** · PDF p.322
- **evolution 映射 — evolution map** · PDF p.322
- **area preserving — area preserving** · PDF p.322
- **发散自由 — divergence free** · PDF p.322
- **Hamiltonian — Hamiltonian** · PDF p.322
- **man — man-** · PDF p.323
- **ifold — ifold** · PDF p.323
- **局部模型 — local model** · PDF p.323
- **infinitesimal — infinitesimal** · PDF p.323
- **tangent vectors — tangent vectors** · PDF p.323
- **closed — closed** · PDF p.323
- **Kähler 流形 — Kähler manifolds** · PDF p.323
- **复流形 — complex manifolds** · PDF p.323
- **复流形 — complex manifold** · PDF p.323
- **经典 Me的数学方法 — Mathematical Methods of Classical Me-** · PDF p.323
- **chanics — chanics** · PDF p.323
- **引言 Symplec — Introduction to Symplec-** · PDF p.323
- **tic 拓扑 — tic Topology** · PDF p.323

## 展开的原书交叉引用

### R1. Differentiation (I.3 §5.3)

- **对应英文:** Differentiation
- **图谱节点:** `section-article-i-3-some-fundamental-mathematical-definitions-5-3-differentiation-fb9ce5a`
- **出现次数:** 1
- **证据 PDF 页:** 322
> 原文在 PDF 第 322 页显式引用“Differentiation（I.3 §5.3）”。

### R2. Holomorphic Functions (I.3 §5.6)

- **对应英文:** Holomorphic Functions
- **图谱节点:** `section-article-i-3-some-fundamental-mathematical-definitions-5-6-holomorphic-functions-bc85223`
- **出现次数:** 1
- **证据 PDF 页:** 323
> 原文在 PDF 第 323 页显式引用“Holomorphic Functions（I.3 §5.6）”。

### R3. Riemannian Metrics (I.3 §6.10)

- **对应英文:** Riemannian Metrics
- **图谱节点:** `section-article-i-3-some-fundamental-mathematical-definitions-6-10-riemannian-metrics-47fe301`
- **出现次数:** 1
- **证据 PDF 页:** 320
> 原文在 PDF 第 320 页显式引用“Riemannian Metrics（I.3 §6.10）”。

### R4. 欧氏几何 (I.3 §6.2)

- **对应英文:** Euclidean Geometry
- **图谱节点:** `section-article-i-3-some-fundamental-mathematical-definitions-6-2-euclidean-geometry-f2069ce`
- **出现次数:** 1
- **证据 PDF 页:** 320
> 原文在 PDF 第 320 页显式引用“欧氏几何（I.3 §6.2）”。

### R5. 行列式 (III.15)

- **对应英文:** Determinants
- **图谱节点:** `concept-determinants`
- **出现次数:** 1
- **证据 PDF 页:** 321
> 原文在 PDF 第 321 页显式引用“行列式（III.15）”。

### R6. 微分形式与积分 (III.16)

- **对应英文:** Differential Forms and Integration
- **图谱节点:** `concept-differential-forms`
- **出现次数:** 1
- **证据 PDF 页:** 323
> 原文在 PDF 第 323 页显式引用“微分形式与积分（III.16）”。

### R7. Lie Groups (III.48 §1)

- **对应英文:** Lie Groups
- **图谱节点:** `section-concept-lie-theory-1-lie-groups-cacc2b5`
- **出现次数:** 1
- **证据 PDF 页:** 321
> 原文在 PDF 第 321 页显式引用“Lie Groups（III.48 §1）”。

### R8. 射影空间 (III.72)

- **对应英文:** Projective Space
- **图谱节点:** `concept-projective-space`
- **出现次数:** 1
- **证据 PDF 页:** 323
> 原文在 PDF 第 323 页显式引用“射影空间（III.72）”。

### R9. 黎曼曲面 (III.79)

- **对应英文:** Riemann Surfaces
- **图谱节点:** `concept-riemann-surfaces`
- **出现次数:** 1
- **证据 PDF 页:** 323
> 原文在 PDF 第 323 页显式引用“黎曼曲面（III.79）”。

### R10. 拓扑空间 (III.90)

- **对应英文:** Topological Spaces
- **图谱节点:** `concept-topological-spaces`
- **出现次数:** 1
- **证据 PDF 页:** 323
> 原文在 PDF 第 323 页显式引用“拓扑空间（III.90）”。

### R11. Vector Bundles and Characteristic Classes (IV.6 §5)

- **对应英文:** Vector Bundles and Characteristic Classes
- **图谱节点:** `section-field-algebraic-topology-5-vector-bundles-and-characteristic-classes-fb52129`
- **出现次数:** 1
- **证据 PDF 页:** 323
> 原文在 PDF 第 323 页显式引用“Vector Bundles and Characteristic Classes（IV.6 §5）”。

### R12. 微分拓扑 (IV.7)

- **对应英文:** Differential Topology
- **图谱节点:** `field-differential-topology`
- **出现次数:** 1
- **证据 PDF 页:** 323
> 原文在 PDF 第 323 页显式引用“微分拓扑（IV.7）”。

### R13. 遍历定理 (V.9)

- **对应英文:** Ergodic Theorems
- **图谱节点:** `result-ergodic`
- **出现次数:** 1
- **证据 PDF 页:** 322
> 原文在 PDF 第 322 页显式引用“遍历定理（V.9）”。


## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
