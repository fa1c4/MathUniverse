---
id: section-field-partial-differential-equations-2-4-the-cauchy-kovalevskaya-theorem-fb803ae
lang: en
name: The Cauchy-Kovalevskaya Theorem
name_other: 柯西–柯瓦列夫斯卡娅定理
name_cn: 柯西–柯瓦列夫斯卡娅定理
name_en: The Cauchy-Kovalevskaya Theorem
kind: section
kind_label: Source section
branch: dynamics-pde
branch_name: Differential Equations & Dynamics
summary: Within “Partial Differential Equations,” this section situates a major result or conjecture and its role in the surrounding
  theory for “The Cauchy-Kovalevskaya Theorem.” It is indexed as part of Differential Equations & Dynamics and connected to
  the source hierarchy and every explicit cross-reference detected in the book.
summary_cn: 本节围绕“柯西–柯瓦列夫斯卡娅定理”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“偏微分方程”以及微分方程与动力系统知识体系中的位置。
summary_en: Within “Partial Differential Equations,” this section situates a major result or conjecture and its role in the
  surrounding theory for “The Cauchy-Kovalevskaya Theorem.” It is indexed as part of Differential Equations & Dynamics and
  connected to the source hierarchy and every explicit cross-reference detected in the book.
intuition: ''
objects:
- finite speed of
- propagation
- spacelike hypersurface
- ill-posed
- well-posed
key_ideas: []
questions:
- Do solutions exist and are they unique?
- Is long-term behavior stable?
- When do singularities or chaos appear?
section: IV.12 §2.4
book_page: 467
book_page_end: 468
pdf_page: 490
pdf_page_end: 491
author: Sergiu Klainerman
status: null
status_cn: null
status_en: null
level: 4
value: 1.9200000000000002
color: '#fb923c'
keywords:
- 柯西–柯瓦列夫斯卡娅定理
- The Cauchy-Kovalevskaya Theorem
- IV.12 §2.4
- 偏微分方程
- Partial Differential Equations
- finite speed of
- propagation
- spacelike hypersurface
- ill-posed
- well-posed
source_synopsis_en: ''
outline: []
parent: section-field-partial-differential-equations-2-general-equations-59a8417
parent_article: field-partial-differential-equations
content_status: deep-source-theory-card
translation_quality: curated
source_kind: theorem
source_sha256: 0eb900ec6982642602c1c5efd6d5d694eedb540d31100739d8d1d2dbe2bebbb0
source_character_count: 5056
content_path: en/dynamics-pde/section-field-partial-differential-equations-2-4-the-cauchy-kovalevskaya-theorem-fb803ae.md
relations:
- target: section-field-partial-differential-equations-2-general-equations-59a8417
  type: belongs_to
  label: belongs to
  note: The Cauchy-Kovalevskaya Theorem is a source-section node nested under General Equations.
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: section-article-i-3-some-fundamental-mathematical-definitions-5-6-holomorphic-functions-bc85223
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from The Cauchy-Kovalevskaya Theorem to Holomorphic Functions (I.3 §5.6); 1 occurrence(s)
    are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 491
  count: 1
  evidence_en:
  - unless they are identically zero (see some fundamental mathematical definitions [I.3 §5.6]). Therefore, it is impossible
    to discuss the wave equation properly
math_content_version: 0.5.0
source_catalog_id: section-field-partial-differential-equations-2-4-the-cauchy-kovalevskaya-theorem-fb803ae
definition_count: 4
theory_statement_count: 7
formula_count: 11
concept_marker_count: 5
expanded_reference_count: 1
formula_confidence:
  medium: 1
  high: 9
  low: 1
---

# The Cauchy-Kovalevskaya Theorem

> 中文：**柯西–柯瓦列夫斯卡娅定理**

## Overview

Within “Partial Differential Equations,” this section situates a major result or conjecture and its role in the surrounding theory for “The Cauchy-Kovalevskaya Theorem.” It is indexed as part of Differential Equations & Dynamics and connected to the source hierarchy and every explicit cross-reference detected in the book.

## Knowledge-map coordinates

- Type: **Source section**
- Branch: **Differential Equations & Dynamics**
- Source location: **IV.12 §2.4**
- Printed page: **467**
- PDF page: **490**
- Author: **Sergiu Klainerman**
- Parent article: **Partial Differential Equations** / 偏微分方程

## Guiding questions

- Do solutions exist and are they unique?
- Is long-term behavior stable?
- When do singularities or chaos appear?

## Direct connections

- **belongs to** → **General Equations**: The Cauchy-Kovalevskaya Theorem is a source-section node nested under General Equations.
- **book cross-reference** → **Holomorphic Functions**: The source explicitly points from The Cauchy-Kovalevskaya Theorem to Holomorphic Functions (1 aggregated occurrence).

## Provenance and scope

This is an original structural synopsis based on the source hierarchy, page coordinates, and explicit cross-references. It is not a reproduction or paragraph-by-paragraph translation of the book.

<!-- MATH-CONTENT:START -->

# The Cauchy-Kovalevskaya Theorem: complete mathematical theory card

> 中文: **The Cauchy-Kovalevskaya Theorem**

## Source and coverage

- **Source location:** IV.12 §2.4
- **Branch:** dynamics-pde
- **Definition statements:** 4
- **Theory statements:** 7
- **Formulae:** 11
- **Concept markers:** 5
- **Explicit references:** 1

## Rigorous definitions and definitional statements

### D1. finite speed of

- **Chinese term:** 有限 speed
- **Evidence:** PDF p.490-491; confidence `medium`

A fundamental feature of this equation is finite speed of propagation, which means, roughly speaking, that if at some time t a solution u is zero outside some bounded set, then the same must be true at all later times.

### D2. Definition 2

- **Chinese term:** Definition 2
- **Evidence:** PDF p.490-491; confidence `medium`

This means a hypersurface ψ(t, x) = 0 such that at every point p = (t 0, x 0) that belongs to it the normal vector at p lies inside the light cone (either in the future direction or in the past direction).

### D3. well-posed

- **Chinese term:** well-posed
- **Evidence:** PDF p.490-491; confidence `medium`

A given problem for a PDE is said to be well-posed if both existence and uniqueness of solutions can be established for arbitrary data that belongs to a specified large space of functions, which includes the class of smooth functions.

### D4. ill-posed

- **Chinese term:** ill-posed
- **Evidence:** PDF p.490-491; confidence `high`

A problem that is not well-posed is called ill-posed.


## Formulae and mathematical expressions

Formulae are transcribed from the PDF math fonts, script positions, and layout into Markdown LaTeX. Each item retains its Unicode source transcription, page, and confidence; `low` and `medium` items should be checked against the source page. Formula candidates that are incomplete or contain mixed prose are retained as plain-text source fragments instead of being sent to the math renderer.

### F1. equation-or-identity · PDF p.491 · `medium`

$$
\psi (t, x) = 0 \text{such that} at \text{every} point p = (t_{0}, x_{0})
$$

- **Source transcription:** `ψ(t, x) = 0 such that at every point p = (t0, x0)`
- **Context:** Branches of Mathematics a spacelike hypersurface. This means a hypersurface belongs to it the normal vector at p lies inside the light cone (either in the future direction or in the past
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F2. mathematical-expression · PDF p.491 · `high`

$$
|\partial _{i}\psi (p)|^{2}
$$

- **Source transcription:** `|∂iψ(p)|2`
- **Context:** d \sum |∂tψ(p)| >.
- **Transcription note:** clean mathematical typography

### F3. inequality · PDF p.491 · `high`

$$
|\partial _{t}\psi (p)| >_{i = 1}
$$

- **Source transcription:** `|∂tψ(p)| >i=1`
- **Context:** \sum |∂iψ(p)|2 This condition is clearly satisfied by a hyperplane of the form t = t0, but any other hypersurface close to this
- **Transcription note:** clean mathematical typography

### F4. mathematical-expression · PDF p.491 · `high`

$$
C_{\alpha \alpha}(x -x_{0})^{\alpha}
$$

- **Source transcription:** `αCα(x -x0)α`
- **Context:** lyticity assumptions, the following straightforward way of finding solutions works: look for a formal expansion of the kind u(x) = constants Cα recursively from simple algebraic formu-
- **Transcription note:** clean mathematical typography

### F5. equation-or-identity · PDF p.491 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
u(x) =
```

- **Source transcription:** `u(x) =`
- **Context:** of finding solutions works: look for a formal expansion αCα(x -x0)α by determining the constants Cα recursively from simple algebraic formulas arising from the equation and initial conditions on
- **Transcription note:** expression appears truncated

### F6. equation-or-identity · PDF p.491 · `high`

$$
t = t_{0}
$$

- **Source transcription:** `t = t0`
- **Context:** form t = t0, but any other hypersurface close to this
- **Transcription note:** clean mathematical typography

### F7. inequality · PDF p.491 · `high`

$$
|\partial _{t}\psi (p)| <_{i = 1}
$$

- **Source transcription:** `|∂tψ(p)| <i=1`
- **Context:** \sum |∂iψ(p)|2 That is, we cannot, for general non-real-analytic initial conditions, find a solution of the IVP. An example of a
- **Transcription note:** clean mathematical typography

### F8. mathematical-expression · PDF p.491 · `high`

$$
x_{0} \in H.
$$

- **Source transcription:** `x0 ∈H.`
- **Context:** H. More precisely, the theorem ensures that the naive expansion obtained in this way converges in a small It turns out, however, that the analyticity conditions required by the CK theorem are much too restrictive,
- **Transcription note:** clean mathematical typography

### F9. equation-or-identity · PDF p.491 · `high`

$$
□u = 0.
$$

- **Source transcription:** `□u = 0.`
- **Context:** apparent when we consider the wave equation □u = 0.
- **Transcription note:** clean mathematical typography

### F10. equation-or-identity · PDF p.491 · `high`

$$
u|_{H} = u_{0}, n[u]|_{H} = u_{1}
$$

- **Source transcription:** `u|H = u0, n[u]|H = u1`
- **Context:** u|H = u0, n[u]|H = u1, for arbitrary smooth initial
- **Transcription note:** clean mathematical typography

### F11. mathematical-expression · PDF p.491 · `high`

$$
\mathbb{R}^{d + 1}
$$

- **Source transcription:** `Rd+1`
- **Context:** equation □u = 0 in Rd+1has a unique solution for
- **Transcription note:** clean mathematical typography


## Theorems, propositions, and theory statements

### T1. Theorem · PDF p.490-491 · `high`

The answer is yes, provided that we restrict ourselves to the real-analytic situation, which is covered by an appropriate extension of the Cauchy-Kovalevskaya theorem.

### T2. Theorem · PDF p.490-491 · `high`

Theorem (Cauchy-Kovalevskaya (CK)).

### T3. Theorem · PDF p.490-491 · `high`

In the special case of linear equations, an important companion theorem, due to Holmgren, asserts that the analytic solution given by the CK theorem is unique in the class of all smooth solutions and smooth noncharacteristic hypersurfaces H.

### T4. Theorem · PDF p.490-491 · `high`

The CK theorem shows that, given the noncharacteristic condition and the analyticity assumptions, the following straightforward way of finding solutions works: look for a formal expansion α C α (x - x 0) α by determining the of the kind u(x) = constants C α recursively from simple algebraic formulas arising from the equation and initial conditions on H.

### T5. Theorem · PDF p.490-491 · `high`

More precisely, the theorem ensures that the naive expansion obtained in this way converges in a small neighborhood of x 0 ∈H.

### T6. Theorem · PDF p.490-491 · `high`

It turns out, however, that the analyticity conditions required by the CK theorem are much too restrictive, and therefore the apparent generality of the result is misleading.

### T7. Theory statement · PDF p.490-491 · `medium`

But this, according to our heuristic principle (which can easily be made rigorous in this case), must be real analytic everywhere in the interior of B, contradicting our assumptions about the initial data.


## Mathematical concept inventory

- **finite speed of — 有限 speed** · PDF p.491
- **propagation — propagation** · PDF p.491
- **spacelike hypersurface — spacelike hypersurface** · PDF p.491
- **ill-posed — ill-posed** · PDF p.491
- **well-posed — well-posed** · PDF p.490

## Expanded source cross-references

### R1. Holomorphic Functions (I.3 §5.6)

- **Chinese title:** Holomorphic Functions
- **Graph node:** `section-article-i-3-some-fundamental-mathematical-definitions-5-6-holomorphic-functions-bc85223`
- **Occurrences:** 1
- **Evidence PDF pages:** 491
> unless they are identically zero (see some fundamental mathematical definitions [I.3 §5.6]). Therefore, it is impossible to discuss the wave equation properly


## Verification boundary

Definition sentences, theory statements, and concept markers come from the PDF text layer; formulae are transcribed from math-font and geometric information. Every item retains a PDF page and confidence flag. Complex matrices, fractions, radicals, scripts, and multiline expressions should still be checked against the source PDF.

<!-- MATH-CONTENT:END -->
