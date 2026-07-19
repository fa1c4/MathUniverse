---
id: concept-navier-stokes
lang: en
name: Euler and Navier–Stokes Equations
name_other: 欧拉方程与纳维–斯托克斯方程
name_cn: 欧拉方程与纳维–斯托克斯方程
name_en: Euler and Navier–Stokes Equations
kind: concept
kind_label: Mathematical concept
branch: dynamics-pde
branch_name: Differential Equations & Dynamics
summary: Euler and Navier–Stokes Equations is presented as a central concept associated with Differential Equations & Dynamics.
  The knowledge card records its mathematical role, motivating questions, representative structure, and links to neighboring
  topics.
summary_cn: 描述无黏和黏性流体运动的非线性偏微分方程。
summary_en: Euler and Navier–Stokes Equations is presented as a central concept associated with Differential Equations & Dynamics.
  The knowledge card records its mathematical role, motivating questions, representative structure, and links to neighboring
  topics.
intuition: ''
objects:
- Charles Fefferman
- test functions
- weak solution
- pair u and p with these properties
key_ideas: []
questions:
- Do solutions exist and are they unique?
- Is long-term behavior stable?
- When do singularities or chaos appear?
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
- test functions
- weak solution
- pair u and p with these properties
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
content_path: en/dynamics-pde/concept-navier-stokes.md
relations:
- target: branch-dynamics-pde
  type: belongs_to
  label: belongs to
  note: Euler and Navier–Stokes Equations belongs to Differential Equations & Dynamics.
  directed: true
  weight: 0.55
  hidden: true
  layer: curated
- target: concept-dimension
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Euler and Navier–Stokes Equations to Dimension (III.17); 1 occurrence(s) are aggregated.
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

# Euler and Navier–Stokes Equations

> 中文：**欧拉方程与纳维–斯托克斯方程**

## Overview

Euler and Navier–Stokes Equations is presented as a central concept associated with Differential Equations & Dynamics. The knowledge card records its mathematical role, motivating questions, representative structure, and links to neighboring topics.

## Knowledge-map coordinates

- Type: **Mathematical concept**
- Branch: **Differential Equations & Dynamics**
- Source location: **III.23**
- Printed page: **193**
- PDF page: **216**
- Author: **Charles Fefferman**

## Guiding questions

- Do solutions exist and are they unique?
- Is long-term behavior stable?
- When do singularities or chaos appear?

## Direct connections

- **belongs to** → **Differential Equations & Dynamics**: Euler and Navier–Stokes Equations belongs to Differential Equations & Dynamics.
- **book cross-reference** → **Dimension**: The source explicitly points from Euler and Navier–Stokes Equations to Dimension (1 aggregated occurrence).

## Provenance and scope

This is an original structural synopsis based on the source hierarchy, page coordinates, and explicit cross-references. It is not a reproduction or paragraph-by-paragraph translation of the book.

<!-- MATH-CONTENT:START -->

# The Euler and Navier-Stokes Equations: complete mathematical theory card

> 中文: **欧拉方程与纳维-斯托克斯方程**

## Source and coverage

- **Source location:** III.23
- **Branch:** dynamics-pde
- **Definition statements:** 9
- **Theory statements:** 6
- **Formulae:** 75
- **Concept markers:** 4
- **Explicit references:** 1

## Rigorous definitions and definitional statements

### D1. Definition 1

- **Chinese term:** Definition 1
- **Evidence:** PDF p.216-219; confidence `medium`

In this article we restrict our attention to incompressible fluids, which means that, in addition to requiring that they satisfy (1) or (2), we also demand that d ∑ ∂u j div u ≡ = 0 ∂x j j = 1 for all (x, t).

### D2. pair u and p with these properties

- **Chinese term:** pair u与P these 性质
- **Evidence:** PDF p.216-219; confidence `high`

A pair u and p with these properties is called a “smooth” solution for the Euler or Navier-Stokes equations.

### D3. Definition 3

- **Chinese term:** Definition 3
- **Evidence:** PDF p.216-219; confidence `medium`

(We say that the 3D Navier-Stokes or Euler solution “breaks down” at time T.) Perhaps this can actually happen for 3D Euler and/or Navier-Stokes.

### D4. Definition 4

- **Chinese term:** Definition 4
- **Evidence:** PDF p.216-219; confidence `medium`

Navier- Stokes simulations exhibit no evidence of breakdown, but this may mean only that initial velocities u 0 that lead to breakdown are exceedingly rare.

### D5. Definition 5

- **Chinese term:** Definition 5
- **Evidence:** PDF p.216-219; confidence `medium`

The starting point is the observation that a function F on R n is equal to zero if and only if R n Fθ d x = 0 for every smooth function θ.

### D6. Definition 6

- **Chinese term:** Definition 6
- **Evidence:** PDF p.216-219; confidence `medium`

Applying this remark to the 3D Navier-Stokes equations (2) and (3) and performing a simple formal computation (an integration by parts), we find that (2) and (3) are equivalent to the following equations: ∂θ i ∑ ∑ ∂θ i d x d t u i u i u j ∂t - - ∂x j R 3 × (0, ∞) i = 1 i,j = 1 ∂ 2 ∑ ∑ ∂θ i ν u i + p d x d t θ i = ∂x 2 ∂x i R 3 × (0, ∞) j i,j = 1 i = 1 (2 ′) and ∑ ∂ϕ (3 ′) d x d t = 0. u i ∂x i R 3 × (0, ∞) i = 1 More precisely, given any smooth functions u(x, t) and p(x, t), equations (2) and (3) hold if and only if (2 ′) and (3 ′) are satisfied for arbitrary smooth functions θ 1 (x, t), θ 2 (x, t), θ 3 (x, t), and ϕ(x, t) that vanish outside a compact subset of R 3 × (0, ∞).

### D7. test functions

- **Chinese term:** test 函数
- **Evidence:** PDF p.216-219; confidence `medium`

We call θ 1, θ 2, θ 3, and φ test functions, and we say that u and p form a weak solution of 3D Navier- Stokes.

### D8. weak solution

- **Chinese term:** weak 解
- **Evidence:** PDF p.216-219; confidence `medium`

A smooth pair (u, p) solves 3D Navier-Stokes if and only if it is a weak solution.

### D9. Definition 9

- **Chinese term:** Definition 9
- **Evidence:** PDF p.216-219; confidence `medium`

Here, “suitable” means “not too big”; we omit the precise definition.


## Formulae and mathematical expressions

Formulae are transcribed from the PDF math fonts, script positions, and layout into Markdown LaTeX. Each item retains its Unicode source transcription, page, and confidence; `low` and `medium` items should be checked against the source page. Formula candidates that are incomplete or contain mixed prose are retained as plain-text source fragments instead of being sent to the math renderer.

### F1. mathematical-expression · PDF p.217 · `high`

$$
(x_{1},..., x_{d})
$$

- **Source transcription:** `(x1,..., xd)`
- **Context:** Rdand at time t tion x = ∈
- **Transcription note:** clean mathematical typography

### F2. equation-or-identity · PDF p.217 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
u(x, t) =
```

- **Source transcription:** `u(x, t) =`
- **Context:** the fluid is moving with a velocity vector u(x, t) =
- **Transcription note:** expression appears truncated

### F3. mathematical-expression · PDF p.217 · `high`

$$
x \in \mathbb{R}^{d},
$$

- **Source transcription:** `x ∈Rd,`
- **Context:** (2) and (3), together with an initial condition u(x) = u0(x) (4) where u0(x) is a given initial velocity, i.e., a vector-
- **Transcription note:** clean mathematical typography

### F4. equation-or-identity · PDF p.217 · `high`

$$
u(x) = u^{0}(x)
$$

- **Source transcription:** `u(x) = u0(x)`
- **Context:** R, (2) and (3), together with an initial condition for all x ∈Rd, (4)
- **Transcription note:** clean mathematical typography

### F5. mathematical-expression · PDF p.217 · `high`

$$
(u_{1}(x, t),..., u_{d}(x, t)) \in \mathbb{R}^{d}
$$

- **Source transcription:** `(u1(x, t),..., ud(x, t)) ∈Rd`
- **Context:** ∈ the fluid is moving with a velocity vector u(x, t) = fluid is p(x, t) ∈R. The Euler equation is ∂
- **Transcription note:** clean mathematical typography

### F6. mathematical-expression · PDF p.217 · `high`

$$
u^{0}(x)
$$

- **Source transcription:** `u0(x)`
- **Context:** where u0(x) is a given initial velocity, i.e., a vector-
- **Transcription note:** clean mathematical typography

### F7. mathematical-expression · PDF p.217 · `high`

$$
p(x, t) \in \mathbb{R}
$$

- **Source transcription:** `p(x, t) ∈R`
- **Context:** fluid is p(x, t) ∈R. The Euler equation is
- **Transcription note:** clean mathematical typography

### F8. equation-or-identity · PDF p.217 · `high`

$$
u_{i}(x, t) = -\partial p
$$

- **Source transcription:** `ui(x, t) = -∂p`
- **Context:** \sum ∂ uj (x, t)
- **Transcription note:** clean mathematical typography

### F9. equation-or-identity · PDF p.217 · `high`

$$
(x, t) (i = 1,..., d)
$$

- **Source transcription:** `(x, t)(i = 1,..., d)`
- **Context:** ui(x, t) = -∂p uj ∂t+ ∂xj
- **Transcription note:** clean mathematical typography

### F10. mathematical-expression · PDF p.217 · `high`

$$
\partial t+ \partial x_{j}
$$

- **Source transcription:** `∂t+∂xj`
- **Context:** (x, t) (i = 1,..., d) ∂xi j=1
- **Transcription note:** clean mathematical typography

### F11. mathematical-expression · PDF p.217 · `high`

$$
\partial x_{i}
$$

- **Source transcription:** `∂xi`
- **Context:** ∂t+ ∂xj j=1 for all (x, t); and the Navier-Stokes equation is
- **Transcription note:** clean mathematical typography

### F12. equation-or-identity · PDF p.217 · `high`

$$
j=1
$$

- **Source transcription:** `j=1`
- **Context:** ∂xj ∂xi for all (x, t); and the Navier-Stokes equation is ∂
- **Transcription note:** clean mathematical typography

### F13. equation-or-identity · PDF p.217 · `high`

$$
u^{0}(x) = 0
$$

- **Source transcription:** `u0(x) = 0`
- **Context:** valued function on Rd. For consistency with (3), we assume that for all x ∈Rd. (1)
- **Transcription note:** clean mathematical typography

### F14. mathematical-expression · PDF p.217 · `high`

$$
x \in \mathbb{R}^{d}.
$$

- **Source transcription:** `x ∈Rd.`
- **Context:** assume that div u0(x) = 0 (1) Also, to avoid physically unreasonable conditions, such
- **Transcription note:** clean mathematical typography

### F15. mathematical-expression · PDF p.217 · `high`

$$
u_{i}(x, t)
$$

- **Source transcription:** `ui(x, t)`
- **Context:** \sum ∂ uj ∂t+
- **Transcription note:** clean mathematical typography

### F16. equation-or-identity · PDF p.217 · `high`

$$
\partial t+^{j = 1} \partial x^{j} u_{i}(x, t) -\partial p
$$

- **Source transcription:** `∂t+j=1∂xjui(x, t) -∂p`
- **Context:** ui(x, t) uj = ν (x, t)
- **Transcription note:** clean mathematical typography

### F17. mathematical-expression · PDF p.217 · `high`

$$
|x| \to \infty
$$

- **Source transcription:** `|x| →∞`
- **Context:** enough” as |x| →∞. We will not specify here exactly
- **Transcription note:** clean mathematical typography

### F18. mathematical-expression · PDF p.217 · `high`

$$
\partial x^{2}
$$

- **Source transcription:** `∂x2`
- **Context:** (x, t) (i = 1,..., d) ∂xi j
- **Transcription note:** clean mathematical typography

### F19. equation-or-identity · PDF p.217 · `high`

$$
div u \equiv _{j = 1} \partial u\partial x\frac{j}{j}
$$

- **Source transcription:** `div u ≡j=1∂u∂xjj`
- **Context:** d \sum for all (x, t). The Euler and Navier-Stokes equations are nothing but Newton’s law F = ma applied to an
- **Transcription note:** clean mathematical typography

### F20. equation-or-identity · PDF p.217 · `high`

$$
F = ma
$$

- **Source transcription:** `F = ma`
- **Context:** are nothing but Newton’s law F = ma applied to an
- **Transcription note:** clean mathematical typography

### F21. equation-or-identity · PDF p.217 · `high`

$$
\partial t+_{j = 1} \partial x_{j}
$$

- **Source transcription:** `∂t+j=1∂xj`
- **Context:** u uj is easily seen to be the acceleration experienced by a molecule of fluid that finds itself at position x at time t.
- **Transcription note:** clean mathematical typography

### F22. equation-or-identity · PDF p.217 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
u^{0}(x) in (4) has derivatives\partial ^{\alpha}u^{0}(x) =
```

- **Source transcription:** `u0(x) in (4) has derivatives∂αu0(x) =`
- **Context:** tions (1)-(3) refer to the first and second derivatives of u(x, t). It is natural to suppose that the initial velocity u0(x) · · ·
- **Transcription note:** expression appears truncated

### F23. mathematical-expression · PDF p.217 · `high`

$$
\partial x_{1} \cdot \cdot \cdot \partial x_{d} u^{0}(x)
$$

- **Source transcription:** `∂x1· · ·∂xdu0(x)`
- **Context:** αd ∂αu0(x) = of all orders, and that these derivatives tend to zero “fast enough” as |x| →∞. We then ask whether the
- **Transcription note:** clean mathematical typography

### F24. equation-or-identity · PDF p.217 · `high`

$$
\partial x_{j = 1}^{2}
$$

- **Source transcription:** `j=1∂x2`
- **Context:** ν u in (2) arises from frictional forces. The Navier-Stokes equations agree very well with
- **Transcription note:** clean mathematical typography

### F25. definition · PDF p.217 · `medium`

$$
u(x, t), p(x, t)
$$

- **Source transcription:** `u(x, t), p(x, t)`
- **Context:** (1), (3), and (4), have solutions u(x, t), p(x, t), defined
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F26. mathematical-expression · PDF p.217 · `high`

$$
x \in \mathbb{R}^{d}
$$

- **Source transcription:** `x ∈Rd`
- **Context:** for all x ∈Rdand t > 0, such that the derivatives
- **Transcription note:** clean mathematical typography

### F27. mathematical-expression · PDF p.217 · `high`

$$
\partial ^{\alpha 0}
$$

- **Source transcription:** `α0 ∂`
- **Context:** for all x ∈Rdand t > 0, such that the derivatives ∂ α1
- **Transcription note:** clean mathematical typography

### F28. equation-or-identity · PDF p.217 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
\partial \frac{\alpha}{x,t}u(x, t) =
```

- **Source transcription:** `∂x,tαu(x, t) =`
- **Context:** α1 αd u(x, t) · · ·
- **Transcription note:** expression appears truncated

### F29. mathematical-expression · PDF p.217 · `medium`

$$
\cdot \cdot \cdot u(x, t)
$$

- **Source transcription:** `· · ·u(x, t)`
- **Context:** ∂α x,tu(x, t) = ∂t ∂x1
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F30. mathematical-expression · PDF p.217 · `high`

$$
\partial t \partial x_{1} \partial x_{d}
$$

- **Source transcription:** `∂t∂x1∂xd`
- **Context:** u(x, t) · · · and ∂α x,tp(x, t) of all orders exist for all x ∈Rd, t ∈
- **Transcription note:** clean mathematical typography

### F31. definition · PDF p.217 · `medium`

$$
\partial \frac{\alpha}{x,t}p(x, t)
$$

- **Source transcription:** `∂x,tαp(x, t)`
- **Context:** ∂x1 ∂xd [0, ∞) (and tend to zero “fast enough” as |x| →∞). A pair u and p with these properties is called a “smooth”
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F32. definition · PDF p.217 · `high`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
x \in \mathbb{R}^{d}, t \in
```

- **Source transcription:** `x ∈Rd, t ∈`
- **Context:** ∂x1 ∂xd [0, ∞) (and tend to zero “fast enough” as |x| →∞). A pair u and p with these properties is called a “smooth”
- **Transcription note:** clean mathematical typography

### F33. mathematical-expression · PDF p.217 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
[0, \infty )
```

- **Source transcription:** `[0, ∞)`
- **Context:** [0, ∞) (and tend to zero “fast enough” as |x| →∞). A
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F34. inequality · PDF p.217 · `high`

$$
T = T(u^{0}) >
$$

- **Source transcription:** `T = T(u0) >`
- **Context:** time T = T(u0) > 0 depending on the initial velocity
- **Transcription note:** clean mathematical typography

### F35. definition · PDF p.218 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
\mathbb{R}^{d} and t \in [0, T).
```

- **Source transcription:** `Rdand t ∈[0, T).`
- **Context:** to the Euler or Navier-Stokes equations, defined for x ∈ V. Sverak shows that if there is a breakdown, then the pressure p(x, t) is unbounded, both above and below. In two space dimensions (one speaks of “2D Euler”
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F36. equation-or-identity · PDF p.218 · `high`

$$
T = +\infty
$$

- **Source transcription:** `T = +∞`
- **Context:** or “2D Navier-Stokes”), we can take T = +∞; in other
- **Transcription note:** clean mathematical typography

### F37. equation-or-identity · PDF p.218 · `high`

$$
T = T(u^{0})
$$

- **Source transcription:** `T = T(u0)`
- **Context:** rule out the possibility that, for some finite T = T(u0)
- **Transcription note:** clean mathematical typography

### F38. equation-or-identity · PDF p.218 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
\Omega = {(x, t) : x \in \mathbb{R}_{x,t}^{3}, tu(x, t) \in [0|, T) or |},\partial _{\alpha}
```

- **Source transcription:** `Ω = {(x, t) : x ∈Rx,t3, tu(x, t) ∈[0|, T) or |},∂α`
- **Context:** to the xj to exist. However, a formal calculation shows that (2) and (3) are apparently equivalent to conditions x,tp(x, t)| when u(x, t) and p(x, t) are very rough. Let us first
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F39. mathematical-expression · PDF p.218 · `high`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
p(x, t)_{x,t}|
```

- **Source transcription:** `x,tp(x, t)|`
- **Context:** such that some derivative |∂α x,tu(x, t)| or |∂α when u(x, t) and p(x, t) are very rough. Let us first is unbounded on Ω. This would imply that there is
- **Transcription note:** clean mathematical typography

### F40. equation-or-identity · PDF p.218 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
F\theta _{\mathbb{R} n} dx =
```

- **Source transcription:** `RnFθ dx =`
- **Context:** following plan. velocity |ω(x, t)|. ∂θi
- **Transcription note:** expression appears truncated

### F41. mathematical-expression · PDF p.218 · `high`

$$
\partial \theta _{i}
$$

- **Source transcription:** `∂θi`
- **Context:** velocity |ω(x, t)|. RnFθ dx = 0 for
- **Transcription note:** clean mathematical typography

### F42. mathematical-expression · PDF p.218 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
\partial \theta \partial t^{i}-
```

- **Source transcription:** `∂θ∂ti-`
- **Context:** \sum - ∂xj
- **Transcription note:** expression appears truncated

### F43. mathematical-expression · PDF p.218 · `high`

$$
\partial x_{j}
$$

- **Source transcription:** `∂xj`
- **Context:** ∂t- - i=1 i,j=1
- **Transcription note:** clean mathematical typography

### F44. mathematical-expression · PDF p.218 · `high`

$$
\mathbb{R}^{3}\times (0,\infty )
$$

- **Source transcription:** `R3×(0,∞)`
- **Context:** 3D Euler behave very wildly, so that it is hard to decide whether a given numerical study indicates a breakdown. Indeed, it is notoriously hard to perform a reliable numerical simulation of the 3D Euler equations.
- **Transcription note:** clean mathematical typography

### F45. equation-or-identity · PDF p.218 · `high`

$$
i=1 i,j=1
$$

- **Source transcription:** `i=1i,j=1`
- **Context:** - ∂xj ∂2
- **Transcription note:** clean mathematical typography

### F46. mathematical-expression · PDF p.218 · `high`

$$
\partial x_{2} u_{i} + \partial \theta ^{i}
$$

- **Source transcription:** `∂x2ui +∂θi`
- **Context:** \sum ∂xi R3×(0,∞)
- **Transcription note:** clean mathematical typography

### F47. equation-or-identity · PDF p.218 · `high`

$$
\mathbb{R}^{3}\times (0,\infty ) i,j=1
$$

- **Source transcription:** `R3×(0,∞)i,j=1`
- **Context:** ∂x2 ∂xi i=1 (2′)
- **Transcription note:** clean mathematical typography

### F48. equation-or-identity · PDF p.218 · `high`

$$
i=1
$$

- **Source transcription:** `i=1`
- **Context:** j i,j=1 (2′)
- **Transcription note:** clean mathematical typography

### F49. mathematical-expression · PDF p.218 · `high`

$$
(2^{\\text{prime}})
$$

- **Source transcription:** `(2′)`
- **Context:** (2′)
- **Transcription note:** clean mathematical typography

### F50. equation-or-identity · PDF p.218 · `high`

$$
\partial x\partial \varphi _{i} dx dt = 0.
$$

- **Source transcription:** `∂x∂ϕidx dt = 0.`
- **Context:** \sum R3×(0,∞) i=1
- **Transcription note:** clean mathematical typography

### F51. mathematical-expression · PDF p.218 · `high`

$$
(3^{\\text{prime}})
$$

- **Source transcription:** `(3′)`
- **Context:** (3′)
- **Transcription note:** clean mathematical typography

### F52. equation-or-identity · PDF p.218 · `high`

$$
\mathbb{R}^{3}\times (0,\infty ) i=1
$$

- **Source transcription:** `R3×(0,∞)i=1`
- **Context:** ui ∂xi
- **Transcription note:** clean mathematical typography

### F53. equation-or-identity · PDF p.218 · `high`

$$
\omega (x, t) = curl\partial u(u(x, t))_{2}-\partial u_{3}
$$

- **Source transcription:** `ω(x, t) = curl∂u(u(x, t))2-∂u3`
- **Context:** T < ∞for the 3D Euler equation, then a theorem of Beale, Kato, and Majda asserts that the “vorticity”, ∂u3 -∂u1
- **Transcription note:** clean mathematical typography

### F54. mathematical-expression · PDF p.218 · `medium`

$$
-\partial u1
$$

- **Source transcription:** `-∂u1`
- **Context:** -∂u3, ∂u3, ∂u1 -∂u2
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F55. mathematical-expression · PDF p.218 · `medium`

$$
-\partial u2
$$

- **Source transcription:** `-∂u2`
- **Context:** -∂u1, ∂u1 p(x, t), equations (2) and (3) hold if and only if (2′) (5)
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F56. mathematical-expression · PDF p.218 · `high`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
, \partial u_{3}
```

- **Source transcription:** `, ∂u3`
- **Context:** ∂u2 -∂u3 -∂u1, ∂u1
- **Transcription note:** clean mathematical typography

### F57. mathematical-expression · PDF p.218 · `high`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
, \partial u_{1}
```

- **Source transcription:** `, ∂u1`
- **Context:**, ∂u3 -∂u1 -∂u2 p(x, t), equations (2) and (3) hold if and only if (2′)
- **Transcription note:** clean mathematical typography

### F58. mathematical-expression · PDF p.218 · `high`

$$
\partial x_{3} \partial x_{2} \partial x_{1} \partial x_{3} \partial x_{2} \partial x_{1}
$$

- **Source transcription:** `∂x3∂x2∂x1∂x3∂x2∂x1`
- **Context:** (5) = and (3′) are satisfied for arbitrary smooth functions grows so large as t →T that the integral
- **Transcription note:** clean mathematical typography

### F59. mathematical-expression · PDF p.218 · `high`

$$
\theta _{1}(x, t), \theta _{2}(x, t), \theta _{3}(x, t), \text{and} \varphi (x, t)
$$

- **Source transcription:** `θ1(x, t), θ2(x, t), θ3(x, t), and ϕ(x, t)`
- **Context:** and (3′) are satisfied for arbitrary smooth functions grows so large as t →T that the integral T outside a compact subset of R3× (0, ∞).
- **Transcription note:** clean mathematical typography

### F60. mathematical-expression · PDF p.218 · `high`

$$
\mathbb{R}^{3} \times (0, \infty ).
$$

- **Source transcription:** `R3× (0, ∞).`
- **Context:** outside a compact subset of R3× (0, ∞).
- **Transcription note:** clean mathematical typography

### F61. mathematical-expression · PDF p.218 · `high`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
|_{x \in \mathbb{R} 3}\omega (x, t)|
```

- **Source transcription:** `x∈R3 |ω(x, t)|`
- **Context:** dt max
- **Transcription note:** clean mathematical typography

### F62. mathematical-expression · PDF p.218 · `medium`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
|\omega (x, t)|.
```

- **Source transcription:** `|ω(x, t)|.`
- **Context:** to ω(x, t) would be turned by the fluid at an angular following plan. RnFθ dx = 0 for ∂θi
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F63. mathematical-expression · PDF p.219 · `high`

$$
\partial u^{(\nu )}
$$

- **Source transcription:** `∂u(ν)`
- **Context:** Mathematical Concepts and integrate by parts) shows that \sum d
- **Transcription note:** clean mathematical typography

### F64. equation-or-identity · PDF p.219 · `high`

$$
t E^{(\nu )} (t) = -^{1}
$$

- **Source transcription:** `t E(ν)(t) = -1`
- **Context:** \sum d i 2ν
- **Transcription note:** clean mathematical typography

### F65. equation-or-identity · PDF p.219 · `high`

$$
\partial x_{ij = 1 j}
$$

- **Source transcription:** `ij=1∂xj`
- **Context:** dx. (6) In particular, for the Euler equation we have ν = 0, and (6) shows that the energy is equal to E0, independently
- **Transcription note:** clean mathematical typography

### F66. mathematical-expression · PDF p.219 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
t)E^{(\nu )} (t)|
```

- **Source transcription:** `t)E(ν)(t)|`
- **Context:** is natural to guess that |(d/dt)E(ν)(t)| is small when ν
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F67. inequality · PDF p.219 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
\nu > 0).
```

- **Source transcription:** `ν > 0).`
- **Context:** independent of ν, such that the fluid loses at least half of its initial energy by time T0, regardless of how small It would be very important if one could prove (or disprove) this assertion. We need to understand why a tiny
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F68. mathematical-expression · PDF p.219 · `high`

$$
E \subset \mathbb{R}^{3} \times (0, \infty )
$$

- **Source transcription:** `E ⊂R3× (0, ∞)`
- **Context:** E ⊂R3× (0, ∞) of small fractal dimension [III.17].
- **Transcription note:** clean mathematical typography

### F69. inequality · PDF p.219 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
For \nu \ge 0, let uE\frac{0}{(\nu )} =(x, t)1_{\mathbb{R}} =_{3} | (uu(x,_{(\nu )} 0)|^{2} dx.
```

- **Source transcription:** `For ν ⩾0, let uE(ν)0 =(x, t)1R =3 | (uu(x,(ν) 0)|2 dx.`
- **Context:** initial velocity u0(x) for the 3D Navier-Stokes or Euler equation. The energy E0 at time t = 0 is given by, u(ν)
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F70. mathematical-expression · PDF p.219 · `high`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
, u^{(\nu )} , u^{(\nu )}
```

- **Source transcription:** `, u(ν), u(ν)`
- **Context:** R3 |u(x, 0)|2 dx. For ν ⩾0, let u(ν)(x, t) = (u(ν)) denote the Navier-Stokes solution with initial velocity u0and with
- **Transcription note:** clean mathematical typography

### F71. mathematical-expression · PDF p.219 · `high`

$$
u^{( 0 )}
$$

- **Source transcription:** `u(0)`
- **Context:** viscosity ν. (If ν = 0, then u(0)is an Euler solution.)
- **Transcription note:** clean mathematical typography

### F72. mathematical-expression · PDF p.219 · `high`

$$
u^{(\nu )} (x, t)
$$

- **Source transcription:** `u(ν)(x, t)`
- **Context:** ν > 0. The energy for u(ν)(x, t) at time t ⩾0 is given
- **Transcription note:** clean mathematical typography

### F73. equation-or-identity · PDF p.219 · `high`

$$
E^{(\nu )} (t) =1_{\mathbb{R} 3} |u^{(\nu )} (x, t)|^{2} dx.
$$

- **Source transcription:** `E(ν)(t) =1R3 |u(ν)(x, t)|2 dx.`
- **Context:** ν > 0. The energy for u(ν)(x, t) at time t ⩾0 is given by An elementary calculation based on (1)-(3) (we multiply (1) or (2) by ui(x), sum over i, integrate over all x ∈R3,
- **Transcription note:** clean mathematical typography

### F74. mathematical-expression · PDF p.219 · `high`

$$
x \in \mathbb{R}^{3},
$$

- **Source transcription:** `x ∈R3,`
- **Context:** (1) or (2) by ui(x), sum over i, integrate over all x ∈R3,
- **Transcription note:** clean mathematical typography

### F75. mathematical-expression · PDF p.219 · `high`

$$
u_{i}(x)
$$

- **Source transcription:** `ui(x)`
- **Context:** (1) or (2) by ui(x), sum over i, integrate over all x ∈R3,
- **Transcription note:** clean mathematical typography


## Theorems, propositions, and theory statements

### T1. Theory statement · PDF p.216-219 · `high`

The Euler and Navier-Stokes equations are nothing but Newton’s law F = ma applied to an infinitesimal portion of the fluid.

### T2. Theorem · PDF p.216-219 · `high`

For instance, if there is a breakdown at time T < ∞ for the 3D Euler equation, then a theorem of Beale, Kato, and Majda asserts that the “vorticity” ω(x, t) = curl (u(x, t)) ∂u 2 - ∂u 3, ∂u 3 - ∂u 1, ∂u 1 - ∂u 2 (5) = ∂x 3 ∂x 2 ∂x 1 ∂x 3 ∂x 2 ∂x 1 grows so large as t → T that the integral T x ∈ R 3 | ω(x, t) | d t max diverges.

### T3. Theory statement · PDF p.216-219 · `medium`

Sverak shows that if there is a breakdown, then the pressure p(x, t) is unbounded, both above and below.

### T4. Theory statement · PDF p.216-219 · `medium`

However, a formal calculation shows that (2) and (3) are apparently equivalent to conditions that we shall call (2 ′) and (3 ′), which make sense even when u(x, t) and p(x, t) are very rough.

### T5. Theory statement · PDF p.216-219 · `medium`

Mathematical Concepts and integrate by parts) shows that ∂u (ν) ∑ d d t E (ν) (t) = - 1 i 2 ν d x.

### T6. Theory statement · PDF p.216-219 · `medium`

(6) ∂x j R 3 ij = 1 In particular, for the Euler equation we have ν = 0, and (6) shows that the energy is equal to E 0, independently of time, as long as the solution exists.


## Mathematical concept inventory

- **Charles Fefferman — Charles Fefferman** · PDF p.216
- **test functions — test 函数** · PDF p.218
- **weak solution — weak 解** · PDF p.218
- **pair u and p with these properties — pair u与P these 性质** · PDF p.216

## Expanded source cross-references

### R1. Dimension (III.17)

- **Chinese title:** 维数
- **Graph node:** `concept-dimension`
- **Occurrences:** 1
- **Evidence PDF pages:** 219
> must possess derivatives of all orders), outside a set E ⊂ R 3 × (0, ∞) of small fractal dimension [III.17]. In particular, E cannot contain a curve. To rule out


## Verification boundary

Definition sentences, theory statements, and concept markers come from the PDF text layer; formulae are transcribed from math-font and geometric information. Every item retains a PDF page and confidence flag. Complex matrices, fractions, radicals, scripts, and multiline expressions should still be checked against the source PDF.

<!-- MATH-CONTENT:END -->
