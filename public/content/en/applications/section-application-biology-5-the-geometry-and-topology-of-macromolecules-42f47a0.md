---
id: section-application-biology-5-the-geometry-and-topology-of-macromolecules-42f47a0
lang: en
name: The Geometry and Topology of Macromolecules
name_other: 大分子的几何与拓扑
name_cn: 大分子的几何与拓扑
name_en: The Geometry and Topology of Macromolecules
kind: section
kind_label: Source section
branch: applications
branch_name: Applications & Interdisciplinary Mathematics
summary: Within “Mathematical Biology,” this section develops the topic's definitions, questions, examples, and conceptual
  relationships for “The Geometry and Topology of Macromolecules.” It is indexed as part of Applications & Interdisciplinary
  Mathematics and connected to the source hierarchy and every explicit cross-reference detected in the book.
summary_cn: 本节围绕“大分子的几何与拓扑”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“数学生物学”以及跨学科应用知识体系中的位置。
summary_en: Within “Mathematical Biology,” this section develops the topic's definitions, questions, examples, and conceptual
  relationships for “The Geometry and Topology of Macromolecules.” It is indexed as part of Applications & Interdisciplinary
  Mathematics and connected to the source hierarchy and every explicit cross-reference detected in the book.
intuition: ''
objects:
- Voronoi surface
- histones
key_ideas: []
questions:
- How should a real system be modeled?
- What assumptions and errors does the model contain?
- How can mathematical structure produce actionable conclusions?
section: VII.2 §5
book_page: 841
book_page_end: 843
pdf_page: 864
pdf_page_end: 866
author: Michael C. Reed
status: null
status_cn: null
status_en: null
level: 3
value: 2.45
color: '#84cc16'
keywords:
- 大分子的几何与拓扑
- The Geometry and Topology of Macromolecules
- VII.2 §5
- 数学生物学
- Mathematical Biology
- Voronoi surface
- histones
source_synopsis_en: ''
outline: []
parent: application-biology
parent_article: application-biology
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: 271d8e3e0f7d2915620cb82d1bbda003907bda5803abc08f8f54a7ec404a3c96
source_character_count: 8665
content_path: en/applications/section-application-biology-5-the-geometry-and-topology-of-macromolecules-42f47a0.md
relations:
- target: application-biology
  type: belongs_to
  label: belongs to
  note: The Geometry and Topology of Macromolecules is a source-section node nested under Mathematical Biology.
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: section-core-algorithm-2-3-the-newton-raphson-method-recurrence-formulas-65af597
  type: cross_reference
  label: book cross-reference
  note: 'The source explicitly points from The Geometry and Topology of Macromolecules to The Newton-Raphson Method: Recurrence
    Formulas (II.4 §2.3); 1 occurrence(s) are aggregated.'
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 864
  count: 1
  evidence_en:
  - configuration would mean finding the roots of ∇ E( x ) , by newton’s method [II.4 §2.3] say, and then checking to see
    which root gives the lowest energy. Again this is
math_content_version: 0.5.0
source_catalog_id: section-application-biology-5-the-geometry-and-topology-of-macromolecules-42f47a0
definition_count: 5
theory_statement_count: 0
formula_count: 5
concept_marker_count: 3
expanded_reference_count: 1
formula_confidence:
  high: 4
  medium: 1
---

# The Geometry and Topology of Macromolecules

> 中文：**大分子的几何与拓扑**

## Overview

Within “Mathematical Biology,” this section develops the topic's definitions, questions, examples, and conceptual relationships for “The Geometry and Topology of Macromolecules.” It is indexed as part of Applications & Interdisciplinary Mathematics and connected to the source hierarchy and every explicit cross-reference detected in the book.

## Knowledge-map coordinates

- Type: **Source section**
- Branch: **Applications & Interdisciplinary Mathematics**
- Source location: **VII.2 §5**
- Printed page: **841**
- PDF page: **864**
- Author: **Michael C. Reed**
- Parent article: **Mathematical Biology** / 数学生物学

## Guiding questions

- How should a real system be modeled?
- What assumptions and errors does the model contain?
- How can mathematical structure produce actionable conclusions?

## Direct connections

- **belongs to** → **Mathematical Biology**: The Geometry and Topology of Macromolecules is a source-section node nested under Mathematical Biology.
- **book cross-reference** → **The Newton-Raphson Method: Recurrence Formulas**: The source explicitly points from The Geometry and Topology of Macromolecules to The Newton-Raphson Method: Recurrence Formulas (1 aggregated occurrence).

## Provenance and scope

This is an original structural synopsis based on the source hierarchy, page coordinates, and explicit cross-references. It is not a reproduction or paragraph-by-paragraph translation of the book.

<!-- MATH-CONTENT:START -->

# The Geometry and Topology of Macromolecules: complete mathematical theory card

> 中文: **The Geometry and Topology of Macromolecules**

## Source and coverage

- **Source location:** VII.2 §5
- **Branch:** applications
- **Definition statements:** 5
- **Theory statements:** 0
- **Formulae:** 5
- **Concept markers:** 3
- **Explicit references:** 1

## Rigorous definitions and definitional statements

### D1. Definition 1

- **Chinese term:** Definition 1
- **Evidence:** PDF p.864-866; confidence `medium`

Suppose we have a protein that consists of N atoms.

### D2. Definition 2

- **Chinese term:** Definition 2
- **Evidence:** PDF p.864-866; confidence `medium`

Finding this configuration would mean finding the roots of ∇ E(x), by newton’s method [II.4 §2.3] say, and then checking to see which root gives the lowest energy.

### D3. Definition 3

- **Chinese term:** Definition 3
- **Evidence:** PDF p.864-866; confidence `medium`

Now let R x denote the intersection of all such open half-spaces as y ranges over the positions of all other atoms: that is, R x consists of those points that are closer to x than to any other " atom.

### D4. Voronoi surface

- **Chinese term:** Voronoi surface
- **Evidence:** PDF p.864-866; confidence `medium`

The union of the boundaries, x ∂(R x), called a Voronoi surface, consists of triangles and pieces of planes and has the property that each point on the surface is equidistant from at least two atom positions.

### D5. tones

- **Chinese term:** tones
- **Evidence:** PDF p.864-866; confidence `medium`

The DNA double helix is wound around proteins called histones, which consist of about two hundred base pairs each, yielding chromatin, which is a sequence of such DNA-wrapped histones connected by short segments of DNA.


## Formulae and mathematical expressions

Formulae are transcribed from the PDF math fonts, script positions, and layout into Markdown LaTeX. Each item retains its Unicode source transcription, page, and confidence; `low` and `medium` items should be checked against the source page. Formula candidates that are incomplete or contain mixed prose are retained as plain-text source fragments instead of being sent to the math renderer.

### F1. mathematical-expression · PDF p.864 · `high`

$$
E_{i,j} (x_{i}, x_{j})
$$

- **Source transcription:** `Ei,j(xi, xj)`
- **Context:** and other proteins. Three-dimensional structures of Finally, it has recently been discovered that proteins do v˙ = -∇E(x), x˙ = v,
- **Transcription note:** clean mathematical typography

### F2. equation-or-identity · PDF p.864 · `high`

$$
v˙ = -\nabla E(x),
$$

- **Source transcription:** `v˙ = -∇E(x),`
- **Context:** Finally, it has recently been discovered that proteins do Ei,j(xi, xj) and Newton’s equations x˙ = v,
- **Transcription note:** clean mathematical typography

### F3. equation-or-identity · PDF p.864 · `high`

$$
x˙ = v,
$$

- **Source transcription:** `x˙ = v,`
- **Context:** Ei,j(xi, xj) and Newton’s equations v˙ = -∇E(x),
- **Transcription note:** clean mathematical typography

### F4. mathematical-expression · PDF p.864 · `medium`

$$
\nabla E(x),
$$

- **Source transcription:** `∇E(x),`
- **Context:** configuration would mean finding the roots of ∇E(x),
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F5. mathematical-expression · PDF p.865 · `high`

$$
\partial (R_{x x})
$$

- **Source transcription:** `x∂(Rx)`
- **Context:** " atom. The union of the boundaries, a Voronoi surface, consists of triangles and pieces of planes and has the property that each point on the sur-
- **Transcription note:** clean mathematical typography


## Theorems, propositions, and theory statements

No explicit theorem-like statement was detected in this source interval.

## Mathematical concept inventory

- **Voronoi surface — Voronoi surface** · PDF p.865
- **his- — his** · PDF p.865
- **tones — tones** · PDF p.865

## Expanded source cross-references

### R1. The Newton-Raphson Method: Recurrence Formulas (II.4 §2.3)

- **Chinese title:** The Newton-Raphson Method: Recurrence Formulas
- **Graph node:** `section-core-algorithm-2-3-the-newton-raphson-method-recurrence-formulas-65af597`
- **Occurrences:** 1
- **Evidence PDF pages:** 864
> configuration would mean finding the roots of ∇ E(x), by newton’s method [II.4 §2.3] say, and then checking to see which root gives the lowest energy. Again this is


## Verification boundary

Definition sentences, theory statements, and concept markers come from the PDF text layer; formulae are transcribed from math-font and geometric information. Every item retains a PDF page and confidence flag. Complex matrices, fractions, radicals, scripts, and multiline expressions should still be checked against the source PDF.

<!-- MATH-CONTENT:END -->
