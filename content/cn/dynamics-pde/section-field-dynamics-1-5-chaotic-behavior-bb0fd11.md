---
id: section-field-dynamics-1-5-chaotic-behavior-bb0fd11
lang: cn
name: 混沌行为
name_other: Chaotic Behavior
name_cn: 混沌行为
name_en: Chaotic Behavior
kind: section
kind_label: 原文章节
branch: dynamics-pde
branch_name: 微分方程与动力系统
summary: 本节围绕“混沌行为”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“动力系统”以及微分方程与动力系统知识体系中的位置。
summary_cn: 本节围绕“混沌行为”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“动力系统”以及微分方程与动力系统知识体系中的位置。
summary_en: Within “Dynamics,” this section develops the topic's definitions, questions, examples, and conceptual relationships
  for “Chaotic Behavior.” It is indexed as part of Differential Equations & Dynamics and connected to the source hierarchy
  and every explicit cross-reference detected in the book.
intuition: ''
objects:
- strange attractors
- attractor
- fractal
- Lorenz 在
- tractor
- interval arith
- metic
key_ideas: []
questions:
- 解是否存在且唯一？
- 长期行为是否稳定？
- 奇性或混沌何时出现？
section: IV.14 §1.5
book_page: 495
book_page_end: 497
pdf_page: 518
pdf_page_end: 520
author: Bodil Branner
status: null
status_cn: null
status_en: null
level: 4
value: 1.9200000000000002
color: '#fb923c'
keywords:
- 混沌行为
- Chaotic Behavior
- IV.14 §1.5
- 动力系统
- Dynamics
- strange attractors
- attractor
- fractal
- Lorenz 在
- tractor
- interval arith
- metic
source_synopsis_en: ''
outline: []
parent: section-field-dynamics-1-introduction-ad94eaa
parent_article: field-dynamics
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: df7667c296991f6b3851c3087d6461a8b909d1cf5ce5e4ff99f7682a2e64319a
source_character_count: 5809
content_path: cn/dynamics-pde/section-field-dynamics-1-5-chaotic-behavior-bb0fd11.md
relations:
- target: section-field-dynamics-1-introduction-ad94eaa
  type: belongs_to
  label: 归属
  note: “混沌行为”是“引言”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
math_content_version: 0.5.0
source_catalog_id: section-field-dynamics-1-5-chaotic-behavior-bb0fd11
definition_count: 1
theory_statement_count: 0
formula_count: 11
concept_marker_count: 7
expanded_reference_count: 0
formula_confidence:
  low: 2
  high: 9
---

# 混沌行为

> English: **Chaotic Behavior**

## 概览

本节围绕“混沌行为”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“动力系统”以及微分方程与动力系统知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**微分方程与动力系统**
- 原书位置：**IV.14 §1.5**
- 书中页码：**495**
- PDF 页码：**518**
- 作者：**Bodil Branner**
- 所属文章：**动力系统** / Dynamics

## 核心问题

- 解是否存在且唯一？
- 长期行为是否稳定？
- 奇性或混沌何时出现？

## 直接联系

- **归属** → **引言**：“混沌行为”是“引言”之下的原文章节节点。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# Chaotic Behavior：完整数学理论卡

> English: **Chaotic Behavior**

## 来源与覆盖

- **原书位置:** IV.14 §1.5
- **数学分支:** dynamics-pde
- **定义陈述:** 1
- **理论陈述:** 0
- **公式:** 11
- **概念标记:** 7
- **显式引用:** 0

## 严谨定义与定义性陈述

### D1. attractor

- **英文术语:** attractor
- **证据位置:** PDF p.518-520; confidence `high`

**中文结构化表述：** 当满足以下条件时，称该对象为“attractor”： all orbits that start in A stay in A and if all orbits through nearby points get closer and closer to A 。

**原文严谨表述：**

> A set A is called an attractor if all orbits that start in A stay in A and if all orbits through nearby points get closer and closer to A.


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. mathematical-expression · PDF p.519 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
[0, 1)
```

- **原始转写:** `[0, 1)`
- **英文上下文:** val [0, 1), and let F be the function that doubles a num-
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F2. equation-or-identity · PDF p.519 · `high`

$$
F(x) = 2x
$$

- **原始转写:** `F(x) = 2x`
- **英文上下文:** ber and reduces it modulo 1. That is, F(x) = 2x when
- **转写说明:** clean mathematical typography

### F3. inequality · PDF p.519 · `high`

$$
0 \le x <\frac{1}{2}\text{and} F(x) = 2x -1 when 1
$$

- **原始转写:** `0 ⩽x <12and F(x) = 2x -1 when 1`
- **英文上下文:** val [0, 1), and let F be the function that doubles a number and reduces it modulo 1. That is, F(x) = 2x when 2⩽x < 1. Let x0 be a number in X and let its iterates be x1 = F(x0),
- **转写说明:** clean mathematical typography

### F4. inequality · PDF p.519 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
\le _{2}x < 1. Let x_{0}
```

- **原始转写:** `2⩽x < 1. Let x0`
- **英文上下文:** 0 ⩽x <1 2and F(x) = 2x -1 when 1 be a number in X and let its iterates be x1 = F(x0), x2 = F(x1), and so on. Then xk is the fractional part of
- **转写说明:** clean mathematical typography

### F5. equation-or-identity · PDF p.519 · `high`

$$
x_{1} = F(x_{0}),
$$

- **原始转写:** `x1 = F(x0),`
- **英文上下文:** be a number in X and let its iterates be x1 = F(x0),
- **转写说明:** clean mathematical typography

### F6. equation-or-identity · PDF p.519 · `high`

$$
x_{2} = F(x_{1})
$$

- **原始转写:** `x2 = F(x1)`
- **英文上下文:** x2 = F(x1), and so on. Then xk is the fractional part of
- **转写说明:** clean mathematical typography

### F7. mathematical-expression · PDF p.519 · `high`

$$
F(x_{0})
$$

- **原始转写:** `F(x0)`
- **英文上下文:** To obtain F(x0), we have to take the fractional part
- **转写说明:** clean mathematical typography

### F8. equation-or-identity · PDF p.519 · `high`

$$
x_{1} = 0.10100010100111...
$$

- **原始转写:** `x1 = 0.10100010100111...`
- **英文上下文:** gives us x1 = 0.10100010100111.... Repeating the
- **转写说明:** clean mathematical typography

### F9. equation-or-identity · PDF p.519 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
x_{2} = 0.0100010100111 . . . , x_{3} =
```

- **原始转写:** `x2 = 0.0100010100111..., x3 =`
- **英文上下文:** process we find that x2 = 0.0100010100111..., x3 =
- **转写说明:** expression appears truncated

### F10. equation-or-identity · PDF p.519 · `high`

$$
x_{10} = 0.00111... \text{and} x^{\\text{prime}}
$$

- **原始转写:** `x10 = 0.00111... and x′`
- **英文上下文:** 0, then their respective eleventh digits have shifted leftwards and become the first digits 10= 0.10110.... These two numbers differ by almost1
- **转写说明:** clean mathematical typography

### F11. equation-or-identity · PDF p.519 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
=_{10} 0.10110 . . .
```

- **原始转写:** `10= 0.10110...`
- **英文上下文:** its have shifted leftwards and become the first digits of x10 = 0.00111... and x′ numbers differ by almost1 2, so they are not at all close.
- **转写说明:** clean mathematical typography


## 定理、命题与理论陈述

本条目未检测到显式定理性陈述。

## 数学概念清单

- **strange attractors — strange attractors** · PDF p.519
- **attractor — attractor** · PDF p.519
- **fractal — fractal** · PDF p.519
- **Lorenz 在 — Lorenz at-** · PDF p.519
- **tractor — tractor** · PDF p.519
- **interval arith — interval arith-** · PDF p.519
- **metic — metic** · PDF p.519

## 展开的原书交叉引用

本条目没有检测到显式方括号交叉引用。

## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
