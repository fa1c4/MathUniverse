---
id: section-concept-lagrange-multipliers-3-constrained-optimization-and-lagrange-multiplier-c005d3e
lang: en
name: Constrained Optimization and Lagrange Multipliers
name_other: 约束优化与拉格朗日乘子
name_cn: 约束优化与拉格朗日乘子
name_en: Constrained Optimization and Lagrange Multipliers
kind: section
kind_label: Source section
branch: computation
branch_name: Computation, Algorithms & Numerics
summary: Within “Optimization and Lagrange Multipliers,” this section develops the topic's definitions, questions, examples,
  and conceptual relationships for “Constrained Optimization and Lagrange Multipliers.” It is indexed as part of Computation,
  Algorithms & Numerics and connected to the source hierarchy and every explicit cross-reference detected in the book.
summary_cn: 本节围绕“约束优化与拉格朗日乘子”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“优化与拉格朗日乘子”以及计算、算法与数值知识体系中的位置。
summary_en: Within “Optimization and Lagrange Multipliers,” this section develops the topic's definitions, questions, examples,
  and conceptual relationships for “Constrained Optimization and Lagrange Multipliers.” It is indexed as part of Computation,
  Algorithms & Numerics and connected to the source hierarchy and every explicit cross-reference detected in the book.
intuition: ''
objects:
- over all pairs
- satisfying the constraint
- constrained
- unconstrained
- line
- curve
- Lagrange multiplier
- Lagrangian
key_ideas: []
questions:
- Is the problem computable?
- How much time and memory does an algorithm require?
- Is the approximation error stable?
section: III.64 §3
book_page: 256
book_page_end: 257
pdf_page: 279
pdf_page_end: 280
author: Keith Ball
status: null
status_cn: null
status_en: null
level: 3
value: 2.45
color: '#8b5cf6'
keywords:
- 约束优化与拉格朗日乘子
- Constrained Optimization and Lagrange Multipliers
- III.64 §3
- 优化与拉格朗日乘子
- Optimization and Lagrange Multipliers
- over all pairs
- satisfying the constraint
- constrained
- unconstrained
- line
- curve
- Lagrange multiplier
- Lagrangian
source_synopsis_en: ''
outline: []
parent: concept-lagrange-multipliers
parent_article: concept-lagrange-multipliers
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: d24b5c75a6ff9da2f5e0e3314c8f8624c82b2da274136f81207e53949f0e41cf
source_character_count: 3126
content_path: en/computation/section-concept-lagrange-multipliers-3-constrained-optimization-and-lagrange-multiplier-c005d3e.md
relations:
- target: concept-lagrange-multipliers
  type: belongs_to
  label: belongs to
  note: Constrained Optimization and Lagrange Multipliers is a source-section node nested under Optimization and Lagrange
    Multipliers.
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
math_content_version: 0.5.0
source_catalog_id: section-concept-lagrange-multipliers-3-constrained-optimization-and-lagrange-multiplier-c005d3e
definition_count: 1
theory_statement_count: 0
formula_count: 22
concept_marker_count: 8
expanded_reference_count: 0
formula_confidence:
  high: 15
  low: 4
  medium: 3
---

# Constrained Optimization and Lagrange Multipliers

> 中文：**约束优化与拉格朗日乘子**

## Overview

Within “Optimization and Lagrange Multipliers,” this section develops the topic's definitions, questions, examples, and conceptual relationships for “Constrained Optimization and Lagrange Multipliers.” It is indexed as part of Computation, Algorithms & Numerics and connected to the source hierarchy and every explicit cross-reference detected in the book.

## Knowledge-map coordinates

- Type: **Source section**
- Branch: **Computation, Algorithms & Numerics**
- Source location: **III.64 §3**
- Printed page: **256**
- PDF page: **279**
- Author: **Keith Ball**
- Parent article: **Optimization and Lagrange Multipliers** / 优化与拉格朗日乘子

## Guiding questions

- Is the problem computable?
- How much time and memory does an algorithm require?
- Is the approximation error stable?

## Direct connections

- **belongs to** → **Optimization and Lagrange Multipliers**: Constrained Optimization and Lagrange Multipliers is a source-section node nested under Optimization and Lagrange Multipliers.

## Provenance and scope

This is an original structural synopsis based on the source hierarchy, page coordinates, and explicit cross-references. It is not a reproduction or paragraph-by-paragraph translation of the book.

<!-- MATH-CONTENT:START -->

# Constrained Optimization and Lagrange Multipliers: complete mathematical theory card

> 中文: **Constrained Optimization and Lagrange Multipliers**

## Source and coverage

- **Source location:** III.64 §3
- **Branch:** computation
- **Definition statements:** 1
- **Theory statements:** 0
- **Formulae:** 22
- **Concept markers:** 8
- **Explicit references:** 0

## Rigorous definitions and definitional statements

### D1. Lagrange multiplier

- **Chinese term:** Lagrange multiplier
- **Evidence:** PDF p.279-280; confidence `high`

(Taking λ = - 1 yields the minimum.) The number λ that we introduced to solve the problem is called a Lagrange multiplier.


## Formulae and mathematical expressions

Formulae are transcribed from the PDF math fonts, script positions, and layout into Markdown LaTeX. Each item retains its Unicode source transcription, page, and confidence; `low` and `medium` items should be checked against the source page. Formula candidates that are incomplete or contain mixed prose are retained as plain-text source fragments instead of being sent to the math renderer.

### F1. equation-or-identity · PDF p.279 · `high`

$$
F(x, y) = 4y -x
$$

- **Source transcription:** `F(x, y) = 4y -x`
- **Context:** Consider, for example, the following problem. Find the maximum value of over all pairs (x, y) satisfying the constraint G(x, y) = x2-xy + y2-x + y -4 = 0.
- **Transcription note:** clean mathematical typography

### F2. definition · PDF p.279 · `high`

$$
G(x, y) = x^{2} -xy + y^{2} -x + y -4 = 0.
$$

- **Source transcription:** `G(x, y) = x2-xy + y2-x + y -4 = 0.`
- **Context:** F(x, y) = 4y -x over all pairs (x, y) satisfying the constraint (2) Figure 2 shows the curve in the xy-plane defined by
- **Transcription note:** clean mathematical typography

### F3. equation-or-identity · PDF p.279 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
G(x, y) =
```

- **Source transcription:** `G(x, y) =`
- **Context:** G(x, y) = 0 (an ellipse), and also a number of contour
- **Transcription note:** expression appears truncated

### F4. equation-or-identity · PDF p.280 · `high`

$$
y -x = V
$$

- **Source transcription:** `y -x = V`
- **Context:** which the corresponding contour 4y -x = V contains
- **Transcription note:** clean mathematical typography

### F5. equation-or-identity · PDF p.280 · `high`

$$
\nabla F = \lambda \nabla G
$$

- **Source transcription:** `∇F = λ∇G`
- **Context:** that ∇F = λ∇G. The remarkable fact about this refor-
- **Transcription note:** clean mathematical typography

### F6. equation-or-identity · PDF p.280 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
y -x =
```

- **Source transcription:** `y -x =`
- **Context:** touches the curve is the one labeled 4y -x = 7. So the
- **Transcription note:** expression appears truncated

### F7. mathematical-expression · PDF p.280 · `medium`

$$
(1, 2).
$$

- **Source transcription:** `(1, 2).`
- **Context:** It is easy to check that this point is (1, 2).
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F8. definition · PDF p.280 · `high`

$$
G_{m} (x_{1},..., x G_{1}(x_{n 1}),..., x_{n}) = 0, G_{2}(x_{1},..., x_{n}) = 0,...,
$$

- **Source transcription:** `Gm(x1,..., x G1(xn1),..., xn) = 0, G2(x1,..., xn) = 0,...,`
- **Context:** tion F of many variables x1,..., xn under many conthe optimizing line is tangent to the curve: the line and was chosen to be a contour of the function F. The curve Lagrange multiplier for each constraint and define the
- **Transcription note:** clean mathematical typography

### F9. mathematical-expression · PDF p.280 · `high`

$$
L(x_{1},..., x_{n}, \lambda _{1},..., \lambda _{m} )
$$

- **Source transcription:** `L(x1,..., xn, λ1,..., λm)`
- **Context:** sion in the previous section we know that these contours are perpendicular to the gradients of F and G, respectively (at the point in question). So the two gradient vectors are parallel to one another and are therefore
- **Transcription note:** clean mathematical typography

### F10. equation-or-identity · PDF p.280 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
G_{i}(x_{1}, . . . , x_{n}) =
```

- **Source transcription:** `Gi(x1,..., xn) =`
- **Context:** and only if Gi(x1,..., xn) = 0. And the partial deriva-
- **Transcription note:** expression appears truncated

### F11. equation-or-identity · PDF p.280 · `high`

$$
G(x, y) = 0.
$$

- **Source transcription:** `G(x, y) = 0.`
- **Context:** tives with respect to the xi will all be zero if and only if maximize F(x, y) ∇F = We look for a point (x, y) and a number λ such that
- **Transcription note:** clean mathematical typography

### F12. mathematical-expression · PDF p.280 · `medium`

$$
F(x, y)
$$

- **Source transcription:** `F(x, y)`
- **Context:** constrained optimization problem tives with respect to the xi will all be zero if and only if subject to G(x, y) = 0. ∇F =
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F13. equation-or-identity · PDF p.280 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
\nabla F =
```

- **Source transcription:** `∇F =`
- **Context:** maximize F(x, y) subject to G(x, y) = 0. We look for a point (x, y) and a number λ such that perpendicular to all the gradients ∇Gi (and therefore
- **Transcription note:** expression appears truncated

### F14. equation-or-identity · PDF p.280 · `high`

$$
\nabla F(x, y) = \lambda \nabla G(x, y)
$$

- **Source transcription:** `∇F(x, y) = λ∇G(x, y)`
- **Context:** perpendicular to all the gradients ∇Gi (and therefore lies in all their “contour hypersurfaces”) will be perpenand G(x, y) = 0.
- **Transcription note:** clean mathematical typography

### F15. equation-or-identity · PDF p.280 · `high`

$$
4 = \lambda (-x + 2y + 1),
$$

- **Source transcription:** `4 = λ(-x + 2y + 1),`
- **Context:** are satisfied. -1 = λ(2x -y -1), Problems of this kind occur frequently in economics, where the objective function F is a cost (which we are
- **Transcription note:** clean mathematical typography

### F16. equation-or-identity · PDF p.280 · `high`

$$
-1 = \lambda (2x -y -1),
$$

- **Source transcription:** `-1 = λ(2x -y -1),`
- **Context:** partial derivative equations, are satisfied. 4 = λ(-x + 2y + 1), Problems of this kind occur frequently in economics,
- **Transcription note:** clean mathematical typography

### F17. equation-or-identity · PDF p.280 · `high`

$$
y =7 -\lambda
$$

- **Source transcription:** `y =7 -λ`
- **Context:** from which we conclude that probably trying to minimize), and the constraints force x =2 + λ 3λ,
- **Transcription note:** clean mathematical typography

### F18. equation-or-identity · PDF p.280 · `high`

$$
x =2 + \lambda
$$

- **Source transcription:** `x =2 + λ`
- **Context:** probably trying to minimize), and the constraints force y =7 -λ 3λ, 3λ.
- **Transcription note:** clean mathematical typography

### F19. equation-or-identity · PDF p.280 · `high`

$$
13(1 -\lambda ^{2})= 0,
$$

- **Source transcription:** `13(1 -λ2)= 0,`
- **Context:** want to minimize the total cost of supplies of various 0, we obtain various nutritional demands. In this case, the Lagrange 3λ2
- **Transcription note:** clean mathematical typography

### F20. mathematical-expression · PDF p.280 · `medium`

$$
(1, 2)
$$

- **Source transcription:** `(1, 2)`
- **Context:** stitute λ = 1 into (4), we get the point (1, 2) where F is
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F21. equation-or-identity · PDF p.280 · `high`

$$
L(x, y, \lambda ) = F(x, y) -\lambda G(x, y)
$$

- **Source transcription:** `L(x, y, λ) = F(x, y) -λG(x, y)`
- **Context:** reformulate the problem by defining the Lagrangian For a further use of Lagrange multipliers, see the mathematics of traffic in networks [VII.4]. and then condensing the equations (3) into a single
- **Transcription note:** clean mathematical typography

### F22. equation-or-identity · PDF p.280 · `high`

$$
\nabla L = 0.
$$

- **Source transcription:** `∇L = 0.`
- **Context:** equation III.65 If you take a quotient [I.3 §3.3] of the plane R2by a The reason this works is that if we differentiate L with
- **Transcription note:** clean mathematical typography


## Theorems, propositions, and theory statements

No explicit theorem-like statement was detected in this source interval.

## Mathematical concept inventory

- **over all pairs — over 所有 pairs** · PDF p.279
- **satisfying the constraint — satisfying constraint** · PDF p.279
- **constrained — constrained** · PDF p.280
- **unconstrained — unconstrained** · PDF p.280
- **line — 直线** · PDF p.280
- **curve — 曲线** · PDF p.280
- **Lagrange multiplier — Lagrange multiplier** · PDF p.280
- **Lagrangian — Lagrangian** · PDF p.280

## Expanded source cross-references

No explicit bracketed cross-reference was detected in this source interval.

## Verification boundary

Definition sentences, theory statements, and concept markers come from the PDF text layer; formulae are transcribed from math-font and geometric information. Every item retains a PDF page and confidence flag. Complex matrices, fractions, radicals, scripts, and multiline expressions should still be checked against the source PDF.

<!-- MATH-CONTENT:END -->
