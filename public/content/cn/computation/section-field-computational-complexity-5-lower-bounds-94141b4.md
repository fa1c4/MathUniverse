---
id: section-field-computational-complexity-5-lower-bounds-94141b4
lang: cn
name: 下界
name_other: Lower Bounds
name_cn: 下界
name_en: Lower Bounds
kind: section
kind_label: 原文章节
branch: computation
branch_name: 计算、算法与数值
summary: 本节围绕“下界”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“计算复杂性”以及计算、算法与数值知识体系中的位置。
summary_cn: 本节围绕“下界”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“计算复杂性”以及计算、算法与数值知识体系中的位置。
summary_en: Within “Computational Complexity,” this section develops the topic's definitions, questions, examples, and conceptual
  relationships for “Lower Bounds.” It is indexed as part of Computation, Algorithms & Numerics and connected to the source
  hierarchy and every explicit cross-reference detected in the book.
intuition: ''
objects:
- cannot
- circuit
- 复杂性
- 证明复杂性
- directed acyclic 图
- directed cycle
- acyclic
- inputs
- outputs
- prede
- cessor
key_ideas: []
questions:
- 问题是否可计算？
- 算法需要多少时间和空间？
- 近似误差是否稳定？
section: IV.20 §5
book_page: 584
book_page_end: 584
pdf_page: 607
pdf_page_end: 607
author: Oded Goldreich and Avi Wigderson
status: null
status_cn: null
status_en: null
level: 3
value: 2.45
color: '#8b5cf6'
keywords:
- 下界
- Lower Bounds
- IV.20 §5
- 计算复杂性
- Computational Complexity
- cannot
- circuit
- 复杂性
- 证明复杂性
- directed acyclic 图
- directed cycle
- acyclic
- inputs
- outputs
- prede
- cessor
source_synopsis_en: ''
outline: []
parent: field-computational-complexity
parent_article: field-computational-complexity
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: 2fc49eec4e1c70a0fb8bfc416023fcb0f239dd5aa3d11663826a21f33c476a08
source_character_count: 2158
content_path: cn/computation/section-field-computational-complexity-5-lower-bounds-94141b4.md
relations:
- target: field-computational-complexity
  type: belongs_to
  label: 归属
  note: “下界”是“计算复杂性”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
math_content_version: 0.5.0
source_catalog_id: section-field-computational-complexity-5-lower-bounds-94141b4
definition_count: 3
theory_statement_count: 0
formula_count: 2
concept_marker_count: 11
expanded_reference_count: 0
formula_confidence:
  medium: 1
  high: 1
---

# 下界

> English: **Lower Bounds**

## 概览

本节围绕“下界”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“计算复杂性”以及计算、算法与数值知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**计算、算法与数值**
- 原书位置：**IV.20 §5**
- 书中页码：**584**
- PDF 页码：**607**
- 作者：**Oded Goldreich and Avi Wigderson**
- 所属文章：**计算复杂性** / Computational Complexity

## 核心问题

- 问题是否可计算？
- 算法需要多少时间和空间？
- 近似误差是否稳定？

## 直接联系

- **归属** → **计算复杂性**：“下界”是“计算复杂性”之下的原文章节节点。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# Lower Bounds：完整数学理论卡

> English: **Lower Bounds**

## 来源与覆盖

- **原书位置:** IV.20 §5
- **数学分支:** computation
- **定义陈述:** 3
- **理论陈述:** 0
- **公式:** 2
- **概念标记:** 11
- **显式引用:** 0

## 严谨定义与定义性陈述

### D1. directed cycle

- **英文术语:** directed cycle
- **证据位置:** PDF p.607; confidence `high`

**中文结构化表述：** 当满足以下条件时，称该对象为“directed cycle”： a directed graph G has no directed cycle, then it is called acyclic 。

**原文严谨表述：**

> If a directed graph G has no directed cycle, then it is called acyclic.

### D2. outputs

- **英文术语:** outputs
- **证据位置:** PDF p.607; confidence `medium`

**中文结构化表述：** “outputs”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> These are called inputs and outputs, respectively.

### D3. cessor

- **英文术语:** cessor
- **证据位置:** PDF p.607; confidence `medium`

**中文结构化表述：** “cessor”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> If u and v are vertices of a DAG and there is an edge from u to v, then we say that u is a predecessor of v.


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. mathematical-expression · PDF p.607 · `medium`

$$
P \ne NP
$$

- **原始转写:** `P ≠NP`
- **英文上下文:** with the long-term goal of proving that P ≠NP, and
- **转写说明:** fragment, residual prose, or long multi-line expression

### F2. mathematical-expression · PDF p.607 · `high`

$$
v_{i + 1}
$$

- **原始转写:** `vi+1`
- **英文上下文:** and t -1 there is an edge pointing from vi toward vi+1
- **转写说明:** clean mathematical typography


## 定理、命题与理论陈述

本条目未检测到显式定理性陈述。

## 数学概念清单

- **cannot — cannot** · PDF p.607
- **circuit — circuit** · PDF p.607
- **复杂性 — complexity** · PDF p.607
- **证明复杂性 — proof complexity** · PDF p.607
- **directed acyclic 图 — directed acyclic graph** · PDF p.607
- **directed cycle — directed cycle** · PDF p.607
- **acyclic — acyclic** · PDF p.607
- **inputs — inputs** · PDF p.607
- **outputs — outputs** · PDF p.607
- **prede — prede-** · PDF p.607
- **cessor — cessor** · PDF p.607

## 展开的原书交叉引用

本条目没有检测到显式方括号交叉引用。

## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
