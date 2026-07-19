---
id: section-field-operator-algebras-1-4-the-gns-construction-184ce4e
lang: cn
name: GNS 构造
name_other: The GNS Construction
name_cn: GNS 构造
name_en: The GNS Construction
kind: section
kind_label: 原文章节
branch: analysis
branch_name: 分析
summary: 本节围绕“GNS 构造”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“算子代数”以及分析知识体系中的位置。
summary_cn: 本节围绕“GNS 构造”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“算子代数”以及分析知识体系中的位置。
summary_en: Within “Operator Algebras,” this section develops the topic's definitions, questions, examples, and conceptual
  relationships for “The GNS Construction.” It is indexed as part of Analysis and connected to the source hierarchy and every
  explicit cross-reference detected in the book.
intuition: ''
objects:
- unitary 表示
- positive
- definite
- GNS con
- struction
- negative
key_ideas: []
questions:
- 极限是否存在？
- 误差能否被控制？
- 函数或算子的谱揭示什么？
section: IV.15 §1.4
book_page: 514
book_page_end: 514
pdf_page: 537
pdf_page_end: 537
author: Nigel Higson and John Roe
status: null
status_cn: null
status_en: null
level: 4
value: 1.9200000000000002
color: '#fb7185'
keywords:
- GNS 构造
- The GNS Construction
- IV.15 §1.4
- 算子代数
- Operator Algebras
- unitary 表示
- positive
- definite
- GNS con
- struction
- negative
source_synopsis_en: ''
outline: []
parent: section-field-operator-algebras-1-the-beginnings-of-operator-theory-1311d14
parent_article: field-operator-algebras
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: 1bbf4d32b6a1096b076a47d4fa48a0e41661c58665bb68ef100ff820bf6de2ab
source_character_count: 2289
content_path: cn/analysis/section-field-operator-algebras-1-4-the-gns-construction-184ce4e.md
relations:
- target: section-field-operator-algebras-1-the-beginnings-of-operator-theory-1311d14
  type: belongs_to
  label: 归属
  note: “GNS 构造”是“算子理论的开端”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: section-article-i-3-some-fundamental-mathematical-definitions-2-1-groups-0aca589
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“GNS 构造”显式引用“Groups（I.3 §2.1）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 537
  count: 1
  evidence_en:
  - satisfy the law U s U t = U s + t . More generally, we define a unitary representation of a group [I.3 §2.1] G to be a
    family of unitary operators U g , one for each g ∈ G , sat-
- target: concept-banach-spaces
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“GNS 构造”显式引用“赋范空间与巴拿赫空间（III.62）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 537
  count: 1
  evidence_en:
  - of negative length). Second, the completeness axiom [III.62] of Hilbert space theory may not be satisfied. However, there
    is a “completion” procedure which fixes
- target: field-representation-theory
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“GNS 构造”显式引用“表示论（IV.9）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 537
  count: 1
  evidence_en:
  - nally introduced by frobenius [VI.58] as a tool for the study of finite groups, representation theory [IV.9] has become
    indispensable in mathematics and physics
math_content_version: 0.5.0
source_catalog_id: section-field-operator-algebras-1-4-the-gns-construction-184ce4e
definition_count: 3
theory_statement_count: 5
formula_count: 8
concept_marker_count: 6
expanded_reference_count: 3
formula_confidence:
  high: 7
  low: 1
---

# GNS 构造

> English: **The GNS Construction**

## 概览

本节围绕“GNS 构造”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“算子代数”以及分析知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**分析**
- 原书位置：**IV.15 §1.4**
- 书中页码：**514**
- PDF 页码：**537**
- 作者：**Nigel Higson and John Roe**
- 所属文章：**算子代数** / Operator Algebras

## 核心问题

- 极限是否存在？
- 误差能否被控制？
- 函数或算子的谱揭示什么？

## 直接联系

- **归属** → **算子理论的开端**：“GNS 构造”是“算子理论的开端”之下的原文章节节点。
- **书内交叉引用** → **群**：原书在“GNS 构造”中显式指向“群”（聚合 1 次）。
- **书内交叉引用** → **赋范空间与巴拿赫空间**：原书在“GNS 构造”中显式指向“赋范空间与巴拿赫空间”（聚合 1 次）。
- **书内交叉引用** → **表示论**：原书在“GNS 构造”中显式指向“表示论”（聚合 1 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# The GNS Construction：完整数学理论卡

> English: **The GNS Construction**

## 来源与覆盖

- **原书位置:** IV.15 §1.4
- **数学分支:** analysis
- **定义陈述:** 3
- **理论陈述:** 5
- **公式:** 8
- **概念标记:** 6
- **显式引用:** 3

## 严谨定义与定义性陈述

### D1. unitary 表示

- **英文术语:** unitary representation
- **证据位置:** PDF p.537; confidence `medium`

**中文结构化表述：** “unitary 表示”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> More generally, we define a unitary representation of a group [I.3 §2.1] G to be a family of unitary operators U g, one for each g ∈ G, satisfying the law U g 1 g 2 = U g 1 U g 2 for all g 1, g 2 ∈ G.

### D2. positive

- **英文术语:** positive
- **证据位置:** PDF p.537; confidence `high`

**中文结构化表述：** 原文将该对象命名为“positive”；严格条件见英文陈述。

**原文严谨表述：**

> A function defined on G and having this positivity property is said to be positive definite.

### D3. Definition 3

- **英文术语:** Definition 3
- **证据位置:** PDF p.537; confidence `medium`

**中文结构化表述：** “”的严格含义由下列英文陈述给出。

**原文严谨表述：**

> We can attempt to define an inner product on this vector space by means of the formula ⟨ g 1, g 2 ⟩= σ(g - 1 1 g 2).


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. definition · PDF p.537 · `high`

$$
\sigma : g \mapsto \langle U_{g}v, v\rangle
$$

- **原始转写:** `σ : g ↦⟨Ugv, v⟩`
- **英文上下文:** then σ : g ↦⟨Ugv, v⟩is a function defined on G. The
- **转写说明:** clean mathematical typography

### F2. equation-or-identity · PDF p.537 · `high`

$$
U_{g 1 g 2} = U_{g 1} U_{g 2}
$$

- **原始转写:** `Ug1g2 = Ug1Ug2`
- **英文上下文:** law Ug1g2 = Ug1Ug2 implies that σ has an important
- **转写说明:** clean mathematical typography

### F3. equation-or-identity · PDF p.537 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
a_{g 1} a_{g 2} \sigma (g\frac{-}{1}^{1}g_{2}) =
```

- **原始转写:** `ag1 ag2σ(g1-1g2) =`
- **英文上下文:** \sum agUgv ⩾0,
- **转写说明:** expression appears truncated

### F4. definition · PDF p.537 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
\ge 0,
```

- **原始转写:** `⩾0,`
- **英文上下文:** 1g2) = agUgv g1,g2∈G for any scalars ag ∈C. A function defined on G and
- **转写说明:** clean mathematical typography

### F5. definition · PDF p.537 · `high`

$$
g_{1},g_{2}\in G
$$

- **原始转写:** `g1,g2∈G`
- **英文上下文:** agUgv ⩾0, for any scalars ag ∈C. A function defined on G and having this positivity property is said to be positive
- **转写说明:** clean mathematical typography

### F6. definition · PDF p.537 · `high`

$$
a_{g} \in \mathbb{C}
$$

- **原始转写:** `ag ∈C`
- **英文上下文:** for any scalars ag ∈C. A function defined on G and
- **转写说明:** clean mathematical typography

### F7. definition · PDF p.537 · `high`

$$
\langle g_{1}, g_{2}\rangle = \sigma (g\frac{-}{1}^{1}g_{2}).
$$

- **原始转写:** `⟨g1, g2⟩= σ(g1-1g2).`
- **英文上下文:** space. We can attempt to define an inner product on this vector space by means of the formula The resulting object may differ from a genuine Hilbert space in two respects. First, there may be nonzero vec-
- **转写说明:** clean mathematical typography

### F8. definition · PDF p.537 · `high`

$$
U_{s}U_{t} = U_{s + t}
$$

- **原始转写:** `UsUt = Us+t`
- **英文上下文:** satisfy the law UsUt = Us+t. More generally, we define
- **转写说明:** clean mathematical typography


## 定理、命题与理论陈述

### T1. 理论陈述 · PDF p.537 · `high`

**中文导读：** 这是“The GNS Construction”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> The time-evolution operators U t of quantum mechanics satisfy the law U s U t = U s + t.

### T2. 理论陈述 · PDF p.537 · `high`

**中文导读：** 这是“The GNS Construction”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> More generally, we define a unitary representation of a group [I.3 §2.1] G to be a family of unitary operators U g, one for each g ∈ G, satisfying the law U g 1 g 2 = U g 1 U g 2 for all g 1, g 2 ∈ G.

### T3. 理论陈述 · PDF p.537 · `high`

**中文导读：** 这是“The GNS Construction”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> The law U g 1 g 2 = U g 1 U g 2 implies that σ has an important positivity property, namely ∑ ∑ a g 1 a g 2 σ(g - 1 1 g 2) = a g U g v ⩾ 0, g 1,g 2 ∈ G for any scalars a g ∈ C.

### T4. 公式性陈述 · PDF p.537 · `medium`

**中文导读：** 这是“The GNS Construction”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> We can attempt to define an inner product on this vector space by means of the formula ⟨ g 1, g 2 ⟩= σ(g - 1 1 g 2).

### T5. 公理 · PDF p.537 · `high`

**中文导读：** 这是“The GNS Construction”条目中的公理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Second, the completeness axiom [III.62] of Hilbert space theory may not be satisfied.


## 数学概念清单

- **unitary 表示 — unitary representation** · PDF p.537
- **positive — positive** · PDF p.537
- **definite — definite** · PDF p.537
- **GNS con — GNS con-** · PDF p.537
- **struction — struction** · PDF p.537
- **negative — negative** · PDF p.537

## 展开的原书交叉引用

### R1. Groups (I.3 §2.1)

- **对应英文:** Groups
- **图谱节点:** `section-article-i-3-some-fundamental-mathematical-definitions-2-1-groups-0aca589`
- **出现次数:** 1
- **证据 PDF 页:** 537
> 原文在 PDF 第 537 页显式引用“Groups（I.3 §2.1）”。

### R2. 赋范空间与巴拿赫空间 (III.62)

- **对应英文:** Normed Spaces and Banach Spaces
- **图谱节点:** `concept-banach-spaces`
- **出现次数:** 1
- **证据 PDF 页:** 537
> 原文在 PDF 第 537 页显式引用“赋范空间与巴拿赫空间（III.62）”。

### R3. 表示论 (IV.9)

- **对应英文:** Representation Theory
- **图谱节点:** `field-representation-theory`
- **出现次数:** 1
- **证据 PDF 页:** 537
> 原文在 PDF 第 537 页显式引用“表示论（IV.9）”。


## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
