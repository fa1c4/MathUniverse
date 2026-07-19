---
id: section-field-dynamics-1-5-chaotic-behavior-bb0fd11
lang: en
name: Chaotic Behavior
name_other: 混沌行为
name_cn: 混沌行为
name_en: Chaotic Behavior
kind: section
kind_label: Source section
branch: dynamics-pde
branch_name: Differential Equations & Dynamics
summary: Within “Dynamics,” this section develops the topic's definitions, questions, examples, and conceptual relationships
  for “Chaotic Behavior.” It is indexed as part of Differential Equations & Dynamics and connected to the source hierarchy
  and every explicit cross-reference detected in the book.
summary_cn: 本节围绕“混沌行为”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“动力系统”以及微分方程与动力系统知识体系中的位置。
summary_en: Within “Dynamics,” this section develops the topic's definitions, questions, examples, and conceptual relationships
  for “Chaotic Behavior.” It is indexed as part of Differential Equations & Dynamics and connected to the source hierarchy
  and every explicit cross-reference detected in the book.
intuition: ''
objects:
- strange attractors
- attractor
- fractal
- Lorenz at tractor
- interval arithmetic
key_ideas: []
questions:
- Do solutions exist and are they unique?
- Is long-term behavior stable?
- When do singularities or chaos appear?
section: IV.14 §1.5
book_page: 495
book_page_end: 497
pdf_page: 518
pdf_page_end: 520
author: Bodil Branner
status: null
status_cn: null
status_en: null
level: 4
value: 1.9200000000000002
color: '#fb923c'
keywords:
- 混沌行为
- Chaotic Behavior
- IV.14 §1.5
- 动力系统
- Dynamics
- strange attractors
- attractor
- fractal
- Lorenz at tractor
- interval arithmetic
source_synopsis_en: ''
outline: []
parent: section-field-dynamics-1-introduction-ad94eaa
parent_article: field-dynamics
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: df7667c296991f6b3851c3087d6461a8b909d1cf5ce5e4ff99f7682a2e64319a
source_character_count: 5809
content_path: en/dynamics-pde/section-field-dynamics-1-5-chaotic-behavior-bb0fd11.md
relations:
- target: section-field-dynamics-1-introduction-ad94eaa
  type: belongs_to
  label: belongs to
  note: Chaotic Behavior is a source-section node nested under Introduction.
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
math_content_version: 0.5.0
source_catalog_id: section-field-dynamics-1-5-chaotic-behavior-bb0fd11
definition_count: 1
theory_statement_count: 0
formula_count: 11
concept_marker_count: 7
expanded_reference_count: 0
formula_confidence:
  low: 2
  high: 9
---

# Chaotic Behavior

> 中文：**混沌行为**

## Overview

Within “Dynamics,” this section develops the topic's definitions, questions, examples, and conceptual relationships for “Chaotic Behavior.” It is indexed as part of Differential Equations & Dynamics and connected to the source hierarchy and every explicit cross-reference detected in the book.

## Knowledge-map coordinates

- Type: **Source section**
- Branch: **Differential Equations & Dynamics**
- Source location: **IV.14 §1.5**
- Printed page: **495**
- PDF page: **518**
- Author: **Bodil Branner**
- Parent article: **Dynamics** / 动力系统

## Guiding questions

- Do solutions exist and are they unique?
- Is long-term behavior stable?
- When do singularities or chaos appear?

## Direct connections

- **belongs to** → **Introduction**: Chaotic Behavior is a source-section node nested under Introduction.

## Provenance and scope

This is an original structural synopsis based on the source hierarchy, page coordinates, and explicit cross-references. It is not a reproduction or paragraph-by-paragraph translation of the book.

<!-- MATH-CONTENT:START -->

# Chaotic Behavior: complete mathematical theory card

> 中文: **Chaotic Behavior**

## Source and coverage

- **Source location:** IV.14 §1.5
- **Branch:** dynamics-pde
- **Definition statements:** 1
- **Theory statements:** 0
- **Formulae:** 11
- **Concept markers:** 7
- **Explicit references:** 0

## Rigorous definitions and definitional statements

### D1. attractor

- **Chinese term:** attractor
- **Evidence:** PDF p.518-520; confidence `high`

A set A is called an attractor if all orbits that start in A stay in A and if all orbits through nearby points get closer and closer to A.


## Formulae and mathematical expressions

Formulae are transcribed from the PDF math fonts, script positions, and layout into Markdown LaTeX. Each item retains its Unicode source transcription, page, and confidence; `low` and `medium` items should be checked against the source page. Formula candidates that are incomplete or contain mixed prose are retained as plain-text source fragments instead of being sent to the math renderer.

### F1. mathematical-expression · PDF p.519 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
[0, 1)
```

- **Source transcription:** `[0, 1)`
- **Context:** val [0, 1), and let F be the function that doubles a num-
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F2. equation-or-identity · PDF p.519 · `high`

$$
F(x) = 2x
$$

- **Source transcription:** `F(x) = 2x`
- **Context:** ber and reduces it modulo 1. That is, F(x) = 2x when
- **Transcription note:** clean mathematical typography

### F3. inequality · PDF p.519 · `high`

$$
0 \le x <\frac{1}{2}\text{and} F(x) = 2x -1 when 1
$$

- **Source transcription:** `0 ⩽x <12and F(x) = 2x -1 when 1`
- **Context:** val [0, 1), and let F be the function that doubles a number and reduces it modulo 1. That is, F(x) = 2x when 2⩽x < 1. Let x0 be a number in X and let its iterates be x1 = F(x0),
- **Transcription note:** clean mathematical typography

### F4. inequality · PDF p.519 · `high`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
\le _{2}x < 1. Let x_{0}
```

- **Source transcription:** `2⩽x < 1. Let x0`
- **Context:** 0 ⩽x <1 2and F(x) = 2x -1 when 1 be a number in X and let its iterates be x1 = F(x0), x2 = F(x1), and so on. Then xk is the fractional part of
- **Transcription note:** clean mathematical typography

### F5. equation-or-identity · PDF p.519 · `high`

$$
x_{1} = F(x_{0}),
$$

- **Source transcription:** `x1 = F(x0),`
- **Context:** be a number in X and let its iterates be x1 = F(x0),
- **Transcription note:** clean mathematical typography

### F6. equation-or-identity · PDF p.519 · `high`

$$
x_{2} = F(x_{1})
$$

- **Source transcription:** `x2 = F(x1)`
- **Context:** x2 = F(x1), and so on. Then xk is the fractional part of
- **Transcription note:** clean mathematical typography

### F7. mathematical-expression · PDF p.519 · `high`

$$
F(x_{0})
$$

- **Source transcription:** `F(x0)`
- **Context:** To obtain F(x0), we have to take the fractional part
- **Transcription note:** clean mathematical typography

### F8. equation-or-identity · PDF p.519 · `high`

$$
x_{1} = 0.10100010100111...
$$

- **Source transcription:** `x1 = 0.10100010100111...`
- **Context:** gives us x1 = 0.10100010100111.... Repeating the
- **Transcription note:** clean mathematical typography

### F9. equation-or-identity · PDF p.519 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
x_{2} = 0.0100010100111 . . . , x_{3} =
```

- **Source transcription:** `x2 = 0.0100010100111..., x3 =`
- **Context:** process we find that x2 = 0.0100010100111..., x3 =
- **Transcription note:** expression appears truncated

### F10. equation-or-identity · PDF p.519 · `high`

$$
x_{10} = 0.00111... \text{and} x^{\\text{prime}}
$$

- **Source transcription:** `x10 = 0.00111... and x′`
- **Context:** 0, then their respective eleventh digits have shifted leftwards and become the first digits 10= 0.10110.... These two numbers differ by almost1
- **Transcription note:** clean mathematical typography

### F11. equation-or-identity · PDF p.519 · `high`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
=_{10} 0.10110 . . .
```

- **Source transcription:** `10= 0.10110...`
- **Context:** its have shifted leftwards and become the first digits of x10 = 0.00111... and x′ numbers differ by almost1 2, so they are not at all close.
- **Transcription note:** clean mathematical typography


## Theorems, propositions, and theory statements

No explicit theorem-like statement was detected in this source interval.

## Mathematical concept inventory

- **strange attractors — strange attractors** · PDF p.519
- **attractor — attractor** · PDF p.519
- **fractal — fractal** · PDF p.519
- **Lorenz at- — Lorenz 在** · PDF p.519
- **tractor — tractor** · PDF p.519
- **interval arith- — interval arith** · PDF p.519
- **metic — metic** · PDF p.519

## Expanded source cross-references

No explicit bracketed cross-reference was detected in this source interval.

## Verification boundary

Definition sentences, theory statements, and concept markers come from the PDF text layer; formulae are transcribed from math-font and geometric information. Every item retains a PDF page and confidence flag. Complex matrices, fractions, radicals, scripts, and multiline expressions should still be checked against the source PDF.

<!-- MATH-CONTENT:END -->
