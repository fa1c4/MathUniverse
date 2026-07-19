---
id: section-concept-simplex-algorithm-1-linear-programming-4c4880f
lang: en
name: Linear Programming
name_other: 线性规划
name_cn: 线性规划
name_en: Linear Programming
kind: section
kind_label: Source section
branch: computation
branch_name: Computation, Algorithms & Numerics
summary: Within “The Simplex Algorithm,” this section develops the topic's definitions, questions, examples, and conceptual
  relationships for “Linear Programming.” It is indexed as part of Computation, Algorithms & Numerics and connected to the
  source hierarchy and every explicit cross-reference detected in the book.
summary_cn: 本节围绕“线性规划”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“单纯形算法”以及计算、算法与数值知识体系中的位置。
summary_en: Within “The Simplex Algorithm,” this section develops the topic's definitions, questions, examples, and conceptual
  relationships for “Linear Programming.” It is indexed as part of Computation, Algorithms & Numerics and connected to the
  source hierarchy and every explicit cross-reference detected in the book.
intuition: ''
objects:
- objective function
- basic feasible solutions
key_ideas: []
questions:
- Is the problem computable?
- How much time and memory does an algorithm require?
- Is the approximation error stable?
section: III.84 §1
book_page: 288
book_page_end: 289
pdf_page: 311
pdf_page_end: 312
author: Richard Weber
status: null
status_cn: null
status_en: null
level: 3
value: 2.45
color: '#8b5cf6'
keywords:
- 线性规划
- Linear Programming
- III.84 §1
- 单纯形算法
- The Simplex Algorithm
- objective function
- basic feasible solutions
source_synopsis_en: ''
outline: []
parent: concept-simplex-algorithm
parent_article: concept-simplex-algorithm
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: e898e78cdb483dc35513d5928e57bc332175ca29c17bf9b567e1c26de31b1b53
source_character_count: 2896
content_path: en/computation/section-concept-simplex-algorithm-1-linear-programming-4c4880f.md
relations:
- target: concept-simplex-algorithm
  type: belongs_to
  label: belongs to
  note: Linear Programming is a source-section node nested under Simplex Algorithm.
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: field-computational-complexity
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Linear Programming to Computational Complexity (IV.20); 1 occurrence(s) are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 311
  count: 1
  evidence_en:
  - as duality [III.19], the importance of convexity, and computational complexity [IV.20]. The input data of a linear program
    (LP) consists of
- target: concept-duality
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Linear Programming to Duality (III.19); 1 occurrence(s) are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 311
  count: 1
  evidence_en:
  - many of the central ideas of optimization theory, such as duality [III.19], the importance of convexity, and computational
    complexity [IV.20].
math_content_version: 0.5.0
source_catalog_id: section-concept-simplex-algorithm-1-linear-programming-4c4880f
definition_count: 3
theory_statement_count: 0
formula_count: 14
concept_marker_count: 2
expanded_reference_count: 2
formula_confidence:
  high: 14
---

# Linear Programming

> 中文：**线性规划**

## Overview

Within “The Simplex Algorithm,” this section develops the topic's definitions, questions, examples, and conceptual relationships for “Linear Programming.” It is indexed as part of Computation, Algorithms & Numerics and connected to the source hierarchy and every explicit cross-reference detected in the book.

## Knowledge-map coordinates

- Type: **Source section**
- Branch: **Computation, Algorithms & Numerics**
- Source location: **III.84 §1**
- Printed page: **288**
- PDF page: **311**
- Author: **Richard Weber**
- Parent article: **Simplex Algorithm** / 单纯形算法

## Guiding questions

- Is the problem computable?
- How much time and memory does an algorithm require?
- Is the approximation error stable?

## Direct connections

- **belongs to** → **Simplex Algorithm**: Linear Programming is a source-section node nested under Simplex Algorithm.
- **book cross-reference** → **Computational Complexity**: The source explicitly points from Linear Programming to Computational Complexity (1 aggregated occurrence).
- **book cross-reference** → **Duality**: The source explicitly points from Linear Programming to Duality (1 aggregated occurrence).

## Provenance and scope

This is an original structural synopsis based on the source hierarchy, page coordinates, and explicit cross-references. It is not a reproduction or paragraph-by-paragraph translation of the book.

<!-- MATH-CONTENT:START -->

# Linear Programming: complete mathematical theory card

> 中文: **Linear Programming**

## Source and coverage

- **Source location:** III.84 §1
- **Branch:** computation
- **Definition statements:** 3
- **Theory statements:** 0
- **Formulae:** 14
- **Concept markers:** 2
- **Explicit references:** 2

## Rigorous definitions and definitional statements

### D1. Definition 1

- **Chinese term:** Definition 1
- **Evidence:** PDF p.311-312; confidence `medium`

In these problems, which are called linear programs, we are to maximize (or minimize) a linear function subject to linear constraints.

### D2. Definition 2

- **Chinese term:** Definition 2
- **Evidence:** PDF p.311-312; confidence `medium`

The input data of a linear program (LP) consists of two vectors b ∈ R m and c ∈ R n, and an m × n matrix A = (a ij).

### D3. basic feasible solutions

- **Chinese term:** 基本 feasible 解
- **Evidence:** PDF p.311-312; confidence `medium`

These are called basic feasible solutions (BFSs), and correspond to the vertices of P marked O, B, C, D, E.


## Formulae and mathematical expressions

Formulae are transcribed from the PDF math fonts, script positions, and layout into Markdown LaTeX. Each item retains its Unicode source transcription, page, and confidence; `low` and `medium` items should be checked against the source page. Formula candidates that are incomplete or contain mixed prose are retained as plain-text source fragments instead of being sent to the math renderer.

### F1. definition · PDF p.311 · `high`

$$
xx-_{1}^{1}2 +, xxxx^{1}\frac{1}{1} 2_{2} + - + \ge x 2 x^{2}0xx._{2}\frac{2}{2} \le \le \le 254,,,
$$

- **Source transcription:** `xx-112 +, xxxx111 22 + - + ⩾x 2 x20xx.222 ⩽ ⩽ ⩽254,,,`
- **Context:** serious real-life problems, n and m can be greater than 100 000. The constraints define a feasible region for (x1, x2), a convex polygon that is depicted by the shaded region
- **Transcription note:** clean mathematical typography

### F2. definition · PDF p.311 · `high`

$$
(x_{1}, x_{2}),
$$

- **Source transcription:** `(x1, x2),`
- **Context:** The constraints define a feasible region for (x1, x2),
- **Transcription note:** clean mathematical typography

### F3. inequality · PDF p.311 · `high`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
= {x : Ax \le b, x \ge 0}
```

- **Source transcription:** `= {x : Ax ⩽b, x ⩾0}`
- **Context:** If the feasible region P = {x : Ax ⩽b, x ⩾0} is
- **Transcription note:** clean mathematical typography

### F4. inequality · PDF p.311 · `high`

$$
x_{3}, x_{4}, x_{5} \ge
$$

- **Source transcription:** `x3, x4, x5 ⩾`
- **Context:** It is helpful to introduce “slack variables” x3, x4, x5 ⩾
- **Transcription note:** clean mathematical typography

### F5. inequality · PDF p.311 · `high`

$$
-xx\frac{1}{1} + + 2 xx_{2 2} + x_{3}
$$

- **Source transcription:** `-xx11 + + 2 xx22 + x3`
- **Context:** 0 to take up the slack on the left of the inequality constraints. We can write + x4 = 4,
- **Transcription note:** clean mathematical typography

### F6. mathematical-expression · PDF p.311 · `high`

$$
+ x_{4}
$$

- **Source transcription:** `+ x4`
- **Context:** = 2, x1 + x2 = 4, 2x1 -x2
- **Transcription note:** clean mathematical typography

### F7. mathematical-expression · PDF p.311 · `high`

$$
2x_{1} - x_{2}
$$

- **Source transcription:** `2x1 -x2`
- **Context:** + x4 = 4, + x5 = 5. We now have three equations in five variables, so we
- **Transcription note:** clean mathematical typography

### F8. equation-or-identity · PDF p.311 · `high`

$$
+ x_{5} = 5.
$$

- **Source transcription:** `+ x5 = 5.`
- **Context:** = 4, 2x1 -x2 We now have three equations in five variables, so we can set any two of the variables x1,..., x5 equal to 0,
- **Transcription note:** clean mathematical typography

### F9. matrix · PDF p.311 · `high`

$$
c \in \mathbb{R}^{n}
$$

- **Source transcription:** `c ∈Rn`
- **Context:** two vectors b ∈Rmand c ∈Rn, and an m × n matrix
- **Transcription note:** clean mathematical typography

### F10. matrix · PDF p.311 · `high`

$$
b \in \mathbb{R}^{m}
$$

- **Source transcription:** `b ∈Rm`
- **Context:** two vectors b ∈Rmand c ∈Rn, and an m × n matrix
- **Transcription note:** clean mathematical typography

### F11. equation-or-identity · PDF p.311 · `high`

$$
A = (a_{ij} )
$$

- **Source transcription:** `A = (aij)`
- **Context:** A = (aij). The problem is to find values for n non-
- **Transcription note:** clean mathematical typography

### F12. mathematical-expression · PDF p.311 · `high`

$$
c_{1}x_{1} + \cdot \cdot \cdot + c_{n}x_{n}
$$

- **Source transcription:** `c1x1 + · · · + cnxn`
- **Context:** objective function c1x1 + · · · + cnxn, subject to m con-
- **Transcription note:** clean mathematical typography

### F13. inequality · PDF p.311 · `high`

$$
x_{1}, x_{2}, x_{3}, x_{4}, x_{5} \ge
$$

- **Source transcription:** `x1, x2, x3, x4, x5 ⩾`
- **Context:** solutions satisfy x1, x2, x3, x4, x5 ⩾0, but five of them
- **Transcription note:** clean mathematical typography

### F14. inequality · PDF p.311 · `high`

$$
a_{i 1} x_{1} + \cdot \cdot \cdot + a_{in} x_{n} \le b_{i}, i = 1,..., m
$$

- **Source transcription:** `ai1x1 + · · · + ainxn ⩽bi, i = 1,..., m`
- **Context:** negative decision variables, x1,..., xn, to maximize the objective function c1x1 + · · · + cnxn, subject to m condiet problem, n = 77 and m = 9. In the following simple example (not a diet problem), n = 2 and m = 3. In
- **Transcription note:** clean mathematical typography


## Theorems, propositions, and theory statements

No explicit theorem-like statement was detected in this source interval.

## Mathematical concept inventory

- **objective function — objective 函数** · PDF p.311
- **basic feasible solutions — 基本 feasible 解** · PDF p.311

## Expanded source cross-references

### R1. Duality (III.19)

- **Chinese title:** 对偶性
- **Graph node:** `concept-duality`
- **Occurrences:** 1
- **Evidence PDF pages:** 311
> many of the central ideas of optimization theory, such as duality [III.19], the importance of convexity, and computational complexity [IV.20].

### R2. Computational Complexity (IV.20)

- **Chinese title:** 计算复杂性
- **Graph node:** `field-computational-complexity`
- **Occurrences:** 1
- **Evidence PDF pages:** 311
> as duality [III.19], the importance of convexity, and computational complexity [IV.20]. The input data of a linear program (LP) consists of


## Verification boundary

Definition sentences, theory statements, and concept markers come from the PDF text layer; formulae are transcribed from math-font and geometric information. Every item retains a PDF page and confidence flag. Complex matrices, fractions, radicals, scripts, and multiline expressions should still be checked against the source PDF.

<!-- MATH-CONTENT:END -->
