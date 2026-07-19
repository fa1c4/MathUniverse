---
id: section-field-partial-differential-equations-2-2-the-initial-value-problem-for-odes-c271a79
lang: cn
name: 常微分方程的初值问题
name_other: The Initial Value Problem for ODEs
name_cn: 常微分方程的初值问题
name_en: The Initial Value Problem for ODEs
kind: section
kind_label: 原文章节
branch: dynamics-pde
branch_name: 微分方程与动力系统
summary: 本节围绕“常微分方程的初值问题”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“偏微分方程”以及微分方程与动力系统知识体系中的位置。
summary_cn: 本节围绕“常微分方程的初值问题”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“偏微分方程”以及微分方程与动力系统知识体系中的位置。
summary_en: Within “Partial Differential Equations,” this section develops the topic's definitions, questions, examples, and
  conceptual relationships for “The Initial Value Problem for ODEs.” It is indexed as part of Differential Equations & Dynamics
  and connected to the source hierarchy and every explicit cross-reference detected in the book.
intuition: ''
objects:
- Cauchy-Kovalevskaya theo
- rem
- characteristic
- noncharacter
- istic condition
- 局部 Lipschitz condition
- Picard iter
- ation 方法
- noncharacteristic
- blows up
key_ideas: []
questions:
- 解是否存在且唯一？
- 长期行为是否稳定？
- 奇性或混沌何时出现？
section: IV.12 §2.2
book_page: 464
book_page_end: 465
pdf_page: 487
pdf_page_end: 488
author: Sergiu Klainerman
status: null
status_cn: null
status_en: null
level: 4
value: 1.9200000000000002
color: '#fb923c'
keywords:
- 常微分方程的初值问题
- The Initial Value Problem for ODEs
- IV.12 §2.2
- 偏微分方程
- Partial Differential Equations
- Cauchy-Kovalevskaya theo
- rem
- characteristic
- noncharacter
- istic condition
- 局部 Lipschitz condition
- Picard iter
- ation 方法
- noncharacteristic
- blows up
source_synopsis_en: ''
outline: []
parent: section-field-partial-differential-equations-2-general-equations-59a8417
parent_article: field-partial-differential-equations
content_status: deep-source-theory-card
translation_quality: curated
source_kind: problem
source_sha256: c7899fdaa159fcc8afafb30af57251da52b049de95e6f3bcdf1a067ff2d5ce36
source_character_count: 5884
content_path: cn/dynamics-pde/section-field-partial-differential-equations-2-2-the-initial-value-problem-for-odes-c271a79.md
relations:
- target: section-field-partial-differential-equations-2-general-equations-59a8417
  type: belongs_to
  label: 归属
  note: “常微分方程的初值问题”是“一般方程”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
math_content_version: 0.5.0
source_catalog_id: section-field-partial-differential-equations-2-2-the-initial-value-problem-for-odes-c271a79
definition_count: 1
theory_statement_count: 10
formula_count: 34
concept_marker_count: 10
expanded_reference_count: 0
formula_confidence:
  low: 6
  high: 27
  medium: 1
---

# 常微分方程的初值问题

> English: **The Initial Value Problem for ODEs**

## 概览

本节围绕“常微分方程的初值问题”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“偏微分方程”以及微分方程与动力系统知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**微分方程与动力系统**
- 原书位置：**IV.12 §2.2**
- 书中页码：**464**
- PDF 页码：**487**
- 作者：**Sergiu Klainerman**
- 所属文章：**偏微分方程** / Partial Differential Equations

## 核心问题

- 解是否存在且唯一？
- 长期行为是否稳定？
- 奇性或混沌何时出现？

## 直接联系

- **归属** → **一般方程**：“常微分方程的初值问题”是“一般方程”之下的原文章节节点。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# The Initial Value Problem for ODEs：完整数学理论卡

> English: **The Initial Value Problem for ODEs**

## 来源与覆盖

- **原书位置:** IV.12 §2.2
- **数学分支:** dynamics-pde
- **定义陈述:** 1
- **理论陈述:** 10
- **公式:** 34
- **概念标记:** 10
- **显式引用:** 0

## 严谨定义与定义性陈述

### D1. characteristic

- **英文术语:** characteristic
- **证据位置:** PDF p.487-488; confidence `medium`

**中文结构化表述：** “characteristic”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> Otherwise, we say that the IVP (28) is characteristic.


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. equation-or-identity · PDF p.487 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
f (x, u) =
```

- **原始转写:** `f (x, u) =`
- **英文上下文:** lytic, as is certainly the case for our function f (x, u) =
- **转写说明:** expression appears truncated

### F2. mathematical-expression · PDF p.487 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
u^{3} -u + 1 +
```

- **原始转写:** `u3-u + 1 +`
- **英文上下文:** u3-u + 1 + sin x, then there will be some neighbor-
- **转写说明:** expression appears truncated

### F3. equation-or-identity · PDF p.487 · `high`

$$
u(x_{0}) = u_{0}.
$$

- **原始转写:** `u(x0) = u0.`
- **英文上下文:** a more general equation of the form a(x, u(x))∂xu = f (x, u(x)), (28) Indeed, the recursive argument outlined above breaks
- **转写说明:** clean mathematical typography

### F4. equation-or-identity · PDF p.487 · `high`

$$
a(x, u(x))\partial _{x}u = f (x, u(x)),
$$

- **原始转写:** `a(x, u(x))∂xu = f (x, u(x)),`
- **英文上下文:** The same result does not always hold if we consider a more general equation of the form u(x0) = u0. (28)
- **转写说明:** clean mathematical typography

### F5. equation-or-identity · PDF p.487 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
(x -x_{0})\partial _{x}u =
```

- **原始转写:** `(x -x0)∂xu =`
- **英文上下文:** down in the case of the scalar equation (x -x0)∂xu =
- **转写说明:** expression appears truncated

### F6. equation-or-identity · PDF p.487 · `high`

$$
\partial _{x}u(x) = f(x, u(x))
$$

- **原始转写:** `∂xu(x) = f(x, u(x))`
- **英文上下文:** parison, the IVP for ODEs. Let us start with a first-order ODE (26) subject to the initial condition
- **转写说明:** clean mathematical typography

### F7. mathematical-expression · PDF p.487 · `high`

$$
\partial _{x}u(x_{0})
$$

- **原始转写:** `∂xu(x0)`
- **英文上下文:** determine ∂xu(x0) from the initial condition u(x0) =
- **转写说明:** clean mathematical typography

### F8. equation-or-identity · PDF p.487 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
u(x_{0}) =
```

- **原始转写:** `u(x0) =`
- **英文上下文:** determine ∂xu(x0) from the initial condition u(x0) =
- **转写说明:** expression appears truncated

### F9. equation-or-identity · PDF p.487 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
u_{0})\partial _{x}u = f(x, u)
```

- **原始转写:** `u0)∂xu = f(x, u)`
- **英文上下文:** u0)∂xu = f(x, u). An obvious condition that allows us
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F10. mathematical-expression · PDF p.487 · `high`

$$
a(x_{0}, u_{0}) \ne
$$

- **原始转写:** `a(x0, u0) ≠`
- **英文上下文:** insist that a(x0, u0) ≠0. Otherwise, we say that the IVP
- **转写说明:** clean mathematical typography

### F11. equation-or-identity · PDF p.487 · `high`

$$
f(x, u) = u^{3}-u+1+\sin x
$$

- **原始转写:** `f(x, u) = u3-u+1+sin x`
- **英文上下文:** Let us also assume for simplicity that (26) is a scalar equation and that f is a well-behaved function of x and data u0 we can determine ∂xu(x0) by substituting x0 into (26). If we now differentiate the equation (26) with
- **转写说明:** clean mathematical typography

### F12. matrix · PDF p.487 · `high`

$$
u(x_{0}) = u_{0},
$$

- **原始转写:** `u(x0) = u0,`
- **英文上下文:** system, A(x, u(x))∂xu = F(x, u(x)), A = A(x, u) is an N × N matrix, and the noncharacteristic condition becomes
- **转写说明:** clean mathematical typography

### F13. definition · PDF p.487 · `high`

$$
u(x)_{x} = \partial _{x}f(x, u(x)) + \partial _{u}f(x, u(x))\partial _{x}u(x),
$$

- **原始转写:** `xu(x) = ∂xf(x, u(x)) + ∂uf(x, u(x))∂xu(x),`
- **英文上下文:** equation ∂2 which for the example just defined works out to be cos x + 3u2(x)∂xu(x) -∂xu(x). Hence,
- **转写说明:** clean mathematical typography

### F14. matrix · PDF p.487 · `high`

$$
A = A(x, u)
$$

- **原始转写:** `A = A(x, u)`
- **英文上下文:** A = A(x, u) is an N × N matrix, and the noncharacter-
- **转写说明:** clean mathematical typography

### F15. definition · PDF p.487 · `high`

$$
x +_{x} 3u(xu^{2}(x)\partial _{0}) = \partial ^{x}u(x)_{x}f(x -_{0}, u\partial _{0}^{x}u(x)) + \partial _{u}. Hence,f(x_{0}, u_{0})\partial _{x}u_{0},
$$

- **原始转写:** `x +x 3u(xu2(x)∂0) = ∂xu(x)xf(x -0, u∂x0u(x)) + ∂u. Hence,f(x0, u0)∂xu0,`
- **英文上下文:** xu(x) = ∂xf(x, u(x)) + ∂uf(x, u(x))∂xu(x), which for the example just defined works out to be and since ∂xu(x0) has already been determined we find that ∂2
- **转写说明:** clean mathematical typography

### F16. matrix · PDF p.487 · `high`

$$
A(x_{0}, u_{0}) \ne 0.
$$

- **原始转写:** `A(x0, u0) ≠0.`
- **英文上下文:** A = A(x, u) is an N × N matrix, and the noncharacteristic condition becomes (29) It turns out, and this is extremely important in the
- **转写说明:** clean mathematical typography

### F17. mathematical-expression · PDF p.487 · `high`

$$
u(x_{x 0})
$$

- **原始转写:** `xu(x0)`
- **英文上下文:** xu(x0) can also be explicitly calculated
- **转写说明:** clean mathematical typography

### F18. mathematical-expression · PDF p.487 · `high`

$$
k!\partial ^{k}
$$

- **原始转写:** `k!∂k`
- **英文上下文:** determine u(x) with the help of the Taylor series \sum xu(x0)(x -x0)k u(x) =
- **转写说明:** clean mathematical typography

### F19. mathematical-expression · PDF p.487 · `high`

$$
u(x_{x 0})(x -x_{0})^{k}
$$

- **原始转写:** `xu(x0)(x -x0)k`
- **英文上下文:** \sum k!∂k u(x) = k⩾0
- **转写说明:** clean mathematical typography

### F20. inequality · PDF p.487 · `high`

$$
u(x) == u(x_{0}^{k \ge 0}) + \partial _{x}u(x_{0})(x_{x} -(xx_{0 0})(x) -x_{0})_{2} + \cdot \cdot \cdot.
$$

- **原始转写:** `u(x) == u(xk⩾00) + ∂xu(x0)(xx -(xx00)(x) -x0)2 + · · ·.`
- **英文上下文:** k!∂k xu(x0)(x -x0)k 2!∂2 IV.
- **转写说明:** clean mathematical typography

### F21. matrix · PDF p.487 · `high`

$$
A(x_{0}, u_{0})
$$

- **原始转写:** `A(x0, u0)`
- **英文上下文:** matrix A(x0, u0) is invertible and if A and F are con-
- **转写说明:** clean mathematical typography

### F22. mathematical-expression · PDF p.488 · `high`

$$
H \subset \mathbb{R}^{d},
$$

- **原始转写:** `H ⊂Rd,`
- **英文上下文:** analogue is to specify them on hypersurfaces H ⊂Rd,
- **转写说明:** clean mathematical typography

### F23. mathematical-expression · PDF p.488 · `medium`

$$
(d -1)
$$

- **原始转写:** `(d -1)`
- **英文上下文:** that is, (d -1)-dimensional subsets (or, to be more pre-
- **转写说明:** fragment, residual prose, or long multi-line expression

### F24. mathematical-expression · PDF p.488 · `high`

$$
u_{(n)} (x)
$$

- **原始转写:** `u(n)(x)`
- **英文上下文:** approximate solutions u(n)(x) that converge to the
- **转写说明:** clean mathematical typography

### F25. definition · PDF p.488 · `high`

$$
u_{( 0 )} (x) = u_{0}
$$

- **原始转写:** `u(0)(x) = u0`
- **英文上下文:** setting u(0)(x) = u0 and then defines, recursively,
- **转写说明:** clean mathematical typography

### F26. definition · PDF p.488 · `high`

$$
\partial _{t}u.
$$

- **原始转写:** `∂tu.`
- **英文上下文:** hyperplane t = 0 we need to specify initial data for u setting u(0)(x) = u0 and then defines, recursively, ∂xu(n)(x) = F(x, u(n-1)(x)), u(n-1)(x0) = u0.
- **转写说明:** clean mathematical typography

### F27. equation-or-identity · PDF p.488 · `high`

$$
u_{(n - 1 )} (x_{0}) = u_{0}.
$$

- **原始转写:** `u(n-1)(x0) = u0.`
- **英文上下文:** and ∂tu. ∂xu(n)(x) = F(x, u(n-1)(x)), If we wish to use initial data of this kind to start Observe that at every stage all we need to solve is a very
- **转写说明:** clean mathematical typography

### F28. definition · PDF p.488 · `high`

$$
\partial _{x}u_{(n)} (x) = F(x, u_{(n - 1 )} (x)),
$$

- **原始转写:** `∂xu(n)(x) = F(x, u(n-1)(x)),`
- **英文上下文:** setting u(0)(x) = u0 and then defines, recursively, and ∂tu. u(n-1)(x0) = u0. If we wish to use initial data of this kind to start
- **转写说明:** clean mathematical typography

### F29. equation-or-identity · PDF p.488 · `high`

$$
\partial _{x}u = u^{2}
$$

- **原始转写:** `∂xu = u2`
- **英文上下文:** consider the nonlinear equation ∂xu = u2with ini-
- **转写说明:** clean mathematical typography

### F30. equation-or-identity · PDF p.488 · `high`

$$
u = u_{0}
$$

- **原始转写:** `u = u0`
- **英文上下文:** tial data u = u0 at x = 0, for which the solution
- **转写说明:** clean mathematical typography

### F31. equation-or-identity · PDF p.488 · `high`

$$
u = u_{0}/(1 -xu_{0})
$$

- **原始转写:** `u = u0/(1 -xu0)`
- **英文上下文:** u = u0/(1 -xu0) becomes infinite in finite time: in
- **转写说明:** clean mathematical typography

### F32. equation-or-identity · PDF p.488 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
k -1 =
```

- **原始转写:** `k -1 =`
- **英文上下文:** Γ, and since k -1 = 0 we must specify the restriction
- **转写说明:** expression appears truncated

### F33. mathematical-expression · PDF p.488 · `high`

$$
Γ \subset \mathbb{R}^{2}
$$

- **原始转写:** `Γ ⊂R2`
- **英文上下文:** of u to Γ ⊂R2but we do not have to worry about any
- **转写说明:** clean mathematical typography

### F34. mathematical-expression · PDF p.488 · `high`

$$
a^{1}(x, u(x))\partial _{1}u(x) + a^{2}(x, u(x))\partial _{2}u(x)
$$

- **原始转写:** `a1(x, u(x))∂1u(x) + a2(x, u(x))∂2u(x)`
- **英文上下文:** similar situation were to hold for general PDEs. derivatives. Thus, we are trying to solve the system 2.3 The Initial Value Problem for PDEs
- **转写说明:** clean mathematical typography


## 定理、命题与理论陈述

### T1. 理论陈述 · PDF p.487-488 · `medium`

**中文导读：** 这是“The Initial Value Problem for ODEs”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Therefore, one can in principle determine u(x) with the help of the Taylor series ∑ k! ∂ k x u(x 0)(x - x 0) k u(x) = k ⩾ 0 = u(x 0) + ∂ x u(x 0)(x - x 0) + 1 x (x 0)(x - x 0) 2 + · · ·.

### T2. 理论陈述 · PDF p.487-488 · `medium`

**中文导读：** 这是“The Initial Value Problem for ODEs”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Branches of Mathematics We say “in principle” because there is no guarantee that the series converges.

### T3. 定理 · PDF p.487-488 · `high`

**中文导读：** 这是“The Initial Value Problem for ODEs”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> There is, however, a very important theorem, called the Cauchy-Kovalevskaya theorem, which asserts that if the function f is real analytic, as is certainly the case for our function f (x, u) = u 3 - u + 1 + sin x, then there will be some neighborhood J of x 0 where the Taylor series converges to a real-analytic solution u of the equation.

### T4. 定理 · PDF p.487-488 · `high`

**中文导读：** 这是“The Initial Value Problem for ODEs”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> If both a and f are also real analytic, the Cauchy-Kovalevskaya theorem applies again and we obtain a unique, real-analytic solution of (28) in a small neighborhood of x 0.

### T5. 定理 · PDF p.487-488 · `high`

**中文导读：** 这是“The Initial Value Problem for ODEs”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Theorem (the fundamental theorem of ODEs).

### T6. 定理 · PDF p.487-488 · `high`

**中文导读：** 这是“The Initial Value Problem for ODEs”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> The proof of the theorem is based on the Picard iteration method.

### T7. 公式性陈述 · PDF p.487-488 · `medium`

**中文导读：** 这是“The Initial Value Problem for ODEs”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Without loss of generality we can assume A to be the identity matrix.

### T8. 定理 · PDF p.487-488 · `high`

**中文导读：** 这是“The Initial Value Problem for ODEs”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> In general, the local existence theorem is sharp, in the sense that its conditions cannot be relaxed.

### T9. 定理 · PDF p.487-488 · `high`

**中文导读：** 这是“The Initial Value Problem for ODEs”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> In view of the fundamental theorem and the example mentioned above, one can define the main goals of the mathematical theory of ODEs as follows.

### T10. 定理 · PDF p.487-488 · `high`

**中文导读：** 这是“The Initial Value Problem for ODEs”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Though it is impossible to develop a general theory that achieves both goals (in practice one is forced to restrict oneself to special classes of equations motivated by applications), the general local existence and uniqueness theorem mentioned above provides a powerful unifying theme.


## 数学概念清单

- **Cauchy-Kovalevskaya theo — Cauchy-Kovalevskaya theo-** · PDF p.487
- **rem — rem** · PDF p.487
- **characteristic — characteristic** · PDF p.487
- **noncharacter — noncharacter-** · PDF p.487
- **istic condition — istic condition** · PDF p.487
- **局部 Lipschitz condition — local Lipschitz condition** · PDF p.487
- **Picard iter — Picard iter-** · PDF p.488
- **ation 方法 — ation method** · PDF p.488
- **noncharacteristic — noncharacteristic** · PDF p.488
- **blows up — blows up** · PDF p.488

## 展开的原书交叉引用

本条目没有检测到显式方括号交叉引用。

## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
