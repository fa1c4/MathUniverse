---
id: section-field-vertex-operator-algebras-2-2-conformal-field-theory-06e8c9d
lang: cn
name: 共形场论
name_other: Conformal Field Theory
name_cn: 共形场论
name_en: Conformal Field Theory
kind: section
kind_label: 原文章节
branch: math-physics
branch_name: 数学物理
summary: 本节围绕“共形场论”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“顶点算子代数”以及数学物理知识体系中的位置。
summary_cn: 本节围绕“共形场论”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“顶点算子代数”以及数学物理知识体系中的位置。
summary_en: Within “Vertex Operator Algebras,” this section develops the topic's definitions, questions, examples, and conceptual
  relationships for “Conformal Field Theory.” It is indexed as part of Mathematical Physics and connected to the source hierarchy
  and every explicit cross-reference detected in the book.
intuition: ''
objects:
- stress-energy tensor
- almost
- Virasoro 代数
- central charge
- projec
- tive 表示
- state
- 域 correspondence
- 算子 product expansion
- chiral 代数
- rational
- conformal
- chiral 基本块
- 模函数
- ϕ holomora 形式化 power series phic if this 形式化 power series 能够 be identified ϕ
- V
key_ideas: []
questions:
- 物理规律对应什么数学结构？
- 对称性带来哪些守恒量？
- 怎样严格化物理预测？
section: IV.17 §2.2
book_page: 543
book_page_end: 545
pdf_page: 566
pdf_page_end: 568
author: Terry Gannon
status: null
status_cn: null
status_en: null
level: 4
value: 1.9200000000000002
color: '#f97316'
keywords:
- 共形场论
- Conformal Field Theory
- IV.17 §2.2
- 顶点算子代数
- Vertex Operator Algebras
- stress-energy tensor
- almost
- Virasoro 代数
- central charge
- projec
- tive 表示
- state
- 域 correspondence
- 算子 product expansion
- chiral 代数
- rational
- conformal
- chiral 基本块
- 模函数
- ϕ holomora 形式化 power series phic if this 形式化 power series 能够 be identified ϕ
- V
source_synopsis_en: ''
outline: []
parent: section-field-vertex-operator-algebras-2-where-voas-come-from-d9620a5
parent_article: field-vertex-operator-algebras
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: 41d7a447605b15586f334020e0f83d490746f6ca908ef14fe43462e192061ae4
source_character_count: 10535
content_path: cn/math-physics/section-field-vertex-operator-algebras-2-2-conformal-field-theory-06e8c9d.md
relations:
- target: section-field-vertex-operator-algebras-2-where-voas-come-from-d9620a5
  type: belongs_to
  label: 归属
  note: “共形场论”是“顶点算子代数从何而来”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: concept-braid-groups
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“共形场论”显式引用“辫群（III.4）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 568
  count: 1
  evidence_en:
  - This Γ g,n -representation is the source, for instance, of Jones’s relation of the braid group [III.4] (and hence knots
    [III.44]) to subfactors, Borcherds’s explanation
- target: section-article-i-3-some-fundamental-mathematical-definitions-5-6-holomorphic-functions-bc85223
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“共形场论”显式引用“Holomorphic Functions（I.3 §5.6）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 566
  count: 1
  evidence_en:
  - identify R 2 with the complex plane C , then any holomorphic function [I.3 §5.6] f(z) that does not have
- target: concept-knot-polynomials
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“共形场论”显式引用“结多项式（III.44）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 568
  count: 1
  evidence_en:
  - Jones’s relation of the braid group [III.4] (and hence knots [III.44]) to subfactors, Borcherds’s explanation of “Monstrous
    Moonshine,” the Drinfel’d-Kohno mon-
math_content_version: 0.5.0
source_catalog_id: section-field-vertex-operator-algebras-2-2-conformal-field-theory-06e8c9d
definition_count: 15
theory_statement_count: 4
formula_count: 38
concept_marker_count: 16
expanded_reference_count: 3
formula_confidence:
  high: 30
  low: 5
  medium: 3
---

# 共形场论

> English: **Conformal Field Theory**

## 概览

本节围绕“共形场论”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“顶点算子代数”以及数学物理知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**数学物理**
- 原书位置：**IV.17 §2.2**
- 书中页码：**543**
- PDF 页码：**566**
- 作者：**Terry Gannon**
- 所属文章：**顶点算子代数** / Vertex Operator Algebras

## 核心问题

- 物理规律对应什么数学结构？
- 对称性带来哪些守恒量？
- 怎样严格化物理预测？

## 直接联系

- **归属** → **顶点算子代数从何而来**：“共形场论”是“顶点算子代数从何而来”之下的原文章节节点。
- **书内交叉引用** → **辫群**：原书在“共形场论”中显式指向“辫群”（聚合 1 次）。
- **书内交叉引用** → **全纯函数**：原书在“共形场论”中显式指向“全纯函数”（聚合 1 次）。
- **书内交叉引用** → **结多项式**：原书在“共形场论”中显式指向“结多项式”（聚合 1 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# Conformal Field Theory：完整数学理论卡

> English: **Conformal Field Theory**

## 来源与覆盖

- **原书位置:** IV.17 §2.2
- **数学分支:** math-physics
- **定义陈述:** 15
- **理论陈述:** 4
- **公式:** 38
- **概念标记:** 16
- **显式引用:** 3

## 严谨定义与定义性陈述

### D1. Definition 1

- **英文术语:** Definition 1
- **证据位置:** PDF p.566-568; confidence `medium`

**中文结构化表述：** “”的严格含义由下列英文陈述给出。

**原文严谨表述：**

> We shall explain what this means in the next paragraphs, but for now it is enough to know that a CFT is a particularly symmetrical kind of quantum field theory.

### D2. conformal

- **英文术语:** conformal
- **证据位置:** PDF p.566-568; confidence `medium`

**中文结构化表述：** “conformal”的严格含义由下列英文陈述给出。

**原文严谨表述：**

> This means that the space of all local conformal trans- formations in R n is n + 2 dimensional.

### D3. conformal

- **英文术语:** conformal
- **证据位置:** PDF p.566-568; confidence `medium`

**中文结构化表述：** “conformal”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> This allows us to say what we mean by conformal symmetries of the cylinder.

### D4. ϕ holomora 形式化 power series phic if this 形式化 power series 能够 be identified ϕ

- **英文术语:** ϕ holomora formal power series phic if this formal power series can be identified with ϕ
- **证据位置:** PDF p.566-568; confidence `medium`

**中文结构化表述：** “ϕ holomora 形式化 power series phic if this 形式化 power series 能够 be identified ϕ”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> We call ϕ holomora formal power series phic if this formal power series can be identified with ϕ, in a sense that we shall discuss more in section 3.1.

### D5. V

- **英文术语:** V
- **证据位置:** PDF p.566-568; confidence `medium`

**中文结构化表述：** “V”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> We will focus on the space of holomorphic fields ϕ(z), which we call V.

### D6. Virasoro 代数

- **英文术语:** Virasoro algebra
- **证据位置:** PDF p.566-568; confidence `high`

**中文结构化表述：** 原文将该对象命名为“Virasoro 代数”；严格条件见英文陈述。

**原文严谨表述：**

> The resulting infinite-dimensional Lie algebra is called the Virasoro algebra Vir.

### D7. central charge

- **英文术语:** central charge
- **证据位置:** PDF p.566-568; confidence `high`

**中文结构化表述：** 原文将该对象命名为“central charge”；严格条件见英文陈述。

**原文严谨表述：**

> The number c appearing in (4) is called the central charge of the CFT and is a rough (3) measure of its size.

### D8. Virasoro 代数

- **英文术语:** Virasoro algebra
- **证据位置:** PDF p.566-568; confidence `medium`

**中文结构化表述：** “Virasoro 代数”的严格含义由下列英文陈述给出。

**原文严谨表述：**

> In our case, the state space H carries inside it a true representation of the Virasoro algebra Vir, which is useful as it means Vir can be used to organize H.

### D9. 域 correspondence

- **英文术语:** field correspondence
- **证据位置:** PDF p.566-568; confidence `high`

**中文结构化表述：** 原文将该对象命名为“域 correspondence”；严格条件见英文陈述。

**原文严谨表述：**

> Any quantum field theory has what is called a statefield correspondence : with each field ϕ one associates its incoming state, which is the limit as the time t tends to -∞ of ϕ | 0 ⟩ (as always, | 0 ⟩ is the vacuum state in H and ϕ acts on states).

### D10. Definition 10

- **英文术语:** Definition 10
- **证据位置:** PDF p.566-568; confidence `medium`

**中文结构化表述：** “”的严格含义由下列英文陈述给出。

**原文严谨表述：**

> This means we can identify H and V and use states to label all fields.

### D11. 算子 product expansion

- **英文术语:** operator product expansion
- **证据位置:** PDF p.566-568; confidence `medium`

**中文结构化表述：** “算子 product expansion”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> By the operator product expansion, we mean expanding products ϕ 1 (z 1)ϕ 2 (z 2) as sums of the form h (z 1 - z 2) h O h (z 1).

### D12. Definition 12

- **英文术语:** Definition 12
- **证据位置:** PDF p.566-568; confidence `medium`

**中文结构化表述：** “”的严格含义由下列英文陈述给出。

**原文严谨表述：**

> Being an observable, L 0 is diagonalizable on H, which means that any state v ∈ h v h, where v h ∈H has H can be written as a sum energy h : that is, L 0 v h = hv h.

### D13. Definition 13

- **英文术语:** Definition 13
- **证据位置:** PDF p.566-568; confidence `medium`

**中文结构化表述：** “”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> Recall that the full CFT consists of V and ¯ V spliced together.

### D14. rational

- **英文术语:** rational
- **证据位置:** PDF p.566-568; confidence `medium`

**中文结构化表述：** “rational”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> We call the CFT rational if V ⊕ ¯ V is so large that it has finite index, in an appropriate sense, in the full space of quantum fields in the CFT.

### D15. chiral 基本块

- **英文术语:** chiral blocks
- **证据位置:** PDF p.566-568; confidence `medium`

**中文结构化表述：** “chiral 基本块”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> These chiral quantities are called conformal or chiral blocks, and are found using simple Feynman-like rules applied to dissections like figure 2.


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. mathematical-expression · PDF p.566 · `high`

$$
n+2
$$

- **原始转写:** `n+2`
- **英文上下文:** dimensional. However, when
- **转写说明:** clean mathematical typography

### F2. mathematical-expression · PDF p.567 · `high`

$$
T(z)z^{- n - 3} dz
$$

- **原始转写:** `T(z)z-n-3dz`
- **英文上下文:** IV. Branches of Mathematics “conserved charges” here) by Ln = nLnz-n-2, we find that they almost real-
- **转写说明:** clean mathematical typography

### F3. mathematical-expression · PDF p.567 · `high`

$$
L_{n n}z^{- n - 2}
$$

- **原始转写:** `nLnz-n-2`
- **英文上下文:** nLnz-n-2, we find that they almost real-
- **转写说明:** clean mathematical typography

### F4. equation-or-identity · PDF p.567 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
T(z) =
```

- **原始转写:** `T(z) =`
- **英文上下文:** “conserved charges” here) by Ln = nLnz-n-2, we find that they almost realize the conformal algebra: instead of (3), however, they obey the slightly more complicated relations
- **转写说明:** expression appears truncated

### F5. mathematical-expression · PDF p.567 · `high`

$$
m(m^{2} -1)
$$

- **原始转写:** `m(m2-1)`
- **英文上下文:** ize the conformal algebra: instead of (3), however, they obey the slightly more complicated relations cI, (4)
- **转写说明:** clean mathematical typography

### F6. equation-or-identity · PDF p.567 · `high`

$$
[L_{m}, L_{n}] = (m -n)L_{m + n} + \delta _{n, - m}
$$

- **原始转写:** `[Lm, Ln] = (m -n)Lm+n + δn,-m`
- **英文上下文:** cI, (4) where I is the identity. In other words, the operators Ln and I form an extension of the conformal algebra by I.
- **转写说明:** clean mathematical typography

### F7. transform · PDF p.567 · `high`

$$
l_{n}, n \in \mathbb{Z},
$$

- **原始转写:** `ln, n ∈Z,`
- **英文上下文:** mal transformations. This algebra has a basis ln, n ∈Z,
- **转写说明:** clean mathematical typography

### F8. transform · PDF p.567 · `high`

$$
[l_{m}, l_{n}] = (m -n)l_{m + n}.
$$

- **原始转写:** `[lm, ln] = (m -n)lm+n.`
- **英文上下文:** mal transformations. This algebra has a basis ln, n ∈Z, that obeys the Lie-bracket relations The algebraic interpretation of the conformal symmetry of CFT turns out to be that these basis elements ln
- **转写说明:** clean mathematical typography

### F9. inequality · PDF p.567 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
\le \theta < 2\pi
```

- **原始转写:** `⩽θ < 2π`
- **英文上下文:** time t < 0 and the angle 0 ⩽θ < 2π around the string.
- **转写说明:** clean mathematical typography

### F10. equation-or-identity · PDF p.567 · `high`

$$
t = -\infty
$$

- **原始转写:** `t = -∞`
- **英文上下文:** disk in C by z = et-iθ, so t = -∞corresponds to
- **转写说明:** clean mathematical typography

### F11. mathematical-expression · PDF p.567 · `medium`

$$
\varphi |0\rangle
$$

- **原始转写:** `ϕ|0⟩`
- **英文上下文:** to -∞of ϕ|0⟩(as always, |0⟩is the vacuum state in H
- **转写说明:** fragment, residual prose, or long multi-line expression

### F12. mathematical-expression · PDF p.567 · `high`

$$
n \in \mathbb{Z},
$$

- **原始转写:** `n ∈Z,`
- **英文上下文:** First, you calculate its modes ϕn, one for each n ∈Z,
- **转写说明:** clean mathematical typography

### F13. probability · PDF p.567 · `high`

$$
\varphi _{1}(z)\varphi _{2}(z)
$$

- **原始转写:** `ϕ1(z)ϕ2(z)`
- **英文上下文:** ϕ1(z)ϕ2(z) fails, since distributions, unlike true func-
- **转写说明:** clean mathematical typography

### F14. equation-or-identity · PDF p.567 · `high`

$$
\varphi _{n} = \varphi (z)z^{n - 1} dz,
$$

- **原始转写:** `ϕn =ϕ(z)zn-1dz,`
- **英文上下文:** which are linear maps from the state space H to itself, given by the formula where the integral is around a small circle about the origin. Then you take these modes as the coefficients of
- **转写说明:** clean mathematical typography

### F15. mathematical-expression · PDF p.567 · `medium`

$$
\delta (x -a)
$$

- **原始转写:** `δ(x -a)`
- **英文上下文:** the Dirac delta δ(x -a) cannot be squared without
- **转写说明:** fragment, residual prose, or long multi-line expression

### F16. mathematical-expression · PDF p.567 · `high`

$$
\varphi _{n \in \mathbb{Z} n}z^{n}
$$

- **原始转写:** `n∈Zϕnzn`
- **英文上下文:** where the integral is around a small circle about the origin. Then you take these modes as the coefficients of a formal power series phic if this formal power series can be identified with
- **转写说明:** clean mathematical typography

### F17. mathematical-expression · PDF p.567 · `high`

$$
\varphi _{1}(z_{1})\varphi _{2}(z_{2})
$$

- **原始转写:** `ϕ1(z1)ϕ2(z2)`
- **英文上下文:** sense of ϕ1(z1)ϕ2(z2) as an operator-valued distri-
- **转写说明:** clean mathematical typography

### F18. mathematical-expression · PDF p.567 · `high`

$$
z_{2} \to z_{1}
$$

- **原始转写:** `z2 →z1`
- **英文上下文:** z2 →z1. By the operator product expansion, we mean
- **转写说明:** clean mathematical typography

### F19. mathematical-expression · PDF p.567 · `high`

$$
(z_{h 1} -z_{2})^{h}O_{h}(z_{1})
$$

- **原始转写:** `h(z1-z2)hOh(z1)`
- **英文上下文:** h(z1-z2)hOh(z1). The set V is closed under this
- **转写说明:** clean mathematical typography

### F20. mathematical-expression · PDF p.567 · `high`

$$
O_{h}(z)
$$

- **原始转写:** `Oh(z)`
- **英文上下文:** product in the sense that each coefficient Oh(z) lies
- **转写说明:** clean mathematical typography

### F21. equation-or-identity · PDF p.567 · `high`

$$
T(z_{1})T(z_{2}) =^{1}
$$

- **原始转写:** `T(z1)T(z2) =1`
- **英文上下文:** product in the sense that each coefficient Oh(z) lies in V. A typical example is 2c(z1 -z2)-4I + 2(z1 -z2)-2T(z1) + (z1 -z2)d
- **转写说明:** clean mathematical typography

### F22. mathematical-expression · PDF p.567 · `high`

$$
c(z_{2 1} -z_{2})^{-}+^{4}I (z +_{1} 2 -(zz_{1 2} -)dzdz _{2})T(z^{- 2}T(z_{1}) + \cdot \cdot \cdot _{1}).
$$

- **原始转写:** `2c(z1 -z2)-+4I (z +1 2 -(zz12 -)dzdz 2)T(z-2T(z1) + · · ·1).`
- **英文上下文:** in V. A typical example is T(z1)T(z2) =1 Physicists call V a chiral algebra; for us it is the prototypical example of a vertex operator algebra. It is not an
- **转写说明:** clean mathematical typography

### F23. mathematical-expression · PDF p.568 · `high`

$$
\varphi _{1}(z)
$$

- **原始转写:** `ϕ1(z)`
- **英文上下文:** vertex operators ϕ1(z) and ϕ2(z), we have not just a
- **转写说明:** clean mathematical typography

### F24. definition · PDF p.568 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
)_{c d}
```

- **原始转写:** `c d)`
- **英文上下文:** around the string as well as the time -∞< t < 0 “symmetric” with respect to the group SL2(Z) of 2 × 2 What VOAs Are Their Definition
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F25. definition · PDF p.568 · `medium`

$$
f(\tau )
$$

- **原始转写:** `f(τ)`
- **英文上下文:** around the string as well as the time -∞< t < 0 “symmetric” with respect to the group SL2(Z) of 2 × 2 What VOAs Are Their Definition
- **转写说明:** fragment, residual prose, or long multi-line expression

### F26. mathematical-expression · PDF p.568 · `high`

$$
\varphi _{2}(z)
$$

- **原始转写:** `ϕ2(z)`
- **英文上下文:** vertex operators ϕ1(z) and ϕ2(z), we have not just a
- **转写说明:** clean mathematical typography

### F27. mathematical-expression · PDF p.568 · `high`

$$
\varphi _{1}(z) \ast \varphi _{2}(z)
$$

- **原始转写:** `ϕ1(z) ∗ϕ2(z)`
- **英文上下文:** single product ϕ1(z) ∗ϕ2(z) in V but infinitely many
- **转写说明:** clean mathematical typography

### F28. equation-or-identity · PDF p.568 · `high`

$$
\varphi _{1}(z) \ast _{h} \varphi _{2}(z) = O_{h}(z)
$$

- **原始转写:** `ϕ1(z) ∗h ϕ2(z) = Oh(z)`
- **英文上下文:** single product ϕ1(z) ∗ϕ2(z) in V but infinitely many to the function f ((aτ + b)/(cτ + d)). We shall discuss this further in section 3.2. The Hamiltonian plays a crucial role in any quantum
- **转写说明:** clean mathematical typography

### F29. mathematical-expression · PDF p.568 · `high`

$$
f ((a\tau + b)/(c\tau + d))
$$

- **原始转写:** `f ((aτ + b)/(cτ + d))`
- **英文上下文:** is closely related (though not necessarily exactly equal) single product ϕ1(z) ∗ϕ2(z) in V but infinitely many products ϕ1(z) ∗h ϕ2(z) = Oh(z), all belonging to V. this further in section 3.2.
- **转写说明:** clean mathematical typography

### F30. mathematical-expression · PDF p.568 · `high`

$$
v_{h h}, \text{where} v_{h} \in H
$$

- **原始转写:** `hvh, where vh∈H`
- **英文上下文:** diagonalizable on H, which means that any state v ∈ The moduli space M1,0 for the torus can be written as H can be written as a sum the quotient of the half-plane H by the action of SL2(Z).
- **转写说明:** clean mathematical typography

### F31. mathematical-expression · PDF p.568 · `high`

$$
(_{2}\mathbb{Z}).
$$

- **原始转写:** `2(Z).`
- **英文上下文:** the quotient of the half-plane H by the action of SL2(Z).
- **转写说明:** clean mathematical typography

### F32. equation-or-identity · PDF p.568 · `high`

$$
L_{0}v_{h} = hv_{h}.
$$

- **原始转写:** `L0vh = hvh.`
- **英文上下文:** energy h: that is, L0vh = hvh.
- **转写说明:** clean mathematical typography

### F33. mathematical-expression · PDF p.568 · `high`

$$
(_{2}\mathbb{Z})
$$

- **原始转写:** `2(Z)`
- **英文上下文:** is invariant under SL2(Z) and hence modular. This inte-
- **转写说明:** clean mathematical typography

### F34. mathematical-expression · PDF p.568 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
M_{g,n} ).
```

- **原始转写:** `Mg,n).`
- **英文上下文:** the fundamental group π1 of the moduli space Mg,n).
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F35. equation-or-identity · PDF p.568 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
H = {\tau \in \mathbb{C} |
```

- **原始转写:** `H = {τ ∈C |`
- **英文上下文:** the upper half-plane H = {τ ∈C | Im τ > 0} and that is
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F36. inequality · PDF p.568 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
\tau > 0}
```

- **原始转写:** `τ > 0}`
- **英文上下文:** the upper half-plane H = {τ ∈C | Im τ > 0} and that is
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F37. inequality · PDF p.568 · `high`

$$
-\pi < \theta \le \pi
$$

- **原始转写:** `-π < θ ⩽π`
- **英文上下文:** der parametrized by the angle -π < θ ⩽π running
- **转写说明:** clean mathematical typography

### F38. inequality · PDF p.568 · `high`

$$
-\infty < t < 0
$$

- **原始转写:** `-∞< t < 0`
- **英文上下文:** around the string as well as the time -∞< t < 0
- **转写说明:** clean mathematical typography


## 定理、命题与理论陈述

### T1. 公式性陈述 · PDF p.566-568 · `medium`

**中文导读：** 这是“Conformal Field Theory”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> First, you calculate its modes ϕ n, one for each n ∈ Z, which are linear maps from the state space H to itself, given by the formula ϕ(z)z n - 1 d z, ϕ n = where the integral is around a small circle about the origin.

### T2. 定理 · PDF p.566-568 · `high`

**中文导读：** 这是“Conformal Field Theory”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> For example, the most important vertex operator comes directly from the conformal symmetry: the stress-energy tensor T(z) is the “conserved ∈ V current” that Noether’s theorem associates with the conformal symmetry.

### T3. 公式性陈述 · PDF p.566-568 · `medium`

**中文导读：** 这是“Conformal Field Theory”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Branches of Mathematics T(z)z - n - 3 d z, so “conserved charges” here) by L n = n L n z - n - 2, we find that they almost realthat T(z) = ize the conformal algebra: instead of (3), however, they obey the slightly more complicated relations m(m 2 - 1) cI, (4) [L m, L n] = (m - n)L m + n + δ n, - m where I is the identity.

### T4. 定理 · PDF p.566-568 · `high`

**中文导读：** 这是“Conformal Field Theory”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> This Γ g,n -representation is the source, for instance, of Jones’s relation of the braid group [III.4] (and hence knots [III.44]) to subfactors, Borcherds’s explanation of “Monstrous Moonshine,” the Drinfel’d-Kohno monodromy theorem, and the modularity of affine Kac- Moody characters.


## 数学概念清单

- **stress-energy tensor — stress-energy tensor** · PDF p.567
- **almost — almost** · PDF p.567
- **Virasoro 代数 — Virasoro algebra** · PDF p.567
- **central charge — central charge** · PDF p.567
- **projec — projec-** · PDF p.567
- **tive 表示 — tive representation** · PDF p.567
- **state — state-** · PDF p.567
- **域 correspondence — field correspondence** · PDF p.567
- **算子 product expansion — operator product expansion** · PDF p.567
- **chiral 代数 — chiral algebra** · PDF p.567
- **rational — rational** · PDF p.568
- **conformal — conformal** · PDF p.568
- **chiral 基本块 — chiral blocks** · PDF p.568
- **模函数 — modular functions** · PDF p.568
- **ϕ holomora 形式化 power series phic if this 形式化 power series 能够 be identified ϕ — ϕ holomora formal power series phic if this formal power series can be identified with ϕ** · PDF p.566
- **V — V** · PDF p.566

## 展开的原书交叉引用

### R1. Holomorphic Functions (I.3 §5.6)

- **对应英文:** Holomorphic Functions
- **图谱节点:** `section-article-i-3-some-fundamental-mathematical-definitions-5-6-holomorphic-functions-bc85223`
- **出现次数:** 1
- **证据 PDF 页:** 566
> 原文在 PDF 第 566 页显式引用“Holomorphic Functions（I.3 §5.6）”。

### R2. 辫群 (III.4)

- **对应英文:** Braid Groups
- **图谱节点:** `concept-braid-groups`
- **出现次数:** 1
- **证据 PDF 页:** 568
> 原文在 PDF 第 568 页显式引用“辫群（III.4）”。

### R3. 结多项式 (III.44)

- **对应英文:** Knot Polynomials
- **图谱节点:** `concept-knot-polynomials`
- **出现次数:** 1
- **证据 PDF 页:** 568
> 原文在 PDF 第 568 页显式引用“结多项式（III.44）”。


## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
