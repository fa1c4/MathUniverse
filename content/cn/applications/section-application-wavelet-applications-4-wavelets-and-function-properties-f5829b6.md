---
id: section-application-wavelet-applications-4-wavelets-and-function-properties-f5829b6
lang: cn
name: 小波与函数性质
name_other: Wavelets and Function Properties
name_cn: 小波与函数性质
name_en: Wavelets and Function Properties
kind: section
kind_label: 原文章节
branch: applications
branch_name: 跨学科应用
summary: 本节围绕“小波与函数性质”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“小波及其应用”以及跨学科应用知识体系中的位置。
summary_cn: 本节围绕“小波与函数性质”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“小波及其应用”以及跨学科应用知识体系中的位置。
summary_en: Within “Wavelets and Applications,” this section develops the topic's definitions, questions, examples, and conceptual
  relationships for “Wavelets and Function Properties.” It is indexed as part of Applications & Interdisciplinary Mathematics
  and connected to the source hierarchy and every explicit cross-reference detected in the book.
intuition: ''
objects:
- Lipschitz 空间
- 线性
- 非线性
key_ideas: []
questions:
- 现实系统如何建模？
- 模型的假设和误差是什么？
- 数学结构如何产生可操作结论？
section: VII.3 §4
book_page: 855
book_page_end: 857
pdf_page: 878
pdf_page_end: 880
author: Ingrid Daubechies
status: null
status_cn: null
status_en: null
level: 3
value: 2.45
color: '#84cc16'
keywords:
- 小波与函数性质
- Wavelets and Function Properties
- VII.3 §4
- 小波及其应用
- Wavelets and Applications
- Lipschitz 空间
- 线性
- 非线性
source_synopsis_en: ''
outline: []
parent: application-wavelet-applications
parent_article: application-wavelet-applications
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: 40502600f20d203d747029bd862cc90c699dd44ba948afe09d651a38a23a6fc6
source_character_count: 6819
content_path: cn/applications/section-application-wavelet-applications-4-wavelets-and-function-properties-f5829b6.md
relations:
- target: application-wavelet-applications
  type: belongs_to
  label: 归属
  note: “小波与函数性质”是“小波及其应用”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: concept-function-spaces
  type: cross_reference
  label: 书内交叉引用
  note: 原书在“小波与函数性质”中显式指向“函数空间”（聚合 1 次）。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 879
  count: 1
math_content_version: 0.5.0
source_catalog_id: section-application-wavelet-applications-4-wavelets-and-function-properties-f5829b6
definition_count: 2
theory_statement_count: 0
formula_count: 8
concept_marker_count: 3
expanded_reference_count: 0
formula_confidence:
  high: 5
  low: 2
  medium: 1
---

# 小波与函数性质

> English: **Wavelets and Function Properties**

## 概览

本节围绕“小波与函数性质”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“小波及其应用”以及跨学科应用知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**跨学科应用**
- 原书位置：**VII.3 §4**
- 书中页码：**855**
- PDF 页码：**878**
- 作者：**Ingrid Daubechies**
- 所属文章：**小波及其应用** / Wavelets and Applications

## 核心问题

- 现实系统如何建模？
- 模型的假设和误差是什么？
- 数学结构如何产生可操作结论？

## 直接联系

- **归属** → **小波及其应用**：“小波与函数性质”是“小波及其应用”之下的原文章节节点。
- **书内交叉引用** → **函数空间**：原书在“小波与函数性质”中显式指向“函数空间”（聚合 1 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# Wavelets and Function Properties：完整数学理论卡

> English: **Wavelets and Function Properties**

## 来源与覆盖

- **原书位置:** VII.3 §4
- **数学分支:** applications
- **定义陈述:** 2
- **理论陈述:** 0
- **公式:** 8
- **概念标记:** 3
- **显式引用:** 0

## 严谨定义与定义性陈述

### D1. 线性

- **英文术语:** linear
- **证据位置:** PDF p.878-880; confidence `high`

**中文结构化表述：** 原文将该对象命名为“线性”；严格条件见英文陈述。

**原文严谨表述：**

> This is called linear approximation, because the collection of all functions of the form A N f is contained in the linear span V N of the first N basis functions.

### D2. 非线性

- **英文术语:** nonlinear
- **证据位置:** PDF p.878-880; confidence `high`

**中文结构化表述：** 原文将该对象命名为“非线性”；严格条件见英文陈述。

**原文严谨表述：**

> For this reason, A N f is called a nonlinear approximation of f.


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. equation-or-identity · PDF p.878 · `high`

$$
x\psi _{j,k} (x) dx = 0
$$

- **原始转写:** `xψj,k(x) dx = 0`
- **英文上下文:** because many regions of an image do not have features more precise terms, this converse statement can be √
- **转写说明:** clean mathematical typography

### F2. mathematical-expression · PDF p.878 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
3)\pi ^{- 1 / 4} (1 -4x^{2})e^{- 2 x 2} ;
```

- **原始转写:** `3)π-1/4(1 -4x2)e-2x2;`
- **英文上下文:** √ 2/ ψ(x) = (2
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F3. equation-or-identity · PDF p.878 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
\psi (x) = (2
```

- **原始转写:** `ψ(x) = (2`
- **英文上下文:** 3)π-1/4(1 -4x2)e-2x2; 2/
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F4. mathematical-expression · PDF p.879 · `medium`

$$
-2 -1-1
$$

- **原始转写:** `-2-1-1`
- **英文上下文:** [MH] ψ
- **转写说明:** fragment, residual prose, or long multi-line expression

### F5. definition · PDF p.879 · `high`

$$
∥f -A_{N} f∥_{2}
$$

- **原始转写:** `∥f -ANf∥2`
- **英文上下文:** ∥f -ANf∥2 as N increases, where AN is defined in
- **转写说明:** clean mathematical typography

### F6. mathematical-expression · PDF p.879 · `high`

$$
\psi ^{[ MH ]}
$$

- **原始转写:** `ψ[MH]`
- **英文上下文:** approximated by finite linear combinations of Mexican hat; the graph of ψ[MH]is at the bottom of the j,l figure. Adding finer scales leads to increased precision. Left:
- **转写说明:** clean mathematical typography

### F7. mathematical-expression · PDF p.879 · `high`

$$
∥f -A_{N} f∥,
$$

- **原始转写:** `∥f -ANf∥,`
- **英文上下文:** by imposing conditions on the decay of ∥f -ANf∥,
- **转写说明:** clean mathematical typography

### F8. inequality · PDF p.879 · `high`

$$
< p < \infty
$$

- **原始转写:** `< p < ∞`
- **英文上下文:** the Lp-spaces with 1 < p < ∞, the sobolev spaces
- **转写说明:** clean mathematical typography


## 定理、命题与理论陈述

本条目未检测到显式定理性陈述。

## 数学概念清单

- **Lipschitz 空间 — Lipschitz spaces** · PDF p.879
- **线性 — linear** · PDF p.879
- **非线性 — nonlinear** · PDF p.879

## 展开的原书交叉引用

本条目没有检测到显式方括号交叉引用。

## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
