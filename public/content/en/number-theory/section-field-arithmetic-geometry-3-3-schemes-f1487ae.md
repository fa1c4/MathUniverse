---
id: section-field-arithmetic-geometry-3-3-schemes-f1487ae
lang: en
name: Schemes
name_other: 概形
name_cn: 概形
name_en: Schemes
kind: section
kind_label: Source section
branch: number-theory
branch_name: Number Theory
summary: Within “Arithmetic Geometry,” this section develops the topic's definitions, questions, examples, and conceptual
  relationships for “Schemes.” It is indexed as part of Number Theory and connected to the source hierarchy and every explicit
  cross-reference detected in the book.
summary_cn: 本节围绕“概形”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“算术几何”以及数论知识体系中的位置。
summary_en: Within “Arithmetic Geometry,” this section develops the topic's definitions, questions, examples, and conceptual
  relationships for “Schemes.” It is indexed as part of Number Theory and connected to the source hierarchy and every explicit
  cross-reference detected in the book.
intuition: ''
objects:
- schemes
- affine
- elements
- functions
- evaluation homomorphism
- at
- prime
- all
- scheme associated with
- any
- are
- not
key_ideas: []
questions:
- Do integer solutions exist?
- How are primes distributed?
- Can local information determine a global solution?
section: IV.5 §3.3
book_page: 377
book_page_end: 379
pdf_page: 400
pdf_page_end: 402
author: Jordan S. Ellenberg
status: null
status_cn: null
status_en: null
level: 4
value: 1.9200000000000002
color: '#facc15'
keywords:
- 概形
- Schemes
- IV.5 §3.3
- 算术几何
- Arithmetic Geometry
- schemes
- affine
- elements
- functions
- evaluation homomorphism
- at
- prime
- all
- scheme associated with
- any
- are
- not
source_synopsis_en: ''
outline: []
parent: section-field-arithmetic-geometry-3-from-varieties-to-rings-to-schemes-b75024c
parent_article: field-arithmetic-geometry
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: b0f78161fcaaf8e85bb9cdf292699fbebc63226212c0a528a5e2ddd8f0202d99
source_character_count: 6819
content_path: en/number-theory/section-field-arithmetic-geometry-3-3-schemes-f1487ae.md
relations:
- target: section-field-arithmetic-geometry-3-from-varieties-to-rings-to-schemes-b75024c
  type: belongs_to
  label: belongs to
  note: Schemes is a source-section node nested under From Varieties to Rings to Schemes.
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: concept-schemes
  type: explains
  label: explains
  note: The source section Schemes directly explains or develops the knowledge node Schemes.
  directed: true
  weight: 0.78
  hidden: false
  layer: source-alignment
math_content_version: 0.5.0
source_catalog_id: section-field-arithmetic-geometry-3-3-schemes-f1487ae
definition_count: 7
theory_statement_count: 2
formula_count: 10
concept_marker_count: 13
expanded_reference_count: 0
formula_confidence:
  high: 7
  low: 2
  medium: 1
---

# Schemes

> 中文：**概形**

## Overview

Within “Arithmetic Geometry,” this section develops the topic's definitions, questions, examples, and conceptual relationships for “Schemes.” It is indexed as part of Number Theory and connected to the source hierarchy and every explicit cross-reference detected in the book.

## Knowledge-map coordinates

- Type: **Source section**
- Branch: **Number Theory**
- Source location: **IV.5 §3.3**
- Printed page: **377**
- PDF page: **400**
- Author: **Jordan S. Ellenberg**
- Parent article: **Arithmetic Geometry** / 算术几何

## Guiding questions

- Do integer solutions exist?
- How are primes distributed?
- Can local information determine a global solution?

## Direct connections

- **belongs to** → **From Varieties to Rings to Schemes**: Schemes is a source-section node nested under From Varieties to Rings to Schemes.
- **explains** → **Schemes**: The source section Schemes directly explains or develops the knowledge node Schemes.

## Provenance and scope

This is an original structural synopsis based on the source hierarchy, page coordinates, and explicit cross-references. It is not a reproduction or paragraph-by-paragraph translation of the book.

<!-- MATH-CONTENT:START -->

# Schemes: complete mathematical theory card

> 中文: **概形**

## Source and coverage

- **Source location:** IV.5 §3.3
- **Branch:** number-theory
- **Definition statements:** 7
- **Theory statements:** 2
- **Formulae:** 10
- **Concept markers:** 13
- **Explicit references:** 0

## Rigorous definitions and definitional statements

### D1. functions

- **Chinese term:** 函数
- **Evidence:** PDF p.400-402; confidence `medium`

Clearly we cannot mean by this the elements of the ring; for in the case R = Γ (X), the elements of R are functions on X, not points on X.

### D2. ated with

- **Chinese term:** ated
- **Evidence:** PDF p.400-402; confidence `medium`

Branches of Mathematics Spec R, and it is Spec R that we call the scheme associated with R.

### D3. prime

- **Chinese term:** prime
- **Evidence:** PDF p.400-402; confidence `high`

(More precisely, Spec R is defined to be a “locally ringed topological space” whose points are the prime ideals of R, but we will not need the full power of this definition for our discussion here.) We are now in a position to elucidate our claim, made in the first section, that a scheme incorporates into one package Diophantine problems over many different rings.

### D4. at

- **Chinese term:** 在
- **Evidence:** PDF p.400-402; confidence `medium`

This behavior is what we have in mind when we say that the ring R “packages” information about Diophantine equations over different rings.

### D5. schemes

- **Chinese term:** 概形
- **Evidence:** PDF p.400-402; confidence `high`

It turns out, just as one might hope, that every interesting geometric property of varieties can be computed by means of the coordinate ring, which means it can be defined not only for varieties but also for general schemes.

### D6. at

- **Chinese term:** 在
- **Evidence:** PDF p.400-402; confidence `medium`

We have already seen, for instance, that a variety X is irreducible if and only if Γ (X) is an integral domain.

### D7. at

- **Chinese term:** 在
- **Evidence:** PDF p.400-402; confidence `medium`

Thus, we say in general that a scheme Spec R is irreducible if and only if R is an integral domain (or, more precisely, if the quotient of R by its nilradical is an integral domain).


## Formulae and mathematical expressions

Formulae are transcribed from the PDF math fonts, script positions, and layout into Markdown LaTeX. Each item retains its Unicode source transcription, page, and confidence; `low` and `medium` items should be checked against the source page. Formula candidates that are incomplete or contain mixed prose are retained as plain-text source fragments instead of being sent to the math renderer.

### F1. mathematical-expression · PDF p.401 · `high`

$$
\mathbb{Z}[x, y]/(x^{2}+y^{2}-1)
$$

- **Source transcription:** `Z[x, y]/(x2+y2-1)`
- **Context:** Z[x, y]/(x2+y2-1). We are going to catalog the homo-
- **Transcription note:** clean mathematical typography

### F2. mathematical-expression · PDF p.401 · `high`

$$
f : R \to \mathbb{Z}
$$

- **Source transcription:** `f : R →Z`
- **Context:** morphisms f : R →Z. To specify f, I merely have to
- **Transcription note:** clean mathematical typography

### F3. equation-or-identity · PDF p.401 · `high`

$$
x^{2} + y^{2} -1 = 0
$$

- **Source transcription:** `x2+ y2-1 = 0`
- **Context:** choose these values arbitrarily: since x2+ y2-1 = 0
- **Transcription note:** clean mathematical typography

### F4. equation-or-identity · PDF p.401 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
f(x)^{2}+f(y)^{2}-1 =
```

- **Source transcription:** `f(x)2+f(y)2-1 =`
- **Context:** in R, it must be the case that f(x)2+f(y)2-1 = 0 in Z.
- **Transcription note:** expression appears truncated

### F5. equation-or-identity · PDF p.401 · `high`

$$
x^{2} + y^{2} = 1.
$$

- **Source transcription:** `x2+ y2= 1.`
- **Context:** tion over Z to the Diophantine equation x2+ y2= 1.
- **Transcription note:** clean mathematical typography

### F6. equation-or-identity · PDF p.401 · `high`

$$
R = Γ (X)
$$

- **Source transcription:** `R = Γ (X)`
- **Context:** the elements of the ring; for in the case R = Γ (X), the
- **Transcription note:** clean mathematical typography

### F7. mathematical-expression · PDF p.401 · `high`

$$
f : R \to S
$$

- **Source transcription:** `f : R →S`
- **Context:** ring S, a homomorphism f : R →S yields a solution
- **Transcription note:** clean mathematical typography

### F8. equation-or-identity · PDF p.401 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
x^{2} + y^{2} =
```

- **Source transcription:** `x2+ y2=`
- **Context:** over S to x2+ y2= 1, and vice versa. In summary,
- **Transcription note:** expression appears truncated

### F9. equation-or-identity · PDF p.401 · `high`

$$
S to x^{2} + y^{2} = 1.
$$

- **Source transcription:** `S to x2+ y2= 1.`
- **Context:** for each S, there is a one-to-one correspondence between the set of ring homomorphisms from R to S, This behavior is what we have in mind when we say that the ring R “packages” information about Diophantine
- **Transcription note:** clean mathematical typography

### F10. mathematical-expression · PDF p.402 · `medium`

$$
(1, 0)
$$

- **Source transcription:** `(1, 0)`
- **Context:** tangents at (1, 0), since the vertical line x = 1 should
- **Transcription note:** fragment, residual prose, or long multi-line expression


## Theorems, propositions, and theory statements

### T1. Theory statement · PDF p.400-402 · `medium`

What is more, the same argument shows that, for any ring S, a homomorphism f : R → S yields a solution over S to x 2 + y 2 = 1, and vice versa.

### T2. Formula / identity · PDF p.400-402 · `medium`

At the point (0), the evaluation homomorphism is the identity map Z → Z; so the value of n at (0) is just n.


## Mathematical concept inventory

- **schemes — 概形** · PDF p.401
- **affine — affine** · PDF p.401
- **elements — elements** · PDF p.401
- **functions — 函数** · PDF p.401
- **evaluation homomorphism — evaluation homomorphism** · PDF p.401
- **at — 在** · PDF p.401
- **prime — prime** · PDF p.401
- **all — 所有** · PDF p.401
- **scheme associ- — scheme associ** · PDF p.401
- **ated with — ated** · PDF p.401
- **any — any** · PDF p.401
- **are — 是** · PDF p.401
- **not — 非** · PDF p.402

## Expanded source cross-references

No explicit bracketed cross-reference was detected in this source interval.

## Verification boundary

Definition sentences, theory statements, and concept markers come from the PDF text layer; formulae are transcribed from math-font and geometric information. Every item retains a PDF page and confidence flag. Complex matrices, fractions, radicals, scripts, and multiline expressions should still be checked against the source PDF.

<!-- MATH-CONTENT:END -->
