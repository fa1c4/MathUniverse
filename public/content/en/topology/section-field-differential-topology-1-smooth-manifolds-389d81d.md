---
id: section-field-differential-topology-1-smooth-manifolds-389d81d
lang: en
name: Smooth Manifolds
name_other: 光滑流形
name_cn: 光滑流形
name_en: Smooth Manifolds
kind: section
kind_label: Source section
branch: topology
branch_name: Topology
summary: Within “Differential Topology,” this section develops the topic's definitions, questions, examples, and conceptual
  relationships for “Smooth Manifolds.” It is indexed as part of Topology and connected to the source hierarchy and every
  explicit cross-reference detected in the book.
summary_cn: 本节围绕“光滑流形”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“微分拓扑”以及拓扑知识体系中的位置。
summary_en: Within “Differential Topology,” this section develops the topic's definitions, questions, examples, and conceptual
  relationships for “Smooth Manifolds.” It is indexed as part of Topology and connected to the source hierarchy and every
  explicit cross-reference detected in the book.
intuition: ''
objects:
- coordinate chart
- coordinate system
- two
- transition function
- topological manifold
- differensmooth structure
- tiable
- smooth manifold
- differentiable
- give the
- same smooth structure
- differentiable
- same
key_ideas: []
questions:
- Can two spaces be continuously deformed into one another?
- How can computable invariants be constructed?
- How do local structures assemble globally?
section: IV.7 §1
book_page: 396
book_page_end: 398
pdf_page: 419
pdf_page_end: 421
author: C. H. Taubes
status: null
status_cn: null
status_en: null
level: 3
value: 2.45
color: '#2dd4bf'
keywords:
- 光滑流形
- Smooth Manifolds
- IV.7 §1
- 微分拓扑
- Differential Topology
- coordinate chart
- coordinate system
- two
- transition function
- topological manifold
- differensmooth structure
- tiable
- smooth manifold
- differentiable
- give the
- same smooth structure
- differentiable
- same
source_synopsis_en: ''
outline: []
parent: field-differential-topology
parent_article: field-differential-topology
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: a565c5051e33d8ce8909fab89d7827d3318f2a1fd6abde42982037bba604ee6c
source_character_count: 8612
content_path: en/topology/section-field-differential-topology-1-smooth-manifolds-389d81d.md
relations:
- target: field-differential-topology
  type: belongs_to
  label: belongs to
  note: Smooth Manifolds is a source-section node nested under Differential Topology.
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: section-article-i-3-some-fundamental-mathematical-definitions-5-3-differentiation-fb9ce5a
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Smooth Manifolds to Differentiation (I.3 §5.3); 1 occurrence(s) are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 420
  count: 1
  evidence_en:
  - R d , the function g(y) = f(φ - 1 (y)) (which is defined on a region of R d ) is differentiable [I.3 §5.3]. Calculus is
    impossible on a manifold if it does not admit charts
- target: concept-topological-spaces
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Smooth Manifolds to Topological Spaces (III.90); 1 occurrence(s) are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 419
  count: 1
  evidence_en:
  - region relate to those of the other. The transition function is a homeomorphism [III.90] between the regions φ(M ∩ N)
    and ψ(M ∩ N) .
math_content_version: 0.5.0
source_catalog_id: section-field-differential-topology-1-smooth-manifolds-389d81d
definition_count: 8
theory_statement_count: 1
formula_count: 18
concept_marker_count: 15
expanded_reference_count: 2
formula_confidence:
  high: 16
  medium: 1
  low: 1
---

# Smooth Manifolds

> 中文：**光滑流形**

## Overview

Within “Differential Topology,” this section develops the topic's definitions, questions, examples, and conceptual relationships for “Smooth Manifolds.” It is indexed as part of Topology and connected to the source hierarchy and every explicit cross-reference detected in the book.

## Knowledge-map coordinates

- Type: **Source section**
- Branch: **Topology**
- Source location: **IV.7 §1**
- Printed page: **396**
- PDF page: **419**
- Author: **C. H. Taubes**
- Parent article: **Differential Topology** / 微分拓扑

## Guiding questions

- Can two spaces be continuously deformed into one another?
- How can computable invariants be constructed?
- How do local structures assemble globally?

## Direct connections

- **belongs to** → **Differential Topology**: Smooth Manifolds is a source-section node nested under Differential Topology.
- **book cross-reference** → **Differentiation**: The source explicitly points from Smooth Manifolds to Differentiation (1 aggregated occurrence).
- **book cross-reference** → **Topological Spaces**: The source explicitly points from Smooth Manifolds to Topological Spaces (1 aggregated occurrence).

## Provenance and scope

This is an original structural synopsis based on the source hierarchy, page coordinates, and explicit cross-references. It is not a reproduction or paragraph-by-paragraph translation of the book.

<!-- MATH-CONTENT:START -->

# Smooth Manifolds: complete mathematical theory card

> 中文: **Smooth Manifolds**

## Source and coverage

- **Source location:** IV.7 §1
- **Branch:** topology
- **Definition statements:** 8
- **Theory statements:** 1
- **Formulae:** 18
- **Concept markers:** 15
- **Explicit references:** 2

## Rigorous definitions and definitional statements

### D1. Definition 1

- **Chinese term:** Definition 1
- **Evidence:** PDF p.419-421; confidence `medium`

What does it mean to say that a neighborhood “looks like a portion of standard Euclidean space”?

### D2. Definition 2

- **Chinese term:** Definition 2
- **Evidence:** PDF p.419-421; confidence `medium`

It means that there is a “nice” one-to-one map φ from the neighborhood into R d (with its usual notion of distance).

### D3. coordinate system

- **Chinese term:** coordinate 系统
- **Evidence:** PDF p.419-421; confidence `high`

If we do this, then the function φ is called a coordinate chart of the neighborhood, and any chosen basis for the linear functions on the Euclidean space is called a coordinate system.

### D4. transition function

- **Chinese term:** 转变函数
- **Evidence:** PDF p.419-421; confidence `high`

This composition of maps is called a transition function, and it tells you how the coordinates from one of the charts on the intersecting region relate to those of the other.

### D5. transition function

- **Chinese term:** 转变函数
- **Evidence:** PDF p.419-421; confidence `high`

If a manifold has a collection of charts for which all the transition functions are infinitely differentiable, then it is said to have a smooth structure, and it is called a smooth manifold.

### D6. coordinate chart

- **Chinese term:** coordinate chart
- **Evidence:** PDF p.419-421; confidence `high`

A function f, defined on a manifold, is said to be differentiable if, given any of its coordinate charts φ : N → R d, the function g(y) = f(φ - 1 (y)) (which is defined on a region of R d) is differentiable [I.3 §5.3].

### D7. transition function

- **Chinese term:** 转变函数
- **Evidence:** PDF p.419-421; confidence `high`

(Here the cube root of a negative number x is defined to be minus the cube root of - x.) What is the transition function between these two charts?

### D8. Definition 8

- **Chinese term:** Definition 8
- **Evidence:** PDF p.419-421; confidence `medium`

To see what this means, let us call the sets of charts K and L.


## Formulae and mathematical expressions

Formulae are transcribed from the PDF math fonts, script positions, and layout into Markdown LaTeX. Each item retains its Unicode source transcription, page, and confidence; `low` and `medium` items should be checked against the source page. Formula candidates that are incomplete or contain mixed prose are retained as plain-text source fragments instead of being sent to the math renderer.

### F1. mathematical-expression · PDF p.419 · `high`

$$
\phi : M \to \mathbb{R}^{d}
$$

- **Source transcription:** `φ : M →Rd`
- **Context:** intersect, and suppose that functions φ : M →Rdand
- **Transcription note:** clean mathematical typography

### F2. mathematical-expression · PDF p.419 · `high`

$$
\psi : N \to \mathbb{R}^{d}
$$

- **Source transcription:** `ψ : N →Rd`
- **Context:** ψ : N →Rdare used to give them each a coordinate
- **Transcription note:** clean mathematical typography

### F3. mathematical-expression · PDF p.419 · `high`

$$
\phi (M \cap N) \text{and} \psi (M \cap N) of\mathbb{R}^{d}
$$

- **Source transcription:** `φ(M ∩N) and ψ(M ∩N) of Rd`
- **Context:** chart. Then the intersection M ∩N is given two coordinate charts, and this gives us an identification between a point x in the first region, the corresponding point in the second is ψ(φ-1(x)). This composition of maps
- **Transcription note:** clean mathematical typography

### F4. mathematical-expression · PDF p.419 · `high`

$$
\psi (\phi ^{- 1} (x))
$$

- **Source transcription:** `ψ(φ-1(x))`
- **Context:** in the second is ψ(φ-1(x)). This composition of maps
- **Transcription note:** clean mathematical typography

### F5. mathematical-expression · PDF p.419 · `medium`

$$
\phi (M \cap N) \text{and} \psi (M \cap N).
$$

- **Source transcription:** `φ(M ∩N) and ψ(M ∩N).`
- **Context:** region relate to those of the other. The transition function is a homeomorphism [III.90] between the regions
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F6. equation-or-identity · PDF p.420 · `high`

$$
h(s) = s
$$

- **Source transcription:** `h(s) = s`
- **Context:** h(s) = s, and let us work out the corresponding func-
- **Transcription note:** clean mathematical typography

### F7. mathematical-expression · PDF p.420 · `high`

$$
\psi \phi ^{- 1}
$$

- **Source transcription:** `ψφ-1`
- **Context:** Euclidean region and use the transition function ψφ-1
- **Transcription note:** clean mathematical typography

### F8. equation-or-identity · PDF p.420 · `high`

$$
\psi (x) = x^{1 / 3}, so f(x) = h(x^{1 / 3} ) = x^{1 / 3}.
$$

- **Source transcription:** `ψ(x) = x1/3, so f(x) = h(x1/3) = x1/3.`
- **Context:** be the value of h at the point s corresponding to x. to map it to the second one. It is possible that the image will again be a rectangular grid, but in general it will be somewhat distorted. An illustration is given in figure 2.
- **Transcription note:** clean mathematical typography

### F9. equation-or-identity · PDF p.420 · `high`

$$
t = \phi (x) = x
$$

- **Source transcription:** `t = φ(x) = x`
- **Context:** to the point t = φ(x) = x in the first region, the cor-
- **Transcription note:** clean mathematical typography

### F10. equation-or-identity · PDF p.420 · `high`

$$
g(t) = t^{1 / 3}.
$$

- **Source transcription:** `g(t) = t1/3.`
- **Context:** responding function on the first region is g(t) = t1/3.
- **Transcription note:** clean mathematical typography

### F11. mathematical-expression · PDF p.420 · `high`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
\phi : N \to
```

- **Source transcription:** `φ : N →`
- **Context:** ferentiable if, given any of its coordinate charts φ : N →
- **Transcription note:** clean mathematical typography

### F12. equation-or-identity · PDF p.420 · `high`

$$
g(y) = f(\phi ^{- 1} (y))
$$

- **Source transcription:** `g(y) = f(φ-1(y))`
- **Context:** First, F is invertible and both F and F-1are continferentiable if, given any of its coordinate charts φ : N → uous. Second, the composition of F with any funcon a region of Rd) is differentiable [I.3 §5.3]. Calculus
- **Transcription note:** clean mathematical typography

### F13. definition · PDF p.420 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
\phi (x) = x.)
```

- **Source transcription:** `φ(x) = x.)`
- **Context:** tion φ to be defined by the simple formula φ(x) = x.)
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F14. mathematical-expression · PDF p.420 · `high`

$$
x^{1 / 3}
$$

- **Source transcription:** `x1/3`
- **Context:** The second represents x by the point x1/3. (Here the
- **Transcription note:** clean mathematical typography

### F15. mathematical-expression · PDF p.420 · `high`

$$
x \mapsto x^{1 / 3}
$$

- **Source transcription:** `x ↦x1/3`
- **Context:** the function x ↦x1/3is not φ-differentiable but it is
- **Transcription note:** clean mathematical typography

### F16. equation-or-identity · PDF p.420 · `high`

$$
\phi ^{- 1} (t) = t
$$

- **Source transcription:** `φ-1(t) = t`
- **Context:** region of R used for the first chart, then φ-1(t) = t, so
- **Transcription note:** clean mathematical typography

### F17. equation-or-identity · PDF p.420 · `high`

$$
\psi (\phi ^{- 1} (t)) = \psi (t) = t^{1 / 3}
$$

- **Source transcription:** `ψ(φ-1(t)) = ψ(t) = t1/3`
- **Context:** region of R used for the first chart, then φ-1(t) = t, so structure for the line, since any ψ-differentiable function becomes φ-differentiable once you compose it with the self-map F : t ↦t3.
- **Transcription note:** clean mathematical typography

### F18. mathematical-expression · PDF p.420 · `high`

$$
F : t \mapsto t^{3}.
$$

- **Source transcription:** `F : t ↦t3.`
- **Context:** with the self-map F : t ↦t3.
- **Transcription note:** clean mathematical typography


## Theorems, propositions, and theory statements

### T1. Formula / identity · PDF p.419-421 · `medium`

(Formally speaking, one is taking the function φ to be defined by the simple formula φ(x) = x.) The second represents x by the point x 1 / 3.


## Mathematical concept inventory

- **coordinate chart — coordinate chart** · PDF p.419
- **coordinate system — coordinate 系统** · PDF p.419
- **two — 二** · PDF p.419
- **transition function — 转变函数** · PDF p.419
- **topological manifold — topological 流形** · PDF p.420
- **differen- — differen** · PDF p.420
- **smooth structure — smooth 结构** · PDF p.420
- **tiable — tiable** · PDF p.420
- **smooth manifold — smooth 流形** · PDF p.420
- **differentiable — differentiable** · PDF p.420
- **give the — give** · PDF p.420
- **same smooth structure — 相同 smooth 结构** · PDF p.420
- **dif- — dif** · PDF p.420
- **ferentiable — ferentiable** · PDF p.420
- **same — 相同** · PDF p.420

## Expanded source cross-references

### R1. Differentiation (I.3 §5.3)

- **Chinese title:** Differentiation
- **Graph node:** `section-article-i-3-some-fundamental-mathematical-definitions-5-3-differentiation-fb9ce5a`
- **Occurrences:** 1
- **Evidence PDF pages:** 420
> R d, the function g(y) = f(φ - 1 (y)) (which is defined on a region of R d) is differentiable [I.3 §5.3]. Calculus is impossible on a manifold if it does not admit charts

### R2. Topological Spaces (III.90)

- **Chinese title:** 拓扑空间
- **Graph node:** `concept-topological-spaces`
- **Occurrences:** 1
- **Evidence PDF pages:** 419
> region relate to those of the other. The transition function is a homeomorphism [III.90] between the regions φ(M ∩ N) and ψ(M ∩ N).


## Verification boundary

Definition sentences, theory statements, and concept markers come from the PDF text layer; formulae are transcribed from math-font and geometric information. Every item retains a PDF page and confidence flag. Complex matrices, fractions, radicals, scripts, and multiline expressions should still be checked against the source PDF.

<!-- MATH-CONTENT:END -->
