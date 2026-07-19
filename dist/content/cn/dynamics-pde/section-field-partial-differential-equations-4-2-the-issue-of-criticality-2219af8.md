---
id: section-field-partial-differential-equations-4-2-the-issue-of-criticality-2219af8
lang: cn
name: 临界性问题
name_other: The Issue of Criticality
name_cn: 临界性问题
name_en: The Issue of Criticality
kind: section
kind_label: 原文章节
branch: dynamics-pde
branch_name: 微分方程与动力系统
summary: 本节围绕“临界性问题”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“偏微分方程”以及微分方程与动力系统知识体系中的位置。
summary_cn: 本节围绕“临界性问题”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“偏微分方程”以及微分方程与动力系统知识体系中的位置。
summary_en: Within “Partial Differential Equations,” this section develops the topic's definitions, questions, examples, and
  conceptual relationships for “The Issue of Criticality.” It is indexed as part of Differential Equations & Dynamics and
  connected to the source hierarchy and every explicit cross-reference detected in the book.
intuition: ''
objects:
- subcritical
- 临界
- supercritical
- regular
key_ideas: []
questions:
- 解是否存在且唯一？
- 长期行为是否稳定？
- 奇性或混沌何时出现？
section: IV.12 §4.2
book_page: 479
book_page_end: 480
pdf_page: 502
pdf_page_end: 503
author: Sergiu Klainerman
status: null
status_cn: null
status_en: null
level: 4
value: 1.9200000000000002
color: '#fb923c'
keywords:
- 临界性问题
- The Issue of Criticality
- IV.12 §4.2
- 偏微分方程
- Partial Differential Equations
- subcritical
- 临界
- supercritical
- regular
source_synopsis_en: ''
outline: []
parent: section-field-partial-differential-equations-4-the-main-equations-225f65b
parent_article: field-partial-differential-equations
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: 8a4a5524d511024dd0f7d5fc851a46d8e2b69140a47a58bf9d366f62731620e9
source_character_count: 2188
content_path: cn/dynamics-pde/section-field-partial-differential-equations-4-2-the-issue-of-criticality-2219af8.md
relations:
- target: section-field-partial-differential-equations-4-the-main-equations-225f65b
  type: belongs_to
  label: 归属
  note: “临界性问题”是“主要方程”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
math_content_version: 0.5.0
source_catalog_id: section-field-partial-differential-equations-4-2-the-issue-of-criticality-2219af8
definition_count: 2
theory_statement_count: 0
formula_count: 6
concept_marker_count: 4
expanded_reference_count: 0
formula_confidence:
  high: 3
  low: 3
---

# 临界性问题

> English: **The Issue of Criticality**

## 概览

本节围绕“临界性问题”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“偏微分方程”以及微分方程与动力系统知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**微分方程与动力系统**
- 原书位置：**IV.12 §4.2**
- 书中页码：**479**
- PDF 页码：**502**
- 作者：**Sergiu Klainerman**
- 所属文章：**偏微分方程** / Partial Differential Equations

## 核心问题

- 解是否存在且唯一？
- 长期行为是否稳定？
- 奇性或混沌何时出现？

## 直接联系

- **归属** → **主要方程**：“临界性问题”是“主要方程”之下的原文章节节点。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# The Issue of Criticality：完整数学理论卡

> English: **The Issue of Criticality**

## 来源与覆盖

- **原书位置:** IV.12 §4.2
- **数学分支:** dynamics-pde
- **定义陈述:** 2
- **理论陈述:** 0
- **公式:** 6
- **概念标记:** 4
- **显式引用:** 0

## 严谨定义与定义性陈述

### D1. supercritical

- **英文术语:** supercritical
- **证据位置:** PDF p.502-503; confidence `medium`

**中文结构化表述：** “supercritical”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> We say that the equation is subcritical if c < 0, critical if c = 0, and supercritical if c > 0.

### D2. regular

- **英文术语:** regular
- **证据位置:** PDF p.502-503; confidence `medium`

**中文结构化表述：** 当满足以下条件时，称该对象为“regular”： all smooth finite-energy initial conditions lead to global smooth solutions。

**原文严谨表述：**

> An evolutionary PDE is said to be regular if all smooth finite-energy initial conditions lead to global smooth solutions.


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. mathematical-expression · PDF p.502 · `high`

$$
(_{\mathbb{R} d}2^{- 1} |\partial \phi |^{2} + |\phi |^{p + 1} ) dx,
$$

- **原始转写:** `Rd(2-1|∂φ|2 + |φ|p+1) dx,`
- **英文上下文:** i=1 The Issue of Criticality E(t) =
- **转写说明:** clean mathematical typography

### F2. equation-or-identity · PDF p.502 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
E(t) =
```

- **原始转写:** `E(t) =`
- **英文上下文:** The Issue of Criticality Rd(2-1|∂φ|2 + |φ|p+1) dx,
- **转写说明:** expression appears truncated

### F3. equation-or-identity · PDF p.503 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
L^{c}, c = d-2+(4/(1-p)), with d
```

- **原始转写:** `Lc, c = d-2+(4/(1-p)), with d`
- **英文上下文:** responding to the volume element dx = dx1dx2· · · dxd, which scales like Ld. We say that the equation is
- **转写说明:** clean mathematical typography

### F4. mathematical-expression · PDF p.503 · `low`

$$
x^{2} \cdot \cdot \cdot
$$

- **原始转写:** `x2· · ·`
- **英文上下文:** responding to the volume element dx = dx1dx2· · ·
- **转写说明:** expression appears truncated

### F5. inequality · PDF p.503 · `high`

$$
c < 0,
$$

- **原始转写:** `c < 0,`
- **英文上下文:** subcritical if c < 0, critical if c = 0, and supercritical
- **转写说明:** clean mathematical typography

### F6. equation-or-identity · PDF p.503 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
□\phi -\phi ^{5} =
```

- **原始转写:** `□φ -φ5=`
- **英文上下文:** if c > 0. Thus, for example, □φ -φ5= 0 is critical in
- **转写说明:** expression appears truncated


## 定理、命题与理论陈述

本条目未检测到显式定理性陈述。

## 数学概念清单

- **subcritical — subcritical** · PDF p.503
- **临界 — critical** · PDF p.503
- **supercritical — supercritical** · PDF p.503
- **regular — regular** · PDF p.503

## 展开的原书交叉引用

本条目没有检测到显式方括号交叉引用。

## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
