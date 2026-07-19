---
id: section-field-numerical-analysis-4-numerical-linear-algebra-a6db6da
lang: en
name: Numerical Linear Algebra
name_other: 数值线性代数
name_cn: 数值线性代数
name_en: Numerical Linear Algebra
kind: section
kind_label: Source section
branch: computation
branch_name: Computation, Algorithms & Numerics
summary: Within “Numerical Analysis,” this section develops the topic's definitions, questions, examples, and conceptual relationships
  for “Numerical Linear Algebra.” It is indexed as part of Computation, Algorithms & Numerics and connected to the source
  hierarchy and every explicit cross-reference detected in the book.
summary_cn: 本节围绕“数值线性代数”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“数值分析”以及计算、算法与数值知识体系中的位置。
summary_en: Within “Numerical Analysis,” this section develops the topic's definitions, questions, examples, and conceptual
  relationships for “Numerical Linear Algebra.” It is indexed as part of Computation, Algorithms & Numerics and connected
  to the source hierarchy and every explicit cross-reference detected in the book.
intuition: ''
objects:
- Gaussian elimination
- lower-triangular upper triangularization
- QR factorization
- Gram-Schmidt orthogonalization
- pivtriangular
- oting
- orthogonalization
- orthogonal tri angularization
- eigenvalue decomposition
- QR algorithm
- cubically
- Numerical Recipes
- singular value decomposition
- condition number
- Krylov subspace iterations
- quadrature
- Krylov subspace
- Newton-Cotes formulas
- Runge
- phenomenon
- Gauss quadrature
- Clenshaw-Curtis quadrature
- preconditioning
key_ideas: []
questions:
- Is the problem computable?
- How much time and memory does an algorithm require?
- Is the approximation error stable?
section: IV.21 §4
book_page: 606
book_page_end: 609
pdf_page: 629
pdf_page_end: 632
author: Lloyd N. Trefethen
status: null
status_cn: null
status_en: null
level: 3
value: 2.45
color: '#8b5cf6'
keywords:
- 数值线性代数
- Numerical Linear Algebra
- IV.21 §4
- 数值分析
- Numerical Analysis
- Gaussian elimination
- lower-triangular upper triangularization
- QR factorization
- Gram-Schmidt orthogonalization
- pivtriangular
- oting
- orthogonalization
- orthogonal tri angularization
- eigenvalue decomposition
- QR algorithm
- cubically
- Numerical Recipes
- singular value decomposition
- condition number
- Krylov subspace iterations
- quadrature
- Krylov subspace
- Newton-Cotes formulas
- Runge
- phenomenon
- Gauss quadrature
- Clenshaw-Curtis quadrature
- preconditioning
- Adams formulas
- multistep methods
source_synopsis_en: ''
outline: []
parent: field-numerical-analysis
parent_article: field-numerical-analysis
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: 21a3aea90fefd37ccb167e3837836af095d18ec8578afab1c98f5ff881b8c5eb
source_character_count: 12945
content_path: en/computation/section-field-numerical-analysis-4-numerical-linear-algebra-a6db6da.md
relations:
- target: field-numerical-analysis
  type: belongs_to
  label: belongs to
  note: Numerical Linear Algebra is a source-section node nested under Numerical Analysis.
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: concept-hilbert-spaces
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Numerical Linear Algebra to Hilbert Spaces (III.37); 1 occurrence(s) are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 631
  count: 1
  evidence_en:
  - dard route to determining the norm [III.62] ∥ A ∥= σ 1 (here ∥·∥ is the hilbert space [III.37] or “2” norm), the norm
    of the inverse ∥ A - 1 ∥= 1 /σ n in the case where A
- target: concept-banach-spaces
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Numerical Linear Algebra to Normed Spaces and Banach Spaces (III.62); 1 occurrence(s)
    are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 631
  count: 1
  evidence_en:
  - that does not square A . Computing the SVD is the standard route to determining the norm [III.62] ∥ A ∥= σ 1 (here ∥·∥
    is the hilbert space [III.37] or “2” norm), the
- target: section-concept-linear-operators-3-properties-of-operators-defined-on-a-hilbert-spa-0053464
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Numerical Linear Algebra to Properties of Operators Defined on a Hilbert Space (III.50
    §3); 3 occurrence(s) are aggregated.
  directed: true
  weight: 0.56
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 630
  - 631
  count: 3
  evidence_en:
  - 'numerical linear algebra expanded in another direction: the use of algorithms based on orthogonal [III.50 §3] or unitary
    [III.50 §3] matrices, that is, real matrices'
  - the use of algorithms based on orthogonal [III.50 §3] or unitary [III.50 §3] matrices, that is, real matrices with Q -
    1 = Q T or complex ones with Q - 1 = Q ∗ , where
  - the eigenvalue decomposition . In the special case in which A is hermitian [III.50 §3], a complete set of orthonormal
    eigenvectors always exists, giving
math_content_version: 0.5.0
source_catalog_id: section-field-numerical-analysis-4-numerical-linear-algebra-a6db6da
definition_count: 0
theory_statement_count: 6
formula_count: 29
concept_marker_count: 33
expanded_reference_count: 3
formula_confidence:
  high: 29
---

# Numerical Linear Algebra

> 中文：**数值线性代数**

## Overview

Within “Numerical Analysis,” this section develops the topic's definitions, questions, examples, and conceptual relationships for “Numerical Linear Algebra.” It is indexed as part of Computation, Algorithms & Numerics and connected to the source hierarchy and every explicit cross-reference detected in the book.

## Knowledge-map coordinates

- Type: **Source section**
- Branch: **Computation, Algorithms & Numerics**
- Source location: **IV.21 §4**
- Printed page: **606**
- PDF page: **629**
- Author: **Lloyd N. Trefethen**
- Parent article: **Numerical Analysis** / 数值分析

## Guiding questions

- Is the problem computable?
- How much time and memory does an algorithm require?
- Is the approximation error stable?

## Direct connections

- **belongs to** → **Numerical Analysis**: Numerical Linear Algebra is a source-section node nested under Numerical Analysis.
- **book cross-reference** → **Hilbert Spaces**: The source explicitly points from Numerical Linear Algebra to Hilbert Spaces (1 aggregated occurrence).
- **book cross-reference** → **Normed Spaces and Banach Spaces**: The source explicitly points from Numerical Linear Algebra to Normed Spaces and Banach Spaces (1 aggregated occurrence).
- **book cross-reference** → **Properties of Operators Defined on a Hilbert Space**: The source explicitly points from Numerical Linear Algebra to Properties of Operators Defined on a Hilbert Space (3 aggregated occurrences).

## Provenance and scope

This is an original structural synopsis based on the source hierarchy, page coordinates, and explicit cross-references. It is not a reproduction or paragraph-by-paragraph translation of the book.

<!-- MATH-CONTENT:START -->

# Numerical Linear Algebra: complete mathematical theory card

> 中文: **Numerical Linear Algebra**

## Source and coverage

- **Source location:** IV.21 §4
- **Branch:** computation
- **Definition statements:** 0
- **Theory statements:** 6
- **Formulae:** 29
- **Concept markers:** 33
- **Explicit references:** 3

## Rigorous definitions and definitional statements

No explicit definition sentence was detected in this source interval; use the theory statements and formulae below.

## Formulae and mathematical expressions

Formulae are transcribed from the PDF math fonts, script positions, and layout into Markdown LaTeX. Each item retains its Unicode source transcription, page, and confidence; `low` and `medium` items should be checked against the source page. Formula candidates that are incomplete or contain mixed prose are retained as plain-text source fragments instead of being sent to the math renderer.

### F1. matrix · PDF p.629 · `high`

$$
Ax = b
$$

- **Source transcription:** `Ax = b`
- **Context:** Ax = b, where A is an n×n matrix and x and b are col-
- **Transcription note:** clean mathematical typography

### F2. inequality · PDF p.630 · `high`

$$
|ℓ_{ij} | \le
$$

- **Source transcription:** `|ℓij| ⩽`
- **Context:** then L has the additional property |ℓij| ⩽1 for all i
- **Transcription note:** clean mathematical typography

### F3. equation-or-identity · PDF p.630 · `high`

$$
m_{21} = -\alpha
$$

- **Source transcription:** `m21 = -α`
- **Context:** with the additional nonzero entry m21 = -α. Further
- **Transcription note:** clean mathematical typography

### F4. matrix · PDF p.630 · `high`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
MA = U with M = M_{k} \cdot \cdot \cdot M_{2}M_{1}
```

- **Source transcription:** `MA = U with M = Mk · · · M2M1`
- **Context:** If k steps convert A to an upper-triangular matrix U, ces, Gaussian elimination is still unstable, even with ancy represents an embarrassing gap at the heart of A = LU.
- **Transcription note:** clean mathematical typography

### F5. matrix · PDF p.630 · `high`

$$
L = M^{- 1},
$$

- **Source transcription:** `L = M-1,`
- **Context:** If k steps convert A to an upper-triangular matrix U, ces, Gaussian elimination is still unstable, even with ancy represents an embarrassing gap at the heart of A = LU.
- **Transcription note:** clean mathematical typography

### F6. equation-or-identity · PDF p.630 · `high`

$$
A = LU.
$$

- **Source transcription:** `A = LU.`
- **Context:** setting L = M-1, ancy represents an embarrassing gap at the heart of numerical analysis. Experiments suggest that the fraction of matrices (for example, among random matri-
- **Transcription note:** clean mathematical typography

### F7. mathematical-expression · PDF p.630 · `high`

$$
\rho n^{1 / 2}
$$

- **Source transcription:** `ρn1/2`
- **Context:** by a factor greater than ρn1/2is in a certain sense expo-
- **Transcription note:** clean mathematical typography

### F8. equation-or-identity · PDF p.630 · `high`

$$
Q^{- 1} = Q
$$

- **Source transcription:** `Q-1= Q`
- **Context:** with Q-1= QTor complex ones with Q-1= Q∗, where
- **Transcription note:** clean mathematical typography

### F9. equation-or-identity · PDF p.630 · `high`

$$
Q^{- 1} = Q^{\ast}
$$

- **Source transcription:** `Q-1= Q∗`
- **Context:** with Q-1= QTor complex ones with Q-1= Q∗, where
- **Transcription note:** clean mathematical typography

### F10. matrix · PDF p.630 · `high`

$$
A = QR,
$$

- **Source transcription:** `A = QR,`
- **Context:** via orthogonal operations: one aims at R and gets Q and P is a permutation matrix, i.e., the identity matrix
- **Transcription note:** clean mathematical typography

### F11. matrix · PDF p.630 · `high`

$$
PA = LU,
$$

- **Source transcription:** `PA = LU,`
- **Context:** elimination with pivoting is this approach, by applying a succession of elementary matrix operations each of which reflects Rmacross a hyperplane, one reduces A to upper-triangular form
- **Transcription note:** clean mathematical typography

### F12. matrix · PDF p.631 · `high`

$$
AX = XD,
$$

- **Source transcription:** `AX = XD,`
- **Context:** matrix D whose diagonal entries are the corresponding eigenvalues, we obtain and hence, since X is nonsingular, A = XDX-1,
- **Transcription note:** clean mathematical typography

### F13. equation-or-identity · PDF p.631 · `high`

$$
A = XDX^{- 1},
$$

- **Source transcription:** `A = XDX-1,`
- **Context:** AX = XD, and hence, since X is nonsingular, the eigenvalue decomposition. In the special case in which A is hermitian [III.50 §3], a complete set of
- **Transcription note:** clean mathematical typography

### F14. inequality · PDF p.631 · `high`

$$
m \ge n
$$

- **Source transcription:** `m ⩾n`
- **Context:** made famous by Golub and other numerical analysts beginning in around 1965. If A is an m × n matrix with where U is m×n with orthonormal columns, V is n×n and unitary, and Σ is diagonal with diagonal entries
- **Transcription note:** clean mathematical typography

### F15. matrix · PDF p.631 · `high`

$$
A = U\Sigma V^{\ast},
$$

- **Source transcription:** `A = UΣV∗,`
- **Context:** made famous by Golub and other numerical analysts beginning in around 1965. If A is an m × n matrix with where U is m×n with orthonormal columns, V is n×n and unitary, and Σ is diagonal with diagonal entries
- **Transcription note:** clean mathematical typography

### F16. equation-or-identity · PDF p.631 · `high`

$$
A = QDQ^{\ast},
$$

- **Source transcription:** `A = QDQ∗,`
- **Context:** which A is hermitian [III.50 §3], a complete set of orthonormal eigenvectors always exists, giving where Q is unitary. The standard algorithm for computing these factorizations was developed in the early
- **Transcription note:** clean mathematical typography

### F17. inequality · PDF p.631 · `high`

$$
\sigma _{1} \ge \sigma _{2} \ge \cdot \cdot \cdot \ge \sigma _{n} \ge
$$

- **Source transcription:** `σ1 ⩾σ2 ⩾· · · ⩾σn ⩾`
- **Context:** σ1 ⩾σ2 ⩾· · · ⩾σn ⩾0. One could compute the
- **Transcription note:** clean mathematical typography

### F18. equation-or-identity · PDF p.631 · `high`

$$
∥A∥= \sigma _{1}
$$

- **Source transcription:** `∥A∥= σ1`
- **Context:** dard route to determining the norm [III.62] ∥A∥= σ1
- **Transcription note:** clean mathematical typography

### F19. equation-or-identity · PDF p.631 · `high`

$$
∥A^{- 1} ∥= 1/\sigma _{n}
$$

- **Source transcription:** `∥A-1∥= 1/σn`
- **Context:** norm of the inverse ∥A-1∥= 1/σn in the case where A
- **Transcription note:** clean mathematical typography

### F20. equation-or-identity · PDF p.631 · `high`

$$
\kappa (A) = ∥A∥∥A^{- 1} ∥= \sigma _{1}/\sigma _{n}.
$$

- **Source transcription:** `κ(A) = ∥A∥∥A-1∥= σ1/σn.`
- **Context:** is square and nonsingular, or their product, known as the condition number, It is also a step in an extraordinary variety of further computational problems including rank-deficient
- **Transcription note:** clean mathematical typography

### F21. mathematical-expression · PDF p.632 · `high`

$$
x \in \mathbb{R}^{n}
$$

- **Source transcription:** `x ∈Rn`
- **Context:** x ∈Rnthat satisfies a certain variational property such
- **Transcription note:** clean mathematical typography

### F22. matrix · PDF p.632 · `high`

$$
x_{2}^{T}Ax -x^{T}b
$$

- **Source transcription:** `2xTAx -xTb`
- **Context:** 1990. Is there a “fast matrix inverse” in store for us? as minimizing1 symmetric positive definite) or being a stationary point of (xTAx)/(xTx) (for solving Ax = λx if A is symmet-
- **Transcription note:** clean mathematical typography

### F23. matrix · PDF p.632 · `high`

$$
Ax = b \text{if} A
$$

- **Source transcription:** `Ax = b if A`
- **Context:** 1990. Is there a “fast matrix inverse” in store for us? as minimizing1 symmetric positive definite) or being a stationary point of (xTAx)/(xTx) (for solving Ax = λx if A is symmet-
- **Transcription note:** clean mathematical typography

### F24. mathematical-expression · PDF p.632 · `high`

$$
(x^{T}Ax)/(x^{T}x)
$$

- **Source transcription:** `(xTAx)/(xTx)`
- **Context:** 2xTAx -xTb (for solving Ax = b if A is symmetric positive definite) or being a stationary point Long before much attention was paid to linear algeric). Now if Kk is a k-dimensional subspace of Rnwith
- **Transcription note:** clean mathematical typography

### F25. equation-or-identity · PDF p.632 · `high`

$$
Ax = \lambda x \text{if} A
$$

- **Source transcription:** `Ax = λx if A`
- **Context:** 2xTAx -xTb (for solving Ax = b if A is symmetric positive definite) or being a stationary point Long before much attention was paid to linear algeric). Now if Kk is a k-dimensional subspace of Rnwith
- **Transcription note:** clean mathematical typography

### F26. equation-or-identity · PDF p.632 · `high`

$$
K_{k}(A, q) = span(q, Aq,..., A^{k - 1} q)
$$

- **Source transcription:** `Kk(A, q) = span(q, Aq,..., Ak-1q)`
- **Context:** The magical choice of Kk is a Krylov subspace newton [VI.14], and even to archimedes [VI.3]. The classic quadrature formulas are derived from the idea of interpolating data at n + 1 points by a polynomial
- **Transcription note:** clean mathematical typography

### F27. inequality · PDF p.632 · `high`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
\le j \le n
```

- **Source transcription:** `⩽j ⩽n`
- **Context:** polation points become cos(jπ/n), 0 ⩽j ⩽n. This
- **Transcription note:** clean mathematical typography

### F28. matrix · PDF p.632 · `high`

$$
MAx = Mb
$$

- **Source transcription:** `MAx = Mb`
- **Context:** as Around 1850 another problem of analysis began to get attention: the solution of ODEs. The Adams formufor some nonsingular matrix M. If M is well chosen,
- **Transcription note:** clean mathematical typography

### F29. mathematical-expression · PDF p.632 · `high`

$$
O(n^{\alpha})
$$

- **Source transcription:** `O(nα)`
- **Context:** A be inverted in O(nα) operations for every α > 2?
- **Transcription note:** clean mathematical typography


## Theorems, propositions, and theory statements

### T1. Formula / identity · PDF p.629-632 · `medium`

This operation can be interpreted as the multiplication of A on the left by the lower-triangular matrix M 1 consisting of the identity with the additional nonzero entry m 21 = - α.

### T2. Formula / identity · PDF p.629-632 · `medium`

The matrix factorization corresponding to Gaussian elimination with pivoting is PA = LU, where U is upper-triangular, L is unit lower-triangular, and P is a permutation matrix, i.e., the identity matrix with permuted rows.

### T3. Theorem · PDF p.629-632 · `high`

Experiments suggest that the fraction of matrices (for example, among random matrices with independent normally distributed entries) for which Gaussian elimination amplifies rounding errors by a factor greater than ρn 1 / 2 is in a certain sense exponentially small as a function of ρ as ρ →∞, where n is the dimension, but a theorem to this effect has never been proved.

### T4. Formula / identity · PDF p.629-632 · `medium`

One can interpret this formula as a matrix expression of the familiar idea of Gram-Schmidt orthogonalization, in which the columns q 1, q 2,... of Q are determined one after another.

### T5. Formula / identity · PDF p.629-632 · `medium`

Because polynomials of degree 5 or more cannot be solved by a formula, we know that eigenvalues cannot generally be computed in closed form.

### T6. Theory statement · PDF p.629-632 · `medium`

The QR algorithm is therefore necessarily an iterative one, involving a sequence of QR factorizations that is in principle infinite.


## Mathematical concept inventory

- **Gaussian elimi- — Gaussian elimi** · PDF p.629
- **nation — nation** · PDF p.629
- **lower-triangular upper- — lower-triangular upper** · PDF p.630
- **triangularization — triangularization** · PDF p.630
- **QR factorization — QR 因子分解** · PDF p.630
- **Gram-Schmidt orthog- — Gram-Schmidt orthog** · PDF p.630
- **onalization — onalization** · PDF p.630
- **piv- — piv** · PDF p.630
- **triangular — triangular** · PDF p.630
- **oting — oting** · PDF p.630
- **orthogonalization — orthogonalization** · PDF p.630
- **orthogonal tri- — orthogonal tri** · PDF p.630
- **angularization — angularization** · PDF p.630
- **eigenvalue decomposition — eigenvalue 分解** · PDF p.631
- **QR algorithm — QR 算法** · PDF p.631
- **cubically — cubically** · PDF p.631
- **Numerical Recipes — 数值 Recipes** · PDF p.631
- **singular value decomposition — singular 值分解** · PDF p.631
- **condition number — condition 数** · PDF p.631
- **Krylov subspace iterations — Krylov subspace iterations** · PDF p.631
- **quadrature — quadrature** · PDF p.632
- **Krylov subspace — Krylov subspace** · PDF p.632
- **Newton- — Newton** · PDF p.632
- **Cotes formulas — Cotes 公式** · PDF p.632
- **Runge — Runge** · PDF p.632
- **phenomenon — phenomenon** · PDF p.632
- **Gauss quadrature — Gauss quadrature** · PDF p.632
- **Clenshaw-Curtis quadrature — Clenshaw-Curtis quadrature** · PDF p.632
- **precon- — precon** · PDF p.632
- **ditioning — ditioning** · PDF p.632
- **Adams formu- — Adams formu** · PDF p.632
- **las — las** · PDF p.632
- **multistep methods — multistep 方法** · PDF p.632

## Expanded source cross-references

### R1. Properties of Operators Defined on a Hilbert Space (III.50 §3)

- **Chinese title:** Properties of Operators Defined on a Hilbert Space
- **Graph node:** `section-concept-linear-operators-3-properties-of-operators-defined-on-a-hilbert-spa-0053464`
- **Occurrences:** 3
- **Evidence PDF pages:** 630, 631
> numerical linear algebra expanded in another direction: the use of algorithms based on orthogonal [III.50 §3] or unitary [III.50 §3] matrices, that is, real matrices
> the use of algorithms based on orthogonal [III.50 §3] or unitary [III.50 §3] matrices, that is, real matrices with Q - 1 = Q T or complex ones with Q - 1 = Q ∗, where
> the eigenvalue decomposition. In the special case in which A is hermitian [III.50 §3], a complete set of orthonormal eigenvectors always exists, giving

### R2. Hilbert Spaces (III.37)

- **Chinese title:** 希尔伯特空间
- **Graph node:** `concept-hilbert-spaces`
- **Occurrences:** 1
- **Evidence PDF pages:** 631
> dard route to determining the norm [III.62] ∥ A ∥= σ 1 (here ∥·∥ is the hilbert space [III.37] or “2” norm), the norm of the inverse ∥ A - 1 ∥= 1 /σ n in the case where A

### R3. Normed Spaces and Banach Spaces (III.62)

- **Chinese title:** 赋范空间与巴拿赫空间
- **Graph node:** `concept-banach-spaces`
- **Occurrences:** 1
- **Evidence PDF pages:** 631
> that does not square A. Computing the SVD is the standard route to determining the norm [III.62] ∥ A ∥= σ 1 (here ∥·∥ is the hilbert space [III.37] or “2” norm), the


## Verification boundary

Definition sentences, theory statements, and concept markers come from the PDF text layer; formulae are transcribed from math-font and geometric information. Every item retains a PDF page and confidence flag. Complex matrices, fractions, radicals, scripts, and multiline expressions should still be checked against the source PDF.

<!-- MATH-CONTENT:END -->
