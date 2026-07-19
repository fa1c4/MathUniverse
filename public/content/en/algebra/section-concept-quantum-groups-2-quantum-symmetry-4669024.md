---
id: section-concept-quantum-groups-2-quantum-symmetry-4669024
lang: en
name: Quantum Symmetry
name_other: 量子对称性
name_cn: 量子对称性
name_en: Quantum Symmetry
kind: section
kind_label: Source section
branch: algebra
branch_name: Algebra
summary: Within “Quantum Groups,” this section develops the topic's definitions, questions, examples, and conceptual relationships
  for “Quantum Symmetry.” It is indexed as part of Algebra and connected to the source hierarchy and every explicit cross-reference
  detected in the book.
summary_cn: 本节围绕“量子对称性”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“量子群”以及代数知识体系中的位置。
summary_en: Within “Quantum Groups,” this section develops the topic's definitions, questions, examples, and conceptual relationships
  for “Quantum Symmetry.” It is indexed as part of Algebra and connected to the source hierarchy and every explicit cross-reference
  detected in the book.
intuition: ''
objects:
- group algebra
key_ideas: []
questions:
- What structure does an object carry?
- How can symmetries be classified?
- When are two structures isomorphic?
section: III.75 §2
book_page: 273
book_page_end: 274
pdf_page: 296
pdf_page_end: 297
author: Shahn Majid
status: null
status_cn: null
status_en: null
level: 3
value: 2.45
color: '#f472b6'
keywords:
- 量子对称性
- Quantum Symmetry
- III.75 §2
- 量子群
- Quantum Groups
- group algebra
source_synopsis_en: ''
outline: []
parent: concept-quantum-groups
parent_article: concept-quantum-groups
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: d1b2ab239a65725dcb80e8d33cb1147b7e62d91aad3d132ddc64d1de3455ae91
source_character_count: 3727
content_path: en/algebra/section-concept-quantum-groups-2-quantum-symmetry-4669024.md
relations:
- target: concept-quantum-groups
  type: belongs_to
  label: belongs to
  note: Quantum Symmetry is a source-section node nested under Quantum Groups.
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: concept-braid-groups
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Quantum Symmetry to Braid Groups (III.4); 1 occurrence(s) are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 297
  count: 1
  evidence_en:
  - or Yang-Baxter relations among any three representations (see braid groups [III.4]). As a result, these quantum groups
    lead to knot and 3 - manifold invariants
- target: concept-knot-polynomials
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Quantum Symmetry to Knot Polynomials (III.44); 1 occurrence(s) are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 297
  count: 1
  evidence_en:
  - III. Mathematical Concepts [III.44] (the Jones knot invariant comes from the example U q ( sl 2 ) , where sl 2 is the
    Lie algebra of the group
math_content_version: 0.5.0
source_catalog_id: section-concept-quantum-groups-2-quantum-symmetry-4669024
definition_count: 2
theory_statement_count: 0
formula_count: 4
concept_marker_count: 1
expanded_reference_count: 2
formula_confidence:
  high: 4
---

# Quantum Symmetry

> 中文：**量子对称性**

## Overview

Within “Quantum Groups,” this section develops the topic's definitions, questions, examples, and conceptual relationships for “Quantum Symmetry.” It is indexed as part of Algebra and connected to the source hierarchy and every explicit cross-reference detected in the book.

## Knowledge-map coordinates

- Type: **Source section**
- Branch: **Algebra**
- Source location: **III.75 §2**
- Printed page: **273**
- PDF page: **296**
- Author: **Shahn Majid**
- Parent article: **Quantum Groups** / 量子群

## Guiding questions

- What structure does an object carry?
- How can symmetries be classified?
- When are two structures isomorphic?

## Direct connections

- **belongs to** → **Quantum Groups**: Quantum Symmetry is a source-section node nested under Quantum Groups.
- **book cross-reference** → **Braid Groups**: The source explicitly points from Quantum Symmetry to Braid Groups (1 aggregated occurrence).
- **book cross-reference** → **Knot Polynomials**: The source explicitly points from Quantum Symmetry to Knot Polynomials (1 aggregated occurrence).

## Provenance and scope

This is an original structural synopsis based on the source hierarchy, page coordinates, and explicit cross-references. It is not a reproduction or paragraph-by-paragraph translation of the book.

<!-- MATH-CONTENT:START -->

# Quantum Symmetry: complete mathematical theory card

> 中文: **Quantum Symmetry**

## Source and coverage

- **Source location:** III.75 §2
- **Branch:** algebra
- **Definition statements:** 2
- **Theory statements:** 0
- **Formulae:** 4
- **Concept markers:** 1
- **Explicit references:** 2

## Rigorous definitions and definitional statements

### D1. Definition 1

- **Chinese term:** Definition 1
- **Evidence:** PDF p.296-297; confidence `medium`

Extrapolating from these two examples, a general “quantum symmetry” means an algebra H equipped with further structure Δ that allows one to form a tensor product V ⊗ W of any two representations V, W of the algebra in an associative manner.

### D2. Definition 2

- **Chinese term:** Definition 2
- **Evidence:** PDF p.296-297; confidence `medium`

This happens for a large class of examples, denoted by U q (g) and associated with all complex simple Lie algebras.


## Formulae and mathematical expressions

Formulae are transcribed from the PDF math fonts, script positions, and layout into Markdown LaTeX. Each item retains its Unicode source transcription, page, and confidence; `low` and `medium` items should be checked against the source page. Formula candidates that are incomplete or contain mixed prose are retained as plain-text source fragments instead of being sent to the math renderer.

### F1. mathematical-expression · PDF p.297 · `high`

$$
(_{2}\mathbb{C})
$$

- **Source transcription:** `2(C)`
- **Context:** SL2(C)). The parameter q can usefully be regarded here
- **Transcription note:** clean mathematical typography

### F2. equation-or-identity · PDF p.297 · `high`

$$
\Delta g = g \otimes g
$$

- **Source transcription:** `Δg = g ⊗g`
- **Context:** from Δg = g ⊗g on the basis elements to a map from
- **Transcription note:** clean mathematical typography

### F3. equation-or-identity · PDF p.297 · `high`

$$
\Delta \xi = \xi \otimes 1 + 1 \otimes \xi
$$

- **Source transcription:** `Δξ = ξ ⊗1 + 1 ⊗ξ`
- **Context:** coproduct Δξ = ξ ⊗1 + 1 ⊗ξ “sharing out” an element
- **Transcription note:** clean mathematical typography

### F4. equation-or-identity · PDF p.297 · `high`

$$
h(v \otimes w) = (\Delta h)(v \otimes w)
$$

- **Source transcription:** `h(v ⊗w) = (Δh)(v ⊗w)`
- **Context:** sor product V ⊗W of any two representations V, W of the algebra in an associative manner. An element h ∈H acts on v ∈V and another part on w ∈W. This is a second route to the Hopf algebra axioms we gave in
- **Transcription note:** clean mathematical typography


## Theorems, propositions, and theory statements

No explicit theorem-like statement was detected in this source interval.

## Mathematical concept inventory

- **group algebra — 群代数** · PDF p.297

## Expanded source cross-references

### R1. Braid Groups (III.4)

- **Chinese title:** 辫群
- **Graph node:** `concept-braid-groups`
- **Occurrences:** 1
- **Evidence PDF pages:** 297
> or Yang-Baxter relations among any three representations (see braid groups [III.4]). As a result, these quantum groups lead to knot and 3 - manifold invariants

### R2. Knot Polynomials (III.44)

- **Chinese title:** 结多项式
- **Graph node:** `concept-knot-polynomials`
- **Occurrences:** 1
- **Evidence PDF pages:** 297
> III. Mathematical Concepts [III.44] (the Jones knot invariant comes from the example U q (sl 2), where sl 2 is the Lie algebra of the group


## Verification boundary

Definition sentences, theory statements, and concept markers come from the PDF text layer; formulae are transcribed from math-font and geometric information. Every item retains a PDF page and confidence flag. Complex matrices, fractions, radicals, scripts, and multiline expressions should still be checked against the source PDF.

<!-- MATH-CONTENT:END -->
