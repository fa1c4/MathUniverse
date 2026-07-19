---
id: section-field-algebraic-numbers-14-the-degree-of-an-algebraic-number-6b84793
lang: en
name: The Degree of an Algebraic Number
name_other: 代数数的次数
name_cn: 代数数的次数
name_en: The Degree of an Algebraic Number
kind: section
kind_label: Source section
branch: number-theory
branch_name: Number Theory
summary: Within “Algebraic Numbers,” this section develops the topic's definitions, questions, examples, and conceptual relationships
  for “The Degree of an Algebraic Number.” It is indexed as part of Number Theory and connected to the source hierarchy and
  every explicit cross-reference detected in the book.
summary_cn: 本节围绕“代数数的次数”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“代数数论”以及数论知识体系中的位置。
summary_en: Within “Algebraic Numbers,” this section develops the topic's definitions, questions, examples, and conceptual
  relationships for “The Degree of an Algebraic Number.” It is indexed as part of Number Theory and connected to the source
  hierarchy and every explicit cross-reference detected in the book.
intuition: ''
objects:
- degree
- minimal polynomial
- irreducible
- be
key_ideas: []
questions:
- Do integer solutions exist?
- How are primes distributed?
- Can local information determine a global solution?
section: IV.1 §14
book_page: 328
book_page_end: 328
pdf_page: 351
pdf_page_end: 351
author: Barry Mazur
status: null
status_cn: null
status_en: null
level: 3
value: 2.45
color: '#facc15'
keywords:
- 代数数的次数
- The Degree of an Algebraic Number
- IV.1 §14
- 代数数论
- Algebraic Numbers
- degree
- minimal polynomial
- irreducible
- be
source_synopsis_en: ''
outline: []
parent: field-algebraic-numbers
parent_article: field-algebraic-numbers
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: 27e1166ae20fb789c74ac42f975cbed8f6bd22f8f8c45be3c66863150653443f
source_character_count: 3189
content_path: en/number-theory/section-field-algebraic-numbers-14-the-degree-of-an-algebraic-number-6b84793.md
relations:
- target: field-algebraic-numbers
  type: belongs_to
  label: belongs to
  note: The Degree of an Algebraic Number is a source-section node nested under Algebraic Numbers.
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
math_content_version: 0.5.0
source_catalog_id: section-field-algebraic-numbers-14-the-degree-of-an-algebraic-number-6b84793
definition_count: 2
theory_statement_count: 2
formula_count: 10
concept_marker_count: 4
expanded_reference_count: 0
formula_confidence:
  high: 9
  low: 1
---

# The Degree of an Algebraic Number

> 中文：**代数数的次数**

## Overview

Within “Algebraic Numbers,” this section develops the topic's definitions, questions, examples, and conceptual relationships for “The Degree of an Algebraic Number.” It is indexed as part of Number Theory and connected to the source hierarchy and every explicit cross-reference detected in the book.

## Knowledge-map coordinates

- Type: **Source section**
- Branch: **Number Theory**
- Source location: **IV.1 §14**
- Printed page: **328**
- PDF page: **351**
- Author: **Barry Mazur**
- Parent article: **Algebraic Numbers** / 代数数论

## Guiding questions

- Do integer solutions exist?
- How are primes distributed?
- Can local information determine a global solution?

## Direct connections

- **belongs to** → **Algebraic Numbers**: The Degree of an Algebraic Number is a source-section node nested under Algebraic Numbers.

## Provenance and scope

This is an original structural synopsis based on the source hierarchy, page coordinates, and explicit cross-references. It is not a reproduction or paragraph-by-paragraph translation of the book.

<!-- MATH-CONTENT:START -->

# The Degree of an Algebraic Number: complete mathematical theory card

> 中文: **The Degree of an Algebraic Number**

## Source and coverage

- **Source location:** IV.1 §14
- **Branch:** number-theory
- **Definition statements:** 2
- **Theory statements:** 2
- **Formulae:** 10
- **Concept markers:** 4
- **Explicit references:** 0

## Rigorous definitions and definitional statements

### D1. Definition 1

- **Chinese term:** Definition 1
- **Evidence:** PDF p.351; confidence `medium`

As the reader may like to verify, this fact implies the result attributed to Theaetetus above, that √ A is irrational if and only if A is not a perfect square.

### D2. degree

- **Chinese term:** degree
- **Evidence:** PDF p.351; confidence `high`

Branches of Mathematics The degree of an algebraic number Θ is defined to be the smallest degree, n, of any polynomial relation Θ n + a 1 Θ n - 1 + · · · + a n - 1 Θ + a n = 0 that Θ satisfies, where the coefficients a i are rational numbers.


## Formulae and mathematical expressions

Formulae are transcribed from the PDF math fonts, script positions, and layout into Markdown LaTeX. Each item retains its Unicode source transcription, page, and confidence; `low` and `medium` items should be checked against the source page. Formula candidates that are incomplete or contain mixed prose are retained as plain-text source fragments instead of being sent to the math renderer.

### F1. definition · PDF p.351 · `high`

$$
Θ^{n} + a_{1}Θ^{n - 1} + \cdot \cdot \cdot + a_{n - 1} Θ + a_{n} = 0 that Θ
$$

- **Source transcription:** `Θn+ a1Θn-1+ · · · + an-1Θ + an = 0 that Θ`
- **Context:** The degree of an algebraic number Θ is defined to be the smallest degree, n, of any polynomial relation where the coefficients ai are rational numbers. The corresponding polynomial, P(X) = Xn+ a1Xn-1+ · · · +
- **Transcription note:** clean mathematical typography

### F2. equation-or-identity · PDF p.351 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
P(X) = X^{n} + a_{1}X^{n - 1} + \cdot \cdot \cdot +
```

- **Source transcription:** `P(X) = Xn+ a1Xn-1+ · · · +`
- **Context:** Θn+ a1Θn-1+ · · · + an-1Θ + an = 0 that Θ satisfies, where the coefficients ai are rational numbers. The cor-. an-1X + an is unique, since if there were two of them
- **Transcription note:** expression appears truncated

### F3. mathematical-expression · PDF p.351 · `high`

$$
a_{n - 1} X + a_{n}
$$

- **Source transcription:** `an-1X + an`
- **Context:** an-1X + an is unique, since if there were two of them
- **Transcription note:** clean mathematical typography

### F4. mathematical-expression · PDF p.351 · `high`

$$
P^{\\text{prime}}(X)
$$

- **Source transcription:** `P′(X)`
- **Context:** a nontrivial factor with its derivative, P′(X). Since the
- **Transcription note:** clean mathematical typography

### F5. equation-or-identity · PDF p.351 · `high`

$$
Θ = C/D
$$

- **Source transcription:** `Θ = C/D`
- **Context:** write Θ = C/D as a fraction in lowest terms. If Θ
- **Transcription note:** clean mathematical typography

### F6. mathematical-expression · PDF p.351 · `high`

$$
Θ^{n} + a_{1}Θ^{n - 1} + \cdot \cdot \cdot + a_{n}
$$

- **Source transcription:** `Θn+ a1Θn-1+ · · · + an`
- **Context:** is also an algebraic integer, then it is the root of a monic polynomial with rational integer coefficients, Multiplying through by Dnwe get Cn+ a1Cn-1D + · · · + an-1CDn-1+ anDn= 0,
- **Transcription note:** clean mathematical typography

### F7. equation-or-identity · PDF p.351 · `high`

$$
XX^{p} --11= X^{p - 1} + X^{p - 2} + \cdot \cdot \cdot + X + 1,
$$

- **Source transcription:** `XXp --11= Xp-1 + Xp-2 + · · · + X + 1,`
- **Context:** For example, if p is prime, the minimal polynomial of ζp is Algebraic Numbers as Ciphers Determined by Their Minimal Polynomials
- **Transcription note:** clean mathematical typography

### F8. equation-or-identity · PDF p.351 · `high`

$$
(C/D)^{n} + a_{1}(C/D)^{n - 1} + \cdot \cdot \cdot + a_{n - 1} (C/D) + a_{n} = 0.
$$

- **Source transcription:** `(C/D)n+ a1(C/D)n-1+ · · · + an-1(C/D) + an = 0.`
- **Context:** is also an algebraic integer, then it is the root of a monic polynomial with rational integer coefficients, Multiplying through by Dnwe get Cn+ a1Cn-1D + · · · + an-1CDn-1+ anDn= 0,
- **Transcription note:** clean mathematical typography

### F9. equation-or-identity · PDF p.351 · `high`

$$
\phi (p) = p -1.
$$

- **Source transcription:** `φ(p) = p -1.`
- **Context:** For example, if p is prime, the minimal polynomial of ζp is Algebraic Numbers as Ciphers Determined by Their Minimal Polynomials
- **Transcription note:** clean mathematical typography

### F10. equation-or-identity · PDF p.351 · `high`

$$
C^{n} + a_{1}C^{n - 1} D + \cdot \cdot \cdot + a_{n - 1} CD^{n - 1} + a_{n}D^{n} = 0,
$$

- **Source transcription:** `Cn+ a1Cn-1D + · · · + an-1CDn-1+ anDn= 0,`
- **Context:** (C/D)n+ a1(C/D)n-1+ · · · + an-1(C/D) + an = 0. Multiplying through by Dnwe get where all terms are (ordinary) integers, and all but the first one is divisible by D. If D > 1 then it has some
- **Transcription note:** clean mathematical typography


## Theorems, propositions, and theory statements

### T1. Theory statement · PDF p.351 · `medium`

Since the terms add up to zero, it follows that p divides C n, which implies that p divides C, which contradicts the assertion that the fraction C/D is in its lowest terms.

### T2. Theory statement · PDF p.351 · `medium`

(If P(X) had multiple roots, then a little elementary calculus shows that it would share a nontrivial factor with its derivative, P ′ (X).


## Mathematical concept inventory

- **degree — degree** · PDF p.351
- **minimal polynomial — minimal 多项式** · PDF p.351
- **irreducible — irreducible** · PDF p.351
- **be — be** · PDF p.351

## Expanded source cross-references

No explicit bracketed cross-reference was detected in this source interval.

## Verification boundary

Definition sentences, theory statements, and concept markers come from the PDF text layer; formulae are transcribed from math-font and geometric information. Every item retains a PDF page and confidence flag. Complex matrices, fractions, radicals, scripts, and multiline expressions should still be checked against the source PDF.

<!-- MATH-CONTENT:END -->
