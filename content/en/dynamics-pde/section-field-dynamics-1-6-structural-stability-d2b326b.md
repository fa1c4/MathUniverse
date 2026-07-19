---
id: section-field-dynamics-1-6-structural-stability-d2b326b
lang: en
name: Structural Stability
name_other: 结构稳定性
name_cn: 结构稳定性
name_en: Structural Stability
kind: section
kind_label: Source section
branch: dynamics-pde
branch_name: Differential Equations & Dynamics
summary: Within “Dynamics,” this section develops the topic's definitions, questions, examples, and conceptual relationships
  for “Structural Stability.” It is indexed as part of Differential Equations & Dynamics and connected to the source hierarchy
  and every explicit cross-reference detected in the book.
summary_cn: 本节围绕“结构稳定性”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“动力系统”以及微分方程与动力系统知识体系中的位置。
summary_en: Within “Dynamics,” this section develops the topic's definitions, questions, examples, and conceptual relationships
  for “Structural Stability.” It is indexed as part of Differential Equations & Dynamics and connected to the source hierarchy
  and every explicit cross-reference detected in the book.
intuition: ''
objects:
- topologically
- equivalent
- parameter space
- bifurcation set
- conjugate
- dynamical system
- robust
- structurally stable
key_ideas: []
questions:
- Do solutions exist and are they unique?
- Is long-term behavior stable?
- When do singularities or chaos appear?
section: IV.14 §1.6
book_page: 497
book_page_end: 497
pdf_page: 520
pdf_page_end: 520
author: Bodil Branner
status: null
status_cn: null
status_en: null
level: 4
value: 1.9200000000000002
color: '#fb923c'
keywords:
- 结构稳定性
- Structural Stability
- IV.14 §1.6
- 动力系统
- Dynamics
- topologically
- equivalent
- parameter space
- bifurcation set
- conjugate
- dynamical system
- robust
- structurally stable
source_synopsis_en: ''
outline: []
parent: section-field-dynamics-1-introduction-ad94eaa
parent_article: field-dynamics
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: e6e273c3d89003480a189c940a4a6f9becfe6df2f9c990db93ed38d12519690d
source_character_count: 3779
content_path: en/dynamics-pde/section-field-dynamics-1-6-structural-stability-d2b326b.md
relations:
- target: section-field-dynamics-1-introduction-ad94eaa
  type: belongs_to
  label: belongs to
  note: Structural Stability is a source-section node nested under Introduction.
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
math_content_version: 0.5.0
source_catalog_id: section-field-dynamics-1-6-structural-stability-d2b326b
definition_count: 6
theory_statement_count: 0
formula_count: 11
concept_marker_count: 9
expanded_reference_count: 0
formula_confidence:
  high: 5
  low: 5
  medium: 1
---

# Structural Stability

> 中文：**结构稳定性**

## Overview

Within “Dynamics,” this section develops the topic's definitions, questions, examples, and conceptual relationships for “Structural Stability.” It is indexed as part of Differential Equations & Dynamics and connected to the source hierarchy and every explicit cross-reference detected in the book.

## Knowledge-map coordinates

- Type: **Source section**
- Branch: **Differential Equations & Dynamics**
- Source location: **IV.14 §1.6**
- Printed page: **497**
- PDF page: **520**
- Author: **Bodil Branner**
- Parent article: **Dynamics** / 动力系统

## Guiding questions

- Do solutions exist and are they unique?
- Is long-term behavior stable?
- When do singularities or chaos appear?

## Direct connections

- **belongs to** → **Introduction**: Structural Stability is a source-section node nested under Introduction.

## Provenance and scope

This is an original structural synopsis based on the source hierarchy, page coordinates, and explicit cross-references. It is not a reproduction or paragraph-by-paragraph translation of the book.

<!-- MATH-CONTENT:START -->

# Structural Stability: complete mathematical theory card

> 中文: **Structural Stability**

## Source and coverage

- **Source location:** IV.14 §1.6
- **Branch:** dynamics-pde
- **Definition statements:** 6
- **Theory statements:** 0
- **Formulae:** 11
- **Concept markers:** 9
- **Explicit references:** 0

## Rigorous definitions and definitional statements

### D1. dynamical system

- **Chinese term:** 动力系统
- **Evidence:** PDF p.520; confidence `medium`

Two dynamical systems are said to be topologically equivalent if there is a homeomorphism (a continuous map with continuous inverse) that maps the orbits of one system onto the orbits of the other, and vice versa.

### D2. Definition 2

- **Chinese term:** Definition 2
- **Evidence:** PDF p.520; confidence `medium`

Roughly speaking, this means that there is a continuous change of variables that turns one system into the other.

### D3. Definition 3

- **Chinese term:** Definition 3
- **Evidence:** PDF p.520; confidence `medium`

Well, if we apply F, then we change x to 4 x(1 - x), which means that y = - 4 x + 2 changes F(x) to - 4 F(x) + 2 = - 16 x(1 - x) + 2.

### D4. dynamical system

- **Chinese term:** 动力系统
- **Evidence:** PDF p.520; confidence `high`

A dynamical system is called structurally stable if all systems sufficiently close to it, belonging to some specified family of systems, are in fact topologically equivalent to it.

### D5. Definition 5

- **Chinese term:** Definition 5
- **Evidence:** PDF p.520; confidence `medium`

We say that they all have the same qualitative behavior.

### D6. bifurcation set

- **Chinese term:** bifurcation 集合
- **Evidence:** PDF p.520; confidence `high`

The boundaries that separate these regions form what is called the bifurcation set : if a 0 belongs to this set, then there will be parameters a arbitrarily close to a 0 for which the corresponding system has a different qualitative behavior.


## Formulae and mathematical expressions

Formulae are transcribed from the PDF math fonts, script positions, and layout into Markdown LaTeX. Each item retains its Unicode source transcription, page, and confidence; `low` and `medium` items should be checked against the source page. Formula candidates that are incomplete or contain mixed prose are retained as plain-text source fragments instead of being sent to the math renderer.

### F1. mathematical-expression · PDF p.520 · `high`

$$
x^{2} + a
$$

- **Source transcription:** `x2+ a`
- **Context:** ratic polynomials of the form x2+ a. This family is
- **Transcription note:** clean mathematical typography

### F2. mathematical-expression · PDF p.520 · `high`

$$
x^{2} + a_{0}
$$

- **Source transcription:** `x2+ a0`
- **Context:** polynomial x2+ a0 are all the polynomials x2+ a for
- **Transcription note:** clean mathematical typography

### F3. equation-or-identity · PDF p.520 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
F(x) =
```

- **Source transcription:** `F(x) =`
- **Context:** tem given by the real quadratic polynomial F(x) =
- **Transcription note:** expression appears truncated

### F4. mathematical-expression · PDF p.520 · `medium`

$$
4x(1 -x)
$$

- **Source transcription:** `4x(1 -x)`
- **Context:** 4x(1 -x). Suppose we were to make the substitution
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F5. equation-or-identity · PDF p.520 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
y = -4x +
```

- **Source transcription:** `y = -4x +`
- **Context:** y = -4x + 2. How could we describe the system in
- **Transcription note:** expression appears truncated

### F6. equation-or-identity · PDF p.520 · `high`

$$
to -4F(x)- +16 2x( = -1 -16x)x( +1 2 - ===x) y ( y 16 +- = -_{2}x4 2. But-x^{2} +2-4.x 216+)_{2}x2 changes +-2 2 F(x)
$$

- **Source transcription:** `to -4F(x)- +16 2x(= -1 -16x)x(+1 2 - ===x) y (y 16 +- = -2x4 2. But-x2 +2-4.x 216+)2x2 changes +-2 2 F(x)`
- **Context:** terms of y? Well, if we apply F, then we change x to of each system in the family, but also the structure of a arbitrarily close to a0 for which the corresponding system has a different qualitative behavior.
- **Transcription note:** clean mathematical typography

### F7. equation-or-identity · PDF p.520 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
Q(y) = y^{2} -
```

- **Source transcription:** `Q(y) = y2-`
- **Context:** to y, namely Q(y) = y2-2. Since the change of vari-
- **Transcription note:** expression appears truncated

### F8. mathematical-expression · PDF p.520 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
-4x +
```

- **Source transcription:** `-4x +`
- **Context:** ables from x to -4x + 2 is continuous and invertible,
- **Transcription note:** expression appears truncated

### F9. equation-or-identity · PDF p.520 · `high`

$$
y_{0} = -4x_{0} + 2
$$

- **Source transcription:** `y0 = -4x0 + 2`
- **Context:** the orbit of the corresponding point y0 = -4x0 + 2
- **Transcription note:** clean mathematical typography

### F10. equation-or-identity · PDF p.520 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
y_{k} = -4x_{k}+
```

- **Source transcription:** `yk = -4xk+`
- **Context:** under Q. That is, for every k we have yk = -4xk+2. The
- **Transcription note:** expression appears truncated

### F11. mathematical-expression · PDF p.520 · `high`

$$
(z^{2}+1)/(z^{3}+1)
$$

- **Source transcription:** `(z2+1)/(z3+1)`
- **Context:** like (z2+1)/(z3+1) that are ratios of polynomials), but
- **Transcription note:** clean mathematical typography


## Theorems, propositions, and theory statements

No explicit theorem-like statement was detected in this source interval.

## Mathematical concept inventory

- **topologically — topologically** · PDF p.520
- **equivalent — equivalent** · PDF p.520
- **parameter space — parameter 空间** · PDF p.520
- **bifurcation set — bifurcation 集合** · PDF p.520
- **conjugate — conjugate** · PDF p.520
- **dynamical system — 动力系统** · PDF p.520
- **robust — robust** · PDF p.520
- **struc- — struc** · PDF p.520
- **turally stable — turally stable** · PDF p.520

## Expanded source cross-references

No explicit bracketed cross-reference was detected in this source interval.

## Verification boundary

Definition sentences, theory statements, and concept markers come from the PDF text layer; formulae are transcribed from math-font and geometric information. Every item retains a PDF page and confidence flag. Complex matrices, fractions, radicals, scripts, and multiline expressions should still be checked against the source PDF.

<!-- MATH-CONTENT:END -->
