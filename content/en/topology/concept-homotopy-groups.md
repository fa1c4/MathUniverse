---
id: concept-homotopy-groups
lang: en
name: Homotopy Groups
name_other: 同伦群
name_cn: 同伦群
name_en: Homotopy Groups
kind: concept
kind_label: Mathematical concept
branch: topology
branch_name: Topology
summary: Homotopy Groups is presented as a central concept associated with Topology. The knowledge card records its mathematical
  role, motivating questions, representative structure, and links to neighboring topics.
summary_cn: 用球面到空间的连续映射分类高维洞，通常比同调更精细。
summary_en: Homotopy Groups is presented as a central concept associated with Topology. The knowledge card records its mathematical
  role, motivating questions, representative structure, and links to neighboring topics.
intuition: ''
objects:
- loop
- base point
- homotopic
- ideal classes
key_ideas: []
questions:
- Can two spaces be continuously deformed into one another?
- How can computable invariants be constructed?
- How do local structures assemble globally?
section: III.39
book_page: 221
book_page_end: 221
pdf_page: 244
pdf_page_end: 244
author: null
status: null
status_cn: null
status_en: null
level: 2
value: 3.2
color: '#2dd4bf'
keywords:
- 同伦群
- Homotopy Groups
- III.39
- 拓扑
- Topology
- loop
- base point
- homotopic
- ideal classes
source_synopsis_en: Homotopy Groups is presented as a central concept associated with Topology. The knowledge card records
  its mathematical role, motivating questions, representative structure, and links to neighboring topics.
outline: []
parent: null
parent_article: null
content_status: deep-source-theory-card
translation_quality: curated
source_kind: null
source_sha256: ae1f63b3fba1ef736e089ad38a0efc6a3a72e97943beb12efee572c1182b7a3c
source_character_count: null
content_path: en/topology/concept-homotopy-groups.md
relations:
- target: branch-topology
  type: belongs_to
  label: belongs to
  note: Homotopy Groups belongs to Topology.
  directed: true
  weight: 0.55
  hidden: true
  layer: curated
- target: section-field-algebraic-topology-2-homotopy-groups-5b70090
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Homotopy Groups to Homotopy Groups (IV.6 §2); 1 occurrence(s) are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 244
  count: 1
  evidence_en:
  - groups, which are described in algebraic topology [IV.6 §§2, 3]. III.40
- target: section-core-axiom-2-3-relations-a58f68b
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Homotopy Groups to Relations (I.2 §2.3); 1 occurrence(s) are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 244
  count: 1
  evidence_en:
  - they go around the origin the same number of times. Homotopy is an equivalence relation [I.2 §2.3], and the equivalence
    classes of paths with base point x
- target: section-field-geometric-group-theory-7-topological-group-theory-3c389ff
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Homotopy Groups to Topological Group Theory (IV.10 §7); 1 occurrence(s) are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 244
  count: 1
  evidence_en:
  - very important invariant (see for instance geometric and combinatorial group theory [IV.10 §7]); it is the first in a
    sequence of higher-dimensional homotopy
- target: concept-topological-spaces
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Homotopy Groups to Topological Spaces (III.90); 1 occurrence(s) are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 244
  count: 1
  evidence_en:
  - If X is a topological space [III.90], then a loop in X is a path that begins and ends at the same point; or, more
math_content_version: 0.5.0
source_catalog_id: concept-homotopy-groups
definition_count: 3
theory_statement_count: 0
formula_count: 2
concept_marker_count: 4
expanded_reference_count: 4
formula_confidence:
  high: 2
---

# Homotopy Groups

> 中文：**同伦群**

## Overview

Homotopy Groups is presented as a central concept associated with Topology. The knowledge card records its mathematical role, motivating questions, representative structure, and links to neighboring topics.

## Knowledge-map coordinates

- Type: **Mathematical concept**
- Branch: **Topology**
- Source location: **III.39**
- Printed page: **221**
- PDF page: **244**

## Guiding questions

- Can two spaces be continuously deformed into one another?
- How can computable invariants be constructed?
- How do local structures assemble globally?

## Direct connections

- **belongs to** → **Topology**: Homotopy Groups belongs to Topology.
- **book cross-reference** → **Homotopy Groups**: The source explicitly points from Homotopy Groups to Homotopy Groups (1 aggregated occurrence).
- **book cross-reference** → **Relations**: The source explicitly points from Homotopy Groups to Relations (1 aggregated occurrence).
- **book cross-reference** → **Topological Group Theory**: The source explicitly points from Homotopy Groups to Topological Group Theory (1 aggregated occurrence).
- **book cross-reference** → **Topological Spaces**: The source explicitly points from Homotopy Groups to Topological Spaces (1 aggregated occurrence).

## Provenance and scope

This is an original structural synopsis based on the source hierarchy, page coordinates, and explicit cross-references. It is not a reproduction or paragraph-by-paragraph translation of the book.

<!-- MATH-CONTENT:START -->

# Homotopy Groups: complete mathematical theory card

> 中文: **同伦群**

## Source and coverage

- **Source location:** III.39
- **Branch:** topology
- **Definition statements:** 3
- **Theory statements:** 0
- **Formulae:** 2
- **Concept markers:** 4
- **Explicit references:** 4

## Rigorous definitions and definitional statements

### D1. base point

- **Chinese term:** base 点
- **Evidence:** PDF p.244; confidence `high`

The point where the path begins and ends is called the base point.

### D2. base point

- **Chinese term:** base 点
- **Evidence:** PDF p.244; confidence `medium`

If two loops have the same base point, they are called homotopic if one can be continuously deformed to the other, with all the intermediate paths living in X and beginning and ending at the given base point.

### D3. base point

- **Chinese term:** base 点
- **Evidence:** PDF p.244; confidence `medium`

Homotopy is an equivalence relation [I.2 §2.3], and the equivalence classes of paths with base point x form the fundamental group of X, relative to x, which is denoted by π 1 (X, x).


## Formulae and mathematical expressions

Formulae are transcribed from the PDF math fonts, script positions, and layout into Markdown LaTeX. Each item retains its Unicode source transcription, page, and confidence; `low` and `medium` items should be checked against the source page. Formula candidates that are incomplete or contain mixed prose are retained as plain-text source fragments instead of being sent to the math renderer.

### F1. mathematical-expression · PDF p.244 · `high`

$$
f : [0, 1] \to X
$$

- **Source transcription:** `f : [0, 1] →X`
- **Context:** formally, a continuous function f : [0, 1] →X such that
- **Transcription note:** clean mathematical typography

### F2. equation-or-identity · PDF p.244 · `high`

$$
f (0) = f (1)
$$

- **Source transcription:** `f (0) = f (1)`
- **Context:** f (0) = f (1). The point where the path begins and ends
- **Transcription note:** clean mathematical typography


## Theorems, propositions, and theory statements

No explicit theorem-like statement was detected in this source interval.

## Mathematical concept inventory

- **loop — loop** · PDF p.244
- **base point — base 点** · PDF p.244
- **homotopic — homotopic** · PDF p.244
- **ideal classes — ideal classes** · PDF p.244

## Expanded source cross-references

### R1. Relations (I.2 §2.3)

- **Chinese title:** Relations
- **Graph node:** `section-core-axiom-2-3-relations-a58f68b`
- **Occurrences:** 1
- **Evidence PDF pages:** 244
> they go around the origin the same number of times. Homotopy is an equivalence relation [I.2 §2.3], and the equivalence classes of paths with base point x

### R2. Topological Spaces (III.90)

- **Chinese title:** 拓扑空间
- **Graph node:** `concept-topological-spaces`
- **Occurrences:** 1
- **Evidence PDF pages:** 244
> If X is a topological space [III.90], then a loop in X is a path that begins and ends at the same point; or, more

### R3. Topological Group Theory (IV.10 §7)

- **Chinese title:** Topological Group Theory
- **Graph node:** `section-field-geometric-group-theory-7-topological-group-theory-3c389ff`
- **Occurrences:** 1
- **Evidence PDF pages:** 244
> very important invariant (see for instance geometric and combinatorial group theory [IV.10 §7]); it is the first in a sequence of higher-dimensional homotopy

### R4. Homotopy Groups (IV.6 §2)

- **Chinese title:** 同伦群
- **Graph node:** `section-field-algebraic-topology-2-homotopy-groups-5b70090`
- **Occurrences:** 1
- **Evidence PDF pages:** 244
> groups, which are described in algebraic topology [IV.6 §§2, 3]. III.40


## Verification boundary

Definition sentences, theory statements, and concept markers come from the PDF text layer; formulae are transcribed from math-font and geometric information. Every item retains a PDF page and confidence flag. Complex matrices, fractions, radicals, scripts, and multiline expressions should still be checked against the source PDF.

<!-- MATH-CONTENT:END -->
