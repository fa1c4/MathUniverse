---
id: section-field-extremal-combinatorics-3-1-random-structures-67c5e30
lang: en
name: Random Structures
name_other: 随机结构
name_cn: 随机结构
name_en: Random Structures
kind: section
kind_label: Source section
branch: combinatorics
branch_name: Combinatorics
summary: Within “Extremal and Probabilistic Combinatorics,” this section develops the topic's definitions, questions, examples,
  and conceptual relationships for “Random Structures.” It is indexed as part of Combinatorics and connected to the source
  hierarchy and every explicit cross-reference detected in the book.
summary_cn: 本节围绕“随机结构”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“极值与概率组合”以及组合数学知识体系中的位置。
summary_en: Within “Extremal and Probabilistic Combinatorics,” this section develops the topic's definitions, questions, examples,
  and conceptual relationships for “Random Structures.” It is indexed as part of Combinatorics and connected to the source
  hierarchy and every explicit cross-reference detected in the book.
intuition: ''
objects:
- second moment
- method
- monotone
- giant component
- phase transitions
- one
key_ideas: []
questions:
- How many objects are there?
- What is the largest structure satisfying the constraints?
- What does a typical random structure look like?
section: IV.19 §3.1
book_page: 572
book_page_end: 573
pdf_page: 595
pdf_page_end: 596
author: Noga Alon and Michael Krivelevich
status: null
status_cn: null
status_en: null
level: 4
value: 1.9200000000000002
color: '#34d399'
keywords:
- 随机结构
- Random Structures
- IV.19 §3.1
- 极值与概率组合
- Extremal and Probabilistic Combinatorics
- second moment
- method
- monotone
- giant component
- phase transitions
- one
source_synopsis_en: ''
outline: []
parent: section-field-extremal-combinatorics-3-probabilistic-combinatorics-234d8d1
parent_article: field-extremal-combinatorics
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: 625d4448192b5ec11df227c99035f4ec4a5a0c683ec1cfdd3d4011f184802b1f
source_character_count: 3979
content_path: en/combinatorics/section-field-extremal-combinatorics-3-1-random-structures-67c5e30.md
relations:
- target: section-field-extremal-combinatorics-3-probabilistic-combinatorics-234d8d1
  type: belongs_to
  label: belongs to
  note: Random Structures is a source-section node nested under Probabilistic Combinatorics.
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: field-critical-phenomena
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Random Structures to Probabilistic Models of Critical Phenomena (IV.25); 1 occurrence(s)
    are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 596
  count: 1
  evidence_en:
  - discussed in probabilistic models of critical phenomena [IV.25]. A result of Friedgut shows that the phase transition
    for a graph property that is “global,”
math_content_version: 0.5.0
source_catalog_id: section-field-extremal-combinatorics-3-1-random-structures-67c5e30
definition_count: 2
theory_statement_count: 2
formula_count: 6
concept_marker_count: 6
expanded_reference_count: 1
formula_confidence:
  high: 5
  medium: 1
---

# Random Structures

> 中文：**随机结构**

## Overview

Within “Extremal and Probabilistic Combinatorics,” this section develops the topic's definitions, questions, examples, and conceptual relationships for “Random Structures.” It is indexed as part of Combinatorics and connected to the source hierarchy and every explicit cross-reference detected in the book.

## Knowledge-map coordinates

- Type: **Source section**
- Branch: **Combinatorics**
- Source location: **IV.19 §3.1**
- Printed page: **572**
- PDF page: **595**
- Author: **Noga Alon and Michael Krivelevich**
- Parent article: **Extremal and Probabilistic Combinatorics** / 极值与概率组合

## Guiding questions

- How many objects are there?
- What is the largest structure satisfying the constraints?
- What does a typical random structure look like?

## Direct connections

- **belongs to** → **Probabilistic Combinatorics**: Random Structures is a source-section node nested under Probabilistic Combinatorics.
- **book cross-reference** → **Probabilistic Models of Critical Phenomena**: The source explicitly points from Random Structures to Probabilistic Models of Critical Phenomena (1 aggregated occurrence).

## Provenance and scope

This is an original structural synopsis based on the source hierarchy, page coordinates, and explicit cross-references. It is not a reproduction or paragraph-by-paragraph translation of the book.

<!-- MATH-CONTENT:START -->

# Random Structures: complete mathematical theory card

> 中文: **Random Structures**

## Source and coverage

- **Source location:** IV.19 §3.1
- **Branch:** combinatorics
- **Definition statements:** 2
- **Theory statements:** 2
- **Formulae:** 6
- **Concept markers:** 6
- **Explicit references:** 1

## Rigorous definitions and definitional statements

### D1. monotone

- **Chinese term:** monotone
- **Evidence:** PDF p.595-596; confidence `medium`

A striking discovery of Erd˝os and Rényi was that many properties of graphs “emerge very suddenly.” Some examples are “contains a Hamilton cycle,” “is not planar,” and “is connected.” These properties are all monotone, which means that if a graph G has the property and you add an edge to G, then the resulting graph still has the property.

### D2. Definition 2

- **Chinese term:** Definition 2
- **Evidence:** PDF p.595-596; confidence `medium`

Another interesting early discovery in the study of random graphs was that many of the basic parameters of graphs are highly “concentrated.” A striking example that illustrates what this means is the fact that, for any fixed value of p and for most values of n, almost all graphs G(n, p) have the same clique number.


## Formulae and mathematical expressions

Formulae are transcribed from the PDF math fonts, script positions, and layout into Markdown LaTeX. Each item retains its Unicode source transcription, page, and confidence; `low` and `medium` items should be checked against the source page. Formula candidates that are incomplete or contain mixed prose are retained as plain-text source fragments instead of being sent to the math renderer.

### F1. inequality · PDF p.596 · `high`

$$
r(n) < n^{\alpha}
$$

- **Source transcription:** `r(n) < nα`
- **Context:** valued function r(n) < nα, there exists a function
- **Transcription note:** clean mathematical typography

### F2. probability · PDF p.596 · `high`

$$
p =^{1}
$$

- **Source transcription:** `p =1`
- **Context:** ber of G(n, p), even in the most basic and important the random graph G(n, p) has it. Because the property is monotone, f(p) increases as p increases. What occur with equal probability), remains an intriguing
- **Transcription note:** clean mathematical typography

### F3. inequality · PDF p.596 · `high`

$$
R(k, k) > n
$$

- **Source transcription:** `R(k, k) > n`
- **Context:** then R(k, k) > n. That is, there is a red/blue coloring
- **Transcription note:** clean mathematical typography

### F4. equation-or-identity · PDF p.596 · `high`

$$
n = ⌊2^{k/ 2} ⌋
$$

- **Source transcription:** `n = ⌊2k/2⌋`
- **Context:** blue. Notice that the number n = ⌊2k/2⌋satisfies the
- **Transcription note:** clean mathematical typography

### F5. mathematical-expression · PDF p.596 · `high`

$$
r + 1.
$$

- **Source transcription:** `r + 1.`
- **Context:** number is almost certainly equal either to r or to r + 1.
- **Transcription note:** clean mathematical typography

### F6. mathematical-expression · PDF p.596 · `medium`

$$
(1/p)
$$

- **Source transcription:** `(1/p)`
- **Context:** In both cases, r is roughly 2 log n/ log(1/p). The proof
- **Transcription note:** fragment, residual prose, or long multi-line expression


## Theorems, propositions, and theory statements

### T1. Theory statement · PDF p.595-596 · `medium`

A result of Friedgut shows that the phase transition for a graph property that is “global,” in a sense that can be made precise, is sharper than the one for a “local” property.

### T2. Theory statement · PDF p.595-596 · `medium`

In particular, it can be shown that for every α < 1 2 and every integervalued function r(n) < n α, there exists a function p(n) such that the chromatic number of G(n, p(n)) is precisely r(n) almost surely.


## Mathematical concept inventory

- **second moment — second moment** · PDF p.596
- **method — 方法** · PDF p.596
- **monotone — monotone** · PDF p.596
- **giant component — giant component** · PDF p.596
- **phase transitions — 相变** · PDF p.596
- **one — 一** · PDF p.596

## Expanded source cross-references

### R1. Probabilistic Models of Critical Phenomena (IV.25)

- **Chinese title:** 临界现象的概率模型
- **Graph node:** `field-critical-phenomena`
- **Occurrences:** 1
- **Evidence PDF pages:** 596
> discussed in probabilistic models of critical phenomena [IV.25]. A result of Friedgut shows that the phase transition for a graph property that is “global,”


## Verification boundary

Definition sentences, theory statements, and concept markers come from the PDF text layer; formulae are transcribed from math-font and geometric information. Every item retains a PDF page and confidence flag. Complex matrices, fractions, radicals, scripts, and multiline expressions should still be checked against the source PDF.

<!-- MATH-CONTENT:END -->
