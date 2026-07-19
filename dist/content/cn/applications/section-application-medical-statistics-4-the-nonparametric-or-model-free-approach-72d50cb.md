---
id: section-application-medical-statistics-4-the-nonparametric-or-model-free-approach-72d50cb
lang: cn
name: 非参数或“无模型”方法
name_other: The Nonparametric or “Model-Free” Approach
name_cn: 非参数或“无模型”方法
name_en: The Nonparametric or “Model-Free” Approach
kind: section
kind_label: 原文章节
branch: applications
branch_name: 跨学科应用
summary: 本节围绕“非参数或“无模型”方法”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“医学统计”以及跨学科应用知识体系中的位置。
summary_cn: 本节围绕“非参数或“无模型”方法”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“医学统计”以及跨学科应用知识体系中的位置。
summary_en: Within “Mathematics and Medical Statistics,” this section develops the topic's definitions, questions, examples,
  and conceptual relationships for “The Nonparametric or “Model-Free” Approach.” It is indexed as part of Applications & Interdisciplinary
  Mathematics and connected to the source hierarchy and every explicit cross-reference detected in the book.
intuition: ''
objects:
- reliability 理论
- hazard
- survival 函数
- test statistic
- risk 集合
key_ideas: []
questions:
- 现实系统如何建模？
- 模型的假设和误差是什么？
- 数学结构如何产生可操作结论？
section: VII.11 §4
book_page: 922
book_page_end: 924
pdf_page: 945
pdf_page_end: 947
author: David J. Spiegelhalter
status: null
status_cn: null
status_en: null
level: 3
value: 2.45
color: '#84cc16'
keywords:
- 非参数或“无模型”方法
- The Nonparametric or “Model-Free” Approach
- VII.11 §4
- 医学统计
- Mathematics and Medical Statistics
- reliability 理论
- hazard
- survival 函数
- test statistic
- risk 集合
source_synopsis_en: ''
outline: []
parent: application-medical-statistics
parent_article: application-medical-statistics
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: 77a4542601eecd6e1a51e5c7bd6cd940c3739ed34934a087c1029cdb497acc43
source_character_count: 6100
content_path: cn/applications/section-application-medical-statistics-4-the-nonparametric-or-model-free-approach-72d50cb.md
relations:
- target: application-medical-statistics
  type: belongs_to
  label: 归属
  note: “非参数或“无模型”方法”是“医学统计”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
math_content_version: 0.5.0
source_catalog_id: section-application-medical-statistics-4-the-nonparametric-or-model-free-approach-72d50cb
definition_count: 1
theory_statement_count: 1
formula_count: 2
concept_marker_count: 5
expanded_reference_count: 0
formula_confidence:
  medium: 1
  low: 1
---

# 非参数或“无模型”方法

> English: **The Nonparametric or “Model-Free” Approach**

## 概览

本节围绕“非参数或“无模型”方法”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“医学统计”以及跨学科应用知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**跨学科应用**
- 原书位置：**VII.11 §4**
- 书中页码：**922**
- PDF 页码：**945**
- 作者：**David J. Spiegelhalter**
- 所属文章：**医学统计** / Mathematics and Medical Statistics

## 核心问题

- 现实系统如何建模？
- 模型的假设和误差是什么？
- 数学结构如何产生可操作结论？

## 直接联系

- **归属** → **医学统计**：“非参数或“无模型”方法”是“医学统计”之下的原文章节节点。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# The Nonparametric or “Model-Free” Approach：完整数学理论卡

> English: **The Nonparametric or “Model-Free” Approach**

## 来源与覆盖

- **原书位置:** VII.11 §4
- **数学分支:** applications
- **定义陈述:** 1
- **理论陈述:** 1
- **公式:** 2
- **概念标记:** 5
- **显式引用:** 0

## 严谨定义与定义性陈述

### D1. risk 集合

- **英文术语:** risk set
- **证据位置:** PDF p.945-947; confidence `high`

**中文结构化表述：** 原文将该对象命名为“risk 集合”；严格条件见英文陈述。

**原文严谨表述：**

> (The tick marks on the curves show the censored survival times.) The set of patients alive just before time t is called the risk set and the hazard at t is estimated to be 1 /m.


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. mathematical-expression · PDF p.946 · `medium`

$$
(m -1)/m
$$

- **原始转写:** `(m -1)/m`
- **英文上下文:** value of the curve is multiplied by (m -1)/m; and if a
- **转写说明:** fragment, residual prose, or long multi-line expression

### F2. equation-or-identity · PDF p.946 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
E = 11.9).
```

- **原始转写:** `E = 11.9).`
- **英文上下文:** ber one would have expected if H0 were true (E = 11.9).
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters


## 定理、命题与理论陈述

### T1. 公式性陈述 · PDF p.945-947 · `medium`

**中文导读：** 这是“The Nonparametric or “Model-Free” Approach”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> (For example, it is important that those who are about to die are not for some reason preferentially removed from the study.) We also need to provide error bounds on the curves: these can be based on a variance formula developed by Major Greenwood in 1926.


## 数学概念清单

- **reliability 理论 — reliability theory** · PDF p.946
- **hazard — hazard** · PDF p.946
- **survival 函数 — survival function** · PDF p.946
- **test statistic — test statistic** · PDF p.946
- **risk 集合 — risk set** · PDF p.946

## 展开的原书交叉引用

本条目没有检测到显式方括号交叉引用。

## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
