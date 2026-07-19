---
id: section-field-numerical-analysis-6-numerical-optimization-77bcab6
lang: en
name: Numerical Optimization
name_other: 数值优化
name_cn: 数值优化
name_en: Numerical Optimization
kind: section
kind_label: Source section
branch: computation
branch_name: Computation, Algorithms & Numerics
summary: Within “Numerical Analysis,” this section develops the topic's definitions, questions, examples, and conceptual relationships
  for “Numerical Optimization.” It is indexed as part of Computation, Algorithms & Numerics and connected to the source hierarchy
  and every explicit cross-reference detected in the book.
summary_cn: 本节围绕“数值优化”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“数值分析”以及计算、算法与数值知识体系中的位置。
summary_en: Within “Numerical Analysis,” this section develops the topic's definitions, questions, examples, and conceptual
  relationships for “Numerical Optimization.” It is indexed as part of Computation, Algorithms & Numerics and connected to
  the source hierarchy and every explicit cross-reference detected in the book.
intuition: ''
objects:
- Newton’s method
- superlinearly
- linearly
- geometrically
- Hessian
- KKT conditions
- line searches
- trust regions
- quasi-Newton methods
- BFGS formula
- objective function
- feasible region
- automatic differentiation
- vertex
key_ideas: []
questions:
- Is the problem computable?
- How much time and memory does an algorithm require?
- Is the approximation error stable?
section: IV.21 §6
book_page: 612
book_page_end: 614
pdf_page: 635
pdf_page_end: 637
author: Lloyd N. Trefethen
status: null
status_cn: null
status_en: null
level: 3
value: 2.45
color: '#8b5cf6'
keywords:
- 数值优化
- Numerical Optimization
- IV.21 §6
- 数值分析
- Numerical Analysis
- Newton’s method
- superlinearly
- linearly
- geometrically
- Hessian
- KKT conditions
- line searches
- trust regions
- quasi-Newton methods
- BFGS formula
- objective function
- feasible region
- automatic differentiation
- vertex
source_synopsis_en: ''
outline: []
parent: field-numerical-analysis
parent_article: field-numerical-analysis
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: d907f1204f6035692f98b15dad5ad78d85cbc52834ff80e63d2b7c68ef0b41ff
source_character_count: 9294
content_path: en/computation/section-field-numerical-analysis-6-numerical-optimization-77bcab6.md
relations:
- target: field-numerical-analysis
  type: belongs_to
  label: belongs to
  note: Numerical Optimization is a source-section node nested under Numerical Analysis.
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: concept-lagrange-multipliers
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Numerical Optimization to Optimization and Lagrange Multipliers (III.64); 1 occurrence(s)
    are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 636
  count: 1
  evidence_en:
  - conditions for solutions to such problems is nontrivial, a matter involving lagrange multipliers [III.64] and a distinction
    between active and inactive constraints.
- target: concept-simplex-algorithm
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Numerical Optimization to The Simplex Algorithm (III.84); 1 occurrence(s) are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 636
  count: 1
  evidence_en:
  - U.S. Air Force in the war, Dantzig invented in 1947 the famous simplex algorithm [III.84] for solving linear programs.
    A linear program is nothing more than
math_content_version: 0.5.0
source_catalog_id: section-field-numerical-analysis-6-numerical-optimization-77bcab6
definition_count: 2
theory_statement_count: 1
formula_count: 24
concept_marker_count: 17
expanded_reference_count: 2
formula_confidence:
  high: 22
  low: 2
---

# Numerical Optimization

> 中文：**数值优化**

## Overview

Within “Numerical Analysis,” this section develops the topic's definitions, questions, examples, and conceptual relationships for “Numerical Optimization.” It is indexed as part of Computation, Algorithms & Numerics and connected to the source hierarchy and every explicit cross-reference detected in the book.

## Knowledge-map coordinates

- Type: **Source section**
- Branch: **Computation, Algorithms & Numerics**
- Source location: **IV.21 §6**
- Printed page: **612**
- PDF page: **635**
- Author: **Lloyd N. Trefethen**
- Parent article: **Numerical Analysis** / 数值分析

## Guiding questions

- Is the problem computable?
- How much time and memory does an algorithm require?
- Is the approximation error stable?

## Direct connections

- **belongs to** → **Numerical Analysis**: Numerical Optimization is a source-section node nested under Numerical Analysis.
- **book cross-reference** → **Optimization and Lagrange Multipliers**: The source explicitly points from Numerical Optimization to Optimization and Lagrange Multipliers (1 aggregated occurrence).
- **book cross-reference** → **Simplex Algorithm**: The source explicitly points from Numerical Optimization to Simplex Algorithm (1 aggregated occurrence).

## Provenance and scope

This is an original structural synopsis based on the source hierarchy, page coordinates, and explicit cross-references. It is not a reproduction or paragraph-by-paragraph translation of the book.

<!-- MATH-CONTENT:START -->

# Numerical Optimization: complete mathematical theory card

> 中文: **Numerical Optimization**

## Source and coverage

- **Source location:** IV.21 §6
- **Branch:** computation
- **Definition statements:** 2
- **Theory statements:** 1
- **Formulae:** 24
- **Concept markers:** 17
- **Explicit references:** 2

## Rigorous definitions and definitional statements

### D1. Newton’s method

- **Chinese term:** 牛顿法
- **Evidence:** PDF p.635-637; confidence `medium`

Newton’s method then takes the matrix form x (k + 1) = x (k) - (J(x (k))) - 1 F(x (k)), which in practice means that to get x (k + 1) from x (k), we solve a linear system of equations: J(x (k))(x (k + 1) - x (k)) = - F(x (k)).

### D2. vertex

- **Chinese term:** vertex
- **Evidence:** PDF p.635-637; confidence `high`

(A point is called a vertex if it is the unique solution of some subset of the equations that define the constraints.) The simplex algorithm proceeds by moving systematically downhill from one vertex to another until an optimal point is reached.


## Formulae and mathematical expressions

Formulae are transcribed from the PDF math fonts, script positions, and layout into Markdown LaTeX. Each item retains its Unicode source transcription, page, and confidence; `low` and `medium` items should be checked against the source page. Formula candidates that are incomplete or contain mixed prose are retained as plain-text source fragments instead of being sent to the math renderer.

### F1. mathematical-expression · PDF p.635 · `high`

$$
x^{(k)} \approx x_{\ast}
$$

- **Source transcription:** `x(k)≈x∗`
- **Context:** kth step, given an estimate x(k)≈x∗, use the derivative
- **Transcription note:** clean mathematical typography

### F2. definition · PDF p.635 · `high`

$$
F^{\\text{prime}}(x^{(k)} )
$$

- **Source transcription:** `F′(x(k))`
- **Context:** F′(x(k)) to define a linear approximation from which to
- **Transcription note:** clean mathematical typography

### F3. mathematical-expression · PDF p.635 · `high`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
x^{(k + 1 )} :
```

- **Source transcription:** `x(k+1):`
- **Context:** derive a better estimate x(k+1):
- **Transcription note:** clean mathematical typography

### F4. definition · PDF p.635 · `high`

$$
x^{(k + 1 )} = x^{(k)} -F(x^{(k)} )/F^{\\text{prime}}(x^{(k)} ).
$$

- **Source transcription:** `x(k+1)= x(k)-F(x(k))/F′(x(k)).`
- **Context:** F′(x(k)) to define a linear approximation from which to derive a better estimate x(k+1): Newton (1669) and Raphson (1690) applied this idea to polynomials, and Simpson (1740) generalized it to
- **Transcription note:** clean mathematical typography

### F5. matrix · PDF p.635 · `high`

$$
x^{(k)} \in \mathbb{R}^{n}
$$

- **Source transcription:** `x(k)∈Rn`
- **Context:** at a point x(k)∈Rnis the n × n Jacobian matrix with
- **Transcription note:** clean mathematical typography

### F6. matrix · PDF p.635 · `high`

$$
J_{ij} (x^{(k)} ) =\partial F^{i}
$$

- **Source transcription:** `Jij(x(k)) =∂Fi`
- **Context:** at a point x(k)∈Rnis the n × n Jacobian matrix with entries (x(k)), 1 ⩽i, j ⩽n.
- **Transcription note:** clean mathematical typography

### F7. definition · PDF p.635 · `high`

$$
\partial x_{j}(x^{(k)} ), 1 \le i, j \le n.
$$

- **Source transcription:** `∂xj(x(k)),1 ⩽i, j ⩽n.`
- **Context:** entries Jij(x(k)) =∂Fi This matrix defines a linear approximation to F(x) that is accurate for x ≈x(k). Newton’s method then takes
- **Transcription note:** clean mathematical typography

### F8. mathematical-expression · PDF p.635 · `high`

$$
x \approx x^{(k)}
$$

- **Source transcription:** `x ≈x(k)`
- **Context:** is accurate for x ≈x(k). Newton’s method then takes
- **Transcription note:** clean mathematical typography

### F9. matrix · PDF p.635 · `high`

$$
x^{(k + 1 )} = x^{(k)} -(J(x^{(k)} ))^{- 1} F(x^{(k)} ),
$$

- **Source transcription:** `x(k+1)= x(k)-(J(x(k)))-1F(x(k)),`
- **Context:** is accurate for x ≈x(k). Newton’s method then takes the matrix form which in practice means that to get x(k+1)from x(k), we solve a linear system of equations:
- **Transcription note:** clean mathematical typography

### F10. mathematical-expression · PDF p.635 · `high`

$$
x^{(k)},
$$

- **Source transcription:** `x(k),`
- **Context:** which in practice means that to get x(k+1)from x(k),
- **Transcription note:** clean mathematical typography

### F11. mathematical-expression · PDF p.635 · `high`

$$
x^{(k + 1 )}
$$

- **Source transcription:** `x(k+1)`
- **Context:** which in practice means that to get x(k+1)from x(k),
- **Transcription note:** clean mathematical typography

### F12. equation-or-identity · PDF p.635 · `high`

$$
J(x^{(k)} )(x^{(k + 1 )} -x^{(k)} ) = -F(x^{(k)} ).
$$

- **Source transcription:** `J(x(k))(x(k+1)-x(k)) = -F(x(k)).`
- **Context:** which in practice means that to get x(k+1)from x(k), we solve a linear system of equations: As long as J is Lipschitz continuous and nonsingular at x∗and the initial guess is good enough, the
- **Transcription note:** clean mathematical typography

### F13. equation-or-identity · PDF p.635 · `high`

$$
∥x^{(k + 1 )} -x_{\ast}∥= O(∥x^{(k)} -x_{\ast}∥^{2}).
$$

- **Source transcription:** `∥x(k+1)-x∗∥= O(∥x(k)-x∗∥2).`
- **Context:** lar at x∗and the initial guess is good enough, the convergence of this iteration is quadratic: (1) Students often think it might be a good idea to develop
- **Transcription note:** clean mathematical typography

### F14. mathematical-expression · PDF p.635 · `high`

$$
x \in \mathbb{R}^{n}
$$

- **Source transcription:** `x ∈Rn`
- **Context:** imizing a scalar function f of a variable x ∈Rn: to
- **Transcription note:** clean mathematical typography

### F15. equation-or-identity · PDF p.635 · `high`

$$
g(x) = \nabla f(x)
$$

- **Source transcription:** `g(x) = ∇f(x)`
- **Context:** g(x) = ∇f(x), an n-vector. The derivative of g is the
- **Transcription note:** clean mathematical typography

### F16. matrix · PDF p.635 · `high`

$$
\partial ^{2}f
$$

- **Source transcription:** `∂2f`
- **Context:** g(x) = ∇f(x), an n-vector. The derivative of g is the Jacobian matrix known as the Hessian of f, with entries Hij(x(k)) = (x(k)),
- **Transcription note:** clean mathematical typography

### F17. inequality · PDF p.635 · `high`

$$
(x^{(k)} ), 1 \le i, j \le n,
$$

- **Source transcription:** `(x(k)),1 ⩽i, j ⩽n,`
- **Context:** ∂2f Hij(x(k)) = ∂xi∂xj
- **Transcription note:** clean mathematical typography

### F18. matrix · PDF p.635 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
H_{ij} (x^{(k)} ) =
```

- **Source transcription:** `Hij(x(k)) =`
- **Context:** Jacobian matrix known as the Hessian of f, with entries ∂2f (x(k)), 1 ⩽i, j ⩽n,
- **Transcription note:** expression appears truncated

### F19. mathematical-expression · PDF p.635 · `high`

$$
\partial x_{i}\partial x_{j}
$$

- **Source transcription:** `∂xi∂xj`
- **Context:** (x(k)), 1 ⩽i, j ⩽n,
- **Transcription note:** clean mathematical typography

### F20. mathematical-expression · PDF p.636 · `high`

$$
f :\mathbb{R}^{n} \to \mathbb{R}
$$

- **Source transcription:** `f : Rn→R`
- **Context:** f : Rn→R is to be minimized subject to certain equal-
- **Transcription note:** clean mathematical typography

### F21. inequality · PDF p.636 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
c_{j}(x) =
```

- **Source transcription:** `cj(x) =`
- **Context:** ity constraints cj(x) = 0 and inequality constraints
- **Transcription note:** expression appears truncated

### F22. inequality · PDF p.636 · `high`

$$
d_{j}(x) \ge
$$

- **Source transcription:** `dj(x) ⩾`
- **Context:** dj(x) ⩾0, where {cj} and {dj} are also functions from
- **Transcription note:** clean mathematical typography

### F23. mathematical-expression · PDF p.636 · `high`

$$
{c_{j}}
$$

- **Source transcription:** `{cj}`
- **Context:** dj(x) ⩾0, where {cj} and {dj} are also functions from
- **Transcription note:** clean mathematical typography

### F24. mathematical-expression · PDF p.636 · `high`

$$
{d_{j}}
$$

- **Source transcription:** `{dj}`
- **Context:** dj(x) ⩾0, where {cj} and {dj} are also functions from
- **Transcription note:** clean mathematical typography


## Theorems, propositions, and theory statements

### T1. Formula / identity · PDF p.635-637 · `medium`

An illustration of the urgency of this subject at the time is the fact that in 1970 the optimal rank-two symmetric positivedefinite quasi-Newton updating formula was published independently by no fewer than four different authors, namely Broyden, Fletcher, Goldfarb, and Shanno; their discovery has been known ever since as the BFGS formula.


## Mathematical concept inventory

- **Newton’s method — 牛顿法** · PDF p.635
- **superlinearly — superlinearly** · PDF p.635
- **linearly — linearly** · PDF p.635
- **geometrically — geometrically** · PDF p.635
- **Hessian — Hessian** · PDF p.635
- **KKT conditions — KKT conditions** · PDF p.636
- **line searches — 直线 searches** · PDF p.636
- **trust regions — trust regions** · PDF p.636
- **quasi-Newton meth- — quasi-Newton meth** · PDF p.636
- **ods — ods** · PDF p.636
- **BFGS for- — BFGS** · PDF p.636
- **mula — mula** · PDF p.636
- **objective function — objective 函数** · PDF p.636
- **feasible region — feasible region** · PDF p.636
- **automatic differen- — automatic differen** · PDF p.636
- **tiation — tiation** · PDF p.636
- **vertex — vertex** · PDF p.636

## Expanded source cross-references

### R1. Optimization and Lagrange Multipliers (III.64)

- **Chinese title:** 优化与拉格朗日乘子
- **Graph node:** `concept-lagrange-multipliers`
- **Occurrences:** 1
- **Evidence PDF pages:** 636
> conditions for solutions to such problems is nontrivial, a matter involving lagrange multipliers [III.64] and a distinction between active and inactive constraints.

### R2. The Simplex Algorithm (III.84)

- **Chinese title:** 单纯形算法
- **Graph node:** `concept-simplex-algorithm`
- **Occurrences:** 1
- **Evidence PDF pages:** 636
> U.S. Air Force in the war, Dantzig invented in 1947 the famous simplex algorithm [III.84] for solving linear programs. A linear program is nothing more than


## Verification boundary

Definition sentences, theory statements, and concept markers come from the PDF text layer; formulae are transcribed from math-font and geometric information. Every item retains a PDF page and confidence flag. Complex matrices, fractions, radicals, scripts, and multiline expressions should still be checked against the source PDF.

<!-- MATH-CONTENT:END -->
