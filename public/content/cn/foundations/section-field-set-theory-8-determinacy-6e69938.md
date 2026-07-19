---
id: section-field-set-theory-8-determinacy-6e69938
lang: cn
name: 决定性
name_other: Determinacy
name_cn: 决定性
name_en: Determinacy
kind: section
kind_label: 原文章节
branch: foundations
branch_name: 基础、逻辑与集合
summary: 本节围绕“决定性”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“集合论”以及基础、逻辑与集合知识体系中的位置。
summary_cn: 本节围绕“决定性”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“集合论”以及基础、逻辑与集合知识体系中的位置。
summary_en: Within “Set Theory,” this section develops the topic's definitions, questions, examples, and conceptual relationships
  for “Determinacy.” It is indexed as part of Foundations, Logic & Set Theory and connected to the source hierarchy and every
  explicit cross-reference detected in the book.
intuition: ''
objects:
- determined
- strategy
- winning
- 决定性公理
- descriptive 集合论
- 射影
- covering game
- Polish 空间
key_ideas: []
questions:
- 哪些命题能够被证明？
- 公理之间是否相容或独立？
- 无限对象应如何组织？
section: IV.22 §8
book_page: 630
book_page_end: 631
pdf_page: 653
pdf_page_end: 654
author: Joan Bagaria
status: null
status_cn: null
status_en: null
level: 3
value: 2.45
color: '#a78bfa'
keywords:
- 决定性
- Determinacy
- IV.22 §8
- 集合论
- Set Theory
- determined
- strategy
- winning
- 决定性公理
- descriptive 集合论
- 射影
- covering game
- Polish 空间
source_synopsis_en: ''
outline: []
parent: field-set-theory
parent_article: field-set-theory
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: 25969397ab881ad8c37956809b1d86f1207082cbc34bb2ab4fc30625674db119
source_character_count: 4702
content_path: cn/foundations/section-field-set-theory-8-determinacy-6e69938.md
relations:
- target: field-set-theory
  type: belongs_to
  label: 归属
  note: “决定性”是“集合论”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
math_content_version: 0.5.0
source_catalog_id: section-field-set-theory-8-determinacy-6e69938
definition_count: 1
theory_statement_count: 5
formula_count: 9
concept_marker_count: 8
expanded_reference_count: 0
formula_confidence:
  medium: 2
  low: 2
  high: 5
---

# 决定性

> English: **Determinacy**

## 概览

本节围绕“决定性”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“集合论”以及基础、逻辑与集合知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**基础、逻辑与集合**
- 原书位置：**IV.22 §8**
- 书中页码：**630**
- PDF 页码：**653**
- 作者：**Joan Bagaria**
- 所属文章：**集合论** / Set Theory

## 核心问题

- 哪些命题能够被证明？
- 公理之间是否相容或独立？
- 无限对象应如何组织？

## 直接联系

- **归属** → **集合论**：“决定性”是“集合论”之下的原文章节节点。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# Determinacy：完整数学理论卡

> English: **Determinacy**

## 来源与覆盖

- **原书位置:** IV.22 §8
- **数学分支:** foundations
- **定义陈述:** 1
- **理论陈述:** 5
- **公式:** 9
- **概念标记:** 8
- **显式引用:** 0

## 严谨定义与定义性陈述

### D1. determined

- **英文术语:** determined
- **证据位置:** PDF p.653-654; confidence `medium`

**中文结构化表述：** “determined”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> We say that the set A is determined if the game associated with A is determined.


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. mathematical-expression · PDF p.653 · `medium`

$$
[0, 1]
$$

- **原始转写:** `[0, 1]`
- **英文上下文:** of [0, 1], consider the following infinite game associ-
- **转写说明:** fragment, residual prose, or long multi-line expression

### F2. mathematical-expression · PDF p.653 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
[0,^{1}
```

- **原始转写:** `[0,1`
- **英文上下文:** For example, if A is the interval [0,1
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F3. equation-or-identity · PDF p.653 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
A = [0,^{1}
```

- **原始转写:** `A = [0,1`
- **英文上下文:** 2], then a winning strategy for player I is simply to start by play- 4), then player II wins the game by playing 1 in her first move. But for most
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F4. mathematical-expression · PDF p.653 · `high`

$$
f(n_{0}, n_{1},..., n_{2 k} )
$$

- **原始转写:** `f(n0, n1,..., n2k)`
- **英文上下文:** f(n0, n1,..., n2k) in her kth turn, whatever moves are
- **转写说明:** clean mathematical typography

### F5. equation-or-identity · PDF p.654 · `high`

$$
a = \langle n_{0}, n_{2}, n_{4},... \rangle
$$

- **原始转写:** `a = ⟨n0, n2, n4,... ⟩`
- **英文上下文:** so that the sequence a = ⟨n0, n2, n4,... ⟩represents
- **转写说明:** clean mathematical typography

### F6. mathematical-expression · PDF p.654 · `high`

$$
A \subset \mathbb{R}^{2}
$$

- **原始转写:** `A ⊂R2`
- **英文上下文:** definability, consider projecting a subset A ⊂R2down
- **转写说明:** clean mathematical typography

### F7. mathematical-expression · PDF p.654 · `high`

$$
(x, y) \in A
$$

- **原始转写:** `(x, y) ∈A`
- **英文上下文:** that there exists y with (x, y) ∈A. Thus, projection
- **转写说明:** clean mathematical typography

### F8. inequality · PDF p.654 · `high`

$$
\varepsilon > 0, A
$$

- **原始转写:** `ε > 0, A`
- **英文上下文:** at most ε. And since this works for all ε > 0, A must
- **转写说明:** clean mathematical typography

### F9. mathematical-expression · PDF p.654 · `medium`

$$
C[0, 1]
$$

- **原始转写:** `C[0, 1]`
- **英文上下文:** in the space C[0, 1] of continuous real-valued functions
- **转写说明:** fragment, residual prose, or long multi-line expression


## 定理、命题与理论陈述

### T1. 理论陈述 · PDF p.653-654 · `medium`

**中文导读：** 这是“Determinacy”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> It turns out that the determinacy of the games associated with certain classes of sets of reals implies that all sets in the class have properties similar to those of the Borel sets.

### T2. 公理 · PDF p.653-654 · `high`

**中文导读：** 这是“Determinacy”条目中的公理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> For example, the axiom of determinacy (AD), which asserts that all sets of reals are determined, implies that every set of reals is Lebesgue measurable, has the property of Baire (i.e., differs from an open set by a set of first category), and has the perfect set property (i.e., contains a perfect set if it is uncountable).

### T3. 理论陈述 · PDF p.653-654 · `medium`

**中文导读：** 这是“Determinacy”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> It can be shown that if every measurable subset of A is null, then player I cannot have a winning strategy.

### T4. 理论陈述 · PDF p.653-654 · `medium`

**中文导读：** 这是“Determinacy”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Indeed, Donald Martin proved in 1975 that ZFC implies that every Borel set is determined.

### T5. 理论陈述 · PDF p.653-654 · `medium`

**中文导读：** 这是“Determinacy”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> The intimate connection between large cardinals and the determinacy of simple sets of reals was first made explicit by Leo Harrington, who showed that the determinacy of all analytic sets is in fact equivalent to a large-cardinal principle slightly weaker than the existence of a measurable cardinal.


## 数学概念清单

- **determined — determined** · PDF p.653
- **strategy — strategy** · PDF p.653
- **winning — winning** · PDF p.653
- **决定性公理 — axiom of determinacy** · PDF p.654
- **descriptive 集合论 — descriptive set theory** · PDF p.654
- **射影 — projective** · PDF p.654
- **covering game — covering game** · PDF p.654
- **Polish 空间 — Polish space** · PDF p.654

## 展开的原书交叉引用

本条目没有检测到显式方括号交叉引用。

## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
