---
id: section-field-harmonic-analysis-2-example-fourier-summation-118387b
lang: en
name: 'Example: Fourier Summation'
name_other: 例子：傅里叶求和
name_cn: 例子：傅里叶求和
name_en: 'Example: Fourier Summation'
kind: section
kind_label: Source section
branch: analysis
branch_name: Analysis
summary: 'Within “Harmonic Analysis,” this section organizes representative examples and shows what they reveal for “Example:
  Fourier Summation.” It is indexed as part of Analysis and connected to the source hierarchy and every explicit cross-reference
  detected in the book.'
summary_cn: 本节围绕“例子：傅里叶求和”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“调和分析”以及分析知识体系中的位置。
summary_en: 'Within “Harmonic Analysis,” this section organizes representative examples and shows what they reveal for “Example:
  Fourier Summation.” It is indexed as part of Analysis and connected to the source hierarchy and every explicit cross-reference
  detected in the book.'
intuition: ''
objects:
- almost everywhere
- maximal operator
- Fejér summation
- operators
- Weierstrass approximation theorem
- Hardy-Littlewood maximal inequality
- local
- global
- spatial variable
- frequency variable
- uniform boundedness
- principle
- Stein’s maximal
- only
- a trigonometric polynomial
key_ideas: []
questions:
- Does a limit exist?
- Can error be controlled?
- What does the spectrum of a function or operator reveal?
section: IV.11 §2
book_page: 451
book_page_end: 453
pdf_page: 474
pdf_page_end: 476
author: Terence Tao
status: null
status_cn: null
status_en: null
level: 3
value: 2.45
color: '#fb7185'
keywords:
- 例子：傅里叶求和
- 'Example: Fourier Summation'
- IV.11 §2
- 调和分析
- Harmonic Analysis
- almost everywhere
- maximal operator
- Fejér summation
- operators
- Weierstrass approximation theorem
- Hardy-Littlewood maximal inequality
- local
- global
- spatial variable
- frequency variable
- uniform boundedness
- principle
- Stein’s maximal
- only
- a trigonometric polynomial
source_synopsis_en: ''
outline: []
parent: field-harmonic-analysis
parent_article: field-harmonic-analysis
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: a9365510411f07cdc6808aae969b3d73344cf9630a991efbd5b8f39a3a870d52
source_character_count: 9601
content_path: en/analysis/section-field-harmonic-analysis-2-example-fourier-summation-118387b.md
relations:
- target: field-harmonic-analysis
  type: belongs_to
  label: belongs to
  note: 'Example: Fourier Summation is a source-section node nested under Harmonic Analysis.'
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: result-carleson
  type: cross_reference
  label: book cross-reference
  note: 'The source explicitly points from Example: Fourier Summation to Carleson’s Theorem (V.5); 1 occurrence(s) are aggregated.'
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 476
  count: 1
  evidence_en:
  - famous open problem, eventually answered by carleson’s theorem [V.5] and an extension of it by Hunt. Carleson proved that
    one has an estimate of the form
- target: result-inequalities
  type: cross_reference
  label: book cross-reference
  note: 'The source explicitly points from Example: Fourier Summation to Inequalities (V.19); 2 occurrence(s) are aggregated.'
  directed: true
  weight: 0.48
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 475
  count: 2
  evidence_en:
  - then ∥ F N g - g ∥ L ∞ ⩽ ε , and then we use the triangle inequality [V.19] to say that ∥ F N f - f ∥ L ∞
  - A similar argument (using minkowski’s integral inequality [V.19] instead of the triangle inequality) shows that ∥ F N
    f ∥ L p ⩽ ∥ f ∥ L p for all 1
- target: concept-measures
  type: cross_reference
  label: book cross-reference
  note: 'The source explicitly points from Example: Fourier Summation to Measures (III.55); 1 occurrence(s) are aggregated.'
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 475
  count: 1
  evidence_en:
  - where , meaning that the set of x for which S N f(x) does not converge to x has measure [III.55] zero. If instead one
    assumes only that f is absolutely integrable, then
math_content_version: 0.5.0
source_catalog_id: section-field-harmonic-analysis-2-example-fourier-summation-118387b
definition_count: 2
theory_statement_count: 15
formula_count: 43
concept_marker_count: 18
expanded_reference_count: 3
formula_confidence:
  high: 35
  low: 7
  medium: 1
---

# Example: Fourier Summation

> 中文：**例子：傅里叶求和**

## Overview

Within “Harmonic Analysis,” this section organizes representative examples and shows what they reveal for “Example: Fourier Summation.” It is indexed as part of Analysis and connected to the source hierarchy and every explicit cross-reference detected in the book.

## Knowledge-map coordinates

- Type: **Source section**
- Branch: **Analysis**
- Source location: **IV.11 §2**
- Printed page: **451**
- PDF page: **474**
- Author: **Terence Tao**
- Parent article: **Harmonic Analysis** / 调和分析

## Guiding questions

- Does a limit exist?
- Can error be controlled?
- What does the spectrum of a function or operator reveal?

## Direct connections

- **belongs to** → **Harmonic Analysis**: Example: Fourier Summation is a source-section node nested under Harmonic Analysis.
- **book cross-reference** → **Carleson's Theorem**: The source explicitly points from Example: Fourier Summation to Carleson's Theorem (1 aggregated occurrence).
- **book cross-reference** → **Inequalities**: The source explicitly points from Example: Fourier Summation to Inequalities (2 aggregated occurrences).
- **book cross-reference** → **Measures**: The source explicitly points from Example: Fourier Summation to Measures (1 aggregated occurrence).

## Provenance and scope

This is an original structural synopsis based on the source hierarchy, page coordinates, and explicit cross-references. It is not a reproduction or paragraph-by-paragraph translation of the book.

<!-- MATH-CONTENT:START -->

# Example: Fourier Summation: complete mathematical theory card

> 中文: **Example: Fourier Summation**

## Source and coverage

- **Source location:** IV.11 §2
- **Branch:** analysis
- **Definition statements:** 2
- **Theory statements:** 15
- **Formulae:** 43
- **Concept markers:** 18
- **Explicit references:** 3

## Rigorous definitions and definitional statements

### D1. a trigonometric polynomial

- **Chinese term:** trigonometric 多项式
- **Evidence:** PDF p.474-476; confidence `high`

A function like this, which can be written as a finite linear combination of functions of the form sin (nx) and cos (nx), is called a trigonometric polynomial.

### D2. Definition 2

- **Chinese term:** Definition 2
- **Evidence:** PDF p.474-476; confidence `medium`

We can then define the Fourier coefficients f (n) ˆ of f, using exactly the formula we had above for c n : 2 π f(x) e - i nx d x. f (n) ˆ = 2 π The example of trigonometric polynomials now suggests that one should have the identity ∞ ∑ f (n) ˆ e i nx, f(x) = n =-∞ expressing f as a sort of “infinite trigonometric polynomial,” but this is not always true, and even when it is true it takes some effort to justify it rigorously, or even to say precisely what the infinite sum means.


## Formulae and mathematical expressions

Formulae are transcribed from the PDF math fonts, script positions, and layout into Markdown LaTeX. Each item retains its Unicode source transcription, page, and confidence; `low` and `medium` items should be checked against the source page. Formula candidates that are incomplete or contain mixed prose are retained as plain-text source fragments instead of being sent to the math renderer.

### F1. equation-or-identity · PDF p.474 · `high`

$$
c_{n =- N n}
$$

- **Source transcription:** `n=-Ncn`
- **Context:** n=-Ncneinx for some N and some choice of coef-
- **Transcription note:** clean mathematical typography

### F2. equation-or-identity · PDF p.474 · `high`

$$
c_{n} = f(x)e^{- i nx} dx.
$$

- **Source transcription:** `cn =f(x)e-inxdx.`
- **Context:** n=-Ncneinx for some N and some choice of coef- 2π
- **Transcription note:** clean mathematical typography

### F3. equation-or-identity · PDF p.474 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
f (n)^ =
```

- **Source transcription:** `f (n)^ =`
- **Context:** 2π f(x)e-inxdx. ∞
- **Transcription note:** expression appears truncated

### F4. mathematical-expression · PDF p.474 · `high`

$$
f(x)e^{- i nx} dx.
$$

- **Source transcription:** `f(x)e-inxdx.`
- **Context:** 2π f (n)^ =
- **Transcription note:** clean mathematical typography

### F5. equation-or-identity · PDF p.474 · `high`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
f(x) =_{n =-\infty} f (n)^ e^{i nx},
```

- **Source transcription:** `f(x) =n=-∞f (n)^einx,`
- **Context:** ∞ \sum N
- **Transcription note:** clean mathematical typography

### F6. mathematical-expression · PDF p.474 · `high`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
f (n)^ e^{i nx}.
```

- **Source transcription:** `f (n)^einx.`
- **Context:** N \sum SNf(x) = n=-N
- **Transcription note:** clean mathematical typography

### F7. equation-or-identity · PDF p.474 · `high`

$$
S_{N} f(x) =_{n =- N}
$$

- **Source transcription:** `SNf(x) =n=-N`
- **Context:** \sum f (n)^einx.
- **Transcription note:** clean mathematical typography

### F8. mathematical-expression · PDF p.475 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
Ny)_{2}
```

- **Source transcription:** `2Ny)`
- **Context:** π sin2(1 FNf(x) = f(x -y) dy.
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F9. equation-or-identity · PDF p.475 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
F_{N} f(x) =
```

- **Source transcription:** `FNf(x) =`
- **Context:** sin2(1 2Ny) f(x -y) dy. N sin2(1
- **Transcription note:** expression appears truncated

### F10. mathematical-expression · PDF p.475 · `high`

$$
N_{- \pi} \sin_{2}(\frac{1}{2}y)f(x -y) dy.
$$

- **Source transcription:** `-πN sin2(12y)f(x -y) dy.`
- **Context:** 2Ny) FNf(x) = The precise form of this expression is less important than two properties of the function
- **Transcription note:** clean mathematical typography

### F11. equation-or-identity · PDF p.475 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
u(y) =N \sin\frac{2}{2}(Ny)\frac{1}{2}y)
```

- **Source transcription:** `u(y) =N sin22(Ny)12y)`
- **Context:** than two properties of the function sin2(1 that we shall use. One is that u(y) is always nonneg- π
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F12. inequality · PDF p.475 · `high`

$$
< p < \infty
$$

- **Source transcription:** `< p < ∞`
- **Context:** any 0 < p < ∞, and even though it does not have
- **Transcription note:** clean mathematical typography

### F13. equation-or-identity · PDF p.475 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
u(y)_{- \pi} dy =
```

- **Source transcription:** `-πu(y) dy =`
- **Context:** π ative and the other is that facts allow us to say that
- **Transcription note:** expression appears truncated

### F14. mathematical-expression · PDF p.475 · `high`

$$
S_{N} f(x)
$$

- **Source transcription:** `SNf(x)`
- **Context:** where, meaning that the set of x for which SNf(x) does
- **Transcription note:** clean mathematical typography

### F15. equation-or-identity · PDF p.475 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
F_{N} h(x) =
```

- **Source transcription:** `FNh(x) =`
- **Context:** facts allow us to say that π u(y)h(x -y) dy -π
- **Transcription note:** expression appears truncated

### F16. inequality · PDF p.475 · `high`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
\le ∥^{-}h^{\pi}∥_{L}u(y)h(x_{\infty - \pi}u(y) - dy)y d = ∥yh∥_{L \infty} .
```

- **Source transcription:** `⩽∥-hπ∥Lu(y)h(x∞-πu(y) - dy)y d = ∥yh∥L∞.`
- **Context:** π FNh(x) = That is, ∥FNh∥L∞⩽∥h∥L∞for any bounded function h. To apply this result, we choose a trigonometric poly-
- **Transcription note:** clean mathematical typography

### F17. inequality · PDF p.475 · `high`

$$
< p \le \infty
$$

- **Source transcription:** `< p ⩽∞`
- **Context:** Lptopology for every p such that 0 < p ⩽∞. The
- **Transcription note:** clean mathematical typography

### F18. inequality · PDF p.475 · `high`

$$
∥F_{N} h∥_{L \infty} \le ∥h∥_{L \infty}
$$

- **Source transcription:** `∥FNh∥L∞⩽∥h∥L∞`
- **Context:** That is, ∥FNh∥L∞⩽∥h∥L∞for any bounded function h.
- **Transcription note:** clean mathematical typography

### F19. inequality · PDF p.475 · `high`

$$
∥f -g∥_{L \infty} \le \varepsilon
$$

- **Source transcription:** `∥f -g∥L∞⩽ε`
- **Context:** That is, ∥FNh∥L∞⩽∥h∥L∞for any bounded function h. To apply this result, we choose a trigonometric polywell. As mentioned above, if we choose N large enough, then ∥FNg -g∥L∞⩽ε, and then we use the triangle
- **Transcription note:** clean mathematical typography

### F20. equation-or-identity · PDF p.475 · `high`

$$
h = f -g.
$$

- **Source transcription:** `h = f -g.`
- **Context:** That is, ∥FNh∥L∞⩽∥h∥L∞for any bounded function h. To apply this result, we choose a trigonometric polywell. As mentioned above, if we choose N large enough, then ∥FNg -g∥L∞⩽ε, and then we use the triangle
- **Transcription note:** clean mathematical typography

### F21. inequality · PDF p.475 · `high`

$$
∥F_{N} h∥_{L \infty} = ∥F_{N} f -F_{N} g∥_{L \infty} \le \varepsilon
$$

- **Source transcription:** `∥FNh∥L∞= ∥FNf -FNg∥L∞⩽ε`
- **Context:** That is, ∥FNh∥L∞⩽∥h∥L∞for any bounded function h. To apply this result, we choose a trigonometric polywell. As mentioned above, if we choose N large enough, then ∥FNg -g∥L∞⩽ε, and then we use the triangle
- **Transcription note:** clean mathematical typography

### F22. inequality · PDF p.475 · `high`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
|_{N> 0}S_{N} f(x)|.
```

- **Source transcription:** `N>0 |SNf(x)|.`
- **Context:** sum SNf(x), as well as estimates connected with the closely related maximal operator, which takes f to the As these results are a little tricky to prove, let us first discuss a simpler result, in which the Dirichlet summa-
- **Transcription note:** clean mathematical typography

### F23. inequality · PDF p.475 · `high`

$$
∥F_{N} g -g∥_{L \infty} \le \varepsilon
$$

- **Source transcription:** `∥FNg -g∥L∞⩽ε`
- **Context:** then ∥FNg -g∥L∞⩽ε, and then we use the triangle
- **Transcription note:** clean mathematical typography

### F24. inequality · PDF p.475 · `high`

$$
∥F^{N} f -\le f∥∥^{L}F_{N}^{\infty} f -F_{N} g∥_{L \infty} + ∥F_{N} g -g∥_{L \infty} + ∥g -f ∥_{L \infty}.
$$

- **Source transcription:** `∥FNf -⩽f∥∥LF∞Nf -FNg∥L∞+ ∥FNg -g∥L∞+ ∥g -f ∥L∞.`
- **Context:** then ∥FNg -g∥L∞⩽ε, and then we use the triangle inequality [V.19] to say that Since each term on the right-hand side is at most ε, this shows that ∥FNf -f∥L∞is at most 3ε. And since
- **Transcription note:** clean mathematical typography

### F25. mathematical-expression · PDF p.475 · `high`

$$
∥F_{N} f -f∥_{L \infty}
$$

- **Source transcription:** `∥FNf -f∥L∞`
- **Context:** this shows that ∥FNf -f∥L∞is at most 3ε. And since
- **Transcription note:** clean mathematical typography

### F26. equation-or-identity · PDF p.475 · `high`

$$
F_{N} =N 1(S_{0} + \cdot \cdot \cdot + S_{N - 1} ).
$$

- **Source transcription:** `FN =N 1(S0 + · · · + SN-1).`
- **Context:** age of the first N Dirichlet operators: that is, it is given by the formula It is not hard to show that if SNf converges to f, then so does FNf. However, by averaging the SNf we allow
- **Transcription note:** clean mathematical typography

### F27. inequality · PDF p.475 · `high`

$$
∥F_{N} f∥_{L p} \le ∥f∥_{L p}
$$

- **Source transcription:** `∥FNf∥Lp ⩽∥f∥Lp`
- **Context:** A similar argument (using minkowski’s integral inequality [V.19] instead of the triangle inequality) ⩽p ⩽∞,
- **Transcription note:** clean mathematical typography

### F28. inequality · PDF p.475 · `high`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
\le p \le \infty ,
```

- **Source transcription:** `⩽p⩽∞,`
- **Context:** inequality [V.19] instead of the triangle inequality) shows that ∥FNf∥Lp ⩽∥f∥Lp for all 1 f ∈Lp, and N ⩾1. As a consequence, one can modify the above argument to show that FNf converges
- **Transcription note:** clean mathematical typography

### F29. mathematical-expression · PDF p.475 · `high`

$$
f \in L^{p}
$$

- **Source transcription:** `f ∈Lp`
- **Context:** f ∈Lp, and N ⩾1. As a consequence, one can mod-
- **Transcription note:** clean mathematical typography

### F30. inequality · PDF p.475 · `high`

$$
∥\sup_{N} |F_{N} f|∥_{L p} \le C_{p}∥f∥_{L p}
$$

- **Source transcription:** `∥supN |FNf|∥Lp ⩽Cp∥f∥Lp`
- **Context:** mal inequality) asserts that, for every 1 < p ⩽∞, there exists a constant Cp such that one has the inequality quence, one can show that FNf converges to f almost ∈Lpand 1 < p ⩽∞. A
- **Transcription note:** clean mathematical typography

### F31. equation-or-identity · PDF p.475 · `high`

$$
S_{N} f = f
$$

- **Source transcription:** `SNf = f`
- **Context:** nomial, since then SNf = f for every N from some
- **Transcription note:** clean mathematical typography

### F32. inequality · PDF p.475 · `high`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
\in L^{p} and 1 < p \le \infty
```

- **Source transcription:** `∈Lpand 1 < p ⩽∞`
- **Context:** ∥supN |FNf|∥Lp ⩽Cp∥f∥Lp for all f ∈Lp; as a consequence, one can show that FNf converges to f almost everywhere for every f slight modification of this argument also allows one
- **Transcription note:** clean mathematical typography

### F33. equation-or-identity · PDF p.476 · `high`

$$
f = f_{1} +\cdot \cdot \cdot +f_{k}
$$

- **Source transcription:** `f = f1 +· · ·+fk`
- **Context:** pose it as a sum f = f1 +· · ·+fk, with each function fi
- **Transcription note:** clean mathematical typography

### F34. inequality · PDF p.476 · `high`

$$
∥S_{N} f∥_{L p} \le C_{p}∥f∥_{L p}
$$

- **Source transcription:** `∥SNf∥Lp ⩽Cp∥f∥Lp`
- **Context:** every p in this range there exists a positive real numpose it as a sum f = f1 +· · ·+fk, with each function fi “localized” in the sense that its support (the set of valtion f in Lpand every nonnegative integer N. As a
- **Transcription note:** clean mathematical typography

### F35. equation-or-identity · PDF p.476 · `low`

$$
f_{i}(x) \ne
$$

- **Source transcription:** `fi(x) ̸=`
- **Context:** ues x for which fi(x) ̸= 0) has a small diameter. This
- **Transcription note:** expression appears truncated

### F36. transform · PDF p.476 · `high`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
= 1 and p = \infty ,
```

- **Source transcription:** `= 1 and p= ∞,`
- **Context:** the process to the Fourier transform f^ of f. Having on SN fails at the endpoints p split f up like this, one can carry out estimates for and from this one can also show that the convergence
- **Transcription note:** clean mathematical typography

### F37. inequality · PDF p.476 · `high`

$$
∥\sup_{N} |S_{N} f |∥_{L p} \le C_{p}∥f∥_{L p}
$$

- **Source transcription:** `∥supN |SNf |∥Lp ⩽Cp∥f∥Lp`
- **Context:** Carleson proved that one has an estimate of the form the individual components, one can use crude tools such as the triangle inequality or more refined tools, Hunt generalized the proof to cover all p with 1 <
- **Transcription note:** clean mathematical typography

### F38. definition · PDF p.476 · `high`

$$
f :\mathbb{R} \to \mathbb{C}
$$

- **Source transcription:** `f : R →C`
- **Context:** function f : R →C, defined (for suitably nice functions
- **Transcription note:** clean mathematical typography

### F39. mathematical-expression · PDF p.476 · `medium`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
|f(\xi )^ |
```

- **Source transcription:** `|f(ξ)^|`
- **Context:** equal to 1, it follows that |f(ξ)^| is at most
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F40. inequality · PDF p.476 · `high`

$$
∥f^∥_{L \infty} \le ∥f∥_{L 1}
$$

- **Source transcription:** `∥f^∥L∞⩽∥f∥L1`
- **Context:** This tells us that ∥f^∥L∞⩽∥f∥L1, at least if f ∈L1. In
- **Transcription note:** clean mathematical typography

### F41. mathematical-expression · PDF p.476 · `high`

$$
f \in L^{1}
$$

- **Source transcription:** `f ∈L1`
- **Context:** This tells us that ∥f^∥L∞⩽∥f∥L1, at least if f ∈L1. In
- **Transcription note:** clean mathematical typography

### F42. mathematical-expression · PDF p.476 · `high`

$$
f^ \in L^{\infty}
$$

- **Source transcription:** `f^ ∈L∞`
- **Context:** particular, f^ ∈L∞. Secondly, the Plancherel theorem, a
- **Transcription note:** clean mathematical typography

### F43. transform · PDF p.476 · `high`

$$
∥f^∥_{L 2}
$$

- **Source transcription:** `∥f^∥L2`
- **Context:** very basic fact of Fourier analysis, tells us that ∥f^∥L2 is
- **Transcription note:** clean mathematical typography


## Theorems, propositions, and theory statements

### T1. Formula / identity · PDF p.474-476 · `medium`

If we know that f can be expressed in this form, then we can work out the coefficient c n quite easily: it is given by the formula 2 π f(x) e - i nx d x. c n = 2 π It is a remarkable and very important fact that we can say something similar about a much wider class of functions—if, that is, we now allow infinite linear combinations.

### T2. Formula / identity · PDF p.474-476 · `medium`

We can then define the Fourier coefficients f (n) ˆ of f, using exactly the formula we had above for c n : 2 π f(x) e - i nx d x. f (n) ˆ = 2 π The example of trigonometric polynomials now suggests that one should have the identity ∞ ∑ f (n) ˆ e i nx, f(x) = n =-∞ expressing f as a sort of “infinite trigonometric polynomial,” but this is not always true, and even when it is true it takes some effort to justify it rigorously, or even to say precisely what the infinite sum means.

### T3. Formula / identity · PDF p.474-476 · `medium`

This takes a function f to the function S N f that is defined by the formula N ∑ f (n) ˆ e i nx.

### T4. Formula / identity · PDF p.474-476 · `medium`

For each N, the operator F N is the average of the first N Dirichlet operators: that is, it is given by the formula F N = 1 N (S 0 + · · · + S N - 1).

### T5. Theorem · PDF p.474-476 · `high`

Now the Weierstrass approximation theorem says that every continuous periodic function f can be uniformly approximated by trigonometric polynomials: that is, for every ε > 0 there is a trigonometric polynomial such that ∥ f - g ∥ L ∞ ⩽ ε.

### T6. Formula / identity · PDF p.474-476 · `medium`

Branches of Mathematics The first step is to use some routine trigonometric manipulation to prove the identity π sin 2 (1 2 Ny) F N f(x) = f(x - y) d y.

### T7. Theory statement · PDF p.474-476 · `medium`

Since each term on the right-hand side is at most ε, this shows that ∥ F N f - f ∥ L ∞ is at most 3 ε.

### T8. Theory statement · PDF p.474-476 · `medium`

And since ε can be made arbitrarily small, this shows that F N f converges to f.

### T9. Theory statement · PDF p.474-476 · `medium`

A similar argument (using minkowski’s integral inequality [V.19] instead of the triangle inequality) shows that ∥ F N f ∥ L p ⩽ ∥ f ∥ L p for all 1 ⩽ p ⩽ ∞, f ∈ L p, and N ⩾ 1.

### T10. Theory statement · PDF p.474-476 · `medium`

A slightly more difficult result (relying on a basic result in harmonic analysis known as the Hardy-Littlewood maximal inequality) asserts that, for every 1 < p ⩽ ∞, there exists a constant C p such that one has the inequality ∥ sup N | F N f |∥ L p ⩽ C p ∥ f ∥ L p for all f ∈ L p; as a consequence, one can show that F N f converges to f almost ∈ L p and 1 < p ⩽ ∞.

### T11. Theory statement · PDF p.474-476 · `medium`

However, the quantitative estimate on S N fails at the endpoints p = 1 and p = ∞, and from this one can also show that the convergence result also fails at these endpoints (either by explicitly constructing a counterexample or by using general results such as the so-called uniform boundedness principle).

### T12. Theorem · PDF p.474-476 · `high`

It turns out to be a much harder question, and was a famous open problem, eventually answered by carleson’s theorem [V.5] and an extension of it by Hunt.

### T13. Theory statement · PDF p.474-476 · `medium`

This result implies that the Dirichlet sums of an L p function do indeed converge almost everywhere when 1 < p ⩽ ∞.

### T14. Theory statement · PDF p.474-476 · `medium`

In particular they use many decompositions of both the spatial variable and the frequency variable, keeping the Heisenberg uncertainty principle in mind.

### T15. Theory statement · PDF p.474-476 · `medium`

In fact there are a number of principles (notably the uniform boundedness principle and a result known as Stein’s maximal principle) which assert that in certain circumstances this is the only route, in the sense that a quantitative estimate must exist in order for the qualitative result to be true.


## Mathematical concept inventory

- **almost every- — almost every** · PDF p.475
- **where — where** · PDF p.475
- **maximal operator — maximal 算子** · PDF p.475
- **Fejér summation — Fejér summation** · PDF p.475
- **operators — 算子** · PDF p.475
- **Weierstrass approximation the- — 魏尔斯特拉斯近似** · PDF p.475
- **orem — orem** · PDF p.475
- **Hardy-Littlewood maxi- — Hardy-Littlewood maxi** · PDF p.475
- **mal inequality — mal inequality** · PDF p.475
- **local — 局部** · PDF p.476
- **global — 整体** · PDF p.476
- **spatial variable — spatial 变量** · PDF p.476
- **frequency variable — frequency 变量** · PDF p.476
- **uniform boundedness — uniform boundedness** · PDF p.476
- **principle — 原理** · PDF p.476
- **Stein’s maximal — Stein’s maximal** · PDF p.476
- **only — only** · PDF p.476
- **a trigonometric polynomial — trigonometric 多项式** · PDF p.474

## Expanded source cross-references

### R1. Inequalities (V.19)

- **Chinese title:** 不等式
- **Graph node:** `result-inequalities`
- **Occurrences:** 2
- **Evidence PDF pages:** 475
> then ∥ F N g - g ∥ L ∞ ⩽ ε, and then we use the triangle inequality [V.19] to say that ∥ F N f - f ∥ L ∞
> A similar argument (using minkowski’s integral inequality [V.19] instead of the triangle inequality) shows that ∥ F N f ∥ L p ⩽ ∥ f ∥ L p for all 1

### R2. Measures (III.55)

- **Chinese title:** 测度
- **Graph node:** `concept-measures`
- **Occurrences:** 1
- **Evidence PDF pages:** 475
> where, meaning that the set of x for which S N f(x) does not converge to x has measure [III.55] zero. If instead one assumes only that f is absolutely integrable, then

### R3. Carleson’s Theorem (V.5)

- **Chinese title:** 卡尔松定理
- **Graph node:** `result-carleson`
- **Occurrences:** 1
- **Evidence PDF pages:** 476
> famous open problem, eventually answered by carleson’s theorem [V.5] and an extension of it by Hunt. Carleson proved that one has an estimate of the form


## Verification boundary

Definition sentences, theory statements, and concept markers come from the PDF text layer; formulae are transcribed from math-font and geometric information. Every item retains a PDF page and confidence flag. Complex matrices, fractions, radicals, scripts, and multiline expressions should still be checked against the source PDF.

<!-- MATH-CONTENT:END -->
