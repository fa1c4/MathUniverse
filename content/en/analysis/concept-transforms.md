---
id: concept-transforms
lang: en
name: Transforms
name_other: 变换
name_cn: 变换
name_en: Transforms
kind: concept
kind_label: Mathematical concept
branch: analysis
branch_name: Analysis
summary: Transforms is presented as a central concept associated with Analysis. The knowledge card records its mathematical
  role, motivating questions, representative structure, and links to neighboring topics.
summary_cn: 把函数或数据换到另一种表示域，以简化运算、揭示结构或实现反演。
summary_en: Transforms is presented as a central concept associated with Analysis. The knowledge card records its mathematical
  role, motivating questions, representative structure, and links to neighboring topics.
intuition: ''
objects:
- T. W. Körner
- Fourier transform
- Fourier inversion
- formula
- uniqueness of the Fourier transform
- Heisenberg uncertainty principles
- Laplace transform
- Gelfand transform
- radians
- commutative Banach algebras
- integral transforms
- sign
- Radon
- xray transform
- length
- tomography problem
- this the convolution of a and b
- the convolution of F and G by ∞ F(t - s)G(s) d s
key_ideas: []
questions:
- Does a limit exist?
- Can error be controlled?
- What does the spectrum of a function or operator reveal?
section: III.91
book_page: 303
book_page_end: 307
pdf_page: 326
pdf_page_end: 330
author: T. W. Körner
status: null
status_cn: null
status_en: null
level: 2
value: 3.2
color: '#fb7185'
keywords:
- 变换
- Transforms
- III.91
- 分析
- Analysis
- T. W. Körner
- Fourier transform
- Fourier inversion
- formula
- uniqueness of the Fourier transform
- Heisenberg uncertainty principles
- Laplace transform
- Gelfand transform
- radians
- commutative Banach algebras
- integral transforms
- sign
- Radon
- xray transform
- length
- tomography problem
- this the convolution of a and b
- the convolution of F and G by ∞ F(t - s)G(s) d s
source_synopsis_en: Transforms is presented as a central concept associated with Analysis. The knowledge card records its
  mathematical role, motivating questions, representative structure, and links to neighboring topics.
outline: []
parent: null
parent_article: null
content_status: deep-source-theory-card
translation_quality: curated
source_kind: null
source_sha256: 4b5a8642331ee5d75698f5b5fb48628df18c10cabf18736f9835124b4faa8c35
source_character_count: null
content_path: en/analysis/concept-transforms.md
relations:
- target: branch-analysis
  type: belongs_to
  label: belongs to
  note: Transforms belongs to Analysis.
  directed: true
  weight: 0.55
  hidden: true
  layer: curated
- target: concept-fourier-transform
  type: includes
  label: includes the example
  note: Transforms includes the example Fourier Transform.
  directed: true
  weight: 1.0
  hidden: false
  layer: curated
- target: result-carleson
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Transforms to Carleson’s Theorem (V.5); 1 occurrence(s) are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 328
  count: 1
  evidence_en:
  - pretation and proof for wider classes of functions took much longer to settle (see carleson’s theorem [V.5]). Aspects
    of the question are still open today.
- target: section-article-i-3-some-fundamental-mathematical-definitions-4-3-eigenvalues-and-eigenvectors-49008f3
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Transforms to Eigenvalues and Eigenvectors (I.3 §4.3); 1 occurrence(s) are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 329
  count: 1
  evidence_en:
  - the quantity e - i kθ . In other words, the functions e k are eigenfunctions [I.3 §4.3] for T . We can use the Fourier
    sum formula to obtain the formula
- target: section-field-representation-theory-3-fourier-analysis-9c39c87
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Transforms to Fourier Analysis (IV.9 §3); 1 occurrence(s) are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 330
  count: 1
  evidence_en:
  - transform [III.27], spherical harmonics [III.87], representation theory [IV.9 §3], and wavelets and applications [VII.3].)
- target: concept-fourier-transform
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Transforms to The Fourier Transform (III.27); 2 occurrence(s) are aggregated.
  directed: true
  weight: 0.48
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 329
  - 330
  count: 2
  evidence_en:
  - that occur in physics and some parts of probability theory. For more on the Fourier transform, see [III.27]. III. Mathematical
    Concepts
  - by those who developed them. (See also the fourier transform [III.27], spherical harmonics [III.87], representation theory
    [IV.9 §3], and wavelets and
- target: section-field-enumerative-combinatorics-2-4-generatingfunctionology-7d754d8
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Transforms to Generatingfunctionology (IV.18 §2.4); 1 occurrence(s) are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 327
  count: 1
  evidence_en:
  - 'not standard: most mathematicians would simply talk about generating functions [IV.18 §§2.4, 3].) The next two examples
    show how we can use G -transforms'
- target: section-article-i-3-some-fundamental-mathematical-definitions-5-6-holomorphic-functions-bc85223
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Transforms to Holomorphic Functions (I.3 §5.6); 1 occurrence(s) are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 330
  count: 1
  evidence_en:
  - we see that L F can be considered as a weighted average of holomorphic [I.3 §5.6] (that is, complex differentiable) functions
    and this can be used to show
- target: field-operator-algebras
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Transforms to Operator Algebras (1 aggregated occurrence).
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 330
  count: 1
- target: section-article-i-3-some-fundamental-mathematical-definitions-5-4-partial-differential-equations-ae45c9a
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Transforms to Partial Differential Equations (I.3 §5.4); 1 occurrence(s) are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 329
  count: 1
  evidence_en:
  - tions, we can use the F -transform to solve important classes of partial differential equations [I.3 §5.4] that occur
    in physics and some parts of probability
- target: result-pnt-rh
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Transforms to The Prime Number Theorem and the Riemann Hypothesis (V.26); 1 occurrence(s)
    are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 330
  count: 1
  evidence_en:
  - in number theory, such as the prime number theorem [V.26], are most easily obtained by clever uses of the Laplace transform.
- target: concept-spherical-harmonics
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Transforms to Spherical Harmonics (III.87); 1 occurrence(s) are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 330
  count: 1
  evidence_en:
  - by those who developed them. (See also the fourier transform [III.27], spherical harmonics [III.87], representation theory
    [IV.9 §3], and wavelets and
- target: application-wavelet-applications
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Transforms to Wavelets and Applications (VII.3); 1 occurrence(s) are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 330
  count: 1
  evidence_en:
  - resentation theory [IV.9 §3], and wavelets and applications [VII.3].)
math_content_version: 0.5.0
source_catalog_id: concept-transforms
definition_count: 4
theory_statement_count: 11
formula_count: 111
concept_marker_count: 20
expanded_reference_count: 10
formula_confidence:
  high: 90
  low: 15
  medium: 6
---

# Transforms

> 中文：**变换**

## Overview

Transforms is presented as a central concept associated with Analysis. The knowledge card records its mathematical role, motivating questions, representative structure, and links to neighboring topics.

## Knowledge-map coordinates

- Type: **Mathematical concept**
- Branch: **Analysis**
- Source location: **III.91**
- Printed page: **303**
- PDF page: **326**
- Author: **T. W. Körner**

## Guiding questions

- Does a limit exist?
- Can error be controlled?
- What does the spectrum of a function or operator reveal?

## Direct connections

- **belongs to** → **Analysis**: Transforms belongs to Analysis.
- **includes the example** → **Fourier Transform**: Transforms includes the example Fourier Transform.
- **book cross-reference** → **Carleson's Theorem**: The source explicitly points from Transforms to Carleson's Theorem (1 aggregated occurrence).
- **book cross-reference** → **Eigenvalues and Eigenvectors**: The source explicitly points from Transforms to Eigenvalues and Eigenvectors (1 aggregated occurrence).
- **book cross-reference** → **Fourier Analysis**: The source explicitly points from Transforms to Fourier Analysis (1 aggregated occurrence).
- **book cross-reference** → **Fourier Transform**: The source explicitly points from Transforms to Fourier Transform (2 aggregated occurrences).
- **book cross-reference** → **Generatingfunctionology**: The source explicitly points from Transforms to Generatingfunctionology (1 aggregated occurrence).
- **book cross-reference** → **Holomorphic Functions**: The source explicitly points from Transforms to Holomorphic Functions (1 aggregated occurrence).
- **book cross-reference** → **Operator Algebras**: The source explicitly points from Transforms to Operator Algebras (1 aggregated occurrence).
- **book cross-reference** → **Partial Differential Equations**: The source explicitly points from Transforms to Partial Differential Equations (1 aggregated occurrence).
- **book cross-reference** → **Prime Number Theorem and the Riemann Hypothesis**: The source explicitly points from Transforms to Prime Number Theorem and the Riemann Hypothesis (1 aggregated occurrence).
- **book cross-reference** → **Spherical Harmonics**: The source explicitly points from Transforms to Spherical Harmonics (1 aggregated occurrence).
- **book cross-reference** → **Wavelets and Applications**: The source explicitly points from Transforms to Wavelets and Applications (1 aggregated occurrence).

## Provenance and scope

This is an original structural synopsis based on the source hierarchy, page coordinates, and explicit cross-references. It is not a reproduction or paragraph-by-paragraph translation of the book.

<!-- MATH-CONTENT:START -->

# Transforms: complete mathematical theory card

> 中文: **变换**

## Source and coverage

- **Source location:** III.91
- **Branch:** analysis
- **Definition statements:** 4
- **Theory statements:** 11
- **Formulae:** 111
- **Concept markers:** 20
- **Explicit references:** 10

## Rigorous definitions and definitional statements

### D1. Definition 1

- **Chinese term:** Definition 1
- **Evidence:** PDF p.326-330; confidence `high`

This sequence is called the convolution of the sequences a and b.

### D2. this the convolution of a and b

- **Chinese term:** 与B的this convolution
- **Evidence:** PDF p.326-330; confidence `medium`

(Again, we call this the convolution of a and b.) There is a well-known problem in which we are asked how many ways there are of making change for r units of currency using notes of given denominations.

### D3. Fourier transform

- **Chinese term:** 傅里叶变换
- **Evidence:** PDF p.326-330; confidence `medium`

If F is a reasonably well-behaved function F : R → C, then we define its Fourier transform F F by the formula ∞ F(t) e - i λs d s.

### D4. the convolution of F and G by ∞ F(t - s)G(s) d s

- **Chinese term:** F与G ∞ F(t - S)G(S) D S的convolution
- **Evidence:** PDF p.326-330; confidence `medium`

In this context we define the convolution of F and G by ∞ F(t - s)G(s) d s.


## Formulae and mathematical expressions

Formulae are transcribed from the PDF math fonts, script positions, and layout into Markdown LaTeX. Each item retains its Unicode source transcription, page, and confidence; `low` and `medium` items should be checked against the source page. Formula candidates that are incomplete or contain mixed prose are retained as plain-text source fragments instead of being sent to the math renderer.

### F1. transform · PDF p.326 · `high`

$$
P_{a}(t) = a_{0} + a_{1}t + \cdot \cdot \cdot + a_{n}t^{n}.
$$

- **Source transcription:** `Pa(t) = a0 + a1t + · · · + antn.`
- **Context:** Transforms T. W. Körner Q(t) = b0 + b1t + · · · + bntn Pa(t)Pb(t) = Pa∗b(t),
- **Transcription note:** clean mathematical typography

### F2. equation-or-identity · PDF p.326 · `high`

$$
Q(t) = b_{0} + b_{1}t + \cdot \cdot \cdot + b_{n}t^{n}
$$

- **Source transcription:** `Q(t) = b0 + b1t + · · · + bntn`
- **Context:** T. W. Körner Pa(t) = a0 + a1t + · · · + antn. Pa(t)Pb(t) = Pa∗b(t), ck = a0bk + a1bk-1 + · · · + akb0,
- **Transcription note:** clean mathematical typography

### F3. equation-or-identity · PDF p.326 · `high`

$$
P_{a}(t)P_{b}(t) = P_{a \ast b} (t),
$$

- **Source transcription:** `Pa(t)Pb(t) = Pa∗b(t),`
- **Context:** Pa(t) = a0 + a1t + · · · + antn. Q(t) = b0 + b1t + · · · + bntn ck = a0bk + a1bk-1 + · · · + akb0, 6if 1 ⩽u ⩽6, and 0
- **Transcription note:** clean mathematical typography

### F4. equation-or-identity · PDF p.326 · `high`

$$
c_{k} = a_{0}b_{k} + a_{1}b_{k - 1} + \cdot \cdot \cdot + a_{k}b_{0},
$$

- **Source transcription:** `ck = a0bk + a1bk-1 + · · · + akb0,`
- **Context:** Q(t) = b0 + b1t + · · · + bntn Pa(t)Pb(t) = Pa∗b(t), 6if 1 ⩽u ⩽6, and 0 Pc(t) = Pa(t)Pb(t)
- **Transcription note:** clean mathematical typography

### F5. inequality · PDF p.326 · `high`

$$
\text{if} 1_{6} \le u \le
$$

- **Source transcription:** `6if 1 ⩽u ⩽`
- **Context:** Pa(t)Pb(t) = Pa∗b(t), ck = a0bk + a1bk-1 + · · · + akb0, Pc(t) = Pa(t)Pb(t) 6(t + t2 + · · · + t6))2.
- **Transcription note:** clean mathematical typography

### F6. equation-or-identity · PDF p.326 · `high`

$$
P^{c}(t) == ( P\frac{a}{1}_{6}(t)P(t + t^{b}(t)^{2} + \cdot \cdot \cdot + t^{6}))^{2}.
$$

- **Source transcription:** `Pc(t) == (Pa16(t)P(t + tb(t)2 + · · · + t6))2.`
- **Context:** ck = a0bk + a1bk-1 + · · · + akb0, 6if 1 ⩽u ⩽6, and 0 36(t(t + 1)(t2 + t + 1))(t(t4 + t2 + 1)(t3 + 1)) =
- **Transcription note:** clean mathematical typography

### F7. equation-or-identity · PDF p.326 · `high`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
= P\frac{36}{A}(t(t(t)P +_{B}(t), 1)(t^{2} + t + 1))(t(t^{4} + t^{2} + 1)(t^{3} + 1))
```

- **Source transcription:** `= P36A(t(t(t)P +B(t), 1)(t2 + t + 1))(t(t4 + t2 + 1)(t3 + 1))`
- **Context:** 6(t + t2 + · · · + t6))2. = (1 6, A2 = A3 = 6, and Au = 0 otherwise,
- **Transcription note:** clean mathematical typography

### F8. equation-or-identity · PDF p.326 · `high`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
, and^{6} A^{u} =_{6} 0 otherwise,, and B_{v} = 0
```

- **Source transcription:** `6, and Au =6 0 otherwise,, and Bv = 0`
- **Context:** = PA(t)PB(t), 6, A2 = A3 =
- **Transcription note:** clean mathematical typography

### F9. equation-or-identity · PDF p.326 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
,_{6} A_{2} = A_{3} =
```

- **Source transcription:** `6, A2 = A3 =`
- **Context:** = = PA(t)PB(t), 6, and Au = 0 otherwise, 6, and Bv = 0
- **Transcription note:** expression appears truncated

### F10. mathematical-expression · PDF p.327 · `high`

$$
(r_{2} +1)
$$

- **Source transcription:** `2(r +1)`
- **Context:** III. Mathematical Concepts Thus we can make change for r dollars in1 when r is odd and1 2(r +2) ways when r is even. In this
- **Transcription note:** clean mathematical typography

### F11. mathematical-expression · PDF p.327 · `high`

$$
(r_{2} +2)
$$

- **Source transcription:** `2(r +2)`
- **Context:** 2(r +2) ways when r is even. In this
- **Transcription note:** clean mathematical typography

### F12. mathematical-expression · PDF p.327 · `high`

$$
t+t^{2}+\cdot \cdot \cdot +t^{6},
$$

- **Source transcription:** `t+t2+· · ·+t6,`
- **Context:** considering the roots of the polynomial t+t2+· · ·+t6,
- **Transcription note:** clean mathematical typography

### F13. equation-or-identity · PDF p.327 · `high`

$$
a_{r = 0 r}x^{r}
$$

- **Source transcription:** `r=0arxr`
- **Context:** r=0arxr. (These names are
- **Transcription note:** clean mathematical typography

### F14. definition · PDF p.327 · `high`

$$
\frac{\infty}{r}_{= 0} a_{r}t^{r}
$$

- **Source transcription:** `∞r=0artr`
- **Context:** These general ideas are easily extended to infinite sequences. If a is the sequence a0, a1,..., we can define an “infinite polynomial” (Ga)(t) to be the moment, we shall proceed formally, without worry-
- **Transcription note:** clean mathematical typography

### F15. mathematical-expression · PDF p.327 · `medium`

$$
(Ga)(t)
$$

- **Source transcription:** `(Ga)(t)`
- **Context:** an “infinite polynomial” (Ga)(t) to be
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F16. equation-or-identity · PDF p.327 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
u_{0} = 0, u_{1} =
```

- **Source transcription:** `u0 = 0, u1 =`
- **Context:** sequence un such that u0 = 0, u1 = 1, and
- **Transcription note:** expression appears truncated

### F17. equation-or-identity · PDF p.327 · `high`

$$
(Ga)(t)(Gb)(t) = (G(a \ast b))(t),
$$

- **Source transcription:** `(Ga)(t)(Gb)(t) = (G(a ∗b))(t),`
- **Context:** ing in what sense the sum exists. Observe that, much as before, where the infinite sequence c = a ∗b is given by ck = a0bk + a1bk-1 + · · · + akb0.
- **Transcription note:** clean mathematical typography

### F18. equation-or-identity · PDF p.327 · `high`

$$
u_{n + 2} -5u_{n + 1} + 6u_{n} = 0
$$

- **Source transcription:** `un+2 -5un+1 + 6un = 0`
- **Context:** Taylor series. Consider first the problem of finding a sequence un such that u0 = 0, u1 = 1, and for all n ⩾0. Observe that we must have un+2tn+2-5un+1tn+2+ 6untn+2= 0
- **Transcription note:** clean mathematical typography

### F19. equation-or-identity · PDF p.327 · `high`

$$
c = a \ast b
$$

- **Source transcription:** `c = a ∗b`
- **Context:** where the infinite sequence c = a ∗b is given by
- **Transcription note:** clean mathematical typography

### F20. equation-or-identity · PDF p.327 · `high`

$$
c_{k} = a_{0}b_{k} + a_{1}b_{k - 1} + \cdot \cdot \cdot + a_{k}b_{0}.
$$

- **Source transcription:** `ck = a0bk + a1bk-1 + · · · + akb0.`
- **Context:** (Ga)(t)(Gb)(t) = (G(a ∗b))(t), where the infinite sequence c = a ∗b is given by (Again, we call this the convolution of a and b.) There is a well-known problem in which we are asked
- **Transcription note:** clean mathematical typography

### F21. equation-or-identity · PDF p.327 · `high`

$$
u_{n + 2} t^{n + 2} -5u_{n + 1} t^{n + 2} + 6u_{n}t^{n + 2} = 0
$$

- **Source transcription:** `un+2tn+2-5un+1tn+2+ 6untn+2= 0`
- **Context:** un+2 -5un+1 + 6un = 0 for all n ⩾0. Observe that we must have for all n ⩾0, so that summing over all n ⩾0 yields ((Gu)(t)-u1t-u0)-5(t(Gu)(t)-u0)+6t2(Gu)(t) = 0.
- **Transcription note:** clean mathematical typography

### F22. equation-or-identity · PDF p.327 · `high`

$$
((Gu)(t)-u_{1}t-u_{0})-5(t(Gu)(t)-u_{0})+6t^{2}(Gu)(t) = 0.
$$

- **Source transcription:** `((Gu)(t)-u1t-u0)-5(t(Gu)(t)-u0)+6t2(Gu)(t) = 0.`
- **Context:** un+2tn+2-5un+1tn+2+ 6untn+2= 0 for all n ⩾0, so that summing over all n ⩾0 yields Recalling that u0 = 0, u1 = 1, and rearranging, we obtain
- **Transcription note:** clean mathematical typography

### F23. equation-or-identity · PDF p.327 · `high`

$$
(6t^{2} -5t + 1)(Gu)(t) = t.
$$

- **Source transcription:** `(6t2-5t + 1)(Gu)(t) = t.`
- **Context:** Recalling that u0 = 0, u1 = 1, and rearranging, we obtain Thus, using partial fractions, we obtain t
- **Transcription note:** clean mathematical typography

### F24. equation-or-identity · PDF p.327 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
(Gu)(t) =6t^{2} -5t + 1=
```

- **Source transcription:** `(Gu)(t) =6t2-5t + 1=`
- **Context:** t (1 -2t)(1 -3t) -1
- **Transcription note:** expression appears truncated

### F25. mathematical-expression · PDF p.327 · `medium`

$$
(1 -2t)(1 -3t)
$$

- **Source transcription:** `(1 -2t)(1 -3t)`
- **Context:** (Gu)(t) = 6t2-5t + 1= -1 1 -2t+
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F26. mathematical-expression · PDF p.327 · `high`

$$
1 -2(t2+t)_{r}1 -+3t(3t)_{r}
$$

- **Source transcription:** `1 -2(t2+t)r1 -+3t(3t)r`
- **Context:** (1 -2t)(1 -3t) -1 = - r=0
- **Transcription note:** clean mathematical typography

### F27. equation-or-identity · PDF p.327 · `high`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
= -_{r = 0}^{r =} (3^{0 r} -2^{r})t^{r r =}.^{0}
```

- **Source transcription:** `= -r=r0=(30r-2r)trr=.0`
- **Context:** (2t)r+ (3t)r Next consider the rather trivial problem of finding a sequence un such that u0 = 1 and
- **Transcription note:** clean mathematical typography

### F28. equation-or-identity · PDF p.327 · `high`

$$
t^{r} =1 -t,
$$

- **Source transcription:** `tr=1 -t,`
- **Context:** ∞ \sum (Ga)(t) = r=0
- **Transcription note:** clean mathematical typography

### F29. equation-or-identity · PDF p.327 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
(Ga)(t) =_{r = 0} t_{2 r} =
```

- **Source transcription:** `(Ga)(t) =r=0t2r=`
- **Context:** tr= 1 -t, (Gb)(t) = 1 -t2,
- **Transcription note:** expression appears truncated

### F30. equation-or-identity · PDF p.327 · `high`

$$
u_{r} = 3^{r} -2^{r}.
$$

- **Source transcription:** `ur = 3r-2r.`
- **Context:** (2t)r+ (3t)r Next consider the rather trivial problem of finding a sequence un such that u0 = 1 and
- **Transcription note:** clean mathematical typography

### F31. equation-or-identity · PDF p.327 · `high`

$$
1_{r = 0} -t^{2},
$$

- **Source transcription:** `r=01 -t2,`
- **Context:** t2r= (Gb)(t) = and so, using partial fractions, (Gc)(t) = (G(a ∗b))(t) = (Ga)(t)(Gb)(t)
- **Transcription note:** clean mathematical typography

### F32. equation-or-identity · PDF p.327 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
(Gb)(t) =
```

- **Source transcription:** `(Gb)(t) =`
- **Context:** \sum t2r= 1 -t2, r=0
- **Transcription note:** expression appears truncated

### F33. equation-or-identity · PDF p.327 · `high`

$$
(n + 1)u_{n + 1} + u_{n} = 0
$$

- **Source transcription:** `(n + 1)un+1 + un = 0`
- **Context:** Next consider the rather trivial problem of finding a sequence un such that u0 = 1 and for all n ⩾0. For every t we have (n + 1)un+1tn+ untn= 0
- **Transcription note:** clean mathematical typography

### F34. equation-or-identity · PDF p.327 · `high`

$$
(Gc)(t) = ((G1 -(a \ast t)(b1))(t) -t_{2} =)= (Ga)(t)(Gb)(t)
$$

- **Source transcription:** `(Gc)(t) = ((G1 -(a ∗t)(b1))(t) -t2 =)= (Ga)(t)(Gb)(t)`
- **Context:** r=0 and so, using partial fractions, = (1 -t)2(1 + t)
- **Transcription note:** clean mathematical typography

### F35. equation-or-identity · PDF p.327 · `high`

$$
(n + 1)u_{n + 1} t^{n} + u_{n}t^{n} = 0
$$

- **Source transcription:** `(n + 1)un+1tn+ untn= 0`
- **Context:** (n + 1)un+1 + un = 0 for all n ⩾0. For every t we have and so, summing over all n and assuming that the usual laws of differentiation apply to infinite sums, we obtain
- **Transcription note:** clean mathematical typography

### F36. mathematical-expression · PDF p.327 · `high`

$$
4(1 + t)(1 -+t)^{2}(1 + t)
$$

- **Source transcription:** `4(1 + t)(1 -+t)2(1 + t)`
- **Context:** (1 -t)(1 -t2)= = 2(1 -t)2 + 4(1 -t)
- **Transcription note:** clean mathematical typography

### F37. mathematical-expression · PDF p.327 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
2(1 -t)^{2} +
```

- **Source transcription:** `2(1 -t)2 +`
- **Context:** = 4(1 + t)+ 4(1 -t) ∞
- **Transcription note:** expression appears truncated

### F38. mathematical-expression · PDF p.327 · `medium`

$$
4(1 -t)
$$

- **Source transcription:** `4(1 -t)`
- **Context:** 4(1 + t)+ 2(1 -t)2 + ∞
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F39. equation-or-identity · PDF p.327 · `high`

$$
(Gu)^{\\text{prime}}(t) + (Gu)(t) = 0.
$$

- **Source transcription:** `(Gu)′(t) + (Gu)(t) = 0.`
- **Context:** and so, summing over all n and assuming that the usual laws of differentiation apply to infinite sums, we obtain This differential equation gives (Gu)(t) = Ae-tfor some constant A. Setting t = 0, we obtain
- **Transcription note:** clean mathematical typography

### F40. mathematical-expression · PDF p.327 · `high`

$$
(-1)^{r}t^{r} +1
$$

- **Source transcription:** `(-1)rtr+1`
- **Context:** =1 (r + 1)tr+1 tr r=0
- **Transcription note:** clean mathematical typography

### F41. mathematical-expression · PDF p.327 · `high`

$$
(r + 1)t^{r} +1
$$

- **Source transcription:** `(r + 1)tr+1`
- **Context:** \sum =1 (-1)rtr+1 tr
- **Transcription note:** clean mathematical typography

### F42. equation-or-identity · PDF p.327 · `high`

$$
(Gu)(t) = A
$$

- **Source transcription:** `(Gu)(t) = A`
- **Context:** This differential equation gives (Gu)(t) = Ae-tfor
- **Transcription note:** clean mathematical typography

### F43. equation-or-identity · PDF p.327 · `high`

$$
r=0
$$

- **Source transcription:** `r=0`
- **Context:** (-1)rtr+1 tr r=0
- **Transcription note:** clean mathematical typography

### F44. equation-or-identity · PDF p.327 · `high`

$$
2_{r = 0}r + 3 + (-1)^{r}
$$

- **Source transcription:** `r=02r + 3 + (-1)r`
- **Context:** ∞ \sum III. Mathematical Concepts Thus we can make change for r dollars in1
- **Transcription note:** clean mathematical typography

### F45. equation-or-identity · PDF p.327 · `high`

$$
1 = u_{0} = (Gu)(0) = Ae^{0} = A.
$$

- **Source transcription:** `1 = u0 = (Gu)(0) = Ae0= A.`
- **Context:** This differential equation gives (Gu)(t) = Ae-tfor some constant A. Setting t = 0, we obtain
- **Transcription note:** clean mathematical typography

### F46. mathematical-expression · PDF p.328 · `high`

$$
(-1)^{r}
$$

- **Source transcription:** `(-1)r`
- **Context:** ∞ \sum periodic function tr,
- **Transcription note:** clean mathematical typography

### F47. equation-or-identity · PDF p.328 · `high`

$$
a_{r =-\infty r}
$$

- **Source transcription:** `r=-∞ar`
- **Context:** r=-∞areirθ. We thus have the
- **Transcription note:** clean mathematical typography

### F48. transform · PDF p.328 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
(Gu)(t) = e^{- t} =
```

- **Source transcription:** `(Gu)(t) = e-t=`
- **Context:** periodic function tr, r! “Fourier series transform” (once again, the name is
- **Transcription note:** expression appears truncated

### F49. transform · PDF p.328 · `high`

$$
u_{r} = (-1)^{r}/r
$$

- **Source transcription:** `ur = (-1)r/r`
- **Context:** r=0 nonstandard) H given by We can write down some of the correspondences between sequences and their G-transforms:
- **Transcription note:** clean mathematical typography

### F50. equation-or-identity · PDF p.328 · `high`

$$
(H a)(\theta ) =_{r =-\infty}
$$

- **Source transcription:** `(H a)(θ) =r=-∞`
- **Context:** \sum ar eirθ. ∞
- **Transcription note:** clean mathematical typography

### F51. transform · PDF p.328 · `high`

$$
(a^{0} + b^{0}, a^{1} +(a(0 b_{1}(a, a^{1}, 2, a_{0}^{0}a, a, a_{2}^{2} +,_{1}^{1} 3, a, a ba\frac{2}{2}\frac{2}{2}a,... ),... ),... ),... ) \ast b ←\to ←\to ←\to ←\to ←\to ((t(((GGGGGaaaaa)(t))(t),))(t)(_{\\text{prime}})(t),(t). +G (bG)(t),b)(t),
$$

- **Source transcription:** `(a0 + b0, a1 +(a(0 b1(a, a1, 2, a00a, a, a22 +,11 3, a, a ba2222a,...),...),...),...) ∗b ←→ ←→ ←→ ←→ ←→((t(((GGGGGaaaaa)(t))(t),))(t)(′)(t),(t). +G (bG)(t),b)(t),`
- **Context:** We can write down some of the correspondences between sequences and their G-transforms: It is also important that we can recover the sequence a from its G-transform. One way of seeing this is to note
- **Transcription note:** clean mathematical typography

### F52. equation-or-identity · PDF p.328 · `high`

$$
f = H a
$$

- **Source transcription:** `f = H a`
- **Context:** a 2π-periodic complex-valued function f = H a on
- **Transcription note:** clean mathematical typography

### F53. equation-or-identity · PDF p.328 · `high`

$$
f(\theta ) =_{r =-\infty}
$$

- **Source transcription:** `f(θ) =r=-∞`
- **Context:** \sum ar eirθ, π
- **Transcription note:** clean mathematical typography

### F54. equation-or-identity · PDF p.328 · `high`

$$
a_{r} =(Ga)^{(r)} (0)
$$

- **Source transcription:** `ar =(Ga)(r)(0)`
- **Context:** then, arguing formally, that. 2π
- **Transcription note:** clean mathematical typography

### F55. mathematical-expression · PDF p.328 · `high`

$$
a_{r} e^{i (r - k)\theta} d\theta
$$

- **Source transcription:** `ar ei(r-k)θdθ`
- **Context:** \sum f(θ)e-ikθdθ = 2π -π
- **Transcription note:** clean mathematical typography

### F56. equation-or-identity · PDF p.328 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
f(\theta )e^{- i k\theta} d\theta =
```

- **Source transcription:** `f(θ)e-ikθdθ =`
- **Context:** ∞ \sum ar ei(r-k)θdθ 2π
- **Transcription note:** expression appears truncated

### F57. equation-or-identity · PDF p.328 · `high`

$$
e_{r =-\infty - \pi}^{i (r - k)\theta} d\theta ^{- \pi r =-\infty}
$$

- **Source transcription:** `r=-∞-πei(r-k)θdθ-πr=-∞`
- **Context:** 2π -π π ∞
- **Transcription note:** clean mathematical typography

### F58. equation-or-identity · PDF p.328 · `high`

$$
(r_{r =-\infty - \pi} -k)\theta + i \sin(r -k)\theta d\theta = a_{k}.
$$

- **Source transcription:** `r=-∞-π(r -k)θ + i sin(r -k)θ dθ = ak.`
- **Context:** \sum ar π f(θ)e-ikθdθ,
- **Transcription note:** clean mathematical typography

### F59. equation-or-identity · PDF p.328 · `high`

$$
f (k)^ =_{- \pi}
$$

- **Source transcription:** `f (k)^ =-π`
- **Context:** π f(θ)e-ikθdθ, ∞ \sum
- **Transcription note:** clean mathematical typography

### F60. mathematical-expression · PDF p.328 · `high`

$$
f(\theta )e^{- i k\theta} d\theta,
$$

- **Source transcription:** `f(θ)e-ikθdθ,`
- **Context:** r=-∞ π f (k)^ = 2π
- **Transcription note:** clean mathematical typography

### F61. equation-or-identity · PDF p.328 · `high`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
f(\theta ) =_{r =-\infty} f(r)^ e^{i r\theta}.
```

- **Source transcription:** `f(θ) =r=-∞f(r)^eirθ.`
- **Context:** ∞ \sum
- **Transcription note:** clean mathematical typography

### F62. mathematical-expression · PDF p.328 · `high`

$$
(a_{r} )
$$

- **Source transcription:** `(ar)`
- **Context:** to “two-sided sequences” (ar), where r runs through
- **Transcription note:** clean mathematical typography

### F63. equation-or-identity · PDF p.328 · `high`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
\frac{\infty}{r}_{=-\infty} a_{r}t^{r} . If |t|
```

- **Source transcription:** `∞r=-∞artr. If |t|`
- **Context:** all integers rather than just the nonnegative ones, and much longer to settle (see carleson’s theorem [V.5]). to the resulting sums Aspects of the question are still open today.
- **Transcription note:** clean mathematical typography

### F64. mathematical-expression · PDF p.328 · `high`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
|t^{r}|
```

- **Source transcription:** `|tr|`
- **Context:** |tr| is large when r is large and negative, while if |t|
- **Transcription note:** clean mathematical typography

### F65. definition · PDF p.328 · `high`

$$
\frac{\infty}{r}_{=-\infty} a_{r}t^{r}
$$

- **Source transcription:** `∞r=-∞artr`
- **Context:** tive. In many cases, the best we can hope for is that vice versa without explicit calculation. For example, if ar rm+3forms a bounded sequence, then the rules for It is not very useful to talk about functions defined at
- **Transcription note:** clean mathematical typography

### F66. definition · PDF p.328 · `high`

$$
t = -1 \text{and} t = 1.
$$

- **Source transcription:** `t = -1 and t = 1.`
- **Context:** tive. In many cases, the best we can hope for is that vice versa without explicit calculation. For example, if ar rm+3forms a bounded sequence, then the rules for It is not very useful to talk about functions defined at
- **Transcription note:** clean mathematical typography

### F67. mathematical-expression · PDF p.328 · `high`

$$
a_{r} r^{m + 3}
$$

- **Source transcription:** `ar rm+3`
- **Context:** ar rm+3forms a bounded sequence, then the rules for
- **Transcription note:** clean mathematical typography

### F68. mathematical-expression · PDF p.328 · `high`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
r^{m} ^f(r)
```

- **Source transcription:** `rm ^f(r)`
- **Context:** parts shows that the numbers rm ^f(r) form a bounded
- **Transcription note:** clean mathematical typography

### F69. equation-or-identity · PDF p.328 · `high`

$$
\frac{\infty}{r}_{=-\infty} a_{r} z^{r}
$$

- **Source transcription:** `∞r=-∞ar zr`
- **Context:** plex numbers where r runs through all integers, then sequence. we consider the sum Suppose that f represents a signal fed into a “black
- **Transcription note:** clean mathematical typography

### F70. equation-or-identity · PDF p.328 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
|z| =
```

- **Source transcription:** `|z| =`
- **Context:** |z| = 1). Since any such z can be written
- **Transcription note:** expression appears truncated

### F71. equation-or-identity · PDF p.328 · `high`

$$
z = e^{i \theta} = \cos \theta + i \sin \theta
$$

- **Source transcription:** `z = eiθ= cos θ + i sin θ`
- **Context:** |z| = 1). Since any such z can be written a resultant signal Tf. Many important black boxes in physics and engineering have the “infinite linearity” ∞
- **Transcription note:** clean mathematical typography

### F72. equation-or-identity · PDF p.329 · `high`

$$
(\theta ) = c_{r} Tg_{r} (\theta )
$$

- **Source transcription:** `(θ) =cr Tgr (θ)`
- **Context:** \sum T r=-∞
- **Transcription note:** clean mathematical typography

### F73. mathematical-expression · PDF p.329 · `high`

$$
F(s)e^{- i rs/N} dse^{i rt/N}
$$

- **Source transcription:** `F(s)e-irs/Ndseirt/N`
- **Context:** ∞ \sum F(t) = 2πN
- **Transcription note:** clean mathematical typography

### F74. equation-or-identity · PDF p.329 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
F(t) =
```

- **Source transcription:** `F(t) =`
- **Context:** \sum F(s)e-irs/Ndseirt/N 2πN -πN
- **Transcription note:** expression appears truncated

### F75. equation-or-identity · PDF p.329 · `high`

$$
r=-\infty
$$

- **Source transcription:** `r=-∞`
- **Context:** cr Tgr (θ) T r=-∞ for all well-behaved function gr and constants cr. Many
- **Transcription note:** clean mathematical typography

### F76. equation-or-identity · PDF p.329 · `high`

$$
r=-\infty -\pi N
$$

- **Source transcription:** `r=-∞-πN`
- **Context:** F(t) = 2πN when |t| < πN. If we let N →∞, we obtain, more or less formally,
- **Transcription note:** clean mathematical typography

### F77. inequality · PDF p.329 · `high`

$$
|t| < \pi N
$$

- **Source transcription:** `|t| < πN`
- **Context:** when |t| < πN. If we let N →∞, we obtain, more or
- **Transcription note:** clean mathematical typography

### F78. equation-or-identity · PDF p.329 · `high`

$$
Te_{k}(\theta ) = \gamma _{k}e_{k}(\theta )
$$

- **Source transcription:** `Tek(θ) = γkek(θ)`
- **Context:** for all well-behaved function gr and constants cr. Many such systems also have the key property that for some constant γk, where we have written ek(θ) for the quantity e-ikθ. In other words, the functions ek are
- **Transcription note:** clean mathematical typography

### F79. mathematical-expression · PDF p.329 · `high`

$$
(FF)(s)e^{i st} ds,
$$

- **Source transcription:** `(FF)(s)eistds,`
- **Context:** less formally, ∞ F(t) = 2π
- **Transcription note:** clean mathematical typography

### F80. equation-or-identity · PDF p.329 · `high`

$$
F(t) =_{-\infty}
$$

- **Source transcription:** `F(t) =-∞`
- **Context:** ∞ (FF)(s)eistds, which translates to the marvelous formula (FFF)(t) = 2πF(-t).
- **Transcription note:** clean mathematical typography

### F81. mathematical-expression · PDF p.329 · `high`

$$
e_{k}(\theta )
$$

- **Source transcription:** `ek(θ)`
- **Context:** for some constant γk, where we have written ek(θ) for
- **Transcription note:** clean mathematical typography

### F82. transform · PDF p.329 · `high`

$$
(FFF)(t) = 2\pi F(-t).
$$

- **Source transcription:** `(FFF)(t) = 2πF(-t).`
- **Context:** -∞ which translates to the marvelous formula Like the Fourier sum formula, this Fourier inversion formula can be proved under a wide range of circum-
- **Transcription note:** clean mathematical typography

### F83. mathematical-expression · PDF p.329 · `high`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
f(r)Te^_{r}
```

- **Source transcription:** `f(r)Te^r`
- **Context:** ∞ \sum Tf(θ) = (θ)
- **Transcription note:** clean mathematical typography

### F84. mathematical-expression · PDF p.329 · `medium`

$$
(\theta )
$$

- **Source transcription:** `(θ)`
- **Context:** f(r)Te^r Tf(θ) = r=-∞ ∞
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F85. equation-or-identity · PDF p.329 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
Tf(\theta ) =
```

- **Source transcription:** `Tf(θ) =`
- **Context:** \sum f(r)Te^r (θ) r=-∞
- **Transcription note:** expression appears truncated

### F86. equation-or-identity · PDF p.329 · `high`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
\gamma _{r =-\infty r}^{r =-\infty}f(r)e^_{r} (\theta ).
```

- **Source transcription:** `r=-∞r=-∞γrf(r)e^r (θ).`
- **Context:** Tf(θ) = (θ) In this context, it makes sense to think of f as the weighted sum of simple signals ek of frequency k.
- **Transcription note:** clean mathematical typography

### F87. equation-or-identity · PDF p.329 · `high`

$$
FF = FG
$$

- **Source transcription:** `FF = FG`
- **Context:** we often need only the observation that FF = FG
- **Transcription note:** clean mathematical typography

### F88. mathematical-expression · PDF p.329 · `high`

$$
F :\mathbb{R} \to \mathbb{C}
$$

- **Source transcription:** `F : R →C`
- **Context:** sonably well-behaved function F : R →C, then we
- **Transcription note:** clean mathematical typography

### F89. definition · PDF p.329 · `high`

$$
FF(\lambda ) =_{-\infty} F(t)e^{- i \lambda s} ds.
$$

- **Source transcription:** `FF(λ) =-∞F(t)e-iλsds.`
- **Context:** define its Fourier transform FF by the formula ∞ Much of the analysis that is typically taught in the first year or two of a university mathematics course was
- **Transcription note:** clean mathematical typography

### F90. mathematical-expression · PDF p.329 · `medium`

$$
(FF)(\lambda )
$$

- **Source transcription:** `(FF)(λ)`
- **Context:** 2πr. In the same way, (FF)(λ) gives a measure of the
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F91. definition · PDF p.329 · `high`

$$
F(t)FF(t \ast + +F G(t)G(t)F(t)_{\\text{prime}} u)(t) ←\to ←\to ←\to ←\to ←\to ((i(e\lambda FFF_{-}F_{i u\lambda}F)(\lambda ),F)(\lambda )F)(\lambda )(F(\lambda ).(FF)(\lambda ), +F (G)(\lambda ),FG)(\lambda ),
$$

- **Source transcription:** `F(t)FF(t ∗ + +F G(t)G(t)F(t)′ u)(t) ←→ ←→ ←→ ←→ ←→((i(eλFFF-FiuλF)(λ),F)(λ)F)(λ)(F(λ).(FF)(λ), +F (G)(λ),FG)(λ),`
- **Context:** topics. Using that analysis, it is not hard to obtain the correspondences In this context we define the convolution of F and G by ∞
- **Transcription note:** clean mathematical typography

### F92. transform · PDF p.329 · `high`

$$
F \ast G(t) =_{-\infty}
$$

- **Source transcription:** `F ∗G(t) =-∞`
- **Context:** ∞ F(t -s)G(s) ds. There is an element of truth in the saying that the importance of the Fourier transform is that it converts
- **Transcription note:** clean mathematical typography

### F93. definition · PDF p.329 · `medium`

$$
F(t -s)G(s) ds.
$$

- **Source transcription:** `F(t -s)G(s) ds.`
- **Context:** In this context we define the convolution of F and G by ∞ F ∗G(t) = -∞
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F94. transform · PDF p.329 · `high`

$$
F(s)e^{- (x + i y)s} ds
$$

- **Source transcription:** `F(s)e-(x+iy)sds`
- **Context:** can compute the Laplace transform ∞ (LF)(x + iy) = -∞
- **Transcription note:** clean mathematical typography

### F95. equation-or-identity · PDF p.329 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
(LF)(x + iy) =
```

- **Source transcription:** `(LF)(x + iy) =`
- **Context:** ∞ F(s)e-(x+iy)sds -∞
- **Transcription note:** expression appears truncated

### F96. mathematical-expression · PDF p.329 · `high`

$$
F(s)^{-\infty}e^{- (x + i y)s} ds
$$

- **Source transcription:** `-∞F(s)e-(x+iy)sds`
- **Context:** F(s)e-(x+iy)sds (LF)(x + iy) = = whenever x and y are real and x is sufficiently large. If
- **Transcription note:** clean mathematical typography

### F97. mathematical-expression · PDF p.329 · `high`

$$
F(s)e^{- zs} ds,
$$

- **Source transcription:** `F(s)e-zsds,`
- **Context:** we use the more natural notation ∞ (LF)(z) = -∞
- **Transcription note:** clean mathematical typography

### F98. equation-or-identity · PDF p.329 · `high`

$$
(LF)(z) =_{-\infty}
$$

- **Source transcription:** `(LF)(z) =-∞`
- **Context:** ∞ F(s)e-zsds,
- **Transcription note:** clean mathematical typography

### F99. definition · PDF p.330 · `high`

$$
\mathbb{R} \to [-1, 1]
$$

- **Source transcription:** `R →[-1, 1]`
- **Context:** in some form. One way to define the sine function sin : others. One of the most important of these new transforms is In almost all branches of mathematics one measures
- **Transcription note:** clean mathematical typography

### F100. definition · PDF p.330 · `high`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
\le \theta < 2\pi
```

- **Source transcription:** `⩽θ < 2π`
- **Context:** This definition makes sense when 0 ⩽θ < 2π. One
- **Transcription note:** clean mathematical typography

### F101. definition · PDF p.330 · `high`

$$
F(t) ←\to _{-\infty} F(s)K(\lambda -s) ds
$$

- **Source transcription:** `F(t) ←→-∞F(s)K(λ -s) ds`
- **Context:** ∞ then defines sin θ to be the length PB, where P is the tant that this length be taken with the correct sign. If or, more generally,
- **Transcription note:** clean mathematical typography

### F102. inequality · PDF p.330 · `high`

$$
0 < \theta < \pi
$$

- **Source transcription:** `0 < θ < π`
- **Context:** 0 < θ < π then we take the positive sign, whereas if
- **Transcription note:** clean mathematical typography

### F103. inequality · PDF p.330 · `high`

$$
\pi < \theta < 2\pi
$$

- **Source transcription:** `π < θ < 2π`
- **Context:** π < θ < 2π we take the negative sign. In other words,
- **Transcription note:** clean mathematical typography

### F104. definition · PDF p.330 · `high`

$$
F(t) ←\to _{-\infty} F(s)\kappa (s, \lambda ) ds.
$$

- **Source transcription:** `F(t) ←→-∞F(s)κ(s, λ) ds.`
- **Context:** ∞ π < θ < 2π we take the negative sign. In other words, Another interesting transform is the Radon or x- The sine function is, at the moment, defined on the
- **Transcription note:** clean mathematical typography

### F105. definition · PDF p.330 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
[0, 2\pi )
```

- **Source transcription:** `[0, 2π)`
- **Context:** interval [0, 2π). To define it on all of R one simply
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F106. mathematical-expression · PDF p.330 · `high`

$$
(2\pi n + \theta )
$$

- **Source transcription:** `(2πn + θ)`
- **Context:** it satisfies the relation sin θ = sin(2πn + θ) for any
- **Transcription note:** clean mathematical typography

### F107. equation-or-identity · PDF p.330 · `high`

$$
y = f(x)
$$

- **Source transcription:** `y = f(x)`
- **Context:** The formula for the arc-length of a curve y = f(x)
- **Transcription note:** clean mathematical typography

### F108. equation-or-identity · PDF p.330 · `high`

$$
y = a \text{and} y = b
$$

- **Source transcription:** `y = a and y = b`
- **Context:** The formula for the arc-length of a curve y = f(x) ∞ (Rf)(u, v) = f(tu + v) dt,
- **Transcription note:** clean mathematical typography

### F109. mathematical-expression · PDF p.330 · `high`

$$
f(t_{-\infty}u + v) dt,
$$

- **Source transcription:** `-∞f(tu + v) dt,`
- **Context:** between y = a and y = b is (Rf)(u, v) = which tells us how much radiation is absorbed along the line in direction u that goes through a vector v per-
- **Transcription note:** clean mathematical typography

### F110. equation-or-identity · PDF p.330 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
(Rf )(u, v) =
```

- **Source transcription:** `(Rf)(u, v) =`
- **Context:** ∞ between y = a and y = b is f(tu + v) dt, -∞
- **Transcription note:** expression appears truncated

### F111. equation-or-identity · PDF p.330 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
= (x,
```

- **Source transcription:** `= (x,`
- **Context:** length of the circle between the points P = (x, sin θ)
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters


## Theorems, propositions, and theory statements

### T1. Formula / identity · PDF p.326-330 · `medium`

If ∞ ∑ a r e i rθ, f(θ) = r =-∞ then, arguing formally, π π ∞ ∑ f(θ) e - i kθ d θ = a r e i (r - k)θ d θ 2 π 2 π - π - π r =-∞ π ∞ ∑ a r e i (r - k)θ d θ = 2 π - π r =-∞ π ∞ ∑ a r cos (r - k)θ + i sin (r - k)θ d θ = a k. = 2 π - π r =-∞ If we write π f(θ) e - i kθ d θ, f (k) ˆ = 2 π - π then we obtain the celebrated Fourier sum formula ∞ ∑ f(r) ˆ e i rθ.

### T2. Theorem · PDF p.326-330 · `high`

(1) f(θ) = r =-∞ dirichlet [VI.36] proved that this formula holds in its natural interpretation for reasonably well-behaved functions, but the question of the appropriate interpretation and proof for wider classes of functions took much longer to settle (see carleson’s theorem [V.5]).

### T3. Theory statement · PDF p.326-330 · `medium`

For example, if a r r m + 3 forms a bounded sequence, then the rules for term-by-term differentiation show that H a is continuously m times differentiable, and if f is m times continuously differentiable, then repeated integration by parts shows that the numbers r m ˆ f(r) form a bounded sequence.

### T4. Formula / identity · PDF p.326-330 · `medium`

We can use the Fourier sum formula to obtain the formula ∞ ∑ f(r)Te ˆ r Tf(θ) = (θ) r =-∞ ∞ ∑ γ r f(r)e ˆ r (θ). = r =-∞ In this context, it makes sense to think of f as the weighted sum of simple signals e k of frequency k.

### T5. Formula / identity · PDF p.326-330 · `medium`

If F is a reasonably well-behaved function F : R → C, then we define its Fourier transform F F by the formula ∞ F(t) e - i λs d s.

### T6. Formula / identity · PDF p.326-330 · `medium`

Mathematical Concepts By rescaling the Fourier sum formula (1), we obtain the formula πN ∞ ∑ F(s) e - i rs/N d s e i rt/N F(t) = 2 πN - πN r =-∞ when | t | < πN.

### T7. Formula / identity · PDF p.326-330 · `medium`

If we let N →∞, we obtain, more or less formally, ∞ (F F)(s) e i st d s, F(t) = 2 π -∞ which translates to the marvelous formula (FF F)(t) = 2 πF(- t).

### T8. Formula / identity · PDF p.326-330 · `medium`

Like the Fourier sum formula, this Fourier inversion formula can be proved under a wide range of circumstances, though often at the price of reinterpreting the formula in novel ways.

### T9. Formula / identity · PDF p.326-330 · `medium`

Beautiful though the Fourier inversion formula is, it should be noted that, both in practice and in theory, we often need only the observation that F F = F G implies F = G.

### T10. Formula / identity · PDF p.326-330 · `medium`

The uniqueness of the Fourier transform is often easier to prove and more convenient to use, and it holds over a wider range of conditions than the inversion formula.

### T11. Theorem · PDF p.326-330 · `high`

Many of the deepest results in number theory, such as the prime number theorem [V.26], are most easily obtained by clever uses of the Laplace transform.


## Mathematical concept inventory

- **T. W. Körner — T. W. Körner** · PDF p.326
- **Fourier transform — 傅里叶变换** · PDF p.329
- **Fourier inversion — Fourier inversion** · PDF p.329
- **formula — 公式** · PDF p.329
- **uniqueness of the Fourier trans- — Fourier trans的唯一性** · PDF p.329
- **form — form** · PDF p.329
- **Heisenberg uncertainty principles — Heisenberg uncertainty principles** · PDF p.329
- **Laplace transform — Laplace transform** · PDF p.329
- **Gelfand transform — Gelfand transform** · PDF p.330
- **radians — radians** · PDF p.330
- **commutative Banach algebras — commutative Banach algebras** · PDF p.330
- **integral transforms — integral transforms** · PDF p.330
- **sign — sign** · PDF p.330
- **Radon — Radon** · PDF p.330
- **x- — x** · PDF p.330
- **ray transform — ray transform** · PDF p.330
- **length — length** · PDF p.330
- **tomography problem — tomography 问题** · PDF p.330
- **this the convolution of a and b — 与B的this convolution** · PDF p.326
- **the convolution of F and G by ∞ F(t - s)G(s) d s — F与G ∞ F(t - S)G(S) D S的convolution** · PDF p.326

## Expanded source cross-references

### R1. The Fourier Transform (III.27)

- **Chinese title:** 傅里叶变换
- **Graph node:** `concept-fourier-transform`
- **Occurrences:** 2
- **Evidence PDF pages:** 329, 330
> that occur in physics and some parts of probability theory. For more on the Fourier transform, see [III.27]. III. Mathematical Concepts
> by those who developed them. (See also the fourier transform [III.27], spherical harmonics [III.87], representation theory [IV.9 §3], and wavelets and

### R2. Eigenvalues and Eigenvectors (I.3 §4.3)

- **Chinese title:** Eigenvalues and Eigenvectors
- **Graph node:** `section-article-i-3-some-fundamental-mathematical-definitions-4-3-eigenvalues-and-eigenvectors-49008f3`
- **Occurrences:** 1
- **Evidence PDF pages:** 329
> the quantity e - i kθ. In other words, the functions e k are eigenfunctions [I.3 §4.3] for T. We can use the Fourier sum formula to obtain the formula

### R3. Partial Differential Equations (I.3 §5.4)

- **Chinese title:** 偏微分方程
- **Graph node:** `section-article-i-3-some-fundamental-mathematical-definitions-5-4-partial-differential-equations-ae45c9a`
- **Occurrences:** 1
- **Evidence PDF pages:** 329
> tions, we can use the F -transform to solve important classes of partial differential equations [I.3 §5.4] that occur in physics and some parts of probability

### R4. Holomorphic Functions (I.3 §5.6)

- **Chinese title:** Holomorphic Functions
- **Graph node:** `section-article-i-3-some-fundamental-mathematical-definitions-5-6-holomorphic-functions-bc85223`
- **Occurrences:** 1
- **Evidence PDF pages:** 330
> we see that L F can be considered as a weighted average of holomorphic [I.3 §5.6] (that is, complex differentiable) functions and this can be used to show

### R5. Spherical Harmonics (III.87)

- **Chinese title:** 球谐函数
- **Graph node:** `concept-spherical-harmonics`
- **Occurrences:** 1
- **Evidence PDF pages:** 330
> by those who developed them. (See also the fourier transform [III.27], spherical harmonics [III.87], representation theory [IV.9 §3], and wavelets and

### R6. Generatingfunctionology (IV.18 §2.4)

- **Chinese title:** Generatingfunctionology
- **Graph node:** `section-field-enumerative-combinatorics-2-4-generatingfunctionology-7d754d8`
- **Occurrences:** 1
- **Evidence PDF pages:** 327
> not standard: most mathematicians would simply talk about generating functions [IV.18 §§2.4, 3].) The next two examples show how we can use G -transforms

### R7. Fourier Analysis (IV.9 §3)

- **Chinese title:** Fourier Analysis
- **Graph node:** `section-field-representation-theory-3-fourier-analysis-9c39c87`
- **Occurrences:** 1
- **Evidence PDF pages:** 330
> transform [III.27], spherical harmonics [III.87], representation theory [IV.9 §3], and wavelets and applications [VII.3].)

### R8. The Prime Number Theorem and the Riemann Hypothesis (V.26)

- **Chinese title:** 素数定理与黎曼猜想
- **Graph node:** `result-pnt-rh`
- **Occurrences:** 1
- **Evidence PDF pages:** 330
> in number theory, such as the prime number theorem [V.26], are most easily obtained by clever uses of the Laplace transform.

### R9. Carleson’s Theorem (V.5)

- **Chinese title:** 卡尔松定理
- **Graph node:** `result-carleson`
- **Occurrences:** 1
- **Evidence PDF pages:** 328
> pretation and proof for wider classes of functions took much longer to settle (see carleson’s theorem [V.5]). Aspects of the question are still open today.

### R10. Wavelets and Applications (VII.3)

- **Chinese title:** 小波及其应用
- **Graph node:** `application-wavelet-applications`
- **Occurrences:** 1
- **Evidence PDF pages:** 330
> resentation theory [IV.9 §3], and wavelets and applications [VII.3].)


## Verification boundary

Definition sentences, theory statements, and concept markers come from the PDF text layer; formulae are transcribed from math-font and geometric information. Every item retains a PDF page and confidence flag. Complex matrices, fractions, radicals, scripts, and multiline expressions should still be checked against the source PDF.

<!-- MATH-CONTENT:END -->
