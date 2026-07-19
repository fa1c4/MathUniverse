---
id: section-field-dynamics-1-3-discrete-dynamical-systems-fc65610
lang: cn
name: 离散动力系统
name_other: Discrete Dynamical Systems
name_cn: 离散动力系统
name_en: Discrete Dynamical Systems
kind: section
kind_label: 原文章节
branch: dynamics-pde
branch_name: 微分方程与动力系统
summary: 本节围绕“离散动力系统”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“动力系统”以及微分方程与动力系统知识体系中的位置。
summary_cn: 本节围绕“离散动力系统”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“动力系统”以及微分方程与动力系统知识体系中的位置。
summary_en: Within “Dynamics,” this section develops the topic's definitions, questions, examples, and conceptual relationships
  for “Discrete Dynamical Systems.” It is indexed as part of Differential Equations & Dynamics and connected to the source
  hierarchy and every explicit cross-reference detected in the book.
intuition: ''
objects:
- topological 动力系统
- 离散动力系统
- stable
- asymptotically stable
- orbit
- 迭代
- fixed 点
- full orbit
- periodic
- pre
- Poincaré 映射
key_ideas: []
questions:
- 解是否存在且唯一？
- 长期行为是否稳定？
- 奇性或混沌何时出现？
section: IV.14 §1.3
book_page: 495
book_page_end: 495
pdf_page: 518
pdf_page_end: 518
author: Bodil Branner
status: null
status_cn: null
status_en: null
level: 4
value: 1.9200000000000002
color: '#fb923c'
keywords:
- 离散动力系统
- Discrete Dynamical Systems
- IV.14 §1.3
- 动力系统
- Dynamics
- topological 动力系统
- stable
- asymptotically stable
- orbit
- 迭代
- fixed 点
- full orbit
- periodic
- pre
- Poincaré 映射
source_synopsis_en: ''
outline: []
parent: section-field-dynamics-1-introduction-ad94eaa
parent_article: field-dynamics
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: 588ffddc791cde41b846e64d0437eef094ec27c385291759b7a1e61c4e4c3de9
source_character_count: 1790
content_path: cn/dynamics-pde/section-field-dynamics-1-3-discrete-dynamical-systems-fc65610.md
relations:
- target: section-field-dynamics-1-introduction-ad94eaa
  type: belongs_to
  label: 归属
  note: “离散动力系统”是“引言”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
math_content_version: 0.5.0
source_catalog_id: section-field-dynamics-1-3-discrete-dynamical-systems-fc65610
definition_count: 3
theory_statement_count: 1
formula_count: 12
concept_marker_count: 11
expanded_reference_count: 0
formula_confidence:
  high: 10
  low: 2
---

# 离散动力系统

> English: **Discrete Dynamical Systems**

## 概览

本节围绕“离散动力系统”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“动力系统”以及微分方程与动力系统知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**微分方程与动力系统**
- 原书位置：**IV.14 §1.3**
- 书中页码：**495**
- PDF 页码：**518**
- 作者：**Bodil Branner**
- 所属文章：**动力系统** / Dynamics

## 核心问题

- 解是否存在且唯一？
- 长期行为是否稳定？
- 奇性或混沌何时出现？

## 直接联系

- **归属** → **引言**：“离散动力系统”是“引言”之下的原文章节节点。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# Discrete Dynamical Systems：完整数学理论卡

> English: **Discrete Dynamical Systems**

## 来源与覆盖

- **原书位置:** IV.14 §1.3
- **数学分支:** dynamics-pde
- **定义陈述:** 3
- **理论陈述:** 1
- **公式:** 12
- **概念标记:** 11
- **显式引用:** 0

## 严谨定义与定义性陈述

### D1. orbit

- **英文术语:** orbit
- **证据位置:** PDF p.518; confidence `high`

**中文结构化表述：** 原文将该对象命名为“orbit”；严格条件见英文陈述。

**原文严谨表述：**

> In this instance, the sequence of points we saw earlier, x 0, x 1,..., x k,..., where x k = N f (x k - 1), is called the orbit of x 0.

### D2. 迭代

- **英文术语:** iteration
- **证据位置:** PDF p.518; confidence `medium`

**中文结构化表述：** “迭代”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> We say that it is obtained by iteration of the function N f, i.e., by repeated application of the function.

### D3. periodic

- **英文术语:** periodic
- **证据位置:** PDF p.518; confidence `high`

**中文结构化表述：** 当满足以下条件时，称该对象为“periodic”： it is eventually periodic, in other words if there exist ℓ ⩾ 1 and k ⩾ 1 such that x ℓ is periodic of period k, but none of the x j for 0 ⩽ j < ℓ are periodic。

**原文严谨表述：**

> The orbit is called preperiodic if it is eventually periodic, in other words if there exist ℓ ⩾ 1 and k ⩾ 1 such that x ℓ is periodic of period k, but none of the x j for 0 ⩽ j < ℓ are periodic.


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. definition · PDF p.518 · `high`

$$
x_{0}, x_{1},..., x_{k},..., \text{where} x_{k} = N_{f} (x_{k - 1} )
$$

- **原始转写:** `x0, x1,..., xk,..., where xk = Nf (xk-1)`
- **英文上下文:** this instance, the sequence of points we saw earlier, points sufficiently close to it stay close to it at all future times. It is called asymptotically stable if all sufficiently orbit of x0. We say that it is obtained by iteration of
- **转写说明:** clean mathematical typography

### F2. equation-or-identity · PDF p.518 · `high`

$$
F(x) = -x
$$

- **原始转写:** `F(x) = -x`
- **英文上下文:** dynamics. For the real function F(x) = -x, all points
- **转写说明:** clean mathematical typography

### F3. mathematical-expression · PDF p.518 · `high`

$$
F : X \to X
$$

- **原始转写:** `F : X →X`
- **英文上下文:** pings F : X →X, where X could be the real axis,
- **转写说明:** clean mathematical typography

### F4. equation-or-identity · PDF p.518 · `high`

$$
G(x) =^{1}
$$

- **原始转写:** `G(x) =1`
- **英文上下文:** totically stable. The real function G(x) =1
- **转写说明:** clean mathematical typography

### F5. equation-or-identity · PDF p.518 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
G(0) =
```

- **原始转写:** `G(0) =`
- **英文上下文:** one periodic orbit, namely 0. Since G(0) = 0, this orbit
- **转写说明:** expression appears truncated

### F6. equation-or-identity · PDF p.518 · `high`

$$
x_{k} = F(x_{k - 1} )
$$

- **原始转写:** `xk = F(xk-1)`
- **英文上下文:** where xk = F(xk-1) for every k. If the function F
- **转写说明:** clean mathematical typography

### F7. equation-or-identity · PDF p.518 · `high`

$$
x_{k} = F(x_{k - 1} )..., x_{- 2}, x_{- 1}, x_{0}, x_{1}, x_{2},..., \text{where}
$$

- **原始转写:** `xk = F(xk-1)..., x-2, x-1, x0, x1, x2,..., where`
- **英文上下文:** and backwards and obtain the full orbit of x0 as the from a continuous dynamical system, in dimension n, ping in dimension n -1. The idea is as follows. Supinteger values.
- **转写说明:** clean mathematical typography

### F8. equation-or-identity · PDF p.518 · `high`

$$
x_{k - 1} = F^{- 1} (x_{k})
$$

- **原始转写:** `xk-1 = F-1(xk)`
- **英文上下文:** and backwards and obtain the full orbit of x0 as the from a continuous dynamical system, in dimension n, ping in dimension n -1. The idea is as follows. Supinteger values.
- **转写说明:** clean mathematical typography

### F9. equation-or-identity · PDF p.518 · `high`

$$
x_{k} = x_{0}
$$

- **原始转写:** `xk = x0`
- **英文上下文:** itself after time k, but not earlier, i.e., if xk = x0, but
- **转写说明:** clean mathematical typography

### F10. definition · PDF p.518 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
j = 1, . . . , k -
```

- **原始转写:** `j = 1,..., k -`
- **英文上下文:** xj ≠x0 for j = 1,..., k -1. The orbit is called pre-
- **转写说明:** expression appears truncated

### F11. definition · PDF p.518 · `high`

$$
x_{j} \ne x_{0}
$$

- **原始转写:** `xj ≠x0`
- **英文上下文:** xj ≠x0 for j = 1,..., k -1. The orbit is called pre-
- **转写说明:** clean mathematical typography

### F12. inequality · PDF p.518 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
\le j < ℓ
```

- **原始转写:** `⩽j < ℓ`
- **英文上下文:** of period k, but none of the xj for 0 ⩽j < ℓare peri-
- **转写说明:** clean mathematical typography


## 定理、命题与理论陈述

### T1. 理论陈述 · PDF p.518 · `medium`

**中文导读：** 这是“Discrete Dynamical Systems”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> This guarantees that the orbit of any x 0 in X is defined for all future times.


## 数学概念清单

- **topological 动力系统 — topological dynamics** · PDF p.518
- **离散动力系统 — discrete dynamical system** · PDF p.518
- **stable — stable** · PDF p.518
- **asymptotically stable — asymptotically stable** · PDF p.518
- **orbit — orbit** · PDF p.518
- **迭代 — iteration** · PDF p.518
- **fixed 点 — fixed point** · PDF p.518
- **full orbit — full orbit** · PDF p.518
- **periodic — periodic** · PDF p.518
- **pre — pre-** · PDF p.518
- **Poincaré 映射 — Poincaré map** · PDF p.518

## 展开的原书交叉引用

本条目没有检测到显式方括号交叉引用。

## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
