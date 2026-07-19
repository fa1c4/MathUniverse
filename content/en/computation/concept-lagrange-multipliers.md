---
id: concept-lagrange-multipliers
lang: en
name: Optimization and Lagrange Multipliers
name_other: 优化与拉格朗日乘子
name_cn: 优化与拉格朗日乘子
name_en: Optimization and Lagrange Multipliers
kind: concept
kind_label: Mathematical concept
branch: computation
branch_name: Computation, Algorithms & Numerics
summary: Optimization and Lagrange Multipliers is presented as a central concept associated with Computation, Algorithms &
  Numerics. The knowledge card records its mathematical role, motivating questions, representative structure, and links to
  neighboring topics.
summary_cn: 在约束下寻找极值，并用乘子把约束转化为驻点条件。
summary_en: Optimization and Lagrange Multipliers is presented as a central concept associated with Computation, Algorithms
  & Numerics. The knowledge card records its mathematical role, motivating questions, representative structure, and links
  to neighboring topics.
intuition: ''
objects:
- Keith Ball
- contour lines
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
section: III.64
book_page: 255
book_page_end: 257
pdf_page: 278
pdf_page_end: 280
author: Keith Ball
status: null
status_cn: null
status_en: null
level: 2
value: 3.2
color: '#8b5cf6'
keywords:
- 优化与拉格朗日乘子
- Optimization and Lagrange Multipliers
- III.64
- 计算、算法与数值
- Computation, Algorithms & Numerics
- Keith Ball
- contour lines
- over all pairs
- satisfying the constraint
- constrained
- unconstrained
- line
- curve
- Lagrange multiplier
- Lagrangian
source_synopsis_en: Optimization and Lagrange Multipliers is presented as a central concept associated with Computation, Algorithms
  & Numerics. The knowledge card records its mathematical role, motivating questions, representative structure, and links
  to neighboring topics.
outline:
- number: '1'
  title_en: Optimization
  title_cn: 优化
  pdf_page: 278
  book_page: 255
- number: '2'
  title_en: The Gradient and Contours
  title_cn: 梯度与等高线
  pdf_page: 279
  book_page: 256
- number: '3'
  title_en: Constrained Optimization and Lagrange Multipliers
  title_cn: 约束优化与拉格朗日乘子
  pdf_page: 279
  book_page: 256
- number: '4'
  title_en: The General Method of Lagrange Multipliers
  title_cn: 拉格朗日乘子的一般方法
  pdf_page: 280
  book_page: 257
parent: null
parent_article: null
content_status: deep-source-theory-card
translation_quality: curated
source_kind: null
source_sha256: 35f3f8802b448f49c8412c151badd29e89d3cecc4562f77658bd4162159e3eeb
source_character_count: null
content_path: en/computation/concept-lagrange-multipliers.md
relations:
- target: branch-computation
  type: belongs_to
  label: belongs to
  note: Optimization and Lagrange Multipliers belongs to Computation, Algorithms & Numerics.
  directed: true
  weight: 0.55
  hidden: true
  layer: curated
- target: concept-simplex-algorithm
  type: solved_by
  label: is solved by
  note: Optimization and Lagrange Multipliers is solved by Simplex Algorithm.
  directed: true
  weight: 1.0
  hidden: false
  layer: curated
- target: section-article-i-3-some-fundamental-mathematical-definitions-5-3-differentiation-fb9ce5a
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Optimization and Lagrange Multipliers to Differentiation (I.3 §5.3); 1 occurrence(s)
    are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 278
  count: 1
  evidence_en:
  - explained in some fundamental mathematical definitions [I.3 §5.3], the derivative of F at (x, y) is this linear map. The
    map can be represented by the pair
- target: application-network-traffic
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Optimization and Lagrange Multipliers to The Mathematics of Traffic in Networks
    (VII.4); 1 occurrence(s) are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 280
  count: 1
  evidence_en:
  - For a further use of Lagrange multipliers, see the mathematics of traffic in networks [VII.4]. III.65
math_content_version: 0.5.0
source_catalog_id: concept-lagrange-multipliers
definition_count: 5
theory_statement_count: 2
formula_count: 44
concept_marker_count: 11
expanded_reference_count: 2
formula_confidence:
  high: 30
  low: 7
  medium: 7
---

# Optimization and Lagrange Multipliers

> 中文：**优化与拉格朗日乘子**

## Overview

Optimization and Lagrange Multipliers is presented as a central concept associated with Computation, Algorithms & Numerics. The knowledge card records its mathematical role, motivating questions, representative structure, and links to neighboring topics.

## Knowledge-map coordinates

- Type: **Mathematical concept**
- Branch: **Computation, Algorithms & Numerics**
- Source location: **III.64**
- Printed page: **255**
- PDF page: **278**
- Author: **Keith Ball**

## Guiding questions

- Is the problem computable?
- How much time and memory does an algorithm require?
- Is the approximation error stable?

## Source article outline

- **1 Optimization** (PDF p.278)
- **2 The Gradient and Contours** (PDF p.279)
- **3 Constrained Optimization and Lagrange Multipliers** (PDF p.279)
- **4 The General Method of Lagrange Multipliers** (PDF p.280)

## Direct connections

- **belongs to** → **Computation, Algorithms & Numerics**: Optimization and Lagrange Multipliers belongs to Computation, Algorithms & Numerics.
- **is solved by** → **Simplex Algorithm**: Optimization and Lagrange Multipliers is solved by Simplex Algorithm.
- **book cross-reference** → **Differentiation**: The source explicitly points from Optimization and Lagrange Multipliers to Differentiation (1 aggregated occurrence).
- **book cross-reference** → **Mathematics of Traffic in Networks**: The source explicitly points from Optimization and Lagrange Multipliers to Mathematics of Traffic in Networks (1 aggregated occurrence).

## Provenance and scope

This is an original structural synopsis based on the source hierarchy, page coordinates, and explicit cross-references. It is not a reproduction or paragraph-by-paragraph translation of the book.

<!-- MATH-CONTENT:START -->

# Optimization and Lagrange Multipliers: complete mathematical theory card

> 中文: **优化与拉格朗日乘子**

## Source and coverage

- **Source location:** III.64
- **Branch:** computation
- **Definition statements:** 5
- **Theory statements:** 2
- **Formulae:** 44
- **Concept markers:** 11
- **Explicit references:** 2

## Rigorous definitions and definitional statements

### D1. Definition 1

- **Chinese term:** Definition 1
- **Evidence:** PDF p.278-280; confidence `medium`

This means that we can narrow down the search for the maximum and minimum values of f by looking just at the values of f(x) for which f ′ (x) = 0.

### D2. tour lines

- **Chinese term:** tour 直线
- **Evidence:** PDF p.278-280; confidence `medium`

The Gradient and Contours One of the most common ways of representing surfaces (landscapes on maps, for example) is by means of contour lines, or curves of constant height.

### D3. Lagrange multiplier

- **Chinese term:** Lagrange multiplier
- **Evidence:** PDF p.278-280; confidence `high`

(Taking λ = - 1 yields the minimum.) The number λ that we introduced to solve the problem is called a Lagrange multiplier.

### D4. Definition 4

- **Chinese term:** Definition 4
- **Evidence:** PDF p.278-280; confidence `medium`

The partial derivative of L with respect to λ i is zero if and only if G i (x 1,..., x n) = 0.

### D5. Definition 5

- **Chinese term:** Definition 5
- **Evidence:** PDF p.278-280; confidence `medium`

And the partial derivatives with respect to the x i will all be zero if and only if m ∇ F = 1 λ i ∇ G i.


## Formulae and mathematical expressions

Formulae are transcribed from the PDF math fonts, script positions, and layout into Markdown LaTeX. Each item retains its Unicode source transcription, page, and confidence; `low` and `medium` items should be checked against the source page. Formula candidates that are incomplete or contain mixed prose are retained as plain-text source fragments instead of being sent to the math renderer.

### F1. equation-or-identity · PDF p.278 · `high`

$$
F(x, y) = 2x + 10y -x^{2} + 2xy -3y^{2}.
$$

- **Source transcription:** `F(x, y) = 2x + 10y -x2+ 2xy -3y2.`
- **Context:** Keith Ball Optimization (h, k) ↦ah + bk, F(x + h) ≈F(x) + h · ∇F.
- **Transcription note:** clean mathematical typography

### F2. mathematical-expression · PDF p.278 · `high`

$$
(h, k) \mapsto ah + bk,
$$

- **Source transcription:** `(h, k) ↦ah + bk,`
- **Context:** Optimization F(x, y) = 2x + 10y -x2+ 2xy -3y2. F(x + h) ≈F(x) + h · ∇F. (1)
- **Transcription note:** clean mathematical typography

### F3. mathematical-expression · PDF p.278 · `high`

$$
F(x + h) \approx F(x) + h \cdot \nabla F.
$$

- **Source transcription:** `F(x + h) ≈F(x) + h · ∇F.`
- **Context:** F(x, y) = 2x + 10y -x2+ 2xy -3y2. (h, k) ↦ah + bk, (1)
- **Transcription note:** clean mathematical typography

### F4. equation-or-identity · PDF p.279 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
F(x, y) =
```

- **Source transcription:** `F(x, y) =`
- **Context:** keeping y fixed: so to find a, we differentiate F(x, y) =
- **Transcription note:** expression appears truncated

### F5. mathematical-expression · PDF p.279 · `high`

$$
2x+10y -x^{2}+2xy -3y^{2}
$$

- **Source transcription:** `2x+10y -x2+2xy -3y2`
- **Context:** 2x+10y -x2+2xy -3y2with respect to x, treating y
- **Transcription note:** clean mathematical typography

### F6. equation-or-identity · PDF p.279 · `high`

$$
a =\partial F(x, y)
$$

- **Source transcription:** `a =∂F(x, y)`
- **Context:** 2x+10y -x2+2xy -3y2with respect to x, treating y as a constant. In this case we get the partial derivative = 2 -2x + 2y. ∂x
- **Transcription note:** clean mathematical typography

### F7. equation-or-identity · PDF p.279 · `high`

$$
\partial x = 2 -2x + 2y.
$$

- **Source transcription:** `∂x= 2 -2x + 2y.`
- **Context:** as a constant. In this case we get the partial derivative a =∂F(x, y) Similarly, b =∂F(x, y)
- **Transcription note:** clean mathematical typography

### F8. equation-or-identity · PDF p.279 · `high`

$$
b =\partial F(x, y)
$$

- **Source transcription:** `b =∂F(x, y)`
- **Context:** ∂x Similarly, = 10 + 2x -6y. ∂y
- **Transcription note:** clean mathematical typography

### F9. equation-or-identity · PDF p.279 · `high`

$$
\partial y = 10 + 2x -6y.
$$

- **Source transcription:** `∂y= 10 + 2x -6y.`
- **Context:** Similarly, b =∂F(x, y) Now, if we want to locate points where the tangent plane is horizontal, then we want to find the points at
- **Transcription note:** clean mathematical typography

### F10. equation-or-identity · PDF p.279 · `high`

$$
4y - x = 7
$$

- **Source transcription:** `4y - x = 7`
- **Context:** III. Mathematical Concepts Figure 1 A contour plot. -1 4y - x = -7
- **Transcription note:** clean mathematical typography

### F11. equation-or-identity · PDF p.279 · `high`

$$
102 + - 22xx - + 26yy = = 0 0,
$$

- **Source transcription:** `102 + - 22xx - + 26yy = = 0 0,`
- **Context:** the vector (a, b) is the zero vector. So we solve the pair of simultaneous equations to get x = 4, y = 3. Thus, the only candidate for the maximum is the point (4, 3), where F takes the value 19.
- **Transcription note:** clean mathematical typography

### F12. equation-or-identity · PDF p.279 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
x = 4, y =
```

- **Source transcription:** `x = 4, y =`
- **Context:** to get x = 4, y = 3. Thus, the only candidate for the
- **Transcription note:** expression appears truncated

### F13. mathematical-expression · PDF p.279 · `medium`

$$
(4, 3)
$$

- **Source transcription:** `(4, 3)`
- **Context:** maximum is the point (4, 3), where F takes the value 19.
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F14. equation-or-identity · PDF p.279 · `high`

$$
4y - x = -7
$$

- **Source transcription:** `4y - x = -7`
- **Context:** 4y - x = 7 -1 -2 -3
- **Transcription note:** clean mathematical typography

### F15. mathematical-expression · PDF p.279 · `medium`

$$
-3-3 -2 -1
$$

- **Source transcription:** `-3-3-2-1`
- **Context:** 4y - x = -7 -2 Figure 2 Constrained optimization. Constrained Optimization
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F16. equation-or-identity · PDF p.279 · `high`

$$
F(x, y) = V
$$

- **Source transcription:** `F(x, y) = V`
- **Context:** we plot several curves of the form F(x, y) = V, for var-
- **Transcription note:** clean mathematical typography

### F17. equation-or-identity · PDF p.279 · `high`

$$
F(x, y) = 2x + 10y -x^{2} + 2xy -3y^{2},
$$

- **Source transcription:** `F(x, y) = 2x + 10y -x2+ 2xy -3y2,`
- **Context:** ious “representative” values of V. For the function we considered earlier, the values 0, 8, 14, 18, 19 yield the contour plot shown in figure 1. The 14 contour, for example, contains all
- **Transcription note:** clean mathematical typography

### F18. mathematical-expression · PDF p.279 · `medium`

$$
(4, 3)
$$

- **Source transcription:** `(4, 3)`
- **Context:** hump whose peak occurs at (4, 3) and has height 19.
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F19. equation-or-identity · PDF p.279 · `high`

$$
F(x, y) = 4y -x
$$

- **Source transcription:** `F(x, y) = 4y -x`
- **Context:** Consider, for example, the following problem. Find the maximum value of over all pairs (x, y) satisfying the constraint G(x, y) = x2-xy + y2-x + y -4 = 0.
- **Transcription note:** clean mathematical typography

### F20. mathematical-expression · PDF p.279 · `medium`

$$
h \cdot \nabla F
$$

- **Source transcription:** `h · ∇F`
- **Context:** the scalar product h · ∇F equal to 0: the direction per-
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F21. definition · PDF p.279 · `high`

$$
G(x, y) = x^{2} -xy + y^{2} -x + y -4 = 0.
$$

- **Source transcription:** `G(x, y) = x2-xy + y2-x + y -4 = 0.`
- **Context:** F(x, y) = 4y -x over all pairs (x, y) satisfying the constraint (2) Figure 2 shows the curve in the xy-plane defined by
- **Transcription note:** clean mathematical typography

### F22. equation-or-identity · PDF p.279 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
G(x, y) =
```

- **Source transcription:** `G(x, y) =`
- **Context:** G(x, y) = 0 (an ellipse), and also a number of contour
- **Transcription note:** expression appears truncated

### F23. equation-or-identity · PDF p.280 · `high`

$$
y -x = V
$$

- **Source transcription:** `y -x = V`
- **Context:** which the corresponding contour 4y -x = V contains
- **Transcription note:** clean mathematical typography

### F24. equation-or-identity · PDF p.280 · `high`

$$
\nabla F = \lambda \nabla G
$$

- **Source transcription:** `∇F = λ∇G`
- **Context:** that ∇F = λ∇G. The remarkable fact about this refor-
- **Transcription note:** clean mathematical typography

### F25. equation-or-identity · PDF p.280 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
y -x =
```

- **Source transcription:** `y -x =`
- **Context:** touches the curve is the one labeled 4y -x = 7. So the
- **Transcription note:** expression appears truncated

### F26. mathematical-expression · PDF p.280 · `medium`

$$
(1, 2).
$$

- **Source transcription:** `(1, 2).`
- **Context:** It is easy to check that this point is (1, 2).
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F27. definition · PDF p.280 · `high`

$$
G_{m} (x_{1},..., x G_{1}(x_{n 1}),..., x_{n}) = 0, G_{2}(x_{1},..., x_{n}) = 0,...,
$$

- **Source transcription:** `Gm(x1,..., x G1(xn1),..., xn) = 0, G2(x1,..., xn) = 0,...,`
- **Context:** tion F of many variables x1,..., xn under many conthe optimizing line is tangent to the curve: the line and was chosen to be a contour of the function F. The curve Lagrange multiplier for each constraint and define the
- **Transcription note:** clean mathematical typography

### F28. mathematical-expression · PDF p.280 · `high`

$$
L(x_{1},..., x_{n}, \lambda _{1},..., \lambda _{m} )
$$

- **Source transcription:** `L(x1,..., xn, λ1,..., λm)`
- **Context:** sion in the previous section we know that these contours are perpendicular to the gradients of F and G, respectively (at the point in question). So the two gradient vectors are parallel to one another and are therefore
- **Transcription note:** clean mathematical typography

### F29. equation-or-identity · PDF p.280 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
= F(x_{1}, . . . , x_{n}) -
```

- **Source transcription:** `= F(x1,..., xn) -`
- **Context:** m \sum λiGi(x1,..., xn).
- **Transcription note:** expression appears truncated

### F30. mathematical-expression · PDF p.280 · `high`

$$
\lambda _{i}G_{i}(x_{1},..., x_{n}).
$$

- **Source transcription:** `λiGi(x1,..., xn).`
- **Context:** \sum = F(x1,..., xn) - m 1λi∇Gi. This tells us that any direction that is
- **Transcription note:** clean mathematical typography

### F31. equation-or-identity · PDF p.280 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
G_{i}(x_{1}, . . . , x_{n}) =
```

- **Source transcription:** `Gi(x1,..., xn) =`
- **Context:** and only if Gi(x1,..., xn) = 0. And the partial deriva-
- **Transcription note:** expression appears truncated

### F32. equation-or-identity · PDF p.280 · `high`

$$
G(x, y) = 0.
$$

- **Source transcription:** `G(x, y) = 0.`
- **Context:** tives with respect to the xi will all be zero if and only if maximize F(x, y) ∇F = We look for a point (x, y) and a number λ such that
- **Transcription note:** clean mathematical typography

### F33. mathematical-expression · PDF p.280 · `medium`

$$
F(x, y)
$$

- **Source transcription:** `F(x, y)`
- **Context:** constrained optimization problem tives with respect to the xi will all be zero if and only if subject to G(x, y) = 0. ∇F =
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F34. mathematical-expression · PDF p.280 · `high`

$$
\lambda _{1 i}\nabla G_{i}
$$

- **Source transcription:** `1λi∇Gi`
- **Context:** 1λi∇Gi. This tells us that any direction that is
- **Transcription note:** clean mathematical typography

### F35. equation-or-identity · PDF p.280 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
\nabla F =
```

- **Source transcription:** `∇F =`
- **Context:** maximize F(x, y) subject to G(x, y) = 0. We look for a point (x, y) and a number λ such that perpendicular to all the gradients ∇Gi (and therefore
- **Transcription note:** expression appears truncated

### F36. equation-or-identity · PDF p.280 · `high`

$$
\nabla F(x, y) = \lambda \nabla G(x, y)
$$

- **Source transcription:** `∇F(x, y) = λ∇G(x, y)`
- **Context:** perpendicular to all the gradients ∇Gi (and therefore lies in all their “contour hypersurfaces”) will be perpenand G(x, y) = 0.
- **Transcription note:** clean mathematical typography

### F37. equation-or-identity · PDF p.280 · `high`

$$
4 = \lambda (-x + 2y + 1),
$$

- **Source transcription:** `4 = λ(-x + 2y + 1),`
- **Context:** are satisfied. -1 = λ(2x -y -1), Problems of this kind occur frequently in economics, where the objective function F is a cost (which we are
- **Transcription note:** clean mathematical typography

### F38. equation-or-identity · PDF p.280 · `high`

$$
-1 = \lambda (2x -y -1),
$$

- **Source transcription:** `-1 = λ(2x -y -1),`
- **Context:** partial derivative equations, are satisfied. 4 = λ(-x + 2y + 1), Problems of this kind occur frequently in economics,
- **Transcription note:** clean mathematical typography

### F39. equation-or-identity · PDF p.280 · `high`

$$
y =7 -\lambda
$$

- **Source transcription:** `y =7 -λ`
- **Context:** from which we conclude that probably trying to minimize), and the constraints force x =2 + λ 3λ,
- **Transcription note:** clean mathematical typography

### F40. equation-or-identity · PDF p.280 · `high`

$$
x =2 + \lambda
$$

- **Source transcription:** `x =2 + λ`
- **Context:** probably trying to minimize), and the constraints force y =7 -λ 3λ, 3λ.
- **Transcription note:** clean mathematical typography

### F41. equation-or-identity · PDF p.280 · `high`

$$
13(1 -\lambda ^{2})= 0,
$$

- **Source transcription:** `13(1 -λ2)= 0,`
- **Context:** want to minimize the total cost of supplies of various 0, we obtain various nutritional demands. In this case, the Lagrange 3λ2
- **Transcription note:** clean mathematical typography

### F42. mathematical-expression · PDF p.280 · `medium`

$$
(1, 2)
$$

- **Source transcription:** `(1, 2)`
- **Context:** stitute λ = 1 into (4), we get the point (1, 2) where F is
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F43. equation-or-identity · PDF p.280 · `high`

$$
L(x, y, \lambda ) = F(x, y) -\lambda G(x, y)
$$

- **Source transcription:** `L(x, y, λ) = F(x, y) -λG(x, y)`
- **Context:** reformulate the problem by defining the Lagrangian For a further use of Lagrange multipliers, see the mathematics of traffic in networks [VII.4]. and then condensing the equations (3) into a single
- **Transcription note:** clean mathematical typography

### F44. equation-or-identity · PDF p.280 · `high`

$$
\nabla L = 0.
$$

- **Source transcription:** `∇L = 0.`
- **Context:** equation III.65 If you take a quotient [I.3 §3.3] of the plane R2by a The reason this works is that if we differentiate L with
- **Transcription note:** clean mathematical typography


## Theorems, propositions, and theory statements

### T1. Theory statement · PDF p.278-280 · `medium`

The vector equation (1) shows that the direction h in which F is instantaneously constant is the direction which makes the scalar product h · ∇ F equal to 0: the direction perpendicular to ∇ F.

### T2. Formula / identity · PDF p.278-280 · `medium`

In this case we introduce a = Lagrange multiplier for each constraint and define the Lagrangian L by the formula L (x 1,..., x n, λ 1,..., λ m) m ∑ = F(x 1,..., x n) - λ i G i (x 1,..., x n).


## Mathematical concept inventory

- **Keith Ball — Keith Ball** · PDF p.278
- **con- — con** · PDF p.279
- **tour lines — tour 直线** · PDF p.279
- **over all pairs — over 所有 pairs** · PDF p.279
- **satisfying the constraint — satisfying constraint** · PDF p.279
- **constrained — constrained** · PDF p.280
- **unconstrained — unconstrained** · PDF p.280
- **line — 直线** · PDF p.280
- **curve — 曲线** · PDF p.280
- **Lagrange multiplier — Lagrange multiplier** · PDF p.280
- **Lagrangian — Lagrangian** · PDF p.280

## Expanded source cross-references

### R1. Differentiation (I.3 §5.3)

- **Chinese title:** Differentiation
- **Graph node:** `section-article-i-3-some-fundamental-mathematical-definitions-5-3-differentiation-fb9ce5a`
- **Occurrences:** 1
- **Evidence PDF pages:** 278
> explained in some fundamental mathematical definitions [I.3 §5.3], the derivative of F at (x, y) is this linear map. The map can be represented by the pair

### R2. The Mathematics of Traffic in Networks (VII.4)

- **Chinese title:** 网络流量数学
- **Graph node:** `application-network-traffic`
- **Occurrences:** 1
- **Evidence PDF pages:** 280
> For a further use of Lagrange multipliers, see the mathematics of traffic in networks [VII.4]. III.65


## Verification boundary

Definition sentences, theory statements, and concept markers come from the PDF text layer; formulae are transcribed from math-font and geometric information. Every item retains a PDF page and confidence flag. Complex matrices, fractions, radicals, scripts, and multiline expressions should still be checked against the source PDF.

<!-- MATH-CONTENT:END -->
