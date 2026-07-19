---
id: concept-phase-transitions
lang: cn
name: 相变
name_other: Phase Transitions
name_cn: 相变
name_en: Phase Transitions
kind: concept
kind_label: 数学概念
branch: math-physics
branch_name: 数学物理
summary: 系统参数跨过临界值时宏观行为发生非平滑改变的现象。
summary_cn: 系统参数跨过临界值时宏观行为发生非平滑改变的现象。
summary_en: Phase Transitions is presented as a central concept associated with Mathematical Physics. The knowledge card records
  its mathematical role, motivating questions, representative structure, and links to neighboring topics.
intuition: ''
objects:
- 相转变
- Plancherel’s
- identity
- statistical 物理
key_ideas: []
questions:
- 物理规律对应什么数学结构？
- 对称性带来哪些守恒量？
section: III.69
book_page: 261
book_page_end: 261
pdf_page: 284
pdf_page_end: 284
author: null
status: null
status_cn: null
status_en: null
level: 2
value: 3.2
color: '#f97316'
keywords:
- 相变
- Phase Transitions
- III.69
- 数学物理
- Mathematical Physics
- 相转变
- Plancherel’s
- identity
- statistical 物理
source_synopsis_en: Phase Transitions is presented as a central concept associated with Mathematical Physics. The knowledge
  card records its mathematical role, motivating questions, representative structure, and links to neighboring topics.
outline: []
parent: null
parent_article: null
content_status: deep-source-theory-card
translation_quality: curated
source_kind: null
source_sha256: 3f580f8eb2c1ae5a0d7bbfa9552a3307ea0d4761422b28a171c5b4774c618c5d
source_character_count: null
content_path: cn/math-physics/concept-phase-transitions.md
relations:
- target: branch-math-physics
  type: belongs_to
  label: 归属
  note: 相变在本图中主要归入数学物理。
  directed: true
  weight: 0.55
  hidden: true
  layer: curated
- target: field-critical-phenomena
  type: central_to
  label: 核心对象
  note: 临界现象概率模型研究相变附近的尺度行为。
  directed: true
  weight: 1.0
  hidden: false
  layer: curated
- target: field-critical-phenomena
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“相变”显式引用“临界现象的概率模型（IV.25）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 284
  count: 1
  evidence_en:
  - els, see probabilistic models of critical phenomena [IV.25]. III.70
math_content_version: 0.5.0
source_catalog_id: concept-phase-transitions
definition_count: 0
theory_statement_count: 1
formula_count: 1
concept_marker_count: 4
expanded_reference_count: 1
formula_confidence:
  high: 1
---

# 相变

> English: **Phase Transitions**

## 概览

系统参数跨过临界值时宏观行为发生非平滑改变的现象。

## 知识地图坐标

- 类型：**数学概念**
- 分支：**数学物理**
- 原书位置：**III.69**
- 书中页码：**261**
- PDF 页码：**284**

## 核心问题

- 物理规律对应什么数学结构？
- 对称性带来哪些守恒量？

## 直接联系

- **归属** → **数学物理**：相变在本图中主要归入数学物理。
- **核心对象** → **临界现象的概率模型**：临界现象概率模型研究相变附近的尺度行为。
- **书内交叉引用** → **临界现象的概率模型**：原书在“相变”中显式指向“临界现象的概率模型”（聚合 1 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# 相变：完整数学理论卡

> English: **Phase Transitions**

## 来源与覆盖

- **原书位置:** III.69
- **数学分支:** math-physics
- **定义陈述:** 0
- **理论陈述:** 1
- **公式:** 1
- **概念标记:** 4
- **显式引用:** 1

## 严谨定义与定义性陈述

本条目未检测到显式定义句；请结合下方理论陈述与公式阅读。

## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. mathematical-expression · PDF p.284 · `high`

$$
f :\mathbb{R} \to \mathbb{C}
$$

- **原始转写:** `f : R →C`
- **英文上下文:** identity, which states the following. If f : R →C is a
- **转写说明:** clean mathematical typography


## 定理、命题与理论陈述

### T1. 理论陈述 · PDF p.284 · `medium`

**中文导读：** 这是“相变”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> This very familiar phenomenon is actually rather mysterious, because it shows that the properties of the chemical H 2 O do not depend continuously on temperature: the block of ice goes straight from a solid to a liquid, rather than doing so by a process of gradual softening.


## 数学概念清单

- **相转变 — phase transition** · PDF p.284
- **Plancherel’s — Plancherel’s** · PDF p.284
- **identity — identity** · PDF p.284
- **statistical 物理 — statistical physics** · PDF p.284

## 展开的原书交叉引用

### R1. 临界现象的概率模型 (IV.25)

- **对应英文:** Probabilistic Models of Critical Phenomena
- **图谱节点:** `field-critical-phenomena`
- **出现次数:** 1
- **证据 PDF 页:** 284
> 原文在 PDF 第 284 页显式引用“临界现象的概率模型（IV.25）”。


## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
