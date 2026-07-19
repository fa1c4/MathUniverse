---
id: concept-function-spaces
lang: en
name: Function Spaces
name_other: 函数空间
name_cn: 函数空间
name_en: Function Spaces
kind: concept
kind_label: Mathematical concept
branch: analysis
branch_name: Analysis
summary: Function Spaces is presented as a central concept associated with Analysis. The knowledge card records its mathematical
  role, motivating questions, representative structure, and links to neighboring topics.
summary_cn: 把函数视作向量或点，并用范数、内积和光滑性组织它们。
summary_en: Function Spaces is presented as a central concept associated with Analysis. The knowledge card records its mathematical
  role, motivating questions, representative structure, and links to neighboring topics.
intuition: ''
objects:
- Terence Tao
- magnitude
- function spaces
- norms
- how
- much
- by which constant
- how large
- norm
- supremum norm
- essential supremum
- Banach
- algebra
- unitary transformations
- Sobolev norms
- and
- Sobolev space
- Lipschitz-continuous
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
key_ideas: []
questions:
- Does a limit exist?
- Can error be controlled?
- What does the spectrum of a function or operator reveal?
section: III.29
book_page: 210
book_page_end: 213
pdf_page: 233
pdf_page_end: 236
author: Terence Tao
status: null
status_cn: null
status_en: null
level: 2
value: 3.2
color: '#fb7185'
keywords:
- 函数空间
- Function Spaces
- III.29
- 分析
- Analysis
- Terence Tao
- magnitude
- function spaces
- norms
- how
- much
- by which constant
- how large
- norm
- supremum norm
- essential supremum
- Banach
- algebra
- unitary transformations
- Sobolev norms
- and
- Sobolev space
- Lipschitz-continuous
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
source_synopsis_en: Function Spaces is presented as a central concept associated with Analysis. The knowledge card records
  its mathematical role, motivating questions, representative structure, and links to neighboring topics.
outline:
- number: '1'
  title_en: What Is a Function Space?
  title_cn: 什么是函数空间？
  pdf_page: 233
  book_page: 210
- number: '2'
  title_en: Examples of Function Spaces
  title_cn: 函数空间的例子
  pdf_page: 233
  book_page: 210
- number: '3'
  title_en: Properties of Function Spaces
  title_cn: 函数空间的性质
  pdf_page: 235
  book_page: 212
parent: null
parent_article: null
content_status: deep-source-theory-card
translation_quality: curated
source_kind: null
source_sha256: 2817fc230ac0e64153ba2b34d49d276acee4d6a3244245c222518697c240ea55
source_character_count: null
content_path: en/analysis/concept-function-spaces.md
relations:
- target: branch-analysis
  type: belongs_to
  label: belongs to
  note: Function Spaces belongs to Analysis.
  directed: true
  weight: 0.55
  hidden: true
  layer: curated
- target: concept-distributions
  type: prerequisite
  label: is a prerequisite for
  note: Function Spaces is a prerequisite for Distributions.
  directed: true
  weight: 0.95
  hidden: false
  layer: curated
- target: concept-variational-methods
  type: prerequisite
  label: is a prerequisite for
  note: Function Spaces is a prerequisite for Variational Methods.
  directed: true
  weight: 0.95
  hidden: false
  layer: curated
- target: concept-compactness
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Function Spaces to Compactness and Compactification (III.9); 1 occurrence(s) are
    aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 234
  count: 1
  evidence_en:
  - associated with very rough functions. Continuous functions on a compact [III.9] interval such as [ - 1 , 1 ] are bounded,
    so the most natural norm to place on this
- target: section-article-i-3-some-fundamental-mathematical-definitions-5-2-continuity-64b0827
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Function Spaces to Continuity (I.3 §5.2); 1 occurrence(s) are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 234
  count: 1
  evidence_en:
  - This space consists of all continuous functions [I.3 §5.2] from [ - 1 , 1 ] to R , and is sometimes denoted C[ - 1 , 1
    ] . Continuous functions are regular enough to
- target: concept-distributions
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Function Spaces to Distributions (III.18); 1 occurrence(s) are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 234
  count: 1
  evidence_en:
  - be k times differentiable in the usual sense, but in the weaker sense of distributions [III.18]. For instance, the function
    f(x) = | x | is not differentiable at zero,
- target: concept-duality
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Function Spaces to Duality (III.19); 1 occurrence(s) are aggregated.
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
- target: field-high-dimensional-geometry
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Function Spaces to High-Dimensional Geometry and Its Probabilistic Analogues (IV.26);
    1 occurrence(s) are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 233
  count: 1
  evidence_en:
  - between the different notions of magnitude (e.g., the isoperimetric inequality [IV.26] allows one to place an upper limit
    on the possible volume if one knows the
- target: concept-hilbert-spaces
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Function Spaces to Hilbert Spaces (III.37); 1 occurrence(s) are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 234
  count: 1
  evidence_en:
  - 'Particularly important among these norms is the L 2 -norm, since L 2 [ - 1 , 1 ] is a hilbert space [III.37]. This space
    is exceptionally rich in symmetries: there'
- target: concept-banach-spaces
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Function Spaces to Normed Spaces and Banach Spaces (III.62); 2 occurrence(s) are
    aggregated.
  directed: true
  weight: 0.48
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 233
  count: 2
  evidence_en:
  - qualitatively and quantitatively. Formally, a function space is a normed space [III.62] X , the elements of which are
    functions (with some fixed
  - are not just normed spaces but also banach spaces [III.62]. The norm ∥ f ∥ X of a function f in X is the function space’s
    way of measuring how large f is. It is com-
math_content_version: 0.5.0
source_catalog_id: concept-function-spaces
definition_count: 6
theory_statement_count: 5
formula_count: 71
concept_marker_count: 33
expanded_reference_count: 7
formula_confidence:
  high: 59
  medium: 9
  low: 3
---

# Function Spaces

> 中文：**函数空间**

## Overview

Function Spaces is presented as a central concept associated with Analysis. The knowledge card records its mathematical role, motivating questions, representative structure, and links to neighboring topics.

## Knowledge-map coordinates

- Type: **Mathematical concept**
- Branch: **Analysis**
- Source location: **III.29**
- Printed page: **210**
- PDF page: **233**
- Author: **Terence Tao**

## Guiding questions

- Does a limit exist?
- Can error be controlled?
- What does the spectrum of a function or operator reveal?

## Source article outline

- **1 What Is a Function Space?** (PDF p.233)
- **2 Examples of Function Spaces** (PDF p.233)
- **3 Properties of Function Spaces** (PDF p.235)

## Direct connections

- **belongs to** → **Analysis**: Function Spaces belongs to Analysis.
- **is a prerequisite for** → **Distributions**: Function Spaces is a prerequisite for Distributions.
- **is a prerequisite for** → **Variational Methods**: Function Spaces is a prerequisite for Variational Methods.
- **book cross-reference** → **Compactness and Compactification**: The source explicitly points from Function Spaces to Compactness and Compactification (1 aggregated occurrence).
- **book cross-reference** → **Continuity**: The source explicitly points from Function Spaces to Continuity (1 aggregated occurrence).
- **book cross-reference** → **Distributions**: The source explicitly points from Function Spaces to Distributions (1 aggregated occurrence).
- **book cross-reference** → **Duality**: The source explicitly points from Function Spaces to Duality (1 aggregated occurrence).
- **book cross-reference** → **High-Dimensional Geometry and Its Probabilistic Analogues**: The source explicitly points from Function Spaces to High-Dimensional Geometry and Its Probabilistic Analogues (1 aggregated occurrence).
- **book cross-reference** → **Hilbert Spaces**: The source explicitly points from Function Spaces to Hilbert Spaces (1 aggregated occurrence).
- **book cross-reference** → **Normed Spaces and Banach Spaces**: The source explicitly points from Function Spaces to Normed Spaces and Banach Spaces (2 aggregated occurrences).

## Provenance and scope

This is an original structural synopsis based on the source hierarchy, page coordinates, and explicit cross-references. It is not a reproduction or paragraph-by-paragraph translation of the book.

<!-- MATH-CONTENT:START -->

# Function Spaces: complete mathematical theory card

> 中文: **函数空间**

## Source and coverage

- **Source location:** III.29
- **Branch:** analysis
- **Definition statements:** 6
- **Theory statements:** 5
- **Formulae:** 71
- **Concept markers:** 33
- **Explicit references:** 7

## Rigorous definitions and definitional statements

### D1. function spaces

- **Chinese term:** 函数空间
- **Evidence:** PDF p.233-236; confidence `medium`

Function Spaces C 0 [- 1, 1] 2.1 This space consists of all continuous functions [I.3 §5.2] from [- 1, 1] to R, and is sometimes denoted C[- 1, 1].

### D2. supremum norm

- **Chinese term:** supremum norm
- **Evidence:** PDF p.233-236; confidence `high`

(Formally, it is defined to be sup {| f(x) | : x ∈ [- 1, 1]}, but for continuous functions on [- 1, 1] the two definitions are equivalent.) The supremum norm is the norm associated with uniform convergence: a sequence f 1, f 2,... converges uniformly to f if and only if ∥ f n - f ∥ ∞ tends to 0 as n tends to ∞.

### D3. norm

- **Chinese term:** norm
- **Evidence:** PDF p.233-236; confidence `high`

Instead, the right norm here is the C 1 - norm ∥ f ∥ C 1 [- 1, 1], which is defined to be ∥ f ∥ ∞ + ∥ f ′ ∥ ∞.

### D4. much

- **Chinese term:** much
- **Evidence:** PDF p.233-236; confidence `medium`

However, this means that if there is a tiny set of x for which | f(x) | is very large, then ∥ f ∥ ∞ is very large, even if a typical value of | f(x) | is much smaller.

### D5. norm

- **Chinese term:** norm
- **Evidence:** PDF p.233-236; confidence `medium`

The norm ∥ f ∥ ∞ of a measurable function f is its essential supremum : roughly speaking this means the largest value of | f(x) | if you ignore sets of measure zero.

### D6. Definition 6

- **Chinese term:** Definition 6
- **Evidence:** PDF p.233-236; confidence `medium`

The space L ∞ [- 1, 1] consists of those measurable functions f for which ∥ f ∥ ∞ is finite.


## Formulae and mathematical expressions

Formulae are transcribed from the PDF math fonts, script positions, and layout into Markdown LaTeX. Each item retains its Unicode source transcription, page, and confidence; `low` and `medium` items should be checked against the source page. Formula candidates that are incomplete or contain mixed prose are retained as plain-text source fragments instead of being sent to the math renderer.

### F1. mathematical-expression · PDF p.233 · `high`

$$
f : [-1, 1] \to \mathbb{R}
$$

- **Source transcription:** `f : [-1, 1] →R`
- **Context:** f : [-1, 1] →R from the interval [-1, 1] to the real line
- **Transcription note:** clean mathematical typography

### F2. mathematical-expression · PDF p.233 · `medium`

$$
[-1, 1]
$$

- **Source transcription:** `[-1, 1]`
- **Context:** f : [-1, 1] →R from the interval [-1, 1] to the real line
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F3. definition · PDF p.233 · `medium`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
|x -y|
```

- **Source transcription:** `|x -y|`
- **Context:** of magnitude to define a distance |x -y| between two
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F4. mathematical-expression · PDF p.233 · `medium`

$$
[-1, 1] to\mathbb{R}.
$$

- **Source transcription:** `[-1, 1] to R.`
- **Context:** We now present a sample of commonly used function spaces. For simplicity we shall consider only spaces of 1. The more smoothly a function varies, the more “regular” it is considered to be.
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F5. mathematical-expression · PDF p.234 · `high`

$$
C^{0}[-1, 1]
$$

- **Source transcription:** `C0[-1, 1]`
- **Context:** III.29. Function Spaces of x for which |f(x)| is very large, then ∥f∥∞is very 2.1
- **Transcription note:** clean mathematical typography

### F6. mathematical-expression · PDF p.234 · `high`

$$
∥f∥_{\infty}
$$

- **Source transcription:** `∥f∥∞`
- **Context:** of x for which |f(x)| is very large, then ∥f∥∞is very
- **Transcription note:** clean mathematical typography

### F7. mathematical-expression · PDF p.234 · `medium`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
|f(x)|
```

- **Source transcription:** `|f(x)|`
- **Context:** of x for which |f(x)| is very large, then ∥f∥∞is very
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F8. mathematical-expression · PDF p.234 · `medium`

$$
[-1, 1]
$$

- **Source transcription:** `[-1, 1]`
- **Context:** [I.3 §5.2] from [-1, 1] to R, and is sometimes denoted
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F9. mathematical-expression · PDF p.234 · `medium`

$$
C[-1, 1]
$$

- **Source transcription:** `C[-1, 1]`
- **Context:** C[-1, 1]. Continuous functions are regular enough to
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F10. equation-or-identity · PDF p.234 · `high`

$$
∥f∥_{p} = |f(x)|^{p} dx^{1 /p}
$$

- **Source transcription:** `∥f∥p =|f(x)|pdx1/p`
- **Context:** the space of Lipschitz-continuous functions). We need [-1, 1]. However, this means that if there is a tiny set -1 The Sobolev Spaces Wk,p[-1, 1]
- **Transcription note:** clean mathematical typography

### F11. definition · PDF p.234 · `high`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
\le p < \infty
```

- **Source transcription:** `⩽p < ∞`
- **Context:** This is defined for 1 ⩽p < ∞and for any measurable f.
- **Transcription note:** clean mathematical typography

### F12. mathematical-expression · PDF p.234 · `high`

$$
L^{p}[-1, 1]
$$

- **Source transcription:** `Lp[-1, 1]`
- **Context:** The function space Lp[-1, 1] is the class of measurable
- **Transcription note:** clean mathematical typography

### F13. definition · PDF p.234 · `high`

$$
{|f(x)| : x \in [-1, 1]}
$$

- **Source transcription:** `{|f(x)| : x ∈[-1, 1]}`
- **Context:** is the largest possible value of |f(x)|. (Formally, it is ∥f∥∞of a measurable function f is its essential supremum: roughly speaking this means the largest value of tinuous functions on [-1, 1] the two definitions are
- **Transcription note:** clean mathematical typography

### F14. mathematical-expression · PDF p.234 · `high`

$$
L^{\infty} [-1, 1]
$$

- **Source transcription:** `L∞[-1, 1]`
- **Context:** ity. The space L∞[-1, 1] consists of those measurable
- **Transcription note:** clean mathematical typography

### F15. mathematical-expression · PDF p.234 · `high`

$$
∥f_{n} -f∥_{\infty}
$$

- **Source transcription:** `∥fn -f∥∞`
- **Context:** formly to f if and only if ∥fn -f∥∞tends to 0 as n
- **Transcription note:** clean mathematical typography

### F16. mathematical-expression · PDF p.234 · `high`

$$
L^{2}[-1, 1]
$$

- **Source transcription:** `L2[-1, 1]`
- **Context:** L2-norm, since L2[-1, 1] is a hilbert space [III.37].
- **Transcription note:** clean mathematical typography

### F17. transform · PDF p.234 · `high`

$$
C^{1}[-1, 1]
$$

- **Source transcription:** `C1[-1, 1]`
- **Context:** L2-norm, since L2[-1, 1] is a hilbert space [III.37]. This space is exceptionally rich in symmetries: there 2.2 is a wide variety of unitary transformations, that is,
- **Transcription note:** clean mathematical typography

### F18. definition · PDF p.234 · `high`

$$
f \in L^{2}[-1, 1].
$$

- **Source transcription:** `f ∈L2[-1, 1].`
- **Context:** invertible linear maps T defined on L2[-1, 1] such that ship than C0[-1, 1]: not only must a function f in C1[-1, 1] be continuous but it must also have a derivative that is continuous. The supremum norm here is
- **Transcription note:** clean mathematical typography

### F19. definition · PDF p.234 · `high`

$$
∥Tf∥_{2} = ∥f∥_{2}
$$

- **Source transcription:** `∥Tf∥2 = ∥f∥2`
- **Context:** invertible linear maps T defined on L2[-1, 1] such that ship than C0[-1, 1]: not only must a function f in C1[-1, 1] be continuous but it must also have a derivative that is continuous. The supremum norm here is
- **Transcription note:** clean mathematical typography

### F20. mathematical-expression · PDF p.234 · `high`

$$
W^{k,p} [-1, 1]
$$

- **Source transcription:** `Wk,p[-1, 1]`
- **Context:** The Sobolev Spaces Wk,p[-1, 1]
- **Transcription note:** clean mathematical typography

### F21. definition · PDF p.234 · `high`

$$
∥f∥_{C 1 [ - 1, 1 ]}
$$

- **Source transcription:** `∥f∥C1[-1,1]`
- **Context:** norm here is the C1-norm ∥f∥C1[-1,1], which is defined
- **Transcription note:** clean mathematical typography

### F22. definition · PDF p.234 · `high`

$$
∥f ∥_{\infty} + ∥f^{\\text{prime}}∥_{\infty}.
$$

- **Source transcription:** `∥f ∥∞+ ∥f′∥∞.`
- **Context:** norm here is the C1-norm ∥f∥C1[-1,1], which is defined be differentiable or even continuous. To incorporate such information one often turns to the Sobolev norms Notice that the C1-norm measures both the size of
- **Transcription note:** clean mathematical typography

### F23. inequality · PDF p.234 · `high`

$$
∥f∥_{W k,p [ - 1, 1 ]}, defined \text{for} 1 \le p \le \infty \text{and} k \ge
$$

- **Source transcription:** `∥f∥W k,p[-1,1], defined for 1 ⩽p ⩽∞and k ⩾`
- **Context:** such information one often turns to the Sobolev norms Notice that the C1-norm measures both the size of a function and the size of its derivative. (Merely controlling the latter would be unsatisfactory, since it
- **Transcription note:** clean mathematical typography

### F24. equation-or-identity · PDF p.234 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
∥f∥_{W k,p [ - 1 , 1 ]} =
```

- **Source transcription:** `∥f∥W k,p[-1,1] =`
- **Context:** djf. dxj p
- **Transcription note:** expression appears truncated

### F25. equation-or-identity · PDF p.234 · `high`

$$
j=0
$$

- **Source transcription:** `j=0`
- **Context:** dxj p
- **Transcription note:** clean mathematical typography

### F26. mathematical-expression · PDF p.234 · `high`

$$
C^{2}[-1, 1]
$$

- **Source transcription:** `C2[-1, 1]`
- **Context:** the space C2[-1, 1] of twice continuously differen-
- **Transcription note:** clean mathematical typography

### F27. mathematical-expression · PDF p.234 · `high`

$$
C^{\infty} [-1, 1]
$$

- **Source transcription:** `C∞[-1, 1]`
- **Context:** space C∞[-1, 1] of infinitely differentiable functions.
- **Transcription note:** clean mathematical typography

### F28. mathematical-expression · PDF p.234 · `high`

$$
C^{0,\alpha} [-1, 1]
$$

- **Source transcription:** `C0,α[-1, 1]`
- **Context:** such as C0,α[-1, 1], the space of α-Hölder continuous
- **Transcription note:** clean mathematical typography

### F29. equation-or-identity · PDF p.234 · `high`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
f(x) = |x|
```

- **Source transcription:** `f(x) = |x|`
- **Context:** the function f(x) = |x| is not differentiable at zero,
- **Transcription note:** clean mathematical typography

### F30. mathematical-expression · PDF p.234 · `high`

$$
f^{\\text{prime}}(x)
$$

- **Source transcription:** `f′(x)`
- **Context:** f′(x) which is -1 when x < 0 and +1 when x > 0.
- **Transcription note:** clean mathematical typography

### F31. inequality · PDF p.234 · `high`

$$
x > 0.
$$

- **Source transcription:** `x > 0.`
- **Context:** f′(x) which is -1 when x < 0 and +1 when x > 0.
- **Transcription note:** clean mathematical typography

### F32. mathematical-expression · PDF p.234 · `high`

$$
f^{\\text{prime}}(0)
$$

- **Source transcription:** `f′(0)`
- **Context:** measure zero, we do not need to specify f′(0)), and
- **Transcription note:** clean mathematical typography

### F33. mathematical-expression · PDF p.234 · `high`

$$
W^{1, \infty} [-1, 1]
$$

- **Source transcription:** `W1,∞[-1, 1]`
- **Context:** therefore f lies in W1,∞[-1, 1] (which turns out to be
- **Transcription note:** clean mathematical typography

### F34. mathematical-expression · PDF p.235 · `medium`

$$
[-1, 1]
$$

- **Source transcription:** `[-1, 1]`
- **Context:** true if one replaces the interval [-1, 1] by a set of infi-
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F35. inequality · PDF p.235 · `high`

$$
∥f∥_{\infty} \le ∥f∥_{W 1, 1 [ - 1, 1 ]},
$$

- **Source transcription:** `∥f∥∞⩽∥f∥W 1,1[-1,1],`
- **Context:** embedded into spaces with low regularity but high integrability. A sample estimate of this type is which tells us that if the integrals of |f(x)| and |f′(x)| are both finite, then f must be bounded (which is a
- **Transcription note:** clean mathematical typography

### F36. mathematical-expression · PDF p.235 · `high`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
|f^{′}(x)|
```

- **Source transcription:** `|f′(x)|`
- **Context:** which tells us that if the integrals of |f(x)| and |f′(x)|
- **Transcription note:** clean mathematical typography

### F37. mathematical-expression · PDF p.235 · `medium`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
|f(x)|
```

- **Source transcription:** `|f(x)|`
- **Context:** which tells us that if the integrals of |f(x)| and |f′(x)|
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F38. definition · PDF p.235 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
∥f∥_{1}).
```

- **Source transcription:** `∥f∥1).`
- **Context:** are both finite, then f must be bounded (which is a far stronger integrability condition than the finiteness Another very useful concept is that of duality [III.19]. Given a function space X, one can define the
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F39. mathematical-expression · PDF p.235 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
\omega : X \to \mathbb{R} (or \omega : X \to \mathbb{C}
```

- **Source transcription:** `ω : X →R (or ω : X →C`
- **Context:** cisely all maps ω : X →R (or ω : X →C, if the function
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F40. mathematical-expression · PDF p.235 · `high`

$$
L^{p}[-1, 1]
$$

- **Source transcription:** `Lp[-1, 1]`
- **Context:** that every linear functional ω on the space Lp[-1, 1]
- **Transcription note:** clean mathematical typography

### F41. mathematical-expression · PDF p.235 · `high`

$$
L^{2}[-1, 1]
$$

- **Source transcription:** `L2[-1, 1]`
- **Context:** result about L2[-1, 1] is the Plancherel theorem, which
- **Transcription note:** clean mathematical typography

### F42. equation-or-identity · PDF p.235 · `high`

$$
\omega (f ) = f(x)g(x) dx
$$

- **Source transcription:** `ω(f) =f(x)g(x) dx`
- **Context:** that every linear functional ω on the space Lp[-1, 1] is of the form -1 for some function g in Lq[-1, 1], where q is the dual
- **Transcription note:** clean mathematical typography

### F43. equation-or-identity · PDF p.235 · `high`

$$
(a_{n})\frac{\infty}{n}_{=-\infty}
$$

- **Source transcription:** `(an)∞n=-∞`
- **Context:** result about L2[-1, 1] is the Plancherel theorem, which asserts, among other things, that there are numbers N \sum
- **Transcription note:** clean mathematical typography

### F44. mathematical-expression · PDF p.235 · `high`

$$
L^{q}[-1, 1]
$$

- **Source transcription:** `Lq[-1, 1]`
- **Context:** for some function g in Lq[-1, 1], where q is the dual
- **Transcription note:** clean mathematical typography

### F45. mathematical-expression · PDF p.235 · `high`

$$
N \to \infty.
$$

- **Source transcription:** `N →∞.`
- **Context:** aneπinx →0 n=-N This shows that any function in L2[-1, 1] can be
- **Transcription note:** clean mathematical typography

### F46. equation-or-identity · PDF p.235 · `high`

$$
n=-N
$$

- **Source transcription:** `n=-N`
- **Context:** →0 as N →∞. This shows that any function in L2[-1, 1] can be approximated to any desired accuracy in L2by a
- **Transcription note:** clean mathematical typography

### F47. definition · PDF p.235 · `high`

$$
1/p + 1/q = 1.
$$

- **Source transcription:** `1/p + 1/q = 1.`
- **Context:** for some function g in Lq[-1, 1], where q is the dual or conjugate exponent of p, defined by the equation One can sometimes analyze functions in a function space by looking instead at how the linear function-
- **Transcription note:** clean mathematical typography

### F48. transform · PDF p.235 · `high`

$$
a_{n =- N n}
$$

- **Source transcription:** `n=-Nan`
- **Context:** n=-Naneπinx. The number an is the nth Fourier
- **Transcription note:** clean mathematical typography

### F49. mathematical-expression · PDF p.235 · `high`

$$
T : X \to Y
$$

- **Source transcription:** `T : X →Y`
- **Context:** T : X →Y from one function space to another by
- **Transcription note:** clean mathematical typography

### F50. mathematical-expression · PDF p.235 · `high`

$$
T^{\ast} : Y^{\ast} \to X^{\ast},
$$

- **Source transcription:** `T∗: Y∗→X∗,`
- **Context:** first considering the adjoint operator T∗: Y∗→X∗,
- **Transcription note:** clean mathematical typography

### F51. equation-or-identity · PDF p.235 · `high`

$$
f(n)^ =1 f(x)e^{- \pi i nx} dx.
$$

- **Source transcription:** `f(n)^ =1f(x)e-πinxdx.`
- **Context:** form coefficientf(n)^ of f. It is given by the formula -1 One can regard this result as saying that the func-
- **Transcription note:** clean mathematical typography

### F52. definition · PDF p.235 · `high`

$$
\omega : Y \to \mathbb{R}
$$

- **Source transcription:** `ω : Y →R`
- **Context:** defined for all linear functionals ω : Y →R by letting
- **Transcription note:** clean mathematical typography

### F53. definition · PDF p.235 · `high`

$$
T^{\ast} \omega (x) = \omega (Tx).
$$

- **Source transcription:** `T∗ω(x) = ω(Tx).`
- **Context:** defined for all linear functionals ω : Y →R by letting T∗ω be the functional on X defined by the formula We mention one more important fact about function spaces, which is that certain function spaces X
- **Transcription note:** clean mathematical typography

### F54. inequality · PDF p.235 · `high`

$$
< p < \infty
$$

- **Source transcription:** `< p < ∞`
- **Context:** spaces Lp[-1, 1] with 1 < p < ∞“lie between” the
- **Transcription note:** clean mathematical typography

### F55. definition · PDF p.235 · `high`

$$
L^{1}[-1, 1]
$$

- **Source transcription:** `L1[-1, 1]`
- **Context:** spaces L1[-1, 1] and L∞[-1, 1]. The precise definition
- **Transcription note:** clean mathematical typography

### F56. definition · PDF p.235 · `high`

$$
L^{\infty} [-1, 1]
$$

- **Source transcription:** `L∞[-1, 1]`
- **Context:** spaces L1[-1, 1] and L∞[-1, 1]. The precise definition
- **Transcription note:** clean mathematical typography

### F57. mathematical-expression · PDF p.235 · `high`

$$
C^{1}[-1, 1]
$$

- **Source transcription:** `C1[-1, 1]`
- **Context:** high-regularity space such as C1[-1, 1] automatically
- **Transcription note:** clean mathematical typography

### F58. mathematical-expression · PDF p.235 · `high`

$$
C^{0}[-1, 1],
$$

- **Source transcription:** `C0[-1, 1],`
- **Context:** belongs to a low-regularity space such as C0[-1, 1],
- **Transcription note:** clean mathematical typography

### F59. inequality · PDF p.236 · `high`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
\le p, q, r \le \infty
```

- **Source transcription:** `⩽p, q, r ⩽∞`
- **Context:** ing statement. Let 1 ⩽p, q, r ⩽∞satisfy the equation
- **Transcription note:** clean mathematical typography

### F60. mathematical-expression · PDF p.236 · `high`

$$
L^{p}(\mathbb{R})
$$

- **Source transcription:** `Lp(R)`
- **Context:** a number that is not a positive integer, but, as it turns ing statement. Let 1 ⩽p, q, r ⩽∞satisfy the equation out, it is not just possible to do so, but also extremely Lq(R), respectively, and let f ∗g be the convolution of f
- **Transcription note:** clean mathematical typography

### F61. equation-or-identity · PDF p.236 · `high`

$$
1/p + 1/q = 1/r + 1, let f \text{and} g
$$

- **Source transcription:** `1/p + 1/q = 1/r + 1, let f and g`
- **Context:** a number that is not a positive integer, but, as it turns ing statement. Let 1 ⩽p, q, r ⩽∞satisfy the equation out, it is not just possible to do so, but also extremely Lq(R), respectively, and let f ∗g be the convolution of f
- **Transcription note:** clean mathematical typography

### F62. mathematical-expression · PDF p.236 · `high`

$$
L^{q}(\mathbb{R})
$$

- **Source transcription:** `Lq(R)`
- **Context:** Lq(R), respectively, and let f ∗g be the convolution of f
- **Transcription note:** clean mathematical typography

### F63. equation-or-identity · PDF p.236 · `high`

$$
f \ast g(x)_{1} =_{/r}
$$

- **Source transcription:** `f ∗g(x)1 =/r`
- **Context:** The gamma function, written Γ, is a function that -∞f(y)g(x -y) dy. Then |f ∗g(x)|rdx values, but that makes sense for any real number, and
- **Transcription note:** clean mathematical typography

### F64. mathematical-expression · PDF p.236 · `high`

$$
f(y)g(x_{-\infty} -y) dy
$$

- **Source transcription:** `-∞f(y)g(x -y) dy`
- **Context:** ∞ The gamma function, written Γ, is a function that and g: that is, f ∗g(x) = agrees with the factorial function at positive integer
- **Transcription note:** clean mathematical typography

### F65. mathematical-expression · PDF p.236 · `high`

$$
|_{-\infty}f \ast g(x)|^{r} dx
$$

- **Source transcription:** `-∞|f ∗g(x)|rdx`
- **Context:** ∞ 1/r even for any complex number. Actually, for various rea-
- **Transcription note:** clean mathematical typography

### F66. mathematical-expression · PDF p.236 · `high`

$$
1/p \infty
$$

- **Source transcription:** `1/p ∞`
- **Context:** even for any complex number. Actually, for various rea- ∞ 1/q |f(x)|pdx
- **Transcription note:** clean mathematical typography

### F67. mathematical-expression · PDF p.236 · `medium`

$$
1/q
$$

- **Source transcription:** `1/q`
- **Context:** ∞ 1/p ∞ |f(x)|pdx |g(x)|qdx
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F68. definition · PDF p.236 · `high`

$$
Γ (n) = (n-1)
$$

- **Source transcription:** `Γ (n) = (n-1)`
- **Context:** sons it is natural to define Γ so that Γ (n) = (n-1)! for
- **Transcription note:** clean mathematical typography

### F69. definition · PDF p.236 · `high`

$$
|f(x)|^{p} dx
$$

- **Source transcription:** `|f(x)|pdx`
- **Context:** 1/p ∞ 1/q |g(x)|qdx sons it is natural to define Γ so that Γ (n) = (n-1)! for
- **Transcription note:** clean mathematical typography

### F70. definition · PDF p.236 · `high`

$$
|g(x)|^{q} dx
$$

- **Source transcription:** `|g(x)|qdx`
- **Context:** 1/q |f(x)|pdx sons it is natural to define Γ so that Γ (n) = (n-1)! for.
- **Transcription note:** clean mathematical typography

### F71. equation-or-identity · PDF p.236 · `high`

$$
n = 2, 3,...
$$

- **Source transcription:** `n = 2, 3,...`
- **Context:** n = 2, 3,.... Let us start by writing
- **Transcription note:** clean mathematical typography


## Theorems, propositions, and theory statements

### T1. Formula / identity · PDF p.233-236 · `medium`

It is common, though not universal, for the norm to be defined by a simple formula and for the space X to consist precisely of those functions f for which the resulting definition ∥ f ∥ X makes sense and is finite.

### T2. Theorem · PDF p.233-236 · `high`

For instance, one basic result about L 2 [- 1, 1] is the Plancherel theorem, which asserts, among other things, that there are numbers (a n) ∞ n =-∞ such that f - N ∑ a n e π i nx → 0 as N →∞. n =- N This shows that any function in L 2 [- 1, 1] can be approximated to any desired accuracy in L 2 by a trigonometric polynomial : that is, an expression of the N n =- N a n e π i nx.

### T3. Formula / identity · PDF p.233-236 · `medium`

It is given by the formula f(n) ˆ = 1 f(x) e - π i nx d x. - 1 One can regard this result as saying that the functions e π i nx form a very good basis for L 2 [- 1, 1].

### T4. Theorem · PDF p.233-236 · `high`

Mathematical Concepts true if one replaces the interval [- 1, 1] by a set of infinite measure, such as the real line R.) These inclusions cannot be reversed; however, one does have the Sobolev embedding theorem, which allows one to “trade” regularity for integrability.

### T5. Formula / identity · PDF p.233-236 · `medium`

Similarly, one can often analyze a continuous linear operator T : X → Y from one function space to another by first considering the adjoint operator T ∗ : Y ∗ → X ∗, defined for all linear functionals ω : Y → R by letting T ∗ ω be the functional on X defined by the formula T ∗ ω(x) = ω(Tx).


## Mathematical concept inventory

- **Terence Tao — Terence Tao** · PDF p.233
- **magnitude — magnitude** · PDF p.233
- **function spaces — 函数空间** · PDF p.233
- **norms — norms** · PDF p.233
- **how — 如何** · PDF p.233
- **much — much** · PDF p.233
- **by which constant — which constant** · PDF p.233
- **how large — 如何大** · PDF p.233
- **norm — norm** · PDF p.234
- **supremum norm — supremum norm** · PDF p.234
- **essential supre- — essential supre** · PDF p.234
- **mum — mum** · PDF p.234
- **Banach — Banach** · PDF p.234
- **algebra — 代数** · PDF p.234
- **unitary transformations — unitary 变换** · PDF p.234
- **Sobolev norms — Sobolev norms** · PDF p.234
- **and — 与** · PDF p.234
- **Sobolev space — Sobolev 空间** · PDF p.234
- **Lipschitz-continuous — Lipschitz-continuous** · PDF p.234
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

### R1. Normed Spaces and Banach Spaces (III.62)

- **Chinese title:** 赋范空间与巴拿赫空间
- **Graph node:** `concept-banach-spaces`
- **Occurrences:** 2
- **Evidence PDF pages:** 233
> qualitatively and quantitatively. Formally, a function space is a normed space [III.62] X, the elements of which are functions (with some fixed
> are not just normed spaces but also banach spaces [III.62]. The norm ∥ f ∥ X of a function f in X is the function space’s way of measuring how large f is. It is com-

### R2. Continuity (I.3 §5.2)

- **Chinese title:** 连续性
- **Graph node:** `section-article-i-3-some-fundamental-mathematical-definitions-5-2-continuity-64b0827`
- **Occurrences:** 1
- **Evidence PDF pages:** 234
> This space consists of all continuous functions [I.3 §5.2] from [- 1, 1] to R, and is sometimes denoted C[- 1, 1]. Continuous functions are regular enough to

### R3. Distributions (III.18)

- **Chinese title:** 广义函数
- **Graph node:** `concept-distributions`
- **Occurrences:** 1
- **Evidence PDF pages:** 234
> be k times differentiable in the usual sense, but in the weaker sense of distributions [III.18]. For instance, the function f(x) = | x | is not differentiable at zero,

### R4. Duality (III.19)

- **Chinese title:** 对偶性
- **Graph node:** `concept-duality`
- **Occurrences:** 1
- **Evidence PDF pages:** 235
> Another very useful concept is that of duality [III.19]. Given a function space X, one can define the dual space X ∗, which is formally defined as the class

### R5. Hilbert Spaces (III.37)

- **Chinese title:** 希尔伯特空间
- **Graph node:** `concept-hilbert-spaces`
- **Occurrences:** 1
- **Evidence PDF pages:** 234
> Particularly important among these norms is the L 2 -norm, since L 2 [- 1, 1] is a hilbert space [III.37]. This space is exceptionally rich in symmetries: there

### R6. Compactness and Compactification (III.9)

- **Chinese title:** 紧致性与紧化
- **Graph node:** `concept-compactness`
- **Occurrences:** 1
- **Evidence PDF pages:** 234
> associated with very rough functions. Continuous functions on a compact [III.9] interval such as [- 1, 1] are bounded, so the most natural norm to place on this

### R7. High-Dimensional Geometry and Its Probabilistic Analogues (IV.26)

- **Chinese title:** 高维几何及其概率类比
- **Graph node:** `field-high-dimensional-geometry`
- **Occurrences:** 1
- **Evidence PDF pages:** 233
> between the different notions of magnitude (e.g., the isoperimetric inequality [IV.26] allows one to place an upper limit on the possible volume if one knows the


## Verification boundary

Definition sentences, theory statements, and concept markers come from the PDF text layer; formulae are transcribed from math-font and geometric information. Every item retains a PDF page and confidence flag. Complex matrices, fractions, radicals, scripts, and multiline expressions should still be checked against the source PDF.

<!-- MATH-CONTENT:END -->
