---
id: concept-zf-axioms
lang: cn
name: 策梅洛–弗兰克尔公理
name_other: Zermelo–Fraenkel Axioms
name_cn: 策梅洛–弗兰克尔公理
name_en: Zermelo–Fraenkel Axioms
kind: concept
kind_label: 数学概念
branch: foundations
branch_name: 基础、逻辑与集合
summary: 现代集合论的标准公理系统；加上选择公理后记作 ZFC。
summary_cn: 现代集合论的标准公理系统；加上选择公理后记作 ZFC。
summary_en: Zermelo–Fraenkel Axioms is presented as a central concept associated with Foundations, Logic & Set Theory. The
  knowledge card records its mathematical role, motivating questions, representative structure, and links to neighboring topics.
intuition: ''
objects: []
key_ideas: []
questions:
- 哪些命题能够被证明？
- 公理之间是否相容或独立？
section: III.99
book_page: 314
book_page_end: 315
pdf_page: 337
pdf_page_end: 338
author: null
status: null
status_cn: null
status_en: null
level: 2
value: 3.2
color: '#a78bfa'
keywords:
- 策梅洛–弗兰克尔公理
- Zermelo–Fraenkel Axioms
- III.99
- 基础、逻辑与集合
- Foundations, Logic & Set Theory
source_synopsis_en: Zermelo–Fraenkel Axioms is presented as a central concept associated with Foundations, Logic & Set Theory.
  The knowledge card records its mathematical role, motivating questions, representative structure, and links to neighboring
  topics.
outline: []
parent: null
parent_article: null
content_status: deep-source-theory-card
translation_quality: curated
source_kind: null
source_sha256: e8b45415aa07e38524fd7bf7ee00e65446bf0580374ec9999a58f7e14bb073c1
source_character_count: null
content_path: cn/foundations/concept-zf-axioms.md
relations:
- target: branch-foundations
  type: belongs_to
  label: 归属
  note: 策梅洛–弗兰克尔公理在本图中主要归入基础、逻辑与集合。
  directed: true
  weight: 0.55
  hidden: true
  layer: curated
- target: concept-choice-axiom
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“策梅洛–弗兰克尔公理”显式引用“选择公理（III.1）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 337
  count: 1
  evidence_en:
  - By convention, the ZF axioms do not include the axiom of choice [III.1]; when one does include the axiom of choice, the
    axioms are usually called the “ZFC
- target: section-field-logic-model-theory-1-languages-and-theories-60f0731
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“策梅洛–弗兰克尔公理”显式引用“Languages and Theories（IV.23 §1）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 337
  count: 1
  evidence_en:
  - The ZF axioms are written in the language of firstorder logic [IV.23 §1]. So each axiom can mention variables (which are
    interpreted as ranging over all
- target: section-field-set-theory-3-1-the-axioms-of-zfc-6009b14
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“策梅洛–弗兰克尔公理”显式引用“The Axioms of ZFC（IV.22 §3.1）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 337
  count: 1
  evidence_en:
  - For a more detailed discussion of the ZF axioms see set theory [IV.22 §3.1].
math_content_version: 0.5.0
source_catalog_id: concept-zf-axioms
definition_count: 0
theory_statement_count: 5
formula_count: 1
concept_marker_count: 0
expanded_reference_count: 3
formula_confidence:
  high: 1
---

# 策梅洛–弗兰克尔公理

> English: **Zermelo–Fraenkel Axioms**

## 概览

现代集合论的标准公理系统；加上选择公理后记作 ZFC。

## 知识地图坐标

- 类型：**数学概念**
- 分支：**基础、逻辑与集合**
- 原书位置：**III.99**
- 书中页码：**314**
- PDF 页码：**337**

## 核心问题

- 哪些命题能够被证明？
- 公理之间是否相容或独立？

## 直接联系

- **归属** → **基础、逻辑与集合**：策梅洛–弗兰克尔公理在本图中主要归入基础、逻辑与集合。
- **书内交叉引用** → **选择公理**：原书在“策梅洛–弗兰克尔公理”中显式指向“选择公理”（聚合 1 次）。
- **书内交叉引用** → **语言与理论**：原书在“策梅洛–弗兰克尔公理”中显式指向“语言与理论”（聚合 1 次）。
- **书内交叉引用** → **ZFC 公理**：原书在“策梅洛–弗兰克尔公理”中显式指向“ZFC 公理”（聚合 1 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# 策梅洛-弗兰克尔公理：完整数学理论卡

> English: **The Zermelo-Fraenkel Axioms**

## 来源与覆盖

- **原书位置:** III.99
- **数学分支:** foundations
- **定义陈述:** 0
- **理论陈述:** 5
- **公式:** 1
- **概念标记:** 0
- **显式引用:** 3

## 严谨定义与定义性陈述

本条目未检测到显式定义句；请结合下方理论陈述与公式阅读。

## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. equation-or-identity · PDF p.337 · `high`

$$
(\forall x)(\forall y)(\exists z)(\forall t)(t \in z ⇐\Rightarrow t = x \text{or} t = y).
$$

- **原始转写:** `(∀x)(∀y)(∃z)(∀t)(t ∈z ⇐⇒t = x or t = y).`
- **英文上下文:** example, the pair-set axiom above would be formally written as By convention, the ZF axioms do not include the axiom of choice [III.1]; when one does include the
- **转写说明:** clean mathematical typography


## 定理、命题与理论陈述

### T1. 公理 · PDF p.337-338 · `high`

**中文导读：** 这是“策梅洛-弗兰克尔公理”条目中的公理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> For example, there is an axiom that states that, given sets x and y, there exists a “pair set,” whose members are precisely x and y.

### T2. 公理 · PDF p.337-338 · `high`

**中文导读：** 这是“策梅洛-弗兰克尔公理”条目中的公理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> So, for example, there is an axiom that says that every set has a power set (the set of all its subsets), and this axiom allows us to build up a huge collection of sets starting with just the empty set: one obtains the power set of the empty set, the power set of the power set of the empty set, and so on.

### T3. 公理 · PDF p.337-338 · `high`

**中文导读：** 这是“策梅洛-弗兰克尔公理”条目中的公理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> So each axiom can mention variables (which are interpreted as ranging over all sets), as well as the usual logical operations, and also one “primitive relation,” namely membership.

### T4. 公理 · PDF p.337-338 · `high`

**中文导读：** 这是“策梅洛-弗兰克尔公理”条目中的公理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> For example, the pair-set axiom above would be formally written as (∀ x)(∀ y)(∃ z)(∀ t)(t ∈ z ⇐⇒ t = x or t = y).

### T5. 公理 · PDF p.337-338 · `high`

**中文导读：** 这是“策梅洛-弗兰克尔公理”条目中的公理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> By convention, the ZF axioms do not include the axiom of choice [III.1]; when one does include the axiom of choice, the axioms are usually called the “ZFC axioms.” For a more detailed discussion of the ZF axioms see set theory [IV.22 §3.1].


## 数学概念清单

未检测到独立的斜体定义标记。

## 展开的原书交叉引用

### R1. 选择公理 (III.1)

- **对应英文:** The Axiom of Choice
- **图谱节点:** `concept-choice-axiom`
- **出现次数:** 1
- **证据 PDF 页:** 337
> 原文在 PDF 第 337 页显式引用“选择公理（III.1）”。

### R2. The Axioms of ZFC (IV.22 §3.1)

- **对应英文:** The Axioms of ZFC
- **图谱节点:** `section-field-set-theory-3-1-the-axioms-of-zfc-6009b14`
- **出现次数:** 1
- **证据 PDF 页:** 337
> 原文在 PDF 第 337 页显式引用“The Axioms of ZFC（IV.22 §3.1）”。

### R3. Languages and Theories (IV.23 §1)

- **对应英文:** Languages and Theories
- **图谱节点:** `section-field-logic-model-theory-1-languages-and-theories-60f0731`
- **出现次数:** 1
- **证据 PDF 页:** 337
> 原文在 PDF 第 337 页显式引用“Languages and Theories（IV.23 §1）”。


## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
