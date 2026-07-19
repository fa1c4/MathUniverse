---
id: section-application-medical-statistics-6-a-semi-parametric-approach-e7905f1
lang: cn
name: 半参数方法
name_other: A Semi-Parametric Approach
name_cn: 半参数方法
name_en: A Semi-Parametric Approach
kind: section
kind_label: 原文章节
branch: applications
branch_name: 跨学科应用
summary: 本节围绕“半参数方法”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“医学统计”以及跨学科应用知识体系中的位置。
summary_cn: 本节围绕“半参数方法”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“医学统计”以及跨学科应用知识体系中的位置。
summary_en: Within “Mathematics and Medical Statistics,” this section develops the topic's definitions, questions, examples,
  and conceptual relationships for “A Semi-Parametric Approach.” It is indexed as part of Applications & Interdisciplinary
  Mathematics and connected to the source hierarchy and every explicit cross-reference detected in the book.
intuition: ''
objects:
- “proportional hazards” regression 模型
key_ideas: []
questions:
- 现实系统如何建模？
- 模型的假设和误差是什么？
- 数学结构如何产生可操作结论？
section: VII.11 §6
book_page: 925
book_page_end: 926
pdf_page: 948
pdf_page_end: 949
author: David J. Spiegelhalter
status: null
status_cn: null
status_en: null
level: 3
value: 2.45
color: '#84cc16'
keywords:
- 半参数方法
- A Semi-Parametric Approach
- VII.11 §6
- 医学统计
- Mathematics and Medical Statistics
- “proportional hazards” regression 模型
source_synopsis_en: ''
outline: []
parent: application-medical-statistics
parent_article: application-medical-statistics
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: 2f4db03d3b23a6a2bf7d109ec2dc53b6c35e1e45eb716c3faa43cdb440fdc4d8
source_character_count: 3189
content_path: cn/applications/section-application-medical-statistics-6-a-semi-parametric-approach-e7905f1.md
relations:
- target: application-medical-statistics
  type: belongs_to
  label: 归属
  note: “半参数方法”是“医学统计”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
math_content_version: 0.5.0
source_catalog_id: section-application-medical-statistics-6-a-semi-parametric-approach-e7905f1
definition_count: 2
theory_statement_count: 0
formula_count: 3
concept_marker_count: 1
expanded_reference_count: 0
formula_confidence:
  high: 3
---

# 半参数方法

> English: **A Semi-Parametric Approach**

## 概览

本节围绕“半参数方法”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“医学统计”以及跨学科应用知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**跨学科应用**
- 原书位置：**VII.11 §6**
- 书中页码：**925**
- PDF 页码：**948**
- 作者：**David J. Spiegelhalter**
- 所属文章：**医学统计** / Mathematics and Medical Statistics

## 核心问题

- 现实系统如何建模？
- 模型的假设和误差是什么？
- 数学结构如何产生可操作结论？

## 直接联系

- **归属** → **医学统计**：“半参数方法”是“医学统计”之下的原文章节节点。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# A Semi-Parametric Approach：完整数学理论卡

> English: **A Semi-Parametric Approach**

## 来源与覆盖

- **原书位置:** VII.11 §6
- **数学分支:** applications
- **定义陈述:** 2
- **理论陈述:** 0
- **公式:** 3
- **概念标记:** 1
- **显式引用:** 0

## 严谨定义与定义性陈述

### D1. “proportional hazards” regression 模型

- **英文术语:** the “proportional hazards” regression model
- **证据位置:** PDF p.948-949; confidence `medium`

**中文结构化表述：** ““proportional hazards” regression 模型”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> More generally, we see that an increase of one unit in a factor x j will multiply the hazard by a factor e β j, for which reason this is known as the “proportional hazards” regression model.

### D2. Definition 2

- **英文术语:** Definition 2
- **证据位置:** PDF p.948-949; confidence `medium`

**中文结构化表述：** “”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> This is known as a “partial” likelihood since it ignores any possible information in the times between failures.


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. equation-or-identity · PDF p.948 · `high`

$$
h(t|\theta ) = h_{0}(t)e^{\beta \cdot x}.
$$

- **原始转写:** `h(t|θ) = h0(t)eβ·x.`
- **英文上下文:** curves for lymphoma patients. A Semi-Parametric Approach
- **转写说明:** clean mathematical typography

### F2. mathematical-expression · PDF p.949 · `high`

$$
h_{0}(t)
$$

- **原始转写:** `h0(t)`
- **英文上下文:** form for h0(t), but remarkably it turns out to be pos-
- **转写说明:** clean mathematical typography

### F3. equation-or-identity · PDF p.949 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
=^{1 . 2} 3.3,
```

- **原始转写:** `1.2= 3.3,`
- **英文上下文:** is 1.2: easier to interpret is its exponent e1.2= 3.3,
- **转写说明:** clean mathematical typography


## 定理、命题与理论陈述

本条目未检测到显式定理性陈述。

## 数学概念清单

- **“proportional hazards” regression 模型 — the “proportional hazards” regression model** · PDF p.948

## 展开的原书交叉引用

本条目没有检测到显式方括号交叉引用。

## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
