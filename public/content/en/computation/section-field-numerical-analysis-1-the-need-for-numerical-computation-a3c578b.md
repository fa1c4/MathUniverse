---
id: section-field-numerical-analysis-1-the-need-for-numerical-computation-a3c578b
lang: en
name: The Need for Numerical Computation
name_other: 数值计算的必要性
name_cn: 数值计算的必要性
name_en: The Need for Numerical Computation
kind: section
kind_label: Source section
branch: computation
branch_name: Computation, Algorithms & Numerics
summary: Within “Numerical Analysis,” this section focuses on computation, algorithms, efficiency, or constructive procedures
  for “The Need for Numerical Computation.” It is indexed as part of Computation, Algorithms & Numerics and connected to the
  source hierarchy and every explicit cross-reference detected in the book.
summary_cn: 本节围绕“数值计算的必要性”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“数值分析”以及计算、算法与数值知识体系中的位置。
summary_en: Within “Numerical Analysis,” this section focuses on computation, algorithms, efficiency, or constructive procedures
  for “The Need for Numerical Computation.” It is indexed as part of Computation, Algorithms & Numerics and connected to the
  source hierarchy and every explicit cross-reference detected in the book.
intuition: ''
objects:
- algorithms
- Mathematics of Computation
- Numerische Mathematik
- approximation theory
key_ideas: []
questions:
- Is the problem computable?
- How much time and memory does an algorithm require?
- Is the approximation error stable?
section: IV.21 §1
book_page: 604
book_page_end: 605
pdf_page: 627
pdf_page_end: 628
author: Lloyd N. Trefethen
status: null
status_cn: null
status_en: null
level: 3
value: 2.45
color: '#8b5cf6'
keywords:
- 数值计算的必要性
- The Need for Numerical Computation
- IV.21 §1
- 数值分析
- Numerical Analysis
- algorithms
- Mathematics of Computation
- Numerische Mathematik
- approximation theory
source_synopsis_en: ''
outline: []
parent: field-numerical-analysis
parent_article: field-numerical-analysis
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: c7e15d7547608ee6561505c85bfbabdd23bccdfc527cee4e4f0ffb1dd651e7e5
source_character_count: 4696
content_path: en/computation/section-field-numerical-analysis-1-the-need-for-numerical-computation-a3c578b.md
relations:
- target: field-numerical-analysis
  type: belongs_to
  label: belongs to
  note: The Need for Numerical Computation is a source-section node nested under Numerical Analysis.
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: section-article-i-3-some-fundamental-mathematical-definitions-4-3-eigenvalues-and-eigenvectors-49008f3
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from The Need for Numerical Computation to Eigenvalues and Eigenvectors (I.3 §4.3); 1
    occurrence(s) are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 627
  count: 1
  evidence_en:
  - generally be solved in this manner. (iv) Find an eigenvalue [I.3 §4.3] of an n × n matrix. (v) Minimize a function of
    several variables.
- target: result-quintic
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from The Need for Numerical Computation to The Insolubility of the Quintic (V.21); 1
    occurrence(s) are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 627
  count: 1
  evidence_en:
  - more than 250 years later; see the insolubility of the quintic [V.21] for more details). Thus, in a certain philosophical
    sense the root-finding problems for
math_content_version: 0.5.0
source_catalog_id: section-field-numerical-analysis-1-the-need-for-numerical-computation-a3c578b
definition_count: 1
theory_statement_count: 5
formula_count: 2
concept_marker_count: 6
expanded_reference_count: 2
formula_confidence:
  high: 2
---

# The Need for Numerical Computation

> 中文：**数值计算的必要性**

## Overview

Within “Numerical Analysis,” this section focuses on computation, algorithms, efficiency, or constructive procedures for “The Need for Numerical Computation.” It is indexed as part of Computation, Algorithms & Numerics and connected to the source hierarchy and every explicit cross-reference detected in the book.

## Knowledge-map coordinates

- Type: **Source section**
- Branch: **Computation, Algorithms & Numerics**
- Source location: **IV.21 §1**
- Printed page: **604**
- PDF page: **627**
- Author: **Lloyd N. Trefethen**
- Parent article: **Numerical Analysis** / 数值分析

## Guiding questions

- Is the problem computable?
- How much time and memory does an algorithm require?
- Is the approximation error stable?

## Direct connections

- **belongs to** → **Numerical Analysis**: The Need for Numerical Computation is a source-section node nested under Numerical Analysis.
- **book cross-reference** → **Eigenvalues and Eigenvectors**: The source explicitly points from The Need for Numerical Computation to Eigenvalues and Eigenvectors (1 aggregated occurrence).
- **book cross-reference** → **Insolubility of the Quintic**: The source explicitly points from The Need for Numerical Computation to Insolubility of the Quintic (1 aggregated occurrence).

## Provenance and scope

This is an original structural synopsis based on the source hierarchy, page coordinates, and explicit cross-references. It is not a reproduction or paragraph-by-paragraph translation of the book.

<!-- MATH-CONTENT:START -->

# The Need for Numerical Computation: complete mathematical theory card

> 中文: **The Need for Numerical Computation**

## Source and coverage

- **Source location:** IV.21 §1
- **Branch:** computation
- **Definition statements:** 1
- **Theory statements:** 5
- **Formulae:** 2
- **Concept markers:** 6
- **Explicit references:** 2

## Rigorous definitions and definitional statements

### D1. algorithms

- **Chinese term:** 算法的发展
- **Evidence:** PDF p.627-628; confidence `medium`

Numerical analysis is the study of algorithms for solving the problems of continuous mathematics, by which we mean problems involving real or complex variables.


## Formulae and mathematical expressions

Formulae are transcribed from the PDF math fonts, script positions, and layout into Markdown LaTeX. Each item retains its Unicode source transcription, page, and confidence; `low` and `medium` items should be checked against the source page. Formula candidates that are incomplete or contain mixed prose are retained as plain-text source fragments instead of being sent to the math renderer.

### F1. equation-or-identity · PDF p.627 · `high`

$$
p(z) = c_{0} + c_{1}z + c_{2}z^{2} + c_{3}z^{3} + c_{4}z^{4},
$$

- **Source transcription:** `p(z) = c0 + c1z + c2z2+ c3z3+ c4z4,`
- **Context:** approximate solutions by an elementary example. Suppose we have one polynomial of degree 4, and another of degree 5, q(z) = d0 + d1z + d2z2+ d3z3+ d4z4+ d5z5.
- **Transcription note:** clean mathematical typography

### F2. equation-or-identity · PDF p.627 · `high`

$$
q(z) = d_{0} + d_{1}z + d_{2}z^{2} + d_{3}z^{3} + d_{4}z^{4} + d_{5}z^{5}.
$$

- **Source transcription:** `q(z) = d0 + d1z + d2z2+ d3z3+ d4z4+ d5z5.`
- **Context:** p(z) = c0 + c1z + c2z2+ c3z3+ c4z4, and another of degree 5, It is well-known that there is an explicit formula that expresses the roots of p in terms of radicals (discov-
- **Transcription note:** clean mathematical typography


## Theorems, propositions, and theory statements

### T1. Theory statement · PDF p.627-628 · `medium`

It is often noted that the scientific revolution was set in motion when Galileo and others made it a principle that everything must be measured.

### T2. Formula / identity · PDF p.627-628 · `medium`

In most cases the job could not be done even in principle by formulas, for most mathematical problems cannot be solved by a finite sequence of elementary operations.

### T3. Formula / identity · PDF p.627-628 · `medium`

It is well-known that there is an explicit formula that expresses the roots of p in terms of radicals (discovered by Ferrari around 1540), but no such formula for the roots of q (as shown by Ruffini and abel [VI.33] more than 250 years later; see the insolubility of the quintic [V.21] for more details).

### T4. Formula / identity · PDF p.627-628 · `medium`

Did the computer use an explicit formula?

### T5. Theory statement · PDF p.627-628 · `medium`

Here are three more examples of problems that can be solved in principle by a finite sequence of elementary operations, like finding the roots of p.


## Mathematical concept inventory

- **algorithms — 算法的发展** · PDF p.627
- **Math- — Math** · PDF p.628
- **ematics of Computation — 计算的ematics** · PDF p.628
- **Numerische Mathe- — Numerische Mathe** · PDF p.628
- **matik — matik** · PDF p.628
- **approximation theory — 近似理论** · PDF p.628

## Expanded source cross-references

### R1. Eigenvalues and Eigenvectors (I.3 §4.3)

- **Chinese title:** Eigenvalues and Eigenvectors
- **Graph node:** `section-article-i-3-some-fundamental-mathematical-definitions-4-3-eigenvalues-and-eigenvectors-49008f3`
- **Occurrences:** 1
- **Evidence PDF pages:** 627
> generally be solved in this manner. (iv) Find an eigenvalue [I.3 §4.3] of an n × n matrix. (v) Minimize a function of several variables.

### R2. The Insolubility of the Quintic (V.21)

- **Chinese title:** 五次方程不可根式求解
- **Graph node:** `result-quintic`
- **Occurrences:** 1
- **Evidence PDF pages:** 627
> more than 250 years later; see the insolubility of the quintic [V.21] for more details). Thus, in a certain philosophical sense the root-finding problems for


## Verification boundary

Definition sentences, theory statements, and concept markers come from the PDF text layer; formulae are transcribed from math-font and geometric information. Every item retains a PDF page and confidence flag. Complex matrices, fractions, radicals, scripts, and multiline expressions should still be checked against the source PDF.

<!-- MATH-CONTENT:END -->
