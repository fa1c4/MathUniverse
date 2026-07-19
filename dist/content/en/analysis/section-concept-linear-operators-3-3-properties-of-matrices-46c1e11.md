---
id: section-concept-linear-operators-3-3-properties-of-matrices-46c1e11
lang: en
name: Properties of Matrices
name_other: 矩阵的性质
name_cn: 矩阵的性质
name_en: Properties of Matrices
kind: section
kind_label: Source section
branch: analysis
branch_name: Analysis
summary: Within “Linear Operators and Their Properties,” this section develops the topic's definitions, questions, examples,
  and conceptual relationships for “Properties of Matrices.” It is indexed as part of Analysis and connected to the source
  hierarchy and every explicit cross-reference detected in the book.
summary_cn: 本节围绕“矩阵的性质”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“线性算子及其性质”以及分析知识体系中的位置。
summary_en: Within “Linear Operators and Their Properties,” this section develops the topic's definitions, questions, examples,
  and conceptual relationships for “Properties of Matrices.” It is indexed as part of Analysis and connected to the source
  hierarchy and every explicit cross-reference detected in the book.
intuition: ''
objects:
- transpose
- conjugate transpose
- unitary
- orthogonal
- Hermitian
- self-adjoint
- symmetric
key_ideas: []
questions:
- Does a limit exist?
- Can error be controlled?
- What does the spectrum of a function or operator reveal?
section: III.50 §3.3
book_page: 240
book_page_end: 240
pdf_page: 263
pdf_page_end: 263
author: null
status: null
status_cn: null
status_en: null
level: 4
value: 1.9200000000000002
color: '#fb7185'
keywords:
- 矩阵的性质
- Properties of Matrices
- III.50 §3.3
- 线性算子及其性质
- Linear Operators and Their Properties
- transpose
- conjugate transpose
- unitary
- orthogonal
- Hermitian
- self-adjoint
- symmetric
source_synopsis_en: ''
outline: []
parent: section-concept-linear-operators-3-properties-of-operators-defined-on-a-hilbert-spa-0053464
parent_article: concept-linear-operators
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: 9e22cf09f7726efc8fa9da669d6dc52d3ef6c50f9139bf2182d570c2ebc11e63
source_character_count: 709
content_path: en/analysis/section-concept-linear-operators-3-3-properties-of-matrices-46c1e11.md
relations:
- target: section-concept-linear-operators-3-properties-of-operators-defined-on-a-hilbert-spa-0053464
  type: belongs_to
  label: belongs to
  note: Properties of Matrices is a source-section node nested under Properties of Operators Defined on a Hilbert Space.
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
math_content_version: 0.5.0
source_catalog_id: section-concept-linear-operators-3-3-properties-of-matrices-46c1e11
definition_count: 2
theory_statement_count: 1
formula_count: 3
concept_marker_count: 8
expanded_reference_count: 0
formula_confidence:
  low: 1
  high: 2
---

# Properties of Matrices

> 中文：**矩阵的性质**

## Overview

Within “Linear Operators and Their Properties,” this section develops the topic's definitions, questions, examples, and conceptual relationships for “Properties of Matrices.” It is indexed as part of Analysis and connected to the source hierarchy and every explicit cross-reference detected in the book.

## Knowledge-map coordinates

- Type: **Source section**
- Branch: **Analysis**
- Source location: **III.50 §3.3**
- Printed page: **240**
- PDF page: **263**
- Parent article: **Linear Operators and Their Properties** / 线性算子及其性质

## Guiding questions

- Does a limit exist?
- Can error be controlled?
- What does the spectrum of a function or operator reveal?

## Direct connections

- **belongs to** → **Properties of Operators Defined on a Hilbert Space**: Properties of Matrices is a source-section node nested under Properties of Operators Defined on a Hilbert Space.

## Provenance and scope

This is an original structural synopsis based on the source hierarchy, page coordinates, and explicit cross-references. It is not a reproduction or paragraph-by-paragraph translation of the book.

<!-- MATH-CONTENT:START -->

# Properties of Matrices: complete mathematical theory card

> 中文: **Properties of Matrices**

## Source and coverage

- **Source location:** III.50 §3.3
- **Branch:** analysis
- **Definition statements:** 2
- **Theory statements:** 1
- **Formulae:** 3
- **Concept markers:** 8
- **Explicit references:** 0

## Rigorous definitions and definitional statements

### D1. self-adjoint

- **Chinese term:** self-adjoint
- **Evidence:** PDF p.263; confidence `medium`

An n × n matrix A is unitary if AA ∗ is the identity, orthogonal if A is real and AA T is the identity, Hermitian if A = A ∗, and self-adjoint if A = A T (in which case we say that A is symmetric).

### D2. Definition 2

- **Chinese term:** Definition 2
- **Evidence:** PDF p.263; confidence `medium`

The operator T has one of these four properties if and only if its matrix A has the corresponding property.


## Formulae and mathematical expressions

Formulae are transcribed from the PDF math fonts, script positions, and layout into Markdown LaTeX. Each item retains its Unicode source transcription, page, and confidence; `low` and `medium` items should be checked against the source page. Formula candidates that are incomplete or contain mixed prose are retained as plain-text source fragments instead of being sent to the math renderer.

### F1. definition · PDF p.263 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
)_{ij} = A_{ji}
```

- **Source transcription:** `)ij = Aji`
- **Context:** ATdefined by (AT)ij = Aji, and the conjugate trans-
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F2. definition · PDF p.263 · `high`

$$
(A^{\ast})_{ij} = A_{ji}. An n \times n
$$

- **Source transcription:** `(A∗)ij = Aji. An n × n`
- **Context:** ties of the matrix A. The transpose of A is the matrix ATdefined by (AT)ij = Aji, and the conjugate transmatrix A is unitary if AA∗is the identity, orthogonal if A is real and AATis the identity, Hermitian if A = A∗,
- **Transcription note:** clean mathematical typography

### F3. equation-or-identity · PDF p.263 · `high`

$$
A = A^{\ast},
$$

- **Source transcription:** `A = A∗,`
- **Context:** A is real and AATis the identity, Hermitian if A = A∗,
- **Transcription note:** clean mathematical typography


## Theorems, propositions, and theory statements

### T1. Formula / identity · PDF p.263 · `medium`

An n × n matrix A is unitary if AA ∗ is the identity, orthogonal if A is real and AA T is the identity, Hermitian if A = A ∗, and self-adjoint if A = A T (in which case we say that A is symmetric).


## Mathematical concept inventory

- **transpose — transpose** · PDF p.263
- **conjugate trans- — conjugate trans** · PDF p.263
- **pose — pose** · PDF p.263
- **unitary — unitary** · PDF p.263
- **orthogonal — orthogonal** · PDF p.263
- **Hermitian — 厄米** · PDF p.263
- **self-adjoint — self-adjoint** · PDF p.263
- **symmetric — symmetric** · PDF p.263

## Expanded source cross-references

No explicit bracketed cross-reference was detected in this source interval.

## Verification boundary

Definition sentences, theory statements, and concept markers come from the PDF text layer; formulae are transcribed from math-font and geometric information. Every item retains a PDF page and confidence flag. Complex matrices, fractions, radicals, scripts, and multiline expressions should still be checked against the source PDF.

<!-- MATH-CONTENT:END -->
