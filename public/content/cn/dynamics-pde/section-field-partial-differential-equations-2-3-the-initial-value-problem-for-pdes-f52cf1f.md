---
id: section-field-partial-differential-equations-2-3-the-initial-value-problem-for-pdes-f52cf1f
lang: cn
name: 偏微分方程的初值问题
name_other: The Initial Value Problem for PDEs
name_cn: 偏微分方程的初值问题
name_en: The Initial Value Problem for PDEs
kind: section
kind_label: 原文章节
branch: dynamics-pde
branch_name: 微分方程与动力系统
summary: 本节围绕“偏微分方程的初值问题”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“偏微分方程”以及微分方程与动力系统知识体系中的位置。
summary_cn: 本节围绕“偏微分方程的初值问题”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“偏微分方程”以及微分方程与动力系统知识体系中的位置。
summary_en: Within “Partial Differential Equations,” this section develops the topic's definitions, questions, examples, and
  conceptual relationships for “The Initial Value Problem for PDEs.” It is indexed as part of Differential Equations & Dynamics
  and connected to the source hierarchy and every explicit cross-reference detected in the book.
intuition: ''
objects:
- characteristic
- 所有 light rays
- emanating从点 source 在
- 奇点
- PDE的propagate along characteristic hypersurfaces
key_ideas: []
questions:
- 解是否存在且唯一？
- 长期行为是否稳定？
- 奇性或混沌何时出现？
section: IV.12 §2.3
book_page: 465
book_page_end: 467
pdf_page: 488
pdf_page_end: 490
author: Sergiu Klainerman
status: null
status_cn: null
status_en: null
level: 4
value: 1.9200000000000002
color: '#fb923c'
keywords:
- 偏微分方程的初值问题
- The Initial Value Problem for PDEs
- IV.12 §2.3
- 偏微分方程
- Partial Differential Equations
- characteristic
- 所有 light rays
- emanating从点 source 在
- 奇点
- PDE的propagate along characteristic hypersurfaces
source_synopsis_en: ''
outline: []
parent: section-field-partial-differential-equations-2-general-equations-59a8417
parent_article: field-partial-differential-equations
content_status: deep-source-theory-card
translation_quality: curated
source_kind: problem
source_sha256: 1cf7d668f7179647d4db38ba0e1be48a0d6dba7bc15950608f6924597e06697f
source_character_count: 10341
content_path: cn/dynamics-pde/section-field-partial-differential-equations-2-3-the-initial-value-problem-for-pdes-f52cf1f.md
relations:
- target: section-field-partial-differential-equations-2-general-equations-59a8417
  type: belongs_to
  label: 归属
  note: “偏微分方程的初值问题”是“一般方程”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
math_content_version: 0.5.0
source_catalog_id: section-field-partial-differential-equations-2-3-the-initial-value-problem-for-pdes-f52cf1f
definition_count: 4
theory_statement_count: 9
formula_count: 48
concept_marker_count: 5
expanded_reference_count: 0
formula_confidence:
  high: 41
  low: 6
  medium: 1
---

# 偏微分方程的初值问题

> English: **The Initial Value Problem for PDEs**

## 概览

本节围绕“偏微分方程的初值问题”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“偏微分方程”以及微分方程与动力系统知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**微分方程与动力系统**
- 原书位置：**IV.12 §2.3**
- 书中页码：**465**
- PDF 页码：**488**
- 作者：**Sergiu Klainerman**
- 所属文章：**偏微分方程** / Partial Differential Equations

## 核心问题

- 解是否存在且唯一？
- 长期行为是否稳定？
- 奇性或混沌何时出现？

## 直接联系

- **归属** → **一般方程**：“偏微分方程的初值问题”是“一般方程”之下的原文章节节点。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# The Initial Value Problem for PDEs：完整数学理论卡

> English: **The Initial Value Problem for PDEs**

## 来源与覆盖

- **原书位置:** IV.12 §2.3
- **数学分支:** dynamics-pde
- **定义陈述:** 4
- **理论陈述:** 9
- **公式:** 48
- **概念标记:** 5
- **显式引用:** 0

## 严谨定义与定义性陈述

### D1. characteristic

- **英文术语:** characteristic
- **证据位置:** PDF p.488-490; confidence `medium`

**中文结构化表述：** “characteristic”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> We say that the system is noncharacteristic at a point x 0 of H if we can use the initial data to determine formally all the other higher partial derivatives of u at x 0, in terms of the data.

### D2. characteristic

- **英文术语:** characteristic
- **证据位置:** PDF p.488-490; confidence `medium`

**中文结构化表述：** characteristic 的充要条件为：d ∑ a ij (p)∂ i ψ(p)∂ j ψ(p) ≠ 0 。

**原文严谨表述：**

> Branches of Mathematics It can be shown that H is noncharacteristic (with respect to equation (32)) at a point p (that is, we can determine all derivatives of u at p in terms of the initial data u 0, u 1) if and only if d ∑ a ij (p)∂ i ψ(p)∂ j ψ(p) ≠ 0.

### D3. characteristic

- **英文术语:** characteristic
- **证据位置:** PDF p.488-490; confidence `medium`

**中文结构化表述：** “characteristic”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> (38) i = 1 The bicharacteristic curves of the associated Hamiltonians are called bicharacteristic curves of the wave equation.

### D4. characteristic

- **英文术语:** characteristic
- **证据位置:** PDF p.488-490; confidence `medium`

**中文结构化表述：** “characteristic”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> (40) i,j The bicharacteristics of the corresponding Hamiltonian systems are called bicharacteristic curves of (39).


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. matrix · PDF p.488 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
= f (x, u(x)),
```

- **原始转写:** `= f (x, u(x)),`
- **英文上下文:** We denote by n(s) = (n1(s), n2(s)) a unit normal to Γ. by the inverse matrix A-1. u|Γ = u0, (30)
- **转写说明:** clean mathematical typography

### F2. matrix · PDF p.488 · `high`

$$
u|_{Γ} = u_{0},
$$

- **原始转写:** `u|Γ = u0,`
- **英文上下文:** by the inverse matrix A-1. = f (x, u(x)), (30)
- **转写说明:** clean mathematical typography

### F3. equation-or-identity · PDF p.488 · `high`

$$
x = (x^{1}(s), x^{2}(s)).
$$

- **原始转写:** `x = (x1(s), x2(s)).`
- **英文上下文:** parametrically as the set of points x = (x1(s), x2(s)).
- **转写说明:** clean mathematical typography

### F4. matrix · PDF p.488 · `high`

$$
n(s) = (n_{1}(s), n_{2}(s))
$$

- **原始转写:** `n(s) = (n1(s), n2(s))`
- **英文上下文:** parametrically as the set of points x = (x1(s), x2(s)). 3. Since A is invertible we can multiply both sides of the equation by the inverse matrix A-1. = f (x, u(x)),
- **转写说明:** clean mathematical typography

### F5. matrix · PDF p.488 · `high`

$$
A^{- 1}.
$$

- **原始转写:** `A-1.`
- **英文上下文:** by the inverse matrix A-1.
- **转写说明:** clean mathematical typography

### F6. equation-or-identity · PDF p.489 · `high`

$$
a_{i,j = 1}^{ij} (p)\partial _{i}\psi (p)\partial _{j}\psi (p) \ne 0.
$$

- **原始转写:** `i,j=1aij(p)∂iψ(p)∂jψ(p) ≠0.`
- **英文上下文:** d \sum On the other hand, H is a characteristic hypersurface for (32) if
- **转写说明:** clean mathematical typography

### F7. equation-or-identity · PDF p.489 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
= a^{1}(x(s), u(x(s))),
```

- **原始转写:** `= a1(x(s), u(x(s))),`
- **英文上下文:** dx1 ⎪⎪⎪⎬ ds x(0) = p.
- **转写说明:** clean mathematical typography

### F8. equation-or-identity · PDF p.489 · `high`

$$
x(0) = p.
$$

- **原始转写:** `x(0) = p.`
- **英文上下文:** = a1(x(s), u(x(s))), ds ⎪⎪⎪⎭ dx2
- **转写说明:** clean mathematical typography

### F9. equation-or-identity · PDF p.489 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
= a^{2}(x(s), u(x(s))),
```

- **原始转写:** `= a2(x(s), u(x(s))),`
- **英文上下文:** ⎪⎪⎪⎭ dx2 ds One can prove the following fact:
- **转写说明:** clean mathematical typography

### F10. equation-or-identity · PDF p.489 · `high`

$$
a_{i,j = 1}^{ij} (x)\partial _{i}\psi (x)\partial _{j}\psi (x) = 0
$$

- **原始转写:** `i,j=1aij(x)∂iψ(x)∂jψ(x) = 0`
- **英文上下文:** d \sum for every x in H. Example. If the coefficients a of (32) satisfy the condi-
- **转写说明:** clean mathematical typography

### F11. mathematical-expression · PDF p.489 · `high`

$$
\forall \xi \in \mathbb{R}^{d}, \forall x \in \mathbb{R}^{d},
$$

- **原始转写:** `∀ξ ∈Rd, ∀x ∈Rd,`
- **英文上下文:** \sum aij(x)ξiξj > 0, (35) i,j=1
- **转写说明:** clean mathematical typography

### F12. inequality · PDF p.489 · `high`

$$
a^{ij} (x)\xi _{i}\xi _{j} > 0,
$$

- **原始转写:** `aij(x)ξiξj > 0,`
- **英文上下文:** d \sum ∀ξ ∈Rd, ∀x ∈Rd, (35)
- **转写说明:** clean mathematical typography

### F13. equation-or-identity · PDF p.489 · `high`

$$
i,j=1
$$

- **原始转写:** `i,j=1`
- **英文上下文:** ∀ξ ∈Rd, ∀x ∈Rd, (35) then clearly, by (34), no surface in Rdcan be characteristic. This is the case, in particular, for the Laplace
- **转写说明:** clean mathematical typography

### F14. equation-or-identity · PDF p.489 · `high`

$$
\Delta u = f
$$

- **原始转写:** `Δu = f`
- **英文上下文:** equation Δu = f. Consider also the minimal surface
- **转写说明:** clean mathematical typography

### F15. matrix · PDF p.489 · `high`

$$
hwith_{12}(\partial u) h^{11} =(\partial u) h =_{21}^{i,j}(\partial u) 1^{= 1} +^{, 2} = -h (\partial _{2}^{ij}(\partial u)\partial u)\partial _{1}^{2}u\partial, h^{i}\partial _{2}^{j 22}uu(\partial u) = 0, = 1 + (\partial _{1}u)^{2},
$$

- **原始转写:** `hwith12(∂u) h11 =(∂u) h =21i,j(∂u) 1=1 +,2 = -h (∂ij2(∂u)∂u)∂12u∂, hi∂2j22uu(∂u) = 0, = 1 + (∂1u)2,`
- **英文上下文:** equation (7) written in the form \sum that the quadratic form associated with the symmetric matrix hij(∂u) is positive definite for every ∂u. Indeed,
- **转写说明:** clean mathematical typography

### F16. mathematical-expression · PDF p.489 · `high`

$$
a^{1}(p, u(p))n_{1}(p) + a_{2}(p, u(p))n_{2}(p) \ne 0
$$

- **原始转写:** `a1(p, u(p))n1(p) + a2(p, u(p))n2(p) ≠0`
- **英文上下文:** then you travel along a characteristic curve. Conversely, if the nondegeneracy condition (31) is satisfied at some point p = x(0) ∈Γ, then we can
- **转写说明:** clean mathematical typography

### F17. equation-or-identity · PDF p.489 · `high`

$$
p = x(0) \in Γ
$$

- **原始转写:** `p = x(0) ∈Γ`
- **英文上下文:** is satisfied at some point p = x(0) ∈Γ, then we can
- **转写说明:** clean mathematical typography

### F18. equation-or-identity · PDF p.489 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
\psi (x^{1}, x^{2}) =
```

- **原始转写:** `ψ(x1, x2) =`
- **英文上下文:** curve Γ is given by the equation ψ(x1, x2) = 0, with
- **转写说明:** expression appears truncated

### F19. matrix · PDF p.489 · `high`

$$
h^{ij} (\partial u)
$$

- **原始转写:** `hij(∂u)`
- **英文上下文:** matrix hij(∂u) is positive definite for every ∂u. Indeed,
- **转写说明:** clean mathematical typography

### F20. mathematical-expression · PDF p.489 · `medium`

$$
\psi (p) \ne
$$

- **原始转写:** `ψ(p) ≠`
- **英文上下文:** nonvanishing gradient Dψ(p) ≠0, then the condition
- **转写说明:** fragment, residual prose, or long multi-line expression

### F21. inequality · PDF p.489 · `high`

$$
h=^{ij} ((\partial u)\xi 1 + |\partial u^{i}\xi ^{j}|^{2})^{- 1 / 2} (|\xi |^{2} -(1 + |\partial u|^{2})^{- 1} (\xi \cdot \partial u)^{2}) > 0.
$$

- **原始转写:** `h=ij ((∂u)ξ1 + |∂uiξj|2)-1/2(|ξ|2-(1 + |∂u|2)-1(ξ · ∂u)2) > 0.`
- **英文上下文:** that the quadratic form associated with the symmetric matrix hij(∂u) is positive definite for every ∂u. Indeed, Thus, even though (36) is not linear, we see that all surfaces in R2are noncharacteristic.
- **转写说明:** clean mathematical typography

### F22. mathematical-expression · PDF p.489 · `high`

$$
a^{1}(p, u(p))\partial _{1}\psi (p) + a^{2}(p, u(p))\partial _{2}\psi (p) \ne 0.
$$

- **原始转写:** `a1(p, u(p))∂1ψ(p) + a2(p, u(p))∂2ψ(p) ≠0.`
- **英文上下文:** nonvanishing gradient Dψ(p) ≠0, then the condition (31) takes the form With a little more work one can extend the above discussion to higher-order equations in higher dimen-
- **转写说明:** clean mathematical typography

### F23. mathematical-expression · PDF p.489 · `high`

$$
\mathbb{R}^{1 + d}.
$$

- **原始转写:** `R1+d.`
- **英文上下文:** Example. Consider the wave equation □u = f in R1+d.
- **转写说明:** clean mathematical typography

### F24. equation-or-identity · PDF p.489 · `high`

$$
□u = f
$$

- **原始转写:** `□u = f`
- **英文上下文:** Example. Consider the wave equation □u = f in R1+d.
- **转写说明:** clean mathematical typography

### F25. equation-or-identity · PDF p.489 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
\psi (t, x) =
```

- **原始转写:** `ψ(t, x) =`
- **英文上下文:** All hypersurfaces of the form ψ(t, x) = 0 for which
- **转写说明:** expression appears truncated

### F26. equation-or-identity · PDF p.489 · `high`

$$
(\partial _{t}\psi )^{2} =_{i = 1} (\partial _{i}\psi )^{2}
$$

- **原始转写:** `(∂tψ)2=i=1(∂iψ)2`
- **英文上下文:** d \sum are characteristic. This is the famous eikonal equation, which plays a fundamental role in the study of wave
- **转写说明:** clean mathematical typography

### F27. definition · PDF p.489 · `high`

$$
a_{i,j = 1}^{ij} (x)\partial _{i}\partial _{j}u = f(x, u(x)),
$$

- **原始转写:** `i,j=1aij(x)∂i∂ju = f(x, u(x)),`
- **英文上下文:** d \sum together with a hypersurface H in Rddefined by the equation ψ(x) = 0, where ψ is a function with non-
- **转写说明:** clean mathematical typography

### F28. equation-or-identity · PDF p.489 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
\psi (x) =
```

- **原始转写:** `ψ(x) =`
- **英文上下文:** equation ψ(x) = 0, where ψ is a function with non-
- **转写说明:** expression appears truncated

### F29. mathematical-expression · PDF p.489 · `high`

$$
x_{0} \in H
$$

- **原始转写:** `x0 ∈H`
- **英文上下文:** point x0 ∈H to be n = Dψ/|Dψ|, or, in compo-
- **转写说明:** clean mathematical typography

### F30. equation-or-identity · PDF p.489 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
n_{i} = \partial _{i}\psi /|\partial \psi |
```

- **原始转写:** `ni = ∂iψ/|∂ψ|`
- **英文上下文:** nent form, ni = ∂iψ/|∂ψ|. As initial conditions for
- **转写说明:** clean mathematical typography

### F31. equation-or-identity · PDF p.489 · `high`

$$
\partial _{t}\psi = \pm _{i = 1} (\partial _{i}\psi )^{2}
$$

- **原始转写:** `∂tψ = ±i=1(∂iψ)2`
- **英文上下文:** 1/2 \sum The bicharacteristic curves of the associated Hamiltonians are called bicharacteristic curves of the wave equa-
- **转写说明:** clean mathematical typography

### F32. equation-or-identity · PDF p.489 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
n_{d}(x)\partial n[u](x)u(x)_{d}u(x) = u = on_{0}(x), n H^{1}(x)\partial :^{1} u(x) + n^{2}(x)\partial ^{2}u(x) + \cdot \cdot \cdot +
```

- **原始转写:** `nd(x)∂ n[u](x)u(x)du(x) = u = on0(x), n H1(x)∂ :1u(x) + n2(x)∂2u(x) + · · · +`
- **英文上下文:** nent form, ni = ∂iψ/|∂ψ|. As initial conditions for (32) we prescribe the values of u and its normal derivan[u](x) = u1(x), x ∈H.
- **转写说明:** expression appears truncated

### F33. equation-or-identity · PDF p.489 · `high`

$$
n[u](x) = u_{1}(x),
$$

- **原始转写:** `n[u](x) = u1(x),`
- **英文上下文:** nd(x)∂du(x) on H : u(x) = u0(x), x ∈H. IV.
- **转写说明:** clean mathematical typography

### F34. mathematical-expression · PDF p.489 · `high`

$$
x \in H.
$$

- **原始转写:** `x ∈H.`
- **英文上下文:** u(x) = u0(x), n[u](x) = u1(x), IV. Branches of Mathematics
- **转写说明:** clean mathematical typography

### F35. equation-or-identity · PDF p.489 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
\psi _{+}(t, x) =
```

- **原始转写:** `ψ+(t, x) =`
- **英文上下文:** tion. As particular solutions of (37) we find ψ+(t, x) =
- **转写说明:** expression appears truncated

### F36. equation-or-identity · PDF p.490 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
(t -t_{0}) + |x -x_{0}| and \psi _{-}(t, x) = (t -t_{0}) -|x -x_{0}|,
```

- **原始转写:** `(t -t0) + |x -x0| and ψ-(t, x) = (t -t0) -|x -x0|,`
- **英文上下文:** Partial Differential Equations In particular, if there are no such characteristic hypersurfaces, then any solution of the equation must be whose level surfaces ψ± = 0 correspond to forward and
- **转写说明:** clean mathematical typography

### F37. equation-or-identity · PDF p.490 · `high`

$$
p = (t_{0}, x_{0}).
$$

- **原始转写:** `p = (t0, x0).`
- **英文上下文:** backward light cones with their vertex at p = (t0, x0).
- **转写说明:** clean mathematical typography

### F38. equation-or-identity · PDF p.490 · `high`

$$
(t -t_{0})\omega = (x -x_{0}), \text{for} \omega \in \mathbb{R}^{3}
$$

- **原始转写:** `(t -t0)ω = (x -x0), for ω ∈R3`
- **英文上下文:** emanating from a point source at p. The light rays are Remarks. (i) The heuristic principle mentioned above is invalid, in general, at large scales. Indeed, as we have with |ω| = 1, and are precisely the (t, x) components
- **转写说明:** clean mathematical typography

### F39. equation-or-identity · PDF p.490 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
|\omega | =
```

- **原始转写:** `|ω| =`
- **英文上下文:** with |ω| = 1, and are precisely the (t, x) components
- **转写说明:** expression appears truncated

### F40. mathematical-expression · PDF p.490 · `high`

$$
a^{00} (t, x)\partial ^{2}
$$

- **原始转写:** `a00(t, x)∂2`
- **英文上下文:** ditions. Global versions of the principle can be formu- \sum aij(t, x)∂i∂ju = 0, lated for linear equations based on the bicharacteristics
- **转写说明:** clean mathematical typography

### F41. equation-or-identity · PDF p.490 · `high`

$$
u_{t} - a^{ij} (t, x)\partial _{i}\partial _{j}u = 0,
$$

- **原始转写:** `tu -aij(t, x)∂i∂ju = 0,`
- **英文上下文:** \sum a00(t, x)∂2 (39) of the equation. See (iii) below.
- **转写说明:** clean mathematical typography

### F42. inequality · PDF p.490 · `high`

$$
a^{00} >
$$

- **原始转写:** `a00>`
- **英文上下文:** with a00> 0 and aijsatisfying (35), are given by the
- **转写说明:** clean mathematical typography

### F43. equation-or-identity · PDF p.490 · `high`

$$
u|_{\partial D} = u_{0}
$$

- **原始转写:** `u|∂D = u0`
- **英文上下文:** ary condition u|∂D = u0 with a boundary value u0 that
- **转写说明:** clean mathematical typography

### F44. equation-or-identity · PDF p.490 · `high`

$$
-a^{00} (t, x)(\partial _{t}\psi )^{2} + a^{ij} (x)\partial _{i}\psi \partial _{j}\psi = 0
$$

- **原始转写:** `-a00(t, x)(∂tψ)2+ aij(x)∂iψ∂jψ = 0`
- **英文上下文:** tion of the equation Δu = f, satisfying the boundary condition u|∂D = u0 with a boundary value u0 that merely has to be continuous, is automatically smooth or, equivalently,
- **转写说明:** clean mathematical typography

### F45. series-or-sum · PDF p.490 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
(a^{00} )^{- 1} \suma^{ij} (x)\partial _{i}\psi \partial _{j}\psi
```

- **原始转写:** `(a00)-1 \sumaij(x)∂iψ∂jψ`
- **英文上下文:** 1/2 smooth there. Moreover, the solution is real analytic if ∂tψ = ±.
- **转写说明:** clean mathematical typography

### F46. equation-or-identity · PDF p.490 · `high`

$$
\partial _{t}\psi = \pm
$$

- **原始转写:** `∂tψ = ±`
- **英文上下文:** (a00)-1 \sum aij(x)∂iψ∂jψ. (40)
- **转写说明:** clean mathematical typography

### F47. equation-or-identity · PDF p.490 · `high`

$$
p = (t_{0}, x_{0})
$$

- **原始转写:** `p = (t0, x0)`
- **英文上下文:** p = (t0, x0), the solution u has singularities present at
- **转写说明:** clean mathematical typography

### F48. equation-or-identity · PDF p.490 · `high`

$$
-(t -t_{0})^{2} + |x -x_{0}|^{2} = 0
$$

- **原始转写:** `-(t -t0)2+ |x -x0|2= 0`
- **英文上下文:** all points of the light cone -(t -t0)2+ |x -x0|2= 0
- **转写说明:** clean mathematical typography


## 定理、命题与理论陈述

### T1. 理论陈述 · PDF p.488-490 · `medium`

**中文导读：** 这是“The Initial Value Problem for PDEs”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Branches of Mathematics It can be shown that H is noncharacteristic (with respect to equation (32)) at a point p (that is, we can determine all derivatives of u at p in terms of the initial data u 0, u 1) if and only if d ∑ a ij (p)∂ i ψ(p)∂ j ψ(p) ≠ 0.

### T2. 理论陈述 · PDF p.488-490 · `medium`

**中文导读：** 这是“The Initial Value Problem for PDEs”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> A more refined version of this fact shows that the singularities propagate along bicharacteristics.

### T3. 理论陈述 · PDF p.488-490 · `medium`

**中文导读：** 这是“The Initial Value Problem for PDEs”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> The general principle here is that singularities propagate along characteristic hypersurfaces of a PDE.

### T4. 公式性陈述 · PDF p.488-490 · `medium`

**中文导读：** 这是“The Initial Value Problem for PDEs”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Since this is a very important principle, it pays to give it a more precise formulation that extends to general boundary conditions, such as the Dirichlet condition for (1).

### T5. 理论陈述 · PDF p.488-490 · `medium`

**中文导读：** 这是“The Initial Value Problem for PDEs”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> (i) The heuristic principle mentioned above is invalid, in general, at large scales.

### T6. 公式性陈述 · PDF p.488-490 · `medium`

**中文导读：** 这是“The Initial Value Problem for PDEs”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Global versions of the principle can be formulated for linear equations based on the bicharacteristics of the equation.

### T7. 理论陈述 · PDF p.488-490 · `medium`

**中文导读：** 这是“The Initial Value Problem for PDEs”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> (ii) According to the principle, it follows that any solution of the equation Δ u = f, satisfying the boundary condition u | ∂D = u 0 with a boundary value u 0 that merely has to be continuous, is automatically smooth everywhere in the interior of D provided that f itself is smooth there.

### T8. 理论陈述 · PDF p.488-490 · `medium`

**中文导读：** 这是“The Initial Value Problem for PDEs”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> (iii) More precise versions of this principle, which plays a fundamental role in the general theory, can be given for linear equations.

### T9. 定理 · PDF p.488-490 · `high`

**中文导读：** 这是“The Initial Value Problem for PDEs”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> 2.4 The Cauchy-Kovalevskaya Theorem


## 数学概念清单

- **characteristic — characteristic** · PDF p.489
- **所有 light rays — all light rays** · PDF p.490
- **emanating从点 source 在 — emanating from a point source at** · PDF p.490
- **奇点 — singularities** · PDF p.490
- **PDE的propagate along characteristic hypersurfaces — propagate along characteristic hypersurfaces of a PDE** · PDF p.490

## 展开的原书交叉引用

本条目没有检测到显式方括号交叉引用。

## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
