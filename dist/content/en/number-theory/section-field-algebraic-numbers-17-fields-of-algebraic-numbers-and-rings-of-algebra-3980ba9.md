---
id: section-field-algebraic-numbers-17-fields-of-algebraic-numbers-and-rings-of-algebra-3980ba9
lang: en
name: Fields of Algebraic Numbers and Rings of Algebraic Integers
name_other: 代数数域与代数整数环
name_cn: 代数数域与代数整数环
name_en: Fields of Algebraic Numbers and Rings of Algebraic Integers
kind: section
kind_label: Source section
branch: number-theory
branch_name: Number Theory
summary: Within “Algebraic Numbers,” this section develops the topic's definitions, questions, examples, and conceptual relationships
  for “Fields of Algebraic Numbers and Rings of Algebraic Integers.” It is indexed as part of Number Theory and connected
  to the source hierarchy and every explicit cross-reference detected in the book.
summary_cn: 本节围绕“代数数域与代数整数环”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“代数数论”以及数论知识体系中的位置。
summary_en: Within “Algebraic Numbers,” this section develops the topic's definitions, questions, examples, and conceptual
  relationships for “Fields of Algebraic Numbers and Rings of Algebraic Integers.” It is indexed as part of Number Theory
  and connected to the source hierarchy and every explicit cross-reference detected in the book.
intuition: ''
objects:
- norm
- trace
- all
- basis
- discriminant
- splitting
- ramification
- the dimension of K
key_ideas: []
questions:
- Do integer solutions exist?
- How are primes distributed?
- Can local information determine a global solution?
section: IV.1 §17
book_page: 329
book_page_end: 330
pdf_page: 352
pdf_page_end: 353
author: Barry Mazur
status: null
status_cn: null
status_en: null
level: 3
value: 2.45
color: '#facc15'
keywords:
- 代数数域与代数整数环
- Fields of Algebraic Numbers and Rings of Algebraic Integers
- IV.1 §17
- 代数数论
- Algebraic Numbers
- norm
- trace
- all
- basis
- discriminant
- splitting
- ramification
- the dimension of K
source_synopsis_en: ''
outline: []
parent: field-algebraic-numbers
parent_article: field-algebraic-numbers
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: b81a6f0d0a7e0722ccfa3d4ce71de71ea8ca42ddf3b2aab29141d5b24746cebd
source_character_count: 6076
content_path: en/number-theory/section-field-algebraic-numbers-17-fields-of-algebraic-numbers-and-rings-of-algebra-3980ba9.md
relations:
- target: field-algebraic-numbers
  type: belongs_to
  label: belongs to
  note: Fields of Algebraic Numbers and Rings of Algebraic Integers is a source-section node nested under Algebraic Numbers.
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: concept-determinants
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Fields of Algebraic Numbers and Rings of Algebraic Integers to Determinants (III.15);
    1 occurrence(s) are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 353
  count: 1
  evidence_en:
  - The discriminant of K , denoted D(K) , is defined to be the determinant [III.15] of the matrix whose ij -entry is ⟨ Θ
    i , Θ j ⟩ , for { Θ 1 , Θ 2 , . . . , Θ n } a basis of the lattice
math_content_version: 0.5.0
source_catalog_id: section-field-algebraic-numbers-17-fields-of-algebraic-numbers-and-rings-of-algebra-3980ba9
definition_count: 3
theory_statement_count: 5
formula_count: 14
concept_marker_count: 8
expanded_reference_count: 1
formula_confidence:
  high: 12
  medium: 2
---

# Fields of Algebraic Numbers and Rings of Algebraic Integers

> 中文：**代数数域与代数整数环**

## Overview

Within “Algebraic Numbers,” this section develops the topic's definitions, questions, examples, and conceptual relationships for “Fields of Algebraic Numbers and Rings of Algebraic Integers.” It is indexed as part of Number Theory and connected to the source hierarchy and every explicit cross-reference detected in the book.

## Knowledge-map coordinates

- Type: **Source section**
- Branch: **Number Theory**
- Source location: **IV.1 §17**
- Printed page: **329**
- PDF page: **352**
- Author: **Barry Mazur**
- Parent article: **Algebraic Numbers** / 代数数论

## Guiding questions

- Do integer solutions exist?
- How are primes distributed?
- Can local information determine a global solution?

## Direct connections

- **belongs to** → **Algebraic Numbers**: Fields of Algebraic Numbers and Rings of Algebraic Integers is a source-section node nested under Algebraic Numbers.
- **book cross-reference** → **Determinants**: The source explicitly points from Fields of Algebraic Numbers and Rings of Algebraic Integers to Determinants (1 aggregated occurrence).

## Provenance and scope

This is an original structural synopsis based on the source hierarchy, page coordinates, and explicit cross-references. It is not a reproduction or paragraph-by-paragraph translation of the book.

<!-- MATH-CONTENT:START -->

# Fields of Algebraic Numbers and Rings of Algebraic Integers: complete mathematical theory card

> 中文: **Fields of Algebraic Numbers and Rings of Algebraic Integers**

## Source and coverage

- **Source location:** IV.1 §17
- **Branch:** number-theory
- **Definition statements:** 3
- **Theory statements:** 5
- **Formulae:** 14
- **Concept markers:** 8
- **Explicit references:** 1

## Rigorous definitions and definitional statements

### D1. the dimension of K

- **Chinese term:** K的维数
- **Evidence:** PDF p.352-353; confidence `high`

The degree of this algebraic number equals the degree of K, which is defined to be the dimension of K when K is viewed as a vector space over the field Q of rational numbers.

### D2. Definition 2

- **Chinese term:** Definition 2
- **Evidence:** PDF p.352-353; confidence `medium`

(This means that ι sends 1 to 1 and respects the addition and multiplication laws within K.

### D3. discriminant

- **Chinese term:** discriminant
- **Evidence:** PDF p.352-353; confidence `high`

The discriminant of K, denoted D(K), is defined to be the determinant [III.15] of the matrix whose ij -entry is ⟨ Θ i, Θ j ⟩, for {Θ 1, Θ 2,..., Θ n} a basis of the lattice IV.


## Formulae and mathematical expressions

Formulae are transcribed from the PDF math fonts, script positions, and layout into Markdown LaTeX. Each item retains its Unicode source transcription, page, and confidence; `low` and `medium` items should be checked against the source page. Formula candidates that are incomplete or contain mixed prose are retained as plain-text source fragments instead of being sent to the math renderer.

### F1. mathematical-expression · PDF p.353 · `high`

$$
\iota : K \to \mathbb{C}
$$

- **Source transcription:** `ι : K →C`
- **Context:** dings”) ι : K →C from K into the field of complex
- **Transcription note:** clean mathematical typography

### F2. equation-or-identity · PDF p.353 · `high`

$$
\iota (x + y) = \iota (x) + \iota (y) \text{and} \iota (x \cdot y) = \iota (x) \cdot \iota (y)
$$

- **Source transcription:** `ι(x + y) = ι(x) + ι(y) and ι(x · y) = ι(x) · ι(y)`
- **Context:** numbers. (This means that ι sends 1 to 1 and respects the addition and multiplication laws within K. That is, these embeddings, we can construct some very useful rational-valued functions on K. For any element x in K,
- **Transcription note:** clean mathematical typography

### F3. equation-or-identity · PDF p.353 · `high`

$$
a_{j}(x) = A_{j}(x_{1}, x_{2},..., x_{n}),
$$

- **Source transcription:** `aj(x) = Aj(x1, x2,..., xn),`
- **Context:** the images of x under the n different embeddings of K into C. We then let where Aj(X1, X2,..., Xn) is the jth symmetric polynomial of section 14 above. (Because the polynomials Aj
- **Transcription note:** clean mathematical typography

### F4. mathematical-expression · PDF p.353 · `high`

$$
A_{j}(X_{1}, X_{2},..., X_{n})
$$

- **Source transcription:** `Aj(X1, X2,..., Xn)`
- **Context:** where Aj(X1, X2,..., Xn) is the jth symmetric polyno-
- **Transcription note:** clean mathematical typography

### F5. mathematical-expression · PDF p.353 · `high`

$$
a_{j}(Θ)
$$

- **Source transcription:** `aj(Θ)`
- **Context:** field), then the rational numbers aj(Θ) are the coef-
- **Transcription note:** clean mathematical typography

### F6. equation-or-identity · PDF p.353 · `high`

$$
a_{n}(x) = x_{1} \cdot x_{2} \cdot \cdot \cdot \cdot \cdot x_{n}
$$

- **Source transcription:** `an(x) = x1 · x2 · · · · · xn`
- **Context:** the coefficients of a power of its minimal polynomial. The most prominent of these functions are the multinorm function, usually denoted x ↦NK/Q(x), and the additive function a1(x) = x1 +x2 +· · ·+xn, called the
- **Transcription note:** clean mathematical typography

### F7. mathematical-expression · PDF p.353 · `high`

$$
x \mapsto N_{K/ \mathbb{Q}} (x)
$$

- **Source transcription:** `x ↦NK/Q(x)`
- **Context:** norm function, usually denoted x ↦NK/Q(x), and the
- **Transcription note:** clean mathematical typography

### F8. definition · PDF p.353 · `high`

$$
a_{1}(x) = x_{1} +x_{2} +\cdot \cdot \cdot +x_{n}
$$

- **Source transcription:** `a1(x) = x1 +x2 +· · ·+xn`
- **Context:** plicative function an(x) = x1 · x2 · · · · · xn, called the norm function, usually denoted x ↦NK/Q(x), and the trace function, usually denoted x ↦traceK/Q(x). The trace function can be used to define a fundamen-
- **Transcription note:** clean mathematical typography

### F9. mathematical-expression · PDF p.353 · `high`

$$
(x)_{K/ \mathbb{Q}}.
$$

- **Source transcription:** `K/Q(x).`
- **Context:** trace function, usually denoted x ↦traceK/Q(x).
- **Transcription note:** clean mathematical typography

### F10. definition · PDF p.353 · `high`

$$
\langle x, y\rangle = trace_{K/ \mathbb{Q}} (x \cdot y),
$$

- **Source transcription:** `⟨x, y⟩= traceK/Q(x · y),`
- **Context:** The trace function can be used to define a fundamental symmetric bilinear form on the Q-vector space K, which turns out to be nondegenerate. This nondegeneracy, together with the fact that if x, y are both algebraic
- **Transcription note:** clean mathematical typography

### F11. mathematical-expression · PDF p.353 · `high`

$$
{Θ_{1}, Θ_{2},..., Θ_{n}}
$$

- **Source transcription:** `{Θ1, Θ2,..., Θn}`
- **Context:** a finite set {Θ1, Θ2,..., Θn}, such that any other alge-
- **Transcription note:** clean mathematical typography

### F12. mathematical-expression · PDF p.353 · `medium`

$$
(x, y) \mapsto \langle x, y\rangle
$$

- **Source transcription:** `(x, y) ↦⟨x, y⟩`
- **Context:** metric form (x, y) ↦⟨x, y⟩, and also with a lattice
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F13. mathematical-expression · PDF p.353 · `medium`

$$
O(K) \subset K
$$

- **Source transcription:** `O(K) ⊂K`
- **Context:** O(K) ⊂K. Moreover, the restriction of the bilinear form
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F14. definition · PDF p.353 · `high`

$$
\langle Θ_{i}, Θ_{j}\rangle, \text{for} {Θ_{1}, Θ_{2},..., Θ_{n}}
$$

- **Source transcription:** `⟨Θi, Θj⟩, for {Θ1, Θ2,..., Θn}`
- **Context:** The discriminant of K, denoted D(K), is defined to be the determinant [III.15] of the matrix whose ij-entry IV. Branches of Mathematics
- **Transcription note:** clean mathematical typography


## Theorems, propositions, and theory statements

### T1. Formula / identity · PDF p.352-353 · `medium`

This states that any matrix with integer coefficients (and therefore also any linear transformation of a finite-dimensional vector space that preserves an integer lattice) satisfies a monic polynomial identity with integer coefficients.

### T2. Theorem · PDF p.352-353 · `high`

The Cayley-Hamilton theorem says that P(T) = 0, and this translates into the statement √ √ that 2 + 3 is a root of P.

### T3. Theorem · PDF p.352-353 · `high`

(Because the polynomials A j are symmetric, we do not have to worry about the order of the images x 1, x 2,..., x n in the above expression.) It is not immediately obvious that the values of a j are rational numbers, but there is a theorem that tells us this.

### T4. Theorem · PDF p.352-353 · `high`

By a theorem of minkowski [VI.64], the absolute value of the discriminant D(K) of a number field K of degree n is always greater than π n n n. · n!

### T5. Theorem · PDF p.352-353 · `high`

This integer D(K) really is quite a discriminating “tag” for our number field K, for, by a theorem of hermite [VI.47], given any integer D there are only finitely many different number fields with discriminant equal to D.


## Mathematical concept inventory

- **norm — norm** · PDF p.353
- **trace — trace** · PDF p.353
- **all — 所有** · PDF p.353
- **basis — basis** · PDF p.353
- **discriminant — discriminant** · PDF p.353
- **splitting — splitting** · PDF p.353
- **ramification — ramification** · PDF p.353
- **the dimension of K — K的维数** · PDF p.352

## Expanded source cross-references

### R1. Determinants (III.15)

- **Chinese title:** 行列式
- **Graph node:** `concept-determinants`
- **Occurrences:** 1
- **Evidence PDF pages:** 353
> The discriminant of K, denoted D(K), is defined to be the determinant [III.15] of the matrix whose ij -entry is ⟨ Θ i, Θ j ⟩, for {Θ 1, Θ 2,..., Θ n} a basis of the lattice


## Verification boundary

Definition sentences, theory statements, and concept markers come from the PDF text layer; formulae are transcribed from math-font and geometric information. Every item retains a PDF page and confidence flag. Complex matrices, fractions, radicals, scripts, and multiline expressions should still be checked against the source PDF.

<!-- MATH-CONTENT:END -->
