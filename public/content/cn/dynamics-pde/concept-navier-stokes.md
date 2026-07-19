---
id: concept-navier-stokes
lang: cn
name: 欧拉方程与纳维–斯托克斯方程
name_other: Euler and Navier–Stokes Equations
name_cn: 欧拉方程与纳维–斯托克斯方程
name_en: Euler and Navier–Stokes Equations
kind: concept
kind_label: 数学概念
branch: dynamics-pde
branch_name: 微分方程与动力系统
summary: 描述无黏和黏性流体运动的非线性偏微分方程。
summary_cn: 描述无黏和黏性流体运动的非线性偏微分方程。
summary_en: Euler and Navier–Stokes Equations is presented as a central concept associated with Differential Equations & Dynamics.
  The knowledge card records its mathematical role, motivating questions, representative structure, and links to neighboring
  topics.
intuition: ''
objects:
- Charles Fefferman
- test 函数
- weak 解
- pair u与P these 性质
key_ideas: []
questions:
- 解是否存在且唯一？
- 长期行为是否稳定？
section: III.23
book_page: 193
book_page_end: 196
pdf_page: 216
pdf_page_end: 219
author: Charles Fefferman
status: null
status_cn: null
status_en: null
level: 2
value: 3.2
color: '#fb923c'
keywords:
- 欧拉方程与纳维–斯托克斯方程
- Euler and Navier–Stokes Equations
- III.23
- 微分方程与动力系统
- Differential Equations & Dynamics
- Charles Fefferman
- test 函数
- weak 解
- pair u与P these 性质
source_synopsis_en: Euler and Navier–Stokes Equations is presented as a central concept associated with Differential Equations
  & Dynamics. The knowledge card records its mathematical role, motivating questions, representative structure, and links
  to neighboring topics.
outline: []
parent: null
parent_article: null
content_status: deep-source-theory-card
translation_quality: curated
source_kind: null
source_sha256: 52c40f7f15442430ce19a8982807a7953a95cc723bb16b856071cca01f12b36f
source_character_count: null
content_path: cn/dynamics-pde/concept-navier-stokes.md
relations:
- target: branch-dynamics-pde
  type: belongs_to
  label: 归属
  note: 欧拉方程与纳维–斯托克斯方程在本图中主要归入微分方程与动力系统。
  directed: true
  weight: 0.55
  hidden: true
  layer: curated
- target: concept-dimension
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“欧拉方程与纳维–斯托克斯方程”显式引用“维数（III.17）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 219
  count: 1
  evidence_en:
  - must possess derivatives of all orders), outside a set E ⊂ R 3 × ( 0 , ∞ ) of small fractal dimension [III.17]. In particular,
    E cannot contain a curve. To rule out
math_content_version: 0.5.0
source_catalog_id: concept-navier-stokes
definition_count: 9
theory_statement_count: 6
formula_count: 75
concept_marker_count: 4
expanded_reference_count: 1
formula_confidence:
  high: 58
  low: 11
  medium: 6
---

# 欧拉方程与纳维–斯托克斯方程

> English: **Euler and Navier–Stokes Equations**

## 概览

描述无黏和黏性流体运动的非线性偏微分方程。

## 知识地图坐标

- 类型：**数学概念**
- 分支：**微分方程与动力系统**
- 原书位置：**III.23**
- 书中页码：**193**
- PDF 页码：**216**
- 作者：**Charles Fefferman**

## 核心问题

- 解是否存在且唯一？
- 长期行为是否稳定？

## 直接联系

- **归属** → **微分方程与动力系统**：欧拉方程与纳维–斯托克斯方程在本图中主要归入微分方程与动力系统。
- **书内交叉引用** → **维数**：原书在“欧拉方程与纳维–斯托克斯方程”中显式指向“维数”（聚合 1 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# 欧拉方程与纳维-斯托克斯方程：完整数学理论卡

> English: **The Euler and Navier-Stokes Equations**

## 来源与覆盖

- **原书位置:** III.23
- **数学分支:** dynamics-pde
- **定义陈述:** 9
- **理论陈述:** 6
- **公式:** 75
- **概念标记:** 4
- **显式引用:** 1

## 严谨定义与定义性陈述

### D1. Definition 1

- **英文术语:** Definition 1
- **证据位置:** PDF p.216-219; confidence `medium`

**中文结构化表述：** “”的严格含义由下列英文陈述给出。

**原文严谨表述：**

> In this article we restrict our attention to incompressible fluids, which means that, in addition to requiring that they satisfy (1) or (2), we also demand that d ∑ ∂u j div u ≡ = 0 ∂x j j = 1 for all (x, t).

### D2. pair u与P these 性质

- **英文术语:** pair u and p with these properties
- **证据位置:** PDF p.216-219; confidence `high`

**中文结构化表述：** 原文将该对象命名为“pair u与P these 性质”；严格条件见英文陈述。

**原文严谨表述：**

> A pair u and p with these properties is called a “smooth” solution for the Euler or Navier-Stokes equations.

### D3. Definition 3

- **英文术语:** Definition 3
- **证据位置:** PDF p.216-219; confidence `medium`

**中文结构化表述：** “”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> (We say that the 3D Navier-Stokes or Euler solution “breaks down” at time T.) Perhaps this can actually happen for 3D Euler and/or Navier-Stokes.

### D4. Definition 4

- **英文术语:** Definition 4
- **证据位置:** PDF p.216-219; confidence `medium`

**中文结构化表述：** “”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> Navier- Stokes simulations exhibit no evidence of breakdown, but this may mean only that initial velocities u 0 that lead to breakdown are exceedingly rare.

### D5. Definition 5

- **英文术语:** Definition 5
- **证据位置:** PDF p.216-219; confidence `medium`

**中文结构化表述：** 的充要条件为：R n Fθ d x = 0 for every smooth function θ 。

**原文严谨表述：**

> The starting point is the observation that a function F on R n is equal to zero if and only if R n Fθ d x = 0 for every smooth function θ.

### D6. Definition 6

- **英文术语:** Definition 6
- **证据位置:** PDF p.216-219; confidence `medium`

**中文结构化表述：** “”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> Applying this remark to the 3D Navier-Stokes equations (2) and (3) and performing a simple formal computation (an integration by parts), we find that (2) and (3) are equivalent to the following equations: ∂θ i ∑ ∑ ∂θ i d x d t u i u i u j ∂t - - ∂x j R 3 × (0, ∞) i = 1 i,j = 1 ∂ 2 ∑ ∑ ∂θ i ν u i + p d x d t θ i = ∂x 2 ∂x i R 3 × (0, ∞) j i,j = 1 i = 1 (2 ′) and ∑ ∂ϕ (3 ′) d x d t = 0. u i ∂x i R 3 × (0, ∞) i = 1 More precisely, given any smooth functions u(x, t) and p(x, t), equations (2) and (3) hold if and only if (2 ′) and (3 ′) are satisfied for arbitrary smooth functions θ 1 (x, t), θ 2 (x, t), θ 3 (x, t), and ϕ(x, t) that vanish outside a compact subset of R 3 × (0, ∞).

### D7. test 函数

- **英文术语:** test functions
- **证据位置:** PDF p.216-219; confidence `medium`

**中文结构化表述：** “test 函数”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> We call θ 1, θ 2, θ 3, and φ test functions, and we say that u and p form a weak solution of 3D Navier- Stokes.

### D8. weak 解

- **英文术语:** weak solution
- **证据位置:** PDF p.216-219; confidence `medium`

**中文结构化表述：** weak 解 的充要条件为：it is a weak solution。

**原文严谨表述：**

> A smooth pair (u, p) solves 3D Navier-Stokes if and only if it is a weak solution.

### D9. Definition 9

- **英文术语:** Definition 9
- **证据位置:** PDF p.216-219; confidence `medium`

**中文结构化表述：** “”的严格含义由下列英文陈述给出。

**原文严谨表述：**

> Here, “suitable” means “not too big”; we omit the precise definition.


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. mathematical-expression · PDF p.217 · `high`

$$
(x_{1},..., x_{d})
$$

- **原始转写:** `(x1,..., xd)`
- **英文上下文:** Rdand at time t tion x = ∈
- **转写说明:** clean mathematical typography

### F2. equation-or-identity · PDF p.217 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
u(x, t) =
```

- **原始转写:** `u(x, t) =`
- **英文上下文:** the fluid is moving with a velocity vector u(x, t) =
- **转写说明:** expression appears truncated

### F3. mathematical-expression · PDF p.217 · `high`

$$
x \in \mathbb{R}^{d},
$$

- **原始转写:** `x ∈Rd,`
- **英文上下文:** (2) and (3), together with an initial condition u(x) = u0(x) (4) where u0(x) is a given initial velocity, i.e., a vector-
- **转写说明:** clean mathematical typography

### F4. equation-or-identity · PDF p.217 · `high`

$$
u(x) = u^{0}(x)
$$

- **原始转写:** `u(x) = u0(x)`
- **英文上下文:** R, (2) and (3), together with an initial condition for all x ∈Rd, (4)
- **转写说明:** clean mathematical typography

### F5. mathematical-expression · PDF p.217 · `high`

$$
(u_{1}(x, t),..., u_{d}(x, t)) \in \mathbb{R}^{d}
$$

- **原始转写:** `(u1(x, t),..., ud(x, t)) ∈Rd`
- **英文上下文:** ∈ the fluid is moving with a velocity vector u(x, t) = fluid is p(x, t) ∈R. The Euler equation is ∂
- **转写说明:** clean mathematical typography

### F6. mathematical-expression · PDF p.217 · `high`

$$
u^{0}(x)
$$

- **原始转写:** `u0(x)`
- **英文上下文:** where u0(x) is a given initial velocity, i.e., a vector-
- **转写说明:** clean mathematical typography

### F7. mathematical-expression · PDF p.217 · `high`

$$
p(x, t) \in \mathbb{R}
$$

- **原始转写:** `p(x, t) ∈R`
- **英文上下文:** fluid is p(x, t) ∈R. The Euler equation is
- **转写说明:** clean mathematical typography

### F8. equation-or-identity · PDF p.217 · `high`

$$
u_{i}(x, t) = -\partial p
$$

- **原始转写:** `ui(x, t) = -∂p`
- **英文上下文:** \sum ∂ uj (x, t)
- **转写说明:** clean mathematical typography

### F9. equation-or-identity · PDF p.217 · `high`

$$
(x, t) (i = 1,..., d)
$$

- **原始转写:** `(x, t)(i = 1,..., d)`
- **英文上下文:** ui(x, t) = -∂p uj ∂t+ ∂xj
- **转写说明:** clean mathematical typography

### F10. mathematical-expression · PDF p.217 · `high`

$$
\partial t+ \partial x_{j}
$$

- **原始转写:** `∂t+∂xj`
- **英文上下文:** (x, t) (i = 1,..., d) ∂xi j=1
- **转写说明:** clean mathematical typography

### F11. mathematical-expression · PDF p.217 · `high`

$$
\partial x_{i}
$$

- **原始转写:** `∂xi`
- **英文上下文:** ∂t+ ∂xj j=1 for all (x, t); and the Navier-Stokes equation is
- **转写说明:** clean mathematical typography

### F12. equation-or-identity · PDF p.217 · `high`

$$
j=1
$$

- **原始转写:** `j=1`
- **英文上下文:** ∂xj ∂xi for all (x, t); and the Navier-Stokes equation is ∂
- **转写说明:** clean mathematical typography

### F13. equation-or-identity · PDF p.217 · `high`

$$
u^{0}(x) = 0
$$

- **原始转写:** `u0(x) = 0`
- **英文上下文:** valued function on Rd. For consistency with (3), we assume that for all x ∈Rd. (1)
- **转写说明:** clean mathematical typography

### F14. mathematical-expression · PDF p.217 · `high`

$$
x \in \mathbb{R}^{d}.
$$

- **原始转写:** `x ∈Rd.`
- **英文上下文:** assume that div u0(x) = 0 (1) Also, to avoid physically unreasonable conditions, such
- **转写说明:** clean mathematical typography

### F15. mathematical-expression · PDF p.217 · `high`

$$
u_{i}(x, t)
$$

- **原始转写:** `ui(x, t)`
- **英文上下文:** \sum ∂ uj ∂t+
- **转写说明:** clean mathematical typography

### F16. equation-or-identity · PDF p.217 · `high`

$$
\partial t+^{j = 1} \partial x^{j} u_{i}(x, t) -\partial p
$$

- **原始转写:** `∂t+j=1∂xjui(x, t) -∂p`
- **英文上下文:** ui(x, t) uj = ν (x, t)
- **转写说明:** clean mathematical typography

### F17. mathematical-expression · PDF p.217 · `high`

$$
|x| \to \infty
$$

- **原始转写:** `|x| →∞`
- **英文上下文:** enough” as |x| →∞. We will not specify here exactly
- **转写说明:** clean mathematical typography

### F18. mathematical-expression · PDF p.217 · `high`

$$
\partial x^{2}
$$

- **原始转写:** `∂x2`
- **英文上下文:** (x, t) (i = 1,..., d) ∂xi j
- **转写说明:** clean mathematical typography

### F19. equation-or-identity · PDF p.217 · `high`

$$
div u \equiv _{j = 1} \partial u\partial x\frac{j}{j}
$$

- **原始转写:** `div u ≡j=1∂u∂xjj`
- **英文上下文:** d \sum for all (x, t). The Euler and Navier-Stokes equations are nothing but Newton’s law F = ma applied to an
- **转写说明:** clean mathematical typography

### F20. equation-or-identity · PDF p.217 · `high`

$$
F = ma
$$

- **原始转写:** `F = ma`
- **英文上下文:** are nothing but Newton’s law F = ma applied to an
- **转写说明:** clean mathematical typography

### F21. equation-or-identity · PDF p.217 · `high`

$$
\partial t+_{j = 1} \partial x_{j}
$$

- **原始转写:** `∂t+j=1∂xj`
- **英文上下文:** u uj is easily seen to be the acceleration experienced by a molecule of fluid that finds itself at position x at time t.
- **转写说明:** clean mathematical typography

### F22. equation-or-identity · PDF p.217 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
u^{0}(x) in (4) has derivatives\partial ^{\alpha}u^{0}(x) =
```

- **原始转写:** `u0(x) in (4) has derivatives∂αu0(x) =`
- **英文上下文:** tions (1)-(3) refer to the first and second derivatives of u(x, t). It is natural to suppose that the initial velocity u0(x) · · ·
- **转写说明:** expression appears truncated

### F23. mathematical-expression · PDF p.217 · `high`

$$
\partial x_{1} \cdot \cdot \cdot \partial x_{d} u^{0}(x)
$$

- **原始转写:** `∂x1· · ·∂xdu0(x)`
- **英文上下文:** αd ∂αu0(x) = of all orders, and that these derivatives tend to zero “fast enough” as |x| →∞. We then ask whether the
- **转写说明:** clean mathematical typography

### F24. equation-or-identity · PDF p.217 · `high`

$$
\partial x_{j = 1}^{2}
$$

- **原始转写:** `j=1∂x2`
- **英文上下文:** ν u in (2) arises from frictional forces. The Navier-Stokes equations agree very well with
- **转写说明:** clean mathematical typography

### F25. definition · PDF p.217 · `medium`

$$
u(x, t), p(x, t)
$$

- **原始转写:** `u(x, t), p(x, t)`
- **英文上下文:** (1), (3), and (4), have solutions u(x, t), p(x, t), defined
- **转写说明:** fragment, residual prose, or long multi-line expression

### F26. mathematical-expression · PDF p.217 · `high`

$$
x \in \mathbb{R}^{d}
$$

- **原始转写:** `x ∈Rd`
- **英文上下文:** for all x ∈Rdand t > 0, such that the derivatives
- **转写说明:** clean mathematical typography

### F27. mathematical-expression · PDF p.217 · `high`

$$
\partial ^{\alpha 0}
$$

- **原始转写:** `α0 ∂`
- **英文上下文:** for all x ∈Rdand t > 0, such that the derivatives ∂ α1
- **转写说明:** clean mathematical typography

### F28. equation-or-identity · PDF p.217 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
\partial \frac{\alpha}{x,t}u(x, t) =
```

- **原始转写:** `∂x,tαu(x, t) =`
- **英文上下文:** α1 αd u(x, t) · · ·
- **转写说明:** expression appears truncated

### F29. mathematical-expression · PDF p.217 · `medium`

$$
\cdot \cdot \cdot u(x, t)
$$

- **原始转写:** `· · ·u(x, t)`
- **英文上下文:** ∂α x,tu(x, t) = ∂t ∂x1
- **转写说明:** fragment, residual prose, or long multi-line expression

### F30. mathematical-expression · PDF p.217 · `high`

$$
\partial t \partial x_{1} \partial x_{d}
$$

- **原始转写:** `∂t∂x1∂xd`
- **英文上下文:** u(x, t) · · · and ∂α x,tp(x, t) of all orders exist for all x ∈Rd, t ∈
- **转写说明:** clean mathematical typography

### F31. definition · PDF p.217 · `medium`

$$
\partial \frac{\alpha}{x,t}p(x, t)
$$

- **原始转写:** `∂x,tαp(x, t)`
- **英文上下文:** ∂x1 ∂xd [0, ∞) (and tend to zero “fast enough” as |x| →∞). A pair u and p with these properties is called a “smooth”
- **转写说明:** fragment, residual prose, or long multi-line expression

### F32. definition · PDF p.217 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
x \in \mathbb{R}^{d}, t \in
```

- **原始转写:** `x ∈Rd, t ∈`
- **英文上下文:** ∂x1 ∂xd [0, ∞) (and tend to zero “fast enough” as |x| →∞). A pair u and p with these properties is called a “smooth”
- **转写说明:** clean mathematical typography

### F33. mathematical-expression · PDF p.217 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
[0, \infty )
```

- **原始转写:** `[0, ∞)`
- **英文上下文:** [0, ∞) (and tend to zero “fast enough” as |x| →∞). A
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F34. inequality · PDF p.217 · `high`

$$
T = T(u^{0}) >
$$

- **原始转写:** `T = T(u0) >`
- **英文上下文:** time T = T(u0) > 0 depending on the initial velocity
- **转写说明:** clean mathematical typography

### F35. definition · PDF p.218 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
\mathbb{R}^{d} and t \in [0, T).
```

- **原始转写:** `Rdand t ∈[0, T).`
- **英文上下文:** to the Euler or Navier-Stokes equations, defined for x ∈ V. Sverak shows that if there is a breakdown, then the pressure p(x, t) is unbounded, both above and below. In two space dimensions (one speaks of “2D Euler”
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F36. equation-or-identity · PDF p.218 · `high`

$$
T = +\infty
$$

- **原始转写:** `T = +∞`
- **英文上下文:** or “2D Navier-Stokes”), we can take T = +∞; in other
- **转写说明:** clean mathematical typography

### F37. equation-or-identity · PDF p.218 · `high`

$$
T = T(u^{0})
$$

- **原始转写:** `T = T(u0)`
- **英文上下文:** rule out the possibility that, for some finite T = T(u0)
- **转写说明:** clean mathematical typography

### F38. equation-or-identity · PDF p.218 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
\Omega = {(x, t) : x \in \mathbb{R}_{x,t}^{3}, tu(x, t) \in [0|, T) or |},\partial _{\alpha}
```

- **原始转写:** `Ω = {(x, t) : x ∈Rx,t3, tu(x, t) ∈[0|, T) or |},∂α`
- **英文上下文:** to the xj to exist. However, a formal calculation shows that (2) and (3) are apparently equivalent to conditions x,tp(x, t)| when u(x, t) and p(x, t) are very rough. Let us first
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F39. mathematical-expression · PDF p.218 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
p(x, t)_{x,t}|
```

- **原始转写:** `x,tp(x, t)|`
- **英文上下文:** such that some derivative |∂α x,tu(x, t)| or |∂α when u(x, t) and p(x, t) are very rough. Let us first is unbounded on Ω. This would imply that there is
- **转写说明:** clean mathematical typography

### F40. equation-or-identity · PDF p.218 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
F\theta _{\mathbb{R} n} dx =
```

- **原始转写:** `RnFθ dx =`
- **英文上下文:** following plan. velocity |ω(x, t)|. ∂θi
- **转写说明:** expression appears truncated

### F41. mathematical-expression · PDF p.218 · `high`

$$
\partial \theta _{i}
$$

- **原始转写:** `∂θi`
- **英文上下文:** velocity |ω(x, t)|. RnFθ dx = 0 for
- **转写说明:** clean mathematical typography

### F42. mathematical-expression · PDF p.218 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
\partial \theta \partial t^{i}-
```

- **原始转写:** `∂θ∂ti-`
- **英文上下文:** \sum - ∂xj
- **转写说明:** expression appears truncated

### F43. mathematical-expression · PDF p.218 · `high`

$$
\partial x_{j}
$$

- **原始转写:** `∂xj`
- **英文上下文:** ∂t- - i=1 i,j=1
- **转写说明:** clean mathematical typography

### F44. mathematical-expression · PDF p.218 · `high`

$$
\mathbb{R}^{3}\times (0,\infty )
$$

- **原始转写:** `R3×(0,∞)`
- **英文上下文:** 3D Euler behave very wildly, so that it is hard to decide whether a given numerical study indicates a breakdown. Indeed, it is notoriously hard to perform a reliable numerical simulation of the 3D Euler equations.
- **转写说明:** clean mathematical typography

### F45. equation-or-identity · PDF p.218 · `high`

$$
i=1 i,j=1
$$

- **原始转写:** `i=1i,j=1`
- **英文上下文:** - ∂xj ∂2
- **转写说明:** clean mathematical typography

### F46. mathematical-expression · PDF p.218 · `high`

$$
\partial x_{2} u_{i} + \partial \theta ^{i}
$$

- **原始转写:** `∂x2ui +∂θi`
- **英文上下文:** \sum ∂xi R3×(0,∞)
- **转写说明:** clean mathematical typography

### F47. equation-or-identity · PDF p.218 · `high`

$$
\mathbb{R}^{3}\times (0,\infty ) i,j=1
$$

- **原始转写:** `R3×(0,∞)i,j=1`
- **英文上下文:** ∂x2 ∂xi i=1 (2′)
- **转写说明:** clean mathematical typography

### F48. equation-or-identity · PDF p.218 · `high`

$$
i=1
$$

- **原始转写:** `i=1`
- **英文上下文:** j i,j=1 (2′)
- **转写说明:** clean mathematical typography

### F49. mathematical-expression · PDF p.218 · `high`

$$
(2^{\\text{prime}})
$$

- **原始转写:** `(2′)`
- **英文上下文:** (2′)
- **转写说明:** clean mathematical typography

### F50. equation-or-identity · PDF p.218 · `high`

$$
\partial x\partial \varphi _{i} dx dt = 0.
$$

- **原始转写:** `∂x∂ϕidx dt = 0.`
- **英文上下文:** \sum R3×(0,∞) i=1
- **转写说明:** clean mathematical typography

### F51. mathematical-expression · PDF p.218 · `high`

$$
(3^{\\text{prime}})
$$

- **原始转写:** `(3′)`
- **英文上下文:** (3′)
- **转写说明:** clean mathematical typography

### F52. equation-or-identity · PDF p.218 · `high`

$$
\mathbb{R}^{3}\times (0,\infty ) i=1
$$

- **原始转写:** `R3×(0,∞)i=1`
- **英文上下文:** ui ∂xi
- **转写说明:** clean mathematical typography

### F53. equation-or-identity · PDF p.218 · `high`

$$
\omega (x, t) = curl\partial u(u(x, t))_{2}-\partial u_{3}
$$

- **原始转写:** `ω(x, t) = curl∂u(u(x, t))2-∂u3`
- **英文上下文:** T < ∞for the 3D Euler equation, then a theorem of Beale, Kato, and Majda asserts that the “vorticity”, ∂u3 -∂u1
- **转写说明:** clean mathematical typography

### F54. mathematical-expression · PDF p.218 · `medium`

$$
-\partial u1
$$

- **原始转写:** `-∂u1`
- **英文上下文:** -∂u3, ∂u3, ∂u1 -∂u2
- **转写说明:** fragment, residual prose, or long multi-line expression

### F55. mathematical-expression · PDF p.218 · `medium`

$$
-\partial u2
$$

- **原始转写:** `-∂u2`
- **英文上下文:** -∂u1, ∂u1 p(x, t), equations (2) and (3) hold if and only if (2′) (5)
- **转写说明:** fragment, residual prose, or long multi-line expression

### F56. mathematical-expression · PDF p.218 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
, \partial u_{3}
```

- **原始转写:** `, ∂u3`
- **英文上下文:** ∂u2 -∂u3 -∂u1, ∂u1
- **转写说明:** clean mathematical typography

### F57. mathematical-expression · PDF p.218 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
, \partial u_{1}
```

- **原始转写:** `, ∂u1`
- **英文上下文:**, ∂u3 -∂u1 -∂u2 p(x, t), equations (2) and (3) hold if and only if (2′)
- **转写说明:** clean mathematical typography

### F58. mathematical-expression · PDF p.218 · `high`

$$
\partial x_{3} \partial x_{2} \partial x_{1} \partial x_{3} \partial x_{2} \partial x_{1}
$$

- **原始转写:** `∂x3∂x2∂x1∂x3∂x2∂x1`
- **英文上下文:** (5) = and (3′) are satisfied for arbitrary smooth functions grows so large as t →T that the integral
- **转写说明:** clean mathematical typography

### F59. mathematical-expression · PDF p.218 · `high`

$$
\theta _{1}(x, t), \theta _{2}(x, t), \theta _{3}(x, t), \text{and} \varphi (x, t)
$$

- **原始转写:** `θ1(x, t), θ2(x, t), θ3(x, t), and ϕ(x, t)`
- **英文上下文:** and (3′) are satisfied for arbitrary smooth functions grows so large as t →T that the integral T outside a compact subset of R3× (0, ∞).
- **转写说明:** clean mathematical typography

### F60. mathematical-expression · PDF p.218 · `high`

$$
\mathbb{R}^{3} \times (0, \infty ).
$$

- **原始转写:** `R3× (0, ∞).`
- **英文上下文:** outside a compact subset of R3× (0, ∞).
- **转写说明:** clean mathematical typography

### F61. mathematical-expression · PDF p.218 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
|_{x \in \mathbb{R} 3}\omega (x, t)|
```

- **原始转写:** `x∈R3 |ω(x, t)|`
- **英文上下文:** dt max
- **转写说明:** clean mathematical typography

### F62. mathematical-expression · PDF p.218 · `medium`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
|\omega (x, t)|.
```

- **原始转写:** `|ω(x, t)|.`
- **英文上下文:** to ω(x, t) would be turned by the fluid at an angular following plan. RnFθ dx = 0 for ∂θi
- **转写说明:** fragment, residual prose, or long multi-line expression

### F63. mathematical-expression · PDF p.219 · `high`

$$
\partial u^{(\nu )}
$$

- **原始转写:** `∂u(ν)`
- **英文上下文:** Mathematical Concepts and integrate by parts) shows that \sum d
- **转写说明:** clean mathematical typography

### F64. equation-or-identity · PDF p.219 · `high`

$$
t E^{(\nu )} (t) = -^{1}
$$

- **原始转写:** `t E(ν)(t) = -1`
- **英文上下文:** \sum d i 2ν
- **转写说明:** clean mathematical typography

### F65. equation-or-identity · PDF p.219 · `high`

$$
\partial x_{ij = 1 j}
$$

- **原始转写:** `ij=1∂xj`
- **英文上下文:** dx. (6) In particular, for the Euler equation we have ν = 0, and (6) shows that the energy is equal to E0, independently
- **转写说明:** clean mathematical typography

### F66. mathematical-expression · PDF p.219 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
t)E^{(\nu )} (t)|
```

- **原始转写:** `t)E(ν)(t)|`
- **英文上下文:** is natural to guess that |(d/dt)E(ν)(t)| is small when ν
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F67. inequality · PDF p.219 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
\nu > 0).
```

- **原始转写:** `ν > 0).`
- **英文上下文:** independent of ν, such that the fluid loses at least half of its initial energy by time T0, regardless of how small It would be very important if one could prove (or disprove) this assertion. We need to understand why a tiny
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F68. mathematical-expression · PDF p.219 · `high`

$$
E \subset \mathbb{R}^{3} \times (0, \infty )
$$

- **原始转写:** `E ⊂R3× (0, ∞)`
- **英文上下文:** E ⊂R3× (0, ∞) of small fractal dimension [III.17].
- **转写说明:** clean mathematical typography

### F69. inequality · PDF p.219 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
For \nu \ge 0, let uE\frac{0}{(\nu )} =(x, t)1_{\mathbb{R}} =_{3} | (uu(x,_{(\nu )} 0)|^{2} dx.
```

- **原始转写:** `For ν ⩾0, let uE(ν)0 =(x, t)1R =3 | (uu(x,(ν) 0)|2 dx.`
- **英文上下文:** initial velocity u0(x) for the 3D Navier-Stokes or Euler equation. The energy E0 at time t = 0 is given by, u(ν)
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F70. mathematical-expression · PDF p.219 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
, u^{(\nu )} , u^{(\nu )}
```

- **原始转写:** `, u(ν), u(ν)`
- **英文上下文:** R3 |u(x, 0)|2 dx. For ν ⩾0, let u(ν)(x, t) = (u(ν)) denote the Navier-Stokes solution with initial velocity u0and with
- **转写说明:** clean mathematical typography

### F71. mathematical-expression · PDF p.219 · `high`

$$
u^{( 0 )}
$$

- **原始转写:** `u(0)`
- **英文上下文:** viscosity ν. (If ν = 0, then u(0)is an Euler solution.)
- **转写说明:** clean mathematical typography

### F72. mathematical-expression · PDF p.219 · `high`

$$
u^{(\nu )} (x, t)
$$

- **原始转写:** `u(ν)(x, t)`
- **英文上下文:** ν > 0. The energy for u(ν)(x, t) at time t ⩾0 is given
- **转写说明:** clean mathematical typography

### F73. equation-or-identity · PDF p.219 · `high`

$$
E^{(\nu )} (t) =1_{\mathbb{R} 3} |u^{(\nu )} (x, t)|^{2} dx.
$$

- **原始转写:** `E(ν)(t) =1R3 |u(ν)(x, t)|2 dx.`
- **英文上下文:** ν > 0. The energy for u(ν)(x, t) at time t ⩾0 is given by An elementary calculation based on (1)-(3) (we multiply (1) or (2) by ui(x), sum over i, integrate over all x ∈R3,
- **转写说明:** clean mathematical typography

### F74. mathematical-expression · PDF p.219 · `high`

$$
x \in \mathbb{R}^{3},
$$

- **原始转写:** `x ∈R3,`
- **英文上下文:** (1) or (2) by ui(x), sum over i, integrate over all x ∈R3,
- **转写说明:** clean mathematical typography

### F75. mathematical-expression · PDF p.219 · `high`

$$
u_{i}(x)
$$

- **原始转写:** `ui(x)`
- **英文上下文:** (1) or (2) by ui(x), sum over i, integrate over all x ∈R3,
- **转写说明:** clean mathematical typography


## 定理、命题与理论陈述

### T1. 理论陈述 · PDF p.216-219 · `high`

**中文导读：** 这是“欧拉方程与纳维-斯托克斯方程”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> The Euler and Navier-Stokes equations are nothing but Newton’s law F = ma applied to an infinitesimal portion of the fluid.

### T2. 定理 · PDF p.216-219 · `high`

**中文导读：** 这是“欧拉方程与纳维-斯托克斯方程”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> For instance, if there is a breakdown at time T < ∞ for the 3D Euler equation, then a theorem of Beale, Kato, and Majda asserts that the “vorticity” ω(x, t) = curl (u(x, t)) ∂u 2 - ∂u 3, ∂u 3 - ∂u 1, ∂u 1 - ∂u 2 (5) = ∂x 3 ∂x 2 ∂x 1 ∂x 3 ∂x 2 ∂x 1 grows so large as t → T that the integral T x ∈ R 3 | ω(x, t) | d t max diverges.

### T3. 理论陈述 · PDF p.216-219 · `medium`

**中文导读：** 这是“欧拉方程与纳维-斯托克斯方程”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Sverak shows that if there is a breakdown, then the pressure p(x, t) is unbounded, both above and below.

### T4. 理论陈述 · PDF p.216-219 · `medium`

**中文导读：** 这是“欧拉方程与纳维-斯托克斯方程”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> However, a formal calculation shows that (2) and (3) are apparently equivalent to conditions that we shall call (2 ′) and (3 ′), which make sense even when u(x, t) and p(x, t) are very rough.

### T5. 理论陈述 · PDF p.216-219 · `medium`

**中文导读：** 这是“欧拉方程与纳维-斯托克斯方程”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Mathematical Concepts and integrate by parts) shows that ∂u (ν) ∑ d d t E (ν) (t) = - 1 i 2 ν d x.

### T6. 理论陈述 · PDF p.216-219 · `medium`

**中文导读：** 这是“欧拉方程与纳维-斯托克斯方程”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> (6) ∂x j R 3 ij = 1 In particular, for the Euler equation we have ν = 0, and (6) shows that the energy is equal to E 0, independently of time, as long as the solution exists.


## 数学概念清单

- **Charles Fefferman — Charles Fefferman** · PDF p.216
- **test 函数 — test functions** · PDF p.218
- **weak 解 — weak solution** · PDF p.218
- **pair u与P these 性质 — pair u and p with these properties** · PDF p.216

## 展开的原书交叉引用

### R1. 维数 (III.17)

- **对应英文:** Dimension
- **图谱节点:** `concept-dimension`
- **出现次数:** 1
- **证据 PDF 页:** 219
> 原文在 PDF 第 219 页显式引用“维数（III.17）”。


## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
