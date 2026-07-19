---
id: section-field-partial-differential-equations-2-1-first-order-scalar-equations-3c6b092
lang: en
name: First-Order Scalar Equations
name_other: 一阶标量方程
name_cn: 一阶标量方程
name_en: First-Order Scalar Equations
kind: section
kind_label: Source section
branch: dynamics-pde
branch_name: Differential Equations & Dynamics
summary: Within “Partial Differential Equations,” this section develops the topic's definitions, questions, examples, and
  conceptual relationships for “First-Order Scalar Equations.” It is indexed as part of Differential Equations & Dynamics
  and connected to the source hierarchy and every explicit cross-reference detected in the book.
summary_cn: 本节围绕“一阶标量方程”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“偏微分方程”以及微分方程与动力系统知识体系中的位置。
summary_en: Within “Partial Differential Equations,” this section develops the topic's definitions, questions, examples, and
  conceptual relationships for “First-Order Scalar Equations.” It is indexed as part of Differential Equations & Dynamics
  and connected to the source hierarchy and every explicit cross-reference detected in the book.
intuition: ''
objects:
- characteristic curves
- singularities of solutions to PDEs propagate along
- becomes singular
- characteristics
- by this point
- characteristic system
- Hamilton-Jacobi equation
- Burgers equation
- characteristic
- equation
- eikonal equation
- Hamiltonian system
- bicharacteristic curves
key_ideas: []
questions:
- Do solutions exist and are they unique?
- Is long-term behavior stable?
- When do singularities or chaos appear?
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
- characteristic curves
- singularities of solutions to PDEs propagate along
- becomes singular
- characteristics
- by this point
- characteristic system
- Hamilton-Jacobi equation
- Burgers equation
- characteristic
- equation
- eikonal equation
- Hamiltonian system
- bicharacteristic curves
source_synopsis_en: ''
outline: []
parent: section-field-partial-differential-equations-2-general-equations-59a8417
parent_article: field-partial-differential-equations
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: abb8e830fb352a0441706a807f9c3a982f048320dac395bdf58c5bcfe8b08ff2
source_character_count: 6907
content_path: en/dynamics-pde/section-field-partial-differential-equations-2-1-first-order-scalar-equations-3c6b092.md
relations:
- target: section-field-partial-differential-equations-2-general-equations-59a8417
  type: belongs_to
  label: belongs to
  note: First-Order Scalar Equations is a source-section node nested under General Equations.
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: concept-hamiltonians
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from First-Order Scalar Equations to Hamiltonians (III.35); 1 occurrence(s) are aggregated.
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

# First-Order Scalar Equations

> 中文：**一阶标量方程**

## Overview

Within “Partial Differential Equations,” this section develops the topic's definitions, questions, examples, and conceptual relationships for “First-Order Scalar Equations.” It is indexed as part of Differential Equations & Dynamics and connected to the source hierarchy and every explicit cross-reference detected in the book.

## Knowledge-map coordinates

- Type: **Source section**
- Branch: **Differential Equations & Dynamics**
- Source location: **IV.12 §2.1**
- Printed page: **462**
- PDF page: **485**
- Author: **Sergiu Klainerman**
- Parent article: **Partial Differential Equations** / 偏微分方程

## Guiding questions

- Do solutions exist and are they unique?
- Is long-term behavior stable?
- When do singularities or chaos appear?

## Direct connections

- **belongs to** → **General Equations**: First-Order Scalar Equations is a source-section node nested under General Equations.
- **book cross-reference** → **Hamiltonians**: The source explicitly points from First-Order Scalar Equations to Hamiltonians (1 aggregated occurrence).

## Provenance and scope

This is an original structural synopsis based on the source hierarchy, page coordinates, and explicit cross-references. It is not a reproduction or paragraph-by-paragraph translation of the book.

<!-- MATH-CONTENT:START -->

# First-Order Scalar Equations: complete mathematical theory card

> 中文: **First-Order Scalar Equations**

## Source and coverage

- **Source location:** IV.12 §2.1
- **Branch:** dynamics-pde
- **Definition statements:** 4
- **Theory statements:** 5
- **Formulae:** 40
- **Concept markers:** 14
- **Explicit references:** 1

## Rigorous definitions and definitional statements

### D1. characteristic curves

- **Chinese term:** characteristic 曲线
- **Evidence:** PDF p.485-487; confidence `medium`

Thus, in principle, if we know the solutions to (18), which are called characteristic curves for the equation (17), then we can find all solutions to (17).

### D2. Burgers equation

- **Chinese term:** Burgers 方程
- **Evidence:** PDF p.485-487; confidence `high`

As a special example of (19) consider the scalar equation in two space dimensions, ∂ t u + u∂ x u = 0, u(0, x) = u 0 (x), (21) which is called the Burgers equation.

### D3. Hamiltonian system

- **Chinese term:** Hamiltonian 系统
- **Evidence:** PDF p.485-487; confidence `medium`

The equations (25) are known as a Hamiltonian system of ODEs.

### D4. bicharacteristic curves

- **Chinese term:** bicharacteristic 曲线
- **Evidence:** PDF p.485-487; confidence `medium`

Briefly, we can construct a solution u to (24) based only on the knowledge of the solutions (x(t), p(t)) to (25), which are called the bicharacteristic curves of the nonlinear PDE.


## Formulae and mathematical expressions

Formulae are transcribed from the PDF math fonts, script positions, and layout into Markdown LaTeX. Each item retains its Unicode source transcription, page, and confidence; `low` and `medium` items should be checked against the source page. Formula candidates that are incomplete or contain mixed prose are retained as plain-text source fragments instead of being sent to the math renderer.

### F1. equation-or-identity · PDF p.485 · `high`

$$
a^{1}(x^{1}, x^{2})\partial _{1}u(x^{1}, x^{2})+a^{2}(x^{1}, x^{2})\partial =_{2}u(x f(x_{1}^{1}, x, x_{2}^{2})),
$$

- **Source transcription:** `a1(x1, x2)∂1u(x1, x2)+a2(x1, x2)∂=2u(x f(x11, x, x22)),`
- **Context:** tant fact consider the following equation in two space dimensions: (17) where a1, a2, f are given real functions in the variables
- **Transcription note:** clean mathematical typography

### F2. equation-or-identity · PDF p.485 · `high`

$$
x = (x^{1}, x^{2}) \in \mathbb{R}^{2}
$$

- **Source transcription:** `x = (x1, x2) ∈R2`
- **Context:** x = (x1, x2) ∈R2. We associate with (17) the first-order
- **Transcription note:** clean mathematical typography

### F3. equation-or-identity · PDF p.485 · `high`

$$
s (s) == a a_{2}^{1}(x(x_{1}^{1}(s), x(s), x_{2}^{2}(s)),(s)).
$$

- **Source transcription:** `s (s) == a a12(x(x11(s), x(s), x22(s)),(s)).`
- **Context:** dx1 ⎪⎪⎪⎬ ds To simplify matters, let us assume that f = 0.
- **Transcription note:** clean mathematical typography

### F4. equation-or-identity · PDF p.485 · `high`

$$
f = 0.
$$

- **Source transcription:** `f = 0.`
- **Context:** To simplify matters, let us assume that f = 0.
- **Transcription note:** clean mathematical typography

### F5. equation-or-identity · PDF p.485 · `high`

$$
x(s) = (x^{1}(s), x^{2}(s))
$$

- **Source transcription:** `x(s) = (x1(s), x2(s))`
- **Context:** ds To simplify matters, let us assume that f = 0. of (18), and let us consider how u(x1(s), x2(s)) varies as s varies. By the chain rule we know that
- **Transcription note:** clean mathematical typography

### F6. mathematical-expression · PDF p.485 · `high`

$$
u(x^{1}(s), x^{2}(s))
$$

- **Source transcription:** `u(x1(s), x2(s))`
- **Context:** of (18), and let us consider how u(x1(s), x2(s)) varies
- **Transcription note:** clean mathematical typography

### F7. mathematical-expression · PDF p.485 · `high`

$$
+ \partial _{2}udx^{2}
$$

- **Source transcription:** `+ ∂2udx2`
- **Context:** as s varies. By the chain rule we know that dx1 ds u = ∂1u d d
- **Transcription note:** clean mathematical typography

### F8. equation-or-identity · PDF p.485 · `high`

$$
s u = \partial _{1}u
$$

- **Source transcription:** `s u = ∂1u`
- **Context:** dx1 + ∂2udx2 d ds,
- **Transcription note:** clean mathematical typography

### F9. equation-or-identity · PDF p.485 · `high`

$$
u = u(x^{1}, x^{2})
$$

- **Source transcription:** `u = u(x1, x2)`
- **Context:** solution u = u(x1, x2) of (17) with f = 0 is con-
- **Transcription note:** clean mathematical typography

### F10. equation-or-identity · PDF p.485 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
x(s) =
```

- **Source transcription:** `x(s) =`
- **Context:** stant along any parametrized curve of the form x(s) =
- **Transcription note:** expression appears truncated

### F11. mathematical-expression · PDF p.485 · `high`

$$
(x^{1}(s), x^{2}(s))
$$

- **Source transcription:** `(x1(s), x2(s))`
- **Context:** solution u = u(x1, x2) of (17) with f = 0 is constant along any parametrized curve of the form x(s) = Thus, in principle, if we know the solutions to (18), which are called characteristic curves for the equation
- **Transcription note:** clean mathematical typography

### F12. equation-or-identity · PDF p.486 · `high`

$$
x(0) = x_{0}
$$

- **Source transcription:** `x(0) = x0`
- **Context:** (18) that satisfies the initial condition x(0) = x0. That
- **Transcription note:** clean mathematical typography

### F13. mathematical-expression · PDF p.486 · `high`

$$
x + su_{0}(x)
$$

- **Source transcription:** `x + su0(x)`
- **Context:** x + su0(x), whose slopes depend on u0(x). At a point
- **Transcription note:** clean mathematical typography

### F14. mathematical-expression · PDF p.486 · `high`

$$
u_{0}(x)
$$

- **Source transcription:** `u0(x)`
- **Context:** x + su0(x), whose slopes depend on u0(x). At a point
- **Transcription note:** clean mathematical typography

### F15. equation-or-identity · PDF p.486 · `high`

$$
x = (x^{1}, x^{2})
$$

- **Source transcription:** `x = (x1, x2)`
- **Context:** cients a1, a2, and f to depend not only on x = (x1, x2)
- **Transcription note:** clean mathematical typography

### F16. equation-or-identity · PDF p.486 · `high`

$$
a^{1}(x, u(x))\partial _{1}u(x)+a^{2}(x, u(x))\partial _{2}u(x) = f(x, u(x)).
$$

- **Source transcription:** `a1(x, u(x))∂1u(x)+a2(x, u(x))∂2u(x) = f(x, u(x)).`
- **Context:** but also on u: Remark. There is an important difference between the linear equation (17) and the quasilinear equation (19). The characteristics of the first depend only on the coef-
- **Transcription note:** clean mathematical typography

### F17. mathematical-expression · PDF p.486 · `high`

$$
a^{1}(x), a^{2}(x)
$$

- **Source transcription:** `a1(x), a2(x)`
- **Context:** ficients a1(x), a2(x), while the characteristics of the
- **Transcription note:** clean mathematical typography

### F18. equation-or-identity · PDF p.486 · `high`

$$
ds s (s)(s) = = a a^{1 2}(x(s), u(s, x(s))),(x(s), u(s, x(s))).
$$

- **Source transcription:** `ds s (s)(s) = = a a12(x(s), u(s, x(s))),(x(s), u(s, x(s))).`
- **Context:** dx1 ⎪⎪⎪⎬ For nonlinear equations, however, new singularities can form at large distance scales, whatever the smoothness
- **Transcription note:** clean mathematical typography

### F19. equation-or-identity · PDF p.486 · `high`

$$
\partial _{t}u + u\partial _{x}u = 0,
$$

- **Source transcription:** `∂tu + u∂xu = 0,`
- **Context:** equation in two space dimensions, The above procedure extends to fully nonlinear scau(0, x) = u0(x), (21)
- **Transcription note:** clean mathematical typography

### F20. equation-or-identity · PDF p.486 · `high`

$$
u(0, x) = u_{0}(x),
$$

- **Source transcription:** `u(0, x) = u0(x),`
- **Context:** The above procedure extends to fully nonlinear sca- ∂tu + u∂xu = 0, (21) lar equations in Rdsuch as the Hamilton-Jacobi equa-
- **Transcription note:** clean mathematical typography

### F21. definition · PDF p.486 · `high`

$$
a^{1}(x, u(x)) = 1 \text{and} a^{2}(x, u(x)) = u(x)
$$

- **Source transcription:** `a1(x, u(x)) = 1 and a2(x, u(x)) = u(x)`
- **Context:** which is called the Burgers equation. Here we have set tion choice of a1, a2, we can take x1(s) to be s in (20). Then, where u : R×Rn→R is the unknown function, Du is the
- **Transcription note:** clean mathematical typography

### F22. equation-or-identity · PDF p.486 · `high`

$$
\partial _{t}u + H(x, Du) = 0,
$$

- **Source transcription:** `∂tu + H(x, Du) = 0,`
- **Context:** (23) acteristic curves (or hypersurfaces). As in the case of u(0, x) = u0(x), (24)
- **Transcription note:** clean mathematical typography

### F23. mathematical-expression · PDF p.486 · `high`

$$
x^{1}(s)
$$

- **Source transcription:** `x1(s)`
- **Context:** choice of a1, a2, we can take x1(s) to be s in (20). Then,
- **Transcription note:** clean mathematical typography

### F24. mathematical-expression · PDF p.486 · `high`

$$
u :\mathbb{R}\times \mathbb{R}^{n} \to \mathbb{R}
$$

- **Source transcription:** `u : R×Rn→R`
- **Context:** where u : R×Rn→R is the unknown function, Du is the
- **Transcription note:** clean mathematical typography

### F25. mathematical-expression · PDF p.486 · `high`

$$
x^{2}(s)
$$

- **Source transcription:** `x2(s)`
- **Context:** renaming x2(s) as x(s), we derive the characteristic
- **Transcription note:** clean mathematical typography

### F26. mathematical-expression · PDF p.486 · `low`

$$
H :\mathbb{R}^{d} \times
$$

- **Source transcription:** `H : Rd×`
- **Context:** gradient of u, and the hamiltonian [III.35] H : Rd×
- **Transcription note:** expression appears truncated

### F27. mathematical-expression · PDF p.486 · `high`

$$
u_{0} :\mathbb{R}^{d} \to \mathbb{R}
$$

- **Source transcription:** `u0 : Rd→R`
- **Context:** Rd→R and the initial data u0 : Rd→R are given. For
- **Transcription note:** clean mathematical typography

### F28. mathematical-expression · PDF p.486 · `high`

$$
\mathbb{R}^{d} \to \mathbb{R}
$$

- **Source transcription:** `Rd→R`
- **Context:** Rd→R and the initial data u0 : Rd→R are given. For
- **Transcription note:** clean mathematical typography

### F29. equation-or-identity · PDF p.486 · `high`

$$
s (s) = u(s, x(s)).
$$

- **Source transcription:** `s (s) = u(s, x(s)).`
- **Context:** Rd→R and the initial data u0 : Rd→R are given. For dx (22) instance, the eikonal equation ∂tu = |Du| is a special
- **Transcription note:** clean mathematical typography

### F30. equation-or-identity · PDF p.486 · `high`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
\partial _{t}u = |
```

- **Source transcription:** `∂tu = |`
- **Context:** instance, the eikonal equation ∂tu = |Du| is a special
- **Transcription note:** clean mathematical typography

### F31. equation-or-identity · PDF p.486 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
(d/ds)u(s, x(s)) =
```

- **Source transcription:** `(d/ds)u(s, x(s)) =`
- **Context:** For any given solution u of (21) and any characteristic with (24) the ODE system principle, knowing the solutions to (22) should allow us to determine the solutions to (21). However, this argu-
- **Transcription note:** expression appears truncated

### F32. mathematical-expression · PDF p.486 · `medium`

$$
(s, x(s))
$$

- **Source transcription:** `(s, x(s))`
- **Context:** For any given solution u of (21) and any characteristic with (24) the ODE system principle, knowing the solutions to (22) should allow us to determine the solutions to (21). However, this argu-
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F33. equation-or-identity · PDF p.486 · `high`

$$
ddtt == -\partial p_{i}\partial H(x(t), p(t)),
$$

- **Source transcription:** `ddtt== -∂pi∂H(x(t), p(t)),`
- **Context:** ∂ ⎪⎪⎪⎬ dpi ∂xi H(x(t), p(t)),
- **Transcription note:** clean mathematical typography

### F34. mathematical-expression · PDF p.486 · `high`

$$
\partial x_{i} H(x(t), p(t)),
$$

- **Source transcription:** `∂xi H(x(t), p(t)),`
- **Context:** dt= -∂ dpi
- **Transcription note:** clean mathematical typography

### F35. equation-or-identity · PDF p.486 · `high`

$$
u(0, x) = u_{0}(x)
$$

- **Source transcription:** `u(0, x) = u0(x)`
- **Context:** satisfy u(0, x) = u0(x). Consider an associated char-
- **Transcription note:** clean mathematical typography

### F36. equation-or-identity · PDF p.486 · `high`

$$
x(0) = x_{0}.
$$

- **Source transcription:** `x(0) = x0.`
- **Context:** acteristic curve x(s) such that, initially, x(0) = x0.
- **Transcription note:** clean mathematical typography

### F37. equation-or-identity · PDF p.486 · `high`

$$
u(s, x(s)) = u_{0}(x_{0})
$$

- **Source transcription:** `u(s, x(s)) = u0(x0)`
- **Context:** u(s, x(s)) = u0(x0). Hence, going back to (22), we infer
- **Transcription note:** clean mathematical typography

### F38. equation-or-identity · PDF p.486 · `high`

$$
x/ds = u_{0}(x_{0})
$$

- **Source transcription:** `x/ds = u0(x0)`
- **Context:** u(s, x(s)) = u0(x0). Hence, going back to (22), we infer of the solutions (x(t), p(t)) to (25), which are called the bicharacteristic curves of the nonlinear PDE. Once thus deduce that
- **Transcription note:** clean mathematical typography

### F39. equation-or-identity · PDF p.486 · `high`

$$
x(s) = x_{0}+su_{0}(x_{0})
$$

- **Source transcription:** `x(s) = x0+su0(x0)`
- **Context:** u(s, x(s)) = u0(x0). Hence, going back to (22), we infer of the solutions (x(t), p(t)) to (25), which are called the bicharacteristic curves of the nonlinear PDE. Once thus deduce that
- **Transcription note:** clean mathematical typography

### F40. equation-or-identity · PDF p.486 · `high`

$$
u(s, x_{0} + su_{0}(x_{0})) = u_{0}(x_{0}),
$$

- **Source transcription:** `u(s, x0 + su0(x0)) = u0(x0),`
- **Context:** thus deduce that again, singularities can only propagate along bichar- (23) acteristic curves (or hypersurfaces). As in the case of
- **Transcription note:** clean mathematical typography


## Theorems, propositions, and theory statements

### T1. Theory statement · PDF p.485-487 · `medium`

Thus, in principle, if we know the solutions to (18), which are called characteristic curves for the equation (17), then we can find all solutions to (17).

### T2. Theory statement · PDF p.485-487 · `medium`

I say “in principle” because, in general, the nonlinear system (18) is not so easy to solve.

### T3. Theorem · PDF p.485-487 · `high`

Nevertheless, ODEs are simpler to deal with, and the fundamental theorem of ODEs, which we will discuss later in this section, allows us to solve (18) at least locally and for a small interval in s.

### T4. Theory statement · PDF p.485-487 · `medium`

We see here the simplest manifestation of an important principle, which we shall explain in more detail later: singularities of solutions to PDEs propagate along characteristics (or, more generally, hypersurfaces).

### T5. Theory statement · PDF p.485-487 · `medium`

Thus, in principle, knowing the solutions to (22) should allow us to determine the solutions to (21).


## Mathematical concept inventory

- **characteristic curves — characteristic 曲线** · PDF p.485
- **singularities of solutions to PDEs propagate along — 解 PDEs propagate along的奇点** · PDF p.486
- **becomes singular — becomes singular** · PDF p.486
- **characteristics — characteristics** · PDF p.486
- **by this point — this 点** · PDF p.486
- **characteristic system — characteristic 系统** · PDF p.486
- **Hamilton-Jacobi equa- — Hamilton-Jacobi equa** · PDF p.486
- **Burgers equation — Burgers 方程** · PDF p.486
- **tion — tion** · PDF p.486
- **characteristic — characteristic** · PDF p.486
- **equation — 方程** · PDF p.486
- **eikonal equation — eikonal 方程** · PDF p.486
- **Hamiltonian system — Hamiltonian 系统** · PDF p.486
- **bicharacteristic curves — bicharacteristic 曲线** · PDF p.486

## Expanded source cross-references

### R1. Hamiltonians (III.35)

- **Chinese title:** 哈密顿量
- **Graph node:** `concept-hamiltonians`
- **Occurrences:** 1
- **Evidence PDF pages:** 486
> where u : R × R n → R is the unknown function, D u is the gradient of u, and the hamiltonian [III.35] H : R d × R d → R and the initial data u 0 : R d → R are given. For


## Verification boundary

Definition sentences, theory statements, and concept markers come from the PDF text layer; formulae are transcribed from math-font and geometric information. Every item retains a PDF page and confidence flag. Complex matrices, fractions, radicals, scripts, and multiline expressions should still be checked against the source PDF.

<!-- MATH-CONTENT:END -->
