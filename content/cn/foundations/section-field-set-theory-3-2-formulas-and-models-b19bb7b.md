---
id: section-field-set-theory-3-2-formulas-and-models-b19bb7b
lang: cn
name: 公式与模型
name_other: Formulas and Models
name_cn: 公式与模型
name_en: Formulas and Models
kind: section
kind_label: 原文章节
branch: foundations
branch_name: 基础、逻辑与集合
summary: 本节围绕“公式与模型”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“集合论”以及基础、逻辑与集合知识体系中的位置。
summary_cn: 本节围绕“公式与模型”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“集合论”以及基础、逻辑与集合知识体系中的位置。
summary_en: Within “Set Theory,” this section develops the topic's definitions, questions, examples, and conceptual relationships
  for “Formulas and Models.” It is indexed as part of Foundations, Logic & Set Theory and connected to the source hierarchy
  and every explicit cross-reference detected in the book.
intuition: ''
objects:
- parameters
- definable parameters
- in
key_ideas: []
questions:
- 哪些命题能够被证明？
- 公理之间是否相容或独立？
- 无限对象应如何组织？
section: IV.22 §3.2
book_page: 621
book_page_end: 622
pdf_page: 644
pdf_page_end: 645
author: Joan Bagaria
status: null
status_cn: null
status_en: null
level: 4
value: 1.9200000000000002
color: '#a78bfa'
keywords:
- 公式与模型
- Formulas and Models
- IV.22 §3.2
- 集合论
- Set Theory
- parameters
- definable parameters
- in
source_synopsis_en: ''
outline: []
parent: section-field-set-theory-3-the-universe-of-all-sets-5098705
parent_article: field-set-theory
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: 0360df9b044183fb993657189a680e1dcc64eabc0d8a360760c677e0d7840bf7
source_character_count: 5630
content_path: cn/foundations/section-field-set-theory-3-2-formulas-and-models-b19bb7b.md
relations:
- target: section-field-set-theory-3-the-universe-of-all-sets-5098705
  type: belongs_to
  label: 归属
  note: “公式与模型”是“所有集合的宇宙”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: section-field-logic-model-theory-1-languages-and-theories-60f0731
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“公式与模型”显式引用“Languages and Theories（IV.23 §1）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 644
  count: 1
  evidence_en:
  - of formal languages, see logic and model theory [IV.23 §1].) Conversely, any formula of the formal language can
math_content_version: 0.5.0
source_catalog_id: section-field-set-theory-3-2-formulas-and-models-b19bb7b
definition_count: 4
theory_statement_count: 16
formula_count: 3
concept_marker_count: 3
expanded_reference_count: 1
formula_confidence:
  high: 3
---

# 公式与模型

> English: **Formulas and Models**

## 概览

本节围绕“公式与模型”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“集合论”以及基础、逻辑与集合知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**基础、逻辑与集合**
- 原书位置：**IV.22 §3.2**
- 书中页码：**621**
- PDF 页码：**644**
- 作者：**Joan Bagaria**
- 所属文章：**集合论** / Set Theory

## 核心问题

- 哪些命题能够被证明？
- 公理之间是否相容或独立？
- 无限对象应如何组织？

## 直接联系

- **归属** → **所有集合的宇宙**：“公式与模型”是“所有集合的宇宙”之下的原文章节节点。
- **书内交叉引用** → **语言与理论**：原书在“公式与模型”中显式指向“语言与理论”（聚合 1 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# Formulas and Models：完整数学理论卡

> English: **Formulas and Models**

## 来源与覆盖

- **原书位置:** IV.22 §3.2
- **数学分支:** foundations
- **定义陈述:** 4
- **理论陈述:** 16
- **公式:** 3
- **概念标记:** 3
- **显式引用:** 1

## 严谨定义与定义性陈述

### D1. Definition 1

- **英文术语:** Definition 1
- **证据位置:** PDF p.644-645; confidence `medium`

**中文结构化表述：** “”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> The symbols of first-order logic are variables such as x, y, z,...; the quantifiers “ ∀ ” (for all) and “ ∃ ” (there exists); the logical connectives “ ¬ ” (not), “ ∧ ” (and), “ ∨ ” (or), “ → ” (if …, then …), and “ ↔ ” (if and only if); the equality symbol “ = ”; and parentheses.

### D2. Definition 2

- **英文术语:** Definition 2
- **证据位置:** PDF p.644-645; confidence `medium`

**中文结构化表述：** 的充要条件为：it belongs to y (i.e., if x and y have the same elements), then x and y are equal。

**原文严谨表述：**

> This reads as: for every set x and every set y, if every set z belongs to x if and only if it belongs to y (i.e., if x and y have the same elements), then x and y are equal.

### D3. in

- **英文术语:** in
- **证据位置:** PDF p.644-645; confidence `medium`

**中文结构化表述：** “in”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> Usually, by “true” we mean “true in the universe V of all sets,” but it also makes sense to ask about the truth or falsity of a formula in any structure of the form ⟨ M, E ⟩, where E is a binary relation on M.

### D4. definable parameters

- **英文术语:** definable with parameters
- **证据位置:** PDF p.644-645; confidence `high`

**中文结构化表述：** “definable parameters”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> For example, the function-class that, for a fixed set b, takes each set a to the set a ∩ b is defined by the formula ∀ z(z ∈ y ↔ z ∈ x ∧ z ∈ b), which depends on the set b : we call b a parameter and we say that the function-class is definable with parameters.


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. equation-or-identity · PDF p.644 · `high`

$$
\forall x\forall y(\forall z(z \in x \leftrightarrow z \in y) \to x = y).
$$

- **原始转写:** `∀x∀y(∀z(z ∈x ↔z ∈y) →x = y).`
- **英文上下文:** axioms, to the well-ordering principle. Formulas and Models
- **转写说明:** clean mathematical typography

### F2. definition · PDF p.645 · `high`

$$
\forall z(z \in y \leftrightarrow z \in x \land z \in b)
$$

- **原始转写:** `∀z(z ∈y ↔z ∈x ∧z ∈b)`
- **英文上下文:** classes. For example, the function-class that, for a fixed set b, takes each set a to the set a ∩b is defined by the on the set b: we call b a parameter and we say that the function-class is definable with parameters. More
- **转写说明:** clean mathematical typography

### F3. equation-or-identity · PDF p.645 · `high`

$$
M = \langle M, E\rangle
$$

- **原始转写:** `M = ⟨M, E⟩`
- **英文上下文:** able model. More precisely, given any model M = ⟨M, E⟩
- **转写说明:** clean mathematical typography


## 定理、命题与理论陈述

### T1. 公理 · PDF p.644-645 · `high`

**中文导读：** 这是“Formulas and Models”条目中的公理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Here is how the axiom of extensionality is expressed in this language: ∀ x ∀ y(∀ z(z ∈ x ↔ z ∈ y) → x = y).

### T2. 公式性陈述 · PDF p.644-645 · `medium`

**中文导读：** 这是“Formulas and Models”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> It is an example of a formula in our language.

### T3. 公式性陈述 · PDF p.644-645 · `medium`

**中文导读：** 这是“Formulas and Models”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> (For another discussion of formal languages, see logic and model theory [IV.23 §1].) Conversely, any formula of the formal language can be interpreted as a sentence (in English) about sets, and it makes sense to ask whether the interpreted sentence is true or not.

### T4. 公式性陈述 · PDF p.644-645 · `medium`

**中文导读：** 这是“Formulas and Models”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Usually, by “true” we mean “true in the universe V of all sets,” but it also makes sense to ask about the truth or falsity of a formula in any structure of the form ⟨ M, E ⟩, where E is a binary relation on M.

### T5. 公理 · PDF p.644-645 · `high`

**中文导读：** 这是“Formulas and Models”条目中的公理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> For example, the formula ∀ x ∃ y x ∈ y is true in all models ⟨ M, E ⟩ of ZFC, while the formula ∃ x ∀ y y ∈ x is false (because of the axiom of regularity).

### T6. 公理 · PDF p.644-645 · `medium`

**中文导读：** 这是“Formulas and Models”条目中的公理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Any formula that can be deduced from the axioms of ZFC is true in all models of ZFC.

### T7. 公式性陈述 · PDF p.644-645 · `medium`

**中文导读：** 这是“Formulas and Models”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Once we have defined what a formula is, we are in a position to make many statements precise that would otherwise not be.

### T8. 公理 · PDF p.644-645 · `high`

**中文导读：** 这是“Formulas and Models”条目中的公理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> For example, the axiom of replacement involves the notion of a function-class.

### T9. 公式性陈述 · PDF p.644-645 · `medium`

**中文导读：** 这是“Formulas and Models”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> For example, the operation that takes each set a to the singleton {a} is definable, and this depends on the fact that the statement y = {x} can be expressed by the formula ∀ z(z ∈ y ↔ z = x).

### T10. 公式性陈述 · PDF p.644-645 · `medium`

**中文导读：** 这是“Formulas and Models”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> For example, the function-class that, for a fixed set b, takes each set a to the set a ∩ b is defined by the formula ∀ z(z ∈ y ↔ z ∈ x ∧ z ∈ b), which depends on the set b : we call b a parameter and we say that the function-class is definable with parameters.

### T11. 公式性陈述 · PDF p.644-645 · `medium`

**中文导读：** 这是“Formulas and Models”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> More generally, a function-class is a function on sets given by a formula.

### T12. 公理 · PDF p.644-645 · `high`

**中文导读：** 这是“Formulas and Models”条目中的公理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Since the axiom of replacement is a statement about all function-classes, it is not in fact a single axiom but rather an “axiom scheme,” consisting of one axiom for each function-class.

### T13. 定理 · PDF p.644-645 · `high`

**中文导读：** 这是“Formulas and Models”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> An important consequence of the fact that ZFC can be formalized in first-order logic is that it is subject to a remarkable theorem of Löwenheim and Skolem.

### T14. 定理 · PDF p.644-645 · `high`

**中文导读：** 这是“Formulas and Models”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> The Löwenheim-Skolem theorem is a general result about first-order formal languages; in the particular case of ZFC, it says that if ZFC has a model, then it has a countable model.

### T15. 定理 · PDF p.644-645 · `high`

**中文导读：** 这是“Formulas and Models”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Does the theorem not lead to a contradiction and therefore imply that there are no models of ZFC?

### T16. 定理 · PDF p.644-645 · `high`

**中文导读：** 这是“Formulas and Models”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Branches of Mathematics or even some set M, and therefore by the Löwenheim- Skolem theorem also some countable set M, which is a model of ZFC.


## 数学概念清单

- **parameters — parameters** · PDF p.645
- **definable parameters — definable with parameters** · PDF p.645
- **in — in** · PDF p.645

## 展开的原书交叉引用

### R1. Languages and Theories (IV.23 §1)

- **对应英文:** Languages and Theories
- **图谱节点:** `section-field-logic-model-theory-1-languages-and-theories-60f0731`
- **出现次数:** 1
- **证据 PDF 页:** 644
> 原文在 PDF 第 644 页显式引用“Languages and Theories（IV.23 §1）”。


## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
