---
id: section-concept-simplex-algorithm-3-how-the-algorithm-performs-1f62508
lang: en
name: How the Algorithm Performs
name_other: 算法的性能
name_cn: 算法的性能
name_en: How the Algorithm Performs
kind: section
kind_label: Source section
branch: computation
branch_name: Computation, Algorithms & Numerics
summary: Within “The Simplex Algorithm,” this section focuses on computation, algorithms, efficiency, or constructive procedures
  for “How the Algorithm Performs.” It is indexed as part of Computation, Algorithms & Numerics and connected to the source
  hierarchy and every explicit cross-reference detected in the book.
summary_cn: 本节围绕“算法的性能”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“单纯形算法”以及计算、算法与数值知识体系中的位置。
summary_en: Within “The Simplex Algorithm,” this section focuses on computation, algorithms, efficiency, or constructive procedures
  for “How the Algorithm Performs.” It is indexed as part of Computation, Algorithms & Numerics and connected to the source
  hierarchy and every explicit cross-reference detected in the book.
intuition: ''
objects:
- ellipsoid algorithm
- Linear Programming and Extensions
- Combinatorica
- Soviet Mathematics Doklady
- Inequalities III
- See
key_ideas: []
questions:
- Is the problem computable?
- How much time and memory does an algorithm require?
- Is the approximation error stable?
section: III.84 §3
book_page: 289
book_page_end: 290
pdf_page: 312
pdf_page_end: 313
author: Richard Weber
status: null
status_cn: null
status_en: null
level: 3
value: 2.45
color: '#8b5cf6'
keywords:
- 算法的性能
- How the Algorithm Performs
- III.84 §3
- 单纯形算法
- The Simplex Algorithm
- ellipsoid algorithm
- Linear Programming and Extensions
- Combinatorica
- Soviet Mathematics Doklady
- Inequalities III
- See
source_synopsis_en: ''
outline: []
parent: concept-simplex-algorithm
parent_article: concept-simplex-algorithm
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: d1a43b91853922e6cd73d735fca46d631a2b3f03bd2c81f044abd1802e55c08d
source_character_count: 3377
content_path: en/computation/section-concept-simplex-algorithm-3-how-the-algorithm-performs-1f62508.md
relations:
- target: concept-simplex-algorithm
  type: belongs_to
  label: belongs to
  note: How the Algorithm Performs is a source-section node nested under Simplex Algorithm.
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: concept-waves-solitons
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from How the Algorithm Performs to Linear and Nonlinear Waves and Solitons (III.49);
    1 occurrence(s) are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 313
  count: 1
  evidence_en:
  - See linear and nonlinear waves and solitons [III.49]
math_content_version: 0.5.0
source_catalog_id: section-concept-simplex-algorithm-3-how-the-algorithm-performs-1f62508
definition_count: 0
theory_statement_count: 2
formula_count: 1
concept_marker_count: 6
expanded_reference_count: 1
formula_confidence:
  low: 1
---

# How the Algorithm Performs

> 中文：**算法的性能**

## Overview

Within “The Simplex Algorithm,” this section focuses on computation, algorithms, efficiency, or constructive procedures for “How the Algorithm Performs.” It is indexed as part of Computation, Algorithms & Numerics and connected to the source hierarchy and every explicit cross-reference detected in the book.

## Knowledge-map coordinates

- Type: **Source section**
- Branch: **Computation, Algorithms & Numerics**
- Source location: **III.84 §3**
- Printed page: **289**
- PDF page: **312**
- Author: **Richard Weber**
- Parent article: **Simplex Algorithm** / 单纯形算法

## Guiding questions

- Is the problem computable?
- How much time and memory does an algorithm require?
- Is the approximation error stable?

## Direct connections

- **belongs to** → **Simplex Algorithm**: How the Algorithm Performs is a source-section node nested under Simplex Algorithm.
- **book cross-reference** → **Linear and Nonlinear Waves and Solitons**: The source explicitly points from How the Algorithm Performs to Linear and Nonlinear Waves and Solitons (1 aggregated occurrence).

## Provenance and scope

This is an original structural synopsis based on the source hierarchy, page coordinates, and explicit cross-references. It is not a reproduction or paragraph-by-paragraph translation of the book.

<!-- MATH-CONTENT:START -->

# How the Algorithm Performs: complete mathematical theory card

> 中文: **How the Algorithm Performs**

## Source and coverage

- **Source location:** III.84 §3
- **Branch:** computation
- **Definition statements:** 0
- **Theory statements:** 2
- **Formulae:** 1
- **Concept markers:** 6
- **Explicit references:** 1

## Rigorous definitions and definitional statements

No explicit definition sentence was detected in this source interval; use the theory statements and formulae below.

## Formulae and mathematical expressions

Formulae are transcribed from the PDF math fonts, script positions, and layout into Markdown LaTeX. Each item retains its Unicode source transcription, page, and confidence; `low` and `medium` items should be checked against the source page. Formula candidates that are incomplete or contain mixed prose are retained as plain-text source fragments instead of being sent to the math renderer.

### F1. equation-or-identity · PDF p.313 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
(m = 2n
```

- **Source transcription:** `(m = 2n`
- **Context:** (m = 2n faces and diameter n), in which if the algo-
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters


## Theorems, propositions, and theory statements

### T1. Conjecture · PDF p.312-313 · `high`

The question of how many steps the simplex algorithm really needs is related to the famous Hirsch conjecture : that for any bounded n -dimensional polytope with m faces, the diameter (defined as the maximum number of edges on the shortest edge-traversing path between any two vertices) is at most m - n.

### T2. Theory statement · PDF p.312-313 · `medium`

Moreover, Khachian (1979) proved (by analysis of the so-called ellipsoid algorithm) that linear programs can in principle be solved by an algorithm whose running time grows only polynomially in n.


## Mathematical concept inventory

- **ellipsoid algorithm — ellipsoid 算法** · PDF p.313
- **Linear Programming and Extensions — 线性规划与Extensions** · PDF p.313
- **Combinatorica — Combinatorica** · PDF p.313
- **Soviet Mathematics Doklady — Soviet 数学 Doklady** · PDF p.313
- **Inequalities III — Inequalities III** · PDF p.313
- **See — See** · PDF p.313

## Expanded source cross-references

### R1. Linear and Nonlinear Waves and Solitons (III.49)

- **Chinese title:** 线性与非线性波、孤子
- **Graph node:** `concept-waves-solitons`
- **Occurrences:** 1
- **Evidence PDF pages:** 313
> See linear and nonlinear waves and solitons [III.49]


## Verification boundary

Definition sentences, theory statements, and concept markers come from the PDF text layer; formulae are transcribed from math-font and geometric information. Every item retains a PDF page and confidence flag. Complex matrices, fractions, radicals, scripts, and multiline expressions should still be checked against the source PDF.

<!-- MATH-CONTENT:END -->
