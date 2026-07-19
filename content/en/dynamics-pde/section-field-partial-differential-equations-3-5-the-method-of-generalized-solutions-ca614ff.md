---
id: section-field-partial-differential-equations-3-5-the-method-of-generalized-solutions-ca614ff
lang: en
name: The Method of Generalized Solutions
name_other: 广义解方法
name_cn: 广义解方法
name_en: The Method of Generalized Solutions
kind: section
kind_label: Source section
branch: dynamics-pde
branch_name: Differential Equations & Dynamics
summary: Within “Partial Differential Equations,” this section develops the topic's definitions, questions, examples, and
  conceptual relationships for “The Method of Generalized Solutions.” It is indexed as part of Differential Equations & Dynamics
  and connected to the source hierarchy and every explicit cross-reference detected in the book.
summary_cn: 本节围绕“广义解方法”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“偏微分方程”以及微分方程与动力系统知识体系中的位置。
summary_en: Within “Partial Differential Equations,” this section develops the topic's definitions, questions, examples, and
  conceptual relationships for “The Method of Generalized Solutions.” It is indexed as part of Differential Equations & Dynamics
  and connected to the source hierarchy and every explicit cross-reference detected in the book.
intuition: ''
objects:
- regularity theory
- generalized
- function
- partial
- entropy conditions
- global
- strictly hyperbolic
- weak solution
- weak
key_ideas: []
questions:
- Do solutions exist and are they unique?
- Is long-term behavior stable?
- When do singularities or chaos appear?
section: IV.12 §3.5
book_page: 475
book_page_end: 477
pdf_page: 498
pdf_page_end: 500
author: Sergiu Klainerman
status: null
status_cn: null
status_en: null
level: 4
value: 1.9200000000000002
color: '#fb923c'
keywords:
- 广义解方法
- The Method of Generalized Solutions
- IV.12 §3.5
- 偏微分方程
- Partial Differential Equations
- regularity theory
- generalized
- function
- partial
- entropy conditions
- global
- strictly hyperbolic
- weak solution
- weak
source_synopsis_en: ''
outline: []
parent: section-field-partial-differential-equations-3-general-ideas-cfb2146
parent_article: field-partial-differential-equations
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: c0d810ada1f88e172a87ff8311b1ef175309ecc13e0abb028a89964cc8bc491c
source_character_count: 7057
content_path: en/dynamics-pde/section-field-partial-differential-equations-3-5-the-method-of-generalized-solutions-ca614ff.md
relations:
- target: section-field-partial-differential-equations-3-general-ideas-cfb2146
  type: belongs_to
  label: belongs to
  note: The Method of Generalized Solutions is a source-section node nested under General Ideas.
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: concept-navier-stokes
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from The Method of Generalized Solutions to The Euler and Navier–Stokes Equations (III.23);
    1 occurrence(s) are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 500
  count: 1
  evidence_en:
  - Partial Differential Equations for the navier-stokes equations [III.23]. The great advantage of the compactness method
    (and its mod-
- target: concept-function-spaces
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from The Method of Generalized Solutions to Function Spaces (1 aggregated occurrence).
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 499
  count: 1
math_content_version: 0.5.0
source_catalog_id: section-field-partial-differential-equations-3-5-the-method-of-generalized-solutions-ca614ff
definition_count: 2
theory_statement_count: 3
formula_count: 16
concept_marker_count: 10
expanded_reference_count: 1
formula_confidence:
  high: 14
  low: 2
---

# The Method of Generalized Solutions

> 中文：**广义解方法**

## Overview

Within “Partial Differential Equations,” this section develops the topic's definitions, questions, examples, and conceptual relationships for “The Method of Generalized Solutions.” It is indexed as part of Differential Equations & Dynamics and connected to the source hierarchy and every explicit cross-reference detected in the book.

## Knowledge-map coordinates

- Type: **Source section**
- Branch: **Differential Equations & Dynamics**
- Source location: **IV.12 §3.5**
- Printed page: **475**
- PDF page: **498**
- Author: **Sergiu Klainerman**
- Parent article: **Partial Differential Equations** / 偏微分方程

## Guiding questions

- Do solutions exist and are they unique?
- Is long-term behavior stable?
- When do singularities or chaos appear?

## Direct connections

- **belongs to** → **General Ideas**: The Method of Generalized Solutions is a source-section node nested under General Ideas.
- **book cross-reference** → **Euler and Navier–Stokes Equations**: The source explicitly points from The Method of Generalized Solutions to Euler and Navier–Stokes Equations (1 aggregated occurrence).
- **book cross-reference** → **Function Spaces**: The source explicitly points from The Method of Generalized Solutions to Function Spaces (1 aggregated occurrence).

## Provenance and scope

This is an original structural synopsis based on the source hierarchy, page coordinates, and explicit cross-references. It is not a reproduction or paragraph-by-paragraph translation of the book.

<!-- MATH-CONTENT:START -->

# The Method of Generalized Solutions: complete mathematical theory card

> 中文: **The Method of Generalized Solutions**

## Source and coverage

- **Source location:** IV.12 §3.5
- **Branch:** dynamics-pde
- **Definition statements:** 2
- **Theory statements:** 3
- **Formulae:** 16
- **Concept markers:** 10
- **Explicit references:** 1

## Rigorous definitions and definitional statements

### D1. function

- **Chinese term:** 函数
- **Evidence:** PDF p.498-500; confidence `medium`

It was riemann [VI.49] who first had the idea of trying to use this fact to solve the Dirichlet problem: in order to find a solution u to the problem u | ∂D = u 0, Δ u = 0, one should find (by some means other than solving the Dirichlet problem) a function u that minimizes the Dirichlet integral while equaling u 0 on ∂D.

### D2. strictly hyperbolic

- **Chinese term:** strictly hyperbolic
- **Evidence:** PDF p.498-500; confidence `medium`

Today we have a satisfactory theory of global solutions to a large class of hyperbolic systems of one-dimensional “conservation laws.” These systems, for which the above-mentioned theory applies, are called strictly hyperbolic.


## Formulae and mathematical expressions

Formulae are transcribed from the PDF math fonts, script positions, and layout into Markdown LaTeX. Each item retains its Unicode source transcription, page, and confidence; `low` and `medium` items should be checked against the source page. Formula candidates that are incomplete or contain mixed prose are retained as plain-text source fragments instead of being sent to the math renderer.

### F1. equation-or-identity · PDF p.498 · `high`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
=_{Dr} 1
```

- **Source transcription:** `Dr= 1`
- **Context:** d \sum |∇u|2=1 ∥u∥2
- **Transcription note:** clean mathematical typography

### F2. equation-or-identity · PDF p.498 · `high`

$$
|\nabla u|^{2} =1
$$

- **Source transcription:** `|∇u|2=1`
- **Context:** \sum Dr= 1 ∥u∥2 |∂iu|2
- **Transcription note:** clean mathematical typography

### F3. equation-or-identity · PDF p.498 · `high`

$$
|_{i = 1}\partial _{i}u|^{2}
$$

- **Source transcription:** `i=1|∂iu|2`
- **Context:** |∇u|2=1 ∥u∥2
- **Transcription note:** clean mathematical typography

### F4. equation-or-identity · PDF p.499 · `high`

$$
\Delta u = 0, u|_{\partial D} = u_{0},
$$

- **Source transcription:** `Δu = 0,u|∂D = u0,`
- **Context:** the idea of trying to use this fact to solve the Dirichlet problem: in order to find a solution u to the problem one should find (by some means other than solving the Dirichlet problem) a function u that minimizes the
- **Transcription note:** clean mathematical typography

### F5. equation-or-identity · PDF p.499 · `high`

$$
X = C^{1}(D)
$$

- **Source transcription:** `X = C1(D)`
- **Context:** cinating one. A natural choice is X = C1(D)¯, the space
- **Transcription note:** clean mathematical typography

### F6. equation-or-identity · PDF p.499 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
∥v∥_{C 1 (} ¯_{D)} =
```

- **Source transcription:** `∥v∥C1(¯D) =`
- **Context:** of continuously differentiable functions on D¯, where the norm of a function v is (|v(x)| + |∂v(x)|). x∈D
- **Transcription note:** expression appears truncated

### F7. mathematical-expression · PDF p.499 · `high`

$$
(_{x \in D}|v(x)| + |\partial v(x)|).
$$

- **Source transcription:** `x∈D(|v(x)| + |∂v(x)|).`
- **Context:** the norm of a function v is ∥v∥C1(¯D) = sup In particular, the Dirichlet norm ∥v∥Dr is finite when v belongs to this space. In fact, Riemann chose X =
- **Transcription note:** clean mathematical typography

### F8. equation-or-identity · PDF p.499 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
\partial _{t}u + u\partial _{x}u =
```

- **Source transcription:** `∂tu + u∂xu =`
- **Context:** tion (21). As we have seen, solutions to ∂tu + u∂xu =
- **Transcription note:** expression appears truncated

### F9. mathematical-expression · PDF p.499 · `high`

$$
C^{2}(D)
$$

- **Source transcription:** `C2(D)`
- **Context:** C2(D)¯ (a similar space but designed for twice contin-
- **Transcription note:** clean mathematical typography

### F10. equation-or-identity · PDF p.499 · `high`

$$
(\partial _{\mathbb{R} 1 + 1 t}u + u\partial _{x}u)\phi = 0
$$

- **Source transcription:** `R1+1(∂tu + u∂xu)φ = 0`
- **Context:** larities form. A natural notion of generalized solution is a function u such that for every smooth function φ that is zero outside a bounded set, since one can make sense of the integral
- **Transcription note:** clean mathematical typography

### F11. mathematical-expression · PDF p.499 · `high`

$$
C^{1}(D)
$$

- **Source transcription:** `C1(D)`
- **Context:** or C1(D)¯. However, Riemann’s basic idea was revived,
- **Transcription note:** clean mathematical typography

### F12. mathematical-expression · PDF p.499 · `high`

$$
u\partial _{\mathbb{R} 1 + 1 t}\phi + 1
$$

- **Source transcription:** `R1+1 u∂tφ + 1`
- **Context:** the second with respect to x) one obtains the following formulation: R1+1 u2∂xφ = 0 0(R1+1).
- **Transcription note:** clean mathematical typography

### F13. mathematical-expression · PDF p.499 · `high`

$$
\forall \phi \in C\frac{\infty}{0}(\mathbb{R}^{1 + 1} ).
$$

- **Source transcription:** `∀φ ∈C0∞(R1+1).`
- **Context:** R1+1 u∂tφ + 1 R1+1 u2∂xφ = 0 It can be shown that, under additional conditions called entropy conditions, the IVP for the Burgers equation
- **Transcription note:** clean mathematical typography

### F14. equation-or-identity · PDF p.499 · `high`

$$
u_{\mathbb{R} 1 + 1}^{2}\partial _{x}\phi = 0
$$

- **Source transcription:** `R1+1 u2∂xφ = 0`
- **Context:** formulation: R1+1 u∂tφ + 1 0(R1+1). ∀φ ∈C∞
- **Transcription note:** clean mathematical typography

### F15. equation-or-identity · PDF p.500 · `high`

$$
u_{\lambda}(t, x) = u(\lambda t, \lambda x)
$$

- **Source transcription:** `uλ(t, x) = u(λt, λx)`
- **Context:** for the navier-stokes equations [III.23]. The great u is a solution of this equation, then so is the function advantage of the compactness method (and its modsolution of the cubic nonlinear Schrödinger equation in
- **Transcription note:** clean mathematical typography

### F16. equation-or-identity · PDF p.500 · `high`

$$
u_{\lambda}(t, x) = \lambda u(\lambda ^{2}t, \lambda x)
$$

- **Source transcription:** `uλ(t, x) = λu(λ2t, λx)`
- **Context:** solutions for all data. This is particularly important for supercritical or critical nonlinear evolution equations, which we will discuss later. For these we expect clasbetween the nonlinear scaling of the equation and
- **Transcription note:** clean mathematical typography


## Theorems, propositions, and theory statements

### T1. Theory statement · PDF p.498-500 · `medium`

The best way to introduce generalized solutions in PDEs and explain why they are important is through the Dirichlet principle.

### T2. Formula / identity · PDF p.498-500 · `medium`

(The precise formulation of the Dirichlet principle also requires the definition of sobolev spaces [III.29 §2.4].) Let us briefly summarize the method, which has since been vastly extended so that it can be applied to a large class of linear 13 and nonlinear elliptic and parabolic equations.

### T3. Formula / identity · PDF p.498-500 · `medium`

Integrating this by parts (the first term with respect to t and the second with respect to x) one obtains the following formulation: R 1 + 1 u∂ t φ + 1 R 1 + 1 u 2 ∂ x φ = 0 0 (R 1 + 1). ∀ φ ∈ C ∞ It can be shown that, under additional conditions called entropy conditions, the IVP for the Burgers equation admits a unique generalized solution that is global : that is, valid for every t ∈ R.


## Mathematical concept inventory

- **regularity theory — regularity 理论** · PDF p.499
- **generalized — generalized** · PDF p.499
- **function — 函数** · PDF p.499
- **par- — par** · PDF p.499
- **tial — tial** · PDF p.499
- **entropy conditions — entropy conditions** · PDF p.499
- **global — 整体** · PDF p.499
- **strictly hyperbolic — strictly hyperbolic** · PDF p.499
- **weak solution — weak 解** · PDF p.499
- **weak — weak** · PDF p.499

## Expanded source cross-references

### R1. The Euler and Navier-Stokes Equations (III.23)

- **Chinese title:** 欧拉方程与纳维-斯托克斯方程
- **Graph node:** `concept-navier-stokes`
- **Occurrences:** 1
- **Evidence PDF pages:** 500
> Partial Differential Equations for the navier-stokes equations [III.23]. The great advantage of the compactness method (and its mod-


## Verification boundary

Definition sentences, theory statements, and concept markers come from the PDF text layer; formulae are transcribed from math-font and geometric information. Every item retains a PDF page and confidence flag. Complex matrices, fractions, radicals, scripts, and multiline expressions should still be checked against the source PDF.

<!-- MATH-CONTENT:END -->
