---
id: concept-c-star-algebras
lang: en
name: C*-Algebras
name_other: C* 代数
name_cn: C* 代数
name_en: C*-Algebras
kind: concept
kind_label: Mathematical concept
branch: analysis
branch_name: Analysis
summary: C*-Algebras is presented as a central concept associated with Analysis. The knowledge card records its mathematical
  role, motivating questions, representative structure, and links to neighboring topics.
summary_cn: 带范数和对合、满足 C* 恒等式的算子代数，是量子理论与非交换几何的重要语言。
summary_en: C*-Algebras is presented as a central concept associated with Analysis. The knowledge card records its mathematical
  role, motivating questions, representative structure, and links to neighboring topics.
intuition: ''
objects:
- algebra
- Banach algebra
- involution
- identity
- adjoint
key_ideas: []
questions:
- Does a limit exist?
- Can error be controlled?
- What does the spectrum of a function or operator reveal?
section: III.12
book_page: 172
book_page_end: 172
pdf_page: 195
pdf_page_end: 195
author: null
status: null
status_cn: null
status_en: null
level: 2
value: 3.2
color: '#fb7185'
keywords:
- C* 代数
- C*-Algebras
- III.12
- 分析
- Analysis
- algebra
- Banach algebra
- involution
- identity
- adjoint
source_synopsis_en: C*-Algebras is presented as a central concept associated with Analysis. The knowledge card records its
  mathematical role, motivating questions, representative structure, and links to neighboring topics.
outline: []
parent: null
parent_article: null
content_status: deep-source-theory-card
translation_quality: curated
source_kind: null
source_sha256: c41f64f28b32cab3de72856b1ead96652abf64b17e7b540d3e112955daa090d4
source_character_count: null
content_path: en/analysis/concept-c-star-algebras.md
relations:
- target: branch-analysis
  type: belongs_to
  label: belongs to
  note: C*-Algebras belongs to Analysis.
  directed: true
  weight: 0.55
  hidden: true
  layer: curated
- target: concept-von-neumann-algebras
  type: related
  label: is related to
  note: C*-Algebras is related to Von Neumann Algebras.
  directed: false
  weight: 1.0
  hidden: false
  layer: curated
- target: concept-hilbert-spaces
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from C*-Algebras to Hilbert Spaces (III.37); 1 occurrence(s) are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 195
  count: 1
  evidence_en:
  - of a C ∗ -algebra is the algebra B(H) of all continuous linear maps T defined on a hilbert space [III.37] H . The norm
    of T is defined to be the smallest constant
- target: concept-metric-spaces
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from C*-Algebras to Metric Spaces (III.56); 1 occurrence(s) are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 195
  count: 1
  evidence_en:
  - A banach space [III.62] is both a vector space [I.3 §2.3] and a metric space [III.56], and the study of Banach spaces
    is therefore a mixture of linear algebra
- target: concept-banach-spaces
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from C*-Algebras to Normed Spaces and Banach Spaces (III.62); 1 occurrence(s) are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 195
  count: 1
  evidence_en:
  - A banach space [III.62] is both a vector space [I.3 §2.3] and a metric space [III.56], and the study of
- target: field-operator-algebras
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from C*-Algebras to Operator Algebras (1 aggregated occurrence).
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 195
  count: 1
- target: section-article-i-3-some-fundamental-mathematical-definitions-2-3-vector-spaces-106b051
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from C*-Algebras to Vector Spaces (I.3 §2.3); 1 occurrence(s) are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 195
  count: 1
  evidence_en:
  - A banach space [III.62] is both a vector space [I.3 §2.3] and a metric space [III.56], and the study of Banach spaces
    is therefore a mixture of linear algebra
math_content_version: 0.5.0
source_catalog_id: concept-c-star-algebras
definition_count: 3
theory_statement_count: 3
formula_count: 7
concept_marker_count: 6
expanded_reference_count: 4
formula_confidence:
  high: 7
---

# C*-Algebras

> 中文：**C* 代数**

## Overview

C*-Algebras is presented as a central concept associated with Analysis. The knowledge card records its mathematical role, motivating questions, representative structure, and links to neighboring topics.

## Knowledge-map coordinates

- Type: **Mathematical concept**
- Branch: **Analysis**
- Source location: **III.12**
- Printed page: **172**
- PDF page: **195**

## Guiding questions

- Does a limit exist?
- Can error be controlled?
- What does the spectrum of a function or operator reveal?

## Direct connections

- **belongs to** → **Analysis**: C*-Algebras belongs to Analysis.
- **is related to** → **Von Neumann Algebras**: C*-Algebras is related to Von Neumann Algebras.
- **book cross-reference** → **Hilbert Spaces**: The source explicitly points from C*-Algebras to Hilbert Spaces (1 aggregated occurrence).
- **book cross-reference** → **Metric Spaces**: The source explicitly points from C*-Algebras to Metric Spaces (1 aggregated occurrence).
- **book cross-reference** → **Normed Spaces and Banach Spaces**: The source explicitly points from C*-Algebras to Normed Spaces and Banach Spaces (1 aggregated occurrence).
- **book cross-reference** → **Operator Algebras**: The source explicitly points from C*-Algebras to Operator Algebras (1 aggregated occurrence).
- **book cross-reference** → **Vector Spaces**: The source explicitly points from C*-Algebras to Vector Spaces (1 aggregated occurrence).

## Provenance and scope

This is an original structural synopsis based on the source hierarchy, page coordinates, and explicit cross-references. It is not a reproduction or paragraph-by-paragraph translation of the book.

<!-- MATH-CONTENT:START -->

# C*-Algebras: complete mathematical theory card

> 中文: **C* 代数**

## Source and coverage

- **Source location:** III.12
- **Branch:** analysis
- **Definition statements:** 3
- **Theory statements:** 3
- **Formulae:** 7
- **Concept markers:** 6
- **Explicit references:** 4

## Rigorous definitions and definitional statements

### D1. algebra

- **Chinese term:** 代数
- **Evidence:** PDF p.195; confidence `high`

However, sometimes one can: a vector space with a multiplicative structure is called an algebra, and if the vector space is also a Banach space, and if the multiplication has the property that ∥ xy ∥ ⩽ ∥ x ∥∥ y ∥ for any two elements x and y, then it is called a Banach algebra.

### D2. involution

- **Chinese term:** involution
- **Evidence:** PDF p.195; confidence `medium`

A more appropriate name might have been Gelfand algebras.) A C ∗ -algebra is a Banach algebra with an involution, which means a function that associates with each element x another element x ∗ in such a way that x ∗∗ = x, ∥ x ∗ ∥= ∥ x ∥, (x + y) ∗ = x ∗ + y ∗, and (xy) ∗ = y ∗ x ∗ for any elements x and y; this involution is required to satisfy the C ∗ - identity ∥ xx ∗ ∥= ∥ x ∥ 2.

### D3. involution

- **Chinese term:** involution
- **Evidence:** PDF p.195; confidence `high`

The norm of T is defined to be the smallest constant M such that ∥ Tx ∥ ⩽ M ∥ x ∥ for every x ∈ H, and the involution takes T to its adjoint.


## Formulae and mathematical expressions

Formulae are transcribed from the PDF math fonts, script positions, and layout into Markdown LaTeX. Each item retains its Unicode source transcription, page, and confidence; `low` and `medium` items should be checked against the source page. Formula candidates that are incomplete or contain mixed prose are retained as plain-text source fragments instead of being sent to the math renderer.

### F1. inequality · PDF p.195 · `high`

$$
∥xy∥\le ∥x∥∥y∥
$$

- **Source transcription:** `∥xy∥⩽∥x∥∥y∥`
- **Context:** cation has the property that ∥xy∥⩽∥x∥∥y∥for any
- **Transcription note:** clean mathematical typography

### F2. equation-or-identity · PDF p.195 · `high`

$$
x^{\ast \ast} = x,
$$

- **Source transcription:** `x∗∗= x,`
- **Context:** ment x another element x∗in such a way that x∗∗= x,
- **Transcription note:** clean mathematical typography

### F3. equation-or-identity · PDF p.195 · `high`

$$
∥x^{\ast}∥= ∥x∥, (x + y)^{\ast} = x^{\ast} + y^{\ast}, \text{and} (xy)^{\ast} = y^{\ast} x^{\ast}
$$

- **Source transcription:** `∥x∗∥= ∥x∥, (x + y)∗= x∗+ y∗, and (xy)∗= y∗x∗`
- **Context:** which means a function that associates with each element x another element x∗in such a way that x∗∗= x, for any elements x and y; this involution is required to satisfy the C∗-identity ∥xx∗∥= ∥x∥2. A basic example
- **Transcription note:** clean mathematical typography

### F4. equation-or-identity · PDF p.195 · `high`

$$
∥xx^{\ast}∥= ∥x∥^{2}
$$

- **Source transcription:** `∥xx∗∥= ∥x∥2`
- **Context:** satisfy the C∗-identity ∥xx∗∥= ∥x∥2. A basic example
- **Transcription note:** clean mathematical typography

### F5. definition · PDF p.195 · `high`

$$
x \in H
$$

- **Source transcription:** `x ∈H`
- **Context:** linear maps T defined on a hilbert space [III.37] H. The norm of T is defined to be the smallest constant involution takes T to its adjoint. This is a map T∗that has the property that ⟨x, Ty⟩= ⟨T∗x, y⟩for every x
- **Transcription note:** clean mathematical typography

### F6. definition · PDF p.195 · `high`

$$
∥Tx∥\le M∥x∥
$$

- **Source transcription:** `∥Tx∥⩽M∥x∥`
- **Context:** linear maps T defined on a hilbert space [III.37] H. The norm of T is defined to be the smallest constant involution takes T to its adjoint. This is a map T∗that has the property that ⟨x, Ty⟩= ⟨T∗x, y⟩for every x
- **Transcription note:** clean mathematical typography

### F7. equation-or-identity · PDF p.195 · `high`

$$
\langle x, Ty\rangle = \langle T^{\ast} x, y\rangle
$$

- **Source transcription:** `⟨x, Ty⟩= ⟨T∗x, y⟩`
- **Context:** M such that ∥Tx∥⩽M∥x∥for every x ∈H, and the involution takes T to its adjoint. This is a map T∗that and y in H. (It can be shown that there is exactly one map with this property.) If H is finite dimensional, then
- **Transcription note:** clean mathematical typography


## Theorems, propositions, and theory statements

### T1. Formula / identity · PDF p.195 · `medium`

A more appropriate name might have been Gelfand algebras.) A C ∗ -algebra is a Banach algebra with an involution, which means a function that associates with each element x another element x ∗ in such a way that x ∗∗ = x, ∥ x ∗ ∥= ∥ x ∥, (x + y) ∗ = x ∗ + y ∗, and (xy) ∗ = y ∗ x ∗ for any elements x and y; this involution is required to satisfy the C ∗ - identity ∥ xx ∗ ∥= ∥ x ∥ 2.

### T2. Theory statement · PDF p.195 · `medium`

(It can be shown that there is exactly one map with this property.) If H is finite dimensional, then T can be thought of as an n × n matrix for some n, and T ∗ is then the complex conjugate of the transpose of T.

### T3. Theorem · PDF p.195 · `high`

A fundamental theorem of Gelfand and Naimark states that every C ∗ -algebra can be represented as a subalgebra of B(H) for some Hilbert space H.


## Mathematical concept inventory

- **algebra — 代数** · PDF p.195
- **Banach alge- — Banach alge** · PDF p.195
- **bra — bra** · PDF p.195
- **involution — involution** · PDF p.195
- **identity — identity** · PDF p.195
- **adjoint — adjoint** · PDF p.195

## Expanded source cross-references

### R1. Vector Spaces (I.3 §2.3)

- **Chinese title:** Vector Spaces
- **Graph node:** `section-article-i-3-some-fundamental-mathematical-definitions-2-3-vector-spaces-106b051`
- **Occurrences:** 1
- **Evidence PDF pages:** 195
> A banach space [III.62] is both a vector space [I.3 §2.3] and a metric space [III.56], and the study of Banach spaces is therefore a mixture of linear algebra

### R2. Hilbert Spaces (III.37)

- **Chinese title:** 希尔伯特空间
- **Graph node:** `concept-hilbert-spaces`
- **Occurrences:** 1
- **Evidence PDF pages:** 195
> of a C ∗ -algebra is the algebra B(H) of all continuous linear maps T defined on a hilbert space [III.37] H. The norm of T is defined to be the smallest constant

### R3. Metric Spaces (III.56)

- **Chinese title:** 度量空间
- **Graph node:** `concept-metric-spaces`
- **Occurrences:** 1
- **Evidence PDF pages:** 195
> A banach space [III.62] is both a vector space [I.3 §2.3] and a metric space [III.56], and the study of Banach spaces is therefore a mixture of linear algebra

### R4. Normed Spaces and Banach Spaces (III.62)

- **Chinese title:** 赋范空间与巴拿赫空间
- **Graph node:** `concept-banach-spaces`
- **Occurrences:** 1
- **Evidence PDF pages:** 195
> A banach space [III.62] is both a vector space [I.3 §2.3] and a metric space [III.56], and the study of


## Verification boundary

Definition sentences, theory statements, and concept markers come from the PDF text layer; formulae are transcribed from math-font and geometric information. Every item retains a PDF page and confidence flag. Complex matrices, fractions, radicals, scripts, and multiline expressions should still be checked against the source PDF.

<!-- MATH-CONTENT:END -->
