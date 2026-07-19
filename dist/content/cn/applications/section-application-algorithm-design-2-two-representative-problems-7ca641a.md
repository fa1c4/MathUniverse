---
id: section-application-algorithm-design-2-two-representative-problems-7ca641a
lang: cn
name: 两个代表性问题
name_other: Two Representative Problems
name_cn: 两个代表性问题
name_en: Two Representative Problems
kind: section
kind_label: 原文章节
branch: applications
branch_name: 跨学科应用
summary: 本节围绕“两个代表性问题”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“算法设计的数学”以及跨学科应用知识体系中的位置。
summary_cn: 本节围绕“两个代表性问题”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“算法设计的数学”以及跨学科应用知识体系中的位置。
summary_en: Within “The Mathematics of Algorithm Design,” this section develops the topic's definitions, questions, examples,
  and conceptual relationships for “Two Representative Problems.” It is indexed as part of Applications & Interdisciplinary
  Mathematics and connected to the source hierarchy and every explicit cross-reference detected in the book.
intuition: ''
objects:
- traveling salesman prob
- lem
- minimum spanning tree
- 问题
- brute-force 搜索
- 多项式 time
- 若干
key_ideas: []
questions:
- 现实系统如何建模？
- 模型的假设和误差是什么？
- 数学结构如何产生可操作结论？
section: VII.5 §2
book_page: 872
book_page_end: 873
pdf_page: 895
pdf_page_end: 896
author: Jon Kleinberg
status: null
status_cn: null
status_en: null
level: 3
value: 2.45
color: '#84cc16'
keywords:
- 两个代表性问题
- Two Representative Problems
- VII.5 §2
- 算法设计的数学
- The Mathematics of Algorithm Design
- traveling salesman prob
- lem
- minimum spanning tree
- 问题
- brute-force 搜索
- 多项式 time
- 若干
source_synopsis_en: ''
outline: []
parent: application-algorithm-design
parent_article: application-algorithm-design
content_status: deep-source-theory-card
translation_quality: curated
source_kind: problem
source_sha256: 34a23f9b4407e33c9154bc0bcd516fefe37b677f7892576a6ec8b6c051a7a99d
source_character_count: 7035
content_path: cn/applications/section-application-algorithm-design-2-two-representative-problems-7ca641a.md
relations:
- target: application-algorithm-design
  type: belongs_to
  label: 归属
  note: “两个代表性问题”是“算法设计的数学”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
math_content_version: 0.5.0
source_catalog_id: section-application-algorithm-design-2-two-representative-problems-7ca641a
definition_count: 1
theory_statement_count: 1
formula_count: 3
concept_marker_count: 7
expanded_reference_count: 0
formula_confidence:
  medium: 1
  high: 2
---

# 两个代表性问题

> English: **Two Representative Problems**

## 概览

本节围绕“两个代表性问题”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“算法设计的数学”以及跨学科应用知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**跨学科应用**
- 原书位置：**VII.5 §2**
- 书中页码：**872**
- PDF 页码：**895**
- 作者：**Jon Kleinberg**
- 所属文章：**算法设计的数学** / Mathematics of Algorithm Design

## 核心问题

- 现实系统如何建模？
- 模型的假设和误差是什么？
- 数学结构如何产生可操作结论？

## 直接联系

- **归属** → **算法设计的数学**：“两个代表性问题”是“算法设计的数学”之下的原文章节节点。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# Two Representative Problems：完整数学理论卡

> English: **Two Representative Problems**

## 来源与覆盖

- **原书位置:** VII.5 §2
- **数学分支:** applications
- **定义陈述:** 1
- **理论陈述:** 1
- **公式:** 3
- **概念标记:** 7
- **显式引用:** 0

## 严谨定义与定义性陈述

### D1. 问题

- **英文术语:** problem
- **证据位置:** PDF p.895-896; confidence `high`

**中文结构化表述：** “问题”按英文陈述中的等式、集合或公理条件定义。

**原文严谨表述：**

> The first in this pair is the traveling salesman problem (TSP), which is defined as follows.


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. definition · PDF p.896 · `medium`

$$
(n -1)(n -2)
$$

- **原始转写:** `(n -1)(n -2)`
- **英文上下文:** defines a tour, so we need to consider (n -1)(n -2)
- **转写说明:** fragment, residual prose, or long multi-line expression

### F2. definition · PDF p.896 · `high`

$$
(n -3) \cdot \cdot \cdot (3)(2)(1) = (n -1)
$$

- **原始转写:** `(n -3) · · · (3)(2)(1) = (n -1)`
- **英文上下文:** defines a tour, so we need to consider (n -1)(n -2) described algorithms in words, and made claims about their performance that could be stated and proved as for n = 30 cities, this is an astronomically large quan-
- **转写说明:** clean mathematical typography

### F3. equation-or-identity · PDF p.896 · `high`

$$
(2n)^{2} = 4n^{2}
$$

- **原始转写:** `(2n)2= 4n2`
- **英文上下文:** size n, then it requires at most (2n)2= 4n2steps on
- **转写说明:** clean mathematical typography


## 定理、命题与理论陈述

### T1. 定理 · PDF p.895-896 · `high`

**中文导读：** 这是“Two Representative Problems”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> In other words, one can prove a theorem that says, essentially, “On every input, the algorithm just described produces an optimal solution.” The payoff from this theorem is that we now have a way to compute an optimal road network by an algorithm that is much, much more efficient than brute-force search: it simply needs to sort the pairs of cities by their distances, and then make a single pass through this sorted list to decide which roads to build.


## 数学概念清单

- **traveling salesman prob — traveling salesman prob-** · PDF p.895
- **lem — lem** · PDF p.895
- **minimum spanning tree — minimum spanning tree** · PDF p.895
- **问题 — problem** · PDF p.895
- **brute-force 搜索 — brute-force search** · PDF p.896
- **多项式 time — polynomial time** · PDF p.896
- **若干 — some** · PDF p.896

## 展开的原书交叉引用

本条目没有检测到显式方括号交叉引用。

## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
