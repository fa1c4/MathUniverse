---
id: section-field-partial-differential-equations-3-3-a-priori-estimates-540e374
lang: en
name: A Priori Estimates
name_other: 先验估计
name_cn: 先验估计
name_en: A Priori Estimates
kind: section
kind_label: Source section
branch: dynamics-pde
branch_name: Differential Equations & Dynamics
summary: Within “Partial Differential Equations,” this section develops the topic's definitions, questions, examples, and
  conceptual relationships for “A Priori Estimates.” It is indexed as part of Differential Equations & Dynamics and connected
  to the source hierarchy and every explicit cross-reference detected in the book.
summary_cn: 本节围绕“先验估计”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“偏微分方程”以及微分方程与动力系统知识体系中的位置。
summary_en: Within “Partial Differential Equations,” this section develops the topic's definitions, questions, examples, and
  conceptual relationships for “A Priori Estimates.” It is indexed as part of Differential Equations & Dynamics and connected
  to the source hierarchy and every explicit cross-reference detected in the book.
intuition: ''
objects:
- qualitative
- energy estimates
- the
- maximum principle
- monotonicity arguments
- Bochner-type identity
- Sobolev
- embedding inequality
- Calderon-Zygmund estimates
- Schauder estimates
- bootstrap
- conceptual linearization
- Strichartz
- estimates
- bilinear estimates
- Carleman estimates
- generalized solutions
- virial identities
- Pohozaev identities
- Morawetz inequalities
- blow-up
- Dirichlet principle
- second law of thermodynamics
- entropy
key_ideas: []
questions:
- Do solutions exist and are they unique?
- Is long-term behavior stable?
- When do singularities or chaos appear?
section: IV.12 §3.3
book_page: 474
book_page_end: 475
pdf_page: 497
pdf_page_end: 498
author: Sergiu Klainerman
status: null
status_cn: null
status_en: null
level: 4
value: 1.9200000000000002
color: '#fb923c'
keywords:
- 先验估计
- A Priori Estimates
- IV.12 §3.3
- 偏微分方程
- Partial Differential Equations
- qualitative
- energy estimates
- the
- maximum principle
- monotonicity arguments
- Bochner-type identity
- Sobolev
- embedding inequality
- Calderon-Zygmund estimates
- Schauder estimates
- bootstrap
- conceptual linearization
- Strichartz
- estimates
- bilinear estimates
- Carleman estimates
- generalized solutions
- virial identities
- Pohozaev identities
- Morawetz inequalities
- blow-up
- Dirichlet principle
- second law of thermodynamics
- entropy
source_synopsis_en: ''
outline: []
parent: section-field-partial-differential-equations-3-general-ideas-cfb2146
parent_article: field-partial-differential-equations
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: 4017a048c471a842b04bfefdaf25764fa86f2083e3ada937ba53f01a80cb885c
source_character_count: 5098
content_path: en/dynamics-pde/section-field-partial-differential-equations-3-3-a-priori-estimates-540e374.md
relations:
- target: section-field-partial-differential-equations-3-general-ideas-cfb2146
  type: belongs_to
  label: belongs to
  note: A Priori Estimates is a source-section node nested under General Ideas.
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: concept-function-spaces
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from A Priori Estimates to Function Spaces (1 aggregated occurrence).
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 498
  count: 1
math_content_version: 0.5.0
source_catalog_id: section-field-partial-differential-equations-3-3-a-priori-estimates-540e374
definition_count: 2
theory_statement_count: 11
formula_count: 10
concept_marker_count: 26
expanded_reference_count: 0
formula_confidence:
  low: 1
  high: 9
---

# A Priori Estimates

> 中文：**先验估计**

## Overview

Within “Partial Differential Equations,” this section develops the topic's definitions, questions, examples, and conceptual relationships for “A Priori Estimates.” It is indexed as part of Differential Equations & Dynamics and connected to the source hierarchy and every explicit cross-reference detected in the book.

## Knowledge-map coordinates

- Type: **Source section**
- Branch: **Differential Equations & Dynamics**
- Source location: **IV.12 §3.3**
- Printed page: **474**
- PDF page: **497**
- Author: **Sergiu Klainerman**
- Parent article: **Partial Differential Equations** / 偏微分方程

## Guiding questions

- Do solutions exist and are they unique?
- Is long-term behavior stable?
- When do singularities or chaos appear?

## Direct connections

- **belongs to** → **General Ideas**: A Priori Estimates is a source-section node nested under General Ideas.
- **book cross-reference** → **Function Spaces**: The source explicitly points from A Priori Estimates to Function Spaces (1 aggregated occurrence).

## Provenance and scope

This is an original structural synopsis based on the source hierarchy, page coordinates, and explicit cross-references. It is not a reproduction or paragraph-by-paragraph translation of the book.

<!-- MATH-CONTENT:START -->

# A Priori Estimates: complete mathematical theory card

> 中文: **A Priori Estimates**

## Source and coverage

- **Source location:** IV.12 §3.3
- **Branch:** dynamics-pde
- **Definition statements:** 2
- **Theory statements:** 11
- **Formulae:** 10
- **Concept markers:** 26
- **Explicit references:** 0

## Rigorous definitions and definitional statements

### D1. qualitative

- **Chinese term:** qualitative
- **Evidence:** PDF p.497-498; confidence `medium`

(51) Thus we obtain the qualitative fact that, on average (in a mean-square sense), u has “two more degrees of regularity” than f.

### D2. the

- **Chinese term:** the
- **Evidence:** PDF p.497-498; confidence `high`

11 This is called an energy-type estimate because, in physical situations, the square of the L 2 -norm can often be interpreted as some type of kinetic energy.


## Formulae and mathematical expressions

Formulae are transcribed from the PDF math fonts, script positions, and layout into Markdown LaTeX. Each item retains its Unicode source transcription, page, and confidence; `low` and `medium` items should be checked against the source page. Formula candidates that are incomplete or contain mixed prose are retained as plain-text source fragments instead of being sent to the math renderer.

### F1. equation-or-identity · PDF p.497 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
|_{\mathbb{R} d}\partial ^{2}u(x)|^{2} dx =
```

- **Source transcription:** `Rd |∂2u(x)|2 dx =`
- **Context:** tity (which is a very simple example of a so-called Bochner-type identity): Rd |Δu(x)|2 dx. The left-hand side is shorthand for
- **Transcription note:** expression appears truncated

### F2. mathematical-expression · PDF p.497 · `high`

$$
|_{\mathbb{R} d}\Delta u(x)|^{2} dx.
$$

- **Source transcription:** `Rd |Δu(x)|2 dx.`
- **Context:** Bochner-type identity): Rd |∂2u(x)|2 dx = The left-hand side is shorthand for \sum
- **Transcription note:** clean mathematical typography

### F3. inequality · PDF p.497 · `high`

$$
|_{1 \le i,j \le d}\partial _{i}\partial _{j}u(x)|^{2}dx
$$

- **Source transcription:** `1⩽i,j⩽d|∂i∂ju(x)|2dx`
- **Context:** The left-hand side is shorthand for \sum and the identity holds for all functions u that are twice continuously differentiable and tend to zero as
- **Transcription note:** clean mathematical typography

### F4. mathematical-expression · PDF p.497 · `high`

$$
|x| \to \infty
$$

- **Source transcription:** `|x| →∞`
- **Context:** |x| →∞. This formula can be justified fairly simply by
- **Transcription note:** clean mathematical typography

### F5. inequality · PDF p.497 · `high`

$$
|_{\mathbb{R} d}\partial ^{2}u(x)|^{2} dx \le
$$

- **Source transcription:** `Rd |∂2u(x)|2 dx ⩽`
- **Context:** ity, then the square integral of its second derivatives is bounded: Rd |f(x)|2 dx < ∞. (51)
- **Transcription note:** clean mathematical typography

### F6. inequality · PDF p.497 · `high`

$$
|_{\mathbb{R} d}f(x)|^{2} dx < \infty.
$$

- **Source transcription:** `Rd |f(x)|2 dx < ∞.`
- **Context:** bounded: Rd |∂2u(x)|2 dx ⩽ (51) Thus we obtain the qualitative fact that, on average
- **Transcription note:** clean mathematical typography

### F7. inequality · PDF p.497 · `high`

$$
1 < p
$$

- **Source transcription:** `1 < p`
- **Context:** 11. A crucial fact, about which one can read more in the online version, is that the L2-norms in (51) can be replaced by Lp-norms, < ∞, or Hölder-type norms. The first case corresponds to Calderon-Zygmund estimates, while the second corresponds to
- **Transcription note:** clean mathematical typography

### F8. mathematical-expression · PDF p.498 · `high`

$$
D \in \mathbb{R}^{d}
$$

- **Source transcription:** `D ∈Rd`
- **Context:** nected domain D ∈Rdwith a smooth boundary ∂D.
- **Transcription note:** clean mathematical typography

### F9. mathematical-expression · PDF p.498 · `high`

$$
D \subset \mathbb{R}^{d}
$$

- **Source transcription:** `D ⊂Rd`
- **Context:** a bounded domain D ⊂Rd, that satisfy prescribed
- **Transcription note:** clean mathematical typography

### F10. equation-or-identity · PDF p.498 · `high`

$$
u|_{\partial D} = f
$$

- **Source transcription:** `u|∂D = f`
- **Context:** Dirichlet boundary condition u|∂D = f, and that live in
- **Transcription note:** clean mathematical typography


## Theorems, propositions, and theory statements

### T1. Formula / identity · PDF p.497-498 · `medium`

However, if we are interested in qualitative information about a solution, then it is not necessary to derive it from an exact formula.

### T2. Theory statement · PDF p.497-498 · `medium`

The best-known examples are energy estimates, the maximum principle, and monotonicity arguments.

### T3. Formula / identity · PDF p.497-498 · `medium`

The simplest example of the first type is the following identity (which is a very simple example of a so-called Bochner-type identity): R d | ∂ 2 u(x) | 2 d x = R d | Δ u(x) | 2 d x.

### T4. Formula / identity · PDF p.497-498 · `medium`

The left-hand side is shorthand for (49) ∑ | ∂ i ∂ j u(x) | 2 d x R d 1 ⩽ i,j ⩽ d and the identity holds for all functions u that are twice continuously differentiable and tend to zero as, (50) | x | →∞.

### T5. Formula / identity · PDF p.497-498 · `medium`

This formula can be justified fairly simply by integrating by parts.

### T6. Formula / identity · PDF p.497-498 · `medium`

As a consequence of the Bochner identity, we obtain the a priori estimate that if u is a smooth solution to the Poisson equation (6) with square-integrable data f, and if it tends to zero at infinity, then the square integral of its second derivatives is bounded: R d | ∂ 2 u(x) | 2 d x ⩽ R d | f(x) | 2 d x < ∞.

### T7. Formula / identity · PDF p.497-498 · `medium`

The Bochner identity can be extended to more general Riemannian manifolds than R d, although one then picks up some additional lower-order terms involving the curvature of those manifolds.

### T8. Theory statement · PDF p.497-498 · `medium`

While energy identities and L 2 estimates (which, as in the above example, come from integration by parts) apply to all, or at least major classes of, PDEs, the maximum principle can be applied only to elliptic and parabolic PDEs.

### T9. Theorem · PDF p.497-498 · `high`

The following theorem is the simplest manifestation of it.

### T10. Theorem · PDF p.497-498 · `high`

Note that the theorem provides us with important quantitative information about solutions to the Laplace equation even in the absence of any explicit representation for them.

### T11. Theory statement · PDF p.497-498 · `high`

Perhaps the most familiar example of a monotonicity phenomenon is the second law of thermodynamics from physics, which asserts that, for many physical systems, the total entropy of the system is an increasing function of time.


## Mathematical concept inventory

- **qualitative — qualitative** · PDF p.497
- **energy estimates — 能量估计** · PDF p.497
- **the — the** · PDF p.497
- **maximum principle — maximum 原理** · PDF p.497
- **monotonicity arguments — monotonicity 论证** · PDF p.497
- **Bochner-type identity — Bochner-type identity** · PDF p.497
- **Sobolev — Sobolev** · PDF p.497
- **embedding inequality — embedding inequality** · PDF p.497
- **Calderon-Zygmund estimates — Calderon-Zygmund 估计** · PDF p.497
- **Schauder estimates — Schauder 估计** · PDF p.497
- **bootstrap — bootstrap** · PDF p.498
- **concep- — concep** · PDF p.498
- **tual linearization — tual linearization** · PDF p.498
- **Strichartz — Strichartz** · PDF p.498
- **estimates — 估计** · PDF p.498
- **bilinear estimates — bilinear 估计** · PDF p.498
- **Carle- — Carle** · PDF p.498
- **man estimates — man 估计** · PDF p.498
- **generalized solutions — generalized 解** · PDF p.498
- **virial identities — virial identities** · PDF p.498
- **Pohozaev identities — Pohozaev identities** · PDF p.498
- **Morawetz inequalities — Morawetz inequalities** · PDF p.498
- **blow-up — blow-up** · PDF p.498
- **Dirichlet principle — Dirichlet 原理** · PDF p.498
- **second law of thermodynamics — thermodynamics的second law** · PDF p.498
- **entropy — entropy** · PDF p.498

## Expanded source cross-references

No explicit bracketed cross-reference was detected in this source interval.

## Verification boundary

Definition sentences, theory statements, and concept markers come from the PDF text layer; formulae are transcribed from math-font and geometric information. Every item retains a PDF page and confidence flag. Complex matrices, fractions, radicals, scripts, and multiline expressions should still be checked against the source PDF.

<!-- MATH-CONTENT:END -->
