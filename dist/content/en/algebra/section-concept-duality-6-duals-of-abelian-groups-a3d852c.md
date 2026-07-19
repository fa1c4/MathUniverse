---
id: section-concept-duality-6-duals-of-abelian-groups-a3d852c
lang: en
name: Duals of Abelian Groups
name_other: 阿贝尔群的对偶
name_cn: 阿贝尔群的对偶
name_en: Duals of Abelian Groups
kind: section
kind_label: Source section
branch: algebra
branch_name: Algebra
summary: Within “Duality,” this section develops the topic's definitions, questions, examples, and conceptual relationships
  for “Duals of Abelian Groups.” It is indexed as part of Algebra and connected to the source hierarchy and every explicit
  cross-reference detected in the book.
summary_cn: 本节围绕“阿贝尔群的对偶”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“对偶性”以及代数知识体系中的位置。
summary_en: Within “Duality,” this section develops the topic's definitions, questions, examples, and conceptual relationships
  for “Duals of Abelian Groups.” It is indexed as part of Algebra and connected to the source hierarchy and every explicit
  cross-reference detected in the book.
intuition: ''
objects:
- character
- dual group
- intersection number
- Poincaré duality
- Poncohomology
- tryagin duality
- boundary map
- coboundary map
- functions
- Fourier transform
key_ideas: []
questions:
- What structure does an object carry?
- How can symmetries be classified?
- When are two structures isomorphic?
section: III.19 §6
book_page: 189
book_page_end: 189
pdf_page: 212
pdf_page_end: 212
author: null
status: null
status_cn: null
status_en: null
level: 3
value: 2.45
color: '#f472b6'
keywords:
- 阿贝尔群的对偶
- Duals of Abelian Groups
- III.19 §6
- 对偶性
- Duality
- character
- dual group
- intersection number
- Poincaré duality
- Poncohomology
- tryagin duality
- boundary map
- coboundary map
- functions
- Fourier transform
source_synopsis_en: ''
outline: []
parent: concept-duality
parent_article: concept-duality
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: dd75f580c111b3c02d7bcd7ec2982a8a14a2f3833654ab94d5e6cf888eeb4d36
source_character_count: 2319
content_path: en/algebra/section-concept-duality-6-duals-of-abelian-groups-a3d852c.md
relations:
- target: concept-duality
  type: belongs_to
  label: belongs to
  note: Duals of Abelian Groups is a source-section node nested under Duality.
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: concept-fourier-transform
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Duals of Abelian Groups to The Fourier Transform (III.27); 1 occurrence(s) are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 212
  count: 1
  evidence_en:
  - useful in many areas of mathematics. (See, for example, fourier transforms [III.27] and representation theory [IV.9].)
    By contrast with some of the previous
- target: concept-hilbert-spaces
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Duals of Abelian Groups to Hilbert Spaces (III.37); 1 occurrence(s) are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 212
  count: 1
  evidence_en:
  - g ∈ G pairing between a complex hilbert space [III.37] of functions on G and a Hilbert space of functions on ˆ
- target: field-representation-theory
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Duals of Abelian Groups to Representation Theory (IV.9); 1 occurrence(s) are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 212
  count: 1
  evidence_en:
  - ple, fourier transforms [III.27] and representation theory [IV.9].) By contrast with some of the previous examples, it
    is not always easy to translate a state-
math_content_version: 0.5.0
source_catalog_id: section-concept-duality-6-duals-of-abelian-groups-a3d852c
definition_count: 2
theory_statement_count: 1
formula_count: 17
concept_marker_count: 11
expanded_reference_count: 3
formula_confidence:
  medium: 2
  high: 14
  low: 1
---

# Duals of Abelian Groups

> 中文：**阿贝尔群的对偶**

## Overview

Within “Duality,” this section develops the topic's definitions, questions, examples, and conceptual relationships for “Duals of Abelian Groups.” It is indexed as part of Algebra and connected to the source hierarchy and every explicit cross-reference detected in the book.

## Knowledge-map coordinates

- Type: **Source section**
- Branch: **Algebra**
- Source location: **III.19 §6**
- Printed page: **189**
- PDF page: **212**
- Parent article: **Duality** / 对偶性

## Guiding questions

- What structure does an object carry?
- How can symmetries be classified?
- When are two structures isomorphic?

## Direct connections

- **belongs to** → **Duality**: Duals of Abelian Groups is a source-section node nested under Duality.
- **book cross-reference** → **Fourier Transform**: The source explicitly points from Duals of Abelian Groups to Fourier Transform (1 aggregated occurrence).
- **book cross-reference** → **Hilbert Spaces**: The source explicitly points from Duals of Abelian Groups to Hilbert Spaces (1 aggregated occurrence).
- **book cross-reference** → **Representation Theory**: The source explicitly points from Duals of Abelian Groups to Representation Theory (1 aggregated occurrence).

## Provenance and scope

This is an original structural synopsis based on the source hierarchy, page coordinates, and explicit cross-references. It is not a reproduction or paragraph-by-paragraph translation of the book.

<!-- MATH-CONTENT:START -->

# Duals of Abelian Groups: complete mathematical theory card

> 中文: **Duals of Abelian Groups**

## Source and coverage

- **Source location:** III.19 §6
- **Branch:** algebra
- **Definition statements:** 2
- **Theory statements:** 1
- **Formulae:** 17
- **Concept markers:** 11
- **Explicit references:** 3

## Rigorous definitions and definitional statements

### D1. tryagin duality

- **Chinese term:** tryagin 对偶性
- **Evidence:** PDF p.212; confidence `high`

This form of duality between groups is called Pontryagin duality.

### D2. character

- **Chinese term:** character
- **Evidence:** PDF p.212; confidence `high`

Note that there is an easily defined pairing between G and ˆ G : given an element g ∈ G and a character ψ ∈ ˆ G, we define ⟨ g, ψ ⟩ to be ψ(g).


## Formulae and mathematical expressions

Formulae are transcribed from the PDF math fonts, script positions, and layout into Markdown LaTeX. Each item retains its Unicode source transcription, page, and confidence; `low` and `medium` items should be checked against the source page. Formula candidates that are incomplete or contain mixed prose are retained as plain-text source fragments instead of being sent to the math renderer.

### F1. mathematical-expression · PDF p.212 · `medium`

$$
(n -i)
$$

- **Source transcription:** `(n -i)`
- **Context:** an (n -i)-dimensional submanifold of X, respectively,
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F2. mathematical-expression · PDF p.212 · `high`

$$
H_{i}(X) \times H_{n - i} (X) to\mathbb{Z}
$$

- **Source transcription:** `Hi(X) × Hn-i(X) to Z`
- **Context:** the homology classes [IV.6 §4] of M and M′. Thus, An important example is when the group is itself T. It is not hard to show that the continuous homomorwrite Hr (X) for the rth homology group of X. This map
- **Transcription note:** clean mathematical typography

### F3. mathematical-expression · PDF p.212 · `high`

$$
H_{r} (X)
$$

- **Source transcription:** `Hr (X)`
- **Context:** write Hr (X) for the rth homology group of X. This map
- **Transcription note:** clean mathematical typography

### F4. mathematical-expression · PDF p.212 · `high`

$$
g \in G
$$

- **Source transcription:** `g ∈G`
- **Context:** with some of our other examples, many concepts assoing between G and ^ ciated with homology have dual concepts: for examcharacter ψ ∈^
- **Transcription note:** clean mathematical typography

### F5. mathematical-expression · PDF p.212 · `medium`

$$
\psi (g).
$$

- **Source transcription:** `ψ(g).`
- **Context:** ciated with homology have dual concepts: for examcharacter ψ ∈^ ple, in homology one has a boundary map, whereas in Under suitable conditions, this pairing extends to
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F6. integral · PDF p.212 · `high`

$$
|G|^{- 1} \int
$$

- **Source transcription:** `|G|-1`
- **Context:** |G|-1
- **Transcription note:** clean mathematical typography

### F7. mathematical-expression · PDF p.212 · `high`

$$
H_{i}(Y),
$$

- **Source transcription:** `Hi(Y),`
- **Context:** homology group Hi(X) to the homology group Hi(Y),
- **Transcription note:** clean mathematical typography

### F8. mathematical-expression · PDF p.212 · `high`

$$
H_{i}(X)
$$

- **Source transcription:** `Hi(X)`
- **Context:** homology group Hi(X) to the homology group Hi(Y),
- **Transcription note:** clean mathematical typography

### F9. definition · PDF p.212 · `high`

$$
|G|^{- 1}
$$

- **Source transcription:** `|G|-1`
- **Context:** from X to Y gives rise to a homomorphism from the then we can define ⟨f, F⟩to be the complex number homology group Hi(X) to the homology group Hi(Y), Gf(g)F(ψ). In general, one obtains a
- **Transcription note:** clean mathematical typography

### F10. mathematical-expression · PDF p.212 · `high`

$$
f(g)F(\psi )_{G}
$$

- **Source transcription:** `Gf(g)F(ψ)`
- **Context:** |G|-1 homology group Hi(X) to the homology group Hi(Y), and also to a homomorphism from the cohomology pairing between a complex hilbert space [III.37] of
- **Transcription note:** clean mathematical typography

### F11. mathematical-expression · PDF p.212 · `high`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
g\in G \psi \in ^
```

- **Source transcription:** `g∈Gψ∈^`
- **Context:** |G|-1 homology group Hi(X) to the homology group Hi(Y), and also to a homomorphism from the cohomology pairing between a complex hilbert space [III.37] of
- **Transcription note:** clean mathematical typography

### F12. mathematical-expression · PDF p.212 · `high`

$$
H^{i}(X).
$$

- **Source transcription:** `Hi(X).`
- **Context:** group Hi(Y) to the cohomology group Hi(X).
- **Transcription note:** clean mathematical typography

### F13. mathematical-expression · PDF p.212 · `high`

$$
H^{i}(Y)
$$

- **Source transcription:** `Hi(Y)`
- **Context:** group Hi(Y) to the cohomology group Hi(X).
- **Transcription note:** clean mathematical typography

### F14. mathematical-expression · PDF p.212 · `high`

$$
L^{2}(T),
$$

- **Source transcription:** `L2(T),`
- **Context:** duality. Given a function in the Hilbert space L2(T),
- **Transcription note:** clean mathematical typography

### F15. transform · PDF p.212 · `high`

$$
f^ \in ℓ_{2}(\mathbb{Z})
$$

- **Source transcription:** `f^ ∈ℓ2(Z)`
- **Context:** its Fourier transform is the function f^ ∈ℓ2(Z) that
- **Transcription note:** clean mathematical typography

### F16. equation-or-identity · PDF p.212 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
f(n)^ =
```

- **Source transcription:** `f(n)^ =`
- **Context:** instance, the article on differential forms [III.16] disf(eiθ)e-inθdθ. 2π cusses a pairing, and hence a duality, between k-forms
- **Transcription note:** expression appears truncated

### F17. mathematical-expression · PDF p.212 · `high`

$$
f(e^{i \theta} )e^{- i n\theta} d\theta.
$$

- **Source transcription:** `f(eiθ)e-inθdθ.`
- **Context:** 2π instance, the article on differential forms [III.16] disf(n)^ =
- **Transcription note:** clean mathematical typography


## Theorems, propositions, and theory statements

### T1. Formula / identity · PDF p.212 · `medium`

Given a function in the Hilbert space L 2 (T), its Fourier transform is the function f ˆ ∈ ℓ 2 (Z) that is defined by the formula 2 π f(e i θ) e - i nθ d θ. f(n) ˆ = 2 π The Fourier transform, which can be defined similarly for functions on other Abelian groups, is immensely useful in many areas of mathematics.


## Mathematical concept inventory

- **character — character** · PDF p.212
- **dual group — dual 群** · PDF p.212
- **intersection number — 交数** · PDF p.212
- **Poincaré duality — Poincaré 对偶性** · PDF p.212
- **Pon- — Pon** · PDF p.212
- **cohomology — 上同调** · PDF p.212
- **tryagin duality — tryagin 对偶性** · PDF p.212
- **boundary map — boundary 映射** · PDF p.212
- **coboundary map — coboundary 映射** · PDF p.212
- **functions — 函数** · PDF p.212
- **Fourier transform — 傅里叶变换** · PDF p.212

## Expanded source cross-references

### R1. The Fourier Transform (III.27)

- **Chinese title:** 傅里叶变换
- **Graph node:** `concept-fourier-transform`
- **Occurrences:** 1
- **Evidence PDF pages:** 212
> useful in many areas of mathematics. (See, for example, fourier transforms [III.27] and representation theory [IV.9].) By contrast with some of the previous

### R2. Hilbert Spaces (III.37)

- **Chinese title:** 希尔伯特空间
- **Graph node:** `concept-hilbert-spaces`
- **Occurrences:** 1
- **Evidence PDF pages:** 212
> g ∈ G pairing between a complex hilbert space [III.37] of functions on G and a Hilbert space of functions on ˆ

### R3. Representation Theory (IV.9)

- **Chinese title:** 表示论
- **Graph node:** `field-representation-theory`
- **Occurrences:** 1
- **Evidence PDF pages:** 212
> ple, fourier transforms [III.27] and representation theory [IV.9].) By contrast with some of the previous examples, it is not always easy to translate a state-


## Verification boundary

Definition sentences, theory statements, and concept markers come from the PDF text layer; formulae are transcribed from math-font and geometric information. Every item retains a PDF page and confidence flag. Complex matrices, fractions, radicals, scripts, and multiline expressions should still be checked against the source PDF.

<!-- MATH-CONTENT:END -->
