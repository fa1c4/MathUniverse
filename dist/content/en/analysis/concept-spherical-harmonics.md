---
id: concept-spherical-harmonics
lang: en
name: Spherical Harmonics
name_other: 球谐函数
name_cn: 球谐函数
name_en: Spherical Harmonics
kind: concept
kind_label: Mathematical concept
branch: analysis
branch_name: Analysis
summary: Spherical Harmonics is presented as a central concept associated with Analysis. The knowledge card records its mathematical
  role, motivating questions, representative structure, and links to neighboring topics.
summary_cn: 球面上拉普拉斯算子的特征函数，用于角向频率分解。
summary_en: Spherical Harmonics is presented as a central concept associated with Analysis. The knowledge card records its
  mathematical role, motivating questions, representative structure, and links to neighboring topics.
intuition: ''
objects:
- harmonic
- homogeneous
- spherical harmonic
- order
- dimension
- Haar measure
- Laplace-Beltrami
- operator
- Beltrami
- spherical Radon transform
- Kähler manifolds
- linear
- symplectic space
- signed area
- Funk-Hecke formula
- F( e i θ
key_ideas: []
questions:
- Does a limit exist?
- Can error be controlled?
- What does the spectrum of a function or operator reveal?
section: III.87
book_page: 295
book_page_end: 297
pdf_page: 318
pdf_page_end: 320
author: null
status: null
status_cn: null
status_en: null
level: 2
value: 3.2
color: '#fb7185'
keywords:
- 球谐函数
- Spherical Harmonics
- III.87
- 分析
- Analysis
- harmonic
- homogeneous
- spherical harmonic
- order
- dimension
- Haar measure
- Laplace-Beltrami
- operator
- Beltrami
- spherical Radon transform
- Kähler manifolds
- linear
- symplectic space
- signed area
- Funk-Hecke formula
- F( e i θ
source_synopsis_en: Spherical Harmonics is presented as a central concept associated with Analysis. The knowledge card records
  its mathematical role, motivating questions, representative structure, and links to neighboring topics.
outline: []
parent: null
parent_article: null
content_status: deep-source-theory-card
translation_quality: curated
source_kind: null
source_sha256: e03ebd7a3e79d4c9fbe75da60dcc04a5c92ba8e0150b07de08353462e68a2b84
source_character_count: null
content_path: en/analysis/concept-spherical-harmonics.md
relations:
- target: branch-analysis
  type: belongs_to
  label: belongs to
  note: Spherical Harmonics belongs to Analysis.
  directed: true
  weight: 0.55
  hidden: true
  layer: curated
- target: concept-spectrum
  type: eigenfunctions
  label: has eigenfunctions
  note: Spherical Harmonics has eigenfunctions Spectrum.
  directed: true
  weight: 1.0
  hidden: false
  layer: curated
- target: section-article-i-3-some-fundamental-mathematical-definitions-4-3-eigenvalues-and-eigenvectors-49008f3
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Spherical Harmonics to Eigenvalues and Eigenvectors (I.3 §4.3); 1 occurrence(s)
    are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 319
  count: 1
  evidence_en:
  - operator . It turns out that the spherical harmonics are the eigenvectors [I.3 §4.3] of the Beltrami operator. More precisely,
    a spherical harmonic of dimen-
- target: concept-fourier-transform
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Spherical Harmonics to The Fourier Transform (III.27); 1 occurrence(s) are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 318
  count: 1
  evidence_en:
  - Spherical Harmonics The starting point for fourier analysis [III.27] is the observation that a wide class of periodic
    functions
- target: concept-hilbert-spaces
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Spherical Harmonics to Hilbert Spaces (III.37); 1 occurrence(s) are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 319
  count: 1
  evidence_en:
  - From these three properties it is easy to deduce that L 2 (S, μ) has an orthonormal basis [III.37] consisting of spherical
    harmonics.
- target: section-article-i-3-some-fundamental-mathematical-definitions-5-4-partial-differential-equations-ae45c9a
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Spherical Harmonics to Partial Differential Equations (I.3 §5.4); 1 occurrence(s)
    are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 319
  count: 1
  evidence_en:
  - p(x, y) is one that satisfies the laplace equation [I.3 §5.4] Δ p = 0, where Δ p stands for ∂x 2 + ∂ 2 p
- target: section-concept-linear-operators-3-properties-of-operators-defined-on-a-hilbert-spa-0053464
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Spherical Harmonics to Properties of Operators Defined on a Hilbert Space (III.50
    §3); 1 occurrence(s) are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 320
  count: 1
  evidence_en:
  - erties of spherical harmonics. (See linear operators and their properties [III.50 §3] for an amplification of this remark.)
- target: concept-division-algebras
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Spherical Harmonics to Quaternions, Octonions, and Normed Division Algebras (III.76);
    1 occurrence(s) are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 319
  count: 1
  evidence_en:
  - see quaternions, octonions, and normed division algebras [III.76]), so we cannot talk about characters. This makes it
    less obvious what the “nice” functions
- target: section-article-i-3-some-fundamental-mathematical-definitions-6-10-riemannian-metrics-47fe301
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Spherical Harmonics to Riemannian Metrics (I.3 §6.10); 1 occurrence(s) are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 319
  count: 1
  evidence_en:
  - defined on R n , can be generalized to functions defined on any riemannian manifold [I.3 §6.10] M . The generalization,
    denoted Δ M , is called the Laplace-Beltrami
- target: concept-special-functions
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Spherical Harmonics to Special Functions (III.85); 1 occurrence(s) are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 320
  count: 1
  evidence_en:
  - Spherical harmonics give a way of linking chebyshev and legendre polynomials [III.85], and showing that both of them are
    natural concepts. The Cheby-
- target: concept-trigonometric-functions
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Spherical Harmonics to Trigonometric Functions (III.92); 1 occurrence(s) are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 318
  count: 1
  evidence_en:
  - linear combinations of the trigonometric functions [III.92] sin nθ and cos nθ , or, equivalently, as sums of ∞
math_content_version: 0.5.0
source_catalog_id: concept-spherical-harmonics
definition_count: 6
theory_statement_count: 1
formula_count: 44
concept_marker_count: 16
expanded_reference_count: 9
formula_confidence:
  high: 35
  low: 8
  medium: 1
---

# Spherical Harmonics

> 中文：**球谐函数**

## Overview

Spherical Harmonics is presented as a central concept associated with Analysis. The knowledge card records its mathematical role, motivating questions, representative structure, and links to neighboring topics.

## Knowledge-map coordinates

- Type: **Mathematical concept**
- Branch: **Analysis**
- Source location: **III.87**
- Printed page: **295**
- PDF page: **318**

## Guiding questions

- Does a limit exist?
- Can error be controlled?
- What does the spectrum of a function or operator reveal?

## Direct connections

- **belongs to** → **Analysis**: Spherical Harmonics belongs to Analysis.
- **has eigenfunctions** → **Spectrum**: Spherical Harmonics has eigenfunctions Spectrum.
- **book cross-reference** → **Eigenvalues and Eigenvectors**: The source explicitly points from Spherical Harmonics to Eigenvalues and Eigenvectors (1 aggregated occurrence).
- **book cross-reference** → **Fourier Transform**: The source explicitly points from Spherical Harmonics to Fourier Transform (1 aggregated occurrence).
- **book cross-reference** → **Hilbert Spaces**: The source explicitly points from Spherical Harmonics to Hilbert Spaces (1 aggregated occurrence).
- **book cross-reference** → **Partial Differential Equations**: The source explicitly points from Spherical Harmonics to Partial Differential Equations (1 aggregated occurrence).
- **book cross-reference** → **Properties of Operators Defined on a Hilbert Space**: The source explicitly points from Spherical Harmonics to Properties of Operators Defined on a Hilbert Space (1 aggregated occurrence).
- **book cross-reference** → **Quaternions, Octonions, and Normed Division Algebras**: The source explicitly points from Spherical Harmonics to Quaternions, Octonions, and Normed Division Algebras (1 aggregated occurrence).
- **book cross-reference** → **Riemannian Metrics**: The source explicitly points from Spherical Harmonics to Riemannian Metrics (1 aggregated occurrence).
- **book cross-reference** → **Special Functions**: The source explicitly points from Spherical Harmonics to Special Functions (1 aggregated occurrence).
- **book cross-reference** → **Trigonometric Functions**: The source explicitly points from Spherical Harmonics to Trigonometric Functions (1 aggregated occurrence).

## Provenance and scope

This is an original structural synopsis based on the source hierarchy, page coordinates, and explicit cross-references. It is not a reproduction or paragraph-by-paragraph translation of the book.

<!-- MATH-CONTENT:START -->

# Spherical Harmonics: complete mathematical theory card

> 中文: **球谐函数**

## Source and coverage

- **Source location:** III.87
- **Branch:** analysis
- **Definition statements:** 6
- **Theory statements:** 1
- **Formulae:** 44
- **Concept markers:** 16
- **Explicit references:** 9

## Rigorous definitions and definitional statements

### D1. F(e i θ

- **Chinese term:** F(e i θ
- **Evidence:** PDF p.318-320; confidence `medium`

A typical point on the circle has the form e i θ, and we define F(e i θ) to be f(θ).

### D2. Definition 2

- **Chinese term:** Definition 2
- **Evidence:** PDF p.318-320; confidence `high`

The answer is that they are the characters of T, which means that they are the only nonzero continuous complex-valued functions defined on T that satisfy the relation φ(zw) = φ(z)φ(w) for every z and w in T.

### D3. Definition 3

- **Chinese term:** Definition 3
- **Evidence:** PDF p.318-320; confidence `medium`

Basically, this means that if f is an integrable function from S to R, then S f(x) d μ is its average.

### D4. Laplace-Beltrami

- **Chinese term:** Laplace-Beltrami
- **Evidence:** PDF p.318-320; confidence `high`

The generalization, denoted Δ M, is called the Laplace-Beltrami operator for M, and its behavior gives one a great deal of information about the geometry of M.

### D5. Laplace-Beltrami

- **Chinese term:** Laplace-Beltrami
- **Evidence:** PDF p.318-320; confidence `high`

In particular, the Laplace-Beltrami operator can be defined for the sphere S d - 1, where it is called simply the Beltrami operator.

### D6. spherical Radon transform

- **Chinese term:** spherical Radon transform
- **Evidence:** PDF p.318-320; confidence `high`

A good example is the spherical Radon transform, which is defined as follows.


## Formulae and mathematical expressions

Formulae are transcribed from the PDF math fonts, script positions, and layout into Markdown LaTeX. Each item retains its Unicode source transcription, page, and confidence; `low` and `medium` items should be checked against the source page. Formula candidates that are incomplete or contain mixed prose are retained as plain-text source fragments instead of being sent to the math renderer.

### F1. equation-or-identity · PDF p.318 · `high`

$$
\frac{\infty}{n}_{=-\infty} a_{n}e^{i n\theta}.
$$

- **Source transcription:** `∞n=-∞aneinθ.`
- **Context:** λ dP, a kind of integral with respect to a Spherical Harmonics ∞ n=-∞aneinθ and we write z for eiθ,
- **Transcription note:** clean mathematical typography

### F2. equation-or-identity · PDF p.318 · `high`

$$
\frac{\infty}{n}_{=-\infty} a_{n}e^{i n\theta}
$$

- **Source transcription:** `∞n=-∞aneinθ`
- **Context:** ∞ n=-∞aneinθ. 1+ · · · + x2 d= 1)? Is
- **Transcription note:** clean mathematical typography

### F3. integral · PDF p.318 · `high`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
\int\frac{\infty}{n}_{=-\infty} a_{n}z_{n} z for e^{i \theta} ,
```

- **Source transcription:** `∞n=-∞anzn z for eiθ,`
- **Context:** ∞ n=-∞aneinθ. 1+ · · · + x2 d= 1)? Is
- **Transcription note:** clean mathematical typography

### F4. equation-or-identity · PDF p.318 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
+ \cdot \cdot \cdot +_{1} x\frac{2}{d}=
```

- **Source transcription:** `1+ · · · + xd2=`
- **Context:** ∞ n=-∞anzn. Therefore, if we consider
- **Transcription note:** expression appears truncated

### F5. mathematical-expression · PDF p.319 · `medium`

$$
p(x, y, z)
$$

- **Source transcription:** `p(x, y, z)`
- **Context:** very easily to higher dimensions. For example, in three dimensions a harmonic polynomial is a polynomial ∂2p ∂y2 + ∂2p
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F6. equation-or-identity · PDF p.319 · `high`

$$
S^{1} = T
$$

- **Source transcription:** `S1= T`
- **Context:** ference between the sphere S2and the circle S1= T. We
- **Transcription note:** clean mathematical typography

### F7. mathematical-expression · PDF p.319 · `high`

$$
\partial ^{2}p \partial y_{2} + \partial ^{2}p
$$

- **Source transcription:** `∂2p∂y2 + ∂2p`
- **Context:** p(x, y, z) such that ∂x2 + ∂2p ∂z2 = 0. A spherical harmonic of order n and dimension d is the
- **Transcription note:** clean mathematical typography

### F8. mathematical-expression · PDF p.319 · `high`

$$
\partial x_{2} + \partial ^{2}p
$$

- **Source transcription:** `∂x2 + ∂2p`
- **Context:** very easily to higher dimensions. For example, in three dimensions a harmonic polynomial is a polynomial ∂2p ∂y2 + ∂2p
- **Transcription note:** clean mathematical typography

### F9. equation-or-identity · PDF p.319 · `high`

$$
\partial z_{2} = 0.
$$

- **Source transcription:** `∂z2 = 0.`
- **Context:** ∂2p ∂y2 + ∂2p A spherical harmonic of order n and dimension d is the restriction to the sphere Sd-1of a harmonic polynomial
- **Transcription note:** clean mathematical typography

### F10. mathematical-expression · PDF p.319 · `high`

$$
S^{d - 1}
$$

- **Source transcription:** `Sd-1`
- **Context:** restriction to the sphere Sd-1of a harmonic polynomial
- **Transcription note:** clean mathematical typography

### F11. equation-or-identity · PDF p.319 · `high`

$$
S = S^{d - 1}.
$$

- **Source transcription:** `S = Sd-1.`
- **Context:** to denote Haar measure on the unit sphere S = Sd-1.
- **Transcription note:** clean mathematical typography

### F12. mathematical-expression · PDF p.319 · `high`

$$
f(x)_{S} d\mu
$$

- **Source transcription:** `Sf(x) dμ`
- **Context:** Basically, this means that if f is an integrable function from S to R, then (i) Orthogonality. If p and q are spherical harmonics of dimension d, and if they have different degrees,
- **Transcription note:** clean mathematical typography

### F13. equation-or-identity · PDF p.319 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
x^{2} + y^{2} =
```

- **Source transcription:** `x2+ y2=`
- **Context:** point in S1as (x, y) with x2+ y2= 1, or equiva-
- **Transcription note:** expression appears truncated

### F14. equation-or-identity · PDF p.319 · `high`

$$
p(x)q(x)_{S} d\mu = 0.
$$

- **Source transcription:** `Sp(x)q(x) dμ = 0.`
- **Context:** of dimension d, and if they have different degrees, then →R that (ii) Completeness. Every function f
- **Transcription note:** clean mathematical typography

### F15. mathematical-expression · PDF p.319 · `high`

$$
|_{S}f(x)|^{2}\to d\mu \mathbb{R} that
$$

- **Source transcription:** `S|f(x)|2→ dμR that`
- **Context:** then Sp(x)q(x) dμ = 0. belongs to L2(S, μ) (meaning that ∞
- **Transcription note:** clean mathematical typography

### F16. mathematical-expression · PDF p.319 · `high`

$$
L^{2}(S, \mu )
$$

- **Source transcription:** `L2(S, μ)`
- **Context:** : S S|f(x)|2 dμ exists ∞ n=0Hn (with
- **Transcription note:** clean mathematical typography

### F17. equation-or-identity · PDF p.319 · `high`

$$
\frac{\infty}{n}_{= 0} H_{n}
$$

- **Source transcription:** `∞n=0Hn`
- **Context:** S|f(x)|2 dμ exists belongs to L2(S, μ) (meaning that harmonic of order n. (iii) Finite-dimensionality of decomposition. For each
- **Transcription note:** clean mathematical typography

### F18. equation-or-identity · PDF p.319 · `high`

$$
\theta ^{2} = x^{2} -y^{2},
$$

- **Source transcription:** `2θ = x2-y2,`
- **Context:** and y, respectively, cos 2θ = cos2θ -sin2θ = x2-y2,
- **Transcription note:** clean mathematical typography

### F19. mathematical-expression · PDF p.319 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
L^{2}(S, \mu )), where H_{n}
```

- **Source transcription:** `L2(S, μ)), where Hn`
- **Context:** S|f(x)|2 dμ exists belongs to L2(S, μ) (meaning that harmonic of order n. (iii) Finite-dimensionality of decomposition. For each
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F20. equation-or-identity · PDF p.319 · `high`

$$
x^{2} -y^{2} = 2x^{2} -1 = 1 -2y^{2},
$$

- **Source transcription:** `x2-y2= 2x2-1 = 1 -2y2,`
- **Context:** and so on. (Note that x2-y2= 2x2-1 = 1 -2y2,
- **Transcription note:** clean mathematical typography

### F21. mathematical-expression · PDF p.319 · `high`

$$
\partial ^{2}p \partial y_{2}.
$$

- **Source transcription:** `∂2p∂y2.`
- **Context:** [I.3 §5.4] Δp = 0, where Δp stands for ∂x2 + ∂2p and ∂2p/∂y2= -2, so x2-y2is, as we would hope, a harmonic polynomial. Since the Laplacian Δ is a lin-
- **Transcription note:** clean mathematical typography

### F22. equation-or-identity · PDF p.319 · `high`

$$
p(x, y) = x^{2} -y^{2}, \text{then} \partial ^{2}p/\partial x^{2} = 2
$$

- **Source transcription:** `p(x, y) = x2-y2, then ∂2p/∂x2= 2`
- **Context:** [I.3 §5.4] Δp = 0, where Δp stands for ∂x2 + ∂2p and ∂2p/∂y2= -2, so x2-y2is, as we would hope, a harmonic polynomial. Since the Laplacian Δ is a lin-
- **Transcription note:** clean mathematical typography

### F23. mathematical-expression · PDF p.319 · `high`

$$
x^{2} -y^{2}
$$

- **Source transcription:** `x2-y2`
- **Context:** and ∂2p/∂y2= -2, so x2-y2is, as we would hope,
- **Transcription note:** clean mathematical typography

### F24. equation-or-identity · PDF p.319 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
\partial ^{2}p/\partial y^{2} = -
```

- **Source transcription:** `∂2p/∂y2= -`
- **Context:** and ∂2p/∂y2= -2, so x2-y2is, as we would hope,
- **Transcription note:** expression appears truncated

### F25. mathematical-expression · PDF p.319 · `high`

$$
\lambda ^{n}p(x, y)
$$

- **Source transcription:** `λnp(x, y)`
- **Context:** always equal to λnp(x, y). For example, x3-3xy2
- **Transcription note:** clean mathematical typography

### F26. mathematical-expression · PDF p.319 · `high`

$$
x^{3} -3xy^{2}
$$

- **Source transcription:** `x3-3xy2`
- **Context:** always equal to λnp(x, y). For example, x3-3xy2
- **Transcription note:** clean mathematical typography

### F27. mathematical-expression · PDF p.319 · `high`

$$
-n(n + d -2)
$$

- **Source transcription:** `-n(n + d -2)`
- **Context:** -n(n + d -2). (Notice that the second derivative of
- **Transcription note:** clean mathematical typography

### F28. mathematical-expression · PDF p.319 · `high`

$$
x^{3} -3xy^{2},
$$

- **Source transcription:** `x3-3xy2,`
- **Context:** form A cos nθ + B sin nθ. The polynomial x3-3xy2,
- **Transcription note:** clean mathematical typography

### F29. mathematical-expression · PDF p.319 · `high`

$$
n\theta + B
$$

- **Source transcription:** `nθ + B`
- **Context:** form A cos nθ + B sin nθ. The polynomial x3-3xy2,
- **Transcription note:** clean mathematical typography

### F30. definition · PDF p.320 · `high`

$$
\Delta p = 0, \text{and} p(x, y, z) p(x, y, z) = 3x^{2} - =1 everywhere on 2x^{2} -y^{2} -z^{2} \text{then} S^{2},
$$

- **Source transcription:** `Δp = 0, and p(x, y, z) p(x, y, z) = 3x2- =1 everywhere on 2x2-y2-z2then S2,`
- **Context:** in x that are equal to spherical harmonics of dimenelementary) definition of spherical harmonics. This deftor is self-adjoint, explains many of the important propsince x2+y2+z2= 1. Therefore, 3x2-1 is a Legendre
- **Transcription note:** clean mathematical typography

### F31. equation-or-identity · PDF p.320 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
x^{2}+y^{2} +z^{2} =
```

- **Source transcription:** `x2+y2+z2=`
- **Context:** since x2+y2+z2= 1. Therefore, 3x2-1 is a Legendre
- **Transcription note:** expression appears truncated

### F32. mathematical-expression · PDF p.320 · `high`

$$
a_{n \in \mathbb{Z} n}
$$

- **Source transcription:** `n∈Zan`
- **Context:** n∈Zaneinθ, then the derivative of
- **Transcription note:** clean mathematical typography

### F33. mathematical-expression · PDF p.320 · `high`

$$
na_{n \in \mathbb{Z} n}e^{i n\theta}. Writing ^f(n) \text{and} !
$$

- **Source transcription:** `n∈Znaneinθ. Writing ^f(n) and!`
- **Context:** and we write it as orders are orthogonal, the polynomials just described f′(n) for the nth f is
- **Transcription note:** clean mathematical typography

### F34. mathematical-expression · PDF p.320 · `high`

$$
f^{\\text{prime}}(n)
$$

- **Source transcription:** `f′(n)`
- **Context:** orders are orthogonal, the polynomials just described n∈Znaneinθ. Writing ^f(n) and! f is also satisfy certain orthogonality relations. When one
- **Transcription note:** clean mathematical typography

### F35. equation-or-identity · PDF p.320 · `high`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
f^{′}(n) = nf(n)^
```

- **Source transcription:** `f′(n) = nf(n)^`
- **Context:** f′(n) = nf(n)^, which tells us that to differentiate
- **Transcription note:** clean mathematical typography

### F36. transform · PDF p.320 · `high`

$$
g(n) = n
$$

- **Source transcription:** `g(n) = n`
- **Context:** transform pointwise by the function g(n) = n. This
- **Transcription note:** clean mathematical typography

### F37. transform · PDF p.320 · `high`

$$
(\mathbb{R}^{2 n}, \omega _{0}).
$$

- **Source transcription:** `(R2n, ω0).`
- **Context:** etry is based on the geometry of the so-called linear transform. More generally, any transform T of the form Sw(x · y)f(y) dμ(y), where w is a suitable Tf(x) =
- **Transcription note:** clean mathematical typography

### F38. transform · PDF p.320 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
Tf(x) =
```

- **Source transcription:** `Tf(x) =`
- **Context:** transform. More generally, any transform T of the form symplectic space (R2n, ω0). function (or generalized function), is diagonalized by Given two vectors v
- **Transcription note:** expression appears truncated

### F39. transform · PDF p.320 · `high`

$$
w(x_{S} \cdot y)f(y) d\mu (y), \text{where} w
$$

- **Source transcription:** `Sw(x · y)f(y) dμ(y), where w`
- **Context:** transform. More generally, any transform T of the form symplectic space (R2n, ω0). function (or generalized function), is diagonalized by Given two vectors v
- **Transcription note:** clean mathematical typography

### F40. mathematical-expression · PDF p.320 · `high`

$$
\omega _{0}(v, v^{\\text{prime}})
$$

- **Source transcription:** `ω0(v, v′)`
- **Context:** in the plane R2, the signed area ω0(v, v′) of the
- **Transcription note:** clean mathematical typography

### F41. equation-or-identity · PDF p.320 · `low`

$$
\omega _{0}(v, v^{\\text{prime}}) = v^{\\text{prime}}\cdot Jv, \text{where} J is the 2 \times
$$

- **Source transcription:** `ω0(v, v′) = v′· Jv, where J is the 2 ×`
- **Context:** It can also be written using matrices and inner products shev polynomials are those polynomials in x that are also spherical harmonics of dimension 2: that is, that are equal on S1to homogeneous harmonic polynomials
- **Transcription note:** expression appears truncated

### F42. transform · PDF p.320 · `high`

$$
A :\mathbb{R}^{2} \to \mathbb{R}^{2}
$$

- **Source transcription:** `A : R2→R2`
- **Context:** If a linear transformation A : R2→R2is area preserv-
- **Transcription note:** clean mathematical typography

### F43. mathematical-expression · PDF p.320 · `high`

$$
x^{3} -3x
$$

- **Source transcription:** `x3-3x`
- **Context:** tion 4x3-3x, so 4x3-3x is a Chebyshev polyno-
- **Transcription note:** clean mathematical typography

### F44. equation-or-identity · PDF p.320 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
\omega _{0}(Av, Av^{′}) =
```

- **Source transcription:** `ω0(Av, Av′) =`
- **Context:** ing and orientation preserving, then ω0(Av, Av′) =
- **Transcription note:** expression appears truncated


## Theorems, propositions, and theory statements

### T1. Formula / identity · PDF p.318-320 · `medium`

The eigenvalue associated with a given spherical harmonic can be calculated by the so-called Funk-Hecke formula.


## Mathematical concept inventory

- **harmonic — harmonic** · PDF p.319
- **homogeneous — homogeneous** · PDF p.319
- **spherical harmonic — spherical harmonic** · PDF p.319
- **order — order** · PDF p.319
- **dimension — 维数** · PDF p.319
- **Haar measure — Haar measure** · PDF p.319
- **Laplace-Beltrami — Laplace-Beltrami** · PDF p.319
- **operator — 算子** · PDF p.319
- **Beltrami — Beltrami** · PDF p.319
- **spherical Radon transform — spherical Radon transform** · PDF p.320
- **Kähler manifolds — Kähler 流形** · PDF p.320
- **linear — 线性** · PDF p.320
- **symplectic space — 辛空间** · PDF p.320
- **signed area — signed area** · PDF p.320
- **Funk-Hecke formula — Funk-Hecke 公式** · PDF p.320
- **F(e i θ — F(e i θ** · PDF p.318

## Expanded source cross-references

### R1. Eigenvalues and Eigenvectors (I.3 §4.3)

- **Chinese title:** Eigenvalues and Eigenvectors
- **Graph node:** `section-article-i-3-some-fundamental-mathematical-definitions-4-3-eigenvalues-and-eigenvectors-49008f3`
- **Occurrences:** 1
- **Evidence PDF pages:** 319
> operator. It turns out that the spherical harmonics are the eigenvectors [I.3 §4.3] of the Beltrami operator. More precisely, a spherical harmonic of dimen-

### R2. Partial Differential Equations (I.3 §5.4)

- **Chinese title:** 偏微分方程
- **Graph node:** `section-article-i-3-some-fundamental-mathematical-definitions-5-4-partial-differential-equations-ae45c9a`
- **Occurrences:** 1
- **Evidence PDF pages:** 319
> p(x, y) is one that satisfies the laplace equation [I.3 §5.4] Δ p = 0, where Δ p stands for ∂x 2 + ∂ 2 p

### R3. Riemannian Metrics (I.3 §6.10)

- **Chinese title:** Riemannian Metrics
- **Graph node:** `section-article-i-3-some-fundamental-mathematical-definitions-6-10-riemannian-metrics-47fe301`
- **Occurrences:** 1
- **Evidence PDF pages:** 319
> defined on R n, can be generalized to functions defined on any riemannian manifold [I.3 §6.10] M. The generalization, denoted Δ M, is called the Laplace-Beltrami

### R4. The Fourier Transform (III.27)

- **Chinese title:** 傅里叶变换
- **Graph node:** `concept-fourier-transform`
- **Occurrences:** 1
- **Evidence PDF pages:** 318
> Spherical Harmonics The starting point for fourier analysis [III.27] is the observation that a wide class of periodic functions

### R5. Hilbert Spaces (III.37)

- **Chinese title:** 希尔伯特空间
- **Graph node:** `concept-hilbert-spaces`
- **Occurrences:** 1
- **Evidence PDF pages:** 319
> From these three properties it is easy to deduce that L 2 (S, μ) has an orthonormal basis [III.37] consisting of spherical harmonics.

### R6. Properties of Operators Defined on a Hilbert Space (III.50 §3)

- **Chinese title:** Properties of Operators Defined on a Hilbert Space
- **Graph node:** `section-concept-linear-operators-3-properties-of-operators-defined-on-a-hilbert-spa-0053464`
- **Occurrences:** 1
- **Evidence PDF pages:** 320
> erties of spherical harmonics. (See linear operators and their properties [III.50 §3] for an amplification of this remark.)

### R7. Quaternions, Octonions, and Normed Division Algebras (III.76)

- **Chinese title:** 四元数、八元数与赋范除代数
- **Graph node:** `concept-division-algebras`
- **Occurrences:** 1
- **Evidence PDF pages:** 319
> see quaternions, octonions, and normed division algebras [III.76]), so we cannot talk about characters. This makes it less obvious what the “nice” functions

### R8. Special Functions (III.85)

- **Chinese title:** 特殊函数
- **Graph node:** `concept-special-functions`
- **Occurrences:** 1
- **Evidence PDF pages:** 320
> Spherical harmonics give a way of linking chebyshev and legendre polynomials [III.85], and showing that both of them are natural concepts. The Cheby-

### R9. Trigonometric Functions (III.92)

- **Chinese title:** 三角函数
- **Graph node:** `concept-trigonometric-functions`
- **Occurrences:** 1
- **Evidence PDF pages:** 318
> linear combinations of the trigonometric functions [III.92] sin nθ and cos nθ, or, equivalently, as sums of ∞


## Verification boundary

Definition sentences, theory statements, and concept markers come from the PDF text layer; formulae are transcribed from math-font and geometric information. Every item retains a PDF page and confidence flag. Complex matrices, fractions, radicals, scripts, and multiline expressions should still be checked against the source PDF.

<!-- MATH-CONTENT:END -->
