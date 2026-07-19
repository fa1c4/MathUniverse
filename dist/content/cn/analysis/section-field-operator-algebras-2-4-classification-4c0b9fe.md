---
id: section-field-operator-algebras-2-4-classification-4c0b9fe
lang: cn
name: 分类
name_other: Classification
name_cn: 分类
name_en: Classification
kind: section
kind_label: 原文章节
branch: analysis
branch_name: 分析
summary: 本节围绕“分类”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“算子代数”以及分析知识体系中的位置。
summary_cn: 本节围绕“分类”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“算子代数”以及分析知识体系中的位置。
summary_en: Within “Operator Algebras,” this section studies classification, equivalence, and the invariants used to distinguish
  objects for “Classification.” It is indexed as part of Analysis and connected to the source hierarchy and every explicit
  cross-reference detected in the book.
intuition: ''
objects:
- approxi
- mately 有限 dimensional
- mod
- ule
- subfactor
- 理论
- 代数
- 解析
- spectral radius
- spectral radius 公式
- 正态
- alge
- bra
- identity
- unitary
- projection
- 生成
- commutative
- 有限 rank
- every
- compact
- Gelfand transform
- CAR 代数
- canonical anticommutation
- 关系
- functional calculus
- Compact 算子
- CAR 代数
- 群
- Algebras
key_ideas: []
questions:
- 极限是否存在？
- 误差能否被控制？
- 函数或算子的谱揭示什么？
section: IV.15 §2.4
book_page: 518
book_page_end: 520
pdf_page: 541
pdf_page_end: 543
author: Nigel Higson and John Roe
status: null
status_cn: null
status_en: null
level: 4
value: 1.9200000000000002
color: '#fb7185'
keywords:
- 分类
- Classification
- IV.15 §2.4
- 算子代数
- Operator Algebras
- approxi
- mately 有限 dimensional
- mod
- ule
- subfactor
- 理论
- 代数
- 解析
- spectral radius
- spectral radius 公式
- 正态
- alge
- bra
- identity
- unitary
- projection
- 生成
- commutative
- 有限 rank
- every
- compact
- Gelfand transform
- CAR 代数
- canonical anticommutation
- 关系
- functional calculus
- Compact 算子
- 群
- Algebras
- regular repre
- sentation
- Irrational Rotation 代数
- universal 例子
- 二
- irrational rotation 代数
- simple
- any
source_synopsis_en: ''
outline: []
parent: section-field-operator-algebras-2-von-neumann-algebras-8260e56
parent_article: field-operator-algebras
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: be6d645a7ae3d73714adf34202faaba83e7f6147846dff5641d7045cc54a109a
source_character_count: 11212
content_path: cn/analysis/section-field-operator-algebras-2-4-classification-4c0b9fe.md
relations:
- target: section-field-operator-algebras-2-von-neumann-algebras-8260e56
  type: belongs_to
  label: 归属
  note: “分类”是“冯·诺伊曼代数”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: core-classification
  type: explains
  label: 解释
  note: 原文章节“分类”直接解释或展开知识节点“分类”。
  directed: true
  weight: 0.78
  hidden: false
  layer: source-alignment
- target: concept-compactness
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“分类”显式引用“紧致性与紧化（III.9）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 542
  count: 1
  evidence_en:
  - '3.1 If X is a compact [III.9] topological space [III.90], then the collection C(X) of continuous functions f :'
- target: concept-knot-polynomials
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“分类”显式引用“结多项式（III.44）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 541
  count: 1
  evidence_en:
  - have also appeared in other apparently quite unrelated parts of mathematics, notably knot theory [III.44]. C ∗ -Algebras
- target: section-field-geometric-group-theory-2-presenting-groups-15df424
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“分类”显式引用“Presenting Groups（IV.10 §2）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 541
  count: 1
  evidence_en:
  - groups. Of special interest is the case of free groups [IV.10 §2], around which has flourished the subject of free probability
    theory. Despite intensive effort, some
- target: concept-topological-spaces
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“分类”显式引用“拓扑空间（III.90）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 542
  count: 1
  evidence_en:
  - '3.1 If X is a compact [III.9] topological space [III.90], then the collection C(X) of continuous functions f :'
math_content_version: 0.5.0
source_catalog_id: section-field-operator-algebras-2-4-classification-4c0b9fe
definition_count: 5
theory_statement_count: 16
formula_count: 34
concept_marker_count: 38
expanded_reference_count: 4
formula_confidence:
  high: 25
  low: 7
  medium: 2
---

# 分类

> English: **Classification**

## 概览

本节围绕“分类”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“算子代数”以及分析知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**分析**
- 原书位置：**IV.15 §2.4**
- 书中页码：**518**
- PDF 页码：**541**
- 作者：**Nigel Higson and John Roe**
- 所属文章：**算子代数** / Operator Algebras

## 核心问题

- 极限是否存在？
- 误差能否被控制？
- 函数或算子的谱揭示什么？

## 直接联系

- **归属** → **冯·诺伊曼代数**：“分类”是“冯·诺伊曼代数”之下的原文章节节点。
- **解释** → **分类**：原文章节“分类”直接解释或展开知识节点“分类”。
- **书内交叉引用** → **紧致性与紧化**：原书在“分类”中显式指向“紧致性与紧化”（聚合 1 次）。
- **书内交叉引用** → **结多项式**：原书在“分类”中显式指向“结多项式”（聚合 1 次）。
- **书内交叉引用** → **用生成元与关系展示群**：原书在“分类”中显式指向“用生成元与关系展示群”（聚合 1 次）。
- **书内交叉引用** → **拓扑空间**：原书在“分类”中显式指向“拓扑空间”（聚合 1 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# 分类：完整数学理论卡

> English: **Classification**

## 来源与覆盖

- **原书位置:** IV.15 §2.4
- **数学分支:** analysis
- **定义陈述:** 5
- **理论陈述:** 16
- **公式:** 34
- **概念标记:** 38
- **显式引用:** 4

## 严谨定义与定义性陈述

### D1. commutative

- **英文术语:** commutative
- **证据位置:** PDF p.541-543; confidence `medium`

**中文结构化表述：** commutative 的充要条件为：T is normal; this is one reason for the importance of normal operators。

**原文严谨表述：**

> The C ∗ -algebra generated by T is commutative if and only if T is normal; this is one reason for the importance of normal operators.

### D2. compact

- **英文术语:** compact
- **证据位置:** PDF p.541-543; confidence `medium`

**中文结构化表述：** compact 的充要条件为：that Hilbert space is finite dimensional。

**原文严谨表述：**

> The identity operator on a Hilbert space is compact if and only if that Hilbert space is finite dimensional.

### D3. canonical anticommutation

- **英文术语:** canonical anticommutation
- **证据位置:** PDF p.541-543; confidence `high`

**中文结构化表述：** 原文将该对象命名为“canonical anticommutation”；严格条件见英文陈述。

**原文严谨表述：**

> A This is called the CAR algebra, because it contains elements that represent the canonical anticommutation relations that arise in quantum theory.

### D4. 生成

- **英文术语:** generated
- **证据位置:** PDF p.541-543; confidence `high`

**中文结构化表述：** 当满足以下条件时，称该对象为“生成”： G is a group and g ↦ U g is a unitary representation of G on a Hilbert space H, we can consider the smallest C ∗ -algebra of operators on H containing all the U g; this is called the C ∗ -algebra generated by the representation。

**原文严谨表述：**

> Group C ∗ -Algebras 3.2.3 If G is a group and g ↦ U g is a unitary representation of G on a Hilbert space H, we can consider the smallest C ∗ -algebra of operators on H containing all the U g; this is called the C ∗ -algebra generated by the representation.

### D5. 理论

- **英文术语:** theory
- **证据位置:** PDF p.541-543; confidence `medium`

**中文结构化表述：** 理论 的充要条件为：α 1 ± α 2 is an integer。

**原文严谨表述：**

> Using K -theory (see below) it has been shown that A α 1 is isomorphic to A α 2 if and only if α 1 ± α 2 is an integer.


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. inequality · PDF p.541 · `high`

$$
∥T∥= \sup{∥Tu∥: ∥u∥\le 1}.
$$

- **原始转写:** `∥T∥= sup{∥Tu∥: ∥u∥⩽1}.`
- **英文上下文:** multiplication, and formation of adjoints; and analytic structures, such as the operator norm These structures are not independent of one another. Suppose, for instance, that ∥T∥< 1 (an analytic hypoth-
- **转写说明:** clean mathematical typography

### F2. inequality · PDF p.541 · `high`

$$
∥T∥<
$$

- **原始转写:** `∥T∥<`
- **英文上下文:** Suppose, for instance, that ∥T∥< 1 (an analytic hypoth-
- **转写说明:** clean mathematical typography

### F3. limit · PDF p.541 · `low`

$$
S = I + T + T^{2} + T^{3} + \cdot \cdot \cdot
$$

- **原始转写:** `S = I + T + T2+ T3+ · · ·`
- **英文上下文:** Suppose, for instance, that ∥T∥< 1 (an analytic hypothesis). Then the geometric series converges in B(H), and its limit S satisfies S(I -T) = (I -T)S = I.
- **转写说明:** expression appears truncated

### F4. limit · PDF p.541 · `high`

$$
S(I -T) = (I -T)S = I.
$$

- **原始转写:** `S(I -T) = (I -T)S = I.`
- **英文上下文:** S = I + T + T2+ T3+ · · · converges in B(H), and its limit S satisfies It follows that I -T is invertible in B(H) (an algebraic conclusion). One can easily deduce from this that the
- **转写说明:** clean mathematical typography

### F5. equation-or-identity · PDF p.541 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
r(T) =
```

- **原始转写:** `r(T) =`
- **英文上下文:** further in the same direction. It asserts that r(T) =
- **转写说明:** expression appears truncated

### F6. equation-or-identity · PDF p.541 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
∥_{n \to \infty}T^{n} ∥^{1 /n} . If T is normal (TT^{\ast} = T^{\ast} T
```

- **原始转写:** `n→∞∥Tn∥1/n. If T is normal (TT∗= T∗T`
- **英文上下文:** The remarkable spectral radius formula goes much further in the same direction. It asserts that r(T) = particular if T is self-adjoint, then it may be shown that ∥Tn∥= ∥T∥n. As a result, the spectral radius of T is
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F7. equation-or-identity · PDF p.541 · `high`

$$
∥T^{n} ∥= ∥T∥^{n}
$$

- **原始转写:** `∥Tn∥= ∥T∥n`
- **英文上下文:** ∥Tn∥= ∥T∥n. As a result, the spectral radius of T is
- **转写说明:** clean mathematical typography

### F8. equation-or-identity · PDF p.541 · `high`

$$
∥a^{\ast}a∥= ∥a∥^{2},
$$

- **原始转写:** `∥a∗a∥= ∥a∥2,`
- **英文上下文:** here, but it is worth mentioning that a crucial condition relating norm, multiplication, and ∗-operation is a ∈A, called the C∗-identity for A. We also note that special
- **转写说明:** clean mathematical typography

### F9. mathematical-expression · PDF p.541 · `high`

$$
a \in A,
$$

- **原始转写:** `a ∈A,`
- **英文上下文:** relating norm, multiplication, and ∗-operation is ∥a∗a∥= ∥a∥2, called the C∗-identity for A. We also note that special classes of operators on Hilbert space (unitaries, orthog-
- **转写说明:** clean mathematical typography

### F10. equation-or-identity · PDF p.541 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
uu^{\ast} = u^{\ast}u =
```

- **原始转写:** `uu∗= u∗u =`
- **英文上下文:** satisfies uu∗= u∗u = 1, and a projection p satisfies
- **转写说明:** expression appears truncated

### F11. equation-or-identity · PDF p.541 · `high`

$$
p = p^{2} = p^{\ast}.
$$

- **原始转写:** `p = p2= p∗.`
- **英文上下文:** in a general C∗-algebra. For example, a unitary u ∈A satisfies uu∗= u∗u = 1, and a projection p satisfies A simple example of a C∗-algebra is obtained by starting with a single operator T ∈B(H). The collec-
- **转写说明:** clean mathematical typography

### F12. mathematical-expression · PDF p.541 · `high`

$$
T \in B(H)
$$

- **原始转写:** `T ∈B(H)`
- **英文上下文:** starting with a single operator T ∈B(H). The collec-
- **转写说明:** clean mathematical typography

### F13. mathematical-expression · PDF p.541 · `high`

$$
S \in B(H)
$$

- **原始转写:** `S ∈B(H)`
- **英文上下文:** tion of all operators S ∈B(H) that can be obtained as
- **转写说明:** clean mathematical typography

### F14. equation-or-identity · PDF p.542 · `high`

$$
a = -a^{\ast}
$$

- **原始转写:** `a = -a∗`
- **英文上下文:** a = log u of the algebra such that a = -a∗and u = ea.
- **转写说明:** clean mathematical typography

### F15. equation-or-identity · PDF p.542 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
∥f∥=
```

- **原始转写:** `∥f∥=`
- **英文上下文:** ited from the usual ones on C) and a norm ∥f∥=
- **转写说明:** expression appears truncated

### F16. mathematical-expression · PDF p.542 · `high`

$$
{|f (x)| : x \in X}
$$

- **原始转写:** `{|f (x)| : x ∈X}`
- **英文上下文:** sup{|f (x)| : x ∈X}. In fact, these operations make
- **转写说明:** clean mathematical typography

### F17. transform · PDF p.542 · `high`

$$
\xi : A \to \mathbb{C}
$$

- **原始转写:** `ξ : A →C`
- **英文上下文:** phisms ξ : A →C, and the Gelfand transform then
- **转写说明:** clean mathematical typography

### F18. mathematical-expression · PDF p.542 · `high`

$$
M_{1}(\mathbb{C}) \to M_{2}(\mathbb{C}) \to M_{3}(\mathbb{C}) \to \cdot \cdot \cdot,
$$

- **原始转写:** `M1(C) →M2(C) →M3(C) →· · ·,`
- **英文上下文:** Further Examples of C∗-Algebras The Compact Operators
- **转写说明:** clean mathematical typography

### F19. mathematical-expression · PDF p.542 · `medium`

$$
\xi \mapsto \xi (a)
$$

- **原始转写:** `ξ ↦ξ(a)`
- **英文上下文:** associates with a ∈A the function ξ ↦ξ(a) from X
- **转写说明:** fragment, residual prose, or long multi-line expression

### F20. definition · PDF p.542 · `medium`

$$
S \mapsto \langle Sv, v\rangle
$$

- **原始转写:** `S ↦⟨Sv, v⟩`
- **英文上下文:** then the formula S ↦⟨Sv, v⟩defines a state φ on A.
- **转写说明:** fragment, residual prose, or long multi-line expression

### F21. equation-or-identity · PDF p.542 · `high`

$$
A = C(X)
$$

- **原始转写:** `A = C(X)`
- **英文上下文:** space of functions on X, and elements of A = C(X)
- **转写说明:** clean mathematical typography

### F22. mathematical-expression · PDF p.542 · `low`

$$
A_{1} \to A_{2} \to A_{3} \to \cdot \cdot \cdot
$$

- **原始转写:** `A1 →A2 →A3 →· · ·`
- **英文上下文:** sequence A1 →A2 →A3 →· · · depends on the homo-
- **转写说明:** expression appears truncated

### F23. mathematical-expression · PDF p.542 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
A_{i}.)
```

- **原始转写:** `Ai.)`
- **英文上下文:** morphisms Ai →Ai+1 as well as on the algebras Ai.)
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F24. mathematical-expression · PDF p.542 · `high`

$$
A_{i} \to A_{i + 1}
$$

- **原始转写:** `Ai →Ai+1`
- **英文上下文:** morphisms Ai →Ai+1 as well as on the algebras Ai.)
- **转写说明:** clean mathematical typography

### F25. mathematical-expression · PDF p.542 · `high`

$$
M_{1}(\mathbb{C}) \to M_{2}(\mathbb{C}) \to M_{4}(\mathbb{C}) \to \cdot \cdot \cdot,
$$

- **原始转写:** `M1(C) →M2(C) →M4(C) →· · ·,`
- **英文上下文:**. The CAR Algebra
- **转写说明:** clean mathematical typography

### F26. inequality · PDF p.542 · `high`

$$
∥u -1∥<
$$

- **原始转写:** `∥u -1∥<`
- **英文上下文:** ∥u -1∥< 2. Then the spectrum of u is a subset of the
- **转写说明:** clean mathematical typography

### F27. mathematical-expression · PDF p.543 · `high`

$$
g \mapsto U_{g}
$$

- **原始转写:** `g ↦Ug`
- **英文上下文:** If G is a group and g ↦Ug is a unitary representation
- **转写说明:** clean mathematical typography

### F28. mathematical-expression · PDF p.543 · `high`

$$
C^{\ast} (\mathbb{Z})
$$

- **原始转写:** `C∗(Z)`
- **英文上下文:** a copy of C∗(Z).) This allows us to give a concrete rep-
- **转写说明:** clean mathematical typography

### F29. mathematical-expression · PDF p.543 · `high`

$$
L^{2}(S^{1})
$$

- **原始转写:** `L2(S1)`
- **英文上下文:** resentation of Aα on the Hilbert space L2(S1), where U
- **转写说明:** clean mathematical typography

### F30. definition · PDF p.543 · `high`

$$
z : S^{1} \to \mathbb{C}.
$$

- **原始转写:** `z : S1→C.`
- **英文上下文:** resentation of Aα on the Hilbert space L2(S1), where U is the rotation through 2πα and V is multiplication by Fredholm Operators A Fredholm operator between Hilbert spaces is defined
- **转写说明:** clean mathematical typography

### F31. mathematical-expression · PDF p.543 · `high`

$$
ℓ^{2}(G)
$$

- **原始转写:** `ℓ2(G)`
- **英文上下文:** sentation on the Hilbert space ℓ2(G) generated by G,
- **转写说明:** clean mathematical typography

### F32. definition · PDF p.543 · `high`

$$
C(S^{1}) \cong C\frac{\ast}{r}(\mathbb{Z})
$$

- **原始转写:** `C(S1) ≊Cr∗(Z)`
- **英文上下文:** by the Gelfand-Naimark theorem. In fact, X is the unit circle S1, and the isomorphism takes a function on the circle to its Fourier series. States defined on group C∗-algebras correspond
- **转写说明:** clean mathematical typography

### F33. mathematical-expression · PDF p.543 · `high`

$$
C^{\ast} (\mathbb{Z}) \to A
$$

- **原始转写:** `C∗(Z) →A`
- **英文上下文:** one and only one homomorphism C∗(Z) →A sending
- **转写说明:** clean mathematical typography

### F34. equation-or-identity · PDF p.543 · `high`

$$
UV = e^{2 \pi i \alpha} VU,
$$

- **原始转写:** `UV = e2πiαVU,`
- **英文上下文:** algebra generated by two unitaries U, V subject to the relation where α is irrational, we obtain a noncommutative C∗- algebra called the irrational rotation algebra Aα. The
- **转写说明:** clean mathematical typography


## 定理、命题与理论陈述

### T1. 定理 · PDF p.541-543 · `high`

**中文导读：** 这是“分类”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> A remarkable and surprising theorem of Vaughan Jones shows that, in the type II situation, where continuous values of dimensions are the norm, the dimensions of subfactors can in certain situations assume only a discrete range of values.

### T2. 公式性陈述 · PDF p.541-543 · `medium`

**中文导读：** 这是“分类”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> The remarkable spectral radius formula goes much further in the same direction.

### T3. 理论陈述 · PDF p.541-543 · `medium`

**中文导读：** 这是“分类”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> It asserts that r(T) = lim n →∞ ∥ T n ∥ 1 /n.

### T4. 公式性陈述 · PDF p.541-543 · `medium`

**中文导读：** 这是“分类”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> A detailed definition would be out of place here, but it is worth mentioning that a crucial condition relating norm, multiplication, and ∗ -operation is ∥ a ∗ a ∥= ∥ a ∥ 2, a ∈ A, called the C ∗ -identity for A.

### T5. 理论陈述 · PDF p.541-543 · `medium`

**中文导读：** 这是“分类”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> A basic result of Gelfand and Naimark asserts that every commutative C ∗ -algebra is isomorphic to some C(X).

### T6. 定理 · PDF p.541-543 · `high`

**中文导读：** 这是“分类”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> The Gelfand-Naimark theorem is a foundational result of operator theory.

### T7. 定理 · PDF p.541-543 · `high`

**中文导读：** 这是“分类”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> For example, a modern proof of the spectral theorem might proceed as follows.

### T8. 定理 · PDF p.541-543 · `high`

**中文导读：** 这是“分类”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> By the Gelfand-Naimark theorem, A is isomorphic to C(X) for some space X, which may in fact be identified with the spectrum of T.

### T9. 公式性陈述 · PDF p.541-543 · `medium`

**中文导读：** 这是“分类”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> If v is a unit vector in H, then the formula S ↦⟨ Sv, v ⟩ defines a state φ on A.

### T10. 理论陈述 · PDF p.541-543 · `medium`

**中文导读：** 这是“分类”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> A small additional argument shows that T is unitarily equivalent to this multiplication operator, or at least to a direct sum of such operators (which is itself a multiplication operator on a larger space).

### T11. 定理 · PDF p.541-543 · `high`

**中文导读：** 这是“分类”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Since the Gelfand-Naimark theorem tells us that any self-adjoint element of a C ∗ -algebra A sits inside an algebra isomorphic to the continuous functions on the spectrum of a, we conclude that if a ∈ A is selfadjoint, and if f is a continuous function defined on the spectrum of a, then an operator f(a) exists in A.

### T12. 公式性陈述 · PDF p.541-543 · `medium`

**中文导读：** 这是“分类”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> The path t ↦ e ta, 0 ⩽ t ⩽ 1, is then a continuous path of unitaries in A connecting u to the identity.

### T13. 公式性陈述 · PDF p.541-543 · `medium`

**中文导读：** 这是“分类”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Thus every unitary sufficiently close to the identity is connected to the identity by a unitary path.

### T14. 公式性陈述 · PDF p.541-543 · `medium`

**中文导读：** 这是“分类”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> The identity operator on a Hilbert space is compact if and only if that Hilbert space is finite dimensional.

### T15. 定理 · PDF p.541-543 · `high`

**中文导读：** 这是“分类”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Since this is a commutative group, its C ∗ -algebra is also commutative, and thus it is isomorphic to C(X) for a suitable X, by the Gelfand-Naimark theorem.

### T16. 理论陈述 · PDF p.541-543 · `medium`

**中文导读：** 这是“分类”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> It can be shown that the irrational rotation algebra is simple, which implies that any pair of unitaries U, V satisfying the commutation relation above will generate IV.


## 数学概念清单

- **approxi — approxi-** · PDF p.541
- **mately 有限 dimensional — mately finite dimensional** · PDF p.541
- **mod — mod-** · PDF p.541
- **ule — ule** · PDF p.541
- **subfactor — subfactor** · PDF p.541
- **理论 — theory** · PDF p.541
- **代数 — algebraic** · PDF p.541
- **解析 — analytic** · PDF p.541
- **spectral radius — spectral radius** · PDF p.541
- **spectral radius 公式 — spectral radius formula** · PDF p.541
- **正态 — normal** · PDF p.541
- **alge — -alge-** · PDF p.541
- **bra — bra** · PDF p.541
- **identity — -identity** · PDF p.541
- **unitary — unitary** · PDF p.541
- **projection — projection** · PDF p.541
- **生成 — generated** · PDF p.542
- **commutative — commutative** · PDF p.542
- **有限 rank — finite rank** · PDF p.542
- **every — every** · PDF p.542
- **compact — compact** · PDF p.542
- **Gelfand transform — Gelfand transform** · PDF p.542
- **CAR 代数 — CAR algebra** · PDF p.542
- **canonical anticommutation — canonical anticommutation** · PDF p.542
- **关系 — relations** · PDF p.542
- **functional calculus — functional calculus** · PDF p.542
- **Compact 算子 — The Compact Operators** · PDF p.542
- **CAR 代数 — The CAR Algebra** · PDF p.542
- **群 — Group** · PDF p.543
- **Algebras — -Algebras** · PDF p.543
- **regular repre — regular repre-** · PDF p.543
- **sentation — sentation** · PDF p.543
- **Irrational Rotation 代数 — The Irrational Rotation Algebra** · PDF p.543
- **universal 例子 — universal example** · PDF p.543
- **二 — two** · PDF p.543
- **irrational rotation 代数 — irrational rotation algebra** · PDF p.543
- **simple — simple** · PDF p.543
- **any — any** · PDF p.543

## 展开的原书交叉引用

### R1. 结多项式 (III.44)

- **对应英文:** Knot Polynomials
- **图谱节点:** `concept-knot-polynomials`
- **出现次数:** 1
- **证据 PDF 页:** 541
> 原文在 PDF 第 541 页显式引用“结多项式（III.44）”。

### R2. 紧致性与紧化 (III.9)

- **对应英文:** Compactness and Compactification
- **图谱节点:** `concept-compactness`
- **出现次数:** 1
- **证据 PDF 页:** 542
> 原文在 PDF 第 542 页显式引用“紧致性与紧化（III.9）”。

### R3. 拓扑空间 (III.90)

- **对应英文:** Topological Spaces
- **图谱节点:** `concept-topological-spaces`
- **出现次数:** 1
- **证据 PDF 页:** 542
> 原文在 PDF 第 542 页显式引用“拓扑空间（III.90）”。

### R4. Presenting Groups (IV.10 §2)

- **对应英文:** Presenting Groups
- **图谱节点:** `section-field-geometric-group-theory-2-presenting-groups-15df424`
- **出现次数:** 1
- **证据 PDF 页:** 541
> 原文在 PDF 第 541 页显式引用“Presenting Groups（IV.10 §2）”。


## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
