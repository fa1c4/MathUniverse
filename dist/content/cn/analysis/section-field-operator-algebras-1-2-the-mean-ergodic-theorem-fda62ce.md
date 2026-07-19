---
id: section-field-operator-algebras-1-2-the-mean-ergodic-theorem-fda62ce
lang: cn
name: 平均遍历定理
name_other: The Mean Ergodic Theorem
name_cn: 平均遍历定理
name_en: The Mean Ergodic Theorem
kind: section
kind_label: 原文章节
branch: analysis
branch_name: 分析
summary: 本节围绕“平均遍历定理”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“算子代数”以及分析知识体系中的位置。
summary_cn: 本节围绕“平均遍历定理”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“算子代数”以及分析知识体系中的位置。
summary_en: Within “Operator Algebras,” this section situates a major result or conjecture and its role in the surrounding
  theory for “The Mean Ergodic Theorem.” It is indexed as part of Analysis and connected to the source hierarchy and every
  explicit cross-reference detected in the book.
intuition: ''
objects:
- 所有
- ergodic
- hypothesis
- Heisenberg
- commutation 关系
key_ideas: []
questions:
- 极限是否存在？
- 误差能否被控制？
- 函数或算子的谱揭示什么？
section: IV.15 §1.2
book_page: 512
book_page_end: 513
pdf_page: 535
pdf_page_end: 536
author: Nigel Higson and John Roe
status: null
status_cn: null
status_en: null
level: 4
value: 1.9200000000000002
color: '#fb7185'
keywords:
- 平均遍历定理
- The Mean Ergodic Theorem
- IV.15 §1.2
- 算子代数
- Operator Algebras
- 所有
- ergodic
- hypothesis
- Heisenberg
- commutation 关系
source_synopsis_en: ''
outline: []
parent: section-field-operator-algebras-1-the-beginnings-of-operator-theory-1311d14
parent_article: field-operator-algebras
content_status: deep-source-theory-card
translation_quality: curated
source_kind: theorem
source_sha256: 7ec0299ee3063706b836a001dcb4ac093a3c9719bff5d3e76c73122aaee02f3f
source_character_count: 4122
content_path: cn/analysis/section-field-operator-algebras-1-2-the-mean-ergodic-theorem-fda62ce.md
relations:
- target: section-field-operator-algebras-1-the-beginnings-of-operator-theory-1311d14
  type: belongs_to
  label: 归属
  note: “平均遍历定理”是“算子理论的开端”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: result-ergodic
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“平均遍历定理”显式引用“遍历定理（V.9）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 536
  count: 1
  evidence_en:
  - metric series, can be found in ergodic theorems [V.9].)
math_content_version: 0.5.0
source_catalog_id: section-field-operator-algebras-1-2-the-mean-ergodic-theorem-fda62ce
definition_count: 1
theory_statement_count: 5
formula_count: 7
concept_marker_count: 5
expanded_reference_count: 1
formula_confidence:
  medium: 2
  high: 5
---

# 平均遍历定理

> English: **The Mean Ergodic Theorem**

## 概览

本节围绕“平均遍历定理”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“算子代数”以及分析知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**分析**
- 原书位置：**IV.15 §1.2**
- 书中页码：**512**
- PDF 页码：**535**
- 作者：**Nigel Higson and John Roe**
- 所属文章：**算子代数** / Operator Algebras

## 核心问题

- 极限是否存在？
- 误差能否被控制？
- 函数或算子的谱揭示什么？

## 直接联系

- **归属** → **算子理论的开端**：“平均遍历定理”是“算子理论的开端”之下的原文章节节点。
- **书内交叉引用** → **遍历定理**：原书在“平均遍历定理”中显式指向“遍历定理”（聚合 1 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# The Mean Ergodic Theorem：完整数学理论卡

> English: **The Mean Ergodic Theorem**

## 来源与覆盖

- **原书位置:** IV.15 §1.2
- **数学分支:** analysis
- **定义陈述:** 1
- **理论陈述:** 5
- **公式:** 7
- **概念标记:** 5
- **显式引用:** 1

## 严谨定义与定义性陈述

### D1. Definition 1

- **英文术语:** Definition 1
- **证据位置:** PDF p.535-536; confidence `medium`

**中文结构化表述：** “”的严格含义由下列英文陈述给出。

**原文严谨表述：**

> The rearrangement rule gives rise to a unitary operator U on H by means of the formula (Uf)(y) = f(φ - 1 (y)), where φ is the function describing the rearrangement.


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. mathematical-expression · PDF p.535 · `medium`

$$
(1/n)
$$

- **原始转写:** `(1/n)`
- **英文上下文:** the rule is sufficiently complicated, then the “time avern j=1Rjwill indeed converge to the number of pieces on the board divided by the number of
- **转写说明:** fragment, residual prose, or long multi-line expression

### F2. equation-or-identity · PDF p.535 · `high`

$$
R_{j = 1 j}
$$

- **原始转写:** `j=1Rj`
- **英文上下文:** j=1Rjwill indeed converge to the num-
- **转写说明:** clean mathematical typography

### F3. equation-or-identity · PDF p.535 · `high`

$$
(Uf )(y) = f(\phi ^{- 1} (y)),
$$

- **原始转写:** `(Uf)(y) = f(φ-1(y)),`
- **英文上下文:** the circle. The rearrangement rule gives rise to a unitary operator U on H by means of the formula where φ is the function describing the rearrangement. Von Neumann’s ergodic theorem asserts that if no non-
- **转写说明:** clean mathematical typography

### F4. mathematical-expression · PDF p.535 · `medium`

$$
00100110010110100100 \cdot \cdot \cdot.
$$

- **原始转写:** `00100110010110100100 · · ·.`
- **英文上下文:** or not there is a piece on the square. This produces a succession of readings R1, R2, R3,... like this: We might expect that over time, the average number of positive readings Rj = 1 will converge to the num-
- **转写说明:** fragment, residual prose, or long multi-line expression

### F5. equation-or-identity · PDF p.535 · `high`

$$
n\to \infty j=1
$$

- **原始转写:** `n→∞j=1`
- **英文上下文:** lim n exists and is equal to the constant function whose value everywhere is the average value of f. (To apply this to
- **转写说明:** clean mathematical typography

### F6. equation-or-identity · PDF p.536 · `high`

$$
z_{j = 1}^{j}
$$

- **原始转写:** `j=1zj`
- **英文上下文:** j=1zj approaches zero as n →∞. This in turn
- **转写说明:** clean mathematical typography

### F7. equation-or-identity · PDF p.536 · `high`

$$
z_{j = 1}^{j} = z(1 -z^{n})/(1 -z)
$$

- **原始转写:** `j=1zj = z(1 -zn)/(1 -z)`
- **英文上下文:** is easily proved using the formula for the sum of a geon A famous example is provided by the operators P and metric series,
- **转写说明:** clean mathematical typography


## 定理、命题与理论陈述

### T1. 定理 · PDF p.535-536 · `high`

**中文导读：** 这是“The Mean Ergodic Theorem”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> A beautiful application of the spectral theorem was found by von neumann [VI.91].

### T2. 公式性陈述 · PDF p.535-536 · `medium`

**中文导读：** 这是“The Mean Ergodic Theorem”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> The rearrangement rule gives rise to a unitary operator U on H by means of the formula (Uf)(y) = f(φ - 1 (y)), where φ is the function describing the rearrangement.

### T3. 定理 · PDF p.535-536 · `high`

**中文导读：** 这是“The Mean Ergodic Theorem”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Von Neumann’s ergodic theorem asserts that if no nonconstant function in H is fixed by U (this is one way of saying that the rearrangement rule is “sufficiently complicated”), then, for every function f ∈ H, the limit n ∑ U j f lim n n →∞ j = 1 exists and is equal to the constant function whose value everywhere is the average value of f.

### T4. 定理 · PDF p.535-536 · `high`

**中文导读：** 这是“The Mean Ergodic Theorem”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Operator Algebras Von Neumann’s theorem can be deduced from a spectral theorem for unitary operators that is analogous to the spectral theorem for self-adjoint operators.

### T5. 公式性陈述 · PDF p.535-536 · `medium`

**中文导读：** 这是“The Mean Ergodic Theorem”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> This in turn (1 /n) is easily proved using the formula for the sum of a geon j = 1 z j = z(1 - z n)/(1 - z).


## 数学概念清单

- **所有 — all** · PDF p.535
- **ergodic — ergodic** · PDF p.535
- **hypothesis — hypothesis** · PDF p.535
- **Heisenberg — Heisenberg** · PDF p.536
- **commutation 关系 — commutation relation** · PDF p.536

## 展开的原书交叉引用

### R1. 遍历定理 (V.9)

- **对应英文:** Ergodic Theorems
- **图谱节点:** `result-ergodic`
- **出现次数:** 1
- **证据 PDF 页:** 536
> 原文在 PDF 第 536 页显式引用“遍历定理（V.9）”。


## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
