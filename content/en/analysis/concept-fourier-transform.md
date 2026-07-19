---
id: concept-fourier-transform
lang: en
name: Fourier Transform
name_other: 傅里叶变换
name_cn: 傅里叶变换
name_en: Fourier Transform
kind: concept
kind_label: Mathematical concept
branch: analysis
branch_name: Analysis
summary: Fourier Transform is presented as a central concept associated with Analysis. The knowledge card records its mathematical
  role, motivating questions, representative structure, and links to neighboring topics.
summary_cn: 把函数从位置或时间表述转换到频率表述，使卷积、微分和振荡结构更易分析。
summary_en: Fourier Transform is presented as a central concept associated with Analysis. The knowledge card records its mathematical
  role, motivating questions, representative structure, and links to neighboring topics.
intuition: ''
objects:
- Terence Tao
- even
- odd
- superposition
- scalar multiples
- harmonic of order
- smooth
- Pontryagin
- dual
- plane waves
- frequency
- amplitude
- Fourier coefficients
- frequencies
- Taylor coefficient
- Fourier transform
- Fourier
- inversion formula
- generalized
- diagonalizes
- multiplier
- energy level
- Fourier multiplier
- pseudodifferential operators
- estimates
- paraproducts
- Plancherel identity
- character
key_ideas: []
questions:
- Does a limit exist?
- Can error be controlled?
- What does the spectrum of a function or operator reveal?
section: III.27
book_page: 204
book_page_end: 208
pdf_page: 227
pdf_page_end: 231
author: Terence Tao
status: null
status_cn: null
status_en: null
level: 2
value: 3.2
color: '#fb7185'
keywords:
- 傅里叶变换
- Fourier Transform
- III.27
- 分析
- Analysis
- Terence Tao
- even
- odd
- superposition
- scalar multiples
- harmonic of order
- smooth
- Pontryagin
- dual
- plane waves
- frequency
- amplitude
- Fourier coefficients
- frequencies
- Taylor coefficient
- Fourier transform
- Fourier
- inversion formula
- generalized
- diagonalizes
- multiplier
- energy level
- Fourier multiplier
- pseudodifferential operators
- estimates
- paraproducts
- Plancherel identity
- character
- representation
- equal
- convolution formula
- convolution
- correlations
- uncertainty principle
- n - 1 ∑ f j (z) = 1 f(ω k z)ω - jk
source_synopsis_en: Fourier Transform is presented as a central concept associated with Analysis. The knowledge card records
  its mathematical role, motivating questions, representative structure, and links to neighboring topics.
outline: []
parent: null
parent_article: null
content_status: deep-source-theory-card
translation_quality: curated
source_kind: null
source_sha256: 9054b5b9b42de7bbfeb307cd7b79af0b87cb299c77cb85d872549623441f9cc1
source_character_count: null
content_path: en/analysis/concept-fourier-transform.md
relations:
- target: branch-analysis
  type: belongs_to
  label: belongs to
  note: Fourier Transform belongs to Analysis.
  directed: true
  weight: 0.55
  hidden: true
  layer: curated
- target: concept-fft
  type: implemented_by
  label: is efficiently implemented by
  note: Fourier Transform is efficiently implemented by Fast Fourier Transform.
  directed: true
  weight: 1.0
  hidden: false
  layer: curated
- target: concept-wavelets
  type: prerequisite
  label: is a prerequisite for
  note: Fourier Transform is a prerequisite for Wavelets.
  directed: true
  weight: 0.95
  hidden: false
  layer: curated
- target: concept-heat-equation
  type: solves
  label: helps solve
  note: Fourier Transform helps solve Heat Equation.
  directed: true
  weight: 1.0
  hidden: false
  layer: curated
- target: concept-probability-distributions
  type: used_by
  label: is used by
  note: Fourier Transform is used by Probability Distributions.
  directed: true
  weight: 1.0
  hidden: false
  layer: curated
- target: section-article-i-3-some-fundamental-mathematical-definitions-4-3-eigenvalues-and-eigenvectors-49008f3
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Fourier Transform to Eigenvalues and Eigenvectors (I.3 §4.3); 1 occurrence(s) are
    aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 227
  count: 1
  evidence_en:
  - linear combinations of an orthonormal basis [III.37], or as linear combinations of eigenvectors [I.3 §4.3] of a matrix
    or linear operator [III.50].
- target: concept-function-spaces
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Fourier Transform to Function Spaces (III.29); 1 occurrence(s) are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 230
  count: 1
  evidence_en:
  - measured by a possibly different norm. For a further discussion of this point, see function spaces [III.29]. One particularly
    important and striking estimate of this
- target: section-article-i-3-some-fundamental-mathematical-definitions-2-1-groups-0aca589
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Fourier Transform to Groups (I.3 §2.1); 1 occurrence(s) are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 227
  count: 1
  evidence_en:
  - quency or energy. The symmetry will usually be associated with a group [I.3 §2.1] G , which is usually Abelian. (In the
    case considered above, it is the two-element
- target: field-harmonic-analysis
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Fourier Transform to Harmonic Analysis (IV.11); 1 occurrence(s) are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 228
  count: 1
  evidence_en:
  - In fact, a significant portion of harmonic analysis [IV.11] is devoted to questions of this kind, and to developing tools
    for answering them.
- target: concept-hilbert-spaces
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Fourier Transform to Hilbert Spaces (III.37); 1 occurrence(s) are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 227
  count: 1
  evidence_en:
  - linear algebra, such as the representation of a vector as linear combinations of an orthonormal basis [III.37], or as
    linear combinations of eigenvectors [I.3 §4.3] of
- target: section-article-i-3-some-fundamental-mathematical-definitions-5-6-holomorphic-functions-bc85223
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Fourier Transform to Holomorphic Functions (I.3 §5.6); 1 occurrence(s) are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 228
  count: 1
  evidence_en:
  - 'Taylor series expansion of a holomorphic function [I.3 §5.6]. If f is holomorphic on the closed unit disk { z ∈ C : |
    z | ⩽ 1 } , then one can write'
- target: concept-linear-operators
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Fourier Transform to Linear Operators and Their Properties (III.50); 1 occurrence(s)
    are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 227
  count: 1
  evidence_en:
  - or as linear combinations of eigenvectors [I.3 §4.3] of a matrix or linear operator [III.50]. For a more complicated example,
    let us fix a positive
- target: field-operator-algebras
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Fourier Transform to Operator Algebras (1 aggregated occurrence).
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 230
  count: 1
- target: result-additive-number-theory
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Fourier Transform to Problems and Results in Additive Number Theory (V.27); 1 occurrence(s)
    are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 230
  count: 1
  evidence_en:
  - distribution [III.71 §5]; one can even use such methods to establish vinogradov’s theorem [V.27], that every sufficiently
    large odd number is the sum of three
- target: field-representation-theory
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Fourier Transform to Representation Theory (IV.9); 1 occurrence(s) are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 227
  count: 1
  evidence_en:
  - tool in the study of groups, and more precisely in the representation theory [IV.9] of groups, which concerns different
    ways in which a group can be regarded
- target: concept-special-functions
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Fourier Transform to Special Functions (III.85); 1 occurrence(s) are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 230
  count: 1
  evidence_en:
  - as well as expansions of functions in terms of special polynomials [III.85] such as orthogonal polynomials or spherical
    harmonics [III.87].
- target: concept-spectrum
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Fourier Transform to The Spectrum (III.86); 1 occurrence(s) are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 230
  count: 1
  evidence_en:
  - waves by (generalized) eigenfunctions of that operator. This leads to the subject of spectral theory [III.86] and functional
    calculus; one can also study the alge-
- target: concept-spherical-harmonics
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Fourier Transform to Spherical Harmonics (III.87); 1 occurrence(s) are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 230
  count: 1
  evidence_en:
  - polynomials [III.85] such as orthogonal polynomials or spherical harmonics [III.87]. The Fourier transform decomposes
    a function ex-
- target: section-concept-probability-distributions-5-the-normal-distribution-and-the-central-limit-th-f28336a
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Fourier Transform to The Normal Distribution and the Central Limit Theorem (III.71
    §5); 1 occurrence(s) are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 230
  count: 1
  evidence_en:
  - random variables will eventually resemble a gaussian distribution [III.71 §5]; one can even use such methods to establish
    vinogradov’s theorem [V.27], that
- target: concept-transforms
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Fourier Transform to Transforms (III.91); 1 occurrence(s) are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 230
  count: 1
  evidence_en:
  - or the Mellin transform (for more about other transforms, see the article transforms [III.91]), which are very similar
    algebraically to the Fourier transform and
- target: concept-trigonometric-functions
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Fourier Transform to Trigonometric Functions (III.92); 1 occurrence(s) are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 227
  count: 1
  evidence_en:
  - tant examples is a decomposition into the trigonometric functions [III.92] sin (nx) and cos (nx) . They are also often
    related to physical concepts such as fre-
- target: application-wavelet-applications
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Fourier Transform to Wavelets and Applications (VII.3); 1 occurrence(s) are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 230
  count: 1
  evidence_en:
  - to some variants of the Fourier transform, such as wavelet transforms [VII.3], which are better suited to a number of
    problems in applied and computational
math_content_version: 0.5.0
source_catalog_id: concept-fourier-transform
definition_count: 6
theory_statement_count: 18
formula_count: 65
concept_marker_count: 37
expanded_reference_count: 16
formula_confidence:
  medium: 6
  high: 52
  low: 7
---

# Fourier Transform

> 中文：**傅里叶变换**

## Overview

Fourier Transform is presented as a central concept associated with Analysis. The knowledge card records its mathematical role, motivating questions, representative structure, and links to neighboring topics.

## Knowledge-map coordinates

- Type: **Mathematical concept**
- Branch: **Analysis**
- Source location: **III.27**
- Printed page: **204**
- PDF page: **227**
- Author: **Terence Tao**

## Guiding questions

- Does a limit exist?
- Can error be controlled?
- What does the spectrum of a function or operator reveal?

## Direct connections

- **belongs to** → **Analysis**: Fourier Transform belongs to Analysis.
- **is efficiently implemented by** → **Fast Fourier Transform**: Fourier Transform is efficiently implemented by Fast Fourier Transform.
- **is a prerequisite for** → **Wavelets**: Fourier Transform is a prerequisite for Wavelets.
- **helps solve** → **Heat Equation**: Fourier Transform helps solve Heat Equation.
- **is used by** → **Probability Distributions**: Fourier Transform is used by Probability Distributions.
- **book cross-reference** → **Eigenvalues and Eigenvectors**: The source explicitly points from Fourier Transform to Eigenvalues and Eigenvectors (1 aggregated occurrence).
- **book cross-reference** → **Function Spaces**: The source explicitly points from Fourier Transform to Function Spaces (1 aggregated occurrence).
- **book cross-reference** → **Groups**: The source explicitly points from Fourier Transform to Groups (1 aggregated occurrence).
- **book cross-reference** → **Harmonic Analysis**: The source explicitly points from Fourier Transform to Harmonic Analysis (1 aggregated occurrence).
- **book cross-reference** → **Hilbert Spaces**: The source explicitly points from Fourier Transform to Hilbert Spaces (1 aggregated occurrence).
- **book cross-reference** → **Holomorphic Functions**: The source explicitly points from Fourier Transform to Holomorphic Functions (1 aggregated occurrence).
- **book cross-reference** → **Linear Operators and Their Properties**: The source explicitly points from Fourier Transform to Linear Operators and Their Properties (1 aggregated occurrence).
- **book cross-reference** → **Operator Algebras**: The source explicitly points from Fourier Transform to Operator Algebras (1 aggregated occurrence).
- **book cross-reference** → **Problems and Results in Additive Number Theory**: The source explicitly points from Fourier Transform to Problems and Results in Additive Number Theory (1 aggregated occurrence).
- **book cross-reference** → **Representation Theory**: The source explicitly points from Fourier Transform to Representation Theory (1 aggregated occurrence).
- **book cross-reference** → **Special Functions**: The source explicitly points from Fourier Transform to Special Functions (1 aggregated occurrence).
- **book cross-reference** → **Spectrum**: The source explicitly points from Fourier Transform to Spectrum (1 aggregated occurrence).
- **book cross-reference** → **Spherical Harmonics**: The source explicitly points from Fourier Transform to Spherical Harmonics (1 aggregated occurrence).
- **book cross-reference** → **The Normal Distribution and the Central Limit Theorem**: The source explicitly points from Fourier Transform to The Normal Distribution and the Central Limit Theorem (1 aggregated occurrence).
- **book cross-reference** → **Transforms**: The source explicitly points from Fourier Transform to Transforms (1 aggregated occurrence).
- **book cross-reference** → **Trigonometric Functions**: The source explicitly points from Fourier Transform to Trigonometric Functions (1 aggregated occurrence).
- **book cross-reference** → **Wavelets and Applications**: The source explicitly points from Fourier Transform to Wavelets and Applications (1 aggregated occurrence).

## Provenance and scope

This is an original structural synopsis based on the source hierarchy, page coordinates, and explicit cross-references. It is not a reproduction or paragraph-by-paragraph translation of the book.

<!-- MATH-CONTENT:START -->

# The Fourier Transform: complete mathematical theory card

> 中文: **傅里叶变换**

## Source and coverage

- **Source location:** III.27
- **Branch:** analysis
- **Definition statements:** 6
- **Theory statements:** 18
- **Formulae:** 65
- **Concept markers:** 37
- **Explicit references:** 16

## Rigorous definitions and definitional statements

### D1. even

- **Chinese term:** even
- **Evidence:** PDF p.227-231; confidence `high`

For instance, f is called even if f(- x) = f(x) for every x, and it is called odd if f(- x) = - f(x) for every x.

### D2. harmonic of order

- **Chinese term:** order的harmonic
- **Evidence:** PDF p.227-231; confidence `medium`

If f is such a function and j is an integer between 0 and n - 1, then we say that f is a harmonic of order j if it has the following property.

### D3. n - 1 ∑ f j (z) = 1 f(ω k z)ω - jk

- **Chinese term:** N - 1 ∑ f j (z) = 1 f(ω K z)ω - jk
- **Evidence:** PDF p.227-231; confidence `medium`

If we define n - 1 ∑ f j (z) = 1 f(ω k z)ω - jk, n k = 0 then it is a simple exercise to prove that n - 1 ∑ f j (z) f(z) = j = 0 j ω - jk = n if k = 0 for every z (use the fact that and 0 otherwise), and that f j (ωz) = ω j f j (z) for every z.

### D4. Pontryagin

- **Chinese term:** Pontryagin
- **Evidence:** PDF p.227-231; confidence `medium`

The group Z is known as the Pontryagin dual of T.

### D5. Fourier transform

- **Chinese term:** 傅里叶变换
- **Evidence:** PDF p.227-231; confidence `medium`

These notational differences have some minor benefits and drawbacks, but they are all equivalent to each other. where R d f(x) e - 2 π i x · ξ d x. f(ξ) ˆ = The function f(ξ) ˆ is known as the Fourier transform of f, and the second formula is known as the Fourier inversion formula.

### D6. Fourier transform

- **Chinese term:** 傅里叶变换
- **Evidence:** PDF p.227-231; confidence `medium`

This relationship means that the Fourier transform controls certain correlations of a function with itself and with other functions, which makes the Fourier transform an important tool in understanding the randomness and uniform distribution properties of various objects in probability theory, harmonic analysis, and number theory.


## Formulae and mathematical expressions

Formulae are transcribed from the PDF math fonts, script positions, and layout into Markdown LaTeX. Each item retains its Unicode source transcription, page, and confidence; `low` and `medium` items should be checked against the source page. Formula candidates that are incomplete or contain mixed prose are retained as plain-text source fragments instead of being sent to the math renderer.

### F1. mathematical-expression · PDF p.227 · `medium`

$$
\iota : x \mapsto x
$$

- **Source transcription:** `ι : x ↦x`
- **Context:** real line: one is the identity map ι : x ↦x and the
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F2. mathematical-expression · PDF p.227 · `medium`

$$
\rho : x \mapsto -x
$$

- **Source transcription:** `ρ : x ↦-x`
- **Context:** other is the reflection ρ : x ↦-x. Now any transfor-
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F3. definition · PDF p.227 · `high`

$$
g(x) = f (\phi (x))
$$

- **Source transcription:** `g(x) = f (φ(x))`
- **Context:** tion of the functions defined on the real line: given a function f, the transformed function is the function transformed function is just f(x), while if φ = ρ then it is f(-x). If f is either even or odd, then both the
- **Transcription note:** clean mathematical typography

### F4. definition · PDF p.227 · `high`

$$
\phi = \iota
$$

- **Source transcription:** `φ = ι`
- **Context:** tion of the functions defined on the real line: given a function f, the transformed function is the function transformed function is just f(x), while if φ = ρ then it is f(-x). If f is either even or odd, then both the
- **Transcription note:** clean mathematical typography

### F5. mathematical-expression · PDF p.227 · `medium`

$$
f(-x)
$$

- **Source transcription:** `f(-x)`
- **Context:** it is f(-x). If f is either even or odd, then both the
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F6. definition · PDF p.227 · `high`

$$
f(-x) = f(x)
$$

- **Source transcription:** `f(-x) = f(x)`
- **Context:** f is called even if f(-x) = f(x) for every x, and it
- **Transcription note:** clean mathematical typography

### F7. definition · PDF p.227 · `high`

$$
f(-x) = -f(x)
$$

- **Source transcription:** `f(-x) = -f(x)`
- **Context:** is called odd if f(-x) = -f(x) for every x. Further-
- **Transcription note:** clean mathematical typography

### F8. equation-or-identity · PDF p.227 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
f(x) = x^{3} + 3x^{2} + 3x +
```

- **Source transcription:** `f(x) = x3+ 3x2+ 3x +`
- **Context:** the function f(x) = x3+ 3x2+ 3x + 1 is neither even
- **Transcription note:** expression appears truncated

### F9. mathematical-expression · PDF p.227 · `high`

$$
(x) + f
$$

- **Source transcription:** `(x) + f`
- **Context:** nor odd, but it can be written as fe(x) + fo(x), where
- **Transcription note:** clean mathematical typography

### F10. equation-or-identity · PDF p.227 · `high`

$$
f_{e}(x) = 3x^{2} + 1 \text{and} f_{o}(x) = x^{3} + 3x
$$

- **Source transcription:** `fe(x) = 3x2+ 1 and fo(x) = x3+ 3x`
- **Context:** the function f(x) = x3+ 3x2+ 3x + 1 is neither even nor odd, but it can be written as fe(x) + fo(x), where function f, the decomposition is unique and is given by the formulas
- **Transcription note:** clean mathematical typography

### F11. equation-or-identity · PDF p.227 · `high`

$$
f_{e}(x) =\frac{1}{2}(f(x) + f(-x))
$$

- **Source transcription:** `fe(x) =12(f(x) + f(-x))`
- **Context:** function f, the decomposition is unique and is given by the formulas and fo(x) =1
- **Transcription note:** clean mathematical typography

### F12. equation-or-identity · PDF p.227 · `high`

$$
f (\omega z) = \omega ^{j}f (z)
$$

- **Source transcription:** `f (ωz) = ωjf (z)`
- **Context:** positive power of ω gives 1). Then f (ωz) = ωjf (z)
- **Transcription note:** clean mathematical typography

### F13. equation-or-identity · PDF p.227 · `high`

$$
f_{o}(x) =\frac{1}{2}(f(x) -f(-x)).
$$

- **Source transcription:** `fo(x) =12(f(x) -f(-x)).`
- **Context:** 2(f(x) + f(-x)) and III. Mathematical Concepts
- **Transcription note:** clean mathematical typography

### F14. definition · PDF p.228 · `high`

$$
f_{j}(z) =1^{n - 1}
$$

- **Source transcription:** `fj(z) =1n-1`
- **Context:** which again turns out to be unique. If we define zero very quickly and it is easy to show that the Fourier f(ωkz)ω-jk, series
- **Transcription note:** clean mathematical typography

### F15. equation-or-identity · PDF p.228 · `high`

$$
f (n)z_{n =-\infty}^{n}
$$

- **Source transcription:** `n=-∞f (n)z^n`
- **Context:** n=-∞f (n)z^n converges. The issue becomes
- **Transcription note:** clean mathematical typography

### F16. equation-or-identity · PDF p.228 · `high`

$$
f(\omega _{k = 0}^{k}z)\omega ^{- jk},
$$

- **Source transcription:** `k=0f(ωkz)ω-jk,`
- **Context:** \sum fj(z) =1 merely continuous). Then one must be careful to specthen it is a simple exercise to prove that
- **Transcription note:** clean mathematical typography

### F17. equation-or-identity · PDF p.228 · `high`

$$
f(z) =^{n j = - 0 1} f^{j}(z)_{j}\omega ^{- jk} = n \text{if} k = 0
$$

- **Source transcription:** `f(z) =nj=-01fj(z)jω-jk = n if k = 0`
- **Context:** then it is a simple exercise to prove that ify the precise sense in which the series converges. for every z (use the fact that The group of symmetries associated with this ver-
- **Transcription note:** clean mathematical typography

### F18. equation-or-identity · PDF p.228 · `high`

$$
f_{j}(\omega z) = \omega ^{j}f_{j}(z)
$$

- **Source transcription:** `fj(ωz) = ωjfj(z)`
- **Context:** and 0 otherwise), and that fj(ωz) = ωjfj(z) for every
- **Transcription note:** clean mathematical typography

### F19. mathematical-expression · PDF p.228 · `high`

$$
1, \omega,..., \omega ^{n - 1}
$$

- **Source transcription:** `1, ω,..., ωn-1`
- **Context:** 1, ω,..., ωn-1, or the cyclic group of order n. The root
- **Transcription note:** clean mathematical typography

### F20. mathematical-expression · PDF p.228 · `medium`

$$
\pi j/n.
$$

- **Source transcription:** `πj/n.`
- **Context:** ωjis associated with the rotation of the complex plane important here as well, namely the additive group Z of all integers. If we take two of our basic symmetric func- Now let us consider infinite groups. Let f be a
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F21. mathematical-expression · PDF p.228 · `high`

$$
z^{m + n}
$$

- **Source transcription:** `zm+n`
- **Context:** obtain the function zm+n, so the map n →znis an iso-
- **Transcription note:** clean mathematical typography

### F22. mathematical-expression · PDF p.228 · `high`

$$
n \to z^{n}
$$

- **Source transcription:** `n →zn`
- **Context:** obtain the function zm+n, so the map n →znis an iso-
- **Transcription note:** clean mathematical typography

### F23. equation-or-identity · PDF p.228 · `high`

$$
{z \in \mathbb{C} : |z| = 1}
$$

- **Source transcription:** `{z ∈C : |z| = 1}`
- **Context:** {z ∈C : |z| = 1}. To avoid technical issues we shall
- **Transcription note:** clean mathematical typography

### F24. equation-or-identity · PDF p.228 · `high`

$$
f (z) = cz^{n}
$$

- **Source transcription:** `f (z) = czn`
- **Context:** f (z) = cznfor some integer n and some constant
- **Transcription note:** clean mathematical typography

### F25. definition · PDF p.228 · `high`

$$
\omega = e^{2 \pi i /n}
$$

- **Source transcription:** `ω = e2πi/n`
- **Context:** c, then f will have rotational symmetry of order n. related areas of harmonic analysis, the most important Fourier transform is defined on the Euclidean space Rd. all complex numbers z. After our earlier examples, it
- **Transcription note:** clean mathematical typography

### F26. definition · PDF p.228 · `high`

$$
f(\omega z) = f(z)
$$

- **Source transcription:** `f(ωz) = f(z)`
- **Context:** c, then f will have rotational symmetry of order n. related areas of harmonic analysis, the most important Fourier transform is defined on the Euclidean space Rd. all complex numbers z. After our earlier examples, it
- **Transcription note:** clean mathematical typography

### F27. mathematical-expression · PDF p.228 · `high`

$$
f :\mathbb{R}^{d} \to \mathbb{C}
$$

- **Source transcription:** `f : Rd→C`
- **Context:** Among all functions f : Rd→C, the ones considered to
- **Transcription note:** clean mathematical typography

### F28. equation-or-identity · PDF p.228 · `high`

$$
f(x) = c_{\xi}
$$

- **Source transcription:** `f(x) = cξ`
- **Context:** be “basic” are the plane waves f(x) = cξe2πix·ξ, where
- **Transcription note:** clean mathematical typography

### F29. mathematical-expression · PDF p.228 · `high`

$$
\xi \in \mathbb{R}^{d}
$$

- **Source transcription:** `ξ ∈Rd`
- **Context:** ξ ∈Rdis a vector (known as the frequency of the plane
- **Transcription note:** clean mathematical typography

### F30. transform · PDF p.228 · `high`

$$
f(z) =_{n =-\infty} f(n)z^{n},
$$

- **Source transcription:** `f(z) =n=-∞f(n)z^n,`
- **Context:** ∞ \sum Notice that sets of the form Hλ = {x : x · ξ = λ} are where the numbers f(n)^, called the Fourier coefficients
- **Transcription note:** clean mathematical typography

### F31. equation-or-identity · PDF p.228 · `high`

$$
H_{\lambda} = {x : x \cdot \xi = \lambda }
$$

- **Source transcription:** `Hλ = {x : x · ξ = λ}`
- **Context:** Notice that sets of the form Hλ = {x : x · ξ = λ} are
- **Transcription note:** clean mathematical typography

### F32. mathematical-expression · PDF p.228 · `high`

$$
H_{\lambda + 2 \pi}.
$$

- **Source transcription:** `Hλ+2π.`
- **Context:** f on Hλ is always equal to the value taken on Hλ+2π.
- **Transcription note:** clean mathematical typography

### F33. equation-or-identity · PDF p.228 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
f(n)^ =
```

- **Source transcription:** `f(n)^ =`
- **Context:** f on Hλ is always equal to the value taken on Hλ+2π. f(eiθ)e-inθdθ. This explains the name “plane waves.” It turns out that 2π
- **Transcription note:** expression appears truncated

### F34. mathematical-expression · PDF p.228 · `high`

$$
f(e^{i \theta} )e^{- i n\theta} d\theta.
$$

- **Source transcription:** `f(eiθ)e-inθdθ.`
- **Context:** 2π f on Hλ is always equal to the value taken on Hλ+2π. f(n)^ = This explains the name “plane waves.” It turns out that
- **Transcription note:** clean mathematical typography

### F35. inequality · PDF p.228 · `high`

$$
{z \in \mathbb{C} : |z| \le 1}
$$

- **Source transcription:** `{z ∈C : |z| ⩽1}`
- **Context:** {z ∈C : |z| ⩽1}, then one can write
- **Transcription note:** clean mathematical typography

### F36. equation-or-identity · PDF p.228 · `high`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
f(x) = f(\xi )^ e^{2 \pi i x \cdot \xi} d\xi,
```

- **Source transcription:** `f(x) =f(ξ)^e2πix·ξdξ,`
- **Context:** ∞ n=-∞f (n)z^n converges. The issue becomes Rd
- **Transcription note:** clean mathematical typography

### F37. definition · PDF p.228 · `high`

$$
f(z) =_{n = 0}
$$

- **Source transcription:** `f(z) =n=0`
- **Context:** \sum anzn, 1. In some texts, the Fourier transform is defined slightly difwhere the Taylor coefficient an is given by the formula
- **Transcription note:** clean mathematical typography

### F38. mathematical-expression · PDF p.228 · `medium`

$$
f(z)
$$

- **Source transcription:** `f(z)`
- **Context:** where the Taylor coefficient an is given by the formula ferently, with factors such as 2π and -1 being moved to other places. These notational differences have some minor benefits and an =
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F39. equation-or-identity · PDF p.228 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
a_{n} =
```

- **Source transcription:** `an =`
- **Context:** f(z) places. These notational differences have some minor benefits and zn+1 dz. drawbacks, but they are all equivalent to each other.
- **Transcription note:** expression appears truncated

### F40. equation-or-identity · PDF p.228 · `high`

$$
z_{| z |= 1 n + 1} dz.
$$

- **Source transcription:** `|z|=1zn+1 dz.`
- **Context:** places. These notational differences have some minor benefits and an = ∞ n=-∞f (n)z^n converges. The issue becomes
- **Transcription note:** clean mathematical typography

### F41. transform · PDF p.229 · `high`

$$
f(x)_{\mathbb{R} d}e^{- 2 \pi i x \cdot \xi} dx.
$$

- **Source transcription:** `Rd f(x)e-2πix·ξ dx.`
- **Context:** where f(ξ)^ = The function f(ξ)^ is known as the Fourier transform
- **Transcription note:** clean mathematical typography

### F42. transform · PDF p.229 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
f(\xi )^ =
```

- **Source transcription:** `f(ξ)^ =`
- **Context:** where Rd f(x)e-2πix·ξ dx. The function f(ξ)^ is known as the Fourier transform of f, and the second formula is known as the Fourier
- **Transcription note:** expression appears truncated

### F43. mathematical-expression · PDF p.229 · `high`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
f(\xi )^ e^{2 \pi i x \cdot \xi} d\xi
```

- **Source transcription:** `f(ξ)^e2πix·ξdξ`
- **Context:** of plane waves, and the Laplacian has a very simple effect on each plane wave. To be explicit about it, Δf(x) = Δ Rd
- **Transcription note:** clean mathematical typography

### F44. equation-or-identity · PDF p.229 · `high`

$$
\Delta f(x) = \Delta
$$

- **Source transcription:** `Δf(x) = Δ`
- **Context:** effect on each plane wave. To be explicit about it, f(ξ)^e2πix·ξdξ Rd f(ξ)^Δe2πix·ξdξ
- **Transcription note:** clean mathematical typography

### F45. mathematical-expression · PDF p.229 · `high`

$$
f(\xi )^ \Delta e^{2 \pi i x \cdot \xi} d\xi
$$

- **Source transcription:** `f(ξ)^Δe2πix·ξdξ`
- **Context:** Δf(x) = Δ Rd =
- **Transcription note:** clean mathematical typography

### F46. mathematical-expression · PDF p.229 · `high`

$$
(_{\mathbb{R} d}-4\pi ^{2}|\xi |^{2}) ^f(\xi )e^{2 \pi i x \cdot \xi} d\xi,
$$

- **Source transcription:** `Rd(-4π2|ξ|2) ^f(ξ)e2πix·ξ dξ,`
- **Context:** = Rd which gives us a formula for the Laplacian of a gen-
- **Transcription note:** clean mathematical typography

### F47. transform · PDF p.229 · `high`

$$
\Delta f(x) = \Delta f(\xi )e^{2 \pi i x \cdot \xi} d\xi.
$$

- **Source transcription:** `Δf(x) =Δf(ξ)e2πix·ξdξ.`
- **Context:** plane waves. But any such representation is unique, and the Fourier inversion formula tells us that Rd Therefore,
- **Transcription note:** clean mathematical typography

### F48. definition · PDF p.229 · `high`

$$
\Delta f(\xi ) = (-4\pi ^{2}|\xi |^{2})f(\xi ),
$$

- **Source transcription:** `Δf(ξ) = (-4π2|ξ|2)f(ξ),`
- **Context:** Rd Therefore, a fact that can also be derived directly from the definition of the Fourier transform using integration by
- **Transcription note:** clean mathematical typography

### F49. equation-or-identity · PDF p.229 · `high`

$$
\Delta f(x) =_{j = 1} \partial x\partial ^{2}f_{2}
$$

- **Source transcription:** `Δf(x) =j=1∂x∂2f2`
- **Context:** d \sum where we think of the vector x in coordinate form, x = (x1,..., xd), and of f as a function f(x1,..., xd) of d
- **Transcription note:** clean mathematical typography

### F50. mathematical-expression · PDF p.229 · `high`

$$
-4\pi ^{2}|\xi |^{2}
$$

- **Source transcription:** `-4π2|ξ|2`
- **Context:** the multiplier -4π2|ξ|2. The quantity -4π2|ξ|2can be
- **Transcription note:** clean mathematical typography

### F51. mathematical-expression · PDF p.229 · `high`

$$
(x_{1},..., x_{d})
$$

- **Source transcription:** `(x1,..., xd)`
- **Context:** j=1 where we think of the vector x in coordinate form, x = real variables. To avoid technicalities let us consider only those functions that are smooth enough for the
- **Transcription note:** clean mathematical typography

### F52. mathematical-expression · PDF p.229 · `high`

$$
f(x_{1},..., x_{d}) of d
$$

- **Source transcription:** `f(x1,..., xd) of d`
- **Context:** j=1 where we think of the vector x in coordinate form, x = real variables. To avoid technicalities let us consider only those functions that are smooth enough for the
- **Transcription note:** clean mathematical typography

### F53. equation-or-identity · PDF p.229 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
f(x) =
```

- **Source transcription:** `f(x) =`
- **Context:** wave such as f(x) = e2πix·ξ, there is a very simple
- **Transcription note:** expression appears truncated

### F54. equation-or-identity · PDF p.229 · `high`

$$
\Delta e^{2 \pi i x \cdot \xi} = -4\pi ^{2}|\xi |^{2}e^{2 \pi i x \cdot \xi}.
$$

- **Source transcription:** `Δe2πix·ξ= -4π2|ξ|2e2πix·ξ.`
- **Context:** wave such as f(x) = e2πix·ξ, there is a very simple relationship: That is, the effect of the Laplacian on the plane wave e2πix·ξis to multiply it by the scalar -4π2|ξ|2. In
- **Transcription note:** clean mathematical typography

### F55. equation-or-identity · PDF p.229 · `high`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
\Delta ^{n}f(\xi ) = (-4\pi ^{2}|\xi |^{2})^{n} ^f(\xi )
```

- **Source transcription:** `Δnf(ξ) = (-4π2|ξ|2)n ^f(ξ)`
- **Context:** the above formula to compute higher powers of the Laplacian: \int for n = 0, 1, 2,....
- **Transcription note:** clean mathematical typography

### F56. equation-or-identity · PDF p.229 · `high`

$$
n = 0, 1, 2,....
$$

- **Source transcription:** `n = 0, 1, 2,....`
- **Context:** Δnf(ξ) = (-4π2|ξ|2)n ^f(ξ) \int Indeed, we are now in a position to develop more general functions of the Laplacian. For instance, we can
- **Transcription note:** clean mathematical typography

### F57. equation-or-identity · PDF p.229 · `high`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
-\Delta f(\xi ) = 2\pi |\xi |f(\xi ).^
```

- **Source transcription:** `-Δf(ξ) = 2π|ξ|f(ξ).^`
- **Context:** -Δf(ξ) = 2π|ξ|f(ξ).^
- **Transcription note:** clean mathematical typography

### F58. equation-or-identity · PDF p.229 · `high`

$$
-\Delta f(\xi ) = 2\pi |\xi |f(\xi ).
$$

- **Source transcription:** `-Δf(ξ) = 2π|ξ|f(ξ).`
- **Context:** take a square root as follows: \int This leads to the theory of fractional differential operators (which are in turn a special case of pseudodiffer-
- **Transcription note:** clean mathematical typography

### F59. mathematical-expression · PDF p.229 · `high`

$$
(\mathbb{R}^{d})^{\ast}
$$

- **Source transcription:** `(Rd)∗`
- **Context:** be (Rd)∗, the dual vector space to Rd. But this subtlety is not too
- **Transcription note:** clean mathematical typography

### F60. mathematical-expression · PDF p.230 · `medium`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
(f (x), g(x)) \mapsto
```

- **Source transcription:** `(f (x), g(x)) ↦`
- **Context:** of the pointwise product operation (f (x), g(x)) ↦
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F61. equation-or-identity · PDF p.230 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
|_{\mathbb{R} d}f (x)|^{2} dx =
```

- **Source transcription:** `Rd |f (x)|2 dx =`
- **Context:** type is the Plancherel identity, of a plane wave is replaced by the notion of a char- Rd | ^f(ξ)|2 dξ, acter (if the group is Abelian) or a representation (if
- **Transcription note:** expression appears truncated

### F62. transform · PDF p.230 · `high`

$$
|_{\mathbb{R} d} ^f(\xi )|^{2} d\xi,
$$

- **Source transcription:** `Rd | ^f(ξ)|2 dξ,`
- **Context:** of a plane wave is replaced by the notion of a char- Rd |f (x)|2 dx = acter (if the group is Abelian) or a representation (if which shows that the L2-norm of a Fourier transform is
- **Transcription note:** clean mathematical typography

### F63. mathematical-expression · PDF p.230 · `high`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
f(\xi )^ g(\xi )^ e^{2 \pi i x \cdot \xi} d\xi.
```

- **Source transcription:** `f(ξ)^g(ξ)^e2πix·ξdξ.`
- **Context:** important series expansions, notably Dirichlet series, as well as expansions of functions in terms of special Rd f (y)g(x -y) dy = polynomials [III.85] such as orthogonal polynomials
- **Transcription note:** clean mathematical typography

### F64. equation-or-identity · PDF p.230 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
f (y)g(x_{\mathbb{R} d} -y) dy =
```

- **Source transcription:** `Rd f (y)g(x -y) dy =`
- **Context:** as well as expansions of functions in terms of special f(ξ)^g(ξ)^e2πix·ξdξ. polynomials [III.85] such as orthogonal polynomials Rd
- **Transcription note:** expression appears truncated

### F65. transform · PDF p.230 · `high`

$$
f \ast g(x) =_{\mathbb{R} d} f(y)g(x -y) dy
$$

- **Source transcription:** `f ∗g(x) =Rd f(y)g(x -y) dy`
- **Context:** This formula allows one to analyze the convolution The Fourier transform decomposes a function exactly into many components, each of which has a precise frequency. In some applications it is more useful
- **Transcription note:** clean mathematical typography


## Theorems, propositions, and theory statements

### T1. Formula / identity · PDF p.227-231 · `medium`

We have a group of two transformations of the real line: one is the identity map ι : x ↦ x and the other is the reflection ρ : x ↦- x.

### T2. Formula / identity · PDF p.227-231 · `medium`

In fact, inspired by this, we can give a general formula for a decomposition of f into harmonics, which again turns out to be unique.

### T3. Formula / identity · PDF p.227-231 · `medium`

Indeed, one can write ∞ ∑ f(n)z ˆ n, f(z) = n =-∞ where the numbers f(n) ˆ, called the Fourier coefficients of f at the frequencies n, are given by the formula 2 π f(e i θ) e - i nθ d θ. f(n) ˆ = 2 π This formula can be thought of as the limiting case n → ∞ of the previous decomposition, restricted to the unit circle.

### T4. Formula / identity · PDF p.227-231 · `medium`

If f is holomorphic on the closed unit disk {z ∈ C : | z | ⩽ 1}, then one can write ∞ ∑ a n z n, f(z) = n = 0 where the Taylor coefficient a n is given by the formula f(z) a n = z n + 1 d z.

### T5. Formula / identity · PDF p.227-231 · `medium`

These notational differences have some minor benefits and drawbacks, but they are all equivalent to each other. where R d f(x) e - 2 π i x · ξ d x. f(ξ) ˆ = The function f(ξ) ˆ is known as the Fourier transform of f, and the second formula is known as the Fourier inversion formula.

### T6. Formula / identity · PDF p.227-231 · `medium`

Given a function f : R d → C, its Laplacian Δ f is defined by the formula d ∑ ∂ 2 f Δ f(x) =, ∂x 2 j j = 1 where we think of the vector x in coordinate form, x = (x 1,..., x d), and of f as a function f(x 1,..., x d) of d real variables.

### T7. Formula / identity · PDF p.227-231 · `medium`

To avoid technicalities let us consider only those functions that are smooth enough for the above formula to make sense without any difficulty.

### T8. Formula / identity · PDF p.227-231 · `medium`

To be explicit about it, f(ξ) ˆ e 2 π i x · ξ d ξ Δ f(x) = Δ R d f(ξ) ˆ Δ e 2 π i x · ξ d ξ = R d R d (- 4 π 2 | ξ | 2) ˆ f(ξ) e 2 π i x · ξ d ξ, = which gives us a formula for the Laplacian of a general function.

### T9. Formula / identity · PDF p.227-231 · `medium`

This formula represents Δ f as a superposition of plane waves.

### T10. Formula / identity · PDF p.227-231 · `medium`

But any such representation is unique, and the Fourier inversion formula tells us that Δ f(ξ) e 2 π i x · ξ d ξ. Δ f(x) = R d Therefore, Δ f(ξ) = (- 4 π 2 | ξ | 2) f(ξ), ˆ a fact that can also be derived directly from the definition of the Fourier transform using integration by parts.

### T11. Formula / identity · PDF p.227-231 · `medium`

This identity shows that the Fourier transform diagonalizes the Laplacian: the operation of taking the Laplacian, when viewed using the Fourier transform, is nothing more than multiplication of a function F(ξ) by the multiplier - 4 π 2 | ξ | 2.

### T12. Formula / identity · PDF p.227-231 · `medium`

For instance, we can iterate the above formula to compute higher powers of the Laplacian: Δ n f(ξ) = (- 4 π 2 | ξ | 2) n ˆ f(ξ) ∫ for n = 0, 1, 2,....

### T13. Formula / identity · PDF p.227-231 · `medium`

One particularly important and striking estimate of this type is the Plancherel identity, R d | f (x) | 2 d x = R d | ˆ f(ξ) | 2 d ξ, which shows that the L 2 -norm of a Fourier transform is actually equal to the L 2 -norm of the original function.

### T14. Formula / identity · PDF p.227-231 · `medium`

A variant of the Plancherel identity is the convolution formula : f(ξ) ˆ g(ξ) ˆ e 2 π i x · ξ d ξ.

### T15. Formula / identity · PDF p.227-231 · `medium`

R d f (y)g(x - y) d y = R d This formula allows one to analyze the convolution f ∗ g(x) = R d f(y)g(x - y) d y of two functions f and g in terms of their Fourier transforms; in particular, if the Fourier coefficients of f or g are small, then we expect the convolution f ∗ g to be small as well.

### T16. Theorem · PDF p.227-231 · `high`

For instance, one can pursue the above ideas to establish the central limit theorem, which asserts that the sum of many independent random variables will eventually resemble a gaussian distribution [III.71 §5]; one can even use such methods to establish vinogradov’s theorem [V.27], that every sufficiently large odd number is the sum of three primes.

### T17. Theory statement · PDF p.227-231 · `medium`

Such decompositions can have the advantage of being less constrained by the uncertainty principle, which asserts that it is impossible for both a function and its Fourier transform to be concentrated in very small regions of R d.

### T18. Theory statement · PDF p.227-231 · `medium`

The uncertainty principle, being fundamental to quantum mechanics, also connects the Fourier transform to mathematical physics, and in particular to the connections between classical and quantum physics, which can be studied rigorously using the methods of geometric quantization and microlocal analysis.


## Mathematical concept inventory

- **Terence Tao — Terence Tao** · PDF p.227
- **even — even** · PDF p.227
- **odd — odd** · PDF p.227
- **superposition — superposition** · PDF p.227
- **scalar multiples — scalar multiples** · PDF p.227
- **harmonic of order — order的harmonic** · PDF p.227
- **smooth — smooth** · PDF p.228
- **Pontryagin — Pontryagin** · PDF p.228
- **dual — dual** · PDF p.228
- **plane waves — plane waves** · PDF p.228
- **frequency — frequency** · PDF p.228
- **amplitude — amplitude** · PDF p.228
- **Fourier coefficients — Fourier coefficients** · PDF p.228
- **frequencies — frequencies** · PDF p.228
- **Taylor coefficient — Taylor coefficient** · PDF p.228
- **Fourier transform — 傅里叶变换** · PDF p.229
- **Fourier — Fourier** · PDF p.229
- **inversion formula — inversion 公式** · PDF p.229
- **generalized — generalized** · PDF p.229
- **diagonalizes — diagonalizes** · PDF p.229
- **multiplier — multiplier** · PDF p.229
- **energy level — 能量 level** · PDF p.229
- **Fourier multiplier — Fourier multiplier** · PDF p.229
- **pseudodiffer- — pseudodiffer** · PDF p.229
- **ential operators — ential 算子** · PDF p.229
- **estimates — 估计** · PDF p.230
- **paraproducts — paraproducts** · PDF p.230
- **Plancherel identity — Plancherel identity** · PDF p.230
- **char- — char** · PDF p.230
- **acter — acter** · PDF p.230
- **representation — 表示** · PDF p.230
- **equal — 相等** · PDF p.230
- **convolution formula — convolution 公式** · PDF p.230
- **convolution — convolution** · PDF p.230
- **correlations — correlations** · PDF p.230
- **uncertainty principle — uncertainty 原理** · PDF p.230
- **n - 1 ∑ f j (z) = 1 f(ω k z)ω - jk — N - 1 ∑ f j (z) = 1 f(ω K z)ω - jk** · PDF p.227

## Expanded source cross-references

### R1. Groups (I.3 §2.1)

- **Chinese title:** Groups
- **Graph node:** `section-article-i-3-some-fundamental-mathematical-definitions-2-1-groups-0aca589`
- **Occurrences:** 1
- **Evidence PDF pages:** 227
> quency or energy. The symmetry will usually be associated with a group [I.3 §2.1] G, which is usually Abelian. (In the case considered above, it is the two-element

### R2. Eigenvalues and Eigenvectors (I.3 §4.3)

- **Chinese title:** Eigenvalues and Eigenvectors
- **Graph node:** `section-article-i-3-some-fundamental-mathematical-definitions-4-3-eigenvalues-and-eigenvectors-49008f3`
- **Occurrences:** 1
- **Evidence PDF pages:** 227
> linear combinations of an orthonormal basis [III.37], or as linear combinations of eigenvectors [I.3 §4.3] of a matrix or linear operator [III.50].

### R3. Holomorphic Functions (I.3 §5.6)

- **Chinese title:** Holomorphic Functions
- **Graph node:** `section-article-i-3-some-fundamental-mathematical-definitions-5-6-holomorphic-functions-bc85223`
- **Occurrences:** 1
- **Evidence PDF pages:** 228
> Taylor series expansion of a holomorphic function [I.3 §5.6]. If f is holomorphic on the closed unit disk {z ∈ C : | z | ⩽ 1}, then one can write

### R4. Function Spaces (III.29)

- **Chinese title:** 函数空间
- **Graph node:** `concept-function-spaces`
- **Occurrences:** 1
- **Evidence PDF pages:** 230
> measured by a possibly different norm. For a further discussion of this point, see function spaces [III.29]. One particularly important and striking estimate of this

### R5. Hilbert Spaces (III.37)

- **Chinese title:** 希尔伯特空间
- **Graph node:** `concept-hilbert-spaces`
- **Occurrences:** 1
- **Evidence PDF pages:** 227
> linear algebra, such as the representation of a vector as linear combinations of an orthonormal basis [III.37], or as linear combinations of eigenvectors [I.3 §4.3] of

### R6. Linear Operators and Their Properties (III.50)

- **Chinese title:** 线性算子及其性质
- **Graph node:** `concept-linear-operators`
- **Occurrences:** 1
- **Evidence PDF pages:** 227
> or as linear combinations of eigenvectors [I.3 §4.3] of a matrix or linear operator [III.50]. For a more complicated example, let us fix a positive

### R7. The Normal Distribution and the Central Limit Theorem (III.71 §5)

- **Chinese title:** The Normal Distribution and the Central Limit Theorem
- **Graph node:** `section-concept-probability-distributions-5-the-normal-distribution-and-the-central-limit-th-f28336a`
- **Occurrences:** 1
- **Evidence PDF pages:** 230
> random variables will eventually resemble a gaussian distribution [III.71 §5]; one can even use such methods to establish vinogradov’s theorem [V.27], that

### R8. Special Functions (III.85)

- **Chinese title:** 特殊函数
- **Graph node:** `concept-special-functions`
- **Occurrences:** 1
- **Evidence PDF pages:** 230
> as well as expansions of functions in terms of special polynomials [III.85] such as orthogonal polynomials or spherical harmonics [III.87].

### R9. The Spectrum (III.86)

- **Chinese title:** 谱
- **Graph node:** `concept-spectrum`
- **Occurrences:** 1
- **Evidence PDF pages:** 230
> waves by (generalized) eigenfunctions of that operator. This leads to the subject of spectral theory [III.86] and functional calculus; one can also study the alge-

### R10. Spherical Harmonics (III.87)

- **Chinese title:** 球谐函数
- **Graph node:** `concept-spherical-harmonics`
- **Occurrences:** 1
- **Evidence PDF pages:** 230
> polynomials [III.85] such as orthogonal polynomials or spherical harmonics [III.87]. The Fourier transform decomposes a function ex-

### R11. Transforms (III.91)

- **Chinese title:** 变换
- **Graph node:** `concept-transforms`
- **Occurrences:** 1
- **Evidence PDF pages:** 230
> or the Mellin transform (for more about other transforms, see the article transforms [III.91]), which are very similar algebraically to the Fourier transform and

### R12. Trigonometric Functions (III.92)

- **Chinese title:** 三角函数
- **Graph node:** `concept-trigonometric-functions`
- **Occurrences:** 1
- **Evidence PDF pages:** 227
> tant examples is a decomposition into the trigonometric functions [III.92] sin (nx) and cos (nx). They are also often related to physical concepts such as fre-

### R13. Harmonic Analysis (IV.11)

- **Chinese title:** 调和分析
- **Graph node:** `field-harmonic-analysis`
- **Occurrences:** 1
- **Evidence PDF pages:** 228
> In fact, a significant portion of harmonic analysis [IV.11] is devoted to questions of this kind, and to developing tools for answering them.

### R14. Representation Theory (IV.9)

- **Chinese title:** 表示论
- **Graph node:** `field-representation-theory`
- **Occurrences:** 1
- **Evidence PDF pages:** 227
> tool in the study of groups, and more precisely in the representation theory [IV.9] of groups, which concerns different ways in which a group can be regarded

### R15. Problems and Results in Additive Number Theory (V.27)

- **Chinese title:** 加法数论中的问题与结果
- **Graph node:** `result-additive-number-theory`
- **Occurrences:** 1
- **Evidence PDF pages:** 230
> distribution [III.71 §5]; one can even use such methods to establish vinogradov’s theorem [V.27], that every sufficiently large odd number is the sum of three

### R16. Wavelets and Applications (VII.3)

- **Chinese title:** 小波及其应用
- **Graph node:** `application-wavelet-applications`
- **Occurrences:** 1
- **Evidence PDF pages:** 230
> to some variants of the Fourier transform, such as wavelet transforms [VII.3], which are better suited to a number of problems in applied and computational


## Verification boundary

Definition sentences, theory statements, and concept markers come from the PDF text layer; formulae are transcribed from math-font and geometric information. Every item retains a PDF page and confidence flag. Complex matrices, fractions, radicals, scripts, and multiline expressions should still be checked against the source PDF.

<!-- MATH-CONTENT:END -->
