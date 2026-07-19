---
id: section-field-computational-complexity-5-lower-bounds-94141b4
lang: en
name: Lower Bounds
name_other: 下界
name_cn: 下界
name_en: Lower Bounds
kind: section
kind_label: Source section
branch: computation
branch_name: Computation, Algorithms & Numerics
summary: Within “Computational Complexity,” this section develops the topic's definitions, questions, examples, and conceptual
  relationships for “Lower Bounds.” It is indexed as part of Computation, Algorithms & Numerics and connected to the source
  hierarchy and every explicit cross-reference detected in the book.
summary_cn: 本节围绕“下界”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“计算复杂性”以及计算、算法与数值知识体系中的位置。
summary_en: Within “Computational Complexity,” this section develops the topic's definitions, questions, examples, and conceptual
  relationships for “Lower Bounds.” It is indexed as part of Computation, Algorithms & Numerics and connected to the source
  hierarchy and every explicit cross-reference detected in the book.
intuition: ''
objects:
- cannot
- circuit
- complexity
- proof complexity
- directed acyclic graph
- directed cycle
- acyclic
- inputs
- outputs
- predecessor
key_ideas: []
questions:
- Is the problem computable?
- How much time and memory does an algorithm require?
- Is the approximation error stable?
section: IV.20 §5
book_page: 584
book_page_end: 584
pdf_page: 607
pdf_page_end: 607
author: Oded Goldreich and Avi Wigderson
status: null
status_cn: null
status_en: null
level: 3
value: 2.45
color: '#8b5cf6'
keywords:
- 下界
- Lower Bounds
- IV.20 §5
- 计算复杂性
- Computational Complexity
- cannot
- circuit
- complexity
- proof complexity
- directed acyclic graph
- directed cycle
- acyclic
- inputs
- outputs
- predecessor
source_synopsis_en: ''
outline: []
parent: field-computational-complexity
parent_article: field-computational-complexity
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: 2fc49eec4e1c70a0fb8bfc416023fcb0f239dd5aa3d11663826a21f33c476a08
source_character_count: 2158
content_path: en/computation/section-field-computational-complexity-5-lower-bounds-94141b4.md
relations:
- target: field-computational-complexity
  type: belongs_to
  label: belongs to
  note: Lower Bounds is a source-section node nested under Computational Complexity.
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
math_content_version: 0.5.0
source_catalog_id: section-field-computational-complexity-5-lower-bounds-94141b4
definition_count: 3
theory_statement_count: 0
formula_count: 2
concept_marker_count: 11
expanded_reference_count: 0
formula_confidence:
  medium: 1
  high: 1
---

# Lower Bounds

> 中文：**下界**

## Overview

Within “Computational Complexity,” this section develops the topic's definitions, questions, examples, and conceptual relationships for “Lower Bounds.” It is indexed as part of Computation, Algorithms & Numerics and connected to the source hierarchy and every explicit cross-reference detected in the book.

## Knowledge-map coordinates

- Type: **Source section**
- Branch: **Computation, Algorithms & Numerics**
- Source location: **IV.20 §5**
- Printed page: **584**
- PDF page: **607**
- Author: **Oded Goldreich and Avi Wigderson**
- Parent article: **Computational Complexity** / 计算复杂性

## Guiding questions

- Is the problem computable?
- How much time and memory does an algorithm require?
- Is the approximation error stable?

## Direct connections

- **belongs to** → **Computational Complexity**: Lower Bounds is a source-section node nested under Computational Complexity.

## Provenance and scope

This is an original structural synopsis based on the source hierarchy, page coordinates, and explicit cross-references. It is not a reproduction or paragraph-by-paragraph translation of the book.

<!-- MATH-CONTENT:START -->

# Lower Bounds: complete mathematical theory card

> 中文: **Lower Bounds**

## Source and coverage

- **Source location:** IV.20 §5
- **Branch:** computation
- **Definition statements:** 3
- **Theory statements:** 0
- **Formulae:** 2
- **Concept markers:** 11
- **Explicit references:** 0

## Rigorous definitions and definitional statements

### D1. directed cycle

- **Chinese term:** directed cycle
- **Evidence:** PDF p.607; confidence `high`

If a directed graph G has no directed cycle, then it is called acyclic.

### D2. outputs

- **Chinese term:** outputs
- **Evidence:** PDF p.607; confidence `medium`

These are called inputs and outputs, respectively.

### D3. cessor

- **Chinese term:** cessor
- **Evidence:** PDF p.607; confidence `medium`

If u and v are vertices of a DAG and there is an edge from u to v, then we say that u is a predecessor of v.


## Formulae and mathematical expressions

Formulae are transcribed from the PDF math fonts, script positions, and layout into Markdown LaTeX. Each item retains its Unicode source transcription, page, and confidence; `low` and `medium` items should be checked against the source page. Formula candidates that are incomplete or contain mixed prose are retained as plain-text source fragments instead of being sent to the math renderer.

### F1. mathematical-expression · PDF p.607 · `medium`

$$
P \ne NP
$$

- **Source transcription:** `P ≠NP`
- **Context:** with the long-term goal of proving that P ≠NP, and
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F2. mathematical-expression · PDF p.607 · `high`

$$
v_{i + 1}
$$

- **Source transcription:** `vi+1`
- **Context:** and t -1 there is an edge pointing from vi toward vi+1
- **Transcription note:** clean mathematical typography


## Theorems, propositions, and theory statements

No explicit theorem-like statement was detected in this source interval.

## Mathematical concept inventory

- **cannot — cannot** · PDF p.607
- **circuit — circuit** · PDF p.607
- **complexity — 复杂性** · PDF p.607
- **proof complexity — 证明复杂性** · PDF p.607
- **directed acyclic graph — directed acyclic 图** · PDF p.607
- **directed cycle — directed cycle** · PDF p.607
- **acyclic — acyclic** · PDF p.607
- **inputs — inputs** · PDF p.607
- **outputs — outputs** · PDF p.607
- **prede- — prede** · PDF p.607
- **cessor — cessor** · PDF p.607

## Expanded source cross-references

No explicit bracketed cross-reference was detected in this source interval.

## Verification boundary

Definition sentences, theory statements, and concept markers come from the PDF text layer; formulae are transcribed from math-font and geometric information. Every item retains a PDF page and confidence flag. Complex matrices, fractions, radicals, scripts, and multiline expressions should still be checked against the source PDF.

<!-- MATH-CONTENT:END -->
