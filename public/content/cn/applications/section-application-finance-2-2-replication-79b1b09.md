---
id: section-application-finance-2-2-replication-79b1b09
lang: cn
name: 复制
name_other: Replication
name_cn: 复制
name_en: Replication
kind: section
kind_label: 原文章节
branch: applications
branch_name: 跨学科应用
summary: 本节围绕“复制”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“货币与金融数学”以及跨学科应用知识体系中的位置。
summary_cn: 本节围绕“复制”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“货币与金融数学”以及跨学科应用知识体系中的位置。
summary_en: Within “The Mathematics of Money,” this section develops the topic's definitions, questions, examples, and conceptual
  relationships for “Replication.” It is indexed as part of Applications & Interdisciplinary Mathematics and connected to
  the source hierarchy and every explicit cross-reference detected in the book.
intuition: ''
objects:
- dy
- namic 复制
- payofffunction
- market 完备性
key_ideas: []
questions:
- 现实系统如何建模？
- 模型的假设和误差是什么？
- 数学结构如何产生可操作结论？
section: VII.9 §2.2
book_page: 912
book_page_end: 912
pdf_page: 935
pdf_page_end: 935
author: Mark Joshi
status: null
status_cn: null
status_en: null
level: 4
value: 1.9200000000000002
color: '#84cc16'
keywords:
- 复制
- Replication
- VII.9 §2.2
- 货币与金融数学
- The Mathematics of Money
- dy
- namic 复制
- payofffunction
- market 完备性
source_synopsis_en: ''
outline: []
parent: section-application-finance-2-derivatives-pricing-1553829
parent_article: application-finance
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: 39efdc80b2ec74e18b0366e44bf5af239f9c3a27580a863a3769891e5261b9d2
source_character_count: 1841
content_path: cn/applications/section-application-finance-2-2-replication-79b1b09.md
relations:
- target: section-application-finance-2-derivatives-pricing-1553829
  type: belongs_to
  label: 归属
  note: “复制”是“衍生品定价”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
math_content_version: 0.5.0
source_catalog_id: section-application-finance-2-2-replication-79b1b09
definition_count: 1
theory_statement_count: 1
formula_count: 3
concept_marker_count: 4
expanded_reference_count: 0
formula_confidence:
  high: 3
---

# 复制

> English: **Replication**

## 概览

本节围绕“复制”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“货币与金融数学”以及跨学科应用知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**跨学科应用**
- 原书位置：**VII.9 §2.2**
- 书中页码：**912**
- PDF 页码：**935**
- 作者：**Mark Joshi**
- 所属文章：**货币与金融数学** / Mathematics of Money

## 核心问题

- 现实系统如何建模？
- 模型的假设和误差是什么？
- 数学结构如何产生可操作结论？

## 直接联系

- **归属** → **衍生品定价**：“复制”是“衍生品定价”之下的原文章节节点。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# Replication：完整数学理论卡

> English: **Replication**

## 来源与覆盖

- **原书位置:** VII.9 §2.2
- **数学分支:** applications
- **定义陈述:** 1
- **理论陈述:** 1
- **公式:** 3
- **概念标记:** 4
- **显式引用:** 0

## 严谨定义与定义性陈述

### D1. market 完备性

- **英文术语:** market completeness
- **证据位置:** PDF p.935; confidence `high`

**中文结构化表述：** 原文将该对象命名为“market 完备性”；严格条件见英文陈述。

**原文严谨表述：**

> The property that the payoffof any derivative can be replicated is called market completeness.


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. inequality · PDF p.935 · `high`

$$
t_{1} < t_{2} < \cdot \cdot \cdot < t_{n}
$$

- **原始转写:** `t1 < t2 < · · · < tn`
- **英文上下文:** at some set of times t1 < t2 < · · · < tn, and suppose
- **转写说明:** clean mathematical typography

### F2. inequality · PDF p.935 · `high`

$$
T \ge t_{n}
$$

- **原始转写:** `T ⩾tn`
- **英文上下文:** that the payout occurs at a certain time T ⩾tn. This can
- **转写说明:** clean mathematical typography

### F3. mathematical-expression · PDF p.935 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
, f(t_{1}, . . . , t_{n}).
```

- **原始转写:** `, f(t1,..., tn).`
- **英文上下文:** be expressed in terms of a payofffunction, f(t1,..., tn).
- **转写说明:** clean mathematical typography


## 定理、命题与理论陈述

### T1. 理论陈述 · PDF p.935 · `medium`

**中文导读：** 这是“Replication”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Both of these are outlawed by the principle of no arbitrage, and a unique price is guaranteed.


## 数学概念清单

- **dy — dy-** · PDF p.935
- **namic 复制 — namic replication** · PDF p.935
- **payofffunction — payofffunction** · PDF p.935
- **market 完备性 — market completeness** · PDF p.935

## 展开的原书交叉引用

本条目没有检测到显式方括号交叉引用。

## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
