---
id: section-field-computational-number-theory-1-introduction-1ca5ca6
lang: en
name: Introduction
name_other: 引言
name_cn: 引言
name_en: Introduction
kind: section
kind_label: Source section
branch: number-theory
branch_name: Number Theory
summary: Within “Computational Number Theory,” this section introduces the setting, motivation, and vocabulary for “Introduction.”
  It is indexed as part of Number Theory and connected to the source hierarchy and every explicit cross-reference detected
  in the book.
summary_cn: 本节围绕“引言”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“计算数论”以及数论知识体系中的位置。
summary_en: Within “Computational Number Theory,” this section introduces the setting, motivation, and vocabulary for “Introduction.”
  It is indexed as part of Number Theory and connected to the source hierarchy and every explicit cross-reference detected
  in the book.
intuition: ''
objects: []
key_ideas: []
questions:
- Do integer solutions exist?
- How are primes distributed?
- Can local information determine a global solution?
section: IV.3 §1
book_page: 348
book_page_end: 349
pdf_page: 371
pdf_page_end: 372
author: Carl Pomerance
status: null
status_cn: null
status_en: null
level: 3
value: 2.45
color: '#facc15'
keywords:
- 引言
- Introduction
- IV.3 §1
- 计算数论
- Computational Number Theory
source_synopsis_en: ''
outline: []
parent: field-computational-number-theory
parent_article: field-computational-number-theory
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: 1089ed40710de64484396392ea7f9f1e08404dbf9e31497a5b013682a231482b
source_character_count: 3205
content_path: en/number-theory/section-field-computational-number-theory-1-introduction-1ca5ca6.md
relations:
- target: field-computational-number-theory
  type: belongs_to
  label: belongs to
  note: Introduction is a source-section node nested under Computational Number Theory.
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: application-wavelet-applications
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Introduction to Wavelets and Applications (VII.3); 1 occurrence(s) are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 372
  count: 1
  evidence_en:
  - 'rithms that compute quickly: examples range from the wavelets [VII.3] that allow CAT scans, to the numerical extrapolation
    of extremely complex systems in order to'
- target: section-application-algorithm-design-6-web-search-and-eigenvectors-c730121
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Introduction to Web Search and Eigenvectors (VII.5 §6); 1 occurrence(s) are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 372
  count: 1
  evidence_en:
  - engines (see the mathematics of algorithm design [VII.5 §6]). In pure mathematics we also compute, and many
math_content_version: 0.5.0
source_catalog_id: section-field-computational-number-theory-1-introduction-1ca5ca6
definition_count: 1
theory_statement_count: 3
formula_count: 3
concept_marker_count: 0
expanded_reference_count: 2
formula_confidence:
  high: 3
---

# Introduction

> 中文：**引言**

## Overview

Within “Computational Number Theory,” this section introduces the setting, motivation, and vocabulary for “Introduction.” It is indexed as part of Number Theory and connected to the source hierarchy and every explicit cross-reference detected in the book.

## Knowledge-map coordinates

- Type: **Source section**
- Branch: **Number Theory**
- Source location: **IV.3 §1**
- Printed page: **348**
- PDF page: **371**
- Author: **Carl Pomerance**
- Parent article: **Computational Number Theory** / 计算数论

## Guiding questions

- Do integer solutions exist?
- How are primes distributed?
- Can local information determine a global solution?

## Direct connections

- **belongs to** → **Computational Number Theory**: Introduction is a source-section node nested under Computational Number Theory.
- **book cross-reference** → **Wavelets and Applications**: The source explicitly points from Introduction to Wavelets and Applications (1 aggregated occurrence).
- **book cross-reference** → **Web Search and Eigenvectors**: The source explicitly points from Introduction to Web Search and Eigenvectors (1 aggregated occurrence).

## Provenance and scope

This is an original structural synopsis based on the source hierarchy, page coordinates, and explicit cross-references. It is not a reproduction or paragraph-by-paragraph translation of the book.

<!-- MATH-CONTENT:START -->

# Introduction: complete mathematical theory card

> 中文: **Introduction**

## Source and coverage

- **Source location:** IV.3 §1
- **Branch:** number-theory
- **Definition statements:** 1
- **Theory statements:** 3
- **Formulae:** 3
- **Concept markers:** 0
- **Explicit references:** 2

## Rigorous definitions and definitional statements

### D1. Definition 1

- **Chinese term:** Definition 1
- **Evidence:** PDF p.371-372; confidence `medium`

Further, the dignity of the science itself seems to require that every possible means be explored for the solution of a problem so elegant and so celebrated.


## Formulae and mathematical expressions

Formulae are transcribed from the PDF math fonts, script positions, and layout into Markdown LaTeX. Each item retains its Unicode source transcription, page, and confidence; `low` and `medium` items should be checked against the source page. Formula candidates that are incomplete or contain mixed prose are retained as plain-text source fragments instead of being sent to the math renderer.

### F1. inequality · PDF p.372 · `high`

$$
n > 1,
$$

- **Source transcription:** `n > 1,`
- **Context:** The problem is simple to state. Given an integer n > 1,
- **Transcription note:** clean mathematical typography

### F2. equation-or-identity · PDF p.372 · `high`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
= 15 \times 17 + 14.
```

- **Source transcription:** `= 15 × 17 + 14.`
- **Context:** which case we would discover that 269 = 15 × 17 + 14.
- **Transcription note:** clean mathematical typography

### F3. inequality · PDF p.372 · `high`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
d \le \sqrt{}n
```

- **Source transcription:** `d ⩽√n`
- **Context:** d ⩽√n, one can give up on the trial dividing once one
- **Transcription note:** clean mathematical typography


## Theorems, propositions, and theory statements

### T1. Theorem · PDF p.371-372 · `high`

It is said that gauss [VI.26], who was an excellent computationalist, needed only to work out a concrete example or two to discover, and then prove, the underlying theorem.

### T2. Conjecture · PDF p.371-372 · `high`

In this article we will briefly present a few examples of the computational spirit: in analytic number theory (the distribution of primes and the Riemann hypothesis); in Diophantine equations (Fermat’s last theorem and the ABC conjecture); and in elementary number theory (primality and factorization).

### T3. Conjecture · PDF p.371-372 · `high`

A secondary theme that we shall explore is the strong and constructive interplay between computation, heuristic reasoning, and conjecture.


## Mathematical concept inventory

No distinct italic definition marker was detected.

## Expanded source cross-references

### R1. Wavelets and Applications (VII.3)

- **Chinese title:** 小波及其应用
- **Graph node:** `application-wavelet-applications`
- **Occurrences:** 1
- **Evidence PDF pages:** 372
> rithms that compute quickly: examples range from the wavelets [VII.3] that allow CAT scans, to the numerical extrapolation of extremely complex systems in order to

### R2. Web Search and Eigenvectors (VII.5 §6)

- **Chinese title:** Web Search and Eigenvectors
- **Graph node:** `section-application-algorithm-design-6-web-search-and-eigenvectors-c730121`
- **Occurrences:** 1
- **Evidence PDF pages:** 372
> engines (see the mathematics of algorithm design [VII.5 §6]). In pure mathematics we also compute, and many


## Verification boundary

Definition sentences, theory statements, and concept markers come from the PDF text layer; formulae are transcribed from math-font and geometric information. Every item retains a PDF page and confidence flag. Complex matrices, fractions, radicals, scripts, and multiline expressions should still be checked against the source PDF.

<!-- MATH-CONTENT:END -->
