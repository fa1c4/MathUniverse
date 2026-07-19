---
id: section-core-axiom-3-4-free-and-bound-variables-c1732b1
lang: cn
name: 自由变量与约束变量
name_other: Free and Bound Variables
name_cn: 自由变量与约束变量
name_en: Free and Bound Variables
kind: section
kind_label: 原文章节
branch: foundations
branch_name: 基础、逻辑与集合
summary: 本节围绕“自由变量与约束变量”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“数学的语言与语法”以及基础、逻辑与集合知识体系中的位置。
summary_cn: 本节围绕“自由变量与约束变量”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“数学的语言与语法”以及基础、逻辑与集合知识体系中的位置。
summary_en: Within “The Language and Grammar of Mathematics,” this section develops the topic's definitions, questions, examples,
  and conceptual relationships for “Free and Bound Variables.” It is indexed as part of Foundations, Logic & Set Theory and
  connected to the source hierarchy and every explicit cross-reference detected in the book.
intuition: ''
objects:
- 变量
- 自由变量
- 约束变量
key_ideas: []
questions:
- 哪些命题能够被证明？
- 公理之间是否相容或独立？
- 无限对象应如何组织？
section: I.2 §3.4
book_page: 15
book_page_end: 16
pdf_page: 38
pdf_page_end: 39
author: null
status: null
status_cn: null
status_en: null
level: 4
value: 1.9200000000000002
color: '#a78bfa'
keywords:
- 自由变量与约束变量
- Free and Bound Variables
- I.2 §3.4
- 数学的语言与语法
- The Language and Grammar of Mathematics
- 变量
- 自由变量
- 约束变量
source_synopsis_en: ''
outline: []
parent: section-core-axiom-3-some-elementary-logic-ed46639
parent_article: overview-language-grammar
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: e31f89036d0bc75c4dffdd150417223ac7cb28a0e1397e6dab1aa7b3d961a13c
source_character_count: 2860
content_path: cn/foundations/section-core-axiom-3-4-free-and-bound-variables-c1732b1.md
relations:
- target: section-core-axiom-3-some-elementary-logic-ed46639
  type: belongs_to
  label: 归属
  note: “自由变量与约束变量”是“初等逻辑”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
math_content_version: 0.5.0
source_catalog_id: section-core-axiom-3-4-free-and-bound-variables-c1732b1
definition_count: 3
theory_statement_count: 1
formula_count: 2
concept_marker_count: 3
expanded_reference_count: 0
formula_confidence:
  high: 2
---

# 自由变量与约束变量

> English: **Free and Bound Variables**

## 概览

本节围绕“自由变量与约束变量”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“数学的语言与语法”以及基础、逻辑与集合知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**基础、逻辑与集合**
- 原书位置：**I.2 §3.4**
- 书中页码：**15**
- PDF 页码：**38**
- 所属文章：**数学的语言与语法** / The Language and Grammar of Mathematics

## 核心问题

- 哪些命题能够被证明？
- 公理之间是否相容或独立？
- 无限对象应如何组织？

## 直接联系

- **归属** → **初等逻辑**：“自由变量与约束变量”是“初等逻辑”之下的原文章节节点。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# Free and Bound Variables：完整数学理论卡

> English: **Free and Bound Variables**

## 来源与覆盖

- **原书位置:** I.2 §3.4
- **数学分支:** foundations
- **定义陈述:** 3
- **理论陈述:** 1
- **公式:** 2
- **概念标记:** 3
- **显式引用:** 0

## 严谨定义与定义性陈述

### D1. 变量

- **英文术语:** variables
- **证据位置:** PDF p.38-39; confidence `medium`

**中文结构化表述：** “变量”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> 3.4 Free and Bound Variables Suppose we say something like, “At time t the speed of the projectile is v.” The letters t and v stand for real numbers, and they are called variables, because in the back of our mind is the idea that they are changing.

### D2. 自由变量

- **英文术语:** a free variable
- **证据位置:** PDF p.38-39; confidence `high`

**中文结构化表述：** 原文将该对象命名为“自由变量”；严格条件见英文陈述。

**原文严谨表述：**

> A variable such as m, which denotes a specific object, is called a free variable.

### D3. 约束变量

- **英文术语:** a bound variable
- **证据位置:** PDF p.38-39; confidence `high`

**中文结构化表述：** 原文将该对象命名为“约束变量”；严格条件见英文陈述。

**原文严谨表述：**

> A variable like a and b, of the kind that does not denote a specific object, is called a bound variable, or sometimes a dummy variable.


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. equation-or-identity · PDF p.38 · `high`

$$
ab = m \Rightarrow ((a = 1) \lor (b = 1)).
$$

- **原始转写:** `ab = m ⇒((a = 1) ∨(b = 1)).`
- **英文上下文:** element of A.” Free and Bound Variables cd = m ⇒((c = 1) ∨(d = 1)).
- **转写说明:** clean mathematical typography

### F2. equation-or-identity · PDF p.38 · `high`

$$
cd = m \Rightarrow ((c = 1) \lor (d = 1)).
$$

- **原始转写:** `cd = m ⇒((c = 1) ∨(d = 1)).`
- **英文上下文:** Free and Bound Variables ab = m ⇒((a = 1) ∨(b = 1)).
- **转写说明:** clean mathematical typography


## 定理、命题与理论陈述

### T1. 理论陈述 · PDF p.38-39 · `medium`

**中文导读：** 这是“Free and Bound Variables”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Sometimes, actual elimination is not possible, but one feels it could be done in principle.


## 数学概念清单

- **变量 — variables** · PDF p.38
- **自由变量 — a free variable** · PDF p.38
- **约束变量 — a bound variable** · PDF p.38

## 展开的原书交叉引用

本条目没有检测到显式方括号交叉引用。

## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
