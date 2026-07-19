---
id: section-concept-function-spaces-3-properties-of-function-spaces-b75b40c
lang: en
name: Properties of Function Spaces
name_other: 函数空间的性质
name_cn: 函数空间的性质
name_en: Properties of Function Spaces
kind: section
kind_label: Source section
branch: analysis
branch_name: Analysis
summary: Within “Function Spaces,” this section develops the topic's definitions, questions, examples, and conceptual relationships
  for “Properties of Function Spaces.” It is indexed as part of Analysis and connected to the source hierarchy and every explicit
  cross-reference detected in the book.
summary_cn: 本节围绕“函数空间的性质”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“函数空间”以及分析知识体系中的位置。
summary_en: Within “Function Spaces,” this section develops the topic's definitions, questions, examples, and conceptual relationships
  for “Properties of Function Spaces.” It is indexed as part of Analysis and connected to the source hierarchy and every explicit
  cross-reference detected in the book.
intuition: ''
objects:
- Plancherel theorem
- trigonometric polynomial
- Fourier
- coefficient
- orthonormal basis
- Sobolev
- embedding theorem
- continuous linear functionals
- dual
- conjugate exponent
- adjoint operator
- Young’s inequality
- convolution
- gamma function
key_ideas: []
questions:
- Does a limit exist?
- Can error be controlled?
- What does the spectrum of a function or operator reveal?
section: III.29 §3
book_page: 212
book_page_end: 213
pdf_page: 235
pdf_page_end: 236
author: Terence Tao
status: null
status_cn: null
status_en: null
level: 3
value: 2.45
color: '#fb7185'
keywords:
- 函数空间的性质
- Properties of Function Spaces
- III.29 §3
- 函数空间
- Function Spaces
- Plancherel theorem
- trigonometric polynomial
- Fourier
- coefficient
- orthonormal basis
- Sobolev
- embedding theorem
- continuous linear functionals
- dual
- conjugate exponent
- adjoint operator
- Young’s inequality
- convolution
- gamma function
source_synopsis_en: ''
outline: []
parent: concept-function-spaces
parent_article: concept-function-spaces
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: f3ca26b4e19ba21293ab0cc345add2850654e61c636eed3d336940ff50b642bf
source_character_count: 5053
content_path: en/analysis/section-concept-function-spaces-3-properties-of-function-spaces-b75b40c.md
relations:
- target: concept-function-spaces
  type: belongs_to
  label: belongs to
  note: Properties of Function Spaces is a source-section node nested under Function Spaces.
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: concept-duality
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Properties of Function Spaces to Duality (III.19); 1 occurrence(s) are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 235
  count: 1
  evidence_en:
  - Another very useful concept is that of duality [III.19]. Given a function space X , one can define the dual space X ∗
    , which is formally defined as the class
math_content_version: 0.5.0
source_catalog_id: section-concept-function-spaces-3-properties-of-function-spaces-b75b40c
definition_count: 0
theory_statement_count: 4
formula_count: 38
concept_marker_count: 14
expanded_reference_count: 1
formula_confidence:
  medium: 3
  high: 33
  low: 2
---

# Properties of Function Spaces

> 中文：**函数空间的性质**

## Overview

Within “Function Spaces,” this section develops the topic's definitions, questions, examples, and conceptual relationships for “Properties of Function Spaces.” It is indexed as part of Analysis and connected to the source hierarchy and every explicit cross-reference detected in the book.

## Knowledge-map coordinates

- Type: **Source section**
- Branch: **Analysis**
- Source location: **III.29 §3**
- Printed page: **212**
- PDF page: **235**
- Author: **Terence Tao**
- Parent article: **Function Spaces** / 函数空间

## Guiding questions

- Does a limit exist?
- Can error be controlled?
- What does the spectrum of a function or operator reveal?

## Direct connections

- **belongs to** → **Function Spaces**: Properties of Function Spaces is a source-section node nested under Function Spaces.
- **book cross-reference** → **Duality**: The source explicitly points from Properties of Function Spaces to Duality (1 aggregated occurrence).

## Provenance and scope

This is an original structural synopsis based on the source hierarchy, page coordinates, and explicit cross-references. It is not a reproduction or paragraph-by-paragraph translation of the book.

<!-- MATH-CONTENT:START -->

# Properties of Function Spaces: complete mathematical theory card

> 中文: **Properties of Function Spaces**

## Source and coverage

- **Source location:** III.29 §3
- **Branch:** analysis
- **Definition statements:** 0
- **Theory statements:** 4
- **Formulae:** 38
- **Concept markers:** 14
- **Explicit references:** 1

## Rigorous definitions and definitional statements

No explicit definition sentence was detected in this source interval; use the theory statements and formulae below.

## Formulae and mathematical expressions

Formulae are transcribed from the PDF math fonts, script positions, and layout into Markdown LaTeX. Each item retains its Unicode source transcription, page, and confidence; `low` and `medium` items should be checked against the source page. Formula candidates that are incomplete or contain mixed prose are retained as plain-text source fragments instead of being sent to the math renderer.

### F1. mathematical-expression · PDF p.235 · `medium`

$$
[-1, 1]
$$

- **Source transcription:** `[-1, 1]`
- **Context:** true if one replaces the interval [-1, 1] by a set of infi-
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F2. inequality · PDF p.235 · `high`

$$
∥f∥_{\infty} \le ∥f∥_{W 1, 1 [ - 1, 1 ]},
$$

- **Source transcription:** `∥f∥∞⩽∥f∥W 1,1[-1,1],`
- **Context:** embedded into spaces with low regularity but high integrability. A sample estimate of this type is which tells us that if the integrals of |f(x)| and |f′(x)| are both finite, then f must be bounded (which is a
- **Transcription note:** clean mathematical typography

### F3. mathematical-expression · PDF p.235 · `high`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
|f^{′}(x)|
```

- **Source transcription:** `|f′(x)|`
- **Context:** which tells us that if the integrals of |f(x)| and |f′(x)|
- **Transcription note:** clean mathematical typography

### F4. mathematical-expression · PDF p.235 · `medium`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
|f(x)|
```

- **Source transcription:** `|f(x)|`
- **Context:** which tells us that if the integrals of |f(x)| and |f′(x)|
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F5. definition · PDF p.235 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
∥f∥_{1}).
```

- **Source transcription:** `∥f∥1).`
- **Context:** are both finite, then f must be bounded (which is a far stronger integrability condition than the finiteness Another very useful concept is that of duality [III.19]. Given a function space X, one can define the
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F6. mathematical-expression · PDF p.235 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
\omega : X \to \mathbb{R} (or \omega : X \to \mathbb{C}
```

- **Source transcription:** `ω : X →R (or ω : X →C`
- **Context:** cisely all maps ω : X →R (or ω : X →C, if the function
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F7. mathematical-expression · PDF p.235 · `high`

$$
L^{p}[-1, 1]
$$

- **Source transcription:** `Lp[-1, 1]`
- **Context:** that every linear functional ω on the space Lp[-1, 1]
- **Transcription note:** clean mathematical typography

### F8. mathematical-expression · PDF p.235 · `high`

$$
L^{2}[-1, 1]
$$

- **Source transcription:** `L2[-1, 1]`
- **Context:** result about L2[-1, 1] is the Plancherel theorem, which
- **Transcription note:** clean mathematical typography

### F9. equation-or-identity · PDF p.235 · `high`

$$
\omega (f ) = f(x)g(x) dx
$$

- **Source transcription:** `ω(f) =f(x)g(x) dx`
- **Context:** that every linear functional ω on the space Lp[-1, 1] is of the form -1 for some function g in Lq[-1, 1], where q is the dual
- **Transcription note:** clean mathematical typography

### F10. equation-or-identity · PDF p.235 · `high`

$$
(a_{n})\frac{\infty}{n}_{=-\infty}
$$

- **Source transcription:** `(an)∞n=-∞`
- **Context:** result about L2[-1, 1] is the Plancherel theorem, which asserts, among other things, that there are numbers N \sum
- **Transcription note:** clean mathematical typography

### F11. mathematical-expression · PDF p.235 · `high`

$$
L^{q}[-1, 1]
$$

- **Source transcription:** `Lq[-1, 1]`
- **Context:** for some function g in Lq[-1, 1], where q is the dual
- **Transcription note:** clean mathematical typography

### F12. mathematical-expression · PDF p.235 · `high`

$$
N \to \infty.
$$

- **Source transcription:** `N →∞.`
- **Context:** aneπinx →0 n=-N This shows that any function in L2[-1, 1] can be
- **Transcription note:** clean mathematical typography

### F13. equation-or-identity · PDF p.235 · `high`

$$
n=-N
$$

- **Source transcription:** `n=-N`
- **Context:** →0 as N →∞. This shows that any function in L2[-1, 1] can be approximated to any desired accuracy in L2by a
- **Transcription note:** clean mathematical typography

### F14. definition · PDF p.235 · `high`

$$
1/p + 1/q = 1.
$$

- **Source transcription:** `1/p + 1/q = 1.`
- **Context:** for some function g in Lq[-1, 1], where q is the dual or conjugate exponent of p, defined by the equation One can sometimes analyze functions in a function space by looking instead at how the linear function-
- **Transcription note:** clean mathematical typography

### F15. transform · PDF p.235 · `high`

$$
a_{n =- N n}
$$

- **Source transcription:** `n=-Nan`
- **Context:** n=-Naneπinx. The number an is the nth Fourier
- **Transcription note:** clean mathematical typography

### F16. mathematical-expression · PDF p.235 · `high`

$$
T : X \to Y
$$

- **Source transcription:** `T : X →Y`
- **Context:** T : X →Y from one function space to another by
- **Transcription note:** clean mathematical typography

### F17. mathematical-expression · PDF p.235 · `high`

$$
T^{\ast} : Y^{\ast} \to X^{\ast},
$$

- **Source transcription:** `T∗: Y∗→X∗,`
- **Context:** first considering the adjoint operator T∗: Y∗→X∗,
- **Transcription note:** clean mathematical typography

### F18. equation-or-identity · PDF p.235 · `high`

$$
f(n)^ =1 f(x)e^{- \pi i nx} dx.
$$

- **Source transcription:** `f(n)^ =1f(x)e-πinxdx.`
- **Context:** form coefficientf(n)^ of f. It is given by the formula -1 One can regard this result as saying that the func-
- **Transcription note:** clean mathematical typography

### F19. definition · PDF p.235 · `high`

$$
\omega : Y \to \mathbb{R}
$$

- **Source transcription:** `ω : Y →R`
- **Context:** defined for all linear functionals ω : Y →R by letting
- **Transcription note:** clean mathematical typography

### F20. definition · PDF p.235 · `high`

$$
T^{\ast} \omega (x) = \omega (Tx).
$$

- **Source transcription:** `T∗ω(x) = ω(Tx).`
- **Context:** defined for all linear functionals ω : Y →R by letting T∗ω be the functional on X defined by the formula We mention one more important fact about function spaces, which is that certain function spaces X
- **Transcription note:** clean mathematical typography

### F21. inequality · PDF p.235 · `high`

$$
< p < \infty
$$

- **Source transcription:** `< p < ∞`
- **Context:** spaces Lp[-1, 1] with 1 < p < ∞“lie between” the
- **Transcription note:** clean mathematical typography

### F22. definition · PDF p.235 · `high`

$$
L^{1}[-1, 1]
$$

- **Source transcription:** `L1[-1, 1]`
- **Context:** spaces L1[-1, 1] and L∞[-1, 1]. The precise definition
- **Transcription note:** clean mathematical typography

### F23. definition · PDF p.235 · `high`

$$
L^{\infty} [-1, 1]
$$

- **Source transcription:** `L∞[-1, 1]`
- **Context:** spaces L1[-1, 1] and L∞[-1, 1]. The precise definition
- **Transcription note:** clean mathematical typography

### F24. mathematical-expression · PDF p.235 · `high`

$$
C^{1}[-1, 1]
$$

- **Source transcription:** `C1[-1, 1]`
- **Context:** high-regularity space such as C1[-1, 1] automatically
- **Transcription note:** clean mathematical typography

### F25. mathematical-expression · PDF p.235 · `high`

$$
C^{0}[-1, 1],
$$

- **Source transcription:** `C0[-1, 1],`
- **Context:** belongs to a low-regularity space such as C0[-1, 1],
- **Transcription note:** clean mathematical typography

### F26. inequality · PDF p.236 · `high`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
\le p, q, r \le \infty
```

- **Source transcription:** `⩽p, q, r ⩽∞`
- **Context:** ing statement. Let 1 ⩽p, q, r ⩽∞satisfy the equation
- **Transcription note:** clean mathematical typography

### F27. mathematical-expression · PDF p.236 · `high`

$$
L^{p}(\mathbb{R})
$$

- **Source transcription:** `Lp(R)`
- **Context:** a number that is not a positive integer, but, as it turns ing statement. Let 1 ⩽p, q, r ⩽∞satisfy the equation out, it is not just possible to do so, but also extremely Lq(R), respectively, and let f ∗g be the convolution of f
- **Transcription note:** clean mathematical typography

### F28. equation-or-identity · PDF p.236 · `high`

$$
1/p + 1/q = 1/r + 1, let f \text{and} g
$$

- **Source transcription:** `1/p + 1/q = 1/r + 1, let f and g`
- **Context:** a number that is not a positive integer, but, as it turns ing statement. Let 1 ⩽p, q, r ⩽∞satisfy the equation out, it is not just possible to do so, but also extremely Lq(R), respectively, and let f ∗g be the convolution of f
- **Transcription note:** clean mathematical typography

### F29. mathematical-expression · PDF p.236 · `high`

$$
L^{q}(\mathbb{R})
$$

- **Source transcription:** `Lq(R)`
- **Context:** Lq(R), respectively, and let f ∗g be the convolution of f
- **Transcription note:** clean mathematical typography

### F30. equation-or-identity · PDF p.236 · `high`

$$
f \ast g(x)_{1} =_{/r}
$$

- **Source transcription:** `f ∗g(x)1 =/r`
- **Context:** The gamma function, written Γ, is a function that -∞f(y)g(x -y) dy. Then |f ∗g(x)|rdx values, but that makes sense for any real number, and
- **Transcription note:** clean mathematical typography

### F31. mathematical-expression · PDF p.236 · `high`

$$
f(y)g(x_{-\infty} -y) dy
$$

- **Source transcription:** `-∞f(y)g(x -y) dy`
- **Context:** ∞ The gamma function, written Γ, is a function that and g: that is, f ∗g(x) = agrees with the factorial function at positive integer
- **Transcription note:** clean mathematical typography

### F32. mathematical-expression · PDF p.236 · `high`

$$
|_{-\infty}f \ast g(x)|^{r} dx
$$

- **Source transcription:** `-∞|f ∗g(x)|rdx`
- **Context:** ∞ 1/r even for any complex number. Actually, for various rea-
- **Transcription note:** clean mathematical typography

### F33. mathematical-expression · PDF p.236 · `high`

$$
1/p \infty
$$

- **Source transcription:** `1/p ∞`
- **Context:** even for any complex number. Actually, for various rea- ∞ 1/q |f(x)|pdx
- **Transcription note:** clean mathematical typography

### F34. mathematical-expression · PDF p.236 · `medium`

$$
1/q
$$

- **Source transcription:** `1/q`
- **Context:** ∞ 1/p ∞ |f(x)|pdx |g(x)|qdx
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F35. definition · PDF p.236 · `high`

$$
Γ (n) = (n-1)
$$

- **Source transcription:** `Γ (n) = (n-1)`
- **Context:** sons it is natural to define Γ so that Γ (n) = (n-1)! for
- **Transcription note:** clean mathematical typography

### F36. definition · PDF p.236 · `high`

$$
|f(x)|^{p} dx
$$

- **Source transcription:** `|f(x)|pdx`
- **Context:** 1/p ∞ 1/q |g(x)|qdx sons it is natural to define Γ so that Γ (n) = (n-1)! for
- **Transcription note:** clean mathematical typography

### F37. definition · PDF p.236 · `high`

$$
|g(x)|^{q} dx
$$

- **Source transcription:** `|g(x)|qdx`
- **Context:** 1/q |f(x)|pdx sons it is natural to define Γ so that Γ (n) = (n-1)! for.
- **Transcription note:** clean mathematical typography

### F38. equation-or-identity · PDF p.236 · `high`

$$
n = 2, 3,...
$$

- **Source transcription:** `n = 2, 3,...`
- **Context:** n = 2, 3,.... Let us start by writing
- **Transcription note:** clean mathematical typography


## Theorems, propositions, and theory statements

### T1. Theorem · PDF p.235-236 · `high`

For instance, one basic result about L 2 [- 1, 1] is the Plancherel theorem, which asserts, among other things, that there are numbers (a n) ∞ n =-∞ such that f - N ∑ a n e π i nx → 0 as N →∞. n =- N This shows that any function in L 2 [- 1, 1] can be approximated to any desired accuracy in L 2 by a trigonometric polynomial : that is, an expression of the N n =- N a n e π i nx.

### T2. Formula / identity · PDF p.235-236 · `medium`

It is given by the formula f(n) ˆ = 1 f(x) e - π i nx d x. - 1 One can regard this result as saying that the functions e π i nx form a very good basis for L 2 [- 1, 1].

### T3. Theorem · PDF p.235-236 · `high`

Mathematical Concepts true if one replaces the interval [- 1, 1] by a set of infinite measure, such as the real line R.) These inclusions cannot be reversed; however, one does have the Sobolev embedding theorem, which allows one to “trade” regularity for integrability.

### T4. Formula / identity · PDF p.235-236 · `medium`

Similarly, one can often analyze a continuous linear operator T : X → Y from one function space to another by first considering the adjoint operator T ∗ : Y ∗ → X ∗, defined for all linear functionals ω : Y → R by letting T ∗ ω be the functional on X defined by the formula T ∗ ω(x) = ω(Tx).


## Mathematical concept inventory

- **Plancherel theorem — Plancherel 定理** · PDF p.235
- **trigonometric polynomial — trigonometric 多项式** · PDF p.235
- **Fourier — Fourier** · PDF p.235
- **coefficient — coefficient** · PDF p.235
- **orthonormal basis — orthonormal basis** · PDF p.235
- **Sobolev — Sobolev** · PDF p.235
- **embedding theorem — embedding 定理** · PDF p.235
- **continuous linear functionals — 连续线性 functionals** · PDF p.235
- **dual — dual** · PDF p.235
- **conjugate exponent — conjugate exponent** · PDF p.235
- **adjoint operator — adjoint 算子** · PDF p.235
- **Young’s inequality — Young’s inequality** · PDF p.236
- **convolution — convolution** · PDF p.236
- **gamma function — 伽马函数** · PDF p.236

## Expanded source cross-references

### R1. Duality (III.19)

- **Chinese title:** 对偶性
- **Graph node:** `concept-duality`
- **Occurrences:** 1
- **Evidence PDF pages:** 235
> Another very useful concept is that of duality [III.19]. Given a function space X, one can define the dual space X ∗, which is formally defined as the class


## Verification boundary

Definition sentences, theory statements, and concept markers come from the PDF text layer; formulae are transcribed from math-font and geometric information. Every item retains a PDF page and confidence flag. Complex matrices, fractions, radicals, scripts, and multiline expressions should still be checked against the source PDF.

<!-- MATH-CONTENT:END -->
