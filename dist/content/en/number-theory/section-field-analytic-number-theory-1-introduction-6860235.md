---
id: section-field-analytic-number-theory-1-introduction-6860235
lang: en
name: Introduction
name_other: 引言
name_cn: 引言
name_en: Introduction
kind: section
kind_label: Source section
branch: number-theory
branch_name: Number Theory
summary: Within “Analytic Number Theory,” this section introduces the setting, motivation, and vocabulary for “Introduction.”
  It is indexed as part of Number Theory and connected to the source hierarchy and every explicit cross-reference detected
  in the book.
summary_cn: 本节围绕“引言”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“解析数论”以及数论知识体系中的位置。
summary_en: Within “Analytic Number Theory,” this section introduces the setting, motivation, and vocabulary for “Introduction.”
  It is indexed as part of Number Theory and connected to the source hierarchy and every explicit cross-reference detected
  in the book.
intuition: ''
objects:
- integer
- prime numbers
- algebraic
- analytic
- good approximations
key_ideas: []
questions:
- Do integer solutions exist?
- How are primes distributed?
- Can local information determine a global solution?
section: IV.2 §1
book_page: 332
book_page_end: 333
pdf_page: 355
pdf_page_end: 356
author: Andrew Granville
status: null
status_cn: null
status_en: null
level: 3
value: 2.45
color: '#facc15'
keywords:
- 引言
- Introduction
- IV.2 §1
- 解析数论
- Analytic Number Theory
- integer
- prime numbers
- algebraic
- analytic
- good approximations
source_synopsis_en: ''
outline: []
parent: field-analytic-number-theory
parent_article: field-analytic-number-theory
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: d9fb648b9355e3246a915ba859dad1a4bd50686255c5e5f4e8ab37d5f8b17b7a
source_character_count: 5319
content_path: en/number-theory/section-field-analytic-number-theory-1-introduction-6860235.md
relations:
- target: field-analytic-number-theory
  type: belongs_to
  label: belongs to
  note: Introduction is a source-section node nested under Analytic Number Theory.
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: field-algebraic-numbers
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Introduction to Algebraic Numbers (IV.1); 1 occurrence(s) are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 356
  count: 1
  evidence_en:
  - in algebraic number theory (which is the main topic of algebraic numbers [IV.1]) one typically considers questions with
    answers that are given by exact formu-
- target: field-computational-number-theory
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Introduction to Computational Number Theory (IV.3); 1 occurrence(s) are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 355
  count: 1
  evidence_en:
  - is a quick way of recognizing them. This last question is discussed in computational number theory [IV.3]; the rest motivate
    the present article.
- target: result-fundamental-arithmetic
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Introduction to The Fundamental Theorem of Arithmetic (V.14); 1 occurrence(s) are
    aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 355
  count: 1
  evidence_en:
  - components are called prime numbers , and the fundamental theorem of arithmetic [V.14] states that every positive integer
    can be written as a product of
math_content_version: 0.5.0
source_catalog_id: section-field-analytic-number-theory-1-introduction-6860235
definition_count: 4
theory_statement_count: 3
formula_count: 19
concept_marker_count: 6
expanded_reference_count: 3
formula_confidence:
  high: 8
  low: 9
  medium: 2
---

# Introduction

> 中文：**引言**

## Overview

Within “Analytic Number Theory,” this section introduces the setting, motivation, and vocabulary for “Introduction.” It is indexed as part of Number Theory and connected to the source hierarchy and every explicit cross-reference detected in the book.

## Knowledge-map coordinates

- Type: **Source section**
- Branch: **Number Theory**
- Source location: **IV.2 §1**
- Printed page: **332**
- PDF page: **355**
- Author: **Andrew Granville**
- Parent article: **Analytic Number Theory** / 解析数论

## Guiding questions

- Do integer solutions exist?
- How are primes distributed?
- Can local information determine a global solution?

## Direct connections

- **belongs to** → **Analytic Number Theory**: Introduction is a source-section node nested under Analytic Number Theory.
- **book cross-reference** → **Algebraic Numbers**: The source explicitly points from Introduction to Algebraic Numbers (1 aggregated occurrence).
- **book cross-reference** → **Computational Number Theory**: The source explicitly points from Introduction to Computational Number Theory (1 aggregated occurrence).
- **book cross-reference** → **Fundamental Theorem of Arithmetic**: The source explicitly points from Introduction to Fundamental Theorem of Arithmetic (1 aggregated occurrence).

## Provenance and scope

This is an original structural synopsis based on the source hierarchy, page coordinates, and explicit cross-references. It is not a reproduction or paragraph-by-paragraph translation of the book.

<!-- MATH-CONTENT:START -->

# Introduction: complete mathematical theory card

> 中文: **Introduction**

## Source and coverage

- **Source location:** IV.2 §1
- **Branch:** number-theory
- **Definition statements:** 4
- **Theory statements:** 3
- **Formulae:** 19
- **Concept markers:** 6
- **Explicit references:** 3

## Rigorous definitions and definitional statements

### D1. prime numbers

- **Chinese term:** 素数
- **Evidence:** PDF p.355-356; confidence `medium`

These components are called prime numbers, and the fundamental theorem of arithmetic [V.14] states that every positive integer can be written as a product of primes in exactly one way.

### D2. ger

- **Chinese term:** ger
- **Evidence:** PDF p.355-356; confidence `medium`

For example, it is known that the equation x 2 + y 2 = n has an integer solution if and only if every prime of the form 4 m + 3 occurs an even number of times in the prime factorization of n.

### D3. ger

- **Chinese term:** ger
- **Evidence:** PDF p.355-356; confidence `medium`

However, as one goes further and further, the primes seem to consist of a smaller and smaller proportion of the positive integers.

### D4. Definition 4

- **Chinese term:** Definition 4
- **Evidence:** PDF p.355-356; confidence `medium`

We write f (x) ∼ g(x) if lim x →∞ f(x)/g(x) = 1; and also f (x) ≈ g(x) when we are being a little less precise, that is, when we want to say that f(x) and g(x) come close when x is sufficiently large, but we cannot be, or do not want to be, more specific about what we mean by “come close.” It is convenient for us to use the notation for sums and for product.


## Formulae and mathematical expressions

Formulae are transcribed from the PDF math fonts, script positions, and layout into Markdown LaTeX. Each item retains its Unicode source transcription, page, and confidence; `low` and `medium` items should be checked against the source page. Formula candidates that are incomplete or contain mixed prose are retained as plain-text source fragments instead of being sent to the math renderer.

### F1. equation-or-identity · PDF p.355 · `high`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
= 5^{2}\times 7^{2}\times 13.
```

- **Source transcription:** `= 52×72×13.`
- **Context:** posed further: it is 49×13. That is, 15 925 = 52×72×13.
- **Transcription note:** clean mathematical typography

### F2. equation-or-identity · PDF p.355 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
a^{2} + b^{2} =
```

- **Source transcription:** `a2+ b2=`
- **Context:** integers a and b such that a2+ b2= 13, then we can
- **Transcription note:** expression appears truncated

### F3. equation-or-identity · PDF p.355 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
+^{2}3^{2} =
```

- **Source transcription:** `2+32=`
- **Context:** b = 3 works, since 22+32= 13. Multiplying these num-
- **Transcription note:** expression appears truncated

### F4. equation-or-identity · PDF p.355 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
+^{2} 105^{2} =
```

- **Source transcription:** `2+ 1052=`
- **Context:** bers by 35, we obtain the solution 702+ 1052= 15 925
- **Transcription note:** expression appears truncated

### F5. equation-or-identity · PDF p.355 · `high`

$$
x^{2}+y^{2} = n
$$

- **Source transcription:** `x2+y2= n`
- **Context:** example, it is known that the equation x2+y2= n has
- **Transcription note:** clean mathematical typography

### F6. equation-or-identity · PDF p.355 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
x^{2} + y^{2} =
```

- **Source transcription:** `x2+ y2=`
- **Context:** no integer solutions to the equation x2+ y2= 13 475,
- **Transcription note:** expression appears truncated

### F7. equation-or-identity · PDF p.355 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
= 5^{2} \times 7^{2} \times
```

- **Source transcription:** `= 52× 72×`
- **Context:** since 13 475 = 52× 72× 11, and 11 appears an odd
- **Transcription note:** expression appears truncated

### F8. equation-or-identity · PDF p.356 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
x_{1} = 2, x_{2} = 3, and x_{k + 1} = x_{1}x_{2} \cdot \cdot \cdot x_{k} +
```

- **Source transcription:** `x1 = 2, x2 = 3, and xk+1 = x1x2 · · · xk +`
- **Context:** ble to correct this deficiency by defining the sequence this article, one looks for good approximations. For the sort of quantity that one estimates in analytic numk ⩾2. Then each xk must contain at least one prime
- **Transcription note:** expression appears truncated

### F9. mathematical-expression · PDF p.356 · `high`

$$
x_{ℓ} -1,
$$

- **Source transcription:** `xℓ-1,`
- **Context:** since if k < ℓ, then qk divides xk which divides xℓ-1,
- **Transcription note:** clean mathematical typography

### F10. equation-or-identity · PDF p.356 · `high`

$$
g(x) = x^{2}
$$

- **Source transcription:** `g(x) = x2`
- **Context:** the function g(x) = x2quite well. In general, if we
- **Transcription note:** clean mathematical typography

### F11. mathematical-expression · PDF p.356 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
{p^{a 1}
```

- **Source transcription:** `{pa1`
- **Context:** those are the only primes, is the set {pa1
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F12. inequality · PDF p.356 · `high`

$$
|f(x)| \le cg(x)
$$

- **Source transcription:** `|f(x)| ⩽cg(x)`
- **Context:** can find a constant c such that |f(x)| ⩽cg(x) for
- **Transcription note:** clean mathematical typography

### F13. equation-or-identity · PDF p.356 · `high`

$$
f(x) = O(g(x))
$$

- **Source transcription:** `f(x) = O(g(x))`
- **Context:** every x, then we write f(x) = O(g(x)). A typical usage
- **Transcription note:** clean mathematical typography

### F14. inequality · PDF p.356 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
a_{1}, a_{2}, . . . , a_{k} \ge 0}
```

- **Source transcription:** `a1, a2,..., ak ⩾0}`
- **Context:** a1, a2,..., ak ⩾0}. But, as Euler observed, this implies
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F15. mathematical-expression · PDF p.356 · `high`

$$
x + O(1)
$$

- **Source transcription:** `x + O(1)`
- **Context:** factors of an integer up to x is log log x + O(1)”; in
- **Transcription note:** clean mathematical typography

### F16. inequality · PDF p.356 · `high`

$$
x| \le c
$$

- **Source transcription:** `x| ⩽c`
- **Context:** that |the average -log log x| ⩽c once x is sufficiently
- **Transcription note:** clean mathematical typography

### F17. mathematical-expression · PDF p.356 · `medium`

$$
f (x) ∼g(x)
$$

- **Source transcription:** `f (x) ∼g(x)`
- **Context:** large. n a positive integer also f (x) ≈g(x) when we are being a little less precise, =
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F18. equation-or-identity · PDF p.356 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
f(x)/g(x)_{x \to \infty} =
```

- **Source transcription:** `x→∞f(x)/g(x) =`
- **Context:** large. n a positive integer also f (x) ≈g(x) when we are being a little less precise, =
- **Transcription note:** expression appears truncated

### F19. mathematical-expression · PDF p.356 · `medium`

$$
f (x) \approx g(x)
$$

- **Source transcription:** `f (x) ≈g(x)`
- **Context:** also f (x) ≈g(x) when we are being a little less precise,
- **Transcription note:** fragment, residual prose, or long multi-line expression


## Theorems, propositions, and theory statements

### T1. Theorem · PDF p.355-356 · `high`

These components are called prime numbers, and the fundamental theorem of arithmetic [V.14] states that every positive integer can be written as a product of primes in exactly one way.

### T2. Formula / identity · PDF p.355-356 · `medium`

They also seem to come in a somewhat irregular pattern, which raises the question of whether there is any formula that describes all of them.

### T3. Formula / identity · PDF p.355-356 · `medium`

For the sort of quantity that one estimates in analytic number theory, one does not expect an exact formula to exist, except perhaps one of a rather artificial and unilluminating kind.


## Mathematical concept inventory

- **inte- — inte** · PDF p.355
- **ger — ger** · PDF p.355
- **prime numbers — 素数** · PDF p.355
- **algebraic — 代数** · PDF p.355
- **analytic — 解析** · PDF p.355
- **good approximations — 良好近似** · PDF p.356

## Expanded source cross-references

### R1. Algebraic Numbers (IV.1)

- **Chinese title:** 代数数论
- **Graph node:** `field-algebraic-numbers`
- **Occurrences:** 1
- **Evidence PDF pages:** 356
> in algebraic number theory (which is the main topic of algebraic numbers [IV.1]) one typically considers questions with answers that are given by exact formu-

### R2. Computational Number Theory (IV.3)

- **Chinese title:** 计算数论
- **Graph node:** `field-computational-number-theory`
- **Occurrences:** 1
- **Evidence PDF pages:** 355
> is a quick way of recognizing them. This last question is discussed in computational number theory [IV.3]; the rest motivate the present article.

### R3. The Fundamental Theorem of Arithmetic (V.14)

- **Chinese title:** 算术基本定理
- **Graph node:** `result-fundamental-arithmetic`
- **Occurrences:** 1
- **Evidence PDF pages:** 355
> components are called prime numbers, and the fundamental theorem of arithmetic [V.14] states that every positive integer can be written as a product of


## Verification boundary

Definition sentences, theory statements, and concept markers come from the PDF text layer; formulae are transcribed from math-font and geometric information. Every item retains a PDF page and confidence flag. Complex matrices, fractions, radicals, scripts, and multiline expressions should still be checked against the source PDF.

<!-- MATH-CONTENT:END -->
