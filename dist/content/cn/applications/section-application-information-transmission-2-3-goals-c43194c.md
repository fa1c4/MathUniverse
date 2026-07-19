---
id: section-application-information-transmission-2-3-goals-c43194c
lang: cn
name: 目标
name_other: Goals
name_cn: 目标
name_en: Goals
kind: section
kind_label: 原文章节
branch: applications
branch_name: 跨学科应用
summary: 本节围绕“目标”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“可靠信息传输”以及跨学科应用知识体系中的位置。
summary_cn: 本节围绕“目标”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“可靠信息传输”以及跨学科应用知识体系中的位置。
summary_en: Within “Reliable Transmission of Information,” this section develops the topic's definitions, questions, examples,
  and conceptual relationships for “Goals.” It is indexed as part of Applications & Interdisciplinary Mathematics and connected
  to the source hierarchy and every explicit cross-reference detected in the book.
intuition: ''
objects:
- 解码
- error
- rate
- 多项式 time
- 是
- error-correcting 码
key_ideas: []
questions:
- 现实系统如何建模？
- 模型的假设和误差是什么？
- 数学结构如何产生可操作结论？
section: VII.6 §2.3
book_page: 880
book_page_end: 881
pdf_page: 903
pdf_page_end: 904
author: Madhu Sudan
status: null
status_cn: null
status_en: null
level: 4
value: 1.9200000000000002
color: '#84cc16'
keywords:
- 目标
- Goals
- VII.6 §2.3
- 可靠信息传输
- Reliable Transmission of Information
- 解码
- error
- rate
- 多项式 time
- 是
- error-correcting 码
source_synopsis_en: ''
outline: []
parent: section-application-information-transmission-2-model-9d83798
parent_article: application-information-transmission
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: 2c92542cb0f32e0442b7f86fc32b868b1bf7b3609e63e2a048323821a78b5603
source_character_count: 4679
content_path: cn/applications/section-application-information-transmission-2-3-goals-c43194c.md
relations:
- target: section-application-information-transmission-2-model-9d83798
  type: belongs_to
  label: 归属
  note: “目标”是“模型”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
math_content_version: 0.5.0
source_catalog_id: section-application-information-transmission-2-3-goals-c43194c
definition_count: 0
theory_statement_count: 0
formula_count: 9
concept_marker_count: 6
expanded_reference_count: 0
formula_confidence:
  medium: 2
  low: 2
  high: 5
---

# 目标

> English: **Goals**

## 概览

本节围绕“目标”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“可靠信息传输”以及跨学科应用知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**跨学科应用**
- 原书位置：**VII.6 §2.3**
- 书中页码：**880**
- PDF 页码：**903**
- 作者：**Madhu Sudan**
- 所属文章：**可靠信息传输** / Reliable Transmission of Information

## 核心问题

- 现实系统如何建模？
- 模型的假设和误差是什么？
- 数学结构如何产生可操作结论？

## 直接联系

- **归属** → **模型**：“目标”是“模型”之下的原文章节节点。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# Goals：完整数学理论卡

> English: **Goals**

## 来源与覆盖

- **原书位置:** VII.6 §2.3
- **数学分支:** applications
- **定义陈述:** 0
- **理论陈述:** 0
- **公式:** 9
- **概念标记:** 6
- **显式引用:** 0

## 严谨定义与定义性陈述

本条目未检测到显式定义句；请结合下方理论陈述与公式阅读。

## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. probability · PDF p.903 · `medium`

$$
{0, 1}
$$

- **原始转写:** `{0, 1}`
- **英文上下文:** {0, 1}, let the probability p be fixed, and let us consider
- **转写说明:** fragment, residual prose, or long multi-line expression

### F2. equation-or-identity · PDF p.903 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
p^{′}= p^{3}(1 -p)^{2} +
```

- **原始转写:** `p′=p3(1 -p)2+`
- **英文上下文:** p4(1 -p) + p5.
- **转写说明:** expression appears truncated

### F3. probability · PDF p.903 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
p^{4}(1 -p) +
```

- **原始转写:** `p4(1 -p) +`
- **英文上下文:** p′= p3(1 -p)2+ p5. The probability that that block does not give rise to a
- **转写说明:** expression appears truncated

### F4. probability · PDF p.903 · `high`

$$
(1 -p^{\\text{prime}})^{k}
$$

- **原始转写:** `(1 -p′)k`
- **英文上下文:** no decoding error is (1 -p′)kand the probability that
- **转写说明:** clean mathematical typography

### F5. mathematical-expression · PDF p.903 · `high`

$$
-(1 -p^{\\text{prime}})^{k}
$$

- **原始转写:** `-(1 -p′)k`
- **英文上下文:** there is a decoding error is 1 -(1 -p′)k. If we fix p > 0
- **转写说明:** clean mathematical typography

### F6. mathematical-expression · PDF p.903 · `medium`

$$
\Sigma -SC(p)
$$

- **原始转写:** `Σ-SC(p)`
- **英文上下文:** more carefully below, in the case of the model Σ-SC(p)
- **转写说明:** fragment, residual prose, or long multi-line expression

### F7. equation-or-identity · PDF p.904 · `high`

$$
x = (x_{1}, x_{2},..., x_{n}) \text{and} y = (y_{1}, y_{2},..., y_{n})
$$

- **原始转写:** `x = (x1, x2,..., xn) and y = (y1, y2,..., yn)`
- **英文上下文:** the alphabet is {0, 1} and the code contains two strings therefore not practical, but we can now see, with the benefit of hindsight, that ignoring the goal of efficient fer in precisely d places. If errors are introduced with
- **转写说明:** clean mathematical typography

### F8. inequality · PDF p.904 · `high`

$$
p <^{1}
$$

- **原始转写:** `p <1`
- **英文上下文:** probability p, then the probability that x is converted into the channels was extraordinarily fruitful. A general rule of thumb seems to operate: that the perforability gets smaller as d increases, so the smaller d is,
- **转写说明:** clean mathematical typography

### F9. probability · PDF p.904 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
y is p^{d}(1-p)^{n - d}
```

- **原始转写:** `y is pd(1-p)n-d`
- **英文上下文:** probability p, then the probability that x is converted into the channels was extraordinarily fruitful. A general rule of thumb seems to operate: that the perforability gets smaller as d increases, so the smaller d is,
- **转写说明:** clean mathematical typography


## 定理、命题与理论陈述

本条目未检测到显式定理性陈述。

## 数学概念清单

- **解码 — decoding** · PDF p.903
- **error — error** · PDF p.903
- **rate — rate** · PDF p.903
- **多项式 time — polynomial time** · PDF p.903
- **是 — is** · PDF p.903
- **error-correcting 码 — error-correcting code** · PDF p.904

## 展开的原书交叉引用

本条目没有检测到显式方括号交叉引用。

## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
