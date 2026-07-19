---
id: section-concept-simplex-algorithm-2-how-the-algorithm-works-e07110a
lang: en
name: How the Algorithm Works
name_other: 算法如何工作
name_cn: 算法如何工作
name_en: How the Algorithm Works
kind: section
kind_label: Source section
branch: computation
branch_name: Computation, Algorithms & Numerics
summary: Within “The Simplex Algorithm,” this section focuses on computation, algorithms, efficiency, or constructive procedures
  for “How the Algorithm Works.” It is indexed as part of Computation, Algorithms & Numerics and connected to the source hierarchy
  and every explicit cross-reference detected in the book.
summary_cn: 本节围绕“算法如何工作”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“单纯形算法”以及计算、算法与数值知识体系中的位置。
summary_en: Within “The Simplex Algorithm,” this section focuses on computation, algorithms, efficiency, or constructive procedures
  for “How the Algorithm Works.” It is indexed as part of Computation, Algorithms & Numerics and connected to the source hierarchy
  and every explicit cross-reference detected in the book.
intuition: ''
objects:
- tableau
- pivot
- Hirsch conjecture
- coefficient 1 3
key_ideas: []
questions:
- Is the problem computable?
- How much time and memory does an algorithm require?
- Is the approximation error stable?
section: III.84 §2
book_page: 289
book_page_end: 289
pdf_page: 312
pdf_page_end: 312
author: Richard Weber
status: null
status_cn: null
status_en: null
level: 3
value: 2.45
color: '#8b5cf6'
keywords:
- 算法如何工作
- How the Algorithm Works
- III.84 §2
- 单纯形算法
- The Simplex Algorithm
- tableau
- pivot
- Hirsch conjecture
- coefficient 1 3
source_synopsis_en: ''
outline: []
parent: concept-simplex-algorithm
parent_article: concept-simplex-algorithm
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: 6df7054681090a96f14b9b894745d24886e083ba542a6aea2afb648127e8b55e
source_character_count: 3001
content_path: en/computation/section-concept-simplex-algorithm-2-how-the-algorithm-works-e07110a.md
relations:
- target: concept-simplex-algorithm
  type: belongs_to
  label: belongs to
  note: How the Algorithm Works is a source-section node nested under Simplex Algorithm.
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
math_content_version: 0.5.0
source_catalog_id: section-concept-simplex-algorithm-2-how-the-algorithm-works-e07110a
definition_count: 3
theory_statement_count: 3
formula_count: 16
concept_marker_count: 5
expanded_reference_count: 0
formula_confidence:
  high: 14
  medium: 1
  low: 1
---

# How the Algorithm Works

> 中文：**算法如何工作**

## Overview

Within “The Simplex Algorithm,” this section focuses on computation, algorithms, efficiency, or constructive procedures for “How the Algorithm Works.” It is indexed as part of Computation, Algorithms & Numerics and connected to the source hierarchy and every explicit cross-reference detected in the book.

## Knowledge-map coordinates

- Type: **Source section**
- Branch: **Computation, Algorithms & Numerics**
- Source location: **III.84 §2**
- Printed page: **289**
- PDF page: **312**
- Author: **Richard Weber**
- Parent article: **Simplex Algorithm** / 单纯形算法

## Guiding questions

- Is the problem computable?
- How much time and memory does an algorithm require?
- Is the approximation error stable?

## Direct connections

- **belongs to** → **Simplex Algorithm**: How the Algorithm Works is a source-section node nested under Simplex Algorithm.

## Provenance and scope

This is an original structural synopsis based on the source hierarchy, page coordinates, and explicit cross-references. It is not a reproduction or paragraph-by-paragraph translation of the book.

<!-- MATH-CONTENT:START -->

# How the Algorithm Works: complete mathematical theory card

> 中文: **How the Algorithm Works**

## Source and coverage

- **Source location:** III.84 §2
- **Branch:** computation
- **Definition statements:** 3
- **Theory statements:** 3
- **Formulae:** 16
- **Concept markers:** 5
- **Explicit references:** 0

## Rigorous definitions and definitional statements

### D1. Definition 1

- **Chinese term:** Definition 1
- **Evidence:** PDF p.312; confidence `medium`

George Dantzig invented the simplex algorithm in 1947 as a means of solving the Air Force’s diet problem mentioned at the start.

### D2. Definition 2

- **Chinese term:** Definition 2
- **Evidence:** PDF p.312; confidence `medium`

The word “program” was not yet used to mean computer code, but was a military term for a logistic plan or schedule.

### D3. coefficient 1 3

- **Chinese term:** coefficient 1 3
- **Evidence:** PDF p.312; confidence `high`

The coefficient 1 3 is called a “shadow price,” because it is what we should be willing to pay per unit increase in b 1.


## Formulae and mathematical expressions

Formulae are transcribed from the PDF math fonts, script positions, and layout into Markdown LaTeX. Each item retains its Unicode source transcription, page, and confidence; `low` and `medium` items should be checked against the source page. Formula candidates that are incomplete or contain mixed prose are retained as plain-text source fragments instead of being sent to the math renderer.

### F1. equation-or-identity · PDF p.312 · `high`

$$
x_{1} = 2 +\frac{1}{3}x_{3} -^{2}
$$

- **Source transcription:** `x1 = 2 +13x3 -2`
- **Context:** x2 = 1 +1 2x1 -1 2x3, 3x4,
- **Transcription note:** clean mathematical typography

### F2. equation-or-identity · PDF p.312 · `high`

$$
x_{2} = 1 +\frac{1}{2}x_{1} -^{1}
$$

- **Source transcription:** `x2 = 1 +12x1 -1`
- **Context:** Dictionary 2 Dictionary 3 x1 = 2 +1 3x3 -2
- **Transcription note:** clean mathematical typography

### F3. equation-or-identity · PDF p.312 · `high`

$$
x_{4} = 3 -\frac{3}{2}x_{1} + 1
$$

- **Source transcription:** `x4 = 3 -32x1 + 1`
- **Context:** 2x3, 3x4, x2 = 2 -1 3x3 -1
- **Transcription note:** clean mathematical typography

### F4. equation-or-identity · PDF p.312 · `high`

$$
x_{2} = 2 -\frac{1}{3}x_{3} -^{1}
$$

- **Source transcription:** `x2 = 2 -13x3 -1`
- **Context:** x4 = 3 -3 2x1 + 1 2x3, 3x4,
- **Transcription note:** clean mathematical typography

### F5. equation-or-identity · PDF p.312 · `high`

$$
x_{5} = 6 -\frac{3}{2}x_{1} -^{1}
$$

- **Source transcription:** `x5 = 6 -32x1 -1`
- **Context:** 2x3, 3x4, x5 = 3 -x3 + x4,
- **Transcription note:** clean mathematical typography

### F6. equation-or-identity · PDF p.312 · `high`

$$
c_{T}xx_{5} = = 3 6 - -x\frac{1}{3}_{3}x +_{3} - x_{4 4},
$$

- **Source transcription:** `cTxx5 = = 3 6 - -x133x +3 - x44,`
- **Context:** x5 = 6 -3 2x1 -1 3x4. 3ϵ1 + 4
- **Transcription note:** clean mathematical typography

### F7. equation-or-identity · PDF p.312 · `high`

$$
c^{T}x = 2 + 2x_{1} -x_{3}.
$$

- **Source transcription:** `cTx = 2 + 2x1 -x3.`
- **Context:** tioned at the start. The word “program” was not yet used to mean computer code, but was a military term for a logistic plan or schedule. The fundamental fact on which the algorithm relies is that if an LP has a bounded
- **Transcription note:** clean mathematical typography

### F8. mathematical-expression · PDF p.312 · `medium`

$$
(2, 2, 0, 0, 3)
$$

- **Source transcription:** `(2, 2, 0, 0, 3)`
- **Context:** solution (2, 2, 0, 0, 3), which is vertex C. Once more, we
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F9. inequality · PDF p.312 · `high`

$$
x_{3}, x_{4} \ge 0,
$$

- **Source transcription:** `x3, x4 ⩾0,`
- **Context:** algorithm now stops because, as we require x3, x4 ⩾0,
- **Transcription note:** clean mathematical typography

### F10. mathematical-expression · PDF p.312 · `high`

$$
(ϵ_{1}, ϵ_{2}, ϵ_{3})
$$

- **Source transcription:** `(ϵ1, ϵ2, ϵ3)`
- **Context:** (ϵ1, ϵ2, ϵ3), then the maximum value of cTx will change
- **Transcription note:** clean mathematical typography

### F11. definition · PDF p.312 · `high`

$$
ϵ_{3 1} + 4
$$

- **Source transcription:** `3ϵ1 + 4`
- **Context:** 3x3 -4 3x4. 3ϵ2. The coefficient 1 3is called a “shadow
- **Transcription note:** clean mathematical typography

### F12. equation-or-identity · PDF p.312 · `high`

$$
x = (x_{1}, x_{2}, x_{3}, x_{4}, x_{5}) = (0, 0, 2, 4, 5)
$$

- **Source transcription:** `x = (x1, x2, x3, x4, x5) = (0, 0, 2, 4, 5)`
- **Context:** Now that we have an overview, let us look at the details. Suppose that at step 0 we pick the BFS of In running the simplex algorithm the serious work ing to vertex O. At step 1 we wish to know whether
- **Transcription note:** clean mathematical typography

### F13. matrix · PDF p.312 · `high`

$$
c_{T}xxxx\frac{3}{4}_{5} = = = = 2 4 5 x + - -_{1} + xx2 2x\frac{1}{1} - -x_{1} +_{2}.2x xx^{2},_{2}^{2},,
$$

- **Source transcription:** `cTxxxx345 = = = = 2 4 5 x + - -1 + xx2 2x11 - -x1 +2.2x xx2,22,,`
- **Context:** the matrix A, such as the fact that most of its entries are zero. The dictionary data is often held in a so-called able that is to be increased from 0. Starting at O, and depending on which of x1 and x2 we choose as the first
- **Transcription note:** clean mathematical typography

### F14. equation-or-identity · PDF p.312 · `high`

$$
x_{3} = 0
$$

- **Source transcription:** `x3 = 0`
- **Context:** we cannot increase x2 beyond 1, at which point x3 = 0
- **Transcription note:** clean mathematical typography

### F15. equation-or-identity · PDF p.312 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
x_{4} = 3, x_{5} =
```

- **Source transcription:** `x4 = 3, x5 =`
- **Context:** and x4 = 3, x5 = 6. Increasing x2 as much as pos-
- **Transcription note:** expression appears truncated

### F16. equation-or-identity · PDF p.312 · `high`

$$
x = (0, 1, 0, 3, 6)
$$

- **Source transcription:** `x = (0, 1, 0, 3, 6)`
- **Context:** x = (0, 1, 0, 3, 6), which is vertex B. Now we are ready
- **Transcription note:** clean mathematical typography


## Theorems, propositions, and theory statements

### T1. Theory statement · PDF p.312 · `medium`

The last equation in the dictionary shows that we can increase the value of c T x by increasing either x 1 or x 2 from 0.

### T2. Theory statement · PDF p.312 · `medium`

This shows that c T x can be increased by increasing x 1 from 0, but that x 1 can increase no further than 2 because at that point x 4 = 0.

### T3. Theory statement · PDF p.312 · `medium`

The algorithm now stops because, as we require x 3, x 4 ⩾ 0, the bottom line of dictionary 3 proves that c T x ⩽ 6 for all feasible x.


## Mathematical concept inventory

- **tableau — tableau** · PDF p.312
- **pivot — pivot** · PDF p.312
- **Hirsch con- — Hirsch con** · PDF p.312
- **jecture — jecture** · PDF p.312
- **coefficient 1 3 — coefficient 1 3** · PDF p.312

## Expanded source cross-references

No explicit bracketed cross-reference was detected in this source interval.

## Verification boundary

Definition sentences, theory statements, and concept markers come from the PDF text layer; formulae are transcribed from math-font and geometric information. Every item retains a PDF page and confidence flag. Complex matrices, fractions, radicals, scripts, and multiline expressions should still be checked against the source PDF.

<!-- MATH-CONTENT:END -->
