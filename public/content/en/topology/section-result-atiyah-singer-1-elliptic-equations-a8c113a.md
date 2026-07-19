---
id: section-result-atiyah-singer-1-elliptic-equations-a8c113a
lang: en
name: Elliptic Equations
name_other: 椭圆型方程
name_cn: 椭圆型方程
name_en: Elliptic Equations
kind: section
kind_label: Source section
branch: topology
branch_name: Topology
summary: Within “The Atiyah-Singer Index Theorem,” this section develops the topic's definitions, questions, examples, and
  conceptual relationships for “Elliptic Equations.” It is indexed as part of Topology and connected to the source hierarchy
  and every explicit cross-reference detected in the book.
summary_cn: 本节围绕“椭圆型方程”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“阿蒂亚–辛格指标定理”以及拓扑知识体系中的位置。
summary_en: Within “The Atiyah-Singer Index Theorem,” this section develops the topic's definitions, questions, examples,
  and conceptual relationships for “Elliptic Equations.” It is indexed as part of Topology and connected to the source hierarchy
  and every explicit cross-reference detected in the book.
intuition: ''
objects:
- symbols
- elliptic
- regularity theorem
key_ideas: []
questions:
- Can two spaces be continuously deformed into one another?
- How can computable invariants be constructed?
- How do local structures assemble globally?
section: V.2 §1
book_page: 681
book_page_end: 682
pdf_page: 704
pdf_page_end: 705
author: Nigel Higson and John Roe
status: null
status_cn: null
status_en: null
level: 3
value: 2.45
color: '#2dd4bf'
keywords:
- 椭圆型方程
- Elliptic Equations
- V.2 §1
- 阿蒂亚–辛格指标定理
- The Atiyah-Singer Index Theorem
- symbols
- elliptic
- regularity theorem
source_synopsis_en: ''
outline: []
parent: result-atiyah-singer
parent_article: result-atiyah-singer
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: 8103e896b71330dd8f731eaa3bd00360a3dc7defa52050316c9fbd18c13e817f
source_character_count: 1617
content_path: en/topology/section-result-atiyah-singer-1-elliptic-equations-a8c113a.md
relations:
- target: result-atiyah-singer
  type: belongs_to
  label: belongs to
  note: Elliptic Equations is a source-section node nested under Atiyah–Singer Index Theorem.
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: concept-fourier-transform
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Elliptic Equations to The Fourier Transform (III.27); 1 occurrence(s) are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 705
  count: 1
  evidence_en:
  - tal regularity theorem , which is proved using fourier analysis [III.27], states that an elliptic partial differential
    equation (subject to suitable boundary conditions,
- target: section-article-i-3-some-fundamental-mathematical-definitions-5-6-holomorphic-functions-bc85223
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Elliptic Equations to Holomorphic Functions (I.3 §5.6); 2 occurrence(s) are aggregated.
  directed: true
  weight: 0.48
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 704
  count: 2
  evidence_en:
  - eral solution g(x + i y) of the second equation, g must be a holomorphic function [I.3 §5.6] of the complex variable z
    = x + i y , and it was already known in the
  - dimensional set of bounded solutions, but liouville’s theorem [I.3 §5.6] in complex analysis asserts that the only bounded
    solutions of the second equation are the
math_content_version: 0.5.0
source_catalog_id: section-result-atiyah-singer-1-elliptic-equations-a8c113a
definition_count: 1
theory_statement_count: 3
formula_count: 7
concept_marker_count: 3
expanded_reference_count: 2
formula_confidence:
  high: 5
  medium: 1
  low: 1
---

# Elliptic Equations

> 中文：**椭圆型方程**

## Overview

Within “The Atiyah-Singer Index Theorem,” this section develops the topic's definitions, questions, examples, and conceptual relationships for “Elliptic Equations.” It is indexed as part of Topology and connected to the source hierarchy and every explicit cross-reference detected in the book.

## Knowledge-map coordinates

- Type: **Source section**
- Branch: **Topology**
- Source location: **V.2 §1**
- Printed page: **681**
- PDF page: **704**
- Author: **Nigel Higson and John Roe**
- Parent article: **Atiyah–Singer Index Theorem** / 阿蒂亚–辛格指标定理

## Guiding questions

- Can two spaces be continuously deformed into one another?
- How can computable invariants be constructed?
- How do local structures assemble globally?

## Direct connections

- **belongs to** → **Atiyah–Singer Index Theorem**: Elliptic Equations is a source-section node nested under Atiyah–Singer Index Theorem.
- **book cross-reference** → **Fourier Transform**: The source explicitly points from Elliptic Equations to Fourier Transform (1 aggregated occurrence).
- **book cross-reference** → **Holomorphic Functions**: The source explicitly points from Elliptic Equations to Holomorphic Functions (2 aggregated occurrences).

## Provenance and scope

This is an original structural synopsis based on the source hierarchy, page coordinates, and explicit cross-references. It is not a reproduction or paragraph-by-paragraph translation of the book.

<!-- MATH-CONTENT:START -->

# Elliptic Equations: complete mathematical theory card

> 中文: **Elliptic Equations**

## Source and coverage

- **Source location:** V.2 §1
- **Branch:** topology
- **Definition statements:** 1
- **Theory statements:** 3
- **Formulae:** 7
- **Concept markers:** 3
- **Explicit references:** 2

## Rigorous definitions and definitional statements

### D1. elliptic

- **Chinese term:** 椭圆
- **Evidence:** PDF p.704-705; confidence `medium`

An equation is said to be elliptic if its symbol is zero only when ξ = η = 0; thus, the second equation is elliptic but the first is not.


## Formulae and mathematical expressions

Formulae are transcribed from the PDF math fonts, script positions, and layout into Markdown LaTeX. Each item retains its Unicode source transcription, page, and confidence; `low` and `medium` items should be checked against the source page. Formula candidates that are incomplete or contain mixed prose are retained as plain-text source fragments instead of being sent to the math renderer.

### F1. mathematical-expression · PDF p.704 · `high`

$$
\partial x+ \partial f
$$

- **Source transcription:** `∂x+ ∂f`
- **Context:** Nigel Higson and John Roe Elliptic Equations ∂x+ i ∂f ∂f
- **Transcription note:** clean mathematical typography

### F2. mathematical-expression · PDF p.704 · `high`

$$
\partial x+ i \partial f
$$

- **Source transcription:** `∂x+ i ∂f`
- **Context:** Elliptic Equations ∂x+ ∂f ∂f
- **Transcription note:** clean mathematical typography

### F3. equation-or-identity · PDF p.704 · `high`

$$
\partial f \partial y= 0
$$

- **Source transcription:** `∂f∂y= 0`
- **Context:** ∂x+ i ∂f ∂f and ∂y= 0.
- **Transcription note:** clean mathematical typography

### F4. equation-or-identity · PDF p.704 · `high`

$$
\partial y= 0.
$$

- **Source transcription:** `∂y= 0.`
- **Context:** ∂y= 0 and √ -1, but their solu-
- **Transcription note:** clean mathematical typography

### F5. mathematical-expression · PDF p.705 · `high`

$$
\xi + i\eta
$$

- **Source transcription:** `ξ + iη`
- **Context:** for ∂/∂x and iη for ∂/∂y. Thus the symbols of the two equations above are and iξ -η,
- **Transcription note:** clean mathematical typography

### F6. mathematical-expression · PDF p.705 · `medium`

$$
\xi -\eta,
$$

- **Source transcription:** `ξ -η,`
- **Context:** iξ + iη and respectively. An equation is said to be elliptic if its symbol is zero only when ξ = η = 0; thus, the second
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F7. equation-or-identity · PDF p.705 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
\xi = \eta =
```

- **Source transcription:** `ξ = η =`
- **Context:** bol is zero only when ξ = η = 0; thus, the second
- **Transcription note:** expression appears truncated


## Theorems, propositions, and theory statements

### T1. Theorem · PDF p.704-705 · `high`

The Atiyah-Singer index theorem is concerned with the existence and uniqueness of solutions to linear partial differential equations of elliptic type.

### T2. Theorem · PDF p.704-705 · `high`

For example, the first equation has an infinitedimensional set of bounded solutions, but liouville’s theorem [I.3 §5.6] in complex analysis asserts that the only bounded solutions of the second equation are the constant functions.

### T3. Theorem · PDF p.704-705 · `high`

The fundamental regularity theorem, which is proved using fourier analysis [III.27], states that an elliptic partial differential equation (subject to suitable boundary conditions, if needed) has a finite-dimensional solution space.


## Mathematical concept inventory

- **symbols — symbols** · PDF p.705
- **elliptic — 椭圆** · PDF p.705
- **regularity theorem — regularity 定理** · PDF p.705

## Expanded source cross-references

### R1. Holomorphic Functions (I.3 §5.6)

- **Chinese title:** Holomorphic Functions
- **Graph node:** `section-article-i-3-some-fundamental-mathematical-definitions-5-6-holomorphic-functions-bc85223`
- **Occurrences:** 2
- **Evidence PDF pages:** 704
> eral solution g(x + i y) of the second equation, g must be a holomorphic function [I.3 §5.6] of the complex variable z = x + i y, and it was already known in the
> dimensional set of bounded solutions, but liouville’s theorem [I.3 §5.6] in complex analysis asserts that the only bounded solutions of the second equation are the

### R2. The Fourier Transform (III.27)

- **Chinese title:** 傅里叶变换
- **Graph node:** `concept-fourier-transform`
- **Occurrences:** 1
- **Evidence PDF pages:** 705
> tal regularity theorem, which is proved using fourier analysis [III.27], states that an elliptic partial differential equation (subject to suitable boundary conditions,


## Verification boundary

Definition sentences, theory statements, and concept markers come from the PDF text layer; formulae are transcribed from math-font and geometric information. Every item retains a PDF page and confidence flag. Complex matrices, fractions, radicals, scripts, and multiline expressions should still be checked against the source PDF.

<!-- MATH-CONTENT:END -->
