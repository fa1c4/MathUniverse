---
id: section-field-computational-complexity-2-1-complexity-of-algorithms-d963f87
lang: en
name: Complexity of Algorithms
name_other: 算法复杂度
name_cn: 算法复杂度
name_en: Complexity of Algorithms
kind: section
kind_label: Source section
branch: computation
branch_name: Computation, Algorithms & Numerics
summary: Within “Computational Complexity,” this section focuses on computation, algorithms, efficiency, or constructive procedures
  for “Complexity of Algorithms.” It is indexed as part of Computation, Algorithms & Numerics and connected to the source
  hierarchy and every explicit cross-reference detected in the book.
summary_cn: 本节围绕“算法复杂度”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“计算复杂性”以及计算、算法与数值知识体系中的位置。
summary_en: Within “Computational Complexity,” this section focuses on computation, algorithms, efficiency, or constructive
  procedures for “Complexity of Algorithms.” It is indexed as part of Computation, Algorithms & Numerics and connected to
  the source hierarchy and every explicit cross-reference detected in the book.
intuition: ''
objects:
- complexity
- complexity function
- worstcase complexity
- time complexity
key_ideas: []
questions:
- Is the problem computable?
- How much time and memory does an algorithm require?
- Is the approximation error stable?
section: IV.20 §2.1
book_page: 578
book_page_end: 578
pdf_page: 601
pdf_page_end: 601
author: Oded Goldreich and Avi Wigderson
status: null
status_cn: null
status_en: null
level: 4
value: 1.9200000000000002
color: '#8b5cf6'
keywords:
- 算法复杂度
- Complexity of Algorithms
- IV.20 §2.1
- 计算复杂性
- Computational Complexity
- complexity
- complexity function
- worstcase complexity
- time complexity
source_synopsis_en: ''
outline: []
parent: section-field-computational-complexity-2-efficiency-and-complexity-6dcd541
parent_article: field-computational-complexity
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: 0260d69ee6af00cc59278f9c2eb50bf61d77785b503fd0c5a234eab1c64deed8
source_character_count: 1943
content_path: en/computation/section-field-computational-complexity-2-1-complexity-of-algorithms-d963f87.md
relations:
- target: section-field-computational-complexity-2-efficiency-and-complexity-6dcd541
  type: belongs_to
  label: belongs to
  note: Complexity of Algorithms is a source-section node nested under Efficiency and Complexity.
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
math_content_version: 0.5.0
source_catalog_id: section-field-computational-complexity-2-1-complexity-of-algorithms-d963f87
definition_count: 2
theory_statement_count: 1
formula_count: 5
concept_marker_count: 5
expanded_reference_count: 0
formula_confidence:
  high: 5
---

# Complexity of Algorithms

> 中文：**算法复杂度**

## Overview

Within “Computational Complexity,” this section focuses on computation, algorithms, efficiency, or constructive procedures for “Complexity of Algorithms.” It is indexed as part of Computation, Algorithms & Numerics and connected to the source hierarchy and every explicit cross-reference detected in the book.

## Knowledge-map coordinates

- Type: **Source section**
- Branch: **Computation, Algorithms & Numerics**
- Source location: **IV.20 §2.1**
- Printed page: **578**
- PDF page: **601**
- Author: **Oded Goldreich and Avi Wigderson**
- Parent article: **Computational Complexity** / 计算复杂性

## Guiding questions

- Is the problem computable?
- How much time and memory does an algorithm require?
- Is the approximation error stable?

## Direct connections

- **belongs to** → **Efficiency and Complexity**: Complexity of Algorithms is a source-section node nested under Efficiency and Complexity.

## Provenance and scope

This is an original structural synopsis based on the source hierarchy, page coordinates, and explicit cross-references. It is not a reproduction or paragraph-by-paragraph translation of the book.

<!-- MATH-CONTENT:START -->

# Complexity of Algorithms: complete mathematical theory card

> 中文: **Complexity of Algorithms**

## Source and coverage

- **Source location:** IV.20 §2.1
- **Branch:** computation
- **Definition statements:** 2
- **Theory statements:** 1
- **Formulae:** 5
- **Concept markers:** 5
- **Explicit references:** 0

## Rigorous definitions and definitional statements

### D1. Definition 1

- **Chinese term:** Definition 1
- **Evidence:** PDF p.601; confidence `medium`

How can we describe mathematically what it means for a procedure to “take too long to be practical”?

### D2. complexity

- **Chinese term:** 复杂性
- **Evidence:** PDF p.601; confidence `high`

The Turing-machine formalization is particularly useful for answering questions like this, because we can say precisely what a step of a Turing-machine computation is and this allows us to give a precise definition: an algorithm is a Turing machine, and its complexity is defined to be the number of steps the machine takes before halting.


## Formulae and mathematical expressions

Formulae are transcribed from the PDF math fonts, script positions, and layout into Markdown LaTeX. Each item retains its Unicode source transcription, page, and confidence; `low` and `medium` items should be checked against the source page. Formula candidates that are incomplete or contain mixed prose are retained as plain-text source fragments instead of being sent to the math renderer.

### F1. definition · PDF p.601 · `high`

$$
t_{M} (x)
$$

- **Source transcription:** `tM(x)`
- **Context:** define tM(x) to be the number of steps M takes before
- **Transcription note:** clean mathematical typography

### F2. definition · PDF p.601 · `high`

$$
T_{M} :\mathbb{N} \to \mathbb{N}
$$

- **Source transcription:** `TM : N →N`
- **Context:** TM : N →N defined as follows. Given a positive integer
- **Transcription note:** clean mathematical typography

### F3. mathematical-expression · PDF p.601 · `high`

$$
n, T_{M} (n)
$$

- **Source transcription:** `n, TM(n)`
- **Context:** n, TM(n) is the maximum value of tM(x) over all input
- **Transcription note:** clean mathematical typography

### F4. mathematical-expression · PDF p.601 · `high`

$$
T_{M} (n)
$$

- **Source transcription:** `TM(n)`
- **Context:** do not look for an exact formula for TM(n): for most
- **Transcription note:** clean mathematical typography

### F5. definition · PDF p.601 · `high`

$$
s_{M} (x)
$$

- **Source transcription:** `sM(x)`
- **Context:** machine M and an input x, we can define sM(x) to be
- **Transcription note:** clean mathematical typography


## Theorems, propositions, and theory statements

### T1. Formula / identity · PDF p.601 · `medium`

And usually we do not look for an exact formula for T M (n) : for most purposes it is enough to have a good upper bound.


## Mathematical concept inventory

- **complexity — 复杂性** · PDF p.601
- **complexity function — 复杂性函数** · PDF p.601
- **worst- — worst** · PDF p.601
- **case complexity — case 复杂性** · PDF p.601
- **time complexity — time 复杂性** · PDF p.601

## Expanded source cross-references

No explicit bracketed cross-reference was detected in this source interval.

## Verification boundary

Definition sentences, theory statements, and concept markers come from the PDF text layer; formulae are transcribed from math-font and geometric information. Every item retains a PDF page and confidence flag. Complex matrices, fractions, radicals, scripts, and multiline expressions should still be checked against the source PDF.

<!-- MATH-CONTENT:END -->
