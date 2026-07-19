---
id: section-field-critical-phenomena-5-2-the-phase-transition-0ae9f7f
lang: en
name: The Phase Transition
name_other: 相变
name_cn: 相变
name_en: The Phase Transition
kind: section
kind_label: Source section
branch: math-physics
branch_name: Mathematical Physics
summary: Within “Probabilistic Models of Critical Phenomena,” this section develops the topic's definitions, questions, examples,
  and conceptual relationships for “The Phase Transition.” It is indexed as part of Mathematical Physics and connected to
  the source hierarchy and every explicit cross-reference detected in the book.
summary_cn: 本节围绕“相变”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“临界现象的概率模型”以及数学物理知识体系中的位置。
summary_en: Within “Probabilistic Models of Critical Phenomena,” this section develops the topic's definitions, questions,
  examples, and conceptual relationships for “The Phase Transition.” It is indexed as part of Mathematical Physics and connected
  to the source hierarchy and every explicit cross-reference detected in the book.
intuition: ''
objects:
- magnetization M(h, T
key_ideas: []
questions:
- Which mathematical structures encode physical laws?
- Which conservation laws follow from symmetry?
- How can physical predictions be made rigorous?
section: IV.25 §5.2
book_page: 667
book_page_end: 668
pdf_page: 690
pdf_page_end: 691
author: Gordon Slade
status: null
status_cn: null
status_en: null
level: 4
value: 1.9200000000000002
color: '#f97316'
keywords:
- 相变
- The Phase Transition
- IV.25 §5.2
- 临界现象的概率模型
- Probabilistic Models of Critical Phenomena
- magnetization M(h, T
source_synopsis_en: ''
outline: []
parent: section-field-critical-phenomena-5-the-ising-model-a7cdf25
parent_article: field-critical-phenomena
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: 3f25eef4bc4ebe379b1149d2e6fd749fc4443495ec35debfc1cb6a30b08174c4
source_character_count: 2919
content_path: en/math-physics/section-field-critical-phenomena-5-2-the-phase-transition-0ae9f7f.md
relations:
- target: section-field-critical-phenomena-5-the-ising-model-a7cdf25
  type: belongs_to
  label: belongs to
  note: The Phase Transition is a source-section node nested under The Ising Model.
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
math_content_version: 0.5.0
source_catalog_id: section-field-critical-phenomena-5-2-the-phase-transition-0ae9f7f
definition_count: 1
theory_statement_count: 1
formula_count: 6
concept_marker_count: 1
expanded_reference_count: 0
formula_confidence:
  high: 4
  medium: 1
  low: 1
---

# The Phase Transition

> 中文：**相变**

## Overview

Within “Probabilistic Models of Critical Phenomena,” this section develops the topic's definitions, questions, examples, and conceptual relationships for “The Phase Transition.” It is indexed as part of Mathematical Physics and connected to the source hierarchy and every explicit cross-reference detected in the book.

## Knowledge-map coordinates

- Type: **Source section**
- Branch: **Mathematical Physics**
- Source location: **IV.25 §5.2**
- Printed page: **667**
- PDF page: **690**
- Author: **Gordon Slade**
- Parent article: **Probabilistic Models of Critical Phenomena** / 临界现象的概率模型

## Guiding questions

- Which mathematical structures encode physical laws?
- Which conservation laws follow from symmetry?
- How can physical predictions be made rigorous?

## Direct connections

- **belongs to** → **The Ising Model**: The Phase Transition is a source-section node nested under The Ising Model.

## Provenance and scope

This is an original structural synopsis based on the source hierarchy, page coordinates, and explicit cross-references. It is not a reproduction or paragraph-by-paragraph translation of the book.

<!-- MATH-CONTENT:START -->

# The Phase Transition: complete mathematical theory card

> 中文: **The Phase Transition**

## Source and coverage

- **Source location:** IV.25 §5.2
- **Branch:** math-physics
- **Definition statements:** 1
- **Theory statements:** 1
- **Formulae:** 6
- **Concept markers:** 1
- **Explicit references:** 0

## Rigorous definitions and definitional statements

### D1. magnetization M(h, T

- **Chinese term:** magnetization M(h，T
- **Evidence:** PDF p.690-691; confidence `high`

The magnetization M(h, T) is defined to be the expected value of the spin σ x at a given vertex x.


## Formulae and mathematical expressions

Formulae are transcribed from the PDF math fonts, script positions, and layout into Markdown LaTeX. Each item retains its Unicode source transcription, page, and confidence; `low` and `medium` items should be checked against the source page. Formula candidates that are incomplete or contain mixed prose are retained as plain-text source fragments instead of being sent to the math renderer.

### F1. inequality · PDF p.690 · `high`

$$
h < 0,
$$

- **Source transcription:** `h < 0,`
- **Context:** ⎪⎪⎪⎨ < 0 M(h, T) = 0
- **Transcription note:** clean mathematical typography

### F2. mathematical-expression · PDF p.690 · `medium`

$$
M(h, T)
$$

- **Source transcription:** `M(h, T)`
- **Context:** < 0 if h < 0, = 0 if h = 0,
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F3. inequality · PDF p.690 · `high`

$$
\text{if} h h > = 0 0,.
$$

- **Source transcription:** `if h h > = 0 0,.`
- **Context:** M(h, T) = 0 M+(T) = lim h→0+ M(h, T),
- **Transcription note:** clean mathematical typography

### F4. limit · PDF p.690 · `high`

$$
M_{+}(T) = \lim_{h \to 0 +} M(h, T),
$$

- **Source transcription:** `M+(T) = limh→0+ M(h, T),`
- **Context:** > 0 if h > 0.
- **Transcription note:** clean mathematical typography

### F5. mathematical-expression · PDF p.691 · `high`

$$
M_{+}(T)
$$

- **Source transcription:** `M+(T)`
- **Context:** For dimensions d ⩾2, the behavior of M+(T) when T
- **Transcription note:** clean mathematical typography

### F6. mathematical-expression · PDF p.691 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
M_{+}(T
```

- **Source transcription:** `M+(T`
- **Context:** ature, which is to say that M+(Tc) = 0. It is believed that
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters


## Theorems, propositions, and theory statements

### T1. Theory statement · PDF p.690-691 · `medium`

The symmetry between up and down implies that M(- h, T) = - M(h, T) (i.e., reversing the external field reverses the magnetization) for all h and T.


## Mathematical concept inventory

- **magnetization M(h, T — magnetization M(h，T** · PDF p.690

## Expanded source cross-references

No explicit bracketed cross-reference was detected in this source interval.

## Verification boundary

Definition sentences, theory statements, and concept markers come from the PDF text layer; formulae are transcribed from math-font and geometric information. Every item retains a PDF page and confidence flag. Complex matrices, fractions, radicals, scripts, and multiline expressions should still be checked against the source PDF.

<!-- MATH-CONTENT:END -->
