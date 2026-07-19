---
id: section-field-geometric-group-theory-9-1-what-are-the-dehn-functions-c3d2de5
lang: cn
name: 什么是 Dehn 函数？
name_other: What Are the Dehn Functions?
name_cn: 什么是 Dehn 函数？
name_en: What Are the Dehn Functions?
kind: section
kind_label: 原文章节
branch: algebra
branch_name: 代数
summary: 本节围绕“什么是 Dehn 函数？”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“几何与组合群论”以及代数知识体系中的位置。
summary_cn: 本节围绕“什么是 Dehn 函数？”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“几何与组合群论”以及代数知识体系中的位置。
summary_en: Within “Geometric and Combinatorial Group Theory,” this section develops the topic's definitions, questions, examples,
  and conceptual relationships for “What Are the Dehn Functions?.” It is indexed as part of Algebra and connected to the source
  hierarchy and every explicit cross-reference detected in the book.
intuition: ''
objects:
- isoperimetric 谱
- 词语 hyperbolic 群
key_ideas: []
questions:
- 对象具有怎样的结构？
- 怎样分类对称性？
- 不同结构何时同构？
section: IV.10 §9.1
book_page: 446
book_page_end: 446
pdf_page: 469
pdf_page_end: 469
author: Martin R. Bridson
status: null
status_cn: null
status_en: null
level: 4
value: 1.9200000000000002
color: '#f472b6'
keywords:
- 什么是 Dehn 函数？
- What Are the Dehn Functions?
- IV.10 §9.1
- 几何与组合群论
- Geometric and Combinatorial Group Theory
- isoperimetric 谱
- 词语 hyperbolic 群
source_synopsis_en: ''
outline: []
parent: section-field-geometric-group-theory-9-the-geometry-of-the-word-problem-de6c046
parent_article: field-geometric-group-theory
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: 2388b3e08902e3f4ec65a1b40ad006355c6e2fc61afa81affe928234d815973a
source_character_count: 2132
content_path: cn/algebra/section-field-geometric-group-theory-9-1-what-are-the-dehn-functions-c3d2de5.md
relations:
- target: section-field-geometric-group-theory-9-the-geometry-of-the-word-problem-de6c046
  type: belongs_to
  label: 归属
  note: “什么是 Dehn 函数？”是“字问题的几何”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: section-field-computational-complexity-3-the-p-versus-np-question-013dc38
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“什么是 Dehn 函数？”显式引用“The P versus NP Question（IV.20 §3）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 469
  count: 1
  evidence_en:
  - 'lems in the famous “P versus NP” question: see computational complexity [IV.20 §3] for a description of this class.)'
math_content_version: 0.5.0
source_catalog_id: section-field-geometric-group-theory-9-1-what-are-the-dehn-functions-c3d2de5
definition_count: 2
theory_statement_count: 0
formula_count: 3
concept_marker_count: 2
expanded_reference_count: 1
formula_confidence:
  high: 2
  low: 1
---

# 什么是 Dehn 函数？

> English: **What Are the Dehn Functions?**

## 概览

本节围绕“什么是 Dehn 函数？”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“几何与组合群论”以及代数知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**代数**
- 原书位置：**IV.10 §9.1**
- 书中页码：**446**
- PDF 页码：**469**
- 作者：**Martin R. Bridson**
- 所属文章：**几何与组合群论** / Geometric and Combinatorial Group Theory

## 核心问题

- 对象具有怎样的结构？
- 怎样分类对称性？
- 不同结构何时同构？

## 直接联系

- **归属** → **字问题的几何**：“什么是 Dehn 函数？”是“字问题的几何”之下的原文章节节点。
- **书内交叉引用** → **P 与 NP 问题**：原书在“什么是 Dehn 函数？”中显式指向“P 与 NP 问题”（聚合 1 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# What Are the Dehn Functions?：完整数学理论卡

> English: **What Are the Dehn Functions?**

## 来源与覆盖

- **原书位置:** IV.10 §9.1
- **数学分支:** algebra
- **定义陈述:** 2
- **理论陈述:** 0
- **公式:** 3
- **概念标记:** 2
- **显式引用:** 1

## 严谨定义与定义性陈述

### D1. isoperimetric 谱

- **英文术语:** isoperimetric spectrum
- **证据位置:** PDF p.469; confidence `medium`

**中文结构化表述：** “isoperimetric 谱”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> The set of all such numbers, which can be shown to be countable, is known as the isoperimetric spectrum, denoted IP, and it is now largely understood.

### D2. Definition 2

- **英文术语:** Definition 2
- **证据位置:** PDF p.469; confidence `medium`

**中文结构化表述：** 的充要条件为：Γ is a subgroup of a finitely presented group with polynomial Dehn function。

**原文严谨表述：**

> A further result by the same authors and Ol’shanskii explains how fundamental Dehn functions are to understanding the complexity of arbitrary approaches to the word problem for finitely generated groups Γ : the word problem for Γ lies in NP if and only if Γ is a subgroup of a finitely presented group with polynomial Dehn function.


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. mathematical-expression · PDF p.469 · `high`

$$
\langle a, b | aba^{- 1} bab^{- 1} a^{- 1} b^{- 2} \rangle.
$$

- **原始转写:** `⟨a, b | aba-1bab-1a-1b-2⟩.`
- **英文上下文:** Branches of Mathematics exponential, for example that of If the word problem for Γ is unsolvable, then δΓ (n) will grow faster than any recursive function (indeed this
- **转写说明:** clean mathematical typography

### F2. mathematical-expression · PDF p.469 · `high`

$$
\delta _{Γ} (n)
$$

- **原始转写:** `δΓ (n)`
- **英文上下文:** If the word problem for Γ is unsolvable, then δΓ (n)
- **转写说明:** clean mathematical typography

### F3. mathematical-expression · PDF p.469 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
{1} \cup [2, \infty )
```

- **原始转写:** `{1} ∪[2, ∞)`
- **英文上下文:** son proved that the closure of IP is {1} ∪[2, ∞). The
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters


## 定理、命题与理论陈述

本条目未检测到显式定理性陈述。

## 数学概念清单

- **isoperimetric 谱 — isoperimetric spectrum** · PDF p.469
- **词语 hyperbolic 群 — word hyperbolic groups** · PDF p.469

## 展开的原书交叉引用

### R1. The P versus NP Question (IV.20 §3)

- **对应英文:** The P versus NP Question
- **图谱节点:** `section-field-computational-complexity-3-the-p-versus-np-question-013dc38`
- **出现次数:** 1
- **证据 PDF 页:** 469
> 原文在 PDF 第 469 页显式引用“The P versus NP Question（IV.20 §3）”。


## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
