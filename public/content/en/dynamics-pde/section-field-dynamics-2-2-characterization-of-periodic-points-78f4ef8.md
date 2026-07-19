---
id: section-field-dynamics-2-2-characterization-of-periodic-points-78f4ef8
lang: en
name: Characterization of Periodic Points
name_other: 周期点的刻画
name_cn: 周期点的刻画
name_en: Characterization of Periodic Points
kind: section
kind_label: Source section
branch: dynamics-pde
branch_name: Differential Equations & Dynamics
summary: Within “Dynamics,” this section develops the topic's definitions, questions, examples, and conceptual relationships
  for “Characterization of Periodic Points.” It is indexed as part of Differential Equations & Dynamics and connected to the
  source hierarchy and every explicit cross-reference detected in the book.
summary_cn: 本节围绕“周期点的刻画”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“动力系统”以及微分方程与动力系统知识体系中的位置。
summary_en: Within “Dynamics,” this section develops the topic's definitions, questions, examples, and conceptual relationships
  for “Characterization of Periodic Points.” It is indexed as part of Differential Equations & Dynamics and connected to the
  source hierarchy and every explicit cross-reference detected in the book.
intuition: ''
objects:
- multiplier
- attracting
- super-attracting
- repelling
- indifferent
- critical value
key_ideas: []
questions:
- Do solutions exist and are they unique?
- Is long-term behavior stable?
- When do singularities or chaos appear?
section: IV.14 §2.2
book_page: 499
book_page_end: 499
pdf_page: 522
pdf_page_end: 522
author: Bodil Branner
status: null
status_cn: null
status_en: null
level: 4
value: 1.9200000000000002
color: '#fb923c'
keywords:
- 周期点的刻画
- Characterization of Periodic Points
- IV.14 §2.2
- 动力系统
- Dynamics
- multiplier
- attracting
- super-attracting
- repelling
- indifferent
- critical value
source_synopsis_en: ''
outline: []
parent: section-field-dynamics-2-holomorphic-dynamics-0289c56
parent_article: field-dynamics
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: 82e824b1c01adc601cf93177c66c76e68bc92c5cec0bc9240f91e2d013cb32af
source_character_count: 2045
content_path: en/dynamics-pde/section-field-dynamics-2-2-characterization-of-periodic-points-78f4ef8.md
relations:
- target: section-field-dynamics-2-holomorphic-dynamics-0289c56
  type: belongs_to
  label: belongs to
  note: Characterization of Periodic Points is a source-section node nested under Holomorphic Dynamics.
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
math_content_version: 0.5.0
source_catalog_id: section-field-dynamics-2-2-characterization-of-periodic-points-78f4ef8
definition_count: 6
theory_statement_count: 1
formula_count: 11
concept_marker_count: 6
expanded_reference_count: 0
formula_confidence:
  high: 10
  low: 1
---

# Characterization of Periodic Points

> 中文：**周期点的刻画**

## Overview

Within “Dynamics,” this section develops the topic's definitions, questions, examples, and conceptual relationships for “Characterization of Periodic Points.” It is indexed as part of Differential Equations & Dynamics and connected to the source hierarchy and every explicit cross-reference detected in the book.

## Knowledge-map coordinates

- Type: **Source section**
- Branch: **Differential Equations & Dynamics**
- Source location: **IV.14 §2.2**
- Printed page: **499**
- PDF page: **522**
- Author: **Bodil Branner**
- Parent article: **Dynamics** / 动力系统

## Guiding questions

- Do solutions exist and are they unique?
- Is long-term behavior stable?
- When do singularities or chaos appear?

## Direct connections

- **belongs to** → **Holomorphic Dynamics**: Characterization of Periodic Points is a source-section node nested under Holomorphic Dynamics.

## Provenance and scope

This is an original structural synopsis based on the source hierarchy, page coordinates, and explicit cross-references. It is not a reproduction or paragraph-by-paragraph translation of the book.

<!-- MATH-CONTENT:START -->

# Characterization of Periodic Points: complete mathematical theory card

> 中文: **Characterization of Periodic Points**

## Source and coverage

- **Source location:** IV.14 §2.2
- **Branch:** dynamics-pde
- **Definition statements:** 6
- **Theory statements:** 1
- **Formulae:** 11
- **Concept markers:** 6
- **Explicit references:** 0

## Rigorous definitions and definitional statements

### D1. multiplier

- **Chinese term:** multiplier
- **Evidence:** PDF p.522; confidence `high`

The answer depends crucially on a number ρ, called the multiplier of the fixed point, which is defined to be F ′ (z 0).

### D2. attracting

- **Chinese term:** attracting
- **Evidence:** PDF p.522; confidence `high`

If | ρ | < 1, then nearby points will get closer to z 0, in which case z 0 is called an attracting fixed point.

### D3. super-attracting

- **Chinese term:** super-attracting
- **Evidence:** PDF p.522; confidence `high`

If ρ = 0, then this happens very quickly and z 0 is called super-attracting.

### D4. repelling

- **Chinese term:** repelling
- **Evidence:** PDF p.522; confidence `high`

If | ρ | > 1, then nearby points get farther away and z 0 is called repelling.

### D5. indifferent

- **Chinese term:** indifferent
- **Evidence:** PDF p.522; confidence `medium`

We call the fixed point rationally or irrationally indifferent if θ is rational or irrational, respectively.

### D6. multiplier

- **Chinese term:** multiplier
- **Evidence:** PDF p.522; confidence `medium`

For this reason we define its multiplier by ρ = (F k) ′ (z 0).


## Formulae and mathematical expressions

Formulae are transcribed from the PDF math fonts, script positions, and layout into Markdown LaTeX. Each item retains its Unicode source transcription, page, and confidence; `low` and `medium` items should be checked against the source page. Formula candidates that are incomplete or contain mixed prose are retained as plain-text source fragments instead of being sent to the math renderer.

### F1. equation-or-identity · PDF p.522 · `high`

$$
(F^{k})^{\\text{prime}}(z_{0}) =^{k - 1}
$$

- **Source transcription:** `(Fk)′(z0) =k-1`
- **Context:** form ρ = e2πiθ, and near z0 the map F will be approxcoincides with the only critical value of Qc in the plane: F′(zj) j=0
- **Transcription note:** clean mathematical typography

### F2. equation-or-identity · PDF p.522 · `high`

$$
F_{j = 0}^{\\text{prime}}(z_{j})
$$

- **Source transcription:** `j=0F′(zj)`
- **Context:** (Fk)′(z0) = A One-Parameter Family of Quadratic Polynomials
- **Transcription note:** clean mathematical typography

### F3. equation-or-identity · PDF p.522 · `high`

$$
w = az + b
$$

- **Source transcription:** `w = az + b`
- **Context:** by a simple substitution w = az + b, similar to the
- **Transcription note:** clean mathematical typography

### F4. definition · PDF p.522 · `high`

$$
F^{\\text{prime}}(z_{0})
$$

- **Source transcription:** `F′(z0)`
- **Context:** of the fixed point, which is defined to be F′(z0). To see
- **Transcription note:** clean mathematical typography

### F5. equation-or-identity · PDF p.522 · `high`

$$
F(z_{0}) + F^{\\text{prime}}(z_{0})(z -z_{0}) = z_{0} + \rho (z -z_{0})
$$

- **Source transcription:** `F(z0) + F′(z0)(z -z0) = z0 + ρ(z -z0)`
- **Context:** substitution w = az + b and one c such that then F(z) is, to a first-order approximation, equal to you apply F to a point near z0, its difference from z0 Therefore, if we understand the dynamics of the poly-
- **Transcription note:** clean mathematical typography

### F6. inequality · PDF p.522 · `high`

$$
|\rho | <
$$

- **Source transcription:** `|ρ| <`
- **Context:** approximately multiplies by ρ. If |ρ| < 1, then nearby
- **Transcription note:** clean mathematical typography

### F7. definition · PDF p.522 · `high`

$$
|\rho | > 1,
$$

- **Source transcription:** `|ρ| > 1,`
- **Context:** very quickly and z0 is called super-attracting. If |ρ| > 1,
- **Transcription note:** clean mathematical typography

### F8. definition · PDF p.522 · `high`

$$
w = z +^{1}
$$

- **Source transcription:** `w = z +1`
- **Context:** very quickly and z0 is called super-attracting. If |ρ| > 1, polynomials that can be useful. One example is the then nearby points get farther away and z0 is called changes Fλ into Qc, where c =1
- **Transcription note:** clean mathematical typography

### F9. definition · PDF p.522 · `high`

$$
F_{\lambda}(z) = \lambda z + z^{2}
$$

- **Source transcription:** `Fλ(z) = λz + z2`
- **Context:** very quickly and z0 is called super-attracting. If |ρ| > 1, polynomials that can be useful. One example is the then nearby points get farther away and z0 is called changes Fλ into Qc, where c =1
- **Transcription note:** clean mathematical typography

### F10. equation-or-identity · PDF p.522 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
|\rho | =
```

- **Source transcription:** `|ρ| =`
- **Context:** repelling. Finally, if |ρ| = 1, then one says that z0 is
- **Transcription note:** expression appears truncated

### F11. equation-or-identity · PDF p.522 · `high`

$$
c = Q_{c}(0)
$$

- **Source transcription:** `c = Qc(0)`
- **Context:** the family of polynomials Qc, the parameter c = Qc(0)
- **Transcription note:** clean mathematical typography


## Theorems, propositions, and theory statements

### T1. Formula / identity · PDF p.522 · `medium`

This formula also implies that a super-attracting periodic orbit must contain a critical point (that is, a point where the derivative of F is zero): if (F k) ′ (z 0) = 0, then at least one F ′ (z j) must be 0.


## Mathematical concept inventory

- **multiplier — multiplier** · PDF p.522
- **attracting — attracting** · PDF p.522
- **super-attracting — super-attracting** · PDF p.522
- **repelling — repelling** · PDF p.522
- **indifferent — indifferent** · PDF p.522
- **critical value — 临界值** · PDF p.522

## Expanded source cross-references

No explicit bracketed cross-reference was detected in this source interval.

## Verification boundary

Definition sentences, theory statements, and concept markers come from the PDF text layer; formulae are transcribed from math-font and geometric information. Every item retains a PDF page and confidence flag. Complex matrices, fractions, radicals, scripts, and multiline expressions should still be checked against the source PDF.

<!-- MATH-CONTENT:END -->
