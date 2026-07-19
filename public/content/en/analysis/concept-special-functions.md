---
id: concept-special-functions
lang: en
name: Special Functions
name_other: 特殊函数
name_cn: 特殊函数
name_en: Special Functions
kind: concept
kind_label: Mathematical concept
branch: analysis
branch_name: Analysis
summary: Special Functions is presented as a central concept associated with Analysis. The knowledge card records its mathematical
  role, motivating questions, representative structure, and links to neighboring topics.
summary_cn: 由微分方程、积分或级数定义并在多领域反复出现的函数族。
summary_en: Special Functions is presented as a central concept associated with Analysis. The knowledge card records its mathematical
  role, motivating questions, representative structure, and links to neighboring topics.
intuition: ''
objects:
- T. W. Körner
- logarithm
- A Course of Modern Analysis
- Handbook of
- Mathematical Functions
- Legendre polynomials
- Rodriguez’s formula
- Sturm-Liouville equation
- Legendre’s equation
- doubly periodic
- elliptic functions
- Gaussian
- normal
- Chebyshev polynomial
- error function
- P l the l th Legendre polynomial
key_ideas: []
questions:
- Does a limit exist?
- Can error be controlled?
- What does the spectrum of a function or operator reveal?
section: III.85
book_page: 290
book_page_end: 294
pdf_page: 313
pdf_page_end: 317
author: T. W. Körner
status: null
status_cn: null
status_en: null
level: 2
value: 3.2
color: '#fb7185'
keywords:
- 特殊函数
- Special Functions
- III.85
- 分析
- Analysis
- T. W. Körner
- logarithm
- A Course of Modern Analysis
- Handbook of
- Mathematical Functions
- Legendre polynomials
- Rodriguez’s formula
- Sturm-Liouville equation
- Legendre’s equation
- doubly periodic
- elliptic functions
- Gaussian
- normal
- Chebyshev polynomial
- error function
- P l the l th Legendre polynomial
source_synopsis_en: Special Functions is presented as a central concept associated with Analysis. The knowledge card records
  its mathematical role, motivating questions, representative structure, and links to neighboring topics.
outline: []
parent: null
parent_article: null
content_status: deep-source-theory-card
translation_quality: curated
source_kind: null
source_sha256: 049ef2d9d745e7ec3a33146a2da2e794abb5725b95a4b3b7084a7173f8f41111
source_character_count: null
content_path: en/analysis/concept-special-functions.md
relations:
- target: branch-analysis
  type: belongs_to
  label: belongs to
  note: Special Functions belongs to Analysis.
  directed: true
  weight: 0.55
  hidden: true
  layer: curated
- target: concept-exp-log
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Special Functions to The Exponential and Logarithmic Functions (III.25); 1 occurrence(s)
    are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 316
  count: 1
  evidence_en:
  - nomials, trigonometric functions, and exponential functions [III.25]). We have been able to look at only a few properties
- target: concept-gamma-function
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Special Functions to The Gamma Function (III.31); 1 occurrence(s) are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 313
  count: 1
  evidence_en:
  - At a more advanced level, integration by parts shows that the gamma function [III.31] (introduced by euler [VI.19])
- target: section-article-i-3-some-fundamental-mathematical-definitions-5-5-integration-9b3e904
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Special Functions to Integration (I.3 §5.5); 1 occurrence(s) are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 313
  count: 1
  evidence_en:
  - However, the fundamental theorem of calculus [I.3 §5.5] tells us that equation (1) does indeed have a solution, namely
- target: section-article-i-3-some-fundamental-mathematical-definitions-5-4-partial-differential-equations-ae45c9a
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Special Functions to Partial Differential Equations (I.3 §5.4); 1 occurrence(s)
    are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 314
  count: 1
  evidence_en:
  - potential ψ of Earth by looking at solutions of laplace’s equation [I.3 §5.4] Δ ψ = 0. Since Earth is an oblate spheroid
    that is nearly spherical, we use spher-
- target: field-stochastic-processes
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Special Functions to Stochastic Processes (IV.24); 1 occurrence(s) are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 316
  count: 1
  evidence_en:
  - ity and the study of diffusion processes (see [III.71 §5] and [IV.24]). The partial differential equation ∂ 2 φ
- target: section-concept-probability-distributions-5-the-normal-distribution-and-the-central-limit-th-f28336a
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Special Functions to The Normal Distribution and the Central Limit Theorem (III.71
    §5); 1 occurrence(s) are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 316
  count: 1
  evidence_en:
  - Gaussian or normal function and appears in probability and the study of diffusion processes (see [III.71 §5] and [IV.24]).
    The partial differential equation
- target: concept-trigonometric-functions
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Special Functions to Trigonometric Functions (III.92); 1 occurrence(s) are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 316
  count: 1
  evidence_en:
  - that parallels that of the trigonometric functions [III.92]. The function E(x) = ( 2 π) - 1 / 2 e - x 2 / 2 is called
    the
math_content_version: 0.5.0
source_catalog_id: concept-special-functions
definition_count: 5
theory_statement_count: 10
formula_count: 128
concept_marker_count: 17
expanded_reference_count: 7
formula_confidence:
  high: 88
  low: 29
  medium: 11
---

# Special Functions

> 中文：**特殊函数**

## Overview

Special Functions is presented as a central concept associated with Analysis. The knowledge card records its mathematical role, motivating questions, representative structure, and links to neighboring topics.

## Knowledge-map coordinates

- Type: **Mathematical concept**
- Branch: **Analysis**
- Source location: **III.85**
- Printed page: **290**
- PDF page: **313**
- Author: **T. W. Körner**

## Guiding questions

- Does a limit exist?
- Can error be controlled?
- What does the spectrum of a function or operator reveal?

## Direct connections

- **belongs to** → **Analysis**: Special Functions belongs to Analysis.
- **book cross-reference** → **Exponential and Logarithmic Functions**: The source explicitly points from Special Functions to Exponential and Logarithmic Functions (1 aggregated occurrence).
- **book cross-reference** → **Gamma Function**: The source explicitly points from Special Functions to Gamma Function (1 aggregated occurrence).
- **book cross-reference** → **Integration**: The source explicitly points from Special Functions to Integration (1 aggregated occurrence).
- **book cross-reference** → **Partial Differential Equations**: The source explicitly points from Special Functions to Partial Differential Equations (1 aggregated occurrence).
- **book cross-reference** → **Stochastic Processes**: The source explicitly points from Special Functions to Stochastic Processes (1 aggregated occurrence).
- **book cross-reference** → **The Normal Distribution and the Central Limit Theorem**: The source explicitly points from Special Functions to The Normal Distribution and the Central Limit Theorem (1 aggregated occurrence).
- **book cross-reference** → **Trigonometric Functions**: The source explicitly points from Special Functions to Trigonometric Functions (1 aggregated occurrence).

## Provenance and scope

This is an original structural synopsis based on the source hierarchy, page coordinates, and explicit cross-references. It is not a reproduction or paragraph-by-paragraph translation of the book.

<!-- MATH-CONTENT:START -->

# Special Functions: complete mathematical theory card

> 中文: **特殊函数**

## Source and coverage

- **Source location:** III.85
- **Branch:** analysis
- **Definition statements:** 5
- **Theory statements:** 10
- **Formulae:** 128
- **Concept markers:** 17
- **Explicit references:** 7

## Rigorous definitions and definitional statements

### D1. P l the l th Legendre polynomial

- **Chinese term:** P L L th Legendre 多项式
- **Evidence:** PDF p.313-317; confidence `medium`

We call P l the l th Legendre polynomial.

### D2. Legendre’s equation

- **Chinese term:** Legendre’s 方程
- **Evidence:** PDF p.313-317; confidence `medium`

The reader is invited to verify that, if we define Q n inductively by setting Q 0 (x) = 1 and Q 1 (x) = x, and using the “three-term recurrence relation” (n + 1)Q n + 1 (x) - (2 n + 1)xQ n (x) + nQ n - 1 (x) = 0, then Q n (1) = 1 and Q n is a polynomial that satisfies Legendre’s equation (5) (with l = n), from which it follows that Q n is the Legendre polynomial of degree n.

### D3. tion

- **Chinese term:** tion
- **Evidence:** PDF p.313-317; confidence `medium`

Then, if we write Q(x) = (x - α 1)(x - α 2) · · · (x - α m), we know that P(x)Q(x) does not change sign on [- 1, 1] and so P n (x)Q(x) d x ≠ 0. - 1 By equation (8) this means that the degree m of Q is at least n and so (since a polynomial of degree n can have at most n zeros) P n must have exactly n distinct zeros and they must all lie in the interval [- 1, 1]. gauss [VI.26] made use of these facts to obtain a powerful method of numerical integration.

### D4. elliptic functions

- **Chinese term:** 椭圆函数
- **Evidence:** PDF p.313-317; confidence `medium`

Functions like F are called elliptic functions and have a theory that parallels that of the trigonometric functions [III.92].

### D5. Gaussian

- **Chinese term:** Gaussian
- **Evidence:** PDF p.313-317; confidence `high`

The function E(x) = (2 π) - 1 / 2 e - x 2 / 2 is called the Gaussian or normal function and appears in probability and the study of diffusion processes (see [III.71 §5] and [IV.24]).


## Formulae and mathematical expressions

Formulae are transcribed from the PDF math fonts, script positions, and layout into Markdown LaTeX. Each item retains its Unicode source transcription, page, and confidence; `low` and `medium` items should be checked against the source page. Formula candidates that are incomplete or contain mixed prose are retained as plain-text source fragments instead of being sent to the math renderer.

### F1. equation-or-identity · PDF p.313 · `high`

$$
f^{\\text{prime}}(x) = 1/x
$$

- **Source transcription:** `f′(x) = 1/x`
- **Context:** III. Mathematical Concepts solve the differential equation (1) for all x > 0, subject to the condition f(1) = 0.
- **Transcription note:** clean mathematical typography

### F2. equation-or-identity · PDF p.313 · `high`

$$
f(1) = 0.
$$

- **Source transcription:** `f(1) = 0.`
- **Context:** for all x > 0, subject to the condition f(1) = 0.
- **Transcription note:** clean mathematical typography

### F3. equation-or-identity · PDF p.313 · `high`

$$
f(x) = P(x)/Q(x), \text{where} P \text{and} Q
$$

- **Source transcription:** `f(x) = P(x)/Q(x), where P and Q`
- **Context:** (1) for all x > 0, subject to the condition f(1) = 0. polynomials with no common factors, then we find that x(Q(x)P′(x) -P(x)Q′(x)) = Q(x)2.
- **Transcription note:** clean mathematical typography

### F4. equation-or-identity · PDF p.313 · `high`

$$
x(Q(x)P^{\\text{prime}}(x) -P(x)Q^{\\text{prime}}(x)) = Q(x)^{2}.
$$

- **Source transcription:** `x(Q(x)P′(x) -P(x)Q′(x)) = Q(x)2.`
- **Context:** If we try f(x) = P(x)/Q(x), where P and Q are polynomials with no common factors, then we find that By comparing coefficients we can show that Q(0) = P(0) = 0, which shows that, contrary to our assump-
- **Transcription note:** clean mathematical typography

### F5. equation-or-identity · PDF p.313 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
Q(0) =
```

- **Source transcription:** `Q(0) =`
- **Context:** By comparing coefficients we can show that Q(0) =
- **Transcription note:** expression appears truncated

### F6. equation-or-identity · PDF p.313 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
P(0) =
```

- **Source transcription:** `P(0) =`
- **Context:** P(0) = 0, which shows that, contrary to our assump-
- **Transcription note:** expression appears truncated

### F7. equation-or-identity · PDF p.313 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
F(x) =
```

- **Source transcription:** `F(x) =`
- **Context:** x tdt. Further study shows that the function F has many useful properties. For example, using the substitution
- **Transcription note:** expression appears truncated

### F8. equation-or-identity · PDF p.313 · `high`

$$
u = t/a
$$

- **Source transcription:** `u = t/a`
- **Context:** Further study shows that the function F has many useful properties. For example, using the substitution ab a
- **Transcription note:** clean mathematical typography

### F9. mathematical-expression · PDF p.313 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
tdt +
```

- **Source transcription:** `tdt +`
- **Context:** ab a tdt F(ab) =
- **Transcription note:** expression appears truncated

### F10. equation-or-identity · PDF p.313 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
F(ab) =
```

- **Source transcription:** `F(ab) =`
- **Context:** tdt + tdt a
- **Transcription note:** expression appears truncated

### F11. equation-or-identity · PDF p.313 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
= F(a)t +dt F(b), +
```

- **Source transcription:** `= F(a)t +dt F(b), +`
- **Context:** a b and, using the formula for differentiating an inverse function, we find that F-1is the solution of the differ-
- **Transcription note:** expression appears truncated

### F12. equation-or-identity · PDF p.313 · `high`

$$
g^{\\text{prime}}(x) = g(x).
$$

- **Source transcription:** `g′(x) = g(x).`
- **Context:** function, we find that F-1is the solution of the differential equation We therefore give the function a name (the logarithm) and add it to our list of standard functions.
- **Transcription note:** clean mathematical typography

### F13. definition · PDF p.313 · `high`

$$
Γ (x) = t^{x - 1} e^{- t} dt,
$$

- **Source transcription:** `Γ (x) =tx-1e-tdt,`
- **Context:** [VI.19]) ∞ defined for all x > 0, has the property that Γ (x) = (x -1)Γ (x -1)
- **Transcription note:** clean mathematical typography

### F14. definition · PDF p.313 · `high`

$$
Γ (x) = (x -1)Γ (x -1)
$$

- **Source transcription:** `Γ (x) = (x -1)Γ (x -1)`
- **Context:** Γ (x) = defined for all x > 0, has the property that for all x > 1, and therefore Γ (n) = (n -1)! for all integers n ⩾1 (since Γ (1) = 1). As one might expect
- **Transcription note:** clean mathematical typography

### F15. equation-or-identity · PDF p.313 · `high`

$$
Γ (n) = (n -1)
$$

- **Source transcription:** `Γ (n) = (n -1)`
- **Context:** for all x > 1, and therefore Γ (n) = (n -1)! for all
- **Transcription note:** clean mathematical typography

### F16. equation-or-identity · PDF p.313 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
Γ (1) =
```

- **Source transcription:** `Γ (1) =`
- **Context:** integers n ⩾1 (since Γ (1) = 1). As one might expect
- **Transcription note:** expression appears truncated

### F17. equation-or-identity · PDF p.314 · `high`

$$
\frac{\infty}{j}_{= 0} a_{j}x^{j},
$$

- **Source transcription:** `∞j=0ajxj,`
- **Context:** (1 -x2)y′′(x) -2xy′(x) + l(l + 1)y(x) = 0. (5) ∞ \sum
- **Transcription note:** clean mathematical typography

### F18. equation-or-identity · PDF p.314 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
P_{l}(1) =
```

- **Source transcription:** `Pl(1) =`
- **Context:** such that Pl(1) = 1. We call Pl the lth Legendre polyno-
- **Transcription note:** expression appears truncated

### F19. mathematical-expression · PDF p.314 · `high`

$$
P_{n}(\cos \theta )
$$

- **Source transcription:** `Pn(cos θ)`
- **Context:** ∞ \sum ψ(r, θ) = An
- **Transcription note:** clean mathematical typography

### F20. equation-or-identity · PDF p.314 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
\psi (r, \theta ) =
```

- **Source transcription:** `ψ(r, θ) =`
- **Context:** \sum Pn(cos θ) An.
- **Transcription note:** expression appears truncated

### F21. equation-or-identity · PDF p.314 · `high`

$$
r_{n = 0}^{n + 1}
$$

- **Source transcription:** `n=0rn+1`
- **Context:** An. (x2-1)v′ n(x) = 2nxv(x).
- **Transcription note:** clean mathematical typography

### F22. mathematical-expression · PDF p.314 · `high`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
\phi (r, \theta ) \to
```

- **Source transcription:** `φ(r, θ) →`
- **Context:** we also demand that φ(r, θ) →0 as r →∞. Notice that
- **Transcription note:** clean mathematical typography

### F23. definition · PDF p.314 · `high`

$$
Q_{0}(x) = 1
$$

- **Source transcription:** `Q0(x) = 1`
- **Context:** that, if we define Qn inductively by setting Q0(x) = 1
- **Transcription note:** clean mathematical typography

### F24. recurrence · PDF p.314 · `high`

$$
Q_{1}(x) = x
$$

- **Source transcription:** `Q1(x) = x`
- **Context:** and Q1(x) = x, and using the “three-term recurrence
- **Transcription note:** clean mathematical typography

### F25. equation-or-identity · PDF p.314 · `high`

$$
(n + 1)Q_{n + 1} (x) -(2n + 1)xQ_{n}(x) + nQ_{n - 1} (x) = 0,
$$

- **Source transcription:** `(n + 1)Qn+1(x) -(2n + 1)xQn(x) + nQn-1(x) = 0,`
- **Context:** is symmetric about its axis of rotation, we may suppose that ψ depends only on r and θ. Under these assumptions, Laplace’s equation takes the form then Qn(1) = 1 and Qn is a polynomial that satis-
- **Transcription note:** clean mathematical typography

### F26. equation-or-identity · PDF p.314 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
Q_{n}(1) =
```

- **Source transcription:** `Qn(1) =`
- **Context:** then Qn(1) = 1 and Qn is a polynomial that satis-
- **Transcription note:** expression appears truncated

### F27. mathematical-expression · PDF p.314 · `high`

$$
r^{2} \partial \psi
$$

- **Source transcription:** `r2 ∂ψ`
- **Context:** +∂ sin θ ∂ψ = 0. (2)
- **Transcription note:** clean mathematical typography

### F28. mathematical-expression · PDF p.314 · `medium`

$$
\theta \partial \psi
$$

- **Source transcription:** `θ ∂ψ`
- **Context:** sin θ ∂ +∂ r2 ∂ψ = 0.
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F29. equation-or-identity · PDF p.314 · `high`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
= 0.
```

- **Source transcription:** `= 0.`
- **Context:** sin θ ∂ψ r2 ∂ψ (2) fies Legendre’s equation (5) (with l = n), from which it
- **Transcription note:** clean mathematical typography

### F30. mathematical-expression · PDF p.314 · `medium`

$$
\partial r \partial r \partial \theta \partial \theta
$$

- **Source transcription:** `∂r∂r∂θ∂θ`
- **Context:** (2) fies Legendre’s equation (5) (with l = n), from which it follows that Qn is the Legendre polynomial of degree n. Following the standard technique of separation of vari-
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F31. equation-or-identity · PDF p.314 · `high`

$$
v_{n}(x) = (x^{2} -1)^{n}
$$

- **Source transcription:** `vn(x) = (x2-1)n`
- **Context:** follows that Qn is the Legendre polynomial of degree n. Following the standard technique of separation of variables, we look for solutions of the form ψ(r, θ) = R(r)Θ(θ). After a little calculation, equation (2) yields
- **Transcription note:** clean mathematical typography

### F32. equation-or-identity · PDF p.314 · `high`

$$
(x^{2} -1)v\frac{\\text{prime} }{n}(x) = 2nxv(x).
$$

- **Source transcription:** `(x2-1)vn′(x) = 2nxv(x).`
- **Context:** rn+1 n=0 satisfies Legenn
- **Transcription note:** clean mathematical typography

### F33. equation-or-identity · PDF p.314 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
r (r 2R^{′}(r)) = -
```

- **Source transcription:** `r (r 2R′(r)) = -`
- **Context:** d Differentiating both sides of this equation n + 1 times dθ (sin θΘ′(θ)). (3) R(r)
- **Transcription note:** expression appears truncated

### F34. mathematical-expression · PDF p.314 · `high`

$$
\theta (\sin \theta Θ^{\\text{prime}}(\theta )). (3)
$$

- **Source transcription:** `θ (sin θΘ′(θ)). (3)`
- **Context:** Differentiating both sides of this equation n + 1 times dr (r 2R′(r)) = - R(r) sin θΘ(θ)
- **Transcription note:** clean mathematical typography

### F35. mathematical-expression · PDF p.314 · `medium`

$$
R(r)
$$

- **Source transcription:** `R(r)`
- **Context:** dr (r 2R′(r)) = - dθ (sin θΘ′(θ)). (3) sin θΘ(θ) using Leibniz’s rule, we see that v(n)
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F36. mathematical-expression · PDF p.314 · `medium`

$$
\theta Θ(\theta )
$$

- **Source transcription:** `θΘ(θ)`
- **Context:** dθ (sin θΘ′(θ)). (3) R(r) using Leibniz’s rule, we see that v(n) Since one side of equation (3) depends on r alone
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F37. equation-or-identity · PDF p.314 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
v_{n}(x) =
```

- **Source transcription:** `vn(x) =`
- **Context:** dre’s equation (5) with l = n. Differentiating vn(x) =
- **Transcription note:** expression appears truncated

### F38. mathematical-expression · PDF p.314 · `high`

$$
(x -1)^{n}(x + 1)^{n} n
$$

- **Source transcription:** `(x -1)n(x + 1)nn`
- **Context:** (x -1)n(x + 1)nn times using Leibniz’s rule and
- **Transcription note:** clean mathematical typography

### F39. equation-or-identity · PDF p.314 · `high`

$$
r (r 2R^{\\text{prime}}(r)) = k
$$

- **Source transcription:** `r (r 2R′(r)) = k`
- **Context:** when x = 1, we see that vn d v(n) R(r)
- **Transcription note:** clean mathematical typography

### F40. mathematical-expression · PDF p.314 · `high`

$$
v^{(n)}
$$

- **Source transcription:** `v(n)`
- **Context:** d dr (r 2R′(r)) = k R(r) n
- **Transcription note:** clean mathematical typography

### F41. equation-or-identity · PDF p.314 · `high`

$$
(1) = 2^{n}n
$$

- **Source transcription:** `(1) = 2nn`
- **Context:** (1) = 2nn!. Putting all this information together,
- **Transcription note:** clean mathematical typography

### F42. equation-or-identity · PDF p.314 · `high`

$$
R(r) = r^{l} \text{\text{whenever}} l(l + 1) = k
$$

- **Source transcription:** `R(r) = rlwhenever l(l + 1) = k`
- **Context:** dr (r 2R′(r)) = k v(n) corresponding equation for Θ is then d
- **Transcription note:** clean mathematical typography

### F43. mathematical-expression · PDF p.314 · `high`

$$
x (x^{2} -1)^{n}.
$$

- **Source transcription:** `x (x2 -1)n.`
- **Context:** (1) = 2nn!. Putting all this information together, d 2nn!v(n) Pn(x) =
- **Transcription note:** clean mathematical typography

### F44. mathematical-expression · PDF p.314 · `high`

$$
2^{n}n!v^{(n)}
$$

- **Source transcription:** `2nn!v(n)`
- **Context:** d dx (x2 -1)n. Pn(x) = (x) =
- **Transcription note:** clean mathematical typography

### F45. equation-or-identity · PDF p.314 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
P_{n}(x) =
```

- **Source transcription:** `Pn(x) =`
- **Context:** dx (x2 -1)n. 2nn!v(n) (x) = n
- **Transcription note:** expression appears truncated

### F46. equation-or-identity · PDF p.314 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
(x) =
```

- **Source transcription:** `(x) =`
- **Context:** 2nn!v(n) Pn(x) = n 2nn!
- **Transcription note:** expression appears truncated

### F47. equation-or-identity · PDF p.314 · `high`

$$
\sin \theta Θ(\theta ) \theta (\sin \theta Θ^{\\text{prime}}(\theta )) = -l(l + 1).
$$

- **Source transcription:** `sin θΘ(θ)θ (sin θΘ′(θ)) = -l(l + 1).`
- **Context:** corresponding equation for Θ is then d tion. Setting l = n and y = Pn and rewriting slightly, We now make the substitution x = cos θ, y(x) = Θ(θ)
- **Transcription note:** clean mathematical typography

### F48. equation-or-identity · PDF p.314 · `high`

$$
y = P_{n}
$$

- **Source transcription:** `y = Pn`
- **Context:** tion. Setting l = n and y = Pn and rewriting slightly,
- **Transcription note:** clean mathematical typography

### F49. equation-or-identity · PDF p.314 · `high`

$$
\theta, y(x) = Θ(\theta )
$$

- **Source transcription:** `θ, y(x) = Θ(θ)`
- **Context:** We now make the substitution x = cos θ, y(x) = Θ(θ)
- **Transcription note:** clean mathematical typography

### F50. mathematical-expression · PDF p.314 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
x ((1 -x^{2})P ′
```

- **Source transcription:** `x ((1 -x2)P ′`
- **Context:** 2nn! d n(x)) + n(n + 1)Pn(x) = 0. (6)
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F51. equation-or-identity · PDF p.314 · `high`

$$
(1 -x^{2})y^{\\text{prime} \\text{prime} } (x) -2xy^{\\text{prime}}(x) + l(l + 1)y(x) = 0.
$$

- **Source transcription:** `(1 -x2)y′′(x) -2xy′(x) + l(l + 1)y(x) = 0.`
- **Context:** we obtain the equation to convert (4) to Legendre’s equation (5) ∞
- **Transcription note:** clean mathematical typography

### F52. equation-or-identity · PDF p.314 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
(x))_{n} + n(n + 1)P_{n}(x) = 0.
```

- **Source transcription:** `n(x)) + n(n + 1)Pn(x) = 0.`
- **Context:** d dx ((1 -x2)P ′ (6)
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F53. mathematical-expression · PDF p.315 · `high`

$$
e_{j}(x)
$$

- **Source transcription:** `ej(x)`
- **Context:** then ej(x) is a polynomial of degree n that takes the
- **Transcription note:** clean mathematical typography

### F54. equation-or-identity · PDF p.315 · `high`

$$
x = x_{j}
$$

- **Source transcription:** `x = xj`
- **Context:** value 1 when x = xj and 0 when x = xk with k ≠j.
- **Transcription note:** clean mathematical typography

### F55. equation-or-identity · PDF p.315 · `high`

$$
x = x_{k}
$$

- **Source transcription:** `x = xk`
- **Context:** value 1 when x = xj and 0 when x = xk with k ≠j.
- **Transcription note:** clean mathematical typography

### F56. mathematical-expression · PDF p.315 · `medium`

$$
k \ne j.
$$

- **Source transcription:** `k ≠j.`
- **Context:** value 1 when x = xj and 0 when x = xk with k ≠j.
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F57. mathematical-expression · PDF p.315 · `high`

$$
P_{n}(x)P_{m} (x) dx
$$

- **Source transcription:** `Pn(x)Pm(x) dx`
- **Context:** If m and n are positive integers, then, using (6) and integrating by parts, we obtain -n(n + 1) -1
- **Transcription note:** clean mathematical typography

### F58. mathematical-expression · PDF p.315 · `high`

$$
-n(n + 1)
$$

- **Source transcription:** `-n(n + 1)`
- **Context:** integrating by parts, we obtain Pn(x)Pm(x) dx -1 d
- **Transcription note:** clean mathematical typography

### F59. equation-or-identity · PDF p.315 · `high`

$$
Q(x) = R(x_{1})e_{1}(x) + R(x+ R(x_{2})e_{2}(x)_{n + 1} + \cdot \cdot \cdot )e_{n + 1} (x) -R(x)
$$

- **Source transcription:** `Q(x) = R(x1)e1(x) + R(x+ R(x2)e2(x)n+1 + · · ·)en+1(x) -R(x)`
- **Context:** Thus, if R is any polynomial of degree at most n, the polynomial Q given by has degree at most n, and R -Q vanishes at the n + 1 points xj. It follows that R = Q, so
- **Transcription note:** clean mathematical typography

### F60. mathematical-expression · PDF p.315 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
(x))_{n}P_{m} (x) dx
```

- **Source transcription:** `n(x))Pm(x) dx`
- **Context:** d dx ((1 -x2)P ′ = -1
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F61. equation-or-identity · PDF p.315 · `high`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
= [(1 -x^{2})P\frac{′}{n}(x)P_{m} (x)]^{1}
```

- **Source transcription:** `= [(1 -x2)Pn′(x)Pm(x)]1`
- **Context:** = -1 (1 -x2)P′
- **Transcription note:** clean mathematical typography

### F62. mathematical-expression · PDF p.315 · `high`

$$
(1 -x^{2})P\frac{\\text{prime} }{n}(x)P\frac{\\text{prime} }{m}(x) dx
$$

- **Source transcription:** `(1 -x2)Pn′(x)P ′m(x) dx`
- **Context:** = [(1 -x2)P′ -1 +
- **Transcription note:** clean mathematical typography

### F63. equation-or-identity · PDF p.315 · `high`

$$
R(x) = R(x_{1})e_{1}(x) + R(x_{2})e_{2}(x)+ R(x + \cdot \cdot \cdot _{n + 1})e_{n + 1} (x).
$$

- **Source transcription:** `R(x) = R(x1)e1(x) + R(x2)e2(x)+ R(x + · · ·n+1)en+1(x).`
- **Context:** has degree at most n, and R -Q vanishes at the n + 1 points xj. It follows that R = Q, so If we write aj = -1ej(x) dx, then
- **Transcription note:** clean mathematical typography

### F64. mathematical-expression · PDF p.315 · `high`

$$
(1 -x^{2})P\frac{\\text{prime} }{n}(x)P\frac{\\text{prime} }{m}(x) dx.
$$

- **Source transcription:** `(1 -x2)Pn′(x)Pm ′(x) dx.`
- **Context:** + -1 =
- **Transcription note:** clean mathematical typography

### F65. equation-or-identity · PDF p.315 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
a_{j} =
```

- **Source transcription:** `aj =`
- **Context:** R(x) = R(x1)e1(x) + R(x2)e2(x) + · · · + R(xn+1)en+1(x). -1ej(x) dx, then R(x) dx = a1R(x1)+a2R(x2)+· · ·+an+1R(xn+1).
- **Transcription note:** expression appears truncated

### F66. mathematical-expression · PDF p.315 · `high`

$$
e_{- 1 j}(x) dx
$$

- **Source transcription:** `-1ej(x) dx`
- **Context:** + R(xn+1)en+1(x). If we write aj = R(x) dx = a1R(x1)+a2R(x2)+· · ·+an+1R(xn+1). -1
- **Transcription note:** clean mathematical typography

### F67. mathematical-expression · PDF p.315 · `high`

$$
n(n + 1) P_{n}(x)P_{m} (x) dx
$$

- **Source transcription:** `n(n + 1)Pn(x)Pm(x) dx`
- **Context:** -1 Thus, by symmetry, = m(m + 1)
- **Transcription note:** clean mathematical typography

### F68. equation-or-identity · PDF p.315 · `high`

$$
R(x) dx = a_{1}R(x_{1})+a_{2}R(x_{2})+\cdot \cdot \cdot +a_{n + 1} R(x_{n + 1} ).
$$

- **Source transcription:** `R(x) dx = a1R(x1)+a2R(x2)+· · ·+an+1R(xn+1).`
- **Context:** If we write aj = -1ej(x) dx, then -1 It is natural to hope that the approximation
- **Transcription note:** clean mathematical typography

### F69. mathematical-expression · PDF p.315 · `high`

$$
P_{n}(x)P_{m} (x) dx,
$$

- **Source transcription:** `Pn(x)Pm(x) dx,`
- **Context:** -1 = m(m + 1) and, if m ≠n,
- **Transcription note:** clean mathematical typography

### F70. equation-or-identity · PDF p.315 · `high`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
= m(m + 1)
```

- **Source transcription:** `= m(m + 1)`
- **Context:** n(n + 1) -1 Pn(x)Pm(x) dx,
- **Transcription note:** clean mathematical typography

### F71. mathematical-expression · PDF p.315 · `medium`

$$
m \ne n,
$$

- **Source transcription:** `m ≠n,`
- **Context:** Pn(x)Pm(x) dx, -1 Pn(x)Pm(x) dx = 0.
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F72. mathematical-expression · PDF p.315 · `high`

$$
f(x) dx \approx a_{1}f(x_{1})+a_{2}f(x_{2})+\cdot \cdot \cdot +a_{n + 1} f (x_{n + 1} ),
$$

- **Source transcription:** `f(x) dx ≈a1f(x1)+a2f(x2)+· · ·+an+1f (xn+1),`
- **Context:** -1 It is natural to hope that the approximation (9)
- **Transcription note:** clean mathematical typography

### F73. equation-or-identity · PDF p.315 · `high`

$$
P_{n}(x)P_{m} (x) dx = 0.
$$

- **Source transcription:** `Pn(x)Pm(x) dx = 0.`
- **Context:** -1 and, if m ≠n, The “orthogonality relation” given by (7) has impor-
- **Transcription note:** clean mathematical typography

### F74. equation-or-identity · PDF p.315 · `high`

$$
Q(x) =_{r = 0}^{n - 1} a_{r} P_{r} (x)
$$

- **Source transcription:** `Q(x) =nr=-01ar Pr (x)`
- **Context:** exactly r, we know that any polynomial Q of degree n -1 or less can be written and so n-1
- **Transcription note:** clean mathematical typography

### F75. mathematical-expression · PDF p.315 · `high`

$$
(n + 1)
$$

- **Source transcription:** `(n + 1)`
- **Context:** (n + 1)st Legendre polynomial. Suppose that P is a
- **Transcription note:** clean mathematical typography

### F76. equation-or-identity · PDF p.315 · `high`

$$
P(x) = Q(x)P_{n + 1} (x) + R(x),
$$

- **Source transcription:** `P(x) = Q(x)Pn+1(x) + R(x),`
- **Context:** (n + 1)st Legendre polynomial. Suppose that P is a polynomial of degree at most 2n + 1. Then we can write where Q and R are polynomials of degree at most n and Pn+1 is the (n + 1)st Legendre polynomial. Now Pn+1 is
- **Transcription note:** clean mathematical typography

### F77. mathematical-expression · PDF p.315 · `medium`

$$
n-1
$$

- **Source transcription:** `n-1`
- **Context:** r=0 and so \sum Pn(x)Q(x) dx =
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F78. equation-or-identity · PDF p.315 · `high`

$$
P_{r = 0 n}(x)P_{r} (x) dx = 0.
$$

- **Source transcription:** `r=0Pn(x)Pr (x) dx = 0.`
- **Context:** Pn(x)Q(x) dx = ar Thus, Pn is orthogonal to all polynomials of lower degree.
- **Transcription note:** clean mathematical typography

### F79. equation-or-identity · PDF p.315 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
P_{n}(x)Q(x) dx =
```

- **Source transcription:** `Pn(x)Q(x) dx =`
- **Context:** n-1 \sum ar Pn(x)Pr (x) dx = 0.
- **Transcription note:** expression appears truncated

### F80. mathematical-expression · PDF p.315 · `high`

$$
P_{n + 1}
$$

- **Source transcription:** `Pn+1`
- **Context:** Pn+1 is the (n + 1)st Legendre polynomial. Now Pn+1 is
- **Transcription note:** clean mathematical typography

### F81. definition · PDF p.315 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
Q), P_{n + 1} (x_{j}) =
```

- **Source transcription:** `Q), Pn+1(xj) =`
- **Context:** particular, to Q), Pn+1(xj) = 0 by the definition of xj,
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F82. mathematical-expression · PDF p.315 · `high`

$$
P_{n}(x)
$$

- **Source transcription:** `Pn(x)`
- **Context:** Suppose that the points where Pn(x) changes sign in
- **Transcription note:** clean mathematical typography

### F83. mathematical-expression · PDF p.315 · `medium`

$$
R(x) dx
$$

- **Source transcription:** `R(x) dx`
- **Context:** P(x) dx = Pn+1(x)Q(x) dx + -1
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F84. definition · PDF p.315 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
P(x) dx =
```

- **Source transcription:** `P(x) dx =`
- **Context:** particular, to Q), Pn+1(xj) = 0 by the definition of xj, and the approximation (9) is an equality for R. Thus, Pn+1(x)Q(x) dx + R(x) dx
- **Transcription note:** expression appears truncated

### F85. mathematical-expression · PDF p.315 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
P_{n + 1} (x)Q(x) dx +
```

- **Source transcription:** `Pn+1(x)Q(x) dx +`
- **Context:** and the approximation (9) is an equality for R. Thus, P(x) dx = R(x) dx -1
- **Transcription note:** expression appears truncated

### F86. mathematical-expression · PDF p.315 · `medium`

$$
[-1, 1]
$$

- **Source transcription:** `[-1, 1]`
- **Context:** the interval [-1, 1] are α1,..., αm. Then, if we write
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F87. equation-or-identity · PDF p.315 · `high`

$$
Q(x) = (x -\alpha _{1})(x -\alpha _{2}) \cdot \cdot \cdot (x -\alpha _{m} ),
$$

- **Source transcription:** `Q(x) = (x -α1)(x -α2) · · · (x -αm),`
- **Context:** Suppose that the points where Pn(x) changes sign in the interval [-1, 1] are α1,..., αm. Then, if we write we know that P(x)Q(x) does not change sign on [-1, 1] and so
- **Transcription note:** clean mathematical typography

### F88. equation-or-identity · PDF p.315 · `high`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
= 0^{n}\frac{j}{n}_{j}\frac{=}{+}_{=}^{+} +\frac{1}{1}_{1}^{1}aa_{j j}^{n j = + 1}(PP(x^{1}a_{n +}^{j}R(x_{j 1}).(x_{j}^{j}))Q(x_{j}) + R(x_{j}))
```

- **Source transcription:** `= 0nnjj==++ +1111aanj=+jj1(PP(x1anj+R(xj1).(xjj))Q(xj) + R(xj))`
- **Context:** -1 We have shown that the “quadrature formula” (9) is actually exact for all polynomials of degree at most
- **Transcription note:** clean mathematical typography

### F89. mathematical-expression · PDF p.315 · `high`

$$
P_{n}(x)Q(x) dx \ne 0.
$$

- **Source transcription:** `Pn(x)Q(x) dx ≠0.`
- **Context:** we know that P(x)Q(x) does not change sign on [-1, 1] and so -1 By equation (8) this means that the degree m of Q is at
- **Transcription note:** clean mathematical typography

### F90. mathematical-expression · PDF p.315 · `medium`

$$
[-1, 1].
$$

- **Source transcription:** `[-1, 1].`
- **Context:** and they must all lie in the interval [-1, 1].
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F91. mathematical-expression · PDF p.315 · `high`

$$
x_{1}, x_{2},..., x_{n + 1}
$$

- **Source transcription:** `x1, x2,..., xn+1`
- **Context:** x1, x2,..., xn+1 are distinct points on [-1, 1]. If we set
- **Transcription note:** clean mathematical typography

### F92. equation-or-identity · PDF p.315 · `high`

$$
e_{j}(x) =_{i \ne j} xx_{j} - -xx_{i}^{i}
$$

- **Source transcription:** `ej(x) =i≠jxxj - -xxii`
- **Context:** x1, x2,..., xn+1 are distinct points on [-1, 1]. If we set III. Mathematical Concepts then ej(x) is a polynomial of degree n that takes the
- **Transcription note:** clean mathematical typography

### F93. equation-or-identity · PDF p.316 · `high`

$$
(z_{n =-\infty m =-\infty} -n -mi)^{3}.
$$

- **Source transcription:** `n=-∞m=-∞(z -n -mi)3.`
- **Context:** \sum F(z) = F(z + 1) = F(z), F(z + i) = F(z)
- **Transcription note:** clean mathematical typography

### F94. equation-or-identity · PDF p.316 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
F(z) =
```

- **Source transcription:** `F(z) =`
- **Context:** \sum (z -n -mi)3. n=-∞
- **Transcription note:** expression appears truncated

### F95. equation-or-identity · PDF p.316 · `high`

$$
n\theta + i \sin n\theta = (\cos \theta + i \sin \theta )^{n}.
$$

- **Source transcription:** `nθ + i sin nθ = (cos θ + i sin θ)n.`
- **Context:** Consider de Moivre’s formula Observe that, while the real function cosec2x satisfies cosec2(x + π) = cosec2(x) and is periodic with period Using the binomial expansion, we see that
- **Transcription note:** clean mathematical typography

### F96. equation-or-identity · PDF p.316 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
(x^{2} + \pi ) =
```

- **Source transcription:** `2(x + π) =`
- **Context:** cosec2(x + π) = cosec2(x) and is periodic with period
- **Transcription note:** expression appears truncated

### F97. mathematical-expression · PDF p.316 · `high`

$$
\cos^{r n - r} \theta \sin^{r} \theta,
$$

- **Source transcription:** `rcosn-rθ sinrθ,`
- **Context:** \sum n cos nθ + i sin nθ = r
- **Transcription note:** clean mathematical typography

### F98. equation-or-identity · PDF p.316 · `high`

$$
F(z + i) = F(z)
$$

- **Source transcription:** `F(z + i) = F(z)`
- **Context:** m=-∞ F(z + 1) = F(z), ∂2φ ∂x2 (x, t) = K ∂φ
- **Transcription note:** clean mathematical typography

### F99. equation-or-identity · PDF p.316 · `high`

$$
F(z + 1) = F(z),
$$

- **Source transcription:** `F(z + 1) = F(z),`
- **Context:** n=-∞ m=-∞ F(z + i) = F(z) ∂2φ
- **Transcription note:** clean mathematical typography

### F100. equation-or-identity · PDF p.316 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
n\theta + i \sin n\theta =
```

- **Source transcription:** `nθ + i sin nθ =`
- **Context:** n ircosn-rθ sinrθ, r r=0
- **Transcription note:** expression appears truncated

### F101. equation-or-identity · PDF p.316 · `high`

$$
r=0
$$

- **Source transcription:** `r=0`
- **Context:** cos nθ + i sin nθ = r and is doubly periodic with periods 1 and i. Functions and, taking real parts,
- **Transcription note:** clean mathematical typography

### F102. mathematical-expression · PDF p.316 · `high`

$$
(^{⌊ n/ 2 ⌋}-1)^{r} \cos^{n - 2 r} \theta \sin^{2 r} \theta.
$$

- **Source transcription:** `⌊n/2⌋(-1)rcosn-2rθ sin2rθ.`
- **Context:** cos nθ = 2r
- **Transcription note:** clean mathematical typography

### F103. definition · PDF p.316 · `high`

$$
n\theta =_{r = 0}
$$

- **Source transcription:** `nθ =r=0`
- **Context:** that parallels that of the trigonometric functions (-1)rcosn-2rθ sin2rθ. The function E(x) = (2π)-1/2e-x2/2is called the Since sin2θ = 1 -cos2θ, we have
- **Transcription note:** clean mathematical typography

### F104. definition · PDF p.316 · `high`

$$
-x^{2}/2
$$

- **Source transcription:** `-x2/2`
- **Context:** The function E(x) = (2π)-1/2e-x2/2is called the
- **Transcription note:** clean mathematical typography

### F105. definition · PDF p.316 · `high`

$$
E(x) = (2\pi )^{- 1 / 2}
$$

- **Source transcription:** `E(x) = (2π)-1/2`
- **Context:** The function E(x) = (2π)-1/2e-x2/2is called the
- **Transcription note:** clean mathematical typography

### F106. equation-or-identity · PDF p.316 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
\theta ^{2} = 1 -
```

- **Source transcription:** `2θ = 1 -`
- **Context:** Since sin2θ = 1 -cos2θ, we have
- **Transcription note:** expression appears truncated

### F107. mathematical-expression · PDF p.316 · `high`

$$
(^{⌊ n/ 2 ⌋}-1)^{r} \cos^{n - 2 r} \theta (1 -\cos^{2}\theta )^{r}
$$

- **Source transcription:** `⌊n/2⌋(-1)rcosn-2rθ(1 -cos2θ)r`
- **Context:** cos nθ = 2r
- **Transcription note:** clean mathematical typography

### F108. equation-or-identity · PDF p.316 · `high`

$$
n\theta == T^{r}\frac{=}{n}(^{0}\cos \theta ),
$$

- **Source transcription:** `nθ == Trn=(0cos θ),`
- **Context:** ity and the study of diffusion processes (see [III.71 §5] (-1)rcosn-2rθ(1 -cos2θ)r where Tn is a polynomial of degree n called the nth Chebyshev polynomial. The Chebyshev polynomials
- **Transcription note:** clean mathematical typography

### F109. equation-or-identity · PDF p.316 · `high`

$$
\partial \partial x^{2}\phi _{2} (x, t) = K \partial \phi
$$

- **Source transcription:** `∂∂x2φ2 (x, t) = K ∂φ`
- **Context:** F(z + 1) = F(z), F(z + i) = F(z) ∂t (x, t) x
- **Transcription note:** clean mathematical typography

### F110. mathematical-expression · PDF p.316 · `medium`

$$
\partial t (x, t)
$$

- **Source transcription:** `∂t (x, t)`
- **Context:** ∂2φ ∂x2 (x, t) = K ∂φ x exp(-t2) dt.
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F111. equation-or-identity · PDF p.316 · `high`

$$
\phi (x, t) = \psi (x, t) = (Kt)^{- 1 / 2} E(x(Kt)^{- 1 / 2} )
$$

- **Source transcription:** `φ(x, t) = ψ(x, t) = (Kt)-1/2E(x(Kt)-1/2)`
- **Context:** play an important role in numerical analysis. a reasonable model for diffusion. It is easy to check that The next collection of functions requires us to calculate with infinite sums. Readers may treat our calcula-
- **Transcription note:** clean mathematical typography

### F112. definition · PDF p.316 · `high`

$$
h(x) =_{n =-\infty} (x -n\pi )^{2}
$$

- **Source transcription:** `h(x) =n=-∞(x -nπ)2`
- **Context:** \sum when t = 0. By considering the behavior of ψ(x, t) as “the effect at x of a disturbance at the origin becomes is well-defined for each real x that is not a multiple of
- **Transcription note:** clean mathematical typography

### F113. mathematical-expression · PDF p.316 · `high`

$$
x^{1 / 2}
$$

- **Source transcription:** `x1/2`
- **Context:** noticeable only after a time of the order x1/2.” Living
- **Transcription note:** clean mathematical typography

### F114. definition · PDF p.316 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
h(x + \pi ) = h(x) and h(^{1}
```

- **Source transcription:** `h(x + π) = h(x) and h(1`
- **Context:** is well-defined for each real x that is not a multiple of noticeable only after a time of the order x1/2.” Living 2π -x) = h(1
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F115. equation-or-identity · PDF p.316 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
\pi _{2} -x) =
```

- **Source transcription:** `2π -x) =`
- **Context:** noticeable only after a time of the order x1/2.” Living π. Note also that h(x + π) = h(x) and h(1 h(1 cells depend on diffusion processes and the result just
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F116. equation-or-identity · PDF p.316 · `high`

$$
h(\frac{1}{2}\pi + x). Set f (x) = h(x) -cosec^{2}(\pi x)
$$

- **Source transcription:** `h(12π + x). Set f (x) = h(x) -cosec2(πx)`
- **Context:** π. Note also that h(x + π) = h(x) and h(1 2π -x) = given suggests (correctly) that such processes are very that there are constants K1 and K2 such that
- **Transcription note:** clean mathematical typography

### F117. inequality · PDF p.316 · `high`

$$
(x_{n = 1} -n\pi )^{2} < K^{1}
$$

- **Source transcription:** `n=1(x -nπ)2 < K1`
- **Context:** ∞ \sum be multi-celled. and
- **Transcription note:** clean mathematical typography

### F118. inequality · PDF p.316 · `high`

$$
0 < cosec^{2}x - 1
$$

- **Source transcription:** `0 < cosec2x -1`
- **Context:** and Statisticians constantly use the related error function x2 < K2 for all 0 < x ⩽
- **Transcription note:** clean mathematical typography

### F119. inequality · PDF p.316 · `high`

$$
x_{2} < K^{2}
$$

- **Source transcription:** `x2 < K2`
- **Context:** Statisticians constantly use the related error function 0 < cosec2x -1 for all 0 < x ⩽ 2π, we deduce that there is a con-
- **Transcription note:** clean mathematical typography

### F120. mathematical-expression · PDF p.316 · `high`

$$
(-t^{2}) dt.
$$

- **Source transcription:** `(-t2) dt.`
- **Context:** ∂t (x, t) x erf(x) = π1/2
- **Transcription note:** clean mathematical typography

### F121. equation-or-identity · PDF p.316 · `high`

$$
(x) =\pi _{1 / 2}
$$

- **Source transcription:** `(x) =π1/2`
- **Context:** x exp(-t2) dt.
- **Transcription note:** clean mathematical typography

### F122. inequality · PDF p.316 · `high`

$$
< x \le
$$

- **Source transcription:** `< x ⩽`
- **Context:** 0 < cosec2x -1 x2 < K2 2π, we deduce that there is a con- There is a famous theorem of liouville [VI.39] that
- **Transcription note:** clean mathematical typography

### F123. inequality · PDF p.316 · `high`

$$
|f(x)| < K
$$

- **Source transcription:** `|f(x)| < K`
- **Context:** stant K such that |f(x)| < K for all 0 < x < π. Simple
- **Transcription note:** clean mathematical typography

### F124. inequality · PDF p.316 · `high`

$$
< x < \pi
$$

- **Source transcription:** `< x < π`
- **Context:** stant K such that |f(x)| < K for all 0 < x < π. Simple
- **Transcription note:** clean mathematical typography

### F125. equation-or-identity · PDF p.316 · `high`

$$
f (x) =\frac{1}{4}(f(\frac{1}{2}x) + f(\frac{1}{2}(x + \pi ))).
$$

- **Source transcription:** `f (x) =14(f(12x) + f(12(x + π))).`
- **Context:** calculations show that tion of elementary functions (such as quotients of poly- (10) nomials, trigonometric functions, and exponential
- **Transcription note:** clean mathematical typography

### F126. inequality · PDF p.316 · `high`

$$
|f(x)| <
$$

- **Source transcription:** `|f(x)| <`
- **Context:** A single application of (10) shows that |f(x)| <
- **Transcription note:** clean mathematical typography

### F127. equation-or-identity · PDF p.316 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
f (x) = 0. Thuscosec_{2}x =
```

- **Source transcription:** `f (x) = 0. Thuscosec2x =`
- **Context:** for all 0 < x < π, and repeated applications show that We have been able to look at only a few properties small sample shows how much interesting mathemat- (x -nπ)2
- **Transcription note:** expression appears truncated

### F128. equation-or-identity · PDF p.316 · `high`

$$
(x_{n =-\infty} -n\pi )^{2}
$$

- **Source transcription:** `n=-∞(x -nπ)2`
- **Context:** cosec2x = small sample shows how much interesting mathematfor all real noninteger x. particular functions rather than functions in general.
- **Transcription note:** clean mathematical typography


## Theorems, propositions, and theory statements

### T1. Theory statement · PDF p.313-317 · `medium`

By comparing coefficients we can show that Q(0) = P(0) = 0, which shows that, contrary to our assumptions, both P(x) and Q(x) are divisible by x.

### T2. Theorem · PDF p.313-317 · `high`

However, the fundamental theorem of calculus [I.3 §5.5] tells us that equation (1) does indeed have a solution, namely x t d t.

### T3. Theory statement · PDF p.313-317 · `medium`

F(x) = Further study shows that the function F has many useful properties.

### T4. Formula / identity · PDF p.313-317 · `medium`

For example, using the substitution u = t/a, we find that ab a t d t + t d t F(ab) = a a b t d t + u d u = = F(a) + F(b), and, using the formula for differentiating an inverse function, we find that F - 1 is the solution of the differential equation g ′ (x) = g(x).

### T5. Theory statement · PDF p.313-317 · `medium`

At a more advanced level, integration by parts shows that the gamma function [III.31] (introduced by euler [VI.19]) ∞ t x - 1 e - t d t, Γ (x) = defined for all x > 0, has the property that Γ (x) = (x - 1)Γ (x - 1) for all x > 1, and therefore Γ (n) = (n - 1)! for all integers n ⩾ 1 (since Γ (1) = 1).

### T6. Formula / identity · PDF p.313-317 · `medium`

Putting all this information together, n we obtain Rodriguez’s formula d d x (x 2 - 1) n.

### T7. Formula / identity · PDF p.313-317 · `medium`

Thus, P(x) d x = P n + 1 (x)Q(x) d x + R(x) d x - 1 - 1 - 1 n + 1 ∑ a j R(x j) = 0 + j = 1 n + 1 ∑ a j (P n + 1 (x j)Q(x j) + R(x j)) = j = 1 n + 1 ∑ a j P(x j). = j = 1 We have shown that the “quadrature formula” (9) is actually exact for all polynomials of degree at most 2 n + 1, provided we choose the x j to be the numbers suggested by Gauss.

### T8. Formula / identity · PDF p.313-317 · `medium`

Consider de Moivre’s formula cos nθ + i sin nθ = (cos θ + i sin θ) n.

### T9. Theory statement · PDF p.313-317 · `medium`

(10) A single application of (10) shows that | f(x) | < 2 K for all 0 < x < π, and repeated applications show that f (x) = 0.

### T10. Theorem · PDF p.313-317 · `high`

Statisticians constantly use the related error function x exp (- t 2) d t. erf (x) = π 1 / 2 There is a famous theorem of liouville [VI.39] that shows that erf (x) cannot be expressed as a composition of elementary functions (such as quotients of polynomials, trigonometric functions, and exponential functions [III.25]).


## Mathematical concept inventory

- **T. W. Körner — T. W. Körner** · PDF p.313
- **logarithm — logarithm** · PDF p.313
- **A Course of Modern Analysis — 现代分析的Course** · PDF p.314
- **Handbook of — Handbook** · PDF p.314
- **Mathematical Functions — 数学函数** · PDF p.314
- **Legendre polynomials — Legendre 多项式** · PDF p.314
- **Rodriguez’s formula — Rodriguez’s 公式** · PDF p.314
- **Sturm-Liouville equa- — Sturm-Liouville equa** · PDF p.314
- **tion — tion** · PDF p.314
- **Legendre’s equation — Legendre’s 方程** · PDF p.314
- **doubly periodic — doubly periodic** · PDF p.316
- **elliptic functions — 椭圆函数** · PDF p.316
- **Gaussian — Gaussian** · PDF p.316
- **normal — 正态** · PDF p.316
- **Chebyshev polynomial — Chebyshev 多项式** · PDF p.316
- **error function — error 函数** · PDF p.316
- **P l the l th Legendre polynomial — P L L th Legendre 多项式** · PDF p.313

## Expanded source cross-references

### R1. Partial Differential Equations (I.3 §5.4)

- **Chinese title:** 偏微分方程
- **Graph node:** `section-article-i-3-some-fundamental-mathematical-definitions-5-4-partial-differential-equations-ae45c9a`
- **Occurrences:** 1
- **Evidence PDF pages:** 314
> potential ψ of Earth by looking at solutions of laplace’s equation [I.3 §5.4] Δ ψ = 0. Since Earth is an oblate spheroid that is nearly spherical, we use spher-

### R2. Integration (I.3 §5.5)

- **Chinese title:** Integration
- **Graph node:** `section-article-i-3-some-fundamental-mathematical-definitions-5-5-integration-9b3e904`
- **Occurrences:** 1
- **Evidence PDF pages:** 313
> However, the fundamental theorem of calculus [I.3 §5.5] tells us that equation (1) does indeed have a solution, namely

### R3. The Exponential and Logarithmic Functions (III.25)

- **Chinese title:** 指数函数与对数函数
- **Graph node:** `concept-exp-log`
- **Occurrences:** 1
- **Evidence PDF pages:** 316
> nomials, trigonometric functions, and exponential functions [III.25]). We have been able to look at only a few properties

### R4. The Gamma Function (III.31)

- **Chinese title:** 伽马函数
- **Graph node:** `concept-gamma-function`
- **Occurrences:** 1
- **Evidence PDF pages:** 313
> At a more advanced level, integration by parts shows that the gamma function [III.31] (introduced by euler [VI.19])

### R5. The Normal Distribution and the Central Limit Theorem (III.71 §5)

- **Chinese title:** The Normal Distribution and the Central Limit Theorem
- **Graph node:** `section-concept-probability-distributions-5-the-normal-distribution-and-the-central-limit-th-f28336a`
- **Occurrences:** 1
- **Evidence PDF pages:** 316
> Gaussian or normal function and appears in probability and the study of diffusion processes (see [III.71 §5] and [IV.24]). The partial differential equation

### R6. Trigonometric Functions (III.92)

- **Chinese title:** 三角函数
- **Graph node:** `concept-trigonometric-functions`
- **Occurrences:** 1
- **Evidence PDF pages:** 316
> that parallels that of the trigonometric functions [III.92]. The function E(x) = (2 π) - 1 / 2 e - x 2 / 2 is called the

### R7. Stochastic Processes (IV.24)

- **Chinese title:** 随机过程
- **Graph node:** `field-stochastic-processes`
- **Occurrences:** 1
- **Evidence PDF pages:** 316
> ity and the study of diffusion processes (see [III.71 §5] and [IV.24]). The partial differential equation ∂ 2 φ


## Verification boundary

Definition sentences, theory statements, and concept markers come from the PDF text layer; formulae are transcribed from math-font and geometric information. Every item retains a PDF page and confidence flag. Complex matrices, fractions, radicals, scripts, and multiline expressions should still be checked against the source PDF.

<!-- MATH-CONTENT:END -->
