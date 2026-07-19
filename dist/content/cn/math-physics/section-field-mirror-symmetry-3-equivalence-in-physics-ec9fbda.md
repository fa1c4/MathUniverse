---
id: section-field-mirror-symmetry-3-equivalence-in-physics-ec9fbda
lang: cn
name: 物理学中的等价性
name_other: Equivalence in Physics
name_cn: 物理学中的等价性
name_en: Equivalence in Physics
kind: section
kind_label: 原文章节
branch: math-physics
branch_name: 数学物理
summary: 本节围绕“物理学中的等价性”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“镜像对称”以及数学物理知识体系中的位置。
summary_cn: 本节围绕“物理学中的等价性”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“镜像对称”以及数学物理知识体系中的位置。
summary_en: Within “Mirror Symmetry,” this section develops the topic's definitions, questions, examples, and conceptual relationships
  for “Equivalence in Physics.” It is indexed as part of Mathematical Physics and connected to the source hierarchy and every
  explicit cross-reference detected in the book.
intuition: ''
objects:
- Wick rotation
- instantons
- partition 函数
- conformal 对称性
- 是
key_ideas: []
questions:
- 物理规律对应什么数学结构？
- 对称性带来哪些守恒量？
- 怎样严格化物理预测？
section: IV.16 §3
book_page: 529
book_page_end: 530
pdf_page: 552
pdf_page_end: 553
author: Eric Zaslow
status: null
status_cn: null
status_en: null
level: 3
value: 2.45
color: '#f97316'
keywords:
- 物理学中的等价性
- Equivalence in Physics
- IV.16 §3
- 镜像对称
- Mirror Symmetry
- Wick rotation
- instantons
- partition 函数
- conformal 对称性
- 是
source_synopsis_en: ''
outline: []
parent: field-mirror-symmetry
parent_article: field-mirror-symmetry
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: 4b7922d5c49ed733bdb5443d8f7e583bfb1ebda680e471109d7110be7c7f9bfb
source_character_count: 5729
content_path: cn/math-physics/section-field-mirror-symmetry-3-equivalence-in-physics-ec9fbda.md
relations:
- target: field-mirror-symmetry
  type: belongs_to
  label: 归属
  note: “物理学中的等价性”是“镜像对称”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: concept-calabi-yau
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“物理学中的等价性”显式引用“卡拉比–丘流形（III.6）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 553
  count: 1
  evidence_en:
  - symmetry is preserved—if M is chosen to be a complex, calabi-yau manifold [III.6]. The Calabi-Yau condition can be thought
    of as a com-
- target: section-article-i-3-some-fundamental-mathematical-definitions-5-6-holomorphic-functions-bc85223
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“物理学中的等价性”显式引用“Holomorphic Functions（I.3 §5.6）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 552
  count: 1
  evidence_en:
  - integral in this framework, hoping that the answer will be holomorphic [I.3 §5.6]. If it is, then one can use analytic
    continuation to work out the answer for ordi-
- target: concept-riemann-surfaces
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“物理学中的等价性”显式引用“黎曼曲面（III.79）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 552
  count: 1
  evidence_en:
  - metry is the physical theory whose fields are maps ϕ from a two-dimensional riemann surface [III.79] Σ to some target
    space, M . Such a theory is called a sigma
math_content_version: 0.5.0
source_catalog_id: section-field-mirror-symmetry-3-equivalence-in-physics-ec9fbda
definition_count: 4
theory_statement_count: 1
formula_count: 7
concept_marker_count: 5
expanded_reference_count: 3
formula_confidence:
  high: 5
  medium: 1
  low: 1
---

# 物理学中的等价性

> English: **Equivalence in Physics**

## 概览

本节围绕“物理学中的等价性”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“镜像对称”以及数学物理知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**数学物理**
- 原书位置：**IV.16 §3**
- 书中页码：**529**
- PDF 页码：**552**
- 作者：**Eric Zaslow**
- 所属文章：**镜像对称** / Mirror Symmetry

## 核心问题

- 物理规律对应什么数学结构？
- 对称性带来哪些守恒量？
- 怎样严格化物理预测？

## 直接联系

- **归属** → **镜像对称**：“物理学中的等价性”是“镜像对称”之下的原文章节节点。
- **书内交叉引用** → **卡拉比–丘流形**：原书在“物理学中的等价性”中显式指向“卡拉比–丘流形”（聚合 1 次）。
- **书内交叉引用** → **全纯函数**：原书在“物理学中的等价性”中显式指向“全纯函数”（聚合 1 次）。
- **书内交叉引用** → **黎曼曲面**：原书在“物理学中的等价性”中显式指向“黎曼曲面”（聚合 1 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# Equivalence in Physics：完整数学理论卡

> English: **Equivalence in Physics**

## 来源与覆盖

- **原书位置:** IV.16 §3
- **数学分支:** math-physics
- **定义陈述:** 4
- **理论陈述:** 1
- **公式:** 7
- **概念标记:** 5
- **显式引用:** 3

## 严谨定义与定义性陈述

### D1. partition 函数

- **英文术语:** partition function
- **证据位置:** PDF p.552-553; confidence `medium`

**中文结构化表述：** “partition 函数”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> (For the moment, we deliberately neglect to notate the dependence on the points x i.) One special correlation function is ⟨ 1 ⟩, which we call the partition function and denote by Z.

### D2. 是

- **英文术语:** is
- **证据位置:** PDF p.552-553; confidence `high`

**中文结构化表述：** 原文将该对象命名为“是”；严格条件见英文陈述。

**原文严谨表述：**

> Such a theory is called a sigma model.

### D3. instantons

- **英文术语:** instantons
- **证据位置:** PDF p.552-553; confidence `medium`

**中文结构化表述：** “instantons”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> The nonconstant minima of the Euclidean action are called instantons.

### D4. Definition 4

- **英文术语:** Definition 4
- **证据位置:** PDF p.552-553; confidence `medium`

**中文结构化表述：** “”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> Such trajectories occur and are known as “quantum tunneling.” Lesson.


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. equation-or-identity · PDF p.552 · `high`

$$
Z = \langle 1\rangle = [D\varphi ]e^{i S(\varphi )/ ℏ},
$$

- **原始转写:** `Z = ⟨1⟩=[Dϕ]eiS(ϕ)/ℏ,`
- **英文上下文:** denote by Z. As the field 1 always gets mapped to 1, we completions for ease of notation and exposition.
- **转写说明:** clean mathematical typography

### F2. mathematical-expression · PDF p.552 · `medium`

$$
[D\varphi ]
$$

- **原始转写:** `[Dϕ]`
- **英文上下文:** where [Dϕ] represents the measure of integration over
- **转写说明:** fragment, residual prose, or long multi-line expression

### F3. mathematical-expression · PDF p.552 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
S/ℏ)
```

- **原始转写:** `S/ℏ)`
- **英文上下文:** of fields. Each path is weighted by exp(iS/ℏ), where S is
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F4. equation-or-identity · PDF p.552 · `high`

$$
\langle \Phi \rangle _{A} = \langle \Phi ˜\rangle _{B}.
$$

- **原始转写:** `⟨Φ⟩A = ⟨Φ˜⟩B.`
- **英文上下文:** B such that equation (4), the action becomes the “energy” SE of the (For the moment, we deliberately neglect to notate the dependence on the points xi.) One special correlation
- **转写说明:** clean mathematical typography

### F5. equation-or-identity · PDF p.553 · `high`

$$
S_{E} = |\nabla \varphi |^{2}.
$$

- **原始转写:** `SE =|∇ϕ|2.`
- **英文上下文:** map ϕ: Σ The energy of a map has a conformal symmetry,
- **转写说明:** clean mathematical typography

### F6. mathematical-expression · PDF p.553 · `high`

$$
|\nabla \varphi |^{2}
$$

- **原始转写:** `|∇ϕ|2`
- **英文上下文:** each of the two derivatives in |∇ϕ|2decreases by a fac-
- **转写说明:** clean mathematical typography

### F7. mathematical-expression · PDF p.553 · `high`

$$
(x^{2} -1)^{2}.
$$

- **原始转写:** `(x2-1)2.`
- **英文上下文:** a particle in a double-well potential such as (x2-1)2.
- **转写说明:** clean mathematical typography


## 定理、命题与理论陈述

### T1. 推论 · PDF p.552-553 · `medium`

**中文导读：** 这是“Equivalence in Physics”条目中的推论。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> As the field 1 always gets mapped to 1, we derive the corollary that the partition functions must be equal: Z A = Z B.


## 数学概念清单

- **Wick rotation — Wick rotation** · PDF p.552
- **instantons — instantons** · PDF p.552
- **partition 函数 — partition function** · PDF p.552
- **conformal 对称性 — conformal symmetry** · PDF p.553
- **是 — is** · PDF p.553

## 展开的原书交叉引用

### R1. Holomorphic Functions (I.3 §5.6)

- **对应英文:** Holomorphic Functions
- **图谱节点:** `section-article-i-3-some-fundamental-mathematical-definitions-5-6-holomorphic-functions-bc85223`
- **出现次数:** 1
- **证据 PDF 页:** 552
> 原文在 PDF 第 552 页显式引用“Holomorphic Functions（I.3 §5.6）”。

### R2. 卡拉比-丘流形 (III.6)

- **对应英文:** Calabi-Yau Manifolds
- **图谱节点:** `concept-calabi-yau`
- **出现次数:** 1
- **证据 PDF 页:** 553
> 原文在 PDF 第 553 页显式引用“卡拉比-丘流形（III.6）”。

### R3. 黎曼曲面 (III.79)

- **对应英文:** Riemann Surfaces
- **图谱节点:** `concept-riemann-surfaces`
- **出现次数:** 1
- **证据 PDF 页:** 552
> 原文在 PDF 第 552 页显式引用“黎曼曲面（III.79）”。


## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
