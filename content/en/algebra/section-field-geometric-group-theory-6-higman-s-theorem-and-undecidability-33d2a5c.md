---
id: section-field-geometric-group-theory-6-higman-s-theorem-and-undecidability-33d2a5c
lang: en
name: Higman’s Theorem and Undecidability
name_other: Higman 定理与不可判定性
name_cn: Higman 定理与不可判定性
name_en: Higman’s Theorem and Undecidability
kind: section
kind_label: Source section
branch: algebra
branch_name: Algebra
summary: Within “Geometric and Combinatorial Group Theory,” this section situates a major result or conjecture and its role
  in the surrounding theory for “Higman’s Theorem and Undecidability.” It is indexed as part of Algebra and connected to the
  source hierarchy and every explicit cross-reference detected in the book.
summary_cn: 本节围绕“Higman 定理与不可判定性”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“几何与组合群论”以及代数知识体系中的位置。
summary_en: Within “Geometric and Combinatorial Group Theory,” this section situates a major result or conjecture and its
  role in the surrounding theory for “Higman’s Theorem and Undecidability.” It is indexed as part of Algebra and connected
  to the source hierarchy and every explicit cross-reference detected in the book.
intuition: ''
objects:
- a finitely
- generated group
- is recursively presentable if and only
- if it is isomorphic to a subgroup of a finitely presented
- group
- recursively enumerable
key_ideas: []
questions:
- What structure does an object carry?
- How can symmetries be classified?
- When are two structures isomorphic?
section: IV.10 §6
book_page: 439
book_page_end: 441
pdf_page: 462
pdf_page_end: 464
author: Martin R. Bridson
status: null
status_cn: null
status_en: null
level: 3
value: 2.45
color: '#f472b6'
keywords:
- Higman 定理与不可判定性
- Higman’s Theorem and Undecidability
- IV.10 §6
- 几何与组合群论
- Geometric and Combinatorial Group Theory
- a finitely
- generated group
- is recursively presentable if and only
- if it is isomorphic to a subgroup of a finitely presented
- group
- recursively enumerable
source_synopsis_en: ''
outline: []
parent: field-geometric-group-theory
parent_article: field-geometric-group-theory
content_status: deep-source-theory-card
translation_quality: curated
source_kind: theorem
source_sha256: 8e9b419cf754836b2f8e46e7be0a4ba7cd528211bea9db2f6f7d73ca24b0f471
source_character_count: 6771
content_path: en/algebra/section-field-geometric-group-theory-6-higman-s-theorem-and-undecidability-33d2a5c.md
relations:
- target: field-geometric-group-theory
  type: belongs_to
  label: belongs to
  note: Higman’s Theorem and Undecidability is a source-section node nested under Geometric and Combinatorial Group Theory.
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: section-field-differential-topology-2-4-dimension-3-178532b
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Higman’s Theorem and Undecidability to Dimension 3 (IV.7 §2.4); 1 occurrence(s)
    are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 463
  count: 1
  evidence_en:
  - in particular on Perelman’s solution to thurston’s geometrization conjecture [IV.7 §2.4].
- target: result-halting
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Higman’s Theorem and Undecidability to The Insolubility of the Halting Problem (V.20);
    1 occurrence(s) are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 462
  count: 1
  evidence_en:
  - then you might like to read the insolubility of the halting problem [V.20] before continuing with this section.)
math_content_version: 0.5.0
source_catalog_id: section-field-geometric-group-theory-6-higman-s-theorem-and-undecidability-33d2a5c
definition_count: 6
theory_statement_count: 13
formula_count: 8
concept_marker_count: 6
expanded_reference_count: 2
formula_confidence:
  high: 8
---

# Higman’s Theorem and Undecidability

> 中文：**Higman 定理与不可判定性**

## Overview

Within “Geometric and Combinatorial Group Theory,” this section situates a major result or conjecture and its role in the surrounding theory for “Higman’s Theorem and Undecidability.” It is indexed as part of Algebra and connected to the source hierarchy and every explicit cross-reference detected in the book.

## Knowledge-map coordinates

- Type: **Source section**
- Branch: **Algebra**
- Source location: **IV.10 §6**
- Printed page: **439**
- PDF page: **462**
- Author: **Martin R. Bridson**
- Parent article: **Geometric and Combinatorial Group Theory** / 几何与组合群论

## Guiding questions

- What structure does an object carry?
- How can symmetries be classified?
- When are two structures isomorphic?

## Direct connections

- **belongs to** → **Geometric and Combinatorial Group Theory**: Higman’s Theorem and Undecidability is a source-section node nested under Geometric and Combinatorial Group Theory.
- **book cross-reference** → **Dimension 3**: The source explicitly points from Higman’s Theorem and Undecidability to Dimension 3 (1 aggregated occurrence).
- **book cross-reference** → **Insolubility of the Halting Problem**: The source explicitly points from Higman’s Theorem and Undecidability to Insolubility of the Halting Problem (1 aggregated occurrence).

## Provenance and scope

This is an original structural synopsis based on the source hierarchy, page coordinates, and explicit cross-references. It is not a reproduction or paragraph-by-paragraph translation of the book.

<!-- MATH-CONTENT:START -->

# Higman’s Theorem and Undecidability: complete mathematical theory card

> 中文: **Higman’s Theorem and Undecidability**

## Source and coverage

- **Source location:** IV.10 §6
- **Branch:** algebra
- **Definition statements:** 6
- **Theory statements:** 13
- **Formulae:** 8
- **Concept markers:** 6
- **Explicit references:** 2

## Rigorous definitions and definitional statements

### D1. recursively enumerable

- **Chinese term:** recursively enumerable
- **Evidence:** PDF p.462-464; confidence `high`

(If you have no idea what this means, even roughly, then you might like to read the insolubility of the halting problem [V.20] before continuing with this section.) A set S of words over a finite alphabet A is called recursively enumerable if there is some algorithm (or more formally, Turing machine) that can produce a complete list of the elements of S.

### D2. Definition 2

- **Chinese term:** Definition 2
- **Evidence:** PDF p.462-464; confidence `medium`

The elements of S need not be listed in a sensible order, so having an algorithm that produces an exhaustive list of S does not mean that one can use the algorithm to determine that some given word w does not belong to S : if you imagine standing by your computer as it enumerates S, there will not in general come a time when you can say to yourself, “If it was going to appear, then it would have done so by now,” and therefore be certain that it is not in S.

### D3. generated group

- **Chinese term:** 生成群
- **Evidence:** PDF p.462-464; confidence `medium`

A finitely generated group is said to be recursively presentable if it has a presentation with a finite number of generators and a recursively enumerable set of defining relations.

### D4. if it is isomorphic to a subgroup of a finitely presented

- **Chinese term:** 有限生成地表述的if it 是 isomorphic subgroup
- **Evidence:** PDF p.462-464; confidence `medium`

Higman’s embedding theorem states that a finitely generated group G is recursively presentable if and only if it is isomorphic to a subgroup of a finitely presented group.

### D5. Definition 5

- **Chinese term:** Definition 5
- **Evidence:** PDF p.462-464; confidence `medium`

Britton’s lemma tells us that the word w m = t(b m ab - m)t - 1 (b m a - 1 b - m) equals 1 ∈ J if and only if m ∈ S, and by definition there is no algorithm to decide if m ∈ S, so we cannot decide which of the w m are relations.

### D6. group

- **Chinese term:** 群
- **Evidence:** PDF p.462-464; confidence `medium`

In particular, it contains a copy of Γ, and hence has an unsolvable word problem, which means that it cannot be a free group.


## Formulae and mathematical expressions

Formulae are transcribed from the PDF math fonts, script positions, and layout into Markdown LaTeX. Each item retains its Unicode source transcription, page, and confidence; `low` and `medium` items should be checked against the source page. Formula candidates that are incomplete or contain mixed prose are retained as plain-text source fragments instead of being sent to the math renderer.

### F1. equation-or-identity · PDF p.463 · `high`

$$
Γ = \langle A | R\rangle
$$

- **Source transcription:** `Γ = ⟨A | R⟩`
- **Context:** ple, suppose that Γ = ⟨A | R⟩is a finitely presented
- **Transcription note:** clean mathematical typography

### F2. mathematical-expression · PDF p.463 · `high`

$$
{a_{1},..., a_{n}}
$$

- **Source transcription:** `{a1,..., an}`
- **Context:** {a1,..., an} and no ai equals the identity in Γ. For each
- **Transcription note:** clean mathematical typography

### F3. equation-or-identity · PDF p.463 · `high`

$$
Q = \langle a_{1}, a_{2}, \cdot \cdot \cdot | a^{n}
$$

- **Source transcription:** `Q = ⟨a1, a2, · · · | an`
- **Context:** rationals under addition, in which the generator an corresponds to the fraction 1/n!: n= an-1 ∀n ⩾2⟩. Higman’s theorem tells us that Q can be embedded
- **Transcription note:** clean mathematical typography

### F4. inequality · PDF p.463 · `high`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
=_{n} a_{n - 1} \forall n \ge 2⟩.
```

- **Source transcription:** `n= an-1 ∀n ⩾2⟩.`
- **Context:** corresponds to the fraction 1/n!: Q = ⟨a1, a2, · · · | an Higman’s theorem tells us that Q can be embedded in a finitely presented group, but no truly explicit
- **Transcription note:** clean mathematical typography

### F5. definition · PDF p.463 · `high`

$$
\langle A, s, t | R, t^{- 1} (s^{i}a_{i}s^{- i} )t(s^{i}ws^{- i} ), i = 1,..., n\rangle.
$$

- **Source transcription:** `⟨A, s, t | R, t-1(siais-i)t(siws-i), i = 1,..., n⟩.`
- **Context:** word w made out of the letters in A and their inverses, define a group Γw to have presentation It is not hard to show that if w = 1 in Γ then Γw is the free group generated by s and t. If w ̸= 1, then Γw is
- **Transcription note:** clean mathematical typography

### F6. equation-or-identity · PDF p.463 · `high`

$$
J = \langle a, b, t | t(b^{n}ab^{- n} )t^{- 1} = b^{n}ab^{- n} \forall n \in S\rangle.
$$

- **Source transcription:** `J = ⟨a, b, t | t(bnab-n)t-1= bnab-n∀n ∈S⟩.`
- **Context:** able word problem: given such a set of integers S we consider This is the HNN extension of the free group F(a, b) associated with the identity map L →L, where L is the
- **Transcription note:** clean mathematical typography

### F7. mathematical-expression · PDF p.463 · `high`

$$
{b^{n}ab^{- n} : n \in S}
$$

- **Source transcription:** `{bnab-n: n ∈S}`
- **Context:** subgroup generated by {bnab-n: n ∈S}. Britton’s
- **Transcription note:** clean mathematical typography

### F8. definition · PDF p.463 · `high`

$$
w_{m} = t(b^{m} ab^{- m} )t^{- 1} (b^{m} a^{- 1} b^{- m} )
$$

- **Source transcription:** `wm = t(bmab-m)t-1(bma-1b-m)`
- **Context:** subgroup generated by {bnab-n: n ∈S}. Britton’s lemma tells us that the word equals 1 ∈J if and only if m ∈S, and by definition there is no algorithm to decide if m ∈S, so we cannot
- **Transcription note:** clean mathematical typography


## Theorems, propositions, and theory statements

### T1. Theorem · PDF p.462-464 · `high`

Higman’s Theorem and Undecidability We have seen that there are uncountably many (nonisomorphic) finitely generated groups.

### T2. Theorem · PDF p.462-464 · `high`

A complete answer to this question is provided by a beautiful and deep theorem proved by Graham Higman in 1961, which says, roughly, that the groups that arise are all those that are algorithmically describable.

### T3. Theorem · PDF p.462-464 · `high`

Higman’s embedding theorem states that a finitely generated group G is recursively presentable if and only if it is isomorphic to a subgroup of a finitely presented group.

### T4. Theorem · PDF p.462-464 · `high`

Higman’s theorem tells us that Q can be embedded in a finitely presented group, but no truly explicit embedding is known.

### T5. Theorem · PDF p.462-464 · `high`

The power of Higman’s theorem is illustrated by the ease with which it implies the celebrated undecidability results that were rightly regarded as watersheds of twentieth-century mathematics.

### T6. Formula / identity · PDF p.462-464 · `medium`

This is the HNN extension of the free group F(a, b) associated with the identity map L → L, where L is the subgroup generated by {b n ab - n : n ∈ S}.

### T7. Lemma · PDF p.462-464 · `medium`

Britton’s lemma tells us that the word w m = t(b m ab - m)t - 1 (b m a - 1 b - m) equals 1 ∈ J if and only if m ∈ S, and by definition there is no algorithm to decide if m ∈ S, so we cannot decide which of the w m are relations.

### T8. Theorem · PDF p.462-464 · `high`

That there exist finitely presented groups for which the word problem is unsolvable is a much deeper fact, but with Higman’s embedding theorem at hand the IV.

### T9. Formula / identity · PDF p.462-464 · `medium`

Branches of Mathematics proof becomes almost trivial: Higman tells us that J can be embedded in a finitely presented group Γ, and it is a relatively straightforward exercise to show that if one cannot decide which words in the generators of J represent the identity, then one cannot decide for arbitrary words in the generators of Γ either.

### T10. Formula / identity · PDF p.462-464 · `medium`

For example, suppose that Γ = ⟨ A | R ⟩ is a finitely presented group with an unsolvable word problem, where A = {a 1,..., a n} and no a i equals the identity in Γ.

### T11. Theory statement · PDF p.462-464 · `medium`

A variant of this argument shows that there is no algorithm to determine whether or not a given finitely presented group is trivial.

### T12. Theorem · PDF p.462-464 · `high`

By following a standard proof of this theorem with considerable care, Markov proved in 1958 that in dimensions 4 and above there is no algorithm to decide which compact manifolds (presented as simplicial complexes, for example) are homeomorphic.

### T13. Conjecture · PDF p.462-464 · `high`

This is an extremely deep theorem that relies in particular on Perelman’s solution to thurston’s geometrization conjecture [IV.7 §2.4].


## Mathematical concept inventory

- **a finitely — 有限生成地** · PDF p.463
- **generated group — 生成群** · PDF p.463
- **is recursively presentable if and only — 是 recursively presentable if与only** · PDF p.463
- **if it is isomorphic to a subgroup of a finitely presented — 有限生成地表述的if it 是 isomorphic subgroup** · PDF p.463
- **group — 群** · PDF p.463
- **recursively enumerable — recursively enumerable** · PDF p.462

## Expanded source cross-references

### R1. Dimension 3 (IV.7 §2.4)

- **Chinese title:** Dimension 3
- **Graph node:** `section-field-differential-topology-2-4-dimension-3-178532b`
- **Occurrences:** 1
- **Evidence PDF pages:** 463
> in particular on Perelman’s solution to thurston’s geometrization conjecture [IV.7 §2.4].

### R2. The Insolubility of the Halting Problem (V.20)

- **Chinese title:** 停机问题不可解
- **Graph node:** `result-halting`
- **Occurrences:** 1
- **Evidence PDF pages:** 462
> then you might like to read the insolubility of the halting problem [V.20] before continuing with this section.)


## Verification boundary

Definition sentences, theory statements, and concept markers come from the PDF text layer; formulae are transcribed from math-font and geometric information. Every item retains a PDF page and confidence flag. Complex matrices, fractions, radicals, scripts, and multiline expressions should still be checked against the source PDF.

<!-- MATH-CONTENT:END -->
