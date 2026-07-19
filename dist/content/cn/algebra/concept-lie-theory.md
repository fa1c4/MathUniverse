---
id: concept-lie-theory
lang: cn
name: 李理论
name_other: Lie Theory
name_cn: 李理论
name_en: Lie Theory
kind: concept
kind_label: 数学概念
branch: algebra
branch_name: 代数
summary: 研究连续对称性的李群、李代数及其表示。
summary_cn: 研究连续对称性的李群、李代数及其表示。
summary_en: Lie Theory is presented as a central concept associated with Algebra. The knowledge card records its mathematical
  role, motivating questions, representative structure, and links to neighboring topics.
intuition: ''
objects:
- Mark Ronan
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
- Lie 代数
- just
- commutator
- Lie bracket
- Jacobi identity
- 是
- Baker-Campbell-Hausdorff
- 公式
- 复
- complexification
- real forms
- simple
- sim
- ple
- semisimple
- Levi subalgebra
- radical
key_ideas: []
questions:
- 对象具有怎样的结构？
- 怎样分类对称性？
section: III.48
book_page: 229
book_page_end: 234
pdf_page: 252
pdf_page_end: 257
author: Mark Ronan
status: null
status_cn: null
status_en: null
level: 2
value: 3.2
color: '#f472b6'
keywords:
- 李理论
- Lie Theory
- III.48
- 代数
- Algebra
- Mark Ronan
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
- Lie 代数
- just
- commutator
- Lie bracket
- Jacobi identity
- 是
- Baker-Campbell-Hausdorff
- 公式
- 复
- complexification
- real forms
- simple
- sim
- ple
- semisimple
- Levi subalgebra
- radical
- 根
- vectors
- rank
- Abelian
- Cartan subalgebra
- 根空间
- Killing form
- Weyl 群
- 根系统
- Dynkin diagrams
- simple 根
- 经典李代数
- 经典李群
source_synopsis_en: Lie Theory is presented as a central concept associated with Algebra. The knowledge card records its mathematical
  role, motivating questions, representative structure, and links to neighboring topics.
outline:
- number: '1'
  title_en: Lie Groups
  title_cn: 李群
  pdf_page: 252
  book_page: 229
- number: '2'
  title_en: Lie Algebras
  title_cn: 李代数
  pdf_page: 254
  book_page: 231
- number: '3'
  title_en: Classification
  title_cn: 分类
  pdf_page: 255
  book_page: 232
parent: null
parent_article: null
content_status: deep-source-theory-card
translation_quality: curated
source_kind: null
source_sha256: 5aab4831b035afc7f9ff8d606c066015f90c93a41a14ece68c156653ebb8485b
source_character_count: null
content_path: cn/algebra/concept-lie-theory.md
relations:
- target: branch-algebra
  type: belongs_to
  label: 归属
  note: 李理论在本图中主要归入代数。
  directed: true
  weight: 0.55
  hidden: true
  layer: curated
- target: concept-representations
  type: studied_by
  label: 由其研究
  note: 李群和李代数的结构常通过其表示来理解。
  directed: true
  weight: 1.0
  hidden: false
  layer: curated
- target: concept-determinants
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“李理论”显式引用“行列式（III.15）”，聚合 1 次。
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
- target: concept-exp-log
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“李理论”显式引用“指数函数与对数函数（III.25）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 255
  count: 1
  evidence_en:
  - More precisely, every element A of the Lie group can be written as an exponential [III.25] exp (X) of an element X of
    the Lie algebra. For example, if the Lie group
- target: result-fundamental-algebra
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“李理论”显式引用“代数基本定理（V.13）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 256
  count: 1
  evidence_en:
  - tion requires the fundamental theorem of algebra [V.13], which is why we need to work with complex Lie algebras.)
- target: section-concept-rings-ideals-modules-2-ideals-df68032
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“李理论”显式引用“Ideals（III.81 §2）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 255
  count: 1
  evidence_en:
  - connected normal subgroups, and a Lie algebra is simple if it contains no proper ideals [III.81 §2]. In this sense, the
    Lie group SL n ( C ) and its Lie algebra sl n ( C )
- target: result-quintic
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“李理论”显式引用“五次方程不可根式求解（V.21）”，聚合 2 次。
  directed: true
  weight: 0.48
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 253
  - 256
  count: 2
  evidence_en:
  - Lie groups were introduced by sophus lie [VI.53] in order to create an analogue of galois theory [V.21] for differential
    equations. Lie groups that consist of
  - able Lie algebras, which are related to the concept of a solvable group [V.21] in group theory, are difficult to classify,
    but in many applications one can restrict atten-
- target: section-article-i-3-some-fundamental-mathematical-definitions-6-9-manifolds-and-differential-geometry-43c7fd5
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“李理论”显式引用“Manifolds and Differential Geometry（I.3 §6.9）”，聚合 1 次。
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
- target: concept-permutation-groups
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“李理论”显式引用“置换群（III.68）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 257
  count: 1
  evidence_en:
  - For example, the Weyl group of type A n is isomorphic to the symmetric group [III.68] S n + 1 , and one can take s 1 ,
    . . . , s n to be the transpositions ( 1 2 ), ( 2 3 ) ,
- target: section-field-geometric-group-theory-2-presenting-groups-15df424
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“李理论”显式引用“Presenting Groups（IV.10 §2）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 257
  count: 1
  evidence_en:
  - III. Mathematical Concepts where m ij is the order of s i s j (see [IV.10 §2] for a discussion of generators and relations).
    These orders are
- target: section-article-i-3-some-fundamental-mathematical-definitions-6-7-projective-geometry-137b1a2
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“李理论”显式引用“Projective Geometry（I.3 §6.7）”，聚合 1 次。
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
  note: 原书从“李理论”显式引用“四元数、八元数与赋范除代数（III.76）”，聚合 1 次。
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
  note: 原书从“李理论”显式引用“拓扑空间（III.90）”，聚合 1 次。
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
- target: field-vertex-operator-algebras
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“李理论”显式引用“顶点算子代数（IV.17）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 257
  count: 1
  evidence_en:
  - algebras arise in several areas of physics (such as are described in vertex operator algebras [IV.17]) and algebraic combinatorics.
math_content_version: 0.5.0
source_catalog_id: concept-lie-theory
definition_count: 14
theory_statement_count: 14
formula_count: 49
concept_marker_count: 43
expanded_reference_count: 12
formula_confidence:
  high: 42
  medium: 3
  low: 4
---

# 李理论

> English: **Lie Theory**

## 概览

研究连续对称性的李群、李代数及其表示。

## 知识地图坐标

- 类型：**数学概念**
- 分支：**代数**
- 原书位置：**III.48**
- 书中页码：**229**
- PDF 页码：**252**
- 作者：**Mark Ronan**

## 核心问题

- 对象具有怎样的结构？
- 怎样分类对称性？

## 原文章节结构

- **1 李群** （PDF p.252）
- **2 李代数** （PDF p.254）
- **3 分类** （PDF p.255）

## 直接联系

- **归属** → **代数**：李理论在本图中主要归入代数。
- **由其研究** → **表示**：李群和李代数的结构常通过其表示来理解。
- **书内交叉引用** → **行列式**：原书在“李理论”中显式指向“行列式”（聚合 1 次）。
- **书内交叉引用** → **指数函数与对数函数**：原书在“李理论”中显式指向“指数函数与对数函数”（聚合 1 次）。
- **书内交叉引用** → **代数基本定理**：原书在“李理论”中显式指向“代数基本定理”（聚合 1 次）。
- **书内交叉引用** → **理想**：原书在“李理论”中显式指向“理想”（聚合 1 次）。
- **书内交叉引用** → **五次方程不可根式求解**：原书在“李理论”中显式指向“五次方程不可根式求解”（聚合 2 次）。
- **书内交叉引用** → **流形与微分几何**：原书在“李理论”中显式指向“流形与微分几何”（聚合 1 次）。
- **书内交叉引用** → **置换群**：原书在“李理论”中显式指向“置换群”（聚合 1 次）。
- **书内交叉引用** → **用生成元与关系展示群**：原书在“李理论”中显式指向“用生成元与关系展示群”（聚合 1 次）。
- **书内交叉引用** → **射影几何**：原书在“李理论”中显式指向“射影几何”（聚合 1 次）。
- **书内交叉引用** → **四元数、八元数与赋范除代数**：原书在“李理论”中显式指向“四元数、八元数与赋范除代数”（聚合 1 次）。
- **书内交叉引用** → **拓扑空间**：原书在“李理论”中显式指向“拓扑空间”（聚合 1 次）。
- **书内交叉引用** → **顶点算子代数**：原书在“李理论”中显式指向“顶点算子代数”（聚合 1 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# 李理论：完整数学理论卡

> English: **Lie Theory**

## 来源与覆盖

- **原书位置:** III.48
- **数学分支:** algebra
- **定义陈述:** 14
- **理论陈述:** 14
- **公式:** 49
- **概念标记:** 43
- **显式引用:** 12

## 严谨定义与定义性陈述

### D1. simple

- **英文术语:** simple
- **证据位置:** PDF p.252-257; confidence `medium`

**中文结构化表述：** “simple”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> One of the simplest “continuous” groups is the group SO (2), which consists of all rotations of the plane R 2 about the origin.

### D2. 群

- **英文术语:** group
- **证据位置:** PDF p.252-257; confidence `medium`

**中文结构化表述：** “群”的严格含义由下列英文陈述给出。

**原文严谨表述：**

> Roughly speaking, this means that it is a group in which one can meaningfully define the concept of a smooth curve (that is, a curve that is not just continuous but differentiable as well).

### D3. Lie 群

- **英文术语:** Lie group
- **证据位置:** PDF p.252-257; confidence `medium`

**中文结构化表述：** 当满足以下条件时，称该对象为“Lie 群”： they can, the Lie group is said to be connected 。

**原文严谨表述：**

> (The most obvious such path would be given in parametric form by R (1 - t)θ + tϕ, as t goes from 0 to 1.) It is not always the case that every pair of points in a Lie group can be connected by a path: when they can, the Lie group is said to be connected.

### D4. Lie 群

- **英文术语:** Lie group
- **证据位置:** PDF p.252-257; confidence `medium`

**中文结构化表述：** “Lie 群”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> An example of a Lie group that is not connected is O (2), which consists of SO (2) together with all reflections of the plane about lines through the origin.

### D5. Lie 群

- **英文术语:** Lie group
- **证据位置:** PDF p.252-257; confidence `high`

**中文结构化表述：** “Lie 群”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> Lie groups that consist of invertible linear transformations of R n or C n, like the examples above, are called linear Lie groups, and they are an important subclass.

### D6. Lie 群

- **英文术语:** Lie group
- **证据位置:** PDF p.252-257; confidence `medium`

**中文结构化表述：** “Lie 群”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> For linear Lie groups it is fairly easy to work out what terms such as “continuous,” “differentiable,” or “smooth” should mean.

### D7. 一般线性群

- **英文术语:** general linear group
- **证据位置:** PDF p.252-257; confidence `high`

**中文结构化表述：** “一般线性群”按英文陈述中的等式、集合或公理条件定义。

**原文严谨表述：**

> For instance, the general linear group GL n (R) is defined to be the group of all invertible linear transformations from R n to R n.

### D8. Lie 群

- **英文术语:** Lie group
- **证据位置:** PDF p.252-257; confidence `medium`

**中文结构化表述：** “Lie 群”的严格含义由下列英文陈述给出。

**原文严谨表述：**

> Many important examples of Lie groups are finite dimensional, which roughly means that they can be described using a finite number of continuous parameters.

### D9. Lie bracket

- **英文术语:** Lie bracket
- **证据位置:** PDF p.252-257; confidence `high`

**中文结构化表述：** 原文将该对象命名为“Lie bracket”；严格条件见英文陈述。

**原文严谨表述：**

> This quantity [X, Y] is called the Lie bracket of X and Y.

### D10. Lie bracket

- **英文术语:** Lie bracket
- **证据位置:** PDF p.252-257; confidence `medium`

**中文结构化表述：** “Lie bracket”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> Mathematical Concepts where the missing terms consist of a moderately complicated infinite series involving the Lie bracket.

### D11. Lie 代数

- **英文术语:** Lie algebra
- **证据位置:** PDF p.252-257; confidence `high`

**中文结构化表述：** 原文将该对象命名为“Lie 代数”；严格条件见英文陈述。

**原文严谨表述：**

> A Lie algebra in which [X, Y] = 0 for any two elements X and Y is called Abelian.

### D12. 根空间

- **英文术语:** root spaces
- **证据位置:** PDF p.252-257; confidence `medium`

**中文结构化表述：** “根空间”的严格含义由下列英文陈述给出。

**原文严谨表述：**

> What this means is that a complement to h can be split up into onedimensional components g α, known as root spaces, that are invariant under the action of h.

### D13. Cartan subalgebra

- **英文术语:** Cartan subalgebra
- **证据位置:** PDF p.252-257; confidence `high`

**中文结构化表述：** 原文将该对象命名为“Cartan subalgebra”；严格条件见英文陈述。

**原文严谨表述：**

> (To make the notion of “perpendicular” precise, one needs to define a special inner product on the Cartan subalgebra, known as the Killing form, but we shall not discuss this here.) The group generated by these reflections is called the Weyl group of the Lie algebra.

### D14. Lie 代数

- **英文术语:** Lie algebra
- **证据位置:** PDF p.252-257; confidence `high`

**中文结构化表述：** 原文将该对象命名为“Lie 代数”；严格条件见英文陈述。

**原文严谨表述：**

> The root vectors form what is called a root system, and the geometric properties mentioned above allow one to classify all root systems, and hence all complex semisimple Lie algebras.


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

### F6. mathematical-expression · PDF p.254 · `high`

$$
(_{n}\mathbb{C})
$$

- **原始转写:** `n(C)`
- **英文上下文:** general linear group GLn(C) is the space of all n × n
- **转写说明:** clean mathematical typography

### F7. equation-or-identity · PDF p.254 · `high`

$$
(I + ϵX) = 1 + ϵ
$$

- **原始转写:** `(I + ϵX) = 1 + ϵ`
- **英文上下文:** trace zero. This is because det(I + ϵX) = 1 + ϵ tr X, up
- **转写说明:** clean mathematical typography

### F8. mathematical-expression · PDF p.254 · `high`

$$
ϵ \mapsto I + ϵX
$$

- **原始转写:** `ϵ ↦I + ϵX`
- **英文上下文:** to errors of size ϵ2, so if ϵ ↦I + ϵX is a path in the
- **转写说明:** clean mathematical typography

### F9. mathematical-expression · PDF p.254 · `high`

$$
A \approx I +ϵX
$$

- **原始转写:** `A ≈I +ϵX`
- **英文上下文:** very close to the identity. Then we can write A ≈I +ϵX
- **转写说明:** clean mathematical typography

### F10. equation-or-identity · PDF p.254 · `high`

$$
B = I + ϵY
$$

- **原始转写:** `B = I + ϵY`
- **英文上下文:** I + ϵX and B = I + ϵY for some very small positive ϵ
- **转写说明:** clean mathematical typography

### F11. mathematical-expression · PDF p.254 · `high`

$$
I + ϵX
$$

- **原始转写:** `I + ϵX`
- **英文上下文:** I + ϵX and B = I + ϵY for some very small positive ϵ
- **转写说明:** clean mathematical typography

### F12. mathematical-expression · PDF p.254 · `high`

$$
B \approx I + ϵY
$$

- **原始转写:** `B ≈I + ϵY`
- **英文上下文:** and B ≈I + ϵY for some very small ϵ and some ele-
- **转写说明:** clean mathematical typography

### F13. matrix · PDF p.254 · `high`

$$
AB = I + ϵ(X + Y) + ϵ^{2}XY
$$

- **原始转写:** `AB = I + ϵ(X + Y) + ϵ2XY`
- **英文上下文:** and two fixed matrices X and Y, then ments X and Y of the Lie algebra g. A little matrix algebra shows that the commutator ABA-1B-1of A and B, which is the element of G that measures the extent to
- **转写说明:** clean mathematical typography

### F14. mathematical-expression · PDF p.254 · `high`

$$
ABA^{- 1} B^{- 1}
$$

- **原始转写:** `ABA-1B-1`
- **英文上下文:** bra shows that the commutator ABA-1B-1of A and B,
- **转写说明:** clean mathematical typography

### F15. equation-or-identity · PDF p.254 · `high`

$$
BA = I + ϵ(X + Y) + ϵ^{2}YX.
$$

- **原始转写:** `BA = I + ϵ(X + Y) + ϵ2YX.`
- **英文上下文:** and which A and B fail to commute, can be approximated by I + ϵ2[X, Y], where [X, Y] = XY -YX. This quantity Thus, if we ignore the terms containing ϵ2, we see
- **转写说明:** clean mathematical typography

### F16. definition · PDF p.254 · `high`

$$
I + ϵ^{2}[X, Y], \text{where} [X, Y] = XY -YX
$$

- **原始转写:** `I + ϵ2[X, Y], where [X, Y] = XY -YX`
- **英文上下文:** which A and B fail to commute, can be approximated BA = I + ϵ(X + Y) + ϵ2YX. Thus, if we ignore the terms containing ϵ2, we see [X, Y] is called the Lie bracket of X and Y. Informally, it
- **转写说明:** clean mathematical typography

### F17. equation-or-identity · PDF p.254 · `high`

$$
[X, Y] = -[Y, X]
$$

- **原始转写:** `[X, Y] = -[Y, X]`
- **英文上下文:** such as the antisymmetric identity [X, Y] = -[Y, X]
- **转写说明:** clean mathematical typography

### F18. equation-or-identity · PDF p.254 · `high`

$$
[[X, Y], Z] + [[Y, Z], X] + [[Z, X], Y] = 0.
$$

- **原始转写:** `[[X, Y], Z] + [[Y, Z], X] + [[Z, X], Y] = 0.`
- **英文上下文:** to the example of the airplane pilot, an element of the axioms, but we shall not focus on the abstract approach
- **转写说明:** clean mathematical typography

### F19. mathematical-expression · PDF p.254 · `high`

$$
ϵ \mapsto R_{ϵ}
$$

- **原始转写:** `ϵ ↦Rϵ`
- **英文上下文:** curves ϵ ↦Rϵ in G that pass through the identity ele-
- **转写说明:** clean mathematical typography

### F20. mathematical-expression · PDF p.255 · `medium`

$$
[\cdot, \cdot ]
$$

- **原始转写:** `[·, ·]`
- **英文上下文:** erates the bracket operation [·, ·] on its Lie algebra
- **转写说明:** fragment, residual prose, or long multi-line expression

### F21. mathematical-expression · PDF p.255 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
(\theta +2\pi )).
```

- **原始转写:** `(θ+2π)).`
- **英文上下文:** sentation is not unique, since exp(iθ) = exp(i(θ+2π)).
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F22. mathematical-expression · PDF p.255 · `high`

$$
(_{n}\mathbb{C})
$$

- **原始转写:** `n(C)`
- **英文上下文:** bras: that is, Lie algebras such as sln(C) that have
- **转写说明:** clean mathematical typography

### F23. mathematical-expression · PDF p.255 · `high`

$$
I +1
$$

- **原始转写:** `I +1`
- **英文上下文:** be described by the familiar formula n nX.
- **转写说明:** clean mathematical typography

### F24. limit · PDF p.255 · `high`

$$
(X) = \lim_{n \to \infty}
$$

- **原始转写:** `(X) = limn→∞`
- **英文上下文:** nX. For more abstract Lie groups, the exponential is best described in the language of ordinary differential equa-
- **转写说明:** clean mathematical typography

### F25. equation-or-identity · PDF p.255 · `high`

$$
te^{tX} = Xe^{tX}
$$

- **原始转写:** `tetX = XetX`
- **英文上下文:** tions,1using a suitable generalization of the identity d from single-variable calculus. However, owing to the noncommutativity of the Lie group, it is not quite
- **转写说明:** clean mathematical typography

### F26. mathematical-expression · PDF p.255 · `high`

$$
(X + Y)
$$

- **原始转写:** `(X + Y)`
- **英文上下文:** true that exp(X + Y) equals exp(X) exp(Y); instead,
- **转写说明:** clean mathematical typography

### F27. equation-or-identity · PDF p.255 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
(X) \exp(Y) = \exp(X + Y +^{1}
```

- **原始转写:** `(X) exp(Y) = exp(X + Y +1`
- **英文上下文:** the correct identity is the Baker-Campbell-Hausdorff formula 2[X, Y] + · · ·), 1. Indeed, Lie groups and Lie algebras are an excellent tool for
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F28. mathematical-expression · PDF p.255 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
[X, Y]_{2} + \cdot \cdot \cdot ),
```

- **原始转写:** `2[X, Y] + · · ·),`
- **英文上下文:** formula exp(X) exp(Y) = exp(X + Y +1 1. Indeed, Lie groups and Lie algebras are an excellent tool for describing the algebraic aspects of ordinary and partial differential
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F29. mathematical-expression · PDF p.256 · `high`

$$
(n + 1) \times (n + 1)
$$

- **原始转写:** `(n + 1) × (n + 1)`
- **英文上下文:** theory. It comprises all (n + 1) × (n + 1) matrices of
- **转写说明:** clean mathematical typography

### F30. equation-or-identity · PDF p.256 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
=_{n + 1} n_{+} \oplus h \oplus n_{-},
```

- **原始转写:** `n+1 = n+ ⊕h ⊕n-,`
- **英文上下文:** trace zero, and splits as a direct sum in the following way: where h is the set of diagonal matrices of trace zero, and n+ and n-are, respectively, the sets of upper and
- **转写说明:** clean mathematical typography

### F31. mathematical-expression · PDF p.256 · `high`

$$
\langle e_{i} -e_{j}, X\rangle
$$

- **原始转写:** `⟨ei -ej, X⟩`
- **英文上下文:** as ⟨ei -ej, X⟩. We refer to the vectors ei -ej as root
- **转写说明:** clean mathematical typography

### F32. mathematical-expression · PDF p.256 · `high`

$$
e_{i} -e_{j}
$$

- **原始转写:** `ei -ej`
- **英文上下文:** as ⟨ei -ej, X⟩. We refer to the vectors ei -ej as root
- **转写说明:** clean mathematical typography

### F33. equation-or-identity · PDF p.256 · `high`

$$
[X, Y] = XY -YX
$$

- **原始转写:** `[X, Y] = XY -YX`
- **英文上下文:** so their Lie bracket [X, Y] = XY -YX is 0. In other
- **转写说明:** clean mathematical typography

### F34. equation-or-identity · PDF p.256 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
[X, Y] =
```

- **原始转写:** `[X, Y] =`
- **英文上下文:** words, if X and Y belong to h, then [X, Y] = 0. A Lie
- **转写说明:** expression appears truncated

### F35. mathematical-expression · PDF p.256 · `high`

$$
s_{\beta}(\alpha )
$$

- **原始转写:** `sβ(α)`
- **英文上下文:** must be a third root vector sβ(α), where sβ is the reflec-
- **转写说明:** clean mathematical typography

### F36. equation-or-identity · PDF p.256 · `high`

$$
[X, Y] = (X_{ii} -X_{jj} )Y.
$$

- **原始转写:** `[X, Y] = (Xii -Xjj)Y.`
- **英文上下文:** that [X, Y] also lies in gij. In fact, simple roots. Every root is a linear combination of simple roots with coefficients that are either all nonnegative or all nonpositive. The nature of the bond (or lack
- **转写说明:** clean mathematical typography

### F37. mathematical-expression · PDF p.256 · `high`

$$
X_{ii} -X_{jj}
$$

- **原始转写:** `Xii -Xjj`
- **英文上下文:** tion and 0 elsewhere, then Xii -Xjj can be rewritten
- **转写说明:** clean mathematical typography

### F38. mathematical-expression · PDF p.257 · `high`

$$
(i) s_{i}s_{j}
$$

- **原始转写:** `(i) sisj`
- **英文上下文:** (i) sisj has order 2 if there is no bond;
- **转写说明:** clean mathematical typography

### F39. mathematical-expression · PDF p.257 · `high`

$$
S_{n + 1}
$$

- **原始转写:** `Sn+1`
- **英文上下文:** phic to the symmetric group [III.68] Sn+1, and one
- **转写说明:** clean mathematical typography

### F40. inequality · PDF p.257 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
\le i \le n
```

- **原始转写:** `⩽i ⩽n`
- **英文上下文:** are ei-ei+1 for 1 ⩽i ⩽n, going from left to right on the
- **转写说明:** clean mathematical typography

### F41. mathematical-expression · PDF p.257 · `high`

$$
e_{i}-e_{i + 1}
$$

- **原始转写:** `ei-ei+1`
- **英文上下文:** are ei-ei+1 for 1 ⩽i ⩽n, going from left to right on the
- **转写说明:** clean mathematical typography

### F42. mathematical-expression · PDF p.257 · `high`

$$
..., (n n + 1)
$$

- **原始转写:** `..., (n n + 1)`
- **英文上下文:**..., (n n + 1). Notice that the Dynkin diagrams for the
- **转写说明:** clean mathematical typography

### F43. mathematical-expression · PDF p.257 · `high`

$$
(_{n + 1}\mathbb{R}),
$$

- **原始转写:** `n+1(R),`
- **英文上下文:** spond to the classical Lie algebras, of which sln+1(R),
- **转写说明:** clean mathematical typography

### F44. mathematical-expression · PDF p.257 · `medium`

$$
(2n)
$$

- **原始转写:** `(2n)`
- **英文上下文:** so(2n + 1), sp(2n), and so(2n) are real forms. These
- **转写说明:** fragment, residual prose, or long multi-line expression

### F45. mathematical-expression · PDF p.257 · `high`

$$
(2n + 1),
$$

- **原始转写:** `(2n + 1),`
- **英文上下文:** so(2n + 1), sp(2n), and so(2n) are real forms. These
- **转写说明:** clean mathematical typography

### F46. mathematical-expression · PDF p.257 · `high`

$$
(2n+1)
$$

- **原始转写:** `(2n+1)`
- **英文上下文:** SLn+1(R), SO(2n+1), Sp(2n), and SO(2n), respectively.
- **转写说明:** clean mathematical typography

### F47. mathematical-expression · PDF p.257 · `high`

$$
(_{n + 1}\mathbb{R})
$$

- **原始转写:** `n+1(R)`
- **英文上下文:** SLn+1(R), SO(2n+1), Sp(2n), and SO(2n), respectively.
- **转写说明:** clean mathematical typography

### F48. equation-or-identity · PDF p.257 · `high`

$$
\dim\dim\dim\dim\dim\dim\dim\dim D A C G B E E E F\frac{n}{n}\frac{n}{n}\frac{2}{4}\frac{6}{7}_{8} = = = = = = = = = n n n n 2 4 6 7 8 + + + + + + + + + 12 48 72 126 240 n(n 2 2 2nnn(n = = =\frac{2}{2} = = + 14 52 78== - 133 248 n( n( 1,,,1) =)22,. =nn n(n + + n( 1 12 +),),n 2 -),1),
$$

- **原始转写:** `dimdimdimdimdimdimdimdim D A C G B E E E Fnnnn24678 = = = = = = = = = n n n n 2 4 6 7 8 + + + + + + + + + 12 48 72 126 240 n(n 2 2 2nnn(n = = =22 = = + 14 52 78== - 133 248 n(n(1,,,1) =)22,. =nn n(n + + n(1 12 +),),n 2 -),1),`
- **英文上下文:** dim g = the rank of g + the number of roots. Here are the dimensions of the simple Lie algebras: Each node of the diagram corresponds to a simple root, and hence to a reflection across the hyperplane
- **转写说明:** clean mathematical typography

### F49. equation-or-identity · PDF p.257 · `high`

$$
(s_{i}s_{j})^{m ij} = 1,
$$

- **原始转写:** `(sisj)mij= 1,`
- **英文上下文:** W is generated by elements si of order 2, subject only to the relations III. Mathematical Concepts where mij is the order of sisj (see [IV.10 §2] for a dis-
- **转写说明:** clean mathematical typography


## 定理、命题与理论陈述

### T1. 公式性陈述 · PDF p.252-257 · `medium`

**中文导读：** 这是“李理论”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> If we write R θ for the counterclockwise rotation by θ, then the group operation is given by R θ R ϕ = R θ + ϕ, where R 2 π is understood to equal R 0, the identity element of the group.

### T2. 公式性陈述 · PDF p.252-257 · `medium`

**中文导读：** 这是“李理论”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> With O itself we associate the identity map, so the only ambiguity is that a rotation through π radians is associated with two opposite points P and P ′ on the surface of B.

### T3. 公式性陈述 · PDF p.252-257 · `medium`

**中文导读：** 这是“李理论”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> The Lie algebra uses the tangent space to the Lie group at the identity element, and one can view it as a “logarithm” of the Lie group.

### T4. 公式性陈述 · PDF p.252-257 · `medium`

**中文导读：** 这是“李理论”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> In general, two matrices A and B do not commute (that is, AB does not have to equal BA), but the situation becomes simpler if one looks at matrices that are very close to the identity matrix I.

### T5. 公式性陈述 · PDF p.252-257 · `medium`

**中文导读：** 这是“李理论”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> One can view the Lie algebra as describing all possible instantaneous directions and speeds within the group G, and a more precise definition is the collection of all derivatives R ′ 0 of smooth curves ϵ ↦ R ϵ in G that pass through the identity element R 0.

### T6. 公式性陈述 · PDF p.252-257 · `medium`

**中文导读：** 这是“李理论”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> For instance, let A and B be two elements of the Lie group G that are very close to the identity.

### T7. 理论陈述 · PDF p.252-257 · `medium`

**中文导读：** 这是“李理论”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> A little matrix algebra shows that the commutator ABA - 1 B - 1 of A and B, which is the element of G that measures the extent to which A and B fail to commute, can be approximated by I + ϵ 2 [X, Y], where [X, Y] = XY - YX.

### T8. 公式性陈述 · PDF p.252-257 · `medium`

**中文导读：** 这是“李理论”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> The Lie bracket obeys a number of nice identities, such as the antisymmetric identity [X, Y] = - [Y, X] and the Jacobi identity [[X, Y], Z] + [[Y, Z], X] + [[Z, X], Y] = 0.

### T9. 理论陈述 · PDF p.252-257 · `high`

**中文导读：** 这是“李理论”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Notice that the Lie bracket does not satisfy the associative law (unless it is trivial).

### T10. 公式性陈述 · PDF p.252-257 · `medium`

**中文导读：** 这是“李理论”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> In the case of linear Lie groups, the exponential can be described by the familiar formula n I + 1 n X. exp (X) = lim n →∞ For more abstract Lie groups, the exponential is best described in the language of ordinary differential equations, 1 using a suitable generalization of the identity d d t e tX = X e tX from single-variable calculus.

### T11. 公式性陈述 · PDF p.252-257 · `medium`

**中文导读：** 这是“李理论”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> However, owing to the noncommutativity of the Lie group, it is not quite true that exp (X + Y) equals exp (X) exp (Y); instead, the correct identity is the Baker-Campbell-Hausdorff formula exp (X) exp (Y) = exp (X + Y + 1 2 [X, Y] + · · ·), 1.

### T12. 定理 · PDF p.252-257 · `high`

**中文导读：** 这是“李理论”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Furthermore, a theorem of Levi shows that a general finitedimensional Lie algebra g can be expressed as a combination (or, more precisely, a “semidirect product”) of a III.48.

### T13. 定理 · PDF p.252-257 · `high`

**中文导读：** 这是“李理论”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> (The diagonalization requires the fundamental theorem of algebra [V.13], which is why we need to work with complex Lie algebras.) For sl n + 1 this works as follows.

### T14. 理论陈述 · PDF p.252-257 · `medium`

**中文导读：** 这是“李理论”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> In principle, this classification of root systems leads to a classification of all semisimple finite-dimensional Lie algebras and Lie groups.


## 数学概念清单

- **Mark Ronan — Mark Ronan** · PDF p.252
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
- **Lie 代数 — Lie algebra** · PDF p.254
- **just — just** · PDF p.254
- **commutator — commutator** · PDF p.254
- **Lie bracket — Lie bracket** · PDF p.254
- **Jacobi identity — Jacobi identity** · PDF p.254
- **是 — is** · PDF p.255
- **Baker-Campbell-Hausdorff — Baker-Campbell-Hausdorff** · PDF p.255
- **公式 — formula** · PDF p.255
- **复 — complex** · PDF p.255
- **complexification — complexification** · PDF p.255
- **real forms — real forms** · PDF p.255
- **simple — simple** · PDF p.255
- **sim — sim-** · PDF p.255
- **ple — ple** · PDF p.255
- **semisimple — semisimple** · PDF p.255
- **Levi subalgebra — Levi subalgebra** · PDF p.256
- **radical — radical** · PDF p.256
- **根 — root** · PDF p.256
- **vectors — vectors** · PDF p.256
- **rank — rank** · PDF p.256
- **Abelian — Abelian** · PDF p.256
- **Cartan subalgebra — Cartan subalgebra** · PDF p.256
- **根空间 — root spaces** · PDF p.256
- **Killing form — Killing form** · PDF p.256
- **Weyl 群 — Weyl group** · PDF p.256
- **根系统 — root system** · PDF p.256
- **Dynkin diagrams — Dynkin diagrams** · PDF p.256
- **simple 根 — simple roots** · PDF p.256
- **经典李代数 — classical Lie algebras** · PDF p.257
- **经典李群 — classical Lie groups** · PDF p.257

## 展开的原书交叉引用

### R1. 五次方程不可根式求解 (V.21)

- **对应英文:** The Insolubility of the Quintic
- **图谱节点:** `result-quintic`
- **出现次数:** 2
- **证据 PDF 页:** 253, 256
> 原文在 PDF 第 253 页显式引用“五次方程不可根式求解（V.21）”。
> 原文在 PDF 第 256 页显式引用“五次方程不可根式求解（V.21）”。

### R2. Projective Geometry (I.3 §6.7)

- **对应英文:** Projective Geometry
- **图谱节点:** `section-article-i-3-some-fundamental-mathematical-definitions-6-7-projective-geometry-137b1a2`
- **出现次数:** 1
- **证据 PDF 页:** 253
> 原文在 PDF 第 253 页显式引用“Projective Geometry（I.3 §6.7）”。

### R3. Manifolds and Differential Geometry (I.3 §6.9)

- **对应英文:** Manifolds and Differential Geometry
- **图谱节点:** `section-article-i-3-some-fundamental-mathematical-definitions-6-9-manifolds-and-differential-geometry-43c7fd5`
- **出现次数:** 1
- **证据 PDF 页:** 253
> 原文在 PDF 第 253 页显式引用“Manifolds and Differential Geometry（I.3 §6.9）”。

### R4. 行列式 (III.15)

- **对应英文:** Determinants
- **图谱节点:** `concept-determinants`
- **出现次数:** 1
- **证据 PDF 页:** 253
> 原文在 PDF 第 253 页显式引用“行列式（III.15）”。

### R5. 指数函数与对数函数 (III.25)

- **对应英文:** The Exponential and Logarithmic Functions
- **图谱节点:** `concept-exp-log`
- **出现次数:** 1
- **证据 PDF 页:** 255
> 原文在 PDF 第 255 页显式引用“指数函数与对数函数（III.25）”。

### R6. 置换群 (III.68)

- **对应英文:** Permutation Groups
- **图谱节点:** `concept-permutation-groups`
- **出现次数:** 1
- **证据 PDF 页:** 257
> 原文在 PDF 第 257 页显式引用“置换群（III.68）”。

### R7. 四元数、八元数与赋范除代数 (III.76)

- **对应英文:** Quaternions, Octonions, and Normed Division Algebras
- **图谱节点:** `concept-division-algebras`
- **出现次数:** 1
- **证据 PDF 页:** 253
> 原文在 PDF 第 253 页显式引用“四元数、八元数与赋范除代数（III.76）”。

### R8. Ideals (III.81 §2)

- **对应英文:** Ideals
- **图谱节点:** `section-concept-rings-ideals-modules-2-ideals-df68032`
- **出现次数:** 1
- **证据 PDF 页:** 255
> 原文在 PDF 第 255 页显式引用“Ideals（III.81 §2）”。

### R9. 拓扑空间 (III.90)

- **对应英文:** Topological Spaces
- **图谱节点:** `concept-topological-spaces`
- **出现次数:** 1
- **证据 PDF 页:** 253
> 原文在 PDF 第 253 页显式引用“拓扑空间（III.90）”。

### R10. Presenting Groups (IV.10 §2)

- **对应英文:** Presenting Groups
- **图谱节点:** `section-field-geometric-group-theory-2-presenting-groups-15df424`
- **出现次数:** 1
- **证据 PDF 页:** 257
> 原文在 PDF 第 257 页显式引用“Presenting Groups（IV.10 §2）”。

### R11. 顶点算子代数 (IV.17)

- **对应英文:** Vertex Operator Algebras
- **图谱节点:** `field-vertex-operator-algebras`
- **出现次数:** 1
- **证据 PDF 页:** 257
> 原文在 PDF 第 257 页显式引用“顶点算子代数（IV.17）”。

### R12. 代数基本定理 (V.13)

- **对应英文:** The Fundamental Theorem of Algebra
- **图谱节点:** `result-fundamental-algebra`
- **出现次数:** 1
- **证据 PDF 页:** 256
> 原文在 PDF 第 256 页显式引用“代数基本定理（V.13）”。


## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
