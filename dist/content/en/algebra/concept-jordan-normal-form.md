---
id: concept-jordan-normal-form
lang: en
name: Jordan Normal Form
name_other: 若尔当标准形
name_cn: 若尔当标准形
name_en: Jordan Normal Form
kind: concept
kind_label: Mathematical concept
branch: algebra
branch_name: Algebra
summary: Jordan Normal Form is presented as a central concept associated with Algebra. The knowledge card records its mathematical
  role, motivating questions, representative structure, and links to neighboring topics.
summary_cn: 把有限维线性算子在合适基下化为几乎对角的块结构。
summary_en: Jordan Normal Form is presented as a central concept associated with Algebra. The knowledge card records its mathematical
  role, motivating questions, representative structure, and links to neighboring topics.
intuition: ''
objects:
- characteristic polynomial
- any
- nilpotent
- can
- generalized eigenvector
- Jordan normal form
- block
- components
- Isotopy
- number
- prove
- congruent
- invariants
- diagonalizable
key_ideas: []
questions:
- What structure does an object carry?
- How can symmetries be classified?
- When are two structures isomorphic?
section: III.43
book_page: 223
book_page_end: 225
pdf_page: 246
pdf_page_end: 248
author: null
status: null
status_cn: null
status_en: null
level: 2
value: 3.2
color: '#f472b6'
keywords:
- 若尔当标准形
- Jordan Normal Form
- III.43
- 代数
- Algebra
- characteristic polynomial
- any
- nilpotent
- can
- generalized eigenvector
- Jordan normal form
- block
- components
- Isotopy
- number
- prove
- congruent
- invariants
- diagonalizable
source_synopsis_en: Jordan Normal Form is presented as a central concept associated with Algebra. The knowledge card records
  its mathematical role, motivating questions, representative structure, and links to neighboring topics.
outline: []
parent: null
parent_article: null
content_status: deep-source-theory-card
translation_quality: curated
source_kind: null
source_sha256: 134240736d6f1cf73f87cdd80b33664e4fec59e5f3cb179726f7d3ac0e1af5d5
source_character_count: null
content_path: en/algebra/concept-jordan-normal-form.md
relations:
- target: branch-algebra
  type: belongs_to
  label: belongs to
  note: Jordan Normal Form belongs to Algebra.
  directed: true
  weight: 0.55
  hidden: true
  layer: curated
- target: section-article-i-3-some-fundamental-mathematical-definitions-4-3-eigenvalues-and-eigenvectors-49008f3
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Jordan Normal Form to Eigenvalues and Eigenvectors (I.3 §4.3); 1 occurrence(s) are
    aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 246
  count: 1
  evidence_en:
  - 'ing that such a basis exists is the same as saying that there is a basis consisting of eigenvectors [I.3 §4.3]: a linear
    map is called diagonalizable if it has such a'
- target: result-fundamental-algebra
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Jordan Normal Form to The Fundamental Theorem of Algebra (V.13); 1 occurrence(s)
    are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 247
  count: 1
  evidence_en:
  - mial , namely det (A - tI) , certainly has a root, by the fundamental theorem of algebra [V.13]. If λ is such a root,
    then standard facts from linear algebra tell us
- target: section-article-i-3-some-fundamental-mathematical-definitions-4-2-linear-maps-and-matrices-10518ab
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Jordan Normal Form to Linear Maps and Matrices (I.3 §4.2); 2 occurrence(s) are aggregated.
  directed: true
  weight: 0.48
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 246
  count: 2
  evidence_en:
  - Suppose that you are presented with an n × n real or complex matrix [I.3 §4.2] A and would like to understand it. You
    might ask how it behaves as a linear map
  - stand it. You might ask how it behaves as a linear map [I.3 §4.2] on R n or C n , or you might wish to know what the powers
    of A are. In general, answering these ques-
math_content_version: 0.5.0
source_catalog_id: concept-jordan-normal-form
definition_count: 6
theory_statement_count: 4
formula_count: 20
concept_marker_count: 15
expanded_reference_count: 3
formula_confidence:
  high: 9
  medium: 8
  low: 3
---

# Jordan Normal Form

> 中文：**若尔当标准形**

## Overview

Jordan Normal Form is presented as a central concept associated with Algebra. The knowledge card records its mathematical role, motivating questions, representative structure, and links to neighboring topics.

## Knowledge-map coordinates

- Type: **Mathematical concept**
- Branch: **Algebra**
- Source location: **III.43**
- Printed page: **223**
- PDF page: **246**

## Guiding questions

- What structure does an object carry?
- How can symmetries be classified?
- When are two structures isomorphic?

## Direct connections

- **belongs to** → **Algebra**: Jordan Normal Form belongs to Algebra.
- **book cross-reference** → **Eigenvalues and Eigenvectors**: The source explicitly points from Jordan Normal Form to Eigenvalues and Eigenvectors (1 aggregated occurrence).
- **book cross-reference** → **Fundamental Theorem of Algebra**: The source explicitly points from Jordan Normal Form to Fundamental Theorem of Algebra (1 aggregated occurrence).
- **book cross-reference** → **Linear Maps and Matrices**: The source explicitly points from Jordan Normal Form to Linear Maps and Matrices (2 aggregated occurrences).

## Provenance and scope

This is an original structural synopsis based on the source hierarchy, page coordinates, and explicit cross-references. It is not a reproduction or paragraph-by-paragraph translation of the book.

<!-- MATH-CONTENT:START -->

# Jordan Normal Form: complete mathematical theory card

> 中文: **若尔当标准形**

## Source and coverage

- **Source location:** III.43
- **Branch:** algebra
- **Definition statements:** 6
- **Theory statements:** 4
- **Formulae:** 20
- **Concept markers:** 15
- **Explicit references:** 3

## Rigorous definitions and definitional statements

### D1. diagonalizable

- **Chinese term:** diagonalizable
- **Evidence:** PDF p.246-248; confidence `high`

Saying that such a basis exists is the same as saying that there is a basis consisting of eigenvectors [I.3 §4.3]: a linear map is called diagonalizable if it has such a basis.

### D2. nilpotent

- **Chinese term:** nilpotent
- **Evidence:** PDF p.246-248; confidence `medium`

The same argument shows that any matrix A such that A k = 0 for some k (such matrices are called nilpotent) must fail to be diagonalizable, unless A is itself the zero matrix.

### D3. generalized eigenvector

- **Chinese term:** generalized eigenvector
- **Evidence:** PDF p.246-248; confidence `medium`

Mathematical Concepts which consists of all generalized eigenvectors with eigenvalue λ.

### D4. Jordan normal form

- **Chinese term:** 若尔当标准形
- **Evidence:** PDF p.246-248; confidence `high`

The way of breaking up the space is called Jordan normal form, which we shall now describe in more detail.

### D5. block

- **Chinese term:** block
- **Evidence:** PDF p.246-248; confidence `medium`

Of course, we have to consider eigenvalues other than zero: accordingly, we define a block to be any matrix of the form ⎛ ⎞ λ · · · ⎜⎜⎜⎜⎜⎜⎜⎝ ⎟⎟⎟⎟⎟⎟⎟⎠ λ · · · λ · · ·................... λ · · · Note that this matrix A, with λI subtracted, is precisely the matrix above, so that (A - λI) n is indeed zero.

### D6. block

- **Chinese term:** block
- **Evidence:** PDF p.246-248; confidence `medium`

Note that a block of size 1 simply consists of an eigenvector.


## Formulae and mathematical expressions

Formulae are transcribed from the PDF math fonts, script positions, and layout into Markdown LaTeX. Each item retains its Unicode source transcription, page, and confidence; `low` and `medium` items should be checked against the source page. Formula candidates that are incomplete or contain mixed prose are retained as plain-text source fragments instead of being sent to the math renderer.

### F1. matrix · PDF p.247 · `high`

$$
P^{- 1} AP
$$

- **Source transcription:** `P-1AP`
- **Context:** called diagonalizable if it has a basis of eigenvectors, or equivalently if there is an invertible matrix P such Is every matrix diagonalizable? Over the reals, the answer is no for uninteresting reasons, since there need
- **Transcription note:** clean mathematical typography

### F2. mathematical-expression · PDF p.247 · `medium`

$$
(A -tI)
$$

- **Source transcription:** `(A -tI)`
- **Context:** mial, namely det(A -tI), certainly has a root, by the
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F3. mathematical-expression · PDF p.247 · `medium`

$$
A -\lambda I
$$

- **Source transcription:** `A -λI`
- **Context:** that A -λI is singular, and therefore that there is a
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F4. equation-or-identity · PDF p.247 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
(A -\lambda I)x =
```

- **Source transcription:** `(A -λI)x =`
- **Context:** vector x such that (A -λI)x = 0, or equivalently that
- **Transcription note:** expression appears truncated

### F5. mathematical-expression · PDF p.247 · `high`

$$
e_{n - 1}
$$

- **Source transcription:** `en-1`
- **Context:** so on, until en-1 is sent to en, with en itself mapped to
- **Transcription note:** clean mathematical typography

### F6. equation-or-identity · PDF p.247 · `high`

$$
Ax = \lambda x
$$

- **Source transcription:** `Ax = λx`
- **Context:** Ax = λx. So we do have at least one eigenvector. Unfor-
- **Transcription note:** clean mathematical typography

### F7. mathematical-expression · PDF p.247 · `medium`

$$
\cdot \cdot \cdot \cdot \cdot \cdot \cdot \cdot \cdot
$$

- **Source transcription:** `· · ·· · ·· · ·`
- **Context:** ⎛ ⎞....
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F8. mathematical-expression · PDF p.247 · `medium`

$$
(0, 0)
$$

- **Source transcription:** `(0, 0)`
- **Context:** map T that sends (1, 0) to (0, 1) and (0, 1) to (0, 0). The
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F9. mathematical-expression · PDF p.247 · `medium`

$$
(1, 0)
$$

- **Source transcription:** `(1, 0)`
- **Context:** map T that sends (1, 0) to (0, 1) and (0, 1) to (0, 0). The
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F10. mathematical-expression · PDF p.247 · `medium`

$$
(0, 1)
$$

- **Source transcription:** `(0, 1)`
- **Context:** map T that sends (1, 0) to (0, 1) and (0, 1) to (0, 0). The
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F11. matrix · PDF p.247 · `medium`

$$
\cdot \cdot \cdot
$$

- **Source transcription:** `· · ·`
- **Context:**... Although this matrix is not diagonalizable, its behavior is at least very easy to understand.
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F12. matrix · PDF p.247 · `high`

$$
(A-\lambda I)^{n}
$$

- **Source transcription:** `(A-λI)n`
- **Context:** the matrix above, so that (A-λI)nis indeed zero. Thus,
- **Transcription note:** clean mathematical typography

### F13. equation-or-identity · PDF p.247 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
T^{2}(1, 0) =
```

- **Source transcription:** `T2(1, 0) =`
- **Context:** “nearly” an eigenvector, since we do have T2(1, 0) =
- **Transcription note:** expression appears truncated

### F14. mathematical-expression · PDF p.247 · `medium`

$$
\cdot \cdot \cdot \cdot \cdot \cdot
$$

- **Source transcription:** `· · ·· · ·`
- **Context:** ⎛ B1....
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F15. equation-or-identity · PDF p.248 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
P(A) =
```

- **Source transcription:** `P(A) =`
- **Context:** degree polynomial P(t) such that P(A) = 0) is easy
- **Transcription note:** expression appears truncated

### F16. mathematical-expression · PDF p.248 · `high`

$$
(t -\lambda )^{k}
$$

- **Source transcription:** `(t -λ)k`
- **Context:** and generalized eigenvalue λ, then it is (t -λ)k. The
- **Transcription note:** clean mathematical typography

### F17. matrix · PDF p.248 · `high`

$$
(t -4)^{3},
$$

- **Source transcription:** `(t -4)3,`
- **Context:** individual blocks. For the matrix above, we get (t -4)3,
- **Transcription note:** clean mathematical typography

### F18. mathematical-expression · PDF p.248 · `high`

$$
(t-4)^{2}
$$

- **Source transcription:** `(t-4)2`
- **Context:** (t-4)2, and (t-2)2for the three blocks, so the minimal
- **Transcription note:** clean mathematical typography

### F19. mathematical-expression · PDF p.248 · `high`

$$
(t-2)^{2}
$$

- **Source transcription:** `(t-2)2`
- **Context:** (t-4)2, and (t-2)2for the three blocks, so the minimal
- **Transcription note:** clean mathematical typography

### F20. matrix · PDF p.248 · `high`

$$
(t -4)^{3}(t -2)^{2}.
$$

- **Source transcription:** `(t -4)3(t -2)2.`
- **Context:** polynomial of the whole matrix is (t -4)3(t -2)2.
- **Transcription note:** clean mathematical typography


## Theorems, propositions, and theory statements

### T1. Theorem · PDF p.246-248 · `high`

If we have a matrix A, then its characteristic polynomial, namely det (A - tI), certainly has a root, by the fundamental theorem of algebra [V.13].

### T2. Theory statement · PDF p.246-248 · `medium`

The same argument shows that any matrix A such that A k = 0 for some k (such matrices are called nilpotent) must fail to be diagonalizable, unless A is itself the zero matrix.

### T3. Theorem · PDF p.246-248 · `high`

The Jordan normal form theorem tells us that every matrix can be decomposed into such blocks: that is, a matrix is in Jordan normal form if it is of the form ⎞ ⎛ B 1 · · · ⎟⎟⎟⎟⎟⎠ ⎜⎜⎜⎜⎜⎝ B 2 · · ·.............

### T4. Theorem · PDF p.246-248 · `high`

For example, there is an analogue of the theorem that applies to Abelian groups, which turns out to be the statement that every finite Abelian group can be decomposed as a direct product of cyclic groups.


## Mathematical concept inventory

- **characteristic polyno- — characteristic polyno** · PDF p.247
- **mial — mial** · PDF p.247
- **any — any** · PDF p.247
- **nilpotent — nilpotent** · PDF p.247
- **can — 能够** · PDF p.247
- **generalized eigenvector — generalized eigenvector** · PDF p.247
- **Jordan normal form — 若尔当标准形** · PDF p.247
- **block — block** · PDF p.247
- **components — components** · PDF p.248
- **Isotopy — Isotopy** · PDF p.248
- **number — 数** · PDF p.248
- **prove — prove** · PDF p.248
- **congruent — congruent** · PDF p.248
- **invariants — 不变量** · PDF p.248
- **diagonalizable — diagonalizable** · PDF p.246

## Expanded source cross-references

### R1. Linear Maps and Matrices (I.3 §4.2)

- **Chinese title:** Linear Maps and Matrices
- **Graph node:** `section-article-i-3-some-fundamental-mathematical-definitions-4-2-linear-maps-and-matrices-10518ab`
- **Occurrences:** 2
- **Evidence PDF pages:** 246
> Suppose that you are presented with an n × n real or complex matrix [I.3 §4.2] A and would like to understand it. You might ask how it behaves as a linear map
> stand it. You might ask how it behaves as a linear map [I.3 §4.2] on R n or C n, or you might wish to know what the powers of A are. In general, answering these ques-

### R2. Eigenvalues and Eigenvectors (I.3 §4.3)

- **Chinese title:** Eigenvalues and Eigenvectors
- **Graph node:** `section-article-i-3-some-fundamental-mathematical-definitions-4-3-eigenvalues-and-eigenvectors-49008f3`
- **Occurrences:** 1
- **Evidence PDF pages:** 246
> ing that such a basis exists is the same as saying that there is a basis consisting of eigenvectors [I.3 §4.3]: a linear map is called diagonalizable if it has such a

### R3. The Fundamental Theorem of Algebra (V.13)

- **Chinese title:** 代数基本定理
- **Graph node:** `result-fundamental-algebra`
- **Occurrences:** 1
- **Evidence PDF pages:** 247
> mial, namely det (A - tI), certainly has a root, by the fundamental theorem of algebra [V.13]. If λ is such a root, then standard facts from linear algebra tell us


## Verification boundary

Definition sentences, theory statements, and concept markers come from the PDF text layer; formulae are transcribed from math-font and geometric information. Every item retains a PDF page and confidence flag. Complex matrices, fractions, radicals, scripts, and multiline expressions should still be checked against the source PDF.

<!-- MATH-CONTENT:END -->
