---
id: concept-gamma-function
lang: en
name: Gamma Function
name_other: 伽马函数
name_cn: 伽马函数
name_en: Gamma Function
kind: concept
kind_label: Mathematical concept
branch: analysis
branch_name: Analysis
summary: Gamma Function is presented as a central concept associated with Analysis. The knowledge card records its mathematical
  role, motivating questions, representative structure, and links to neighboring topics.
summary_cn: 把阶乘延拓到复数域的特殊函数，并连接概率、积分和解析数论。
summary_en: Gamma Function is presented as a central concept associated with Analysis. The knowledge card records its mathematical
  role, motivating questions, representative structure, and links to neighboring topics.
intuition: ''
objects:
- Ben Green
- factorial
- Mellin transform
- Stirling’s formula
key_ideas: []
questions:
- Does a limit exist?
- Can error be controlled?
- What does the spectrum of a function or operator reveal?
section: III.31
book_page: 213
book_page_end: 214
pdf_page: 236
pdf_page_end: 237
author: Ben Green
status: null
status_cn: null
status_en: null
level: 2
value: 3.2
color: '#fb7185'
keywords:
- 伽马函数
- Gamma Function
- III.31
- 分析
- Analysis
- Ben Green
- factorial
- Mellin transform
- Stirling’s formula
source_synopsis_en: Gamma Function is presented as a central concept associated with Analysis. The knowledge card records
  its mathematical role, motivating questions, representative structure, and links to neighboring topics.
outline: []
parent: null
parent_article: null
content_status: deep-source-theory-card
translation_quality: curated
source_kind: null
source_sha256: dc3a7074ccf9213b8641551110409c158695a7040f47e8efdd5167087b8dd737
source_character_count: null
content_path: en/analysis/concept-gamma-function.md
relations:
- target: branch-analysis
  type: belongs_to
  label: belongs to
  note: Gamma Function belongs to Analysis.
  directed: true
  weight: 0.55
  hidden: true
  layer: curated
- target: field-analytic-number-theory
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Gamma Function to Analytic Number Theory (IV.2); 1 occurrence(s) are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 237
  count: 1
  evidence_en:
  - son, Γ is often seen in number theory, particularly analytic number theory [IV.2], where multiplicatively defined functions
    are often studied by taking Fourier
- target: concept-fourier-transform
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Gamma Function to The Fourier Transform (III.27); 1 occurrence(s) are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 237
  count: 1
  evidence_en:
  - The Mellin transform is a type of fourier transform [III.27], but it is defined for functions on the group ( R + , × )
    rather than ( R , + ) (which is the habitat of the
- target: section-article-i-3-some-fundamental-mathematical-definitions-5-6-holomorphic-functions-bc85223
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Gamma Function to Holomorphic Functions (I.3 §5.6); 1 occurrence(s) are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 236
  count: 1
  evidence_en:
  - real part of s ) is positive. Moreover, it defines a holomorphic function [I.3 §5.6] in that region. When the real part
    of s is negative, the integral does not converge
- target: result-riemann-roch
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Gamma Function to The Riemann-Roch Theorem (V.31); 1 occurrence(s) are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 236
  count: 1
  evidence_en:
  - permissible, however, if all we require of Γ is that it should be meromorphic [V.31], because meromorphic functions are
    allowed to take the “value” ∞ . Indeed, it is
- target: section-field-analytic-number-theory-3-the-analysis-in-analytic-number-theory-2e2ebee
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Gamma Function to The “Analysis” in Analytic Number Theory (IV.2 §3); 1 occurrence(s)
    are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 237
  count: 1
  evidence_en:
  - text is in the functional equation for the riemann zeta function [IV.2 §3], namely, Ξ(s) = Ξ( 1 - s),
math_content_version: 0.5.0
source_catalog_id: concept-gamma-function
definition_count: 0
theory_statement_count: 6
formula_count: 46
concept_marker_count: 5
expanded_reference_count: 5
formula_confidence:
  high: 28
  low: 12
  medium: 6
---

# Gamma Function

> 中文：**伽马函数**

## Overview

Gamma Function is presented as a central concept associated with Analysis. The knowledge card records its mathematical role, motivating questions, representative structure, and links to neighboring topics.

## Knowledge-map coordinates

- Type: **Mathematical concept**
- Branch: **Analysis**
- Source location: **III.31**
- Printed page: **213**
- PDF page: **236**
- Author: **Ben Green**

## Guiding questions

- Does a limit exist?
- Can error be controlled?
- What does the spectrum of a function or operator reveal?

## Direct connections

- **belongs to** → **Analysis**: Gamma Function belongs to Analysis.
- **book cross-reference** → **Analytic Number Theory**: The source explicitly points from Gamma Function to Analytic Number Theory (1 aggregated occurrence).
- **book cross-reference** → **Fourier Transform**: The source explicitly points from Gamma Function to Fourier Transform (1 aggregated occurrence).
- **book cross-reference** → **Holomorphic Functions**: The source explicitly points from Gamma Function to Holomorphic Functions (1 aggregated occurrence).
- **book cross-reference** → **Riemann–Roch Theorem**: The source explicitly points from Gamma Function to Riemann–Roch Theorem (1 aggregated occurrence).
- **book cross-reference** → **The “Analysis” in Analytic Number Theory**: The source explicitly points from Gamma Function to The “Analysis” in Analytic Number Theory (1 aggregated occurrence).

## Provenance and scope

This is an original structural synopsis based on the source hierarchy, page coordinates, and explicit cross-references. It is not a reproduction or paragraph-by-paragraph translation of the book.

<!-- MATH-CONTENT:START -->

# The Gamma Function: complete mathematical theory card

> 中文: **伽马函数**

## Source and coverage

- **Source location:** III.31
- **Branch:** analysis
- **Definition statements:** 0
- **Theory statements:** 6
- **Formulae:** 46
- **Concept markers:** 5
- **Explicit references:** 5

## Rigorous definitions and definitional statements

No explicit definition sentence was detected in this source interval; use the theory statements and formulae below.

## Formulae and mathematical expressions

Formulae are transcribed from the PDF math fonts, script positions, and layout into Markdown LaTeX. Each item retains its Unicode source transcription, page, and confidence; `low` and `medium` items should be checked against the source page. Formula candidates that are incomplete or contain mixed prose are retained as plain-text source fragments instead of being sent to the math renderer.

### F1. definition · PDF p.236 · `high`

$$
Γ (s) = x^{s - 1} e^{- x} dx,
$$

- **Source transcription:** `Γ (s) =xs-1e-xdx,`
- **Context:** texts, is n.) From this definition, it might appear to be ∞ (1)
- **Transcription note:** clean mathematical typography

### F2. mathematical-expression · PDF p.236 · `high`

$$
(s -1)x^{s - 2} e^{- x} dx.
$$

- **Source transcription:** `(s -1)xs-2e-xdx.`
- **Context:** (1) ∞ (2) 0+
- **Transcription note:** clean mathematical typography

### F3. mathematical-expression · PDF p.236 · `high`

$$
Γ (s + 1)/s
$$

- **Source transcription:** `Γ (s + 1)/s`
- **Context:** to be Γ (s + 1)/s. Once we have done this, we can turn
- **Transcription note:** clean mathematical typography

### F4. inequality · PDF p.236 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
(s) \le -
```

- **Source transcription:** `(s) ⩽-`
- **Context:** our attention to values of s with -2 < Re(s) ⩽-1, and
- **Transcription note:** expression appears truncated

### F5. mathematical-expression · PDF p.236 · `medium`

$$
Γ (0)
$$

- **Source transcription:** `Γ (0)`
- **Context:** The reader may object that in defining Γ (0) (for
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F6. mathematical-expression · PDF p.236 · `medium`

$$
\times 2 \times \cdot \cdot \cdot \times n
$$

- **Source transcription:** `× 2 × · · · × n`
- **Context:** the number 1 × 2 × · · · × n: that is, the product of all
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F7. definition · PDF p.236 · `medium`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
, -1, -2, . . . .
```

- **Source transcription:** `, -1, -2,....`
- **Context:** not hard to see that Γ, as we have defined it, has simple it is perhaps also intended to convey some alarm at the rapidity with which n! grows. An obsolete nota- There are in fact many functions that share the use-
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F8. equation-or-identity · PDF p.236 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
(2\pi s) =
```

- **Source transcription:** `(2πs) =`
- **Context:** ful properties of Γ. (For instance, because cos(2πs) =
- **Transcription note:** expression appears truncated

### F9. mathematical-expression · PDF p.236 · `high`

$$
(2\pi (s + 1))
$$

- **Source transcription:** `(2π(s + 1))`
- **Context:** cos(2π(s + 1)) for any s, and cos(2πn) = 1 for every
- **Transcription note:** clean mathematical typography

### F10. equation-or-identity · PDF p.236 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
(2\pi n) =
```

- **Source transcription:** `(2πn) =`
- **Context:** cos(2π(s + 1)) for any s, and cos(2πn) = 1 for every
- **Transcription note:** expression appears truncated

### F11. mathematical-expression · PDF p.237 · `medium`

$$
(2\pi s)
$$

- **Source transcription:** `(2πs)`
- **Context:** integer n, the function F(s) = Γ (s) cos(2πs) also has
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F12. equation-or-identity · PDF p.237 · `high`

$$
F(s) = Γ (s)
$$

- **Source transcription:** `F(s) = Γ (s)`
- **Context:** integer n, the function F(s) = Γ (s) cos(2πs) also has
- **Transcription note:** clean mathematical typography

### F13. definition · PDF p.237 · `high`

$$
F(s) = (s-1)F(s-1) \text{and} F(n) = (n-1)
$$

- **Source transcription:** `F(s) = (s-1)F(s-1) and F(n) = (n-1)`
- **Context:** integer n, the function F(s) = Γ (s) cos(2πs) also has Nevertheless, for a variety of reasons, the function Γ, as we have defined it, is the most natural meromorphic
- **Transcription note:** clean mathematical typography

### F14. equation-or-identity · PDF p.237 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
F(n) = (n-1)!.)
```

- **Source transcription:** `F(n) = (n-1)!.)`
- **Context:** the property F(s) = (s-1)F(s-1) and F(n) = (n-1)!.)
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F15. equation-or-identity · PDF p.237 · `high`

$$
\zeta (s) = (1 -p^{- s} )^{- 1},
$$

- **Source transcription:** `ζ(s) =(1 -p-s)-1,`
- **Context:** tion p where the product is over primes and the representa-
- **Transcription note:** clean mathematical typography

### F16. mathematical-expression · PDF p.237 · `high`

$$
Γ (s/2)\pi ^{- s/ 2}
$$

- **Source transcription:** `Γ (s/2)π-s/2`
- **Context:** tion is valid for Re(s) > 1. The extra factor Γ (s/2)π-s/2
- **Transcription note:** clean mathematical typography

### F17. inequality · PDF p.237 · `high`

$$
(s) >
$$

- **Source transcription:** `(s) >`
- **Context:** tion is valid for Re(s) > 1. The extra factor Γ (s/2)π-s/2
- **Transcription note:** clean mathematical typography

### F18. mathematical-expression · PDF p.237 · `high`

$$
f : (0, \infty ) \to (0, \infty )
$$

- **Source transcription:** `f : (0, ∞) →(0, ∞)`
- **Context:** real values. In fact, if f : (0, ∞) →(0, ∞) is such that
- **Transcription note:** clean mathematical typography

### F19. equation-or-identity · PDF p.237 · `high`

$$
f (x + 1) = xf(x), f(1) = 1, \text{and} \log f
$$

- **Source transcription:** `f (x + 1) = xf(x), f(1) = 1, and log f`
- **Context:** interpolation of the factorial function to all positive real values. In fact, if f : (0, ∞) →(0, ∞) is such that There are many interesting formulas involving Γ, such as Γ (s)Γ (1 -s) = π/ sin(πs). There is also the
- **Transcription note:** clean mathematical typography

### F20. equation-or-identity · PDF p.237 · `high`

$$
f = Γ.
$$

- **Source transcription:** `f = Γ.`
- **Context:** interpolation of the factorial function to all positive real values. In fact, if f : (0, ∞) →(0, ∞) is such that There are many interesting formulas involving Γ, such as Γ (s)Γ (1 -s) = π/ sin(πs). There is also the
- **Transcription note:** clean mathematical typography

### F21. mathematical-expression · PDF p.237 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
n -1)
```

- **Source transcription:** `n -1)`
- **Context:** which tells us that log(n!) is about n(log n -1). Stir-
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F22. equation-or-identity · PDF p.237 · `high`

$$
Γ (s)Γ (1 -s) = \pi / \sin(\pi s)
$$

- **Source transcription:** `Γ (s)Γ (1 -s) = π/ sin(πs)`
- **Context:** f = Γ. There are many interesting formulas involving Γ, lent to the fact that the area under the “normal distri- √
- **Transcription note:** clean mathematical typography

### F23. equation-or-identity · PDF p.237 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
)_{2} = \sqrt{}\pi
```

- **Source transcription:** `2) = √π`
- **Context:** 2) = √π, which is essentially equiva-
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F24. mathematical-expression · PDF p.237 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
Γ (^{1}
```

- **Source transcription:** `Γ (1`
- **Context:** f = Γ. There are many interesting formulas involving Γ, lent to the fact that the area under the “normal distri- √
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F25. mathematical-expression · PDF p.237 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
2\pi )e^{- x 2 / 2}
```

- **Source transcription:** `2π)e-x2/2`
- **Context:** lent to the fact that the area under the “normal distri- √ bution curve” h(x) = (1/ seen by making the substitution x = u2/2 in (1)). A
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F26. equation-or-identity · PDF p.237 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
h(x) = (1/
```

- **Source transcription:** `h(x) = (1/`
- **Context:** √ 2π)e-x2/2is 1 (this can be seen by making the substitution x = u2/2 in (1)). A very important result concerning Γ is the Weierstrass
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F27. mathematical-expression · PDF p.237 · `high`

$$
-\pi + \delta
$$

- **Source transcription:** `-π + δ`
- **Context:** -π + δ and π -δ. (This second condition keeps z away
- **Transcription note:** clean mathematical typography

### F28. equation-or-identity · PDF p.237 · `high`

$$
x = u^{2}/
$$

- **Source transcription:** `x = u2/`
- **Context:** seen by making the substitution x = u2/2 in (1)). A
- **Transcription note:** clean mathematical typography

### F29. mathematical-expression · PDF p.237 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
)_{2} \log z -z + 1
```

- **Source transcription:** `2) log z -z + 1`
- **Context:** Stirling’s formula states that log Γ (z) = (z -1 2log 2π + E, where the error E is at most C(δ)/|z|. Here, C(δ)
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F30. equation-or-identity · PDF p.237 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
Γ (z) = (z -^{1}
```

- **Source transcription:** `Γ (z) = (z -1`
- **Context:** from the negative real axis, where the poles are.) Then Stirling’s formula states that 2) log z -z + 1 2log 2π + E,
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F31. mathematical-expression · PDF p.237 · `high`

$$
\log 2_{2}\pi + E,
$$

- **Source transcription:** `2log 2π + E,`
- **Context:** log Γ (z) = (z -1 2) log z -z + 1 where the error E is at most C(δ)/|z|. Here, C(δ) stands for a certain positive real number that depends
- **Transcription note:** clean mathematical typography

### F32. mathematical-expression · PDF p.237 · `high`

$$
1 +z
$$

- **Source transcription:** `1 +z`
- **Context:** ∞ Γ (z)= zeγz e-z/n
- **Transcription note:** clean mathematical typography

### F33. equation-or-identity · PDF p.237 · `high`

$$
n=1 -z/n
$$

- **Source transcription:** `n=1-z/n`
- **Context:** 1 +z Γ (z)= zeγz for all complex z, where γ is Euler’s constant: 2+ · · · + 1
- **Transcription note:** clean mathematical typography

### F34. equation-or-identity · PDF p.237 · `high`

$$
Γ (z)= ze^{\gamma z}
$$

- **Source transcription:** `Γ (z)= zeγz`
- **Context:** 1 +z e-z/n n
- **Transcription note:** clean mathematical typography

### F35. mathematical-expression · PDF p.237 · `medium`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
C(\delta )/|z|
```

- **Source transcription:** `C(δ)/|z|`
- **Context:** where the error E is at most C(δ)/|z|. Here, C(δ)
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F36. mathematical-expression · PDF p.237 · `high`

$$
2+ \cdot \cdot \cdot + 1
$$

- **Source transcription:** `2+ · · · + 1`
- **Context:** n=1 for all complex z, where γ is Euler’s constant: 1 +1 n-log n
- **Transcription note:** clean mathematical typography

### F37. mathematical-expression · PDF p.237 · `medium`

$$
n-\log n
$$

- **Source transcription:** `n-log n`
- **Context:** 2+ · · · + 1 1 +1. γ = lim
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F38. limit · PDF p.237 · `high`

$$
\gamma = \lim_{n \to \infty}
$$

- **Source transcription:** `γ = limn→∞`
- **Context:** n-log n. This formula makes it clear that Γ never vanishes, and that it has simple poles at 0 and the negative integers.
- **Transcription note:** clean mathematical typography

### F39. inequality · PDF p.237 · `high`

$$
\alpha < \sigma < \beta
$$

- **Source transcription:** `α < σ < β`
- **Context:** the complex plane. In fact, if α < σ < β, then
- **Transcription note:** clean mathematical typography

### F40. inequality · PDF p.237 · `high`

$$
|Γ (\sigma + it)| \le C(\alpha, \beta )|t|^{\beta - 1} e^{- \pi | t | / 2}
$$

- **Source transcription:** `|Γ (σ + it)| ⩽C(α, β)|t|β-1e-π|t|/2`
- **Context:** exponentially as Im z →∞in any fixed vertical strip in the complex plane. In fact, if α < σ < β, then for all |t| > 1, uniformly in σ. III.32
- **Transcription note:** clean mathematical typography

### F41. inequality · PDF p.237 · `high`

$$
|t| >
$$

- **Source transcription:** `|t| >`
- **Context:** for all |t| > 1, uniformly in σ.
- **Transcription note:** clean mathematical typography

### F42. equation-or-identity · PDF p.237 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
f(x) =
```

- **Source transcription:** `f(x) =`
- **Context:** form of the unarguably natural function f(x) = e-x.
- **Transcription note:** expression appears truncated

### F43. mathematical-expression · PDF p.237 · `high`

$$
(\mathbb{R}^{+}, \times )
$$

- **Source transcription:** `(R+, ×)`
- **Context:** (R+, ×) rather than (R, +) (which is the habitat of the
- **Transcription note:** clean mathematical typography

### F44. mathematical-expression · PDF p.237 · `high`

$$
(\mathbb{R}, +)
$$

- **Source transcription:** `(R, +)`
- **Context:** (R+, ×) rather than (R, +) (which is the habitat of the
- **Transcription note:** clean mathematical typography

### F45. equation-or-identity · PDF p.237 · `high`

$$
Ξ(s) = Ξ(1 -s),
$$

- **Source transcription:** `Ξ(s) = Ξ(1 -s),`
- **Context:** text is in the functional equation for the riemann zeta function [IV.2 §3], namely, where Ξ(s) = Γ (s/2)π-s/2ζ(s).
- **Transcription note:** clean mathematical typography

### F46. equation-or-identity · PDF p.237 · `high`

$$
Ξ(s) = Γ (s/2)\pi ^{- s/ 2} \zeta (s).
$$

- **Source transcription:** `Ξ(s) = Γ (s/2)π-s/2ζ(s).`
- **Context:** Ξ(s) = Ξ(1 -s), where III. Mathematical Concepts
- **Transcription note:** clean mathematical typography


## Theorems, propositions, and theory statements

### T1. Formula / identity · PDF p.236-237 · `medium`

But the second one is simply the formula for Γ (s - 1), so we have shown that Γ (s) = (s - 1)Γ (s - 1), which is just what we need if we want to think of Γ (s) as something like (s - 1)!.

### T2. Formula / identity · PDF p.236-237 · `medium`

When the real part of s is negative, the integral does not converge at all, and so the formula (1) cannot be used to define the gamma function in its entirety.

### T3. Formula / identity · PDF p.236-237 · `medium`

A very important result concerning Γ is the Weierstrass product expansion, which states that ∞ 1 + z Γ (z) = z e γz e - z/n n n = 1 for all complex z, where γ is Euler’s constant: 2 + · · · + 1 1 + 1 n - log n. γ = lim n →∞ This formula makes it clear that Γ never vanishes, and that it has simple poles at 0 and the negative integers.

### T4. Formula / identity · PDF p.236-237 · `medium`

Stirling’s formula is a very useful tool in dealing with the gamma function: it provides a rather accurate estimate for Γ (z) in terms of simpler functions.

### T5. Formula / identity · PDF p.236-237 · `medium`

Stirling’s formula is a sharper version of this crude estimate.

### T6. Formula / identity · PDF p.236-237 · `medium`

(This second condition keeps z away from the negative real axis, where the poles are.) Then Stirling’s formula states that log Γ (z) = (z - 1 2) log z - z + 1 2 log 2 π + E, where the error E is at most C(δ)/ | z |.


## Mathematical concept inventory

- **Ben Green — Ben Green** · PDF p.236
- **factorial — factorial** · PDF p.236
- **Mellin trans- — Mellin trans** · PDF p.237
- **form — form** · PDF p.237
- **Stirling’s formula — Stirling’s 公式** · PDF p.237

## Expanded source cross-references

### R1. Holomorphic Functions (I.3 §5.6)

- **Chinese title:** Holomorphic Functions
- **Graph node:** `section-article-i-3-some-fundamental-mathematical-definitions-5-6-holomorphic-functions-bc85223`
- **Occurrences:** 1
- **Evidence PDF pages:** 236
> real part of s) is positive. Moreover, it defines a holomorphic function [I.3 §5.6] in that region. When the real part of s is negative, the integral does not converge

### R2. The Fourier Transform (III.27)

- **Chinese title:** 傅里叶变换
- **Graph node:** `concept-fourier-transform`
- **Occurrences:** 1
- **Evidence PDF pages:** 237
> The Mellin transform is a type of fourier transform [III.27], but it is defined for functions on the group (R +, ×) rather than (R, +) (which is the habitat of the

### R3. Analytic Number Theory (IV.2)

- **Chinese title:** 解析数论
- **Graph node:** `field-analytic-number-theory`
- **Occurrences:** 1
- **Evidence PDF pages:** 237
> son, Γ is often seen in number theory, particularly analytic number theory [IV.2], where multiplicatively defined functions are often studied by taking Fourier

### R4. The “Analysis” in Analytic Number Theory (IV.2 §3)

- **Chinese title:** The “Analysis” in Analytic Number Theory
- **Graph node:** `section-field-analytic-number-theory-3-the-analysis-in-analytic-number-theory-2e2ebee`
- **Occurrences:** 1
- **Evidence PDF pages:** 237
> text is in the functional equation for the riemann zeta function [IV.2 §3], namely, Ξ(s) = Ξ(1 - s),

### R5. The Riemann-Roch Theorem (V.31)

- **Chinese title:** 黎曼-罗赫定理
- **Graph node:** `result-riemann-roch`
- **Occurrences:** 1
- **Evidence PDF pages:** 236
> permissible, however, if all we require of Γ is that it should be meromorphic [V.31], because meromorphic functions are allowed to take the “value” ∞. Indeed, it is


## Verification boundary

Definition sentences, theory statements, and concept markers come from the PDF text layer; formulae are transcribed from math-font and geometric information. Every item retains a PDF page and confidence flag. Complex matrices, fractions, radicals, scripts, and multiline expressions should still be checked against the source PDF.

<!-- MATH-CONTENT:END -->
