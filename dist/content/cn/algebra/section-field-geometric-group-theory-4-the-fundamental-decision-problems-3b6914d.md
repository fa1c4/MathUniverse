---
id: section-field-geometric-group-theory-4-the-fundamental-decision-problems-3b6914d
lang: cn
name: 基本判定问题
name_other: The Fundamental Decision Problems
name_cn: 基本判定问题
name_en: The Fundamental Decision Problems
kind: section
kind_label: 原文章节
branch: algebra
branch_name: 代数
summary: 本节围绕“基本判定问题”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“几何与组合群论”以及代数知识体系中的位置。
summary_cn: 本节围绕“基本判定问题”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“几何与组合群论”以及代数知识体系中的位置。
summary_en: Within “Geometric and Combinatorial Group Theory,” this section develops the topic's definitions, questions, examples,
  and conceptual relationships for “The Fundamental Decision Problems.” It is indexed as part of Algebra and connected to
  the source hierarchy and every explicit cross-reference detected in the book.
intuition: ''
objects:
- 算法的发展
- 存在是
- above 所有三基本问题
key_ideas: []
questions:
- 对象具有怎样的结构？
- 怎样分类对称性？
- 不同结构何时同构？
section: IV.10 §4
book_page: 435
book_page_end: 436
pdf_page: 458
pdf_page_end: 459
author: Martin R. Bridson
status: null
status_cn: null
status_en: null
level: 3
value: 2.45
color: '#f472b6'
keywords:
- 基本判定问题
- The Fundamental Decision Problems
- IV.10 §4
- 几何与组合群论
- Geometric and Combinatorial Group Theory
- 算法的发展
- 存在是
- above 所有三基本问题
source_synopsis_en: ''
outline: []
parent: field-geometric-group-theory
parent_article: field-geometric-group-theory
content_status: deep-source-theory-card
translation_quality: curated
source_kind: problem
source_sha256: 55acb871f7680fba276acf2b448dd1240917279d8e16f006f8d45588ebf22a03
source_character_count: 3867
content_path: cn/algebra/section-field-geometric-group-theory-4-the-fundamental-decision-problems-3b6914d.md
relations:
- target: field-geometric-group-theory
  type: belongs_to
  label: 归属
  note: “基本判定问题”是“几何与组合群论”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: concept-knot-polynomials
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“基本判定问题”显式引用“结多项式（III.44）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 458
  count: 1
  evidence_en:
  - a simple formula for associating with a knot diagram [III.44] a finite presentation of a group. There was one relation
    for each crossing in the diagram and he argued
- target: section-article-i-3-some-fundamental-mathematical-definitions-6-10-riemannian-metrics-47fe301
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“基本判定问题”显式引用“Riemannian Metrics（I.3 §6.10）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 459
  count: 1
  evidence_en:
  - how the study of the large-scale geometry of leastarea disks in riemannian manifolds [I.3 §6.10] is intimately connected
    with the study of the complexity of
math_content_version: 0.5.0
source_catalog_id: section-field-geometric-group-theory-4-the-fundamental-decision-problems-3b6914d
definition_count: 1
theory_statement_count: 3
formula_count: 2
concept_marker_count: 3
expanded_reference_count: 2
formula_confidence:
  high: 2
---

# 基本判定问题

> English: **The Fundamental Decision Problems**

## 概览

本节围绕“基本判定问题”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“几何与组合群论”以及代数知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**代数**
- 原书位置：**IV.10 §4**
- 书中页码：**435**
- PDF 页码：**458**
- 作者：**Martin R. Bridson**
- 所属文章：**几何与组合群论** / Geometric and Combinatorial Group Theory

## 核心问题

- 对象具有怎样的结构？
- 怎样分类对称性？
- 不同结构何时同构？

## 直接联系

- **归属** → **几何与组合群论**：“基本判定问题”是“几何与组合群论”之下的原文章节节点。
- **书内交叉引用** → **结多项式**：原书在“基本判定问题”中显式指向“结多项式”（聚合 1 次）。
- **书内交叉引用** → **黎曼度量**：原书在“基本判定问题”中显式指向“黎曼度量”（聚合 1 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# The Fundamental Decision Problems：完整数学理论卡

> English: **The Fundamental Decision Problems**

## 来源与覆盖

- **原书位置:** IV.10 §4
- **数学分支:** algebra
- **定义陈述:** 1
- **理论陈述:** 3
- **公式:** 2
- **概念标记:** 3
- **显式引用:** 2

## 严谨定义与定义性陈述

### D1. Definition 1

- **英文术语:** Definition 1
- **证据位置:** PDF p.458-459; confidence `medium`

**中文结构化表述：** 的充要条件为：the knot was the unknot: that is, if and only if it could be continuously deformed into a circle。

**原文严谨表述：**

> There was one relation for each crossing in the diagram and he argued that the resulting group would be isomorphic to Z if and only if the knot was the unknot: that is, if and only if it could be continuously deformed into a circle.


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. mathematical-expression · PDF p.458 · `high`

$$
a\frac{-}{1}^{1}a_{3}a\frac{-}{4}^{1}, a_{2}a\frac{-}{3}^{1}a_{1}, a_{3}a\frac{-}{4}^{1}a\frac{-}{2}^{1}, a_{4}a\frac{-}{5}^{1}a_{4}a^{- 1}
$$

- **原始转写:** `a-11a3a4-1, a2a3-1a1, a3a4-1a-21, a4a-51a4a-1`
- **英文上下文:** Why Finitely Presented Groups? The Fundamental Decision Problems 3⟩.
- **转写说明:** clean mathematical typography

### F2. equation-or-identity · PDF p.459 · `high`

$$
S = UTU^{- 1}.
$$

- **原始转写:** `S = UTU-1.`
- **英文上下文:** there is an element U of the group satisfying the relation 3. The isomorphism problem: Given two groups, one is to decide whether they are isomorphic or not (and
- **转写说明:** clean mathematical typography


## 定理、命题与理论陈述

### T1. 公式性陈述 · PDF p.458-459 · `medium`

**中文导读：** 这是“The Fundamental Decision Problems”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> For example, he gave a simple formula for associating with a knot diagram [III.44] a finite presentation of a group.

### T2. 公式性陈述 · PDF p.458-459 · `medium`

**中文导读：** 这是“The Fundamental Decision Problems”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> The identity [word] problem: An element of the group is given as a product of generators.

### T3. 公式性陈述 · PDF p.458-459 · `medium`

**中文导读：** 这是“The Fundamental Decision Problems”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> One is required to give a method whereby it may be decided in a finite number of steps whether this element is the identity or not.


## 数学概念清单

- **算法的发展 — algorithms** · PDF p.459
- **存在是 — there are** · PDF p.459
- **above 所有三基本问题 — above all three fundamental problems** · PDF p.459

## 展开的原书交叉引用

### R1. Riemannian Metrics (I.3 §6.10)

- **对应英文:** Riemannian Metrics
- **图谱节点:** `section-article-i-3-some-fundamental-mathematical-definitions-6-10-riemannian-metrics-47fe301`
- **出现次数:** 1
- **证据 PDF 页:** 459
> 原文在 PDF 第 459 页显式引用“Riemannian Metrics（I.3 §6.10）”。

### R2. 结多项式 (III.44)

- **对应英文:** Knot Polynomials
- **图谱节点:** `concept-knot-polynomials`
- **出现次数:** 1
- **证据 PDF 页:** 458
> 原文在 PDF 第 458 页显式引用“结多项式（III.44）”。


## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
