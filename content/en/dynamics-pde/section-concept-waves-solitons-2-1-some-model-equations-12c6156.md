---
id: section-concept-waves-solitons-2-1-some-model-equations-12c6156
lang: en
name: Some Model Equations
name_other: 一些模型方程
name_cn: 一些模型方程
name_en: Some Model Equations
kind: section
kind_label: Source section
branch: dynamics-pde
branch_name: Differential Equations & Dynamics
summary: Within “Linear and Nonlinear Waves and Solitons,” this section develops the topic's definitions, questions, examples,
  and conceptual relationships for “Some Model Equations.” It is indexed as part of Differential Equations & Dynamics and
  connected to the source hierarchy and every explicit cross-reference detected in the book.
summary_cn: 本节围绕“一些模型方程”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“线性与非线性波、孤子”以及微分方程与动力系统知识体系中的位置。
summary_en: Within “Linear and Nonlinear Waves and Solitons,” this section develops the topic's definitions, questions, examples,
  and conceptual relationships for “Some Model Equations.” It is indexed as part of Differential Equations & Dynamics and
  connected to the source hierarchy and every explicit cross-reference detected in the book.
intuition: ''
objects:
- dispersion relation
- dispersive
- inviscid Burgers
- equation
- conservation law
- general conservation law
- method of characteristics
- characteristic curve
- shock formation
- steepening and breaking of the wave profile
- the “breaking time
key_ideas: []
questions:
- Do solutions exist and are they unique?
- Is long-term behavior stable?
- When do singularities or chaos appear?
section: III.49 §2.1
book_page: 235
book_page_end: 237
pdf_page: 258
pdf_page_end: 260
author: Richard S. Palais
status: null
status_cn: null
status_en: null
level: 4
value: 1.9200000000000002
color: '#fb923c'
keywords:
- 一些模型方程
- Some Model Equations
- III.49 §2.1
- 线性与非线性波、孤子
- Linear and Nonlinear Waves and Solitons
- dispersion relation
- dispersive
- inviscid Burgers
- equation
- conservation law
- general conservation law
- method of characteristics
- characteristic curve
- shock formation
- steepening and breaking of the wave profile
- the “breaking time
source_synopsis_en: ''
outline: []
parent: section-concept-waves-solitons-2-the-korteweg-de-vries-equation-a8a4f71
parent_article: concept-waves-solitons
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: f3e17a74a03418d26626fe67be8e18784c14a015d8020626b6361bedc17d99f1
source_character_count: 5645
content_path: en/dynamics-pde/section-concept-waves-solitons-2-1-some-model-equations-12c6156.md
relations:
- target: section-concept-waves-solitons-2-the-korteweg-de-vries-equation-a8a4f71
  type: belongs_to
  label: belongs to
  note: Some Model Equations is a source-section node nested under The Korteweg-de Vries Equation.
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: concept-fourier-transform
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Some Model Equations to The Fourier Transform (III.27); 1 occurrence(s) are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 259
  count: 1
  evidence_en:
  - stants x 0 and t 0 ). Such equations can be solved using the fourier transform [III.27]. Let us try to find a “plane-wave”
    solution of the form u(x, t) = e i (kx - ωt) . If
- target: section-article-i-3-some-fundamental-mathematical-definitions-5-4-partial-differential-equations-ae45c9a
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Some Model Equations to Partial Differential Equations (I.3 §5.4); 1 occurrence(s)
    are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 258
  count: 1
  evidence_en:
  - to think briefly about three other evolution equations. The first is the classic wave equation [I.3 §5.4] u tt - c 2 u
    xx = 0 .
math_content_version: 0.5.0
source_catalog_id: section-concept-waves-solitons-2-1-some-model-equations-12c6156
definition_count: 6
theory_statement_count: 3
formula_count: 44
concept_marker_count: 13
expanded_reference_count: 2
formula_confidence:
  high: 31
  medium: 3
  low: 10
---

# Some Model Equations

> 中文：**一些模型方程**

## Overview

Within “Linear and Nonlinear Waves and Solitons,” this section develops the topic's definitions, questions, examples, and conceptual relationships for “Some Model Equations.” It is indexed as part of Differential Equations & Dynamics and connected to the source hierarchy and every explicit cross-reference detected in the book.

## Knowledge-map coordinates

- Type: **Source section**
- Branch: **Differential Equations & Dynamics**
- Source location: **III.49 §2.1**
- Printed page: **235**
- PDF page: **258**
- Author: **Richard S. Palais**
- Parent article: **Linear and Nonlinear Waves and Solitons** / 线性与非线性波、孤子

## Guiding questions

- Do solutions exist and are they unique?
- Is long-term behavior stable?
- When do singularities or chaos appear?

## Direct connections

- **belongs to** → **The Korteweg-de Vries Equation**: Some Model Equations is a source-section node nested under The Korteweg-de Vries Equation.
- **book cross-reference** → **Fourier Transform**: The source explicitly points from Some Model Equations to Fourier Transform (1 aggregated occurrence).
- **book cross-reference** → **Partial Differential Equations**: The source explicitly points from Some Model Equations to Partial Differential Equations (1 aggregated occurrence).

## Provenance and scope

This is an original structural synopsis based on the source hierarchy, page coordinates, and explicit cross-references. It is not a reproduction or paragraph-by-paragraph translation of the book.

<!-- MATH-CONTENT:START -->

# Some Model Equations: complete mathematical theory card

> 中文: **Some Model Equations**

## Source and coverage

- **Source location:** III.49 §2.1
- **Branch:** dynamics-pde
- **Definition statements:** 6
- **Theory statements:** 3
- **Formulae:** 44
- **Concept markers:** 13
- **Explicit references:** 2

## Rigorous definitions and definitional statements

### D1. dispersion relation

- **Chinese term:** dispersion 关系
- **Evidence:** PDF p.258-260; confidence `high`

This is called the dispersion relation of (1): with the help of the Fourier transform it is not hard to show that every solution is a superposition of solutions of the form e i (kx - ωt), and the dispersion relation tells us how the “wave number” k is related to the “angular frequency” ω in each of these elementary solutions.

### D2. dispersive

- **Chinese term:** dispersive
- **Evidence:** PDF p.258-260; confidence `high`

For this reason, the equation (1) is called dispersive.

### D3. inviscid Burgers

- **Chinese term:** inviscid Burgers
- **Evidence:** PDF p.258-260; confidence `medium`

Therefore, if 1 2 u(x, t) 2] ∞ 2 u(x, t) 2 ∞ vanishes at infinity, then -∞ u(x, t) d x is a “constant of the motion.” We say that the inviscid Burgers equation is a conservation law.

### D4. general conservation law

- **Chinese term:** 一般 conservation law
- **Evidence:** PDF p.258-260; confidence `medium`

This is known as the general conservation law.

### D5. Definition 5

- **Chinese term:** Definition 5
- **Evidence:** PDF p.258-260; confidence `medium`

Linear and Nonlinear Waves and Solitons after a finite time the earlier part of the wave “catches up” with the later part, which means that we no longer have a graph of a function.

### D6. the “breaking time

- **Chinese term:** “breaking time
- **Evidence:** PDF p.258-260; confidence `high`

The first time at which this sort of problem happens is called the “breaking time,” since one can visualize it as the breaking of a wave.


## Formulae and mathematical expressions

Formulae are transcribed from the PDF math fonts, script positions, and layout into Markdown LaTeX. Each item retains its Unicode source transcription, page, and confidence; `low` and `medium` items should be checked against the source page. Formula candidates that are incomplete or contain mixed prose are retained as plain-text source fragments instead of being sent to the math renderer.

### F1. equation-or-identity · PDF p.258 · `high`

$$
u_{tt} -c^{2}u_{xx} = 0.
$$

- **Source transcription:** `utt -c2uxx = 0.`
- **Context:** ut + uux + δ2uxxx = 0. Some Model Equations
- **Transcription note:** clean mathematical typography

### F2. mathematical-expression · PDF p.259 · `high`

$$
(\partial ^{2}/\partial t^{2}) -c^{2}(\partial ^{2}/\partial x^{2})
$$

- **Source transcription:** `(∂2/∂t2) -c2(∂2/∂x2)`
- **Context:** factor the wave operator (∂2/∂t2) -c2(∂2/∂x2) as a
- **Transcription note:** clean mathematical typography

### F3. transform · PDF p.259 · `high`

$$
((\partial /\partial t) -c(\partial /\partial x))((\partial /\partial t) + c(\partial /\partial x))
$$

- **Source transcription:** `((∂/∂t) -c(∂/∂x))((∂/∂t) + c(∂/∂x))`
- **Context:** To solve the Cauchy problem for this equation, we factor the wave operator (∂2/∂t2) -c2(∂2/∂x2) as a we transform to so-called characteristic coordinates ξ
- **Transcription note:** clean mathematical typography

### F4. mathematical-expression · PDF p.259 · `high`

$$
x + ct
$$

- **Source transcription:** `x + ct`
- **Context:** x + ct. The equation becomes
- **Transcription note:** clean mathematical typography

### F5. transform · PDF p.259 · `medium`

$$
x -ct, \eta
$$

- **Source transcription:** `x -ct, η`
- **Context:** we transform to so-called characteristic coordinates ξ x + ct. The equation becomes =
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F6. equation-or-identity · PDF p.259 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
\partial ^{2}u/\partial \xi \partial \eta =
```

- **Source transcription:** `∂2u/∂ξ∂η =`
- **Context:** ∂2u/∂ξ∂η = 0, which clearly has the general solu-
- **Transcription note:** expression appears truncated

### F7. equation-or-identity · PDF p.259 · `high`

$$
u_{t} + uu_{x} = 0.
$$

- **Source transcription:** `ut + uux = 0.`
- **Context:** the KdV equation? Then we obtain the inviscid Burgers equation (2) The term uux can be rewritten as (∂/∂x)(1
- **Transcription note:** clean mathematical typography

### F8. equation-or-identity · PDF p.259 · `high`

$$
u(\xi, \eta ) = F(\xi ) + G(\eta )
$$

- **Source transcription:** `u(ξ, η) = F(ξ) + G(η)`
- **Context:** = ∂2u/∂ξ∂η = 0, which clearly has the general solu- “laboratory coordinates” x, t, the general solution is u(x, t) = F(x -ct) + G(x + ct). If the initial shape
- **Transcription note:** clean mathematical typography

### F9. mathematical-expression · PDF p.259 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
u_{2}^{2})
```

- **Source transcription:** `2u2)`
- **Context:** (2) The term uux can be rewritten as (∂/∂x)(1 of t. The derivative of this function is equation (2) tells us is equal to
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F10. mathematical-expression · PDF p.259 · `high`

$$
u(x, t)_{-\infty} dx
$$

- **Source transcription:** `-∞u(x, t) dx`
- **Context:** (2) The term uux can be rewritten as (∂/∂x)(1 of t. The derivative of this function is equation (2) tells us is equal to
- **Transcription note:** clean mathematical typography

### F11. transform · PDF p.259 · `high`

$$
u(x, t) = F(x -ct) + G(x + ct)
$$

- **Source transcription:** `u(x, t) = F(x -ct) + G(x + ct)`
- **Context:** tion u(ξ, η) = F(ξ) + G(η). Transforming back to “laboratory coordinates” x, t, the general solution is of the wave is u(x, 0) = u0(x) and its initial velocity is ut(x, 0) = v(x, 0) = v0(x), then an easy algebraic
- **Transcription note:** clean mathematical typography

### F12. mathematical-expression · PDF p.259 · `high`

$$
u_{-\infty t} dx
$$

- **Source transcription:** `-∞ut dx`
- **Context:** (2) The term uux can be rewritten as (∂/∂x)(1 of t. The derivative of this function is equation (2) tells us is equal to
- **Transcription note:** clean mathematical typography

### F13. equation-or-identity · PDF p.259 · `high`

$$
u(x, 0) = u_{0}(x)
$$

- **Source transcription:** `u(x, 0) = u0(x)`
- **Context:** of the wave is u(x, 0) = u0(x) and its initial velocity
- **Transcription note:** clean mathematical typography

### F14. equation-or-identity · PDF p.259 · `high`

$$
u_{t}(x, 0) = v(x, 0) = v_{0}(x)
$$

- **Source transcription:** `ut(x, 0) = v(x, 0) = v0(x)`
- **Context:** u(x, t) = F(x -ct) + G(x + ct). If the initial shape of the wave is u(x, 0) = u0(x) and its initial velocity computation gives the following very explicit formula: u(x, t) =1
- **Transcription note:** clean mathematical typography

### F15. mathematical-expression · PDF p.259 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
\partial x (^{1}
```

- **Source transcription:** `∂x (1`
- **Context:** ∞ ∂ 2u2) dx, -
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F16. mathematical-expression · PDF p.259 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
u_{-\infty 2}^{2}) dx,
```

- **Source transcription:** `-∞2u2) dx,`
- **Context:** ∂ ∂x (1 which equals [-1 -∞. Therefore, if 1
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F17. equation-or-identity · PDF p.259 · `high`

$$
u(x, t) =\frac{1}{2}[u_{0}(x -ct) + u_{0}(x + ct)]_{x x - + ct ct} v_{0}(\xi ) d\xi,
$$

- **Source transcription:** `u(x, t) =12[u0(x -ct) + u0(x + ct)] xx-+ctctv0(ξ) dξ,`
- **Context:** is ut(x, 0) = v(x, 0) = v0(x), then an easy algebraic computation gives the following very explicit formula: known as “d’Alembert’s solution” of the Cauchy problem for the wave equation.
- **Transcription note:** clean mathematical typography

### F18. mathematical-expression · PDF p.259 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
[-^{1}
```

- **Source transcription:** `[-1`
- **Context:** - -∞ -∞. Therefore, if 1 2u(x, t)2]∞
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F19. mathematical-expression · PDF p.259 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
u(x, t)_{2}^{2}]^{\infty} 1
```

- **Source transcription:** `2u(x, t)2]∞ 1`
- **Context:** -∞ which equals [-1 2u(x, t)2 ∞
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F20. mathematical-expression · PDF p.259 · `high`

$$
u(x, t)_{-\infty} dx^{2} u(x, t)^{2}
$$

- **Source transcription:** `-∞u(x, t) dx2u(x, t)2`
- **Context:** -∞. Therefore, if 1 2u(x, t)2]∞ of the motion.” We say that the inviscid Burgers equation is a conservation law. (The argument we have just
- **Transcription note:** clean mathematical typography

### F21. equation-or-identity · PDF p.259 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
F(u) = -(^{1}
```

- **Source transcription:** `F(u) = -(1`
- **Context:** partial derivatives with respect to x. This is known as the general conservation law. For example, taking 2u2+δ2uxx) gives rise to the KdV equation.) The inviscid Burgers equation (and other conserva-
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F22. mathematical-expression · PDF p.259 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
u_{2}^{2}+\delta ^{2}u_{xx} )
```

- **Source transcription:** `2u2+δ2uxx)`
- **Context:** 2u2+δ2uxx) gives rise to the KdV equation.)
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F23. equation-or-identity · PDF p.259 · `high`

$$
u_{0}(x) = F(x) + G(x), u^{\\text{prime}}
$$

- **Source transcription:** `u0(x) = F(x) + G(x), u′`
- **Context:** and the other to the left, both with speed c. It is an easy exercise to derive d’Alembert’s solution using the 0(x) = F′(x) + G′(x), while v0(x) = ut(x, 0) = -cF′(x) +
- **Transcription note:** clean mathematical typography

### F24. equation-or-identity · PDF p.259 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
cGF^{′}(x)_{′}(x) +. G^{′}(x), while v_{0}(x) = u_{t}(x, 0) = -cF^{0 ′}(x)(x) = +
```

- **Source transcription:** `cGF′(x)′(x) +. G′(x), while v0(x) = ut(x, 0) = -cF0′(x)(x) = +`
- **Context:** easy exercise to derive d’Alembert’s solution using the following hint: since u0(x) = F(x) + G(x), u′ The next equation to think about is ut = -uxxx,
- **Transcription note:** expression appears truncated

### F25. equation-or-identity · PDF p.259 · `high`

$$
t(s_{0}) = 0,
$$

- **Source transcription:** `t(s0) = 0,`
- **Context:** lem is constant. Suppose that s0 is such that t(s0) = 0,
- **Transcription note:** clean mathematical typography

### F26. mathematical-expression · PDF p.259 · `high`

$$
x(s_{0})
$$

- **Source transcription:** `x(s0)`
- **Context:** and write x0 for x(s0). Then the constant value that
- **Transcription note:** clean mathematical typography

### F27. equation-or-identity · PDF p.259 · `high`

$$
u_{t} = -u_{xxx},
$$

- **Source transcription:** `ut = -uxxx,`
- **Context:** cG′(x). The next equation to think about is which we can obtain from the KdV equation if we drop the nonlinear term uux. This equation is not just linear
- **Transcription note:** clean mathematical typography

### F28. mathematical-expression · PDF p.259 · `high`

$$
u(x_{0}, 0)
$$

- **Source transcription:** `u(x0, 0)`
- **Context:** u(x0, 0), which we also write as u0(x0). The deriva-
- **Transcription note:** clean mathematical typography

### F29. mathematical-expression · PDF p.259 · `high`

$$
u_{0}(x_{0})
$$

- **Source transcription:** `u0(x0)`
- **Context:** u(x0, 0), which we also write as u0(x0). The deriva-
- **Transcription note:** clean mathematical typography

### F30. equation-or-identity · PDF p.259 · `high`

$$
(d/ds)u(x(s), t(s)) = u_{x}x^{\\text{prime}}+ u_{t}t^{\\text{prime}}
$$

- **Source transcription:** `(d/ds)u(x(s), t(s)) = uxx′+ utt′`
- **Context:** u(x0, 0), which we also write as u0(x0). The derivative of u along this so-called characteristic curve is solution to be constant along the curve, then we need this to be 0. Therefore, using the fact that ut = -uux,
- **Transcription note:** clean mathematical typography

### F31. mathematical-expression · PDF p.259 · `high`

$$
u(x -x_{0}, t -t_{0})
$$

- **Source transcription:** `u(x -x0, t -t0)`
- **Context:** is a solution, then so is u(x -x0, t -t0) for any con-
- **Transcription note:** clean mathematical typography

### F32. equation-or-identity · PDF p.259 · `high`

$$
u_{t} = -uu_{x},
$$

- **Source transcription:** `ut = -uux,`
- **Context:** this to be 0. Therefore, using the fact that ut = -uux,
- **Transcription note:** clean mathematical typography

### F33. mathematical-expression · PDF p.259 · `medium`

$$
(kx-\omega t)
$$

- **Source transcription:** `(kx-ωt)`
- **Context:** “plane-wave” solution of the form u(x, t) = ei(kx-ωt). If
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F34. equation-or-identity · PDF p.259 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
u(x, t) =
```

- **Source transcription:** `u(x, t) =`
- **Context:** “plane-wave” solution of the form u(x, t) = ei(kx-ωt). If
- **Transcription note:** expression appears truncated

### F35. equation-or-identity · PDF p.259 · `high`

$$
t= x^{\\text{prime}}(s)
$$

- **Source transcription:** `t= x′(s)`
- **Context:** this to be 0. Therefore, using the fact that ut = -uux, we find that t′(s)= -ut dx
- **Transcription note:** clean mathematical typography

### F36. equation-or-identity · PDF p.259 · `high`

$$
t_{\\text{prime}}(s)= -u^{t}
$$

- **Source transcription:** `t′(s)= -ut`
- **Context:** we find that dt= x′(s) dx = u(x(s), t(s)) = u0(x0),
- **Transcription note:** clean mathematical typography

### F37. equation-or-identity · PDF p.259 · `high`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
= u(x(s), t(s)) = u_{0}(x_{0}),
```

- **Source transcription:** `= u(x(s), t(s)) = u0(x0),`
- **Context:** t′(s)= -ut dx ux so the characteristic curve is a straight line of slope
- **Transcription note:** clean mathematical typography

### F38. definition · PDF p.259 · `high`

$$
-i\omega e^{i (kx - \omega t)} = ik^{3}e^{i (kx - \omega t)},
$$

- **Source transcription:** `-iωei(kx-ωt)= ik3ei(kx-ωt),`
- **Context:** “plane-wave” solution of the form u(x, t) = ei(kx-ωt). If we substitute this into (1), then we obtain the equation and therefore the simple algebraic equation ω+k3= 0. This is called the dispersion relation of (1): with the
- **Transcription note:** clean mathematical typography

### F39. equation-or-identity · PDF p.259 · `high`

$$
\omega +k^{3} = 0.
$$

- **Source transcription:** `ω+k3= 0.`
- **Context:** and therefore the simple algebraic equation ω+k3= 0.
- **Transcription note:** clean mathematical typography

### F40. equation-or-identity · PDF p.259 · `high`

$$
x = x_{0} + u_{0}(x_{0})t.
$$

- **Source transcription:** `x = x0 + u0(x0)t.`
- **Context:** so the characteristic curve is a straight line of slope u0(x0). In other words, u has the constant value Note the following geometric interpretation of this last result: to find the wave profile at time t (i.e., the
- **Transcription note:** clean mathematical typography

### F41. mathematical-expression · PDF p.259 · `medium`

$$
x \mapsto u(x, t)
$$

- **Source transcription:** `x ↦u(x, t)`
- **Context:** graph of the map x ↦u(x, t)), we translate each
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F42. mathematical-expression · PDF p.259 · `high`

$$
(x, u_{0}(x))
$$

- **Source transcription:** `(x, u0(x))`
- **Context:** point (x, u0(x)) of the initial profile to the right by the
- **Transcription note:** clean mathematical typography

### F43. mathematical-expression · PDF p.259 · `high`

$$
u_{0}(x)t
$$

- **Source transcription:** `u0(x)t`
- **Context:** amount u0(x)t. Suppose we look at a portion of the
- **Transcription note:** clean mathematical typography

### F44. mathematical-expression · PDF p.259 · `high`

$$
u_{0}(x)
$$

- **Source transcription:** `u0(x)`
- **Context:** greater speed (since u0(x) is larger), so that the nega-
- **Transcription note:** clean mathematical typography


## Theorems, propositions, and theory statements

### T1. Formula / identity · PDF p.258-260 · `medium`

If the initial shape of the wave is u(x, 0) = u 0 (x) and its initial velocity is u t (x, 0) = v(x, 0) = v 0 (x), then an easy algebraic computation gives the following very explicit formula: u(x, t) = 1 2 [u 0 (x - ct) + u 0 (x + ct)] x + ct + 1 v 0 (ξ) d ξ, 2 c x - ct known as “d’Alembert’s solution” of the Cauchy problem for the wave equation.

### T2. Theory statement · PDF p.258-260 · `high`

Therefore, if 1 2 u(x, t) 2] ∞ 2 u(x, t) 2 ∞ vanishes at infinity, then -∞ u(x, t) d x is a “constant of the motion.” We say that the inviscid Burgers equation is a conservation law.

### T3. Theory statement · PDF p.258-260 · `high`

This is known as the general conservation law.


## Mathematical concept inventory

- **dispersion relation — dispersion 关系** · PDF p.259
- **dispersive — dispersive** · PDF p.259
- **inviscid Burgers — inviscid Burgers** · PDF p.259
- **equation — 方程** · PDF p.259
- **conservation law — conservation law** · PDF p.259
- **general conservation law — 一般 conservation law** · PDF p.259
- **method of characteristics — characteristics的方法** · PDF p.259
- **characteristic curve — characteristic 曲线** · PDF p.259
- **shock for- — shock** · PDF p.260
- **mation — mation** · PDF p.260
- **steepening and breaking of the wave pro- — wave pro的steepening与breaking** · PDF p.260
- **file — file** · PDF p.260
- **the “breaking time — “breaking time** · PDF p.258

## Expanded source cross-references

### R1. Partial Differential Equations (I.3 §5.4)

- **Chinese title:** 偏微分方程
- **Graph node:** `section-article-i-3-some-fundamental-mathematical-definitions-5-4-partial-differential-equations-ae45c9a`
- **Occurrences:** 1
- **Evidence PDF pages:** 258
> to think briefly about three other evolution equations. The first is the classic wave equation [I.3 §5.4] u tt - c 2 u xx = 0.

### R2. The Fourier Transform (III.27)

- **Chinese title:** 傅里叶变换
- **Graph node:** `concept-fourier-transform`
- **Occurrences:** 1
- **Evidence PDF pages:** 259
> stants x 0 and t 0). Such equations can be solved using the fourier transform [III.27]. Let us try to find a “plane-wave” solution of the form u(x, t) = e i (kx - ωt). If


## Verification boundary

Definition sentences, theory statements, and concept markers come from the PDF text layer; formulae are transcribed from math-font and geometric information. Every item retains a PDF page and confidence flag. Complex matrices, fractions, radicals, scripts, and multiline expressions should still be checked against the source PDF.

<!-- MATH-CONTENT:END -->
