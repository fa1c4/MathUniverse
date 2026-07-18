---
id: section-application-algorithm-design-3-computational-efficiency-8392edc
lang: cn
name: 计算效率
name_other: Computational Efficiency
name_cn: 计算效率
name_en: Computational Efficiency
kind: section
kind_label: 原文章节
branch: applications
branch_name: 跨学科应用
summary: 本节围绕“计算效率”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“算法设计的数学”以及跨学科应用知识体系中的位置。
summary_cn: 本节围绕“计算效率”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“算法设计的数学”以及跨学科应用知识体系中的位置。
summary_en: Within “The Mathematics of Algorithm Design,” this section focuses on computation, algorithms, efficiency, or
  constructive procedures for “Computational Efficiency.” It is indexed as part of Applications & Interdisciplinary Mathematics
  and connected to the source hierarchy and every explicit cross-reference detected in the book.
intuition: ''
objects:
- 与
- 猜想
key_ideas: []
questions:
- 现实系统如何建模？
- 模型的假设和误差是什么？
- 数学结构如何产生可操作结论？
section: VII.5 §3
book_page: 873
book_page_end: 874
pdf_page: 896
pdf_page_end: 897
author: Jon Kleinberg
status: null
status_cn: null
status_en: null
level: 3
value: 2.45
color: '#84cc16'
keywords:
- 计算效率
- Computational Efficiency
- VII.5 §3
- 算法设计的数学
- The Mathematics of Algorithm Design
- 与
- 猜想
source_synopsis_en: ''
outline: []
parent: application-algorithm-design
parent_article: application-algorithm-design
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: 294578db6d846818456e903628c1e802d7e090e9c9b30ba6b3b2333edeac08fe
source_character_count: 4472
content_path: cn/applications/section-application-algorithm-design-3-computational-efficiency-8392edc.md
relations:
- target: application-algorithm-design
  type: belongs_to
  label: 归属
  note: “计算效率”是“算法设计的数学”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: section-field-computational-complexity-4-reducibility-and-np-completeness-74c409b
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“计算效率”显式引用“Reducibility and NP-Completeness（IV.20 §4）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 897
  count: 1
  evidence_en:
  - that finds an optimal solution to every instance of the TSP.” A theory known as np-completeness [IV.20 §4] provides a
    unifying framework for thinking about such
- target: concept-simplex-algorithm
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“计算效率”显式引用“单纯形算法（III.84）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 897
  count: 1
  evidence_en:
  - versely, there are well-known algorithms (such as the standard simplex method [III.84] for linear programming) that require
    exponential running time on certain
math_content_version: 0.5.0
source_catalog_id: section-application-algorithm-design-3-computational-efficiency-8392edc
definition_count: 2
theory_statement_count: 3
formula_count: 0
concept_marker_count: 2
expanded_reference_count: 2
formula_confidence: {}
---

# 计算效率

> English: **Computational Efficiency**

## 概览

本节围绕“计算效率”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“算法设计的数学”以及跨学科应用知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**跨学科应用**
- 原书位置：**VII.5 §3**
- 书中页码：**873**
- PDF 页码：**896**
- 作者：**Jon Kleinberg**
- 所属文章：**算法设计的数学** / Mathematics of Algorithm Design

## 核心问题

- 现实系统如何建模？
- 模型的假设和误差是什么？
- 数学结构如何产生可操作结论？

## 直接联系

- **归属** → **算法设计的数学**：“计算效率”是“算法设计的数学”之下的原文章节节点。
- **书内交叉引用** → **归约性与 NP 完全性**：原书在“计算效率”中显式指向“归约性与 NP 完全性”（聚合 1 次）。
- **书内交叉引用** → **单纯形算法**：原书在“计算效率”中显式指向“单纯形算法”（聚合 1 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# Computational Efficiency：完整数学理论卡

> English: **Computational Efficiency**

## 来源与覆盖

- **原书位置:** VII.5 §3
- **数学分支:** applications
- **定义陈述:** 2
- **理论陈述:** 3
- **公式:** 0
- **概念标记:** 2
- **显式引用:** 2

## 严谨定义与定义性陈述

### D1. 猜想

- **英文术语:** conjecture
- **证据位置:** PDF p.896-897; confidence `medium`

**中文结构化表述：** “猜想”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> The TSP is a natural candidate for such a conjecture; after decades of failed attempts to find an efficient algorithm for the TSP, one would like to be able to prove a theorem that says, “There is no polynomial-time algorithm that finds an optimal solution to every instance of the TSP.” A theory known as np-completeness [IV.20 §4] provides a unifying framework for thinking about such questions; it shows that a large class of computational problems, containing literally thousands of naturally arising problems (including the TSP), are equivalent with respect to polynomial-time solvability: there is an efficient algorithm for one if and only if there is an efficient algorithm for all.

### D2. Definition 2

- **英文术语:** Definition 2
- **证据位置:** PDF p.896-897; confidence `medium`

**中文结构化表述：** “”的严格含义由下列英文陈述给出。

**原文严谨表述：**

> None of this means that polynomial time is losing its relevance to algorithm design—it is still the standard benchmark for efficiency—but new computing applications tend to push the limits of current definitions, and in the process raise new mathematical problems.


## 完整公式与数学表达式

本条目未检测到可稳定转写的公式。

## 定理、命题与理论陈述

### T1. 猜想 · PDF p.896-897 · `high`

**中文导读：** 这是“Computational Efficiency”条目中的猜想。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> A concrete mathematical formulation of efficiency provides a further benefit: it becomes possible to pose, in a precise way, the conjecture that certain problems cannot be solved by efficient algorithms.

### T2. 猜想 · PDF p.896-897 · `high`

**中文导读：** 这是“Computational Efficiency”条目中的猜想。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> The TSP is a natural candidate for such a conjecture; after decades of failed attempts to find an efficient algorithm for the TSP, one would like to be able to prove a theorem that says, “There is no polynomial-time algorithm that finds an optimal solution to every instance of the TSP.” A theory known as np-completeness [IV.20 §4] provides a unifying framework for thinking about such questions; it shows that a large class of computational problems, containing literally thousands of naturally arising problems (including the TSP), are equivalent with respect to polynomial-time solvability: there is an efficient algorithm for one if and only if there is an efficient algorithm for all.

### T3. 猜想 · PDF p.896-897 · `high`

**中文导读：** 这是“Computational Efficiency”条目中的猜想。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> It is a major open problem to decide whether or not these problems have efficient algorithms; the deeply held sense that they do not has become the P versus NP conjecture , which has begun to appear on lists of the most prominent problems in mathematics.


## 数学概念清单

- **与 — versus** · PDF p.897
- **猜想 — conjecture** · PDF p.897

## 展开的原书交叉引用

### R1. 单纯形算法 (III.84)

- **对应英文:** The Simplex Algorithm
- **图谱节点:** `concept-simplex-algorithm`
- **出现次数:** 1
- **证据 PDF 页:** 897
> 原文在 PDF 第 897 页显式引用“单纯形算法（III.84）”。

### R2. Reducibility and NP-Completeness (IV.20 §4)

- **对应英文:** Reducibility and NP-Completeness
- **图谱节点:** `section-field-computational-complexity-4-reducibility-and-np-completeness-74c409b`
- **出现次数:** 1
- **证据 PDF 页:** 897
> 原文在 PDF 第 897 页显式引用“Reducibility and NP-Completeness（IV.20 §4）”。


## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
