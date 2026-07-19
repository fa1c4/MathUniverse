---
id: concept-matroids
lang: en
name: Matroids
name_other: 拟阵
name_cn: 拟阵
name_en: Matroids
kind: concept
kind_label: Mathematical concept
branch: combinatorics
branch_name: Combinatorics
summary: Matroids is presented as a central concept associated with Combinatorics. The knowledge card records its mathematical
  role, motivating questions, representative structure, and links to neighboring topics.
summary_cn: 抽象线性独立和图中无环结构的组合对象。
summary_en: Matroids is presented as a central concept associated with Combinatorics. The knowledge card records its mathematical
  role, motivating questions, representative structure, and links to neighboring topics.
intuition: ''
objects:
- Dominic Welsh
- matroid
- independent sets
- exchange axiom
- cycle
- spanning tree
- rank
- basis
- minimum connector problem
- isomorphic
- greedy algorithm
- the greedy algorithm works on
- for all weight
- functions
- if and only if
- is the collection of independent sets of a matroid
key_ideas: []
questions:
- How many objects are there?
- What is the largest structure satisfying the constraints?
- What does a typical random structure look like?
section: III.54
book_page: 244
book_page_end: 246
pdf_page: 267
pdf_page_end: 269
author: Dominic Welsh
status: null
status_cn: null
status_en: null
level: 2
value: 3.2
color: '#34d399'
keywords:
- 拟阵
- Matroids
- III.54
- 组合数学
- Combinatorics
- Dominic Welsh
- matroid
- independent sets
- exchange axiom
- cycle
- spanning tree
- rank
- basis
- minimum connector problem
- isomorphic
- greedy algorithm
- the greedy algorithm works on
- for all weight
- functions
- if and only if
- is the collection of independent sets of a matroid
source_synopsis_en: Matroids is presented as a central concept associated with Combinatorics. The knowledge card records its
  mathematical role, motivating questions, representative structure, and links to neighboring topics.
outline: []
parent: null
parent_article: null
content_status: deep-source-theory-card
translation_quality: curated
source_kind: null
source_sha256: 8be9761946095e5f56d58172e3eae2139578f73e9244ed3751e1299d7f057ab9
source_character_count: null
content_path: en/combinatorics/concept-matroids.md
relations:
- target: branch-combinatorics
  type: belongs_to
  label: belongs to
  note: Matroids belongs to Combinatorics.
  directed: true
  weight: 0.55
  hidden: true
  layer: curated
- target: concept-graphs
  type: generalizes
  label: generalizes
  note: Matroids generalizes Graphs.
  directed: true
  weight: 1.0
  hidden: false
  layer: curated
- target: concept-modular-arithmetic
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Matroids to Modular Arithmetic (III.58); 1 occurrence(s) are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 268
  count: 1
  evidence_en:
  - the field F 2 of integers mod 2 (see modular arithmetic [III.58]). If G has n vertices and one associates with each vertex
    a basis element of F n
- target: section-article-i-3-some-fundamental-mathematical-definitions-2-3-vector-spaces-106b051
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Matroids to Vector Spaces (I.3 §2.3); 1 occurrence(s) are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 267
  count: 1
  evidence_en:
  - dients of the structure of a set of vectors in a vector space [I.3 §2.3], while avoiding any explicit mention of linear
    independence.
math_content_version: 0.5.0
source_catalog_id: concept-matroids
definition_count: 9
theory_statement_count: 2
formula_count: 9
concept_marker_count: 18
expanded_reference_count: 2
formula_confidence:
  medium: 5
  high: 3
  low: 1
---

# Matroids

> 中文：**拟阵**

## Overview

Matroids is presented as a central concept associated with Combinatorics. The knowledge card records its mathematical role, motivating questions, representative structure, and links to neighboring topics.

## Knowledge-map coordinates

- Type: **Mathematical concept**
- Branch: **Combinatorics**
- Source location: **III.54**
- Printed page: **244**
- PDF page: **267**
- Author: **Dominic Welsh**

## Guiding questions

- How many objects are there?
- What is the largest structure satisfying the constraints?
- What does a typical random structure look like?

## Direct connections

- **belongs to** → **Combinatorics**: Matroids belongs to Combinatorics.
- **generalizes** → **Graphs**: Matroids generalizes Graphs.
- **book cross-reference** → **Modular Arithmetic**: The source explicitly points from Matroids to Modular Arithmetic (1 aggregated occurrence).
- **book cross-reference** → **Vector Spaces**: The source explicitly points from Matroids to Vector Spaces (1 aggregated occurrence).

## Provenance and scope

This is an original structural synopsis based on the source hierarchy, page coordinates, and explicit cross-references. It is not a reproduction or paragraph-by-paragraph translation of the book.

<!-- MATH-CONTENT:START -->

# Matroids: complete mathematical theory card

> 中文: **拟阵**

## Source and coverage

- **Source location:** III.54
- **Branch:** combinatorics
- **Definition statements:** 9
- **Theory statements:** 2
- **Formulae:** 9
- **Concept markers:** 18
- **Explicit references:** 2

## Rigorous definitions and definitional statements

### D1. independent sets

- **Chinese term:** independent 集合
- **Evidence:** PDF p.267-269; confidence `high`

Thus, formally, a matroid is defined to be a finite set E together with a family of subsets of E which are called the independent sets and which satisfy the following axioms.

### D2. exchange axiom

- **Chinese term:** exchange axiom
- **Evidence:** PDF p.267-269; confidence `high`

Property (iii) is called the exchange axiom.

### D3. independent sets

- **Chinese term:** independent 集合
- **Evidence:** PDF p.267-269; confidence `medium`

Matroids b b G : H : a c a c d d Figure 1 Two graphs giving rise to the same matroid. in a vector space with the “independent sets” being the usual linearly independent ones: in this case the exchange axiom is known as Steinitz’s exchange lemma.

### D4. if and only if

- **Chinese term:** if与only if
- **Evidence:** PDF p.267-269; confidence `medium`

A set of edges will then be independent if and only if the corresponding vectors in F n 2 are linearly independent.

### D5. independent sets

- **Chinese term:** independent 集合
- **Evidence:** PDF p.267-269; confidence `medium`

Note that the collection of the independent sets (in a graph) conveys part of the information present in the graph, but by no means all of it.

### D6. ning tree

- **Chinese term:** ning tree
- **Evidence:** PDF p.267-269; confidence `high`

Such a tree is called a spanning tree of G.

### D7. matroid

- **Chinese term:** matroid
- **Evidence:** PDF p.267-269; confidence `high`

This common size is called the rank of the matroid and, by analogy with vector spaces, a maximal independent set in a matroid is called a basis.

### D8. greedy algorithm

- **Chinese term:** greedy 算法
- **Evidence:** PDF p.267-269; confidence `medium`

Because of the way it works, the algorithm is known as a greedy algorithm.

### D9. the greedy algorithm works on

- **Chinese term:** greedy 算法 works
- **Evidence:** PDF p.267-269; confidence `medium`

It turns out that the following is true: the greedy algorithm works on I for all weight functions w if and only if I is the collection of independent sets of a matroid.


## Formulae and mathematical expressions

Formulae are transcribed from the PDF math fonts, script positions, and layout into Markdown LaTeX. Each item retains its Unicode source transcription, page, and confidence; `low` and `medium` items should be checked against the source page. Formula candidates that are incomplete or contain mixed prose are retained as plain-text source fragments instead of being sent to the math renderer.

### F1. mathematical-expression · PDF p.267 · `medium`

$$
A \cup {x}
$$

- **Source transcription:** `A ∪{x}`
- **Context:** not in A such that A ∪{x} is also independent.
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F2. mathematical-expression · PDF p.268 · `high`

$$
(v_{1}, v_{2}), (v_{2}, v_{3}),...,
$$

- **Source transcription:** `(v1, v2), (v2, v3),...,`
- **Context:** collection of edges of the form (v1, v2), (v2, v3),...,
- **Transcription note:** clean mathematical typography

### F3. mathematical-expression · PDF p.268 · `high`

$$
(v_{k - 1}, v_{k}), (v_{k}, v_{1})
$$

- **Source transcription:** `(vk-1, vk), (vk, v1)`
- **Context:** (vk-1, vk), (vk, v1), where the vi are distinct vertices.
- **Transcription note:** clean mathematical typography

### F4. mathematical-expression · PDF p.268 · `medium`

$$
(a, b), (b, c),
$$

- **Source transcription:** `(a, b), (b, c),`
- **Context:** rithm would successively select the edges (a, b), (b, c),
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F5. mathematical-expression · PDF p.268 · `medium`

$$
(d, f ), (e, f ), (c, d)
$$

- **Source transcription:** `(d, f), (e, f), (c, d)`
- **Context:** rithm would successively select the edges (a, b), (b, c), graph, but by no means all of it. For example, consider the graphs G and H in figure 1. As graphs, G and H weight 1 + 2 + 3 + 5 + 7 = 18. Because of the way it
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F6. equation-or-identity · PDF p.268 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
+ 2 + 3 + 5 + 7 =
```

- **Source transcription:** `+ 2 + 3 + 5 + 7 =`
- **Context:** weight 1 + 2 + 3 + 5 + 7 = 18. Because of the way it
- **Transcription note:** expression appears truncated

### F7. mathematical-expression · PDF p.268 · `medium`

$$
{a, b, c, d}
$$

- **Source transcription:** `{a, b, c, d}`
- **Context:** {a, b, c, d} (the independent sets are all subsets of size
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F8. mathematical-expression · PDF p.268 · `medium`

$$
{a, b, c}
$$

- **Source transcription:** `{a, b, c}`
- **Context:** less than or equal to 3, except for {a, b, c}). Note that
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F9. mathematical-expression · PDF p.269 · `high`

$$
B \in I.
$$

- **Source transcription:** `B ∈I.`
- **Context:** E with the property that if A ∈I and B ⊆A, then B ∈I.
- **Transcription note:** clean mathematical typography


## Theorems, propositions, and theory statements

### T1. Axiom · PDF p.267-269 · `high`

Property (iii) is called the exchange axiom.

### T2. Lemma · PDF p.267-269 · `high`

Matroids b b G : H : a c a c d d Figure 1 Two graphs giving rise to the same matroid. in a vector space with the “independent sets” being the usual linearly independent ones: in this case the exchange axiom is known as Steinitz’s exchange lemma.


## Mathematical concept inventory

- **Dominic Welsh — Dominic Welsh** · PDF p.267
- **matroid — matroid** · PDF p.267
- **independent sets — independent 集合** · PDF p.267
- **exchange axiom — exchange axiom** · PDF p.267
- **cycle — cycle** · PDF p.268
- **span- — span** · PDF p.268
- **ning tree — ning tree** · PDF p.268
- **rank — rank** · PDF p.268
- **basis — basis** · PDF p.268
- **minimum connector problem — minimum connector 问题** · PDF p.268
- **isomorphic — isomorphic** · PDF p.268
- **greedy algorithm — greedy 算法** · PDF p.268
- **the greedy algorithm works on — greedy 算法 works** · PDF p.269
- **for all weight — 所有 weight** · PDF p.269
- **functions — 函数** · PDF p.269
- **if and only if — if与only if** · PDF p.269
- **is the collection of indepen- — indepen的是 collection** · PDF p.269
- **dent sets of a matroid — matroid的dent 集合** · PDF p.269

## Expanded source cross-references

### R1. Vector Spaces (I.3 §2.3)

- **Chinese title:** Vector Spaces
- **Graph node:** `section-article-i-3-some-fundamental-mathematical-definitions-2-3-vector-spaces-106b051`
- **Occurrences:** 1
- **Evidence PDF pages:** 267
> dients of the structure of a set of vectors in a vector space [I.3 §2.3], while avoiding any explicit mention of linear independence.

### R2. Modular Arithmetic (III.58)

- **Chinese title:** 模算术
- **Graph node:** `concept-modular-arithmetic`
- **Occurrences:** 1
- **Evidence PDF pages:** 268
> the field F 2 of integers mod 2 (see modular arithmetic [III.58]). If G has n vertices and one associates with each vertex a basis element of F n


## Verification boundary

Definition sentences, theory statements, and concept markers come from the PDF text layer; formulae are transcribed from math-font and geometric information. Every item retains a PDF page and confidence flag. Complex matrices, fractions, radicals, scripts, and multiline expressions should still be checked against the source PDF.

<!-- MATH-CONTENT:END -->
