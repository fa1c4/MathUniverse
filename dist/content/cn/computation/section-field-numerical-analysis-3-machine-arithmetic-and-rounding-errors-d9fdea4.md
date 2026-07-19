---
id: section-field-numerical-analysis-3-machine-arithmetic-and-rounding-errors-d9fdea4
lang: cn
name: 机器算术与舍入误差
name_other: Machine Arithmetic and Rounding Errors
name_cn: 机器算术与舍入误差
name_en: Machine Arithmetic and Rounding Errors
kind: section
kind_label: 原文章节
branch: computation
branch_name: 计算、算法与数值
summary: 本节围绕“机器算术与舍入误差”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“数值分析”以及计算、算法与数值知识体系中的位置。
summary_cn: 本节围绕“机器算术与舍入误差”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“数值分析”以及计算、算法与数值知识体系中的位置。
summary_en: Within “Numerical Analysis,” this section develops the topic's definitions, questions, examples, and conceptual
  relationships for “Machine Arithmetic and Rounding Errors.” It is indexed as part of Computation, Algorithms & Numerics
  and connected to the source hierarchy and every explicit cross-reference detected in the book.
intuition: ''
objects:
- IEEE 算术
- machine epsilon
- 数值 instability
key_ideas: []
questions:
- 问题是否可计算？
- 算法需要多少时间和空间？
- 近似误差是否稳定？
section: IV.21 §3
book_page: 605
book_page_end: 606
pdf_page: 628
pdf_page_end: 629
author: Lloyd N. Trefethen
status: null
status_cn: null
status_en: null
level: 3
value: 2.45
color: '#8b5cf6'
keywords:
- 机器算术与舍入误差
- Machine Arithmetic and Rounding Errors
- IV.21 §3
- 数值分析
- Numerical Analysis
- IEEE 算术
- machine epsilon
- 数值 instability
source_synopsis_en: ''
outline: []
parent: field-numerical-analysis
parent_article: field-numerical-analysis
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: ed9e9b4d8ee5bdfdefda1e6f142a54aa6cf6a0e556a3232bb572e5f54bc00741
source_character_count: 4788
content_path: cn/computation/section-field-numerical-analysis-3-machine-arithmetic-and-rounding-errors-d9fdea4.md
relations:
- target: field-numerical-analysis
  type: belongs_to
  label: 归属
  note: “机器算术与舍入误差”是“数值分析”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
math_content_version: 0.5.0
source_catalog_id: section-field-numerical-analysis-3-machine-arithmetic-and-rounding-errors-d9fdea4
definition_count: 2
theory_statement_count: 0
formula_count: 8
concept_marker_count: 3
expanded_reference_count: 0
formula_confidence:
  high: 6
  low: 1
  medium: 1
---

# 机器算术与舍入误差

> English: **Machine Arithmetic and Rounding Errors**

## 概览

本节围绕“机器算术与舍入误差”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“数值分析”以及计算、算法与数值知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**计算、算法与数值**
- 原书位置：**IV.21 §3**
- 书中页码：**605**
- PDF 页码：**628**
- 作者：**Lloyd N. Trefethen**
- 所属文章：**数值分析** / Numerical Analysis

## 核心问题

- 问题是否可计算？
- 算法需要多少时间和空间？
- 近似误差是否稳定？

## 直接联系

- **归属** → **数值分析**：“机器算术与舍入误差”是“数值分析”之下的原文章节节点。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# Machine Arithmetic and Rounding Errors：完整数学理论卡

> English: **Machine Arithmetic and Rounding Errors**

## 来源与覆盖

- **原书位置:** IV.21 §3
- **数学分支:** computation
- **定义陈述:** 2
- **理论陈述:** 0
- **公式:** 8
- **概念标记:** 3
- **显式引用:** 0

## 严谨定义与定义性陈述

### D1. Definition 1

- **英文术语:** Definition 1
- **证据位置:** PDF p.628-629; confidence `medium`

**中文结构化表述：** “”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> An IEEE (double precision) real number consists of a 64-bit word divided into 53 bits for a signed fraction in base 2 and 11 bits for a signed exponent.

### D2. machine epsilon

- **英文术语:** machine epsilon
- **证据位置:** PDF p.628-629; confidence `medium`

**中文结构化表述：** “machine epsilon”采用英文陈述中给出的记号。

**原文严谨表述：**

> Here ε is a very small quantity, no greater in absolute value than a number known as machine epsilon, denoted by ε mach, that measures the accuracy of the computer.


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. mathematical-expression · PDF p.629 · `high`

$$
\approx ^{- 53}1.1 \times 10^{- 16}
$$

- **原始转写:** `-53≈1.1 × 10-16`
- **英文上下文:** for a signed exponent. Since 2-53≈1.1 × 10-16, IEEE
- **转写说明:** clean mathematical typography

### F2. mathematical-expression · PDF p.629 · `high`

$$
\approx ^{\pm 2 10}10^{\pm 308},
$$

- **原始转写:** `±210≈10±308,`
- **英文上下文:** ative accuracy of about 16 digits. Since 2±210≈10±308,
- **转写说明:** clean mathematical typography

### F3. mathematical-expression · PDF p.629 · `high`

$$
.^{- 308}
$$

- **原始转写:** `-308.`
- **英文上下文:** down to about 10-308.
- **转写说明:** clean mathematical typography

### F4. equation-or-identity · PDF p.629 · `high`

$$
*y = (x \ast y)(1 + \varepsilon ).
$$

- **原始转写:** `*y = (x ∗y)(1 + ε).`
- **英文上下文:** *y = (x ∗y)(1 + ε).
- **转写说明:** clean mathematical typography

### F5. equation-or-identity · PDF p.629 · `high`

$$
y = (x \ast y)(1 + \varepsilon ).
$$

- **原始转写:** `y = (x ∗y)(1 + ε).`
- **英文上下文:** that there is no underflow or overflow, x ⃝ Here ε is a very small quantity, no greater in absolute value than a number known as machine epsilon,
- **转写说明:** clean mathematical typography

### F6. equation-or-identity · PDF p.629 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
= 2^{- 53} \approx 1.1 \times
```

- **原始转写:** `= 2-53≈1.1 ×`
- **英文上下文:** computer. In the IEEE system, εmach = 2-53≈1.1 ×
- **转写说明:** expression appears truncated

### F7. mathematical-expression · PDF p.629 · `high`

$$
10^{- 16}.
$$

- **原始转写:** `10-16.`
- **英文上下文:** 10-16.
- **转写说明:** clean mathematical typography

### F8. mathematical-expression · PDF p.629 · `medium`

$$
[1, 2]
$$

- **原始转写:** `[1, 2]`
- **英文上下文:** Thus, on a computer, the interval [1, 2], for example,
- **转写说明:** fragment, residual prose, or long multi-line expression


## 定理、命题与理论陈述

本条目未检测到显式定理性陈述。

## 数学概念清单

- **IEEE 算术 — IEEE arithmetic** · PDF p.629
- **machine epsilon — machine epsilon** · PDF p.629
- **数值 instability — numerical instability** · PDF p.629

## 展开的原书交叉引用

本条目没有检测到显式方括号交叉引用。

## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
