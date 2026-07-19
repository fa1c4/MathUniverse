---
id: section-field-representation-theory-2-why-vector-spaces-482f10f
lang: cn
name: 为什么需要向量空间？
name_other: Why Vector Spaces?
name_cn: 为什么需要向量空间？
name_en: Why Vector Spaces?
kind: section
kind_label: 原文章节
branch: algebra
branch_name: 代数
summary: 本节围绕“为什么需要向量空间？”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“表示论”以及代数知识体系中的位置。
summary_cn: 本节围绕“为什么需要向量空间？”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“表示论”以及代数知识体系中的位置。
summary_en: Within “Representation Theory,” this section develops the topic's definitions, questions, examples, and conceptual
  relationships for “Why Vector Spaces?.” It is indexed as part of Algebra and connected to the source hierarchy and every
  explicit cross-reference detected in the book.
intuition: ''
objects:
- 所有
- action
- acts
- dihedral
- 群
- vertices
- faithful
- 向量空间
- linearly
- 表示
- 线性
- stabilizer
- conjugate subgroup
- orbit
- ordered pairs
- transitive
- 非
- subgroup
- decom
- posing into objects 该 cannot be 进一步 decomposed
- just horrible
- left coset
- added
- 数
- invariant
- irreducible 表示
- every
- left regular 表示
- linearized
- character
key_ideas: []
questions:
- 对象具有怎样的结构？
- 怎样分类对称性？
- 不同结构何时同构？
section: IV.9 §2
book_page: 419
book_page_end: 425
pdf_page: 442
pdf_page_end: 448
author: Ian Grojnowski
status: null
status_cn: null
status_en: null
level: 3
value: 2.45
color: '#f472b6'
keywords:
- 为什么需要向量空间？
- Why Vector Spaces?
- IV.9 §2
- 表示论
- Representation Theory
- 所有
- action
- acts
- dihedral
- 群
- vertices
- faithful
- 向量空间
- linearly
- 表示
- 线性
- stabilizer
- conjugate subgroup
- orbit
- ordered pairs
- transitive
- 非
- subgroup
- decom
- posing into objects 该 cannot be 进一步 decomposed
- just horrible
- left coset
- added
- 数
- invariant
- irreducible 表示
- every
- left regular 表示
- linearized
- character
- conjugacy class
- 表示环
- permutation
- 矩阵
- arbitrary
- table
- 平方
- orthonor
- mal
- 集合
- linearize
- sub
- 如何许多
- 什么
- induced 表示
- 局部 subgroups
- normalizer
source_synopsis_en: ''
outline: []
parent: field-representation-theory
parent_article: field-representation-theory
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: 4e0cb5ab95a21373d56cf5bbf494caf4453cc0f11a79f49e6ed9e3621cca4c1a
source_character_count: 27228
content_path: cn/algebra/section-field-representation-theory-2-why-vector-spaces-482f10f.md
relations:
- target: field-representation-theory
  type: belongs_to
  label: 归属
  note: “为什么需要向量空间？”是“表示论”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: result-finite-simple-groups
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“为什么需要向量空间？”显式引用“有限单群分类（V.7）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 445
  count: 1
  evidence_en:
  - 'Now let us define a linear map p ω : V → V by the 3. the classification of finite simple groups [V.7] does at least allow
    us to estimate the number γ n of subgroups of S n up to conju-'
- target: concept-determinants
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“为什么需要向量空间？”显式引用“行列式（III.15）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 443
  count: 1
  evidence_en:
  - example, if ρ is the representation of G on R 2 described above, then its determinant [III.15] det ρ is a homomorphism
    from G to R ∗ (the group of nonzero real
- target: section-article-i-3-some-fundamental-mathematical-definitions-4-3-eigenvalues-and-eigenvectors-49008f3
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“为什么需要向量空间？”显式引用“Eigenvalues and Eigenvectors（I.3 §4.3）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 445
  count: 1
  evidence_en:
  - 'space V ω of V . In fact, this subspace is an eigenspace [I.3 §4.3]: it consists of all vectors v such that ρ( 1 )v =
    ωv , which implies, since ρ is a representation, that'
- target: concept-fourier-transform
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“为什么需要向量空间？”显式引用“傅里叶变换（III.27）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 445
  count: 1
  evidence_en:
  - ρ(r)v = ω r v . The projection p ω should be thought of as the analogue of the n th fourier coefficient [III.27] a n (f
    ) of a function f(θ) on the circle; note the formal
- target: concept-hilbert-spaces
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“为什么需要向量空间？”显式引用“希尔伯特空间（III.37）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 446
  count: 1
  evidence_en:
  - in the following sense. If X has n elements, then we can look at the hilbert space [III.37] L 2 (X) of all complexvalued
    functions defined on X . This has a natural basis
- target: section-field-algebraic-topology-4-homology-groups-and-the-cohomology-ring-66693a7
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“为什么需要向量空间？”显式引用“Homology Groups and the Cohomology Ring（IV.6 §4）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 448
  count: 1
  evidence_en:
  - consider how it acts on homology classes and hence on the homology groups [IV.6 §4] of X . 6 The simplest case of this
    is the map z → z ¯ of the circle S 1 . Since
- target: concept-permutation-groups
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“为什么需要向量空间？”显式引用“置换群（III.68）”，聚合 2 次。
  directed: true
  weight: 0.48
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 443
  - 445
  count: 2
  evidence_en:
  - same symmetry as φ(gh) . If X is a set, then a symmetry of X is a particular kind of permutation [III.68] of its elements.
    Let us denote by Aut (X) the group of all per-
  - For example, any finite group of order n is a subgroup of the symmetric group [III.68] S n (this is “Cayley’s theorem,”
    which follows by considering the action of
- target: section-concept-linear-operators-3-5-projections-b8fd176
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“为什么需要向量空间？”显式引用“Projections（III.50 §3.5）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 445
  count: 1
  evidence_en:
  - Then p ω is an element of End (V) , and one can check that it is actually a projection [III.50 §3.5] onto a subspace V
    ω of V . In fact, this subspace is an eigenspace
- target: section-article-i-3-some-fundamental-mathematical-definitions-3-3-quotients-95f999b
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“为什么需要向量空间？”显式引用“Quotients（I.3 §3.3）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 448
  count: 1
  evidence_en:
  - Methods like these have been used to determine the character tables of all finite simple groups [I.3 §3.3], but they still
    fall short of a uniform description valid
- target: concept-trigonometric-functions
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“为什么需要向量空间？”显式引用“三角函数（III.92）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 445
  count: 1
  evidence_en:
  - 'f itself: that is, it decomposes f into trigonometric functions [III.92]. Similarly, what is interesting about the subspaces
    V ω is that we can use them to decom-'
math_content_version: 0.5.0
source_catalog_id: section-field-representation-theory-2-why-vector-spaces-482f10f
definition_count: 21
theory_statement_count: 19
formula_count: 63
concept_marker_count: 48
expanded_reference_count: 10
formula_confidence:
  high: 45
  low: 13
  medium: 5
---

# 为什么需要向量空间？

> English: **Why Vector Spaces?**

## 概览

本节围绕“为什么需要向量空间？”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“表示论”以及代数知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**代数**
- 原书位置：**IV.9 §2**
- 书中页码：**419**
- PDF 页码：**442**
- 作者：**Ian Grojnowski**
- 所属文章：**表示论** / Representation Theory

## 核心问题

- 对象具有怎样的结构？
- 怎样分类对称性？
- 不同结构何时同构？

## 直接联系

- **归属** → **表示论**：“为什么需要向量空间？”是“表示论”之下的原文章节节点。
- **书内交叉引用** → **有限单群分类**：原书在“为什么需要向量空间？”中显式指向“有限单群分类”（聚合 1 次）。
- **书内交叉引用** → **行列式**：原书在“为什么需要向量空间？”中显式指向“行列式”（聚合 1 次）。
- **书内交叉引用** → **特征值与特征向量**：原书在“为什么需要向量空间？”中显式指向“特征值与特征向量”（聚合 1 次）。
- **书内交叉引用** → **傅里叶变换**：原书在“为什么需要向量空间？”中显式指向“傅里叶变换”（聚合 1 次）。
- **书内交叉引用** → **希尔伯特空间**：原书在“为什么需要向量空间？”中显式指向“希尔伯特空间”（聚合 1 次）。
- **书内交叉引用** → **同调群与上同调环**：原书在“为什么需要向量空间？”中显式指向“同调群与上同调环”（聚合 1 次）。
- **书内交叉引用** → **置换群**：原书在“为什么需要向量空间？”中显式指向“置换群”（聚合 2 次）。
- **书内交叉引用** → **投影**：原书在“为什么需要向量空间？”中显式指向“投影”（聚合 1 次）。
- **书内交叉引用** → **商**：原书在“为什么需要向量空间？”中显式指向“商”（聚合 1 次）。
- **书内交叉引用** → **三角函数**：原书在“为什么需要向量空间？”中显式指向“三角函数”（聚合 1 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# Why Vector Spaces?：完整数学理论卡

> English: **Why Vector Spaces?**

## 来源与覆盖

- **原书位置:** IV.9 §2
- **数学分支:** algebra
- **定义陈述:** 21
- **理论陈述:** 19
- **公式:** 63
- **概念标记:** 48
- **显式引用:** 10

## 严谨定义与定义性陈述

### D1. 群

- **英文术语:** group
- **证据位置:** PDF p.442-448; confidence `high`

**中文结构化表述：** “群”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> We begin our discussion by making more precise what we mean by “acts as a collection of symmetries.” The idea we are trying to capture is that if we are given a group G and an object X, then we can associate with each element g of G some symmetry of X, which we call φ(g).

### D2. action

- **英文术语:** action
- **证据位置:** PDF p.442-448; confidence `high`

**中文结构化表述：** “action”按英文陈述中的等式、集合或公理条件定义。

**原文严谨表述：**

> Then an action of G on X is defined to be a homomorphism from G to Aut (X).

### D3. acts

- **英文术语:** acts
- **证据位置:** PDF p.442-448; confidence `medium`

**中文结构化表述：** “acts”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> If we are given such a homomorphism, then we say that G acts on X.

### D4. faithful

- **英文术语:** faithful
- **证据位置:** PDF p.442-448; confidence `high`

**中文结构化表述：** 当满足以下条件时，称该对象为“faithful”： all the elements of G act differently, then the action is called faithful 。

**原文严谨表述：**

> If all the elements of G act differently, then the action is called faithful.

### D5. 向量空间

- **英文术语:** vector space
- **证据位置:** PDF p.442-448; confidence `medium`

**中文结构化表述：** “向量空间”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> Because of this, we say that G acts linearly on the vector space R 2.

### D6. orbit

- **英文术语:** orbit
- **证据位置:** PDF p.442-448; confidence `high`

**中文结构化表述：** 原文将该对象命名为“orbit”；严格条件见英文陈述。

**原文严谨表述：**

> For each x, the set of all elements of the form gx, as g ranges over G, is called the orbit of x.

### D7. transitive

- **英文术语:** transitive
- **证据位置:** PDF p.442-448; confidence `high`

**中文结构化表述：** 当满足以下条件时，称该对象为“transitive”： there is just one orbit。

**原文严谨表述：**

> An action of G on X is called transitive if there is just one orbit.

### D8. left coset

- **英文术语:** left coset
- **证据位置:** PDF p.442-448; confidence `medium`

**中文结构化表述：** “left coset”采用英文陈述中给出的记号。

**原文严谨表述：**

> Given a subgroup H of G, a left coset of H is a set of the form {gh : h ∈ H}, which is commonly denoted by gH.

### D9. stabilizer

- **英文术语:** stabilizer
- **证据位置:** PDF p.442-448; confidence `high`

**中文结构化表述：** 原文将该对象命名为“stabilizer”；严格条件见英文陈述。

**原文严谨表述：**

> (This set is called the stabilizer of x.) Then one can check that the action of G on X is the same 1 as that of G on the left cosets of H x.

### D10. action

- **英文术语:** action
- **证据位置:** PDF p.442-448; confidence `medium`

**中文结构化表述：** “action”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> By “the same” we mean “isomorphic as sets with G -action.” The casual reader may read this as “the same,” while the more careful reader should stop here and work out, or look up, precisely what is meant.

### D11. 表示

- **英文术语:** representation
- **证据位置:** PDF p.442-448; confidence `medium`

**中文结构化表述：** “表示”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> In fact, this subspace is an eigenspace [I.3 §4.3]: it consists of all vectors v such that ρ(1)v = ωv, which implies, since ρ is a representation, that ρ(r)v = ω r v.

### D12. invariant

- **英文术语:** -invariant
- **证据位置:** PDF p.442-448; confidence `high`

**中文结构化表述：** 当满足以下条件时，称该对象为“invariant”： gW = W for every g ∈ G 。

**原文严谨表述：**

> A subspace W of V is called G -invariant if gW = W for every g ∈ G.

### D13. 表示

- **英文术语:** representation
- **证据位置:** PDF p.442-448; confidence `medium`

**中文结构化表述：** “表示”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> (Such matrices are called permutation matrices.) By contrast, a general representation assigns an arbitrary invertible matrix.

### D14. 表示

- **英文术语:** representation
- **证据位置:** PDF p.442-448; confidence `medium`

**中文结构化表述：** “表示”的严格含义由下列英文陈述给出。

**原文严谨表述：**

> We have just seen that, by means of the “Fourier expansion” above, this breaks up into a sum of n one-dimensional representations.

### D15. left regular 表示

- **英文术语:** left regular representation
- **证据位置:** PDF p.442-448; confidence `high`

**中文结构化表述：** 原文将该对象命名为“left regular 表示”；严格条件见英文陈述。

**原文严谨表述：**

> The representation we have just discussed is called the left regular representation of G.

### D16. character

- **英文术语:** character
- **证据位置:** PDF p.442-448; confidence `high`

**中文结构化表述：** “character”按英文陈述中的等式、集合或公理条件定义。

**原文严谨表述：**

> The character χ ρ of ρ is defined to be its trace: that is, χ ρ is a function from G to C and χ ρ (g) = tr (ρ(g)) for each g in G.

### D17. 表示环

- **英文术语:** representation ring
- **证据位置:** PDF p.442-448; confidence `high`

**中文结构化表述：** 原文将该对象命名为“表示环”；严格条件见英文陈述。

**原文严谨表述：**

> Let K G denote the vector space of all complex-valued functions on G with this property; it is called the representation ring of G.

### D18. 表示

- **英文术语:** representation
- **证据位置:** PDF p.442-448; confidence `high`

**中文结构化表述：** 原文将该对象命名为“表示”；严格条件见英文陈述。

**原文严谨表述：**

> This array is called the character table of the group, and it contains all the important information about representations of the group: it is our periodic table.

### D19. character

- **英文术语:** character
- **证据位置:** PDF p.442-448; confidence `high`

**中文结构化表述：** “character”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> When we say that the basis of characters is orthonormal we mean that the Hermitian inner product defined by ⟨ χ, ψ ⟩= | G | - 1 ∑ χ(g)ψ(g) g ∈ G is 1 when χ = ψ and 0 otherwise.

### D20. conjugacy class

- **英文术语:** conjugacy class
- **证据位置:** PDF p.442-448; confidence `medium`

**中文结构化表述：** conjugacy class 的充要条件为：they have the same cycle type。

**原文严谨表述：**

> For example, in the symmetric group S n two permutations belong to the same conjugacy class if and only if they have the same cycle type.

### D21. induced 表示

- **英文术语:** induced representation
- **证据位置:** PDF p.442-448; confidence `high`

**中文结构化表述：** 原文将该对象命名为“induced 表示”；严格条件见英文陈述。

**原文严谨表述：**

> This representation of G is called the induced representation of W from H to G.


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. mathematical-expression · PDF p.443 · `high`

$$
v_{1} + v_{2}
$$

- **原始转写:** `v1 + v2`
- **英文上下文:** sum v1 + v2 yields the sum g(v1) + g(v2). Because of
- **转写说明:** clean mathematical typography

### F2. mathematical-expression · PDF p.443 · `high`

$$
g(v_{1}) + g(v_{2})
$$

- **原始转写:** `g(v1) + g(v2)`
- **英文上下文:** sum v1 + v2 yields the sum g(v1) + g(v2). Because of
- **转写说明:** clean mathematical typography

### F3. mathematical-expression · PDF p.443 · `high`

$$
(_{n}\mathbb{R})
$$

- **原始转写:** `n(R)`
- **英文上下文:** tor space Rn, this group is the familiar group GLn(R)
- **转写说明:** clean mathematical typography

### F4. equation-or-identity · PDF p.443 · `high`

$$
V =\mathbb{C}^{n}
$$

- **原始转写:** `V = Cn`
- **英文上下文:** when V = Cnit is the group of invertible matrices with
- **转写说明:** clean mathematical typography

### F5. mathematical-expression · PDF p.443 · `high`

$$
(_{2}\mathbb{R})
$$

- **原始转写:** `2(R)`
- **英文上下文:** described above, the homomorphism from G to GL2(R)
- **转写说明:** clean mathematical typography

### F6. equation-or-identity · PDF p.443 · `high`

$$
(\rho (gh)) = \det(\rho (g)\rho (h)) = \det(\rho (g)) \det(\rho (h)),
$$

- **原始转写:** `(ρ(gh)) = det(ρ(g)ρ(h)) = det(ρ(g)) det(ρ(h)),`
- **英文上下文:** morphism from G to R∗(the group of nonzero real numbers under multiplication), since
- **转写说明:** clean mathematical typography

### F7. mathematical-expression · PDF p.444 · `high`

$$
(g^{\\text{prime}}g)H.
$$

- **原始转写:** `(g′g)H.`
- **英文上下文:** g′is an element of G, then it sends the coset gH to the each nonzero real number t can be thought of as the element “multiply by t” of GL1(R). If ρ is the represen- It turns out that every transitive action is of this form!
- **转写说明:** clean mathematical typography

### F8. mathematical-expression · PDF p.444 · `high`

$$
(_{1}\mathbb{R})
$$

- **原始转写:** `1(R)`
- **英文上下文:** element “multiply by t” of GL1(R). If ρ is the represen-
- **转写说明:** clean mathematical typography

### F9. definition · PDF p.444 · `high`

$$
hx = x
$$

- **原始转写:** `hx = x`
- **英文上下文:** all elements h such that hx = x. (This set is called the
- **转写说明:** clean mathematical typography

### F10. equation-or-identity · PDF p.444 · `high`

$$
x^{\\text{prime}} = gx
$$

- **原始转写:** `x′= gx`
- **英文上下文:** choice of x, for example the point x′= gx, then the
- **转写说明:** clean mathematical typography

### F11. mathematical-expression · PDF p.444 · `high`

$$
gH_{x}g^{- 1}
$$

- **原始转写:** `gHxg-1`
- **英文上下文:** subgroup of G fixing x′would just be gHxg-1. This is
- **转写说明:** clean mathematical typography

### F12. mathematical-expression · PDF p.444 · `high`

$$
gH_{x}g^{- 1}.
$$

- **原始转写:** `gHxg-1.`
- **英文上下文:** description of the same orbit, this time as left cosets of structure; and the more structure the better. In order to emphasize this point, and to place rep- It follows that there is a one-to-one correspondence
- **转写说明:** clean mathematical typography

### F13. definition · PDF p.444 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
, DA, AD}, and {AC, CA, BD, DB}.
```

- **原始转写:** `, DA, AD}, and {AC, CA, BD, DB}.`
- **英文上下文:** G on X, namely {AA, BB, CC, DD}, {AB, BA, BC, CB, CD, subgroups arises. Exercise. Check that in the example earlier the three An action of G on X is called transitive if there is just
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F14. equation-or-identity · PDF p.444 · `high`

$$
gx = y
$$

- **原始转写:** `gx = y`
- **英文上下文:** gx = y. When an action is not transitive, we can con-
- **转写说明:** clean mathematical typography

### F15. mathematical-expression · PDF p.444 · `high`

$$
{gh : h \in H}
$$

- **原始转写:** `{gh : h ∈H}`
- **英文上下文:** the form {gh : h ∈H}, which is commonly denoted by
- **转写说明:** clean mathematical typography

### F16. equation-or-identity · PDF p.445 · `high`

$$
p_{\omega} =1
$$

- **原始转写:** `pω =1`
- **英文上下文:** formula \sum ω-rρ(r). n
- **转写说明:** clean mathematical typography

### F17. inequality · PDF p.445 · `high`

$$
\omega _{0 \le r<n}^{- r} \rho (r).
$$

- **原始转写:** `0⩽r<nω-rρ(r).`
- **英文上下文:** \sum pω =1 Then pω is an element of End(V), and one can check that it is actually a projection [III.50 §3.5] onto a sub-
- **转写说明:** clean mathematical typography

### F18. mathematical-expression · PDF p.445 · `medium`

$$
\mathbb{Z}/n\mathbb{Z}
$$

- **原始转写:** `Z/nZ`
- **英文上下文:** the cyclic group Z/nZ. The subgroups correspond to
- **转写说明:** fragment, residual prose, or long multi-line expression

### F19. equation-or-identity · PDF p.445 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
\rho (1)v =
```

- **原始转写:** `ρ(1)v =`
- **英文上下文:** [I.3 §4.3]: it consists of all vectors v such that ρ(1)v =
- **转写说明:** expression appears truncated

### F20. equation-or-identity · PDF p.445 · `high`

$$
\rho (r)v = \omega ^{r}v
$$

- **原始转写:** `ρ(r)v = ωrv`
- **英文上下文:** ρ(r)v = ωrv. The projection pω should be thought of
- **转写说明:** clean mathematical typography

### F21. mathematical-expression · PDF p.445 · `high`

$$
a_{n}(f )
$$

- **原始转写:** `an(f)`
- **英文上下文:** an(f) of a function f(θ) on the circle; note the formal
- **转写说明:** clean mathematical typography

### F22. transform · PDF p.445 · `high`

$$
f(\theta )^{- 2 \pi i n\theta} d\theta.
$$

- **原始转写:** `-2πinθf(θ) dθ.`
- **英文上下文:** an(f) of a function f(θ) on the circle; note the formal similarity of the above formula to the Fourier expansion formula an(f) = Now the interesting thing about the Fourier series of
- **转写说明:** clean mathematical typography

### F23. transform · PDF p.445 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
a_{n}(f ) =
```

- **原始转写:** `an(f) =`
- **英文上下文:** similarity of the above formula to the Fourier expansion e-2πinθf(θ) dθ. Now the interesting thing about the Fourier series of f is that, under favorable circumstances, it adds up to
- **转写说明:** expression appears truncated

### F24. equation-or-identity · PDF p.445 · `high`

$$
gW = W
$$

- **原始转写:** `gW = W`
- **英文上下文:** gW = W for every g ∈G. Let W be a G-invariant sub-
- **转写说明:** clean mathematical typography

### F25. equation-or-identity · PDF p.445 · `high`

$$
G =\mathbb{Z}/n\mathbb{Z}
$$

- **原始转写:** `G = Z/nZ`
- **英文上下文:** sider the cyclic group G = Z/nZ. For each ω ∈C with
- **转写说明:** clean mathematical typography

### F26. mathematical-expression · PDF p.445 · `high`

$$
r \in \mathbb{Z}/n\mathbb{Z}
$$

- **原始转写:** `r ∈Z/nZ`
- **英文上下文:** ciating the element r ∈Z/nZ with multiplication by
- **转写说明:** clean mathematical typography

### F27. mathematical-expression · PDF p.445 · `high`

$$
g\phi _{g \in G}
$$

- **原始转写:** `g∈Ggφ`
- **英文上下文:** φ be an arbitrary projection onto U. Then it is a simple exercise to show that the linear map 1/|G| also a projection onto a complementary subspace, but with the added advantage that it is G-invariant. This lat-
- **转写说明:** clean mathematical typography

### F28. mathematical-expression · PDF p.445 · `medium`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
/|G|
```

- **原始转写:** `/|G|`
- **英文上下文:** exercise to show that the linear map 1/|G|
- **转写说明:** fragment, residual prose, or long multi-line expression

### F29. mathematical-expression · PDF p.445 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
\rho : G \to
```

- **原始转写:** `ρ : G →`
- **英文上下文:** Moreover, if ρ : G →GL(V) is any representation of
- **转写说明:** clean mathematical typography

### F30. definition · PDF p.445 · `high`

$$
p_{\omega} : V \to V
$$

- **原始转写:** `pω : V →V`
- **英文上下文:** Now let us define a linear map pω : V →V by the
- **转写说明:** clean mathematical typography

### F31. inequality · PDF p.445 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
\le ^{(( 1 / 16 ) + o( 1 ))n 2}\gamma _{n} \le 24^{(( 1 / 6 ) + o( 1 ))n 2} .
```

- **原始转写:** `((1/16)+o(1))n2⩽γn ⩽24((1/6)+o(1))n2.`
- **英文上下文:** 3. the classification of finite simple groups [V.7] does at least allow us to estimate the number γn of subgroups of Sn up to conju- Equality is expected for the lower bound. IV.
- **转写说明:** clean mathematical typography

### F32. mathematical-expression · PDF p.446 · `high`

$$
L^{2}(G)
$$

- **原始转写:** `L2(G)`
- **英文上下文:** vector space L2(G), we have much greater flexibility to
- **转写说明:** clean mathematical typography

### F33. equation-or-identity · PDF p.446 · `high`

$$
G = W \oplus W^{\\text{prime}}
$$

- **原始转写:** `G = W ⊕W′`
- **英文上下文:** By the above remark, we can write G = W ⊕W′with
- **转写说明:** clean mathematical typography

### F34. mathematical-expression · PDF p.446 · `high`

$$
L^{2}(X)
$$

- **原始转写:** `L2(X)`
- **英文上下文:** look at the hilbert space [III.37] L2(X) of all complex-
- **转写说明:** clean mathematical typography

### F35. definition · PDF p.446 · `high`

$$
G to\mathbb{C} \text{and} \chi _{\rho}(g) = \operatorname{tr}(\rho (g))
$$

- **原始转写:** `G to C and χρ(g) = tr(ρ(g))`
- **英文上下文:** character χρ of ρ is defined to be its trace: that is, χρ is way: we just define gδx to be δgx. We can extend this definition by linearity, since an arbitrary function f is a in G. Since tr(AB) = tr(BA) for any two matrices A and
- **转写说明:** clean mathematical typography

### F36. equation-or-identity · PDF p.446 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
(AB) =
```

- **原始转写:** `(AB) =`
- **英文上下文:** in G. Since tr(AB) = tr(BA) for any two matrices A and
- **转写说明:** expression appears truncated

### F37. definition · PDF p.446 · `high`

$$
\chi _{\rho}(hgh^{- 1} ) = \chi _{\rho}(g). Therefore, \chi _{V}
$$

- **原始转写:** `χρ(hgh-1) = χρ(g). Therefore, χV`
- **英文上下文:** in G. Since tr(AB) = tr(BA) for any two matrices A and linear combination of the basis functions δx. This gives us an action of G on L2(X), which can be defined by a far from an arbitrary function on G: it is a function that
- **转写说明:** clean mathematical typography

### F38. definition · PDF p.446 · `high`

$$
(gf)(x) = f(g^{- 1} x)
$$

- **原始转写:** `(gf)(x) = f(g-1x)`
- **英文上下文:** the function defined by (gf)(x) = f(g-1x). Equiva-
- **转写说明:** clean mathematical typography

### F39. series-or-sum · PDF p.446 · `high`

$$
\langle \chi, \psi \rangle = |G|^{- 1} \sum
$$

- **原始转写:** `⟨χ, ψ⟩= |G|-1 \sum`
- **英文上下文:** a set it cannot be decomposed any further. But when we linearize this action to a representation of G on the χ(g)ψ(g) g∈G
- **转写说明:** clean mathematical typography

### F40. mathematical-expression · PDF p.446 · `high`

$$
\chi (g)\psi (g)_{g \in G}
$$

- **原始转写:** `g∈Gχ(g)ψ(g)`
- **英文上下文:** we linearize this action to a representation of G on the ⟨χ, ψ⟩= |G|-1 \sum
- **转写说明:** clean mathematical typography

### F41. mathematical-expression · PDF p.447 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
\rho : D_{8} \to
```

- **原始转写:** `ρ : D8 →`
- **英文上下文:** representation: the homomorphism ρ : D8 →GL1 that
- **转写说明:** clean mathematical typography

### F42. equation-or-identity · PDF p.447 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
|G| =
```

- **原始转写:** `|G| =`
- **英文上下文:** have the formula |G| =
- **转写说明:** expression appears truncated

### F43. equation-or-identity · PDF p.447 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
|G| = 8 = 2^{2} + 1 + 1 + (\dim V_{4})^{2} +
```

- **原始转写:** `|G| = 8 = 22+ 1 + 1 + (dim V4)2+`
- **英文上下文:** 90◦rotation, 180◦rotation), so we know that there are just two more rows. (dim V5)2implies that these missing representations are one dimensional. One way of getting the missing
- **转写说明:** expression appears truncated

### F44. mathematical-expression · PDF p.447 · `high`

$$
(_{V irreducible}\dim V)^{2}
$$

- **原始转写:** `V irreducible(dim V)2`
- **英文上下文:** from the decomposition of the regular representation L2(G) into irreducibles: |G| = is inconceivable that there might be a similarly simple formula for sums over all subgroups of a group.
- **转写说明:** clean mathematical typography

### F45. mathematical-expression · PDF p.447 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
V_{5})^{2}
```

- **原始转写:** `V5)2`
- **英文上下文:** (dim V5)2implies that these missing representations
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F46. equation-or-identity · PDF p.447 · `high`

$$
L^{2}(X) = V_{4} \oplus \mathbb{C},
$$

- **原始转写:** `L2(X) = V4 ⊕C,`
- **英文上下文:** the pair of diagonals {AC, BD}, we have L2(X) = V4 ⊕C,
- **转写说明:** clean mathematical typography

### F47. mathematical-expression · PDF p.447 · `medium`

$$
\mathbb{Z}/3\mathbb{Z}
$$

- **原始转写:** `Z/3Z`
- **英文上下文:** group Z/3Z (on the right):
- **转写说明:** fragment, residual prose, or long multi-line expression

### F48. equation-or-identity · PDF p.447 · `high`

$$
z = \exp(2\pi i/3).
$$

- **原始转写:** `z = exp(2πi/3).`
- **英文上下文:** -1 -2 The obvious question—Where did the first table come from?—indicates the main problem with the theorem:
- **转写说明:** clean mathematical typography

### F49. mathematical-expression · PDF p.447 · `high`

$$
L^{2}(G/H)
$$

- **原始转写:** `L2(G/H)`
- **英文上下文:** group of G. As well as looking at L2(G/H), we can con-
- **转写说明:** clean mathematical typography

### F50. equation-or-identity · PDF p.447 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
L^{2}(G/H, W) = {f : G \to W | f(gh) = h^{- 1} f(g), g \in
```

- **原始转写:** `L2(G/H, W) = {f : G →W | f(gh) = h-1f(g), g ∈`
- **英文上下文:** group of G. As well as looking at L2(G/H), we can consider, for every representation W of H, the vector space G, h ∈H}; in geometric language, for those who prefer it, this is the space of sections of the associated
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F51. mathematical-expression · PDF p.447 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
G, h \in H}
```

- **原始转写:** `G, h ∈H}`
- **英文上下文:** G, h ∈H}; in geometric language, for those who pre-
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F52. mathematical-expression · PDF p.447 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
3)e^{\pi}\sqrt{}^{( 2 n/ 3 )} .
```

- **原始转写:** `3)eπ√(2n/3).`
- **英文上下文:** object, it is far smaller than the set of all subgroups of Sn: hardy [VI.73] and ramanujan [VI.82] showed that the number of partitions of n is about (1/4n IV.
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F53. mathematical-expression · PDF p.447 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
(1/4n
```

- **原始转写:** `(1/4n`
- **英文上下文:** √ (2n/3). IV. Branches of Mathematics
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F54. mathematical-expression · PDF p.448 · `high`

$$
L^{2}(S^{1})
$$

- **原始转写:** `L2(S1)`
- **英文上下文:** The prototypical example is the space L2(S1) of
- **转写说明:** clean mathematical typography

### F55. mathematical-expression · PDF p.448 · `medium`

$$
\mathbb{Z}/2\mathbb{Z}
$$

- **原始转写:** `Z/2Z`
- **英文上下文:** action of Z/2Z on S1, which becomes a representation
- **转写说明:** fragment, residual prose, or long multi-line expression

### F56. equation-or-identity · PDF p.448 · `high`

$$
H_{1}(S^{1}) =\mathbb{R}
$$

- **原始转写:** `H1(S1) = R`
- **英文上下文:** of Z/2Z on H1(S1) = R (which represents the identity
- **转写说明:** clean mathematical typography

### F57. definition · PDF p.448 · `high`

$$
f(w^{- 1} z)
$$

- **原始转写:** `f(w-1z)`
- **英文上下文:** circle, then (w · f)(z) is defined to be f(w-1z). That
- **转写说明:** clean mathematical typography

### F58. definition · PDF p.448 · `medium`

$$
(w \cdot f )(z)
$$

- **原始转写:** `(w · f)(z)`
- **英文上下文:** circle, then (w · f)(z) is defined to be f(w-1z). That
- **转写说明:** fragment, residual prose, or long multi-line expression

### F59. mathematical-expression · PDF p.448 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
z^{n}.)
```

- **原始转写:** `zn.)`
- **英文上下文:** “trigonometric” if one writes eiθfor z and einθfor zn.)
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F60. equation-or-identity · PDF p.448 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
\phi _{n}(w_{- 1} z) = w_{- n} \phi _{n} \phi (z)_{n}(z) = z^{n}, then (w \cdot \phi _{n})(z) =
```

- **原始转写:** `φn(w-1z) = w-nφn φ(z)n(z) = zn, then (w · φn)(z) =`
- **英文上下文:** “trigonometric” if one writes eiθfor z and einθfor zn.) for all groups. ter table that hint at properties of the desired nontiple of φn for each w, so the one-dimensional sub-
- **转写说明:** expression appears truncated

### F61. mathematical-expression · PDF p.448 · `high`

$$
w \cdot \phi _{n}
$$

- **原始转写:** `w ·φn`
- **英文上下文:** “trigonometric” if one writes eiθfor z and einθfor zn.) for all groups. ter table that hint at properties of the desired nontiple of φn for each w, so the one-dimensional sub-
- **转写说明:** clean mathematical typography

### F62. mathematical-expression · PDF p.448 · `high`

$$
L^{2}(S^{n} )
$$

- **原始转写:** `L2(Sn)`
- **英文上下文:** and try to understand L2(Sn), the space of complex-
- **转写说明:** clean mathematical typography

### F63. mathematical-expression · PDF p.448 · `high`

$$
(n+1)
$$

- **原始转写:** `(n+1)`
- **英文上下文:** SO(n+1). As usual, this can be converted into a rep-
- **转写说明:** clean mathematical typography


## 定理、命题与理论陈述

### T1. 公式性陈述 · PDF p.442-448 · `medium`

**中文导读：** 这是“Why Vector Spaces?”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> If ρ is the representation of D 8 just discussed, then under det ρ we find that rotations act as the identity and reflections act as multiplication by - 1.

### T2. 理论陈述 · PDF p.442-448 · `medium`

**中文导读：** 这是“Why Vector Spaces?”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> We see here an instance of a general principle: if a set comes equipped with some extra structure (as a vector space comes with the ability to add elements together), then it is a mistake not to make use of that structure; and the more structure the better.

### T3. 定理 · PDF p.442-448 · `high`

**中文导读：** 这是“Why Vector Spaces?”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> For example, any finite group of order n is a subgroup of the symmetric group [III.68] S n (this is “Cayley’s theorem,” which follows by considering the action of G on itself), so in order to list the conjugacy classes of subgroups of the symmetric group S n one must understand all finite groups of size less than n.

### T4. 公式性陈述 · PDF p.442-448 · `medium`

**中文导读：** 这是“Why Vector Spaces?”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Moreover, if ρ : G → GL (V) is any representation of Z /n Z, then we can write it as a direct sum of these representations by imitating the formula for finding the Fourier mode of a function.

### T5. 公式性陈述 · PDF p.442-448 · `medium`

**中文导读：** 这是“Why Vector Spaces?”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Branches of Mathematics formula ∑ p ω = 1 ω - r ρ(r). n 0 ⩽ r<n Then p ω is an element of End (V), and one can check that it is actually a projection [III.50 §3.5] onto a subspace V ω of V.

### T6. 公式性陈述 · PDF p.442-448 · `medium`

**中文导读：** 这是“Why Vector Spaces?”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> The projection p ω should be thought of as the analogue of the n th fourier coefficient [III.27] a n (f) of a function f(θ) on the circle; note the formal similarity of the above formula to the Fourier expansion e - 2 π i nθ f(θ) d θ. formula a n (f) = Now the interesting thing about the Fourier series of f is that, under favorable circumstances, it adds up to f itself: that is, it decomposes f into trigonometric functions [III.92].

### T7. 理论陈述 · PDF p.442-448 · `medium`

**中文导读：** 这是“Why Vector Spaces?”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> The composition of any two distinct projections p ω is 0, from which it can be shown that - V = V ω. ω We can write each subspace V ω as a sum of onedimensional spaces, which are copies of C, and the restriction of ρ to any one of these is just the simple representation χ ω defined earlier.

### T8. 公式性陈述 · PDF p.442-448 · `medium`

**中文导读：** 这是“Why Vector Spaces?”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> This gives us an action of G on L 2 (X), which can be defined by a simple formula: if f is a function in L 2 (X), then gf is the function defined by (gf)(x) = f(g - 1 x).

### T9. 定理 · PDF p.442-448 · `high`

**中文导读：** 这是“Why Vector Spaces?”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> The time has now come to state the fundamental theorem about complex representations of finite groups.

### T10. 定理 · PDF p.442-448 · `high`

**中文导读：** 这是“Why Vector Spaces?”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> This theorem tells us how many irreducible representations there are for a finite group, and, more colorfully, that representation theory is a “non-Abelian analogue of Fourier decomposition.” Let ρ : G → End (V) be a representation of G.

### T11. 定理 · PDF p.442-448 · `high`

**中文导读：** 这是“Why Vector Spaces?”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> The basic theorem of the subject is that this array is a square.

### T12. 定理 · PDF p.442-448 · `high`

**中文导读：** 这是“Why Vector Spaces?”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Theorem (the character table is square).

### T13. 公式性陈述 · PDF p.442-448 · `medium`

**中文导读：** 这是“Why Vector Spaces?”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> On the rephave the formula | G | = resentation side, there is a similar formula, which arises from the decomposition of the regular representation L 2 (G) into irreducibles: | G | = V irreducible (dim V) 2.

### T14. 公式性陈述 · PDF p.442-448 · `medium`

**中文导读：** 这是“Why Vector Spaces?”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> It is inconceivable that there might be a similarly simple formula for sums over all subgroups of a group.

### T15. 理论陈述 · PDF p.442-448 · `medium`

**中文导读：** 这是“Why Vector Spaces?”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> When G = Z /n Z, our description of the n irreducible representations above implies that all the entries of this matrix are roots of unity.

### T16. 定理 · PDF p.442-448 · `high`

**中文导读：** 这是“Why Vector Spaces?”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> The obvious question—Where did the first table come from?—indicates the main problem with the theorem: though it tells us the shape of the character table, it leaves us no closer to understanding what the actual 5.

### T17. 公式性陈述 · PDF p.442-448 · `medium`

**中文导读：** 这是“Why Vector Spaces?”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> The first is the “trivial” one-dimensional representation: the homomorphism ρ : D 8 → GL 1 that takes every element of D 8 to the identity.

### T18. 理论陈述 · PDF p.442-448 · `medium`

**中文导读：** 这是“Why Vector Spaces?”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> The equality | G | = 8 = 2 2 + 1 + 1 + (dim V 4) 2 + (dim V 5) 2 implies that these missing representations are one dimensional.

### T19. 公式性陈述 · PDF p.442-448 · `medium`

**中文导读：** 这是“Why Vector Spaces?”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Since this map squares to the identity map, it gives us an action of Z / 2 Z on S 1, which becomes a representation of Z / 2 Z on H 1 (S 1) = R (which represents the identity as multiplication by 1 and the other element of Z / 2 Z as multiplication by - 1).


## 数学概念清单

- **所有 — all** · PDF p.443
- **action — action** · PDF p.443
- **acts — acts** · PDF p.443
- **dihedral — dihedral** · PDF p.443
- **群 — group** · PDF p.443
- **vertices — vertices** · PDF p.443
- **faithful — faithful** · PDF p.443
- **向量空间 — vector space** · PDF p.443
- **linearly — linearly** · PDF p.443
- **表示 — representation** · PDF p.443
- **线性 — linear** · PDF p.443
- **stabilizer — stabilizer** · PDF p.444
- **conjugate subgroup — conjugate subgroup** · PDF p.444
- **orbit — orbit** · PDF p.444
- **ordered pairs — ordered pairs** · PDF p.444
- **transitive — transitive** · PDF p.444
- **非 — not** · PDF p.444
- **subgroup — subgroup** · PDF p.444
- **decom — decom-** · PDF p.444
- **posing into objects 该 cannot be 进一步 decomposed — posing into objects that cannot be further decomposed** · PDF p.444
- **just horrible — just horrible** · PDF p.444
- **left coset — left coset** · PDF p.444
- **added — added** · PDF p.445
- **数 — number** · PDF p.445
- **invariant — -invariant** · PDF p.445
- **irreducible 表示 — irreducible representations** · PDF p.445
- **every — every** · PDF p.446
- **left regular 表示 — left regular representation** · PDF p.446
- **linearized — linearized** · PDF p.446
- **character — character** · PDF p.446
- **conjugacy class — conjugacy class** · PDF p.446
- **表示环 — representation ring** · PDF p.446
- **permutation — permutation** · PDF p.446
- **矩阵 — matrices** · PDF p.446
- **arbitrary — arbitrary** · PDF p.446
- **table — table** · PDF p.446
- **平方 — square** · PDF p.446
- **orthonor — orthonor-** · PDF p.446
- **mal — mal** · PDF p.446
- **集合 — set** · PDF p.446
- **linearize — linearize** · PDF p.446
- **sub — sub-** · PDF p.447
- **群 — groups** · PDF p.447
- **如何许多 — how many** · PDF p.447
- **什么 — what** · PDF p.447
- **induced 表示 — induced representation** · PDF p.447
- **局部 subgroups — -local subgroups** · PDF p.448
- **normalizer — normalizer** · PDF p.448

## 展开的原书交叉引用

### R1. 置换群 (III.68)

- **对应英文:** Permutation Groups
- **图谱节点:** `concept-permutation-groups`
- **出现次数:** 2
- **证据 PDF 页:** 443, 445
> 原文在 PDF 第 443 页显式引用“置换群（III.68）”。
> 原文在 PDF 第 445 页显式引用“置换群（III.68）”。

### R2. Quotients (I.3 §3.3)

- **对应英文:** Quotients
- **图谱节点:** `section-article-i-3-some-fundamental-mathematical-definitions-3-3-quotients-95f999b`
- **出现次数:** 1
- **证据 PDF 页:** 448
> 原文在 PDF 第 448 页显式引用“Quotients（I.3 §3.3）”。

### R3. Eigenvalues and Eigenvectors (I.3 §4.3)

- **对应英文:** Eigenvalues and Eigenvectors
- **图谱节点:** `section-article-i-3-some-fundamental-mathematical-definitions-4-3-eigenvalues-and-eigenvectors-49008f3`
- **出现次数:** 1
- **证据 PDF 页:** 445
> 原文在 PDF 第 445 页显式引用“Eigenvalues and Eigenvectors（I.3 §4.3）”。

### R4. 行列式 (III.15)

- **对应英文:** Determinants
- **图谱节点:** `concept-determinants`
- **出现次数:** 1
- **证据 PDF 页:** 443
> 原文在 PDF 第 443 页显式引用“行列式（III.15）”。

### R5. 傅里叶变换 (III.27)

- **对应英文:** The Fourier Transform
- **图谱节点:** `concept-fourier-transform`
- **出现次数:** 1
- **证据 PDF 页:** 445
> 原文在 PDF 第 445 页显式引用“傅里叶变换（III.27）”。

### R6. 希尔伯特空间 (III.37)

- **对应英文:** Hilbert Spaces
- **图谱节点:** `concept-hilbert-spaces`
- **出现次数:** 1
- **证据 PDF 页:** 446
> 原文在 PDF 第 446 页显式引用“希尔伯特空间（III.37）”。

### R7. Projections (III.50 §3.5)

- **对应英文:** Projections
- **图谱节点:** `section-concept-linear-operators-3-5-projections-b8fd176`
- **出现次数:** 1
- **证据 PDF 页:** 445
> 原文在 PDF 第 445 页显式引用“Projections（III.50 §3.5）”。

### R8. 三角函数 (III.92)

- **对应英文:** Trigonometric Functions
- **图谱节点:** `concept-trigonometric-functions`
- **出现次数:** 1
- **证据 PDF 页:** 445
> 原文在 PDF 第 445 页显式引用“三角函数（III.92）”。

### R9. Homology Groups and the Cohomology Ring (IV.6 §4)

- **对应英文:** Homology Groups and the Cohomology Ring
- **图谱节点:** `section-field-algebraic-topology-4-homology-groups-and-the-cohomology-ring-66693a7`
- **出现次数:** 1
- **证据 PDF 页:** 448
> 原文在 PDF 第 448 页显式引用“Homology Groups and the Cohomology Ring（IV.6 §4）”。

### R10. 有限单群分类 (V.7)

- **对应英文:** The Classification of Finite Simple Groups
- **图谱节点:** `result-finite-simple-groups`
- **出现次数:** 1
- **证据 PDF 页:** 445
> 原文在 PDF 第 445 页显式引用“有限单群分类（V.7）”。


## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
