---
id: section-field-numerical-analysis-1-the-need-for-numerical-computation-a3c578b
lang: cn
name: 数值计算的必要性
name_other: The Need for Numerical Computation
name_cn: 数值计算的必要性
name_en: The Need for Numerical Computation
kind: section
kind_label: 原文章节
branch: computation
branch_name: 计算、算法与数值
summary: 本节围绕“数值计算的必要性”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“数值分析”以及计算、算法与数值知识体系中的位置。
summary_cn: 本节围绕“数值计算的必要性”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“数值分析”以及计算、算法与数值知识体系中的位置。
summary_en: Within “Numerical Analysis,” this section focuses on computation, algorithms, efficiency, or constructive procedures
  for “The Need for Numerical Computation.” It is indexed as part of Computation, Algorithms & Numerics and connected to the
  source hierarchy and every explicit cross-reference detected in the book.
intuition: ''
objects:
- 算法的发展
- Math
- 计算的ematics
- Numerische Mathe
- matik
- 近似理论
key_ideas: []
questions:
- 问题是否可计算？
- 算法需要多少时间和空间？
- 近似误差是否稳定？
section: IV.21 §1
book_page: 604
book_page_end: 605
pdf_page: 627
pdf_page_end: 628
author: Lloyd N. Trefethen
status: null
status_cn: null
status_en: null
level: 3
value: 2.45
color: '#8b5cf6'
keywords:
- 数值计算的必要性
- The Need for Numerical Computation
- IV.21 §1
- 数值分析
- Numerical Analysis
- 算法的发展
- Math
- 计算的ematics
- Numerische Mathe
- matik
- 近似理论
source_synopsis_en: ''
outline: []
parent: field-numerical-analysis
parent_article: field-numerical-analysis
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: c7e15d7547608ee6561505c85bfbabdd23bccdfc527cee4e4f0ffb1dd651e7e5
source_character_count: 4696
content_path: cn/computation/section-field-numerical-analysis-1-the-need-for-numerical-computation-a3c578b.md
relations:
- target: field-numerical-analysis
  type: belongs_to
  label: 归属
  note: “数值计算的必要性”是“数值分析”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: section-article-i-3-some-fundamental-mathematical-definitions-4-3-eigenvalues-and-eigenvectors-49008f3
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“数值计算的必要性”显式引用“Eigenvalues and Eigenvectors（I.3 §4.3）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 627
  count: 1
  evidence_en:
  - generally be solved in this manner. (iv) Find an eigenvalue [I.3 §4.3] of an n × n matrix. (v) Minimize a function of
    several variables.
- target: result-quintic
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“数值计算的必要性”显式引用“五次方程不可根式求解（V.21）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 627
  count: 1
  evidence_en:
  - more than 250 years later; see the insolubility of the quintic [V.21] for more details). Thus, in a certain philosophical
    sense the root-finding problems for
math_content_version: 0.5.0
source_catalog_id: section-field-numerical-analysis-1-the-need-for-numerical-computation-a3c578b
definition_count: 1
theory_statement_count: 5
formula_count: 2
concept_marker_count: 6
expanded_reference_count: 2
formula_confidence:
  high: 2
---

# 数值计算的必要性

> English: **The Need for Numerical Computation**

## 概览

本节围绕“数值计算的必要性”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“数值分析”以及计算、算法与数值知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**计算、算法与数值**
- 原书位置：**IV.21 §1**
- 书中页码：**604**
- PDF 页码：**627**
- 作者：**Lloyd N. Trefethen**
- 所属文章：**数值分析** / Numerical Analysis

## 核心问题

- 问题是否可计算？
- 算法需要多少时间和空间？
- 近似误差是否稳定？

## 直接联系

- **归属** → **数值分析**：“数值计算的必要性”是“数值分析”之下的原文章节节点。
- **书内交叉引用** → **特征值与特征向量**：原书在“数值计算的必要性”中显式指向“特征值与特征向量”（聚合 1 次）。
- **书内交叉引用** → **五次方程不可根式求解**：原书在“数值计算的必要性”中显式指向“五次方程不可根式求解”（聚合 1 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# The Need for Numerical Computation：完整数学理论卡

> English: **The Need for Numerical Computation**

## 来源与覆盖

- **原书位置:** IV.21 §1
- **数学分支:** computation
- **定义陈述:** 1
- **理论陈述:** 5
- **公式:** 2
- **概念标记:** 6
- **显式引用:** 2

## 严谨定义与定义性陈述

### D1. 算法的发展

- **英文术语:** algorithms
- **证据位置:** PDF p.627-628; confidence `medium`

**中文结构化表述：** “算法的发展”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> Numerical analysis is the study of algorithms for solving the problems of continuous mathematics, by which we mean problems involving real or complex variables.


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. equation-or-identity · PDF p.627 · `high`

$$
p(z) = c_{0} + c_{1}z + c_{2}z^{2} + c_{3}z^{3} + c_{4}z^{4},
$$

- **原始转写:** `p(z) = c0 + c1z + c2z2+ c3z3+ c4z4,`
- **英文上下文:** approximate solutions by an elementary example. Suppose we have one polynomial of degree 4, and another of degree 5, q(z) = d0 + d1z + d2z2+ d3z3+ d4z4+ d5z5.
- **转写说明:** clean mathematical typography

### F2. equation-or-identity · PDF p.627 · `high`

$$
q(z) = d_{0} + d_{1}z + d_{2}z^{2} + d_{3}z^{3} + d_{4}z^{4} + d_{5}z^{5}.
$$

- **原始转写:** `q(z) = d0 + d1z + d2z2+ d3z3+ d4z4+ d5z5.`
- **英文上下文:** p(z) = c0 + c1z + c2z2+ c3z3+ c4z4, and another of degree 5, It is well-known that there is an explicit formula that expresses the roots of p in terms of radicals (discov-
- **转写说明:** clean mathematical typography


## 定理、命题与理论陈述

### T1. 理论陈述 · PDF p.627-628 · `medium`

**中文导读：** 这是“The Need for Numerical Computation”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> It is often noted that the scientific revolution was set in motion when Galileo and others made it a principle that everything must be measured.

### T2. 公式性陈述 · PDF p.627-628 · `medium`

**中文导读：** 这是“The Need for Numerical Computation”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> In most cases the job could not be done even in principle by formulas, for most mathematical problems cannot be solved by a finite sequence of elementary operations.

### T3. 公式性陈述 · PDF p.627-628 · `medium`

**中文导读：** 这是“The Need for Numerical Computation”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> It is well-known that there is an explicit formula that expresses the roots of p in terms of radicals (discovered by Ferrari around 1540), but no such formula for the roots of q (as shown by Ruffini and abel [VI.33] more than 250 years later; see the insolubility of the quintic [V.21] for more details).

### T4. 公式性陈述 · PDF p.627-628 · `medium`

**中文导读：** 这是“The Need for Numerical Computation”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Did the computer use an explicit formula?

### T5. 理论陈述 · PDF p.627-628 · `medium`

**中文导读：** 这是“The Need for Numerical Computation”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Here are three more examples of problems that can be solved in principle by a finite sequence of elementary operations, like finding the roots of p.


## 数学概念清单

- **算法的发展 — algorithms** · PDF p.627
- **Math — Math-** · PDF p.628
- **计算的ematics — ematics of Computation** · PDF p.628
- **Numerische Mathe — Numerische Mathe-** · PDF p.628
- **matik — matik** · PDF p.628
- **近似理论 — approximation theory** · PDF p.628

## 展开的原书交叉引用

### R1. Eigenvalues and Eigenvectors (I.3 §4.3)

- **对应英文:** Eigenvalues and Eigenvectors
- **图谱节点:** `section-article-i-3-some-fundamental-mathematical-definitions-4-3-eigenvalues-and-eigenvectors-49008f3`
- **出现次数:** 1
- **证据 PDF 页:** 627
> 原文在 PDF 第 627 页显式引用“Eigenvalues and Eigenvectors（I.3 §4.3）”。

### R2. 五次方程不可根式求解 (V.21)

- **对应英文:** The Insolubility of the Quintic
- **图谱节点:** `result-quintic`
- **出现次数:** 1
- **证据 PDF 页:** 627
> 原文在 PDF 第 627 页显式引用“五次方程不可根式求解（V.21）”。


## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
