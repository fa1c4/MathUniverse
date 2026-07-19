---
id: section-concept-symplectic-manifolds-1-symplectic-linear-algebra-83832e4
lang: en
name: Symplectic Linear Algebra
name_other: 辛线性代数
name_cn: 辛线性代数
name_en: Symplectic Linear Algebra
kind: section
kind_label: Source section
branch: geometry
branch_name: Geometry
summary: Within “Symplectic Manifolds,” this section develops the topic's definitions, questions, examples, and conceptual
  relationships for “Symplectic Linear Algebra.” It is indexed as part of Geometry and connected to the source hierarchy and
  every explicit cross-reference detected in the book.
summary_cn: 本节围绕“辛线性代数”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“辛流形”以及几何知识体系中的位置。
summary_en: Within “Symplectic Manifolds,” this section develops the topic's definitions, questions, examples, and conceptual
  relationships for “Symplectic Linear Algebra.” It is indexed as part of Geometry and connected to the source hierarchy and
  every explicit cross-reference detected in the book.
intuition: ''
objects:
- standard symplectic form
- symplectic
- linear transformation
- bilinear
- antisymmetric
- nondegenerate
- Darboux’s theorem
- smooth
- diffeomorphism
- Jacobian matrix
- canonical transformations
key_ideas: []
questions:
- How do local and global geometry interact?
- How does curvature control shape?
- How can geometric objects be classified?
section: III.88 §1
book_page: 297
book_page_end: 298
pdf_page: 320
pdf_page_end: 321
author: Gabriel P. Paternain
status: null
status_cn: null
status_en: null
level: 3
value: 2.45
color: '#38bdf8'
keywords:
- 辛线性代数
- Symplectic Linear Algebra
- III.88 §1
- 辛流形
- Symplectic Manifolds
- standard symplectic form
- symplectic
- linear transformation
- bilinear
- antisymmetric
- nondegenerate
- Darboux’s theorem
- smooth
- diffeomorphism
- Jacobian matrix
- canonical transformations
source_synopsis_en: ''
outline: []
parent: concept-symplectic-manifolds
parent_article: concept-symplectic-manifolds
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: 1302e8d7c60631cc65aba4bfa059f5d4745a88266553cd89cba1829f7adf125a
source_character_count: 4939
content_path: en/geometry/section-concept-symplectic-manifolds-1-symplectic-linear-algebra-83832e4.md
relations:
- target: concept-symplectic-manifolds
  type: belongs_to
  label: belongs to
  note: Symplectic Linear Algebra is a source-section node nested under Symplectic Manifolds.
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: concept-determinants
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Symplectic Linear Algebra to Determinants (III.15); 1 occurrence(s) are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 321
  count: 1
  evidence_en:
  - show that symplectic matrices A ∈ Sp ( 2 n) always have determinant [III.15] 1, and are thus volume preserving. However,
    the converse does not hold when n ⩾ 2.
- target: section-article-i-3-some-fundamental-mathematical-definitions-6-2-euclidean-geometry-f2069ce
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Symplectic Linear Algebra to Euclidean Geometry (I.3 §6.2); 1 occurrence(s) are
    aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 320
  count: 1
  evidence_en:
  - Just as riemannian geometry [I.3 §6.10] is based on euclidean geometry [I.3 §6.2], symplectic geometry is based on the
    geometry of the so-called linear
- target: section-concept-lie-theory-1-lie-groups-cacc2b5
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Symplectic Linear Algebra to Lie Groups (III.48 §1); 1 occurrence(s) are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 321
  count: 1
  evidence_en:
  - transformations of ( R 2 n , ω 0 ) is one of the classical lie groups [III.48 §1] and is denoted by Sp ( 2 n) . One can
    show that symplectic matrices A ∈ Sp ( 2 n) always have
- target: section-article-i-3-some-fundamental-mathematical-definitions-6-10-riemannian-metrics-47fe301
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Symplectic Linear Algebra to Riemannian Metrics (I.3 §6.10); 1 occurrence(s) are
    aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 320
  count: 1
  evidence_en:
  - Just as riemannian geometry [I.3 §6.10] is based on euclidean geometry [I.3 §6.2], symplectic geom-
math_content_version: 0.5.0
source_catalog_id: section-concept-symplectic-manifolds-1-symplectic-linear-algebra-83832e4
definition_count: 6
theory_statement_count: 5
formula_count: 28
concept_marker_count: 11
expanded_reference_count: 4
formula_confidence:
  high: 23
  low: 3
  medium: 2
---

# Symplectic Linear Algebra

> 中文：**辛线性代数**

## Overview

Within “Symplectic Manifolds,” this section develops the topic's definitions, questions, examples, and conceptual relationships for “Symplectic Linear Algebra.” It is indexed as part of Geometry and connected to the source hierarchy and every explicit cross-reference detected in the book.

## Knowledge-map coordinates

- Type: **Source section**
- Branch: **Geometry**
- Source location: **III.88 §1**
- Printed page: **297**
- PDF page: **320**
- Author: **Gabriel P. Paternain**
- Parent article: **Symplectic Manifolds** / 辛流形

## Guiding questions

- How do local and global geometry interact?
- How does curvature control shape?
- How can geometric objects be classified?

## Direct connections

- **belongs to** → **Symplectic Manifolds**: Symplectic Linear Algebra is a source-section node nested under Symplectic Manifolds.
- **book cross-reference** → **Determinants**: The source explicitly points from Symplectic Linear Algebra to Determinants (1 aggregated occurrence).
- **book cross-reference** → **Euclidean Geometry**: The source explicitly points from Symplectic Linear Algebra to Euclidean Geometry (1 aggregated occurrence).
- **book cross-reference** → **Lie Groups**: The source explicitly points from Symplectic Linear Algebra to Lie Groups (1 aggregated occurrence).
- **book cross-reference** → **Riemannian Metrics**: The source explicitly points from Symplectic Linear Algebra to Riemannian Metrics (1 aggregated occurrence).

## Provenance and scope

This is an original structural synopsis based on the source hierarchy, page coordinates, and explicit cross-references. It is not a reproduction or paragraph-by-paragraph translation of the book.

<!-- MATH-CONTENT:START -->

# Symplectic Linear Algebra: complete mathematical theory card

> 中文: **Symplectic Linear Algebra**

## Source and coverage

- **Source location:** III.88 §1
- **Branch:** geometry
- **Definition statements:** 6
- **Theory statements:** 5
- **Formulae:** 28
- **Concept markers:** 11
- **Explicit references:** 4

## Rigorous definitions and definitional statements

### D1. linear transformation

- **Chinese term:** 线性变换
- **Evidence:** PDF p.320-321; confidence `high`

A linear map A : R 2 n → R 2 n that preserves the product ω 0 of any two vectors (that is, ω 0 (Av, Av ′) = ω 0 (v, v ′) for all v, v ′ ∈ R 2 n) is called a symplectic linear transformation; equivalently, a 2 n × 2 n matrix A is symplectic if and only if A T JA = J, where A T is the transpose of A.

### D2. linear transformation

- **Chinese term:** 线性变换
- **Evidence:** PDF p.320-321; confidence `medium`

The set of all symplectic linear transformations of (R 2 n, ω 0) is one of the classical lie groups [III.48 §1] and is denoted by Sp (2 n).

### D3. nondegenerate

- **Chinese term:** nondegenerate
- **Evidence:** PDF p.320-321; confidence `medium`

Finally, it is nondegenerate, which means that for every nonzero v there is a nonzero v ′ such that ω 0 (v, v ′) ≠ 0.

### D4. smooth

- **Chinese term:** smooth
- **Evidence:** PDF p.320-321; confidence `high`

Recall that a map φ : (1) U → R 2 n is called smooth if it has continuous partial derivatives of all orders.

### D5. linear transformation

- **Chinese term:** 线性变换
- **Evidence:** PDF p.320-321; confidence `medium`

(2) A smooth nonlinear map φ : U → R 2 n is said to be symplectic if, for every x ∈ U, the Jacobian matrix φ ′ (x) of first derivatives of φ is a symplectic linear transformation.

### D6. linear transformation

- **Chinese term:** 线性变换
- **Evidence:** PDF p.320-321; confidence `medium`

Since symplectic linear transformations have determinant 1, we can conclude using several-variable calculus that a symplectic map is always locally volume preserving and locally invertible; roughly speaking, this means that the map φ : A → φ(A) is invertible whenever A is a sufficiently small subset of U, and φ(A) has the same volume as A.


## Formulae and mathematical expressions

Formulae are transcribed from the PDF math fonts, script positions, and layout into Markdown LaTeX. Each item retains its Unicode source transcription, page, and confidence; `low` and `medium` items should be checked against the source page. Formula candidates that are incomplete or contain mixed prose are retained as plain-text source fragments instead of being sent to the math renderer.

### F1. equation-or-identity · PDF p.320 · `high`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
= (q, p) and v^{′} = (q^{′}, p^{′})
```

- **Source transcription:** `= (q, p) and v′= (q′, p′)`
- **Context:** Gabriel P. Paternain Symplectic Linear Algebra
- **Transcription note:** clean mathematical typography

### F2. equation-or-identity · PDF p.320 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
\omega _{0}(v, v^{′}) =
```

- **Source transcription:** `ω0(v, v′) =`
- **Context:** q = pq′-qp′. p′ p
- **Transcription note:** expression appears truncated

### F3. equation-or-identity · PDF p.320 · `high`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
= pq^{′}-qp^{′}.
```

- **Source transcription:** `= pq′-qp′.`
- **Context:** q′ q ω0(v, v′) = det p′
- **Transcription note:** clean mathematical typography

### F4. mathematical-expression · PDF p.321 · `high`

$$
(\mathbb{R}^{2 n}, \omega _{0})
$$

- **Source transcription:** `(R2n, ω0)`
- **Context:** Thus (R2n, ω0) is essentially the “only” linear symplec-
- **Transcription note:** clean mathematical typography

### F5. mathematical-expression · PDF p.321 · `high`

$$
\mathbb{R}^{n} \times \mathbb{R}^{n}
$$

- **Source transcription:** `Rn×Rn`
- **Context:** If we split R2nup as Rn×Rn, then we can write a vec-
- **Transcription note:** clean mathematical typography

### F6. equation-or-identity · PDF p.321 · `high`

$$
v = (q, p)
$$

- **Source transcription:** `v = (q, p)`
- **Context:** tor v in R2nas v = (q, p), where q and p each belong to
- **Transcription note:** clean mathematical typography

### F7. mathematical-expression · PDF p.321 · `high`

$$
\omega _{0} :\mathbb{R}^{2 n} \times \mathbb{R}^{2 n} \to \mathbb{R}
$$

- **Source transcription:** `ω0 : R2n× R2n→R`
- **Context:** Rn. The standard symplectic form ω0 : R2n× R2n→R
- **Transcription note:** clean mathematical typography

### F8. definition · PDF p.321 · `high`

$$
\omega _{0}(v, v^{\\text{prime}}) = p \cdot q^{\\text{prime}}-q \cdot p^{\\text{prime}},
$$

- **Source transcription:** `ω0(v, v′) = p · q′-q · p′,`
- **Context:** Rn. The standard symplectic form ω0 : R2n× R2n→R is defined by the formula where “·” denotes the usual inner product in Rn. Geometrically, ω0(v, v′) can be interpreted as the sum of
- **Transcription note:** clean mathematical typography

### F9. mathematical-expression · PDF p.321 · `high`

$$
\omega _{0}(v, v^{\\text{prime}})
$$

- **Source transcription:** `ω0(v, v′)`
- **Context:** metrically, ω0(v, v′) can be interpreted as the sum of
- **Transcription note:** clean mathematical typography

### F10. mathematical-expression · PDF p.321 · `high`

$$
U \subset \mathbb{R}^{2 n}
$$

- **Source transcription:** `U ⊂R2n`
- **Context:** Let U ⊂R2nbe an open set. Recall that a map φ :
- **Transcription note:** clean mathematical typography

### F11. matrix · PDF p.321 · `high`

$$
\omega _{0}(v, v^{\\text{prime}}) = v^{\\text{prime}}\cdot Jv,
$$

- **Source transcription:** `ω0(v, v′) = v′· Jv,`
- **Context:** projections of v and v′to the qipi-planes. In terms of matrices, we can write where J is the 2n × 2n matrix
- **Transcription note:** clean mathematical typography

### F12. definition · PDF p.321 · `high`

$$
U \to \mathbb{R}^{2 n}
$$

- **Source transcription:** `U →R2n`
- **Context:** U →R2nis called smooth if it has continuous partial
- **Transcription note:** clean mathematical typography

### F13. matrix · PDF p.321 · `medium`

$$
n \times 2n
$$

- **Source transcription:** `n × 2n`
- **Context:** where J is the 2n × 2n matrix
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F14. matrix · PDF p.321 · `high`

$$
J = -I
$$

- **Source transcription:** `J =-I`
- **Context:** I and I is the n × n identity matrix. A linear map A : R2n→R2nthat preserves the prod-
- **Transcription note:** clean mathematical typography

### F15. mathematical-expression · PDF p.321 · `high`

$$
\phi : U \to \mathbb{R}^{2 n}
$$

- **Source transcription:** `φ : U →R2n`
- **Context:** A smooth nonlinear map φ : U →R2nis said to
- **Transcription note:** clean mathematical typography

### F16. mathematical-expression · PDF p.321 · `high`

$$
\phi ^{\\text{prime}}(x)
$$

- **Source transcription:** `φ′(x)`
- **Context:** φ′(x) of first derivatives of φ is a symplectic linear
- **Transcription note:** clean mathematical typography

### F17. mathematical-expression · PDF p.321 · `high`

$$
A :\mathbb{R}^{2 n} \to \mathbb{R}^{2 n}
$$

- **Source transcription:** `A : R2n→R2n`
- **Context:** A linear map A : R2n→R2nthat preserves the prod-
- **Transcription note:** clean mathematical typography

### F18. equation-or-identity · PDF p.321 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
\omega _{0}(Av, Av^{′}) =
```

- **Source transcription:** `ω0(Av, Av′) =`
- **Context:** uct ω0 of any two vectors (that is, ω0(Av, Av′) =
- **Transcription note:** expression appears truncated

### F19. definition · PDF p.321 · `high`

$$
v, v^{\\text{prime}} \in \mathbb{R}^{2 n}
$$

- **Source transcription:** `v, v′∈R2n`
- **Context:** ω0(v, v′) for all v, v′∈R2n) is called a symplectic
- **Transcription note:** clean mathematical typography

### F20. equation-or-identity · PDF p.321 · `high`

$$
JA = J
$$

- **Source transcription:** `JA = J`
- **Context:** A is symplectic if and only if ATJA = J, where AT
- **Transcription note:** clean mathematical typography

### F21. mathematical-expression · PDF p.321 · `high`

$$
A \to \phi (A)
$$

- **Source transcription:** `A →φ(A)`
- **Context:** A →φ(A) is invertible whenever A is a sufficiently
- **Transcription note:** clean mathematical typography

### F22. mathematical-expression · PDF p.321 · `medium`

$$
(2n)
$$

- **Source transcription:** `(2n)`
- **Context:** groups [III.48 §1] and is denoted by Sp(2n). One can
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F23. inequality · PDF p.321 · `high`

$$
n \ge 2.
$$

- **Source transcription:** `n ⩾2.`
- **Context:** ing. However, the converse does not hold when n ⩾2.
- **Transcription note:** clean mathematical typography

### F24. mathematical-expression · PDF p.321 · `high`

$$
(q_{1}, q_{2}, p_{1}, p_{2}) \mapsto (aq_{1}, q_{2}/a, ap_{1}, p_{2}/a)
$$

- **Source transcription:** `(q1, q2, p1, p2) ↦(aq1, q2/a, ap1, p2/a)`
- **Context:** ing. However, the converse does not hold when n ⩾2. For instance, if n = 2, the linear map has determinant 1 for any a ≠0, but it is symplectic only if a2= 1.
- **Transcription note:** clean mathematical typography

### F25. equation-or-identity · PDF p.321 · `high`

$$
a^{2} = 1.
$$

- **Source transcription:** `a2= 1.`
- **Context:** (q1, q2, p1, p2) ↦(aq1, q2/a, ap1, p2/a) has determinant 1 for any a ≠0, but it is symplectic The standard symplectic form ω0 has three properties worth noting. First, it is bilinear: the expression
- **Transcription note:** clean mathematical typography

### F26. equation-or-identity · PDF p.321 · `high`

$$
\omega _{0}(v, v^{\\text{prime}}) = -\omega _{0}(v^{\\text{prime}}, v)
$$

- **Source transcription:** `ω0(v, v′) = -ω0(v′, v)`
- **Context:** ω0(v, v′) varies linearly in v when v′is held fixed, and vice versa. Second, it is antisymmetric: we have ular ω0(v, v) = 0. Finally, it is nondegenerate, which means that for every nonzero v there is a nonzero
- **Transcription note:** clean mathematical typography

### F27. equation-or-identity · PDF p.321 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
\omega _{0}(v, v) =
```

- **Source transcription:** `ω0(v, v) =`
- **Context:** ular ω0(v, v) = 0. Finally, it is nondegenerate, which
- **Transcription note:** expression appears truncated

### F28. mathematical-expression · PDF p.321 · `high`

$$
\omega _{0}(v, v^{\\text{prime}}) \ne
$$

- **Source transcription:** `ω0(v, v′) ≠`
- **Context:** v′such that ω0(v, v′) ≠0. The standard symplectic
- **Transcription note:** clean mathematical typography


## Theorems, propositions, and theory statements

### T1. Formula / identity · PDF p.320-321 · `medium`

Just as riemannian geometry [I.3 §6.10] is based on euclidean geometry [I.3 §6.2], symplectic geometry is based on the geometry of the so-called linear symplectic space (R 2 n, ω 0). = (q, p) and v ′ = (q ′, p ′) Given two vectors v in the plane R 2, the signed area ω 0 (v, v ′) of the parallelogram spanned by v and v ′ is given by the formula q ′ q = pq ′ - qp ′. ω 0 (v, v ′) = det p ′ p It can also be written using matrices and inner products as ω 0 (v, v ′) = v ′ · Jv, where J is the 2 × 2 matrix J =. - 1 If a linear transformation A : R 2 → R 2 is area preserving and orientation preserving, then ω 0 (Av, Av ′) = ω 0 (v, v ′) for every v and v ′.

### T2. Formula / identity · PDF p.320-321 · `medium`

The standard symplectic form ω 0 : R 2 n × R 2 n → R is defined by the formula ω 0 (v, v ′) = p · q ′ - q · p ′, where “ · ” denotes the usual inner product in R n.

### T3. Formula / identity · PDF p.320-321 · `medium`

In terms of matrices, we can write ω 0 (v, v ′) = v ′ · Jv, where J is the 2 n × 2 n matrix I J = - I and I is the n × n identity matrix.

### T4. Theorem · PDF p.320-321 · `high`

(This is a special case of Darboux’s theorem.) Thus (R 2 n, ω 0) is essentially the “only” linear symplectic geometry in 2 n dimensions.

### T5. Theorem · PDF p.320-321 · `high`

In fact, Gromov’s nonsqueezing theorem (see below) shows how striking this difference can be.


## Mathematical concept inventory

- **standard symplectic form — 标准辛 form** · PDF p.321
- **symplectic — 辛** · PDF p.321
- **linear transformation — 线性变换** · PDF p.321
- **bilinear — bilinear** · PDF p.321
- **antisymmetric — antisymmetric** · PDF p.321
- **nondegenerate — nondegenerate** · PDF p.321
- **Darboux’s theorem — Darboux’s 定理** · PDF p.321
- **smooth — smooth** · PDF p.321
- **diffeomorphism — diffeomorphism** · PDF p.321
- **Jacobian matrix — Jacobian matrix** · PDF p.321
- **canonical transformations — canonical 变换** · PDF p.321

## Expanded source cross-references

### R1. Riemannian Metrics (I.3 §6.10)

- **Chinese title:** Riemannian Metrics
- **Graph node:** `section-article-i-3-some-fundamental-mathematical-definitions-6-10-riemannian-metrics-47fe301`
- **Occurrences:** 1
- **Evidence PDF pages:** 320
> Just as riemannian geometry [I.3 §6.10] is based on euclidean geometry [I.3 §6.2], symplectic geom-

### R2. Euclidean Geometry (I.3 §6.2)

- **Chinese title:** 欧氏几何
- **Graph node:** `section-article-i-3-some-fundamental-mathematical-definitions-6-2-euclidean-geometry-f2069ce`
- **Occurrences:** 1
- **Evidence PDF pages:** 320
> Just as riemannian geometry [I.3 §6.10] is based on euclidean geometry [I.3 §6.2], symplectic geometry is based on the geometry of the so-called linear

### R3. Determinants (III.15)

- **Chinese title:** 行列式
- **Graph node:** `concept-determinants`
- **Occurrences:** 1
- **Evidence PDF pages:** 321
> show that symplectic matrices A ∈ Sp (2 n) always have determinant [III.15] 1, and are thus volume preserving. However, the converse does not hold when n ⩾ 2.

### R4. Lie Groups (III.48 §1)

- **Chinese title:** Lie Groups
- **Graph node:** `section-concept-lie-theory-1-lie-groups-cacc2b5`
- **Occurrences:** 1
- **Evidence PDF pages:** 321
> transformations of (R 2 n, ω 0) is one of the classical lie groups [III.48 §1] and is denoted by Sp (2 n). One can show that symplectic matrices A ∈ Sp (2 n) always have


## Verification boundary

Definition sentences, theory statements, and concept markers come from the PDF text layer; formulae are transcribed from math-font and geometric information. Every item retains a PDF page and confidence flag. Complex matrices, fractions, radicals, scripts, and multiline expressions should still be checked against the source PDF.

<!-- MATH-CONTENT:END -->
