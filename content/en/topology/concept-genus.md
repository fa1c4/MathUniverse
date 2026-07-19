---
id: concept-genus
lang: en
name: Genus
name_other: 亏格
name_cn: 亏格
name_en: Genus
kind: concept
kind_label: Mathematical concept
branch: topology
branch_name: Topology
summary: Genus is presented as a central concept associated with Topology. The knowledge card records its mathematical role,
  motivating questions, representative structure, and links to neighboring topics.
summary_cn: 直观上表示曲面把手或洞的数量，是曲面分类的基本不变量。
summary_en: Genus is presented as a central concept associated with Topology. The knowledge card records its mathematical
  role, motivating questions, representative structure, and links to neighboring topics.
intuition: ''
objects:
- genus
- Euler characteristic
key_ideas: []
questions:
- Can two spaces be continuously deformed into one another?
- How can computable invariants be constructed?
- How do local structures assemble globally?
section: III.33
book_page: 215
book_page_end: 215
pdf_page: 238
pdf_page_end: 238
author: null
status: null
status_cn: null
status_en: null
level: 2
value: 3.2
color: '#2dd4bf'
keywords:
- 亏格
- Genus
- III.33
- 拓扑
- Topology
- genus
- Euler characteristic
source_synopsis_en: Genus is presented as a central concept associated with Topology. The knowledge card records its mathematical
  role, motivating questions, representative structure, and links to neighboring topics.
outline: []
parent: null
parent_article: null
content_status: deep-source-theory-card
translation_quality: curated
source_kind: null
source_sha256: dcda6023bed5f698c0a9a77aed3b487d29e0911e437a8fab4a290b21e9adefa0
source_character_count: null
content_path: en/topology/concept-genus.md
relations:
- target: branch-topology
  type: belongs_to
  label: belongs to
  note: Genus belongs to Topology.
  directed: true
  weight: 0.55
  hidden: true
  layer: curated
- target: concept-riemann-surfaces
  type: classifies
  label: classifies
  note: Genus classifies Riemann Surfaces.
  directed: true
  weight: 1.0
  hidden: false
  layer: curated
- target: section-field-algebraic-geometry-10-classification-of-curves-3ce7026
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Genus to Classification of Curves (IV.4 §10); 1 occurrence(s) are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 238
  count: 1
  evidence_en:
  - tic curve [III.21] can be defined as a smooth curve of genus 1. See algebraic geometry [IV.4 §10] for more details.
- target: section-field-differential-topology-2-3-dimension-2-ecb69d5
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Genus to Dimension 2 (IV.7 §2.3); 1 occurrence(s) are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 238
  count: 1
  evidence_en:
  - be defined for nonorientable surfaces, where a similar result holds.) See differential topology [IV.7 §2.3] for more about
    this theorem.
- target: concept-elliptic-curves
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Genus to Elliptic Curves (III.21); 1 occurrence(s) are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 238
  count: 1
  evidence_en:
  - fore a genus, with a smooth algebraic curve. An elliptic curve [III.21] can be defined as a smooth curve of genus 1. See
    algebraic geometry [IV.4 §10] for more
- target: section-article-i-4-the-general-goals-of-mathematical-research-2-2-equivalence-nonequivalence-and-invariants-eb8f0ae
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Genus to Equivalence, Nonequivalence, and Invariants (I.4 §2.2); 1 occurrence(s)
    are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 238
  count: 1
  evidence_en:
  - shown that if g is the genus and χ is the Euler characteristic, then χ = 2 - 2 g . See [I.4 §2.2] for a fuller discussion.
math_content_version: 0.5.0
source_catalog_id: concept-genus
definition_count: 1
theory_statement_count: 3
formula_count: 2
concept_marker_count: 2
expanded_reference_count: 4
formula_confidence:
  high: 2
---

# Genus

> 中文：**亏格**

## Overview

Genus is presented as a central concept associated with Topology. The knowledge card records its mathematical role, motivating questions, representative structure, and links to neighboring topics.

## Knowledge-map coordinates

- Type: **Mathematical concept**
- Branch: **Topology**
- Source location: **III.33**
- Printed page: **215**
- PDF page: **238**

## Guiding questions

- Can two spaces be continuously deformed into one another?
- How can computable invariants be constructed?
- How do local structures assemble globally?

## Direct connections

- **belongs to** → **Topology**: Genus belongs to Topology.
- **classifies** → **Riemann Surfaces**: Genus classifies Riemann Surfaces.
- **book cross-reference** → **Classification of Curves**: The source explicitly points from Genus to Classification of Curves (1 aggregated occurrence).
- **book cross-reference** → **Dimension 2**: The source explicitly points from Genus to Dimension 2 (1 aggregated occurrence).
- **book cross-reference** → **Elliptic Curves**: The source explicitly points from Genus to Elliptic Curves (1 aggregated occurrence).
- **book cross-reference** → **Equivalence, Nonequivalence, and Invariants**: The source explicitly points from Genus to Equivalence, Nonequivalence, and Invariants (1 aggregated occurrence).

## Provenance and scope

This is an original structural synopsis based on the source hierarchy, page coordinates, and explicit cross-references. It is not a reproduction or paragraph-by-paragraph translation of the book.

<!-- MATH-CONTENT:START -->

# Genus: complete mathematical theory card

> 中文: **亏格**

## Source and coverage

- **Source location:** III.33
- **Branch:** topology
- **Definition statements:** 1
- **Theory statements:** 3
- **Formulae:** 2
- **Concept markers:** 2
- **Explicit references:** 4

## Rigorous definitions and definitional statements

### D1. Euler characteristic

- **Chinese term:** Euler characteristic
- **Evidence:** PDF p.238; confidence `high`

If one triangulates an orientable surface and counts the vertices, edges, and faces in the triangulation, denoting their numbers by V, E, and F, respectively, then the Euler characteristic is defined to be V - E + F.


## Formulae and mathematical expressions

Formulae are transcribed from the PDF math fonts, script positions, and layout into Markdown LaTeX. Each item retains its Unicode source transcription, page, and confidence; `low` and `medium` items should be checked against the source page. Formula candidates that are incomplete or contain mixed prose are retained as plain-text source fragments instead of being sent to the math renderer.

### F1. definition · PDF p.238 · `high`

$$
V -E + F
$$

- **Source transcription:** `V -E + F`
- **Context:** Euler characteristic is defined to be V -E + F. It can be
- **Transcription note:** clean mathematical typography

### F2. equation-or-identity · PDF p.238 · `high`

$$
\chi = 2 -2g
$$

- **Source transcription:** `χ = 2 -2g`
- **Context:** acteristic, then χ = 2 -2g. See [I.4 §2.2] for a fuller
- **Transcription note:** clean mathematical typography


## Theorems, propositions, and theory statements

### T1. Theory statement · PDF p.238 · `medium`

It can be shown that if g is the genus and χ is the Euler characteristic, then χ = 2 - 2 g.

### T2. Theory statement · PDF p.238 · `medium`

A famous result of poincaré [VI.61] states that for every nonnegative integer g there is precisely one orientable surface of genus g.

### T3. Theorem · PDF p.238 · `high`

(Moreover, genus can also be defined for nonorientable surfaces, where a similar result holds.) See differential topology [IV.7 §2.3] for more about this theorem.


## Mathematical concept inventory

- **genus — 亏格** · PDF p.238
- **Euler characteristic — Euler characteristic** · PDF p.238

## Expanded source cross-references

### R1. Equivalence, Nonequivalence, and Invariants (I.4 §2.2)

- **Chinese title:** Equivalence, Nonequivalence, and Invariants
- **Graph node:** `section-article-i-4-the-general-goals-of-mathematical-research-2-2-equivalence-nonequivalence-and-invariants-eb8f0ae`
- **Occurrences:** 1
- **Evidence PDF pages:** 238
> shown that if g is the genus and χ is the Euler characteristic, then χ = 2 - 2 g. See [I.4 §2.2] for a fuller discussion.

### R2. Elliptic Curves (III.21)

- **Chinese title:** 椭圆曲线
- **Graph node:** `concept-elliptic-curves`
- **Occurrences:** 1
- **Evidence PDF pages:** 238
> fore a genus, with a smooth algebraic curve. An elliptic curve [III.21] can be defined as a smooth curve of genus 1. See algebraic geometry [IV.4 §10] for more

### R3. Classification of Curves (IV.4 §10)

- **Chinese title:** Classification of Curves
- **Graph node:** `section-field-algebraic-geometry-10-classification-of-curves-3ce7026`
- **Occurrences:** 1
- **Evidence PDF pages:** 238
> tic curve [III.21] can be defined as a smooth curve of genus 1. See algebraic geometry [IV.4 §10] for more details.

### R4. Dimension 2 (IV.7 §2.3)

- **Chinese title:** Dimension 2
- **Graph node:** `section-field-differential-topology-2-3-dimension-2-ecb69d5`
- **Occurrences:** 1
- **Evidence PDF pages:** 238
> be defined for nonorientable surfaces, where a similar result holds.) See differential topology [IV.7 §2.3] for more about this theorem.


## Verification boundary

Definition sentences, theory statements, and concept markers come from the PDF text layer; formulae are transcribed from math-font and geometric information. Every item retains a PDF page and confidence flag. Complex matrices, fractions, radicals, scripts, and multiline expressions should still be checked against the source PDF.

<!-- MATH-CONTENT:END -->
