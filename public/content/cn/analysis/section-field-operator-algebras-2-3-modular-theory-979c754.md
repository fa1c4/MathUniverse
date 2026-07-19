---
id: section-field-operator-algebras-2-3-modular-theory-979c754
lang: cn
name: 模理论
name_other: Modular Theory
name_cn: 模理论
name_en: Modular Theory
kind: section
kind_label: 原文章节
branch: analysis
branch_name: 分析
summary: 本节围绕“模理论”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“算子代数”以及分析知识体系中的位置。
summary_cn: 本节围绕“模理论”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“算子代数”以及分析知识体系中的位置。
summary_en: Within “Operator Algebras,” this section develops the topic's definitions, questions, examples, and conceptual
  relationships for “Modular Theory.” It is indexed as part of Analysis and connected to the source hierarchy and every explicit
  cross-reference detected in the book.
intuition: ''
objects:
- 模 automorphism 群
- 'on'
- left
- 复 powers
- right
- 模 automorphisms
- 连续
- inner automorphisms
- 模函数
key_ideas: []
questions:
- 极限是否存在？
- 误差能否被控制？
- 函数或算子的谱揭示什么？
section: IV.15 §2.3
book_page: 517
book_page_end: 518
pdf_page: 540
pdf_page_end: 541
author: Nigel Higson and John Roe
status: null
status_cn: null
status_en: null
level: 4
value: 1.9200000000000002
color: '#fb7185'
keywords:
- 模理论
- Modular Theory
- IV.15 §2.3
- 算子代数
- Operator Algebras
- 模 automorphism 群
- 'on'
- left
- 复 powers
- right
- 模 automorphisms
- 连续
- inner automorphisms
- 模函数
source_synopsis_en: ''
outline: []
parent: section-field-operator-algebras-2-von-neumann-algebras-8260e56
parent_article: field-operator-algebras
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: 327733096785b5a47a5340698ebb297680916a9ba32b7ec75cd360982e19bc2e
source_character_count: 4309
content_path: cn/analysis/section-field-operator-algebras-2-3-modular-theory-979c754.md
relations:
- target: section-field-operator-algebras-2-von-neumann-algebras-8260e56
  type: belongs_to
  label: 归属
  note: “模理论”是“冯·诺伊曼代数”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
math_content_version: 0.5.0
source_catalog_id: section-field-operator-algebras-2-3-modular-theory-979c754
definition_count: 2
theory_statement_count: 7
formula_count: 14
concept_marker_count: 9
expanded_reference_count: 0
formula_confidence:
  high: 12
  medium: 1
  low: 1
---

# 模理论

> English: **Modular Theory**

## 概览

本节围绕“模理论”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“算子代数”以及分析知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**分析**
- 原书位置：**IV.15 §2.3**
- 书中页码：**517**
- PDF 页码：**540**
- 作者：**Nigel Higson and John Roe**
- 所属文章：**算子代数** / Operator Algebras

## 核心问题

- 极限是否存在？
- 误差能否被控制？
- 函数或算子的谱揭示什么？

## 直接联系

- **归属** → **冯·诺伊曼代数**：“模理论”是“冯·诺伊曼代数”之下的原文章节节点。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# Modular Theory：完整数学理论卡

> English: **Modular Theory**

## 来源与覆盖

- **原书位置:** IV.15 §2.3
- **数学分支:** analysis
- **定义陈述:** 2
- **理论陈述:** 7
- **公式:** 14
- **概念标记:** 9
- **显式引用:** 0

## 严谨定义与定义性陈述

### D1. on

- **英文术语:** on
- **证据位置:** PDF p.540-541; confidence `high`

**中文结构化表述：** 当满足以下条件时，称该对象为“on”： it is positive in the sense that φ(T ∗ T) ⩾ 0, for every T ∈ M (this terminology is derived from the connection described earlier between Hilbert space theory and quantum mechanics)。

**原文严谨表述：**

> A linear functional φ : M → C is called a state if it is positive in the sense that φ(T ∗ T) ⩾ 0, for every T ∈ M (this terminology is derived from the connection described earlier between Hilbert space theory and quantum mechanics).

### D2. 模 automorphisms

- **英文术语:** modular automorphisms
- **证据位置:** PDF p.540-541; confidence `medium`

**中文结构化表述：** “模 automorphisms”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> The transformations of M given by the formula T ↦ U t TU - t are called the modular automorphisms of M.


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. equation-or-identity · PDF p.540 · `high`

$$
\langle T_{1}, T_{2}\rangle = \phi (T\frac{\ast}{1}T_{2})
$$

- **原始转写:** `⟨T1, T2⟩= φ(T1∗T2)`
- **英文上下文:** modular function of G. a delicate matter. n→∞TVn, TV = lim
- **转写说明:** clean mathematical typography

### F2. equation-or-identity · PDF p.540 · `high`

$$
TV =_{n \to \infty} TV_{n},
$$

- **原始转写:** `TV =n→∞TVn,`
- **英文上下文:** ⟨T1, T2⟩= φ(T∗ 1T2) g= Ug-1 for the
- **转写说明:** clean mathematical typography

### F3. mathematical-expression · PDF p.540 · `high`

$$
S : H_{M} \to H_{M}
$$

- **原始转写:** `S : HM →HM`
- **英文上下文:** HM with a natural “antilinear” operator S : HM →HM
- **转写说明:** clean mathematical typography

### F4. equation-or-identity · PDF p.540 · `high`

$$
S(V)^{1} = V^{\ast}
$$

- **原始转写:** `1S(V) = V∗`
- **英文上下文:** by the formula1S(V) = V∗. Since U∗
- **转写说明:** clean mathematical typography

### F5. equation-or-identity · PDF p.540 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
=_{g} U_{g - 1}
```

- **原始转写:** `g= Ug-1`
- **英文上下文:** n→∞TVn, TV = lim
- **转写说明:** clean mathematical typography

### F6. definition · PDF p.540 · `high`

$$
ℓ^{2}(G)
$$

- **原始转写:** `ℓ2(G)`
- **英文上下文:** defined the operators Ug on ℓ2(G) by multiplying on
- **转写说明:** clean mathematical typography

### F7. equation-or-identity · PDF p.540 · `high`

$$
U_{t} = (S^{\ast} S)
$$

- **原始转写:** `Ut = (S∗S)`
- **英文上下文:** complex powers Ut = (S∗S)ithave the property that
- **转写说明:** clean mathematical typography

### F8. transform · PDF p.540 · `high`

$$
U_{t}MU_{- t} = M
$$

- **原始转写:** `UtMU-t = M`
- **英文上下文:** complex powers Ut = (S∗S)ithave the property that ing on the right. This would have yielded a different von Neumann algebra. The transformations of M given by the formula T ↦
- **转写说明:** clean mathematical typography

### F9. mathematical-expression · PDF p.540 · `high`

$$
U_{t}TU_{- t}
$$

- **原始转写:** `UtTU-t`
- **英文上下文:** UtTU-t are called the modular automorphisms of M.
- **转写说明:** clean mathematical typography

### F10. mathematical-expression · PDF p.540 · `medium`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
S : [g] \mapsto
```

- **原始转写:** `S : [g] ↦`
- **英文上下文:** difference is unimportant, because the map S : [g] ↦
- **转写说明:** fragment, residual prose, or long multi-line expression

### F11. mathematical-expression · PDF p.540 · `high`

$$
[g^{- 1} ]
$$

- **原始转写:** `[g-1]`
- **英文上下文:** [g-1] is a unitary operator on H that interchanges the
- **转写说明:** clean mathematical typography

### F12. mathematical-expression · PDF p.540 · `high`

$$
f(g^{- 1} )
$$

- **原始转写:** `f(g-1)`
- **英文上下文:** f (g) may be square-integrable while f(g-1) is not. In
- **转写说明:** clean mathematical typography

### F13. mathematical-expression · PDF p.540 · `high`

$$
T \mapsto UTU^{- 1}
$$

- **原始转写:** `T ↦UTU-1`
- **英文上下文:** mations of the form T ↦UTU-1, where U is a unitary
- **转写说明:** clean mathematical typography

### F14. mathematical-expression · PDF p.541 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
{t \in \mathbb{R} : T \mapsto U_{t}TU_{- t}
```

- **原始转写:** `{t ∈R : T ↦UtTU-t`
- **英文上下文:** the modular group of a type III factor is much more complex. For example, the set is a subgroup of R and an invariant of M that can be used to distinguish between uncountably many
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters


## 定理、命题与理论陈述

### T1. 公式性陈述 · PDF p.540-541 · `medium`

**中文导读：** 这是“Modular Theory”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> If φ is a state, then the formula ⟨ T 1, T 2 ⟩= φ(T ∗ 1 T 2) defines an inner product on the vector space M.

### T2. 公式性陈述 · PDF p.540-541 · `medium`

**中文导读：** 这是“Modular Theory”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Indeed, a vector V ∈ H M is a limit V = lim n →∞ V n of elements in M, and we can apply an operator T ∈ M to the vector V using the formula n →∞ TV n, TV = lim where on the right-hand side we use multiplication in the algebra M.

### T3. 公式性陈述 · PDF p.540-541 · `medium`

**中文导读：** 这是“Modular Theory”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Next, the adjoint operation equips the Hilbert space H M with a natural “antilinear” operator S : H M → H M by the formula 1 S(V) = V ∗.

### T4. 定理 · PDF p.540-541 · `high`

**中文导读：** 这是“Modular Theory”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> The important theorem of Minoru Tomita and Masamichi Takesaki asserts that, as long as the original state φ satisfies a continuity condition, the complex powers U t = (S ∗ S) i t have the property that U t MU - t = M, for all t.

### T5. 公式性陈述 · PDF p.540-541 · `medium`

**中文导读：** 这是“Modular Theory”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> The transformations of M given by the formula T ↦ U t TU - t are called the modular automorphisms of M.

### T6. 公式性陈述 · PDF p.540-541 · `medium`

**中文导读：** 这是“Modular Theory”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> The interpretation of this formula on the completion H M of M is a delicate matter. operator in M itself.

### T7. 公式性陈述 · PDF p.540-541 · `medium`

**中文导读：** 这是“Modular Theory”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> The modular group of a type I or type II factor consists only of the identity transformation; however, the modular group of a type III factor is much more complex.


## 数学概念清单

- **模 automorphism 群 — modular automorphism group** · PDF p.540
- **on — on** · PDF p.540
- **left — the left** · PDF p.540
- **复 powers — complex powers** · PDF p.540
- **right — on the right** · PDF p.540
- **模 automorphisms — modular automorphisms** · PDF p.540
- **连续 — continuous** · PDF p.540
- **inner automorphisms — inner automorphisms** · PDF p.540
- **模函数 — modular function** · PDF p.540

## 展开的原书交叉引用

本条目没有检测到显式方括号交叉引用。

## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
