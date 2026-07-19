---
id: section-field-operator-algebras-2-2-factors-3162fc1
lang: en
name: Factors
name_other: 因子
name_cn: 因子
name_en: Factors
kind: section
kind_label: Source section
branch: analysis
branch_name: Analysis
summary: Within “Operator Algebras,” this section develops the topic's definitions, questions, examples, and conceptual relationships
  for “Factors.” It is indexed as part of Analysis and connected to the source hierarchy and every explicit cross-reference
  detected in the book.
summary_cn: 本节围绕“因子”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“算子代数”以及分析知识体系中的位置。
summary_en: Within “Operator Algebras,” this section develops the topic's definitions, questions, examples, and conceptual
  relationships for “Factors.” It is indexed as part of Analysis and connected to the source hierarchy and every explicit
  cross-reference detected in the book.
intuition: ''
objects:
- factor
- center
- type I
- not
- type
- real numbers
- regular representation
- state
- faithful
key_ideas: []
questions:
- Does a limit exist?
- Can error be controlled?
- What does the spectrum of a function or operator reveal?
section: IV.15 §2.2
book_page: 516
book_page_end: 517
pdf_page: 539
pdf_page_end: 540
author: Nigel Higson and John Roe
status: null
status_cn: null
status_en: null
level: 4
value: 1.9200000000000002
color: '#fb7185'
keywords:
- 因子
- Factors
- IV.15 §2.2
- 算子代数
- Operator Algebras
- factor
- center
- type I
- not
- type
- real numbers
- regular representation
- state
- faithful
source_synopsis_en: ''
outline: []
parent: section-field-operator-algebras-2-von-neumann-algebras-8260e56
parent_article: field-operator-algebras
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: df92fa5b49e7491a37dfb0e684ff9a263cb07c9e6f22230f021cbe9d1464c010
source_character_count: 4775
content_path: en/analysis/section-field-operator-algebras-2-2-factors-3162fc1.md
relations:
- target: section-field-operator-algebras-2-von-neumann-algebras-8260e56
  type: belongs_to
  label: belongs to
  note: Factors is a source-section node nested under Von Neumann Algebras.
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: section-field-algebraic-topology-2-homotopy-groups-5b70090
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Factors to Homotopy Groups (IV.6 §2); 1 occurrence(s) are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 540
  count: 1
  evidence_en:
  - the construction of the previous paragraph from the fundamental group [IV.6 §2] of some compact space.
- target: section-article-i-3-some-fundamental-mathematical-definitions-6-4-topology-7f1a31b
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Factors to Topology (I.3 §6.4); 1 occurrence(s) are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 540
  count: 1
  evidence_en:
  - theory has found unexpected applications in topology [I.3 §6.4]. Many important topological concepts, such as Betti numbers,
    are defined as the (integer-valued)
math_content_version: 0.5.0
source_catalog_id: section-field-operator-algebras-2-2-factors-3162fc1
definition_count: 5
theory_statement_count: 5
formula_count: 13
concept_marker_count: 9
expanded_reference_count: 2
formula_confidence:
  medium: 2
  high: 10
  low: 1
---

# Factors

> 中文：**因子**

## Overview

Within “Operator Algebras,” this section develops the topic's definitions, questions, examples, and conceptual relationships for “Factors.” It is indexed as part of Analysis and connected to the source hierarchy and every explicit cross-reference detected in the book.

## Knowledge-map coordinates

- Type: **Source section**
- Branch: **Analysis**
- Source location: **IV.15 §2.2**
- Printed page: **516**
- PDF page: **539**
- Author: **Nigel Higson and John Roe**
- Parent article: **Operator Algebras** / 算子代数

## Guiding questions

- Does a limit exist?
- Can error be controlled?
- What does the spectrum of a function or operator reveal?

## Direct connections

- **belongs to** → **Von Neumann Algebras**: Factors is a source-section node nested under Von Neumann Algebras.
- **book cross-reference** → **Homotopy Groups**: The source explicitly points from Factors to Homotopy Groups (1 aggregated occurrence).
- **book cross-reference** → **Topology**: The source explicitly points from Factors to Topology (1 aggregated occurrence).

## Provenance and scope

This is an original structural synopsis based on the source hierarchy, page coordinates, and explicit cross-references. It is not a reproduction or paragraph-by-paragraph translation of the book.

<!-- MATH-CONTENT:START -->

# Factors: complete mathematical theory card

> 中文: **Factors**

## Source and coverage

- **Source location:** IV.15 §2.2
- **Branch:** analysis
- **Definition statements:** 5
- **Theory statements:** 5
- **Formulae:** 13
- **Concept markers:** 9
- **Explicit references:** 2

## Rigorous definitions and definitional statements

### D1. factor

- **Chinese term:** factor
- **Evidence:** PDF p.539-540; confidence `high`

The commutant of an isotypical unitary representation is called a factor.

### D2. factor

- **Chinese term:** factor
- **Evidence:** PDF p.539-540; confidence `medium`

Concretely, a factor is a von Neumann algebra M whose center, the set of all operators in M that commute with every member of M, consists of nothing more than scalar multiples of the identity operator.

### D3. factor

- **Chinese term:** factor
- **Evidence:** PDF p.539-540; confidence `medium`

A factor is said to be of type I if it arises as the commutant of an isotypical representation that is a multiple of a single irreducible representation.

### D4. type I

- **Chinese term:** type I
- **Evidence:** PDF p.539-540; confidence `medium`

Any subrepresentation of an isotypical representation of type II can be divided into yet smaller subrepresentations: we shall never reach an irreducible “atom.” Nevertheless, subrepresentations can still be compared in size by means of the “real-valued dimension” provided by Murray and von Neumann’s theorem.

### D5. Definition 5

- **Chinese term:** Definition 5
- **Evidence:** PDF p.539-540; confidence `high`

Many important topological concepts, such as Betti numbers, are defined as the (integer-valued) dimensions of certain vector spaces.


## Formulae and mathematical expressions

Formulae are transcribed from the PDF math fonts, script positions, and layout into Markdown LaTeX. Each item retains its Unicode source transcription, page, and confidence; `low` and `medium` items should be checked against the source page. Formula candidates that are incomplete or contain mixed prose are retained as plain-text source fragments instead of being sent to the math renderer.

### F1. mathematical-expression · PDF p.539 · `medium`

$$
{0, 1,..., n}.
$$

- **Source transcription:** `{0, 1,..., n}.`
- **Context:** structure of the (isomorphism classes of) subrepresentations is the same as the order structure of the integers Murray and von Neumann showed that the only order structures that can arise from factors are the following
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F2. mathematical-expression · PDF p.539 · `high`

$$
{[00,, 1 1], 2 \text{or},..., n [0, \infty }] \text{or}; {0, 1, 2,..., \infty };
$$

- **Source transcription:** `{[00,, 1 1], 2 or,..., n [0, ∞}] or; {0, 1, 2,..., ∞};`
- **Context:** very simple ones: Type I, The type of a factor is determined from the order structure of its projections according to this table.
- **Transcription note:** clean mathematical typography

### F3. mathematical-expression · PDF p.539 · `high`

$$
{0, \infty }.
$$

- **Source transcription:** `{0, ∞}.`
- **Context:** very simple ones: Type I, The type of a factor is determined from the order structure of its projections according to this table.
- **Transcription note:** clean mathematical typography

### F4. equation-or-identity · PDF p.539 · `high`

$$
H = ℓ^{2}(G)
$$

- **Source transcription:** `H = ℓ2(G)`
- **Context:** obtained as follows. Let G be a group and let H = ℓ2(G)
- **Transcription note:** clean mathematical typography

### F5. mathematical-expression · PDF p.539 · `high`

$$
[g^{\\text{prime}}]
$$

- **Source transcription:** `[g′]`
- **Context:** is the linear operator that takes each basis vector [g′]
- **Transcription note:** clean mathematical typography

### F6. mathematical-expression · PDF p.539 · `high`

$$
ℓ^{2}(G)
$$

- **Source transcription:** `ℓ2(G)`
- **Context:** in ℓ2(G) to the basis vector [gg′]. The commutant of
- **Transcription note:** clean mathematical typography

### F7. mathematical-expression · PDF p.539 · `high`

$$
[gg^{\\text{prime}}]
$$

- **Source transcription:** `[gg′]`
- **Context:** in ℓ2(G) to the basis vector [gg′]. The commutant of
- **Transcription note:** clean mathematical typography

### F8. mathematical-expression · PDF p.540 · `medium`

$$
{[g]}
$$

- **Source transcription:** `{[g]}`
- **Context:** ative to the basis {[g]} of H. Because P commutes with
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F9. definition · PDF p.540 · `high`

$$
\phi : M \to \mathbb{C}
$$

- **Source transcription:** `φ : M →C`
- **Context:** of operators. A linear functional φ : M →C is called a
- **Transcription note:** clean mathematical typography

### F10. inequality · PDF p.540 · `high`

$$
\phi (T^{\ast} T) \ge
$$

- **Source transcription:** `φ(T∗T) ⩾`
- **Context:** state if it is positive in the sense that φ(T∗T) ⩾0, for
- **Transcription note:** clean mathematical typography

### F11. equation-or-identity · PDF p.540 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
\phi (T^{\ast} T) =
```

- **Source transcription:** `φ(T∗T) =`
- **Context:** which φ(T∗T) = 0 implies T = 0. If φ is a state, then
- **Transcription note:** expression appears truncated

### F12. limit · PDF p.540 · `high`

$$
V \in H_{M}
$$

- **Source transcription:** `V ∈HM`
- **Context:** vector V ∈HM is a limit V = limn→∞Vn of elements in
- **Transcription note:** clean mathematical typography

### F13. limit · PDF p.540 · `high`

$$
V_{n \to \infty n}
$$

- **Source transcription:** `n→∞Vn`
- **Context:** vector V ∈HM is a limit V = limn→∞Vn of elements in
- **Transcription note:** clean mathematical typography


## Theorems, propositions, and theory statements

### T1. Formula / identity · PDF p.539-540 · `medium`

Concretely, a factor is a von Neumann algebra M whose center, the set of all operators in M that commute with every member of M, consists of nothing more than scalar multiples of the identity operator.

### T2. Theorem · PDF p.539-540 · `high`

Any subrepresentation of an isotypical representation of type II can be divided into yet smaller subrepresentations: we shall never reach an irreducible “atom.” Nevertheless, subrepresentations can still be compared in size by means of the “real-valued dimension” provided by Murray and von Neumann’s theorem.

### T3. Theory statement · PDF p.539-540 · `high`

Then there is a natural representation of G on H derived from the group multiplication law, called the regular representation : given an element g of G, the corresponding unitary map U g is the linear operator that takes each basis vector [g ′] in ℓ 2 (G) to the basis vector [gg ′].

### T4. Theory statement · PDF p.539-540 · `medium`

It can be shown that this factor is of type II.

### T5. Formula / identity · PDF p.539-540 · `medium`

There is a simple explicit formula for the real-valued dimension of a subrepresentation corresponding to an orthogonal projection P ∈ M.


## Mathematical concept inventory

- **factor — factor** · PDF p.539
- **center — center** · PDF p.539
- **type I — type I** · PDF p.539
- **not — 非** · PDF p.539
- **type — type** · PDF p.539
- **real numbers — 实数** · PDF p.539
- **regular representation — regular 表示** · PDF p.539
- **state — state** · PDF p.540
- **faithful — faithful** · PDF p.540

## Expanded source cross-references

### R1. Topology (I.3 §6.4)

- **Chinese title:** 拓扑
- **Graph node:** `section-article-i-3-some-fundamental-mathematical-definitions-6-4-topology-7f1a31b`
- **Occurrences:** 1
- **Evidence PDF pages:** 540
> theory has found unexpected applications in topology [I.3 §6.4]. Many important topological concepts, such as Betti numbers, are defined as the (integer-valued)

### R2. Homotopy Groups (IV.6 §2)

- **Chinese title:** 同伦群
- **Graph node:** `section-field-algebraic-topology-2-homotopy-groups-5b70090`
- **Occurrences:** 1
- **Evidence PDF pages:** 540
> the construction of the previous paragraph from the fundamental group [IV.6 §2] of some compact space.


## Verification boundary

Definition sentences, theory statements, and concept markers come from the PDF text layer; formulae are transcribed from math-font and geometric information. Every item retains a PDF page and confidence flag. Complex matrices, fractions, radicals, scripts, and multiline expressions should still be checked against the source PDF.

<!-- MATH-CONTENT:END -->
