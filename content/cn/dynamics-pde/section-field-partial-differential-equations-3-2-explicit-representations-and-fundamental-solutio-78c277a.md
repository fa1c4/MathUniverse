---
id: section-field-partial-differential-equations-3-2-explicit-representations-and-fundamental-solutio-78c277a
lang: cn
name: 显式表示与基本解
name_other: Explicit Representations and Fundamental Solutions
name_cn: 显式表示与基本解
name_en: Explicit Representations and Fundamental Solutions
kind: section
kind_label: 原文章节
branch: dynamics-pde
branch_name: 微分方程与动力系统
summary: 本节围绕“显式表示与基本解”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“偏微分方程”以及微分方程与动力系统知识体系中的位置。
summary_cn: 本节围绕“显式表示与基本解”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“偏微分方程”以及微分方程与动力系统知识体系中的位置。
summary_en: Within “Partial Differential Equations,” this section develops the topic's definitions, questions, examples, and
  conceptual relationships for “Explicit Representations and Fundamental Solutions.” It is indexed as part of Differential
  Equations & Dynamics and connected to the source hierarchy and every explicit cross-reference detected in the book.
intuition: ''
objects:
- Kirchhoff
- 公式
- parametrices
- certain 函数 E D，which
key_ideas: []
questions:
- 解是否存在且唯一？
- 长期行为是否稳定？
- 奇性或混沌何时出现？
section: IV.12 §3.2
book_page: 473
book_page_end: 474
pdf_page: 496
pdf_page_end: 497
author: Sergiu Klainerman
status: null
status_cn: null
status_en: null
level: 4
value: 1.9200000000000002
color: '#fb923c'
keywords:
- 显式表示与基本解
- Explicit Representations and Fundamental Solutions
- IV.12 §3.2
- 偏微分方程
- Partial Differential Equations
- Kirchhoff
- 公式
- parametrices
- certain 函数 E D，which
source_synopsis_en: ''
outline: []
parent: section-field-partial-differential-equations-3-general-ideas-cfb2146
parent_article: field-partial-differential-equations
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: 3745e4c63b9178c89ae6f15a2dfc86bff2ad9301557e9b9bda090c42cdc55701
source_character_count: 3910
content_path: cn/dynamics-pde/section-field-partial-differential-equations-3-2-explicit-representations-and-fundamental-solutio-78c277a.md
relations:
- target: section-field-partial-differential-equations-3-general-ideas-cfb2146
  type: belongs_to
  label: 归属
  note: “显式表示与基本解”是“一般思想”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: concept-distributions
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“显式表示与基本解”显式引用“广义函数（III.18）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 496
  count: 1
  evidence_en:
  - (48) In the language of distribution theory [III.18], formula (48) means that E d , as a distribution, satisfies
- target: concept-fourier-transform
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“显式表示与基本解”显式引用“傅里叶变换（III.27）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 496
  count: 1
  evidence_en:
  - stant coefficients is based on the fourier transform [III.27]. For example, consider the heat equation ∂ t - Δ u = 0 in
    one space dimension, with initial con-
math_content_version: 0.5.0
source_catalog_id: section-field-partial-differential-equations-3-2-explicit-representations-and-fundamental-solutio-78c277a
definition_count: 2
theory_statement_count: 10
formula_count: 25
concept_marker_count: 4
expanded_reference_count: 2
formula_confidence:
  high: 21
  low: 3
  medium: 1
---

# 显式表示与基本解

> English: **Explicit Representations and Fundamental Solutions**

## 概览

本节围绕“显式表示与基本解”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“偏微分方程”以及微分方程与动力系统知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**微分方程与动力系统**
- 原书位置：**IV.12 §3.2**
- 书中页码：**473**
- PDF 页码：**496**
- 作者：**Sergiu Klainerman**
- 所属文章：**偏微分方程** / Partial Differential Equations

## 核心问题

- 解是否存在且唯一？
- 长期行为是否稳定？
- 奇性或混沌何时出现？

## 直接联系

- **归属** → **一般思想**：“显式表示与基本解”是“一般思想”之下的原文章节节点。
- **书内交叉引用** → **广义函数**：原书在“显式表示与基本解”中显式指向“广义函数”（聚合 1 次）。
- **书内交叉引用** → **傅里叶变换**：原书在“显式表示与基本解”中显式指向“傅里叶变换”（聚合 1 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# Explicit Representations and Fundamental Solutions：完整数学理论卡

> English: **Explicit Representations and Fundamental Solutions**

## 来源与覆盖

- **原书位置:** IV.12 §3.2
- **数学分支:** dynamics-pde
- **定义陈述:** 2
- **理论陈述:** 10
- **公式:** 25
- **概念标记:** 4
- **显式引用:** 2

## 严谨定义与定义性陈述

### D1. certain 函数 E D，which

- **英文术语:** certain function E d, which
- **证据位置:** PDF p.496-497; confidence `high`

**中文结构化表述：** 原文将该对象命名为“certain 函数 E D，which”；严格条件见英文陈述。

**原文严谨表述：**

> For example, the solution to the IVP for the heat equation in R 1 + d, that is, the problem of finding a function u that + satisfies - ∂ t u + Δ u = 0, u(0, x) = u 0 (x), for t ⩾ 0, is given by R d E d (t, x - y)u 0 (y) d y u(t, x) = for a certain function E d, which is called the fundamental solution of the heat operator - ∂ t + Δ.

### D2. 公式

- **英文术语:** formula
- **证据位置:** PDF p.496-497; confidence `medium`

**中文结构化表述：** “公式”的严格含义由下列英文陈述给出。

**原文严谨表述：**

> (48) In the language of distribution theory [III.18], formula (48) means that E d, as a distribution, satisfies the equation (- ∂ t + Δ)E d = δ 0, where δ 0 is the Dirac distribution in R 1 + d supported at the origin.


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. equation-or-identity · PDF p.496 · `high`

$$
u(0, x) = u_{0}(x),
$$

- **原始转写:** `u(0, x) = u0(x),`
- **英文上下文:** + -∂tu + Δu = 0, Rd Ed(t, x -y)u0(y) dy u(t, x) =
- **转写说明:** clean mathematical typography

### F2. equation-or-identity · PDF p.496 · `high`

$$
-\partial _{t}u + \Delta u = 0,
$$

- **原始转写:** `-∂tu + Δu = 0,`
- **英文上下文:**, that is, the problem of finding a function u that + u(0, x) = u0(x), Rd Ed(t, x -y)u0(y) dy
- **转写说明:** clean mathematical typography

### F3. mathematical-expression · PDF p.496 · `high`

$$
E_{\mathbb{R} d d}(t, x -y)u_{0}(y) dy
$$

- **原始转写:** `Rd Ed(t, x -y)u0(y) dy`
- **英文上下文:** -∂tu + Δu = 0, u(0, x) = u0(x), u(t, x) = 0(Rd+1), we
- **转写说明:** clean mathematical typography

### F4. equation-or-identity · PDF p.496 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
u(t, x) =
```

- **原始转写:** `u(t, x) =`
- **英文上下文:** u(0, x) = u0(x), Rd Ed(t, x -y)u0(y) dy 0(Rd+1), we (48)
- **转写说明:** expression appears truncated

### F5. mathematical-expression · PDF p.496 · `high`

$$
(_{0}\mathbb{R}^{d + 1} )
$$

- **原始转写:** `0(Rd+1)`
- **英文上下文:** Rd Ed(t, x -y)u0(y) dy u(t, x) = (48) 0(Rd+1). A similar notion of
- **转写说明:** clean mathematical typography

### F6. mathematical-expression · PDF p.496 · `high`

$$
e^{+\infty - i x\xi} u(t, x) dx.
$$

- **原始转写:** `+∞e-ixξu(t, x) dx.`
- **英文上下文:** (48) 0(Rd+1). A similar notion of u(t, ξ)^ = -∞
- **转写说明:** clean mathematical typography

### F7. equation-or-identity · PDF p.496 · `high`

$$
u(t, \xi )^ =_{-\infty}
$$

- **原始转写:** `u(t, ξ)^ =-∞`
- **英文上下文:** +∞ e-ixξu(t, x) dx. ∂t ^u(t, ξ) = -ξ2u(t, ξ),^ u(^0, ξ) = ^u0(ξ).
- **转写说明:** clean mathematical typography

### F8. equation-or-identity · PDF p.496 · `high`

$$
\partial _{t} ^u(t, \xi ) = -\xi ^{2}u(t, \xi ),
$$

- **原始转写:** `∂t ^u(t, ξ) = -ξ2u(t, ξ),`
- **英文上下文:** u(t, ξ)^ = -∞ u(^0, ξ) = ^u0(ξ).
- **转写说明:** clean mathematical typography

### F9. equation-or-identity · PDF p.496 · `high`

$$
u(^0, \xi ) = ^u_{0}(\xi ).
$$

- **原始转写:** `u(^0, ξ) = ^u0(ξ).`
- **英文上下文:** -∞ ∂t ^u(t, ξ) = -ξ2u(t, ξ),^
- **转写说明:** clean mathematical typography

### F10. transform · PDF p.497 · `medium`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
u(t, x):
```

- **原始转写:** `u(t, x):`
- **英文上下文:** the help of the inverse Fourier transform, we derive a +∞ eixξe-t|ξ|2u^0(ξ) dξ.
- **转写说明:** fragment, residual prose, or long multi-line expression

### F11. transform · PDF p.497 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
e^{+\infty i x\xi} e^{- t | \xi | 2} u^_{0}(\xi ) d\xi.
```

- **原始转写:** `+∞eixξe-t|ξ|2u^0(ξ) dξ.`
- **英文上下文:** the help of the inverse Fourier transform, we derive a formula for u(t, x): u(t, x) = (2π)-1 -∞
- **转写说明:** clean mathematical typography

### F12. equation-or-identity · PDF p.497 · `high`

$$
u(t, x) = (2\pi )^{- 1}
$$

- **原始转写:** `u(t, x) = (2π)-1`
- **英文上下文:** +∞ eixξe-t|ξ|2u^0(ξ) dξ. -∞ Similar formulas can be derived for our other basic evo-
- **转写说明:** clean mathematical typography

### F13. mathematical-expression · PDF p.497 · `high`

$$
-\partial ^{2}
$$

- **原始转写:** `-∂2`
- **英文上下文:** Similar formulas can be derived for our other basic evolution equations. For example, in the case of the wave that R3 eixξ cos(t|ξ|)u^0(ξ) dξ.
- **转写说明:** clean mathematical typography

### F14. equation-or-identity · PDF p.497 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
u_{t} + \Delta u =
```

- **原始转写:** `tu + Δu =`
- **英文上下文:** tu + Δu = 0 in three dimensions, subject
- **转写说明:** expression appears truncated

### F15. equation-or-identity · PDF p.497 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
u(0, x) = u_{0}, \partial _{t}u(0, x) =
```

- **原始转写:** `u(0, x) = u0, ∂tu(0, x) =`
- **英文上下文:** Similar formulas can be derived for our other basic evolution equations. For example, in the case of the wave that R3 eixξ cos(t|ξ|)u^0(ξ) dξ.
- **转写说明:** expression appears truncated

### F16. mathematical-expression · PDF p.497 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
e_{\mathbb{R} 3}^{i x\xi} \cos(t|\xi |)u^_{0}(\xi ) d\xi.
```

- **原始转写:** `R3 eixξ cos(t|ξ|)u^0(ξ) dξ.`
- **英文上下文:** to the initial data u(0, x) = u0, ∂tu(0, x) = 0, we find that u(t, x) = (2π)-3 (49)
- **转写说明:** clean mathematical typography

### F17. equation-or-identity · PDF p.497 · `high`

$$
u(t, x) = (2\pi )^{- 3}
$$

- **原始转写:** `u(t, x) = (2π)-3`
- **英文上下文:** that R3 eixξ cos(t|ξ|)u^0(ξ) dξ. (49) After some work, one can reexpress formula (49) in the
- **转写说明:** clean mathematical typography

### F18. mathematical-expression · PDF p.497 · `high`

$$
(4\pi t)^{- 1}
$$

- **原始转写:** `(4πt)-1`
- **英文上下文:** After some work, one can reexpress formula (49) in the form u0(y) da(y),
- **转写说明:** clean mathematical typography

### F19. mathematical-expression · PDF p.497 · `high`

$$
u_{0}(y) da(y)
$$

- **原始转写:** `u0(y) da(y)`
- **英文上下文:** form (4πt)-1, (50)
- **转写说明:** clean mathematical typography

### F20. equation-or-identity · PDF p.497 · `high`

$$
u(t, x) = \partial _{t}
$$

- **原始转写:** `u(t, x) = ∂t`
- **英文上下文:**, (50) |x-y|=t where da is the area element of the sphere |x-y| = t of
- **转写说明:** clean mathematical typography

### F21. equation-or-identity · PDF p.497 · `high`

$$
|x-y|=t
$$

- **原始转写:** `|x-y|=t`
- **英文上下文:** (50) u(t, x) = ∂t where da is the area element of the sphere |x-y| = t of radius t centered at x. This is the well-known Kirchhoff
- **转写说明:** clean mathematical typography

### F22. inequality · PDF p.497 · `high`

$$
|_{\mathbb{R} 3}u(t, x)|^{2} dx \le C∥u_{0}∥^{2}
$$

- **原始转写:** `R3 |u(t, x)|2 dx ⩽C∥u0∥2`
- **英文上下文:** Plancherel identity it is very easy to deduce from (49) the L2bound L2(R3), while the possibility of obtaining such a bound from
- **转写说明:** clean mathematical typography

### F23. mathematical-expression · PDF p.497 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
,_{L 2 ( \mathbb{R} 3 )}
```

- **原始转写:** `L2(R3),`
- **英文上下文:** the L2bound R3 |u(t, x)|2 dx ⩽C∥u0∥2 while the possibility of obtaining such a bound from (50) seems unlikely since the formula involves a deriva-
- **转写说明:** clean mathematical typography

### F24. inequality · PDF p.497 · `high`

$$
B_{a} = {|x -x_{0}| \le a}, \text{then} u(t, x)
$$

- **原始转写:** `Ba = {|x -x0| ⩽a}, then u(t, x)`
- **英文上下文:** information about the domain of influence. Indeed, we can see immediately from the formula that if u0 is zero zero outside the ball Ba+|t| for any time t. This fact does not seem at all transparent in the Fourier-based
- **转写说明:** clean mathematical typography

### F25. mathematical-expression · PDF p.497 · `high`

$$
B_{a +| t |}
$$

- **原始转写:** `Ba+|t|`
- **英文上下文:** zero outside the ball Ba+|t| for any time t. This fact
- **转写说明:** clean mathematical typography


## 定理、命题与理论陈述

### T1. 公式性陈述 · PDF p.496-497 · `medium`

**中文导读：** 这是“Explicit Representations and Fundamental Solutions”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> This function can be defined explicitly: when t ⩽ 0 it is 0, and when t > 0 it is given by the formula E d (t, x) = (4 πt) - d/ 2 e -| x | 2 / 4 t.

### T2. 公式性陈述 · PDF p.496-497 · `medium`

**中文导读：** 这是“Explicit Representations and Fundamental Solutions”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> (48) In the language of distribution theory [III.18], formula (48) means that E d, as a distribution, satisfies the equation (- ∂ t + Δ)E d = δ 0, where δ 0 is the Dirac distribution in R 1 + d supported at the origin.

### T3. 公式性陈述 · PDF p.496-497 · `medium`

**中文导读：** 这是“Explicit Representations and Fundamental Solutions”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> This can be solved by a simple integration, which results in the formula ˆ u(t, ξ) = ˆ u 0 (ξ) e - t | ξ | 2.

### T4. 公式性陈述 · PDF p.496-497 · `medium`

**中文导读：** 这是“Explicit Representations and Fundamental Solutions”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> That is, any function that is smooth and has compact support in R 1 + d. the help of the inverse Fourier transform, we derive a formula for u(t, x) : +∞ e i xξ e - t | ξ | 2 u ˆ 0 (ξ) d ξ. u(t, x) = (2 π) - 1 -∞ Similar formulas can be derived for our other basic evolution equations.

### T5. 公式性陈述 · PDF p.496-497 · `medium`

**中文导读：** 这是“Explicit Representations and Fundamental Solutions”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> For example, in the case of the wave equation - ∂ 2 t u + Δ u = 0 in three dimensions, subject to the initial data u(0, x) = u 0, ∂ t u(0, x) = 0, we find that R 3 e i xξ cos (t | ξ |) u ˆ 0 (ξ) d ξ. u(t, x) = (2 π) - 3 After some work, one can reexpress formula (49) in the form (4 πt) - 1 u 0 (y) d a(y) u(t, x) = ∂ t | x - y |= t where d a is the area element of the sphere | x - y | = t of radius t centered at x.

### T6. 公式性陈述 · PDF p.496-497 · `medium`

**中文导读：** 这是“Explicit Representations and Fundamental Solutions”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> This is the well-known Kirchhoff formula.

### T7. 公式性陈述 · PDF p.496-497 · `medium`

**中文导读：** 这是“Explicit Representations and Fundamental Solutions”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Using the Plancherel identity it is very easy to deduce from (49) the L 2 bound R 3 | u(t, x) | 2 d x ⩽ C ∥ u 0 ∥ 2 L 2 (R 3), while the possibility of obtaining such a bound from (50) seems unlikely since the formula involves a derivative.

### T8. 公式性陈述 · PDF p.496-497 · `medium`

**中文导读：** 这是“Explicit Representations and Fundamental Solutions”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Indeed, we can see immediately from the formula that if u 0 is zero outside the ball B a = {| x - x 0 | ⩽ a}, then u(t, x) is zero outside the ball B a +| t | for any time t.

### T9. 公式性陈述 · PDF p.496-497 · `medium`

**中文导读：** 这是“Explicit Representations and Fundamental Solutions”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> This fact does not seem at all transparent in the Fourier-based formula (49).

### T10. 公式性陈述 · PDF p.496-497 · `medium`

**中文导读：** 这是“Explicit Representations and Fundamental Solutions”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> There are two possible types of constructions: those in physical space, which mimic the physical-space formula (50), and those in Fourier space, which mimic the formula (49).


## 数学概念清单

- **Kirchhoff — Kirchhoff** · PDF p.497
- **公式 — formula** · PDF p.497
- **parametrices — parametrices** · PDF p.497
- **certain 函数 E D，which — certain function E d, which** · PDF p.496

## 展开的原书交叉引用

### R1. 广义函数 (III.18)

- **对应英文:** Distributions
- **图谱节点:** `concept-distributions`
- **出现次数:** 1
- **证据 PDF 页:** 496
> 原文在 PDF 第 496 页显式引用“广义函数（III.18）”。

### R2. 傅里叶变换 (III.27)

- **对应英文:** The Fourier Transform
- **图谱节点:** `concept-fourier-transform`
- **出现次数:** 1
- **证据 PDF 页:** 496
> 原文在 PDF 第 496 页显式引用“傅里叶变换（III.27）”。


## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
