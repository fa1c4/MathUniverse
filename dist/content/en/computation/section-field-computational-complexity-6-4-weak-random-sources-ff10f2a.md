---
id: section-field-computational-complexity-6-4-weak-random-sources-ff10f2a
lang: en
name: Weak Random Sources
name_other: 弱随机源
name_cn: 弱随机源
name_en: Weak Random Sources
kind: section
kind_label: Source section
branch: computation
branch_name: Computation, Algorithms & Numerics
summary: Within “Computational Complexity,” this section develops the topic's definitions, questions, examples, and conceptual
  relationships for “Weak Random Sources.” It is indexed as part of Computation, Algorithms & Numerics and connected to the
  source hierarchy and every explicit cross-reference detected in the book.
summary_cn: 本节围绕“弱随机源”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“计算复杂性”以及计算、算法与数值知识体系中的位置。
summary_en: Within “Computational Complexity,” this section develops the topic's definitions, questions, examples, and conceptual
  relationships for “Weak Random Sources.” It is indexed as part of Computation, Algorithms & Numerics and connected to the
  source hierarchy and every explicit cross-reference detected in the book.
intuition: ''
objects:
- randomness extractors
- one-way functions
- on average
key_ideas: []
questions:
- Is the problem computable?
- How much time and memory does an algorithm require?
- Is the approximation error stable?
section: IV.20 §6.4
book_page: 599
book_page_end: 599
pdf_page: 622
pdf_page_end: 622
author: Oded Goldreich and Avi Wigderson
status: null
status_cn: null
status_en: null
level: 4
value: 1.9200000000000002
color: '#8b5cf6'
keywords:
- 弱随机源
- Weak Random Sources
- IV.20 §6.4
- 计算复杂性
- Computational Complexity
- randomness extractors
- one-way functions
- on average
source_synopsis_en: ''
outline: []
parent: section-field-computational-complexity-6-randomized-computation-e94e90f
parent_article: field-computational-complexity
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: d101cef3690135c39b4fc8e1e07670c2ac41fd6b48600eba3d27def6aa93b6fd
source_character_count: 2936
content_path: en/computation/section-field-computational-complexity-6-4-weak-random-sources-ff10f2a.md
relations:
- target: section-field-computational-complexity-6-randomized-computation-e94e90f
  type: belongs_to
  label: belongs to
  note: Weak Random Sources is a source-section node nested under Randomized Computation.
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
math_content_version: 0.5.0
source_catalog_id: section-field-computational-complexity-6-4-weak-random-sources-ff10f2a
definition_count: 3
theory_statement_count: 2
formula_count: 2
concept_marker_count: 4
expanded_reference_count: 0
formula_confidence:
  high: 1
  medium: 1
---

# Weak Random Sources

> 中文：**弱随机源**

## Overview

Within “Computational Complexity,” this section develops the topic's definitions, questions, examples, and conceptual relationships for “Weak Random Sources.” It is indexed as part of Computation, Algorithms & Numerics and connected to the source hierarchy and every explicit cross-reference detected in the book.

## Knowledge-map coordinates

- Type: **Source section**
- Branch: **Computation, Algorithms & Numerics**
- Source location: **IV.20 §6.4**
- Printed page: **599**
- PDF page: **622**
- Author: **Oded Goldreich and Avi Wigderson**
- Parent article: **Computational Complexity** / 计算复杂性

## Guiding questions

- Is the problem computable?
- How much time and memory does an algorithm require?
- Is the approximation error stable?

## Direct connections

- **belongs to** → **Randomized Computation**: Weak Random Sources is a source-section node nested under Randomized Computation.

## Provenance and scope

This is an original structural synopsis based on the source hierarchy, page coordinates, and explicit cross-references. It is not a reproduction or paragraph-by-paragraph translation of the book.

<!-- MATH-CONTENT:START -->

# Weak Random Sources: complete mathematical theory card

> 中文: **Weak Random Sources**

## Source and coverage

- **Source location:** IV.20 §6.4
- **Branch:** computation
- **Definition statements:** 3
- **Theory statements:** 2
- **Formulae:** 2
- **Concept markers:** 4
- **Explicit references:** 0

## Rigorous definitions and definitional statements

### D1. randomness extractors

- **Chinese term:** randomness extractors
- **Evidence:** PDF p.622; confidence `medium`

Algorithms that convert imperfect randomness into a stream of almost completely independent and unbiased bits are called randomness extractors, and near optimal ones have been constructed.

### D2. Definition 2

- **Chinese term:** Definition 2
- **Evidence:** PDF p.622; confidence `medium`

A simple solution consists of tossing the coin twice, outputting 1 if the result is Heads followed by Tails and 0 if the result is Tails followed by Heads, and otherwise continuing to the next attempt.

### D3. Definition 3

- **Chinese term:** Definition 3
- **Evidence:** PDF p.622; confidence `medium`

Here a good solution consists of tossing all coins and outputting the parity of the number of Heads.


## Formulae and mathematical expressions

Formulae are transcribed from the PDF math fonts, script positions, and layout into Markdown LaTeX. Each item retains its Unicode source transcription, page, and confidence; `low` and `medium` items should be checked against the source page. Formula candidates that are incomplete or contain mixed prose are retained as plain-text source fragments instead of being sent to the math renderer.

### F1. inequality · PDF p.622 · `high`

$$
< p <_{3} 2
$$

- **Source transcription:** `3< p < 2`
- **Context:** age. For example, for factoring it is believed that the are in possession of a biased coin that has probability 3, but you do 3, 2
- **Transcription note:** clean mathematical typography

### F2. mathematical-expression · PDF p.622 · `medium`

$$
P \ne NP
$$

- **Source transcription:** `P ≠NP`
- **Context:** If P ≠NP, as almost everybody believes, then there
- **Transcription note:** fragment, residual prose, or long multi-line expression


## Theorems, propositions, and theory statements

### T1. Theory statement · PDF p.622 · `medium`

It can be shown that the outcome will be 1 with a probability that is exponentially (in n) close to 1 2.

### T2. Theory statement · PDF p.622 · `medium`

It can be shown that in this case you cannot do better than simply outputting the outcome of the first coin.


## Mathematical concept inventory

- **randomness extractors — randomness extractors** · PDF p.622
- **one-way functions — one-way 函数** · PDF p.622
- **on aver- — aver** · PDF p.622
- **age — age** · PDF p.622

## Expanded source cross-references

No explicit bracketed cross-reference was detected in this source interval.

## Verification boundary

Definition sentences, theory statements, and concept markers come from the PDF text layer; formulae are transcribed from math-font and geometric information. Every item retains a PDF page and confidence flag. Complex matrices, fractions, radicals, scripts, and multiline expressions should still be checked against the source PDF.

<!-- MATH-CONTENT:END -->
