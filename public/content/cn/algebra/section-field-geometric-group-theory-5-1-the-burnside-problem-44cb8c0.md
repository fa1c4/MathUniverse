---
id: section-field-geometric-group-theory-5-1-the-burnside-problem-44cb8c0
lang: cn
name: 伯恩赛德问题
name_other: The Burnside Problem
name_cn: 伯恩赛德问题
name_en: The Burnside Problem
kind: section
kind_label: 原文章节
branch: algebra
branch_name: 代数
summary: 本节围绕“伯恩赛德问题”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“几何与组合群论”以及代数知识体系中的位置。
summary_cn: 本节围绕“伯恩赛德问题”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“几何与组合群论”以及代数知识体系中的位置。
summary_en: Within “Geometric and Combinatorial Group Theory,” this section develops the topic's definitions, questions, examples,
  and conceptual relationships for “The Burnside Problem.” It is indexed as part of Algebra and connected to the source hierarchy
  and every explicit cross-reference detected in the book.
intuition: ''
objects:
- 自由 Burnside 群
key_ideas: []
questions:
- 对象具有怎样的结构？
- 怎样分类对称性？
- 不同结构何时同构？
section: IV.10 §5.1
book_page: 438
book_page_end: 438
pdf_page: 461
pdf_page_end: 461
author: Martin R. Bridson
status: null
status_cn: null
status_en: null
level: 4
value: 1.9200000000000002
color: '#f472b6'
keywords:
- 伯恩赛德问题
- The Burnside Problem
- IV.10 §5.1
- 几何与组合群论
- Geometric and Combinatorial Group Theory
- 自由 Burnside 群
source_synopsis_en: ''
outline: []
parent: section-field-geometric-group-theory-5-new-groups-from-old-511633f
parent_article: field-geometric-group-theory
content_status: deep-source-theory-card
translation_quality: curated
source_kind: problem
source_sha256: 4ff5c2f35248b3413c2c9e705784ee0eb742e3cc95669487be7049dfe7e9d14d
source_character_count: 1074
content_path: cn/algebra/section-field-geometric-group-theory-5-1-the-burnside-problem-44cb8c0.md
relations:
- target: section-field-geometric-group-theory-5-new-groups-from-old-511633f
  type: belongs_to
  label: 归属
  note: “伯恩赛德问题”是“由旧群构造新群”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
math_content_version: 0.5.0
source_catalog_id: section-field-geometric-group-theory-5-1-the-burnside-problem-44cb8c0
definition_count: 2
theory_statement_count: 0
formula_count: 2
concept_marker_count: 1
expanded_reference_count: 0
formula_confidence:
  high: 2
---

# 伯恩赛德问题

> English: **The Burnside Problem**

## 概览

本节围绕“伯恩赛德问题”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“几何与组合群论”以及代数知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**代数**
- 原书位置：**IV.10 §5.1**
- 书中页码：**438**
- PDF 页码：**461**
- 作者：**Martin R. Bridson**
- 所属文章：**几何与组合群论** / Geometric and Combinatorial Group Theory

## 核心问题

- 对象具有怎样的结构？
- 怎样分类对称性？
- 不同结构何时同构？

## 直接联系

- **归属** → **由旧群构造新群**：“伯恩赛德问题”是“由旧群构造新群”之下的原文章节节点。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# The Burnside Problem：完整数学理论卡

> English: **The Burnside Problem**

## 来源与覆盖

- **原书位置:** IV.10 §5.1
- **数学分支:** algebra
- **定义陈述:** 2
- **理论陈述:** 0
- **公式:** 2
- **概念标记:** 1
- **显式引用:** 0

## 严谨定义与定义性陈述

### D1. 自由 Burnside 群

- **英文术语:** free Burnside group
- **证据位置:** PDF p.461; confidence `medium`

**中文结构化表述：** “自由 Burnside 群”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> Given an exponent m, one clarifies the problem at hand by considering the free Burnside group B n,m given by the presentation ⟨ a 1,..., a n | R m ⟩, where R m consists of all m th powers in the free group F(a 1,..., a n).

### D2. Definition 2

- **英文术语:** Definition 2
- **证据位置:** PDF p.461; confidence `medium`

**中文结构化表述：** “”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> Therefore, there exists a finitely generated infinite group with all elements of the same finite order if and only if, for suitable values of n and m, the group B n,m is infinite.


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. mathematical-expression · PDF p.461 · `high`

$$
\langle a_{1},..., a_{n} | R_{m} \rangle
$$

- **原始转写:** `⟨a1,..., an | Rm⟩`
- **英文上下文:** the presentation ⟨a1,..., an | Rm⟩, where Rm consists
- **转写说明:** clean mathematical typography

### F2. mathematical-expression · PDF p.461 · `high`

$$
F(a_{1},..., a_{n})
$$

- **原始转写:** `F(a1,..., an)`
- **英文上下文:** of all mth powers in the free group F(a1,..., an). It is
- **转写说明:** clean mathematical typography


## 定理、命题与理论陈述

本条目未检测到显式定理性陈述。

## 数学概念清单

- **自由 Burnside 群 — free Burnside group** · PDF p.461

## 展开的原书交叉引用

本条目没有检测到显式方括号交叉引用。

## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
