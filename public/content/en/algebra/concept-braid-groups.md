---
id: concept-braid-groups
lang: en
name: Braid Groups
name_other: 辫群
name_cn: 辫群
name_en: Braid Groups
kind: concept
kind_label: Mathematical concept
branch: algebra
branch_name: Algebra
summary: Braid Groups is presented as a central concept associated with Algebra. The knowledge card records its mathematical
  role, motivating questions, representative structure, and links to neighboring topics.
summary_cn: 把若干股线的编织按连续变形分类所得的群，连接群论、拓扑与量子理论。
summary_en: Braid Groups is presented as a central concept associated with Algebra. The knowledge card records its mathematical
  role, motivating questions, representative structure, and links to neighboring topics.
intuition: ''
objects:
- F. E. A. Johnson
- braid
- braid isotopy
- trivial
- general linear group
- not
- classical groups
- linear groups
- Lie groups
key_ideas: []
questions:
- What structure does an object carry?
- How can symmetries be classified?
- When are two structures isomorphic?
section: III.4
book_page: 160
book_page_end: 161
pdf_page: 183
pdf_page_end: 184
author: F. E. A. Johnson
status: null
status_cn: null
status_en: null
level: 2
value: 3.2
color: '#f472b6'
keywords:
- 辫群
- Braid Groups
- III.4
- 代数
- Algebra
- F. E. A. Johnson
- braid
- braid isotopy
- trivial
- general linear group
- not
- classical groups
- linear groups
- Lie groups
source_synopsis_en: Braid Groups is presented as a central concept associated with Algebra. The knowledge card records its
  mathematical role, motivating questions, representative structure, and links to neighboring topics.
outline: []
parent: null
parent_article: null
content_status: deep-source-theory-card
translation_quality: curated
source_kind: null
source_sha256: 2b8eba3e7577179383d67c3fdeaa96f25bb88b120bd207e565611b7491005bdc
source_character_count: null
content_path: en/algebra/concept-braid-groups.md
relations:
- target: branch-algebra
  type: belongs_to
  label: belongs to
  note: Braid Groups belongs to Algebra.
  directed: true
  weight: 0.55
  hidden: true
  layer: curated
- target: field-geometric-group-theory
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Braid Groups to Geometric and Combinatorial Group Theory (IV.10); 1 occurrence(s)
    are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 184
  count: 1
  evidence_en:
  - (see geometric and combinatorial group theory [IV.10]). For B n , Artin solved this problem geometrically, by “combing
    the braid.” An alternative algebraic
- target: concept-knot-polynomials
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Braid Groups to Knot Polynomials (III.44); 1 occurrence(s) are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 183
  count: 1
  evidence_en:
  - in two-dimensional projection in a similar manner to knot diagrams [III.44], are given in figure 1. As the diagrams suggest,
    we insist that the strings
- target: concept-permutation-groups
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Braid Groups to Permutation Groups (III.68); 1 occurrence(s) are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 184
  count: 1
  evidence_en:
  - Figure 4 The generator σ i . permutations [III.68] of { 1 , . . . , n } . Indeed, any braid determines a permutation by
    the rule
- target: section-core-axiom-2-3-relations-a58f68b
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Braid Groups to Relations (I.2 §2.3); 1 occurrence(s) are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 183
  count: 1
  evidence_en:
  - 'the “same” braid. This notion of “sameness” is an equivalence relation [I.2 §2.3] called braid isotopy . Braids may be
    composed as follows: arrange a pair of'
math_content_version: 0.5.0
source_catalog_id: concept-braid-groups
definition_count: 1
theory_statement_count: 3
formula_count: 9
concept_marker_count: 9
expanded_reference_count: 4
formula_confidence:
  high: 7
  medium: 1
  low: 1
---

# Braid Groups

> 中文：**辫群**

## Overview

Braid Groups is presented as a central concept associated with Algebra. The knowledge card records its mathematical role, motivating questions, representative structure, and links to neighboring topics.

## Knowledge-map coordinates

- Type: **Mathematical concept**
- Branch: **Algebra**
- Source location: **III.4**
- Printed page: **160**
- PDF page: **183**
- Author: **F. E. A. Johnson**

## Guiding questions

- What structure does an object carry?
- How can symmetries be classified?
- When are two structures isomorphic?

## Direct connections

- **belongs to** → **Algebra**: Braid Groups belongs to Algebra.
- **book cross-reference** → **Geometric and Combinatorial Group Theory**: The source explicitly points from Braid Groups to Geometric and Combinatorial Group Theory (1 aggregated occurrence).
- **book cross-reference** → **Knot Polynomials**: The source explicitly points from Braid Groups to Knot Polynomials (1 aggregated occurrence).
- **book cross-reference** → **Permutation Groups**: The source explicitly points from Braid Groups to Permutation Groups (1 aggregated occurrence).
- **book cross-reference** → **Relations**: The source explicitly points from Braid Groups to Relations (1 aggregated occurrence).

## Provenance and scope

This is an original structural synopsis based on the source hierarchy, page coordinates, and explicit cross-references. It is not a reproduction or paragraph-by-paragraph translation of the book.

<!-- MATH-CONTENT:START -->

# Braid Groups: complete mathematical theory card

> 中文: **辫群**

## Source and coverage

- **Source location:** III.4
- **Branch:** algebra
- **Definition statements:** 1
- **Theory statements:** 3
- **Formulae:** 9
- **Concept markers:** 9
- **Explicit references:** 4

## Rigorous definitions and definitional statements

### D1. Definition 1

- **Chinese term:** Definition 1
- **Evidence:** PDF p.183-184; confidence `medium`

These relations have subsequently acquired importance in statistical physics, where they are known as the Yang-Baxter equations.


## Formulae and mathematical expressions

Formulae are transcribed from the PDF math fonts, script positions, and layout into Markdown LaTeX. Each item retains its Unicode source transcription, page, and confidence; `low` and `medium` items should be checked against the source page. Formula candidates that are incomplete or contain mixed prose are retained as plain-text source fragments instead of being sent to the math renderer.

### F1. inequality · PDF p.183 · `high`

$$
(\sigma _{i})_{1 \le i \le n - 1},
$$

- **Source transcription:** `(σi)1⩽i⩽n-1,`
- **Context:** Figure 2 Braid composition. Figure 3 The trivial braid. where σi is formed from the trivial braid by crossing the ith string over the (i + 1)st as in figure 4. The
- **Transcription note:** clean mathematical typography

### F2. equation-or-identity · PDF p.183 · `high`

$$
Y = X^{- 1}
$$

- **Source transcription:** `Y = X-1`
- **Context:** group Bn. In our example, Y = X-1, since “pulling all
- **Transcription note:** clean mathematical typography

### F3. mathematical-expression · PDF p.183 · `high`

$$
(i + 1)
$$

- **Source transcription:** `(i + 1)`
- **Context:** the ith string over the (i + 1)st as in figure 4. The
- **Transcription note:** clean mathematical typography

### F4. mathematical-expression · PDF p.184 · `medium`

$$
{1,..., n}
$$

- **Source transcription:** `{1,..., n}`
- **Context:** permutations [III.68] of {1,..., n}. Indeed, any braid
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F5. matrix · PDF p.184 · `high`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
\to S_{n}
```

- **Source transcription:** `→Sn`
- **Context:** can be written as an n × n matrix whose determinant gives a surjective homomorphism Bn [III.15] is nonzero. This group and its subgroups are of maps σi to the transposition (i, i+1). This is not an iso-
- **Transcription note:** clean mathematical typography

### F6. mathematical-expression · PDF p.184 · `high`

$$
(i, i+1)
$$

- **Source transcription:** `(i, i+1)`
- **Context:** maps σi to the transposition (i, i+1). This is not an iso-
- **Transcription note:** clean mathematical typography

### F7. inequality · PDF p.184 · `high`

$$
\sigma _{i}\sigma _{i + 1} \sigma _{i} = \sigma _{i + 1} \sigma _{i}\sigma (|_{i}i_{+} -_{1}.j| \ge 2),
$$

- **Source transcription:** `σiσi+1σi = σi+1σiσ(|ii+ -1.j| ⩾2),`
- **Context:** of projective space are the one-dimensional subspaces σiσj = σjσi planes are the three-dimensional subspaces, and so on. These relations have subsequently acquired impor-
- **Transcription note:** clean mathematical typography

### F8. equation-or-identity · PDF p.184 · `high`

$$
\sigma _{i}\sigma _{j} = \sigma _{j}\sigma _{i}
$$

- **Source transcription:** `σiσj = σjσi`
- **Context:** Bn is completely described by the relations of projective space are the one-dimensional subspaces (|i -j| ⩾2), of V, the lines are the two-dimensional subspaces, the
- **Transcription note:** clean mathematical typography

### F9. equation-or-identity · PDF p.184 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
⟨\alpha v, \alpha w⟩=
```

- **Source transcription:** `⟨αv, αw⟩=`
- **Context:** sional real inner-product space such that ⟨αv, αw⟩=
- **Transcription note:** expression appears truncated


## Theorems, propositions, and theory statements

### T1. Formula / identity · PDF p.183-184 · `medium`

In our example, Y = X - 1, since “pulling all the strings tight” shows that XY is isotopic to the trivial braid (figure 3), which acts as the identity.

### T2. Formula / identity · PDF p.183-184 · `medium`

In fact, σ i has infinite order, whereas the transposition (i, i + 1) squares to the identity.

### T3. Formula / identity · PDF p.183-184 · `medium`

In groups defined by generators and relations it is usually difficult (there being no method that works uniformly in all cases) to decide whether an arbitrary word in the generators represents the identity element (see geometric and combinatorial group theory [IV.10]).


## Mathematical concept inventory

- **F. E. A. Johnson — F. E.. Johnson** · PDF p.183
- **braid — braid** · PDF p.183
- **braid isotopy — braid isotopy** · PDF p.183
- **trivial — trivial** · PDF p.183
- **general linear group — 一般线性群** · PDF p.184
- **not — 非** · PDF p.184
- **classical groups — 经典群** · PDF p.184
- **linear groups — 线性群** · PDF p.184
- **Lie groups — 李群** · PDF p.184

## Expanded source cross-references

### R1. Relations (I.2 §2.3)

- **Chinese title:** Relations
- **Graph node:** `section-core-axiom-2-3-relations-a58f68b`
- **Occurrences:** 1
- **Evidence PDF pages:** 183
> the “same” braid. This notion of “sameness” is an equivalence relation [I.2 §2.3] called braid isotopy. Braids may be composed as follows: arrange a pair of

### R2. Knot Polynomials (III.44)

- **Chinese title:** 结多项式
- **Graph node:** `concept-knot-polynomials`
- **Occurrences:** 1
- **Evidence PDF pages:** 183
> in two-dimensional projection in a similar manner to knot diagrams [III.44], are given in figure 1. As the diagrams suggest, we insist that the strings

### R3. Permutation Groups (III.68)

- **Chinese title:** 置换群
- **Graph node:** `concept-permutation-groups`
- **Occurrences:** 1
- **Evidence PDF pages:** 184
> Figure 4 The generator σ i. permutations [III.68] of {1,..., n}. Indeed, any braid determines a permutation by the rule

### R4. Geometric and Combinatorial Group Theory (IV.10)

- **Chinese title:** 几何与组合群论
- **Graph node:** `field-geometric-group-theory`
- **Occurrences:** 1
- **Evidence PDF pages:** 184
> (see geometric and combinatorial group theory [IV.10]). For B n, Artin solved this problem geometrically, by “combing the braid.” An alternative algebraic


## Verification boundary

Definition sentences, theory statements, and concept markers come from the PDF text layer; formulae are transcribed from math-font and geometric information. Every item retains a PDF page and confidence flag. Complex matrices, fractions, radicals, scripts, and multiline expressions should still be checked against the source PDF.

<!-- MATH-CONTENT:END -->
