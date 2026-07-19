---
id: section-field-partial-differential-equations-3-2-explicit-representations-and-fundamental-solutio-78c277a
lang: en
name: Explicit Representations and Fundamental Solutions
name_other: 显式表示与基本解
name_cn: 显式表示与基本解
name_en: Explicit Representations and Fundamental Solutions
kind: section
kind_label: Source section
branch: dynamics-pde
branch_name: Differential Equations & Dynamics
summary: Within “Partial Differential Equations,” this section develops the topic's definitions, questions, examples, and
  conceptual relationships for “Explicit Representations and Fundamental Solutions.” It is indexed as part of Differential
  Equations & Dynamics and connected to the source hierarchy and every explicit cross-reference detected in the book.
summary_cn: 本节围绕“显式表示与基本解”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“偏微分方程”以及微分方程与动力系统知识体系中的位置。
summary_en: Within “Partial Differential Equations,” this section develops the topic's definitions, questions, examples, and
  conceptual relationships for “Explicit Representations and Fundamental Solutions.” It is indexed as part of Differential
  Equations & Dynamics and connected to the source hierarchy and every explicit cross-reference detected in the book.
intuition: ''
objects:
- Kirchhoff
- formula
- parametrices
- certain function E d , which
key_ideas: []
questions:
- Do solutions exist and are they unique?
- Is long-term behavior stable?
- When do singularities or chaos appear?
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
- formula
- parametrices
- certain function E d , which
source_synopsis_en: ''
outline: []
parent: section-field-partial-differential-equations-3-general-ideas-cfb2146
parent_article: field-partial-differential-equations
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: 3745e4c63b9178c89ae6f15a2dfc86bff2ad9301557e9b9bda090c42cdc55701
source_character_count: 3910
content_path: en/dynamics-pde/section-field-partial-differential-equations-3-2-explicit-representations-and-fundamental-solutio-78c277a.md
relations:
- target: section-field-partial-differential-equations-3-general-ideas-cfb2146
  type: belongs_to
  label: belongs to
  note: Explicit Representations and Fundamental Solutions is a source-section node nested under General Ideas.
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: concept-distributions
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Explicit Representations and Fundamental Solutions to Distributions (III.18); 1
    occurrence(s) are aggregated.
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
  label: book cross-reference
  note: The source explicitly points from Explicit Representations and Fundamental Solutions to The Fourier Transform (III.27);
    1 occurrence(s) are aggregated.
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

# Explicit Representations and Fundamental Solutions

> 中文：**显式表示与基本解**

## Overview

Within “Partial Differential Equations,” this section develops the topic's definitions, questions, examples, and conceptual relationships for “Explicit Representations and Fundamental Solutions.” It is indexed as part of Differential Equations & Dynamics and connected to the source hierarchy and every explicit cross-reference detected in the book.

## Knowledge-map coordinates

- Type: **Source section**
- Branch: **Differential Equations & Dynamics**
- Source location: **IV.12 §3.2**
- Printed page: **473**
- PDF page: **496**
- Author: **Sergiu Klainerman**
- Parent article: **Partial Differential Equations** / 偏微分方程

## Guiding questions

- Do solutions exist and are they unique?
- Is long-term behavior stable?
- When do singularities or chaos appear?

## Direct connections

- **belongs to** → **General Ideas**: Explicit Representations and Fundamental Solutions is a source-section node nested under General Ideas.
- **book cross-reference** → **Distributions**: The source explicitly points from Explicit Representations and Fundamental Solutions to Distributions (1 aggregated occurrence).
- **book cross-reference** → **Fourier Transform**: The source explicitly points from Explicit Representations and Fundamental Solutions to Fourier Transform (1 aggregated occurrence).

## Provenance and scope

This is an original structural synopsis based on the source hierarchy, page coordinates, and explicit cross-references. It is not a reproduction or paragraph-by-paragraph translation of the book.

<!-- MATH-CONTENT:START -->

# Explicit Representations and Fundamental Solutions: complete mathematical theory card

> 中文: **Explicit Representations and Fundamental Solutions**

## Source and coverage

- **Source location:** IV.12 §3.2
- **Branch:** dynamics-pde
- **Definition statements:** 2
- **Theory statements:** 10
- **Formulae:** 25
- **Concept markers:** 4
- **Explicit references:** 2

## Rigorous definitions and definitional statements

### D1. certain function E d, which

- **Chinese term:** certain 函数 E D，which
- **Evidence:** PDF p.496-497; confidence `high`

For example, the solution to the IVP for the heat equation in R 1 + d, that is, the problem of finding a function u that + satisfies - ∂ t u + Δ u = 0, u(0, x) = u 0 (x), for t ⩾ 0, is given by R d E d (t, x - y)u 0 (y) d y u(t, x) = for a certain function E d, which is called the fundamental solution of the heat operator - ∂ t + Δ.

### D2. formula

- **Chinese term:** 公式
- **Evidence:** PDF p.496-497; confidence `medium`

(48) In the language of distribution theory [III.18], formula (48) means that E d, as a distribution, satisfies the equation (- ∂ t + Δ)E d = δ 0, where δ 0 is the Dirac distribution in R 1 + d supported at the origin.


## Formulae and mathematical expressions

Formulae are transcribed from the PDF math fonts, script positions, and layout into Markdown LaTeX. Each item retains its Unicode source transcription, page, and confidence; `low` and `medium` items should be checked against the source page. Formula candidates that are incomplete or contain mixed prose are retained as plain-text source fragments instead of being sent to the math renderer.

### F1. equation-or-identity · PDF p.496 · `high`

$$
u(0, x) = u_{0}(x),
$$

- **Source transcription:** `u(0, x) = u0(x),`
- **Context:** + -∂tu + Δu = 0, Rd Ed(t, x -y)u0(y) dy u(t, x) =
- **Transcription note:** clean mathematical typography

### F2. equation-or-identity · PDF p.496 · `high`

$$
-\partial _{t}u + \Delta u = 0,
$$

- **Source transcription:** `-∂tu + Δu = 0,`
- **Context:**, that is, the problem of finding a function u that + u(0, x) = u0(x), Rd Ed(t, x -y)u0(y) dy
- **Transcription note:** clean mathematical typography

### F3. mathematical-expression · PDF p.496 · `high`

$$
E_{\mathbb{R} d d}(t, x -y)u_{0}(y) dy
$$

- **Source transcription:** `Rd Ed(t, x -y)u0(y) dy`
- **Context:** -∂tu + Δu = 0, u(0, x) = u0(x), u(t, x) = 0(Rd+1), we
- **Transcription note:** clean mathematical typography

### F4. equation-or-identity · PDF p.496 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
u(t, x) =
```

- **Source transcription:** `u(t, x) =`
- **Context:** u(0, x) = u0(x), Rd Ed(t, x -y)u0(y) dy 0(Rd+1), we (48)
- **Transcription note:** expression appears truncated

### F5. mathematical-expression · PDF p.496 · `high`

$$
(_{0}\mathbb{R}^{d + 1} )
$$

- **Source transcription:** `0(Rd+1)`
- **Context:** Rd Ed(t, x -y)u0(y) dy u(t, x) = (48) 0(Rd+1). A similar notion of
- **Transcription note:** clean mathematical typography

### F6. mathematical-expression · PDF p.496 · `high`

$$
e^{+\infty - i x\xi} u(t, x) dx.
$$

- **Source transcription:** `+∞e-ixξu(t, x) dx.`
- **Context:** (48) 0(Rd+1). A similar notion of u(t, ξ)^ = -∞
- **Transcription note:** clean mathematical typography

### F7. equation-or-identity · PDF p.496 · `high`

$$
u(t, \xi )^ =_{-\infty}
$$

- **Source transcription:** `u(t, ξ)^ =-∞`
- **Context:** +∞ e-ixξu(t, x) dx. ∂t ^u(t, ξ) = -ξ2u(t, ξ),^ u(^0, ξ) = ^u0(ξ).
- **Transcription note:** clean mathematical typography

### F8. equation-or-identity · PDF p.496 · `high`

$$
\partial _{t} ^u(t, \xi ) = -\xi ^{2}u(t, \xi ),
$$

- **Source transcription:** `∂t ^u(t, ξ) = -ξ2u(t, ξ),`
- **Context:** u(t, ξ)^ = -∞ u(^0, ξ) = ^u0(ξ).
- **Transcription note:** clean mathematical typography

### F9. equation-or-identity · PDF p.496 · `high`

$$
u(^0, \xi ) = ^u_{0}(\xi ).
$$

- **Source transcription:** `u(^0, ξ) = ^u0(ξ).`
- **Context:** -∞ ∂t ^u(t, ξ) = -ξ2u(t, ξ),^
- **Transcription note:** clean mathematical typography

### F10. transform · PDF p.497 · `medium`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
u(t, x):
```

- **Source transcription:** `u(t, x):`
- **Context:** the help of the inverse Fourier transform, we derive a +∞ eixξe-t|ξ|2u^0(ξ) dξ.
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F11. transform · PDF p.497 · `high`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
e^{+\infty i x\xi} e^{- t | \xi | 2} u^_{0}(\xi ) d\xi.
```

- **Source transcription:** `+∞eixξe-t|ξ|2u^0(ξ) dξ.`
- **Context:** the help of the inverse Fourier transform, we derive a formula for u(t, x): u(t, x) = (2π)-1 -∞
- **Transcription note:** clean mathematical typography

### F12. equation-or-identity · PDF p.497 · `high`

$$
u(t, x) = (2\pi )^{- 1}
$$

- **Source transcription:** `u(t, x) = (2π)-1`
- **Context:** +∞ eixξe-t|ξ|2u^0(ξ) dξ. -∞ Similar formulas can be derived for our other basic evo-
- **Transcription note:** clean mathematical typography

### F13. mathematical-expression · PDF p.497 · `high`

$$
-\partial ^{2}
$$

- **Source transcription:** `-∂2`
- **Context:** Similar formulas can be derived for our other basic evolution equations. For example, in the case of the wave that R3 eixξ cos(t|ξ|)u^0(ξ) dξ.
- **Transcription note:** clean mathematical typography

### F14. equation-or-identity · PDF p.497 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
u_{t} + \Delta u =
```

- **Source transcription:** `tu + Δu =`
- **Context:** tu + Δu = 0 in three dimensions, subject
- **Transcription note:** expression appears truncated

### F15. equation-or-identity · PDF p.497 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
u(0, x) = u_{0}, \partial _{t}u(0, x) =
```

- **Source transcription:** `u(0, x) = u0, ∂tu(0, x) =`
- **Context:** Similar formulas can be derived for our other basic evolution equations. For example, in the case of the wave that R3 eixξ cos(t|ξ|)u^0(ξ) dξ.
- **Transcription note:** expression appears truncated

### F16. mathematical-expression · PDF p.497 · `high`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
e_{\mathbb{R} 3}^{i x\xi} \cos(t|\xi |)u^_{0}(\xi ) d\xi.
```

- **Source transcription:** `R3 eixξ cos(t|ξ|)u^0(ξ) dξ.`
- **Context:** to the initial data u(0, x) = u0, ∂tu(0, x) = 0, we find that u(t, x) = (2π)-3 (49)
- **Transcription note:** clean mathematical typography

### F17. equation-or-identity · PDF p.497 · `high`

$$
u(t, x) = (2\pi )^{- 3}
$$

- **Source transcription:** `u(t, x) = (2π)-3`
- **Context:** that R3 eixξ cos(t|ξ|)u^0(ξ) dξ. (49) After some work, one can reexpress formula (49) in the
- **Transcription note:** clean mathematical typography

### F18. mathematical-expression · PDF p.497 · `high`

$$
(4\pi t)^{- 1}
$$

- **Source transcription:** `(4πt)-1`
- **Context:** After some work, one can reexpress formula (49) in the form u0(y) da(y),
- **Transcription note:** clean mathematical typography

### F19. mathematical-expression · PDF p.497 · `high`

$$
u_{0}(y) da(y)
$$

- **Source transcription:** `u0(y) da(y)`
- **Context:** form (4πt)-1, (50)
- **Transcription note:** clean mathematical typography

### F20. equation-or-identity · PDF p.497 · `high`

$$
u(t, x) = \partial _{t}
$$

- **Source transcription:** `u(t, x) = ∂t`
- **Context:**, (50) |x-y|=t where da is the area element of the sphere |x-y| = t of
- **Transcription note:** clean mathematical typography

### F21. equation-or-identity · PDF p.497 · `high`

$$
|x-y|=t
$$

- **Source transcription:** `|x-y|=t`
- **Context:** (50) u(t, x) = ∂t where da is the area element of the sphere |x-y| = t of radius t centered at x. This is the well-known Kirchhoff
- **Transcription note:** clean mathematical typography

### F22. inequality · PDF p.497 · `high`

$$
|_{\mathbb{R} 3}u(t, x)|^{2} dx \le C∥u_{0}∥^{2}
$$

- **Source transcription:** `R3 |u(t, x)|2 dx ⩽C∥u0∥2`
- **Context:** Plancherel identity it is very easy to deduce from (49) the L2bound L2(R3), while the possibility of obtaining such a bound from
- **Transcription note:** clean mathematical typography

### F23. mathematical-expression · PDF p.497 · `high`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
,_{L 2 ( \mathbb{R} 3 )}
```

- **Source transcription:** `L2(R3),`
- **Context:** the L2bound R3 |u(t, x)|2 dx ⩽C∥u0∥2 while the possibility of obtaining such a bound from (50) seems unlikely since the formula involves a deriva-
- **Transcription note:** clean mathematical typography

### F24. inequality · PDF p.497 · `high`

$$
B_{a} = {|x -x_{0}| \le a}, \text{then} u(t, x)
$$

- **Source transcription:** `Ba = {|x -x0| ⩽a}, then u(t, x)`
- **Context:** information about the domain of influence. Indeed, we can see immediately from the formula that if u0 is zero zero outside the ball Ba+|t| for any time t. This fact does not seem at all transparent in the Fourier-based
- **Transcription note:** clean mathematical typography

### F25. mathematical-expression · PDF p.497 · `high`

$$
B_{a +| t |}
$$

- **Source transcription:** `Ba+|t|`
- **Context:** zero outside the ball Ba+|t| for any time t. This fact
- **Transcription note:** clean mathematical typography


## Theorems, propositions, and theory statements

### T1. Formula / identity · PDF p.496-497 · `medium`

This function can be defined explicitly: when t ⩽ 0 it is 0, and when t > 0 it is given by the formula E d (t, x) = (4 πt) - d/ 2 e -| x | 2 / 4 t.

### T2. Formula / identity · PDF p.496-497 · `medium`

(48) In the language of distribution theory [III.18], formula (48) means that E d, as a distribution, satisfies the equation (- ∂ t + Δ)E d = δ 0, where δ 0 is the Dirac distribution in R 1 + d supported at the origin.

### T3. Formula / identity · PDF p.496-497 · `medium`

This can be solved by a simple integration, which results in the formula ˆ u(t, ξ) = ˆ u 0 (ξ) e - t | ξ | 2.

### T4. Formula / identity · PDF p.496-497 · `medium`

That is, any function that is smooth and has compact support in R 1 + d. the help of the inverse Fourier transform, we derive a formula for u(t, x) : +∞ e i xξ e - t | ξ | 2 u ˆ 0 (ξ) d ξ. u(t, x) = (2 π) - 1 -∞ Similar formulas can be derived for our other basic evolution equations.

### T5. Formula / identity · PDF p.496-497 · `medium`

For example, in the case of the wave equation - ∂ 2 t u + Δ u = 0 in three dimensions, subject to the initial data u(0, x) = u 0, ∂ t u(0, x) = 0, we find that R 3 e i xξ cos (t | ξ |) u ˆ 0 (ξ) d ξ. u(t, x) = (2 π) - 3 After some work, one can reexpress formula (49) in the form (4 πt) - 1 u 0 (y) d a(y) u(t, x) = ∂ t | x - y |= t where d a is the area element of the sphere | x - y | = t of radius t centered at x.

### T6. Formula / identity · PDF p.496-497 · `medium`

This is the well-known Kirchhoff formula.

### T7. Formula / identity · PDF p.496-497 · `medium`

Using the Plancherel identity it is very easy to deduce from (49) the L 2 bound R 3 | u(t, x) | 2 d x ⩽ C ∥ u 0 ∥ 2 L 2 (R 3), while the possibility of obtaining such a bound from (50) seems unlikely since the formula involves a derivative.

### T8. Formula / identity · PDF p.496-497 · `medium`

Indeed, we can see immediately from the formula that if u 0 is zero outside the ball B a = {| x - x 0 | ⩽ a}, then u(t, x) is zero outside the ball B a +| t | for any time t.

### T9. Formula / identity · PDF p.496-497 · `medium`

This fact does not seem at all transparent in the Fourier-based formula (49).

### T10. Formula / identity · PDF p.496-497 · `medium`

There are two possible types of constructions: those in physical space, which mimic the physical-space formula (50), and those in Fourier space, which mimic the formula (49).


## Mathematical concept inventory

- **Kirchhoff — Kirchhoff** · PDF p.497
- **formula — 公式** · PDF p.497
- **parametrices — parametrices** · PDF p.497
- **certain function E d, which — certain 函数 E D，which** · PDF p.496

## Expanded source cross-references

### R1. Distributions (III.18)

- **Chinese title:** 广义函数
- **Graph node:** `concept-distributions`
- **Occurrences:** 1
- **Evidence PDF pages:** 496
> (48) In the language of distribution theory [III.18], formula (48) means that E d, as a distribution, satisfies

### R2. The Fourier Transform (III.27)

- **Chinese title:** 傅里叶变换
- **Graph node:** `concept-fourier-transform`
- **Occurrences:** 1
- **Evidence PDF pages:** 496
> stant coefficients is based on the fourier transform [III.27]. For example, consider the heat equation ∂ t - Δ u = 0 in one space dimension, with initial con-


## Verification boundary

Definition sentences, theory statements, and concept markers come from the PDF text layer; formulae are transcribed from math-font and geometric information. Every item retains a PDF page and confidence flag. Complex matrices, fractions, radicals, scripts, and multiline expressions should still be checked against the source PDF.

<!-- MATH-CONTENT:END -->
