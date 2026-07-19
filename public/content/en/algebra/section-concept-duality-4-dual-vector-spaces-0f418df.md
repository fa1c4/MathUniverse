---
id: section-concept-duality-4-dual-vector-spaces-0f418df
lang: en
name: Dual Vector Spaces
name_other: 对偶向量空间
name_cn: 对偶向量空间
name_en: Dual Vector Spaces
kind: section
kind_label: Source section
branch: algebra
branch_name: Algebra
summary: Within “Duality,” this section develops the topic's definitions, questions, examples, and conceptual relationships
  for “Dual Vector Spaces.” It is indexed as part of Algebra and connected to the source hierarchy and every explicit cross-reference
  detected in the book.
summary_cn: 本节围绕“对偶向量空间”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“对偶性”以及代数知识体系中的位置。
summary_en: Within “Duality,” this section develops the topic's definitions, questions, examples, and conceptual relationships
  for “Dual Vector Spaces.” It is indexed as part of Algebra and connected to the source hierarchy and every explicit cross-reference
  detected in the book.
intuition: ''
objects:
- dual
- space
- linear functionals
- adjoint
- continuous
- all
- pairings
key_ideas: []
questions:
- What structure does an object carry?
- How can symmetries be classified?
- When are two structures isomorphic?
section: III.19 §4
book_page: 188
book_page_end: 189
pdf_page: 211
pdf_page_end: 212
author: null
status: null
status_cn: null
status_en: null
level: 3
value: 2.45
color: '#f472b6'
keywords:
- 对偶向量空间
- Dual Vector Spaces
- III.19 §4
- 对偶性
- Duality
- dual
- space
- linear functionals
- adjoint
- continuous
- all
- pairings
source_synopsis_en: ''
outline: []
parent: concept-duality
parent_article: concept-duality
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: 85a2a072134e5bd1a64e8485b649548fdd0bd177e0a35e93b478ff4d8d1c2232
source_character_count: 3494
content_path: en/algebra/section-concept-duality-4-dual-vector-spaces-0f418df.md
relations:
- target: concept-duality
  type: belongs_to
  label: belongs to
  note: Dual Vector Spaces is a source-section node nested under Duality.
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: concept-function-spaces
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Dual Vector Spaces to Function Spaces (III.29); 1 occurrence(s) are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 211
  count: 1
  evidence_en:
  - ple of a Banach space (such as one of the spaces discussed in function spaces [III.29]), it can be extremely useful to
    have an explicit description of the dual space.
- target: section-article-i-3-some-fundamental-mathematical-definitions-4-2-linear-maps-and-matrices-10518ab
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Dual Vector Spaces to Linear Maps and Matrices (I.3 §4.2); 1 occurrence(s) are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 211
  count: 1
  evidence_en:
  - space as well. Suppose that T is a linear map [I.3 §4.2] from a vector space V to a vector space W . If we are given an
    ele-
- target: concept-banach-spaces
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Dual Vector Spaces to Normed Spaces and Banach Spaces (III.62); 1 occurrence(s)
    are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 211
  count: 1
  evidence_en:
  - tion of the dual space may well change. For instance, if X is a real banach space [III.62], then X ∗ is defined to be
    the space of all continuous linear functionals
- target: section-article-i-3-some-fundamental-mathematical-definitions-2-3-vector-spaces-106b051
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Dual Vector Spaces to Vector Spaces (I.3 §2.3); 1 occurrence(s) are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 211
  count: 1
  evidence_en:
  - Dual Vector Spaces Let V be a vector space [I.3 §2.3], over R , say. The dual space V ∗ is defined to be the set of all
    linear functionals
math_content_version: 0.5.0
source_catalog_id: section-concept-duality-4-dual-vector-spaces-0f418df
definition_count: 6
theory_statement_count: 1
formula_count: 18
concept_marker_count: 7
expanded_reference_count: 4
formula_confidence:
  high: 15
  low: 2
  medium: 1
---

# Dual Vector Spaces

> 中文：**对偶向量空间**

## Overview

Within “Duality,” this section develops the topic's definitions, questions, examples, and conceptual relationships for “Dual Vector Spaces.” It is indexed as part of Algebra and connected to the source hierarchy and every explicit cross-reference detected in the book.

## Knowledge-map coordinates

- Type: **Source section**
- Branch: **Algebra**
- Source location: **III.19 §4**
- Printed page: **188**
- PDF page: **211**
- Parent article: **Duality** / 对偶性

## Guiding questions

- What structure does an object carry?
- How can symmetries be classified?
- When are two structures isomorphic?

## Direct connections

- **belongs to** → **Duality**: Dual Vector Spaces is a source-section node nested under Duality.
- **book cross-reference** → **Function Spaces**: The source explicitly points from Dual Vector Spaces to Function Spaces (1 aggregated occurrence).
- **book cross-reference** → **Linear Maps and Matrices**: The source explicitly points from Dual Vector Spaces to Linear Maps and Matrices (1 aggregated occurrence).
- **book cross-reference** → **Normed Spaces and Banach Spaces**: The source explicitly points from Dual Vector Spaces to Normed Spaces and Banach Spaces (1 aggregated occurrence).
- **book cross-reference** → **Vector Spaces**: The source explicitly points from Dual Vector Spaces to Vector Spaces (1 aggregated occurrence).

## Provenance and scope

This is an original structural synopsis based on the source hierarchy, page coordinates, and explicit cross-references. It is not a reproduction or paragraph-by-paragraph translation of the book.

<!-- MATH-CONTENT:START -->

# Dual Vector Spaces: complete mathematical theory card

> 中文: **Dual Vector Spaces**

## Source and coverage

- **Source location:** III.19 §4
- **Branch:** algebra
- **Definition statements:** 6
- **Theory statements:** 1
- **Formulae:** 18
- **Concept markers:** 7
- **Explicit references:** 4

## Rigorous definitions and definitional statements

### D1. linear functionals

- **Chinese term:** 线性 functionals
- **Evidence:** PDF p.211-212; confidence `high`

The dual space V ∗ is defined to be the set of all linear functionals on V : that is, linear maps from V to R.

### D2. Definition 2

- **Chinese term:** Definition 2
- **Evidence:** PDF p.211-212; confidence `medium`

This map, which is denoted by T ∗ w ∗, is easily checked to be linear.

### D3. Definition 3

- **Chinese term:** Definition 3
- **Evidence:** PDF p.211-212; confidence `medium`

If V and W are finite dimensional, then (T ∗) ∗ = T, so in this case we find that T is an injection if and only if T ∗ is a surjection, and vice versa.

### D4. linear functionals

- **Chinese term:** 线性 functionals
- **Evidence:** PDF p.211-212; confidence `high`

For instance, if X is a real banach space [III.62], then X ∗ is defined to be the space of all continuous linear functionals from X to R, rather than the space of all linear functionals.

### D5. continuous

- **Chinese term:** 连续
- **Evidence:** PDF p.211-212; confidence `high`

This space is also a Banach space: the norm of a continuous linear functional f is defined to be sup {| f(x) | : x ∈ X, ∥ x ∥ ⩽ 1}.

### D6. pairings

- **Chinese term:** pairings
- **Evidence:** PDF p.211-212; confidence `medium`

Functions like β are called pairings.


## Formulae and mathematical expressions

Formulae are transcribed from the PDF math fonts, script positions, and layout into Markdown LaTeX. Each item retains its Unicode source transcription, page, and confidence; `low` and `medium` items should be checked against the source page. Formula candidates that are incomplete or contain mixed prose are retained as plain-text source fragments instead of being sent to the math renderer.

### F1. equation-or-identity · PDF p.211 · `high`

$$
v \ne v^{\\text{prime}},
$$

- **Source transcription:** `v ̸= v′,`
- **Context:** Suppose that T∗is a surjection. Then if v ̸= v′,
- **Transcription note:** clean mathematical typography

### F2. equation-or-identity · PDF p.211 · `high`

$$
v^{\ast} (v) \ne v^{\ast} (v^{\\text{prime}})
$$

- **Source transcription:** `v∗(v) ̸= v∗(v′)`
- **Context:** g from the dual of B to the dual of A. Suppose that T∗is a surjection. Then if v ̸= v′, implies that Tv ̸= Tv′, which proves that T is an injection. We can also prove that if T∗is an injection, then
- **Transcription note:** clean mathematical typography

### F3. equation-or-identity · PDF p.211 · `high`

$$
T^{\ast} w^{\ast} = v^{\ast}
$$

- **Source transcription:** `T∗w∗= v∗`
- **Context:** g from the dual of B to the dual of A. Suppose that T∗is a surjection. Then if v ̸= v′, implies that Tv ̸= Tv′, which proves that T is an injection. We can also prove that if T∗is an injection, then
- **Transcription note:** clean mathematical typography

### F4. mathematical-expression · PDF p.211 · `high`

$$
w^{\ast} \in W^{\ast}
$$

- **Source transcription:** `w∗∈W∗`
- **Context:** g from the dual of B to the dual of A. Suppose that T∗is a surjection. Then if v ̸= v′, implies that Tv ̸= Tv′, which proves that T is an injection. We can also prove that if T∗is an injection, then
- **Transcription note:** clean mathematical typography

### F5. equation-or-identity · PDF p.211 · `low`

$$
T_{\ast} w_{\ast} (v_{\\text{prime}}) T^{\ast} w^{\ast} (v) \ne
$$

- **Source transcription:** `T∗w∗(v′) T∗w∗(v) ̸=`
- **Context:** g from the dual of B to the dual of A. Suppose that T∗is a surjection. Then if v ̸= v′, implies that Tv ̸= Tv′, which proves that T is an injection. We can also prove that if T∗is an injection, then
- **Transcription note:** expression appears truncated

### F6. equation-or-identity · PDF p.211 · `high`

$$
w^{\ast} (Tv) \ne w^{\ast} (Tv^{\\text{prime}})
$$

- **Source transcription:** `w∗(Tv) ̸= w∗(Tv′)`
- **Context:** g from the dual of B to the dual of A. Suppose that T∗is a surjection. Then if v ̸= v′, implies that Tv ̸= Tv′, which proves that T is an injection. We can also prove that if T∗is an injection, then
- **Transcription note:** clean mathematical typography

### F7. equation-or-identity · PDF p.211 · `high`

$$
Tv \ne Tv^{\\text{prime}}
$$

- **Source transcription:** `Tv ̸= Tv′`
- **Context:** implies that Tv ̸= Tv′, which proves that T is an injec-
- **Transcription note:** clean mathematical typography

### F8. equation-or-identity · PDF p.211 · `high`

$$
w^{\ast} (Tv) = 0
$$

- **Source transcription:** `w∗(Tv) = 0`
- **Context:** a nonzero linear functional w∗such that w∗(Tv) = 0
- **Transcription note:** clean mathematical typography

### F9. equation-or-identity · PDF p.211 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
T^{\ast} w^{\ast} =
```

- **Source transcription:** `T∗w∗=`
- **Context:** for every v ∈V, and hence such that T∗w∗= 0, which
- **Transcription note:** expression appears truncated

### F10. equation-or-identity · PDF p.211 · `high`

$$
(T^{\ast} )^{\ast} = T
$$

- **Source transcription:** `(T∗)∗= T`
- **Context:** dimensional, then (T∗)∗= T, so in this case we find
- **Transcription note:** clean mathematical typography

### F11. definition · PDF p.211 · `high`

$$
{|f(x)| : x \in X, ∥x∥\le 1}. \text{if} X
$$

- **Source transcription:** `{|f(x)| : x ∈X, ∥x∥⩽1}. If X`
- **Context:** tionals. This space is also a Banach space: the norm of a continuous linear functional f is defined to be ple of a Banach space (such as one of the spaces discussed in function spaces [III.29]), it can be extremely
- **Transcription note:** clean mathematical typography

### F12. definition · PDF p.211 · `high`

$$
y \in Y.
$$

- **Source transcription:** `y ∈Y.`
- **Context:** functional φy defined on X, in such a way that every continuous linear functional is equal to φy for some From this perspective, it is more natural to regard X and Y as having the same status. We can reflect this in
- **Transcription note:** clean mathematical typography

### F13. mathematical-expression · PDF p.211 · `high`

$$
\phi _{y}(x)
$$

- **Source transcription:** `φy(x)`
- **Context:** our notation by writing ⟨x, y⟩instead of φy(x). If we
- **Transcription note:** clean mathematical typography

### F14. mathematical-expression · PDF p.211 · `medium`

$$
\langle \cdot, \cdot \rangle
$$

- **Source transcription:** `⟨·, ·⟩`
- **Context:** the map ⟨·, ·⟩, which takes the pair (x, y) to the real
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F15. mathematical-expression · PDF p.211 · `high`

$$
w^{\ast} (Tv)
$$

- **Source transcription:** `w∗(Tv)`
- **Context:** that takes v to the real number w∗(Tv). This map,
- **Transcription note:** clean mathematical typography

### F16. mathematical-expression · PDF p.211 · `high`

$$
T^{\ast} w^{\ast}
$$

- **Source transcription:** `T∗w∗`
- **Context:** which is denoted by T∗w∗, is easily checked to be lin-
- **Transcription note:** clean mathematical typography

### F17. mathematical-expression · PDF p.211 · `high`

$$
\beta : A \times B \to S
$$

- **Source transcription:** `β : A × B →S`
- **Context:** a function β : A × B →S that is a structure-preserving
- **Transcription note:** clean mathematical typography

### F18. mathematical-expression · PDF p.211 · `high`

$$
V^{\ast}.
$$

- **Source transcription:** `V∗.`
- **Context:** ear. The function T∗is itself a linear map, called the adjoint of T, and it takes elements of W∗to elements III. Mathematical Concepts
- **Transcription note:** clean mathematical typography


## Theorems, propositions, and theory statements

### T1. Theory statement · PDF p.211-212 · `medium`

This implies that Tv ̸= Tv ′, which proves that T is an injection.


## Mathematical concept inventory

- **dual — dual** · PDF p.211
- **space — 空间** · PDF p.211
- **linear functionals — 线性 functionals** · PDF p.211
- **adjoint — adjoint** · PDF p.211
- **continuous — 连续** · PDF p.211
- **all — 所有** · PDF p.211
- **pairings — pairings** · PDF p.212

## Expanded source cross-references

### R1. Vector Spaces (I.3 §2.3)

- **Chinese title:** Vector Spaces
- **Graph node:** `section-article-i-3-some-fundamental-mathematical-definitions-2-3-vector-spaces-106b051`
- **Occurrences:** 1
- **Evidence PDF pages:** 211
> Dual Vector Spaces Let V be a vector space [I.3 §2.3], over R, say. The dual space V ∗ is defined to be the set of all linear functionals

### R2. Linear Maps and Matrices (I.3 §4.2)

- **Chinese title:** Linear Maps and Matrices
- **Graph node:** `section-article-i-3-some-fundamental-mathematical-definitions-4-2-linear-maps-and-matrices-10518ab`
- **Occurrences:** 1
- **Evidence PDF pages:** 211
> space as well. Suppose that T is a linear map [I.3 §4.2] from a vector space V to a vector space W. If we are given an ele-

### R3. Function Spaces (III.29)

- **Chinese title:** 函数空间
- **Graph node:** `concept-function-spaces`
- **Occurrences:** 1
- **Evidence PDF pages:** 211
> ple of a Banach space (such as one of the spaces discussed in function spaces [III.29]), it can be extremely useful to have an explicit description of the dual space.

### R4. Normed Spaces and Banach Spaces (III.62)

- **Chinese title:** 赋范空间与巴拿赫空间
- **Graph node:** `concept-banach-spaces`
- **Occurrences:** 1
- **Evidence PDF pages:** 211
> tion of the dual space may well change. For instance, if X is a real banach space [III.62], then X ∗ is defined to be the space of all continuous linear functionals


## Verification boundary

Definition sentences, theory statements, and concept markers come from the PDF text layer; formulae are transcribed from math-font and geometric information. Every item retains a PDF page and confidence flag. Complex matrices, fractions, radicals, scripts, and multiline expressions should still be checked against the source PDF.

<!-- MATH-CONTENT:END -->
