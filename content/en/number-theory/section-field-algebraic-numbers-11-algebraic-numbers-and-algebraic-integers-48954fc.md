---
id: section-field-algebraic-numbers-11-algebraic-numbers-and-algebraic-integers-48954fc
lang: en
name: Algebraic Numbers and Algebraic Integers
name_other: 代数数与代数整数
name_cn: 代数数与代数整数
name_en: Algebraic Numbers and Algebraic Integers
kind: section
kind_label: Source section
branch: number-theory
branch_name: Number Theory
summary: Within “Algebraic Numbers,” this section develops the topic's definitions, questions, examples, and conceptual relationships
  for “Algebraic Numbers and Algebraic Integers.” It is indexed as part of Number Theory and connected to the source hierarchy
  and every explicit cross-reference detected in the book.
summary_cn: 本节围绕“代数数与代数整数”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“代数数论”以及数论知识体系中的位置。
summary_en: Within “Algebraic Numbers,” this section develops the topic's definitions, questions, examples, and conceptual
  relationships for “Algebraic Numbers and Algebraic Integers.” It is indexed as part of Number Theory and connected to the
  source hierarchy and every explicit cross-reference detected in the book.
intuition: ''
objects:
- remain prime
- split
- monic
- root
- algebraic number
- algebraic
- integer
key_ideas: []
questions:
- Do integer solutions exist?
- How are primes distributed?
- Can local information determine a global solution?
section: IV.1 §11
book_page: 325
book_page_end: 326
pdf_page: 348
pdf_page_end: 349
author: Barry Mazur
status: null
status_cn: null
status_en: null
level: 3
value: 2.45
color: '#facc15'
keywords:
- 代数数与代数整数
- Algebraic Numbers and Algebraic Integers
- IV.1 §11
- 代数数论
- Algebraic Numbers
- remain prime
- split
- monic
- root
- algebraic number
- algebraic
- integer
source_synopsis_en: ''
outline: []
parent: field-algebraic-numbers
parent_article: field-algebraic-numbers
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: a792163c3699924b43fa303509e88177b32f2ab68693fce91b36ccbda48770dc
source_character_count: 2701
content_path: en/number-theory/section-field-algebraic-numbers-11-algebraic-numbers-and-algebraic-integers-48954fc.md
relations:
- target: field-algebraic-numbers
  type: belongs_to
  label: belongs to
  note: Algebraic Numbers and Algebraic Integers is a source-section node nested under Algebraic Numbers.
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: result-fundamental-algebra
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Algebraic Numbers and Algebraic Integers to The Fundamental Theorem of Algebra (V.13);
    1 occurrence(s) are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 349
  count: 1
  evidence_en:
  - we say that Θ is a root of the polynomial P(X) . the fundamental theorem of algebra [V.13], initially proved by Gauss,
    guarantees that any such polyno-
math_content_version: 0.5.0
source_catalog_id: section-field-algebraic-numbers-11-algebraic-numbers-and-algebraic-integers-48954fc
definition_count: 4
theory_statement_count: 3
formula_count: 8
concept_marker_count: 8
expanded_reference_count: 1
formula_confidence:
  high: 6
  low: 2
---

# Algebraic Numbers and Algebraic Integers

> 中文：**代数数与代数整数**

## Overview

Within “Algebraic Numbers,” this section develops the topic's definitions, questions, examples, and conceptual relationships for “Algebraic Numbers and Algebraic Integers.” It is indexed as part of Number Theory and connected to the source hierarchy and every explicit cross-reference detected in the book.

## Knowledge-map coordinates

- Type: **Source section**
- Branch: **Number Theory**
- Source location: **IV.1 §11**
- Printed page: **325**
- PDF page: **348**
- Author: **Barry Mazur**
- Parent article: **Algebraic Numbers** / 代数数论

## Guiding questions

- Do integer solutions exist?
- How are primes distributed?
- Can local information determine a global solution?

## Direct connections

- **belongs to** → **Algebraic Numbers**: Algebraic Numbers and Algebraic Integers is a source-section node nested under Algebraic Numbers.
- **book cross-reference** → **Fundamental Theorem of Algebra**: The source explicitly points from Algebraic Numbers and Algebraic Integers to Fundamental Theorem of Algebra (1 aggregated occurrence).

## Provenance and scope

This is an original structural synopsis based on the source hierarchy, page coordinates, and explicit cross-references. It is not a reproduction or paragraph-by-paragraph translation of the book.

<!-- MATH-CONTENT:START -->

# Algebraic Numbers and Algebraic Integers: complete mathematical theory card

> 中文: **Algebraic Numbers and Algebraic Integers**

## Source and coverage

- **Source location:** IV.1 §11
- **Branch:** number-theory
- **Definition statements:** 4
- **Theory statements:** 3
- **Formulae:** 8
- **Concept markers:** 8
- **Explicit references:** 1

## Rigorous definitions and definitional statements

### D1. monic

- **Chinese term:** monic
- **Evidence:** PDF p.348-349; confidence `medium`

By a monic polynomial, we mean a polynomial of the form P(X) = X n + a 1 X n - 1 + · · · + a n - 1 X + a n, i.e., a polynomial of degree n such that the coefficient of X n is 1.

### D2. root

- **Chinese term:** 根
- **Evidence:** PDF p.348-349; confidence `medium`

If P(X) = X n + a 1 X n - 1 + · · · + a n - 1 X + a n is such a polynomial, and if Θ is a complex number such that P(Θ) = 0, or, equivalently, if Θ satisfies the polynomial equation Θ n + a 1 Θ n - 1 + · · · + a n - 1 Θ + a n = 0, we say that Θ is a root of the polynomial P(X). the fundamental theorem of algebra [V.13], initially proved by Gauss, guarantees that any such polynomial of degree n factors into a product of n linear polynomials.

### D3. braic number

- **Chinese term:** braic 数
- **Evidence:** PDF p.348-349; confidence `high`

If Θ is a root of such a polynomial P(X) = X n + a 1 X n - 1 +· · ·+ a n - 1 X + a n and if in addition the coefficients a i are rational numbers, then Θ is called an algebraic number.

### D4. algebraic

- **Chinese term:** 代数
- **Evidence:** PDF p.348-349; confidence `high`

Branches of Mathematics but are in fact integers, then Θ is called an algebraic integer.


## Formulae and mathematical expressions

Formulae are transcribed from the PDF math fonts, script positions, and layout into Markdown LaTeX. Each item retains its Unicode source transcription, page, and confidence; `low` and `medium` items should be checked against the source page. Formula candidates that are incomplete or contain mixed prose are retained as plain-text source fragments instead of being sent to the math renderer.

### F1. mathematical-expression · PDF p.349 · `high`

$$
j(\tau _{- 23} )
$$

- **Source transcription:** `j(τ-23)`
- **Context:** number j(τ-23) is a root of the monic polynomial
- **Transcription note:** clean mathematical typography

### F2. mathematical-expression · PDF p.349 · `high`

$$
X^{3} + 3 491 750X^{2} -5 151 296 875+ 12 771 880 859 375X.
$$

- **Source transcription:** `X3+ 3 491 750X2-5 151 296 875+ 12 771 880 859 375X.`
- **Context:** a (random) particular case of that theorem, the complex number j(τ-23) is a root of the monic polynomial An exercise: show that any algebraic number can be expressed as an algebraic integer divided by an ordi-
- **Transcription note:** clean mathematical typography

### F3. equation-or-identity · PDF p.349 · `high`

$$
P(X) = X^{n} + a_{1}X^{n - 1} + \cdot \cdot \cdot + a_{n - 1} X + a_{n},
$$

- **Source transcription:** `P(X) = Xn+ a1Xn-1+ · · · + an-1X + an,`
- **Context:** By a monic polynomial, we mean a polynomial of the form i.e., a polynomial of degree n such that the coefficient of Xnis 1. In general, the other coefficients are just
- **Transcription note:** clean mathematical typography

### F4. equation-or-identity · PDF p.349 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
P(X) = X^{n} +
```

- **Source transcription:** `P(X) = Xn+`
- **Context:** assumed to be complex numbers. If P(X) = Xn+
- **Transcription note:** expression appears truncated

### F5. mathematical-expression · PDF p.349 · `high`

$$
a_{1}X^{n - 1} + \cdot \cdot \cdot + a_{n - 1} X + a_{n}
$$

- **Source transcription:** `a1Xn-1+ · · · + an-1X + an`
- **Context:** of Xnis 1. In general, the other coefficients are just assumed to be complex numbers. If P(X) = Xn+ if Θ is a complex number such that P(Θ) = 0, or, equivalently, if Θ satisfies the polynomial equation
- **Transcription note:** clean mathematical typography

### F6. equation-or-identity · PDF p.349 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
P(Θ) =
```

- **Source transcription:** `P(Θ) =`
- **Context:** if Θ is a complex number such that P(Θ) = 0, or,
- **Transcription note:** expression appears truncated

### F7. equation-or-identity · PDF p.349 · `high`

$$
Θ^{n} + a_{1}Θ^{n - 1} + \cdot \cdot \cdot + a_{n - 1} Θ + a_{n} = 0,
$$

- **Source transcription:** `Θn+ a1Θn-1+ · · · + an-1Θ + an = 0,`
- **Context:** if Θ is a complex number such that P(Θ) = 0, or, equivalently, if Θ satisfies the polynomial equation we say that Θ is a root of the polynomial P(X). the fundamental theorem of algebra [V.13], initially
- **Transcription note:** clean mathematical typography

### F8. equation-or-identity · PDF p.349 · `high`

$$
P(X) = (X -Θ_{1})(X -Θ_{2}) \cdot \cdot \cdot (X -Θ_{n})
$$

- **Source transcription:** `P(X) = (X -Θ1)(X -Θ2) · · · (X -Θn)`
- **Context:** mial of degree n factors into a product of n linear polynomials. That is, for some complex numbers Θ1, Θ2,..., Θn that are in fact precisely the roots of the polynomial P(X).
- **Transcription note:** clean mathematical typography


## Theorems, propositions, and theory statements

### T1. Theorem · PDF p.348-349 · `high`

If P(X) = X n + a 1 X n - 1 + · · · + a n - 1 X + a n is such a polynomial, and if Θ is a complex number such that P(Θ) = 0, or, equivalently, if Θ satisfies the polynomial equation Θ n + a 1 Θ n - 1 + · · · + a n - 1 Θ + a n = 0, we say that Θ is a root of the polynomial P(X). the fundamental theorem of algebra [V.13], initially proved by Gauss, guarantees that any such polynomial of degree n factors into a product of n linear polynomials.

### T2. Theorem · PDF p.348-349 · `high`

For an example of a different sort, we have already mentioned the theorem that the values of the j -function on complex quadratic irrational integers are algebraic integers.

### T3. Theorem · PDF p.348-349 · `high`

For a (random) particular case of that theorem, the complex number j(τ - 23) is a root of the monic polynomial X 3 + 3 491 750 X 2 - 5 151 296 875 X + 12 771 880 859 375.


## Mathematical concept inventory

- **remain prime — remain prime** · PDF p.349
- **split — split** · PDF p.349
- **monic — monic** · PDF p.349
- **root — 根** · PDF p.349
- **alge- — alge** · PDF p.349
- **braic number — braic 数** · PDF p.349
- **algebraic — 代数** · PDF p.349
- **integer — 整数** · PDF p.349

## Expanded source cross-references

### R1. The Fundamental Theorem of Algebra (V.13)

- **Chinese title:** 代数基本定理
- **Graph node:** `result-fundamental-algebra`
- **Occurrences:** 1
- **Evidence PDF pages:** 349
> we say that Θ is a root of the polynomial P(X). the fundamental theorem of algebra [V.13], initially proved by Gauss, guarantees that any such polyno-


## Verification boundary

Definition sentences, theory statements, and concept markers come from the PDF text layer; formulae are transcribed from math-font and geometric information. Every item retains a PDF page and confidence flag. Complex matrices, fractions, radicals, scripts, and multiline expressions should still be checked against the source PDF.

<!-- MATH-CONTENT:END -->
