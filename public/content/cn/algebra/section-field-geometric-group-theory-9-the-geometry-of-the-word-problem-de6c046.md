---
id: section-field-geometric-group-theory-9-the-geometry-of-the-word-problem-de6c046
lang: cn
name: 字问题的几何
name_other: The Geometry of the Word Problem
name_cn: 字问题的几何
name_en: The Geometry of the Word Problem
kind: section
kind_label: 原文章节
branch: algebra
branch_name: 代数
summary: 本节围绕“字问题的几何”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“几何与组合群论”以及代数知识体系中的位置。
summary_cn: 本节围绕“字问题的几何”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“几何与组合群论”以及代数知识体系中的位置。
summary_en: Within “Geometric and Combinatorial Group Theory,” this section develops the topic's definitions, questions, examples,
  and conceptual relationships for “The Geometry of the Word Problem.” It is indexed as part of Algebra and connected to the
  source hierarchy and every explicit cross-reference detected in the book.
intuition: ''
objects:
- filling 定理
- face
- isoperimetric 函数
- area
- Dehn 函数
- isoperimetric inequalities
- equivalent
- 标准等价性关系
- if
- 是 smooth
- compact 流形，then
- where
- 是
- 基本群
- of
key_ideas: []
questions:
- 对象具有怎样的结构？
- 怎样分类对称性？
- 不同结构何时同构？
section: IV.10 §9
book_page: 445
book_page_end: 446
pdf_page: 468
pdf_page_end: 469
author: Martin R. Bridson
status: null
status_cn: null
status_en: null
level: 3
value: 2.45
color: '#f472b6'
keywords:
- 字问题的几何
- The Geometry of the Word Problem
- IV.10 §9
- 几何与组合群论
- Geometric and Combinatorial Group Theory
- filling 定理
- face
- isoperimetric 函数
- area
- Dehn 函数
- isoperimetric inequalities
- equivalent
- 标准等价性关系
- if
- 是 smooth
- compact 流形，then
- where
- 是
- 基本群
- of
source_synopsis_en: ''
outline: []
parent: field-geometric-group-theory
parent_article: field-geometric-group-theory
content_status: deep-source-theory-card
translation_quality: curated
source_kind: problem
source_sha256: 9018ec77e0a86c32b21031efc1a5fe8de8dc288901005b846e4bc8327b49dda7
source_character_count: 5195
content_path: cn/algebra/section-field-geometric-group-theory-9-the-geometry-of-the-word-problem-de6c046.md
relations:
- target: field-geometric-group-theory
  type: belongs_to
  label: 归属
  note: “字问题的几何”是“几何与组合群论”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: section-article-i-3-some-fundamental-mathematical-definitions-6-6-hyperbolic-geometry-ff99eb2
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“字问题的几何”显式引用“双曲几何（I.3 §6.6）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 468
  count: 1
  evidence_en:
  - most l 2 / 4 π , whereas if one performs the same experiment in hyperbolic space [I.3 §6.6], the area of the film is bounded
    by a linear function of l . Correspondingly,
- target: section-article-i-3-some-fundamental-mathematical-definitions-6-10-riemannian-metrics-47fe301
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“字问题的几何”显式引用“Riemannian Metrics（I.3 §6.10）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 468
  count: 1
  evidence_en:
  - of disks with minimal area in riemannian geometry [I.3 §6.10] and the study of word problems, which seems to belong more
    to algebra and logic.
math_content_version: 0.5.0
source_catalog_id: section-field-geometric-group-theory-9-the-geometry-of-the-word-problem-de6c046
definition_count: 3
theory_statement_count: 9
formula_count: 16
concept_marker_count: 15
expanded_reference_count: 2
formula_confidence:
  medium: 1
  low: 3
  high: 12
---

# 字问题的几何

> English: **The Geometry of the Word Problem**

## 概览

本节围绕“字问题的几何”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“几何与组合群论”以及代数知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**代数**
- 原书位置：**IV.10 §9**
- 书中页码：**445**
- PDF 页码：**468**
- 作者：**Martin R. Bridson**
- 所属文章：**几何与组合群论** / Geometric and Combinatorial Group Theory

## 核心问题

- 对象具有怎样的结构？
- 怎样分类对称性？
- 不同结构何时同构？

## 直接联系

- **归属** → **几何与组合群论**：“字问题的几何”是“几何与组合群论”之下的原文章节节点。
- **书内交叉引用** → **双曲几何**：原书在“字问题的几何”中显式指向“双曲几何”（聚合 1 次）。
- **书内交叉引用** → **黎曼度量**：原书在“字问题的几何”中显式指向“黎曼度量”（聚合 1 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# The Geometry of the Word Problem：完整数学理论卡

> English: **The Geometry of the Word Problem**

## 来源与覆盖

- **原书位置:** IV.10 §9
- **数学分支:** algebra
- **定义陈述:** 3
- **理论陈述:** 9
- **公式:** 16
- **概念标记:** 15
- **显式引用:** 2

## 严谨定义与定义性陈述

### D1. area

- **英文术语:** area
- **证据位置:** PDF p.468-469; confidence `high`

**中文结构化表述：** “area”按英文陈述中的等式、集合或公理条件定义。

**原文严谨表述：**

> The largest such area, over all closed paths of length l, is defined to be Fill M (l).

### D2. of

- **英文术语:** of
- **证据位置:** PDF p.468-469; confidence `medium`

**中文结构化表述：** “of”的严格含义由下列英文陈述给出。

**原文严谨表述：**

> The equalities in the proof can be thought of as a way of “contracting” this cycle down to the identity by means of inserting or deleting small loops: for instance, we could insert b, a, b, a into the list of edge directions, since baba is a relation, or we could delete a trivial loop of the form a, a - 1.

### D3. isoperimetric inequalities

- **英文术语:** isoperimetric inequalities
- **证据位置:** PDF p.468-469; confidence `medium`

**中文结构化表述：** “isoperimetric inequalities”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> Results bounding the Dehn function are called isoperimetric inequalities.


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. equation-or-identity · PDF p.468 · `medium`

$$
aba^{2}b == a(b abab^{2}a)ba = a(baba)a^{2}b = ab(baba)ab^{- 1}= aa^{- 1} = 1.
$$

- **原始转写:** `aba2b == a(b abab2a)ba = a(baba)a2b = ab(baba)ab-1= aa-1= 1.`
- **英文上下文:** constant C > 0 such that f (l) ⩽Cg(Cl+C)+Cl+C for relations r ∈R.
- **转写说明:** fragment, residual prose, or long multi-line expression

### F2. equation-or-identity · PDF p.468 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
aba^{2}b =
```

- **原始转写:** `aba2b =`
- **英文上下文:** aba2b = 1). The equalities in the proof can be thought
- **转写说明:** expression appears truncated

### F3. mathematical-expression · PDF p.468 · `high`

$$
a, a^{- 1}
$$

- **原始转写:** `a, a-1`
- **英文上下文:** a trivial loop of the form a, a-1. This contraction can
- **转写说明:** clean mathematical typography

### F4. mathematical-expression · PDF p.468 · `high`

$$
(l)_{M}.
$$

- **原始转写:** `M(l).`
- **英文上下文:** filled by a disk of area at most FillM(l).
- **转写说明:** clean mathematical typography

### F5. mathematical-expression · PDF p.468 · `high`

$$
\delta _{Γ} :\mathbb{N} \to \mathbb{N}
$$

- **原始转写:** `δΓ : N →N`
- **英文上下文:** The Dehn function δΓ : N →N bounds Area(w) in
- **转写说明:** clean mathematical typography

### F6. mathematical-expression · PDF p.468 · `high`

$$
w: \delta _{Γ} (n)
$$

- **原始转写:** `w: δΓ (n)`
- **英文上下文:** terms of the length |w| of the word w: δΓ (n) is the
- **转写说明:** clean mathematical typography

### F7. mathematical-expression · PDF p.468 · `high`

$$
l^{2}/4\pi
$$

- **原始转写:** `l2/4π`
- **英文上下文:** most l2/4π, whereas if one performs the same experi-
- **转写说明:** clean mathematical typography

### F8. equation-or-identity · PDF p.468 · `high`

$$
Γ = \langle A | R\rangle
$$

- **原始转写:** `Γ = ⟨A | R⟩`
- **英文上下文:** Γ = ⟨A | R⟩. If we wish to know whether a word w
- **转写说明:** clean mathematical typography

### F9. mathematical-expression · PDF p.468 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
f, g : [0, \infty ) \to [0, \infty )
```

- **原始转写:** `f, g : [0, ∞) →[0, ∞)`
- **英文上下文:** geometric group theory: given two monotone functions can do other than repeatedly insert or remove the given relations r ∈R. aba2b = a(b2a)ba2b = ab(baba)ab
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F10. inequality · PDF p.468 · `high`

$$
C > 0 \text{such that} f (l) \le Cg(Cl+C)+Cl+C
$$

- **原始转写:** `C > 0 such that f (l) ⩽Cg(Cl+C)+Cl+C`
- **英文上下文:** geometric group theory: given two monotone functions can do other than repeatedly insert or remove the given relations r ∈R. aba2b = a(b2a)ba2b = ab(baba)ab
- **转写说明:** clean mathematical typography

### F11. mathematical-expression · PDF p.468 · `high`

$$
r \in R.
$$

- **原始转写:** `r ∈R.`
- **英文上下文:** f, g : [0, ∞) →[0, ∞), one writes f ≼g if there exists a constant C > 0 such that f (l) ⩽Cg(Cl+C)+Cl+C for aba2b = a(b2a)ba2b = ab(baba)ab = abab = a(baba)a-1= aa-1= 1.
- **转写说明:** clean mathematical typography

### F12. mathematical-expression · PDF p.469 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
[0, \infty ).
```

- **原始转写:** `[0, ∞).`
- **英文上下文:** this relation to include functions from N to [0, ∞).
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F13. definition · PDF p.469 · `high`

$$
\delta _{Γ} (n)
$$

- **原始转写:** `δΓ (n)`
- **英文上下文:** definitions of FillM(l) and δΓ (n). The filling theorem
- **转写说明:** clean mathematical typography

### F14. mathematical-expression · PDF p.469 · `high`

$$
(l)_{M} \simeq \delta _{Γ} (l)
$$

- **原始转写:** `M(l) ≃δΓ (l)`
- **英文上下文:** compact manifold, then FillM(l) ≃δΓ (l), where Γ is the
- **转写说明:** clean mathematical typography

### F15. equation-or-identity · PDF p.469 · `high`

$$
T =\mathbb{R}^{2}/\mathbb{Z}^{2}
$$

- **原始转写:** `T = R2/Z2`
- **英文上下文:** the torus T = R2/Z2, which has Euclidean geometry,
- **转写说明:** clean mathematical typography

### F16. mathematical-expression · PDF p.469 · `high`

$$
\delta _{\mathbb{Z} 2} (l)
$$

- **原始转写:** `δZ2(l)`
- **英文上下文:** For example, since Z2is the fundamental group of the torus T = R2/Z2, which has Euclidean geometry, 9.1 What Are the Dehn Functions?
- **转写说明:** clean mathematical typography


## 定理、命题与理论陈述

### T1. 定理 · PDF p.468-469 · `high`

**中文导读：** 这是“The Geometry of the Word Problem”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Gromov’s filling theorem describes a startlingly intimate connection between the highly geometric study of disks with minimal area in riemannian geometry [I.3 §6.10] and the study of word problems, which seems to belong more to algebra and logic.

### T2. 定理 · PDF p.468-469 · `high`

**中文导读：** 这是“The Geometry of the Word Problem”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> To state the filling theorem we need to think about the algebraic side as well.

### T3. 公式性陈述 · PDF p.468-469 · `medium`

**中文导读：** 这是“The Geometry of the Word Problem”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> If we wish to know whether a word w equals the identity in Γ and do not have any further insight into the nature of Γ, then there is not much we can do other than repeatedly insert or remove the given relations r ∈ R.

### T4. 公式性陈述 · PDF p.468-469 · `medium`

**中文导读：** 这是“The Geometry of the Word Problem”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> In this group aba 2 b represents the identity.

### T5. 公式性陈述 · PDF p.468-469 · `medium`

**中文导读：** 这是“The Geometry of the Word Problem”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Since aba 2 b = 1 in the group Γ, we obtain a cycle in this graph if we start at the identity and go along edges labeled a, b, a, a, b, in that order (in which case we visit the vertices 1, a, ab, aba, aba 2, aba 2 b = 1).

### T6. 公式性陈述 · PDF p.468-469 · `medium`

**中文导读：** 这是“The Geometry of the Word Problem”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> The equalities in the proof can be thought of as a way of “contracting” this cycle down to the identity by means of inserting or deleting small loops: for instance, we could insert b, a, b, a into the list of edge directions, since baba is a relation, or we could delete a trivial loop of the form a, a - 1.

### T7. 公式性陈述 · PDF p.468-469 · `medium`

**中文导读：** 这是“The Geometry of the Word Problem”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Thus, the difficulty of demonstrating that a word w equals the identity is intimately connected with the area of w, denoted Area (w), which can be thought of algebraically as the smallest sequence of relations you need to insert and delete to turn w into the identity, or geometrically as the smallest number of faces you need to make a disk that fills the cycle represented by w.

### T8. 公式性陈述 · PDF p.468-469 · `medium`

**中文导读：** 这是“The Geometry of the Word Problem”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> If the Dehn function grows rapidly, then the word problem is hard, since there are short words that are equal to the identity, but their area is very large, so that any demonstration that they are equal to the identity has to be very long.

### T9. 定理 · PDF p.468-469 · `high`

**中文导读：** 这是“The Geometry of the Word Problem”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> The filling theorem relates them precisely: it states that if M is a smooth compact manifold, then Fill M (l) ≃ δ Γ (l), where Γ is the fundamental group π 1 M of M.


## 数学概念清单

- **filling 定理 — filling theorem** · PDF p.468
- **face — face** · PDF p.468
- **isoperimetric 函数 — isoperimetric function** · PDF p.468
- **area — area** · PDF p.468
- **Dehn 函数 — Dehn function** · PDF p.468
- **isoperimetric inequalities — isoperimetric inequalities** · PDF p.468
- **equivalent — equivalent** · PDF p.468
- **标准等价性关系 — standard equivalence relation** · PDF p.468
- **if — if** · PDF p.469
- **是 smooth — is a smooth** · PDF p.469
- **compact 流形，then — compact manifold, then** · PDF p.469
- **where — where** · PDF p.469
- **是 — is the** · PDF p.469
- **基本群 — fundamental group** · PDF p.469
- **of — of** · PDF p.469

## 展开的原书交叉引用

### R1. Riemannian Metrics (I.3 §6.10)

- **对应英文:** Riemannian Metrics
- **图谱节点:** `section-article-i-3-some-fundamental-mathematical-definitions-6-10-riemannian-metrics-47fe301`
- **出现次数:** 1
- **证据 PDF 页:** 468
> 原文在 PDF 第 468 页显式引用“Riemannian Metrics（I.3 §6.10）”。

### R2. 双曲几何 (I.3 §6.6)

- **对应英文:** Hyperbolic Geometry
- **图谱节点:** `section-article-i-3-some-fundamental-mathematical-definitions-6-6-hyperbolic-geometry-ff99eb2`
- **出现次数:** 1
- **证据 PDF 页:** 468
> 原文在 PDF 第 468 页显式引用“双曲几何（I.3 §6.6）”。


## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
