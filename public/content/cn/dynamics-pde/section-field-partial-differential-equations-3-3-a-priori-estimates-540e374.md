---
id: section-field-partial-differential-equations-3-3-a-priori-estimates-540e374
lang: cn
name: 先验估计
name_other: A Priori Estimates
name_cn: 先验估计
name_en: A Priori Estimates
kind: section
kind_label: 原文章节
branch: dynamics-pde
branch_name: 微分方程与动力系统
summary: 本节围绕“先验估计”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“偏微分方程”以及微分方程与动力系统知识体系中的位置。
summary_cn: 本节围绕“先验估计”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“偏微分方程”以及微分方程与动力系统知识体系中的位置。
summary_en: Within “Partial Differential Equations,” this section develops the topic's definitions, questions, examples, and
  conceptual relationships for “A Priori Estimates.” It is indexed as part of Differential Equations & Dynamics and connected
  to the source hierarchy and every explicit cross-reference detected in the book.
intuition: ''
objects:
- qualitative
- 能量估计
- the
- maximum 原理
- monotonicity 论证
- Bochner-type identity
- Sobolev
- embedding inequality
- Calderon-Zygmund 估计
- Schauder 估计
- bootstrap
- concep
- tual linearization
- Strichartz
- 估计
- bilinear 估计
- Carle
- man 估计
- generalized 解
- virial identities
- Pohozaev identities
- Morawetz inequalities
- blow-up
- Dirichlet 原理
- thermodynamics的second law
- entropy
key_ideas: []
questions:
- 解是否存在且唯一？
- 长期行为是否稳定？
- 奇性或混沌何时出现？
section: IV.12 §3.3
book_page: 474
book_page_end: 475
pdf_page: 497
pdf_page_end: 498
author: Sergiu Klainerman
status: null
status_cn: null
status_en: null
level: 4
value: 1.9200000000000002
color: '#fb923c'
keywords:
- 先验估计
- A Priori Estimates
- IV.12 §3.3
- 偏微分方程
- Partial Differential Equations
- qualitative
- 能量估计
- the
- maximum 原理
- monotonicity 论证
- Bochner-type identity
- Sobolev
- embedding inequality
- Calderon-Zygmund 估计
- Schauder 估计
- bootstrap
- concep
- tual linearization
- Strichartz
- 估计
- bilinear 估计
- Carle
- man 估计
- generalized 解
- virial identities
- Pohozaev identities
- Morawetz inequalities
- blow-up
- Dirichlet 原理
- thermodynamics的second law
- entropy
source_synopsis_en: ''
outline: []
parent: section-field-partial-differential-equations-3-general-ideas-cfb2146
parent_article: field-partial-differential-equations
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: 4017a048c471a842b04bfefdaf25764fa86f2083e3ada937ba53f01a80cb885c
source_character_count: 5098
content_path: cn/dynamics-pde/section-field-partial-differential-equations-3-3-a-priori-estimates-540e374.md
relations:
- target: section-field-partial-differential-equations-3-general-ideas-cfb2146
  type: belongs_to
  label: 归属
  note: “先验估计”是“一般思想”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: concept-function-spaces
  type: cross_reference
  label: 书内交叉引用
  note: 原书在“先验估计”中显式指向“函数空间”（聚合 1 次）。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 498
  count: 1
math_content_version: 0.5.0
source_catalog_id: section-field-partial-differential-equations-3-3-a-priori-estimates-540e374
definition_count: 2
theory_statement_count: 11
formula_count: 10
concept_marker_count: 26
expanded_reference_count: 0
formula_confidence:
  low: 1
  high: 9
---

# 先验估计

> English: **A Priori Estimates**

## 概览

本节围绕“先验估计”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“偏微分方程”以及微分方程与动力系统知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**微分方程与动力系统**
- 原书位置：**IV.12 §3.3**
- 书中页码：**474**
- PDF 页码：**497**
- 作者：**Sergiu Klainerman**
- 所属文章：**偏微分方程** / Partial Differential Equations

## 核心问题

- 解是否存在且唯一？
- 长期行为是否稳定？
- 奇性或混沌何时出现？

## 直接联系

- **归属** → **一般思想**：“先验估计”是“一般思想”之下的原文章节节点。
- **书内交叉引用** → **函数空间**：原书在“先验估计”中显式指向“函数空间”（聚合 1 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# A Priori Estimates：完整数学理论卡

> English: **A Priori Estimates**

## 来源与覆盖

- **原书位置:** IV.12 §3.3
- **数学分支:** dynamics-pde
- **定义陈述:** 2
- **理论陈述:** 11
- **公式:** 10
- **概念标记:** 26
- **显式引用:** 0

## 严谨定义与定义性陈述

### D1. qualitative

- **英文术语:** qualitative
- **证据位置:** PDF p.497-498; confidence `medium`

**中文结构化表述：** “qualitative”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> (51) Thus we obtain the qualitative fact that, on average (in a mean-square sense), u has “two more degrees of regularity” than f.

### D2. the

- **英文术语:** the
- **证据位置:** PDF p.497-498; confidence `high`

**中文结构化表述：** 原文将该对象命名为“the”；严格条件见英文陈述。

**原文严谨表述：**

> 11 This is called an energy-type estimate because, in physical situations, the square of the L 2 -norm can often be interpreted as some type of kinetic energy.


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. equation-or-identity · PDF p.497 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
|_{\mathbb{R} d}\partial ^{2}u(x)|^{2} dx =
```

- **原始转写:** `Rd |∂2u(x)|2 dx =`
- **英文上下文:** tity (which is a very simple example of a so-called Bochner-type identity): Rd |Δu(x)|2 dx. The left-hand side is shorthand for
- **转写说明:** expression appears truncated

### F2. mathematical-expression · PDF p.497 · `high`

$$
|_{\mathbb{R} d}\Delta u(x)|^{2} dx.
$$

- **原始转写:** `Rd |Δu(x)|2 dx.`
- **英文上下文:** Bochner-type identity): Rd |∂2u(x)|2 dx = The left-hand side is shorthand for \sum
- **转写说明:** clean mathematical typography

### F3. inequality · PDF p.497 · `high`

$$
|_{1 \le i,j \le d}\partial _{i}\partial _{j}u(x)|^{2}dx
$$

- **原始转写:** `1⩽i,j⩽d|∂i∂ju(x)|2dx`
- **英文上下文:** The left-hand side is shorthand for \sum and the identity holds for all functions u that are twice continuously differentiable and tend to zero as
- **转写说明:** clean mathematical typography

### F4. mathematical-expression · PDF p.497 · `high`

$$
|x| \to \infty
$$

- **原始转写:** `|x| →∞`
- **英文上下文:** |x| →∞. This formula can be justified fairly simply by
- **转写说明:** clean mathematical typography

### F5. inequality · PDF p.497 · `high`

$$
|_{\mathbb{R} d}\partial ^{2}u(x)|^{2} dx \le
$$

- **原始转写:** `Rd |∂2u(x)|2 dx ⩽`
- **英文上下文:** ity, then the square integral of its second derivatives is bounded: Rd |f(x)|2 dx < ∞. (51)
- **转写说明:** clean mathematical typography

### F6. inequality · PDF p.497 · `high`

$$
|_{\mathbb{R} d}f(x)|^{2} dx < \infty.
$$

- **原始转写:** `Rd |f(x)|2 dx < ∞.`
- **英文上下文:** bounded: Rd |∂2u(x)|2 dx ⩽ (51) Thus we obtain the qualitative fact that, on average
- **转写说明:** clean mathematical typography

### F7. inequality · PDF p.497 · `high`

$$
1 < p
$$

- **原始转写:** `1 < p`
- **英文上下文:** 11. A crucial fact, about which one can read more in the online version, is that the L2-norms in (51) can be replaced by Lp-norms, < ∞, or Hölder-type norms. The first case corresponds to Calderon-Zygmund estimates, while the second corresponds to
- **转写说明:** clean mathematical typography

### F8. mathematical-expression · PDF p.498 · `high`

$$
D \in \mathbb{R}^{d}
$$

- **原始转写:** `D ∈Rd`
- **英文上下文:** nected domain D ∈Rdwith a smooth boundary ∂D.
- **转写说明:** clean mathematical typography

### F9. mathematical-expression · PDF p.498 · `high`

$$
D \subset \mathbb{R}^{d}
$$

- **原始转写:** `D ⊂Rd`
- **英文上下文:** a bounded domain D ⊂Rd, that satisfy prescribed
- **转写说明:** clean mathematical typography

### F10. equation-or-identity · PDF p.498 · `high`

$$
u|_{\partial D} = f
$$

- **原始转写:** `u|∂D = f`
- **英文上下文:** Dirichlet boundary condition u|∂D = f, and that live in
- **转写说明:** clean mathematical typography


## 定理、命题与理论陈述

### T1. 公式性陈述 · PDF p.497-498 · `medium`

**中文导读：** 这是“A Priori Estimates”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> However, if we are interested in qualitative information about a solution, then it is not necessary to derive it from an exact formula.

### T2. 理论陈述 · PDF p.497-498 · `medium`

**中文导读：** 这是“A Priori Estimates”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> The best-known examples are energy estimates, the maximum principle, and monotonicity arguments.

### T3. 公式性陈述 · PDF p.497-498 · `medium`

**中文导读：** 这是“A Priori Estimates”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> The simplest example of the first type is the following identity (which is a very simple example of a so-called Bochner-type identity): R d | ∂ 2 u(x) | 2 d x = R d | Δ u(x) | 2 d x.

### T4. 公式性陈述 · PDF p.497-498 · `medium`

**中文导读：** 这是“A Priori Estimates”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> The left-hand side is shorthand for (49) ∑ | ∂ i ∂ j u(x) | 2 d x R d 1 ⩽ i,j ⩽ d and the identity holds for all functions u that are twice continuously differentiable and tend to zero as, (50) | x | →∞.

### T5. 公式性陈述 · PDF p.497-498 · `medium`

**中文导读：** 这是“A Priori Estimates”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> This formula can be justified fairly simply by integrating by parts.

### T6. 公式性陈述 · PDF p.497-498 · `medium`

**中文导读：** 这是“A Priori Estimates”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> As a consequence of the Bochner identity, we obtain the a priori estimate that if u is a smooth solution to the Poisson equation (6) with square-integrable data f, and if it tends to zero at infinity, then the square integral of its second derivatives is bounded: R d | ∂ 2 u(x) | 2 d x ⩽ R d | f(x) | 2 d x < ∞.

### T7. 公式性陈述 · PDF p.497-498 · `medium`

**中文导读：** 这是“A Priori Estimates”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> The Bochner identity can be extended to more general Riemannian manifolds than R d, although one then picks up some additional lower-order terms involving the curvature of those manifolds.

### T8. 理论陈述 · PDF p.497-498 · `medium`

**中文导读：** 这是“A Priori Estimates”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> While energy identities and L 2 estimates (which, as in the above example, come from integration by parts) apply to all, or at least major classes of, PDEs, the maximum principle can be applied only to elliptic and parabolic PDEs.

### T9. 定理 · PDF p.497-498 · `high`

**中文导读：** 这是“A Priori Estimates”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> The following theorem is the simplest manifestation of it.

### T10. 定理 · PDF p.497-498 · `high`

**中文导读：** 这是“A Priori Estimates”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Note that the theorem provides us with important quantitative information about solutions to the Laplace equation even in the absence of any explicit representation for them.

### T11. 理论陈述 · PDF p.497-498 · `high`

**中文导读：** 这是“A Priori Estimates”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Perhaps the most familiar example of a monotonicity phenomenon is the second law of thermodynamics from physics, which asserts that, for many physical systems, the total entropy of the system is an increasing function of time.


## 数学概念清单

- **qualitative — qualitative** · PDF p.497
- **能量估计 — energy estimates** · PDF p.497
- **the — the** · PDF p.497
- **maximum 原理 — maximum principle** · PDF p.497
- **monotonicity 论证 — monotonicity arguments** · PDF p.497
- **Bochner-type identity — Bochner-type identity** · PDF p.497
- **Sobolev — Sobolev** · PDF p.497
- **embedding inequality — embedding inequality** · PDF p.497
- **Calderon-Zygmund 估计 — Calderon-Zygmund estimates** · PDF p.497
- **Schauder 估计 — Schauder estimates** · PDF p.497
- **bootstrap — bootstrap** · PDF p.498
- **concep — concep-** · PDF p.498
- **tual linearization — tual linearization** · PDF p.498
- **Strichartz — Strichartz** · PDF p.498
- **估计 — estimates** · PDF p.498
- **bilinear 估计 — bilinear estimates** · PDF p.498
- **Carle — Carle-** · PDF p.498
- **man 估计 — man estimates** · PDF p.498
- **generalized 解 — generalized solutions** · PDF p.498
- **virial identities — virial identities** · PDF p.498
- **Pohozaev identities — Pohozaev identities** · PDF p.498
- **Morawetz inequalities — Morawetz inequalities** · PDF p.498
- **blow-up — blow-up** · PDF p.498
- **Dirichlet 原理 — Dirichlet principle** · PDF p.498
- **thermodynamics的second law — second law of thermodynamics** · PDF p.498
- **entropy — entropy** · PDF p.498

## 展开的原书交叉引用

本条目没有检测到显式方括号交叉引用。

## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
