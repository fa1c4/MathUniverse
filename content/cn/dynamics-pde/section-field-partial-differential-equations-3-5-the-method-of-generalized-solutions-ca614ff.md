---
id: section-field-partial-differential-equations-3-5-the-method-of-generalized-solutions-ca614ff
lang: cn
name: 广义解方法
name_other: The Method of Generalized Solutions
name_cn: 广义解方法
name_en: The Method of Generalized Solutions
kind: section
kind_label: 原文章节
branch: dynamics-pde
branch_name: 微分方程与动力系统
summary: 本节围绕“广义解方法”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“偏微分方程”以及微分方程与动力系统知识体系中的位置。
summary_cn: 本节围绕“广义解方法”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“偏微分方程”以及微分方程与动力系统知识体系中的位置。
summary_en: Within “Partial Differential Equations,” this section develops the topic's definitions, questions, examples, and
  conceptual relationships for “The Method of Generalized Solutions.” It is indexed as part of Differential Equations & Dynamics
  and connected to the source hierarchy and every explicit cross-reference detected in the book.
intuition: ''
objects:
- regularity 理论
- generalized
- 函数
- par
- tial
- entropy conditions
- 整体
- strictly hyperbolic
- weak 解
- weak
key_ideas: []
questions:
- 解是否存在且唯一？
- 长期行为是否稳定？
- 奇性或混沌何时出现？
section: IV.12 §3.5
book_page: 475
book_page_end: 477
pdf_page: 498
pdf_page_end: 500
author: Sergiu Klainerman
status: null
status_cn: null
status_en: null
level: 4
value: 1.9200000000000002
color: '#fb923c'
keywords:
- 广义解方法
- The Method of Generalized Solutions
- IV.12 §3.5
- 偏微分方程
- Partial Differential Equations
- regularity 理论
- generalized
- 函数
- par
- tial
- entropy conditions
- 整体
- strictly hyperbolic
- weak 解
- weak
source_synopsis_en: ''
outline: []
parent: section-field-partial-differential-equations-3-general-ideas-cfb2146
parent_article: field-partial-differential-equations
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: c0d810ada1f88e172a87ff8311b1ef175309ecc13e0abb028a89964cc8bc491c
source_character_count: 7057
content_path: cn/dynamics-pde/section-field-partial-differential-equations-3-5-the-method-of-generalized-solutions-ca614ff.md
relations:
- target: section-field-partial-differential-equations-3-general-ideas-cfb2146
  type: belongs_to
  label: 归属
  note: “广义解方法”是“一般思想”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: concept-navier-stokes
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“广义解方法”显式引用“欧拉方程与纳维–斯托克斯方程（III.23）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 500
  count: 1
  evidence_en:
  - Partial Differential Equations for the navier-stokes equations [III.23]. The great advantage of the compactness method
    (and its mod-
- target: concept-function-spaces
  type: cross_reference
  label: 书内交叉引用
  note: 原书在“广义解方法”中显式指向“函数空间”（聚合 1 次）。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 499
  count: 1
math_content_version: 0.5.0
source_catalog_id: section-field-partial-differential-equations-3-5-the-method-of-generalized-solutions-ca614ff
definition_count: 2
theory_statement_count: 3
formula_count: 16
concept_marker_count: 10
expanded_reference_count: 1
formula_confidence:
  high: 14
  low: 2
---

# 广义解方法

> English: **The Method of Generalized Solutions**

## 概览

本节围绕“广义解方法”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“偏微分方程”以及微分方程与动力系统知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**微分方程与动力系统**
- 原书位置：**IV.12 §3.5**
- 书中页码：**475**
- PDF 页码：**498**
- 作者：**Sergiu Klainerman**
- 所属文章：**偏微分方程** / Partial Differential Equations

## 核心问题

- 解是否存在且唯一？
- 长期行为是否稳定？
- 奇性或混沌何时出现？

## 直接联系

- **归属** → **一般思想**：“广义解方法”是“一般思想”之下的原文章节节点。
- **书内交叉引用** → **欧拉方程与纳维–斯托克斯方程**：原书在“广义解方法”中显式指向“欧拉方程与纳维–斯托克斯方程”（聚合 1 次）。
- **书内交叉引用** → **函数空间**：原书在“广义解方法”中显式指向“函数空间”（聚合 1 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# The Method of Generalized Solutions：完整数学理论卡

> English: **The Method of Generalized Solutions**

## 来源与覆盖

- **原书位置:** IV.12 §3.5
- **数学分支:** dynamics-pde
- **定义陈述:** 2
- **理论陈述:** 3
- **公式:** 16
- **概念标记:** 10
- **显式引用:** 1

## 严谨定义与定义性陈述

### D1. 函数

- **英文术语:** function
- **证据位置:** PDF p.498-500; confidence `medium`

**中文结构化表述：** “函数”的严格含义由下列英文陈述给出。

**原文严谨表述：**

> It was riemann [VI.49] who first had the idea of trying to use this fact to solve the Dirichlet problem: in order to find a solution u to the problem u | ∂D = u 0, Δ u = 0, one should find (by some means other than solving the Dirichlet problem) a function u that minimizes the Dirichlet integral while equaling u 0 on ∂D.

### D2. strictly hyperbolic

- **英文术语:** strictly hyperbolic
- **证据位置:** PDF p.498-500; confidence `medium`

**中文结构化表述：** “strictly hyperbolic”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> Today we have a satisfactory theory of global solutions to a large class of hyperbolic systems of one-dimensional “conservation laws.” These systems, for which the above-mentioned theory applies, are called strictly hyperbolic.


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. equation-or-identity · PDF p.498 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
=_{Dr} 1
```

- **原始转写:** `Dr= 1`
- **英文上下文:** d \sum |∇u|2=1 ∥u∥2
- **转写说明:** clean mathematical typography

### F2. equation-or-identity · PDF p.498 · `high`

$$
|\nabla u|^{2} =1
$$

- **原始转写:** `|∇u|2=1`
- **英文上下文:** \sum Dr= 1 ∥u∥2 |∂iu|2
- **转写说明:** clean mathematical typography

### F3. equation-or-identity · PDF p.498 · `high`

$$
|_{i = 1}\partial _{i}u|^{2}
$$

- **原始转写:** `i=1|∂iu|2`
- **英文上下文:** |∇u|2=1 ∥u∥2
- **转写说明:** clean mathematical typography

### F4. equation-or-identity · PDF p.499 · `high`

$$
\Delta u = 0, u|_{\partial D} = u_{0},
$$

- **原始转写:** `Δu = 0,u|∂D = u0,`
- **英文上下文:** the idea of trying to use this fact to solve the Dirichlet problem: in order to find a solution u to the problem one should find (by some means other than solving the Dirichlet problem) a function u that minimizes the
- **转写说明:** clean mathematical typography

### F5. equation-or-identity · PDF p.499 · `high`

$$
X = C^{1}(D)
$$

- **原始转写:** `X = C1(D)`
- **英文上下文:** cinating one. A natural choice is X = C1(D)¯, the space
- **转写说明:** clean mathematical typography

### F6. equation-or-identity · PDF p.499 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
∥v∥_{C 1 (} ¯_{D)} =
```

- **原始转写:** `∥v∥C1(¯D) =`
- **英文上下文:** of continuously differentiable functions on D¯, where the norm of a function v is (|v(x)| + |∂v(x)|). x∈D
- **转写说明:** expression appears truncated

### F7. mathematical-expression · PDF p.499 · `high`

$$
(_{x \in D}|v(x)| + |\partial v(x)|).
$$

- **原始转写:** `x∈D(|v(x)| + |∂v(x)|).`
- **英文上下文:** the norm of a function v is ∥v∥C1(¯D) = sup In particular, the Dirichlet norm ∥v∥Dr is finite when v belongs to this space. In fact, Riemann chose X =
- **转写说明:** clean mathematical typography

### F8. equation-or-identity · PDF p.499 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
\partial _{t}u + u\partial _{x}u =
```

- **原始转写:** `∂tu + u∂xu =`
- **英文上下文:** tion (21). As we have seen, solutions to ∂tu + u∂xu =
- **转写说明:** expression appears truncated

### F9. mathematical-expression · PDF p.499 · `high`

$$
C^{2}(D)
$$

- **原始转写:** `C2(D)`
- **英文上下文:** C2(D)¯ (a similar space but designed for twice contin-
- **转写说明:** clean mathematical typography

### F10. equation-or-identity · PDF p.499 · `high`

$$
(\partial _{\mathbb{R} 1 + 1 t}u + u\partial _{x}u)\phi = 0
$$

- **原始转写:** `R1+1(∂tu + u∂xu)φ = 0`
- **英文上下文:** larities form. A natural notion of generalized solution is a function u such that for every smooth function φ that is zero outside a bounded set, since one can make sense of the integral
- **转写说明:** clean mathematical typography

### F11. mathematical-expression · PDF p.499 · `high`

$$
C^{1}(D)
$$

- **原始转写:** `C1(D)`
- **英文上下文:** or C1(D)¯. However, Riemann’s basic idea was revived,
- **转写说明:** clean mathematical typography

### F12. mathematical-expression · PDF p.499 · `high`

$$
u\partial _{\mathbb{R} 1 + 1 t}\phi + 1
$$

- **原始转写:** `R1+1 u∂tφ + 1`
- **英文上下文:** the second with respect to x) one obtains the following formulation: R1+1 u2∂xφ = 0 0(R1+1).
- **转写说明:** clean mathematical typography

### F13. mathematical-expression · PDF p.499 · `high`

$$
\forall \phi \in C\frac{\infty}{0}(\mathbb{R}^{1 + 1} ).
$$

- **原始转写:** `∀φ ∈C0∞(R1+1).`
- **英文上下文:** R1+1 u∂tφ + 1 R1+1 u2∂xφ = 0 It can be shown that, under additional conditions called entropy conditions, the IVP for the Burgers equation
- **转写说明:** clean mathematical typography

### F14. equation-or-identity · PDF p.499 · `high`

$$
u_{\mathbb{R} 1 + 1}^{2}\partial _{x}\phi = 0
$$

- **原始转写:** `R1+1 u2∂xφ = 0`
- **英文上下文:** formulation: R1+1 u∂tφ + 1 0(R1+1). ∀φ ∈C∞
- **转写说明:** clean mathematical typography

### F15. equation-or-identity · PDF p.500 · `high`

$$
u_{\lambda}(t, x) = u(\lambda t, \lambda x)
$$

- **原始转写:** `uλ(t, x) = u(λt, λx)`
- **英文上下文:** for the navier-stokes equations [III.23]. The great u is a solution of this equation, then so is the function advantage of the compactness method (and its modsolution of the cubic nonlinear Schrödinger equation in
- **转写说明:** clean mathematical typography

### F16. equation-or-identity · PDF p.500 · `high`

$$
u_{\lambda}(t, x) = \lambda u(\lambda ^{2}t, \lambda x)
$$

- **原始转写:** `uλ(t, x) = λu(λ2t, λx)`
- **英文上下文:** solutions for all data. This is particularly important for supercritical or critical nonlinear evolution equations, which we will discuss later. For these we expect clasbetween the nonlinear scaling of the equation and
- **转写说明:** clean mathematical typography


## 定理、命题与理论陈述

### T1. 理论陈述 · PDF p.498-500 · `medium`

**中文导读：** 这是“The Method of Generalized Solutions”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> The best way to introduce generalized solutions in PDEs and explain why they are important is through the Dirichlet principle.

### T2. 公式性陈述 · PDF p.498-500 · `medium`

**中文导读：** 这是“The Method of Generalized Solutions”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> (The precise formulation of the Dirichlet principle also requires the definition of sobolev spaces [III.29 §2.4].) Let us briefly summarize the method, which has since been vastly extended so that it can be applied to a large class of linear 13 and nonlinear elliptic and parabolic equations.

### T3. 公式性陈述 · PDF p.498-500 · `medium`

**中文导读：** 这是“The Method of Generalized Solutions”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Integrating this by parts (the first term with respect to t and the second with respect to x) one obtains the following formulation: R 1 + 1 u∂ t φ + 1 R 1 + 1 u 2 ∂ x φ = 0 0 (R 1 + 1). ∀ φ ∈ C ∞ It can be shown that, under additional conditions called entropy conditions, the IVP for the Burgers equation admits a unique generalized solution that is global : that is, valid for every t ∈ R.


## 数学概念清单

- **regularity 理论 — regularity theory** · PDF p.499
- **generalized — generalized** · PDF p.499
- **函数 — function** · PDF p.499
- **par — par-** · PDF p.499
- **tial — tial** · PDF p.499
- **entropy conditions — entropy conditions** · PDF p.499
- **整体 — global** · PDF p.499
- **strictly hyperbolic — strictly hyperbolic** · PDF p.499
- **weak 解 — weak solution** · PDF p.499
- **weak — weak** · PDF p.499

## 展开的原书交叉引用

### R1. 欧拉方程与纳维-斯托克斯方程 (III.23)

- **对应英文:** The Euler and Navier-Stokes Equations
- **图谱节点:** `concept-navier-stokes`
- **出现次数:** 1
- **证据 PDF 页:** 500
> 原文在 PDF 第 500 页显式引用“欧拉方程与纳维-斯托克斯方程（III.23）”。


## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
