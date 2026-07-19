---
id: concept-determinants
lang: en
name: Determinants
name_other: 行列式
name_cn: 行列式
name_en: Determinants
kind: concept
kind_label: Mathematical concept
branch: algebra
branch_name: Algebra
summary: Determinants is presented as a central concept associated with Algebra. The knowledge card records its mathematical
  role, motivating questions, representative structure, and links to neighboring topics.
summary_cn: 赋予方阵一个标量，刻画可逆性、体积缩放和线性方程组的性质。
summary_en: Determinants is presented as a central concept associated with Algebra. The knowledge card records its mathematical
  role, motivating questions, representative structure, and links to neighboring topics.
intuition: ''
objects:
- similar
- invertible
- inverse
- solution
- to a differential equation
- integral
- integration on a
- measure space
- integration of forms
- ad - bc
- aei + bfg + cdh - afh - bdi - ceg
key_ideas: []
questions:
- What structure does an object carry?
- How can symmetries be classified?
- When are two structures isomorphic?
section: III.15
book_page: 174
book_page_end: 175
pdf_page: 197
pdf_page_end: 198
author: null
status: null
status_cn: null
status_en: null
level: 2
value: 3.2
color: '#f472b6'
keywords:
- 行列式
- Determinants
- III.15
- 代数
- Algebra
- similar
- invertible
- inverse
- solution
- to a differential equation
- integral
- integration on a
- measure space
- integration of forms
- ad - bc
- aei + bfg + cdh - afh - bdi - ceg
source_synopsis_en: Determinants is presented as a central concept associated with Algebra. The knowledge card records its
  mathematical role, motivating questions, representative structure, and links to neighboring topics.
outline: []
parent: null
parent_article: null
content_status: deep-source-theory-card
translation_quality: curated
source_kind: null
source_sha256: 471efcf29741581bf94bda516fa09854e5e37f27f2ccf9b9fdd91bfed5803e9f
source_character_count: null
content_path: en/algebra/concept-determinants.md
relations:
- target: branch-algebra
  type: belongs_to
  label: belongs to
  note: Determinants belongs to Algebra.
  directed: true
  weight: 0.55
  hidden: true
  layer: curated
- target: concept-permutation-groups
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Determinants to Permutation Groups (III.68); 1 occurrence(s) are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 197
  count: 1
  evidence_en:
  - is even and subtracted if it is odd (see permutation groups [III.68]). So, for example, the permutation corresponding
    to the entry afh in the 3 × 3 determinant
- target: section-article-i-3-some-fundamental-mathematical-definitions-3-2-products-651c7fb
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Determinants to Products (I.3 §3.2); 1 occurrence(s) are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 197
  count: 1
  evidence_en:
  - linear map. Let A be an n × n matrix. Then, as explained in [I.3 §3.2], A specifies a linear map α from R n to R n . The
    determinant of A tells us what this linear map
- target: section-article-i-3-some-fundamental-mathematical-definitions-2-3-vector-spaces-106b051
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Determinants to Vector Spaces (I.3 §2.3); 1 occurrence(s) are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 197
  count: 1
  evidence_en:
  - 'somewhere.) Let us give three of these properties. (i) Let V be a vector space [I.3 §2.3] and let α : V → V be a linear
    map. Let v 1 , . . . , v n be a basis of V and let'
math_content_version: 0.5.0
source_catalog_id: concept-determinants
definition_count: 6
theory_statement_count: 2
formula_count: 10
concept_marker_count: 11
expanded_reference_count: 3
formula_confidence:
  high: 5
  medium: 3
  low: 2
---

# Determinants

> 中文：**行列式**

## Overview

Determinants is presented as a central concept associated with Algebra. The knowledge card records its mathematical role, motivating questions, representative structure, and links to neighboring topics.

## Knowledge-map coordinates

- Type: **Mathematical concept**
- Branch: **Algebra**
- Source location: **III.15**
- Printed page: **174**
- PDF page: **197**

## Guiding questions

- What structure does an object carry?
- How can symmetries be classified?
- When are two structures isomorphic?

## Direct connections

- **belongs to** → **Algebra**: Determinants belongs to Algebra.
- **book cross-reference** → **Permutation Groups**: The source explicitly points from Determinants to Permutation Groups (1 aggregated occurrence).
- **book cross-reference** → **Products**: The source explicitly points from Determinants to Products (1 aggregated occurrence).
- **book cross-reference** → **Vector Spaces**: The source explicitly points from Determinants to Vector Spaces (1 aggregated occurrence).

## Provenance and scope

This is an original structural synopsis based on the source hierarchy, page coordinates, and explicit cross-references. It is not a reproduction or paragraph-by-paragraph translation of the book.

<!-- MATH-CONTENT:START -->

# Determinants: complete mathematical theory card

> 中文: **行列式**

## Source and coverage

- **Source location:** III.15
- **Branch:** algebra
- **Definition statements:** 6
- **Theory statements:** 2
- **Formulae:** 10
- **Concept markers:** 11
- **Explicit references:** 3

## Rigorous definitions and definitional statements

### D1. ad - bc

- **Chinese term:** ad - bc
- **Evidence:** PDF p.197-198; confidence `high`

Determinants The determinant of a 2 × 2 matrix a b c d is defined to be ad - bc.

### D2. aei + bfg + cdh - afh - bdi - ceg

- **Chinese term:** aei + bfg + cdh - afh - bdi - ceg
- **Evidence:** PDF p.197-198; confidence `high`

The determinant of a 3 × 3 matrix ⎛ ⎞ a b c ⎜⎜⎝ ⎟⎟⎠ d e f g h i is defined to be aei + bfg + cdh - afh - bdi - ceg.

### D3. Definition 3

- **Chinese term:** Definition 3
- **Evidence:** PDF p.197-198; confidence `medium`

If the determinant of a matrix is - 2, to give an example, it means that the linear map multiplies volumes by 2 but also “turns shapes inside out” by reflecting them.

### D4. similar

- **Chinese term:** similar
- **Evidence:** PDF p.197-198; confidence `medium`

Two matrices that represent the same linear map in the above sense are called similar.

### D5. invertible

- **Chinese term:** invertible
- **Evidence:** PDF p.197-198; confidence `medium`

It turns out that A and B are similar if and only if there is an invertible matrix P such that P - 1 AP = B.

### D6. similar

- **Chinese term:** similar
- **Evidence:** PDF p.197-198; confidence `high`

If this is true, then Q is called the inverse of P and is denoted P - 1.) What we have just shown is that similar matrices have the same determinant.


## Formulae and mathematical expressions

Formulae are transcribed from the PDF math fonts, script positions, and layout into Markdown LaTeX. Each item retains its Unicode source transcription, page, and confidence; `low` and `medium` items should be checked against the source page. Formula candidates that are incomplete or contain mixed prose are retained as plain-text source fragments instead of being sent to the math renderer.

### F1. matrix · PDF p.197 · `high`

$$
(\alpha X) = \det A \cdot vol(X).
$$

- **Source transcription:** `(αX) = det A · vol(X).`
- **Context:** ume V times the determinant of A. We could write this symbolically as follows: For example, consider the 2 × 2 matrix
- **Transcription note:** clean mathematical typography

### F2. equation-or-identity · PDF p.197 · `high`

$$
A = -\sin \theta
$$

- **Source transcription:** `A =-sin θ`
- **Context:** cos θ. sin θ
- **Transcription note:** clean mathematical typography

### F3. definition · PDF p.197 · `medium`

$$
ad -bc
$$

- **Source transcription:** `ad -bc`
- **Context:** is defined to be ad -bc. The determinant of a 3 × 3
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F4. mathematical-expression · PDF p.197 · `medium`

$$
aei+bfg+cdh-afh-bdi-ceg
$$

- **Source transcription:** `aei+bfg+cdh-afh-bdi-ceg`
- **Context:** h i do these expressions have in common, how do they generalize, and why is the generalization significant?
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F5. mathematical-expression · PDF p.197 · `high`

$$
\alpha : V \to V
$$

- **Source transcription:** `α : V →V`
- **Context:** (i) Let V be a vector space [I.3 §2.3] and let α : V →V
- **Transcription note:** clean mathematical typography

### F6. definition · PDF p.197 · `medium`

$$
{1, 2,..., n}
$$

- **Source transcription:** `{1, 2,..., n}`
- **Context:** it to define a permutation σ of the set {1, 2,..., n} as
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F7. equation-or-identity · PDF p.197 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
(A) =
```

- **Source transcription:** `(A) =`
- **Context:** volumes. It follows that det(A) = det(B). To put this
- **Transcription note:** expression appears truncated

### F8. equation-or-identity · PDF p.197 · `high`

$$
\sigma (i) = j
$$

- **Source transcription:** `σ(i) = j`
- **Context:** then σ(i) = j. The product is added if this permutation
- **Transcription note:** clean mathematical typography

### F9. matrix · PDF p.197 · `high`

$$
P^{- 1} AP = B
$$

- **Source transcription:** `P-1AP = B`
- **Context:** matrix P such that P-1AP = B. (An n × n matrix P is
- **Transcription note:** clean mathematical typography

### F10. equation-or-identity · PDF p.198 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
(AB) =
```

- **Source transcription:** `(AB) =`
- **Context:** det(AB) = det A det B. (The determinant of a product
- **Transcription note:** expression appears truncated


## Theorems, propositions, and theory statements

### T1. Theorem · PDF p.197-198 · `high`

Since rotating a shape does not affect its volume, we should expect the determinant of A to be 1, and sure enough it is cos 2 θ + sin 2 θ, which is 1 by Pythagoras’s theorem.

### T2. Formula / identity · PDF p.197-198 · `medium`

(An n × n matrix P is invertible if there is a matrix Q such that PQ equals the n × n identity matrix, I n, which turns out to imply that QP equals I n as well.


## Mathematical concept inventory

- **similar — similar** · PDF p.197
- **invertible — invertible** · PDF p.197
- **inverse — inverse** · PDF p.197
- **solution — 解** · PDF p.198
- **to a differential equation — differential 方程** · PDF p.198
- **integral — 积分** · PDF p.198
- **integration on a — a上的积分** · PDF p.198
- **measure space — measure 空间** · PDF p.198
- **integration of forms — forms的积分** · PDF p.198
- **ad - bc — ad - bc** · PDF p.197
- **aei + bfg + cdh - afh - bdi - ceg — aei + bfg + cdh - afh - bdi - ceg** · PDF p.197

## Expanded source cross-references

### R1. Vector Spaces (I.3 §2.3)

- **Chinese title:** Vector Spaces
- **Graph node:** `section-article-i-3-some-fundamental-mathematical-definitions-2-3-vector-spaces-106b051`
- **Occurrences:** 1
- **Evidence PDF pages:** 197
> somewhere.) Let us give three of these properties. (i) Let V be a vector space [I.3 §2.3] and let α : V → V be a linear map. Let v 1,..., v n be a basis of V and let

### R2. Products (I.3 §3.2)

- **Chinese title:** Products
- **Graph node:** `section-article-i-3-some-fundamental-mathematical-definitions-3-2-products-651c7fb`
- **Occurrences:** 1
- **Evidence PDF pages:** 197
> linear map. Let A be an n × n matrix. Then, as explained in [I.3 §3.2], A specifies a linear map α from R n to R n. The determinant of A tells us what this linear map

### R3. Permutation Groups (III.68)

- **Chinese title:** 置换群
- **Graph node:** `concept-permutation-groups`
- **Occurrences:** 1
- **Evidence PDF pages:** 197
> is even and subtracted if it is odd (see permutation groups [III.68]). So, for example, the permutation corresponding to the entry afh in the 3 × 3 determinant


## Verification boundary

Definition sentences, theory statements, and concept markers come from the PDF text layer; formulae are transcribed from math-font and geometric information. Every item retains a PDF page and confidence flag. Complex matrices, fractions, radicals, scripts, and multiline expressions should still be checked against the source PDF.

<!-- MATH-CONTENT:END -->
