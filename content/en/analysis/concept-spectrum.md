---
id: concept-spectrum
lang: en
name: Spectrum
name_other: 谱
name_cn: 谱
name_en: Spectrum
kind: concept
kind_label: Mathematical concept
branch: analysis
branch_name: Analysis
summary: Spectrum is presented as a central concept associated with Analysis. The knowledge card records its mathematical
  role, motivating questions, representative structure, and links to neighboring topics.
summary_cn: 把特征值概念推广到无限维算子，描述可逆性、振动模式和能级。
summary_en: Spectrum is presented as a central concept associated with Analysis. The knowledge card records its mathematical
  role, motivating questions, representative structure, and links to neighboring topics.
intuition: ''
objects:
- G. R. Allan
- operators
- eigenvector
- eigenvalue
- characteristic polynomial
- continuous linear operators
- supremum norm
- multiplication operator
- invertible
- injective
- surjective
- continuous
- not
- finite-dimensional
- spectrum
- bounded
- closed
- compact
- Hermitian operators
- An Introduction to Hilbert Space
- any
- Hermitian
- every
- characters
- distinct
- does
key_ideas: []
questions:
- Does a limit exist?
- Can error be controlled?
- What does the spectrum of a function or operator reveal?
section: III.86
book_page: 294
book_page_end: 295
pdf_page: 317
pdf_page_end: 318
author: G. R. Allan
status: null
status_cn: null
status_en: null
level: 2
value: 3.2
color: '#fb7185'
keywords:
- 谱
- Spectrum
- III.86
- 分析
- Analysis
- G. R. Allan
- operators
- eigenvector
- eigenvalue
- characteristic polynomial
- continuous linear operators
- supremum norm
- multiplication operator
- invertible
- injective
- surjective
- continuous
- not
- finite-dimensional
- spectrum
- bounded
- closed
- compact
- Hermitian operators
- An Introduction to Hilbert Space
- any
- Hermitian
- every
- characters
- distinct
- does
source_synopsis_en: Spectrum is presented as a central concept associated with Analysis. The knowledge card records its mathematical
  role, motivating questions, representative structure, and links to neighboring topics.
outline: []
parent: null
parent_article: null
content_status: deep-source-theory-card
translation_quality: curated
source_kind: null
source_sha256: 8a2a6ad05702b89dace80a9e2eae8540272d9f8512c43a997ad5f282705b8c5a
source_character_count: null
content_path: en/analysis/concept-spectrum.md
relations:
- target: branch-analysis
  type: belongs_to
  label: belongs to
  note: Spectrum belongs to Analysis.
  directed: true
  weight: 0.55
  hidden: true
  layer: curated
- target: concept-compactness
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Spectrum to Compactness and Compactification (III.9); 1 occurrence(s) are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 317
  count: 1
  evidence_en:
  - 'It is easy to show that the spectrum is always a bounded and closed (i.e., compact [III.9]) subset of C . A rather deeper
    fact is that it is never empty: that is,'
- target: section-article-i-3-some-fundamental-mathematical-definitions-4-3-eigenvalues-and-eigenvectors-49008f3
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Spectrum to Eigenvalues and Eigenvectors (I.3 §4.3); 1 occurrence(s) are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 317
  count: 1
  evidence_en:
  - on a vector space [I.3 §2.3], the notions of eigenvalue and eigenvector [I.3 §4.3] play an important role. Recall that
    if V is a vector space (over R or C ) and
- target: result-fundamental-algebra
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Spectrum to The Fundamental Theorem of Algebra (V.13); 1 occurrence(s) are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 317
  count: 1
  evidence_en:
  - stant complex polynomial has a root (the so-called fundamental theorem of algebra [V.13]), it follows that every linear
    operator on a finite-dimensional, complex
- target: concept-hilbert-spaces
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Spectrum to Hilbert Spaces (III.37); 2 occurrence(s) are aggregated.
  directed: true
  weight: 0.48
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 317
  - 318
  count: 2
  evidence_en:
  - implication is no longer valid. Example 2. Let H be the hilbert space [III.37] ℓ 2 that consists of all sequences (ξ n
    ) n ⩾ 1 of complex numbers
  - to some (and hence every ) orthonormal basis [III.37], S is represented by a Hermitian matrix (i.e., a matrix A with A
    = ¯
- target: section-article-i-3-some-fundamental-mathematical-definitions-5-6-holomorphic-functions-bc85223
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Spectrum to Holomorphic Functions (I.3 §5.6); 1 occurrence(s) are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 317
  count: 1
  evidence_en:
  - invertible. That is proved by applying liouville’s theorem [I.3 §5.6] to the analytic operator-valued function λ ↦ (λI
    - T) - 1 , defined for λ not in the spectrum of T .
- target: section-article-i-3-some-fundamental-mathematical-definitions-4-2-linear-maps-and-matrices-10518ab
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Spectrum to Linear Maps and Matrices (I.3 §4.2); 1 occurrence(s) are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 317
  count: 1
  evidence_en:
  - G. R. Allan In the theory of linear maps [I.3 §4.2], or operators , on a vector space [I.3 §2.3], the notions of eigen-
- target: concept-linear-operators
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Spectrum to Linear Operators and Their Properties (III.50); 1 occurrence(s) are
    aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 317
  count: 1
  evidence_en:
  - The linear operators that arise in analysis usually act on infinite-dimensional spaces (see [III.50]). We consider continuous
    linear operators acting on a complex
- target: concept-banach-spaces
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Spectrum to Normed Spaces and Banach Spaces (III.62); 1 occurrence(s) are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 317
  count: 1
  evidence_en:
  - sider continuous linear operators acting on a complex banach space [III.62]; these will be referred to simply as operators
    (even though not all linear operators on
- target: section-article-i-3-some-fundamental-mathematical-definitions-2-3-vector-spaces-106b051
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Spectrum to Vector Spaces (I.3 §2.3); 1 occurrence(s) are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 317
  count: 1
  evidence_en:
  - In the theory of linear maps [I.3 §4.2], or operators , on a vector space [I.3 §2.3], the notions of eigenvalue and eigenvector
    [I.3 §4.3] play an important
math_content_version: 0.5.0
source_catalog_id: concept-spectrum
definition_count: 7
theory_statement_count: 5
formula_count: 50
concept_marker_count: 28
expanded_reference_count: 9
formula_confidence:
  low: 13
  high: 29
  medium: 8
---

# Spectrum

> 中文：**谱**

## Overview

Spectrum is presented as a central concept associated with Analysis. The knowledge card records its mathematical role, motivating questions, representative structure, and links to neighboring topics.

## Knowledge-map coordinates

- Type: **Mathematical concept**
- Branch: **Analysis**
- Source location: **III.86**
- Printed page: **294**
- PDF page: **317**
- Author: **G. R. Allan**

## Guiding questions

- Does a limit exist?
- Can error be controlled?
- What does the spectrum of a function or operator reveal?

## Direct connections

- **belongs to** → **Analysis**: Spectrum belongs to Analysis.
- **book cross-reference** → **Compactness and Compactification**: The source explicitly points from Spectrum to Compactness and Compactification (1 aggregated occurrence).
- **book cross-reference** → **Eigenvalues and Eigenvectors**: The source explicitly points from Spectrum to Eigenvalues and Eigenvectors (1 aggregated occurrence).
- **book cross-reference** → **Fundamental Theorem of Algebra**: The source explicitly points from Spectrum to Fundamental Theorem of Algebra (1 aggregated occurrence).
- **book cross-reference** → **Hilbert Spaces**: The source explicitly points from Spectrum to Hilbert Spaces (2 aggregated occurrences).
- **book cross-reference** → **Holomorphic Functions**: The source explicitly points from Spectrum to Holomorphic Functions (1 aggregated occurrence).
- **book cross-reference** → **Linear Maps and Matrices**: The source explicitly points from Spectrum to Linear Maps and Matrices (1 aggregated occurrence).
- **book cross-reference** → **Linear Operators and Their Properties**: The source explicitly points from Spectrum to Linear Operators and Their Properties (1 aggregated occurrence).
- **book cross-reference** → **Normed Spaces and Banach Spaces**: The source explicitly points from Spectrum to Normed Spaces and Banach Spaces (1 aggregated occurrence).
- **book cross-reference** → **Vector Spaces**: The source explicitly points from Spectrum to Vector Spaces (1 aggregated occurrence).

## Provenance and scope

This is an original structural synopsis based on the source hierarchy, page coordinates, and explicit cross-references. It is not a reproduction or paragraph-by-paragraph translation of the book.

<!-- MATH-CONTENT:START -->

# The Spectrum: complete mathematical theory card

> 中文: **谱**

## Source and coverage

- **Source location:** III.86
- **Branch:** analysis
- **Definition statements:** 7
- **Theory statements:** 5
- **Formulae:** 50
- **Concept markers:** 28
- **Explicit references:** 9

## Rigorous definitions and definitional statements

### D1. invertible

- **Chinese term:** invertible
- **Evidence:** PDF p.317-318; confidence `high`

Then T is said to be invertible if and only if there is some operator S on X for which ST = TS = I (here, ST is the composition of S and T, and I is the identity operator on X).

### D2. invertible

- **Chinese term:** invertible
- **Evidence:** PDF p.317-318; confidence `medium`

It can be shown that T is invertible if and only if T is both injective (i.e., T(x) = 0 only for x = 0) and surjective (i.e., T(X) = X).

### D3. Definition 3

- **Chinese term:** Definition 3
- **Evidence:** PDF p.317-318; confidence `medium`

Let H be the hilbert space [III.37] ℓ 2 that consists of all sequences (ξ n) n ⩾ 1 of complex numbers n ⩾ 1 | ξ n | 2 < ∞.

### D4. invertible

- **Chinese term:** invertible
- **Evidence:** PDF p.317-318; confidence `medium`

The spectrum of T, denoted by Sp T (or σ(T)), is the set of all complex numbers λ such that T - λI is not invertible.

### D5. continuous

- **Chinese term:** 连续
- **Evidence:** PDF p.317-318; confidence `high`

A continuous linear operator T on H is called Hermitian if ⟨ Tx, y ⟩= ⟨ x, Ty ⟩ for every x and y in H.

### D6. Hermitian

- **Chinese term:** 厄米
- **Evidence:** PDF p.317-318; confidence `medium`

(i) If H is finite dimensional, then a linear operator S on H is Hermitian if and only if, with respect to some (and hence every) orthonormal basis [III.37], S is represented by a Hermitian matrix (i.e., a matrix A with A = ¯ A T).

### D7. Hermitian

- **Chinese term:** 厄米
- **Evidence:** PDF p.317-318; confidence `medium`

Then M u is Hermitian if and only if u is real-valued.


## Formulae and mathematical expressions

Formulae are transcribed from the PDF math fonts, script positions, and layout into Markdown LaTeX. Each item retains its Unicode source transcription, page, and confidence; `low` and `medium` items should be checked against the source page. Formula candidates that are incomplete or contain mixed prose are retained as plain-text source fragments instead of being sent to the math renderer.

### F1. equation-or-identity · PDF p.317 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
f(t) =
```

- **Source transcription:** `f(t) =`
- **Context:** t. But then f(t) = 0 for all t ̸= λ, so that, since
- **Transcription note:** expression appears truncated

### F2. equation-or-identity · PDF p.317 · `high`

$$
t \ne \lambda
$$

- **Source transcription:** `t ̸= λ`
- **Context:** t. But then f(t) = 0 for all t ̸= λ, so that, since
- **Transcription note:** clean mathematical typography

### F3. mathematical-expression · PDF p.317 · `medium`

$$
f(t) \equiv
$$

- **Source transcription:** `f(t) ≡`
- **Context:** III. Mathematical Concepts t. But then f(t) = 0 for all t ̸= λ, so that, since So, for this choice of u, the operator Mu has no eigenvalue.
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F4. equation-or-identity · PDF p.317 · `high`

$$
TS = I
$$

- **Source transcription:** `TS = I`
- **Context:** TS = I (here, ST is the composition of S and T, and I
- **Transcription note:** clean mathematical typography

### F5. mathematical-expression · PDF p.317 · `high`

$$
T : V \to V
$$

- **Source transcription:** `T : V →V`
- **Context:** if T : V →V is a linear mapping, then an eigenvector
- **Transcription note:** clean mathematical typography

### F6. equation-or-identity · PDF p.317 · `high`

$$
T(e) = \lambda e
$$

- **Source transcription:** `T(e) = λe`
- **Context:** of T is a nonzero vector e in V such that T(e) = λe for
- **Transcription note:** clean mathematical typography

### F7. equation-or-identity · PDF p.317 · `high`

$$
T(x) = 0
$$

- **Source transcription:** `T(x) = 0`
- **Context:** invertible if and only if T is both injective (i.e., T(x) = 0
- **Transcription note:** clean mathematical typography

### F8. equation-or-identity · PDF p.317 · `high`

$$
T(X) = X
$$

- **Source transcription:** `T(X) = X`
- **Context:** only for x = 0) and surjective (i.e., T(X) = X). The part
- **Transcription note:** clean mathematical typography

### F9. equation-or-identity · PDF p.317 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
\chi (t) =
```

- **Source transcription:** `χ(t) =`
- **Context:** nomial χ(t) = det(tI -T) of T. Because every noncon-
- **Transcription note:** expression appears truncated

### F10. mathematical-expression · PDF p.317 · `medium`

$$
(tI -T)
$$

- **Source transcription:** `(tI -T)`
- **Context:** nomial χ(t) = det(tI -T) of T. Because every noncon-
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F11. mathematical-expression · PDF p.317 · `medium`

$$
T -\lambda I
$$

- **Source transcription:** `T -λI`
- **Context:** an eigenvalue of T precisely if T -λI is not injective.
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F12. mathematical-expression · PDF p.317 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
\mathbb{R}^{2}).
```

- **Source transcription:** `R2).`
- **Context:** consider a rotation about the origin in R2).
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F13. inequality · PDF p.317 · `high`

$$
(\xi _{n})_{n \ge 1}
$$

- **Source transcription:** `(ξn)n⩾1`
- **Context:** consists of all sequences (ξn)n⩾1 of complex numbers
- **Transcription note:** clean mathematical typography

### F14. inequality · PDF p.317 · `high`

$$
|_{n \ge 1}\xi _{n}|^{2} < \infty
$$

- **Source transcription:** `n⩾1|ξn|2 < ∞`
- **Context:** n⩾1|ξn|2 < ∞. Let S be the “right-shift”
- **Transcription note:** clean mathematical typography

### F15. definition · PDF p.317 · `high`

$$
S(\xi _{1}, \xi _{2}, \xi _{3},... ) = (0, \xi _{1}, \xi _{2},... ).
$$

- **Source transcription:** `S(ξ1, ξ2, ξ3,...) = (0, ξ1, ξ2,...).`
- **Context:** n⩾1|ξn|2 < ∞. Let S be the “right-shift” such that Then S is injective but not surjective. The “reverse shift” S∗, defined by S∗(ξ1, ξ2, ξ3,...) = (ξ2, ξ3,...),
- **Transcription note:** clean mathematical typography

### F16. definition · PDF p.317 · `high`

$$
S^{\ast} (\xi _{1}, \xi _{2}, \xi _{3},... ) = (\xi _{2}, \xi _{3},... ),
$$

- **Source transcription:** `S∗(ξ1, ξ2, ξ3,...) = (ξ2, ξ3,...),`
- **Context:** operator defined by S(ξ1, ξ2, ξ3,...) = (0, ξ1, ξ2,...). Then S is injective but not surjective. The “reverse is surjective but not injective. With this example in mind, we make the following
- **Transcription note:** clean mathematical typography

### F17. mathematical-expression · PDF p.317 · `medium`

$$
C[0, 1]
$$

- **Source transcription:** `C[0, 1]`
- **Context:** Example 1. Let X be the Banach space C[0, 1], consist-
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F18. mathematical-expression · PDF p.317 · `medium`

$$
[0, 1]
$$

- **Source transcription:** `[0, 1]`
- **Context:** closed interval [0, 1] of the real line. The vector-space
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F19. mathematical-expression · PDF p.317 · `high`

$$
f, g \in X
$$

- **Source transcription:** `f, g ∈X`
- **Context:** structure is the “natural” one (e.g., for f, g ∈X the sum
- **Transcription note:** clean mathematical typography

### F20. mathematical-expression · PDF p.317 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
T (or \sigma (T)
```

- **Source transcription:** `T (or σ(T)`
- **Context:** Sp T (or σ(T)), is the set of all complex numbers λ such
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F21. equation-or-identity · PDF p.317 · `high`

$$
(f + g)(t) = f(t) + g(t)
$$

- **Source transcription:** `(f + g)(t) = f(t) + g(t)`
- **Context:** closed interval [0, 1] of the real line. The vector-space structure is the “natural” one (e.g., for f, g ∈X the sum each t and the norm is the supremum norm, that is, the largest value of any |f(t)|).
- **Transcription note:** clean mathematical typography

### F22. mathematical-expression · PDF p.317 · `high`

$$
f + g
$$

- **Source transcription:** `f + g`
- **Context:** closed interval [0, 1] of the real line. The vector-space structure is the “natural” one (e.g., for f, g ∈X the sum each t and the norm is the supremum norm, that is, the largest value of any |f(t)|).
- **Transcription note:** clean mathematical typography

### F23. mathematical-expression · PDF p.317 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
|f(t)|).
```

- **Source transcription:** `|f(t)|).`
- **Context:** largest value of any |f(t)|).
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F24. mathematical-expression · PDF p.317 · `high`

$$
M_{u}(f)
$$

- **Source transcription:** `Mu(f)`
- **Context:** Mu(f) be the function that takes t to u(t)f (t). It is
- **Transcription note:** clean mathematical typography

### F25. mathematical-expression · PDF p.317 · `medium`

$$
u(t) \equiv k
$$

- **Source transcription:** `u(t) ≡k`
- **Context:** (i) Let u be the constant function u(t) ≡k. Then
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F26. equation-or-identity · PDF p.317 · `high`

$$
u(t) = t
$$

- **Source transcription:** `u(t) = t`
- **Context:** (ii) Let u(t) = t for all t. Suppose that the complex
- **Transcription note:** clean mathematical typography

### F27. mathematical-expression · PDF p.317 · `high`

$$
f \in C[0, 1]
$$

- **Source transcription:** `f ∈C[0, 1]`
- **Context:** some f ∈C[0, 1], not identically zero, such that
- **Transcription note:** clean mathematical typography

### F28. definition · PDF p.317 · `high`

$$
\lambda \mapsto (\lambda I -T)^{- 1}
$$

- **Source transcription:** `λ ↦(λI -T)-1`
- **Context:** λ ↦(λI -T)-1, defined for λ not in the spectrum of T.
- **Transcription note:** clean mathematical typography

### F29. equation-or-identity · PDF p.317 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
(t -\lambda )f (t) =
```

- **Source transcription:** `(t -λ)f (t) =`
- **Context:** number λ is an eigenvalue of Mu. Then there is some f ∈C[0, 1], not identically zero, such that III. Mathematical Concepts t. But then f(t) = 0 for all t ̸= λ, so that, since
- **Transcription note:** expression appears truncated

### F30. equation-or-identity · PDF p.317 · `high`

$$
u(t)f(t) = \lambda f(t)
$$

- **Source transcription:** `u(t)f(t) = λf(t)`
- **Context:** number λ is an eigenvalue of Mu. Then there is some f ∈C[0, 1], not identically zero, such that III. Mathematical Concepts t. But then f(t) = 0 for all t ̸= λ, so that, since
- **Transcription note:** clean mathematical typography

### F31. equation-or-identity · PDF p.318 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
tation T = T =
```

- **Source transcription:** `tation T = T =`
- **Context:** basis of eigenvectors. But, very importantly, the rep- Example 1 continued. We have already seen that not they do have an easily described spectrum. Let Mu be “projection-valued measure” on the spectrum of T.
- **Transcription note:** expression appears truncated

### F32. equation-or-identity · PDF p.318 · `high`

$$
\mu = u(t_{0})
$$

- **Source transcription:** `μ = u(t0)`
- **Context:** taken by the function u. Let μ = u(t0) be one of these
- **Transcription note:** clean mathematical typography

### F33. mathematical-expression · PDF p.318 · `high`

$$
M_{u} -\mu I
$$

- **Source transcription:** `Mu -μI`
- **Context:** values and consider the operator Mu -μI. Given any
- **Transcription note:** clean mathematical typography

### F34. mathematical-expression · PDF p.318 · `high`

$$
(M_{u} -\mu I)f
$$

- **Source transcription:** `(Mu -μI)f`
- **Context:** function f in C[0, 1], the value of (Mu -μI)f at t0 is
- **Transcription note:** clean mathematical typography

### F35. equation-or-identity · PDF p.318 · `high`

$$
u(t_{0})f(t_{0}) -\mu f (t_{0}) = 0. It follows that M_{u} -\mu I
$$

- **Source transcription:** `u(t0)f(t0) -μf (t0) = 0. It follows that Mu -μI`
- **Context:** function f in C[0, 1], the value of (Mu -μI)f at t0 is The technicalities are much simpler than in the general case, involving an infinite sum, rather than an integral. surjective (for instance, the range of Mu -μI does not
- **Transcription note:** clean mathematical typography

### F36. equation-or-identity · PDF p.318 · `high`

$$
u(z) = z
$$

- **Source transcription:** `u(z) = z`
- **Context:** on K, for each z ∈K, let u(z) = z, and let T be the
- **Transcription note:** clean mathematical typography

### F37. mathematical-expression · PDF p.318 · `medium`

$$
[0, 1].
$$

- **Source transcription:** `[0, 1].`
- **Context:** was the set [0, 1].
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F38. definition · PDF p.318 · `high`

$$
\langle Tx, y\rangle = \langle x, Ty\rangle
$$

- **Source transcription:** `⟨Tx, y⟩= ⟨x, Ty⟩`
- **Context:** continuous linear operator T on H is called Hermitian on the real line is as an equivalent function F defined on T, the unit circle in the complex plane. A typical point on the circle has the form eiθ, and we define F(eiθ) to
- **Transcription note:** clean mathematical typography

### F39. mathematical-expression · PDF p.318 · `high`

$$
(\theta +2\pi )
$$

- **Source transcription:** `(θ+2π)`
- **Context:** not change because eiθ= ei(θ+2π)and f(θ) does not
- **Transcription note:** clean mathematical typography

### F40. definition · PDF p.318 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
then f(\theta ) F(z) = =
```

- **Source transcription:** `then f(θ) F(z) = =`
- **Context:** change because f is periodic with period 2π.) S on H is Hermitian if and only if, with respect [III.37], S is represented by a Hermitian matrix (i.e., functions defined on T rather than periodic functions
- **Transcription note:** expression appears truncated

### F41. definition · PDF p.318 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
A with A =
```

- **Source transcription:** `A with A =`
- **Context:** [III.37], S is represented by a Hermitian matrix (i.e., functions defined on T rather than periodic functions AT). defined on R, then Fourier analysis decomposes our
- **Transcription note:** expression appears truncated

### F42. mathematical-expression · PDF p.318 · `high`

$$
L_{2}[0, 1]
$$

- **Source transcription:** `L2[0, 1]`
- **Context:** (ii) On the Hilbert space L2[0, 1], let Mu be the oper-
- **Transcription note:** clean mathematical typography

### F43. definition · PDF p.318 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
\phi (zw) =
```

- **Source transcription:** `φ(zw) =`
- **Context:** tions defined on T that satisfy the relation φ(zw) =
- **Transcription note:** expression appears truncated

### F44. definition · PDF p.318 · `medium`

$$
\phi (z)\phi (w)
$$

- **Source transcription:** `φ(z)φ(w)`
- **Context:** tions defined on T that satisfy the relation φ(zw) = operator on H, then H has an orthonormal basis consisting of eigenvectors of T (a “diagonal basis”). Now imagine that F is a function defined not on T
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F45. definition · PDF p.318 · `high`

$$
\lambda _{j = 1 j}P_{j}, \text{where} {\lambda _{1},..., \lambda _{k}}
$$

- **Source transcription:** `j=1λjPj, where {λ1,..., λk}`
- **Context:** but on the two-dimensional set S2, which is the unit Equivalently, T = sphere in R3(defined as the set of points (x, y, z) such distinct eigenvalues of T and Pj is the orthogonal pro-
- **Transcription note:** clean mathematical typography

### F46. equation-or-identity · PDF p.318 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
x^{2} + y^{2} + z^{2} =
```

- **Source transcription:** `x2+ y2+ z2=`
- **Context:** that x2+ y2+ z2= 1). More generally, how about
- **Transcription note:** expression appears truncated

### F47. definition · PDF p.318 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
\equiv {x \in H :
```

- **Source transcription:** `≡{x ∈H :`
- **Context:** that x2+ y2+ z2= 1). More generally, how about jection of H onto the eigenspace Ej functions F defined on Sd-1(defined as the set of Tx = λjx}.
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F48. definition · PDF p.318 · `high`

$$
S^{d - 1}
$$

- **Source transcription:** `Sd-1`
- **Context:** functions F defined on Sd-1(defined as the set of
- **Transcription note:** clean mathematical typography

### F49. definition · PDF p.318 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
Tx = \lambda _{j}x}.
```

- **Source transcription:** `Tx = λjx}.`
- **Context:** ≡{x ∈H : functions F defined on Sd-1(defined as the set of points (x1,..., xd) such that x2 If H is infinite dimensional and T is a Hermitian oper-
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F50. definition · PDF p.318 · `high`

$$
(x_{1},..., x_{d})
$$

- **Source transcription:** `(x1,..., xd)`
- **Context:** functions F defined on Sd-1(defined as the set of Tx = λjx}. If H is infinite dimensional and T is a Hermitian operator on H, then it is not generally true that H has a
- **Transcription note:** clean mathematical typography


## Theorems, propositions, and theory statements

### T1. Theorem · PDF p.317-318 · `high`

Because every nonconstant complex polynomial has a root (the so-called fundamental theorem of algebra [V.13]), it follows that every linear operator on a finite-dimensional, complex vector space has at least one eigenvalue.

### T2. Formula / identity · PDF p.317-318 · `medium`

Then T is said to be invertible if and only if there is some operator S on X for which ST = TS = I (here, ST is the composition of S and T, and I is the identity operator on X).

### T3. Theory statement · PDF p.317-318 · `medium`

It can be shown that T is invertible if and only if T is both injective (i.e., T(x) = 0 only for x = 0) and surjective (i.e., T(X) = X).

### T4. Theorem · PDF p.317-318 · `high`

That is proved by applying liouville’s theorem [I.3 §5.6] to the analytic operator-valued function λ ↦ (λI - T) - 1, defined for λ not in the spectrum of T.

### T5. Theorem · PDF p.317-318 · `high`

We shall briefly mention a result about Hilbert space operators, known as the spectral theorem (there are a number of variations).


## Mathematical concept inventory

- **G. R. Allan — G. R. Allan** · PDF p.317
- **operators — 算子** · PDF p.317
- **eigenvector — eigenvector** · PDF p.317
- **eigenvalue — eigenvalue** · PDF p.317
- **characteristic poly- — characteristic poly** · PDF p.317
- **nomial — nomial** · PDF p.317
- **continuous linear operators — 连续线性算子** · PDF p.317
- **supremum norm — supremum norm** · PDF p.317
- **multiplication oper- — multiplication oper** · PDF p.317
- **ator — ator** · PDF p.317
- **invertible — invertible** · PDF p.317
- **injective — injective** · PDF p.317
- **surjective — surjective** · PDF p.317
- **continuous — 连续** · PDF p.317
- **not — 非** · PDF p.317
- **finite-dimensional — finite-dimensional** · PDF p.317
- **spectrum — 谱** · PDF p.317
- **bounded — bounded** · PDF p.317
- **closed — closed** · PDF p.317
- **compact — compact** · PDF p.318
- **Hermitian operators — 厄米算子** · PDF p.318
- **An Introduction to Hilbert Space — 引言 Hilbert 空间** · PDF p.318
- **any — any** · PDF p.318
- **Hermitian — 厄米** · PDF p.318
- **every — every** · PDF p.318
- **characters — characters** · PDF p.318
- **distinct — distinct** · PDF p.318
- **does — 会** · PDF p.318

## Expanded source cross-references

### R1. Hilbert Spaces (III.37)

- **Chinese title:** 希尔伯特空间
- **Graph node:** `concept-hilbert-spaces`
- **Occurrences:** 2
- **Evidence PDF pages:** 317, 318
> implication is no longer valid. Example 2. Let H be the hilbert space [III.37] ℓ 2 that consists of all sequences (ξ n) n ⩾ 1 of complex numbers
> to some (and hence every) orthonormal basis [III.37], S is represented by a Hermitian matrix (i.e., a matrix A with A = ¯

### R2. Vector Spaces (I.3 §2.3)

- **Chinese title:** Vector Spaces
- **Graph node:** `section-article-i-3-some-fundamental-mathematical-definitions-2-3-vector-spaces-106b051`
- **Occurrences:** 1
- **Evidence PDF pages:** 317
> In the theory of linear maps [I.3 §4.2], or operators, on a vector space [I.3 §2.3], the notions of eigenvalue and eigenvector [I.3 §4.3] play an important

### R3. Linear Maps and Matrices (I.3 §4.2)

- **Chinese title:** Linear Maps and Matrices
- **Graph node:** `section-article-i-3-some-fundamental-mathematical-definitions-4-2-linear-maps-and-matrices-10518ab`
- **Occurrences:** 1
- **Evidence PDF pages:** 317
> G. R. Allan In the theory of linear maps [I.3 §4.2], or operators, on a vector space [I.3 §2.3], the notions of eigen-

### R4. Eigenvalues and Eigenvectors (I.3 §4.3)

- **Chinese title:** Eigenvalues and Eigenvectors
- **Graph node:** `section-article-i-3-some-fundamental-mathematical-definitions-4-3-eigenvalues-and-eigenvectors-49008f3`
- **Occurrences:** 1
- **Evidence PDF pages:** 317
> on a vector space [I.3 §2.3], the notions of eigenvalue and eigenvector [I.3 §4.3] play an important role. Recall that if V is a vector space (over R or C) and

### R5. Holomorphic Functions (I.3 §5.6)

- **Chinese title:** Holomorphic Functions
- **Graph node:** `section-article-i-3-some-fundamental-mathematical-definitions-5-6-holomorphic-functions-bc85223`
- **Occurrences:** 1
- **Evidence PDF pages:** 317
> invertible. That is proved by applying liouville’s theorem [I.3 §5.6] to the analytic operator-valued function λ ↦ (λI - T) - 1, defined for λ not in the spectrum of T.

### R6. Linear Operators and Their Properties (III.50)

- **Chinese title:** 线性算子及其性质
- **Graph node:** `concept-linear-operators`
- **Occurrences:** 1
- **Evidence PDF pages:** 317
> The linear operators that arise in analysis usually act on infinite-dimensional spaces (see [III.50]). We consider continuous linear operators acting on a complex

### R7. Normed Spaces and Banach Spaces (III.62)

- **Chinese title:** 赋范空间与巴拿赫空间
- **Graph node:** `concept-banach-spaces`
- **Occurrences:** 1
- **Evidence PDF pages:** 317
> sider continuous linear operators acting on a complex banach space [III.62]; these will be referred to simply as operators (even though not all linear operators on

### R8. Compactness and Compactification (III.9)

- **Chinese title:** 紧致性与紧化
- **Graph node:** `concept-compactness`
- **Occurrences:** 1
- **Evidence PDF pages:** 317
> It is easy to show that the spectrum is always a bounded and closed (i.e., compact [III.9]) subset of C. A rather deeper fact is that it is never empty: that is,

### R9. The Fundamental Theorem of Algebra (V.13)

- **Chinese title:** 代数基本定理
- **Graph node:** `result-fundamental-algebra`
- **Occurrences:** 1
- **Evidence PDF pages:** 317
> stant complex polynomial has a root (the so-called fundamental theorem of algebra [V.13]), it follows that every linear operator on a finite-dimensional, complex


## Verification boundary

Definition sentences, theory statements, and concept markers come from the PDF text layer; formulae are transcribed from math-font and geometric information. Every item retains a PDF page and confidence flag. Complex matrices, fractions, radicals, scripts, and multiline expressions should still be checked against the source PDF.

<!-- MATH-CONTENT:END -->
