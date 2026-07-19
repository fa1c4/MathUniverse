---
id: section-field-dynamics-1-2-continuous-dynamical-systems-51d20cf
lang: cn
name: 连续动力系统
name_other: Continuous Dynamical Systems
name_cn: 连续动力系统
name_en: Continuous Dynamical Systems
kind: section
kind_label: 原文章节
branch: dynamics-pde
branch_name: 微分方程与动力系统
summary: 本节围绕“连续动力系统”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“动力系统”以及微分方程与动力系统知识体系中的位置。
summary_cn: 本节围绕“连续动力系统”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“动力系统”以及微分方程与动力系统知识体系中的位置。
summary_en: Within “Dynamics,” this section develops the topic's definitions, questions, examples, and conceptual relationships
  for “Continuous Dynamical Systems.” It is indexed as part of Differential Equations & Dynamics and connected to the source
  hierarchy and every explicit cross-reference detected in the book.
intuition: ''
objects:
- 连续动力系统
- orbit
- trajectory
- periodic orbit
- period
- 线性
- 非线性
- 唯一性
- 存在性
- deterministic
key_ideas: []
questions:
- 解是否存在且唯一？
- 长期行为是否稳定？
- 奇性或混沌何时出现？
section: IV.14 §1.2
book_page: 494
book_page_end: 495
pdf_page: 517
pdf_page_end: 518
author: Bodil Branner
status: null
status_cn: null
status_en: null
level: 4
value: 1.9200000000000002
color: '#fb923c'
keywords:
- 连续动力系统
- Continuous Dynamical Systems
- IV.14 §1.2
- 动力系统
- Dynamics
- orbit
- trajectory
- periodic orbit
- period
- 线性
- 非线性
- 唯一性
- 存在性
- deterministic
source_synopsis_en: ''
outline: []
parent: section-field-dynamics-1-introduction-ad94eaa
parent_article: field-dynamics
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: 5f68075412c1fd69c1cc1f2263a5d9f6efb37c23a4f14fc21518affb662eb8a1
source_character_count: 3191
content_path: cn/dynamics-pde/section-field-dynamics-1-2-continuous-dynamical-systems-51d20cf.md
relations:
- target: section-field-dynamics-1-introduction-ad94eaa
  type: belongs_to
  label: 归属
  note: “连续动力系统”是“引言”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
math_content_version: 0.5.0
source_catalog_id: section-field-dynamics-1-2-continuous-dynamical-systems-51d20cf
definition_count: 2
theory_statement_count: 0
formula_count: 13
concept_marker_count: 10
expanded_reference_count: 0
formula_confidence:
  high: 9
  medium: 2
  low: 2
---

# 连续动力系统

> English: **Continuous Dynamical Systems**

## 概览

本节围绕“连续动力系统”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“动力系统”以及微分方程与动力系统知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**微分方程与动力系统**
- 原书位置：**IV.14 §1.2**
- 书中页码：**494**
- PDF 页码：**517**
- 作者：**Bodil Branner**
- 所属文章：**动力系统** / Dynamics

## 核心问题

- 解是否存在且唯一？
- 长期行为是否稳定？
- 奇性或混沌何时出现？

## 直接联系

- **归属** → **引言**：“连续动力系统”是“引言”之下的原文章节节点。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# Continuous Dynamical Systems：完整数学理论卡

> English: **Continuous Dynamical Systems**

## 来源与覆盖

- **原书位置:** IV.14 §1.2
- **数学分支:** dynamics-pde
- **定义陈述:** 2
- **理论陈述:** 0
- **公式:** 13
- **概念标记:** 10
- **显式引用:** 0

## 严谨定义与定义性陈述

### D1. trajectory

- **英文术语:** trajectory
- **证据位置:** PDF p.517-518; confidence `high`

**中文结构化表述：** 原文将该对象命名为“trajectory”；严格条件见英文陈述。

**原文严谨表述：**

> A solution is called an orbit or trajectory, and is parametrized by a number t, which one usually thinks of as time, that takes real values and varies continuously: hence the name “continuous” dynamical system.

### D2. deterministic

- **英文术语:** deterministic
- **证据位置:** PDF p.517-518; confidence `high`

**中文结构化表述：** “deterministic”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> (Bear in mind that the word “orbit” in this context does not mean the set of positions of a single point mass, but rather the evolution of the vector that represents all the positions and velocities of all the masses.) Although it is seldom possible to express solutions to nonlinear systems explicitly, we know that they exist, and we call the dynamical system deterministic since solutions are completely determined by their initial conditions.


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. equation-or-identity · PDF p.517 · `high`

$$
x^{\\text{prime} \\text{prime} } (t) = -x(t)
$$

- **原始转写:** `x′′(t) = -x(t)`
- **英文上下文:** The differential equation x′′(t) = -x(t) is of sec-
- **转写说明:** clean mathematical typography

### F2. equation-or-identity · PDF p.517 · `high`

$$
(t)_{1} = x_{2}(t)
$$

- **原始转写:** `1(t) = x2(t)`
- **英文上下文:** ical system because it is equivalent to the system of two first-order differential equations x′ x′ 2(t) = -x1(t). In a similar way, the system of differ-
- **转写说明:** clean mathematical typography

### F3. equation-or-identity · PDF p.517 · `high`

$$
(t)_{2} = -x_{1}(t)
$$

- **原始转写:** `2(t) = -x1(t)`
- **英文上下文:** 2(t) = -x1(t). In a similar way, the system of differ-
- **转写说明:** clean mathematical typography

### F4. equation-or-identity · PDF p.517 · `high`

$$
r_{i} = (x_{i 1}, x_{i 2}, x_{i 3} )
$$

- **原始转写:** `ri = (xi1, xi2, xi3)`
- **英文上下文:** vectors ri = (xi1, xi2, xi3) and the velocity vectors
- **转写说明:** clean mathematical typography

### F5. equation-or-identity · PDF p.517 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
=_{i} (y_{i 1} , y_{i 2} , y_{i 3} )
```

- **原始转写:** `i= (yi1, yi2, yi3)`
- **英文上下文:** i= (yi1, yi2, yi3). Thus, the N-body problem is a good
- **转写说明:** clean mathematical typography

### F6. equation-or-identity · PDF p.517 · `high`

$$
(t)_{i} = f_{i}(x_{1}(t),..., x_{n}(t)),
$$

- **原始转写:** `i(t) = fi(x1(t),..., xn(t)),`
- **英文上下文:** the form x′ or alternatively we can write all the equations at once in the form x′(t) = f(x(t)), where x(t) is the vec-
- **转写说明:** clean mathematical typography

### F7. equation-or-identity · PDF p.517 · `medium`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
tor (x_{1}(t), . . . , x x^{′}(t)_{n}(t)) = f and(x f(t)) = (f, where_{1}, . . . , f x_{n}(t)) is the vec-
```

- **原始转写:** `tor (x1(t),..., x x′(t)n(t)) = f and(x f(t)) = (f, where1,..., f xn(t)) is the vec-`
- **英文上下文:** i(t) = fi(x1(t),..., xn(t)), or alternatively we can write all the equations at once from Rnto Rn. Note that f is assumed not to depend on t. If it does, then the system can be brought into
- **转写说明:** fragment, residual prose, or long multi-line expression

### F8. equation-or-identity · PDF p.517 · `high`

$$
x_{n + 1} = t
$$

- **原始转写:** `xn+1 = t`
- **英文上下文:** standard form by adding the variable xn+1 = t and the
- **转写说明:** clean mathematical typography

### F9. equation-or-identity · PDF p.517 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
(t)_{n + 1} =
```

- **原始转写:** `n+1(t) =`
- **英文上下文:** standard form by adding the variable xn+1 = t and the differential equation x′ dimension of the system from n to n + 1. The simplest systems are linear ones, where f is
- **转写说明:** expression appears truncated

### F10. mathematical-expression · PDF p.517 · `high`

$$
n + 1.
$$

- **原始转写:** `n + 1.`
- **英文上下文:** dimension of the system from n to n + 1.
- **转写说明:** clean mathematical typography

### F11. mathematical-expression · PDF p.517 · `medium`

$$
f(x)
$$

- **原始转写:** `f(x)`
- **英文上下文:** a linear map: that is, f(x) is given by Ax for some
- **转写说明:** fragment, residual prose, or long multi-line expression

### F12. matrix · PDF p.517 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
(t)_{1} =
```

- **原始转写:** `1(t) =`
- **英文上下文:** a linear map: that is, f(x) is given by Ax for some constant n × n matrix A. The system above, x′ x2(t) and x′ 2(t) = -x1(t), is an example of a linear
- **转写说明:** expression appears truncated

### F13. matrix · PDF p.517 · `high`

$$
x_{2}(t) \text{and} x\frac{\\text{prime} }{2}(t) = -x_{1}(t)
$$

- **原始转写:** `x2(t) and x2′(t) = -x1(t)`
- **英文上下文:** constant n × n matrix A. The system above, x′ 1(t) = system. Most systems, however, including the one for the N-body problem, are nonlinear. If the function f
- **转写说明:** clean mathematical typography


## 定理、命题与理论陈述

本条目未检测到显式定理性陈述。

## 数学概念清单

- **连续动力系统 — continuous dynamical system** · PDF p.517
- **orbit — orbit** · PDF p.517
- **trajectory — trajectory** · PDF p.517
- **periodic orbit — periodic orbit** · PDF p.517
- **period — period** · PDF p.517
- **线性 — linear** · PDF p.517
- **非线性 — nonlinear** · PDF p.517
- **唯一性 — uniqueness** · PDF p.517
- **存在性 — existence** · PDF p.517
- **deterministic — deterministic** · PDF p.517

## 展开的原书交叉引用

本条目没有检测到显式方括号交叉引用。

## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
