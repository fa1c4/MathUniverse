---
id: section-field-general-relativity-3-3-lorentzian-geometry-6f7f536
lang: cn
name: 洛伦兹几何
name_other: Lorentzian Geometry
name_cn: 洛伦兹几何
name_en: Lorentzian Geometry
kind: section
kind_label: 原文章节
branch: math-physics
branch_name: 数学物理
summary: 本节围绕“洛伦兹几何”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“广义相对论与爱因斯坦方程”以及数学物理知识体系中的位置。
summary_cn: 本节围绕“洛伦兹几何”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“广义相对论与爱因斯坦方程”以及数学物理知识体系中的位置。
summary_en: Within “General Relativity and the Einstein Equations,” this section develops the topic's definitions, questions,
  examples, and conceptual relationships for “Lorentzian Geometry.” It is indexed as part of Mathematical Physics and connected
  to the source hierarchy and every explicit cross-reference detected in the book.
intuition: ''
objects:
- Christoffel sym
- bols
- connection
- geodesic
- 会非
key_ideas: []
questions:
- 物理规律对应什么数学结构？
- 对称性带来哪些守恒量？
- 怎样严格化物理预测？
section: IV.13 §3.3
book_page: 487
book_page_end: 488
pdf_page: 510
pdf_page_end: 511
author: Mihalis Dafermos
status: null
status_cn: null
status_en: null
level: 4
value: 1.9200000000000002
color: '#f97316'
keywords:
- 洛伦兹几何
- Lorentzian Geometry
- IV.13 §3.3
- 广义相对论与爱因斯坦方程
- General Relativity and the Einstein Equations
- Christoffel sym
- bols
- connection
- geodesic
- 会非
source_synopsis_en: ''
outline: []
parent: section-field-general-relativity-3-from-special-to-general-relativity-0eb06e3
parent_article: field-general-relativity
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: 67c6fb8970827da3335c17eaf3ec05e250a10b16f1d72afe657adfda83373112
source_character_count: 4339
content_path: cn/math-physics/section-field-general-relativity-3-3-lorentzian-geometry-6f7f536.md
relations:
- target: section-field-general-relativity-3-from-special-to-general-relativity-0eb06e3
  type: belongs_to
  label: 归属
  note: “洛伦兹几何”是“从狭义相对论到广义相对论”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: section-article-i-3-some-fundamental-mathematical-definitions-6-10-riemannian-metrics-47fe301
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“洛伦兹几何”显式引用“Riemannian Metrics（I.3 §6.10）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 510
  count: 1
  evidence_en:
  - that “looks locally like the Minkowski metric,” just as a riemannian metric [I.3 §6.10] looks locally like the Euclidean
    metric.
math_content_version: 0.5.0
source_catalog_id: section-field-general-relativity-3-3-lorentzian-geometry-6f7f536
definition_count: 0
theory_statement_count: 5
formula_count: 8
concept_marker_count: 5
expanded_reference_count: 1
formula_confidence:
  high: 8
---

# 洛伦兹几何

> English: **Lorentzian Geometry**

## 概览

本节围绕“洛伦兹几何”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“广义相对论与爱因斯坦方程”以及数学物理知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**数学物理**
- 原书位置：**IV.13 §3.3**
- 书中页码：**487**
- PDF 页码：**510**
- 作者：**Mihalis Dafermos**
- 所属文章：**广义相对论与爱因斯坦方程** / General Relativity and the Einstein Equations

## 核心问题

- 物理规律对应什么数学结构？
- 对称性带来哪些守恒量？
- 怎样严格化物理预测？

## 直接联系

- **归属** → **从狭义相对论到广义相对论**：“洛伦兹几何”是“从狭义相对论到广义相对论”之下的原文章节节点。
- **书内交叉引用** → **黎曼度量**：原书在“洛伦兹几何”中显式指向“黎曼度量”（聚合 1 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# Lorentzian Geometry：完整数学理论卡

> English: **Lorentzian Geometry**

## 来源与覆盖

- **原书位置:** IV.13 §3.3
- **数学分支:** math-physics
- **定义陈述:** 0
- **理论陈述:** 5
- **公式:** 8
- **概念标记:** 5
- **显式引用:** 1

## 严谨定义与定义性陈述

本条目未检测到显式定义句；请结合下方理论陈述与公式阅读。

## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. mathematical-expression · PDF p.510 · `high`

$$
\times _{q}\mathbb{R}\frac{4}{q}\to \mathbb{R}.
$$

- **原始转写:** `q× R4q→R.`
- **英文上下文:** Lorentzian Geometry g : R4 gμν dxμdxν.
- **转写说明:** clean mathematical typography

### F2. equation-or-identity · PDF p.511 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
=_{\mu \nu}\frac{1}{2}g^{\lambda \rho} (\partial _{\mu}g_{\rho \nu} + \partial _{\nu}g_{\mu \rho} -\partial _{\rho}g_{\mu \nu} ).
```

- **原始转写:** `μν= 12gλρ(∂μgρν + ∂νgμρ -∂ρgμν).`
- **英文上下文:** bols Γλ μνby Here, the numbers gμνare the components of the “inverse metric” of g: that is, they are the unique solu-
- **转写说明:** clean mathematical typography

### F3. equation-or-identity · PDF p.511 · `high`

$$
g^{\mu \nu} g_{\nu \lambda} = \delta ^{\mu}
$$

- **原始转写:** `gμνgνλ = δμ`
- **英文上下文:** Here, the numbers gμνare the components of the “inverse metric” of g: that is, they are the unique solu- λ, where, as usual, δμ
- **转写说明:** clean mathematical typography

### F4. definition · PDF p.511 · `high`

$$
\nabla _{\mu}v^{\nu} = \partial _{\mu}v^{\nu} + Γ^{\nu}
$$

- **原始转写:** `∇μvν= ∂μvν+ Γν`
- **英文上下文:** One can then define a differential operator ∇μ called a connection, which acts on vector fields by μλvλ (16)
- **转写说明:** clean mathematical typography

### F5. equation-or-identity · PDF p.511 · `high`

$$
\nabla _{\lambda}T_{\mu \nu} = \partial _{\lambda}T_{\mu \nu} -Γ^{\sigma}
$$

- **原始转写:** `∇λTμν = ∂λTμν -Γσ`
- **英文上下文:** (16) and on covariant 2-tensors by λμTσν -Γ σ λνTμσ.
- **转写说明:** clean mathematical typography

### F6. mathematical-expression · PDF p.511 · `high`

$$
T_{\lambda \mu \sigma \nu} -Γ \sigma
$$

- **原始转写:** `λμTσν -Γ σ`
- **英文上下文:** and on covariant 2-tensors by ∇λTμν = ∂λTμν -Γσ λνTμσ. (17)
- **转写说明:** clean mathematical typography

### F7. equation-or-identity · PDF p.511 · `high`

$$
\nabla ^{\mu}T_{\mu \nu} = 0,
$$

- **原始转写:** `∇μTμν = 0,`
- **英文上下文:** now write the analogue of equations (10) for an arbitrary metric g as (18) where ∇μ= gμν∇ν refers to the connection associated
- **转写说明:** clean mathematical typography

### F8. equation-or-identity · PDF p.511 · `high`

$$
\nabla ^{\mu} = g^{\mu \nu} \nabla _{\nu}
$$

- **原始转写:** `∇μ= gμν∇ν`
- **英文上下文:** where ∇μ= gμν∇ν refers to the connection associated
- **转写说明:** clean mathematical typography


## 定理、命题与理论陈述

### T1. 公式性陈述 · PDF p.510-511 · `medium`

**中文导读：** 这是“Lorentzian Geometry”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Just as with the Minkowski metric, the bilinear form g permits us to classify nonzero vectors v q at a point q as timelike, null, or spacelike and to define proper times of world lines γ(s) = (x 0 (s), x 1 (s), x 2 (s), x 3 (s)) by the formula (7), but with ⟨ γ ˙, ˙ γ ⟩ replaced by g μν ˙ x μ x ˙ ν.

### T2. 公式性陈述 · PDF p.510-511 · `medium`

**中文导读：** 这是“Lorentzian Geometry”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> In view of Minkowski’s formulation of the special relativity principle as the statement that the equations of physics refer to space-time only through geometric quantities associated with the Minkowski metric, it is natural to look for a generalization of this principle, and indeed a suitable version immediately suggests itself.

### T3. 理论陈述 · PDF p.510-511 · `medium`

**中文导读：** 这是“Lorentzian Geometry”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> It is the principle that the equations of physics refer to the space-time coordinates only via geometric quantities naturally associated with g.

### T4. 理论陈述 · PDF p.510-511 · `medium`

**中文导读：** 这是“Lorentzian Geometry”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> These considerations give a concrete realization to the equivalence principle in general relativity.

### T5. 公式性陈述 · PDF p.510-511 · `medium`

**中文导读：** 这是“Lorentzian Geometry”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Finally, it is important to remark that for a general metric g, the identity (18) does not imply global conservation laws (11) for “total energy” and “total momentum.” Such laws hold only if g has symmetries.


## 数学概念清单

- **Christoffel sym — Christoffel sym-** · PDF p.511
- **bols — bols** · PDF p.511
- **connection — connection** · PDF p.511
- **geodesic — geodesic** · PDF p.511
- **会非 — does not** · PDF p.511

## 展开的原书交叉引用

### R1. Riemannian Metrics (I.3 §6.10)

- **对应英文:** Riemannian Metrics
- **图谱节点:** `section-article-i-3-some-fundamental-mathematical-definitions-6-10-riemannian-metrics-47fe301`
- **出现次数:** 1
- **证据 PDF 页:** 510
> 原文在 PDF 第 510 页显式引用“Riemannian Metrics（I.3 §6.10）”。


## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
