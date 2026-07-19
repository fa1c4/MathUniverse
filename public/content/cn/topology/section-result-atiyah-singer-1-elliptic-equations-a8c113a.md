---
id: section-result-atiyah-singer-1-elliptic-equations-a8c113a
lang: cn
name: 椭圆型方程
name_other: Elliptic Equations
name_cn: 椭圆型方程
name_en: Elliptic Equations
kind: section
kind_label: 原文章节
branch: topology
branch_name: 拓扑
summary: 本节围绕“椭圆型方程”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“阿蒂亚–辛格指标定理”以及拓扑知识体系中的位置。
summary_cn: 本节围绕“椭圆型方程”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“阿蒂亚–辛格指标定理”以及拓扑知识体系中的位置。
summary_en: Within “The Atiyah-Singer Index Theorem,” this section develops the topic's definitions, questions, examples,
  and conceptual relationships for “Elliptic Equations.” It is indexed as part of Topology and connected to the source hierarchy
  and every explicit cross-reference detected in the book.
intuition: ''
objects:
- symbols
- 椭圆
- regularity 定理
key_ideas: []
questions:
- 两个空间是否可连续变形为彼此？
- 怎样构造可计算的不变量？
- 局部结构如何拼成整体？
section: V.2 §1
book_page: 681
book_page_end: 682
pdf_page: 704
pdf_page_end: 705
author: Nigel Higson and John Roe
status: null
status_cn: null
status_en: null
level: 3
value: 2.45
color: '#2dd4bf'
keywords:
- 椭圆型方程
- Elliptic Equations
- V.2 §1
- 阿蒂亚–辛格指标定理
- The Atiyah-Singer Index Theorem
- symbols
- 椭圆
- regularity 定理
source_synopsis_en: ''
outline: []
parent: result-atiyah-singer
parent_article: result-atiyah-singer
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: 8103e896b71330dd8f731eaa3bd00360a3dc7defa52050316c9fbd18c13e817f
source_character_count: 1617
content_path: cn/topology/section-result-atiyah-singer-1-elliptic-equations-a8c113a.md
relations:
- target: result-atiyah-singer
  type: belongs_to
  label: 归属
  note: “椭圆型方程”是“阿蒂亚–辛格指标定理”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: concept-fourier-transform
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“椭圆型方程”显式引用“傅里叶变换（III.27）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 705
  count: 1
  evidence_en:
  - tal regularity theorem , which is proved using fourier analysis [III.27], states that an elliptic partial differential
    equation (subject to suitable boundary conditions,
- target: section-article-i-3-some-fundamental-mathematical-definitions-5-6-holomorphic-functions-bc85223
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“椭圆型方程”显式引用“Holomorphic Functions（I.3 §5.6）”，聚合 2 次。
  directed: true
  weight: 0.48
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 704
  count: 2
  evidence_en:
  - eral solution g(x + i y) of the second equation, g must be a holomorphic function [I.3 §5.6] of the complex variable z
    = x + i y , and it was already known in the
  - dimensional set of bounded solutions, but liouville’s theorem [I.3 §5.6] in complex analysis asserts that the only bounded
    solutions of the second equation are the
math_content_version: 0.5.0
source_catalog_id: section-result-atiyah-singer-1-elliptic-equations-a8c113a
definition_count: 1
theory_statement_count: 3
formula_count: 7
concept_marker_count: 3
expanded_reference_count: 2
formula_confidence:
  high: 5
  medium: 1
  low: 1
---

# 椭圆型方程

> English: **Elliptic Equations**

## 概览

本节围绕“椭圆型方程”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“阿蒂亚–辛格指标定理”以及拓扑知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**拓扑**
- 原书位置：**V.2 §1**
- 书中页码：**681**
- PDF 页码：**704**
- 作者：**Nigel Higson and John Roe**
- 所属文章：**阿蒂亚–辛格指标定理** / Atiyah–Singer Index Theorem

## 核心问题

- 两个空间是否可连续变形为彼此？
- 怎样构造可计算的不变量？
- 局部结构如何拼成整体？

## 直接联系

- **归属** → **阿蒂亚–辛格指标定理**：“椭圆型方程”是“阿蒂亚–辛格指标定理”之下的原文章节节点。
- **书内交叉引用** → **傅里叶变换**：原书在“椭圆型方程”中显式指向“傅里叶变换”（聚合 1 次）。
- **书内交叉引用** → **全纯函数**：原书在“椭圆型方程”中显式指向“全纯函数”（聚合 2 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# Elliptic Equations：完整数学理论卡

> English: **Elliptic Equations**

## 来源与覆盖

- **原书位置:** V.2 §1
- **数学分支:** topology
- **定义陈述:** 1
- **理论陈述:** 3
- **公式:** 7
- **概念标记:** 3
- **显式引用:** 2

## 严谨定义与定义性陈述

### D1. 椭圆

- **英文术语:** elliptic
- **证据位置:** PDF p.704-705; confidence `medium`

**中文结构化表述：** 当满足以下条件时，称该对象为“椭圆”： its symbol is zero only when ξ = η = 0; thus, the second equation is elliptic but the first is not。

**原文严谨表述：**

> An equation is said to be elliptic if its symbol is zero only when ξ = η = 0; thus, the second equation is elliptic but the first is not.


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. mathematical-expression · PDF p.704 · `high`

$$
\partial x+ \partial f
$$

- **原始转写:** `∂x+ ∂f`
- **英文上下文:** Nigel Higson and John Roe Elliptic Equations ∂x+ i ∂f ∂f
- **转写说明:** clean mathematical typography

### F2. mathematical-expression · PDF p.704 · `high`

$$
\partial x+ i \partial f
$$

- **原始转写:** `∂x+ i ∂f`
- **英文上下文:** Elliptic Equations ∂x+ ∂f ∂f
- **转写说明:** clean mathematical typography

### F3. equation-or-identity · PDF p.704 · `high`

$$
\partial f \partial y= 0
$$

- **原始转写:** `∂f∂y= 0`
- **英文上下文:** ∂x+ i ∂f ∂f and ∂y= 0.
- **转写说明:** clean mathematical typography

### F4. equation-or-identity · PDF p.704 · `high`

$$
\partial y= 0.
$$

- **原始转写:** `∂y= 0.`
- **英文上下文:** ∂y= 0 and √ -1, but their solu-
- **转写说明:** clean mathematical typography

### F5. mathematical-expression · PDF p.705 · `high`

$$
\xi + i\eta
$$

- **原始转写:** `ξ + iη`
- **英文上下文:** for ∂/∂x and iη for ∂/∂y. Thus the symbols of the two equations above are and iξ -η,
- **转写说明:** clean mathematical typography

### F6. mathematical-expression · PDF p.705 · `medium`

$$
\xi -\eta,
$$

- **原始转写:** `ξ -η,`
- **英文上下文:** iξ + iη and respectively. An equation is said to be elliptic if its symbol is zero only when ξ = η = 0; thus, the second
- **转写说明:** fragment, residual prose, or long multi-line expression

### F7. equation-or-identity · PDF p.705 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
\xi = \eta =
```

- **原始转写:** `ξ = η =`
- **英文上下文:** bol is zero only when ξ = η = 0; thus, the second
- **转写说明:** expression appears truncated


## 定理、命题与理论陈述

### T1. 定理 · PDF p.704-705 · `high`

**中文导读：** 这是“Elliptic Equations”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> The Atiyah-Singer index theorem is concerned with the existence and uniqueness of solutions to linear partial differential equations of elliptic type.

### T2. 定理 · PDF p.704-705 · `high`

**中文导读：** 这是“Elliptic Equations”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> For example, the first equation has an infinitedimensional set of bounded solutions, but liouville’s theorem [I.3 §5.6] in complex analysis asserts that the only bounded solutions of the second equation are the constant functions.

### T3. 定理 · PDF p.704-705 · `high`

**中文导读：** 这是“Elliptic Equations”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> The fundamental regularity theorem, which is proved using fourier analysis [III.27], states that an elliptic partial differential equation (subject to suitable boundary conditions, if needed) has a finite-dimensional solution space.


## 数学概念清单

- **symbols — symbols** · PDF p.705
- **椭圆 — elliptic** · PDF p.705
- **regularity 定理 — regularity theorem** · PDF p.705

## 展开的原书交叉引用

### R1. Holomorphic Functions (I.3 §5.6)

- **对应英文:** Holomorphic Functions
- **图谱节点:** `section-article-i-3-some-fundamental-mathematical-definitions-5-6-holomorphic-functions-bc85223`
- **出现次数:** 2
- **证据 PDF 页:** 704
> 原文在 PDF 第 704 页显式引用“Holomorphic Functions（I.3 §5.6）”。

### R2. 傅里叶变换 (III.27)

- **对应英文:** The Fourier Transform
- **图谱节点:** `concept-fourier-transform`
- **出现次数:** 1
- **证据 PDF 页:** 705
> 原文在 PDF 第 705 页显式引用“傅里叶变换（III.27）”。


## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
