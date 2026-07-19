---
id: section-concept-waves-solitons-2-2-split-stepping-11b7518
lang: en
name: Split-Stepping
name_other: 分步法
name_cn: 分步法
name_en: Split-Stepping
kind: section
kind_label: Source section
branch: dynamics-pde
branch_name: Differential Equations & Dynamics
summary: Within “Linear and Nonlinear Waves and Solitons,” this section develops the topic's definitions, questions, examples,
  and conceptual relationships for “Split-Stepping.” It is indexed as part of Differential Equations & Dynamics and connected
  to the source hierarchy and every explicit cross-reference detected in the book.
summary_cn: 本节围绕“分步法”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“线性与非线性波、孤子”以及微分方程与动力系统知识体系中的位置。
summary_en: Within “Linear and Nonlinear Waves and Solitons,” this section develops the topic's definitions, questions, examples,
  and conceptual relationships for “Split-Stepping.” It is indexed as part of Differential Equations & Dynamics and connected
  to the source hierarchy and every explicit cross-reference detected in the book.
intuition: ''
objects:
- Trotter
- product formula
- splitstepping
key_ideas: []
questions:
- Do solutions exist and are they unique?
- Is long-term behavior stable?
- When do singularities or chaos appear?
section: III.49 §2.2
book_page: 237
book_page_end: 237
pdf_page: 260
pdf_page_end: 260
author: Richard S. Palais
status: null
status_cn: null
status_en: null
level: 4
value: 1.9200000000000002
color: '#fb923c'
keywords:
- 分步法
- Split-Stepping
- III.49 §2.2
- 线性与非线性波、孤子
- Linear and Nonlinear Waves and Solitons
- Trotter
- product formula
- splitstepping
source_synopsis_en: ''
outline: []
parent: section-concept-waves-solitons-2-the-korteweg-de-vries-equation-a8a4f71
parent_article: concept-waves-solitons
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: 22b5aa8a9436695d4ee9c3cc39bebe414b94b9d38c0d5bff5766c4244ea17cf7
source_character_count: 2054
content_path: en/dynamics-pde/section-concept-waves-solitons-2-2-split-stepping-11b7518.md
relations:
- target: section-concept-waves-solitons-2-the-korteweg-de-vries-equation-a8a4f71
  type: belongs_to
  label: belongs to
  note: Split-Stepping is a source-section node nested under The Korteweg-de Vries Equation.
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
math_content_version: 0.5.0
source_catalog_id: section-concept-waves-solitons-2-2-split-stepping-11b7518
definition_count: 1
theory_statement_count: 1
formula_count: 9
concept_marker_count: 4
expanded_reference_count: 0
formula_confidence:
  high: 7
  low: 2
---

# Split-Stepping

> 中文：**分步法**

## Overview

Within “Linear and Nonlinear Waves and Solitons,” this section develops the topic's definitions, questions, examples, and conceptual relationships for “Split-Stepping.” It is indexed as part of Differential Equations & Dynamics and connected to the source hierarchy and every explicit cross-reference detected in the book.

## Knowledge-map coordinates

- Type: **Source section**
- Branch: **Differential Equations & Dynamics**
- Source location: **III.49 §2.2**
- Printed page: **237**
- PDF page: **260**
- Author: **Richard S. Palais**
- Parent article: **Linear and Nonlinear Waves and Solitons** / 线性与非线性波、孤子

## Guiding questions

- Do solutions exist and are they unique?
- Is long-term behavior stable?
- When do singularities or chaos appear?

## Direct connections

- **belongs to** → **The Korteweg-de Vries Equation**: Split-Stepping is a source-section node nested under The Korteweg-de Vries Equation.

## Provenance and scope

This is an original structural synopsis based on the source hierarchy, page coordinates, and explicit cross-references. It is not a reproduction or paragraph-by-paragraph translation of the book.

<!-- MATH-CONTENT:START -->

# Split-Stepping: complete mathematical theory card

> 中文: **Split-Stepping**

## Source and coverage

- **Source location:** III.49 §2.2
- **Branch:** dynamics-pde
- **Definition statements:** 1
- **Theory statements:** 1
- **Formulae:** 9
- **Concept markers:** 4
- **Explicit references:** 0

## Rigorous definitions and definitional statements

### D1. product formula

- **Chinese term:** product 公式
- **Evidence:** PDF p.260; confidence `high`

In the pure-mathematics community it is usually called the Trotter product formula, while in the applied-mathematics and numerical-analysis communities it is called splitstepping.


## Formulae and mathematical expressions

Formulae are transcribed from the PDF math fonts, script positions, and layout into Markdown LaTeX. Each item retains its Unicode source transcription, page, and confidence; `low` and `medium` items should be checked against the source page. Formula candidates that are incomplete or contain mixed prose are retained as plain-text source fragments instead of being sent to the math renderer.

### F1. equation-or-identity · PDF p.260 · `high`

$$
u_{t} = -uu_{x} -u_{xxx}
$$

- **Source transcription:** `ut = -uux -uxxx`
- **Context:** ut = -uux -uxxx. Why is it that this equation gives
- **Transcription note:** clean mathematical typography

### F2. mathematical-expression · PDF p.260 · `high`

$$
u -u_{xxx} \Delta t
$$

- **Source transcription:** `u -uxxxΔt`
- **Context:** t + Δt, you first change u to u -uxxxΔt, as would be
- **Transcription note:** clean mathematical typography

### F3. mathematical-expression · PDF p.260 · `high`

$$
t + \Delta t
$$

- **Source transcription:** `t + Δt`
- **Context:** t + Δt, you first change u to u -uxxxΔt, as would be
- **Transcription note:** clean mathematical typography

### F4. equation-or-identity · PDF p.260 · `high`

$$
u_{t} = -u_{xxx}
$$

- **Source transcription:** `ut = -uxxx`
- **Context:** required by the equation ut = -uxxx, and then you
- **Transcription note:** clean mathematical typography

### F5. mathematical-expression · PDF p.260 · `high`

$$
u -u_{xxx} \Delta t -uu_{x}\Delta t
$$

- **Source transcription:** `u -uxxxΔt -uuxΔt`
- **Context:** required by the equation ut = -uxxx, and then you later, Zabusky and Kruskal reexamined the FPU results in a famous paper in which they showed that the FPU change required by the equation ut = -uux. To work
- **Transcription note:** clean mathematical typography

### F6. equation-or-identity · PDF p.260 · `high`

$$
u_{t} = -uu_{x}
$$

- **Source transcription:** `ut = -uux`
- **Context:** change required by the equation ut = -uux. To work
- **Transcription note:** clean mathematical typography

### F7. mathematical-expression · PDF p.260 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
-t)^{- 1}
```

- **Source transcription:** `-t)-1`
- **Context:** ux) blows up like the function (TB -t)-1, while at the
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F8. mathematical-expression · PDF p.260 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
-t)^{- 5} .
```

- **Source transcription:** `-t)-5.`
- **Context:** same place uxxx blows up like the function (TB -t)-5.
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F9. equation-or-identity · PDF p.260 · `high`

$$
u(x, t) = f(x -ct)
$$

- **Source transcription:** `u(x, t) = f(x -ct)`
- **Context:** u(x, t) = f(x -ct) into KdV, obtaining the ordinary
- **Transcription note:** clean mathematical typography


## Theorems, propositions, and theory statements

### T1. Formula / identity · PDF p.260 · `medium`

In the pure-mathematics community it is usually called the Trotter product formula, while in the applied-mathematics and numerical-analysis communities it is called splitstepping.


## Mathematical concept inventory

- **Trotter — Trotter** · PDF p.260
- **product formula — product 公式** · PDF p.260
- **split- — split** · PDF p.260
- **stepping — stepping** · PDF p.260

## Expanded source cross-references

No explicit bracketed cross-reference was detected in this source interval.

## Verification boundary

Definition sentences, theory statements, and concept markers come from the PDF text layer; formulae are transcribed from math-font and geometric information. Every item retains a PDF page and confidence flag. Complex matrices, fractions, radicals, scripts, and multiline expressions should still be checked against the source PDF.

<!-- MATH-CONTENT:END -->
