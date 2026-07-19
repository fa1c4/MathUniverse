---
id: section-field-partial-differential-equations-4-1-variational-equations-24e40b8
lang: en
name: Variational Equations
name_other: 变分方程
name_cn: 变分方程
name_en: Variational Equations
kind: section
kind_label: Source section
branch: dynamics-pde
branch_name: Differential Equations & Dynamics
summary: Within “Partial Differential Equations,” this section develops the topic's definitions, questions, examples, and
  conceptual relationships for “Variational Equations.” It is indexed as part of Differential Equations & Dynamics and connected
  to the source hierarchy and every explicit cross-reference detected in the book.
summary_cn: 本节围绕“变分方程”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“偏微分方程”以及微分方程与动力系统知识体系中的位置。
summary_en: Within “Partial Differential Equations,” this section develops the topic's definitions, questions, examples, and
  conceptual relationships for “Variational Equations.” It is indexed as part of Differential Equations & Dynamics and connected
  to the source hierarchy and every explicit cross-reference detected in the book.
intuition: ''
objects:
- Lagrangian
- action
- integral
- compact variation
- stationary
- any
- Euler-Lagrange
- equations
- total energy
- do
- length functional
- coercive
- calculus of variations
- subcritical
- critical
- supercritical
- conservation law
key_ideas: []
questions:
- Do solutions exist and are they unique?
- Is long-term behavior stable?
- When do singularities or chaos appear?
section: IV.12 §4.1
book_page: 478
book_page_end: 479
pdf_page: 501
pdf_page_end: 502
author: Sergiu Klainerman
status: null
status_cn: null
status_en: null
level: 4
value: 1.9200000000000002
color: '#fb923c'
keywords:
- 变分方程
- Variational Equations
- IV.12 §4.1
- 偏微分方程
- Partial Differential Equations
- Lagrangian
- action
- integral
- compact variation
- stationary
- any
- Euler-Lagrange
- equations
- total energy
- do
- length functional
- coercive
- calculus of variations
- subcritical
- critical
- supercritical
- conservation law
source_synopsis_en: ''
outline: []
parent: section-field-partial-differential-equations-4-the-main-equations-225f65b
parent_article: field-partial-differential-equations
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: b470bcc314424de31f9ab6a3bb238f512086fe4eea3c2ecb39ceb8d835ee4c64
source_character_count: 6468
content_path: en/dynamics-pde/section-field-partial-differential-equations-4-1-variational-equations-24e40b8.md
relations:
- target: section-field-partial-differential-equations-4-the-main-equations-225f65b
  type: belongs_to
  label: belongs to
  note: Variational Equations is a source-section node nested under The Main Equations.
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: concept-variational-methods
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Variational Equations to Variational Methods (III.94); 1 occurrence(s) are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 502
  count: 1
  evidence_en:
  - that goes under the name of calculus of variations (see variational methods [III.94] for further discussion). Associated
    with the variational principle is another
math_content_version: 0.5.0
source_catalog_id: section-field-partial-differential-equations-4-1-variational-equations-24e40b8
definition_count: 5
theory_statement_count: 11
formula_count: 36
concept_marker_count: 17
expanded_reference_count: 1
formula_confidence:
  high: 26
  low: 5
  medium: 5
---

# Variational Equations

> 中文：**变分方程**

## Overview

Within “Partial Differential Equations,” this section develops the topic's definitions, questions, examples, and conceptual relationships for “Variational Equations.” It is indexed as part of Differential Equations & Dynamics and connected to the source hierarchy and every explicit cross-reference detected in the book.

## Knowledge-map coordinates

- Type: **Source section**
- Branch: **Differential Equations & Dynamics**
- Source location: **IV.12 §4.1**
- Printed page: **478**
- PDF page: **501**
- Author: **Sergiu Klainerman**
- Parent article: **Partial Differential Equations** / 偏微分方程

## Guiding questions

- Do solutions exist and are they unique?
- Is long-term behavior stable?
- When do singularities or chaos appear?

## Direct connections

- **belongs to** → **The Main Equations**: Variational Equations is a source-section node nested under The Main Equations.
- **book cross-reference** → **Variational Methods**: The source explicitly points from Variational Equations to Variational Methods (1 aggregated occurrence).

## Provenance and scope

This is an original structural synopsis based on the source hierarchy, page coordinates, and explicit cross-references. It is not a reproduction or paragraph-by-paragraph translation of the book.

<!-- MATH-CONTENT:START -->

# Variational Equations: complete mathematical theory card

> 中文: **Variational Equations**

## Source and coverage

- **Source location:** IV.12 §4.1
- **Branch:** dynamics-pde
- **Definition statements:** 5
- **Theory statements:** 11
- **Formulae:** 36
- **Concept markers:** 17
- **Explicit references:** 1

## Rigorous definitions and definitional statements

### D1. do

- **Chinese term:** 做
- **Evidence:** PDF p.501-502; confidence `medium`

In other words, if T : R 1 + 3 → R 1 + 3 is a function that does not change the metric and we define a new function by ψ(t, x) = φ(T(t, x)), then L [φ] = L [ψ] and S [φ] = S [ψ].

### D2. compact variation

- **Chinese term:** compact variation
- **Evidence:** PDF p.501-502; confidence `high`

To deal with this problem, we define a compact variation of φ to be a smooth oneparameter family of functions φ (s) : R 1 + 3 → R, defined for each s in some interval (- ϵ, ϵ), such that φ (0) (x) = R 3 and φ (s) (x) = φ(x) for φ(x) for every x ∈ every (s, x) outside some bounded subset of R 1 + 3.

### D3. compact variation

- **Chinese term:** compact variation
- **Evidence:** PDF p.501-502; confidence `medium`

A field φ is said to be stationary with respect to S if, for any compact variation φ (s) of φ, we have d d s S [φ (s)] = 0. s = 0 The variational principle.

### D4. total energy

- **Chinese term:** total 能量
- **Evidence:** PDF p.501-502; confidence `high`

(The oneparameter group of symmetries for energy, for example, is just translations in time.) In the case of equation (56), the law of conservation of energy takes the form E(t) = E(0), (57) where the quantity E(t), which equals ∑ 2 (∂ t φ) 2 + 1 (∂ i φ) 2 + V(φ) d x, (58) Σ t i = 1 is called the total energy at time t.

### D5. coercive

- **Chinese term:** coercive
- **Evidence:** PDF p.501-502; confidence `high`

Indeed, if the energy of the initial data at t = 0 is finite (that is, if E(0) < ∞), then ∑ 2 (∂ t φ) 2 + 1 (∂ i φ) 2 d x ⩽ E(0). Σ t i = 1 We say that the energy identity (57) is coercive, which means that it leads to an absolute bound on all solutions with finite initial energy.


## Formulae and mathematical expressions

Formulae are transcribed from the PDF math fonts, script positions, and layout into Markdown LaTeX. Each item retains its Unicode source transcription, page, and confidence; `low` and `medium` items should be checked against the source page. Formula candidates that are incomplete or contain mixed prose are retained as plain-text source fragments instead of being sent to the math renderer.

### F1. mathematical-expression · PDF p.501 · `high`

$$
L_{\mathbb{R} 3 + 1}[\phi ].
$$

- **Source transcription:** `R3+1 L[φ].`
- **Context:** metric. We associate with L[φ] the so-called action integral: S[φ] = Notice that both L[φ] and S[φ] are invariant under
- **Transcription note:** clean mathematical typography

### F2. transform · PDF p.501 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
S[\phi ] =
```

- **Source transcription:** `S[φ] =`
- **Context:** integral: R3+1 L[φ]. Notice that both L[φ] and S[φ] are invariant under translations and Lorentz transformations. In other
- **Transcription note:** expression appears truncated

### F3. mathematical-expression · PDF p.501 · `high`

$$
T :\mathbb{R}^{1 + 3} \to \mathbb{R}^{1 + 3}
$$

- **Source transcription:** `T : R1+3→R1+3`
- **Context:** words, if T : R1+3→R1+3is a function that does not
- **Transcription note:** clean mathematical typography

### F4. definition · PDF p.501 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
S\psi (t, x)[\psi ]. = \phi (T(t, x)), then L[\phi ] = L[\psi ] and S[\phi ] =
```

- **Source transcription:** `Sψ(t, x)[ψ]. = φ(T(t, x)), then L[φ] = L[ψ] and S[φ] =`
- **Context:** words, if T : R1+3→R1+3is a function that does not change the metric and we define a new function by We shall consider a function φ that minimizes the action integral. From this we wish to deduce that the
- **Transcription note:** expression appears truncated

### F5. definition · PDF p.501 · `high`

$$
\phi ^{(s)} :\mathbb{R}^{1 + 3} \to \mathbb{R}
$$

- **Source transcription:** `φ(s): R1+3→R`
- **Context:** parameter family of functions φ(s): R1+3→R, defined
- **Transcription note:** clean mathematical typography

### F6. equation-or-identity · PDF p.501 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
\phi ^{( 0 )} (x) =
```

- **Source transcription:** `φ(0)(x) =`
- **Context:** for each s in some interval (-ϵ, ϵ), such that φ(0)(x) =
- **Transcription note:** expression appears truncated

### F7. mathematical-expression · PDF p.501 · `medium`

$$
(-ϵ, ϵ)
$$

- **Source transcription:** `(-ϵ, ϵ)`
- **Context:** for each s in some interval (-ϵ, ϵ), such that φ(0)(x) =
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F8. definition · PDF p.501 · `high`

$$
\mathbb{R}^{3} \text{and} \phi ^{(s)} (x) = \phi (x)
$$

- **Source transcription:** `R3and φ(s)(x) = φ(x)`
- **Context:** parameter family of functions φ(s): R1+3→R, defined for each s in some interval (-ϵ, ϵ), such that φ(0)(x) = φ(x) for every x ∈
- **Transcription note:** clean mathematical typography

### F9. mathematical-expression · PDF p.501 · `medium`

$$
\phi (x)
$$

- **Source transcription:** `φ(x)`
- **Context:** for each s in some interval (-ϵ, ϵ), such that φ(0)(x) = R3and φ(s)(x) = φ(x) for ∈ every (s, x) outside some bounded subset of R1+3. This
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F10. mathematical-expression · PDF p.501 · `high`

$$
\mathbb{R}^{1 + 3}
$$

- **Source transcription:** `R1+3`
- **Context:** every (s, x) outside some bounded subset of R1+3. This
- **Transcription note:** clean mathematical typography

### F11. definition · PDF p.501 · `high`

$$
\phi ^{(s)} /ds|_{s = 0}
$$

- **Source transcription:** `φ(s)/ds|s=0`
- **Context:** allows us to differentiate with respect to s. Given such a variation, we denote the derivative φ. Definition.
- **Transcription note:** clean mathematical typography

### F12. mathematical-expression · PDF p.501 · `high`

$$
sS[\phi ^{(s)} ]
$$

- **Source transcription:** `sS[φ(s)]`
- **Context:** d = 0. s=0
- **Transcription note:** clean mathematical typography

### F13. equation-or-identity · PDF p.501 · `high`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
=_{s = 0} 0.
```

- **Source transcription:** `s=0= 0.`
- **Context:** d dsS[φ(s)] The variational principle. The variational principle, or principle of least action, states that an acceptable
- **Transcription note:** clean mathematical typography

### F14. definition · PDF p.501 · `high`

$$
L[\phi ] =_{\mu,\nu = 0} m^{\mu \nu} \partial _{\mu}\phi \partial _{\nu}\phi -V(\phi ),
$$

- **Source transcription:** `L[φ] =μ,ν=0mμν∂μφ∂νφ -V(φ),`
- **Context:** such as \sum with φ a real-valued function defined on R1+3and V some real function of φ such as, for example, V(φ) =
- **Transcription note:** clean mathematical typography

### F15. equation-or-identity · PDF p.501 · `high`

$$
□\phi -V^{\\text{prime}}(\phi ) = 0,
$$

- **Source transcription:** `□φ -V′(φ) = 0,`
- **Context:** equations. We illustrate this by showing that the nonlinear wave equation in R1+3, namely (56) is the Euler-Lagrange equation associated with the
- **Transcription note:** clean mathematical typography

### F16. equation-or-identity · PDF p.501 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
V(\phi ) =
```

- **Source transcription:** `V(φ) =`
- **Context:** some real function of φ such as, for example, V(φ) =
- **Transcription note:** expression appears truncated

### F17. matrix · PDF p.501 · `high`

$$
x^{\mu}, \mu = 0, 1, 2, 3, \text{and} m^{\mu \nu} = m_{\mu \nu},
$$

- **Source transcription:** `xμ, μ = 0, 1, 2, 3, and mμν= mμν,`
- **Context:** some real function of φ such as, for example, V(φ) = φ3. Here ∂μ denotes the partial derivatives with respect as earlier, denotes the 4 × 4 diagonal matrix with diagonal entries (-1, 1, 1, 1), associated with the Minkowski
- **Transcription note:** clean mathematical typography

### F18. equation-or-identity · PDF p.501 · `high`

$$
S(s) = S[\phi ^{(s)} ]
$$

- **Source transcription:** `S(s) = S[φ(s)]`
- **Context:** we set S(s) = S[φ(s)]. Integration by parts gives
- **Transcription note:** clean mathematical typography

### F19. mathematical-expression · PDF p.501 · `medium`

$$
(-1, 1, 1, 1)
$$

- **Source transcription:** `(-1, 1, 1, 1)`
- **Context:** nal entries (-1, 1, 1, 1), associated with the Minkowski
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F20. mathematical-expression · PDF p.501 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
[_{\mathbb{R} 3 + 1}-m^{\mu \nu} \partial _{\mu}
```

- **Source transcription:** `R3+1[-mμν∂μ`
- **Context:** d φ∂νφ -V′(φ)˙ dsS(s)
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F21. mathematical-expression · PDF p.501 · `high`

$$
\phi \partial _{\nu}\phi -V^{\\text{prime}}(\phi )
$$

- **Source transcription:** `φ∂νφ -V′(φ)`
- **Context:** d R3+1[-mμν∂μ ˙ dsS(s) φ]
- **Transcription note:** clean mathematical typography

### F22. mathematical-expression · PDF p.501 · `medium`

$$
sS(s)
$$

- **Source transcription:** `sS(s)`
- **Context:** R3+1[-mμν∂μ ˙ φ∂νφ -V′(φ)˙ φ] =
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F23. equation-or-identity · PDF p.501 · `high`

$$
\phi [_{\mathbb{R} 3 + 1}^{s = 0}□\phi -V^{\\text{prime}}(\phi )].
$$

- **Source transcription:** `s=0R3+1φ[□φ -V′(φ)].`
- **Context:** φ] =
- **Transcription note:** clean mathematical typography

### F24. mathematical-expression · PDF p.501 · `high`

$$
(-1/c^{2}, 1, 1, 1)
$$

- **Source transcription:** `(-1/c2, 1, 1, 1)`
- **Context:** diag(-1/c2, 1, 1, 1), where c corresponds to the velocity of light, and
- **Transcription note:** clean mathematical typography

### F25. mathematical-expression · PDF p.501 · `high`

$$
c \to \infty.
$$

- **Source transcription:** `c →∞.`
- **Context:** 16. This is done by starting with the Minkowski metric m diag(-1/c2, 1, 1, 1), where c corresponds to the velocity of light, and IV. Branches of Mathematics
- **Transcription note:** clean mathematical typography

### F26. equation-or-identity · PDF p.502 · `high`

$$
L[\phi ] = m^{\mu \nu} \partial _{\mu}\phi \partial _{\nu}\phi -V(\phi ).
$$

- **Source transcription:** `L[φ] = mμν∂μφ∂νφ -V(φ).`
- **Context:** is indeed the Euler-Lagrange equation associated with Examples of such conservation laws are the familiar laws of conservation of energy, conservation of One can similarly show that the Maxwell equations
- **Transcription note:** clean mathematical typography

### F27. equation-or-identity · PDF p.502 · `high`

$$
E(t) = E(0),
$$

- **Source transcription:** `E(t) = E(0),`
- **Context:** 17. This is true, in general, only for sufficiently short geodesics, i.e., ones that pass through two points close to each other. (57) \sum
- **Transcription note:** clean mathematical typography

### F28. mathematical-expression · PDF p.502 · `high`

$$
(\partial _{2 t}\phi )^{2} + 1
$$

- **Source transcription:** `2(∂tφ)2 + 1`
- **Context:** (57) \sum (∂iφ)2+ V(φ) dx,
- **Transcription note:** clean mathematical typography

### F29. equation-or-identity · PDF p.502 · `high`

$$
(\partial _{i = 1 i}\phi )^{2} + V(\phi )
$$

- **Source transcription:** `i=1(∂iφ)2+ V(φ)`
- **Context:** \sum 2(∂tφ)2 + 1
- **Transcription note:** clean mathematical typography

### F30. definition · PDF p.502 · `medium`

$$
(t, x, y, z) as (x, y, z)
$$

- **Source transcription:** `(t, x, y, z) as (x, y, z)`
- **Context:** is called the total energy at time t. (We write Σt for tions, Yang-Mills equations, wave maps, and Einstein equations. R3.) Observe that (57) provides an extremely important
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F31. inequality · PDF p.502 · `high`

$$
E(0) < \infty
$$

- **Source transcription:** `E(0) < ∞`
- **Context:** is finite (that is, if E(0) < ∞), then
- **Transcription note:** clean mathematical typography

### F32. inequality · PDF p.502 · `high`

$$
(\partial _{i = 1 i}\phi )^{2} dx \le E(0).
$$

- **Source transcription:** `i=1(∂iφ)2dx ⩽E(0).`
- **Context:** \sum 2(∂tφ)2 + 1 The Issue of Criticality Rd(2-1|∂φ|2 + |φ|p+1) dx,
- **Transcription note:** clean mathematical typography

### F33. equation-or-identity · PDF p.502 · `high`

$$
□\phi -V^{\\text{prime}}(\phi ) = 0, \text{and} take V(\phi )
$$

- **Source transcription:** `□φ -V′(φ) = 0, and take V(φ)`
- **Context:** see how this is done, consider again the nonlinear Associated with the variational principle is another fundamental principle. A conservation law for an evobe (1/(p + 1))|φ|p+1. Recall that the energy integral is
- **Transcription note:** clean mathematical typography

### F34. mathematical-expression · PDF p.502 · `high`

$$
(1/(p + 1))|\phi |^{p + 1}
$$

- **Source transcription:** `(1/(p + 1))|φ|p+1`
- **Context:** be (1/(p + 1))|φ|p+1. Recall that the energy integral is
- **Transcription note:** clean mathematical typography

### F35. equation-or-identity · PDF p.502 · `high`

$$
□\phi = |\phi |^{p - 1} \phi
$$

- **Source transcription:** `□φ = |φ|p-1φ`
- **Context:** sides of the equation □φ = |φ|p-1φ, we need to assign
- **Transcription note:** clean mathematical typography

### F36. mathematical-expression · PDF p.502 · `high`

$$
L^{2 /( 1 - p)}
$$

- **Source transcription:** `L2/(1-p)`
- **Context:** a length scale to φ; we find this to be L2/(1-p). Thus the
- **Transcription note:** clean mathematical typography


## Theorems, propositions, and theory statements

### T1. Theory statement · PDF p.501-502 · `medium`

A field φ is said to be stationary with respect to S if, for any compact variation φ (s) of φ, we have d d s S [φ (s)] = 0. s = 0 The variational principle.

### T2. Theory statement · PDF p.501-502 · `medium`

The variational principle, or principle of least action, states that an acceptable solution of a given physical system must be stationary with respect to the action integral associated with the Lagrangian of the system.

### T3. Theory statement · PDF p.501-502 · `medium`

The variational principle enables us to associate with the given Lagrangian a system of PDEs, obtained from the fact that φ is stationary, called the Euler-Lagrange (55) equations.

### T4. Theory statement · PDF p.501-502 · `medium`

Partial Differential Equations In view of the action principle and the arbitrariness of ˙ φ we infer that φ must satisfy equation (56).

### T5. Theory statement · PDF p.501-502 · `medium`

The variational principle asserts only that the acceptable solutions of a given system are stationary: in general, we have no reason to expect that the desired solutions minimize or maximize the action integral.

### T6. Theory statement · PDF p.501-502 · `medium`

We also saw earlier that, according to the Dirichlet principle, solutions to the Dirichlet problem (53) minimize the Dirichlet integral (52).

### T7. Theory statement · PDF p.501-502 · `medium`

Associated with the variational principle is another fundamental principle.

### T8. Theory statement · PDF p.501-502 · `high`

A conservation law for an evolution PDE is a law that says that some quantity, typically an integral quantity depending on the solution, must remain constant over time, for every solution of the equation.

### T9. Theory statement · PDF p.501-502 · `high`

This is true, in general, only for sufficiently short geodesics, i.e., ones that pass through two points close to each other. sponds a conservation law for the associated Euler- Lagrange PDE.

### T10. Theory statement · PDF p.501-502 · `high`

(The oneparameter group of symmetries for energy, for example, is just translations in time.) In the case of equation (56), the law of conservation of energy takes the form E(t) = E(0), (57) where the quantity E(t), which equals ∑ 2 (∂ t φ) 2 + 1 (∂ i φ) 2 + V(φ) d x, (58) Σ t i = 1 is called the total energy at time t.

### T11. Formula / identity · PDF p.501-502 · `medium`

Indeed, if the energy of the initial data at t = 0 is finite (that is, if E(0) < ∞), then ∑ 2 (∂ t φ) 2 + 1 (∂ i φ) 2 d x ⩽ E(0). Σ t i = 1 We say that the energy identity (57) is coercive, which means that it leads to an absolute bound on all solutions with finite initial energy.


## Mathematical concept inventory

- **Lagrangian — Lagrangian** · PDF p.501
- **action — action** · PDF p.501
- **integral — 积分** · PDF p.501
- **compact variation — compact variation** · PDF p.501
- **stationary — stationary** · PDF p.501
- **any — any** · PDF p.501
- **Euler-Lagrange — Euler-Lagrange** · PDF p.501
- **equations — 方程** · PDF p.501
- **total energy — total 能量** · PDF p.502
- **do — 做** · PDF p.502
- **length functional — length functional** · PDF p.502
- **coercive — coercive** · PDF p.502
- **calculus of variations — variations的calculus** · PDF p.502
- **subcritical — subcritical** · PDF p.502
- **critical — 临界** · PDF p.502
- **supercritical — supercritical** · PDF p.502
- **conservation law — conservation law** · PDF p.502

## Expanded source cross-references

### R1. Variational Methods (III.94)

- **Chinese title:** 变分方法
- **Graph node:** `concept-variational-methods`
- **Occurrences:** 1
- **Evidence PDF pages:** 502
> that goes under the name of calculus of variations (see variational methods [III.94] for further discussion). Associated with the variational principle is another


## Verification boundary

Definition sentences, theory statements, and concept markers come from the PDF text layer; formulae are transcribed from math-font and geometric information. Every item retains a PDF page and confidence flag. Complex matrices, fractions, radicals, scripts, and multiline expressions should still be checked against the source PDF.

<!-- MATH-CONTENT:END -->
