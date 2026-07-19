---
id: section-concept-linear-operators-3-2-hermitian-and-self-adjoint-maps-9c21180
lang: cn
name: 厄米映射与自伴映射
name_other: Hermitian and Self-Adjoint Maps
name_cn: 厄米映射与自伴映射
name_en: Hermitian and Self-Adjoint Maps
kind: section
kind_label: 原文章节
branch: analysis
branch_name: 分析
summary: 本节围绕“厄米映射与自伴映射”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“线性算子及其性质”以及分析知识体系中的位置。
summary_cn: 本节围绕“厄米映射与自伴映射”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“线性算子及其性质”以及分析知识体系中的位置。
summary_en: Within “Linear Operators and Their Properties,” this section develops the topic's definitions, questions, examples,
  and conceptual relationships for “Hermitian and Self-Adjoint Maps.” It is indexed as part of Analysis and connected to the
  source hierarchy and every explicit cross-reference detected in the book.
intuition: ''
objects:
- adjoint
- 厄米
- self-adjoint
key_ideas: []
questions:
- 极限是否存在？
- 误差能否被控制？
- 函数或算子的谱揭示什么？
section: III.50 §3.2
book_page: 240
book_page_end: 240
pdf_page: 263
pdf_page_end: 263
author: null
status: null
status_cn: null
status_en: null
level: 4
value: 1.9200000000000002
color: '#fb7185'
keywords:
- 厄米映射与自伴映射
- Hermitian and Self-Adjoint Maps
- III.50 §3.2
- 线性算子及其性质
- Linear Operators and Their Properties
- adjoint
- 厄米
- self-adjoint
source_synopsis_en: ''
outline: []
parent: section-concept-linear-operators-3-properties-of-operators-defined-on-a-hilbert-spa-0053464
parent_article: concept-linear-operators
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: cf01abdd30c1bdb0728229188666785217147465e9d00864b6e48207d859539b
source_character_count: 729
content_path: cn/analysis/section-concept-linear-operators-3-2-hermitian-and-self-adjoint-maps-9c21180.md
relations:
- target: section-concept-linear-operators-3-properties-of-operators-defined-on-a-hilbert-spa-0053464
  type: belongs_to
  label: 归属
  note: “厄米映射与自伴映射”是“希尔伯特空间上算子的性质”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
math_content_version: 0.5.0
source_catalog_id: section-concept-linear-operators-3-2-hermitian-and-self-adjoint-maps-9c21180
definition_count: 3
theory_statement_count: 0
formula_count: 4
concept_marker_count: 3
expanded_reference_count: 0
formula_confidence:
  low: 1
  high: 3
---

# 厄米映射与自伴映射

> English: **Hermitian and Self-Adjoint Maps**

## 概览

本节围绕“厄米映射与自伴映射”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“线性算子及其性质”以及分析知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**分析**
- 原书位置：**III.50 §3.2**
- 书中页码：**240**
- PDF 页码：**263**
- 所属文章：**线性算子及其性质** / Linear Operators and Their Properties

## 核心问题

- 极限是否存在？
- 误差能否被控制？
- 函数或算子的谱揭示什么？

## 直接联系

- **归属** → **希尔伯特空间上算子的性质**：“厄米映射与自伴映射”是“希尔伯特空间上算子的性质”之下的原文章节节点。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# Hermitian and Self-Adjoint Maps：完整数学理论卡

> English: **Hermitian and Self-Adjoint Maps**

## 来源与覆盖

- **原书位置:** III.50 §3.2
- **数学分支:** analysis
- **定义陈述:** 3
- **理论陈述:** 0
- **公式:** 4
- **概念标记:** 3
- **显式引用:** 0

## 严谨定义与定义性陈述

### D1. adjoint

- **英文术语:** adjoint
- **证据位置:** PDF p.263; confidence `high`

**中文结构化表述：** 原文将该对象命名为“adjoint”；严格条件见英文陈述。

**原文严谨表述：**

> This operator is unique, and it is called the adjoint of T.

### D2. adjoint

- **英文术语:** adjoint
- **证据位置:** PDF p.263; confidence `medium`

**中文结构化表述：** adjoint 的充要条件为：⟨ Tx, y ⟩= ⟨ x, Ty ⟩ for every x and y 。

**原文严谨表述：**

> A second property that T can have is that of equaling its own adjoint, which is the case if and only if ⟨ Tx, y ⟩= ⟨ x, Ty ⟩ for every x and y.

### D3. self-adjoint

- **英文术语:** self-adjoint
- **证据位置:** PDF p.263; confidence `medium`

**中文结构化表述：** “self-adjoint”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> Such operators are called Hermitian or, when the scalars are real, self-adjoint.


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. equation-or-identity · PDF p.263 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
⟨Tx, y⟩=
```

- **原始转写:** `⟨Tx, y⟩=`
- **英文上下文:** tor T∗from H to H with the property that ⟨Tx, y⟩=
- **转写说明:** expression appears truncated

### F2. mathematical-expression · PDF p.263 · `high`

$$
\langle x, T^{\ast} y\rangle
$$

- **原始转写:** `⟨x, T∗y⟩`
- **英文上下文:** ⟨x, T∗y⟩for every x and y. This operator is unique,
- **转写说明:** clean mathematical typography

### F3. equation-or-identity · PDF p.263 · `high`

$$
\langle Tx, y\rangle = \langle x, Ty\rangle
$$

- **原始转写:** `⟨Tx, y⟩= ⟨x, Ty⟩`
- **英文上下文:** which is the case if and only if ⟨Tx, y⟩= ⟨x, Ty⟩for
- **转写说明:** clean mathematical typography

### F4. mathematical-expression · PDF p.263 · `high`

$$
L^{2}[0, 1]
$$

- **原始转写:** `L2[0, 1]`
- **英文上下文:** space L2[0, 1], where the function one multiplies by is
- **转写说明:** clean mathematical typography


## 定理、命题与理论陈述

本条目未检测到显式定理性陈述。

## 数学概念清单

- **adjoint — adjoint** · PDF p.263
- **厄米 — Hermitian** · PDF p.263
- **self-adjoint — self-adjoint** · PDF p.263

## 展开的原书交叉引用

本条目没有检测到显式方括号交叉引用。

## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
