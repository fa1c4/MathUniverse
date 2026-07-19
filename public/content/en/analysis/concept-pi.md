---
id: concept-pi
lang: en
name: Pi
name_other: 圆周率 π
name_cn: 圆周率 π
name_en: Pi
kind: concept
kind_label: Mathematical concept
branch: analysis
branch_name: Analysis
summary: Pi is presented as a central concept associated with Analysis. The knowledge card records its mathematical role,
  motivating questions, representative structure, and links to neighboring topics.
summary_cn: 圆周长与直径之比，也是分析、几何、概率和数论中反复出现的常数。
summary_en: Pi is presented as a central concept associated with Analysis. The knowledge card records its mathematical role,
  motivating questions, representative structure, and links to neighboring topics.
intuition: ''
objects:
- rotationally invariant
- not
- normal
- to base
- total number
- its n th Fourier coefficient a n by the formula π f(x) e i nx d x
key_ideas: []
questions:
- Does a limit exist?
- Can error be controlled?
- What does the spectrum of a function or operator reveal?
section: III.70
book_page: 261
book_page_end: 263
pdf_page: 284
pdf_page_end: 286
author: null
status: null
status_cn: null
status_en: null
level: 2
value: 3.2
color: '#fb7185'
keywords:
- 圆周率 π
- Pi
- III.70
- 分析
- Analysis
- rotationally invariant
- not
- normal
- to base
- total number
- its n th Fourier coefficient a n by the formula π f(x) e i nx d x
source_synopsis_en: Pi is presented as a central concept associated with Analysis. The knowledge card records its mathematical
  role, motivating questions, representative structure, and links to neighboring topics.
outline: []
parent: null
parent_article: null
content_status: deep-source-theory-card
translation_quality: curated
source_kind: null
source_sha256: 6ffe2c1a9a9370b7fe261424483f88aa38140ff52e330597986f702c9ab29066
source_character_count: null
content_path: en/analysis/concept-pi.md
relations:
- target: branch-analysis
  type: belongs_to
  label: belongs to
  note: Pi belongs to Analysis.
  directed: true
  weight: 0.55
  hidden: true
  layer: curated
- target: concept-fourier-transform
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Pi to The Fourier Transform (III.27); 1 occurrence(s) are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 284
  count: 1
  evidence_en:
  - 'the same quantity. In this case, one can use a basic fact from fourier analysis [III.27], known as Plancherel’s identity
    , which states the following. If f : R → C is a'
- target: concept-irrational-transcendental
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Pi to Irrational and Transcendental Numbers (III.41); 1 occurrence(s) are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 285
  count: 1
  evidence_en:
  - 'maticians is that a number as natural as π turns out to be irrational , and also transcendental [III.41]. However, this
    is not surprising at all: the defining prop-'
- target: section-method-experimental-math-7-the-computation-of-d35bea8
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Pi to The Computation of π (VIII.5 §7); 1 occurrence(s) are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 285
  count: 1
  evidence_en:
  - 'is 8. (See mathematics: an experimental science [VIII.5 §7] for a further discussion of this formula.) A fact that seems
    paradoxical to many nonmathe-'
- target: section-concept-probability-distributions-5-the-normal-distribution-and-the-central-limit-th-f28336a
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Pi to The Normal Distribution and the Central Limit Theorem (III.71 §5); 1 occurrence(s)
    are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 285
  count: 1
  evidence_en:
  - front of e - x 2 / 2 to make it into the famous normal distribution [III.71 §5]. (Why should π come into it? One can give
    several reasons. One is that the function
- target: concept-trigonometric-functions
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Pi to Trigonometric Functions (III.92); 1 occurrence(s) are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 285
  count: 1
  evidence_en:
  - sin x = 0. (For more on sin x , see trigonometric functions [III.92].) d x
math_content_version: 0.5.0
source_catalog_id: concept-pi
definition_count: 2
theory_statement_count: 11
formula_count: 34
concept_marker_count: 6
expanded_reference_count: 5
formula_confidence:
  high: 28
  medium: 2
  low: 4
---

# Pi

> 中文：**圆周率 π**

## Overview

Pi is presented as a central concept associated with Analysis. The knowledge card records its mathematical role, motivating questions, representative structure, and links to neighboring topics.

## Knowledge-map coordinates

- Type: **Mathematical concept**
- Branch: **Analysis**
- Source location: **III.70**
- Printed page: **261**
- PDF page: **284**

## Guiding questions

- Does a limit exist?
- Can error be controlled?
- What does the spectrum of a function or operator reveal?

## Direct connections

- **belongs to** → **Analysis**: Pi belongs to Analysis.
- **book cross-reference** → **Fourier Transform**: The source explicitly points from Pi to Fourier Transform (1 aggregated occurrence).
- **book cross-reference** → **Irrational and Transcendental Numbers**: The source explicitly points from Pi to Irrational and Transcendental Numbers (1 aggregated occurrence).
- **book cross-reference** → **The Computation of π**: The source explicitly points from Pi to The Computation of π (1 aggregated occurrence).
- **book cross-reference** → **The Normal Distribution and the Central Limit Theorem**: The source explicitly points from Pi to The Normal Distribution and the Central Limit Theorem (1 aggregated occurrence).
- **book cross-reference** → **Trigonometric Functions**: The source explicitly points from Pi to Trigonometric Functions (1 aggregated occurrence).

## Provenance and scope

This is an original structural synopsis based on the source hierarchy, page coordinates, and explicit cross-references. It is not a reproduction or paragraph-by-paragraph translation of the book.

<!-- MATH-CONTENT:START -->

# π: complete mathematical theory card

> 中文: **圆周率 π**

## Source and coverage

- **Source location:** III.70
- **Branch:** analysis
- **Definition statements:** 2
- **Theory statements:** 11
- **Formulae:** 34
- **Concept markers:** 6
- **Explicit references:** 5

## Rigorous definitions and definitional statements

### D1. not

- **Chinese term:** 非
- **Evidence:** PDF p.284-286; confidence `medium`

(As it happens, 32 is conjectured to be an important critical exponent in statistical physics, which means that it can be singled out as an interesting number, though still nothing like as fundamental as 2.) Everybody agrees that π is one of the most important numbers in mathematics, and it is easy to justify this assessment by the criterion of the previous paragraph, because π has an abundance of properties—so many that when π appears unexpectedly in a calculation, one is not unduly surprised.

### D2. its n th Fourier coefficient a n by the formula π f(x) e i nx d x

- **Chinese term:** N th Fourier coefficient N 公式 π f(x) e i nx D x
- **Evidence:** PDF p.284-286; confidence `medium`

If f : R → C is a periodic function with period 2 π, and for every integer n (positive or negative) we define its n th Fourier coefficient a n by the formula π f(x) e i nx d x, a n = 2 π - π then π ∞ ∑ | f(x) | 2 d x = | a n | 2.


## Formulae and mathematical expressions

Formulae are transcribed from the PDF math fonts, script positions, and layout into Markdown LaTeX. Each item retains its Unicode source transcription, page, and confidence; `low` and `medium` items should be checked against the source page. Formula candidates that are incomplete or contain mixed prose are retained as plain-text source fragments instead of being sent to the math renderer.

### F1. equation-or-identity · PDF p.284 · `high`

$$
25+ \cdot \cdot \cdot = \pi ^{2}
$$

- **Source transcription:** `25+ · · · = π2`
- **Context:** ∞ \sum 4+ 1 9+ 1
- **Transcription note:** clean mathematical typography

### F2. mathematical-expression · PDF p.284 · `high`

$$
16+ 1
$$

- **Source transcription:** `16+ 1`
- **Context:** 16+ 1
- **Transcription note:** clean mathematical typography

### F3. equation-or-identity · PDF p.284 · `high`

$$
n_{n = 1 2} = 1 + 1
$$

- **Source transcription:** `n=1n2 = 1 + 1`
- **Context:** 9+ 1 16+ 1
- **Transcription note:** clean mathematical typography

### F4. mathematical-expression · PDF p.285 · `medium`

$$
9-\cdot \cdot \cdot
$$

- **Source transcription:** `9-· · ·`
- **Context:**. 4= ∞ √
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F5. equation-or-identity · PDF p.285 · `high`

$$
a_{n} =_{- \pi} f(x)e^{i nx} dx,
$$

- **Source transcription:** `an =-πf(x)einxdx,`
- **Context:** coefficient an by the formula π then
- **Transcription note:** clean mathematical typography

### F6. equation-or-identity · PDF p.285 · `high`

$$
2\pi =_{-\infty}^{- x 2 / 2} dx.
$$

- **Source transcription:** `2π =-∞-x2/2dx.`
- **Context:** ∞ √ \sum
- **Transcription note:** clean mathematical typography

### F7. equation-or-identity · PDF p.285 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
|f(x)|^{2}dx =
```

- **Source transcription:** `|f(x)|2dx =`
- **Context:** ∞ \sum |an|2. 2π
- **Transcription note:** expression appears truncated

### F8. mathematical-expression · PDF p.285 · `high`

$$
|a_{n}|^{2}.
$$

- **Source transcription:** `|an|2.`
- **Context:** \sum |f(x)|2dx = 2π -π
- **Transcription note:** clean mathematical typography

### F9. mathematical-expression · PDF p.285 · `high`

$$
8k + 1-8k + 4
$$

- **Source transcription:** `8k + 1-8k + 4`
- **Context:** \sum (vi) π = k=0.
- **Transcription note:** clean mathematical typography

### F10. equation-or-identity · PDF p.285 · `high`

$$
n=-\infty
$$

- **Source transcription:** `n=-∞`
- **Context:** 2π -π If you now take as f the function that is 1 whenever x is between (2n -1
- **Transcription note:** clean mathematical typography

### F11. equation-or-identity · PDF p.285 · `high`

$$
k=0
$$

- **Source transcription:** `k=0`
- **Context:** 16k 8k + 4. 8k + 5-
- **Transcription note:** clean mathematical typography

### F12. mathematical-expression · PDF p.285 · `high`

$$
8k + 5-8k + 6
$$

- **Source transcription:** `8k + 5-8k + 6`
- **Context:** k=0. The integrals on the right-hand sides of the second and third properties above are expressions for half
- **Transcription note:** clean mathematical typography

### F13. mathematical-expression · PDF p.285 · `high`

$$
)\pi _{2} \text{and} (2n + 1
$$

- **Source transcription:** `2)π and (2n + 1`
- **Context:** If you now take as f the function that is 1 whenever x is between (2n -1 2)π for some integer n, and 0 otherwise, then you find that the left-hand side
- **Transcription note:** clean mathematical typography

### F14. mathematical-expression · PDF p.285 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
(2n -^{1}
```

- **Source transcription:** `(2n -1`
- **Context:** n=-∞ If you now take as f the function that is 1 whenever x 2)π and (2n + 1 2)π for some integer
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F15. equation-or-identity · PDF p.285 · `high`

$$
|a_{0}|^{2} =^{1}
$$

- **Source transcription:** `|a0|2=1`
- **Context:** works out as1 2. You also find, after a small calculation, and that |an|2= 0 whenever n is even and nonzero. Therefore,
- **Transcription note:** clean mathematical typography

### F16. equation-or-identity · PDF p.285 · `high`

$$
|a_{n}|^{2} = 1/(\pi n)^{2} when n
$$

- **Source transcription:** `|an|2= 1/(πn)2when n`
- **Context:** works out as1 2. You also find, after a small calculation, and that |an|2= 0 whenever n is even and nonzero. Therefore,
- **Transcription note:** clean mathematical typography

### F17. equation-or-identity · PDF p.285 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
|a_{n}|^{2} =
```

- **Source transcription:** `|an|2=`
- **Context:** and that |an|2= 0 whenever n is even and nonzero.
- **Transcription note:** expression appears truncated

### F18. equation-or-identity · PDF p.285 · `high`

$$
n^{2} = (-n)^{2}
$$

- **Source transcription:** `n2= (-n)2`
- **Context:** Bearing in mind that n2= (-n)2, we can deduce easily
- **Transcription note:** clean mathematical typography

### F19. mathematical-expression · PDF p.285 · `high`

$$
-x^{2}/2
$$

- **Source transcription:** `-x2/2`
- **Context:** front of e-x2/2to make it into the famous normal
- **Transcription note:** clean mathematical typography

### F20. equation-or-identity · PDF p.285 · `high`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
= 1 +1
```

- **Source transcription:** `= 1 +1`
- **Context:** that π2 32 + 1 52 + 1
- **Transcription note:** clean mathematical typography

### F21. mathematical-expression · PDF p.285 · `high`

$$
3_{2} + 1
$$

- **Source transcription:** `32 + 1`
- **Context:** 32 + 1
- **Transcription note:** clean mathematical typography

### F22. mathematical-expression · PDF p.285 · `high`

$$
5_{2} + 1
$$

- **Source transcription:** `52 + 1`
- **Context:** 52 + 1
- **Transcription note:** clean mathematical typography

### F23. mathematical-expression · PDF p.285 · `high`

$$
7_{2} + \cdot \cdot \cdot.
$$

- **Source transcription:** `72 + · · ·.`
- **Context:** 32 + 1 52 + 1 This closely resembles the identity we were trying to prove, which we can get by noticing that the right-hand
- **Transcription note:** clean mathematical typography

### F24. mathematical-expression · PDF p.285 · `high`

$$
-(x^{2}+y^{2})/2
$$

- **Source transcription:** `-(x2+y2)/2`
- **Context:** function f(x, y) = e-(x2+y2)/2is rotationally invariant,
- **Transcription note:** clean mathematical typography

### F25. equation-or-identity · PDF p.285 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
f(x, y) =
```

- **Source transcription:** `f(x, y) =`
- **Context:** function f(x, y) = e-(x2+y2)/2is rotationally invariant,
- **Transcription note:** expression appears truncated

### F26. mathematical-expression · PDF p.285 · `high`

$$
1_{n}/n^{2} -_{n} 1/(2n)^{2}
$$

- **Source transcription:** `n1/n2 -n1/(2n)2`
- **Context:** This closely resembles the identity we were trying to prove, which we can get by noticing that the right-hand n1/n2. Therefore, quarters of
- **Transcription note:** clean mathematical typography

### F27. equation-or-identity · PDF p.285 · `high`

$$
1_{n}/n^{2} = \pi ^{2}/6.
$$

- **Source transcription:** `n1/n2 = π2/6.`
- **Context:** This closely resembles the identity we were trying to prove, which we can get by noticing that the right-hand n1/n2. Therefore, quarters of
- **Transcription note:** clean mathematical typography

### F28. mathematical-expression · PDF p.285 · `high`

$$
1_{n}/n^{2}
$$

- **Source transcription:** `n1/n2`
- **Context:** side is equal to n1/n2 = π2/6. quarters of Now we have a reason for the appearance of π: it
- **Transcription note:** clean mathematical typography

### F29. mathematical-expression · PDF p.285 · `high`

$$
/16^{k}
$$

- **Source transcription:** `/16k`
- **Context:** The presence of the factor 1/16kleads to a way of calcu-
- **Transcription note:** clean mathematical typography

### F30. mathematical-expression · PDF p.285 · `high`

$$
+ x^{5}
$$

- **Source transcription:** `+ x5`
- **Context:** the power series x -x3 5!-· · ·. Then π is the smallest positive number x such that
- **Transcription note:** clean mathematical typography

### F31. definition · PDF p.285 · `high`

$$
x -x^{3}
$$

- **Source transcription:** `x -x3`
- **Context:** (i) Define a function sin x to be equal to the sum of the power series 3!+ x5 5!-· · ·.
- **Transcription note:** clean mathematical typography

### F32. mathematical-expression · PDF p.285 · `medium`

$$
-\cdot \cdot \cdot.
$$

- **Source transcription:** `-· · ·.`
- **Context:** x -x3 3!+ x5 Then π is the smallest positive number x such that sin x = 0. (For more on sin x, see trigonometric
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F33. mathematical-expression · PDF p.285 · `high`

$$
1 -x^{2}.
$$

- **Source transcription:** `1 -x2.`
- **Context:** √ (ii) π = -1 \int
- **Transcription note:** clean mathematical typography

### F34. mathematical-expression · PDF p.285 · `high`

$$
1 -x^{2} dx.
$$

- **Source transcription:** `1 -x2dx.`
- **Context:** \int (iii)π 2= -1
- **Transcription note:** clean mathematical typography


## Theorems, propositions, and theory statements

### T1. Conjecture · PDF p.284-286 · `medium`

(As it happens, 32 is conjectured to be an important critical exponent in statistical physics, which means that it can be singled out as an interesting number, though still nothing like as fundamental as 2.) Everybody agrees that π is one of the most important numbers in mathematics, and it is easy to justify this assessment by the criterion of the previous paragraph, because π has an abundance of properties—so many that when π appears unexpectedly in a calculation, one is not unduly surprised.

### T2. Theorem · PDF p.284-286 · `high`

For example, the following is a famous theorem of euler [VI.19]: ∞ ∑ 25 + · · · = π 2 4 + 1 9 + 1 16 + 1 n 2 = 1 + 1 6. n = 1 What on earth, one might wonder, has π to do with adding up reciprocals of squares?

### T3. Theory statement · PDF p.284-286 · `medium`

This is a perfectly legitimate question, but the idea that there could in principle be a connection is not, to an experienced mathematician, a surprise.

### T4. Formula / identity · PDF p.284-286 · `medium`

A very common way to prove mathematical identities is to show that the two sides of the identity are different ways of evaluating the same quantity.

### T5. Formula / identity · PDF p.284-286 · `medium`

In this case, one can use a basic fact from fourier analysis [III.27], known as Plancherel’s identity, which states the following.

### T6. Formula / identity · PDF p.284-286 · `medium`

If f : R → C is a periodic function with period 2 π, and for every integer n (positive or negative) we define its n th Fourier coefficient a n by the formula π f(x) e i nx d x, a n = 2 π - π then π ∞ ∑ | f(x) | 2 d x = | a n | 2.

### T7. Formula / identity · PDF p.284-286 · `medium`

This closely resembles the identity we were trying to prove, which we can get by noticing that the right-hand n 1 /n 2 - n 1 /(2 n) 2, which is three side is equal to n 1 /n 2 = π 2 / 6. n 1 /n 2.

### T8. Formula / identity · PDF p.284-286 · `medium`

Therefore, quarters of Now we have a reason for the appearance of π : it comes up in the formula for the Fourier coefficients.

### T9. Formula / identity · PDF p.284-286 · `medium`

Another fundamental property of e - x 2 / 2 is that the function f(x, y) = e - (x 2 + y 2)/ 2 is rotationally invariant, and rotations involve circles, which involve π.) The last formula above is a remarkable recent discovery of David Bailey, Peter Borwein, and Simon Plouffe.

### T10. Formula / identity · PDF p.284-286 · `medium`

(See mathematics: an experimental science [VIII.5 §7] for a further discussion of this formula.) A fact that seems paradoxical to many nonmathematicians is that a number as natural as π turns out to be irrational, and also transcendental [III.41].

### T11. Conjecture · PDF p.284-286 · `high`

However, this conjecture seems to be very hard, and it has not even been proved that the decimal expansion of π contains all the digits from 0 to 9 infinitely often.


## Mathematical concept inventory

- **rotationally invariant — rotationally invariant** · PDF p.285
- **not — 非** · PDF p.285
- **normal — 正态** · PDF p.285
- **to base — base** · PDF p.285
- **total number — total 数** · PDF p.286
- **its n th Fourier coefficient a n by the formula π f(x) e i nx d x — N th Fourier coefficient N 公式 π f(x) e i nx D x** · PDF p.284

## Expanded source cross-references

### R1. The Fourier Transform (III.27)

- **Chinese title:** 傅里叶变换
- **Graph node:** `concept-fourier-transform`
- **Occurrences:** 1
- **Evidence PDF pages:** 284
> the same quantity. In this case, one can use a basic fact from fourier analysis [III.27], known as Plancherel’s identity, which states the following. If f : R → C is a

### R2. Irrational and Transcendental Numbers (III.41)

- **Chinese title:** 无理数与超越数
- **Graph node:** `concept-irrational-transcendental`
- **Occurrences:** 1
- **Evidence PDF pages:** 285
> maticians is that a number as natural as π turns out to be irrational, and also transcendental [III.41]. However, this is not surprising at all: the defining prop-

### R3. The Normal Distribution and the Central Limit Theorem (III.71 §5)

- **Chinese title:** The Normal Distribution and the Central Limit Theorem
- **Graph node:** `section-concept-probability-distributions-5-the-normal-distribution-and-the-central-limit-th-f28336a`
- **Occurrences:** 1
- **Evidence PDF pages:** 285
> front of e - x 2 / 2 to make it into the famous normal distribution [III.71 §5]. (Why should π come into it? One can give several reasons. One is that the function

### R4. Trigonometric Functions (III.92)

- **Chinese title:** 三角函数
- **Graph node:** `concept-trigonometric-functions`
- **Occurrences:** 1
- **Evidence PDF pages:** 285
> sin x = 0. (For more on sin x, see trigonometric functions [III.92].) d x

### R5. The Computation of π (VIII.5 §7)

- **Chinese title:** The Computation of π
- **Graph node:** `section-method-experimental-math-7-the-computation-of-d35bea8`
- **Occurrences:** 1
- **Evidence PDF pages:** 285
> is 8. (See mathematics: an experimental science [VIII.5 §7] for a further discussion of this formula.) A fact that seems paradoxical to many nonmathe-


## Verification boundary

Definition sentences, theory statements, and concept markers come from the PDF text layer; formulae are transcribed from math-font and geometric information. Every item retains a PDF page and confidence flag. Complex matrices, fractions, radicals, scripts, and multiline expressions should still be checked against the source PDF.

<!-- MATH-CONTENT:END -->
