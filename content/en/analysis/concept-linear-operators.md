---
id: concept-linear-operators
lang: en
name: Linear Operators and Their Properties
name_other: 线性算子及其性质
name_cn: 线性算子及其性质
name_en: Linear Operators and Their Properties
kind: concept
kind_label: Mathematical concept
branch: analysis
branch_name: Analysis
summary: Linear Operators and Their Properties is presented as a central concept associated with Analysis. The knowledge card
  records its mathematical role, motivating questions, representative structure, and links to neighboring topics.
summary_cn: 研究向量空间尤其函数空间上的线性变换、连续性、谱与紧性。
summary_en: Linear Operators and Their Properties is presented as a central concept associated with Analysis. The knowledge
  card records its mathematical role, motivating questions, representative structure, and links to neighboring topics.
intuition: ''
objects:
- families
- multipliers
- Banach algebra
- preserve
- isometry
- unitary
- adjoint
- Hermitian
- self-adjoint
- transpose
- conjugate transpose
- orthogonal
- symmetric
- inverse
- normal
- orthogonal projections
- idempotent
- projection
- product of T 1 and T 2
key_ideas: []
questions:
- Does a limit exist?
- Can error be controlled?
- What does the spectrum of a function or operator reveal?
section: III.50
book_page: 239
book_page_end: 241
pdf_page: 262
pdf_page_end: 264
author: null
status: null
status_cn: null
status_en: null
level: 2
value: 3.2
color: '#fb7185'
keywords:
- 线性算子及其性质
- Linear Operators and Their Properties
- III.50
- 分析
- Analysis
- families
- multipliers
- Banach algebra
- preserve
- isometry
- unitary
- adjoint
- Hermitian
- self-adjoint
- transpose
- conjugate transpose
- orthogonal
- symmetric
- inverse
- normal
- orthogonal projections
- idempotent
- projection
- product of T 1 and T 2
source_synopsis_en: Linear Operators and Their Properties is presented as a central concept associated with Analysis. The
  knowledge card records its mathematical role, motivating questions, representative structure, and links to neighboring topics.
outline:
- number: '1'
  title_en: Some Examples of Linear Operators
  title_cn: 线性算子的一些例子
  pdf_page: 262
  book_page: 239
- number: '2'
  title_en: Algebras of Operators
  title_cn: 算子代数
  pdf_page: 262
  book_page: 239
- number: '3'
  title_en: Properties of Operators Defined on a Hilbert Space
  title_cn: 希尔伯特空间上算子的性质
  pdf_page: 263
  book_page: 240
- number: '3.1'
  title_en: Unitary and Orthogonal Maps
  title_cn: 酉映射与正交映射
  pdf_page: 263
  book_page: 240
- number: '3.2'
  title_en: Hermitian and Self-Adjoint Maps
  title_cn: 厄米映射与自伴映射
  pdf_page: 263
  book_page: 240
- number: '3.3'
  title_en: Properties of Matrices
  title_cn: 矩阵的性质
  pdf_page: 263
  book_page: 240
- number: '3.4'
  title_en: The Spectral Theorem
  title_cn: 谱定理
  pdf_page: 263
  book_page: 240
- number: '3.5'
  title_en: Projections
  title_cn: 投影
  pdf_page: 263
  book_page: 240
parent: null
parent_article: null
content_status: deep-source-theory-card
translation_quality: curated
source_kind: null
source_sha256: 4aa31dff3ffcf381beeed92bbb5371211615e34731a6e2790376c54a88d63472
source_character_count: null
content_path: en/analysis/concept-linear-operators.md
relations:
- target: branch-analysis
  type: belongs_to
  label: belongs to
  note: Linear Operators and Their Properties belongs to Analysis.
  directed: true
  weight: 0.55
  hidden: true
  layer: curated
- target: concept-spectrum
  type: studies
  label: studies or uses
  note: Linear Operators and Their Properties studies or uses Spectrum.
  directed: true
  weight: 1.0
  hidden: false
  layer: curated
- target: section-article-i-3-some-fundamental-mathematical-definitions-5-3-differentiation-fb9ce5a
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Linear Operators and Their Properties to Differentiation (I.3 §5.3); 1 occurrence(s)
    are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 262
  count: 1
  evidence_en:
  - Similarly, many partial differential operators, such as the gradient [I.3 §5.3] and the laplacian [I.3 §5.4], are linear
    operators when viewed appropriately.
- target: concept-fourier-transform
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Linear Operators and Their Properties to The Fourier Transform (III.27); 1 occurrence(s)
    are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 262
  count: 1
  evidence_en:
  - A good example of a linear operator defined by a kernel is the fourier transform [III.27] F , which takes a function in
    L 2 ( R ) to another such function. It is defined
- target: concept-function-spaces
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Linear Operators and Their Properties to Function Spaces (III.29); 1 occurrence(s)
    are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 262
  count: 1
  evidence_en:
  - be a continuous function from X to X . (ii) If X is a space of functions [III.29] defined on the closed interval [ 0 ,
    1 ] and w is some fixed function, then
- target: concept-hilbert-spaces
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Linear Operators and Their Properties to Hilbert Spaces (III.37); 2 occurrence(s)
    are aggregated.
  directed: true
  weight: 0.48
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 263
  count: 2
  evidence_en:
  - 'bra is particularly important when X is a hilbert space [III.37] H : subalgebras of B(H) have a very rich structure,
    which is discussed in operator algebras [IV.15].'
  - dimensional space H , then the spectral theorem asserts that H has an orthonormal basis [III.37] of eigenvectors of T
    . In other words, there is a basis of H consisting
- target: section-concept-lie-theory-1-lie-groups-cacc2b5
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Linear Operators and Their Properties to Lie Groups (III.48 §1); 1 occurrence(s)
    are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 263
  count: 1
  evidence_en:
  - tary maps form a group. If H is n dimensional, then this group is an important lie group [III.48 §1] called U(n) . If
    H is a real Hilbert space (as opposed to a com-
- target: section-article-i-3-some-fundamental-mathematical-definitions-4-2-linear-maps-and-matrices-10518ab
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Linear Operators and Their Properties to Linear Maps and Matrices (I.3 §4.2); 1
    occurrence(s) are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 262
  count: 1
  evidence_en:
  - 'Some Examples of Linear Operators A linear map [I.3 §4.2] between two vector spaces [I.3 §2.3] V and W is a function
    T : V → W that satisfies'
- target: concept-measures
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Linear Operators and Their Properties to Measures (III.55); 1 occurrence(s) are
    aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 263
  count: 1
  evidence_en:
  - tions that are square-integrable with respect to some measure [III.55], and the map φTφ - 1 is a multiplier on H ′ .
- target: concept-banach-spaces
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Linear Operators and Their Properties to Normed Spaces and Banach Spaces (III.62);
    1 occurrence(s) are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 262
  count: 1
  evidence_en:
  - Let us begin with some examples of linear operators. (i) If X is a banach space [III.62] whose elements are infinite sequences,
    then we can define a “shift” S from X
- target: field-operator-algebras
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Linear Operators and Their Properties to Operator Algebras (IV.15); 1 occurrence(s)
    are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 263
  count: 1
  evidence_en:
  - '[III.37] H : subalgebras of B(H) have a very rich structure, which is discussed in operator algebras [IV.15]. Properties
    of Operators'
- target: section-article-i-3-some-fundamental-mathematical-definitions-5-4-partial-differential-equations-ae45c9a
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Linear Operators and Their Properties to Partial Differential Equations (I.3 §5.4);
    1 occurrence(s) are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 262
  count: 1
  evidence_en:
  - Similarly, many partial differential operators, such as the gradient [I.3 §5.3] and the laplacian [I.3 §5.4], are linear
    operators when viewed appropriately.
- target: section-article-i-3-some-fundamental-mathematical-definitions-2-3-vector-spaces-106b051
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Linear Operators and Their Properties to Vector Spaces (I.3 §2.3); 1 occurrence(s)
    are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 262
  count: 1
  evidence_en:
  - 'A linear map [I.3 §4.2] between two vector spaces [I.3 §2.3] V and W is a function T : V → W that satisfies the condition
    T(λ 1 v 1 + λ 2 v 2 ) = λ 1 Tv 1 + λ 2 Tv 2 . Two'
math_content_version: 0.5.0
source_catalog_id: concept-linear-operators
definition_count: 11
theory_statement_count: 10
formula_count: 27
concept_marker_count: 21
expanded_reference_count: 11
formula_confidence:
  high: 20
  low: 4
  medium: 3
---

# Linear Operators and Their Properties

> 中文：**线性算子及其性质**

## Overview

Linear Operators and Their Properties is presented as a central concept associated with Analysis. The knowledge card records its mathematical role, motivating questions, representative structure, and links to neighboring topics.

## Knowledge-map coordinates

- Type: **Mathematical concept**
- Branch: **Analysis**
- Source location: **III.50**
- Printed page: **239**
- PDF page: **262**

## Guiding questions

- Does a limit exist?
- Can error be controlled?
- What does the spectrum of a function or operator reveal?

## Source article outline

- **1 Some Examples of Linear Operators** (PDF p.262)
- **2 Algebras of Operators** (PDF p.262)
- **3 Properties of Operators Defined on a Hilbert Space** (PDF p.263)
- **3.1 Unitary and Orthogonal Maps** (PDF p.263)
- **3.2 Hermitian and Self-Adjoint Maps** (PDF p.263)
- **3.3 Properties of Matrices** (PDF p.263)
- **3.4 The Spectral Theorem** (PDF p.263)
- **3.5 Projections** (PDF p.263)

## Direct connections

- **belongs to** → **Analysis**: Linear Operators and Their Properties belongs to Analysis.
- **studies or uses** → **Spectrum**: Linear Operators and Their Properties studies or uses Spectrum.
- **book cross-reference** → **Differentiation**: The source explicitly points from Linear Operators and Their Properties to Differentiation (1 aggregated occurrence).
- **book cross-reference** → **Fourier Transform**: The source explicitly points from Linear Operators and Their Properties to Fourier Transform (1 aggregated occurrence).
- **book cross-reference** → **Function Spaces**: The source explicitly points from Linear Operators and Their Properties to Function Spaces (1 aggregated occurrence).
- **book cross-reference** → **Hilbert Spaces**: The source explicitly points from Linear Operators and Their Properties to Hilbert Spaces (2 aggregated occurrences).
- **book cross-reference** → **Lie Groups**: The source explicitly points from Linear Operators and Their Properties to Lie Groups (1 aggregated occurrence).
- **book cross-reference** → **Linear Maps and Matrices**: The source explicitly points from Linear Operators and Their Properties to Linear Maps and Matrices (1 aggregated occurrence).
- **book cross-reference** → **Measures**: The source explicitly points from Linear Operators and Their Properties to Measures (1 aggregated occurrence).
- **book cross-reference** → **Normed Spaces and Banach Spaces**: The source explicitly points from Linear Operators and Their Properties to Normed Spaces and Banach Spaces (1 aggregated occurrence).
- **book cross-reference** → **Operator Algebras**: The source explicitly points from Linear Operators and Their Properties to Operator Algebras (1 aggregated occurrence).
- **book cross-reference** → **Partial Differential Equations**: The source explicitly points from Linear Operators and Their Properties to Partial Differential Equations (1 aggregated occurrence).
- **book cross-reference** → **Vector Spaces**: The source explicitly points from Linear Operators and Their Properties to Vector Spaces (1 aggregated occurrence).

## Provenance and scope

This is an original structural synopsis based on the source hierarchy, page coordinates, and explicit cross-references. It is not a reproduction or paragraph-by-paragraph translation of the book.

<!-- MATH-CONTENT:START -->

# Linear Operators and Their Properties: complete mathematical theory card

> 中文: **线性算子及其性质**

## Source and coverage

- **Source location:** III.50
- **Branch:** analysis
- **Definition statements:** 11
- **Theory statements:** 10
- **Formulae:** 27
- **Concept markers:** 21
- **Explicit references:** 11

## Rigorous definitions and definitional statements

### D1. multipliers

- **Chinese term:** multipliers
- **Evidence:** PDF p.262-264; confidence `medium`

Such maps are called multipliers.

### D2. Definition 2

- **Chinese term:** Definition 2
- **Evidence:** PDF p.262-264; confidence `high`

Roughly speaking, this means that it is a Banach space (the norm of an operator T is defined to be the supremum of ∥ Tx ∥ over all x such that ∥ x ∥ ⩽ 1) in which the elements can be multiplied as well as added.

### D3. product of T 1 and T 2

- **Chinese term:** T 1与T 2的product
- **Evidence:** PDF p.262-264; confidence `high`

The product of T 1 and T 2 is defined to be the composition T 1 T 2, and it is easily seen to satisfy the inequality ∥ T 1 T 2 ∥ ⩽ ∥ T 1 ∥∥ T 2 ∥.

### D4. orthogonal

- **Chinese term:** orthogonal
- **Evidence:** PDF p.262-264; confidence `high`

If H is a real Hilbert space (as opposed to a complex one), then the word “orthogonal” is used instead of “unitary” and the corresponding Lie group is called O(n).

### D5. adjoint

- **Chinese term:** adjoint
- **Evidence:** PDF p.262-264; confidence `high`

This operator is unique, and it is called the adjoint of T.

### D6. adjoint

- **Chinese term:** adjoint
- **Evidence:** PDF p.262-264; confidence `medium`

A second property that T can have is that of equaling its own adjoint, which is the case if and only if ⟨ Tx, y ⟩= ⟨ x, Ty ⟩ for every x and y.

### D7. self-adjoint

- **Chinese term:** self-adjoint
- **Evidence:** PDF p.262-264; confidence `medium`

Such operators are called Hermitian or, when the scalars are real, self-adjoint.

### D8. self-adjoint

- **Chinese term:** self-adjoint
- **Evidence:** PDF p.262-264; confidence `medium`

An n × n matrix A is unitary if AA ∗ is the identity, orthogonal if A is real and AA T is the identity, Hermitian if A = A ∗, and self-adjoint if A = A T (in which case we say that A is symmetric).

### D9. Definition 9

- **Chinese term:** Definition 9
- **Evidence:** PDF p.262-264; confidence `medium`

The operator T has one of these four properties if and only if its matrix A has the corresponding property.

### D10. normal

- **Chinese term:** 正态
- **Evidence:** PDF p.262-264; confidence `high`

An operator with this property is called normal.

### D11. projection

- **Chinese term:** projection
- **Evidence:** PDF p.262-264; confidence `high`

If the algebra is an algebra of operators on a space X, then T is called a projection.


## Formulae and mathematical expressions

Formulae are transcribed from the PDF math fonts, script positions, and layout into Markdown LaTeX. Each item retains its Unicode source transcription, page, and confidence; `low` and `medium` items should be checked against the source page. Formula candidates that are incomplete or contain mixed prose are retained as plain-text source fragments instead of being sent to the math renderer.

### F1. definition · PDF p.262 · `high`

$$
Tf (x) = K(x, y)f(y) dy.
$$

- **Source transcription:** `Tf (x) =K(x, y)f(y) dy.`
- **Context:** operator T is defined to be the supremum of ∥Tx∥over intrinsic property of the map itself.) (1) \sum
- **Transcription note:** clean mathematical typography

### F2. equation-or-identity · PDF p.262 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
(Av)_{i} =
```

- **Source transcription:** `(Av)i =`
- **Context:** \sum Aijvj, j ∞
- **Transcription note:** expression appears truncated

### F3. mathematical-expression · PDF p.262 · `high`

$$
T : V \to W
$$

- **Source transcription:** `T : V →W`
- **Context:** [I.3 §2.3] V and W is a function T : V →W that satisfies
- **Transcription note:** clean mathematical typography

### F4. definition · PDF p.262 · `high`

$$
T(\lambda _{1}v_{1} + \lambda _{2}v_{2}) = \lambda _{1}Tv_{1} + \lambda _{2}Tv_{2}
$$

- **Source transcription:** `T(λ1v1 + λ2v2) = λ1Tv1 + λ2Tv2`
- **Context:** [I.3 §2.3] V and W is a function T : V →W that satisfies nel is the fourier transform [III.27] F, which takes a function in L2(R) to another such function. It is defined phrases that are used almost interchangeably with “lin-
- **Transcription note:** clean mathematical typography

### F5. definition · PDF p.262 · `high`

$$
L^{2}(\mathbb{R})
$$

- **Source transcription:** `L2(R)`
- **Context:** function in L2(R) to another such function. It is defined
- **Transcription note:** clean mathematical typography

### F6. mathematical-expression · PDF p.262 · `high`

$$
f(x)e^{- i \alpha x} dx.
$$

- **Source transcription:** `f(x)e-iαxdx.`
- **Context:** j ∞ (Ff)(α) = -∞
- **Transcription note:** clean mathematical typography

### F7. equation-or-identity · PDF p.262 · `high`

$$
(Ff )(\alpha ) =_{-\infty}
$$

- **Source transcription:** `(Ff)(α) =-∞`
- **Context:** ∞ f(x)e-iαxdx. Algebras of Operators
- **Transcription note:** clean mathematical typography

### F8. equation-or-identity · PDF p.262 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
K(\alpha , x) =
```

- **Source transcription:** `K(α, x) =`
- **Context:** The kernel in this case is the function K(α, x) = e-iαx.
- **Transcription note:** expression appears truncated

### F9. equation-or-identity · PDF p.262 · `high`

$$
(\lambda f + \mu g) = \lambda Df + \mu Dg.
$$

- **Source transcription:** `(λf + μg) = λ Df + μ Dg.`
- **Context:** and we write Df for its derivative, then we can think it tends to be the word of choice when the linear map is between infinite-dimensional spaces, especially when it In order to regard D as an operator, we need to require
- **Transcription note:** clean mathematical typography

### F10. mathematical-expression · PDF p.262 · `high`

$$
(a_{1}, a_{2}, a_{3},... )
$$

- **Source transcription:** `(a1, a2, a3,...)`
- **Context:** to X, which takes the sequence (a1, a2, a3,...) to the
- **Transcription note:** clean mathematical typography

### F11. mathematical-expression · PDF p.262 · `high`

$$
(0, a_{1}, a_{2}, a_{3},... )
$$

- **Source transcription:** `(0, a1, a2, a3,...)`
- **Context:** sequence (0, a1, a2, a3,...). (In other words, it puts a
- **Transcription note:** clean mathematical typography

### F12. mathematical-expression · PDF p.262 · `medium`

$$
[0, 1]
$$

- **Source transcription:** `[0, 1]`
- **Context:** closed interval [0, 1] and w is some fixed function, then
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F13. mathematical-expression · PDF p.262 · `medium`

$$
x \mapsto f(x)w(x)
$$

- **Source transcription:** `x ↦f(x)w(x)`
- **Context:** (which is shorthand for the function x ↦f(x)w(x)) is
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F14. inequality · PDF p.263 · `high`

$$
∥x∥\le
$$

- **Source transcription:** `∥x∥⩽`
- **Context:** all x such that ∥x∥⩽1) in which the elements can be
- **Transcription note:** clean mathematical typography

### F15. inequality · PDF p.263 · `high`

$$
∥T_{1}T_{2}∥\le ∥T_{1}∥∥T_{2}∥
$$

- **Source transcription:** `∥T1T2∥⩽∥T1∥∥T2∥`
- **Context:** to satisfy the inequality ∥T1T2∥⩽∥T1∥∥T2∥. This alge-
- **Transcription note:** clean mathematical typography

### F16. definition · PDF p.263 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
)_{ij} = A_{ji}
```

- **Source transcription:** `)ij = Aji`
- **Context:** ATdefined by (AT)ij = Aji, and the conjugate trans-
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F17. definition · PDF p.263 · `high`

$$
(A^{\ast})_{ij} = A_{ji}. An n \times n
$$

- **Source transcription:** `(A∗)ij = Aji. An n × n`
- **Context:** ties of the matrix A. The transpose of A is the matrix ATdefined by (AT)ij = Aji, and the conjugate transmatrix A is unitary if AA∗is the identity, orthogonal if A is real and AATis the identity, Hermitian if A = A∗,
- **Transcription note:** clean mathematical typography

### F18. equation-or-identity · PDF p.263 · `high`

$$
A = A^{\ast},
$$

- **Source transcription:** `A = A∗,`
- **Context:** A is real and AATis the identity, Hermitian if A = A∗,
- **Transcription note:** clean mathematical typography

### F19. equation-or-identity · PDF p.263 · `high`

$$
∥Tx∥= ∥x∥
$$

- **Source transcription:** `∥Tx∥= ∥x∥`
- **Context:** that ∥Tx∥= ∥x∥for every x, and therefore that T is
- **Transcription note:** clean mathematical typography

### F20. mathematical-expression · PDF p.263 · `high`

$$
\phi T\phi ^{- 1}
$$

- **Source transcription:** `φTφ-1`
- **Context:** measure [III.55], and the map φTφ-1is a multiplier
- **Transcription note:** clean mathematical typography

### F21. equation-or-identity · PDF p.263 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
⟨Tx, y⟩=
```

- **Source transcription:** `⟨Tx, y⟩=`
- **Context:** tor T∗from H to H with the property that ⟨Tx, y⟩=
- **Transcription note:** expression appears truncated

### F22. mathematical-expression · PDF p.263 · `high`

$$
\langle x, T^{\ast} y\rangle
$$

- **Source transcription:** `⟨x, T∗y⟩`
- **Context:** ⟨x, T∗y⟩for every x and y. This operator is unique,
- **Transcription note:** clean mathematical typography

### F23. equation-or-identity · PDF p.263 · `high`

$$
T^{2} = T
$$

- **Source transcription:** `T2= T`
- **Context:** that T2= T. If the algebra is an algebra of operators on
- **Transcription note:** clean mathematical typography

### F24. equation-or-identity · PDF p.263 · `high`

$$
\langle Tx, y\rangle = \langle x, Ty\rangle
$$

- **Source transcription:** `⟨Tx, y⟩= ⟨x, Ty⟩`
- **Context:** which is the case if and only if ⟨Tx, y⟩= ⟨x, Ty⟩for
- **Transcription note:** clean mathematical typography

### F25. equation-or-identity · PDF p.263 · `high`

$$
T(Tx) = T^{2}x = Tx
$$

- **Source transcription:** `T(Tx) = T2x = Tx`
- **Context:** left fixed by T (since T(Tx) = T2x = Tx). A projection
- **Transcription note:** clean mathematical typography

### F26. mathematical-expression · PDF p.263 · `high`

$$
L^{2}[0, 1]
$$

- **Source transcription:** `L2[0, 1]`
- **Context:** space L2[0, 1], where the function one multiplies by is
- **Transcription note:** clean mathematical typography

### F27. mathematical-expression · PDF p.263 · `medium`

$$
x-Tx
$$

- **Source transcription:** `x-Tx`
- **Context:** is orthogonal if Tx is always orthogonal to x-Tx. This
- **Transcription note:** fragment, residual prose, or long multi-line expression


## Theorems, propositions, and theory statements

### T1. Formula / identity · PDF p.262-264 · `medium`

The following formula uses K to define a linear map T : Tf (x) = K(x, y)f(y) d y.

### T2. Formula / identity · PDF p.262-264 · `medium`

(1) Note the formal similarity between this and the formula ∑ A ij v j, (Av) i = j which defines the product of a matrix with a column vector.

### T3. Formula / identity · PDF p.262-264 · `medium`

It is defined by the formula ∞ f(x) e - i αx d x.

### T4. Theory statement · PDF p.262-264 · `medium`

In particular, this implies that ∥ Tx ∥= ∥ x ∥ for every x, and therefore that T is an isometry (that is, a map that preserves distances).

### T5. Formula / identity · PDF p.262-264 · `medium`

An n × n matrix A is unitary if AA ∗ is the identity, orthogonal if A is real and AA T is the identity, Hermitian if A = A ∗, and self-adjoint if A = A T (in which case we say that A is symmetric).

### T6. Theorem · PDF p.262-264 · `high`

3.4 The Spectral Theorem Notice that the adjoint of a unitary operator is the inverse of that operator.

### T7. Theorem · PDF p.262-264 · `high`

Normal operators are important because of the famous spectral theorem.

### T8. Theorem · PDF p.262-264 · `high`

If T is a normal operator on a finitedimensional space H, then the spectral theorem asserts that H has an orthonormal basis [III.37] of eigenvectors of T.

### T9. Theorem · PDF p.262-264 · `high`

This is an extremely useful theorem in linear algebra.

### T10. Theorem · PDF p.262-264 · `high`

In general, if T is a normal operator on a Hilbert space H, then the spectral theorem tells us that there is something like a “basis” for H, with respect to which T is a multiplier.


## Mathematical concept inventory

- **fam- — fam** · PDF p.262
- **ilies — ilies** · PDF p.262
- **multipliers — multipliers** · PDF p.262
- **Banach algebra — Banach 代数** · PDF p.262
- **preserve — preserve** · PDF p.263
- **isometry — isometry** · PDF p.263
- **unitary — unitary** · PDF p.263
- **adjoint — adjoint** · PDF p.263
- **Hermitian — 厄米** · PDF p.263
- **self-adjoint — self-adjoint** · PDF p.263
- **transpose — transpose** · PDF p.263
- **conjugate trans- — conjugate trans** · PDF p.263
- **pose — pose** · PDF p.263
- **orthogonal — orthogonal** · PDF p.263
- **symmetric — symmetric** · PDF p.263
- **inverse — inverse** · PDF p.263
- **normal — 正态** · PDF p.263
- **orthogonal projections — orthogonal 投影** · PDF p.263
- **idempotent — idempotent** · PDF p.263
- **projection — projection** · PDF p.263
- **product of T 1 and T 2 — T 1与T 2的product** · PDF p.262

## Expanded source cross-references

### R1. Hilbert Spaces (III.37)

- **Chinese title:** 希尔伯特空间
- **Graph node:** `concept-hilbert-spaces`
- **Occurrences:** 2
- **Evidence PDF pages:** 263
> bra is particularly important when X is a hilbert space [III.37] H : subalgebras of B(H) have a very rich structure, which is discussed in operator algebras [IV.15].
> dimensional space H, then the spectral theorem asserts that H has an orthonormal basis [III.37] of eigenvectors of T. In other words, there is a basis of H consisting

### R2. Vector Spaces (I.3 §2.3)

- **Chinese title:** Vector Spaces
- **Graph node:** `section-article-i-3-some-fundamental-mathematical-definitions-2-3-vector-spaces-106b051`
- **Occurrences:** 1
- **Evidence PDF pages:** 262
> A linear map [I.3 §4.2] between two vector spaces [I.3 §2.3] V and W is a function T : V → W that satisfies the condition T(λ 1 v 1 + λ 2 v 2) = λ 1 Tv 1 + λ 2 Tv 2. Two

### R3. Linear Maps and Matrices (I.3 §4.2)

- **Chinese title:** Linear Maps and Matrices
- **Graph node:** `section-article-i-3-some-fundamental-mathematical-definitions-4-2-linear-maps-and-matrices-10518ab`
- **Occurrences:** 1
- **Evidence PDF pages:** 262
> Some Examples of Linear Operators A linear map [I.3 §4.2] between two vector spaces [I.3 §2.3] V and W is a function T : V → W that satisfies

### R4. Differentiation (I.3 §5.3)

- **Chinese title:** Differentiation
- **Graph node:** `section-article-i-3-some-fundamental-mathematical-definitions-5-3-differentiation-fb9ce5a`
- **Occurrences:** 1
- **Evidence PDF pages:** 262
> Similarly, many partial differential operators, such as the gradient [I.3 §5.3] and the laplacian [I.3 §5.4], are linear operators when viewed appropriately.

### R5. Partial Differential Equations (I.3 §5.4)

- **Chinese title:** 偏微分方程
- **Graph node:** `section-article-i-3-some-fundamental-mathematical-definitions-5-4-partial-differential-equations-ae45c9a`
- **Occurrences:** 1
- **Evidence PDF pages:** 262
> Similarly, many partial differential operators, such as the gradient [I.3 §5.3] and the laplacian [I.3 §5.4], are linear operators when viewed appropriately.

### R6. The Fourier Transform (III.27)

- **Chinese title:** 傅里叶变换
- **Graph node:** `concept-fourier-transform`
- **Occurrences:** 1
- **Evidence PDF pages:** 262
> A good example of a linear operator defined by a kernel is the fourier transform [III.27] F, which takes a function in L 2 (R) to another such function. It is defined

### R7. Function Spaces (III.29)

- **Chinese title:** 函数空间
- **Graph node:** `concept-function-spaces`
- **Occurrences:** 1
- **Evidence PDF pages:** 262
> be a continuous function from X to X. (ii) If X is a space of functions [III.29] defined on the closed interval [0, 1] and w is some fixed function, then

### R8. Lie Groups (III.48 §1)

- **Chinese title:** Lie Groups
- **Graph node:** `section-concept-lie-theory-1-lie-groups-cacc2b5`
- **Occurrences:** 1
- **Evidence PDF pages:** 263
> tary maps form a group. If H is n dimensional, then this group is an important lie group [III.48 §1] called U(n). If H is a real Hilbert space (as opposed to a com-

### R9. Measures (III.55)

- **Chinese title:** 测度
- **Graph node:** `concept-measures`
- **Occurrences:** 1
- **Evidence PDF pages:** 263
> tions that are square-integrable with respect to some measure [III.55], and the map φTφ - 1 is a multiplier on H ′.

### R10. Normed Spaces and Banach Spaces (III.62)

- **Chinese title:** 赋范空间与巴拿赫空间
- **Graph node:** `concept-banach-spaces`
- **Occurrences:** 1
- **Evidence PDF pages:** 262
> Let us begin with some examples of linear operators. (i) If X is a banach space [III.62] whose elements are infinite sequences, then we can define a “shift” S from X

### R11. Operator Algebras (IV.15)

- **Chinese title:** 算子代数
- **Graph node:** `field-operator-algebras`
- **Occurrences:** 1
- **Evidence PDF pages:** 263
> [III.37] H : subalgebras of B(H) have a very rich structure, which is discussed in operator algebras [IV.15]. Properties of Operators


## Verification boundary

Definition sentences, theory statements, and concept markers come from the PDF text layer; formulae are transcribed from math-font and geometric information. Every item retains a PDF page and confidence flag. Complex matrices, fractions, radicals, scripts, and multiline expressions should still be checked against the source PDF.

<!-- MATH-CONTENT:END -->
