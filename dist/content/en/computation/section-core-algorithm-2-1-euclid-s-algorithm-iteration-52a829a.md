---
id: section-core-algorithm-2-1-euclid-s-algorithm-iteration-52a829a
lang: en
name: 'Euclid’s Algorithm: Iteration'
name_other: 欧几里得算法：迭代
name_cn: 欧几里得算法：迭代
name_en: 'Euclid’s Algorithm: Iteration'
kind: section
kind_label: Source section
branch: computation
branch_name: Computation, Algorithms & Numerics
summary: 'Within “Algorithms,” this section focuses on computation, algorithms, efficiency, or constructive procedures for
  “Euclid’s Algorithm: Iteration.” It is indexed as part of Computation, Algorithms & Numerics and connected to the source
  hierarchy and every explicit cross-reference detected in the book.'
summary_cn: 本节围绕“欧几里得算法：迭代”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“算法的发展”以及计算、算法与数值知识体系中的位置。
summary_en: 'Within “Algorithms,” this section focuses on computation, algorithms, efficiency, or constructive procedures
  for “Euclid’s Algorithm: Iteration.” It is indexed as part of Computation, Algorithms & Numerics and connected to the source
  hierarchy and every explicit cross-reference detected in the book.'
intuition: ''
objects:
- Alternate Subtractions
- well-ordering principle
- Euclidean Divisions
- Euclidean division
- quotient
- remainder
- Generalizations
- Gaussian
- integers
- Elements
- greatest common divisor
key_ideas: []
questions:
- Is the problem computable?
- How much time and memory does an algorithm require?
- Is the approximation error stable?
section: II.4 §2.1
book_page: 107
book_page_end: 108
pdf_page: 130
pdf_page_end: 131
author: Jean-Luc Chabert
status: null
status_cn: null
status_en: null
level: 4
value: 1.9200000000000002
color: '#8b5cf6'
keywords:
- 欧几里得算法：迭代
- 'Euclid’s Algorithm: Iteration'
- II.4 §2.1
- 算法的发展
- Algorithms
- Alternate Subtractions
- well-ordering principle
- Euclidean Divisions
- Euclidean division
- quotient
- remainder
- Generalizations
- Gaussian
- integers
- Elements
- greatest common divisor
source_synopsis_en: ''
outline: []
parent: section-core-algorithm-2-three-historical-examples-712c042
parent_article: history-algorithms
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: fd30be8044e380c83f83c96e014d84b2d1d9f8842f9d04e98f9df65d73f7d546
source_character_count: 6526
content_path: en/computation/section-core-algorithm-2-1-euclid-s-algorithm-iteration-52a829a.md
relations:
- target: section-core-algorithm-2-three-historical-examples-712c042
  type: belongs_to
  label: belongs to
  note: 'Euclid’s Algorithm: Iteration is a source-section node nested under Three Historical Examples.'
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: section-field-computational-complexity-2-efficiency-and-complexity-6dcd541
  type: cross_reference
  label: book cross-reference
  note: 'The source explicitly points from Euclid’s Algorithm: Iteration to Efficiency and Complexity (IV.20 §2); 1 occurrence(s)
    are aggregated.'
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 131
  count: 1
  evidence_en:
  - 'important in practice: the second approach gives rise to a polynomial-time algorithm [IV.20 §2], while the time taken
    by the first is exponentially long.'
- target: concept-euclidean-algorithm
  type: cross_reference
  label: book cross-reference
  note: 'The source explicitly points from Euclid’s Algorithm: Iteration to The Euclidean Algorithm and Continued Fractions
    (III.22); 2 occurrence(s) are aggregated.'
  directed: true
  weight: 0.48
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 130
  - 131
  count: 2
  evidence_en:
  - trate the nature of algorithms is euclid’s algorithm [III.22], which goes back to the third century b.c.e. It is a procedure
    described by euclid [VI.2] to determine
  - ratio a/b is a rational number. This observation leads to the concept of continued fractions [III.22], which are discussed
    in part III. They were not studied explic-
- target: section-concept-rings-ideals-modules-1-rings-f9476d9
  type: cross_reference
  label: book cross-reference
  note: 'The source explicitly points from Euclid’s Algorithm: Iteration to Rings (III.81 §1); 1 occurrence(s) are aggregated.'
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 131
  count: 1
  evidence_en:
  - tion, and multiplication. For example, there is a variant of it that applies to the ring [III.81 §1] Z [i] of Gaussian
    integers , that is, numbers of the form a + b i, where a
math_content_version: 0.5.0
source_catalog_id: section-core-algorithm-2-1-euclid-s-algorithm-iteration-52a829a
definition_count: 5
theory_statement_count: 3
formula_count: 8
concept_marker_count: 12
expanded_reference_count: 3
formula_confidence:
  medium: 1
  high: 6
  low: 1
---

# Euclid’s Algorithm: Iteration

> 中文：**欧几里得算法：迭代**

## Overview

Within “Algorithms,” this section focuses on computation, algorithms, efficiency, or constructive procedures for “Euclid’s Algorithm: Iteration.” It is indexed as part of Computation, Algorithms & Numerics and connected to the source hierarchy and every explicit cross-reference detected in the book.

## Knowledge-map coordinates

- Type: **Source section**
- Branch: **Computation, Algorithms & Numerics**
- Source location: **II.4 §2.1**
- Printed page: **107**
- PDF page: **130**
- Author: **Jean-Luc Chabert**
- Parent article: **Algorithms** / 算法的发展

## Guiding questions

- Is the problem computable?
- How much time and memory does an algorithm require?
- Is the approximation error stable?

## Direct connections

- **belongs to** → **Three Historical Examples**: Euclid’s Algorithm: Iteration is a source-section node nested under Three Historical Examples.
- **book cross-reference** → **Efficiency and Complexity**: The source explicitly points from Euclid’s Algorithm: Iteration to Efficiency and Complexity (1 aggregated occurrence).
- **book cross-reference** → **Euclidean Algorithm and Continued Fractions**: The source explicitly points from Euclid’s Algorithm: Iteration to Euclidean Algorithm and Continued Fractions (2 aggregated occurrences).
- **book cross-reference** → **Rings**: The source explicitly points from Euclid’s Algorithm: Iteration to Rings (1 aggregated occurrence).

## Provenance and scope

This is an original structural synopsis based on the source hierarchy, page coordinates, and explicit cross-references. It is not a reproduction or paragraph-by-paragraph translation of the book.

<!-- MATH-CONTENT:START -->

# Euclid’s Algorithm: Iteration: complete mathematical theory card

> 中文: **Euclid’s Algorithm: Iteration**

## Source and coverage

- **Source location:** II.4 §2.1
- **Branch:** computation
- **Definition statements:** 5
- **Theory statements:** 3
- **Formulae:** 8
- **Concept markers:** 12
- **Explicit references:** 3

## Rigorous definitions and definitional statements

### D1. greatest common divisor

- **Chinese term:** greatest common divisor
- **Evidence:** PDF p.130-131; confidence `high`

(Sometimes the greatest common divisor is known as the highest common factor (hcf).) When one first meets the concept of the greatest common divisor of a and b, it is usually defined to be the largest positive integer that is a divisor (or factor) of both a and b.

### D2. Definition 2

- **Chinese term:** Definition 2
- **Evidence:** PDF p.130-131; confidence `medium`

It is based on two simple observations: (i) if a = b then the gcd of a and b is b (or a); (ii) d is a common divisor of a and b if and only if it is a common divisor of a - b and b, which implies that the gcd of a and b is the same as the gcd of a - b and b.

### D3. Definition 3

- **Chinese term:** Definition 3
- **Evidence:** PDF p.130-131; confidence `medium`

Since the iterative procedure just described produces exactly such a strictly decreasing sequence, the iterations must eventually stop, which means that at some point a k and b k will be equal, and that value is thus the gcd of a and b (see figure 1).

### D4. quotient

- **Chinese term:** quotient
- **Evidence:** PDF p.130-131; confidence `high`

The basic fact underlying this procedure is that if a and b are two positive integers then there are (unique) integers q and r such that 0 ⩽ r < b. a = bq + r and The number q is called the quotient and r is the remainder.

### D5. Definition 5

- **Chinese term:** Definition 5
- **Evidence:** PDF p.130-131; confidence `medium`

It is easy to check that the process will stop if and only if the ratio a/b is a rational number.


## Formulae and mathematical expressions

Formulae are transcribed from the PDF math fonts, script positions, and layout into Markdown LaTeX. Each item retains its Unicode source transcription, page, and confidence; `low` and `medium` items should be checked against the source page. Formula candidates that are incomplete or contain mixed prose are retained as plain-text source fragments instead of being sent to the math renderer.

### F1. mathematical-expression · PDF p.130 · `medium`

$$
a -b \text{and} b.
$$

- **Source transcription:** `a -b and b.`
- **Context:** is a common divisor of a -b and b, which implies that the gcd of a and b is the same as the gcd of
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F2. mathematical-expression · PDF p.130 · `high`

$$
a_{1} -b_{1}
$$

- **Source transcription:** `a1 -b1`
- **Context:** we replace a1 by a1 -b1 and reorganize the numbers
- **Transcription note:** clean mathematical typography

### F3. mathematical-expression · PDF p.131 · `high`

$$
(r, r_{1})
$$

- **Source transcription:** `(r, r1)`
- **Context:** (r, r1), where r1 is the remainder in the division of b
- **Transcription note:** clean mathematical typography

### F4. inequality · PDF p.131 · `high`

$$
0 \le b \le
$$

- **Source transcription:** `0 ≤b ≤`
- **Context:** a and b integers no yes
- **Transcription note:** clean mathematical typography

### F5. inequality · PDF p.131 · `high`

$$
b > r > r_{1} > r_{2} \ge
$$

- **Source transcription:** `b > r > r1 > r2 ⩾`
- **Context:** decreasing (b > r > r1 > r2 ⩾0), so the process stops
- **Transcription note:** clean mathematical typography

### F6. inequality · PDF p.131 · `low`

$$
a_{0} > a_{1} > a_{2} > \cdot \cdot \cdot
$$

- **Source transcription:** `a0 > a1 > a2 > · · ·`
- **Context:** as the well-ordering principle. (iii) A strictly decreasing sequence of positive integers Since the iterative procedure just described produces exactly such a strictly decreasing sequence, the itera-
- **Transcription note:** expression appears truncated

### F7. equation-or-identity · PDF p.131 · `high`

$$
A = BQ+R
$$

- **Source transcription:** `A = BQ+R`
- **Context:** nomials Q and R such that A = BQ+R and either R = 0
- **Transcription note:** clean mathematical typography

### F8. inequality · PDF p.131 · `high`

$$
0 \le r < b.
$$

- **Source transcription:** `0 ⩽r < b.`
- **Context:** procedure is that if a and b are two positive integers then there are (unique) integers q and r such that a = bq + r and
- **Transcription note:** clean mathematical typography


## Theorems, propositions, and theory statements

### T1. Theory statement · PDF p.130-131 · `medium`

It is based on two simple observations: (i) if a = b then the gcd of a and b is b (or a); (ii) d is a common divisor of a and b if and only if it is a common divisor of a - b and b, which implies that the gcd of a and b is the same as the gcd of a - b and b.

### T2. Theory statement · PDF p.130-131 · `medium`

It is the following fundamental fact about the positive integers, sometimes known as the well-ordering principle.

### T3. Theory statement · PDF p.130-131 · `medium`

As Euclid noticed (Elements, Book X, proposition 2), one may also carry out the procedure on pairs of numbers a and b that are not necessarily integers.


## Mathematical concept inventory

- **Alternate Subtractions — Alternate Subtractions** · PDF p.130
- **well-ordering principle — well-ordering 原理** · PDF p.131
- **Euclidean Divisions — Euclidean Divisions** · PDF p.131
- **Euclidean division — Euclidean division** · PDF p.131
- **quotient — quotient** · PDF p.131
- **remain- — remain** · PDF p.131
- **der — der** · PDF p.131
- **Generalizations — Generalizations** · PDF p.131
- **Gaussian — Gaussian** · PDF p.131
- **integers — 整数** · PDF p.131
- **Elements — Elements** · PDF p.131
- **greatest common divisor — greatest common divisor** · PDF p.130

## Expanded source cross-references

### R1. The Euclidean Algorithm and Continued Fractions (III.22)

- **Chinese title:** 欧几里得算法与连分数
- **Graph node:** `concept-euclidean-algorithm`
- **Occurrences:** 2
- **Evidence PDF pages:** 130, 131
> trate the nature of algorithms is euclid’s algorithm [III.22], which goes back to the third century b.c.e. It is a procedure described by euclid [VI.2] to determine
> ratio a/b is a rational number. This observation leads to the concept of continued fractions [III.22], which are discussed in part III. They were not studied explic-

### R2. Rings (III.81 §1)

- **Chinese title:** Rings
- **Graph node:** `section-concept-rings-ideals-modules-1-rings-f9476d9`
- **Occurrences:** 1
- **Evidence PDF pages:** 131
> tion, and multiplication. For example, there is a variant of it that applies to the ring [III.81 §1] Z [i] of Gaussian integers, that is, numbers of the form a + b i, where a

### R3. Efficiency and Complexity (IV.20 §2)

- **Chinese title:** Efficiency and Complexity
- **Graph node:** `section-field-computational-complexity-2-efficiency-and-complexity-6dcd541`
- **Occurrences:** 1
- **Evidence PDF pages:** 131
> important in practice: the second approach gives rise to a polynomial-time algorithm [IV.20 §2], while the time taken by the first is exponentially long.


## Verification boundary

Definition sentences, theory statements, and concept markers come from the PDF text layer; formulae are transcribed from math-font and geometric information. Every item retains a PDF page and confidence flag. Complex matrices, fractions, radicals, scripts, and multiline expressions should still be checked against the source PDF.

<!-- MATH-CONTENT:END -->
