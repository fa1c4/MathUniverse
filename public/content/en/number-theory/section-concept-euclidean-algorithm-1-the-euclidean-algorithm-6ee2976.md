---
id: section-concept-euclidean-algorithm-1-the-euclidean-algorithm-6ee2976
lang: en
name: The Euclidean Algorithm
name_other: 欧几里得算法
name_cn: 欧几里得算法
name_en: The Euclidean Algorithm
kind: section
kind_label: Source section
branch: number-theory
branch_name: Number Theory
summary: Within “The Euclidean Algorithm and Continued Fractions,” this section focuses on computation, algorithms, efficiency,
  or constructive procedures for “The Euclidean Algorithm.” It is indexed as part of Number Theory and connected to the source
  hierarchy and every explicit cross-reference detected in the book.
summary_cn: 本节围绕“欧几里得算法”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“欧几里得算法与连分数”以及数论知识体系中的位置。
summary_en: Within “The Euclidean Algorithm and Continued Fractions,” this section focuses on computation, algorithms, efficiency,
  or constructive procedures for “The Euclidean Algorithm.” It is indexed as part of Number Theory and connected to the source
  hierarchy and every explicit cross-reference detected in the book.
intuition: ''
objects:
- highest
key_ideas: []
questions:
- Do integer solutions exist?
- How are primes distributed?
- Can local information determine a global solution?
section: III.22 §1
book_page: 191
book_page_end: 192
pdf_page: 214
pdf_page_end: 215
author: Keith Ball
status: null
status_cn: null
status_en: null
level: 3
value: 2.45
color: '#facc15'
keywords:
- 欧几里得算法
- The Euclidean Algorithm
- III.22 §1
- 欧几里得算法与连分数
- The Euclidean Algorithm and Continued Fractions
- highest
source_synopsis_en: ''
outline: []
parent: concept-euclidean-algorithm
parent_article: concept-euclidean-algorithm
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: dbf5248dbd003f986a52394f9946fce735d9f0ba3c401d5ad127d5e422599aa7
source_character_count: 2563
content_path: en/number-theory/section-concept-euclidean-algorithm-1-the-euclidean-algorithm-6ee2976.md
relations:
- target: concept-euclidean-algorithm
  type: belongs_to
  label: belongs to
  note: The Euclidean Algorithm is a source-section node nested under Euclidean Algorithm and Continued Fractions.
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: result-fundamental-arithmetic
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from The Euclidean Algorithm to The Fundamental Theorem of Arithmetic (V.14); 1 occurrence(s)
    are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 214
  count: 1
  evidence_en:
  - the fundamental theorem of arithmetic [V.14], which states that every integer can be factored into
math_content_version: 0.5.0
source_catalog_id: section-concept-euclidean-algorithm-1-the-euclidean-algorithm-6ee2976
definition_count: 1
theory_statement_count: 8
formula_count: 6
concept_marker_count: 1
expanded_reference_count: 1
formula_confidence:
  high: 5
  medium: 1
---

# The Euclidean Algorithm

> 中文：**欧几里得算法**

## Overview

Within “The Euclidean Algorithm and Continued Fractions,” this section focuses on computation, algorithms, efficiency, or constructive procedures for “The Euclidean Algorithm.” It is indexed as part of Number Theory and connected to the source hierarchy and every explicit cross-reference detected in the book.

## Knowledge-map coordinates

- Type: **Source section**
- Branch: **Number Theory**
- Source location: **III.22 §1**
- Printed page: **191**
- PDF page: **214**
- Author: **Keith Ball**
- Parent article: **Euclidean Algorithm and Continued Fractions** / 欧几里得算法与连分数

## Guiding questions

- Do integer solutions exist?
- How are primes distributed?
- Can local information determine a global solution?

## Direct connections

- **belongs to** → **Euclidean Algorithm and Continued Fractions**: The Euclidean Algorithm is a source-section node nested under Euclidean Algorithm and Continued Fractions.
- **book cross-reference** → **Fundamental Theorem of Arithmetic**: The source explicitly points from The Euclidean Algorithm to Fundamental Theorem of Arithmetic (1 aggregated occurrence).

## Provenance and scope

This is an original structural synopsis based on the source hierarchy, page coordinates, and explicit cross-references. It is not a reproduction or paragraph-by-paragraph translation of the book.

<!-- MATH-CONTENT:START -->

# The Euclidean Algorithm: complete mathematical theory card

> 中文: **The Euclidean Algorithm**

## Source and coverage

- **Source location:** III.22 §1
- **Branch:** number-theory
- **Definition statements:** 1
- **Theory statements:** 8
- **Formulae:** 6
- **Concept markers:** 1
- **Explicit references:** 1

## Rigorous definitions and definitional statements

### D1. highest

- **Chinese term:** highest
- **Evidence:** PDF p.214-215; confidence `medium`

The usual proof depends upon what is known as the Euclidean algorithm, which constructs the highest common factor (h, say) of two numbers m and n.


## Formulae and mathematical expressions

Formulae are transcribed from the PDF math fonts, script positions, and layout into Markdown LaTeX. Each item retains its Unicode source transcription, page, and confidence; `low` and `medium` items should be checked against the source page. Formula candidates that are incomplete or contain mixed prose are retained as plain-text source fragments instead of being sent to the math renderer.

### F1. equation-or-identity · PDF p.214 · `high`

$$
m = q_{1}n + r_{1}.
$$

- **Source transcription:** `m = q1n + r1.`
- **Context:** Keith Ball The Euclidean Algorithm (1) n = q2r1 + r2.
- **Transcription note:** clean mathematical typography

### F2. equation-or-identity · PDF p.214 · `high`

$$
n = q_{2}r_{1} + r_{2}.
$$

- **Source transcription:** `n = q2r1 + r2.`
- **Context:** m = q1n + r1. (1) (2) 165 = 2 × 70 + 25,
- **Transcription note:** clean mathematical typography

### F3. equation-or-identity · PDF p.214 · `high`

$$
165207025 = = = = 2 4 2 1 \times \times \times \times 5 70 20 25 + + + + 0 25 5 20.,,,
$$

- **Source transcription:** `165207025 = = = = 2 4 2 1 × × × × 5 70 20 25 + + + + 0 25 5 20.,,,`
- **Context:** n = q2r1 + r2. (2) (6)
- **Transcription note:** clean mathematical typography

### F4. equation-or-identity · PDF p.215 · `high`

$$
5 = 25 -20 = 25 -(70 -2 \times 25) = 3 \times 25 -70.
$$

- **Source transcription:** `5 = 25 -20 = 25 -(70 -2 × 25) = 3 × 25 -70.`
- **Context:** 20 can be written as a combination of 70 and 25 we can write 5 in terms of 70 and 25: Continuing back up the algorithm we can express 25 in terms of 165 and 70 and conclude that
- **Transcription note:** clean mathematical typography

### F5. equation-or-identity · PDF p.215 · `high`

$$
5 = 3 \times (165 -2 \times 70) -70 = 3 \times 165 -7 \times 70.
$$

- **Source transcription:** `5 = 3 × (165 -2 × 70) -70 = 3 × 165 -7 × 70.`
- **Context:** Continuing back up the algorithm we can express 25 in terms of 165 and 70 and conclude that This shows that 5 is the highest common factor of 165 and 70 because any factor of 165 and 70 would
- **Transcription note:** clean mathematical typography

### F6. mathematical-expression · PDF p.215 · `medium`

$$
\times 165 -7 \times
$$

- **Source transcription:** `× 165 -7 ×`
- **Context:** automatically be a factor of 3 × 165 -7 × 70: that is, a
- **Transcription note:** fragment, residual prose, or long multi-line expression


## Theorems, propositions, and theory statements

### T1. Theorem · PDF p.214-215 · `high`

the fundamental theorem of arithmetic [V.14], which states that every integer can be factored into primes in a unique way, has been known since antiquity.

### T2. Theory statement · PDF p.214-215 · `medium`

In doing so, it shows that h can be written in the form am + bn for some pair of integers a, b (not necessarily positive).

### T3. Theory statement · PDF p.214-215 · `medium`

(6) The process guarantees that the last nonzero remainder, 5 in this case, is the highest common factor of m and n.

### T4. Theory statement · PDF p.214-215 · `medium`

On the one hand, the last line shows that 5 is a factor of the previous remainder 20.

### T5. Theory statement · PDF p.214-215 · `medium`

Now the last-butone line shows that 5 is also a factor of the remainder 25 that occurred one step earlier, because 25 is expressed as a combination of 20 and 5.

### T6. Theory statement · PDF p.214-215 · `medium`

On the other hand, the last-but-one line shows that 5 can be written as a combination of 25 and 20 with integer coefficients.

### T7. Theory statement · PDF p.214-215 · `medium`

Since the previous line shows that 20 can be written as a combination of 70 and 25 we can write 5 in terms of 70 and 25: 5 = 25 - 20 = 25 - (70 - 2 × 25) = 3 × 25 - 70.

### T8. Theory statement · PDF p.214-215 · `medium`

This shows that 5 is the highest common factor of 165 and 70 because any factor of 165 and 70 would automatically be a factor of 3 × 165 - 7 × 70: that is, a factor of 5.


## Mathematical concept inventory

- **highest — highest** · PDF p.215

## Expanded source cross-references

### R1. The Fundamental Theorem of Arithmetic (V.14)

- **Chinese title:** 算术基本定理
- **Graph node:** `result-fundamental-arithmetic`
- **Occurrences:** 1
- **Evidence PDF pages:** 214
> the fundamental theorem of arithmetic [V.14], which states that every integer can be factored into


## Verification boundary

Definition sentences, theory statements, and concept markers come from the PDF text layer; formulae are transcribed from math-font and geometric information. Every item retains a PDF page and confidence flag. Complex matrices, fractions, radicals, scripts, and multiline expressions should still be checked against the source PDF.

<!-- MATH-CONTENT:END -->
