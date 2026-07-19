---
id: section-field-set-theory-4-1-undecidable-statements-9e98191
lang: cn
name: 不可判定命题
name_other: Undecidable Statements
name_cn: 不可判定命题
name_en: Undecidable Statements
kind: section
kind_label: 原文章节
branch: foundations
branch_name: 基础、逻辑与集合
summary: 本节围绕“不可判定命题”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“集合论”以及基础、逻辑与集合知识体系中的位置。
summary_cn: 本节围绕“不可判定命题”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“集合论”以及基础、逻辑与集合知识体系中的位置。
summary_en: Within “Set Theory,” this section develops the topic's definitions, questions, examples, and conceptual relationships
  for “Undecidable Statements.” It is indexed as part of Foundations, Logic & Set Theory and connected to the source hierarchy
  and every explicit cross-reference detected in the book.
intuition: ''
objects:
- undecidable
- 完备性
- orem
- relative consistency
key_ideas: []
questions:
- 哪些命题能够被证明？
- 公理之间是否相容或独立？
- 无限对象应如何组织？
section: IV.22 §4.1
book_page: 622
book_page_end: 623
pdf_page: 645
pdf_page_end: 646
author: Joan Bagaria
status: null
status_cn: null
status_en: null
level: 4
value: 1.9200000000000002
color: '#a78bfa'
keywords:
- 不可判定命题
- Undecidable Statements
- IV.22 §4.1
- 集合论
- Set Theory
- undecidable
- 完备性
- orem
- relative consistency
source_synopsis_en: ''
outline: []
parent: section-field-set-theory-4-set-theory-and-the-foundation-of-mathematics-bd4a522
parent_article: field-set-theory
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: 7eeeed0ff2adf4006a128d9ef75ba5d24e38d1069bc61177064ad9bca2225a56
source_character_count: 4033
content_path: cn/foundations/section-field-set-theory-4-1-undecidable-statements-9e98191.md
relations:
- target: section-field-set-theory-4-set-theory-and-the-foundation-of-mathematics-bd4a522
  type: belongs_to
  label: 归属
  note: “不可判定命题”是“集合论与数学基础”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: result-godel
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“不可判定命题”显式引用“哥德尔不完备定理（V.15）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 646
  count: 1
  evidence_en:
  - 1931 gödel [VI.92] proved in his famous incompleteness theorems [V.15] that this is not the case. The first incompleteness
    theorem says that in every axiomatic
math_content_version: 0.5.0
source_catalog_id: section-field-set-theory-4-1-undecidable-statements-9e98191
definition_count: 3
theory_statement_count: 5
formula_count: 2
concept_marker_count: 4
expanded_reference_count: 1
formula_confidence:
  medium: 1
  high: 1
---

# 不可判定命题

> English: **Undecidable Statements**

## 概览

本节围绕“不可判定命题”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“集合论”以及基础、逻辑与集合知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**基础、逻辑与集合**
- 原书位置：**IV.22 §4.1**
- 书中页码：**622**
- PDF 页码：**645**
- 作者：**Joan Bagaria**
- 所属文章：**集合论** / Set Theory

## 核心问题

- 哪些命题能够被证明？
- 公理之间是否相容或独立？
- 无限对象应如何组织？

## 直接联系

- **归属** → **集合论与数学基础**：“不可判定命题”是“集合论与数学基础”之下的原文章节节点。
- **书内交叉引用** → **哥德尔不完备定理**：原书在“不可判定命题”中显式指向“哥德尔不完备定理”（聚合 1 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# Undecidable Statements：完整数学理论卡

> English: **Undecidable Statements**

## 来源与覆盖

- **原书位置:** IV.22 §4.1
- **数学分支:** foundations
- **定义陈述:** 3
- **理论陈述:** 5
- **公式:** 2
- **概念标记:** 4
- **显式引用:** 1

## 严谨定义与定义性陈述

### D1. Definition 1

- **英文术语:** Definition 1
- **证据位置:** PDF p.645-646; confidence `medium`

**中文结构化表述：** “”的严格含义由下列英文陈述给出。

**原文严谨表述：**

> In mathematics the truth of a mathematical statement ϕ is established by means of a proof from basic IV.22.

### D2. undecidable

- **英文术语:** undecidable
- **证据位置:** PDF p.645-646; confidence `medium`

**中文结构化表述：** “undecidable”的严格含义由下列英文陈述给出。

**原文严谨表述：**

> Since ZFC embodies all standard mathematical methods, the fact that a given mathematical statement ϕ is undecidable in ZFC means that the truth or falsity of ϕ cannot be established by means of usual mathematical practice.

### D3. orem

- **英文术语:** orem
- **证据位置:** PDF p.645-646; confidence `medium`

**中文结构化表述：** orem 的充要条件为：it has a model。

**原文严谨表述：**

> This is because another theorem of Gödel, called the completeness theorem for first-order logic, asserts that ZFC is consistent if and only if it has a model.


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. equation-or-identity · PDF p.646 · `medium`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
0 = 1 is not provable in ZFC.
```

- **原始转写:** `0 = 1 is not provable in ZFC.`
- **英文上下文:** translation into the language of set theory of: so is ZFC plus the negation of ϕ. That is, one assumes that there is a model M of ZFC and proves the existence of two models of ZFC: one where ϕ holds, and
- **转写说明:** fragment, residual prose, or long multi-line expression

### F2. equation-or-identity · PDF p.646 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
= \aleph _{1}^{\aleph 0}
```

- **原始转写:** `ℵ0= ℵ1`
- **英文上下文:** lently, that 2ℵ0= ℵ1, the version of the statement that
- **转写说明:** clean mathematical typography


## 定理、命题与理论陈述

### T1. 定理 · PDF p.645-646 · `high`

**中文导读：** 这是“Undecidable Statements”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> The first incompleteness theorem says that in every axiomatic formal system that is consistent and rich enough to develop basic arithmetic there are undecidable statements: that is, statements such that neither they nor their negations are provable in the system.

### T2. 理论陈述 · PDF p.645-646 · `medium`

**中文导读：** 这是“Undecidable Statements”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> This statement asserts that the sequence of symbols 0 = 1 is not the last step of any formal proof from ZFC.

### T3. 定理 · PDF p.645-646 · `high`

**中文导读：** 这是“Undecidable Statements”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Gödel’s second incompleteness theorem says that in any consistent axiomatic formal system that is rich enough to develop basic arithmetic, the arithmetical statement that asserts the consistency of the system cannot be proved.

### T4. 定理 · PDF p.645-646 · `high`

**中文导读：** 这是“Undecidable Statements”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Unfortunately, a consequence of Gödel’s second incompleteness theorem is that it is not possible to prove in ZFC the existence of a model of ZFC.

### T5. 定理 · PDF p.645-646 · `high`

**中文导读：** 这是“Undecidable Statements”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> This is because another theorem of Gödel, called the completeness theorem for first-order logic, asserts that ZFC is consistent if and only if it has a model.


## 数学概念清单

- **undecidable — undecidable** · PDF p.646
- **完备性 — completeness the-** · PDF p.646
- **orem — orem** · PDF p.646
- **relative consistency — relative consistency** · PDF p.646

## 展开的原书交叉引用

### R1. 哥德尔不完备定理 (V.15)

- **对应英文:** Gödel’s Theorem
- **图谱节点:** `result-godel`
- **出现次数:** 1
- **证据 PDF 页:** 646
> 原文在 PDF 第 646 页显式引用“哥德尔不完备定理（V.15）”。


## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
