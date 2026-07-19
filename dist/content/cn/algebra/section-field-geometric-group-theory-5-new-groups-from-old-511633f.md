---
id: section-field-geometric-group-theory-5-new-groups-from-old-511633f
lang: cn
name: 由旧群构造新群
name_other: New Groups from Old
name_cn: 由旧群构造新群
name_en: New Groups from Old
kind: section
kind_label: 原文章节
branch: algebra
branch_name: 代数
summary: 本节围绕“由旧群构造新群”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“几何与组合群论”以及代数知识体系中的位置。
summary_cn: 本节围绕“由旧群构造新群”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“几何与组合群论”以及代数知识体系中的位置。
summary_en: Within “Geometric and Combinatorial Group Theory,” this section develops the topic's definitions, questions, examples,
  and conceptual relationships for “New Groups from Old.” It is indexed as part of Algebra and connected to the source hierarchy
  and every explicit cross-reference detected in the book.
intuition: ''
objects:
- 自由 product
- stable letter
- amalgamated 自由 product
- HNN extension
- Britton’s lemma
- amalgamated 自由 product
- 与
- along
- arboreal 群论
key_ideas: []
questions:
- 对象具有怎样的结构？
- 怎样分类对称性？
- 不同结构何时同构？
section: IV.10 §5
book_page: 436
book_page_end: 438
pdf_page: 459
pdf_page_end: 461
author: Martin R. Bridson
status: null
status_cn: null
status_en: null
level: 3
value: 2.45
color: '#f472b6'
keywords:
- 由旧群构造新群
- New Groups from Old
- IV.10 §5
- 几何与组合群论
- Geometric and Combinatorial Group Theory
- 自由 product
- stable letter
- amalgamated 自由 product
- HNN extension
- Britton’s lemma
- 与
- along
- arboreal 群论
source_synopsis_en: ''
outline: []
parent: field-geometric-group-theory
parent_article: field-geometric-group-theory
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: e11c80806044d8662a1c76aa3c592f3fa26fb43271ab33125b07d444aa1a6f87
source_character_count: 9156
content_path: cn/algebra/section-field-geometric-group-theory-5-new-groups-from-old-511633f.md
relations:
- target: field-geometric-group-theory
  type: belongs_to
  label: 归属
  note: “由旧群构造新群”是“几何与组合群论”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: section-field-algebraic-topology-2-homotopy-groups-5b70090
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“由旧群构造新群”显式引用“同伦群（IV.6 §2）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 459
  count: 1
  evidence_en:
  - topological spaces X 1 , X 2 with marked points p 1 ∈ X 1 , p 2 ∈ X 2 , then the fundamental group [IV.6 §2] of the space
    X 1 ∨ X 2 obtained from X 1 ⊔ X 2 by making the
math_content_version: 0.5.0
source_catalog_id: section-field-geometric-group-theory-5-new-groups-from-old-511633f
definition_count: 6
theory_statement_count: 10
formula_count: 50
concept_marker_count: 9
expanded_reference_count: 1
formula_confidence:
  high: 44
  low: 6
---

# 由旧群构造新群

> English: **New Groups from Old**

## 概览

本节围绕“由旧群构造新群”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“几何与组合群论”以及代数知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**代数**
- 原书位置：**IV.10 §5**
- 书中页码：**436**
- PDF 页码：**459**
- 作者：**Martin R. Bridson**
- 所属文章：**几何与组合群论** / Geometric and Combinatorial Group Theory

## 核心问题

- 对象具有怎样的结构？
- 怎样分类对称性？
- 不同结构何时同构？

## 直接联系

- **归属** → **几何与组合群论**：“由旧群构造新群”是“几何与组合群论”之下的原文章节节点。
- **书内交叉引用** → **同伦群**：原书在“由旧群构造新群”中显式指向“同伦群”（聚合 1 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# New Groups from Old：完整数学理论卡

> English: **New Groups from Old**

## 来源与覆盖

- **原书位置:** IV.10 §5
- **数学分支:** algebra
- **定义陈述:** 6
- **理论陈述:** 10
- **公式:** 50
- **概念标记:** 9
- **显式引用:** 1

## 严谨定义与定义性陈述

### D1. 与

- **英文术语:** and
- **证据位置:** PDF p.459-461; confidence `high`

**中文结构化表述：** “与”按英文陈述中的等式、集合或公理条件定义。

**原文严谨表述：**

> The first method that is taught in a typical course on group theory is to take the Cartesian product G 1 × G 2 : a typical element has the form (g, h) with g ∈ G 1 and h ∈ G 2, and the product of (g, h) with (g ′, h ′) is defined to be (gg ′, hh ′).

### D2. 与

- **英文术语:** and
- **证据位置:** PDF p.459-461; confidence `medium`

**中文结构化表述：** “与”的严格含义由下列英文陈述给出。

**原文严谨表述：**

> (These are the standard pros and cons of defining an object by means of a universal property.) In the present setting, existence is easily established using presentations: let ⟨ A 1 | R 1 ⟩ be a presentation of Γ 1 and let ⟨ A 2 | R 2 ⟩ be a presentation of Γ 2, with A 1 and A 2 disjoint, and then define Γ 1 ∗ Γ 2 to be ⟨ A 1 ⊔ A 2 | R 1 ⊔ R 2 ⟩ (where ⊔ denotes a union of disjoint sets).

### D3. 自由 product

- **英文术语:** free product
- **证据位置:** PDF p.459-461; confidence `medium`

**中文结构化表述：** “自由 product”的严格含义由下列英文陈述给出。

**原文严谨表述：**

> As in the example of the free product, one can define the “freest product that identifies A 1 and A 2 ” by means of a universal property.

### D4. amalgamated 自由 product

- **英文术语:** amalgamated free product of
- **证据位置:** PDF p.459-461; confidence `high`

**中文结构化表述：** 原文将该对象命名为“amalgamated 自由 product”；严格条件见英文陈述。

**原文严谨表述：**

> This group is called the amalgamated free product of Γ 1 and Γ 2 along A 1 and A 2.

### D5. stable letter

- **英文术语:** stable letter
- **证据位置:** PDF p.459-461; confidence `medium`

**中文结构化表述：** “stable letter”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> Thus, given Γ = ⟨ A | R ⟩, we introduce a symbol t ∉ A (usually called the stable letter), we choose for each b ∈ B 1 words b, ˆ b ˜ ∈ F(A) with b ˆ = b and b ˜ = ψ(b) in Γ, and we define Γ ∗ ψ = ⟨ A, t | R, t bt ˆ - 1 b ˜ - 1 (b ∈ B 1) ⟩.

### D6. HNN extension

- **英文术语:** HNN extension
- **证据位置:** PDF p.459-461; confidence `high`

**中文结构化表述：** 原文将该对象命名为“HNN extension”；严格条件见英文陈述。

**原文严谨表述：**

> This group is called an HNN extension of Γ (after Higman, Neumann, and Neumann).


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. mathematical-expression · PDF p.459 · `high`

$$
G_{1} \times G_{2}
$$

- **原始转写:** `G1 × G2`
- **英文上下文:** to take the Cartesian product G1 × G2: a typical ele-
- **转写说明:** clean mathematical typography

### F2. mathematical-expression · PDF p.459 · `high`

$$
g \in G_{1}
$$

- **原始转写:** `g ∈G1`
- **英文上下文:** ment has the form (g, h) with g ∈G1 and h ∈G2,
- **转写说明:** clean mathematical typography

### F3. mathematical-expression · PDF p.459 · `high`

$$
h \in G_{2},
$$

- **原始转写:** `h ∈G2,`
- **英文上下文:** ment has the form (g, h) with g ∈G1 and h ∈G2,
- **转写说明:** clean mathematical typography

### F4. definition · PDF p.459 · `high`

$$
(g^{\\text{prime}}, h^{\\text{prime}})
$$

- **原始转写:** `(g′, h′)`
- **英文上下文:** and the product of (g, h) with (g′, h′) is defined to be
- **转写说明:** clean mathematical typography

### F5. mathematical-expression · PDF p.459 · `high`

$$
(gg^{\\text{prime}}, hh^{\\text{prime}})
$$

- **原始转写:** `(gg′, hh′)`
- **英文上下文:** (gg′, hh′). The set of elements of the form (g, e) (where
- **转写说明:** clean mathematical typography

### F6. mathematical-expression · PDF p.459 · `high`

$$
G_{1} \times G_{2},
$$

- **原始转写:** `G1 × G2,`
- **英文上下文:** e is the identity of G2) is a copy of G1 inside G1 × G2,
- **转写说明:** clean mathematical typography

### F7. equation-or-identity · PDF p.459 · `high`

$$
(e, h)(g, e) = (g, e)(e, h)
$$

- **原始转写:** `(e, h)(g, e) = (g, e)(e, h)`
- **英文上下文:** copy of G2. These copies have nontrivial relations between their would now like to take two groups Γ1 and Γ2 and combine them in a different way to form a group called the
- **转写说明:** clean mathematical typography

### F8. mathematical-expression · PDF p.459 · `high`

$$
Γ_{1} \ast Γ_{2}
$$

- **原始转写:** `Γ1 ∗Γ2`
- **英文上下文:** free product Γ1 ∗Γ2, which contains copies of Γ1 and
- **转写说明:** clean mathematical typography

### F9. mathematical-expression · PDF p.459 · `high`

$$
i_{j} : Γ_{j} "\to Γ_{1} \ast Γ_{2}
$$

- **原始转写:** `ij : Γj "→Γ1 ∗Γ2`
- **英文上下文:** we would like there to be embeddings ij : Γj "→Γ1 ∗Γ2
- **转写说明:** clean mathematical typography

### F10. mathematical-expression · PDF p.459 · `high`

$$
i_{1}(Γ_{1})
$$

- **原始转写:** `i1(Γ1)`
- **英文上下文:** so that i1(Γ1) and i2(Γ2) generate Γ1 ∗Γ2 but they are
- **转写说明:** clean mathematical typography

### F11. mathematical-expression · PDF p.459 · `high`

$$
i_{2}(Γ_{2})
$$

- **原始转写:** `i2(Γ2)`
- **英文上下文:** so that i1(Γ1) and i2(Γ2) generate Γ1 ∗Γ2 but they are
- **转写说明:** clean mathematical typography

### F12. mathematical-expression · PDF p.459 · `high`

$$
\phi _{1} : Γ_{1} \to G
$$

- **原始转写:** `φ1 : Γ1 →G`
- **英文上下文:** any group G and any two homomorphisms φ1 : Γ1 →G
- **转写说明:** clean mathematical typography

### F13. mathematical-expression · PDF p.459 · `high`

$$
\phi _{2} : Γ_{2} \to G
$$

- **原始转写:** `φ2 : Γ2 →G`
- **英文上下文:** and φ2 : Γ2 →G, there should be a unique homomor-
- **转写说明:** clean mathematical typography

### F14. equation-or-identity · PDF p.459 · `high`

$$
\Phi ◦i_{j} = \phi _{j} \text{for} j = 1, 2.
$$

- **原始转写:** `Φ ◦ij = φj for j = 1, 2.`
- **英文上下文:** any group G and any two homomorphisms φ1 : Γ1 →G and φ2 : Γ2 →G, there should be a unique homomor- (Less formally, Φ behaves like φ1 on the copy of Γ1 and behaves like φ2 on the copy of Γ2.)
- **转写说明:** clean mathematical typography

### F15. mathematical-expression · PDF p.459 · `high`

$$
\Phi : Γ_{1} \ast Γ_{2} \to G
$$

- **原始转写:** `Φ : Γ1 ∗Γ2 →G`
- **英文上下文:** any group G and any two homomorphisms φ1 : Γ1 →G and φ2 : Γ2 →G, there should be a unique homomor- (Less formally, Φ behaves like φ1 on the copy of Γ1 and behaves like φ2 on the copy of Γ2.)
- **转写说明:** clean mathematical typography

### F16. mathematical-expression · PDF p.459 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
Γ_{2}.)
```

- **原始转写:** `Γ2.)`
- **英文上下文:** behaves like φ2 on the copy of Γ2.)
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F17. mathematical-expression · PDF p.459 · `high`

$$
\langle A_{1} | R_{1}\rangle
$$

- **原始转写:** `⟨A1 | R1⟩`
- **英文上下文:** ⟨A1 | R1⟩be a presentation of Γ1 and let ⟨A2 | R2⟩be
- **转写说明:** clean mathematical typography

### F18. mathematical-expression · PDF p.459 · `high`

$$
\langle A_{2} | R_{2}\rangle
$$

- **原始转写:** `⟨A2 | R2⟩`
- **英文上下文:** ⟨A1 | R1⟩be a presentation of Γ1 and let ⟨A2 | R2⟩be
- **转写说明:** clean mathematical typography

### F19. definition · PDF p.459 · `high`

$$
\langle A_{1}⊔A_{2} | R_{1}⊔R_{2}\rangle
$$

- **原始转写:** `⟨A1⊔A2 | R1⊔R2⟩`
- **英文上下文:** define Γ1∗Γ2 to be ⟨A1⊔A2 | R1⊔R2⟩(where ⊔denotes
- **转写说明:** clean mathematical typography

### F20. mathematical-expression · PDF p.459 · `high`

$$
a_{1}b_{1} \cdot \cdot \cdot a_{n}b_{n}
$$

- **原始转写:** `a1b1 · · · anbn`
- **英文上下文:** of alternating sequences a1b1 · · · anbn with each ai
- **转写说明:** clean mathematical typography

### F21. equation-or-identity · PDF p.459 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
)_{1} = a_{1}b_{1}a^{′}
```

- **原始转写:** `1) = a1b1a′`
- **英文上下文:** way: for example, (a1b1a2)(a′ 1b′ 2b′ 1, where
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F22. mathematical-expression · PDF p.459 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
(a_{1}b_{1}a_{2})(a^{′}
```

- **原始转写:** `(a1b1a2)(a′`
- **英文上下文:** way: for example, (a1b1a2)(a′
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F23. equation-or-identity · PDF p.459 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
=_{2} a_{2}a^{′}
```

- **原始转写:** `2= a2a′`
- **英文上下文:** 1, where a′ 1, except that if a2a′ 1= 1 then the product
- **转写说明:** clean mathematical typography

### F24. equation-or-identity · PDF p.459 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
=_{2} b_{1}b^{′}
```

- **原始转写:** `2= b1b′`
- **英文上下文:** cancels down to a1b′ 2, where b′ 1. Free products occur naturally in topology: if one has
- **转写说明:** clean mathematical typography

### F25. mathematical-expression · PDF p.459 · `high`

$$
p_{1} \in X_{1},
$$

- **原始转写:** `p1 ∈X1,`
- **英文上下文:** topological spaces X1, X2 with marked points p1 ∈X1,
- **转写说明:** clean mathematical typography

### F26. mathematical-expression · PDF p.459 · `high`

$$
p_{2} \in X_{2}
$$

- **原始转写:** `p2 ∈X2`
- **英文上下文:** p2 ∈X2, then the fundamental group [IV.6 §2] of the
- **转写说明:** clean mathematical typography

### F27. equation-or-identity · PDF p.460 · `high`

$$
Γ = \langle A | R\rangle
$$

- **原始转写:** `Γ = ⟨A | R⟩`
- **英文上下文:** to itself) is injective. Thus, given Γ = ⟨A | R⟩, we intro-
- **转写说明:** clean mathematical typography

### F28. equation-or-identity · PDF p.460 · `high`

$$
p_{1} = p_{2}
$$

- **原始转写:** `p1 = p2`
- **英文上下文:** identification p1 = p2 is the free product of π1(X1, p1)
- **转写说明:** clean mathematical typography

### F29. mathematical-expression · PDF p.460 · `high`

$$
\pi _{1}(X_{1}, p_{1})
$$

- **原始转写:** `π1(X1, p1)`
- **英文上下文:** identification p1 = p2 is the free product of π1(X1, p1)
- **转写说明:** clean mathematical typography

### F30. mathematical-expression · PDF p.460 · `high`

$$
\pi _{1}(X_{2}, p_{2})
$$

- **原始转写:** `π1(X2, p2)`
- **英文上下文:** and π1(X2, p2). The Seifert-van Kampen theorem tells
- **转写说明:** clean mathematical typography

### F31. definition · PDF p.460 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
b \in B_{1} words b,^b˜ \in F(A) with b^ = b
```

- **原始转写:** `b ∈B1 words b,^b˜ ∈F(A) with b^ = b`
- **英文上下文:** and π1(X2, p2). The Seifert-van Kampen theorem tells duce a symbol t ∉A (usually called the stable letter), we one how to present the fundamental group of a space and b˜ = ψ(b) in Γ, and we define
- **转写说明:** clean mathematical typography

### F32. definition · PDF p.460 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
= \psi (b)
```

- **原始转写:** `= ψ(b)`
- **英文上下文:** and b˜ = ψ(b) in Γ, and we define
- **转写说明:** clean mathematical typography

### F33. equation-or-identity · PDF p.460 · `high`

$$
Γ \ast _{\psi} = \langle A, t | R, tbt^{- 1} \widetilde b^{- 1} (b \in B_{1})\rangle.
$$

- **原始转写:** `Γ ∗ψ = ⟨A, t | R, tbt^-1b˜-1(b ∈B1)⟩.`
- **英文上下文:** natural map from Γ to Γ ∗ψ (which takes each word Similarly, the finite subgroups of Γ ∗ψ are conjugates
- **转写说明:** clean mathematical typography

### F34. equation-or-identity · PDF p.460 · `high`

$$
tbt^{- 1} =b
$$

- **原始转写:** `tbt^-1=b`
- **英文上下文:** equations we want it to, namely tbt^-1=b˜ for every
- **转写说明:** clean mathematical typography

### F35. equation-or-identity · PDF p.460 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
tbt^{- 1} =
```

- **原始转写:** `tbt-1=`
- **英文上下文:** b ∈B1 (which we can think of as saying that tbt-1=
- **转写说明:** expression appears truncated

### F36. mathematical-expression · PDF p.460 · `high`

$$
b \in B_{1}
$$

- **原始转写:** `b ∈B1`
- **英文上下文:** b ∈B1 (which we can think of as saying that tbt-1=
- **转写说明:** clean mathematical typography

### F37. mathematical-expression · PDF p.460 · `high`

$$
tbt^{- 1},
$$

- **原始转写:** `tbt-1,`
- **英文上下文:** ing a “pinch.” A pinch is a subword of the form tbt-1,
- **转写说明:** clean mathematical typography

### F38. equation-or-identity · PDF p.460 · `high`

$$
Γ_{2} = \langle S_{2} | R_{2}\rangle
$$

- **原始转写:** `Γ2 = ⟨S2 | R2⟩`
- **英文上下文:** ⟨S1 | R1⟩and Γ2 = ⟨S2 | R2⟩, the group we seek takes
- **转写说明:** clean mathematical typography

### F39. mathematical-expression · PDF p.460 · `high`

$$
\langle S_{1} | R_{1}\rangle
$$

- **原始转写:** `⟨S1 | R1⟩`
- **英文上下文:** ⟨S1 | R1⟩and Γ2 = ⟨S2 | R2⟩, the group we seek takes
- **转写说明:** clean mathematical typography

### F40. mathematical-expression · PDF p.460 · `high`

$$
\langle S_{1} ⊔S_{2} | R_{1} ⊔R_{2} ⊔T\rangle.
$$

- **原始转写:** `⟨S1 ⊔S2 | R1 ⊔R2 ⊔T⟩.`
- **英文上下文:** the form where b is a word in F(A) that represents an element of B1 (in which case we can replace it by ψ(b)), or one of the form t-1b′t, where b′represents an element of
- **转写说明:** clean mathematical typography

### F41. mathematical-expression · PDF p.460 · `high`

$$
t^{- 1} b^{\\text{prime}}t
$$

- **原始转写:** `t-1b′t`
- **英文上下文:** of the form t-1b′t, where b′represents an element of
- **转写说明:** clean mathematical typography

### F42. equation-or-identity · PDF p.460 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
T = {u_{a}v^{- 1}
```

- **原始转写:** `T = {uav-1`
- **英文上下文:** of B1 (in which case we can replace it by ψ(b)), or one of the form t-1b′t, where b′represents an element of | a ∈A1}, where ua is some word a
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F43. mathematical-expression · PDF p.460 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
| a \in A_{1}}, where u_{a}
```

- **原始转写:** `| a ∈A1}, where ua`
- **英文上下文:** of the form t-1b′t, where b′represents an element of Here, T = {uav-1 a B2 (in which case we can replace it by ψ-1(b′)). Thus,
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F44. mathematical-expression · PDF p.460 · `high`

$$
\psi ^{- 1} (b^{\\text{prime}})
$$

- **原始转写:** `ψ-1(b′)`
- **英文上下文:** B2 (in which case we can replace it by ψ-1(b′)). Thus,
- **转写说明:** clean mathematical typography

### F45. equation-or-identity · PDF p.460 · `high`

$$
Γ_{1} \ast _{A 1 = A 2} Γ_{2}
$$

- **原始转写:** `Γ1 ∗A1=A2 Γ2`
- **英文上下文:** casual and ambiguous notation Γ1 ∗A1=A2 Γ2, or even
- **转写说明:** clean mathematical typography

### F46. mathematical-expression · PDF p.460 · `high`

$$
Γ_{1} \ast _{A} Γ_{2}
$$

- **原始转写:** `Γ1 ∗A Γ2`
- **英文上下文:** Γ1 ∗A Γ2, where A ≊Aj is an abstract group.
- **转写说明:** clean mathematical typography

### F47. mathematical-expression · PDF p.460 · `high`

$$
g_{1}h_{1}g_{2}h_{2} \cdot \cdot \cdot g_{n}h_{n}
$$

- **原始转写:** `g1h1g2h2 · · · gnhn`
- **英文上下文:** to A2, then the word g1h1g2h2 · · · gnhn cannot equal
- **转写说明:** clean mathematical typography

### F48. mathematical-expression · PDF p.460 · `high`

$$
Γ_{i} \to Γ_{1} \ast _{A} Γ_{2}
$$

- **原始转写:** `Γi →Γ1 ∗A Γ2`
- **英文上下文:** the maps Γi →Γ1 ∗A Γ2 implicit in this construction are
- **转写说明:** clean mathematical typography

### F49. equation-or-identity · PDF p.460 · `high`

$$
Γ_{1} \ast _{A 1 = A 2} Γ_{2}.
$$

- **原始转写:** `Γ1 ∗A1=A2 Γ2.`
- **英文上下文:** to A2, then the word g1h1g2h2 · · · gnhn cannot equal the maps Γi →Γ1 ∗A Γ2 implicit in this construction are injective, but they do turn out to be, as was shown by These noncancellation results do far more than show
- **转写说明:** clean mathematical typography

### F50. mathematical-expression · PDF p.460 · `high`

$$
\psi : B_{1} \to B_{2}
$$

- **原始转写:** `ψ : B1 →B2`
- **英文上下文:** given a group Γ and an isomorphism ψ : B1 →B2
- **转写说明:** clean mathematical typography


## 定理、命题与理论陈述

### T1. 公式性陈述 · PDF p.459-461 · `medium`

**中文导读：** 这是“New Groups from Old”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> The set of elements of the form (g, e) (where e is the identity of G 2) is a copy of G 1 inside G 1 × G 2, and similarly the set of elements of the form (e, h) is a copy of G 2.

### T2. 公式性陈述 · PDF p.459-461 · `medium`

**中文导读：** 这是“New Groups from Old”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> More intuitively, one can define Γ 1 ∗ Γ 2 to be the set of alternating sequences a 1 b 1 · · · a n b n with each a i belonging to Γ 1 and each b j belonging to Γ 2, with the extra condition that none of the a i and b j equals the identity, except possibly a 1 or b n.

### T3. 定理 · PDF p.459-461 · `high`

**中文导读：** 这是“New Groups from Old”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> The Seifert-van Kampen theorem tells one how to present the fundamental group of a space obtained by gluing X 1 and X 2 along larger subspaces.

### T4. 公式性陈述 · PDF p.459-461 · `medium`

**中文导读：** 这是“New Groups from Old”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> If some other group contains copies of Γ 1 and Γ 2, then the intersection of those copies must contain the identity element.

### T5. 公式性陈述 · PDF p.459-461 · `medium`

**中文导读：** 这是“New Groups from Old”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> That is, if you take an element γ of Γ and regard it as an element of Γ ∗ ψ, you should not be able to use t and the relations in Γ ∗ ψ to cancel γ down to the identity.

### T6. 引理 · PDF p.459-461 · `medium`

**中文导读：** 这是“New Groups from Old”条目中的引理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> This is proved with the help of the following more general result known as Britton’s lemma.

### T7. 公式性陈述 · PDF p.459-461 · `medium`

**中文导读：** 这是“New Groups from Old”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Then the only circumstances under which it can give rise to the identity in the group Γ ∗ ψ are if either it does not involve t and represents the identity in Γ or it involves t but can be simplified in an obvious way by containing a “pinch.” A pinch is a subword of the form tbt - 1, where b is a word in F(A) that represents an element of B 1 (in which case we can replace it by ψ(b)), or one of the form t - 1 b ′ t, where b ′ represents an element of B 2 (in which case we can replace it by ψ - 1 (b ′)).

### T8. 公式性陈述 · PDF p.459-461 · `medium`

**中文导读：** 这是“New Groups from Old”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Thus, if you are given a word that involves t and contains no pinches, then you know that it cannot be canceled down to the identity.

### T9. 公式性陈述 · PDF p.459-461 · `medium`

**中文导读：** 这是“New Groups from Old”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> If g 1,..., g n belong to Γ 1 but not to A 1 and h 1,..., h n belong to Γ 2 but not to A 2, then the word g 1 h 1 g 2 h 2 · · · g n h n cannot equal the identity in Γ 1 ∗ A 1 = A 2 Γ 2.

### T10. 公式性陈述 · PDF p.459-461 · `medium`

**中文导读：** 这是“New Groups from Old”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> For example, suppose that in the amalgamated free product Γ 1 ∗ A 1 = A 2 Γ 2 we can find an element g of Γ 1 that generates an infinite group that intersects A 1 in the identity and an element h of Γ 2 that does the same for A 2.


## 数学概念清单

- **自由 product — free product** · PDF p.459
- **stable letter — stable letter** · PDF p.460
- **amalgamated 自由 product — amalgamated free product** · PDF p.460
- **HNN extension — HNN extension** · PDF p.460
- **Britton’s lemma — Britton’s lemma** · PDF p.460
- **amalgamated 自由 product — amalgamated free product of** · PDF p.460
- **与 — and** · PDF p.460
- **along — along** · PDF p.460
- **arboreal 群论 — arboreal group theory** · PDF p.461

## 展开的原书交叉引用

### R1. 同伦群 (IV.6 §2)

- **对应英文:** Homotopy Groups
- **图谱节点:** `section-field-algebraic-topology-2-homotopy-groups-5b70090`
- **出现次数:** 1
- **证据 PDF 页:** 459
> 原文在 PDF 第 459 页显式引用“同伦群（IV.6 §2）”。


## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
