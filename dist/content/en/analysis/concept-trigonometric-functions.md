---
id: concept-trigonometric-functions
lang: en
name: Trigonometric Functions
name_other: 三角函数
name_cn: 三角函数
name_en: Trigonometric Functions
kind: concept
kind_label: Mathematical concept
branch: analysis
branch_name: Analysis
summary: Trigonometric Functions is presented as a central concept associated with Analysis. The knowledge card records its
  mathematical role, motivating questions, representative structure, and links to neighboring topics.
summary_cn: 描述圆周、角度和周期振荡的函数。
summary_en: Trigonometric Functions is presented as a central concept associated with Analysis. The knowledge card records
  its mathematical role, motivating questions, representative structure, and links to neighboring topics.
intuition: ''
objects:
- Ben Green
- complex
- characters
- orthogonality relations
- See
key_ideas: []
questions:
- Does a limit exist?
- Can error be controlled?
- What does the spectrum of a function or operator reveal?
section: III.92
book_page: 307
book_page_end: 309
pdf_page: 330
pdf_page_end: 332
author: Ben Green
status: null
status_cn: null
status_en: null
level: 2
value: 3.2
color: '#fb7185'
keywords:
- 三角函数
- Trigonometric Functions
- III.92
- 分析
- Analysis
- Ben Green
- complex
- characters
- orthogonality relations
- See
source_synopsis_en: Trigonometric Functions is presented as a central concept associated with Analysis. The knowledge card
  records its mathematical role, motivating questions, representative structure, and links to neighboring topics.
outline: []
parent: null
parent_article: null
content_status: deep-source-theory-card
translation_quality: curated
source_kind: null
source_sha256: 12b1cd1eb34627050b8255db1df3c33119cec2cfc86fdc9282ded316aad82f23
source_character_count: null
content_path: en/analysis/concept-trigonometric-functions.md
relations:
- target: branch-analysis
  type: belongs_to
  label: belongs to
  note: Trigonometric Functions belongs to Analysis.
  directed: true
  weight: 0.55
  hidden: true
  layer: curated
- target: concept-countability
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Trigonometric Functions to Countable and Uncountable Sets (III.11); 1 occurrence(s)
    are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 332
  count: 1
  evidence_en:
  - See countable and uncountable sets [III.11] III.93
- target: concept-exp-log
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Trigonometric Functions to The Exponential and Logarithmic Functions (III.25); 1
    occurrence(s) are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 331
  count: 1
  evidence_en:
  - 'x their relation with the exponential function [III.25]: e z = 1 + z + z 2'
- target: concept-fourier-transform
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Trigonometric Functions to The Fourier Transform (III.27); 1 occurrence(s) are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 331
  count: 1
  evidence_en:
  - natural objects with which to do a fourier analysis [III.27] of 2 π -periodic functions on R . Because sin and (1)
- target: section-article-i-3-some-fundamental-mathematical-definitions-5-6-holomorphic-functions-bc85223
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Trigonometric Functions to Holomorphic Functions (I.3 §5.6); 1 occurrence(s) are
    aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 331
  count: 1
  evidence_en:
  - therefore allows us to extend sin to a holomorphic function [I.3 §5.6] on C . If the sine function is analytic, then what
    is its deriva-
- target: section-article-i-3-some-fundamental-mathematical-definitions-4-1-homomorphisms-isomorphisms-and-automorphisms-6e68d91
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Trigonometric Functions to Homomorphisms, Isomorphisms, and Automorphisms (I.3 §4.1);
    1 occurrence(s) are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 331
  count: 1
  evidence_en:
  - The exponential functions θ ↦ e i nθ are characters , that is, homomorphisms [I.3 §4.1] from R / 2 π Z to the unit circle
    S 1 (which form groups under addition mod 2 π
math_content_version: 0.5.0
source_catalog_id: concept-trigonometric-functions
definition_count: 1
theory_statement_count: 4
formula_count: 32
concept_marker_count: 5
expanded_reference_count: 5
formula_confidence:
  high: 27
  medium: 4
  low: 1
---

# Trigonometric Functions

> 中文：**三角函数**

## Overview

Trigonometric Functions is presented as a central concept associated with Analysis. The knowledge card records its mathematical role, motivating questions, representative structure, and links to neighboring topics.

## Knowledge-map coordinates

- Type: **Mathematical concept**
- Branch: **Analysis**
- Source location: **III.92**
- Printed page: **307**
- PDF page: **330**
- Author: **Ben Green**

## Guiding questions

- Does a limit exist?
- Can error be controlled?
- What does the spectrum of a function or operator reveal?

## Direct connections

- **belongs to** → **Analysis**: Trigonometric Functions belongs to Analysis.
- **book cross-reference** → **Countable and Uncountable Sets**: The source explicitly points from Trigonometric Functions to Countable and Uncountable Sets (1 aggregated occurrence).
- **book cross-reference** → **Exponential and Logarithmic Functions**: The source explicitly points from Trigonometric Functions to Exponential and Logarithmic Functions (1 aggregated occurrence).
- **book cross-reference** → **Fourier Transform**: The source explicitly points from Trigonometric Functions to Fourier Transform (1 aggregated occurrence).
- **book cross-reference** → **Holomorphic Functions**: The source explicitly points from Trigonometric Functions to Holomorphic Functions (1 aggregated occurrence).
- **book cross-reference** → **Homomorphisms, Isomorphisms, and Automorphisms**: The source explicitly points from Trigonometric Functions to Homomorphisms, Isomorphisms, and Automorphisms (1 aggregated occurrence).

## Provenance and scope

This is an original structural synopsis based on the source hierarchy, page coordinates, and explicit cross-references. It is not a reproduction or paragraph-by-paragraph translation of the book.

<!-- MATH-CONTENT:START -->

# Trigonometric Functions: complete mathematical theory card

> 中文: **三角函数**

## Source and coverage

- **Source location:** III.92
- **Branch:** analysis
- **Definition statements:** 1
- **Theory statements:** 4
- **Formulae:** 32
- **Concept markers:** 5
- **Explicit references:** 5

## Rigorous definitions and definitional statements

### D1. Definition 1

- **Chinese term:** Definition 1
- **Evidence:** PDF p.330-332; confidence `medium`

What do we mean by the length of the arc AB?


## Formulae and mathematical expressions

Formulae are transcribed from the PDF math fonts, script positions, and layout into Markdown LaTeX. Each item retains its Unicode source transcription, page, and confidence; `low` and `medium` items should be checked against the source page. Formula candidates that are incomplete or contain mixed prose are retained as plain-text source fragments instead of being sent to the math renderer.

### F1. mathematical-expression · PDF p.330 · `high`

$$
1 -x^{2}
$$

- **Source transcription:** `1 -x2`
- **Context:** 1 -x2, at least if (x, y) lies in the upper-right
- **Transcription note:** clean mathematical typography

### F2. equation-or-identity · PDF p.330 · `high`

$$
S = 1 + (dx/dy)^{2}dy.
$$

- **Source transcription:** `S =1 + (dx/dy)2dy.`
- **Context:** b a
- **Transcription note:** clean mathematical typography

### F3. equation-or-identity · PDF p.330 · `high`

$$
1 + (dx/dy)^{2} = 1
$$

- **Source transcription:** `1 + (dx/dy)2= 1`
- **Context:** # 1 -y2. Since the arc-
- **Transcription note:** clean mathematical typography

### F4. mathematical-expression · PDF p.330 · `high`

$$
1 -y^{2}
$$

- **Source transcription:** `1 -y2`
- **Context:** # 1 + (dx/dy)2= 1
- **Transcription note:** clean mathematical typography

### F5. mathematical-expression · PDF p.331 · `high`

$$
\mathbb{R} \to [-1, 1]
$$

- **Source transcription:** `R →[-1, 1]`
- **Context:** sin : R →[-1, 1] as the unique solution y to the differ-
- **Transcription note:** clean mathematical typography

### F6. equation-or-identity · PDF p.331 · `high`

$$
y^{\\text{prime} \\text{prime} } = -y
$$

- **Source transcription:** `y′′= -y`
- **Context:** ential equation y′′= -y that also satisfies the initial
- **Transcription note:** clean mathematical typography

### F7. mathematical-expression · PDF p.331 · `medium`

$$
(0,1)
$$

- **Source transcription:** `(0,1)`
- **Context:** y B θ
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F8. equation-or-identity · PDF p.331 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
y(0) = 0, y^{′}(0) =
```

- **Source transcription:** `y(0) = 0, y′(0) =`
- **Context:** value conditions y(0) = 0, y′(0) = 1. This is a very
- **Transcription note:** expression appears truncated

### F9. equation-or-identity · PDF p.331 · `high`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
= -^{′′}
```

- **Source transcription:** `′′= -`
- **Context:** that sin′′= -sin using (1)).
- **Transcription note:** clean mathematical typography

### F10. mathematical-expression · PDF p.331 · `medium`

$$
(-1,0)
$$

- **Source transcription:** `(-1,0)`
- **Context:** O P (0,-1) Figure 1 Interpreting trigonometric
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F11. equation-or-identity · PDF p.331 · `high`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
=^{z} 1 + z +z^{2}
```

- **Source transcription:** `z= 1 + z +z2`
- **Context:** display the most important side of sin and cos, which is their relation with the exponential function [III.25]: 2!+ z3 3!+ · · ·.
- **Transcription note:** clean mathematical typography

### F12. mathematical-expression · PDF p.331 · `high`

$$
+ z^{3}
$$

- **Source transcription:** `+ z3`
- **Context:** their relation with the exponential function [III.25]: ez= 1 + z +z2 3!+ · · ·. Comparing this with (2) and (3), one gets the famous
- **Transcription note:** clean mathematical typography

### F13. mathematical-expression · PDF p.331 · `high`

$$
+ \cdot \cdot \cdot.
$$

- **Source transcription:** `+ · · ·.`
- **Context:** ez= 1 + z +z2 2!+ z3 Comparing this with (2) and (3), one gets the famous formula
- **Transcription note:** clean mathematical typography

### F14. equation-or-identity · PDF p.331 · `high`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
=^{i \theta} \cos \theta + i \sin \theta .
```

- **Source transcription:** `iθ= cos θ + i sin θ.`
- **Context:** Comparing this with (2) and (3), one gets the famous formula The exponential functions θ ↦einθare characters, that is, homomorphisms [I.3 §4.1] from R/2πZ to the unit
- **Transcription note:** clean mathematical typography

### F15. mathematical-expression · PDF p.331 · `medium`

$$
(0,-1)
$$

- **Source transcription:** `(0,-1)`
- **Context:** P (-1,0) Figure 1 Interpreting trigonometric functions geometrically.
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F16. mathematical-expression · PDF p.331 · `medium`

$$
\mathbb{R}/2\pi \mathbb{Z}
$$

- **Source transcription:** `R/2πZ`
- **Context:** is, homomorphisms [I.3 §4.1] from R/2πZ to the unit
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F17. equation-or-identity · PDF p.331 · `high`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
= (1, 0)
```

- **Source transcription:** `= (1, 0)`
- **Context:** and A = (1, 0) is θ, this gives the formula
- **Transcription note:** clean mathematical typography

### F18. equation-or-identity · PDF p.331 · `high`

$$
1 -y^{2} = \theta
$$

- **Source transcription:** `1 -y2 = θ`
- **Context:** dy for 0 ⩽θ ⩽π/2 (we do not care about what x is). This can be regarded as giving a precise, even if implicit,
- **Transcription note:** clean mathematical typography

### F19. inequality · PDF p.331 · `high`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
\le \theta \le \pi /
```

- **Source transcription:** `⩽θ ⩽π/`
- **Context:** for 0 ⩽θ ⩽π/2 (we do not care about what x is). This
- **Transcription note:** clean mathematical typography

### F20. mathematical-expression · PDF p.331 · `high`

$$
a_{0} + a_{1} \cos x + b_{1} \sin x + a_{2} \cos 2x + b_{2} \sin 2x + \cdot \cdot \cdot.
$$

- **Source transcription:** `a0 + a1 cos x + b1 sin x + a2 cos 2x + b2 sin 2x + · · ·.`
- **Context:** such a function f(x) not into exponentials, but as a series Under favorable circumstances (if the function f is sufficiently smooth, say) one can recover the coefficients
- **Transcription note:** clean mathematical typography

### F21. definition · PDF p.331 · `high`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
\le \theta \le \pi /2.
```

- **Source transcription:** `⩽θ ⩽π/2.`
- **Context:** definition of sin θ for 0 ⩽θ ⩽π/2.
- **Transcription note:** clean mathematical typography

### F22. mathematical-expression · PDF p.331 · `high`

$$
-z^{7}
$$

- **Source transcription:** `-z7`
- **Context:** sin z = z -z3 3!+ z5 7!+ · · ·. This infinite series converges for all real z. The result-
- **Transcription note:** clean mathematical typography

### F23. definition · PDF p.331 · `high`

$$
z = z -z^{3}
$$

- **Source transcription:** `z = z -z3`
- **Context:** ways. Another definition (whose equivalence to the first one is not obvious) is 3!+ z5 5!-z7
- **Transcription note:** clean mathematical typography

### F24. mathematical-expression · PDF p.331 · `high`

$$
+ z^{5}
$$

- **Source transcription:** `+ z5`
- **Context:** one is not obvious) is sin z = z -z3 5!-z7 7!+ · · ·.
- **Transcription note:** clean mathematical typography

### F25. inequality · PDF p.331 · `high`

$$
n = m, n, m \ge 0, n \ne m,
$$

- **Source transcription:** `n = m, n, m ⩾0, n ≠m,`
- **Context:** (2) ⎨ and 2π
- **Transcription note:** clean mathematical typography

### F26. equation-or-identity · PDF p.331 · `high`

$$
nx \sin mx dx = 0
$$

- **Source transcription:** `nx sin mx dx = 0`
- **Context:** and 2π for all n, m ⩾0. π
- **Transcription note:** clean mathematical typography

### F27. inequality · PDF p.331 · `high`

$$
n, m \ge 0.
$$

- **Source transcription:** `n, m ⩾0.`
- **Context:** 2π cos nx sin mx dx = 0 π Thus, for example, we have
- **Transcription note:** clean mathematical typography

### F28. equation-or-identity · PDF p.331 · `high`

$$
a_{n} =1 f(x) \cos nx dx.
$$

- **Source transcription:** `an =1f(x) cos nx dx.`
- **Context:** Thus, for example, we have 2π π Such decompositions into trigonometric functions ulti-
- **Transcription note:** clean mathematical typography

### F29. mathematical-expression · PDF p.331 · `high`

$$
-z^{6}
$$

- **Source transcription:** `-z6`
- **Context:** cos(z) = 1 -z2 2!+ z4 6!+ · · ·, which may be obtained by differentiating the series for
- **Transcription note:** clean mathematical typography

### F30. equation-or-identity · PDF p.331 · `high`

$$
(z) = 1 -z^{2}
$$

- **Source transcription:** `(z) = 1 -z2`
- **Context:** metrically or using a power series. The power series is 2!+ z4 4!-z6
- **Transcription note:** clean mathematical typography

### F31. mathematical-expression · PDF p.331 · `high`

$$
+ z^{4}
$$

- **Source transcription:** `+ z4`
- **Context:** is cos(z) = 1 -z2 4!-z6 6!+ · · ·,
- **Transcription note:** clean mathematical typography

### F32. mathematical-expression · PDF p.331 · `high`

$$
+ \cdot \cdot \cdot,
$$

- **Source transcription:** `+ · · ·,`
- **Context:** 2!+ z4 4!-z6 which may be obtained by differentiating the series for sin term by term (naturally, this is an operation that
- **Transcription note:** clean mathematical typography


## Theorems, propositions, and theory statements

### T1. Formula / identity · PDF p.330-332 · `medium`

(Otherwise one must be careful about sign.) The formula for the arc-length of a curve y = f(x) between y = a and y = b is b 1 + (d x/ d y) 2 d y.

### T2. Formula / identity · PDF p.330-332 · `medium`

Since the arcthe circle, length of the circle between the points P = (x, sin θ) y (0,1) B θ A O P (-1,0) (0,-1) Figure 1 Interpreting trigonometric functions geometrically. and A = (1, 0) is θ, this gives the formula sin θ d y 1 - y 2 = θ for 0 ⩽ θ ⩽ π/ 2 (we do not care about what x is).

### T3. Formula / identity · PDF p.330-332 · `medium`

If one differentiates again, one gets the formula (d 2 / d z 2) sin z = - sin z.

### T4. Formula / identity · PDF p.330-332 · `medium`

Comparing this with (2) and (3), one gets the famous formula e i θ = cos θ + i sin θ.


## Mathematical concept inventory

- **Ben Green — Ben Green** · PDF p.330
- **complex — 复** · PDF p.331
- **characters — characters** · PDF p.331
- **orthogonality relations — orthogonality 关系** · PDF p.331
- **See — See** · PDF p.332

## Expanded source cross-references

### R1. Homomorphisms, Isomorphisms, and Automorphisms (I.3 §4.1)

- **Chinese title:** Homomorphisms, Isomorphisms, and Automorphisms
- **Graph node:** `section-article-i-3-some-fundamental-mathematical-definitions-4-1-homomorphisms-isomorphisms-and-automorphisms-6e68d91`
- **Occurrences:** 1
- **Evidence PDF pages:** 331
> The exponential functions θ ↦ e i nθ are characters, that is, homomorphisms [I.3 §4.1] from R / 2 π Z to the unit circle S 1 (which form groups under addition mod 2 π

### R2. Holomorphic Functions (I.3 §5.6)

- **Chinese title:** Holomorphic Functions
- **Graph node:** `section-article-i-3-some-fundamental-mathematical-definitions-5-6-holomorphic-functions-bc85223`
- **Occurrences:** 1
- **Evidence PDF pages:** 331
> therefore allows us to extend sin to a holomorphic function [I.3 §5.6] on C. If the sine function is analytic, then what is its deriva-

### R3. Countable and Uncountable Sets (III.11)

- **Chinese title:** 可数集与不可数集
- **Graph node:** `concept-countability`
- **Occurrences:** 1
- **Evidence PDF pages:** 332
> See countable and uncountable sets [III.11] III.93

### R4. The Exponential and Logarithmic Functions (III.25)

- **Chinese title:** 指数函数与对数函数
- **Graph node:** `concept-exp-log`
- **Occurrences:** 1
- **Evidence PDF pages:** 331
> x their relation with the exponential function [III.25]: e z = 1 + z + z 2

### R5. The Fourier Transform (III.27)

- **Chinese title:** 傅里叶变换
- **Graph node:** `concept-fourier-transform`
- **Occurrences:** 1
- **Evidence PDF pages:** 331
> natural objects with which to do a fourier analysis [III.27] of 2 π -periodic functions on R. Because sin and (1)


## Verification boundary

Definition sentences, theory statements, and concept markers come from the PDF text layer; formulae are transcribed from math-font and geometric information. Every item retains a PDF page and confidence flag. Complex matrices, fractions, radicals, scripts, and multiline expressions should still be checked against the source PDF.

<!-- MATH-CONTENT:END -->
