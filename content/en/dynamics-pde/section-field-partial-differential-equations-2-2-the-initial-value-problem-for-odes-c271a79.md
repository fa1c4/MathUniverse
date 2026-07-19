---
id: section-field-partial-differential-equations-2-2-the-initial-value-problem-for-odes-c271a79
lang: en
name: The Initial Value Problem for ODEs
name_other: 常微分方程的初值问题
name_cn: 常微分方程的初值问题
name_en: The Initial Value Problem for ODEs
kind: section
kind_label: Source section
branch: dynamics-pde
branch_name: Differential Equations & Dynamics
summary: Within “Partial Differential Equations,” this section develops the topic's definitions, questions, examples, and
  conceptual relationships for “The Initial Value Problem for ODEs.” It is indexed as part of Differential Equations & Dynamics
  and connected to the source hierarchy and every explicit cross-reference detected in the book.
summary_cn: 本节围绕“常微分方程的初值问题”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“偏微分方程”以及微分方程与动力系统知识体系中的位置。
summary_en: Within “Partial Differential Equations,” this section develops the topic's definitions, questions, examples, and
  conceptual relationships for “The Initial Value Problem for ODEs.” It is indexed as part of Differential Equations & Dynamics
  and connected to the source hierarchy and every explicit cross-reference detected in the book.
intuition: ''
objects:
- Cauchy-Kovalevskaya theorem
- characteristic
- noncharacteristic condition
- local Lipschitz condition
- Picard iteration method
- noncharacteristic
- blows up
key_ideas: []
questions:
- Do solutions exist and are they unique?
- Is long-term behavior stable?
- When do singularities or chaos appear?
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
- Cauchy-Kovalevskaya theorem
- characteristic
- noncharacteristic condition
- local Lipschitz condition
- Picard iteration method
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
content_path: en/dynamics-pde/section-field-partial-differential-equations-2-2-the-initial-value-problem-for-odes-c271a79.md
relations:
- target: section-field-partial-differential-equations-2-general-equations-59a8417
  type: belongs_to
  label: belongs to
  note: The Initial Value Problem for ODEs is a source-section node nested under General Equations.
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

# The Initial Value Problem for ODEs

> 中文：**常微分方程的初值问题**

## Overview

Within “Partial Differential Equations,” this section develops the topic's definitions, questions, examples, and conceptual relationships for “The Initial Value Problem for ODEs.” It is indexed as part of Differential Equations & Dynamics and connected to the source hierarchy and every explicit cross-reference detected in the book.

## Knowledge-map coordinates

- Type: **Source section**
- Branch: **Differential Equations & Dynamics**
- Source location: **IV.12 §2.2**
- Printed page: **464**
- PDF page: **487**
- Author: **Sergiu Klainerman**
- Parent article: **Partial Differential Equations** / 偏微分方程

## Guiding questions

- Do solutions exist and are they unique?
- Is long-term behavior stable?
- When do singularities or chaos appear?

## Direct connections

- **belongs to** → **General Equations**: The Initial Value Problem for ODEs is a source-section node nested under General Equations.

## Provenance and scope

This is an original structural synopsis based on the source hierarchy, page coordinates, and explicit cross-references. It is not a reproduction or paragraph-by-paragraph translation of the book.

<!-- MATH-CONTENT:START -->

# The Initial Value Problem for ODEs: complete mathematical theory card

> 中文: **The Initial Value Problem for ODEs**

## Source and coverage

- **Source location:** IV.12 §2.2
- **Branch:** dynamics-pde
- **Definition statements:** 1
- **Theory statements:** 10
- **Formulae:** 34
- **Concept markers:** 10
- **Explicit references:** 0

## Rigorous definitions and definitional statements

### D1. characteristic

- **Chinese term:** characteristic
- **Evidence:** PDF p.487-488; confidence `medium`

Otherwise, we say that the IVP (28) is characteristic.


## Formulae and mathematical expressions

Formulae are transcribed from the PDF math fonts, script positions, and layout into Markdown LaTeX. Each item retains its Unicode source transcription, page, and confidence; `low` and `medium` items should be checked against the source page. Formula candidates that are incomplete or contain mixed prose are retained as plain-text source fragments instead of being sent to the math renderer.

### F1. equation-or-identity · PDF p.487 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
f (x, u) =
```

- **Source transcription:** `f (x, u) =`
- **Context:** lytic, as is certainly the case for our function f (x, u) =
- **Transcription note:** expression appears truncated

### F2. mathematical-expression · PDF p.487 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
u^{3} -u + 1 +
```

- **Source transcription:** `u3-u + 1 +`
- **Context:** u3-u + 1 + sin x, then there will be some neighbor-
- **Transcription note:** expression appears truncated

### F3. equation-or-identity · PDF p.487 · `high`

$$
u(x_{0}) = u_{0}.
$$

- **Source transcription:** `u(x0) = u0.`
- **Context:** a more general equation of the form a(x, u(x))∂xu = f (x, u(x)), (28) Indeed, the recursive argument outlined above breaks
- **Transcription note:** clean mathematical typography

### F4. equation-or-identity · PDF p.487 · `high`

$$
a(x, u(x))\partial _{x}u = f (x, u(x)),
$$

- **Source transcription:** `a(x, u(x))∂xu = f (x, u(x)),`
- **Context:** The same result does not always hold if we consider a more general equation of the form u(x0) = u0. (28)
- **Transcription note:** clean mathematical typography

### F5. equation-or-identity · PDF p.487 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
(x -x_{0})\partial _{x}u =
```

- **Source transcription:** `(x -x0)∂xu =`
- **Context:** down in the case of the scalar equation (x -x0)∂xu =
- **Transcription note:** expression appears truncated

### F6. equation-or-identity · PDF p.487 · `high`

$$
\partial _{x}u(x) = f(x, u(x))
$$

- **Source transcription:** `∂xu(x) = f(x, u(x))`
- **Context:** parison, the IVP for ODEs. Let us start with a first-order ODE (26) subject to the initial condition
- **Transcription note:** clean mathematical typography

### F7. mathematical-expression · PDF p.487 · `high`

$$
\partial _{x}u(x_{0})
$$

- **Source transcription:** `∂xu(x0)`
- **Context:** determine ∂xu(x0) from the initial condition u(x0) =
- **Transcription note:** clean mathematical typography

### F8. equation-or-identity · PDF p.487 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
u(x_{0}) =
```

- **Source transcription:** `u(x0) =`
- **Context:** determine ∂xu(x0) from the initial condition u(x0) =
- **Transcription note:** expression appears truncated

### F9. equation-or-identity · PDF p.487 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
u_{0})\partial _{x}u = f(x, u)
```

- **Source transcription:** `u0)∂xu = f(x, u)`
- **Context:** u0)∂xu = f(x, u). An obvious condition that allows us
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F10. mathematical-expression · PDF p.487 · `high`

$$
a(x_{0}, u_{0}) \ne
$$

- **Source transcription:** `a(x0, u0) ≠`
- **Context:** insist that a(x0, u0) ≠0. Otherwise, we say that the IVP
- **Transcription note:** clean mathematical typography

### F11. equation-or-identity · PDF p.487 · `high`

$$
f(x, u) = u^{3}-u+1+\sin x
$$

- **Source transcription:** `f(x, u) = u3-u+1+sin x`
- **Context:** Let us also assume for simplicity that (26) is a scalar equation and that f is a well-behaved function of x and data u0 we can determine ∂xu(x0) by substituting x0 into (26). If we now differentiate the equation (26) with
- **Transcription note:** clean mathematical typography

### F12. matrix · PDF p.487 · `high`

$$
u(x_{0}) = u_{0},
$$

- **Source transcription:** `u(x0) = u0,`
- **Context:** system, A(x, u(x))∂xu = F(x, u(x)), A = A(x, u) is an N × N matrix, and the noncharacteristic condition becomes
- **Transcription note:** clean mathematical typography

### F13. definition · PDF p.487 · `high`

$$
u(x)_{x} = \partial _{x}f(x, u(x)) + \partial _{u}f(x, u(x))\partial _{x}u(x),
$$

- **Source transcription:** `xu(x) = ∂xf(x, u(x)) + ∂uf(x, u(x))∂xu(x),`
- **Context:** equation ∂2 which for the example just defined works out to be cos x + 3u2(x)∂xu(x) -∂xu(x). Hence,
- **Transcription note:** clean mathematical typography

### F14. matrix · PDF p.487 · `high`

$$
A = A(x, u)
$$

- **Source transcription:** `A = A(x, u)`
- **Context:** A = A(x, u) is an N × N matrix, and the noncharacter-
- **Transcription note:** clean mathematical typography

### F15. definition · PDF p.487 · `high`

$$
x +_{x} 3u(xu^{2}(x)\partial _{0}) = \partial ^{x}u(x)_{x}f(x -_{0}, u\partial _{0}^{x}u(x)) + \partial _{u}. Hence,f(x_{0}, u_{0})\partial _{x}u_{0},
$$

- **Source transcription:** `x +x 3u(xu2(x)∂0) = ∂xu(x)xf(x -0, u∂x0u(x)) + ∂u. Hence,f(x0, u0)∂xu0,`
- **Context:** xu(x) = ∂xf(x, u(x)) + ∂uf(x, u(x))∂xu(x), which for the example just defined works out to be and since ∂xu(x0) has already been determined we find that ∂2
- **Transcription note:** clean mathematical typography

### F16. matrix · PDF p.487 · `high`

$$
A(x_{0}, u_{0}) \ne 0.
$$

- **Source transcription:** `A(x0, u0) ≠0.`
- **Context:** A = A(x, u) is an N × N matrix, and the noncharacteristic condition becomes (29) It turns out, and this is extremely important in the
- **Transcription note:** clean mathematical typography

### F17. mathematical-expression · PDF p.487 · `high`

$$
u(x_{x 0})
$$

- **Source transcription:** `xu(x0)`
- **Context:** xu(x0) can also be explicitly calculated
- **Transcription note:** clean mathematical typography

### F18. mathematical-expression · PDF p.487 · `high`

$$
k!\partial ^{k}
$$

- **Source transcription:** `k!∂k`
- **Context:** determine u(x) with the help of the Taylor series \sum xu(x0)(x -x0)k u(x) =
- **Transcription note:** clean mathematical typography

### F19. mathematical-expression · PDF p.487 · `high`

$$
u(x_{x 0})(x -x_{0})^{k}
$$

- **Source transcription:** `xu(x0)(x -x0)k`
- **Context:** \sum k!∂k u(x) = k⩾0
- **Transcription note:** clean mathematical typography

### F20. inequality · PDF p.487 · `high`

$$
u(x) == u(x_{0}^{k \ge 0}) + \partial _{x}u(x_{0})(x_{x} -(xx_{0 0})(x) -x_{0})_{2} + \cdot \cdot \cdot.
$$

- **Source transcription:** `u(x) == u(xk⩾00) + ∂xu(x0)(xx -(xx00)(x) -x0)2 + · · ·.`
- **Context:** k!∂k xu(x0)(x -x0)k 2!∂2 IV.
- **Transcription note:** clean mathematical typography

### F21. matrix · PDF p.487 · `high`

$$
A(x_{0}, u_{0})
$$

- **Source transcription:** `A(x0, u0)`
- **Context:** matrix A(x0, u0) is invertible and if A and F are con-
- **Transcription note:** clean mathematical typography

### F22. mathematical-expression · PDF p.488 · `high`

$$
H \subset \mathbb{R}^{d},
$$

- **Source transcription:** `H ⊂Rd,`
- **Context:** analogue is to specify them on hypersurfaces H ⊂Rd,
- **Transcription note:** clean mathematical typography

### F23. mathematical-expression · PDF p.488 · `medium`

$$
(d -1)
$$

- **Source transcription:** `(d -1)`
- **Context:** that is, (d -1)-dimensional subsets (or, to be more pre-
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F24. mathematical-expression · PDF p.488 · `high`

$$
u_{(n)} (x)
$$

- **Source transcription:** `u(n)(x)`
- **Context:** approximate solutions u(n)(x) that converge to the
- **Transcription note:** clean mathematical typography

### F25. definition · PDF p.488 · `high`

$$
u_{( 0 )} (x) = u_{0}
$$

- **Source transcription:** `u(0)(x) = u0`
- **Context:** setting u(0)(x) = u0 and then defines, recursively,
- **Transcription note:** clean mathematical typography

### F26. definition · PDF p.488 · `high`

$$
\partial _{t}u.
$$

- **Source transcription:** `∂tu.`
- **Context:** hyperplane t = 0 we need to specify initial data for u setting u(0)(x) = u0 and then defines, recursively, ∂xu(n)(x) = F(x, u(n-1)(x)), u(n-1)(x0) = u0.
- **Transcription note:** clean mathematical typography

### F27. equation-or-identity · PDF p.488 · `high`

$$
u_{(n - 1 )} (x_{0}) = u_{0}.
$$

- **Source transcription:** `u(n-1)(x0) = u0.`
- **Context:** and ∂tu. ∂xu(n)(x) = F(x, u(n-1)(x)), If we wish to use initial data of this kind to start Observe that at every stage all we need to solve is a very
- **Transcription note:** clean mathematical typography

### F28. definition · PDF p.488 · `high`

$$
\partial _{x}u_{(n)} (x) = F(x, u_{(n - 1 )} (x)),
$$

- **Source transcription:** `∂xu(n)(x) = F(x, u(n-1)(x)),`
- **Context:** setting u(0)(x) = u0 and then defines, recursively, and ∂tu. u(n-1)(x0) = u0. If we wish to use initial data of this kind to start
- **Transcription note:** clean mathematical typography

### F29. equation-or-identity · PDF p.488 · `high`

$$
\partial _{x}u = u^{2}
$$

- **Source transcription:** `∂xu = u2`
- **Context:** consider the nonlinear equation ∂xu = u2with ini-
- **Transcription note:** clean mathematical typography

### F30. equation-or-identity · PDF p.488 · `high`

$$
u = u_{0}
$$

- **Source transcription:** `u = u0`
- **Context:** tial data u = u0 at x = 0, for which the solution
- **Transcription note:** clean mathematical typography

### F31. equation-or-identity · PDF p.488 · `high`

$$
u = u_{0}/(1 -xu_{0})
$$

- **Source transcription:** `u = u0/(1 -xu0)`
- **Context:** u = u0/(1 -xu0) becomes infinite in finite time: in
- **Transcription note:** clean mathematical typography

### F32. equation-or-identity · PDF p.488 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
k -1 =
```

- **Source transcription:** `k -1 =`
- **Context:** Γ, and since k -1 = 0 we must specify the restriction
- **Transcription note:** expression appears truncated

### F33. mathematical-expression · PDF p.488 · `high`

$$
Γ \subset \mathbb{R}^{2}
$$

- **Source transcription:** `Γ ⊂R2`
- **Context:** of u to Γ ⊂R2but we do not have to worry about any
- **Transcription note:** clean mathematical typography

### F34. mathematical-expression · PDF p.488 · `high`

$$
a^{1}(x, u(x))\partial _{1}u(x) + a^{2}(x, u(x))\partial _{2}u(x)
$$

- **Source transcription:** `a1(x, u(x))∂1u(x) + a2(x, u(x))∂2u(x)`
- **Context:** similar situation were to hold for general PDEs. derivatives. Thus, we are trying to solve the system 2.3 The Initial Value Problem for PDEs
- **Transcription note:** clean mathematical typography


## Theorems, propositions, and theory statements

### T1. Theory statement · PDF p.487-488 · `medium`

Therefore, one can in principle determine u(x) with the help of the Taylor series ∑ k! ∂ k x u(x 0)(x - x 0) k u(x) = k ⩾ 0 = u(x 0) + ∂ x u(x 0)(x - x 0) + 1 x (x 0)(x - x 0) 2 + · · ·.

### T2. Theory statement · PDF p.487-488 · `medium`

Branches of Mathematics We say “in principle” because there is no guarantee that the series converges.

### T3. Theorem · PDF p.487-488 · `high`

There is, however, a very important theorem, called the Cauchy-Kovalevskaya theorem, which asserts that if the function f is real analytic, as is certainly the case for our function f (x, u) = u 3 - u + 1 + sin x, then there will be some neighborhood J of x 0 where the Taylor series converges to a real-analytic solution u of the equation.

### T4. Theorem · PDF p.487-488 · `high`

If both a and f are also real analytic, the Cauchy-Kovalevskaya theorem applies again and we obtain a unique, real-analytic solution of (28) in a small neighborhood of x 0.

### T5. Theorem · PDF p.487-488 · `high`

Theorem (the fundamental theorem of ODEs).

### T6. Theorem · PDF p.487-488 · `high`

The proof of the theorem is based on the Picard iteration method.

### T7. Formula / identity · PDF p.487-488 · `medium`

Without loss of generality we can assume A to be the identity matrix.

### T8. Theorem · PDF p.487-488 · `high`

In general, the local existence theorem is sharp, in the sense that its conditions cannot be relaxed.

### T9. Theorem · PDF p.487-488 · `high`

In view of the fundamental theorem and the example mentioned above, one can define the main goals of the mathematical theory of ODEs as follows.

### T10. Theorem · PDF p.487-488 · `high`

Though it is impossible to develop a general theory that achieves both goals (in practice one is forced to restrict oneself to special classes of equations motivated by applications), the general local existence and uniqueness theorem mentioned above provides a powerful unifying theme.


## Mathematical concept inventory

- **Cauchy-Kovalevskaya theo- — Cauchy-Kovalevskaya theo** · PDF p.487
- **rem — rem** · PDF p.487
- **characteristic — characteristic** · PDF p.487
- **noncharacter- — noncharacter** · PDF p.487
- **istic condition — istic condition** · PDF p.487
- **local Lipschitz condition — 局部 Lipschitz condition** · PDF p.487
- **Picard iter- — Picard iter** · PDF p.488
- **ation method — ation 方法** · PDF p.488
- **noncharacteristic — noncharacteristic** · PDF p.488
- **blows up — blows up** · PDF p.488

## Expanded source cross-references

No explicit bracketed cross-reference was detected in this source interval.

## Verification boundary

Definition sentences, theory statements, and concept markers come from the PDF text layer; formulae are transcribed from math-font and geometric information. Every item retains a PDF page and confidence flag. Complex matrices, fractions, radicals, scripts, and multiline expressions should still be checked against the source PDF.

<!-- MATH-CONTENT:END -->
