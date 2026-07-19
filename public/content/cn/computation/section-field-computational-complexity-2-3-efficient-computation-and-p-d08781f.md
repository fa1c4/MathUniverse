---
id: section-field-computational-complexity-2-3-efficient-computation-and-p-d08781f
lang: cn
name: 高效计算与 P 类
name_other: Efficient Computation and P
name_cn: 高效计算与 P 类
name_en: Efficient Computation and P
kind: section
kind_label: 原文章节
branch: computation
branch_name: 计算、算法与数值
summary: 本节围绕“高效计算与 P 类”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“计算复杂性”以及计算、算法与数值知识体系中的位置。
summary_cn: 本节围绕“高效计算与 P 类”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“计算复杂性”以及计算、算法与数值知识体系中的位置。
summary_en: Within “Computational Complexity,” this section focuses on computation, algorithms, efficiency, or constructive
  procedures for “Efficient Computation and P.” It is indexed as part of Computation, Algorithms & Numerics and connected
  to the source hierarchy and every explicit cross-reference detected in the book.
intuition: ''
objects:
- 高效
- 多项式 time中的terminates
- subroutines
- inefficient
- diagonalization
key_ideas: []
questions:
- 问题是否可计算？
- 算法需要多少时间和空间？
- 近似误差是否稳定？
section: IV.20 §2.3
book_page: 579
book_page_end: 580
pdf_page: 602
pdf_page_end: 603
author: Oded Goldreich and Avi Wigderson
status: null
status_cn: null
status_en: null
level: 4
value: 1.9200000000000002
color: '#8b5cf6'
keywords:
- 高效计算与 P 类
- Efficient Computation and P
- IV.20 §2.3
- 计算复杂性
- Computational Complexity
- 高效
- 多项式 time中的terminates
- subroutines
- inefficient
- diagonalization
source_synopsis_en: ''
outline: []
parent: section-field-computational-complexity-2-efficiency-and-complexity-6dcd541
parent_article: field-computational-complexity
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: f9fd5e5c53de05f9f44c7aed1456aa8de35a6f23905b376af43d27ca0dbe88af
source_character_count: 5060
content_path: cn/computation/section-field-computational-complexity-2-3-efficient-computation-and-p-d08781f.md
relations:
- target: section-field-computational-complexity-2-efficiency-and-complexity-6dcd541
  type: belongs_to
  label: 归属
  note: “高效计算与 P 类”是“效率与复杂性”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: concept-determinants
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“高效计算与 P 类”显式引用“行列式（III.15）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 602
  count: 1
  evidence_en:
  - bers in increasing order, computing the determinant [III.15] of a matrix (provided one uses row operations rather than
    substituting the entries directly into the
math_content_version: 0.5.0
source_catalog_id: section-field-computational-complexity-2-3-efficient-computation-and-p-d08781f
definition_count: 4
theory_statement_count: 1
formula_count: 2
concept_marker_count: 5
expanded_reference_count: 1
formula_confidence:
  high: 1
  medium: 1
---

# 高效计算与 P 类

> English: **Efficient Computation and P**

## 概览

本节围绕“高效计算与 P 类”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“计算复杂性”以及计算、算法与数值知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**计算、算法与数值**
- 原书位置：**IV.20 §2.3**
- 书中页码：**579**
- PDF 页码：**602**
- 作者：**Oded Goldreich and Avi Wigderson**
- 所属文章：**计算复杂性** / Computational Complexity

## 核心问题

- 问题是否可计算？
- 算法需要多少时间和空间？
- 近似误差是否稳定？

## 直接联系

- **归属** → **效率与复杂性**：“高效计算与 P 类”是“效率与复杂性”之下的原文章节节点。
- **书内交叉引用** → **行列式**：原书在“高效计算与 P 类”中显式指向“行列式”（聚合 1 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# Efficient Computation and P：完整数学理论卡

> English: **Efficient Computation and P**

## 来源与覆盖

- **原书位置:** IV.20 §2.3
- **数学分支:** computation
- **定义陈述:** 4
- **理论陈述:** 1
- **公式:** 2
- **概念标记:** 5
- **显式引用:** 1

## 严谨定义与定义性陈述

### D1. 多项式 time中的terminates

- **英文术语:** terminates in polynomial time
- **证据位置:** PDF p.602-603; confidence `medium`

**中文结构化表述：** 多项式 time中的terminates 的充要条件为：it terminates in polynomial time 。

**原文严谨表述：**

> If M is an algorithm, then we regard it as efficient if and only if it terminates in polynomial time.

### D2. Definition 2

- **英文术语:** Definition 2
- **证据位置:** PDF p.602-603; confidence `medium`

**中文结构化表述：** “”的严格含义由下列英文陈述给出。

**原文严谨表述：**

> This means that there are constants c and k such that the worst-case complexity T M always satisfies the inequality T M (n) ⩽ cn k.

### D3. Definition 3

- **英文术语:** Definition 3
- **证据位置:** PDF p.602-603; confidence `medium`

**中文结构化表述：** 的充要条件为：x ∈ S 。

**原文严谨表述：**

> A decision problem S ⊆ I is solvable in polynomial time if there is a Turing machine M, terminating in polynomial time, such that M(x) = 1 if and only if x ∈ S.

### D4. Definition 4

- **英文术语:** Definition 4
- **证据位置:** PDF p.602-603; confidence `medium`

**中文结构化表述：** “”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> (Roughly speaking, EXP consists of problems that can be solved in exponential time: the polynomial p makes the definition more robust and less dependent on the precise nature of encodings, etc.) If you use trial division to test the primality of a number N with n digits in its binary expansion, then you √ N long-division calculations.


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. inequality · PDF p.602 · `high`

$$
T_{M} (n) \le cn^{k}
$$

- **原始转写:** `TM(n) ⩽cnk`
- **英文上下文:** inequality TM(n) ⩽cnk. In other words, the time taken
- **转写说明:** clean mathematical typography

### F2. mathematical-expression · PDF p.603 · `medium`

$$
P \ne EXP
$$

- **原始转写:** `P ≠EXP`
- **英文上下文:** called diagonalization) that P ≠EXP; furthermore,
- **转写说明:** fragment, residual prose, or long multi-line expression


## 定理、命题与理论陈述

### T1. 公式性陈述 · PDF p.602-603 · `medium`

**中文导读：** 这是“Efficient Computation and P”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Other familiar examples of tasks with efficient algorithms are putting a set of numbers in increasing order, computing the determinant [III.15] of a matrix (provided one uses row operations rather than substituting the entries directly into the formula), solving linear equations by Gaussian elimination, finding the shortest path in a given network, and more.


## 数学概念清单

- **高效 — efficient** · PDF p.602
- **多项式 time中的terminates — terminates in polynomial time** · PDF p.602
- **subroutines — subroutines** · PDF p.602
- **inefficient — inefficient** · PDF p.603
- **diagonalization — diagonalization** · PDF p.603

## 展开的原书交叉引用

### R1. 行列式 (III.15)

- **对应英文:** Determinants
- **图谱节点:** `concept-determinants`
- **出现次数:** 1
- **证据 PDF 页:** 602
> 原文在 PDF 第 602 页显式引用“行列式（III.15）”。


## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
