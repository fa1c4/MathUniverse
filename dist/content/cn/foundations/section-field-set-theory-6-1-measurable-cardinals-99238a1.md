---
id: section-field-set-theory-6-1-measurable-cardinals-99238a1
lang: cn
name: 可测基数
name_other: Measurable Cardinals
name_cn: 可测基数
name_en: Measurable Cardinals
kind: section
kind_label: 原文章节
branch: foundations
branch_name: 基础、逻辑与集合
summary: 本节围绕“可测基数”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“集合论”以及基础、逻辑与集合知识体系中的位置。
summary_cn: 本节围绕“可测基数”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“集合论”以及基础、逻辑与集合知识体系中的位置。
summary_en: Within “Set Theory,” this section develops the topic's definitions, questions, examples, and conceptual relationships
  for “Measurable Cardinals.” It is indexed as part of Foundations, Logic & Set Theory and connected to the source hierarchy
  and every explicit cross-reference detected in the book.
intuition: ''
objects:
- 'null'
- measure zero
- Lebesgue measurable
- measure
- countably additive
- 射影集合
- 解析集合
- coan
- alytic
- measure 问题
- any
- measurable
- inner 模型纲领
- consistency strength
- lower 约束
- upper 约束
- descrip
- tive 集合论
- 决定性
- regular
key_ideas: []
questions:
- 哪些命题能够被证明？
- 公理之间是否相容或独立？
- 无限对象应如何组织？
section: IV.22 §6.1
book_page: 628
book_page_end: 629
pdf_page: 651
pdf_page_end: 652
author: Joan Bagaria
status: null
status_cn: null
status_en: null
level: 4
value: 1.9200000000000002
color: '#a78bfa'
keywords:
- 可测基数
- Measurable Cardinals
- IV.22 §6.1
- 集合论
- Set Theory
- 'null'
- measure zero
- Lebesgue measurable
- measure
- countably additive
- 射影集合
- 解析集合
- coan
- alytic
- measure 问题
- any
- measurable
- inner 模型纲领
- consistency strength
- lower 约束
- upper 约束
- descrip
- tive 集合论
- 决定性
- regular
source_synopsis_en: ''
outline: []
parent: section-field-set-theory-6-large-cardinals-d113314
parent_article: field-set-theory
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: 76f53c8afc01047d9e2591fd1f7b8907548b0a37623b840df40edea645b2aa20
source_character_count: 8623
content_path: cn/foundations/section-field-set-theory-6-1-measurable-cardinals-99238a1.md
relations:
- target: section-field-set-theory-6-large-cardinals-d113314
  type: belongs_to
  label: 归属
  note: “可测基数”是“大基数”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: concept-measures
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“可测基数”显式引用“测度（III.55）”，聚合 2 次。
  directed: true
  weight: 0.48
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 651
  count: 2
  evidence_en:
  - Measurable Cardinals A set A of real numbers is a borel set [III.55] if it can be obtained in countably many steps starting
    from the
  - the measure of an interval is its length. (See measures [III.55] for a fuller discussion of these concepts.) One can prove
    in ZFC that there exist non-Lebesgue-
math_content_version: 0.5.0
source_catalog_id: section-field-set-theory-6-1-measurable-cardinals-99238a1
definition_count: 2
theory_statement_count: 6
formula_count: 9
concept_marker_count: 20
expanded_reference_count: 1
formula_confidence:
  medium: 5
  high: 4
---

# 可测基数

> English: **Measurable Cardinals**

## 概览

本节围绕“可测基数”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“集合论”以及基础、逻辑与集合知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**基础、逻辑与集合**
- 原书位置：**IV.22 §6.1**
- 书中页码：**628**
- PDF 页码：**651**
- 作者：**Joan Bagaria**
- 所属文章：**集合论** / Set Theory

## 核心问题

- 哪些命题能够被证明？
- 公理之间是否相容或独立？
- 无限对象应如何组织？

## 直接联系

- **归属** → **大基数**：“可测基数”是“大基数”之下的原文章节节点。
- **书内交叉引用** → **测度**：原书在“可测基数”中显式指向“测度”（聚合 2 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# Measurable Cardinals：完整数学理论卡

> English: **Measurable Cardinals**

## 来源与覆盖

- **原书位置:** IV.22 §6.1
- **数学分支:** foundations
- **定义陈述:** 2
- **理论陈述:** 6
- **公式:** 9
- **概念标记:** 20
- **显式引用:** 1

## 严谨定义与定义性陈述

### D1. measurable

- **英文术语:** measurable
- **证据位置:** PDF p.651-652; confidence `high`

**中文结构化表述：** 原文将该对象命名为“measurable”；严格条件见英文陈述。

**原文严谨表述：**

> Such a cardinal is called measurable.

### D2. inner 模型纲领

- **英文术语:** inner model program
- **证据位置:** PDF p.651-652; confidence `medium`

**中文结构化表述：** “inner 模型纲领”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> This work is known as the inner model program.


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. mathematical-expression · PDF p.651 · `medium`

$$
B \subseteq [-1, 2].
$$

- **原始转写:** `B ⊆[-1, 2].`
- **英文上下文:** Branches of Mathematics have infinite measure, and this is impossible because Since measurable sets are closed under taking complements and countable unions, all Borel sets are mea-
- **转写说明:** fragment, residual prose, or long multi-line expression

### F2. inequality · PDF p.651 · `high`

$$
|_{n}I_{n}| < \varepsilon
$$

- **原始转写:** `n|In| < ε`
- **英文上下文:** n|In| < ε. It is Lebesgue measurable if it is almost
- **转写说明:** clean mathematical typography

### F3. mathematical-expression · PDF p.651 · `high`

$$
\mu (A) \in [0, \infty ]
$$

- **原始转写:** `μ(A) ∈[0, ∞]`
- **英文上下文:** ber μ(A) ∈[0, ∞], its measure, that is invariant under
- **转写说明:** clean mathematical typography

### F4. definition · PDF p.651 · `medium`

$$
[0, 1]
$$

- **原始转写:** `[0, 1]`
- **英文上下文:** Define two elements of the closed interval [0, 1] to be
- **转写说明:** fragment, residual prose, or long multi-line expression

### F5. equation-or-identity · PDF p.651 · `high`

$$
A_{p} = {x + p : x \in A}
$$

- **原始转写:** `Ap = {x + p : x ∈A}`
- **英文上下文:** p the set Ap = {x + p : x ∈A}. Any two of these sets
- **转写说明:** clean mathematical typography

### F6. mathematical-expression · PDF p.651 · `medium`

$$
[-1, 1]. A
$$

- **原始转写:** `[-1, 1]. A`
- **英文上下文:** interval [-1, 1]. A cannot have measure zero, for then
- **转写说明:** fragment, residual prose, or long multi-line expression

### F7. mathematical-expression · PDF p.651 · `medium`

$$
{0, 1}
$$

- **原始转写:** `{0, 1}`
- **英文上下文:** dinal κ with a (nontrivial) {0, 1}-valued κ-additive mea-
- **转写说明:** fragment, residual prose, or long multi-line expression

### F8. mathematical-expression · PDF p.651 · `medium`

$$
[0, 1] \subseteq B
$$

- **原始转写:** `[0, 1] ⊆B`
- **英文上下文:** sible because [0, 1] ⊆B. On the other hand, A can-
- **转写说明:** fragment, residual prose, or long multi-line expression

### F9. inequality · PDF p.652 · `high`

$$
F(\kappa ) \le F(\lambda )
$$

- **原始转写:** `F(κ) ⩽F(λ)`
- **英文上下文:** lar cardinals such that κ ⩽λ implies F(κ) ⩽F(λ)
- **转写说明:** clean mathematical typography


## 定理、命题与理论陈述

### T1. 理论陈述 · PDF p.651-652 · `medium`

**中文导读：** 这是“Measurable Cardinals”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> In fact, the proof shows that there cannot be any countably additive translation-invariant measure that extends Lebesgue measure and measures all sets of reals.

### T2. 理论陈述 · PDF p.651-652 · `medium`

**中文导读：** 这是“Measurable Cardinals”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> In fact, Ulam proved in 1930 that a positive solution to the measure problem implies that the cardinality of R is extremely large: it is greater than or equal to the least uncountable regular cardinal that is a limit of smaller cardinals.

### T3. 公理 · PDF p.651-652 · `high`

**中文导读：** 这是“Measurable Cardinals”条目中的公理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> It follows that the existence of a measurable cardinal cannot be proved in ZFC, even if one adds the axiom that inaccessible, or weakly compact, cardinals exist (unless, of course, ZFC plus the existence of such cardinals is inconsistent).

### T4. 公理 · PDF p.651-652 · `high`

**中文导读：** 这是“Measurable Cardinals”条目中的公理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> So, while the axiom that asserts the existence of a measurable cardinal cannot settle the size of the continuum, it has a profound effect on its structure.

### T5. 公理 · PDF p.651-652 · `medium`

**中文导读：** 这是“Measurable Cardinals”条目中的公理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> That is, there are largecardinal axioms A 1 and A 2 such that the consistency of ZFC plus ϕ implies that of ZFC plus A 1 and is implied by the consistency of ZFC plus A 2.

### T6. 定理 · PDF p.651-652 · `high`

**中文导读：** 这是“Measurable Cardinals”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Indeed, if the lower bound for a sentence ϕ is greater than the upper bound for another sentence ψ, then we can conclude, via Gödel’s incompleteness theorem, that ψ does not imply ϕ.


## 数学概念清单

- **null — null** · PDF p.651
- **measure zero — measure zero** · PDF p.651
- **Lebesgue measurable — Lebesgue measurable** · PDF p.651
- **measure — measure** · PDF p.651
- **countably additive — countably additive** · PDF p.651
- **射影集合 — projective sets** · PDF p.651
- **解析集合 — analytic sets** · PDF p.651
- **coan — coan-** · PDF p.651
- **alytic — alytic** · PDF p.651
- **measure 问题 — the measure problem** · PDF p.651
- **any — any** · PDF p.651
- **measurable — measurable** · PDF p.651
- **inner 模型纲领 — inner model program** · PDF p.652
- **consistency strength — consistency strength** · PDF p.652
- **lower 约束 — lower bound** · PDF p.652
- **upper 约束 — upper bound** · PDF p.652
- **descrip — descrip-** · PDF p.652
- **tive 集合论 — tive set theory** · PDF p.652
- **决定性 — determinacy** · PDF p.652
- **regular — regular** · PDF p.652

## 展开的原书交叉引用

### R1. 测度 (III.55)

- **对应英文:** Measures
- **图谱节点:** `concept-measures`
- **出现次数:** 2
- **证据 PDF 页:** 651
> 原文在 PDF 第 651 页显式引用“测度（III.55）”。


## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
