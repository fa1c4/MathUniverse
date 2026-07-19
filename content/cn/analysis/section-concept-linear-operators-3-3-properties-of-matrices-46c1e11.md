---
id: section-concept-linear-operators-3-3-properties-of-matrices-46c1e11
lang: cn
name: 矩阵的性质
name_other: Properties of Matrices
name_cn: 矩阵的性质
name_en: Properties of Matrices
kind: section
kind_label: 原文章节
branch: analysis
branch_name: 分析
summary: 本节围绕“矩阵的性质”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“线性算子及其性质”以及分析知识体系中的位置。
summary_cn: 本节围绕“矩阵的性质”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“线性算子及其性质”以及分析知识体系中的位置。
summary_en: Within “Linear Operators and Their Properties,” this section develops the topic's definitions, questions, examples,
  and conceptual relationships for “Properties of Matrices.” It is indexed as part of Analysis and connected to the source
  hierarchy and every explicit cross-reference detected in the book.
intuition: ''
objects:
- transpose
- conjugate trans
- pose
- unitary
- orthogonal
- 厄米
- self-adjoint
- symmetric
key_ideas: []
questions:
- 极限是否存在？
- 误差能否被控制？
- 函数或算子的谱揭示什么？
section: III.50 §3.3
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
- 矩阵的性质
- Properties of Matrices
- III.50 §3.3
- 线性算子及其性质
- Linear Operators and Their Properties
- transpose
- conjugate trans
- pose
- unitary
- orthogonal
- 厄米
- self-adjoint
- symmetric
source_synopsis_en: ''
outline: []
parent: section-concept-linear-operators-3-properties-of-operators-defined-on-a-hilbert-spa-0053464
parent_article: concept-linear-operators
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: 9e22cf09f7726efc8fa9da669d6dc52d3ef6c50f9139bf2182d570c2ebc11e63
source_character_count: 709
content_path: cn/analysis/section-concept-linear-operators-3-3-properties-of-matrices-46c1e11.md
relations:
- target: section-concept-linear-operators-3-properties-of-operators-defined-on-a-hilbert-spa-0053464
  type: belongs_to
  label: 归属
  note: “矩阵的性质”是“希尔伯特空间上算子的性质”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
math_content_version: 0.5.0
source_catalog_id: section-concept-linear-operators-3-3-properties-of-matrices-46c1e11
definition_count: 2
theory_statement_count: 1
formula_count: 3
concept_marker_count: 8
expanded_reference_count: 0
formula_confidence:
  low: 1
  high: 2
---

# 矩阵的性质

> English: **Properties of Matrices**

## 概览

本节围绕“矩阵的性质”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“线性算子及其性质”以及分析知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**分析**
- 原书位置：**III.50 §3.3**
- 书中页码：**240**
- PDF 页码：**263**
- 所属文章：**线性算子及其性质** / Linear Operators and Their Properties

## 核心问题

- 极限是否存在？
- 误差能否被控制？
- 函数或算子的谱揭示什么？

## 直接联系

- **归属** → **希尔伯特空间上算子的性质**：“矩阵的性质”是“希尔伯特空间上算子的性质”之下的原文章节节点。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# Properties of Matrices：完整数学理论卡

> English: **Properties of Matrices**

## 来源与覆盖

- **原书位置:** III.50 §3.3
- **数学分支:** analysis
- **定义陈述:** 2
- **理论陈述:** 1
- **公式:** 3
- **概念标记:** 8
- **显式引用:** 0

## 严谨定义与定义性陈述

### D1. self-adjoint

- **英文术语:** self-adjoint
- **证据位置:** PDF p.263; confidence `medium`

**中文结构化表述：** “self-adjoint”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> An n × n matrix A is unitary if AA ∗ is the identity, orthogonal if A is real and AA T is the identity, Hermitian if A = A ∗, and self-adjoint if A = A T (in which case we say that A is symmetric).

### D2. Definition 2

- **英文术语:** Definition 2
- **证据位置:** PDF p.263; confidence `medium`

**中文结构化表述：** 的充要条件为：its matrix A has the corresponding property。

**原文严谨表述：**

> The operator T has one of these four properties if and only if its matrix A has the corresponding property.


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. definition · PDF p.263 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
)_{ij} = A_{ji}
```

- **原始转写:** `)ij = Aji`
- **英文上下文:** ATdefined by (AT)ij = Aji, and the conjugate trans-
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F2. definition · PDF p.263 · `high`

$$
(A^{\ast})_{ij} = A_{ji}. An n \times n
$$

- **原始转写:** `(A∗)ij = Aji. An n × n`
- **英文上下文:** ties of the matrix A. The transpose of A is the matrix ATdefined by (AT)ij = Aji, and the conjugate transmatrix A is unitary if AA∗is the identity, orthogonal if A is real and AATis the identity, Hermitian if A = A∗,
- **转写说明:** clean mathematical typography

### F3. equation-or-identity · PDF p.263 · `high`

$$
A = A^{\ast},
$$

- **原始转写:** `A = A∗,`
- **英文上下文:** A is real and AATis the identity, Hermitian if A = A∗,
- **转写说明:** clean mathematical typography


## 定理、命题与理论陈述

### T1. 公式性陈述 · PDF p.263 · `medium`

**中文导读：** 这是“Properties of Matrices”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> An n × n matrix A is unitary if AA ∗ is the identity, orthogonal if A is real and AA T is the identity, Hermitian if A = A ∗, and self-adjoint if A = A T (in which case we say that A is symmetric).


## 数学概念清单

- **transpose — transpose** · PDF p.263
- **conjugate trans — conjugate trans-** · PDF p.263
- **pose — pose** · PDF p.263
- **unitary — unitary** · PDF p.263
- **orthogonal — orthogonal** · PDF p.263
- **厄米 — Hermitian** · PDF p.263
- **self-adjoint — self-adjoint** · PDF p.263
- **symmetric — symmetric** · PDF p.263

## 展开的原书交叉引用

本条目没有检测到显式方括号交叉引用。

## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
