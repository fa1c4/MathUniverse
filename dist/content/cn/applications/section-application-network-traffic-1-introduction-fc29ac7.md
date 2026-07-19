---
id: section-application-network-traffic-1-introduction-fc29ac7
lang: cn
name: 引言
name_other: Introduction
name_cn: 引言
name_en: Introduction
kind: section
kind_label: 原文章节
branch: applications
branch_name: 跨学科应用
summary: 本节围绕“引言”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“网络流量数学”以及跨学科应用知识体系中的位置。
summary_cn: 本节围绕“引言”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“网络流量数学”以及跨学科应用知识体系中的位置。
summary_en: Within “The Mathematics of Traffic in Networks,” this section introduces the setting, motivation, and vocabulary
  for “Introduction.” It is indexed as part of Applications & Interdisciplinary Mathematics and connected to the source hierarchy
  and every explicit cross-reference detected in the book.
intuition: ''
objects:
- decentralized
- 矩阵
- link-route incidence
key_ideas: []
questions:
- 现实系统如何建模？
- 模型的假设和误差是什么？
- 数学结构如何产生可操作结论？
section: VII.4 §1
book_page: 862
book_page_end: 863
pdf_page: 885
pdf_page_end: 886
author: Frank Kelly
status: null
status_cn: null
status_en: null
level: 3
value: 2.45
color: '#84cc16'
keywords:
- 引言
- Introduction
- VII.4 §1
- 网络流量数学
- The Mathematics of Traffic in Networks
- decentralized
- 矩阵
- link-route incidence
source_synopsis_en: ''
outline: []
parent: application-network-traffic
parent_article: application-network-traffic
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: d2a5af2168ae1f4170c1d19cd3104bd14c682f4dbadba8ca7a7d09d382c231bf
source_character_count: 2425
content_path: cn/applications/section-application-network-traffic-1-introduction-fc29ac7.md
relations:
- target: application-network-traffic
  type: belongs_to
  label: 归属
  note: “引言”是“网络流量数学”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: concept-graphs
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“引言”显式引用“图（III.34）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 886
  count: 1
  evidence_en:
  - several distinct aspects of the system. We shall see that the language of graph theory [III.34] and matrices [I.3 §4.2]
    is needed to capture the pattern of connec-
- target: section-article-i-3-some-fundamental-mathematical-definitions-4-2-linear-maps-and-matrices-10518ab
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“引言”显式引用“Linear Maps and Matrices（I.3 §4.2）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 886
  count: 1
  evidence_en:
  - the language of graph theory [III.34] and matrices [I.3 §4.2] is needed to capture the pattern of connections within the
    network. Calculus is needed to describe
math_content_version: 0.5.0
source_catalog_id: section-application-network-traffic-1-introduction-fc29ac7
definition_count: 0
theory_statement_count: 0
formula_count: 2
concept_marker_count: 3
expanded_reference_count: 2
formula_confidence:
  low: 1
  high: 1
---

# 引言

> English: **Introduction**

## 概览

本节围绕“引言”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“网络流量数学”以及跨学科应用知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**跨学科应用**
- 原书位置：**VII.4 §1**
- 书中页码：**862**
- PDF 页码：**885**
- 作者：**Frank Kelly**
- 所属文章：**网络流量数学** / Mathematics of Traffic in Networks

## 核心问题

- 现实系统如何建模？
- 模型的假设和误差是什么？
- 数学结构如何产生可操作结论？

## 直接联系

- **归属** → **网络流量数学**：“引言”是“网络流量数学”之下的原文章节节点。
- **书内交叉引用** → **图**：原书在“引言”中显式指向“图”（聚合 1 次）。
- **书内交叉引用** → **线性映射与矩阵**：原书在“引言”中显式指向“线性映射与矩阵”（聚合 1 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# Introduction：完整数学理论卡

> English: **Introduction**

## 来源与覆盖

- **原书位置:** VII.4 §1
- **数学分支:** applications
- **定义陈述:** 0
- **理论陈述:** 0
- **公式:** 2
- **概念标记:** 3
- **显式引用:** 2

## 严谨定义与定义性陈述

本条目未检测到显式定义句；请结合下方理论陈述与公式阅读。

## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. definition · PDF p.886 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
A_{jr} =
```

- **原始转写:** `Ajr =`
- **英文上下文:** defined as follows. Set Ajr = 1 if link j lies on route
- **转写说明:** expression appears truncated

### F2. definition · PDF p.886 · `high`

$$
A = (A_{jr}, j \in J, r \in R)
$$

- **原始转写:** `A = (Ajr, j ∈J, r ∈R)`
- **英文上下文:** to perform well. r, and set Ajr = 0 otherwise. This defines a matrix Network Structure matrix. Each column of the matrix corresponds to one
- **转写说明:** clean mathematical typography


## 定理、命题与理论陈述

本条目未检测到显式定理性陈述。

## 数学概念清单

- **decentralized — decentralized** · PDF p.886
- **矩阵 — matrix** · PDF p.886
- **link-route incidence — link-route incidence** · PDF p.886

## 展开的原书交叉引用

### R1. Linear Maps and Matrices (I.3 §4.2)

- **对应英文:** Linear Maps and Matrices
- **图谱节点:** `section-article-i-3-some-fundamental-mathematical-definitions-4-2-linear-maps-and-matrices-10518ab`
- **出现次数:** 1
- **证据 PDF 页:** 886
> 原文在 PDF 第 886 页显式引用“Linear Maps and Matrices（I.3 §4.2）”。

### R2. 图 (III.34)

- **对应英文:** Graphs
- **图谱节点:** `concept-graphs`
- **出现次数:** 1
- **证据 PDF 页:** 886
> 原文在 PDF 第 886 页显式引用“图（III.34）”。


## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
