---
id: section-core-axiom-2-3-relations-a58f68b
lang: cn
name: 关系
name_other: Relations
name_cn: 关系
name_en: Relations
kind: section
kind_label: 原文章节
branch: foundations
branch_name: 基础、逻辑与集合
summary: 本节围绕“关系”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“数学的语言与语法”以及基础、逻辑与集合知识体系中的位置。
summary_cn: 本节围绕“关系”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“数学的语言与语法”以及基础、逻辑与集合知识体系中的位置。
summary_en: Within “The Language and Grammar of Mathematics,” this section develops the topic's definitions, questions, examples,
  and conceptual relationships for “Relations.” It is indexed as part of Foundations, Logic & Set Theory and connected to
  the source hierarchy and every explicit cross-reference detected in the book.
intuition: ''
objects:
- 关系
- equiva
- lence 关系
- similar
- con
- gruent
- 等价性 classes
- reflexive
- symmetric
- transitive
key_ideas: []
questions:
- 哪些命题能够被证明？
- 公理之间是否相容或独立？
- 无限对象应如何组织？
section: I.2 §2.3
book_page: 11
book_page_end: 12
pdf_page: 34
pdf_page_end: 35
author: null
status: null
status_cn: null
status_en: null
level: 4
value: 1.9200000000000002
color: '#a78bfa'
keywords:
- 关系
- Relations
- I.2 §2.3
- 数学的语言与语法
- The Language and Grammar of Mathematics
- equiva
- lence 关系
- similar
- con
- gruent
- 等价性 classes
- reflexive
- symmetric
- transitive
source_synopsis_en: ''
outline: []
parent: section-core-axiom-2-four-basic-concepts-a2bb7b7
parent_article: overview-language-grammar
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: 74f292dc433a2d21b4257c6c8fe9e7a5745c7c2917d48558a3452eb2ff5ee90a
source_character_count: 4418
content_path: cn/foundations/section-core-axiom-2-3-relations-a58f68b.md
relations:
- target: section-core-axiom-2-four-basic-concepts-a2bb7b7
  type: belongs_to
  label: 归属
  note: “关系”是“四个基本概念”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: core-equivalence
  type: explains
  label: 解释
  note: 原文章节“关系”直接解释或展开知识节点“等价关系”。
  directed: true
  weight: 0.78
  hidden: false
  layer: source-alignment
- target: core-relation
  type: explains
  label: 解释
  note: 原文章节“关系”直接解释或展开知识节点“关系”。
  directed: true
  weight: 0.78
  hidden: false
  layer: source-alignment
- target: concept-modular-forms
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“关系”显式引用“模形式（III.59）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 35
  count: 1
  evidence_en:
  - equivalence relation. Second, when doing arithmetic modulo m [III.59], one does not wish to distinguish between two whole
    numbers that differ by a multiple
- target: section-article-i-3-some-fundamental-mathematical-definitions-3-3-quotients-95f999b
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“关系”显式引用“Quotients（I.3 §3.3）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 35
  count: 1
  evidence_en:
  - One of the main uses of equivalence relations is to make precise the notion of quotient [I.3 §3.3] constructions.
math_content_version: 0.5.0
source_catalog_id: section-core-axiom-2-3-relations-a58f68b
definition_count: 7
theory_statement_count: 0
formula_count: 1
concept_marker_count: 10
expanded_reference_count: 2
formula_confidence:
  low: 1
---

# 关系

> English: **Relations**

## 概览

本节围绕“关系”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“数学的语言与语法”以及基础、逻辑与集合知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**基础、逻辑与集合**
- 原书位置：**I.2 §2.3**
- 书中页码：**11**
- PDF 页码：**34**
- 所属文章：**数学的语言与语法** / The Language and Grammar of Mathematics

## 核心问题

- 哪些命题能够被证明？
- 公理之间是否相容或独立？
- 无限对象应如何组织？

## 直接联系

- **归属** → **四个基本概念**：“关系”是“四个基本概念”之下的原文章节节点。
- **解释** → **等价关系**：原文章节“关系”直接解释或展开知识节点“等价关系”。
- **解释** → **关系**：原文章节“关系”直接解释或展开知识节点“关系”。
- **书内交叉引用** → **模形式**：原书在“关系”中显式指向“模形式”（聚合 1 次）。
- **书内交叉引用** → **商**：原书在“关系”中显式指向“商”（聚合 1 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# Relations：完整数学理论卡

> English: **Relations**

## 来源与覆盖

- **原书位置:** I.2 §2.3
- **数学分支:** foundations
- **定义陈述:** 7
- **理论陈述:** 0
- **公式:** 1
- **概念标记:** 10
- **显式引用:** 2

## 严谨定义与定义性陈述

### D1. similar

- **英文术语:** similar
- **证据位置:** PDF p.34-35; confidence `medium`

**中文结构化表述：** “similar”采用英文陈述中给出的记号。

**原文严谨表述：**

> So there is no symbol for “less than”: instead, it is combined with the previous word “is” to make the phrase “is less than,” which is Figure 1 Similar shapes. denoted by the symbol “ <.” The grammatical rules for this symbol are once again simple.

### D2. 关系

- **英文术语:** relation
- **证据位置:** PDF p.34-35; confidence `high`

**中文结构化表述：** 原文将该对象命名为“关系”；严格条件见英文陈述。

**原文严谨表述：**

> A mathematical “object” that behaves like this is called a relation, though it might be more accurate to call it a potential relationship.

### D3. 关系

- **英文术语:** relation
- **证据位置:** PDF p.34-35; confidence `medium`

**中文结构化表述：** “关系”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> Two shapes are said to be similar if one can be transformed into the other by a combination of reflections, rotations, translations, and enlargements (see figure 1); the relation “is similar to” is an equivalence relation.

### D4. 等价性 classes

- **英文术语:** equivalence classes
- **证据位置:** PDF p.34-35; confidence `medium`

**中文结构化表述：** “等价性 classes”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> The answer is that they both take a set (in the first case the set of all geometrical shapes, and in the second the set of all whole numbers) and split it into parts, called equivalence classes, where each part consists of objects that one wishes to regard as essentially the same.

### D5. 关系

- **英文术语:** relation
- **证据位置:** PDF p.34-35; confidence `high`

**中文结构化表述：** “关系”的严格含义由下列英文陈述给出。

**原文严谨表述：**

> An alternative definition of what it means for a relation ∼, defined on a set A, to be an equivalence relation is that it has the following three properties.

### D6. reflexive

- **英文术语:** reflexive
- **证据位置:** PDF p.34-35; confidence `medium`

**中文结构化表述：** “reflexive”的严格含义由下列英文陈述给出。

**原文严谨表述：**

> First, it is reflexive, which means that x ∼ x for every x in A.

### D7. symmetric

- **英文术语:** symmetric
- **证据位置:** PDF p.34-35; confidence `medium`

**中文结构化表述：** “symmetric”的严格含义由下列英文陈述给出。

**原文严谨表述：**

> Second, it is symmetric, which means that if x and y are elements of A and x ∼ y, then it must also be the case that y ∼ x.


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. definition · PDF p.35 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
{. . . , -16, -9, -2, 5, 12, 19, . . . }).
```

- **原始转写:** `{..., -16, -9, -2, 5, 12, 19,...}).`
- **英文上下文:** that leave a given remainder when you divide by m (for example, if m = 7 then one of the equivalence classes An alternative definition of what it means for a relation ∼, defined on a set A, to be an equivalence relation
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters


## 定理、命题与理论陈述

本条目未检测到显式定理性陈述。

## 数学概念清单

- **关系 — relation** · PDF p.35
- **equiva — equiva-** · PDF p.35
- **lence 关系 — lence relations** · PDF p.35
- **similar — similar** · PDF p.35
- **con — con-** · PDF p.35
- **gruent — gruent** · PDF p.35
- **等价性 classes — equivalence classes** · PDF p.35
- **reflexive — reflexive** · PDF p.35
- **symmetric — symmetric** · PDF p.35
- **transitive — transitive** · PDF p.35

## 展开的原书交叉引用

### R1. Quotients (I.3 §3.3)

- **对应英文:** Quotients
- **图谱节点:** `section-article-i-3-some-fundamental-mathematical-definitions-3-3-quotients-95f999b`
- **出现次数:** 1
- **证据 PDF 页:** 35
> 原文在 PDF 第 35 页显式引用“Quotients（I.3 §3.3）”。

### R2. 模形式 (III.59)

- **对应英文:** Modular Forms
- **图谱节点:** `concept-modular-forms`
- **出现次数:** 1
- **证据 PDF 页:** 35
> 原文在 PDF 第 35 页显式引用“模形式（III.59）”。


## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
