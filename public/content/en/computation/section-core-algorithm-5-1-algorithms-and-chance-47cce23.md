---
id: section-core-algorithm-5-1-algorithms-and-chance-47cce23
lang: en
name: Algorithms and Chance
name_other: 算法与随机性
name_cn: 算法与随机性
name_en: Algorithms and Chance
kind: section
kind_label: Source section
branch: computation
branch_name: Computation, Algorithms & Numerics
summary: Within “Algorithms,” this section focuses on computation, algorithms, efficiency, or constructive procedures for
  “Algorithms and Chance.” It is indexed as part of Computation, Algorithms & Numerics and connected to the source hierarchy
  and every explicit cross-reference detected in the book.
summary_cn: 本节围绕“算法与随机性”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“算法的发展”以及计算、算法与数值知识体系中的位置。
summary_en: Within “Algorithms,” this section focuses on computation, algorithms, efficiency, or constructive procedures for
  “Algorithms and Chance.” It is indexed as part of Computation, Algorithms & Numerics and connected to the source hierarchy
  and every explicit cross-reference detected in the book.
intuition: ''
objects:
- Pseudorandom Numbers
- actually
key_ideas: []
questions:
- Is the problem computable?
- How much time and memory does an algorithm require?
- Is the approximation error stable?
section: II.4 §5.1
book_page: 115
book_page_end: 116
pdf_page: 138
pdf_page_end: 139
author: Jean-Luc Chabert
status: null
status_cn: null
status_en: null
level: 4
value: 1.9200000000000002
color: '#8b5cf6'
keywords:
- 算法与随机性
- Algorithms and Chance
- II.4 §5.1
- 算法的发展
- Algorithms
- Pseudorandom Numbers
- actually
source_synopsis_en: ''
outline: []
parent: section-core-algorithm-5-modern-aspects-of-algorithms-b4f61e2
parent_article: history-algorithms
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: dde1c3cd98363b9f2ff040791560773e9665c45e6b2287d03be4120f5c386b7a
source_character_count: 5593
content_path: en/computation/section-core-algorithm-5-1-algorithms-and-chance-47cce23.md
relations:
- target: section-core-algorithm-5-modern-aspects-of-algorithms-b4f61e2
  type: belongs_to
  label: belongs to
  note: Algorithms and Chance is a source-section node nested under Modern Aspects of Algorithms.
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: section-field-computational-number-theory-2-distinguishing-prime-numbers-from-composite-numb-82596da
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Algorithms and Chance to Distinguishing Prime Numbers from Composite Numbers (IV.3
    §2); 1 occurrence(s) are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 139
  count: 1
  evidence_en:
  - “pseudorandom generators” can be found there. (See also computational number theory [IV.3 §2] for an account of a famous
    randomized algorithm for testing
- target: concept-quantum-computation
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Algorithms and Chance to Quantum Computation (III.74); 1 occurrence(s) are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 138
  count: 1
  evidence_en:
  - 'of the notion of a quantum algorithm : for more about this, see quantum computation [III.74]. The following simple example
    illustrates how chance'
- target: section-field-computational-complexity-6-randomized-computation-e94e90f
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Algorithms and Chance to Randomized Computation (IV.20 §6); 1 occurrence(s) are
    aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 139
  count: 1
  evidence_en:
  - randomness are discussed in depth in computational complexity [IV.20 §§6, 7], and a formal definition of “pseudorandom
    generators” can be found there. (See
math_content_version: 0.5.0
source_catalog_id: section-core-algorithm-5-1-algorithms-and-chance-47cce23
definition_count: 2
theory_statement_count: 1
formula_count: 1
concept_marker_count: 2
expanded_reference_count: 3
formula_confidence:
  high: 1
---

# Algorithms and Chance

> 中文：**算法与随机性**

## Overview

Within “Algorithms,” this section focuses on computation, algorithms, efficiency, or constructive procedures for “Algorithms and Chance.” It is indexed as part of Computation, Algorithms & Numerics and connected to the source hierarchy and every explicit cross-reference detected in the book.

## Knowledge-map coordinates

- Type: **Source section**
- Branch: **Computation, Algorithms & Numerics**
- Source location: **II.4 §5.1**
- Printed page: **115**
- PDF page: **138**
- Author: **Jean-Luc Chabert**
- Parent article: **Algorithms** / 算法的发展

## Guiding questions

- Is the problem computable?
- How much time and memory does an algorithm require?
- Is the approximation error stable?

## Direct connections

- **belongs to** → **Modern Aspects of Algorithms**: Algorithms and Chance is a source-section node nested under Modern Aspects of Algorithms.
- **book cross-reference** → **Distinguishing Prime Numbers from Composite Numbers**: The source explicitly points from Algorithms and Chance to Distinguishing Prime Numbers from Composite Numbers (1 aggregated occurrence).
- **book cross-reference** → **Quantum Computation**: The source explicitly points from Algorithms and Chance to Quantum Computation (1 aggregated occurrence).
- **book cross-reference** → **Randomized Computation**: The source explicitly points from Algorithms and Chance to Randomized Computation (1 aggregated occurrence).

## Provenance and scope

This is an original structural synopsis based on the source hierarchy, page coordinates, and explicit cross-references. It is not a reproduction or paragraph-by-paragraph translation of the book.

<!-- MATH-CONTENT:START -->

# Algorithms and Chance: complete mathematical theory card

> 中文: **Algorithms and Chance**

## Source and coverage

- **Source location:** II.4 §5.1
- **Branch:** computation
- **Definition statements:** 2
- **Theory statements:** 1
- **Formulae:** 1
- **Concept markers:** 2
- **Explicit references:** 3

## Rigorous definitions and definitional statements

### D1. actually

- **Chinese term:** actually
- **Evidence:** PDF p.138-139; confidence `medium`

If one is trying to decide whether a sequence of zeros and ones is actually random— that is, produced by some means such as tossing a coin—then we will be very suspicious of a sequence if we can identify an algorithm that produces the same sequence.

### D2. Definition 2

- **Chinese term:** Definition 2
- **Evidence:** PDF p.138-139; confidence `medium`

The Origins of Modern Mathematics it is not only the case that the limit of the frequency of ones is 1 2, but also that the same is true for any subsequence that can be extracted “by means of a reasonable procedure.” In 1940 Church made this more precise by translating “by means of a reasonable procedure” into “by means of a recursive function.” However, even this condition is too weak: there are such sequences that do not satisfy the “law of the iterated logarithm” (something that a random sequence would satisfy).


## Formulae and mathematical expressions

Formulae are transcribed from the PDF math fonts, script positions, and layout into Markdown LaTeX. Each item retains its Unicode source transcription, page, and confidence; `low` and `medium` items should be checked against the source page. Formula candidates that are incomplete or contain mixed prose are retained as plain-text source fragments instead of being sent to the math renderer.

### F1. mathematical-expression · PDF p.139 · `high`

$$
(n + 1)
$$

- **Source transcription:** `(n + 1)`
- **Context:** the (n + 1)st to the 3nth. One then repeats the pro-
- **Transcription note:** clean mathematical typography


## Theorems, propositions, and theory statements

### T1. Theory statement · PDF p.138-139 · `high`

The Origins of Modern Mathematics it is not only the case that the limit of the frequency of ones is 1 2, but also that the same is true for any subsequence that can be extracted “by means of a reasonable procedure.” In 1940 Church made this more precise by translating “by means of a reasonable procedure” into “by means of a recursive function.” However, even this condition is too weak: there are such sequences that do not satisfy the “law of the iterated logarithm” (something that a random sequence would satisfy).


## Mathematical concept inventory

- **Pseudorandom Numbers — Pseudorandom 数** · PDF p.138
- **actually — actually** · PDF p.139

## Expanded source cross-references

### R1. Quantum Computation (III.74)

- **Chinese title:** 量子计算
- **Graph node:** `concept-quantum-computation`
- **Occurrences:** 1
- **Evidence PDF pages:** 138
> of the notion of a quantum algorithm : for more about this, see quantum computation [III.74]. The following simple example illustrates how chance

### R2. Randomized Computation (IV.20 §6)

- **Chinese title:** Randomized Computation
- **Graph node:** `section-field-computational-complexity-6-randomized-computation-e94e90f`
- **Occurrences:** 1
- **Evidence PDF pages:** 139
> randomness are discussed in depth in computational complexity [IV.20 §§6, 7], and a formal definition of “pseudorandom generators” can be found there. (See

### R3. Distinguishing Prime Numbers from Composite Numbers (IV.3 §2)

- **Chinese title:** Distinguishing Prime Numbers from Composite Numbers
- **Graph node:** `section-field-computational-number-theory-2-distinguishing-prime-numbers-from-composite-numb-82596da`
- **Occurrences:** 1
- **Evidence PDF pages:** 139
> “pseudorandom generators” can be found there. (See also computational number theory [IV.3 §2] for an account of a famous randomized algorithm for testing


## Verification boundary

Definition sentences, theory statements, and concept markers come from the PDF text layer; formulae are transcribed from math-font and geometric information. Every item retains a PDF page and confidence flag. Complex matrices, fractions, radicals, scripts, and multiline expressions should still be checked against the source PDF.

<!-- MATH-CONTENT:END -->
