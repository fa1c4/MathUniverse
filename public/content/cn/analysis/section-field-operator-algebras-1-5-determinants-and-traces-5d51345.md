---
id: section-field-operator-algebras-1-5-determinants-and-traces-5d51345
lang: cn
name: 行列式与迹
name_other: Determinants and Traces
name_cn: 行列式与迹
name_en: Determinants and Traces
kind: section
kind_label: 原文章节
branch: analysis
branch_name: 分析
summary: 本节围绕“行列式与迹”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“算子代数”以及分析知识体系中的位置。
summary_cn: 本节围绕“行列式与迹”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“算子代数”以及分析知识体系中的位置。
summary_en: Within “Operator Algebras,” this section develops the topic's definitions, questions, examples, and conceptual
  relationships for “Determinants and Traces.” It is indexed as part of Analysis and connected to the source hierarchy and
  every explicit cross-reference detected in the book.
intuition: ''
objects:
- trace
- invariant subspace
- 是
- trace class
- subrepresentation
- irreducible
key_ideas: []
questions:
- 极限是否存在？
- 误差能否被控制？
- 函数或算子的谱揭示什么？
section: IV.15 §1.5
book_page: 514
book_page_end: 515
pdf_page: 537
pdf_page_end: 538
author: Nigel Higson and John Roe
status: null
status_cn: null
status_en: null
level: 4
value: 1.9200000000000002
color: '#fb7185'
keywords:
- 行列式与迹
- Determinants and Traces
- IV.15 §1.5
- 算子代数
- Operator Algebras
- trace
- invariant subspace
- 是
- trace class
- subrepresentation
- irreducible
source_synopsis_en: ''
outline: []
parent: section-field-operator-algebras-1-the-beginnings-of-operator-theory-1311d14
parent_article: field-operator-algebras
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: 86881f5668556613263564828716df73d45811158b371ef79b080af45bbf5eea
source_character_count: 2173
content_path: cn/analysis/section-field-operator-algebras-1-5-determinants-and-traces-5d51345.md
relations:
- target: section-field-operator-algebras-1-the-beginnings-of-operator-theory-1311d14
  type: belongs_to
  label: 归属
  note: “行列式与迹”是“算子理论的开端”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: concept-determinants
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“行列式与迹”显式引用“行列式（III.15）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 537
  count: 1
  evidence_en:
  - heavily from traditional concepts of linear algebra, and in particular the theory of determinants [III.15]. In view of
    the complicated definition of the determinant
math_content_version: 0.5.0
source_catalog_id: section-field-operator-algebras-1-5-determinants-and-traces-5d51345
definition_count: 1
theory_statement_count: 2
formula_count: 12
concept_marker_count: 6
expanded_reference_count: 1
formula_confidence:
  high: 7
  low: 3
  medium: 2
---

# 行列式与迹

> English: **Determinants and Traces**

## 概览

本节围绕“行列式与迹”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“算子代数”以及分析知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**分析**
- 原书位置：**IV.15 §1.5**
- 书中页码：**514**
- PDF 页码：**537**
- 作者：**Nigel Higson and John Roe**
- 所属文章：**算子代数** / Operator Algebras

## 核心问题

- 极限是否存在？
- 误差能否被控制？
- 函数或算子的谱揭示什么？

## 直接联系

- **归属** → **算子理论的开端**：“行列式与迹”是“算子理论的开端”之下的原文章节节点。
- **书内交叉引用** → **行列式**：原书在“行列式与迹”中显式指向“行列式”（聚合 1 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# Determinants and Traces：完整数学理论卡

> English: **Determinants and Traces**

## 来源与覆盖

- **原书位置:** IV.15 §1.5
- **数学分支:** analysis
- **定义陈述:** 1
- **理论陈述:** 2
- **公式:** 12
- **概念标记:** 6
- **显式引用:** 1

## 严谨定义与定义性陈述

### D1. trace class

- **英文术语:** trace class
- **证据位置:** PDF p.537-538; confidence `medium`

**中文结构化表述：** 当满足以下条件时，称该对象为“trace class”：, for every two sequences {u j} and {v j} of pairwise orthogonal vectors of length 1, the sum ∞ j = 1 ⟨ Tu j, v j ⟩ is absolutely convergent。

**原文严谨表述：**

> An operator T is said to be of trace class if, for every two sequences {u j} and {v j} of pairwise orthogonal vectors of length 1, the sum ∞ j = 1 ⟨ Tu j, v j ⟩ is absolutely convergent.


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. matrix · PDF p.538 · `high`

$$
BAB^{- 1}
$$

- **原始转写:** `BAB-1`
- **英文上下文:** matrix A is equal to the trace of BAB-1for any invert-
- **转写说明:** clean mathematical typography

### F2. equation-or-identity · PDF p.538 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
(A)) =
```

- **原始转写:** `(A)) =`
- **英文上下文:** nant by the formula det(exp(A)) = exp(tr(A)) (because
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F3. mathematical-expression · PDF p.538 · `high`

$$
g \to U_{g}
$$

- **原始转写:** `g →Ug`
- **英文上下文:** Let g →Ug be a unitary representation of a group G
- **转写说明:** clean mathematical typography

### F4. mathematical-expression · PDF p.538 · `high`

$$
{v_{j}}
$$

- **原始转写:** `{vj}`
- **英文上下文:** trace class if, for every two sequences {uj} and {vj}
- **转写说明:** clean mathematical typography

### F5. mathematical-expression · PDF p.538 · `high`

$$
{u_{j}}
$$

- **原始转写:** `{uj}`
- **英文上下文:** trace class if, for every two sequences {uj} and {vj}
- **转写说明:** clean mathematical typography

### F6. equation-or-identity · PDF p.538 · `high`

$$
\langle _{j = 1}Tu_{j}, v_{j}\rangle
$$

- **原始转写:** `j=1⟨Tuj, vj⟩`
- **英文上下文:** j=1⟨Tuj, vj⟩is absolutely convergent. A trace-class
- **转写说明:** clean mathematical typography

### F7. equation-or-identity · PDF p.538 · `high`

$$
\langle _{j = 1}Tu_{j}, u_{j}\rangle
$$

- **原始转写:** `j=1⟨Tuj, uj⟩`
- **英文上下文:** j=1⟨Tuj, uj⟩(which is independent of the
- **转写说明:** clean mathematical typography

### F8. mathematical-expression · PDF p.538 · `high`

$$
P : H \to H_{0}
$$

- **原始转写:** `P : H →H0`
- **英文上下文:** orthogonal projection operator P : H →H0 belongs
- **转写说明:** clean mathematical typography

### F9. mathematical-expression · PDF p.538 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
{u_{j}}).
```

- **原始转写:** `{uj}).`
- **英文上下文:** choice of orthonormal basis {uj}).
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F10. mathematical-expression · PDF p.538 · `medium`

$$
k(y, x)u(x) dx
$$

- **原始转写:** `k(y, x)u(x) dx`
- **英文上下文:** theory can be thought of as the study of the ways in the operator Tu(y) = subrepresentations. be regarded as the “sum” of the diagonal elements of
- **转写说明:** fragment, residual prose, or long multi-line expression

### F11. equation-or-identity · PDF p.538 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
Tu(y) =
```

- **原始转写:** `Tu(y) =`
- **英文上下文:** class operators. If k(y, x) is a smooth function, then theory can be thought of as the study of the ways in k(y, x)u(x) dx is of trace which unitary representations can be decomposed into
- **转写说明:** expression appears truncated

### F12. mathematical-expression · PDF p.538 · `medium`

$$
k(x, x) dx
$$

- **原始转写:** `k(x, x) dx`
- **英文上下文:** theory can be thought of as the study of the ways in the operator Tu(y) = subrepresentations. be regarded as the “sum” of the diagonal elements of
- **转写说明:** fragment, residual prose, or long multi-line expression


## 定理、命题与理论陈述

### T1. 公式性陈述 · PDF p.537-538 · `medium`

**中文导读：** 这是“Determinants and Traces”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> In fact, the trace is related to the determinant by the formula det (exp (A)) = exp (tr (A)) (because of the invariance properties of trace and determinant, it is enough to check this for diagonal matrices, where it is easy).

### T2. 公式性陈述 · PDF p.537-538 · `medium`

**中文导读：** 这是“Determinants and Traces”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> (The trace of the identity operator is a case in point: the diagonal entries are all 1, and if there are infinitely many of them, then their sum is not well-defined.) One way to address this problem is to limit oneself to operators for which the sum is well-defined.


## 数学概念清单

- **trace — trace** · PDF p.538
- **invariant subspace — invariant subspace** · PDF p.538
- **是 — is** · PDF p.538
- **trace class — trace class** · PDF p.538
- **subrepresentation — subrepresentation** · PDF p.538
- **irreducible — irreducible** · PDF p.538

## 展开的原书交叉引用

### R1. 行列式 (III.15)

- **对应英文:** Determinants
- **图谱节点:** `concept-determinants`
- **出现次数:** 1
- **证据 PDF 页:** 537
> 原文在 PDF 第 537 页显式引用“行列式（III.15）”。


## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
