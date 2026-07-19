---
id: section-concept-lie-theory-2-lie-algebras-520e309
lang: en
name: Lie Algebras
name_other: 李代数
name_cn: 李代数
name_en: Lie Algebras
kind: section
kind_label: Source section
branch: algebra
branch_name: Algebra
summary: Within “Lie Theory,” this section develops the topic's definitions, questions, examples, and conceptual relationships
  for “Lie Algebras.” It is indexed as part of Algebra and connected to the source hierarchy and every explicit cross-reference
  detected in the book.
summary_cn: 本节围绕“李代数”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“李理论”以及代数知识体系中的位置。
summary_en: Within “Lie Theory,” this section develops the topic's definitions, questions, examples, and conceptual relationships
  for “Lie Algebras.” It is indexed as part of Algebra and connected to the source hierarchy and every explicit cross-reference
  detected in the book.
intuition: ''
objects:
- Lie algebra
- just
- commutator
- Lie bracket
- Jacobi identity
- is
- Baker-Campbell-Hausdorff
- formula
key_ideas: []
questions:
- What structure does an object carry?
- How can symmetries be classified?
- When are two structures isomorphic?
section: III.48 §2
book_page: 231
book_page_end: 232
pdf_page: 254
pdf_page_end: 255
author: Mark Ronan
status: null
status_cn: null
status_en: null
level: 3
value: 2.45
color: '#f472b6'
keywords:
- 李代数
- Lie Algebras
- III.48 §2
- 李理论
- Lie Theory
- Lie algebra
- just
- commutator
- Lie bracket
- Jacobi identity
- is
- Baker-Campbell-Hausdorff
- formula
source_synopsis_en: ''
outline: []
parent: concept-lie-theory
parent_article: concept-lie-theory
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: 517c14ed2cde1e220ca2aafa2317c235b78ca6938520541fd999f2106c77df85
source_character_count: 7662
content_path: en/algebra/section-concept-lie-theory-2-lie-algebras-520e309.md
relations:
- target: concept-lie-theory
  type: belongs_to
  label: belongs to
  note: Lie Algebras is a source-section node nested under Lie Theory.
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: concept-exp-log
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Lie Algebras to The Exponential and Logarithmic Functions (III.25); 1 occurrence(s)
    are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 255
  count: 1
  evidence_en:
  - More precisely, every element A of the Lie group can be written as an exponential [III.25] exp (X) of an element X of
    the Lie algebra. For example, if the Lie group
math_content_version: 0.5.0
source_catalog_id: section-concept-lie-theory-2-lie-algebras-520e309
definition_count: 2
theory_statement_count: 9
formula_count: 22
concept_marker_count: 8
expanded_reference_count: 1
formula_confidence:
  high: 18
  medium: 1
  low: 3
---

# Lie Algebras

> 中文：**李代数**

## Overview

Within “Lie Theory,” this section develops the topic's definitions, questions, examples, and conceptual relationships for “Lie Algebras.” It is indexed as part of Algebra and connected to the source hierarchy and every explicit cross-reference detected in the book.

## Knowledge-map coordinates

- Type: **Source section**
- Branch: **Algebra**
- Source location: **III.48 §2**
- Printed page: **231**
- PDF page: **254**
- Author: **Mark Ronan**
- Parent article: **Lie Theory** / 李理论

## Guiding questions

- What structure does an object carry?
- How can symmetries be classified?
- When are two structures isomorphic?

## Direct connections

- **belongs to** → **Lie Theory**: Lie Algebras is a source-section node nested under Lie Theory.
- **book cross-reference** → **Exponential and Logarithmic Functions**: The source explicitly points from Lie Algebras to Exponential and Logarithmic Functions (1 aggregated occurrence).

## Provenance and scope

This is an original structural synopsis based on the source hierarchy, page coordinates, and explicit cross-references. It is not a reproduction or paragraph-by-paragraph translation of the book.

<!-- MATH-CONTENT:START -->

# Lie Algebras: complete mathematical theory card

> 中文: **Lie Algebras**

## Source and coverage

- **Source location:** III.48 §2
- **Branch:** algebra
- **Definition statements:** 2
- **Theory statements:** 9
- **Formulae:** 22
- **Concept markers:** 8
- **Explicit references:** 1

## Rigorous definitions and definitional statements

### D1. Lie bracket

- **Chinese term:** Lie bracket
- **Evidence:** PDF p.254-255; confidence `high`

This quantity [X, Y] is called the Lie bracket of X and Y.

### D2. Lie bracket

- **Chinese term:** Lie bracket
- **Evidence:** PDF p.254-255; confidence `medium`

Mathematical Concepts where the missing terms consist of a moderately complicated infinite series involving the Lie bracket.


## Formulae and mathematical expressions

Formulae are transcribed from the PDF math fonts, script positions, and layout into Markdown LaTeX. Each item retains its Unicode source transcription, page, and confidence; `low` and `medium` items should be checked against the source page. Formula candidates that are incomplete or contain mixed prose are retained as plain-text source fragments instead of being sent to the math renderer.

### F1. mathematical-expression · PDF p.254 · `high`

$$
(_{n}\mathbb{C})
$$

- **Source transcription:** `n(C)`
- **Context:** general linear group GLn(C) is the space of all n × n
- **Transcription note:** clean mathematical typography

### F2. equation-or-identity · PDF p.254 · `high`

$$
(I + ϵX) = 1 + ϵ
$$

- **Source transcription:** `(I + ϵX) = 1 + ϵ`
- **Context:** trace zero. This is because det(I + ϵX) = 1 + ϵ tr X, up
- **Transcription note:** clean mathematical typography

### F3. mathematical-expression · PDF p.254 · `high`

$$
ϵ \mapsto I + ϵX
$$

- **Source transcription:** `ϵ ↦I + ϵX`
- **Context:** to errors of size ϵ2, so if ϵ ↦I + ϵX is a path in the
- **Transcription note:** clean mathematical typography

### F4. mathematical-expression · PDF p.254 · `high`

$$
A \approx I +ϵX
$$

- **Source transcription:** `A ≈I +ϵX`
- **Context:** very close to the identity. Then we can write A ≈I +ϵX
- **Transcription note:** clean mathematical typography

### F5. equation-or-identity · PDF p.254 · `high`

$$
B = I + ϵY
$$

- **Source transcription:** `B = I + ϵY`
- **Context:** I + ϵX and B = I + ϵY for some very small positive ϵ
- **Transcription note:** clean mathematical typography

### F6. mathematical-expression · PDF p.254 · `high`

$$
I + ϵX
$$

- **Source transcription:** `I + ϵX`
- **Context:** I + ϵX and B = I + ϵY for some very small positive ϵ
- **Transcription note:** clean mathematical typography

### F7. mathematical-expression · PDF p.254 · `high`

$$
B \approx I + ϵY
$$

- **Source transcription:** `B ≈I + ϵY`
- **Context:** and B ≈I + ϵY for some very small ϵ and some ele-
- **Transcription note:** clean mathematical typography

### F8. matrix · PDF p.254 · `high`

$$
AB = I + ϵ(X + Y) + ϵ^{2}XY
$$

- **Source transcription:** `AB = I + ϵ(X + Y) + ϵ2XY`
- **Context:** and two fixed matrices X and Y, then ments X and Y of the Lie algebra g. A little matrix algebra shows that the commutator ABA-1B-1of A and B, which is the element of G that measures the extent to
- **Transcription note:** clean mathematical typography

### F9. mathematical-expression · PDF p.254 · `high`

$$
ABA^{- 1} B^{- 1}
$$

- **Source transcription:** `ABA-1B-1`
- **Context:** bra shows that the commutator ABA-1B-1of A and B,
- **Transcription note:** clean mathematical typography

### F10. equation-or-identity · PDF p.254 · `high`

$$
BA = I + ϵ(X + Y) + ϵ^{2}YX.
$$

- **Source transcription:** `BA = I + ϵ(X + Y) + ϵ2YX.`
- **Context:** and which A and B fail to commute, can be approximated by I + ϵ2[X, Y], where [X, Y] = XY -YX. This quantity Thus, if we ignore the terms containing ϵ2, we see
- **Transcription note:** clean mathematical typography

### F11. definition · PDF p.254 · `high`

$$
I + ϵ^{2}[X, Y], \text{where} [X, Y] = XY -YX
$$

- **Source transcription:** `I + ϵ2[X, Y], where [X, Y] = XY -YX`
- **Context:** which A and B fail to commute, can be approximated BA = I + ϵ(X + Y) + ϵ2YX. Thus, if we ignore the terms containing ϵ2, we see [X, Y] is called the Lie bracket of X and Y. Informally, it
- **Transcription note:** clean mathematical typography

### F12. equation-or-identity · PDF p.254 · `high`

$$
[X, Y] = -[Y, X]
$$

- **Source transcription:** `[X, Y] = -[Y, X]`
- **Context:** such as the antisymmetric identity [X, Y] = -[Y, X]
- **Transcription note:** clean mathematical typography

### F13. equation-or-identity · PDF p.254 · `high`

$$
[[X, Y], Z] + [[Y, Z], X] + [[Z, X], Y] = 0.
$$

- **Source transcription:** `[[X, Y], Z] + [[Y, Z], X] + [[Z, X], Y] = 0.`
- **Context:** to the example of the airplane pilot, an element of the axioms, but we shall not focus on the abstract approach
- **Transcription note:** clean mathematical typography

### F14. mathematical-expression · PDF p.254 · `high`

$$
ϵ \mapsto R_{ϵ}
$$

- **Source transcription:** `ϵ ↦Rϵ`
- **Context:** curves ϵ ↦Rϵ in G that pass through the identity ele-
- **Transcription note:** clean mathematical typography

### F15. mathematical-expression · PDF p.255 · `medium`

$$
[\cdot, \cdot ]
$$

- **Source transcription:** `[·, ·]`
- **Context:** erates the bracket operation [·, ·] on its Lie algebra
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F16. mathematical-expression · PDF p.255 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
(\theta +2\pi )).
```

- **Source transcription:** `(θ+2π)).`
- **Context:** sentation is not unique, since exp(iθ) = exp(i(θ+2π)).
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F17. mathematical-expression · PDF p.255 · `high`

$$
I +1
$$

- **Source transcription:** `I +1`
- **Context:** be described by the familiar formula n nX.
- **Transcription note:** clean mathematical typography

### F18. limit · PDF p.255 · `high`

$$
(X) = \lim_{n \to \infty}
$$

- **Source transcription:** `(X) = limn→∞`
- **Context:** nX. For more abstract Lie groups, the exponential is best described in the language of ordinary differential equa-
- **Transcription note:** clean mathematical typography

### F19. equation-or-identity · PDF p.255 · `high`

$$
te^{tX} = Xe^{tX}
$$

- **Source transcription:** `tetX = XetX`
- **Context:** tions,1using a suitable generalization of the identity d from single-variable calculus. However, owing to the noncommutativity of the Lie group, it is not quite
- **Transcription note:** clean mathematical typography

### F20. mathematical-expression · PDF p.255 · `high`

$$
(X + Y)
$$

- **Source transcription:** `(X + Y)`
- **Context:** true that exp(X + Y) equals exp(X) exp(Y); instead,
- **Transcription note:** clean mathematical typography

### F21. equation-or-identity · PDF p.255 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
(X) \exp(Y) = \exp(X + Y +^{1}
```

- **Source transcription:** `(X) exp(Y) = exp(X + Y +1`
- **Context:** the correct identity is the Baker-Campbell-Hausdorff formula 2[X, Y] + · · ·), 1. Indeed, Lie groups and Lie algebras are an excellent tool for
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F22. mathematical-expression · PDF p.255 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
[X, Y]_{2} + \cdot \cdot \cdot ),
```

- **Source transcription:** `2[X, Y] + · · ·),`
- **Context:** formula exp(X) exp(Y) = exp(X + Y +1 1. Indeed, Lie groups and Lie algebras are an excellent tool for describing the algebraic aspects of ordinary and partial differential
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters


## Theorems, propositions, and theory statements

### T1. Formula / identity · PDF p.254-255 · `medium`

The Lie algebra uses the tangent space to the Lie group at the identity element, and one can view it as a “logarithm” of the Lie group.

### T2. Formula / identity · PDF p.254-255 · `medium`

In general, two matrices A and B do not commute (that is, AB does not have to equal BA), but the situation becomes simpler if one looks at matrices that are very close to the identity matrix I.

### T3. Formula / identity · PDF p.254-255 · `medium`

One can view the Lie algebra as describing all possible instantaneous directions and speeds within the group G, and a more precise definition is the collection of all derivatives R ′ 0 of smooth curves ϵ ↦ R ϵ in G that pass through the identity element R 0.

### T4. Formula / identity · PDF p.254-255 · `medium`

For instance, let A and B be two elements of the Lie group G that are very close to the identity.

### T5. Theory statement · PDF p.254-255 · `medium`

A little matrix algebra shows that the commutator ABA - 1 B - 1 of A and B, which is the element of G that measures the extent to which A and B fail to commute, can be approximated by I + ϵ 2 [X, Y], where [X, Y] = XY - YX.

### T6. Formula / identity · PDF p.254-255 · `medium`

The Lie bracket obeys a number of nice identities, such as the antisymmetric identity [X, Y] = - [Y, X] and the Jacobi identity [[X, Y], Z] + [[Y, Z], X] + [[Z, X], Y] = 0.

### T7. Theory statement · PDF p.254-255 · `high`

Notice that the Lie bracket does not satisfy the associative law (unless it is trivial).

### T8. Formula / identity · PDF p.254-255 · `medium`

In the case of linear Lie groups, the exponential can be described by the familiar formula n I + 1 n X. exp (X) = lim n →∞ For more abstract Lie groups, the exponential is best described in the language of ordinary differential equations, 1 using a suitable generalization of the identity d d t e tX = X e tX from single-variable calculus.

### T9. Formula / identity · PDF p.254-255 · `medium`

However, owing to the noncommutativity of the Lie group, it is not quite true that exp (X + Y) equals exp (X) exp (Y); instead, the correct identity is the Baker-Campbell-Hausdorff formula exp (X) exp (Y) = exp (X + Y + 1 2 [X, Y] + · · ·), 1.


## Mathematical concept inventory

- **Lie algebra — Lie 代数** · PDF p.254
- **just — just** · PDF p.254
- **commutator — commutator** · PDF p.254
- **Lie bracket — Lie bracket** · PDF p.254
- **Jacobi identity — Jacobi identity** · PDF p.254
- **is — 是** · PDF p.255
- **Baker-Campbell-Hausdorff — Baker-Campbell-Hausdorff** · PDF p.255
- **formula — 公式** · PDF p.255

## Expanded source cross-references

### R1. The Exponential and Logarithmic Functions (III.25)

- **Chinese title:** 指数函数与对数函数
- **Graph node:** `concept-exp-log`
- **Occurrences:** 1
- **Evidence PDF pages:** 255
> More precisely, every element A of the Lie group can be written as an exponential [III.25] exp (X) of an element X of the Lie algebra. For example, if the Lie group


## Verification boundary

Definition sentences, theory statements, and concept markers come from the PDF text layer; formulae are transcribed from math-font and geometric information. Every item retains a PDF page and confidence flag. Complex matrices, fractions, radicals, scripts, and multiline expressions should still be checked against the source PDF.

<!-- MATH-CONTENT:END -->
