---
id: section-application-network-traffic-2-1-routing-choices-916d471
lang: cn
name: 路由选择
name_other: Routing Choices
name_cn: 路由选择
name_en: Routing Choices
kind: section
kind_label: 原文章节
branch: applications
branch_name: 跨学科应用
summary: 本节围绕“路由选择”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“网络流量数学”以及跨学科应用知识体系中的位置。
summary_cn: 本节围绕“路由选择”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“网络流量数学”以及跨学科应用知识体系中的位置。
summary_en: Within “The Mathematics of Traffic in Networks,” this section develops the topic's definitions, questions, examples,
  and conceptual relationships for “Routing Choices.” It is indexed as part of Applications & Interdisciplinary Mathematics
  and connected to the source hierarchy and every explicit cross-reference detected in the book.
intuition: ''
objects:
- source-destination pair
- smaller
key_ideas: []
questions:
- 现实系统如何建模？
- 模型的假设和误差是什么？
- 数学结构如何产生可操作结论？
section: VII.4 §2.1
book_page: 864
book_page_end: 865
pdf_page: 887
pdf_page_end: 888
author: Frank Kelly
status: null
status_cn: null
status_en: null
level: 4
value: 1.9200000000000002
color: '#84cc16'
keywords:
- 路由选择
- Routing Choices
- VII.4 §2.1
- 网络流量数学
- The Mathematics of Traffic in Networks
- source-destination pair
- smaller
source_synopsis_en: ''
outline: []
parent: section-application-network-traffic-2-network-structure-ee5fb68
parent_article: application-network-traffic
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: 84ba9f563c10e04229d0efd9d0d8b795ae0d71c397651d37b666d7f1ac27c4b2
source_character_count: 2704
content_path: cn/applications/section-application-network-traffic-2-1-routing-choices-916d471.md
relations:
- target: section-application-network-traffic-2-network-structure-ee5fb68
  type: belongs_to
  label: 归属
  note: “路由选择”是“网络结构”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
math_content_version: 0.5.0
source_catalog_id: section-application-network-traffic-2-1-routing-choices-916d471
definition_count: 0
theory_statement_count: 0
formula_count: 8
concept_marker_count: 2
expanded_reference_count: 0
formula_confidence:
  low: 2
  high: 6
---

# 路由选择

> English: **Routing Choices**

## 概览

本节围绕“路由选择”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“网络流量数学”以及跨学科应用知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**跨学科应用**
- 原书位置：**VII.4 §2.1**
- 书中页码：**864**
- PDF 页码：**887**
- 作者：**Frank Kelly**
- 所属文章：**网络流量数学** / Mathematics of Traffic in Networks

## 核心问题

- 现实系统如何建模？
- 模型的假设和误差是什么？
- 数学结构如何产生可操作结论？

## 直接联系

- **归属** → **网络结构**：“路由选择”是“网络结构”之下的原文章节节点。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# Routing Choices：完整数学理论卡

> English: **Routing Choices**

## 来源与覆盖

- **原书位置:** VII.4 §2.1
- **数学分支:** applications
- **定义陈述:** 0
- **理论陈述:** 0
- **公式:** 8
- **概念标记:** 2
- **显式引用:** 0

## 严谨定义与定义性陈述

本条目未检测到显式定义句；请结合下方理论陈述与公式阅读。

## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. equation-or-identity · PDF p.887 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
H_{sr} =
```

- **原始转写:** `Hsr =`
- **英文上下文:** destination pair s and each route r, let Hsr = 1 if s
- **转写说明:** expression appears truncated

### F2. equation-or-identity · PDF p.887 · `high`

$$
H = (H_{sr}, s \in S, r \in R);
$$

- **原始转写:** `H = (Hsr, s ∈S, r ∈R);`
- **英文上下文:** destination pair s and each route r, let Hsr = 1 if s can be served by the route r, and let Hsr = 0 otherfigure 1 gives an example. Observe that the row labeled ca has 1s for the two routes, r = ca1, ca2, that serve the
- **转写说明:** clean mathematical typography

### F3. equation-or-identity · PDF p.887 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
s(ca1) =
```

- **原始转写:** `s(ca1) =`
- **英文上下文:** each route r let us write s(r) for the source-destination pair served by r: for example, in figure 1, s(ac) = ac and From the vector x = (xr, r ∈R) we can calculate the total flow from a source to a destination: for example,
- **转写说明:** expression appears truncated

### F4. equation-or-identity · PDF p.887 · `high`

$$
x = (x_{r}, r \in R)
$$

- **原始转写:** `x = (xr, r ∈R)`
- **英文上下文:** From the vector x = (xr, r ∈R) we can calculate the
- **转写说明:** clean mathematical typography

### F5. mathematical-expression · PDF p.888 · `high`

$$
s \in S.
$$

- **原始转写:** `s ∈S.`
- **英文上下文:** \sum Hsr xr, fs = r∈R
- **转写说明:** clean mathematical typography

### F6. matrix · PDF p.888 · `high`

$$
f_{s} =_{r \in R}
$$

- **原始转写:** `fs =r∈R`
- **英文上下文:** Hsr xr, s ∈S. Thus the vector f = (fs, s ∈S) of source-destination flows can be expressed succinctly in matrix form as
- **转写说明:** clean mathematical typography

### F7. equation-or-identity · PDF p.888 · `high`

$$
f = (f_{s}, s \in S)
$$

- **原始转写:** `f = (fs, s ∈S)`
- **英文上下文:** Thus the vector f = (fs, s ∈S) of source-destination
- **转写说明:** clean mathematical typography

### F8. matrix · PDF p.888 · `high`

$$
f = Hx.
$$

- **原始转写:** `f = Hx.`
- **英文上下文:** Thus the vector f = (fs, s ∈S) of source-destination flows can be expressed succinctly in matrix form as Let us see in outline why this optimization problem has Wardrop Equilibria
- **转写说明:** clean mathematical typography


## 定理、命题与理论陈述

本条目未检测到显式定理性陈述。

## 数学概念清单

- **source-destination pair — source-destination pair** · PDF p.887
- **smaller — smaller** · PDF p.887

## 展开的原书交叉引用

本条目没有检测到显式方括号交叉引用。

## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
