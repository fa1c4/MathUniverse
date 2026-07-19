---
id: section-field-dynamics-1-2-continuous-dynamical-systems-51d20cf
lang: en
name: Continuous Dynamical Systems
name_other: 连续动力系统
name_cn: 连续动力系统
name_en: Continuous Dynamical Systems
kind: section
kind_label: Source section
branch: dynamics-pde
branch_name: Differential Equations & Dynamics
summary: Within “Dynamics,” this section develops the topic's definitions, questions, examples, and conceptual relationships
  for “Continuous Dynamical Systems.” It is indexed as part of Differential Equations & Dynamics and connected to the source
  hierarchy and every explicit cross-reference detected in the book.
summary_cn: 本节围绕“连续动力系统”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“动力系统”以及微分方程与动力系统知识体系中的位置。
summary_en: Within “Dynamics,” this section develops the topic's definitions, questions, examples, and conceptual relationships
  for “Continuous Dynamical Systems.” It is indexed as part of Differential Equations & Dynamics and connected to the source
  hierarchy and every explicit cross-reference detected in the book.
intuition: ''
objects:
- continuous dynamical system
- orbit
- trajectory
- periodic orbit
- period
- linear
- nonlinear
- uniqueness
- existence
- deterministic
key_ideas: []
questions:
- Do solutions exist and are they unique?
- Is long-term behavior stable?
- When do singularities or chaos appear?
section: IV.14 §1.2
book_page: 494
book_page_end: 495
pdf_page: 517
pdf_page_end: 518
author: Bodil Branner
status: null
status_cn: null
status_en: null
level: 4
value: 1.9200000000000002
color: '#fb923c'
keywords:
- 连续动力系统
- Continuous Dynamical Systems
- IV.14 §1.2
- 动力系统
- Dynamics
- continuous dynamical system
- orbit
- trajectory
- periodic orbit
- period
- linear
- nonlinear
- uniqueness
- existence
- deterministic
source_synopsis_en: ''
outline: []
parent: section-field-dynamics-1-introduction-ad94eaa
parent_article: field-dynamics
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: 5f68075412c1fd69c1cc1f2263a5d9f6efb37c23a4f14fc21518affb662eb8a1
source_character_count: 3191
content_path: en/dynamics-pde/section-field-dynamics-1-2-continuous-dynamical-systems-51d20cf.md
relations:
- target: section-field-dynamics-1-introduction-ad94eaa
  type: belongs_to
  label: belongs to
  note: Continuous Dynamical Systems is a source-section node nested under Introduction.
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
math_content_version: 0.5.0
source_catalog_id: section-field-dynamics-1-2-continuous-dynamical-systems-51d20cf
definition_count: 2
theory_statement_count: 0
formula_count: 13
concept_marker_count: 10
expanded_reference_count: 0
formula_confidence:
  high: 9
  medium: 2
  low: 2
---

# Continuous Dynamical Systems

> 中文：**连续动力系统**

## Overview

Within “Dynamics,” this section develops the topic's definitions, questions, examples, and conceptual relationships for “Continuous Dynamical Systems.” It is indexed as part of Differential Equations & Dynamics and connected to the source hierarchy and every explicit cross-reference detected in the book.

## Knowledge-map coordinates

- Type: **Source section**
- Branch: **Differential Equations & Dynamics**
- Source location: **IV.14 §1.2**
- Printed page: **494**
- PDF page: **517**
- Author: **Bodil Branner**
- Parent article: **Dynamics** / 动力系统

## Guiding questions

- Do solutions exist and are they unique?
- Is long-term behavior stable?
- When do singularities or chaos appear?

## Direct connections

- **belongs to** → **Introduction**: Continuous Dynamical Systems is a source-section node nested under Introduction.

## Provenance and scope

This is an original structural synopsis based on the source hierarchy, page coordinates, and explicit cross-references. It is not a reproduction or paragraph-by-paragraph translation of the book.

<!-- MATH-CONTENT:START -->

# Continuous Dynamical Systems: complete mathematical theory card

> 中文: **Continuous Dynamical Systems**

## Source and coverage

- **Source location:** IV.14 §1.2
- **Branch:** dynamics-pde
- **Definition statements:** 2
- **Theory statements:** 0
- **Formulae:** 13
- **Concept markers:** 10
- **Explicit references:** 0

## Rigorous definitions and definitional statements

### D1. trajectory

- **Chinese term:** trajectory
- **Evidence:** PDF p.517-518; confidence `high`

A solution is called an orbit or trajectory, and is parametrized by a number t, which one usually thinks of as time, that takes real values and varies continuously: hence the name “continuous” dynamical system.

### D2. deterministic

- **Chinese term:** deterministic
- **Evidence:** PDF p.517-518; confidence `high`

(Bear in mind that the word “orbit” in this context does not mean the set of positions of a single point mass, but rather the evolution of the vector that represents all the positions and velocities of all the masses.) Although it is seldom possible to express solutions to nonlinear systems explicitly, we know that they exist, and we call the dynamical system deterministic since solutions are completely determined by their initial conditions.


## Formulae and mathematical expressions

Formulae are transcribed from the PDF math fonts, script positions, and layout into Markdown LaTeX. Each item retains its Unicode source transcription, page, and confidence; `low` and `medium` items should be checked against the source page. Formula candidates that are incomplete or contain mixed prose are retained as plain-text source fragments instead of being sent to the math renderer.

### F1. equation-or-identity · PDF p.517 · `high`

$$
x^{\\text{prime} \\text{prime} } (t) = -x(t)
$$

- **Source transcription:** `x′′(t) = -x(t)`
- **Context:** The differential equation x′′(t) = -x(t) is of sec-
- **Transcription note:** clean mathematical typography

### F2. equation-or-identity · PDF p.517 · `high`

$$
(t)_{1} = x_{2}(t)
$$

- **Source transcription:** `1(t) = x2(t)`
- **Context:** ical system because it is equivalent to the system of two first-order differential equations x′ x′ 2(t) = -x1(t). In a similar way, the system of differ-
- **Transcription note:** clean mathematical typography

### F3. equation-or-identity · PDF p.517 · `high`

$$
(t)_{2} = -x_{1}(t)
$$

- **Source transcription:** `2(t) = -x1(t)`
- **Context:** 2(t) = -x1(t). In a similar way, the system of differ-
- **Transcription note:** clean mathematical typography

### F4. equation-or-identity · PDF p.517 · `high`

$$
r_{i} = (x_{i 1}, x_{i 2}, x_{i 3} )
$$

- **Source transcription:** `ri = (xi1, xi2, xi3)`
- **Context:** vectors ri = (xi1, xi2, xi3) and the velocity vectors
- **Transcription note:** clean mathematical typography

### F5. equation-or-identity · PDF p.517 · `high`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
=_{i} (y_{i 1} , y_{i 2} , y_{i 3} )
```

- **Source transcription:** `i= (yi1, yi2, yi3)`
- **Context:** i= (yi1, yi2, yi3). Thus, the N-body problem is a good
- **Transcription note:** clean mathematical typography

### F6. equation-or-identity · PDF p.517 · `high`

$$
(t)_{i} = f_{i}(x_{1}(t),..., x_{n}(t)),
$$

- **Source transcription:** `i(t) = fi(x1(t),..., xn(t)),`
- **Context:** the form x′ or alternatively we can write all the equations at once in the form x′(t) = f(x(t)), where x(t) is the vec-
- **Transcription note:** clean mathematical typography

### F7. equation-or-identity · PDF p.517 · `medium`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
tor (x_{1}(t), . . . , x x^{′}(t)_{n}(t)) = f and(x f(t)) = (f, where_{1}, . . . , f x_{n}(t)) is the vec-
```

- **Source transcription:** `tor (x1(t),..., x x′(t)n(t)) = f and(x f(t)) = (f, where1,..., f xn(t)) is the vec-`
- **Context:** i(t) = fi(x1(t),..., xn(t)), or alternatively we can write all the equations at once from Rnto Rn. Note that f is assumed not to depend on t. If it does, then the system can be brought into
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F8. equation-or-identity · PDF p.517 · `high`

$$
x_{n + 1} = t
$$

- **Source transcription:** `xn+1 = t`
- **Context:** standard form by adding the variable xn+1 = t and the
- **Transcription note:** clean mathematical typography

### F9. equation-or-identity · PDF p.517 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
(t)_{n + 1} =
```

- **Source transcription:** `n+1(t) =`
- **Context:** standard form by adding the variable xn+1 = t and the differential equation x′ dimension of the system from n to n + 1. The simplest systems are linear ones, where f is
- **Transcription note:** expression appears truncated

### F10. mathematical-expression · PDF p.517 · `high`

$$
n + 1.
$$

- **Source transcription:** `n + 1.`
- **Context:** dimension of the system from n to n + 1.
- **Transcription note:** clean mathematical typography

### F11. mathematical-expression · PDF p.517 · `medium`

$$
f(x)
$$

- **Source transcription:** `f(x)`
- **Context:** a linear map: that is, f(x) is given by Ax for some
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F12. matrix · PDF p.517 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
(t)_{1} =
```

- **Source transcription:** `1(t) =`
- **Context:** a linear map: that is, f(x) is given by Ax for some constant n × n matrix A. The system above, x′ x2(t) and x′ 2(t) = -x1(t), is an example of a linear
- **Transcription note:** expression appears truncated

### F13. matrix · PDF p.517 · `high`

$$
x_{2}(t) \text{and} x\frac{\\text{prime} }{2}(t) = -x_{1}(t)
$$

- **Source transcription:** `x2(t) and x2′(t) = -x1(t)`
- **Context:** constant n × n matrix A. The system above, x′ 1(t) = system. Most systems, however, including the one for the N-body problem, are nonlinear. If the function f
- **Transcription note:** clean mathematical typography


## Theorems, propositions, and theory statements

No explicit theorem-like statement was detected in this source interval.

## Mathematical concept inventory

- **continuous dynamical system — 连续动力系统** · PDF p.517
- **orbit — orbit** · PDF p.517
- **trajectory — trajectory** · PDF p.517
- **periodic orbit — periodic orbit** · PDF p.517
- **period — period** · PDF p.517
- **linear — 线性** · PDF p.517
- **nonlinear — 非线性** · PDF p.517
- **uniqueness — 唯一性** · PDF p.517
- **existence — 存在性** · PDF p.517
- **deterministic — deterministic** · PDF p.517

## Expanded source cross-references

No explicit bracketed cross-reference was detected in this source interval.

## Verification boundary

Definition sentences, theory statements, and concept markers come from the PDF text layer; formulae are transcribed from math-font and geometric information. Every item retains a PDF page and confidence flag. Complex matrices, fractions, radicals, scripts, and multiline expressions should still be checked against the source PDF.

<!-- MATH-CONTENT:END -->
