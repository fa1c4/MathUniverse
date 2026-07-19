---
id: concept-fft
lang: en
name: Fast Fourier Transform
name_other: 快速傅里叶变换
name_cn: 快速傅里叶变换
name_en: Fast Fourier Transform
kind: concept
kind_label: Mathematical concept
branch: computation
branch_name: Computation, Algorithms & Numerics
summary: Fast Fourier Transform is presented as a central concept associated with Computation, Algorithms & Numerics. The
  knowledge card records its mathematical role, motivating questions, representative structure, and links to neighboring topics.
summary_cn: 以近线性复杂度计算离散傅里叶变换的算法族。
summary_en: Fast Fourier Transform is presented as a central concept associated with Computation, Algorithms & Numerics. The
  knowledge card records its mathematical role, motivating questions, representative structure, and links to neighboring topics.
intuition: ''
objects:
- discretize
- discrete Fourier transform
- inverse
- convolution
key_ideas: []
questions:
- Is the problem computable?
- How much time and memory does an algorithm require?
- Is the approximation error stable?
section: III.26
book_page: 202
book_page_end: 204
pdf_page: 225
pdf_page_end: 227
author: null
status: null
status_cn: null
status_en: null
level: 2
value: 3.2
color: '#8b5cf6'
keywords:
- 快速傅里叶变换
- Fast Fourier Transform
- III.26
- 计算、算法与数值
- Computation, Algorithms & Numerics
- discretize
- discrete Fourier transform
- inverse
- convolution
source_synopsis_en: Fast Fourier Transform is presented as a central concept associated with Computation, Algorithms & Numerics.
  The knowledge card records its mathematical role, motivating questions, representative structure, and links to neighboring
  topics.
outline: []
parent: null
parent_article: null
content_status: deep-source-theory-card
translation_quality: curated
source_kind: null
source_sha256: fd1469b513e9e80801d8450e5a69d6ce219b4a4f555f41152614b5d95ac8e079
source_character_count: null
content_path: en/computation/concept-fft.md
relations:
- target: branch-computation
  type: belongs_to
  label: belongs to
  note: Fast Fourier Transform belongs to Computation, Algorithms & Numerics.
  directed: true
  weight: 0.55
  hidden: true
  layer: curated
- target: concept-fourier-transform
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Fast Fourier Transform to The Fourier Transform (III.27); 1 occurrence(s) are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 225
  count: 1
  evidence_en:
  - about f by calculating its Fourier coefficients (see the fourier transform [III.27] for a discussion of why). This is
    true for both theoretical and practical reasons,
- target: concept-modular-arithmetic
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Fast Fourier Transform to Modular Arithmetic (III.58); 1 occurrence(s) are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 226
  count: 1
  evidence_en:
  - belonging to the group Z N of integers mod N (see modular arithmetic [III.58]). Let us change our notation to one that
    reflects this. Given a function g defined on
- target: concept-quantum-computation
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Fast Fourier Transform to Quantum Computation (III.74); 1 occurrence(s) are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 227
  count: 1
  evidence_en:
  - 'very surprising application is to quantum computation [III.74]: a famous result of Peter Shor is that one can use a quantum
    computer to factorize large integers'
math_content_version: 0.5.0
source_catalog_id: concept-fft
definition_count: 4
theory_statement_count: 4
formula_count: 28
concept_marker_count: 4
expanded_reference_count: 3
formula_confidence:
  high: 22
  medium: 4
  low: 2
---

# Fast Fourier Transform

> 中文：**快速傅里叶变换**

## Overview

Fast Fourier Transform is presented as a central concept associated with Computation, Algorithms & Numerics. The knowledge card records its mathematical role, motivating questions, representative structure, and links to neighboring topics.

## Knowledge-map coordinates

- Type: **Mathematical concept**
- Branch: **Computation, Algorithms & Numerics**
- Source location: **III.26**
- Printed page: **202**
- PDF page: **225**

## Guiding questions

- Is the problem computable?
- How much time and memory does an algorithm require?
- Is the approximation error stable?

## Direct connections

- **belongs to** → **Computation, Algorithms & Numerics**: Fast Fourier Transform belongs to Computation, Algorithms & Numerics.
- **book cross-reference** → **Fourier Transform**: The source explicitly points from Fast Fourier Transform to Fourier Transform (1 aggregated occurrence).
- **book cross-reference** → **Modular Arithmetic**: The source explicitly points from Fast Fourier Transform to Modular Arithmetic (1 aggregated occurrence).
- **book cross-reference** → **Quantum Computation**: The source explicitly points from Fast Fourier Transform to Quantum Computation (1 aggregated occurrence).

## Provenance and scope

This is an original structural synopsis based on the source hierarchy, page coordinates, and explicit cross-references. It is not a reproduction or paragraph-by-paragraph translation of the book.

<!-- MATH-CONTENT:START -->

# The Fast Fourier Transform: complete mathematical theory card

> 中文: **快速傅里叶变换**

## Source and coverage

- **Source location:** III.26
- **Branch:** computation
- **Definition statements:** 4
- **Theory statements:** 4
- **Formulae:** 28
- **Concept markers:** 4
- **Explicit references:** 3

## Rigorous definitions and definitional statements

### D1. discrete Fourier transform

- **Chinese term:** 离散傅里叶变换
- **Evidence:** PDF p.225-227; confidence `high`

Given a function g defined on Z N we define the discrete Fourier transform of g to be the function ˆ g, also defined on Z N, which is given by the formula g(r) ˆ = N - 1 ∑ g(n)ω - rn, (1) n ∈ Z N where we are writing ω for e 2 π i /N, so that ω - rn = e - 2 π i rn/N.

### D2. convolution

- **Chinese term:** convolution
- **Evidence:** PDF p.225-227; confidence `high`

Another calculation that becomes easy is the convolution of two sequences, which is defined as follows.

### D3. convolution

- **Chinese term:** convolution
- **Evidence:** PDF p.225-227; confidence `high`

If a = (a 0, a 1, a 2,..., a m) and b = (b 0, b 1, b 2,..., b n) are two sequences, then their convolution is the sequence c = (c 0, c 1, c 2,..., c m + n), where each c r is defined to be a 0 b r + a 1 b r - 1 + · · · + a r b 0.

### D4. Definition 4

- **Chinese term:** Definition 4
- **Evidence:** PDF p.225-227; confidence `medium`

This sequence is denoted by a ∗ b.


## Formulae and mathematical expressions

Formulae are transcribed from the PDF math fonts, script positions, and layout into Markdown LaTeX. Each item retains its Unicode source transcription, page, and confidence; `low` and `medium` items should be checked against the source page. Formula candidates that are incomplete or contain mixed prose are retained as plain-text source fragments instead of being sent to the math renderer.

### F1. mathematical-expression · PDF p.225 · `high`

$$
:\mathbb{R} \to \mathbb{R}
$$

- **Source transcription:** `: R →R`
- **Context:** : R →R is a periodic function with period 1,
- **Transcription note:** clean mathematical typography

### F2. transform · PDF p.226 · `high`

$$
g(0) + \omega ^{- 2 r} g(2) + \omega ^{- 4 r} g(4) + \omega ^{- 6 r} g(6)
$$

- **Source transcription:** `g(0) + ω-2rg(2) + ω-4rg(4) + ω-6rg(6)`
- **Context:** + ω-r(g(1) + ω-2rg(3) + ω-4rg(5) + ω-6rg(7)), important properties of Fourier transforms is that they g(1) + ω-2rg(3) + ω-4rg(5) + ω-6rg(7) F(N) = 2F(N/2) + CN.
- **Transcription note:** clean mathematical typography

### F3. transform · PDF p.226 · `high`

$$
f (r)^ = f(x)e^{- 2 \pi i rx} dx.
$$

- **Source transcription:** `f (r)^ =f(x)e-2πirxdx.`
- **Context:** The rth Fourier coefficient of f is given by the formula and If we do not have an explicit formula for the integral
- **Transcription note:** clean mathematical typography

### F4. transform · PDF p.226 · `high`

$$
g(1) + \omega ^{- 2 r} g(3) + \omega ^{- 4 r} g(5) + \omega ^{- 6 r} g(7)
$$

- **Source transcription:** `g(1) + ω-2rg(3) + ω-4rg(5) + ω-6rg(7)`
- **Context:** important properties of Fourier transforms is that they g(0) + ω-2rg(2) + ω-4rg(4) + ω-6rg(6) F(N) = 2F(N/2) + CN.
- **Transcription note:** clean mathematical typography

### F5. inequality · PDF p.226 · `high`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
\le n \le 3,
```

- **Source transcription:** `⩽n ⩽3,`
- **Context:** For instance, if we set h(n) = g(2n) for 0 ⩽n ⩽3,
- **Transcription note:** clean mathematical typography

### F6. equation-or-identity · PDF p.226 · `high`

$$
h(n) = g(2n)
$$

- **Source transcription:** `h(n) = g(2n)`
- **Context:** For instance, if we set h(n) = g(2n) for 0 ⩽n ⩽3,
- **Transcription note:** clean mathematical typography

### F7. definition · PDF p.226 · `high`

$$
h(0) + \psi ^{- r} h(1) + \psi ^{- 2 r} h(2) + \psi ^{- 3 r} h(3)
$$

- **Source transcription:** `h(0) + ψ-rh(1) + ψ-2rh(2) + ψ-3rh(3)`
- **Context:** and write ψ for ω2= e2πi/4, then the first expression integral numerically, and a natural way to do that is to discretize it: that is, turn it into a sum of the form think of h as being defined on Z4, then this is precisely
- **Transcription note:** clean mathematical typography

### F8. definition · PDF p.226 · `high`

$$
N^{- 1} \int\frac{N}{n}\frac{-}{=}\frac{1}{0}f(n/N)e^{- 2 \pi i rn/N}. \text{if} f
$$

- **Source transcription:** `N-1Nn=-01f(n/N)e-2πirn/N. If f`
- **Context:** to discretize it: that is, turn it into a sum of the form think of h as being defined on Z4, then this is precisely the formula for h(r)^. lating and r is not too big, then this should be a good
- **Transcription note:** clean mathematical typography

### F9. mathematical-expression · PDF p.226 · `medium`

$$
h(r)^.
$$

- **Source transcription:** `h(r)^.`
- **Context:** the formula for h(r)^.
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F10. equation-or-identity · PDF p.226 · `high`

$$
F(N) = 2F(N/2) + CN.
$$

- **Source transcription:** `F(N) = 2F(N/2) + CN.`
- **Context:** g(0) + ω-2rg(2) + ω-4rg(4) + ω-6rg(6) g(1) + ω-2rg(3) + ω-4rg(5) + ω-6rg(7)
- **Transcription note:** clean mathematical typography

### F11. transform · PDF p.226 · `high`

$$
g(r)^ = N^{- 1} \sum
$$

- **Source transcription:** `g(r)^ = N-1 \sum`
- **Context:** The interpretation of this is that in order to work out the formula the N values of the transform of a function on ZN, it is g(n)ω-rn,
- **Transcription note:** clean mathematical typography

### F12. transform · PDF p.226 · `high`

$$
g(n)\omega _{n \in \mathbb{Z} N}^{- rn},
$$

- **Source transcription:** `n∈ZNg(n)ω-rn,`
- **Context:** g(r)^ = N-1 \sum the N values of the transform of a function on ZN, it is on ZN/2 and work out N linear combinations, each of where we are writing ω for e2πi/N, so that ω-rn=
- **Transcription note:** clean mathematical typography

### F13. mathematical-expression · PDF p.226 · `high`

$$
\mathbb{Z}_{N/ 2}
$$

- **Source transcription:** `ZN/2`
- **Context:** on ZN/2 and work out N linear combinations, each of
- **Transcription note:** clean mathematical typography

### F14. equation-or-identity · PDF p.226 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
\omega ^{- rn} =
```

- **Source transcription:** `ω-rn=`
- **Context:** where we are writing ω for e2πi/N, so that ω-rn=
- **Transcription note:** expression appears truncated

### F15. mathematical-expression · PDF p.226 · `medium`

$$
F(N/2)
$$

- **Source transcription:** `F(N/2)`
- **Context:** If N is a power of 2, then we can iterate this: F(N/2)
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F16. mathematical-expression · PDF p.226 · `high`

$$
F(N/4) + CN/
$$

- **Source transcription:** `F(N/4) + CN/`
- **Context:** will be at most 2F(N/4) + CN/2, and so on. It is not
- **Transcription note:** clean mathematical typography

### F17. transform · PDF p.226 · `medium`

$$
f (n/N).
$$

- **Source transcription:** `f (n/N).`
- **Context:** tional change is that we have written g(n) instead of hard to show as a result that F(N) is at most CN log N for some constant C, a considerable improvement on The discrete Fourier transform can be thought of
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F18. matrix · PDF p.226 · `high`

$$
N^{- 1} \omega ^{- rn}
$$

- **Source transcription:** `N-1ω-rn`
- **Context:** function g) by an N × N matrix (with entries N-1ω-rn
- **Transcription note:** clean mathematical typography

### F19. definition · PDF p.226 · `high`

$$
g(0) + \omega ^{- r} g(1) + \omega ^{- 2 r} g(2) + \cdot \cdot \cdot + \omega ^{- 7 r} g(7)
$$

- **Source transcription:** `g(0) + ω-rg(1) + ω-2rg(2) + · · · + ω-7rg(7)`
- **Context:** are then lated in a similar way. Another calculation that becomes easy is the convolution of two sequences, which is defined as follows. If a = (a0, a1, a2,..., am) and b =
- **Transcription note:** clean mathematical typography

### F20. equation-or-identity · PDF p.226 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
a = (a_{0}, a_{1}, a_{2}, . . . , a_{m} ) and b =
```

- **Source transcription:** `a = (a0, a1, a2,..., am) and b =`
- **Context:** g(0) + ω-rg(1) + ω-2rg(2) + · · · + ω-7rg(7) easy is the convolution of two sequences, which is for each r between 0 and 7. Now a sum like this can be (b0, b1, b2,..., bn) are two sequences, then their convo-
- **Transcription note:** expression appears truncated

### F21. mathematical-expression · PDF p.226 · `high`

$$
(b_{0}, b_{1}, b_{2},..., b_{n})
$$

- **Source transcription:** `(b0, b1, b2,..., bn)`
- **Context:** (b0, b1, b2,..., bn) are two sequences, then their convo-
- **Transcription note:** clean mathematical typography

### F22. equation-or-identity · PDF p.226 · `high`

$$
each c_{r} c = (c_{0}, c_{1}, c_{2},..., c_{m + n} ), \text{where}
$$

- **Source transcription:** `each cr c = (c0, c1, c2,..., cm+n), where`
- **Context:** (b0, b1, b2,..., bn) are two sequences, then their convorewritten as g(0) + ω-2rg(2) + ω-4rg(4) + ω-6rg(6) This sequence is denoted by a ∗b. One of the most
- **Transcription note:** clean mathematical typography

### F23. mathematical-expression · PDF p.226 · `high`

$$
a_{0}b_{r} + a_{1}b_{r - 1} + \cdot \cdot \cdot + a_{r} b_{0}.
$$

- **Source transcription:** `a0br + a1br-1 + · · · + ar b0.`
- **Context:** (b0, b1, b2,..., bn) are two sequences, then their convorewritten as g(0) + ω-2rg(2) + ω-4rg(4) + ω-6rg(6) This sequence is denoted by a ∗b. One of the most
- **Transcription note:** clean mathematical typography

### F24. definition · PDF p.226 · `high`

$$
g(+0 \omega ) +^{-} \omega ^{r}(g(^{- 2 r}1g() +2 \omega ) +^{-} \omega ^{2 r -}g(^{4 r}3g() +4 \omega ) +^{-} \omega ^{4 r -}g(^{6 r}5g() +6 \omega )^{- 6 r} g(7)),
$$

- **Source transcription:** `g(+0 ω) +- ωr(g(-2r1g() +2 ω) +- ω2r-g(4r3g() +4 ω) +- ω4r-g(6r5g() +6 ω)-6rg(7)),`
- **Context:** lution is the sequence c = (c0, c1, c2,..., cm+n), where each cr is defined to be a0br + a1br-1 + · · · + ar b0. important properties of Fourier transforms is that they g(0) + ω-2rg(2) + ω-4rg(4) + ω-6rg(6)
- **Transcription note:** clean mathematical typography

### F25. mathematical-expression · PDF p.227 · `medium`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
r \mapsto a(r)^ b(r)^
```

- **Source transcription:** `r ↦a(r)^b(r)^`
- **Context:** function r ↦a(r)^b(r)^. Therefore, to work out a∗b we
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F26. mathematical-expression · PDF p.227 · `high`

$$
a_{0} + a_{1}x + \cdot \cdot \cdot + a_{m} x^{m}
$$

- **Source transcription:** `a0 + a1x + · · · + amxm`
- **Context:** convolutions is quick. This immediately leads to a quick way of multiplyb0+b1x+· · ·+bnxntogether, since the coefficients of the product are given by the sequence c = a ∗b. If all
- **Transcription note:** clean mathematical typography

### F27. mathematical-expression · PDF p.227 · `high`

$$
b_{0}+b_{1}x+\cdot \cdot \cdot +b_{n}x^{n}
$$

- **Source transcription:** `b0+b1x+· · ·+bnxn`
- **Context:** b0+b1x+· · ·+bnxntogether, since the coefficients of
- **Transcription note:** clean mathematical typography

### F28. equation-or-identity · PDF p.227 · `high`

$$
c = a \ast b
$$

- **Source transcription:** `c = a ∗b`
- **Context:** the product are given by the sequence c = a ∗b. If all
- **Transcription note:** clean mathematical typography


## Theorems, propositions, and theory statements

### T1. Formula / identity · PDF p.225-227 · `medium`

The Fast Fourier Transform The r th Fourier coefficient of f is given by the formula f(x) e - 2 π i rx d x. f (r) ˆ = If we do not have an explicit formula for the integral (as would be the case, for instance, if f were derived from some physical signal rather than a mathematical formula), then we will want to approximate this integral numerically, and a natural way to do that is to discretize it: that is, turn it into a sum of the form N - 1 N - 1 n = 0 f(n/N) e - 2 π i rn/N.

### T2. Formula / identity · PDF p.225-227 · `medium`

Given a function g defined on Z N we define the discrete Fourier transform of g to be the function ˆ g, also defined on Z N, which is given by the formula g(r) ˆ = N - 1 ∑ g(n)ω - rn, (1) n ∈ Z N where we are writing ω for e 2 π i /N, so that ω - rn = e - 2 π i rn/N.

### T3. Formula / identity · PDF p.225-227 · `medium`

If we think of h as being defined on Z 4, then this is precisely the formula for h(r) ˆ.

### T4. Formula / identity · PDF p.225-227 · `medium`

A simple example is the inverse Fourier transform, which has a formula very similar to that of the Fourier transform and can therefore be calculated in a similar way.


## Mathematical concept inventory

- **discretize — discretize** · PDF p.226
- **discrete Fourier transform — 离散傅里叶变换** · PDF p.226
- **inverse — inverse** · PDF p.226
- **convolution — convolution** · PDF p.226

## Expanded source cross-references

### R1. The Fourier Transform (III.27)

- **Chinese title:** 傅里叶变换
- **Graph node:** `concept-fourier-transform`
- **Occurrences:** 1
- **Evidence PDF pages:** 225
> about f by calculating its Fourier coefficients (see the fourier transform [III.27] for a discussion of why). This is true for both theoretical and practical reasons,

### R2. Modular Arithmetic (III.58)

- **Chinese title:** 模算术
- **Graph node:** `concept-modular-arithmetic`
- **Occurrences:** 1
- **Evidence PDF pages:** 226
> belonging to the group Z N of integers mod N (see modular arithmetic [III.58]). Let us change our notation to one that reflects this. Given a function g defined on

### R3. Quantum Computation (III.74)

- **Chinese title:** 量子计算
- **Graph node:** `concept-quantum-computation`
- **Occurrences:** 1
- **Evidence PDF pages:** 227
> very surprising application is to quantum computation [III.74]: a famous result of Peter Shor is that one can use a quantum computer to factorize large integers


## Verification boundary

Definition sentences, theory statements, and concept markers come from the PDF text layer; formulae are transcribed from math-font and geometric information. Every item retains a PDF page and confidence flag. Complex matrices, fractions, radicals, scripts, and multiline expressions should still be checked against the source PDF.

<!-- MATH-CONTENT:END -->
