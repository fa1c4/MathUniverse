---
id: section-field-mirror-symmetry-4-1-complex-and-symplectic-geometry-5539242
lang: cn
name: 复几何与辛几何
name_other: Complex and Symplectic Geometry
name_cn: 复几何与辛几何
name_en: Complex and Symplectic Geometry
kind: section
kind_label: 原文章节
branch: math-physics
branch_name: 数学物理
summary: 本节围绕“复几何与辛几何”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“镜像对称”以及数学物理知识体系中的位置。
summary_cn: 本节围绕“复几何与辛几何”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“镜像对称”以及数学物理知识体系中的位置。
summary_en: Within “Mirror Symmetry,” this section develops the topic's definitions, questions, examples, and conceptual relationships
  for “Complex and Symplectic Geometry.” It is indexed as part of Mathematical Physics and connected to the source hierarchy
  and every explicit cross-reference detected in the book.
intuition: ''
objects:
- 复几何
- 整数 translations的格
- torus
- periods
- 复解析
- shape
- 辛几何
- 大小
- 二
- 辛 parameter
key_ideas: []
questions:
- 物理规律对应什么数学结构？
- 对称性带来哪些守恒量？
- 怎样严格化物理预测？
section: IV.16 §4.1
book_page: 530
book_page_end: 531
pdf_page: 553
pdf_page_end: 554
author: Eric Zaslow
status: null
status_cn: null
status_en: null
level: 4
value: 1.9200000000000002
color: '#f97316'
keywords:
- 复几何与辛几何
- Complex and Symplectic Geometry
- IV.16 §4.1
- 镜像对称
- Mirror Symmetry
- 复几何
- 整数 translations的格
- torus
- periods
- 复解析
- shape
- 辛几何
- 大小
- 二
- 辛 parameter
source_synopsis_en: ''
outline: []
parent: section-field-mirror-symmetry-4-mathematical-distillation-349bc24
parent_article: field-mirror-symmetry
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: a4d4efd3f8bbc1e3d029ae561476c0e9a201c3dd6bcabe29e3d11590839d0155
source_character_count: 3587
content_path: cn/math-physics/section-field-mirror-symmetry-4-1-complex-and-symplectic-geometry-5539242.md
relations:
- target: section-field-mirror-symmetry-4-mathematical-distillation-349bc24
  type: belongs_to
  label: 归属
  note: “复几何与辛几何”是“数学提炼”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: section-field-moduli-spaces-field-2-1-moduli-of-elliptic-curves-5d565f3
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“复几何与辛几何”显式引用“Moduli of Elliptic Curves（IV.8 §2.1）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 554
  count: 1
  evidence_en:
  - speaking, we think of this parameter as describing the shape of the torus. (See moduli spaces [IV.8 §2.1] for a further
    discussion of this.)
- target: concept-symplectic-manifolds
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“复几何与辛几何”显式引用“辛流形（III.88）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 554
  count: 1
  evidence_en:
  - sional spaces. The study of such structures is called symplectic geometry [III.88], and so we call ρ the symplectic parameter
    .
math_content_version: 0.5.0
source_catalog_id: section-field-mirror-symmetry-4-1-complex-and-symplectic-geometry-5539242
definition_count: 3
theory_statement_count: 0
formula_count: 15
concept_marker_count: 10
expanded_reference_count: 2
formula_confidence:
  high: 10
  medium: 2
  low: 3
---

# 复几何与辛几何

> English: **Complex and Symplectic Geometry**

## 概览

本节围绕“复几何与辛几何”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“镜像对称”以及数学物理知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**数学物理**
- 原书位置：**IV.16 §4.1**
- 书中页码：**530**
- PDF 页码：**553**
- 作者：**Eric Zaslow**
- 所属文章：**镜像对称** / Mirror Symmetry

## 核心问题

- 物理规律对应什么数学结构？
- 对称性带来哪些守恒量？
- 怎样严格化物理预测？

## 直接联系

- **归属** → **数学提炼**：“复几何与辛几何”是“数学提炼”之下的原文章节节点。
- **书内交叉引用** → **椭圆曲线的模空间**：原书在“复几何与辛几何”中显式指向“椭圆曲线的模空间”（聚合 1 次）。
- **书内交叉引用** → **辛流形**：原书在“复几何与辛几何”中显式指向“辛流形”（聚合 1 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# Complex and Symplectic Geometry：完整数学理论卡

> English: **Complex and Symplectic Geometry**

## 来源与覆盖

- **原书位置:** IV.16 §4.1
- **数学分支:** math-physics
- **定义陈述:** 3
- **理论陈述:** 0
- **公式:** 15
- **概念标记:** 10
- **显式引用:** 2

## 严谨定义与定义性陈述

### D1. 二

- **英文术语:** two
- **证据位置:** PDF p.553-554; confidence `medium`

**中文结构化表述：** “二”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> We could choose the lattice to consist of multiples of some other real number r, but since any two such lattices differ only by an overall scaling of R, we would effectively get the same space.

### D2. torus

- **英文术语:** torus
- **证据位置:** PDF p.553-554; confidence `high`

**中文结构化表述：** 原文将该对象命名为“torus”；严格条件见英文陈述。

**原文严谨表述：**

> This space is called a torus and has the same topology as any two-dimensional surface with one hole.

### D3. 辛 parameter

- **英文术语:** symplectic parameter
- **证据位置:** PDF p.553-554; confidence `high`

**中文结构化表述：** 原文将该对象命名为“辛 parameter”；严格条件见英文陈述。

**原文严谨表述：**

> The study of such structures is called symplectic geometry [III.88], and so we call ρ the symplectic parameter.


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. mathematical-expression · PDF p.553 · `high`

$$
\theta +2\pi
$$

- **原始转写:** `θ+2π`
- **英文上下文:** θ+2π, and therefore also θ+2πn, where n is any inte-
- **转写说明:** clean mathematical typography

### F2. mathematical-expression · PDF p.553 · `high`

$$
\theta +2\pi n
$$

- **原始转写:** `θ+2πn`
- **英文上下文:** θ+2π, and therefore also θ+2πn, where n is any inte-
- **转写说明:** clean mathematical typography

### F3. definition · PDF p.553 · `high`

$$
\lambda _{2}/\lambda _{1}
$$

- **原始转写:** `λ2/λ1`
- **英文上下文:** tient λ2/λ1 is not real. This space is called a torus and
- **转写说明:** clean mathematical typography

### F4. mathematical-expression · PDF p.553 · `high`

$$
(\lambda _{1}, \lambda _{2} + \lambda _{1})
$$

- **原始转写:** `(λ1, λ2 + λ1)`
- **英文上下文:** analytic maps. The pairs (λ1, λ2) and (λ1, λ2 + λ1)
- **转写说明:** clean mathematical typography

### F5. mathematical-expression · PDF p.553 · `high`

$$
(\lambda _{1}, \lambda _{2})
$$

- **原始转写:** `(λ1, λ2)`
- **英文上下文:** analytic maps. The pairs (λ1, λ2) and (λ1, λ2 + λ1)
- **转写说明:** clean mathematical typography

### F6. mathematical-expression · PDF p.553 · `high`

$$
(\lambda _{2}, -\lambda _{1})
$$

- **原始转写:** `(λ2, -λ1)`
- **英文上下文:** pairs (λ1, λ2) and (λ2, -λ1). In fact, lattices related by
- **转写说明:** clean mathematical typography

### F7. equation-or-identity · PDF p.554 · `high`

$$
\tau = \lambda _{2}/\lambda _{1}.
$$

- **原始转写:** `τ = λ2/λ1.`
- **英文上下文:** parametrization of the lattice is the ratio τ = λ2/λ1.
- **转写说明:** clean mathematical typography

### F8. mathematical-expression · PDF p.554 · `medium`

$$
-1/\tau
$$

- **原始转写:** `-1/τ`
- **英文上下文:** as -1/τ, all come from the same lattice. The number τ
- **转写说明:** fragment, residual prose, or long multi-line expression

### F9. equation-or-identity · PDF p.554 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
\delta ◦\delta =
```

- **原始转写:** `δ ◦δ =`
- **英文上下文:** tion δ ◦δ = 0. We think of this equation as the state-
- **转写说明:** expression appears truncated

### F10. mathematical-expression · PDF p.554 · `medium`

$$
(\delta ) \subset
$$

- **原始转写:** `(δ) ⊂`
- **英文上下文:** ment image(δ) ⊂ker(δ). The cohomology group H(δ)
- **转写说明:** fragment, residual prose, or long multi-line expression

### F11. mathematical-expression · PDF p.554 · `high`

$$
z + \lambda _{1}
$$

- **原始转写:** `z + λ1`
- **英文上下文:** from z to z + λ1, and one generated by a straight path
- **转写说明:** clean mathematical typography

### F12. equation-or-identity · PDF p.554 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
H(\delta ) =
```

- **原始转写:** `H(δ) =`
- **英文上下文:** is formed as the quotient H(δ) = ker(δ)/ image(δ),
- **转写说明:** expression appears truncated

### F13. mathematical-expression · PDF p.554 · `high`

$$
z + \lambda _{2}
$$

- **原始转写:** `z + λ2`
- **英文上下文:** from z to z + λ2. Then λ1 and λ2 are both the result of
- **转写说明:** clean mathematical typography

### F14. equation-or-identity · PDF p.554 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
\delta u = \delta v =
```

- **原始转写:** `δu = δv =`
- **英文上下文:** v satisfying δu = δv = 0, so long as the difference
- **转写说明:** expression appears truncated

### F15. mathematical-expression · PDF p.554 · `high`

$$
\phi (z^{\\text{prime}})
$$

- **原始转写:** `φ(z′)`
- **英文上下文:** value φ(z′) at another. In other words, the physics of
- **转写说明:** clean mathematical typography


## 定理、命题与理论陈述

本条目未检测到显式定理性陈述。

## 数学概念清单

- **复几何 — Complex Geometry** · PDF p.553
- **整数 translations的格 — lattice of integer translations** · PDF p.553
- **torus — torus** · PDF p.553
- **periods — periods** · PDF p.554
- **复解析 — complex analytic** · PDF p.554
- **shape — shape** · PDF p.554
- **辛几何 — Symplectic Geometry** · PDF p.554
- **大小 — size** · PDF p.554
- **二 — two** · PDF p.554
- **辛 parameter — symplectic parameter** · PDF p.554

## 展开的原书交叉引用

### R1. 辛流形 (III.88)

- **对应英文:** Symplectic Manifolds
- **图谱节点:** `concept-symplectic-manifolds`
- **出现次数:** 1
- **证据 PDF 页:** 554
> 原文在 PDF 第 554 页显式引用“辛流形（III.88）”。

### R2. Moduli of Elliptic Curves (IV.8 §2.1)

- **对应英文:** Moduli of Elliptic Curves
- **图谱节点:** `section-field-moduli-spaces-field-2-1-moduli-of-elliptic-curves-5d565f3`
- **出现次数:** 1
- **证据 PDF 页:** 554
> 原文在 PDF 第 554 页显式引用“Moduli of Elliptic Curves（IV.8 §2.1）”。


## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
