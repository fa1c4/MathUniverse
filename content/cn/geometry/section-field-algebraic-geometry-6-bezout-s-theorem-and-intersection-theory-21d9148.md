---
id: section-field-algebraic-geometry-6-bezout-s-theorem-and-intersection-theory-21d9148
lang: cn
name: 贝祖定理与交理论
name_other: Bézout’s Theorem and Intersection Theory
name_cn: 贝祖定理与交理论
name_en: Bézout’s Theorem and Intersection Theory
kind: section
kind_label: 原文章节
branch: geometry
branch_name: 几何
summary: 本节围绕“贝祖定理与交理论”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“代数几何”以及几何知识体系中的位置。
summary_cn: 本节围绕“贝祖定理与交理论”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“代数几何”以及几何知识体系中的位置。
summary_en: Within “Algebraic Geometry,” this section situates a major result or conjecture and its role in the surrounding
  theory for “Bézout’s Theorem and Intersection Theory.” It is indexed as part of Geometry and connected to the source hierarchy
  and every explicit cross-reference detected in the book.
intuition: ''
objects:
- exactly
- multiplicity
- 交理论
- hypersur
- faces
key_ideas: []
questions:
- 空间局部与整体怎样连接？
- 曲率如何控制形状？
- 几何对象如何分类？
section: IV.4 §6
book_page: 365
book_page_end: 366
pdf_page: 388
pdf_page_end: 389
author: János Kollár
status: null
status_cn: null
status_en: null
level: 3
value: 2.45
color: '#38bdf8'
keywords:
- 贝祖定理与交理论
- Bézout’s Theorem and Intersection Theory
- IV.4 §6
- 代数几何
- Algebraic Geometry
- exactly
- multiplicity
- 交理论
- hypersur
- faces
source_synopsis_en: ''
outline: []
parent: field-algebraic-geometry
parent_article: field-algebraic-geometry
content_status: deep-source-theory-card
translation_quality: curated
source_kind: theorem
source_sha256: df60d35d6356b21cfaa2b35d5751f737091c239b58bd905e9c9e8525cd2bc705
source_character_count: 3504
content_path: cn/geometry/section-field-algebraic-geometry-6-bezout-s-theorem-and-intersection-theory-21d9148.md
relations:
- target: field-algebraic-geometry
  type: belongs_to
  label: 归属
  note: “贝祖定理与交理论”是“代数几何”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: concept-projective-space
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“贝祖定理与交理论”显式引用“射影空间（III.72）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 388
  count: 1
  evidence_en:
  - infinity” and the definition of projective planes and projective spaces [III.72]. (The introduction of projective spaces
    and the corresponding projective varieties
math_content_version: 0.5.0
source_catalog_id: section-field-algebraic-geometry-6-bezout-s-theorem-and-intersection-theory-21d9148
definition_count: 0
theory_statement_count: 1
formula_count: 3
concept_marker_count: 5
expanded_reference_count: 1
formula_confidence:
  high: 3
---

# 贝祖定理与交理论

> English: **Bézout’s Theorem and Intersection Theory**

## 概览

本节围绕“贝祖定理与交理论”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“代数几何”以及几何知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**几何**
- 原书位置：**IV.4 §6**
- 书中页码：**365**
- PDF 页码：**388**
- 作者：**János Kollár**
- 所属文章：**代数几何** / Algebraic Geometry

## 核心问题

- 空间局部与整体怎样连接？
- 曲率如何控制形状？
- 几何对象如何分类？

## 直接联系

- **归属** → **代数几何**：“贝祖定理与交理论”是“代数几何”之下的原文章节节点。
- **书内交叉引用** → **射影空间**：原书在“贝祖定理与交理论”中显式指向“射影空间”（聚合 1 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# Bézout’s Theorem and Intersection Theory：完整数学理论卡

> English: **Bézout’s Theorem and Intersection Theory**

## 来源与覆盖

- **原书位置:** IV.4 §6
- **数学分支:** geometry
- **定义陈述:** 0
- **理论陈述:** 1
- **公式:** 3
- **概念标记:** 5
- **显式引用:** 1

## 严谨定义与定义性陈述

本条目未检测到显式定义句；请结合下方理论陈述与公式阅读。

## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. mathematical-expression · PDF p.388 · `high`

$$
d_{1}d_{2} \cdot \cdot \cdot d_{n}
$$

- **原始转写:** `d1d2 · · · dn`
- **英文上下文:** equation. Bézout’s Theorem and Intersection Theory and so there is a continuous family of solutions.
- **转写说明:** clean mathematical typography

### F2. equation-or-identity · PDF p.389 · `high`

$$
f_{1}(x) = \cdot \cdot \cdot = f_{n}(x) = 0
$$

- **原始转写:** `f1(x) = · · · = fn(x) = 0`
- **英文上下文:** to compute with in practice. If x = p is an isolated solution of the equations the perturbed system f1(x) + ϵ1 = · · · = fn(x) + ϵn = 0
- **转写说明:** clean mathematical typography

### F3. equation-or-identity · PDF p.389 · `high`

$$
f_{1}(x) + ϵ_{1} = \cdot \cdot \cdot = f_{n}(x) + ϵ_{n} = 0
$$

- **原始转写:** `f1(x) + ϵ1 = · · · = fn(x) + ϵn = 0`
- **英文上下文:** f1(x) = · · · = fn(x) = 0 with multiplicity m, then the perturbed system has exactly m solutions near x = p for almost all small values of the ϵi.
- **转写说明:** clean mathematical typography


## 定理、命题与理论陈述

### T1. 定理 · PDF p.388-389 · `high`

**中文导读：** 这是“Bézout’s Theorem and Intersection Theory”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Intersection theory is the branch of algebraic geometry that deals with generalizations of Bézout’s theorem.


## 数学概念清单

- **exactly — exactly** · PDF p.389
- **multiplicity — with multiplicity** · PDF p.389
- **交理论 — Intersection theory** · PDF p.389
- **hypersur — hypersur-** · PDF p.389
- **faces — faces** · PDF p.389

## 展开的原书交叉引用

### R1. 射影空间 (III.72)

- **对应英文:** Projective Space
- **图谱节点:** `concept-projective-space`
- **出现次数:** 1
- **证据 PDF 页:** 388
> 原文在 PDF 第 388 页显式引用“射影空间（III.72）”。


## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
