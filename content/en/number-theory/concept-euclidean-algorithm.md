---
id: concept-euclidean-algorithm
lang: en
name: Euclidean Algorithm and Continued Fractions
name_other: 欧几里得算法与连分数
name_cn: 欧几里得算法与连分数
name_en: Euclidean Algorithm and Continued Fractions
kind: concept
kind_label: Mathematical concept
branch: number-theory
branch_name: Number Theory
summary: Euclidean Algorithm and Continued Fractions is presented as a central concept associated with Number Theory. The
  knowledge card records its mathematical role, motivating questions, representative structure, and links to neighboring topics.
summary_cn: 用余数递推求最大公因数，并以连分数给出实数的最佳有理逼近。
summary_en: Euclidean Algorithm and Continued Fractions is presented as a central concept associated with Number Theory. The
  knowledge card records its mathematical role, motivating questions, representative structure, and links to neighboring topics.
intuition: ''
objects:
- Keith Ball
- highest
- continued fraction
- partial quotients
- best
- polynomial
- rational functions
- golden ratio
- the number φ
key_ideas: []
questions:
- Do integer solutions exist?
- How are primes distributed?
- Can local information determine a global solution?
section: III.22
book_page: 191
book_page_end: 193
pdf_page: 214
pdf_page_end: 216
author: Keith Ball
status: null
status_cn: null
status_en: null
level: 2
value: 3.2
color: '#facc15'
keywords:
- 欧几里得算法与连分数
- Euclidean Algorithm and Continued Fractions
- III.22
- 数论
- Number Theory
- Keith Ball
- highest
- continued fraction
- partial quotients
- best
- polynomial
- rational functions
- golden ratio
- the number φ
source_synopsis_en: Euclidean Algorithm and Continued Fractions is presented as a central concept associated with Number Theory.
  The knowledge card records its mathematical role, motivating questions, representative structure, and links to neighboring
  topics.
outline:
- number: '1'
  title_en: The Euclidean Algorithm
  title_cn: 欧几里得算法
  pdf_page: 214
  book_page: 191
- number: '2'
  title_en: Continued Fractions for Numbers
  title_cn: 数的连分数
  pdf_page: 215
  book_page: 192
- number: '3'
  title_en: Continued Fractions for Functions
  title_cn: 函数的连分数
  pdf_page: 216
  book_page: 193
parent: null
parent_article: null
content_status: deep-source-theory-card
translation_quality: curated
source_kind: null
source_sha256: 18ae63cb2fe9e60f3d44acb5ea97bb508375f3051e46cb8e6d5ac5225e15def2
source_character_count: null
content_path: en/number-theory/concept-euclidean-algorithm.md
relations:
- target: branch-number-theory
  type: belongs_to
  label: belongs to
  note: Euclidean Algorithm and Continued Fractions belongs to Number Theory.
  directed: true
  weight: 0.55
  hidden: true
  layer: curated
- target: concept-exp-log
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Euclidean Algorithm and Continued Fractions to The Exponential and Logarithmic Functions
    (III.25); 1 occurrence(s) are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 216
  count: 1
  evidence_en:
  - ics are most easily described using infinite sums. For example, the exponential function [III.25] has the infinite series
- target: result-fundamental-arithmetic
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Euclidean Algorithm and Continued Fractions to The Fundamental Theorem of Arithmetic
    (V.14); 1 occurrence(s) are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 214
  count: 1
  evidence_en:
  - The Euclidean Algorithm the fundamental theorem of arithmetic [V.14], which states that every integer can be factored
    into
- target: concept-number-fields
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Euclidean Algorithm and Continued Fractions to Number Fields (III.63); 1 occurrence(s)
    are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 216
  count: 1
  evidence_en:
  - century and is closely related to the existence of units in quadratic number fields [III.63]. Continued Fractions for
    Functions
math_content_version: 0.5.0
source_catalog_id: concept-euclidean-algorithm
definition_count: 4
theory_statement_count: 10
formula_count: 47
concept_marker_count: 9
expanded_reference_count: 3
formula_confidence:
  high: 29
  low: 11
  medium: 7
---

# Euclidean Algorithm and Continued Fractions

> 中文：**欧几里得算法与连分数**

## Overview

Euclidean Algorithm and Continued Fractions is presented as a central concept associated with Number Theory. The knowledge card records its mathematical role, motivating questions, representative structure, and links to neighboring topics.

## Knowledge-map coordinates

- Type: **Mathematical concept**
- Branch: **Number Theory**
- Source location: **III.22**
- Printed page: **191**
- PDF page: **214**
- Author: **Keith Ball**

## Guiding questions

- Do integer solutions exist?
- How are primes distributed?
- Can local information determine a global solution?

## Source article outline

- **1 The Euclidean Algorithm** (PDF p.214)
- **2 Continued Fractions for Numbers** (PDF p.215)
- **3 Continued Fractions for Functions** (PDF p.216)

## Direct connections

- **belongs to** → **Number Theory**: Euclidean Algorithm and Continued Fractions belongs to Number Theory.
- **book cross-reference** → **Exponential and Logarithmic Functions**: The source explicitly points from Euclidean Algorithm and Continued Fractions to Exponential and Logarithmic Functions (1 aggregated occurrence).
- **book cross-reference** → **Fundamental Theorem of Arithmetic**: The source explicitly points from Euclidean Algorithm and Continued Fractions to Fundamental Theorem of Arithmetic (1 aggregated occurrence).
- **book cross-reference** → **Number Fields**: The source explicitly points from Euclidean Algorithm and Continued Fractions to Number Fields (1 aggregated occurrence).

## Provenance and scope

This is an original structural synopsis based on the source hierarchy, page coordinates, and explicit cross-references. It is not a reproduction or paragraph-by-paragraph translation of the book.

<!-- MATH-CONTENT:START -->

# The Euclidean Algorithm and Continued Fractions: complete mathematical theory card

> 中文: **欧几里得算法与连分数**

## Source and coverage

- **Source location:** III.22
- **Branch:** number-theory
- **Definition statements:** 4
- **Theory statements:** 10
- **Formulae:** 47
- **Concept markers:** 9
- **Explicit references:** 3

## Rigorous definitions and definitional statements

### D1. highest

- **Chinese term:** highest
- **Evidence:** PDF p.214-216; confidence `medium`

The usual proof depends upon what is known as the Euclidean algorithm, which constructs the highest common factor (h, say) of two numbers m and n.

### D2. continued fraction

- **Chinese term:** continued fraction
- **Evidence:** PDF p.214-216; confidence `high`

If the algorithm stops after k steps, then we can put these expressions together to get what is called the continued fraction for m/n : m n = q 1 +. q 2 + q 3 +... + 1 q k For example, 70 = 2 +.

### D3. partial quotients

- **Chinese term:** partial 商
- **Evidence:** PDF p.214-216; confidence `medium`

The numbers 3, 7, 15, and so on, that appear in the fraction are called the partial quotients of π.

### D4. the number φ

- **Chinese term:** 数 φ
- **Evidence:** PDF p.214-216; confidence `medium`

If we call the number φ, then φ - 1 is 1 /(1 + 1 /(1 +...)).


## Formulae and mathematical expressions

Formulae are transcribed from the PDF math fonts, script positions, and layout into Markdown LaTeX. Each item retains its Unicode source transcription, page, and confidence; `low` and `medium` items should be checked against the source page. Formula candidates that are incomplete or contain mixed prose are retained as plain-text source fragments instead of being sent to the math renderer.

### F1. equation-or-identity · PDF p.214 · `high`

$$
m = q_{1}n + r_{1}.
$$

- **Source transcription:** `m = q1n + r1.`
- **Context:** Keith Ball The Euclidean Algorithm (1) n = q2r1 + r2.
- **Transcription note:** clean mathematical typography

### F2. equation-or-identity · PDF p.214 · `high`

$$
n = q_{2}r_{1} + r_{2}.
$$

- **Source transcription:** `n = q2r1 + r2.`
- **Context:** m = q1n + r1. (1) (2) 165 = 2 × 70 + 25,
- **Transcription note:** clean mathematical typography

### F3. equation-or-identity · PDF p.214 · `high`

$$
165207025 = = = = 2 4 2 1 \times \times \times \times 5 70 20 25 + + + + 0 25 5 20.,,,
$$

- **Source transcription:** `165207025 = = = = 2 4 2 1 × × × × 5 70 20 25 + + + + 0 25 5 20.,,,`
- **Context:** n = q2r1 + r2. (2) (6)
- **Transcription note:** clean mathematical typography

### F4. equation-or-identity · PDF p.215 · `high`

$$
/70 = 2.35714...
$$

- **Source transcription:** `/70 = 2.35714...`
- **Context:** from the ratio 165/70 = 2.35714... without refer-
- **Transcription note:** clean mathematical typography

### F5. equation-or-identity · PDF p.215 · `high`

$$
1/0.35714... = 2.
$$

- **Source transcription:** `1/0.35714... = 2.`
- **Context:** 1/0.35714... = 2.8. Again we subtract offthe largest
- **Transcription note:** clean mathematical typography

### F6. equation-or-identity · PDF p.215 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
/0.25 =
```

- **Source transcription:** `/0.25 =`
- **Context:** rocal of 0.8 is 1.25, so q3 = 1 and then, finally, 1/0.25 =
- **Transcription note:** expression appears truncated

### F7. equation-or-identity · PDF p.215 · `high`

$$
5 = 25 -20 = 25 -(70 -2 \times 25) = 3 \times 25 -70.
$$

- **Source transcription:** `5 = 25 -20 = 25 -(70 -2 × 25) = 3 × 25 -70.`
- **Context:** 20 can be written as a combination of 70 and 25 we can write 5 in terms of 70 and 25: Continuing back up the algorithm we can express 25 in terms of 165 and 70 and conclude that
- **Transcription note:** clean mathematical typography

### F8. equation-or-identity · PDF p.215 · `high`

$$
\pi = 3.14159265...
$$

- **Source transcription:** `π = 3.14159265...`
- **Context:** is π = 3.14159265..., we start by subtracting 3, then
- **Transcription note:** clean mathematical typography

### F9. mathematical-expression · PDF p.215 · `medium`

$$
/0.14159...
$$

- **Source transcription:** `/0.14159...`
- **Context:** take the reciprocal of what is left: 1/0.14159...
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F10. equation-or-identity · PDF p.215 · `high`

$$
5 = 3 \times (165 -2 \times 70) -70 = 3 \times 165 -7 \times 70.
$$

- **Source transcription:** `5 = 3 × (165 -2 × 70) -70 = 3 × 165 -7 × 70.`
- **Context:** Continuing back up the algorithm we can express 25 in terms of 165 and 70 and conclude that This shows that 5 is the highest common factor of 165 and 70 because any factor of 165 and 70 would
- **Transcription note:** clean mathematical typography

### F11. mathematical-expression · PDF p.215 · `medium`

$$
\times 165 -7 \times
$$

- **Source transcription:** `× 165 -7 ×`
- **Context:** automatically be a factor of 3 × 165 -7 × 70: that is, a
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F12. equation-or-identity · PDF p.215 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
\pi = 3 +
```

- **Source transcription:** `π = 3 +`
- **Context:**. (7) 7 + 15+
- **Transcription note:** expression appears truncated

### F13. mathematical-expression · PDF p.215 · `high`

$$
1+...
$$

- **Source transcription:** `1+...`
- **Context:** 1+...
- **Transcription note:** clean mathematical typography

### F14. equation-or-identity · PDF p.215 · `high`

$$
n= q_{1} + 1
$$

- **Source transcription:** `n= q1 + 1`
- **Context:** the ratio m/n. The equation (1) can be written n= q1 + r1 m F,
- **Transcription note:** clean mathematical typography

### F15. equation-or-identity · PDF p.215 · `high`

$$
n= q_{1} + r^{1}
$$

- **Source transcription:** `n= q1 + r1`
- **Context:** of integers m and n could be encoded in a formula for the ratio m/n. The equation (1) can be written n= q1 + 1 m
- **Transcription note:** clean mathematical typography

### F16. equation-or-identity · PDF p.215 · `high`

$$
3 + 1/7 = 22/
$$

- **Source transcription:** `3 + 1/7 = 22/`
- **Context:** 3 + 1/7 = 22/7; at the second level we get the approx-
- **Transcription note:** clean mathematical typography

### F17. equation-or-identity · PDF p.215 · `high`

$$
+ 1/(7 + 1/15) = 333/
$$

- **Source transcription:** `+ 1/(7 + 1/15) = 333/`
- **Context:** imation 3 + 1/(7 + 1/15) = 333/106. The truncations
- **Transcription note:** clean mathematical typography

### F18. equation-or-identity · PDF p.215 · `high`

$$
F = n/r_{1}
$$

- **Source transcription:** `F = n/r1`
- **Context:** where F = n/r1. Now equation (2) expresses F as
- **Transcription note:** clean mathematical typography

### F19. equation-or-identity · PDF p.215 · `high`

$$
F = q_{2} +r^{2}
$$

- **Source transcription:** `F = q2 +r2`
- **Context:** F, where F = n/r1. Now equation (2) expresses F as. r1
- **Transcription note:** clean mathematical typography

### F20. mathematical-expression · PDF p.215 · `medium`

$$
3, 22/7, 333/106, 355/113,....
$$

- **Source transcription:** `3, 22/7, 333/106, 355/113,....`
- **Context:** at different levels thus generate a sequence of rational approximations: the sequence for π begins Whatever positive real number x we start with, the sequence of continued-fraction approximations will
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F21. mathematical-expression · PDF p.215 · `high`

$$
r_{1}/r_{2}
$$

- **Source transcription:** `r1/r2`
- **Context:** sion for r1/r2 and so on. If the algorithm stops after
- **Transcription note:** clean mathematical typography

### F22. definition · PDF p.215 · `high`

$$
n= q^{1} +q_{2} +_{q 3 +}... +_{1}
$$

- **Source transcription:** `n= q1 +q2 +q3+... + 1`
- **Context:** get what is called the continued fraction for m/n: m qk For example,
- **Transcription note:** clean mathematical typography

### F23. equation-or-identity · PDF p.215 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
70 = 2 +
```

- **Source transcription:** `70= 2 +`
- **Context:** qk For example,. 2 +
- **Transcription note:** expression appears truncated

### F24. mathematical-expression · PDF p.216 · `medium`

$$
x -p/q
$$

- **Source transcription:** `x -p/q`
- **Context:** x -p/q cannot be too large relative to the size of the
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F25. inequality · PDF p.216 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
\le 1
```

- **Source transcription:** `⩽1`
- **Context:** denominator q; specifically, it is always true that example, the exponential function [III.25] has the x -p infinite series
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F26. mathematical-expression · PDF p.216 · `low`

$$
x -p
$$

- **Source transcription:** `x -p`
- **Context:** example, the exponential function [III.25] has the ⩽1 infinite series q2.
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F27. mathematical-expression · PDF p.216 · `high`

$$
2 + \cdot \cdot \cdot + x^{n}
$$

- **Source transcription:** `2+ · · · + xn`
- **Context:** Continued Fractions for Functions ex= 1 + x +x2 n!+ · · ·. x
- **Transcription note:** clean mathematical typography

### F28. equation-or-identity · PDF p.216 · `high`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
=^{x} 1 + x +x^{2}
```

- **Source transcription:** `x= 1 + x +x2`
- **Context:** stood. They present a major challenge to mathematics. Continued Fractions for Functions 2+ · · · + xn n!+ · · ·.
- **Transcription note:** clean mathematical typography

### F29. mathematical-expression · PDF p.216 · `high`

$$
n!+ \cdot \cdot \cdot.
$$

- **Source transcription:** `n!+ · · ·.`
- **Context:** ex= 1 + x +x2 2+ · · · + xn x,
- **Transcription note:** clean mathematical typography

### F30. mathematical-expression · PDF p.216 · `medium`

$$
(p -1/2)/q
$$

- **Source transcription:** `(p -1/2)/q`
- **Context:** can guarantee is that x lies between (p -1/2)/q and
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F31. mathematical-expression · PDF p.216 · `high`

$$
(p + 1/2)/q
$$

- **Source transcription:** `(p + 1/2)/q`
- **Context:** (p + 1/2)/q. So the error could be as large as 1/(2q),
- **Transcription note:** clean mathematical typography

### F32. mathematical-expression · PDF p.216 · `medium`

$$
/(2q),
$$

- **Source transcription:** `/(2q),`
- **Context:** (p + 1/2)/q. So the error could be as large as 1/(2q),
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F33. mathematical-expression · PDF p.216 · `high`

$$
/(q^{2})
$$

- **Source transcription:** `/(q2)`
- **Context:** which is much bigger than 1/(q2) if q is a large integer.
- **Transcription note:** clean mathematical typography

### F34. mathematical-expression · PDF p.216 · `high`

$$
...^{5 -}
$$

- **Source transcription:** `5-...`
- **Context:** 5-...
- **Transcription note:** clean mathematical typography

### F35. mathematical-expression · PDF p.216 · `medium`

$$
\pi \approx 355/
$$

- **Source transcription:** `π ≈355/`
- **Context:** For example, the approximation π ≈355/113 that we
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F36. mathematical-expression · PDF p.216 · `high`

$$
/(292 + 1/(1 +...)).
$$

- **Source transcription:** `/(292 + 1/(1 +...)).`
- **Context:** fraction much by ignoring the tail 1/(292 + 1/(1 +...)).
- **Transcription note:** clean mathematical typography

### F37. mathematical-expression · PDF p.216 · `high`

$$
...^{1 +}
$$

- **Source transcription:** `1+...`
- **Context:** 1+...
- **Transcription note:** clean mathematical typography

### F38. mathematical-expression · PDF p.216 · `high`

$$
3 -x^{2}.
$$

- **Source transcription:** `3 -x2.`
- **Context:** 3x x tan x ≈ 1 -x2/3=
- **Transcription note:** clean mathematical typography

### F39. equation-or-identity · PDF p.216 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
x \approx 1 -x^{2}/3=
```

- **Source transcription:** `x ≈1 -x2/3=`
- **Context:** x 3 -x2. The Euler and Navier-Stokes Equations
- **Transcription note:** expression appears truncated

### F40. mathematical-expression · PDF p.216 · `high`

$$
/(1 + 1/(1 +...))
$$

- **Source transcription:** `/(1 + 1/(1 +...))`
- **Context:** number φ, then φ -1 is 1/(1 + 1/(1 +...)). The recip-
- **Transcription note:** clean mathematical typography

### F41. equation-or-identity · PDF p.216 · `high`

$$
\phi -1= \phi,
$$

- **Source transcription:** `φ -1= φ,`
- **Context:** (9) for φ. Hence two whole numbers. The proof was found by Johann Lambert in the 1760s. He used the continued fraction to show that if x is a rational number (other than 0),
- **Transcription note:** clean mathematical typography

### F42. equation-or-identity · PDF p.216 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
\phi ^{2} -\phi =
```

- **Source transcription:** `φ2-φ =`
- **Context:** which in turn implies that φ2-φ = 1. The roots of
- **Transcription note:** expression appears truncated

### F43. equation-or-identity · PDF p.216 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
\pi /4 =
```

- **Source transcription:** `π/4 =`
- **Context:** then tan x is not. But tan π/4 = 1 (which certainly is
- **Transcription note:** expression appears truncated

### F44. equation-or-identity · PDF p.216 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
5)/2 = 1.618 . . .
```

- **Source transcription:** `5)/2 = 1.618...`
- **Context:** √ then tan x is not. But tan π/4 = 1 (which certainly is this quadratic equation are (1 +
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F45. mathematical-expression · PDF p.216 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
(1 -
```

- **Source transcription:** `(1 -`
- **Context:** rational), so π/4 cannot be. 5)/2 = -0.618.... Since the number we are trying to find is positive, it is the first of these roots: the III.23
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F46. equation-or-identity · PDF p.216 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
5)/2 = -0.618 . . .
```

- **Source transcription:** `5)/2 = -0.618...`
- **Context:** 5)/2 = -0.618.... Since the number we are try-
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F47. equation-or-identity · PDF p.216 · `high`

$$
x^{2} -x -1 = 0,
$$

- **Source transcription:** `x2-x -1 = 0,`
- **Context:** the positive solution of the equation x2-x -1 = 0,
- **Transcription note:** clean mathematical typography


## Theorems, propositions, and theory statements

### T1. Theorem · PDF p.214-216 · `high`

Continued Fractions Keith Ball The Euclidean Algorithm the fundamental theorem of arithmetic [V.14], which states that every integer can be factored into primes in a unique way, has been known since antiquity.

### T2. Theory statement · PDF p.214-216 · `medium`

In doing so, it shows that h can be written in the form am + bn for some pair of integers a, b (not necessarily positive).

### T3. Theory statement · PDF p.214-216 · `medium`

(6) The process guarantees that the last nonzero remainder, 5 in this case, is the highest common factor of m and n.

### T4. Theory statement · PDF p.214-216 · `medium`

On the one hand, the last line shows that 5 is a factor of the previous remainder 20.

### T5. Theory statement · PDF p.214-216 · `medium`

Now the last-butone line shows that 5 is also a factor of the remainder 25 that occurred one step earlier, because 25 is expressed as a combination of 20 and 5.

### T6. Theory statement · PDF p.214-216 · `medium`

On the other hand, the last-but-one line shows that 5 can be written as a combination of 25 and 20 with integer coefficients.

### T7. Theory statement · PDF p.214-216 · `medium`

Since the previous line shows that 20 can be written as a combination of 70 and 25 we can write 5 in terms of 70 and 25: 5 = 25 - 20 = 25 - (70 - 2 × 25) = 3 × 25 - 70.

### T8. Theory statement · PDF p.214-216 · `medium`

This shows that 5 is the highest common factor of 165 and 70 because any factor of 165 and 70 would automatically be a factor of 3 × 165 - 7 × 70: that is, a factor of 5.

### T9. Formula / identity · PDF p.214-216 · `medium`

Continued Fractions for Numbers During the 1500 years following Euclid, it was realized by mathematicians of the Indian and Arabic schools that the application of the Euclidean algorithm to a pair of integers m and n could be encoded in a formula for the ratio m/n.

### T10. Theory statement · PDF p.214-216 · `medium`

Hence φ - 1 = φ, which in turn implies that φ 2 - φ = 1.


## Mathematical concept inventory

- **Keith Ball — Keith Ball** · PDF p.214
- **highest — highest** · PDF p.215
- **continued fraction — continued fraction** · PDF p.215
- **partial quotients — partial 商** · PDF p.215
- **best — best** · PDF p.216
- **polynomial — 多项式** · PDF p.216
- **rational functions — rational 函数** · PDF p.216
- **golden ratio — golden ratio** · PDF p.216
- **the number φ — 数 φ** · PDF p.214

## Expanded source cross-references

### R1. The Exponential and Logarithmic Functions (III.25)

- **Chinese title:** 指数函数与对数函数
- **Graph node:** `concept-exp-log`
- **Occurrences:** 1
- **Evidence PDF pages:** 216
> ics are most easily described using infinite sums. For example, the exponential function [III.25] has the infinite series

### R2. Number Fields (III.63)

- **Chinese title:** 数域
- **Graph node:** `concept-number-fields`
- **Occurrences:** 1
- **Evidence PDF pages:** 216
> century and is closely related to the existence of units in quadratic number fields [III.63]. Continued Fractions for Functions

### R3. The Fundamental Theorem of Arithmetic (V.14)

- **Chinese title:** 算术基本定理
- **Graph node:** `result-fundamental-arithmetic`
- **Occurrences:** 1
- **Evidence PDF pages:** 214
> The Euclidean Algorithm the fundamental theorem of arithmetic [V.14], which states that every integer can be factored into


## Verification boundary

Definition sentences, theory statements, and concept markers come from the PDF text layer; formulae are transcribed from math-font and geometric information. Every item retains a PDF page and confidence flag. Complex matrices, fractions, radicals, scripts, and multiline expressions should still be checked against the source PDF.

<!-- MATH-CONTENT:END -->
