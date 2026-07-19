---
id: section-field-computational-complexity-2-3-efficient-computation-and-p-d08781f
lang: en
name: Efficient Computation and P
name_other: 高效计算与 P 类
name_cn: 高效计算与 P 类
name_en: Efficient Computation and P
kind: section
kind_label: Source section
branch: computation
branch_name: Computation, Algorithms & Numerics
summary: Within “Computational Complexity,” this section focuses on computation, algorithms, efficiency, or constructive procedures
  for “Efficient Computation and P.” It is indexed as part of Computation, Algorithms & Numerics and connected to the source
  hierarchy and every explicit cross-reference detected in the book.
summary_cn: 本节围绕“高效计算与 P 类”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“计算复杂性”以及计算、算法与数值知识体系中的位置。
summary_en: Within “Computational Complexity,” this section focuses on computation, algorithms, efficiency, or constructive
  procedures for “Efficient Computation and P.” It is indexed as part of Computation, Algorithms & Numerics and connected
  to the source hierarchy and every explicit cross-reference detected in the book.
intuition: ''
objects:
- efficient
- terminates in polynomial time
- subroutines
- inefficient
- diagonalization
key_ideas: []
questions:
- Is the problem computable?
- How much time and memory does an algorithm require?
- Is the approximation error stable?
section: IV.20 §2.3
book_page: 579
book_page_end: 580
pdf_page: 602
pdf_page_end: 603
author: Oded Goldreich and Avi Wigderson
status: null
status_cn: null
status_en: null
level: 4
value: 1.9200000000000002
color: '#8b5cf6'
keywords:
- 高效计算与 P 类
- Efficient Computation and P
- IV.20 §2.3
- 计算复杂性
- Computational Complexity
- efficient
- terminates in polynomial time
- subroutines
- inefficient
- diagonalization
source_synopsis_en: ''
outline: []
parent: section-field-computational-complexity-2-efficiency-and-complexity-6dcd541
parent_article: field-computational-complexity
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: f9fd5e5c53de05f9f44c7aed1456aa8de35a6f23905b376af43d27ca0dbe88af
source_character_count: 5060
content_path: en/computation/section-field-computational-complexity-2-3-efficient-computation-and-p-d08781f.md
relations:
- target: section-field-computational-complexity-2-efficiency-and-complexity-6dcd541
  type: belongs_to
  label: belongs to
  note: Efficient Computation and P is a source-section node nested under Efficiency and Complexity.
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: concept-determinants
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Efficient Computation and P to Determinants (III.15); 1 occurrence(s) are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 602
  count: 1
  evidence_en:
  - bers in increasing order, computing the determinant [III.15] of a matrix (provided one uses row operations rather than
    substituting the entries directly into the
math_content_version: 0.5.0
source_catalog_id: section-field-computational-complexity-2-3-efficient-computation-and-p-d08781f
definition_count: 4
theory_statement_count: 1
formula_count: 2
concept_marker_count: 5
expanded_reference_count: 1
formula_confidence:
  high: 1
  medium: 1
---

# Efficient Computation and P

> 中文：**高效计算与 P 类**

## Overview

Within “Computational Complexity,” this section focuses on computation, algorithms, efficiency, or constructive procedures for “Efficient Computation and P.” It is indexed as part of Computation, Algorithms & Numerics and connected to the source hierarchy and every explicit cross-reference detected in the book.

## Knowledge-map coordinates

- Type: **Source section**
- Branch: **Computation, Algorithms & Numerics**
- Source location: **IV.20 §2.3**
- Printed page: **579**
- PDF page: **602**
- Author: **Oded Goldreich and Avi Wigderson**
- Parent article: **Computational Complexity** / 计算复杂性

## Guiding questions

- Is the problem computable?
- How much time and memory does an algorithm require?
- Is the approximation error stable?

## Direct connections

- **belongs to** → **Efficiency and Complexity**: Efficient Computation and P is a source-section node nested under Efficiency and Complexity.
- **book cross-reference** → **Determinants**: The source explicitly points from Efficient Computation and P to Determinants (1 aggregated occurrence).

## Provenance and scope

This is an original structural synopsis based on the source hierarchy, page coordinates, and explicit cross-references. It is not a reproduction or paragraph-by-paragraph translation of the book.

<!-- MATH-CONTENT:START -->

# Efficient Computation and P: complete mathematical theory card

> 中文: **Efficient Computation and P**

## Source and coverage

- **Source location:** IV.20 §2.3
- **Branch:** computation
- **Definition statements:** 4
- **Theory statements:** 1
- **Formulae:** 2
- **Concept markers:** 5
- **Explicit references:** 1

## Rigorous definitions and definitional statements

### D1. terminates in polynomial time

- **Chinese term:** 多项式 time中的terminates
- **Evidence:** PDF p.602-603; confidence `medium`

If M is an algorithm, then we regard it as efficient if and only if it terminates in polynomial time.

### D2. Definition 2

- **Chinese term:** Definition 2
- **Evidence:** PDF p.602-603; confidence `medium`

This means that there are constants c and k such that the worst-case complexity T M always satisfies the inequality T M (n) ⩽ cn k.

### D3. Definition 3

- **Chinese term:** Definition 3
- **Evidence:** PDF p.602-603; confidence `medium`

A decision problem S ⊆ I is solvable in polynomial time if there is a Turing machine M, terminating in polynomial time, such that M(x) = 1 if and only if x ∈ S.

### D4. Definition 4

- **Chinese term:** Definition 4
- **Evidence:** PDF p.602-603; confidence `medium`

(Roughly speaking, EXP consists of problems that can be solved in exponential time: the polynomial p makes the definition more robust and less dependent on the precise nature of encodings, etc.) If you use trial division to test the primality of a number N with n digits in its binary expansion, then you √ N long-division calculations.


## Formulae and mathematical expressions

Formulae are transcribed from the PDF math fonts, script positions, and layout into Markdown LaTeX. Each item retains its Unicode source transcription, page, and confidence; `low` and `medium` items should be checked against the source page. Formula candidates that are incomplete or contain mixed prose are retained as plain-text source fragments instead of being sent to the math renderer.

### F1. inequality · PDF p.602 · `high`

$$
T_{M} (n) \le cn^{k}
$$

- **Source transcription:** `TM(n) ⩽cnk`
- **Context:** inequality TM(n) ⩽cnk. In other words, the time taken
- **Transcription note:** clean mathematical typography

### F2. mathematical-expression · PDF p.603 · `medium`

$$
P \ne EXP
$$

- **Source transcription:** `P ≠EXP`
- **Context:** called diagonalization) that P ≠EXP; furthermore,
- **Transcription note:** fragment, residual prose, or long multi-line expression


## Theorems, propositions, and theory statements

### T1. Formula / identity · PDF p.602-603 · `medium`

Other familiar examples of tasks with efficient algorithms are putting a set of numbers in increasing order, computing the determinant [III.15] of a matrix (provided one uses row operations rather than substituting the entries directly into the formula), solving linear equations by Gaussian elimination, finding the shortest path in a given network, and more.


## Mathematical concept inventory

- **efficient — 高效** · PDF p.602
- **terminates in polynomial time — 多项式 time中的terminates** · PDF p.602
- **subroutines — subroutines** · PDF p.602
- **inefficient — inefficient** · PDF p.603
- **diagonalization — diagonalization** · PDF p.603

## Expanded source cross-references

### R1. Determinants (III.15)

- **Chinese title:** 行列式
- **Graph node:** `concept-determinants`
- **Occurrences:** 1
- **Evidence PDF pages:** 602
> bers in increasing order, computing the determinant [III.15] of a matrix (provided one uses row operations rather than substituting the entries directly into the


## Verification boundary

Definition sentences, theory statements, and concept markers come from the PDF text layer; formulae are transcribed from math-font and geometric information. Every item retains a PDF page and confidence flag. Complex matrices, fractions, radicals, scripts, and multiline expressions should still be checked against the source PDF.

<!-- MATH-CONTENT:END -->
