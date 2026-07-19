---
id: section-field-partial-differential-equations-2-5-standard-classification-4554c79
lang: cn
name: 标准分类
name_other: Standard Classification
name_cn: 标准分类
name_en: Standard Classification
kind: section
kind_label: 原文章节
branch: dynamics-pde
branch_name: 微分方程与动力系统
summary: 本节围绕“标准分类”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“偏微分方程”以及微分方程与动力系统知识体系中的位置。
summary_cn: 本节围绕“标准分类”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“偏微分方程”以及微分方程与动力系统知识体系中的位置。
summary_en: Within “Partial Differential Equations,” this section studies classification, equivalence, and the invariants
  used to distinguish objects for “Standard Classification.” It is indexed as part of Differential Equations & Dynamics and
  connected to the source hierarchy and every explicit cross-reference detected in the book.
intuition: ''
objects:
- 椭圆
- hyperbolic
- parabolic
- dispersive
- boundary-value 问题
- symmetric hyperbolic
- 能量 type priori esti
- mates
- propagation的有限 speed
- Kirchhoffformula
- 线性域理论
- gauge 域理论
- Yang-Mills equa
- tions
- steady-state
- Lewy 算子
- 局部 solvability
- dispersion
- dissipate
- nonrelativistic limit
- 解析 con
- tinuation
key_ideas: []
questions:
- 解是否存在且唯一？
- 长期行为是否稳定？
- 奇性或混沌何时出现？
section: IV.12 §2.5
book_page: 468
book_page_end: 471
pdf_page: 491
pdf_page_end: 494
author: Sergiu Klainerman
status: null
status_cn: null
status_en: null
level: 4
value: 1.9200000000000002
color: '#fb923c'
keywords:
- 标准分类
- Standard Classification
- IV.12 §2.5
- 偏微分方程
- Partial Differential Equations
- 椭圆
- hyperbolic
- parabolic
- dispersive
- boundary-value 问题
- symmetric hyperbolic
- 能量 type priori esti
- mates
- propagation的有限 speed
- Kirchhoffformula
- 线性域理论
- gauge 域理论
- Yang-Mills equa
- tions
- steady-state
- Lewy 算子
- 局部 solvability
- dispersion
- dissipate
- nonrelativistic limit
- 解析 con
- tinuation
source_synopsis_en: ''
outline: []
parent: section-field-partial-differential-equations-2-general-equations-59a8417
parent_article: field-partial-differential-equations
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: ed6417145af8b85922f0e4a0d4c6c3ee6537d79643222b2b48e491114c788ef2
source_character_count: 12573
content_path: cn/dynamics-pde/section-field-partial-differential-equations-2-5-standard-classification-4554c79.md
relations:
- target: section-field-partial-differential-equations-2-general-equations-59a8417
  type: belongs_to
  label: 归属
  note: “标准分类”是“一般方程”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: section-field-general-relativity-1-1-einstein-1905-f34c6a2
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“标准分类”显式引用“Einstein, 1905（IV.13 §1.1）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 493
  count: 1
  evidence_en:
  - appear in gauge field theories such as maxwell’s equations [IV.13 §1.1] ∂ α F αβ = 0 or the Yang-Mills equations D α F
    αβ = 0. Finally, the Einstein equations (14) are
- target: concept-waves-solitons
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“标准分类”显式引用“线性与非线性波、孤子（III.49）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 494
  count: 1
  evidence_en:
  - ior. For instance, the korteweg-de vries equation [III.49], ∂ t u + ∂ 3
- target: concept-variational-methods
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“标准分类”显式引用“变分方法（III.94）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 493
  count: 1
  evidence_en:
  - equations can also be derived, directly, by well-defined variational principles [III.94]. Finally, a few words about parabolic
    equations and
math_content_version: 0.5.0
source_catalog_id: section-field-partial-differential-equations-2-5-standard-classification-4554c79
definition_count: 11
theory_statement_count: 10
formula_count: 36
concept_marker_count: 22
expanded_reference_count: 3
formula_confidence:
  high: 30
  low: 6
---

# 标准分类

> English: **Standard Classification**

## 概览

本节围绕“标准分类”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“偏微分方程”以及微分方程与动力系统知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**微分方程与动力系统**
- 原书位置：**IV.12 §2.5**
- 书中页码：**468**
- PDF 页码：**491**
- 作者：**Sergiu Klainerman**
- 所属文章：**偏微分方程** / Partial Differential Equations

## 核心问题

- 解是否存在且唯一？
- 长期行为是否稳定？
- 奇性或混沌何时出现？

## 直接联系

- **归属** → **一般方程**：“标准分类”是“一般方程”之下的原文章节节点。
- **书内交叉引用** → **爱因斯坦，1905**：原书在“标准分类”中显式指向“爱因斯坦，1905”（聚合 1 次）。
- **书内交叉引用** → **线性与非线性波、孤子**：原书在“标准分类”中显式指向“线性与非线性波、孤子”（聚合 1 次）。
- **书内交叉引用** → **变分方法**：原书在“标准分类”中显式指向“变分方法”（聚合 1 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# Standard Classification：完整数学理论卡

> English: **Standard Classification**

## 来源与覆盖

- **原书位置:** IV.12 §2.5
- **数学分支:** dynamics-pde
- **定义陈述:** 11
- **理论陈述:** 10
- **公式:** 36
- **概念标记:** 22
- **显式引用:** 3

## 严谨定义与定义性陈述

### D1. hyperbolic

- **英文术语:** hyperbolic
- **证据位置:** PDF p.491-494; confidence `medium`

**中文结构化表述：** “hyperbolic”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> The equations modeled by the Laplace equation are called elliptic, while those modeled by the wave equation are called hyperbolic.

### D2. dispersive

- **英文术语:** dispersive
- **证据位置:** PDF p.491-494; confidence `medium`

**中文结构化表述：** “dispersive”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> The general classes of equations that they resemble are called parabolic and dispersive, respectively.

### D3. 椭圆

- **英文术语:** elliptic
- **证据位置:** PDF p.491-494; confidence `high`

**中文结构化表述：** 原文将该对象命名为“椭圆”；严格条件见英文陈述。

**原文严谨表述：**

> A linear, or quasilinear, N × N system with no characteristic hypersurfaces is called elliptic.

### D4. boundary-value 问题

- **英文术语:** boundary-value problems
- **证据位置:** PDF p.491-494; confidence `medium`

**中文结构化表述：** “boundary-value 问题”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> These are called boundary-value problems (BVPs).

### D5. Definition 5

- **英文术语:** Definition 5
- **证据位置:** PDF p.491-494; confidence `medium`

**中文结构化表述：** “”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> We say that the Dirichlet problem for the Laplace equation is wellposed.

### D6. tions

- **英文术语:** tions
- **证据位置:** PDF p.491-494; confidence `high`

**中文结构化表述：** “tions”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> This problem is well-posed for all continuous functions f defined on ∂D with zero mean average.

### D7. Definition 7

- **英文术语:** Definition 7
- **证据位置:** PDF p.491-494; confidence `medium`

**中文结构化表述：** “”的严格含义由下列英文陈述给出。

**原文严谨表述：**

> This means that for any smooth initial data u 0, u 1 we can find a unique solution of the equation, which depends continuously on u 0, u 1.

### D8. hyperbolic

- **英文术语:** hyperbolic
- **证据位置:** PDF p.491-494; confidence `medium`

**中文结构化表述：** “hyperbolic”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> One of the most useful classes of hyperbolic equations, which includes most of the important known examples, consists of equations of the form d ∑ A 0 (t, x, u)∂ t u + A i (t, x, u)∂ i u = F(t, x, u), i = 1 u | H = u 0, (42) where all the coefficients A 0, A 1,..., A d are symmetric N × N matrices and H is given by ψ(t, x) = 0.

### D9. symmetric hyperbolic

- **英文术语:** symmetric hyperbolic
- **证据位置:** PDF p.491-494; confidence `high`

**中文结构化表述：** 原文将该对象命名为“symmetric hyperbolic”；严格条件见英文陈述。

**原文严谨表述：**

> A system (42) that satisfies these conditions is called symmetric hyperbolic.

### D10. symmetric hyperbolic

- **英文术语:** symmetric hyperbolic
- **证据位置:** PDF p.491-494; confidence `high`

**中文结构化表述：** 原文将该对象命名为“symmetric hyperbolic”；严格条件见英文陈述。

**原文严谨表述：**

> It is called the local existence and uniqueness of solutions for symmetric hyperbolic systems.

### D11. Definition 11

- **英文术语:** Definition 11
- **证据位置:** PDF p.491-494; confidence `medium`

**中文结构化表述：** “”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> By “point” we mean that p is a spacetime point (t, x) ∈ R 1 + d.


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. equation-or-identity · PDF p.492 · `high`

$$
\partial _{t}u(0, x) = u_{1}
$$

- **原始转写:** `∂tu(0, x) = u1`
- **英文上下文:** classical solutions. u(0, x) = u0(x), d \sum
- **转写说明:** clean mathematical typography

### F2. equation-or-identity · PDF p.492 · `high`

$$
u(0, x) = u_{0}(x),
$$

- **原始转写:** `u(0, x) = u0(x),`
- **英文上下文:** and H and sufficiently smooth initial conditions u0. In classical solutions. ∂tu(0, x) = u1 d
- **转写说明:** clean mathematical typography

### F3. equation-or-identity · PDF p.492 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
\psi (t, x) =
```

- **原始转写:** `ψ(t, x) =`
- **英文上下文:** spacelike hypersurface ψ(t, x) = 0 (see (41)). However,
- **转写说明:** expression appears truncated

### F4. mathematical-expression · PDF p.492 · `high`

$$
D \subset \mathbb{R}^{n}
$$

- **原始转写:** `D ⊂Rn`
- **英文上下文:** tion) at the boundary of a domain D ⊂Rn. These are
- **转写说明:** clean mathematical typography

### F5. equation-or-identity · PDF p.492 · `high`

$$
u|_{\partial D} = u_{0}
$$

- **原始转写:** `u|∂D = u0`
- **英文上下文:** ple is the Dirichlet boundary condition u|∂D = u0 for
- **转写说明:** clean mathematical typography

### F6. mathematical-expression · PDF p.492 · `high`

$$
D \subset \mathbb{R}^{n}.
$$

- **原始转写:** `D ⊂Rn.`
- **英文上下文:** the Laplace equation Δu = 0 in a domain D ⊂Rn.
- **转写说明:** clean mathematical typography

### F7. equation-or-identity · PDF p.492 · `high`

$$
n[u]|_{\partial D} = f
$$

- **原始转写:** `n[u]|∂D = f`
- **英文上下文:** n[u]|∂D = f, where n is the exterior unit normal to the
- **转写说明:** clean mathematical typography

### F8. definition · PDF p.492 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
A^{0}(t, x, u)\partial _{t}u +
```

- **原始转写:** `A0(t, x, u)∂tu +`
- **英文上下文:** n[u]|∂D = f, where n is the exterior unit normal to the boundary. This problem is well-posed for all continuous functions f defined on ∂D with zero mean average. A typical problem of general theory is to classify
- **转写说明:** expression appears truncated

### F9. equation-or-identity · PDF p.492 · `high`

$$
A_{i = 1 i}(t, x, u)\partial _{i}u = F(t, x, u),
$$

- **原始转写:** `i=1Ai(t, x, u)∂iu = F(t, x, u),`
- **英文上下文:** d \sum u|H = u0, (42)
- **转写说明:** clean mathematical typography

### F10. equation-or-identity · PDF p.492 · `high`

$$
u|_{H} = u_{0},
$$

- **原始转写:** `u|H = u0,`
- **英文上下文:** Ai(t, x, u)∂iu = F(t, x, u), i=1 (42) d
- **转写说明:** clean mathematical typography

### F11. matrix · PDF p.492 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
A^{0}(t, x, u)\partial _{t}\psi (t, x) +
```

- **原始转写:** `A0(t, x, u)∂tψ(t, x) +`
- **英文上下文:** system is well-posed provided that the matrix ing general fact: Classical solutions of elliptic equations with smooth (or real-analytic) coefficients in a regular domain D are
- **转写说明:** expression appears truncated

### F12. equation-or-identity · PDF p.492 · `high`

$$
A_{i = 1 i}(t, x, u)\partial _{i}\psi (t, x)
$$

- **原始转写:** `i=1Ai(t, x, u)∂iψ(t, x)`
- **英文上下文:** d \sum t, the condition (43) =
- **转写说明:** clean mathematical typography

### F13. mathematical-expression · PDF p.492 · `high`

$$
\forall \xi \in \mathbb{R}^{N}.
$$

- **原始转写:** `∀ξ ∈RN.`
- **英文上下文:** = (A0ξ, ξ) ⩾c|ξ|2
- **转写说明:** clean mathematical typography

### F14. inequality · PDF p.492 · `high`

$$
(A^{0}\xi, \xi ) \ge c|\xi |^{2}
$$

- **原始转写:** `(A0ξ, ξ) ⩾c|ξ|2`
- **英文上下文:** t, the condition (43) = ∀ξ ∈RN.
- **转写说明:** clean mathematical typography

### F15. equation-or-identity · PDF p.493 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
\partial ^{\alpha}F_{\alpha \beta} =
```

- **原始转写:** `∂αFαβ =`
- **英文上下文:** tions [IV.13 §1.1] ∂αFαβ = 0 or the Yang-Mills equa-
- **转写说明:** expression appears truncated

### F16. equation-or-identity · PDF p.493 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
D^{\alpha}F_{\alpha \beta} =
```

- **原始转写:** `DαFαβ =`
- **英文上下文:** tions DαFαβ = 0. Finally, the Einstein equations (14) are
- **转写说明:** expression appears truncated

### F17. equation-or-identity · PDF p.493 · `high`

$$
u_{( 0 )} = u_{0}
$$

- **原始转写:** `u(0) = u0`
- **英文上下文:** for ODEs. One starts by taking u(0) = u0 in a neighbor-
- **转写说明:** clean mathematical typography

### F18. mathematical-expression · PDF p.493 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
A^{0}(t, x, u_{(n - 1 )} )\partial _{t}u_{(n)} +
```

- **原始转写:** `A0(t, x, u(n-1))∂tu(n) +`
- **英文上下文:** d \sum Ai(t, x, u(n-1))∂iu(n) i=1
- **转写说明:** expression appears truncated

### F19. equation-or-identity · PDF p.493 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
= F(t, x, u_{i = 1}A_{i}(t, x, u_{(n - 1 )}),_{(n - 1 )} )\partial _{i}u_{(n)}
```

- **原始转写:** `= F(t, x, ui=1Ai(t, x, u(n-1)),(n-1))∂iu(n)`
- **英文上下文:** \sum A0(t, x, u(n-1))∂tu(n) + u(n)|H = u0. Notice that at each stage of the iteration we have to
- **转写说明:** clean mathematical typography

### F20. equation-or-identity · PDF p.493 · `high`

$$
u_{(n)} |H = u_{0}.
$$

- **原始转写:** `u(n)|H = u0.`
- **英文上下文:** i=1 = F(t, x, u(n-1)), Notice that at each stage of the iteration we have to solve a linear equation. Linearization is an extremely
- **转写说明:** clean mathematical typography

### F21. equation-or-identity · PDF p.493 · `high`

$$
\partial _{t}u -Lu = f
$$

- **原始转写:** `∂tu -Lu = f`
- **英文上下文:** between the elliptic and hyperbolic ones. Large classes of useful equations of these types are given by (44) and
- **转写说明:** clean mathematical typography

### F22. equation-or-identity · PDF p.493 · `high`

$$
\partial _{t}u + Lu = f,
$$

- **原始转写:** `∂tu + Lu = f,`
- **英文上下文:** (44) and (45) respectively, where L is an elliptic second-order oper-
- **转写说明:** clean mathematical typography

### F23. definition · PDF p.493 · `high`

$$
u = u(t, x)
$$

- **原始转写:** `u = u(t, x)`
- **英文上下文:** ator. One looks for solutions u = u(t, x), defined for
- **转写说明:** clean mathematical typography

### F24. inequality · PDF p.493 · `high`

$$
t \ge t_{0}
$$

- **原始转写:** `t ⩾t0`
- **英文上下文:** t ⩾t0, with the prescribed initial condition
- **转写说明:** clean mathematical typography

### F25. definition · PDF p.493 · `high`

$$
u(t_{0}, x) = u_{0}(x)
$$

- **原始转写:** `u(t0, x) = u0(x)`
- **英文上下文:** ator. One looks for solutions u = u(t, x), defined for t ⩾t0, with the prescribed initial condition (46) on the hypersurface t = t0. Strictly speaking, this
- **转写说明:** clean mathematical typography

### F26. mathematical-expression · PDF p.493 · `high`

$$
u_{(n - 1 )}
$$

- **原始转写:** `u(n-1)`
- **英文上下文:** u(n-1). This step requires energy type a priori esti-
- **转写说明:** clean mathematical typography

### F27. equation-or-identity · PDF p.493 · `high`

$$
t = t_{0}
$$

- **原始转写:** `t = t0`
- **英文上下文:** on the hypersurface t = t0. Strictly speaking, this
- **转写说明:** clean mathematical typography

### F28. equation-or-identity · PDF p.493 · `high`

$$
u_{t} at t = t_{0}
$$

- **原始转写:** `tu at t = t0`
- **英文上下文:** hypersurface is characteristic, since the order of the equation is 2 and we cannot determine ∂2 directly from the equation. Yet this is not a serious problem; we can still determine ∂2
- **转写说明:** clean mathematical typography

### F29. mathematical-expression · PDF p.493 · `high`

$$
-\partial _{t}u+\Delta u
$$

- **原始转写:** `-∂tu+Δu`
- **英文上下文:** For example, the heat equation -∂tu+Δu is well-posed
- **转写说明:** clean mathematical typography

### F30. mathematical-expression · PDF p.493 · `high`

$$
B_{a}(x_{0})
$$

- **原始转写:** `Ba(x0)`
- **英文上下文:** data at t = 0 is zero outside a ball Ba(x0) of radius
- **转写说明:** clean mathematical typography

### F31. mathematical-expression · PDF p.493 · `high`

$$
x_{0} \in \mathbb{R}^{3}
$$

- **原始转写:** `x0 ∈R3`
- **英文上下文:** a > 0 centered at x0 ∈R3, then at time t > 0 the
- **转写说明:** clean mathematical typography

### F32. mathematical-expression · PDF p.493 · `high`

$$
B_{a + ct} (x_{0})
$$

- **原始转写:** `Ba+ct(x0)`
- **英文上下文:** solution u is zero outside the ball Ba+ct(x0). In gen-
- **转写说明:** clean mathematical typography

### F33. mathematical-expression · PDF p.493 · `high`

$$
(t, x) \in \mathbb{R}^{1 + d}.
$$

- **原始转写:** `(t, x) ∈R1+d.`
- **英文上下文:** 7. By “point” we mean that p is a spacetime point (t, x) ∈R1+d.
- **转写说明:** clean mathematical typography

### F34. inequality · PDF p.494 · `high`

$$
t > t_{0}
$$

- **原始转写:** `t > t0`
- **英文上下文:** smooth (or real analytic in x) for t > t0 even if the ini-
- **转写说明:** clean mathematical typography

### F35. definition · PDF p.494 · `high`

$$
u :\mathbb{R} \times \mathbb{C} \to \mathbb{C},
$$

- **原始转写:** `u : R × C →C,`
- **英文上下文:** defined on complex-valued functions u : R × C →C,
- **转写说明:** clean mathematical typography

### F36. equation-or-identity · PDF p.494 · `high`

$$
\partial _{t}u + \partial \frac{3}{x}u = 6u\partial _{x}u,
$$

- **原始转写:** `∂tu + ∂x3u = 6u∂xu,`
- **英文上下文:** [III.49], This concerns various ill-posed problems where solutions may not always exist, but one still has uniqueis a dispersive PDE that models the behavior of small-
- **转写说明:** clean mathematical typography


## 定理、命题与理论陈述

### T1. 定理 · PDF p.491-494 · `high`

**中文导读：** 这是“Standard Classification”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> 2.5 Standard Classification The different behavior of the Laplace and wave equations mentioned above illustrates the fundamental difference between ODEs and PDEs and the illusory generality of the CK theorem.

### T2. 理论陈述 · PDF p.491-494 · `medium`

**中文导读：** 这是“Standard Classification”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> As a consequence of our propagation-of-singularities principle, we deduce, heuristically at least, the following general fact: Classical solutions of elliptic equations with smooth (or real-analytic) coefficients in a regular domain D are smooth (or real analytic) in the interior of D, whatever the degree of smoothness of the boundary conditions.

### T3. 定理 · PDF p.491-494 · `high`

**中文导读：** 这是“Standard Classification”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> In that sense, they provide the natural class of equations for which one can prove a result similar to the local existence theorem for ODEs.

### T4. 理论陈述 · PDF p.491-494 · `medium`

**中文导读：** 这是“Standard Classification”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Moreover, this heuristic principle holds, in general, only for classical solutions of a nonlinear equation.

### T5. 定理 · PDF p.491-494 · `high`

**中文导读：** 这是“Standard Classification”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Theorem (fundamental theorem for hyperbolic equations).

### T6. 定理 · PDF p.491-494 · `high`

**中文导读：** 这是“Standard Classification”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> (i) The local character of the theorem is essential, just as it was for the general propagationof-singularities principle discussed earlier, since the result cannot be globalized in the particular case of the Burgers equation (21), which fits trivially into the framework of general nonlinear symmetric hyperbolic systems.

### T7. 定理 · PDF p.491-494 · `high`

**中文导读：** 这是“Standard Classification”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> A precise version of the theorem above gives a lower bound on how large D can be.

### T8. 定理 · PDF p.491-494 · `high`

**中文导读：** 这是“Standard Classification”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> (ii) The proof of the theorem is based on a variation of the Picard iteration method that we encountered earlier for ODEs.

### T9. 公式性陈述 · PDF p.491-494 · `medium`

**中文导读：** 这是“Standard Classification”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> The formula allows us to conclude that if the initial data at t = 0 is zero outside a ball B a (x 0) of radius a > 0 centered at x 0 ∈ R 3, then at time t > 0 the solution u is zero outside the ball B a + ct (x 0).

### T10. 理论陈述 · PDF p.491-494 · `medium`

**中文导读：** 这是“Standard Classification”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> For example, one can show that if the coefficients a ij and f are smooth (or real analytic), then the solution u must be smooth (or real analytic in x) for t > t 0 even if the initial data u 0 is not smooth, which is consistent with our propagation-of-singularities principle.


## 数学概念清单

- **椭圆 — elliptic** · PDF p.491
- **hyperbolic — hyperbolic** · PDF p.491
- **parabolic — parabolic** · PDF p.491
- **dispersive — dispersive** · PDF p.491
- **boundary-value 问题 — boundary-value problems** · PDF p.492
- **symmetric hyperbolic — symmetric hyperbolic** · PDF p.492
- **能量 type priori esti — energy type a priori esti-** · PDF p.493
- **mates — mates** · PDF p.493
- **propagation的有限 speed — finite speed of propagation** · PDF p.493
- **Kirchhoffformula — Kirchhoffformula** · PDF p.493
- **线性域理论 — linear field theories** · PDF p.493
- **gauge 域理论 — gauge field theories** · PDF p.493
- **Yang-Mills equa — Yang-Mills equa-** · PDF p.493
- **tions — tions** · PDF p.493
- **steady-state — steady-state** · PDF p.493
- **Lewy 算子 — Lewy operator** · PDF p.494
- **局部 solvability — local solvability** · PDF p.494
- **dispersion — dispersion** · PDF p.494
- **dissipate — dissipate** · PDF p.494
- **nonrelativistic limit — nonrelativistic limit** · PDF p.494
- **解析 con — analytic con-** · PDF p.494
- **tinuation — tinuation** · PDF p.494

## 展开的原书交叉引用

### R1. 线性与非线性波、孤子 (III.49)

- **对应英文:** Linear and Nonlinear Waves and Solitons
- **图谱节点:** `concept-waves-solitons`
- **出现次数:** 1
- **证据 PDF 页:** 494
> 原文在 PDF 第 494 页显式引用“线性与非线性波、孤子（III.49）”。

### R2. 变分方法 (III.94)

- **对应英文:** Variational Methods
- **图谱节点:** `concept-variational-methods`
- **出现次数:** 1
- **证据 PDF 页:** 493
> 原文在 PDF 第 493 页显式引用“变分方法（III.94）”。

### R3. Einstein, 1905 (IV.13 §1.1)

- **对应英文:** Einstein, 1905
- **图谱节点:** `section-field-general-relativity-1-1-einstein-1905-f34c6a2`
- **出现次数:** 1
- **证据 PDF 页:** 493
> 原文在 PDF 第 493 页显式引用“Einstein, 1905（IV.13 §1.1）”。


## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
