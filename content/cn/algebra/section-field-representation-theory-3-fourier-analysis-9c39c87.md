---
id: section-field-representation-theory-3-fourier-analysis-9c39c87
lang: cn
name: 傅里叶分析
name_other: Fourier Analysis
name_cn: 傅里叶分析
name_en: Fourier Analysis
kind: section
kind_label: 原文章节
branch: algebra
branch_name: 代数
summary: 本节围绕“傅里叶分析”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“表示论”以及代数知识体系中的位置。
summary_cn: 本节围绕“傅里叶分析”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“表示论”以及代数知识体系中的位置。
summary_en: Within “Representation Theory,” this section develops the topic's definitions, questions, examples, and conceptual
  relationships for “Fourier Analysis.” It is indexed as part of Algebra and connected to the source hierarchy and every explicit
  cross-reference detected in the book.
intuition: ''
objects:
- Haar measure
- Laplacian
- 离散
- f(w - 1 z
key_ideas: []
questions:
- 对象具有怎样的结构？
- 怎样分类对称性？
- 不同结构何时同构？
section: IV.9 §3
book_page: 425
book_page_end: 426
pdf_page: 448
pdf_page_end: 449
author: Ian Grojnowski
status: null
status_cn: null
status_en: null
level: 3
value: 2.45
color: '#f472b6'
keywords:
- 傅里叶分析
- Fourier Analysis
- IV.9 §3
- 表示论
- Representation Theory
- Haar measure
- Laplacian
- 离散
- f(w - 1 z
source_synopsis_en: ''
outline: []
parent: field-representation-theory
parent_article: field-representation-theory
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: b483e6ceab8c442d55468a41e9894ec719775041028f463f6b286f3957974488
source_character_count: 6844
content_path: cn/algebra/section-field-representation-theory-3-fourier-analysis-9c39c87.md
relations:
- target: field-representation-theory
  type: belongs_to
  label: 归属
  note: “傅里叶分析”是“表示论”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: section-concept-lie-theory-1-lie-groups-cacc2b5
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“傅里叶分析”显式引用“Lie Groups（III.48 §1）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 448
  count: 1
  evidence_en:
  - In this section we will concentrate on the case where G is a compact lie group [III.48 §1]. We will see that in this case
    many of the nice features of the representa-
- target: section-concept-probability-distributions-2-probability-spaces-de71a72
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“傅里叶分析”显式引用“Probability Spaces（III.71 §2）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 448
  count: 1
  evidence_en:
  - compact group such as SO (n + 1 ) has a natural probability measure [III.71 §2] on it (called Haar measure ) in terms
    of which we can define averages. Roughly
- target: concept-special-functions
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“傅里叶分析”显式引用“特殊函数（III.85）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 449
  count: 1
  evidence_en:
  - just one operator, the Laplacian.) Interesting special functions [III.85], such as solutions of certain differential equations,
    often admit rep-
- target: concept-spherical-harmonics
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“傅里叶分析”显式引用“球谐函数（III.87）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 449
  count: 1
  evidence_en:
  - is discrete . (These eigenspaces are discussed further in spherical harmonics [III.87].) The nice feature that each irreducible
    representation
math_content_version: 0.5.0
source_catalog_id: section-field-representation-theory-3-fourier-analysis-9c39c87
definition_count: 3
theory_statement_count: 2
formula_count: 18
concept_marker_count: 4
expanded_reference_count: 4
formula_confidence:
  high: 18
---

# 傅里叶分析

> English: **Fourier Analysis**

## 概览

本节围绕“傅里叶分析”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“表示论”以及代数知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**代数**
- 原书位置：**IV.9 §3**
- 书中页码：**425**
- PDF 页码：**448**
- 作者：**Ian Grojnowski**
- 所属文章：**表示论** / Representation Theory

## 核心问题

- 对象具有怎样的结构？
- 怎样分类对称性？
- 不同结构何时同构？

## 直接联系

- **归属** → **表示论**：“傅里叶分析”是“表示论”之下的原文章节节点。
- **书内交叉引用** → **李群**：原书在“傅里叶分析”中显式指向“李群”（聚合 1 次）。
- **书内交叉引用** → **概率空间**：原书在“傅里叶分析”中显式指向“概率空间”（聚合 1 次）。
- **书内交叉引用** → **特殊函数**：原书在“傅里叶分析”中显式指向“特殊函数”（聚合 1 次）。
- **书内交叉引用** → **球谐函数**：原书在“傅里叶分析”中显式指向“球谐函数”（聚合 1 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# Fourier Analysis：完整数学理论卡

> English: **Fourier Analysis**

## 来源与覆盖

- **原书位置:** IV.9 §3
- **数学分支:** algebra
- **定义陈述:** 3
- **理论陈述:** 2
- **公式:** 18
- **概念标记:** 4
- **显式引用:** 4

## 严谨定义与定义性陈述

### D1. Definition 1

- **英文术语:** Definition 1
- **证据位置:** PDF p.448-449; confidence `medium`

**中文结构化表述：** “”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> The homology groups discussed in the article just referred to consist of formal sums of homology classes with integer coefficients.

### D2. f(w - 1 z

- **英文术语:** f(w - 1 z
- **证据位置:** PDF p.448-449; confidence `high`

**中文结构化表述：** “f(w - 1 z”按英文陈述中的等式、集合或公理条件定义。

**原文严谨表述：**

> This action linearizes to an action on L 2 (S 1) : if f is a squareintegrable function defined on S 1 and w belongs to the circle, then (w · f)(z) is defined to be f(w - 1 z).

### D3. Laplacian

- **英文术语:** Laplacian
- **证据位置:** PDF p.448-449; confidence `medium`

**中文结构化表述：** “Laplacian”的严格含义由下列英文陈述给出。

**原文严谨表述：**

> In particular, if f is an eigenfunction for the Laplacian (which means that Δ f = λf for some λ ∈ C), then for each g ∈ SO (3) we have Δ gf = g Δ f = gλf = λgf, so gf is also an eigenfunction for Δ.


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. mathematical-expression · PDF p.448 · `high`

$$
(n+1)
$$

- **原始转写:** `(n+1)`
- **英文上下文:** compact group such as SO(n+1) has a natural proba-
- **转写说明:** clean mathematical typography

### F2. mathematical-expression · PDF p.448 · `high`

$$
L^{2}(X)
$$

- **原始转写:** `L2(X)`
- **英文上下文:** φ(g) varies continuously with g), then L2(X) splits
- **转写说明:** clean mathematical typography

### F3. mathematical-expression · PDF p.449 · `high`

$$
L^{2}(X).
$$

- **原始转写:** `L2(X).`
- **英文上下文:** irreducible representations occurs in L2(X).
- **转写说明:** clean mathematical typography

### F4. equation-or-identity · PDF p.449 · `high`

$$
G = S^{1}
$$

- **原始转写:** `G = S1`
- **英文上下文:** When G = S1(which we identified with SO(2)) and
- **转写说明:** clean mathematical typography

### F5. equation-or-identity · PDF p.449 · `high`

$$
X = S^{1}
$$

- **原始转写:** `X = S1`
- **英文上下文:** X = S1as well, we saw that these irreducible repre-
- **转写说明:** clean mathematical typography

### F6. mathematical-expression · PDF p.449 · `high`

$$
L^{2}(S^{2})
$$

- **原始转写:** `L2(S2)`
- **英文上下文:** shown that the action of G on L2(S2) commutes with
- **转写说明:** clean mathematical typography

### F7. mathematical-expression · PDF p.449 · `high`

$$
\partial y_{2} + \partial ^{2}
$$

- **原始转写:** `∂y2 + ∂2`
- **英文上下文:** ∂x2 + ∂2 ∂2 ∂z2. Δ =
- **转写说明:** clean mathematical typography

### F8. definition · PDF p.449 · `high`

$$
\partial x_{2} + \partial ^{2}
$$

- **原始转写:** `∂x2 + ∂2`
- **英文上下文:** the Laplacian, the differential operator Δ on L2(S2) defined by ∂2 ∂y2 + ∂2
- **转写说明:** clean mathematical typography

### F9. mathematical-expression · PDF p.449 · `high`

$$
\partial z_{2}.
$$

- **原始转写:** `∂z2.`
- **英文上下文:** ∂2 ∂y2 + ∂2 Δ = That is, g(Δf) = Δ(gf) for any g ∈G and any
- **转写说明:** clean mathematical typography

### F10. mathematical-expression · PDF p.449 · `high`

$$
g \in G
$$

- **原始转写:** `g ∈G`
- **英文上下文:** ∂z2. Δ = (sufficiently smooth) function f. In particular, if f is an eigenfunction for the Laplacian (which means that
- **转写说明:** clean mathematical typography

### F11. equation-or-identity · PDF p.449 · `high`

$$
g(\Delta f) = \Delta (gf)
$$

- **原始转写:** `g(Δf) = Δ(gf)`
- **英文上下文:** ∂z2. Δ = (sufficiently smooth) function f. In particular, if f is an eigenfunction for the Laplacian (which means that
- **转写说明:** clean mathematical typography

### F12. equation-or-identity · PDF p.449 · `high`

$$
\Delta f = \lambda f
$$

- **原始转写:** `Δf = λf`
- **英文上下文:** Δf = λf for some λ ∈C), then for each g ∈SO(3) we
- **转写说明:** clean mathematical typography

### F13. equation-or-identity · PDF p.449 · `high`

$$
\Delta gf = g\Delta f = g\lambda f = \lambda gf,
$$

- **原始转写:** `Δgf = gΔf = gλf = λgf,`
- **英文上下文:** Δf = λf for some λ ∈C), then for each g ∈SO(3) we have so gf is also an eigenfunction for Δ. Therefore, the space Vλ of all eigenvectors for the Laplacian with
- **转写说明:** clean mathematical typography

### F14. inequality · PDF p.449 · `high`

$$
L^{2}(S^{2}) =_{n \ge 0} V_{2 n( 2 n + 2 )},
$$

- **原始转写:** `L2(S2) =n⩾0V2n(2n+2),`
- **英文上下文:** More precisely, we have a Hilbert space direct sum, - and each eigenspace V2n(2n+2) has dimension 2n + 1. Note that this is a case where the set of eigenvalues
- **转写说明:** clean mathematical typography

### F15. mathematical-expression · PDF p.449 · `high`

$$
V_{2 n( 2 n + 2 )}
$$

- **原始转写:** `V2n(2n+2)`
- **英文上下文:** and each eigenspace V2n(2n+2) has dimension 2n + 1.
- **转写说明:** clean mathematical typography

### F16. mathematical-expression · PDF p.449 · `high`

$$
n + 1.
$$

- **原始转写:** `n + 1.`
- **英文上下文:** and each eigenspace V2n(2n+2) has dimension 2n + 1.
- **转写说明:** clean mathematical typography

### F17. mathematical-expression · PDF p.449 · `high`

$$
L^{2}(S^{n} )
$$

- **原始转写:** `L2(Sn)`
- **英文上下文:** ple L2(Sn). (For an example where this does not hap-
- **转写说明:** clean mathematical typography

### F18. mathematical-expression · PDF p.449 · `high`

$$
L^{2}(G)
$$

- **原始转写:** `L2(G)`
- **英文上下文:** pen, recall that with the regular representation L2(G)
- **转写说明:** clean mathematical typography


## 定理、命题与理论陈述

### T1. 理论陈述 · PDF p.448-449 · `medium`

**中文导读：** 这是“Fourier Analysis”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> It can be shown that the action of G on L 2 (S 2) commutes with the Laplacian, the differential operator Δ on L 2 (S 2) defined by ∂x 2 + ∂ 2 ∂ 2 ∂y 2 + ∂ 2 ∂z 2. Δ = That is, g(Δ f) = Δ (gf) for any g ∈ G and any (sufficiently smooth) function f.

### T2. 定理 · PDF p.448-449 · `high`

**中文导读：** 这是“Fourier Analysis”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> (Now, though, the “square matrix” is infinite.) When G = S 1 this is the Fourier theorem; when G is finite this is the theorem of section 2.


## 数学概念清单

- **Haar measure — Haar measure** · PDF p.448
- **Laplacian — Laplacian** · PDF p.449
- **离散 — discrete** · PDF p.449
- **f(w - 1 z — f(w - 1 z** · PDF p.448

## 展开的原书交叉引用

### R1. Lie Groups (III.48 §1)

- **对应英文:** Lie Groups
- **图谱节点:** `section-concept-lie-theory-1-lie-groups-cacc2b5`
- **出现次数:** 1
- **证据 PDF 页:** 448
> 原文在 PDF 第 448 页显式引用“Lie Groups（III.48 §1）”。

### R2. Probability Spaces (III.71 §2)

- **对应英文:** Probability Spaces
- **图谱节点:** `section-concept-probability-distributions-2-probability-spaces-de71a72`
- **出现次数:** 1
- **证据 PDF 页:** 448
> 原文在 PDF 第 448 页显式引用“Probability Spaces（III.71 §2）”。

### R3. 特殊函数 (III.85)

- **对应英文:** Special Functions
- **图谱节点:** `concept-special-functions`
- **出现次数:** 1
- **证据 PDF 页:** 449
> 原文在 PDF 第 449 页显式引用“特殊函数（III.85）”。

### R4. 球谐函数 (III.87)

- **对应英文:** Spherical Harmonics
- **图谱节点:** `concept-spherical-harmonics`
- **出现次数:** 1
- **证据 PDF 页:** 449
> 原文在 PDF 第 449 页显式引用“球谐函数（III.87）”。


## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
