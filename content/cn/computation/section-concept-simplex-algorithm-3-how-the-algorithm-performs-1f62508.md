---
id: section-concept-simplex-algorithm-3-how-the-algorithm-performs-1f62508
lang: cn
name: 算法的性能
name_other: How the Algorithm Performs
name_cn: 算法的性能
name_en: How the Algorithm Performs
kind: section
kind_label: 原文章节
branch: computation
branch_name: 计算、算法与数值
summary: 本节围绕“算法的性能”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“单纯形算法”以及计算、算法与数值知识体系中的位置。
summary_cn: 本节围绕“算法的性能”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“单纯形算法”以及计算、算法与数值知识体系中的位置。
summary_en: Within “The Simplex Algorithm,” this section focuses on computation, algorithms, efficiency, or constructive procedures
  for “How the Algorithm Performs.” It is indexed as part of Computation, Algorithms & Numerics and connected to the source
  hierarchy and every explicit cross-reference detected in the book.
intuition: ''
objects:
- ellipsoid 算法
- 线性规划与Extensions
- Combinatorica
- Soviet 数学 Doklady
- Inequalities III
- See
key_ideas: []
questions:
- 问题是否可计算？
- 算法需要多少时间和空间？
- 近似误差是否稳定？
section: III.84 §3
book_page: 289
book_page_end: 290
pdf_page: 312
pdf_page_end: 313
author: Richard Weber
status: null
status_cn: null
status_en: null
level: 3
value: 2.45
color: '#8b5cf6'
keywords:
- 算法的性能
- How the Algorithm Performs
- III.84 §3
- 单纯形算法
- The Simplex Algorithm
- ellipsoid 算法
- 线性规划与Extensions
- Combinatorica
- Soviet 数学 Doklady
- Inequalities III
- See
source_synopsis_en: ''
outline: []
parent: concept-simplex-algorithm
parent_article: concept-simplex-algorithm
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: d1a43b91853922e6cd73d735fca46d631a2b3f03bd2c81f044abd1802e55c08d
source_character_count: 3377
content_path: cn/computation/section-concept-simplex-algorithm-3-how-the-algorithm-performs-1f62508.md
relations:
- target: concept-simplex-algorithm
  type: belongs_to
  label: 归属
  note: “算法的性能”是“单纯形算法”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: concept-waves-solitons
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“算法的性能”显式引用“线性与非线性波、孤子（III.49）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 313
  count: 1
  evidence_en:
  - See linear and nonlinear waves and solitons [III.49]
math_content_version: 0.5.0
source_catalog_id: section-concept-simplex-algorithm-3-how-the-algorithm-performs-1f62508
definition_count: 0
theory_statement_count: 2
formula_count: 1
concept_marker_count: 6
expanded_reference_count: 1
formula_confidence:
  low: 1
---

# 算法的性能

> English: **How the Algorithm Performs**

## 概览

本节围绕“算法的性能”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“单纯形算法”以及计算、算法与数值知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**计算、算法与数值**
- 原书位置：**III.84 §3**
- 书中页码：**289**
- PDF 页码：**312**
- 作者：**Richard Weber**
- 所属文章：**单纯形算法** / Simplex Algorithm

## 核心问题

- 问题是否可计算？
- 算法需要多少时间和空间？
- 近似误差是否稳定？

## 直接联系

- **归属** → **单纯形算法**：“算法的性能”是“单纯形算法”之下的原文章节节点。
- **书内交叉引用** → **线性与非线性波、孤子**：原书在“算法的性能”中显式指向“线性与非线性波、孤子”（聚合 1 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# How the Algorithm Performs：完整数学理论卡

> English: **How the Algorithm Performs**

## 来源与覆盖

- **原书位置:** III.84 §3
- **数学分支:** computation
- **定义陈述:** 0
- **理论陈述:** 2
- **公式:** 1
- **概念标记:** 6
- **显式引用:** 1

## 严谨定义与定义性陈述

本条目未检测到显式定义句；请结合下方理论陈述与公式阅读。

## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. equation-or-identity · PDF p.313 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
(m = 2n
```

- **原始转写:** `(m = 2n`
- **英文上下文:** (m = 2n faces and diameter n), in which if the algo-
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters


## 定理、命题与理论陈述

### T1. 猜想 · PDF p.312-313 · `high`

**中文导读：** 这是“How the Algorithm Performs”条目中的猜想。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> The question of how many steps the simplex algorithm really needs is related to the famous Hirsch conjecture : that for any bounded n -dimensional polytope with m faces, the diameter (defined as the maximum number of edges on the shortest edge-traversing path between any two vertices) is at most m - n.

### T2. 理论陈述 · PDF p.312-313 · `medium`

**中文导读：** 这是“How the Algorithm Performs”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Moreover, Khachian (1979) proved (by analysis of the so-called ellipsoid algorithm) that linear programs can in principle be solved by an algorithm whose running time grows only polynomially in n.


## 数学概念清单

- **ellipsoid 算法 — ellipsoid algorithm** · PDF p.313
- **线性规划与Extensions — Linear Programming and Extensions** · PDF p.313
- **Combinatorica — Combinatorica** · PDF p.313
- **Soviet 数学 Doklady — Soviet Mathematics Doklady** · PDF p.313
- **Inequalities III — Inequalities III** · PDF p.313
- **See — See** · PDF p.313

## 展开的原书交叉引用

### R1. 线性与非线性波、孤子 (III.49)

- **对应英文:** Linear and Nonlinear Waves and Solitons
- **图谱节点:** `concept-waves-solitons`
- **出现次数:** 1
- **证据 PDF 页:** 313
> 原文在 PDF 第 313 页显式引用“线性与非线性波、孤子（III.49）”。


## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
