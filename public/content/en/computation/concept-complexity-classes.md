---
id: concept-complexity-classes
lang: en
name: Computational Complexity Classes
name_other: 计算复杂性类
name_cn: 计算复杂性类
name_en: Computational Complexity Classes
kind: concept
kind_label: Mathematical concept
branch: computation
branch_name: Computation, Algorithms & Numerics
summary: Computational Complexity Classes is presented as a central concept associated with Computation, Algorithms & Numerics.
  The knowledge card records its mathematical role, motivating questions, representative structure, and links to neighboring
  topics.
summary_cn: 按解决问题所需时间、空间、随机性或量子资源划分计算问题。
summary_en: Computational Complexity Classes is presented as a central concept associated with Computation, Algorithms & Numerics.
  The knowledge card records its mathematical role, motivating questions, representative structure, and links to neighboring
  topics.
intuition: ''
objects:
- verified
- found
- complete
- See
key_ideas: []
questions:
- Is the problem computable?
- How much time and memory does an algorithm require?
- Is the approximation error stable?
section: III.10
book_page: 169
book_page_end: 170
pdf_page: 192
pdf_page_end: 193
author: null
status: null
status_cn: null
status_en: null
level: 2
value: 3.2
color: '#8b5cf6'
keywords:
- 计算复杂性类
- Computational Complexity Classes
- III.10
- 计算、算法与数值
- Computation, Algorithms & Numerics
- verified
- found
- complete
- See
source_synopsis_en: Computational Complexity Classes is presented as a central concept associated with Computation, Algorithms
  & Numerics. The knowledge card records its mathematical role, motivating questions, representative structure, and links
  to neighboring topics.
outline: []
parent: null
parent_article: null
content_status: deep-source-theory-card
translation_quality: curated
source_kind: null
source_sha256: ee2d5fcb2f075375dc86894c5ee1ac31bd277996e4d9bd4b5b8511d28f8918cb
source_character_count: null
content_path: en/computation/concept-complexity-classes.md
relations:
- target: branch-computation
  type: belongs_to
  label: belongs to
  note: Computational Complexity Classes belongs to Computation, Algorithms & Numerics.
  directed: true
  weight: 0.55
  hidden: true
  layer: curated
- target: field-computational-complexity
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Computational Complexity Classes to Computational Complexity (IV.20); 1 occurrence(s)
    are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 193
  count: 1
  evidence_en:
  - classes, are discussed in computational complexity [IV.20]. A vast number of further classes can be found at
- target: concept-euclidean-algorithm
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Computational Complexity Classes to The Euclidean Algorithm and Continued Fractions
    (III.22); 1 occurrence(s) are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 193
  count: 1
  evidence_en:
  - See the euclidean algorithm and continued fractions [III.22] III.11
math_content_version: 0.5.0
source_catalog_id: concept-complexity-classes
definition_count: 5
theory_statement_count: 0
formula_count: 1
concept_marker_count: 5
expanded_reference_count: 2
formula_confidence:
  high: 1
---

# Computational Complexity Classes

> 中文：**计算复杂性类**

## Overview

Computational Complexity Classes is presented as a central concept associated with Computation, Algorithms & Numerics. The knowledge card records its mathematical role, motivating questions, representative structure, and links to neighboring topics.

## Knowledge-map coordinates

- Type: **Mathematical concept**
- Branch: **Computation, Algorithms & Numerics**
- Source location: **III.10**
- Printed page: **169**
- PDF page: **192**

## Guiding questions

- Is the problem computable?
- How much time and memory does an algorithm require?
- Is the approximation error stable?

## Direct connections

- **belongs to** → **Computation, Algorithms & Numerics**: Computational Complexity Classes belongs to Computation, Algorithms & Numerics.
- **book cross-reference** → **Computational Complexity**: The source explicitly points from Computational Complexity Classes to Computational Complexity (1 aggregated occurrence).
- **book cross-reference** → **Euclidean Algorithm and Continued Fractions**: The source explicitly points from Computational Complexity Classes to Euclidean Algorithm and Continued Fractions (1 aggregated occurrence).

## Provenance and scope

This is an original structural synopsis based on the source hierarchy, page coordinates, and explicit cross-references. It is not a reproduction or paragraph-by-paragraph translation of the book.

<!-- MATH-CONTENT:START -->

# Computational Complexity Classes: complete mathematical theory card

> 中文: **计算复杂性类**

## Source and coverage

- **Source location:** III.10
- **Branch:** computation
- **Definition statements:** 5
- **Theory statements:** 0
- **Formulae:** 1
- **Concept markers:** 5
- **Explicit references:** 2

## Rigorous definitions and definitional statements

### D1. Definition 1

- **Chinese term:** Definition 1
- **Evidence:** PDF p.192-193; confidence `medium`

For instance, the complexity class P consists of all problems that can be performed in “polynomial time”: that is, there is some positive integer k such that if the size of the problem is n (in the example above, the size was the number of digits of the integer to be factorized), then the computation can be carried out in at most n k steps.

### D2. Definition 2

- **Chinese term:** Definition 2
- **Evidence:** PDF p.192-193; confidence `medium`

A problem belongs to P if and only if the time taken to solve it scales up by at most a constant factor when the size of the input scales up by a constant factor.

### D3. ified

- **Chinese term:** ified
- **Evidence:** PDF p.192-193; confidence `medium`

The complexity class NP consists of those computational tasks for which a correct answer can be verified in polynomial time, even if it cannot necessarily be found in polynomial time.

### D4. Definition 4

- **Chinese term:** Definition 4
- **Evidence:** PDF p.192-193; confidence `medium`

PSPACE consists of all problems that can be solved using an amount of memory that grows at most polynomially with the size of the input.

### D5. complete

- **Chinese term:** complete
- **Evidence:** PDF p.192-193; confidence `medium`

These problems are said to be complete for the class in question.


## Formulae and mathematical expressions

Formulae are transcribed from the PDF math fonts, script positions, and layout into Markdown LaTeX. Each item retains its Unicode source transcription, page, and confidence; `low` and `medium` items should be checked against the source page. Formula candidates that are incomplete or contain mixed prose are retained as plain-text source fragments instead of being sent to the math renderer.

### F1. equation-or-identity · PDF p.193 · `high`

$$
P \ne NP
$$

- **Source transcription:** `P ̸= NP`
- **Context:** to prove that P ̸= NP: this problem is widely consid-
- **Transcription note:** clean mathematical typography


## Theorems, propositions, and theory statements

No explicit theorem-like statement was detected in this source interval.

## Mathematical concept inventory

- **ver- — ver** · PDF p.193
- **ified — ified** · PDF p.193
- **found — found** · PDF p.193
- **complete — complete** · PDF p.193
- **See — See** · PDF p.193

## Expanded source cross-references

### R1. The Euclidean Algorithm and Continued Fractions (III.22)

- **Chinese title:** 欧几里得算法与连分数
- **Graph node:** `concept-euclidean-algorithm`
- **Occurrences:** 1
- **Evidence PDF pages:** 193
> See the euclidean algorithm and continued fractions [III.22] III.11

### R2. Computational Complexity (IV.20)

- **Chinese title:** 计算复杂性
- **Graph node:** `field-computational-complexity`
- **Occurrences:** 1
- **Evidence PDF pages:** 193
> classes, are discussed in computational complexity [IV.20]. A vast number of further classes can be found at


## Verification boundary

Definition sentences, theory statements, and concept markers come from the PDF text layer; formulae are transcribed from math-font and geometric information. Every item retains a PDF page and confidence flag. Complex matrices, fractions, radicals, scripts, and multiline expressions should still be checked against the source PDF.

<!-- MATH-CONTENT:END -->
