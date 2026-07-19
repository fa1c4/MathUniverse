---
id: concept-ordinals
lang: cn
name: 序数
name_other: Ordinals
name_cn: 序数
name_en: Ordinals
kind: concept
kind_label: 数学概念
branch: foundations
branch_name: 基础、逻辑与集合
summary: 刻画良序集合的次序类型，并支持超限递归和归纳。
summary_cn: 刻画良序集合的次序类型，并支持超限递归和归纳。
summary_en: Ordinals is presented as a central concept associated with Foundations, Logic & Set Theory. The knowledge card
  records its mathematical role, motivating questions, representative structure, and links to neighboring topics.
intuition: ''
objects:
- those
- well-ordering
- order isomorphic
- order
- type
key_ideas: []
questions:
- 哪些命题能够被证明？
- 公理之间是否相容或独立？
section: III.66
book_page: 258
book_page_end: 258
pdf_page: 281
pdf_page_end: 281
author: null
status: null
status_cn: null
status_en: null
level: 2
value: 3.2
color: '#a78bfa'
keywords:
- 序数
- Ordinals
- III.66
- 基础、逻辑与集合
- Foundations, Logic & Set Theory
- those
- well-ordering
- order isomorphic
- order
- type
source_synopsis_en: Ordinals is presented as a central concept associated with Foundations, Logic & Set Theory. The knowledge
  card records its mathematical role, motivating questions, representative structure, and links to neighboring topics.
outline: []
parent: null
parent_article: null
content_status: deep-source-theory-card
translation_quality: curated
source_kind: null
source_sha256: b20e20d553150a886a4328bcfe383e64379e6b384697a8912e4a90f43a070505
source_character_count: null
content_path: cn/foundations/concept-ordinals.md
relations:
- target: branch-foundations
  type: belongs_to
  label: 归属
  note: 序数在本图中主要归入基础、逻辑与集合。
  directed: true
  weight: 0.55
  hidden: true
  layer: curated
- target: section-field-set-theory-2-the-theory-of-transfinite-numbers-befe379
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“序数”显式引用“The Theory of Transfinite Numbers（IV.22 §2）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 281
  count: 1
  evidence_en:
  - ing more examples and more on how they arise in mathematics, see set theory [IV.22 §2]. III.67
math_content_version: 0.5.0
source_catalog_id: concept-ordinals
definition_count: 3
theory_statement_count: 0
formula_count: 5
concept_marker_count: 5
expanded_reference_count: 1
formula_confidence:
  high: 3
  low: 2
---

# 序数

> English: **Ordinals**

## 概览

刻画良序集合的次序类型，并支持超限递归和归纳。

## 知识地图坐标

- 类型：**数学概念**
- 分支：**基础、逻辑与集合**
- 原书位置：**III.66**
- 书中页码：**258**
- PDF 页码：**281**

## 核心问题

- 哪些命题能够被证明？
- 公理之间是否相容或独立？

## 直接联系

- **归属** → **基础、逻辑与集合**：序数在本图中主要归入基础、逻辑与集合。
- **书内交叉引用** → **超限数理论**：原书在“序数”中显式指向“超限数理论”（聚合 1 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# 序数：完整数学理论卡

> English: **Ordinals**

## 来源与覆盖

- **原书位置:** III.66
- **数学分支:** foundations
- **定义陈述:** 3
- **理论陈述:** 0
- **公式:** 5
- **概念标记:** 5
- **显式引用:** 1

## 严谨定义与定义性陈述

### D1. those

- **英文术语:** those
- **证据位置:** PDF p.281; confidence `high`

**中文结构化表述：** 原文将该对象命名为“those”；严格条件见英文陈述。

**原文严谨表述：**

> After all of those, we could take their “limit” (i.e., the limit of 0, 1, 2, 3,...), which is called ω.

### D2. Definition 2

- **英文术语:** Definition 2
- **证据位置:** PDF p.281; confidence `medium`

**中文结构化表述：** “”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> For example, the ordinals do not just consist of finite sums of ω s and natural numbers, since we can take the limit of ω, ω + ω, ω + ω + ω,..., which we might call ω 2.

### D3. order

- **英文术语:** order
- **证据位置:** PDF p.281; confidence `medium`

**中文结构化表述：** “order”的严格含义由下列英文陈述给出。

**原文严谨表述：**

> Here “transfinite” means “going beyond finite.” As an example, suppose that we wish to “count, in increasing order” the elements of the well-ordered set above.


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. mathematical-expression · PDF p.281 · `high`

$$
\omega + \omega.
$$

- **原始转写:** `ω + ω.`
- **英文上下文:** on. Thus our counting is complete by time ω + ω.
- **转写说明:** clean mathematical typography

### F2. limit · PDF p.281 · `high`

$$
\omega, \omega + \omega, \omega + \omega + \omega,...
$$

- **原始转写:** `ω, ω + ω, ω + ω + ω,...`
- **英文上下文:** example, the ordinals do not just consist of finite sums of ωs and natural numbers, since we can take the limit Ordinals arise in two ways (which turn out to be closely related). First, they give a measure of the “size”
- **转写说明:** clean mathematical typography

### F3. mathematical-expression · PDF p.281 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
, . . ._{4} } \cup { 3
```

- **原始转写:** `4,...} ∪{3`
- **英文上下文:** 2, 2 3, 3 2, 5 3, 7
- **转写说明:** clean mathematical typography

### F4. mathematical-expression · PDF p.281 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
, . . ._{4} }
```

- **原始转写:** `4,...}`
- **英文上下文:** 2, 5 3, 7 in the reals is well-ordered, while the set {...,1 4, 1
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F5. mathematical-expression · PDF p.281 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
{. . . ,^{1}
```

- **原始转写:** `{...,1`
- **英文上下文:** in the reals is well-ordered, while the set {...,1
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters


## 定理、命题与理论陈述

本条目未检测到显式定理性陈述。

## 数学概念清单

- **those — those** · PDF p.281
- **well-ordering — well-ordering** · PDF p.281
- **order isomorphic — order isomorphic** · PDF p.281
- **order — order** · PDF p.281
- **type — type** · PDF p.281

## 展开的原书交叉引用

### R1. The Theory of Transfinite Numbers (IV.22 §2)

- **对应英文:** The Theory of Transfinite Numbers
- **图谱节点:** `section-field-set-theory-2-the-theory-of-transfinite-numbers-befe379`
- **出现次数:** 1
- **证据 PDF 页:** 281
> 原文在 PDF 第 281 页显式引用“The Theory of Transfinite Numbers（IV.22 §2）”。


## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
