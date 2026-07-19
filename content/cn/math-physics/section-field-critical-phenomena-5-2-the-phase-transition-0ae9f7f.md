---
id: section-field-critical-phenomena-5-2-the-phase-transition-0ae9f7f
lang: cn
name: 相变
name_other: The Phase Transition
name_cn: 相变
name_en: The Phase Transition
kind: section
kind_label: 原文章节
branch: math-physics
branch_name: 数学物理
summary: 本节围绕“相变”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“临界现象的概率模型”以及数学物理知识体系中的位置。
summary_cn: 本节围绕“相变”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“临界现象的概率模型”以及数学物理知识体系中的位置。
summary_en: Within “Probabilistic Models of Critical Phenomena,” this section develops the topic's definitions, questions,
  examples, and conceptual relationships for “The Phase Transition.” It is indexed as part of Mathematical Physics and connected
  to the source hierarchy and every explicit cross-reference detected in the book.
intuition: ''
objects:
- magnetization M(h，T
key_ideas: []
questions:
- 物理规律对应什么数学结构？
- 对称性带来哪些守恒量？
- 怎样严格化物理预测？
section: IV.25 §5.2
book_page: 667
book_page_end: 668
pdf_page: 690
pdf_page_end: 691
author: Gordon Slade
status: null
status_cn: null
status_en: null
level: 4
value: 1.9200000000000002
color: '#f97316'
keywords:
- 相变
- The Phase Transition
- IV.25 §5.2
- 临界现象的概率模型
- Probabilistic Models of Critical Phenomena
- magnetization M(h，T
source_synopsis_en: ''
outline: []
parent: section-field-critical-phenomena-5-the-ising-model-a7cdf25
parent_article: field-critical-phenomena
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: 3f25eef4bc4ebe379b1149d2e6fd749fc4443495ec35debfc1cb6a30b08174c4
source_character_count: 2919
content_path: cn/math-physics/section-field-critical-phenomena-5-2-the-phase-transition-0ae9f7f.md
relations:
- target: section-field-critical-phenomena-5-the-ising-model-a7cdf25
  type: belongs_to
  label: 归属
  note: “相变”是“伊辛模型”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
math_content_version: 0.5.0
source_catalog_id: section-field-critical-phenomena-5-2-the-phase-transition-0ae9f7f
definition_count: 1
theory_statement_count: 1
formula_count: 6
concept_marker_count: 1
expanded_reference_count: 0
formula_confidence:
  high: 4
  medium: 1
  low: 1
---

# 相变

> English: **The Phase Transition**

## 概览

本节围绕“相变”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“临界现象的概率模型”以及数学物理知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**数学物理**
- 原书位置：**IV.25 §5.2**
- 书中页码：**667**
- PDF 页码：**690**
- 作者：**Gordon Slade**
- 所属文章：**临界现象的概率模型** / Probabilistic Models of Critical Phenomena

## 核心问题

- 物理规律对应什么数学结构？
- 对称性带来哪些守恒量？
- 怎样严格化物理预测？

## 直接联系

- **归属** → **伊辛模型**：“相变”是“伊辛模型”之下的原文章节节点。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# The Phase Transition：完整数学理论卡

> English: **The Phase Transition**

## 来源与覆盖

- **原书位置:** IV.25 §5.2
- **数学分支:** math-physics
- **定义陈述:** 1
- **理论陈述:** 1
- **公式:** 6
- **概念标记:** 1
- **显式引用:** 0

## 严谨定义与定义性陈述

### D1. magnetization M(h，T

- **英文术语:** magnetization M(h, T
- **证据位置:** PDF p.690-691; confidence `high`

**中文结构化表述：** “magnetization M(h，T”按英文陈述中的等式、集合或公理条件定义。

**原文严谨表述：**

> The magnetization M(h, T) is defined to be the expected value of the spin σ x at a given vertex x.


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. inequality · PDF p.690 · `high`

$$
h < 0,
$$

- **原始转写:** `h < 0,`
- **英文上下文:** ⎪⎪⎪⎨ < 0 M(h, T) = 0
- **转写说明:** clean mathematical typography

### F2. mathematical-expression · PDF p.690 · `medium`

$$
M(h, T)
$$

- **原始转写:** `M(h, T)`
- **英文上下文:** < 0 if h < 0, = 0 if h = 0,
- **转写说明:** fragment, residual prose, or long multi-line expression

### F3. inequality · PDF p.690 · `high`

$$
\text{if} h h > = 0 0,.
$$

- **原始转写:** `if h h > = 0 0,.`
- **英文上下文:** M(h, T) = 0 M+(T) = lim h→0+ M(h, T),
- **转写说明:** clean mathematical typography

### F4. limit · PDF p.690 · `high`

$$
M_{+}(T) = \lim_{h \to 0 +} M(h, T),
$$

- **原始转写:** `M+(T) = limh→0+ M(h, T),`
- **英文上下文:** > 0 if h > 0.
- **转写说明:** clean mathematical typography

### F5. mathematical-expression · PDF p.691 · `high`

$$
M_{+}(T)
$$

- **原始转写:** `M+(T)`
- **英文上下文:** For dimensions d ⩾2, the behavior of M+(T) when T
- **转写说明:** clean mathematical typography

### F6. mathematical-expression · PDF p.691 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
M_{+}(T
```

- **原始转写:** `M+(T`
- **英文上下文:** ature, which is to say that M+(Tc) = 0. It is believed that
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters


## 定理、命题与理论陈述

### T1. 理论陈述 · PDF p.690-691 · `medium`

**中文导读：** 这是“The Phase Transition”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> The symmetry between up and down implies that M(- h, T) = - M(h, T) (i.e., reversing the external field reverses the magnetization) for all h and T.


## 数学概念清单

- **magnetization M(h，T — magnetization M(h, T** · PDF p.690

## 展开的原书交叉引用

本条目没有检测到显式方括号交叉引用。

## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
