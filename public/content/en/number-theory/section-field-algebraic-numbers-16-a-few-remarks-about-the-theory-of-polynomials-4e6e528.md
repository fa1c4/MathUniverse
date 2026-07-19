---
id: section-field-algebraic-numbers-16-a-few-remarks-about-the-theory-of-polynomials-4e6e528
lang: en
name: A Few Remarks about the Theory of Polynomials
name_other: 关于多项式理论的几点说明
name_cn: 关于多项式理论的几点说明
name_en: A Few Remarks about the Theory of Polynomials
kind: section
kind_label: Source section
branch: number-theory
branch_name: Number Theory
summary: Within “Algebraic Numbers,” this section develops the topic's definitions, questions, examples, and conceptual relationships
  for “A Few Remarks about the Theory of Polynomials.” It is indexed as part of Number Theory and connected to the source
  hierarchy and every explicit cross-reference detected in the book.
summary_cn: 本节围绕“关于多项式理论的几点说明”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“代数数论”以及数论知识体系中的位置。
summary_en: Within “Algebraic Numbers,” this section develops the topic's definitions, questions, examples, and conceptual
  relationships for “A Few Remarks about the Theory of Polynomials.” It is indexed as part of Number Theory and connected
  to the source hierarchy and every explicit cross-reference detected in the book.
intuition: ''
objects:
- Cramer’s rule
- roots
- coefficients
- norm
- trace
- Cayley-Hamilton theorem
- number field
- degree
- any
key_ideas: []
questions:
- Do integer solutions exist?
- How are primes distributed?
- Can local information determine a global solution?
section: IV.1 §16
book_page: 329
book_page_end: 329
pdf_page: 352
pdf_page_end: 352
author: Barry Mazur
status: null
status_cn: null
status_en: null
level: 3
value: 2.45
color: '#facc15'
keywords:
- 关于多项式理论的几点说明
- A Few Remarks about the Theory of Polynomials
- IV.1 §16
- 代数数论
- Algebraic Numbers
- Cramer’s rule
- roots
- coefficients
- norm
- trace
- Cayley-Hamilton theorem
- number field
- degree
- any
source_synopsis_en: ''
outline: []
parent: field-algebraic-numbers
parent_article: field-algebraic-numbers
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: 84c42edf6601d5a7b437879d4956e8255b857e09f6ceee1995417565ea48d1bd
source_character_count: 1804
content_path: en/number-theory/section-field-algebraic-numbers-16-a-few-remarks-about-the-theory-of-polynomials-4e6e528.md
relations:
- target: field-algebraic-numbers
  type: belongs_to
  label: belongs to
  note: A Few Remarks about the Theory of Polynomials is a source-section node nested under Algebraic Numbers.
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: result-quintic
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from A Few Remarks about the Theory of Polynomials to The Insolubility of the Quintic
    (V.21); 1 occurrence(s) are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 352
  count: 1
  evidence_en:
  - It is of major importance to this theory, and more specifically to galois theory [V.21], that the symmetry properties
    of the conjugate roots are nicely reflected
math_content_version: 0.5.0
source_catalog_id: section-field-algebraic-numbers-16-a-few-remarks-about-the-theory-of-polynomials-4e6e528
definition_count: 2
theory_statement_count: 1
formula_count: 12
concept_marker_count: 10
expanded_reference_count: 1
formula_confidence:
  high: 8
  low: 4
---

# A Few Remarks about the Theory of Polynomials

> 中文：**关于多项式理论的几点说明**

## Overview

Within “Algebraic Numbers,” this section develops the topic's definitions, questions, examples, and conceptual relationships for “A Few Remarks about the Theory of Polynomials.” It is indexed as part of Number Theory and connected to the source hierarchy and every explicit cross-reference detected in the book.

## Knowledge-map coordinates

- Type: **Source section**
- Branch: **Number Theory**
- Source location: **IV.1 §16**
- Printed page: **329**
- PDF page: **352**
- Author: **Barry Mazur**
- Parent article: **Algebraic Numbers** / 代数数论

## Guiding questions

- Do integer solutions exist?
- How are primes distributed?
- Can local information determine a global solution?

## Direct connections

- **belongs to** → **Algebraic Numbers**: A Few Remarks about the Theory of Polynomials is a source-section node nested under Algebraic Numbers.
- **book cross-reference** → **Insolubility of the Quintic**: The source explicitly points from A Few Remarks about the Theory of Polynomials to Insolubility of the Quintic (1 aggregated occurrence).

## Provenance and scope

This is an original structural synopsis based on the source hierarchy, page coordinates, and explicit cross-references. It is not a reproduction or paragraph-by-paragraph translation of the book.

<!-- MATH-CONTENT:START -->

# A Few Remarks about the Theory of Polynomials: complete mathematical theory card

> 中文: **A Few Remarks about the Theory of Polynomials**

## Source and coverage

- **Source location:** IV.1 §16
- **Branch:** number-theory
- **Definition statements:** 2
- **Theory statements:** 1
- **Formulae:** 12
- **Concept markers:** 10
- **Explicit references:** 1

## Rigorous definitions and definitional statements

### D1. coefficients

- **Chinese term:** coefficients
- **Evidence:** PDF p.352; confidence `medium`

A Few Remarks about the Theory of Polynomials Central to the theory of polynomials in one variable— and, therefore, particularly to the theory of algebraic numbers—is the general relationship that roots have to coefficients : n n ∑ (X - T i) = X n + (- 1) j A j (T 1, T 2,..., T n)X n - j. i = 1 j = 1 The polynomial A j (T 1, T 2,..., T n) is homogeneous of degree j (this means that every monomial in it has total degree j), has integer coefficients, and is symmetric in (i.e., unchanged by any permutation of) the variables T 1, T 2,..., T n.

### D2. roots

- **Chinese term:** 根
- **Evidence:** PDF p.352; confidence `medium`

The constant term is given by the product of the roots: A n (T 1, T 2,..., T n) = T 1 · T 2 · · · · · T n, which is known as the norm form.


## Formulae and mathematical expressions

Formulae are transcribed from the PDF math fonts, script positions, and layout into Markdown LaTeX. Each item retains its Unicode source transcription, page, and confidence; `low` and `medium` items should be checked against the source page. Formula candidates that are incomplete or contain mixed prose are retained as plain-text source fragments instead of being sent to the math renderer.

### F1. mathematical-expression · PDF p.352 · `high`

$$
A_{1}(T_{1}, T_{2}, T_{3})^{1 2} -+ T2A\frac{2}{2}_{2}+(T T_{1}^{2}, T_{2}, T_{3}).
$$

- **Source transcription:** `A1(T1, T2, T3)12-+ T2A2 22+(T T1 2, T2, T3).`
- **Context:** is that if K is a number field of degree n, then there expressed as a polynomial with rational coefficients in Fields of Algebraic Numbers and Rings of Algebraic Integers
- **Transcription note:** clean mathematical typography

### F2. mathematical-expression · PDF p.352 · `high`

$$
(-1)^{j}A_{j}(T_{1}, T_{2},..., T_{n})X^{n - j}.
$$

- **Source transcription:** `(-1)jAj(T1, T2,..., Tn)Xn-j.`
- **Context:** (X -Ti) = Xn+ tor space that preserves an integer lattice) satisfies a monic polynomial identity with integer coefficients. i=1
- **Transcription note:** clean mathematical typography

### F3. equation-or-identity · PDF p.352 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
(X -T_{i}) = X^{n} +
```

- **Source transcription:** `(X -Ti) = Xn+`
- **Context:** \sum tor space that preserves an integer lattice) satisfies a (-1)jAj(T1, T2,..., Tn)Xn-j.
- **Transcription note:** expression appears truncated

### F4. equation-or-identity · PDF p.352 · `high`

$$
j=1
$$

- **Source transcription:** `j=1`
- **Context:** monic polynomial identity with integer coefficients. i=1 To see just how useful this remark is for finding poly- The polynomial Aj(T1, T2,..., Tn) is homogeneous of
- **Transcription note:** clean mathematical typography

### F5. equation-or-identity · PDF p.352 · `high`

$$
i=1
$$

- **Source transcription:** `i=1`
- **Context:** (-1)jAj(T1, T2,..., Tn)Xn-j. monic polynomial identity with integer coefficients. j=1 To see just how useful this remark is for finding poly-
- **Transcription note:** clean mathematical typography

### F6. mathematical-expression · PDF p.352 · `high`

$$
A_{j}(T_{1}, T_{2},..., T_{n})
$$

- **Source transcription:** `Aj(T1, T2,..., Tn)`
- **Context:** The polynomial Aj(T1, T2,..., Tn) is homogeneous of
- **Transcription note:** clean mathematical typography

### F7. equation-or-identity · PDF p.352 · `high`

$$
A_{n}(T_{1}, T_{2},..., T_{n}) = T_{1} \cdot T_{2} \cdot \cdot \cdot \cdot \cdot T_{n},
$$

- **Source transcription:** `An(T1, T2,..., Tn) = T1 · T2 · · · · · Tn,`
- **Context:** roots: beautiful calculation! If, however, you are familiar with linear algebra, then a less painful route is to form the four-dimensional vector space over the rational num-
- **Transcription note:** clean mathematical typography

### F8. mathematical-expression · PDF p.352 · `high`

$$
X^{n - 1}
$$

- **Source transcription:** `Xn-1`
- **Context:** Xn-1is given by the sum of the roots:
- **Transcription note:** clean mathematical typography

### F9. equation-or-identity · PDF p.352 · `high`

$$
A_{1}(T_{1}, T_{2},..., T_{n}) = T_{1} + T_{2} + \cdot \cdot \cdot + T_{n},
$$

- **Source transcription:** `A1(T1, T2,..., Tn) = T1 + T2 + · · · + Tn,`
- **Context:** Xn-1is given by the sum of the roots: independent when the scalars are rational). Multiplication by this vector space, and one can compute its character-
- **Transcription note:** clean mathematical typography

### F10. equation-or-identity · PDF p.352 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
P(T) =
```

- **Source transcription:** `P(T) =`
- **Context:** that P(T) = 0, and this translates into the statement
- **Transcription note:** expression appears truncated

### F11. equation-or-identity · PDF p.352 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
A_{2}(T_{1}, T_{2}, T_{3}) = T_{2 1}{T(T_{2} +_{1} + T T_{2}T_{2} +_{3} + T T_{3})_{3 2}T -_{1}(T_{2}
```

- **Source transcription:** `A2(T1, T2, T3) = T21{T(T2 +1 + T T2T2 +3 + T T3)32T -1(T 2`
- **Context:** lead us to study, in complete generality, fields of algebraic numbers and rings of algebraic integers. A num- =1 1+ T 2
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F12. mathematical-expression · PDF p.352 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
+_{1} T\frac{2}{2}+ T\frac{2}{3})}.
```

- **Source transcription:** `1+ T 22+ T 23)}.`
- **Context:** 2{(T1 + T2 + T3)2 -(T 2 =1 many algebraic numbers. A standard result tells us that It is of major importance to this theory, and more
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters


## Theorems, propositions, and theory statements

### T1. Theory statement · PDF p.352 · `medium`

For example, the equation above shows that T 2 1 + T 2 2 + T 2 3 can be expressed as A 1 (T 1, T 2, T 3) 2 - 2 A 2 (T 1, T 2, T 3).


## Mathematical concept inventory

- **Cramer’s rule — Cramer’s rule** · PDF p.352
- **roots — 根** · PDF p.352
- **coefficients — coefficients** · PDF p.352
- **norm — norm** · PDF p.352
- **trace — trace** · PDF p.352
- **Cayley-Hamilton theorem — Cayley-Hamilton 定理** · PDF p.352
- **num- — num** · PDF p.352
- **ber field — ber 域** · PDF p.352
- **degree — degree** · PDF p.352
- **any — any** · PDF p.352

## Expanded source cross-references

### R1. The Insolubility of the Quintic (V.21)

- **Chinese title:** 五次方程不可根式求解
- **Graph node:** `result-quintic`
- **Occurrences:** 1
- **Evidence PDF pages:** 352
> It is of major importance to this theory, and more specifically to galois theory [V.21], that the symmetry properties of the conjugate roots are nicely reflected


## Verification boundary

Definition sentences, theory statements, and concept markers come from the PDF text layer; formulae are transcribed from math-font and geometric information. Every item retains a PDF page and confidence flag. Complex matrices, fractions, radicals, scripts, and multiline expressions should still be checked against the source PDF.

<!-- MATH-CONTENT:END -->
