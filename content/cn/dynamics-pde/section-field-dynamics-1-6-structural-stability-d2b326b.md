---
id: section-field-dynamics-1-6-structural-stability-d2b326b
lang: cn
name: 结构稳定性
name_other: Structural Stability
name_cn: 结构稳定性
name_en: Structural Stability
kind: section
kind_label: 原文章节
branch: dynamics-pde
branch_name: 微分方程与动力系统
summary: 本节围绕“结构稳定性”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“动力系统”以及微分方程与动力系统知识体系中的位置。
summary_cn: 本节围绕“结构稳定性”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“动力系统”以及微分方程与动力系统知识体系中的位置。
summary_en: Within “Dynamics,” this section develops the topic's definitions, questions, examples, and conceptual relationships
  for “Structural Stability.” It is indexed as part of Differential Equations & Dynamics and connected to the source hierarchy
  and every explicit cross-reference detected in the book.
intuition: ''
objects:
- topologically
- equivalent
- parameter 空间
- bifurcation 集合
- conjugate
- 动力系统
- robust
- struc
- turally stable
key_ideas: []
questions:
- 解是否存在且唯一？
- 长期行为是否稳定？
- 奇性或混沌何时出现？
section: IV.14 §1.6
book_page: 497
book_page_end: 497
pdf_page: 520
pdf_page_end: 520
author: Bodil Branner
status: null
status_cn: null
status_en: null
level: 4
value: 1.9200000000000002
color: '#fb923c'
keywords:
- 结构稳定性
- Structural Stability
- IV.14 §1.6
- 动力系统
- Dynamics
- topologically
- equivalent
- parameter 空间
- bifurcation 集合
- conjugate
- robust
- struc
- turally stable
source_synopsis_en: ''
outline: []
parent: section-field-dynamics-1-introduction-ad94eaa
parent_article: field-dynamics
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: e6e273c3d89003480a189c940a4a6f9becfe6df2f9c990db93ed38d12519690d
source_character_count: 3779
content_path: cn/dynamics-pde/section-field-dynamics-1-6-structural-stability-d2b326b.md
relations:
- target: section-field-dynamics-1-introduction-ad94eaa
  type: belongs_to
  label: 归属
  note: “结构稳定性”是“引言”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
math_content_version: 0.5.0
source_catalog_id: section-field-dynamics-1-6-structural-stability-d2b326b
definition_count: 6
theory_statement_count: 0
formula_count: 11
concept_marker_count: 9
expanded_reference_count: 0
formula_confidence:
  high: 5
  low: 5
  medium: 1
---

# 结构稳定性

> English: **Structural Stability**

## 概览

本节围绕“结构稳定性”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“动力系统”以及微分方程与动力系统知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**微分方程与动力系统**
- 原书位置：**IV.14 §1.6**
- 书中页码：**497**
- PDF 页码：**520**
- 作者：**Bodil Branner**
- 所属文章：**动力系统** / Dynamics

## 核心问题

- 解是否存在且唯一？
- 长期行为是否稳定？
- 奇性或混沌何时出现？

## 直接联系

- **归属** → **引言**：“结构稳定性”是“引言”之下的原文章节节点。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# Structural Stability：完整数学理论卡

> English: **Structural Stability**

## 来源与覆盖

- **原书位置:** IV.14 §1.6
- **数学分支:** dynamics-pde
- **定义陈述:** 6
- **理论陈述:** 0
- **公式:** 11
- **概念标记:** 9
- **显式引用:** 0

## 严谨定义与定义性陈述

### D1. 动力系统

- **英文术语:** dynamical system
- **证据位置:** PDF p.520; confidence `medium`

**中文结构化表述：** “动力系统”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> Two dynamical systems are said to be topologically equivalent if there is a homeomorphism (a continuous map with continuous inverse) that maps the orbits of one system onto the orbits of the other, and vice versa.

### D2. Definition 2

- **英文术语:** Definition 2
- **证据位置:** PDF p.520; confidence `medium`

**中文结构化表述：** “”的严格含义由下列英文陈述给出。

**原文严谨表述：**

> Roughly speaking, this means that there is a continuous change of variables that turns one system into the other.

### D3. Definition 3

- **英文术语:** Definition 3
- **证据位置:** PDF p.520; confidence `medium`

**中文结构化表述：** “”的严格含义由下列英文陈述给出。

**原文严谨表述：**

> Well, if we apply F, then we change x to 4 x(1 - x), which means that y = - 4 x + 2 changes F(x) to - 4 F(x) + 2 = - 16 x(1 - x) + 2.

### D4. 动力系统

- **英文术语:** dynamical system
- **证据位置:** PDF p.520; confidence `high`

**中文结构化表述：** 当满足以下条件时，称该对象为“动力系统”： all systems sufficiently close to it, belonging to some specified family of systems, are in fact topologically equivalent to it。

**原文严谨表述：**

> A dynamical system is called structurally stable if all systems sufficiently close to it, belonging to some specified family of systems, are in fact topologically equivalent to it.

### D5. Definition 5

- **英文术语:** Definition 5
- **证据位置:** PDF p.520; confidence `medium`

**中文结构化表述：** “”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> We say that they all have the same qualitative behavior.

### D6. bifurcation 集合

- **英文术语:** bifurcation set
- **证据位置:** PDF p.520; confidence `high`

**中文结构化表述：** 当满足以下条件时，称该对象为“bifurcation 集合”： a 0 belongs to this set, then there will be parameters a arbitrarily close to a 0 for which the corresponding system has a different qualitative behavior。

**原文严谨表述：**

> The boundaries that separate these regions form what is called the bifurcation set : if a 0 belongs to this set, then there will be parameters a arbitrarily close to a 0 for which the corresponding system has a different qualitative behavior.


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. mathematical-expression · PDF p.520 · `high`

$$
x^{2} + a
$$

- **原始转写:** `x2+ a`
- **英文上下文:** ratic polynomials of the form x2+ a. This family is
- **转写说明:** clean mathematical typography

### F2. mathematical-expression · PDF p.520 · `high`

$$
x^{2} + a_{0}
$$

- **原始转写:** `x2+ a0`
- **英文上下文:** polynomial x2+ a0 are all the polynomials x2+ a for
- **转写说明:** clean mathematical typography

### F3. equation-or-identity · PDF p.520 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
F(x) =
```

- **原始转写:** `F(x) =`
- **英文上下文:** tem given by the real quadratic polynomial F(x) =
- **转写说明:** expression appears truncated

### F4. mathematical-expression · PDF p.520 · `medium`

$$
4x(1 -x)
$$

- **原始转写:** `4x(1 -x)`
- **英文上下文:** 4x(1 -x). Suppose we were to make the substitution
- **转写说明:** fragment, residual prose, or long multi-line expression

### F5. equation-or-identity · PDF p.520 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
y = -4x +
```

- **原始转写:** `y = -4x +`
- **英文上下文:** y = -4x + 2. How could we describe the system in
- **转写说明:** expression appears truncated

### F6. equation-or-identity · PDF p.520 · `high`

$$
to -4F(x)- +16 2x( = -1 -16x)x( +1 2 - ===x) y ( y 16 +- = -_{2}x4 2. But-x^{2} +2-4.x 216+)_{2}x2 changes +-2 2 F(x)
$$

- **原始转写:** `to -4F(x)- +16 2x(= -1 -16x)x(+1 2 - ===x) y (y 16 +- = -2x4 2. But-x2 +2-4.x 216+)2x2 changes +-2 2 F(x)`
- **英文上下文:** terms of y? Well, if we apply F, then we change x to of each system in the family, but also the structure of a arbitrarily close to a0 for which the corresponding system has a different qualitative behavior.
- **转写说明:** clean mathematical typography

### F7. equation-or-identity · PDF p.520 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
Q(y) = y^{2} -
```

- **原始转写:** `Q(y) = y2-`
- **英文上下文:** to y, namely Q(y) = y2-2. Since the change of vari-
- **转写说明:** expression appears truncated

### F8. mathematical-expression · PDF p.520 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
-4x +
```

- **原始转写:** `-4x +`
- **英文上下文:** ables from x to -4x + 2 is continuous and invertible,
- **转写说明:** expression appears truncated

### F9. equation-or-identity · PDF p.520 · `high`

$$
y_{0} = -4x_{0} + 2
$$

- **原始转写:** `y0 = -4x0 + 2`
- **英文上下文:** the orbit of the corresponding point y0 = -4x0 + 2
- **转写说明:** clean mathematical typography

### F10. equation-or-identity · PDF p.520 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
y_{k} = -4x_{k}+
```

- **原始转写:** `yk = -4xk+`
- **英文上下文:** under Q. That is, for every k we have yk = -4xk+2. The
- **转写说明:** expression appears truncated

### F11. mathematical-expression · PDF p.520 · `high`

$$
(z^{2}+1)/(z^{3}+1)
$$

- **原始转写:** `(z2+1)/(z3+1)`
- **英文上下文:** like (z2+1)/(z3+1) that are ratios of polynomials), but
- **转写说明:** clean mathematical typography


## 定理、命题与理论陈述

本条目未检测到显式定理性陈述。

## 数学概念清单

- **topologically — topologically** · PDF p.520
- **equivalent — equivalent** · PDF p.520
- **parameter 空间 — parameter space** · PDF p.520
- **bifurcation 集合 — bifurcation set** · PDF p.520
- **conjugate — conjugate** · PDF p.520
- **动力系统 — dynamical system** · PDF p.520
- **robust — robust** · PDF p.520
- **struc — struc-** · PDF p.520
- **turally stable — turally stable** · PDF p.520

## 展开的原书交叉引用

本条目没有检测到显式方括号交叉引用。

## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
