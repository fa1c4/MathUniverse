---
id: section-method-experimental-math-5-a-score-for-sloane-s-database-97b51c2
lang: cn
name: Sloane 数据库的一次得分
name_other: A Score for Sloane’s Database
name_cn: Sloane 数据库的一次得分
name_en: A Score for Sloane’s Database
kind: section
kind_label: 原文章节
branch: foundations
branch_name: 基础、逻辑与集合
summary: 本节围绕“Sloane 数据库的一次得分”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“实验数学”以及基础、逻辑与集合知识体系中的位置。
summary_cn: 本节围绕“Sloane 数据库的一次得分”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“实验数学”以及基础、逻辑与集合知识体系中的位置。
summary_en: 'Within “Mathematics: An Experimental Science,” this section develops the topic''s definitions, questions, examples,
  and conceptual relationships for “A Score for Sloane’s Database.” It is indexed as part of Foundations, Logic & Set Theory
  and connected to the source hierarchy and every explicit cross-reference detected in the book.'
intuition: ''
objects:
- MathWorld
- plane 分拆
key_ideas: []
questions:
- 哪些命题能够被证明？
- 公理之间是否相容或独立？
- 无限对象应如何组织？
section: VIII.5 §5
book_page: 997
book_page_end: 997
pdf_page: 1020
pdf_page_end: 1020
author: Herbert S. Wilf
status: null
status_cn: null
status_en: null
level: 3
value: 2.45
color: '#a78bfa'
keywords:
- Sloane 数据库的一次得分
- A Score for Sloane’s Database
- VIII.5 §5
- 实验数学
- 'Mathematics: An Experimental Science'
- MathWorld
- plane 分拆
source_synopsis_en: ''
outline: []
parent: method-experimental-math
parent_article: method-experimental-math
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: cb46086eb770fea632f910f7a47dca0fa7709081ef5e9c9b423456bb722c1e4b
source_character_count: 2662
content_path: cn/foundations/section-method-experimental-math-5-a-score-for-sloane-s-database-97b51c2.md
relations:
- target: method-experimental-math
  type: belongs_to
  label: 归属
  note: “Sloane 数据库的一次得分”是“实验数学”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
math_content_version: 0.5.0
source_catalog_id: section-method-experimental-math-5-a-score-for-sloane-s-database-97b51c2
definition_count: 2
theory_statement_count: 3
formula_count: 12
concept_marker_count: 2
expanded_reference_count: 0
formula_confidence:
  high: 10
  medium: 1
  low: 1
---

# Sloane 数据库的一次得分

> English: **A Score for Sloane’s Database**

## 概览

本节围绕“Sloane 数据库的一次得分”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“实验数学”以及基础、逻辑与集合知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**基础、逻辑与集合**
- 原书位置：**VIII.5 §5**
- 书中页码：**997**
- PDF 页码：**1020**
- 作者：**Herbert S. Wilf**
- 所属文章：**实验数学** / Mathematics as an Experimental Science

## 核心问题

- 哪些命题能够被证明？
- 公理之间是否相容或独立？
- 无限对象应如何组织？

## 直接联系

- **归属** → **实验数学**：“Sloane 数据库的一次得分”是“实验数学”之下的原文章节节点。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# A Score for Sloane’s Database：完整数学理论卡

> English: **A Score for Sloane’s Database**

## 来源与覆盖

- **原书位置:** VIII.5 §5
- **数学分支:** foundations
- **定义陈述:** 2
- **理论陈述:** 3
- **公式:** 12
- **概念标记:** 2
- **显式引用:** 0

## 严谨定义与定义性陈述

### D1. Definition 1

- **英文术语:** Definition 1
- **证据位置:** PDF p.1020; confidence `medium`

**中文结构化表述：** “”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> Then 1 ⩾ 1 n trace (A) (since all A i,i ⩽ 1) = 1 n (λ 1 + λ 2 + · · · + λ n) ⩾ (λ 1 λ 2 · · · λ n) 1 /n = (det A) 1 /n ⩾ 1, in which the third line uses the arithmetic-geometric mean inequality, and the last line uses the fact that det A is a positive integer.

### D2. Definition 2

- **英文术语:** Definition 2
- **证据位置:** PDF p.1020; confidence `medium`

**中文结构化表述：** “”的严格含义由下列英文陈述给出。

**原文严谨表述：**

> Since the arithmetic and geometric means of the eigenvalues are equal, the eigenvalues are all equal, and in fact all λ i (A) = 1.


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. matrix · PDF p.1020 · `high`

$$
A = I +B
$$

- **原始转写:** `A = I +B`
- **英文上下文:** zero diagonal. Then A = I +B is a 0-1 matrix with posi-
- **转写说明:** clean mathematical typography

### F2. equation-or-identity · PDF p.1020 · `high`

$$
(\text{for} n = 1, 2,..., 5).
$$

- **原始转写:** `(for n = 1, 2,..., 5).`
- **英文上下文:** encyclopedia! 1, 3, 25, 543, 29 281 Upon looking up this sequence in Sloane’s database, Weisstein found, interestingly, that this sequence is
- **转写说明:** clean mathematical typography

### F3. mathematical-expression · PDF p.1020 · `high`

$$
M_{n}(\mu )
$$

- **原始转写:** `Mn(μ)`
- **英文上下文:** It turns out that det Mn(μ) can be expressed neatly
- **转写说明:** clean mathematical typography

### F4. mathematical-expression · PDF p.1020 · `high`

$$
{\lambda _{i}}^{n}
$$

- **原始转写:** `{λi}n`
- **英文上下文:** To prove this, let {λi}n
- **转写说明:** clean mathematical typography

### F5. equation-or-identity · PDF p.1020 · `high`

$$
i=1
$$

- **原始转写:** `i=1`
- **英文上下文:** as a product, namely as To prove this, let {λi}n Then 1 ⩾1
- **转写说明:** clean mathematical typography

### F6. mathematical-expression · PDF p.1020 · `medium`

$$
ntrace(A)
$$

- **原始转写:** `ntrace(A)`
- **英文上下文:** Then 1 ⩾1 (since all Ai,i ⩽1) in which
- **转写说明:** fragment, residual prose, or long multi-line expression

### F7. inequality · PDF p.1020 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
A_{i,i} \le 1)
```

- **原始转写:** `Ai,i ⩽1)`
- **英文上下文:** 1 ⩾1 ntrace(A) in which =1
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F8. inequality · PDF p.1020 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
\ge (\lambda n(\lambda _{1}\lambda _{2}^{1} + \cdot \cdot \cdot \lambda ^{2} \lambda + \cdot \cdot \cdot +_{n})_{1 /n} \lambda ^{n})
```

- **原始转写:** `⩾(λn(λ1λ12 + · · · λ2 λ + · · · +n)1/n λn)`
- **英文上下文:** in which =1 and (x)j is the rising factorial x(x + 1) · · · (x + j -1). = (det A)1/n
- **转写说明:** clean mathematical typography

### F9. mathematical-expression · PDF p.1020 · `high`

$$
x(x + 1) \cdot \cdot \cdot (x + j -1).
$$

- **原始转写:** `x(x + 1) · · · (x + j -1).`
- **英文上下文:** n(λ1 + λ2 + · · · + λn) ⩾(λ1λ2 · · · λn)1/n = (det A)1/n The strategy of Andrews’s proof is elegant in concep-
- **转写说明:** clean mathematical typography

### F10. mathematical-expression · PDF p.1020 · `high`

$$
(x)_{j}
$$

- **原始转写:** `(x)j`
- **英文上下文:** n(λ1 + λ2 + · · · + λn) ⩾(λ1λ2 · · · λn)1/n = (det A)1/n The strategy of Andrews’s proof is elegant in concep-
- **转写说明:** clean mathematical typography

### F11. inequality · PDF p.1020 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
=\ge (1\det, A)^{1 /n}
```

- **原始转写:** `=⩾ (1det, A)1/n`
- **英文上下文:** ⩾(λ1λ2 · · · λn)1/n and (x)j is the rising factorial x(x + 1) · · · (x + j -1). tion and difficult in execution: we are going to find an upper triangular matrix En(μ), whose diagonal entries
- **转写说明:** clean mathematical typography

### F12. matrix · PDF p.1020 · `high`

$$
E_{n}(\mu )
$$

- **原始转写:** `En(μ)`
- **英文上下文:** upper triangular matrix En(μ), whose diagonal entries
- **转写说明:** clean mathematical typography


## 定理、命题与理论陈述

### T1. 猜想 · PDF p.1020 · `high`

**中文导读：** 这是“A Score for Sloane’s Database”条目中的猜想。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> The latter sequence counts vertex-labeled acyclic directed graphs (“digraphs”) of n vertices, and so Weisstein’s conjecture was born: [T]he number of vertex-labeled acyclic digraphs of n vertices is equal to the number of n × n 0-1 matrices whose eigenvalues are all real and positive.

### T2. 猜想 · PDF p.1020 · `high`

**中文导读：** 这是“A Score for Sloane’s Database”条目中的猜想。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> This conjecture was proved in McKay et al.

### T3. 猜想 · PDF p.1020 · `high`

**中文导读：** 这是“A Score for Sloane’s Database”条目中的猜想。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> The proof of the conjecture itself works by finding an explicit bijection between the two sets that are being counted.


## 数学概念清单

- **MathWorld — MathWorld** · PDF p.1020
- **plane 分拆 — plane partitions** · PDF p.1020

## 展开的原书交叉引用

本条目没有检测到显式方括号交叉引用。

## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
