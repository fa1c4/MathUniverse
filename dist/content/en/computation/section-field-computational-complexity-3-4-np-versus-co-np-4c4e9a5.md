---
id: section-field-computational-complexity-3-4-np-versus-co-np-4c4e9a5
lang: en
name: NP versus co NP
name_other: NP 与 coNP
name_cn: NP 与 coNP
name_en: NP versus co NP
kind: section
kind_label: Source section
branch: computation
branch_name: Computation, Algorithms & Numerics
summary: Within “Computational Complexity,” this section develops the topic's definitions, questions, examples, and conceptual
  relationships for “NP versus co NP.” It is indexed as part of Computation, Algorithms & Numerics and connected to the source
  hierarchy and every explicit cross-reference detected in the book.
summary_cn: 本节围绕“NP 与 coNP”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“计算复杂性”以及计算、算法与数值知识体系中的位置。
summary_en: Within “Computational Complexity,” this section develops the topic's definitions, questions, examples, and conceptual
  relationships for “NP versus co NP.” It is indexed as part of Computation, Algorithms & Numerics and connected to the source
  hierarchy and every explicit cross-reference detected in the book.
intuition: ''
objects:
- complements
- not
- nonmembership
- cannot
- inconsistent
- 'no'
- empty
key_ideas: []
questions:
- Is the problem computable?
- How much time and memory does an algorithm require?
- Is the approximation error stable?
section: IV.20 §3.4
book_page: 582
book_page_end: 582
pdf_page: 605
pdf_page_end: 605
author: Oded Goldreich and Avi Wigderson
status: null
status_cn: null
status_en: null
level: 4
value: 1.9200000000000002
color: '#8b5cf6'
keywords:
- NP 与 coNP
- NP versus co NP
- IV.20 §3.4
- 计算复杂性
- Computational Complexity
- complements
- not
- nonmembership
- cannot
- inconsistent
- 'no'
- empty
source_synopsis_en: ''
outline: []
parent: section-field-computational-complexity-3-the-p-versus-np-question-013dc38
parent_article: field-computational-complexity
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: b3b345143a9488c10d68efd05b8d1c8bba34d66cab1ee89808926f767f02883a
source_character_count: 2641
content_path: en/computation/section-field-computational-complexity-3-4-np-versus-co-np-4c4e9a5.md
relations:
- target: section-field-computational-complexity-3-the-p-versus-np-question-013dc38
  type: belongs_to
  label: belongs to
  note: NP versus co NP is a source-section node nested under The P versus NP Question.
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: concept-duality
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from NP versus co NP to Duality (III.19); 1 occurrence(s) are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 605
  count: 1
  evidence_en:
  - the regions). Indeed, only when rare extra mathematical structure is available, such as duality [III.19] theorems or complete
    systems of invariants, are we able to
math_content_version: 0.5.0
source_catalog_id: section-field-computational-complexity-3-4-np-versus-co-np-4c4e9a5
definition_count: 1
theory_statement_count: 2
formula_count: 2
concept_marker_count: 7
expanded_reference_count: 1
formula_confidence:
  high: 2
---

# NP versus co NP

> 中文：**NP 与 coNP**

## Overview

Within “Computational Complexity,” this section develops the topic's definitions, questions, examples, and conceptual relationships for “NP versus co NP.” It is indexed as part of Computation, Algorithms & Numerics and connected to the source hierarchy and every explicit cross-reference detected in the book.

## Knowledge-map coordinates

- Type: **Source section**
- Branch: **Computation, Algorithms & Numerics**
- Source location: **IV.20 §3.4**
- Printed page: **582**
- PDF page: **605**
- Author: **Oded Goldreich and Avi Wigderson**
- Parent article: **Computational Complexity** / 计算复杂性

## Guiding questions

- Is the problem computable?
- How much time and memory does an algorithm require?
- Is the approximation error stable?

## Direct connections

- **belongs to** → **The P versus NP Question**: NP versus co NP is a source-section node nested under The P versus NP Question.
- **book cross-reference** → **Duality**: The source explicitly points from NP versus co NP to Duality (1 aggregated occurrence).

## Provenance and scope

This is an original structural synopsis based on the source hierarchy, page coordinates, and explicit cross-references. It is not a reproduction or paragraph-by-paragraph translation of the book.

<!-- MATH-CONTENT:START -->

# NP versus co NP: complete mathematical theory card

> 中文: **NP versus co NP**

## Source and coverage

- **Source location:** IV.20 §3.4
- **Branch:** computation
- **Definition statements:** 1
- **Theory statements:** 2
- **Formulae:** 2
- **Concept markers:** 7
- **Explicit references:** 1

## Rigorous definitions and definitional statements

### D1. Definition 1

- **Chinese term:** Definition 1
- **Evidence:** PDF p.605; confidence `medium`

To prove this, one uses the following fact from elementary number theory: p is prime if and only if there is an integer a < p such that a p - 1 ≡ 1 (mod p) and a r ̸≡ 1 whenever r is a factor of p - 1.


## Formulae and mathematical expressions

Formulae are transcribed from the PDF math fonts, script positions, and layout into Markdown LaTeX. Each item retains its Unicode source transcription, page, and confidence; `low` and `medium` items should be checked against the source page. Formula candidates that are incomplete or contain mixed prose are retained as plain-text source fragments instead of being sent to the math renderer.

### F1. mathematical-expression · PDF p.605 · `high`

$$
a^{r} \not\equiv
$$

- **Source transcription:** `ar̸≡`
- **Context:** such that ap-1≡1 (mod p) and ar̸≡1 whenever r is
- **Transcription note:** clean mathematical typography

### F2. mathematical-expression · PDF p.605 · `high`

$$
a^{p - 1} \equiv
$$

- **Source transcription:** `ap-1≡`
- **Context:** such that ap-1≡1 (mod p) and ar̸≡1 whenever r is
- **Transcription note:** clean mathematical typography


## Theorems, propositions, and theory statements

### T1. Conjecture · PDF p.605 · `high`

So another big conjecture is that NP is not equal to co NP.

### T2. Conjecture · PDF p.605 · `high`

The section on proof complexity (section 5.3) looks further at this conjecture and at attempts to resolve it.


## Mathematical concept inventory

- **complements — complements** · PDF p.605
- **not — 非** · PDF p.605
- **nonmembership — nonmembership** · PDF p.605
- **cannot — cannot** · PDF p.605
- **inconsistent — inconsistent** · PDF p.605
- **no — no** · PDF p.605
- **empty — empty** · PDF p.605

## Expanded source cross-references

### R1. Duality (III.19)

- **Chinese title:** 对偶性
- **Graph node:** `concept-duality`
- **Occurrences:** 1
- **Evidence PDF pages:** 605
> the regions). Indeed, only when rare extra mathematical structure is available, such as duality [III.19] theorems or complete systems of invariants, are we able to


## Verification boundary

Definition sentences, theory statements, and concept markers come from the PDF text layer; formulae are transcribed from math-font and geometric information. Every item retains a PDF page and confidence flag. Complex matrices, fractions, radicals, scripts, and multiline expressions should still be checked against the source PDF.

<!-- MATH-CONTENT:END -->
