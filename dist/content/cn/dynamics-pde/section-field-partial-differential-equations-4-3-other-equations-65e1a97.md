---
id: section-field-partial-differential-equations-4-3-other-equations-65e1a97
lang: cn
name: 其他方程
name_other: Other Equations
name_cn: 其他方程
name_en: Other Equations
kind: section
kind_label: 原文章节
branch: dynamics-pde
branch_name: 微分方程与动力系统
summary: 本节围绕“其他方程”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“偏微分方程”以及微分方程与动力系统知识体系中的位置。
summary_cn: 本节围绕“其他方程”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“偏微分方程”以及微分方程与动力系统知识体系中的位置。
summary_en: Within “Partial Differential Equations,” this section develops the topic's definitions, questions, examples, and
  conceptual relationships for “Other Equations.” It is indexed as part of Differential Equations & Dynamics and connected
  to the source hierarchy and every explicit cross-reference detected in the book.
intuition: ''
objects:
- 对称性 Reductions
- sym
- metry reduction
- self-similar
- traveling waves
- Newtonian 近似与其他极限
- 极限
- Newtonian limit
- Phenomenological Assumptions
- phenomenological
- regularity
- 或 breakdown
- shock waves
- 基本的evolution的理解问题
- 数学物理的方程
- when与如何
- 局部
- the的respect time) smooth 解
- 基本方程 develop 奇点
key_ideas: []
questions:
- 解是否存在且唯一？
- 长期行为是否稳定？
- 奇性或混沌何时出现？
section: IV.12 §4.3
book_page: 480
book_page_end: 481
pdf_page: 503
pdf_page_end: 504
author: Sergiu Klainerman
status: null
status_cn: null
status_en: null
level: 4
value: 1.9200000000000002
color: '#fb923c'
keywords:
- 其他方程
- Other Equations
- IV.12 §4.3
- 偏微分方程
- Partial Differential Equations
- 对称性 Reductions
- sym
- metry reduction
- self-similar
- traveling waves
- Newtonian 近似与其他极限
- 极限
- Newtonian limit
- Phenomenological Assumptions
- phenomenological
- regularity
- 或 breakdown
- shock waves
- 基本的evolution的理解问题
- 数学物理的方程
- when与如何
- 局部
- the的respect time) smooth 解
- 基本方程 develop 奇点
source_synopsis_en: ''
outline: []
parent: section-field-partial-differential-equations-4-the-main-equations-225f65b
parent_article: field-partial-differential-equations
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: 2839d8bab1cc892ad5e3c33401ef10015bf52b111e5c511782f885c93cdda5bf
source_character_count: 6485
content_path: cn/dynamics-pde/section-field-partial-differential-equations-4-3-other-equations-65e1a97.md
relations:
- target: section-field-partial-differential-equations-4-the-main-equations-225f65b
  type: belongs_to
  label: 归属
  note: “其他方程”是“主要方程”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: concept-navier-stokes
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“其他方程”显式引用“欧拉方程与纳维–斯托克斯方程（III.23）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 503
  count: 1
  evidence_en:
  - cedures. The famous incompressible euler equations [III.23] are obtained by taking the limit of the general nonrelativistic
    fluid equations as the speed
math_content_version: 0.5.0
source_catalog_id: section-field-partial-differential-equations-4-3-other-equations-65e1a97
definition_count: 2
theory_statement_count: 4
formula_count: 5
concept_marker_count: 19
expanded_reference_count: 1
formula_confidence:
  high: 2
  medium: 1
  low: 2
---

# 其他方程

> English: **Other Equations**

## 概览

本节围绕“其他方程”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“偏微分方程”以及微分方程与动力系统知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**微分方程与动力系统**
- 原书位置：**IV.12 §4.3**
- 书中页码：**480**
- PDF 页码：**503**
- 作者：**Sergiu Klainerman**
- 所属文章：**偏微分方程** / Partial Differential Equations

## 核心问题

- 解是否存在且唯一？
- 长期行为是否稳定？
- 奇性或混沌何时出现？

## 直接联系

- **归属** → **主要方程**：“其他方程”是“主要方程”之下的原文章节节点。
- **书内交叉引用** → **欧拉方程与纳维–斯托克斯方程**：原书在“其他方程”中显式指向“欧拉方程与纳维–斯托克斯方程”（聚合 1 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# Other Equations：完整数学理论卡

> English: **Other Equations**

## 来源与覆盖

- **原书位置:** IV.12 §4.3
- **数学分支:** dynamics-pde
- **定义陈述:** 2
- **理论陈述:** 4
- **公式:** 5
- **概念标记:** 19
- **显式引用:** 1

## 严谨定义与定义性陈述

### D1. traveling waves

- **英文术语:** traveling waves
- **证据位置:** PDF p.503-504; confidence `medium`

**中文结构化表述：** “traveling waves”的严格含义由下列英文陈述给出。

**原文严谨表述：**

> For instance, one can assume that they are stationary (that is, that they do not depend on the time variable), spherically symmetric, self-similar (which means that u(t, x) depends only on x/t a), or traveling waves (which means that u(t, x) depends only on x - vt for some fixed velocity vector v).

### D2. Definition 2

- **英文术语:** Definition 2
- **证据位置:** PDF p.503-504; confidence `medium`

**中文结构化表述：** “”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> Geometric flows such as mean curvature, inverse mean curvature, harmonic maps, Gauss curvature, and Ricci flow are some of the best-known examples.


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. equation-or-identity · PDF p.503 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
r = |x|
```

- **原始转写:** `r = |x|`
- **英文上下文:** as functions of t and r = |x|, effectively reducing the
- **转写说明:** clean mathematical typography

### F2. mathematical-expression · PDF p.503 · `medium`

$$
x -vt
$$

- **原始转写:** `x -vt`
- **英文上下文:** (which means that u(t, x) depends only on x -vt for
- **转写说明:** fragment, residual prose, or long multi-line expression

### F3. equation-or-identity · PDF p.504 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
u_{t} + uu_{x} =
```

- **原始转写:** `ut + uux =`
- **英文上下文:** by the simple-minded Burgers equation ut + uux =
- **转写说明:** expression appears truncated

### F4. equation-or-identity · PDF p.504 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
u_{t} + uu_{x} + u_{xxx} =
```

- **原始转写:** `ut + uux + uxxx =`
- **英文上下文:** equation ut + uux + uxxx = 0. The nonlinear Schrö-
- **转写说明:** expression appears truncated

### F5. mathematical-expression · PDF p.504 · `high`

$$
N \to \infty.
$$

- **原始转写:** `N →∞.`
- **英文上下文:** letting the number of particles N →∞.
- **转写说明:** clean mathematical typography


## 定理、命题与理论陈述

### T1. 理论陈述 · PDF p.503-504 · `medium`

**中文导读：** 这是“Other Equations”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> The remarkable simplicity of the relativistic equations is a powerful example of the importance of relativity as a unifying principle.

### T2. 理论陈述 · PDF p.503-504 · `medium`

**中文导读：** 这是“Other Equations”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> In principle, 20 the equations of continuum mechanics, such as the Navier-Stokes equations, could be derived by letting the number of particles N →∞.

### T3. 猜想 · PDF p.503-504 · `high`

**中文导读：** 这是“Other Equations”条目中的猜想。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> They can be used to construct nontrivial stationary solutions to the corresponding stationary systems, in the limit as t →∞, or to produce foliations with remarkable properties, such as one that was used recently in the proof of a famous conjecture of Penrose.

### T4. 猜想 · PDF p.503-504 · `high`

**中文导读：** 这是“Other Equations”条目中的猜想。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> As we have already mentioned, this idea has recently found an extraordinary application in the work of Perelman, who has used Ricci flow to settle the three-dimensional Poincaré conjecture.


## 数学概念清单

- **对称性 Reductions — Symmetry Reductions** · PDF p.503
- **sym — sym-** · PDF p.503
- **metry reduction — metry reduction** · PDF p.503
- **self-similar — self-similar** · PDF p.503
- **traveling waves — traveling waves** · PDF p.503
- **Newtonian 近似与其他极限 — The Newtonian Approximation and Other Limits** · PDF p.503
- **极限 — limits** · PDF p.503
- **Newtonian limit — Newtonian limit** · PDF p.503
- **Phenomenological Assumptions — Phenomenological Assumptions** · PDF p.503
- **phenomenological — phenomenological** · PDF p.503
- **regularity — regularity** · PDF p.504
- **或 breakdown — or breakdown** · PDF p.504
- **shock waves — shock waves** · PDF p.504
- **基本的evolution的理解问题 — Understand the problem of evolution for the basic** · PDF p.504
- **数学物理的方程 — equations of mathematical physics** · PDF p.504
- **when与如何 — when and how** · PDF p.504
- **局部 — the local** · PDF p.504
- **the的respect time) smooth 解 — with respect to time) smooth solutions of the** · PDF p.504
- **基本方程 develop 奇点 — basic equations develop singularities** · PDF p.504

## 展开的原书交叉引用

### R1. 欧拉方程与纳维-斯托克斯方程 (III.23)

- **对应英文:** The Euler and Navier-Stokes Equations
- **图谱节点:** `concept-navier-stokes`
- **出现次数:** 1
- **证据 PDF 页:** 503
> 原文在 PDF 第 503 页显式引用“欧拉方程与纳维-斯托克斯方程（III.23）”。


## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
