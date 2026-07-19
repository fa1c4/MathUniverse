---
id: section-concept-symplectic-manifolds-1-symplectic-linear-algebra-83832e4
lang: cn
name: 辛线性代数
name_other: Symplectic Linear Algebra
name_cn: 辛线性代数
name_en: Symplectic Linear Algebra
kind: section
kind_label: 原文章节
branch: geometry
branch_name: 几何
summary: 本节围绕“辛线性代数”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“辛流形”以及几何知识体系中的位置。
summary_cn: 本节围绕“辛线性代数”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“辛流形”以及几何知识体系中的位置。
summary_en: Within “Symplectic Manifolds,” this section develops the topic's definitions, questions, examples, and conceptual
  relationships for “Symplectic Linear Algebra.” It is indexed as part of Geometry and connected to the source hierarchy and
  every explicit cross-reference detected in the book.
intuition: ''
objects:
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
key_ideas: []
questions:
- 空间局部与整体怎样连接？
- 曲率如何控制形状？
- 几何对象如何分类？
section: III.88 §1
book_page: 297
book_page_end: 298
pdf_page: 320
pdf_page_end: 321
author: Gabriel P. Paternain
status: null
status_cn: null
status_en: null
level: 3
value: 2.45
color: '#38bdf8'
keywords:
- 辛线性代数
- Symplectic Linear Algebra
- III.88 §1
- 辛流形
- Symplectic Manifolds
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
source_synopsis_en: ''
outline: []
parent: concept-symplectic-manifolds
parent_article: concept-symplectic-manifolds
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: 1302e8d7c60631cc65aba4bfa059f5d4745a88266553cd89cba1829f7adf125a
source_character_count: 4939
content_path: cn/geometry/section-concept-symplectic-manifolds-1-symplectic-linear-algebra-83832e4.md
relations:
- target: concept-symplectic-manifolds
  type: belongs_to
  label: 归属
  note: “辛线性代数”是“辛流形”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: concept-determinants
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“辛线性代数”显式引用“行列式（III.15）”，聚合 1 次。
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
- target: section-article-i-3-some-fundamental-mathematical-definitions-6-2-euclidean-geometry-f2069ce
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“辛线性代数”显式引用“欧氏几何（I.3 §6.2）”，聚合 1 次。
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
- target: section-concept-lie-theory-1-lie-groups-cacc2b5
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“辛线性代数”显式引用“Lie Groups（III.48 §1）”，聚合 1 次。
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
- target: section-article-i-3-some-fundamental-mathematical-definitions-6-10-riemannian-metrics-47fe301
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“辛线性代数”显式引用“Riemannian Metrics（I.3 §6.10）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 320
  count: 1
  evidence_en:
  - Just as riemannian geometry [I.3 §6.10] is based on euclidean geometry [I.3 §6.2], symplectic geom-
math_content_version: 0.5.0
source_catalog_id: section-concept-symplectic-manifolds-1-symplectic-linear-algebra-83832e4
definition_count: 6
theory_statement_count: 5
formula_count: 28
concept_marker_count: 11
expanded_reference_count: 4
formula_confidence:
  high: 23
  low: 3
  medium: 2
---

# 辛线性代数

> English: **Symplectic Linear Algebra**

## 概览

本节围绕“辛线性代数”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“辛流形”以及几何知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**几何**
- 原书位置：**III.88 §1**
- 书中页码：**297**
- PDF 页码：**320**
- 作者：**Gabriel P. Paternain**
- 所属文章：**辛流形** / Symplectic Manifolds

## 核心问题

- 空间局部与整体怎样连接？
- 曲率如何控制形状？
- 几何对象如何分类？

## 直接联系

- **归属** → **辛流形**：“辛线性代数”是“辛流形”之下的原文章节节点。
- **书内交叉引用** → **行列式**：原书在“辛线性代数”中显式指向“行列式”（聚合 1 次）。
- **书内交叉引用** → **欧氏几何**：原书在“辛线性代数”中显式指向“欧氏几何”（聚合 1 次）。
- **书内交叉引用** → **李群**：原书在“辛线性代数”中显式指向“李群”（聚合 1 次）。
- **书内交叉引用** → **黎曼度量**：原书在“辛线性代数”中显式指向“黎曼度量”（聚合 1 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# Symplectic Linear Algebra：完整数学理论卡

> English: **Symplectic Linear Algebra**

## 来源与覆盖

- **原书位置:** III.88 §1
- **数学分支:** geometry
- **定义陈述:** 6
- **理论陈述:** 5
- **公式:** 28
- **概念标记:** 11
- **显式引用:** 4

## 严谨定义与定义性陈述

### D1. 线性变换

- **英文术语:** linear transformation
- **证据位置:** PDF p.320-321; confidence `high`

**中文结构化表述：** 线性变换 的充要条件为：A T JA = J, where A T is the transpose of A 。

**原文严谨表述：**

> A linear map A : R 2 n → R 2 n that preserves the product ω 0 of any two vectors (that is, ω 0 (Av, Av ′) = ω 0 (v, v ′) for all v, v ′ ∈ R 2 n) is called a symplectic linear transformation; equivalently, a 2 n × 2 n matrix A is symplectic if and only if A T JA = J, where A T is the transpose of A.

### D2. 线性变换

- **英文术语:** linear transformation
- **证据位置:** PDF p.320-321; confidence `medium`

**中文结构化表述：** “线性变换”采用英文陈述中给出的记号。

**原文严谨表述：**

> The set of all symplectic linear transformations of (R 2 n, ω 0) is one of the classical lie groups [III.48 §1] and is denoted by Sp (2 n).

### D3. nondegenerate

- **英文术语:** nondegenerate
- **证据位置:** PDF p.320-321; confidence `medium`

**中文结构化表述：** “nondegenerate”的严格含义由下列英文陈述给出。

**原文严谨表述：**

> Finally, it is nondegenerate, which means that for every nonzero v there is a nonzero v ′ such that ω 0 (v, v ′) ≠ 0.

### D4. smooth

- **英文术语:** smooth
- **证据位置:** PDF p.320-321; confidence `high`

**中文结构化表述：** 当满足以下条件时，称该对象为“smooth”： it has continuous partial derivatives of all orders。

**原文严谨表述：**

> Recall that a map φ : (1) U → R 2 n is called smooth if it has continuous partial derivatives of all orders.

### D5. 线性变换

- **英文术语:** linear transformation
- **证据位置:** PDF p.320-321; confidence `medium`

**中文结构化表述：** 当满足以下条件时，称该对象为“线性变换”：, for every x ∈ U, the Jacobian matrix φ ′ (x) of first derivatives of φ is a symplectic linear transformation。

**原文严谨表述：**

> (2) A smooth nonlinear map φ : U → R 2 n is said to be symplectic if, for every x ∈ U, the Jacobian matrix φ ′ (x) of first derivatives of φ is a symplectic linear transformation.

### D6. 线性变换

- **英文术语:** linear transformation
- **证据位置:** PDF p.320-321; confidence `medium`

**中文结构化表述：** “线性变换”的严格含义由下列英文陈述给出。

**原文严谨表述：**

> Since symplectic linear transformations have determinant 1, we can conclude using several-variable calculus that a symplectic map is always locally volume preserving and locally invertible; roughly speaking, this means that the map φ : A → φ(A) is invertible whenever A is a sufficiently small subset of U, and φ(A) has the same volume as A.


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


## 定理、命题与理论陈述

### T1. 公式性陈述 · PDF p.320-321 · `medium`

**中文导读：** 这是“Symplectic Linear Algebra”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Just as riemannian geometry [I.3 §6.10] is based on euclidean geometry [I.3 §6.2], symplectic geometry is based on the geometry of the so-called linear symplectic space (R 2 n, ω 0). = (q, p) and v ′ = (q ′, p ′) Given two vectors v in the plane R 2, the signed area ω 0 (v, v ′) of the parallelogram spanned by v and v ′ is given by the formula q ′ q = pq ′ - qp ′. ω 0 (v, v ′) = det p ′ p It can also be written using matrices and inner products as ω 0 (v, v ′) = v ′ · Jv, where J is the 2 × 2 matrix J =. - 1 If a linear transformation A : R 2 → R 2 is area preserving and orientation preserving, then ω 0 (Av, Av ′) = ω 0 (v, v ′) for every v and v ′.

### T2. 公式性陈述 · PDF p.320-321 · `medium`

**中文导读：** 这是“Symplectic Linear Algebra”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> The standard symplectic form ω 0 : R 2 n × R 2 n → R is defined by the formula ω 0 (v, v ′) = p · q ′ - q · p ′, where “ · ” denotes the usual inner product in R n.

### T3. 公式性陈述 · PDF p.320-321 · `medium`

**中文导读：** 这是“Symplectic Linear Algebra”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> In terms of matrices, we can write ω 0 (v, v ′) = v ′ · Jv, where J is the 2 n × 2 n matrix I J = - I and I is the n × n identity matrix.

### T4. 定理 · PDF p.320-321 · `high`

**中文导读：** 这是“Symplectic Linear Algebra”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> (This is a special case of Darboux’s theorem.) Thus (R 2 n, ω 0) is essentially the “only” linear symplectic geometry in 2 n dimensions.

### T5. 定理 · PDF p.320-321 · `high`

**中文导读：** 这是“Symplectic Linear Algebra”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> In fact, Gromov’s nonsqueezing theorem (see below) shows how striking this difference can be.


## 数学概念清单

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

## 展开的原书交叉引用

### R1. Riemannian Metrics (I.3 §6.10)

- **对应英文:** Riemannian Metrics
- **图谱节点:** `section-article-i-3-some-fundamental-mathematical-definitions-6-10-riemannian-metrics-47fe301`
- **出现次数:** 1
- **证据 PDF 页:** 320
> 原文在 PDF 第 320 页显式引用“Riemannian Metrics（I.3 §6.10）”。

### R2. 欧氏几何 (I.3 §6.2)

- **对应英文:** Euclidean Geometry
- **图谱节点:** `section-article-i-3-some-fundamental-mathematical-definitions-6-2-euclidean-geometry-f2069ce`
- **出现次数:** 1
- **证据 PDF 页:** 320
> 原文在 PDF 第 320 页显式引用“欧氏几何（I.3 §6.2）”。

### R3. 行列式 (III.15)

- **对应英文:** Determinants
- **图谱节点:** `concept-determinants`
- **出现次数:** 1
- **证据 PDF 页:** 321
> 原文在 PDF 第 321 页显式引用“行列式（III.15）”。

### R4. Lie Groups (III.48 §1)

- **对应英文:** Lie Groups
- **图谱节点:** `section-concept-lie-theory-1-lie-groups-cacc2b5`
- **出现次数:** 1
- **证据 PDF 页:** 321
> 原文在 PDF 第 321 页显式引用“Lie Groups（III.48 §1）”。


## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
