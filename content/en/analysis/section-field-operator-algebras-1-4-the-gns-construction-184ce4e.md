---
id: section-field-operator-algebras-1-4-the-gns-construction-184ce4e
lang: en
name: The GNS Construction
name_other: GNS 构造
name_cn: GNS 构造
name_en: The GNS Construction
kind: section
kind_label: Source section
branch: analysis
branch_name: Analysis
summary: Within “Operator Algebras,” this section develops the topic's definitions, questions, examples, and conceptual relationships
  for “The GNS Construction.” It is indexed as part of Analysis and connected to the source hierarchy and every explicit cross-reference
  detected in the book.
summary_cn: 本节围绕“GNS 构造”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“算子代数”以及分析知识体系中的位置。
summary_en: Within “Operator Algebras,” this section develops the topic's definitions, questions, examples, and conceptual
  relationships for “The GNS Construction.” It is indexed as part of Analysis and connected to the source hierarchy and every
  explicit cross-reference detected in the book.
intuition: ''
objects:
- unitary representation
- positive
- definite
- GNS construction
- negative
key_ideas: []
questions:
- Does a limit exist?
- Can error be controlled?
- What does the spectrum of a function or operator reveal?
section: IV.15 §1.4
book_page: 514
book_page_end: 514
pdf_page: 537
pdf_page_end: 537
author: Nigel Higson and John Roe
status: null
status_cn: null
status_en: null
level: 4
value: 1.9200000000000002
color: '#fb7185'
keywords:
- GNS 构造
- The GNS Construction
- IV.15 §1.4
- 算子代数
- Operator Algebras
- unitary representation
- positive
- definite
- GNS construction
- negative
source_synopsis_en: ''
outline: []
parent: section-field-operator-algebras-1-the-beginnings-of-operator-theory-1311d14
parent_article: field-operator-algebras
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: 1bbf4d32b6a1096b076a47d4fa48a0e41661c58665bb68ef100ff820bf6de2ab
source_character_count: 2289
content_path: en/analysis/section-field-operator-algebras-1-4-the-gns-construction-184ce4e.md
relations:
- target: section-field-operator-algebras-1-the-beginnings-of-operator-theory-1311d14
  type: belongs_to
  label: belongs to
  note: The GNS Construction is a source-section node nested under The Beginnings of Operator Theory.
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: section-article-i-3-some-fundamental-mathematical-definitions-2-1-groups-0aca589
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from The GNS Construction to Groups (I.3 §2.1); 1 occurrence(s) are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 537
  count: 1
  evidence_en:
  - satisfy the law U s U t = U s + t . More generally, we define a unitary representation of a group [I.3 §2.1] G to be a
    family of unitary operators U g , one for each g ∈ G , sat-
- target: concept-banach-spaces
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from The GNS Construction to Normed Spaces and Banach Spaces (III.62); 1 occurrence(s)
    are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 537
  count: 1
  evidence_en:
  - of negative length). Second, the completeness axiom [III.62] of Hilbert space theory may not be satisfied. However, there
    is a “completion” procedure which fixes
- target: field-representation-theory
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from The GNS Construction to Representation Theory (IV.9); 1 occurrence(s) are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 537
  count: 1
  evidence_en:
  - nally introduced by frobenius [VI.58] as a tool for the study of finite groups, representation theory [IV.9] has become
    indispensable in mathematics and physics
math_content_version: 0.5.0
source_catalog_id: section-field-operator-algebras-1-4-the-gns-construction-184ce4e
definition_count: 3
theory_statement_count: 5
formula_count: 8
concept_marker_count: 6
expanded_reference_count: 3
formula_confidence:
  high: 7
  low: 1
---

# The GNS Construction

> 中文：**GNS 构造**

## Overview

Within “Operator Algebras,” this section develops the topic's definitions, questions, examples, and conceptual relationships for “The GNS Construction.” It is indexed as part of Analysis and connected to the source hierarchy and every explicit cross-reference detected in the book.

## Knowledge-map coordinates

- Type: **Source section**
- Branch: **Analysis**
- Source location: **IV.15 §1.4**
- Printed page: **514**
- PDF page: **537**
- Author: **Nigel Higson and John Roe**
- Parent article: **Operator Algebras** / 算子代数

## Guiding questions

- Does a limit exist?
- Can error be controlled?
- What does the spectrum of a function or operator reveal?

## Direct connections

- **belongs to** → **The Beginnings of Operator Theory**: The GNS Construction is a source-section node nested under The Beginnings of Operator Theory.
- **book cross-reference** → **Groups**: The source explicitly points from The GNS Construction to Groups (1 aggregated occurrence).
- **book cross-reference** → **Normed Spaces and Banach Spaces**: The source explicitly points from The GNS Construction to Normed Spaces and Banach Spaces (1 aggregated occurrence).
- **book cross-reference** → **Representation Theory**: The source explicitly points from The GNS Construction to Representation Theory (1 aggregated occurrence).

## Provenance and scope

This is an original structural synopsis based on the source hierarchy, page coordinates, and explicit cross-references. It is not a reproduction or paragraph-by-paragraph translation of the book.

<!-- MATH-CONTENT:START -->

# The GNS Construction: complete mathematical theory card

> 中文: **The GNS Construction**

## Source and coverage

- **Source location:** IV.15 §1.4
- **Branch:** analysis
- **Definition statements:** 3
- **Theory statements:** 5
- **Formulae:** 8
- **Concept markers:** 6
- **Explicit references:** 3

## Rigorous definitions and definitional statements

### D1. unitary representation

- **Chinese term:** unitary 表示
- **Evidence:** PDF p.537; confidence `medium`

More generally, we define a unitary representation of a group [I.3 §2.1] G to be a family of unitary operators U g, one for each g ∈ G, satisfying the law U g 1 g 2 = U g 1 U g 2 for all g 1, g 2 ∈ G.

### D2. positive

- **Chinese term:** positive
- **Evidence:** PDF p.537; confidence `high`

A function defined on G and having this positivity property is said to be positive definite.

### D3. Definition 3

- **Chinese term:** Definition 3
- **Evidence:** PDF p.537; confidence `medium`

We can attempt to define an inner product on this vector space by means of the formula ⟨ g 1, g 2 ⟩= σ(g - 1 1 g 2).


## Formulae and mathematical expressions

Formulae are transcribed from the PDF math fonts, script positions, and layout into Markdown LaTeX. Each item retains its Unicode source transcription, page, and confidence; `low` and `medium` items should be checked against the source page. Formula candidates that are incomplete or contain mixed prose are retained as plain-text source fragments instead of being sent to the math renderer.

### F1. definition · PDF p.537 · `high`

$$
\sigma : g \mapsto \langle U_{g}v, v\rangle
$$

- **Source transcription:** `σ : g ↦⟨Ugv, v⟩`
- **Context:** then σ : g ↦⟨Ugv, v⟩is a function defined on G. The
- **Transcription note:** clean mathematical typography

### F2. equation-or-identity · PDF p.537 · `high`

$$
U_{g 1 g 2} = U_{g 1} U_{g 2}
$$

- **Source transcription:** `Ug1g2 = Ug1Ug2`
- **Context:** law Ug1g2 = Ug1Ug2 implies that σ has an important
- **Transcription note:** clean mathematical typography

### F3. equation-or-identity · PDF p.537 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
a_{g 1} a_{g 2} \sigma (g\frac{-}{1}^{1}g_{2}) =
```

- **Source transcription:** `ag1 ag2σ(g1-1g2) =`
- **Context:** \sum agUgv ⩾0,
- **Transcription note:** expression appears truncated

### F4. definition · PDF p.537 · `high`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
\ge 0,
```

- **Source transcription:** `⩾0,`
- **Context:** 1g2) = agUgv g1,g2∈G for any scalars ag ∈C. A function defined on G and
- **Transcription note:** clean mathematical typography

### F5. definition · PDF p.537 · `high`

$$
g_{1},g_{2}\in G
$$

- **Source transcription:** `g1,g2∈G`
- **Context:** agUgv ⩾0, for any scalars ag ∈C. A function defined on G and having this positivity property is said to be positive
- **Transcription note:** clean mathematical typography

### F6. definition · PDF p.537 · `high`

$$
a_{g} \in \mathbb{C}
$$

- **Source transcription:** `ag ∈C`
- **Context:** for any scalars ag ∈C. A function defined on G and
- **Transcription note:** clean mathematical typography

### F7. definition · PDF p.537 · `high`

$$
\langle g_{1}, g_{2}\rangle = \sigma (g\frac{-}{1}^{1}g_{2}).
$$

- **Source transcription:** `⟨g1, g2⟩= σ(g1-1g2).`
- **Context:** space. We can attempt to define an inner product on this vector space by means of the formula The resulting object may differ from a genuine Hilbert space in two respects. First, there may be nonzero vec-
- **Transcription note:** clean mathematical typography

### F8. definition · PDF p.537 · `high`

$$
U_{s}U_{t} = U_{s + t}
$$

- **Source transcription:** `UsUt = Us+t`
- **Context:** satisfy the law UsUt = Us+t. More generally, we define
- **Transcription note:** clean mathematical typography


## Theorems, propositions, and theory statements

### T1. Theory statement · PDF p.537 · `high`

The time-evolution operators U t of quantum mechanics satisfy the law U s U t = U s + t.

### T2. Theory statement · PDF p.537 · `high`

More generally, we define a unitary representation of a group [I.3 §2.1] G to be a family of unitary operators U g, one for each g ∈ G, satisfying the law U g 1 g 2 = U g 1 U g 2 for all g 1, g 2 ∈ G.

### T3. Theory statement · PDF p.537 · `high`

The law U g 1 g 2 = U g 1 U g 2 implies that σ has an important positivity property, namely ∑ ∑ a g 1 a g 2 σ(g - 1 1 g 2) = a g U g v ⩾ 0, g 1,g 2 ∈ G for any scalars a g ∈ C.

### T4. Formula / identity · PDF p.537 · `medium`

We can attempt to define an inner product on this vector space by means of the formula ⟨ g 1, g 2 ⟩= σ(g - 1 1 g 2).

### T5. Axiom · PDF p.537 · `high`

Second, the completeness axiom [III.62] of Hilbert space theory may not be satisfied.


## Mathematical concept inventory

- **unitary representation — unitary 表示** · PDF p.537
- **positive — positive** · PDF p.537
- **definite — definite** · PDF p.537
- **GNS con- — GNS con** · PDF p.537
- **struction — struction** · PDF p.537
- **negative — negative** · PDF p.537

## Expanded source cross-references

### R1. Groups (I.3 §2.1)

- **Chinese title:** Groups
- **Graph node:** `section-article-i-3-some-fundamental-mathematical-definitions-2-1-groups-0aca589`
- **Occurrences:** 1
- **Evidence PDF pages:** 537
> satisfy the law U s U t = U s + t. More generally, we define a unitary representation of a group [I.3 §2.1] G to be a family of unitary operators U g, one for each g ∈ G, sat-

### R2. Normed Spaces and Banach Spaces (III.62)

- **Chinese title:** 赋范空间与巴拿赫空间
- **Graph node:** `concept-banach-spaces`
- **Occurrences:** 1
- **Evidence PDF pages:** 537
> of negative length). Second, the completeness axiom [III.62] of Hilbert space theory may not be satisfied. However, there is a “completion” procedure which fixes

### R3. Representation Theory (IV.9)

- **Chinese title:** 表示论
- **Graph node:** `field-representation-theory`
- **Occurrences:** 1
- **Evidence PDF pages:** 537
> nally introduced by frobenius [VI.58] as a tool for the study of finite groups, representation theory [IV.9] has become indispensable in mathematics and physics


## Verification boundary

Definition sentences, theory statements, and concept markers come from the PDF text layer; formulae are transcribed from math-font and geometric information. Every item retains a PDF page and confidence flag. Complex matrices, fractions, radicals, scripts, and multiline expressions should still be checked against the source PDF.

<!-- MATH-CONTENT:END -->
