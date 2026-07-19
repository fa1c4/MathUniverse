---
id: section-concept-variational-methods-2-3-systems-8af318e
lang: en
name: Systems
name_other: 系统
name_cn: 系统
name_en: Systems
kind: section
kind_label: Source section
branch: analysis
branch_name: Analysis
summary: Within “Variational Methods,” this section develops the topic's definitions, questions, examples, and conceptual
  relationships for “Systems.” It is indexed as part of Analysis and connected to the source hierarchy and every explicit
  cross-reference detected in the book.
summary_cn: 本节围绕“系统”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“变分方法”以及分析知识体系中的位置。
summary_en: Within “Variational Methods,” this section develops the topic's definitions, questions, examples, and conceptual
  relationships for “Systems.” It is indexed as part of Analysis and connected to the source hierarchy and every explicit
  cross-reference detected in the book.
intuition: ''
objects:
- Christoffel symbols
- geodesics
- lengthminimizing curves are geodesics
key_ideas: []
questions:
- Does a limit exist?
- Can error be controlled?
- What does the spectrum of a function or operator reveal?
section: III.94 §2.3
book_page: 311
book_page_end: 312
pdf_page: 334
pdf_page_end: 335
author: Lawrence C. Evans
status: null
status_cn: null
status_en: null
level: 4
value: 1.9200000000000002
color: '#fb7185'
keywords:
- 系统
- Systems
- III.94 §2.3
- 变分方法
- Variational Methods
- Christoffel symbols
- geodesics
- lengthminimizing curves are geodesics
source_synopsis_en: ''
outline: []
parent: section-concept-variational-methods-2-one-dimensional-problems-0391947
parent_article: concept-variational-methods
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: e72608d8d31df2b0fce5af1c6688404357300766be897db3349d6e902af90dd7
source_character_count: 1587
content_path: en/analysis/section-concept-variational-methods-2-3-systems-8af318e.md
relations:
- target: section-concept-variational-methods-2-one-dimensional-problems-0391947
  type: belongs_to
  label: belongs to
  note: Systems is a source-section node nested under One-Dimensional Problems.
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: section-article-i-3-some-fundamental-mathematical-definitions-6-10-riemannian-metrics-47fe301
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Systems to Riemannian Metrics (I.3 §6.10); 1 occurrence(s) are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 334
  count: 1
  evidence_en:
  - so that F[ u ] is the length of the curve u in the riemannian metric [I.3 §6.10] determined by the g ij . When u 0 is
    a curve of constant unit speed, the Euler-Lagrange
math_content_version: 0.5.0
source_catalog_id: section-concept-variational-methods-2-3-systems-8af318e
definition_count: 1
theory_statement_count: 1
formula_count: 15
concept_marker_count: 4
expanded_reference_count: 1
formula_confidence:
  high: 6
  low: 9
---

# Systems

> 中文：**系统**

## Overview

Within “Variational Methods,” this section develops the topic's definitions, questions, examples, and conceptual relationships for “Systems.” It is indexed as part of Analysis and connected to the source hierarchy and every explicit cross-reference detected in the book.

## Knowledge-map coordinates

- Type: **Source section**
- Branch: **Analysis**
- Source location: **III.94 §2.3**
- Printed page: **311**
- PDF page: **334**
- Author: **Lawrence C. Evans**
- Parent article: **Variational Methods** / 变分方法

## Guiding questions

- Does a limit exist?
- Can error be controlled?
- What does the spectrum of a function or operator reveal?

## Direct connections

- **belongs to** → **One-Dimensional Problems**: Systems is a source-section node nested under One-Dimensional Problems.
- **book cross-reference** → **Riemannian Metrics**: The source explicitly points from Systems to Riemannian Metrics (1 aggregated occurrence).

## Provenance and scope

This is an original structural synopsis based on the source hierarchy, page coordinates, and explicit cross-references. It is not a reproduction or paragraph-by-paragraph translation of the book.

<!-- MATH-CONTENT:START -->

# Systems: complete mathematical theory card

> 中文: **Systems**

## Source and coverage

- **Source location:** III.94 §2.3
- **Branch:** analysis
- **Definition statements:** 1
- **Theory statements:** 1
- **Formulae:** 15
- **Concept markers:** 4
- **Explicit references:** 1

## Rigorous definitions and definitional statements

### D1. geodesics

- **Chinese term:** geodesics
- **Evidence:** PDF p.334-335; confidence `medium`

Solutions of this system of ordinary differential equations are called geodesics.


## Formulae and mathematical expressions

Formulae are transcribed from the PDF math fonts, script positions, and layout into Markdown LaTeX. Each item retains its Unicode source transcription, page, and confidence; `low` and `medium` items should be checked against the source page. Formula candidates that are incomplete or contain mixed prose are retained as plain-text source fragments instead of being sent to the math renderer.

### F1. equation-or-identity · PDF p.334 · `high`

$$
F[u] = L(u^{\\text{prime}}, u, x) dx,
$$

- **Source transcription:** `F[u] =L(u′, u, x) dx,`
- **Context:** 0= -W ′(u0), Systems (5) I
- **Transcription note:** clean mathematical typography

### F2. mathematical-expression · PDF p.334 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
-(L_{v k} (u\frac{′}{0}, u_{0}, x))^{′} + L_{z k} (u^{′}
```

- **Source transcription:** `-(Lvk(u0′, u0, x))′ + Lzk(u′`
- **Context:** (5) I 0, u0, x) = 0, (6)
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F3. equation-or-identity · PDF p.334 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
,_{0} u_{0}, x) = 0,
```

- **Source transcription:** `0, u0, x) = 0,`
- **Context:** 0, u0, x))′ + Lzk(u′ -(Lvk(u′ (6) 0, u0, x). These equations form
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F4. mathematical-expression · PDF p.334 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
,_{0} u_{0}, x)
```

- **Source transcription:** `0, u0, x)`
- **Context:** 0, u0, x) = 0, (6) 0,..., um 0).
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F5. mathematical-expression · PDF p.334 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
g_{ij} (z)v^{i}v^{j})^{1 / 2} ,
```

- **Source transcription:** `gij(z)vivj)1/2,`
- **Context:** m \sum L(v, z, x) = (i,j=1
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F6. equation-or-identity · PDF p.334 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
L(v, z, x) = (_{i,j = 1}
```

- **Source transcription:** `L(v, z, x) = (i,j=1`
- **Context:** \sum gij(z)vivj)1/2, m
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F7. equation-or-identity · PDF p.334 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
)_{0}^{′}(u\frac{j}{0})^{′} = 0
```

- **Source transcription:** `0)′(uj0)′ = 0`
- **Context:** \sum 0)′′ + (uk Γk
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F8. mathematical-expression · PDF p.334 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
)_{0}^{′′} +
```

- **Source transcription:** `0)′′ +`
- **Context:** m \sum 0)′ = 0 0)′(uj
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F9. mathematical-expression · PDF p.334 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
(u^{k}
```

- **Source transcription:** `(uk`
- **Context:** 0)′ = 0 0)′(uj Γk ij(ui
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F10. mathematical-expression · PDF p.334 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
(u_{ij}^{i}
```

- **Source transcription:** `ij(ui`
- **Context:** (uk Γk (k = 1,..., m) i,j=1
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F11. equation-or-identity · PDF p.334 · `high`

$$
(k = 1,..., m)
$$

- **Source transcription:** `(k = 1,..., m)`
- **Context:** Γk ij(ui i,j=1 ij, called Christoffel symbols,
- **Transcription note:** clean mathematical typography

### F12. equation-or-identity · PDF p.334 · `high`

$$
i,j=1
$$

- **Source transcription:** `i,j=1`
- **Context:** ij(ui (k = 1,..., m) ij, called Christoffel symbols,
- **Transcription note:** clean mathematical typography

### F13. mathematical-expression · PDF p.335 · `high`

$$
m_{2}|v|^{2} -W(z),
$$

- **Source transcription:** `2m|v|2 -W(z),`
- **Context:** called geodesics. Thus, we have deduced that lengthminimizing curves are geodesics. A physical example is L(v, z, x) =1 for which the Euler-Lagrange equation is
- **Transcription note:** clean mathematical typography

### F14. equation-or-identity · PDF p.335 · `high`

$$
L(v, z, x) =^{1}
$$

- **Source transcription:** `L(v, z, x) =1`
- **Context:** minimizing curves are geodesics. 2m|v|2 -W(z), for which the Euler-Lagrange equation is mu′′
- **Transcription note:** clean mathematical typography

### F15. equation-or-identity · PDF p.335 · `high`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
= -\nabla _{0}W(u_{0}).
```

- **Source transcription:** `0= -∇W(u0).`
- **Context:** for which the Euler-Lagrange equation is mu′′ This is Newton’s second law of motion for a particle in Rmmoving under the influence of the potential
- **Transcription note:** clean mathematical typography


## Theorems, propositions, and theory statements

### T1. Theory statement · PDF p.334-335 · `high`

This is Newton’s second law of motion for a particle in R m moving under the influence of the potential energy W.


## Mathematical concept inventory

- **Christoffel symbols — Christoffel symbols** · PDF p.334
- **geodesics — geodesics** · PDF p.335
- **length- — length** · PDF p.335
- **minimizing curves are geodesics — minimizing 曲线是 geodesics** · PDF p.335

## Expanded source cross-references

### R1. Riemannian Metrics (I.3 §6.10)

- **Chinese title:** Riemannian Metrics
- **Graph node:** `section-article-i-3-some-fundamental-mathematical-definitions-6-10-riemannian-metrics-47fe301`
- **Occurrences:** 1
- **Evidence PDF pages:** 334
> so that F[u] is the length of the curve u in the riemannian metric [I.3 §6.10] determined by the g ij. When u 0 is a curve of constant unit speed, the Euler-Lagrange


## Verification boundary

Definition sentences, theory statements, and concept markers come from the PDF text layer; formulae are transcribed from math-font and geometric information. Every item retains a PDF page and confidence flag. Complex matrices, fractions, radicals, scripts, and multiline expressions should still be checked against the source PDF.

<!-- MATH-CONTENT:END -->
