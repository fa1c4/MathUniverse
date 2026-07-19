---
id: section-field-critical-phenomena-3-3-cluster-size-4a79074
lang: cn
name: 簇大小
name_other: Cluster Size
name_cn: 簇大小
name_en: Cluster Size
kind: section
kind_label: 原文章节
branch: math-physics
branch_name: 数学物理
summary: 本节围绕“簇大小”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“临界现象的概率模型”以及数学物理知识体系中的位置。
summary_cn: 本节围绕“簇大小”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“临界现象的概率模型”以及数学物理知识体系中的位置。
summary_en: Within “Probabilistic Models of Critical Phenomena,” this section develops the topic's definitions, questions,
  examples, and conceptual relationships for “Cluster Size.” It is indexed as part of Mathematical Physics and connected to
  the source hierarchy and every explicit cross-reference detected in the book.
intuition: ''
objects: []
key_ideas: []
questions:
- 物理规律对应什么数学结构？
- 对称性带来哪些守恒量？
- 怎样严格化物理预测？
section: IV.25 §3.3
book_page: 661
book_page_end: 661
pdf_page: 684
pdf_page_end: 684
author: Gordon Slade
status: null
status_cn: null
status_en: null
level: 4
value: 1.9200000000000002
color: '#f97316'
keywords:
- 簇大小
- Cluster Size
- IV.25 §3.3
- 临界现象的概率模型
- Probabilistic Models of Critical Phenomena
source_synopsis_en: ''
outline: []
parent: section-field-critical-phenomena-3-random-graphs-2984feb
parent_article: field-critical-phenomena
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: b45dbdabd461a6c72fb8eea710b7f1b7145445d109a43520314bf07319e69246
source_character_count: 1542
content_path: cn/math-physics/section-field-critical-phenomena-3-3-cluster-size-4a79074.md
relations:
- target: section-field-critical-phenomena-3-random-graphs-2984feb
  type: belongs_to
  label: 归属
  note: “簇大小”是“随机图”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
math_content_version: 0.5.0
source_catalog_id: section-field-critical-phenomena-3-3-cluster-size-4a79074
definition_count: 1
theory_statement_count: 1
formula_count: 3
concept_marker_count: 0
expanded_reference_count: 0
formula_confidence:
  high: 2
  low: 1
---

# 簇大小

> English: **Cluster Size**

## 概览

本节围绕“簇大小”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“临界现象的概率模型”以及数学物理知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**数学物理**
- 原书位置：**IV.25 §3.3**
- 书中页码：**661**
- PDF 页码：**684**
- 作者：**Gordon Slade**
- 所属文章：**临界现象的概率模型** / Probabilistic Models of Critical Phenomena

## 核心问题

- 物理规律对应什么数学结构？
- 对称性带来哪些守恒量？
- 怎样严格化物理预测？

## 直接联系

- **归属** → **随机图**：“簇大小”是“随机图”之下的原文章节节点。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# Cluster Size：完整数学理论卡

> English: **Cluster Size**

## 来源与覆盖

- **原书位置:** IV.25 §3.3
- **数学分支:** math-physics
- **定义陈述:** 1
- **理论陈述:** 1
- **公式:** 3
- **概念标记:** 0
- **显式引用:** 0

## 严谨定义与定义性陈述

### D1. Definition 1

- **英文术语:** Definition 1
- **证据位置:** PDF p.684; confidence `medium`

**中文结构化表述：** “”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> To continue the analogy with branching processes, let P k (p) denote the probability that the cluster containing the arbitrary vertex v consists of at least k vertices.


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. inequality · PDF p.684 · `high`

$$
\chi (p) ∼ 1cn/|_{1}\varepsilon _{/}|_{3} \text{if} \varepsilon < 0,
$$

- **原始转写:** `χ(p) ∼1cn/|1ε/|3if ε < 0,`
- **英文上下文:** ⎧ ⎪⎪⎪⎨ if ε = 0, ⎪⎪⎪⎩
- **转写说明:** clean mathematical typography

### F2. inequality · PDF p.684 · `high`

$$
\text{if} \varepsilon > \varepsilon = 0 0,,
$$

- **原始转写:** `if ε > ε = 0 0,,`
- **英文上下文:** cn1/3 χ(p) ∼ √ k (for an appropriate range of k).
- **转写说明:** clean mathematical typography

### F3. mathematical-expression · PDF p.684 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
k).
```

- **原始转写:** `k).`
- **英文上下文:** if ε > 0, √ Other Thresholds
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters


## 定理、命题与理论陈述

### T1. 公式性陈述 · PDF p.684 · `medium`

**中文导读：** 这是“Cluster Size”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> If we fix a value of ε, set p = p c (1 + ε), and let n tend to infinity, it turns out that the behavior of χ(p) is described by the formula ⎧ ⎪⎪⎪⎨ 1 / | ε | if ε < 0, cn 1 / 3 χ(p) ∼ if ε = 0, ⎪⎪⎪⎩ 4 ε 2 n if ε > 0, where c is a constant.


## 数学概念清单

未检测到独立的斜体定义标记。

## 展开的原书交叉引用

本条目没有检测到显式方括号交叉引用。

## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
