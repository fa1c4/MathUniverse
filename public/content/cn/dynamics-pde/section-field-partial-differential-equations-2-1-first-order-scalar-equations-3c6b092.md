---
id: section-field-partial-differential-equations-2-1-first-order-scalar-equations-3c6b092
lang: cn
name: 一阶标量方程
name_other: First-Order Scalar Equations
name_cn: 一阶标量方程
name_en: First-Order Scalar Equations
kind: section
kind_label: 原文章节
branch: dynamics-pde
branch_name: 微分方程与动力系统
summary: 本节围绕“一阶标量方程”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“偏微分方程”以及微分方程与动力系统知识体系中的位置。
summary_cn: 本节围绕“一阶标量方程”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“偏微分方程”以及微分方程与动力系统知识体系中的位置。
summary_en: Within “Partial Differential Equations,” this section develops the topic's definitions, questions, examples, and
  conceptual relationships for “First-Order Scalar Equations.” It is indexed as part of Differential Equations & Dynamics
  and connected to the source hierarchy and every explicit cross-reference detected in the book.
intuition: ''
objects:
- characteristic 曲线
- 解 PDEs propagate along的奇点
- becomes singular
- characteristics
- this 点
- characteristic 系统
- Hamilton-Jacobi equa
- Burgers 方程
- tion
- characteristic
- 方程
- eikonal 方程
- Hamiltonian 系统
- bicharacteristic 曲线
key_ideas: []
questions:
- 解是否存在且唯一？
- 长期行为是否稳定？
- 奇性或混沌何时出现？
section: IV.12 §2.1
book_page: 462
book_page_end: 464
pdf_page: 485
pdf_page_end: 487
author: Sergiu Klainerman
status: null
status_cn: null
status_en: null
level: 4
value: 1.9200000000000002
color: '#fb923c'
keywords:
- 一阶标量方程
- First-Order Scalar Equations
- IV.12 §2.1
- 偏微分方程
- Partial Differential Equations
- characteristic 曲线
- 解 PDEs propagate along的奇点
- becomes singular
- characteristics
- this 点
- characteristic 系统
- Hamilton-Jacobi equa
- Burgers 方程
- tion
- characteristic
- 方程
- eikonal 方程
- Hamiltonian 系统
- bicharacteristic 曲线
source_synopsis_en: ''
outline: []
parent: section-field-partial-differential-equations-2-general-equations-59a8417
parent_article: field-partial-differential-equations
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: abb8e830fb352a0441706a807f9c3a982f048320dac395bdf58c5bcfe8b08ff2
source_character_count: 6907
content_path: cn/dynamics-pde/section-field-partial-differential-equations-2-1-first-order-scalar-equations-3c6b092.md
relations:
- target: section-field-partial-differential-equations-2-general-equations-59a8417
  type: belongs_to
  label: 归属
  note: “一阶标量方程”是“一般方程”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: concept-hamiltonians
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“一阶标量方程”显式引用“哈密顿量（III.35）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 486
  count: 1
  evidence_en:
  - 'where u : R × R n → R is the unknown function, D u is the gradient of u , and the hamiltonian [III.35] H : R d × R d
    → R and the initial data u 0 : R d → R are given. For'
math_content_version: 0.5.0
source_catalog_id: section-field-partial-differential-equations-2-1-first-order-scalar-equations-3c6b092
definition_count: 4
theory_statement_count: 5
formula_count: 40
concept_marker_count: 14
expanded_reference_count: 1
formula_confidence:
  high: 36
  low: 3
  medium: 1
---

# 一阶标量方程

> English: **First-Order Scalar Equations**

## 概览

本节围绕“一阶标量方程”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“偏微分方程”以及微分方程与动力系统知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**微分方程与动力系统**
- 原书位置：**IV.12 §2.1**
- 书中页码：**462**
- PDF 页码：**485**
- 作者：**Sergiu Klainerman**
- 所属文章：**偏微分方程** / Partial Differential Equations

## 核心问题

- 解是否存在且唯一？
- 长期行为是否稳定？
- 奇性或混沌何时出现？

## 直接联系

- **归属** → **一般方程**：“一阶标量方程”是“一般方程”之下的原文章节节点。
- **书内交叉引用** → **哈密顿量**：原书在“一阶标量方程”中显式指向“哈密顿量”（聚合 1 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# First-Order Scalar Equations：完整数学理论卡

> English: **First-Order Scalar Equations**

## 来源与覆盖

- **原书位置:** IV.12 §2.1
- **数学分支:** dynamics-pde
- **定义陈述:** 4
- **理论陈述:** 5
- **公式:** 40
- **概念标记:** 14
- **显式引用:** 1

## 严谨定义与定义性陈述

### D1. characteristic 曲线

- **英文术语:** characteristic curves
- **证据位置:** PDF p.485-487; confidence `medium`

**中文结构化表述：** “characteristic 曲线”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> Thus, in principle, if we know the solutions to (18), which are called characteristic curves for the equation (17), then we can find all solutions to (17).

### D2. Burgers 方程

- **英文术语:** Burgers equation
- **证据位置:** PDF p.485-487; confidence `high`

**中文结构化表述：** 原文将该对象命名为“Burgers 方程”；严格条件见英文陈述。

**原文严谨表述：**

> As a special example of (19) consider the scalar equation in two space dimensions, ∂ t u + u∂ x u = 0, u(0, x) = u 0 (x), (21) which is called the Burgers equation.

### D3. Hamiltonian 系统

- **英文术语:** Hamiltonian system
- **证据位置:** PDF p.485-487; confidence `medium`

**中文结构化表述：** “Hamiltonian 系统”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> The equations (25) are known as a Hamiltonian system of ODEs.

### D4. bicharacteristic 曲线

- **英文术语:** bicharacteristic curves
- **证据位置:** PDF p.485-487; confidence `medium`

**中文结构化表述：** “bicharacteristic 曲线”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> Briefly, we can construct a solution u to (24) based only on the knowledge of the solutions (x(t), p(t)) to (25), which are called the bicharacteristic curves of the nonlinear PDE.


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. equation-or-identity · PDF p.485 · `high`

$$
a^{1}(x^{1}, x^{2})\partial _{1}u(x^{1}, x^{2})+a^{2}(x^{1}, x^{2})\partial =_{2}u(x f(x_{1}^{1}, x, x_{2}^{2})),
$$

- **原始转写:** `a1(x1, x2)∂1u(x1, x2)+a2(x1, x2)∂=2u(x f(x11, x, x22)),`
- **英文上下文:** tant fact consider the following equation in two space dimensions: (17) where a1, a2, f are given real functions in the variables
- **转写说明:** clean mathematical typography

### F2. equation-or-identity · PDF p.485 · `high`

$$
x = (x^{1}, x^{2}) \in \mathbb{R}^{2}
$$

- **原始转写:** `x = (x1, x2) ∈R2`
- **英文上下文:** x = (x1, x2) ∈R2. We associate with (17) the first-order
- **转写说明:** clean mathematical typography

### F3. equation-or-identity · PDF p.485 · `high`

$$
s (s) == a a_{2}^{1}(x(x_{1}^{1}(s), x(s), x_{2}^{2}(s)),(s)).
$$

- **原始转写:** `s (s) == a a12(x(x11(s), x(s), x22(s)),(s)).`
- **英文上下文:** dx1 ⎪⎪⎪⎬ ds To simplify matters, let us assume that f = 0.
- **转写说明:** clean mathematical typography

### F4. equation-or-identity · PDF p.485 · `high`

$$
f = 0.
$$

- **原始转写:** `f = 0.`
- **英文上下文:** To simplify matters, let us assume that f = 0.
- **转写说明:** clean mathematical typography

### F5. equation-or-identity · PDF p.485 · `high`

$$
x(s) = (x^{1}(s), x^{2}(s))
$$

- **原始转写:** `x(s) = (x1(s), x2(s))`
- **英文上下文:** ds To simplify matters, let us assume that f = 0. of (18), and let us consider how u(x1(s), x2(s)) varies as s varies. By the chain rule we know that
- **转写说明:** clean mathematical typography

### F6. mathematical-expression · PDF p.485 · `high`

$$
u(x^{1}(s), x^{2}(s))
$$

- **原始转写:** `u(x1(s), x2(s))`
- **英文上下文:** of (18), and let us consider how u(x1(s), x2(s)) varies
- **转写说明:** clean mathematical typography

### F7. mathematical-expression · PDF p.485 · `high`

$$
+ \partial _{2}udx^{2}
$$

- **原始转写:** `+ ∂2udx2`
- **英文上下文:** as s varies. By the chain rule we know that dx1 ds u = ∂1u d d
- **转写说明:** clean mathematical typography

### F8. equation-or-identity · PDF p.485 · `high`

$$
s u = \partial _{1}u
$$

- **原始转写:** `s u = ∂1u`
- **英文上下文:** dx1 + ∂2udx2 d ds,
- **转写说明:** clean mathematical typography

### F9. equation-or-identity · PDF p.485 · `high`

$$
u = u(x^{1}, x^{2})
$$

- **原始转写:** `u = u(x1, x2)`
- **英文上下文:** solution u = u(x1, x2) of (17) with f = 0 is con-
- **转写说明:** clean mathematical typography

### F10. equation-or-identity · PDF p.485 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
x(s) =
```

- **原始转写:** `x(s) =`
- **英文上下文:** stant along any parametrized curve of the form x(s) =
- **转写说明:** expression appears truncated

### F11. mathematical-expression · PDF p.485 · `high`

$$
(x^{1}(s), x^{2}(s))
$$

- **原始转写:** `(x1(s), x2(s))`
- **英文上下文:** solution u = u(x1, x2) of (17) with f = 0 is constant along any parametrized curve of the form x(s) = Thus, in principle, if we know the solutions to (18), which are called characteristic curves for the equation
- **转写说明:** clean mathematical typography

### F12. equation-or-identity · PDF p.486 · `high`

$$
x(0) = x_{0}
$$

- **原始转写:** `x(0) = x0`
- **英文上下文:** (18) that satisfies the initial condition x(0) = x0. That
- **转写说明:** clean mathematical typography

### F13. mathematical-expression · PDF p.486 · `high`

$$
x + su_{0}(x)
$$

- **原始转写:** `x + su0(x)`
- **英文上下文:** x + su0(x), whose slopes depend on u0(x). At a point
- **转写说明:** clean mathematical typography

### F14. mathematical-expression · PDF p.486 · `high`

$$
u_{0}(x)
$$

- **原始转写:** `u0(x)`
- **英文上下文:** x + su0(x), whose slopes depend on u0(x). At a point
- **转写说明:** clean mathematical typography

### F15. equation-or-identity · PDF p.486 · `high`

$$
x = (x^{1}, x^{2})
$$

- **原始转写:** `x = (x1, x2)`
- **英文上下文:** cients a1, a2, and f to depend not only on x = (x1, x2)
- **转写说明:** clean mathematical typography

### F16. equation-or-identity · PDF p.486 · `high`

$$
a^{1}(x, u(x))\partial _{1}u(x)+a^{2}(x, u(x))\partial _{2}u(x) = f(x, u(x)).
$$

- **原始转写:** `a1(x, u(x))∂1u(x)+a2(x, u(x))∂2u(x) = f(x, u(x)).`
- **英文上下文:** but also on u: Remark. There is an important difference between the linear equation (17) and the quasilinear equation (19). The characteristics of the first depend only on the coef-
- **转写说明:** clean mathematical typography

### F17. mathematical-expression · PDF p.486 · `high`

$$
a^{1}(x), a^{2}(x)
$$

- **原始转写:** `a1(x), a2(x)`
- **英文上下文:** ficients a1(x), a2(x), while the characteristics of the
- **转写说明:** clean mathematical typography

### F18. equation-or-identity · PDF p.486 · `high`

$$
ds s (s)(s) = = a a^{1 2}(x(s), u(s, x(s))),(x(s), u(s, x(s))).
$$

- **原始转写:** `ds s (s)(s) = = a a12(x(s), u(s, x(s))),(x(s), u(s, x(s))).`
- **英文上下文:** dx1 ⎪⎪⎪⎬ For nonlinear equations, however, new singularities can form at large distance scales, whatever the smoothness
- **转写说明:** clean mathematical typography

### F19. equation-or-identity · PDF p.486 · `high`

$$
\partial _{t}u + u\partial _{x}u = 0,
$$

- **原始转写:** `∂tu + u∂xu = 0,`
- **英文上下文:** equation in two space dimensions, The above procedure extends to fully nonlinear scau(0, x) = u0(x), (21)
- **转写说明:** clean mathematical typography

### F20. equation-or-identity · PDF p.486 · `high`

$$
u(0, x) = u_{0}(x),
$$

- **原始转写:** `u(0, x) = u0(x),`
- **英文上下文:** The above procedure extends to fully nonlinear sca- ∂tu + u∂xu = 0, (21) lar equations in Rdsuch as the Hamilton-Jacobi equa-
- **转写说明:** clean mathematical typography

### F21. definition · PDF p.486 · `high`

$$
a^{1}(x, u(x)) = 1 \text{and} a^{2}(x, u(x)) = u(x)
$$

- **原始转写:** `a1(x, u(x)) = 1 and a2(x, u(x)) = u(x)`
- **英文上下文:** which is called the Burgers equation. Here we have set tion choice of a1, a2, we can take x1(s) to be s in (20). Then, where u : R×Rn→R is the unknown function, Du is the
- **转写说明:** clean mathematical typography

### F22. equation-or-identity · PDF p.486 · `high`

$$
\partial _{t}u + H(x, Du) = 0,
$$

- **原始转写:** `∂tu + H(x, Du) = 0,`
- **英文上下文:** (23) acteristic curves (or hypersurfaces). As in the case of u(0, x) = u0(x), (24)
- **转写说明:** clean mathematical typography

### F23. mathematical-expression · PDF p.486 · `high`

$$
x^{1}(s)
$$

- **原始转写:** `x1(s)`
- **英文上下文:** choice of a1, a2, we can take x1(s) to be s in (20). Then,
- **转写说明:** clean mathematical typography

### F24. mathematical-expression · PDF p.486 · `high`

$$
u :\mathbb{R}\times \mathbb{R}^{n} \to \mathbb{R}
$$

- **原始转写:** `u : R×Rn→R`
- **英文上下文:** where u : R×Rn→R is the unknown function, Du is the
- **转写说明:** clean mathematical typography

### F25. mathematical-expression · PDF p.486 · `high`

$$
x^{2}(s)
$$

- **原始转写:** `x2(s)`
- **英文上下文:** renaming x2(s) as x(s), we derive the characteristic
- **转写说明:** clean mathematical typography

### F26. mathematical-expression · PDF p.486 · `low`

$$
H :\mathbb{R}^{d} \times
$$

- **原始转写:** `H : Rd×`
- **英文上下文:** gradient of u, and the hamiltonian [III.35] H : Rd×
- **转写说明:** expression appears truncated

### F27. mathematical-expression · PDF p.486 · `high`

$$
u_{0} :\mathbb{R}^{d} \to \mathbb{R}
$$

- **原始转写:** `u0 : Rd→R`
- **英文上下文:** Rd→R and the initial data u0 : Rd→R are given. For
- **转写说明:** clean mathematical typography

### F28. mathematical-expression · PDF p.486 · `high`

$$
\mathbb{R}^{d} \to \mathbb{R}
$$

- **原始转写:** `Rd→R`
- **英文上下文:** Rd→R and the initial data u0 : Rd→R are given. For
- **转写说明:** clean mathematical typography

### F29. equation-or-identity · PDF p.486 · `high`

$$
s (s) = u(s, x(s)).
$$

- **原始转写:** `s (s) = u(s, x(s)).`
- **英文上下文:** Rd→R and the initial data u0 : Rd→R are given. For dx (22) instance, the eikonal equation ∂tu = |Du| is a special
- **转写说明:** clean mathematical typography

### F30. equation-or-identity · PDF p.486 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
\partial _{t}u = |
```

- **原始转写:** `∂tu = |`
- **英文上下文:** instance, the eikonal equation ∂tu = |Du| is a special
- **转写说明:** clean mathematical typography

### F31. equation-or-identity · PDF p.486 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
(d/ds)u(s, x(s)) =
```

- **原始转写:** `(d/ds)u(s, x(s)) =`
- **英文上下文:** For any given solution u of (21) and any characteristic with (24) the ODE system principle, knowing the solutions to (22) should allow us to determine the solutions to (21). However, this argu-
- **转写说明:** expression appears truncated

### F32. mathematical-expression · PDF p.486 · `medium`

$$
(s, x(s))
$$

- **原始转写:** `(s, x(s))`
- **英文上下文:** For any given solution u of (21) and any characteristic with (24) the ODE system principle, knowing the solutions to (22) should allow us to determine the solutions to (21). However, this argu-
- **转写说明:** fragment, residual prose, or long multi-line expression

### F33. equation-or-identity · PDF p.486 · `high`

$$
ddtt == -\partial p_{i}\partial H(x(t), p(t)),
$$

- **原始转写:** `ddtt== -∂pi∂H(x(t), p(t)),`
- **英文上下文:** ∂ ⎪⎪⎪⎬ dpi ∂xi H(x(t), p(t)),
- **转写说明:** clean mathematical typography

### F34. mathematical-expression · PDF p.486 · `high`

$$
\partial x_{i} H(x(t), p(t)),
$$

- **原始转写:** `∂xi H(x(t), p(t)),`
- **英文上下文:** dt= -∂ dpi
- **转写说明:** clean mathematical typography

### F35. equation-or-identity · PDF p.486 · `high`

$$
u(0, x) = u_{0}(x)
$$

- **原始转写:** `u(0, x) = u0(x)`
- **英文上下文:** satisfy u(0, x) = u0(x). Consider an associated char-
- **转写说明:** clean mathematical typography

### F36. equation-or-identity · PDF p.486 · `high`

$$
x(0) = x_{0}.
$$

- **原始转写:** `x(0) = x0.`
- **英文上下文:** acteristic curve x(s) such that, initially, x(0) = x0.
- **转写说明:** clean mathematical typography

### F37. equation-or-identity · PDF p.486 · `high`

$$
u(s, x(s)) = u_{0}(x_{0})
$$

- **原始转写:** `u(s, x(s)) = u0(x0)`
- **英文上下文:** u(s, x(s)) = u0(x0). Hence, going back to (22), we infer
- **转写说明:** clean mathematical typography

### F38. equation-or-identity · PDF p.486 · `high`

$$
x/ds = u_{0}(x_{0})
$$

- **原始转写:** `x/ds = u0(x0)`
- **英文上下文:** u(s, x(s)) = u0(x0). Hence, going back to (22), we infer of the solutions (x(t), p(t)) to (25), which are called the bicharacteristic curves of the nonlinear PDE. Once thus deduce that
- **转写说明:** clean mathematical typography

### F39. equation-or-identity · PDF p.486 · `high`

$$
x(s) = x_{0}+su_{0}(x_{0})
$$

- **原始转写:** `x(s) = x0+su0(x0)`
- **英文上下文:** u(s, x(s)) = u0(x0). Hence, going back to (22), we infer of the solutions (x(t), p(t)) to (25), which are called the bicharacteristic curves of the nonlinear PDE. Once thus deduce that
- **转写说明:** clean mathematical typography

### F40. equation-or-identity · PDF p.486 · `high`

$$
u(s, x_{0} + su_{0}(x_{0})) = u_{0}(x_{0}),
$$

- **原始转写:** `u(s, x0 + su0(x0)) = u0(x0),`
- **英文上下文:** thus deduce that again, singularities can only propagate along bichar- (23) acteristic curves (or hypersurfaces). As in the case of
- **转写说明:** clean mathematical typography


## 定理、命题与理论陈述

### T1. 理论陈述 · PDF p.485-487 · `medium`

**中文导读：** 这是“First-Order Scalar Equations”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Thus, in principle, if we know the solutions to (18), which are called characteristic curves for the equation (17), then we can find all solutions to (17).

### T2. 理论陈述 · PDF p.485-487 · `medium`

**中文导读：** 这是“First-Order Scalar Equations”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> I say “in principle” because, in general, the nonlinear system (18) is not so easy to solve.

### T3. 定理 · PDF p.485-487 · `high`

**中文导读：** 这是“First-Order Scalar Equations”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Nevertheless, ODEs are simpler to deal with, and the fundamental theorem of ODEs, which we will discuss later in this section, allows us to solve (18) at least locally and for a small interval in s.

### T4. 理论陈述 · PDF p.485-487 · `medium`

**中文导读：** 这是“First-Order Scalar Equations”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> We see here the simplest manifestation of an important principle, which we shall explain in more detail later: singularities of solutions to PDEs propagate along characteristics (or, more generally, hypersurfaces).

### T5. 理论陈述 · PDF p.485-487 · `medium`

**中文导读：** 这是“First-Order Scalar Equations”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Thus, in principle, knowing the solutions to (22) should allow us to determine the solutions to (21).


## 数学概念清单

- **characteristic 曲线 — characteristic curves** · PDF p.485
- **解 PDEs propagate along的奇点 — singularities of solutions to PDEs propagate along** · PDF p.486
- **becomes singular — becomes singular** · PDF p.486
- **characteristics — characteristics** · PDF p.486
- **this 点 — by this point** · PDF p.486
- **characteristic 系统 — characteristic system** · PDF p.486
- **Hamilton-Jacobi equa — Hamilton-Jacobi equa-** · PDF p.486
- **Burgers 方程 — Burgers equation** · PDF p.486
- **tion — tion** · PDF p.486
- **characteristic — characteristic** · PDF p.486
- **方程 — equation** · PDF p.486
- **eikonal 方程 — eikonal equation** · PDF p.486
- **Hamiltonian 系统 — Hamiltonian system** · PDF p.486
- **bicharacteristic 曲线 — bicharacteristic curves** · PDF p.486

## 展开的原书交叉引用

### R1. 哈密顿量 (III.35)

- **对应英文:** Hamiltonians
- **图谱节点:** `concept-hamiltonians`
- **出现次数:** 1
- **证据 PDF 页:** 486
> 原文在 PDF 第 486 页显式引用“哈密顿量（III.35）”。


## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
