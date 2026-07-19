---
id: concept-simplex-algorithm
lang: en
name: Simplex Algorithm
name_other: 单纯形算法
name_cn: 单纯形算法
name_en: Simplex Algorithm
kind: concept
kind_label: Mathematical concept
branch: computation
branch_name: Computation, Algorithms & Numerics
summary: Simplex Algorithm is presented as a central concept associated with Computation, Algorithms & Numerics. The knowledge
  card records its mathematical role, motivating questions, representative structure, and links to neighboring topics.
summary_cn: 沿线性规划可行多面体的顶点移动以寻找最优解。
summary_en: Simplex Algorithm is presented as a central concept associated with Computation, Algorithms & Numerics. The knowledge
  card records its mathematical role, motivating questions, representative structure, and links to neighboring topics.
intuition: ''
objects:
- Richard Weber
- objective function
- basic feasible solutions
- tableau
- pivot
- Hirsch conjecture
- ellipsoid algorithm
- Linear Programming and Extensions
- Combinatorica
- Soviet Mathematics Doklady
- Inequalities III
- See
- coefficient 1 3
key_ideas: []
questions:
- Is the problem computable?
- How much time and memory does an algorithm require?
- Is the approximation error stable?
section: III.84
book_page: 288
book_page_end: 290
pdf_page: 311
pdf_page_end: 313
author: Richard Weber
status: null
status_cn: null
status_en: null
level: 2
value: 3.2
color: '#8b5cf6'
keywords:
- 单纯形算法
- Simplex Algorithm
- III.84
- 计算、算法与数值
- Computation, Algorithms & Numerics
- Richard Weber
- objective function
- basic feasible solutions
- tableau
- pivot
- Hirsch conjecture
- ellipsoid algorithm
- Linear Programming and Extensions
- Combinatorica
- Soviet Mathematics Doklady
- Inequalities III
- See
- coefficient 1 3
source_synopsis_en: Simplex Algorithm is presented as a central concept associated with Computation, Algorithms & Numerics.
  The knowledge card records its mathematical role, motivating questions, representative structure, and links to neighboring
  topics.
outline:
- number: '1'
  title_en: Linear Programming
  title_cn: 线性规划
  pdf_page: 311
  book_page: 288
- number: '2'
  title_en: How the Algorithm Works
  title_cn: 算法如何工作
  pdf_page: 312
  book_page: 289
- number: '3'
  title_en: How the Algorithm Performs
  title_cn: 算法的性能
  pdf_page: 312
  book_page: 289
parent: null
parent_article: null
content_status: deep-source-theory-card
translation_quality: curated
source_kind: null
source_sha256: 99f4cdda2f266185fdf7c7e9163c6f0e3275f1c684a1ebc04dd364c60901765b
source_character_count: null
content_path: en/computation/concept-simplex-algorithm.md
relations:
- target: branch-computation
  type: belongs_to
  label: belongs to
  note: Simplex Algorithm belongs to Computation, Algorithms & Numerics.
  directed: true
  weight: 0.55
  hidden: true
  layer: curated
- target: field-computational-complexity
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Simplex Algorithm to Computational Complexity (IV.20); 1 occurrence(s) are aggregated.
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
  note: The source explicitly points from Simplex Algorithm to Duality (III.19); 1 occurrence(s) are aggregated.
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
- target: concept-waves-solitons
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Simplex Algorithm to Linear and Nonlinear Waves and Solitons (III.49); 1 occurrence(s)
    are aggregated.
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
source_catalog_id: concept-simplex-algorithm
definition_count: 6
theory_statement_count: 5
formula_count: 31
concept_marker_count: 14
expanded_reference_count: 3
formula_confidence:
  high: 28
  medium: 1
  low: 2
---

# Simplex Algorithm

> 中文：**单纯形算法**

## Overview

Simplex Algorithm is presented as a central concept associated with Computation, Algorithms & Numerics. The knowledge card records its mathematical role, motivating questions, representative structure, and links to neighboring topics.

## Knowledge-map coordinates

- Type: **Mathematical concept**
- Branch: **Computation, Algorithms & Numerics**
- Source location: **III.84**
- Printed page: **288**
- PDF page: **311**
- Author: **Richard Weber**

## Guiding questions

- Is the problem computable?
- How much time and memory does an algorithm require?
- Is the approximation error stable?

## Source article outline

- **1 Linear Programming** (PDF p.311)
- **2 How the Algorithm Works** (PDF p.312)
- **3 How the Algorithm Performs** (PDF p.312)

## Direct connections

- **belongs to** → **Computation, Algorithms & Numerics**: Simplex Algorithm belongs to Computation, Algorithms & Numerics.
- **book cross-reference** → **Computational Complexity**: The source explicitly points from Simplex Algorithm to Computational Complexity (1 aggregated occurrence).
- **book cross-reference** → **Duality**: The source explicitly points from Simplex Algorithm to Duality (1 aggregated occurrence).
- **book cross-reference** → **Linear and Nonlinear Waves and Solitons**: The source explicitly points from Simplex Algorithm to Linear and Nonlinear Waves and Solitons (1 aggregated occurrence).

## Provenance and scope

This is an original structural synopsis based on the source hierarchy, page coordinates, and explicit cross-references. It is not a reproduction or paragraph-by-paragraph translation of the book.

<!-- MATH-CONTENT:START -->

# The Simplex Algorithm: complete mathematical theory card

> 中文: **单纯形算法**

## Source and coverage

- **Source location:** III.84
- **Branch:** computation
- **Definition statements:** 6
- **Theory statements:** 5
- **Formulae:** 31
- **Concept markers:** 14
- **Explicit references:** 3

## Rigorous definitions and definitional statements

### D1. Definition 1

- **Chinese term:** Definition 1
- **Evidence:** PDF p.311-313; confidence `medium`

In these problems, which are called linear programs, we are to maximize (or minimize) a linear function subject to linear constraints.

### D2. Definition 2

- **Chinese term:** Definition 2
- **Evidence:** PDF p.311-313; confidence `medium`

The input data of a linear program (LP) consists of two vectors b ∈ R m and c ∈ R n, and an m × n matrix A = (a ij).

### D3. basic feasible solutions

- **Chinese term:** 基本 feasible 解
- **Evidence:** PDF p.311-313; confidence `medium`

These are called basic feasible solutions (BFSs), and correspond to the vertices of P marked O, B, C, D, E.

### D4. Definition 4

- **Chinese term:** Definition 4
- **Evidence:** PDF p.311-313; confidence `medium`

The Simplex Algorithm How the Algorithm Works George Dantzig invented the simplex algorithm in 1947 as a means of solving the Air Force’s diet problem mentioned at the start.

### D5. Definition 5

- **Chinese term:** Definition 5
- **Evidence:** PDF p.311-313; confidence `medium`

The word “program” was not yet used to mean computer code, but was a military term for a logistic plan or schedule.

### D6. coefficient 1 3

- **Chinese term:** coefficient 1 3
- **Evidence:** PDF p.311-313; confidence `high`

The coefficient 1 3 is called a “shadow price,” because it is what we should be willing to pay per unit increase in b 1.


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

### F15. equation-or-identity · PDF p.312 · `high`

$$
x_{1} = 2 +\frac{1}{3}x_{3} -^{2}
$$

- **Source transcription:** `x1 = 2 +13x3 -2`
- **Context:** x2 = 1 +1 2x1 -1 2x3, 3x4,
- **Transcription note:** clean mathematical typography

### F16. equation-or-identity · PDF p.312 · `high`

$$
x_{2} = 1 +\frac{1}{2}x_{1} -^{1}
$$

- **Source transcription:** `x2 = 1 +12x1 -1`
- **Context:** Dictionary 2 Dictionary 3 x1 = 2 +1 3x3 -2
- **Transcription note:** clean mathematical typography

### F17. equation-or-identity · PDF p.312 · `high`

$$
x_{4} = 3 -\frac{3}{2}x_{1} + 1
$$

- **Source transcription:** `x4 = 3 -32x1 + 1`
- **Context:** 2x3, 3x4, x2 = 2 -1 3x3 -1
- **Transcription note:** clean mathematical typography

### F18. equation-or-identity · PDF p.312 · `high`

$$
x_{2} = 2 -\frac{1}{3}x_{3} -^{1}
$$

- **Source transcription:** `x2 = 2 -13x3 -1`
- **Context:** x4 = 3 -3 2x1 + 1 2x3, 3x4,
- **Transcription note:** clean mathematical typography

### F19. equation-or-identity · PDF p.312 · `high`

$$
x_{5} = 6 -\frac{3}{2}x_{1} -^{1}
$$

- **Source transcription:** `x5 = 6 -32x1 -1`
- **Context:** 2x3, 3x4, x5 = 3 -x3 + x4,
- **Transcription note:** clean mathematical typography

### F20. equation-or-identity · PDF p.312 · `high`

$$
c_{T}xx_{5} = = 3 6 - -x\frac{1}{3}_{3}x +_{3} - x_{4 4},
$$

- **Source transcription:** `cTxx5 = = 3 6 - -x133x +3 - x44,`
- **Context:** x5 = 6 -3 2x1 -1 3x4. 3ϵ1 + 4
- **Transcription note:** clean mathematical typography

### F21. equation-or-identity · PDF p.312 · `high`

$$
c^{T}x = 2 + 2x_{1} -x_{3}.
$$

- **Source transcription:** `cTx = 2 + 2x1 -x3.`
- **Context:** tioned at the start. The word “program” was not yet used to mean computer code, but was a military term for a logistic plan or schedule. The fundamental fact on which the algorithm relies is that if an LP has a bounded
- **Transcription note:** clean mathematical typography

### F22. mathematical-expression · PDF p.312 · `medium`

$$
(2, 2, 0, 0, 3)
$$

- **Source transcription:** `(2, 2, 0, 0, 3)`
- **Context:** solution (2, 2, 0, 0, 3), which is vertex C. Once more, we
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F23. inequality · PDF p.312 · `high`

$$
x_{3}, x_{4} \ge 0,
$$

- **Source transcription:** `x3, x4 ⩾0,`
- **Context:** algorithm now stops because, as we require x3, x4 ⩾0,
- **Transcription note:** clean mathematical typography

### F24. mathematical-expression · PDF p.312 · `high`

$$
(ϵ_{1}, ϵ_{2}, ϵ_{3})
$$

- **Source transcription:** `(ϵ1, ϵ2, ϵ3)`
- **Context:** (ϵ1, ϵ2, ϵ3), then the maximum value of cTx will change
- **Transcription note:** clean mathematical typography

### F25. definition · PDF p.312 · `high`

$$
ϵ_{3 1} + 4
$$

- **Source transcription:** `3ϵ1 + 4`
- **Context:** 3x3 -4 3x4. 3ϵ2. The coefficient 1 3is called a “shadow
- **Transcription note:** clean mathematical typography

### F26. equation-or-identity · PDF p.312 · `high`

$$
x = (x_{1}, x_{2}, x_{3}, x_{4}, x_{5}) = (0, 0, 2, 4, 5)
$$

- **Source transcription:** `x = (x1, x2, x3, x4, x5) = (0, 0, 2, 4, 5)`
- **Context:** Now that we have an overview, let us look at the details. Suppose that at step 0 we pick the BFS of In running the simplex algorithm the serious work ing to vertex O. At step 1 we wish to know whether
- **Transcription note:** clean mathematical typography

### F27. matrix · PDF p.312 · `high`

$$
c_{T}xxxx\frac{3}{4}_{5} = = = = 2 4 5 x + - -_{1} + xx2 2x\frac{1}{1} - -x_{1} +_{2}.2x xx^{2},_{2}^{2},,
$$

- **Source transcription:** `cTxxxx345 = = = = 2 4 5 x + - -1 + xx2 2x11 - -x1 +2.2x xx2,22,,`
- **Context:** the matrix A, such as the fact that most of its entries are zero. The dictionary data is often held in a so-called able that is to be increased from 0. Starting at O, and depending on which of x1 and x2 we choose as the first
- **Transcription note:** clean mathematical typography

### F28. equation-or-identity · PDF p.312 · `high`

$$
x_{3} = 0
$$

- **Source transcription:** `x3 = 0`
- **Context:** we cannot increase x2 beyond 1, at which point x3 = 0
- **Transcription note:** clean mathematical typography

### F29. equation-or-identity · PDF p.312 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
x_{4} = 3, x_{5} =
```

- **Source transcription:** `x4 = 3, x5 =`
- **Context:** and x4 = 3, x5 = 6. Increasing x2 as much as pos-
- **Transcription note:** expression appears truncated

### F30. equation-or-identity · PDF p.312 · `high`

$$
x = (0, 1, 0, 3, 6)
$$

- **Source transcription:** `x = (0, 1, 0, 3, 6)`
- **Context:** x = (0, 1, 0, 3, 6), which is vertex B. Now we are ready
- **Transcription note:** clean mathematical typography

### F31. equation-or-identity · PDF p.313 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
(m = 2n
```

- **Source transcription:** `(m = 2n`
- **Context:** (m = 2n faces and diameter n), in which if the algo-
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters


## Theorems, propositions, and theory statements

### T1. Theory statement · PDF p.311-313 · `medium`

The last equation in the dictionary shows that we can increase the value of c T x by increasing either x 1 or x 2 from 0.

### T2. Theory statement · PDF p.311-313 · `medium`

This shows that c T x can be increased by increasing x 1 from 0, but that x 1 can increase no further than 2 because at that point x 4 = 0.

### T3. Theory statement · PDF p.311-313 · `medium`

The algorithm now stops because, as we require x 3, x 4 ⩾ 0, the bottom line of dictionary 3 proves that c T x ⩽ 6 for all feasible x.

### T4. Conjecture · PDF p.311-313 · `high`

The question of how many steps the simplex algorithm really needs is related to the famous Hirsch conjecture : that for any bounded n -dimensional polytope with m faces, the diameter (defined as the maximum number of edges on the shortest edge-traversing path between any two vertices) is at most m - n.

### T5. Theory statement · PDF p.311-313 · `medium`

Moreover, Khachian (1979) proved (by analysis of the so-called ellipsoid algorithm) that linear programs can in principle be solved by an algorithm whose running time grows only polynomially in n.


## Mathematical concept inventory

- **Richard Weber — Richard Weber** · PDF p.311
- **objective function — objective 函数** · PDF p.311
- **basic feasible solutions — 基本 feasible 解** · PDF p.311
- **tableau — tableau** · PDF p.312
- **pivot — pivot** · PDF p.312
- **Hirsch con- — Hirsch con** · PDF p.312
- **jecture — jecture** · PDF p.312
- **ellipsoid algorithm — ellipsoid 算法** · PDF p.313
- **Linear Programming and Extensions — 线性规划与Extensions** · PDF p.313
- **Combinatorica — Combinatorica** · PDF p.313
- **Soviet Mathematics Doklady — Soviet 数学 Doklady** · PDF p.313
- **Inequalities III — Inequalities III** · PDF p.313
- **See — See** · PDF p.313
- **coefficient 1 3 — coefficient 1 3** · PDF p.311

## Expanded source cross-references

### R1. Duality (III.19)

- **Chinese title:** 对偶性
- **Graph node:** `concept-duality`
- **Occurrences:** 1
- **Evidence PDF pages:** 311
> many of the central ideas of optimization theory, such as duality [III.19], the importance of convexity, and computational complexity [IV.20].

### R2. Linear and Nonlinear Waves and Solitons (III.49)

- **Chinese title:** 线性与非线性波、孤子
- **Graph node:** `concept-waves-solitons`
- **Occurrences:** 1
- **Evidence PDF pages:** 313
> See linear and nonlinear waves and solitons [III.49]

### R3. Computational Complexity (IV.20)

- **Chinese title:** 计算复杂性
- **Graph node:** `field-computational-complexity`
- **Occurrences:** 1
- **Evidence PDF pages:** 311
> as duality [III.19], the importance of convexity, and computational complexity [IV.20]. The input data of a linear program (LP) consists of


## Verification boundary

Definition sentences, theory statements, and concept markers come from the PDF text layer; formulae are transcribed from math-font and geometric information. Every item retains a PDF page and confidence flag. Complex matrices, fractions, radicals, scripts, and multiline expressions should still be checked against the source PDF.

<!-- MATH-CONTENT:END -->
