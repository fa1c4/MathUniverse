---
id: concept-riemann-zeta
lang: cn
name: 黎曼 ζ 函数
name_other: Riemann Zeta Function
name_cn: 黎曼 ζ 函数
name_en: Riemann Zeta Function
kind: concept
kind_label: 数学概念
branch: number-theory
branch_name: 数论
summary: 由正整数幂倒数构成并可解析延拓的函数，其零点控制素数分布。
summary_cn: 由正整数幂倒数构成并可解析延拓的函数，其零点控制素数分布。
summary_en: Riemann Zeta Function is presented as a central concept associated with Number Theory. The knowledge card records
  its mathematical role, motivating questions, representative structure, and links to neighboring topics.
intuition: ''
objects:
- Dirichlet
- 函数
key_ideas: []
questions:
- 整数解是否存在？
- 素数如何分布？
section: III.80
book_page: 283
book_page_end: 284
pdf_page: 306
pdf_page_end: 307
author: null
status: null
status_cn: null
status_en: null
level: 2
value: 3.2
color: '#facc15'
keywords:
- 黎曼 ζ 函数
- Riemann Zeta Function
- III.80
- 数论
- Number Theory
- Dirichlet
- 函数
source_synopsis_en: Riemann Zeta Function is presented as a central concept associated with Number Theory. The knowledge card
  records its mathematical role, motivating questions, representative structure, and links to neighboring topics.
outline: []
parent: null
parent_article: null
content_status: deep-source-theory-card
translation_quality: curated
source_kind: null
source_sha256: 1738013bd1662a7496fdbc2604ea7edea0aceb9c8d8dc5803066300fb45c11b3
source_character_count: null
content_path: cn/number-theory/concept-riemann-zeta.md
relations:
- target: branch-number-theory
  type: belongs_to
  label: 归属
  note: 黎曼 ζ 函数在本图中主要归入数论。
  directed: true
  weight: 0.55
  hidden: true
  layer: curated
- target: field-analytic-number-theory
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“黎曼 ζ 函数”显式引用“解析数论（IV.2）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 307
  count: 1
  evidence_en:
  - about the Riemann zeta function itself, see analytic number theory [IV.2]. Some more sophisticated zeta functions are
    described in the weil conjectures
- target: result-fundamental-arithmetic
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“黎曼 ζ 函数”显式引用“算术基本定理（V.14）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 306
  count: 1
  evidence_en:
  - uct, and using the fundamental theorem of arithmetic [V.14]. Deeper connections were discovered by
- target: section-article-i-3-some-fundamental-mathematical-definitions-5-6-holomorphic-functions-bc85223
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“黎曼 ζ 函数”显式引用“Holomorphic Functions（I.3 §5.6）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 306
  count: 1
  evidence_en:
  - ever, because the resulting function is holomorphic [I.3 §5.6], it is possible to extend the definition by means of analytic
    continuation. The result is a func-
- target: concept-l-functions
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“黎曼 ζ 函数”显式引用“L 函数（III.47）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 307
  count: 1
  evidence_en:
  - functions are described in the weil conjectures [V.35]. See also L -functions [III.47]. III.81
- target: section-field-analytic-number-theory-3-the-analysis-in-analytic-number-theory-2e2ebee
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“黎曼 ζ 函数”显式引用“The “Analysis” in Analytic Number Theory（IV.2 §3）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 307
  count: 1
  evidence_en:
  - riemann [VI.49], who formulated the famous riemann hypothesis [IV.2 §3]. The Riemann zeta function is just one of a family
- target: result-weil
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“黎曼 ζ 函数”显式引用“Weil 猜想（V.35）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 307
  count: 1
  evidence_en:
  - functions are described in the weil conjectures [V.35]. See also L -functions [III.47]. III.81
math_content_version: 0.5.0
source_catalog_id: concept-riemann-zeta
definition_count: 1
theory_statement_count: 2
formula_count: 3
concept_marker_count: 2
expanded_reference_count: 6
formula_confidence:
  high: 3
---

# 黎曼 ζ 函数

> English: **Riemann Zeta Function**

## 概览

由正整数幂倒数构成并可解析延拓的函数，其零点控制素数分布。

## 知识地图坐标

- 类型：**数学概念**
- 分支：**数论**
- 原书位置：**III.80**
- 书中页码：**283**
- PDF 页码：**306**

## 核心问题

- 整数解是否存在？
- 素数如何分布？

## 直接联系

- **归属** → **数论**：黎曼 ζ 函数在本图中主要归入数论。
- **书内交叉引用** → **解析数论**：原书在“黎曼 ζ 函数”中显式指向“解析数论”（聚合 1 次）。
- **书内交叉引用** → **算术基本定理**：原书在“黎曼 ζ 函数”中显式指向“算术基本定理”（聚合 1 次）。
- **书内交叉引用** → **全纯函数**：原书在“黎曼 ζ 函数”中显式指向“全纯函数”（聚合 1 次）。
- **书内交叉引用** → **L 函数**：原书在“黎曼 ζ 函数”中显式指向“L 函数”（聚合 1 次）。
- **书内交叉引用** → **解析数论中的“分析”**：原书在“黎曼 ζ 函数”中显式指向“解析数论中的“分析””（聚合 1 次）。
- **书内交叉引用** → **Weil 猜想**：原书在“黎曼 ζ 函数”中显式指向“Weil 猜想”（聚合 1 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# 黎曼 ζ 函数：完整数学理论卡

> English: **The Riemann Zeta Function**

## 来源与覆盖

- **原书位置:** III.80
- **数学分支:** number-theory
- **定义陈述:** 1
- **理论陈述:** 2
- **公式:** 3
- **概念标记:** 2
- **显式引用:** 6

## 严谨定义与定义性陈述

### D1. Definition 1

- **英文术语:** Definition 1
- **证据位置:** PDF p.306-307; confidence `medium`

**中文结构化表述：** “”的严格含义由下列英文陈述给出。

**原文严谨表述：**

> However, because the resulting function is holomorphic [I.3 §5.6], it is possible to extend the definition by means of analytic continuation.


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. equation-or-identity · PDF p.306 · `high`

$$
\frac{\infty}{n}_{= 1} n^{- s}
$$

- **原始转写:** `∞n=1n-s`
- **英文上下文:** connected to analytic functions, since the real part of an The Riemann Zeta Function (1 -p-s)-1.
- **转写说明:** clean mathematical typography

### F2. inequality · PDF p.306 · `high`

$$
(s) > 1
$$

- **原始转写:** `(s) > 1`
- **英文上下文:** connected to analytic functions, since the real part of an The Riemann Zeta Function (1 -p-s)-1.
- **转写说明:** clean mathematical typography

### F3. equation-or-identity · PDF p.306 · `high`

$$
\zeta (s) = (1 -p^{- s} )^{- 1}.
$$

- **原始转写:** `ζ(s) =(1 -p-s)-1.`
- **英文上下文:** n=1n-s. The condition that Re(s) > 1 p
- **转写说明:** clean mathematical typography


## 定理、命题与理论陈述

### T1. 公式性陈述 · PDF p.306-307 · `medium`

**中文导读：** 这是“黎曼 ζ 函数”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> A first clue to why this function is related to the distribution of primes is Euler’s product formula : (1 - p - s) - 1. ζ(s) = p Here, the product on the right-hand side is over all primes.

### T2. 定理 · PDF p.306-307 · `high`

**中文导读：** 这是“黎曼 ζ 函数”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> The formula can be proved by writing (1 - p - s) - 1 as 1 + p - s + p - 2 s +· · ·, expanding out the product, and using the fundamental theorem of arithmetic [V.14].


## 数学概念清单

- **Dirichlet — Dirichlet** · PDF p.307
- **函数 — -functions** · PDF p.307

## 展开的原书交叉引用

### R1. Holomorphic Functions (I.3 §5.6)

- **对应英文:** Holomorphic Functions
- **图谱节点:** `section-article-i-3-some-fundamental-mathematical-definitions-5-6-holomorphic-functions-bc85223`
- **出现次数:** 1
- **证据 PDF 页:** 306
> 原文在 PDF 第 306 页显式引用“Holomorphic Functions（I.3 §5.6）”。

### R2. L 函数 (III.47)

- **对应英文:** L-Functions
- **图谱节点:** `concept-l-functions`
- **出现次数:** 1
- **证据 PDF 页:** 307
> 原文在 PDF 第 307 页显式引用“L 函数（III.47）”。

### R3. 解析数论 (IV.2)

- **对应英文:** Analytic Number Theory
- **图谱节点:** `field-analytic-number-theory`
- **出现次数:** 1
- **证据 PDF 页:** 307
> 原文在 PDF 第 307 页显式引用“解析数论（IV.2）”。

### R4. The “Analysis” in Analytic Number Theory (IV.2 §3)

- **对应英文:** The “Analysis” in Analytic Number Theory
- **图谱节点:** `section-field-analytic-number-theory-3-the-analysis-in-analytic-number-theory-2e2ebee`
- **出现次数:** 1
- **证据 PDF 页:** 307
> 原文在 PDF 第 307 页显式引用“The “Analysis” in Analytic Number Theory（IV.2 §3）”。

### R5. 算术基本定理 (V.14)

- **对应英文:** The Fundamental Theorem of Arithmetic
- **图谱节点:** `result-fundamental-arithmetic`
- **出现次数:** 1
- **证据 PDF 页:** 306
> 原文在 PDF 第 306 页显式引用“算术基本定理（V.14）”。

### R6. Weil 猜想 (V.35)

- **对应英文:** The Weil Conjectures
- **图谱节点:** `result-weil`
- **出现次数:** 1
- **证据 PDF 页:** 307
> 原文在 PDF 第 307 页显式引用“Weil 猜想（V.35）”。


## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
