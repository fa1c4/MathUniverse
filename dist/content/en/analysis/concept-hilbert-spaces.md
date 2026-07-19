---
id: concept-hilbert-spaces
lang: en
name: Hilbert Spaces
name_other: 希尔伯特空间
name_cn: 希尔伯特空间
name_en: Hilbert Spaces
kind: concept
kind_label: Mathematical concept
branch: analysis
branch_name: Analysis
summary: Hilbert Spaces is presented as a central concept associated with Analysis. The knowledge card records its mathematical
  role, motivating questions, representative structure, and links to neighboring topics.
summary_cn: 完备内积空间，把欧氏几何推广到无限维函数空间。
summary_en: Hilbert Spaces is presented as a central concept associated with Analysis. The knowledge card records its mathematical
  role, motivating questions, representative structure, and links to neighboring topics.
intuition: ''
objects:
- conjugate-linear
- define
- norm
- completeness
- Hilbert space
- trigonometric function
- orthonormal basis
- an inner product space
key_ideas: []
questions:
- Does a limit exist?
- Can error be controlled?
- What does the spectrum of a function or operator reveal?
section: III.37
book_page: 219
book_page_end: 221
pdf_page: 242
pdf_page_end: 244
author: null
status: null
status_cn: null
status_en: null
level: 2
value: 3.2
color: '#fb7185'
keywords:
- 希尔伯特空间
- Hilbert Spaces
- III.37
- 分析
- Analysis
- conjugate-linear
- define
- norm
- completeness
- Hilbert space
- trigonometric function
- orthonormal basis
- an inner product space
source_synopsis_en: Hilbert Spaces is presented as a central concept associated with Analysis. The knowledge card records
  its mathematical role, motivating questions, representative structure, and links to neighboring topics.
outline: []
parent: null
parent_article: null
content_status: deep-source-theory-card
translation_quality: curated
source_kind: null
source_sha256: 522ab8bd3eed596bf41cc35211cfc5571496a514d707027049f436bb2f0c1238
source_character_count: null
content_path: en/analysis/concept-hilbert-spaces.md
relations:
- target: concept-linear-operators
  type: ambient_space
  label: has ambient space
  note: Hilbert Spaces has ambient space Linear Operators and Their Properties.
  directed: true
  weight: 1.0
  hidden: false
  layer: curated
- target: branch-analysis
  type: belongs_to
  label: belongs to
  note: Hilbert Spaces belongs to Analysis.
  directed: true
  weight: 0.55
  hidden: true
  layer: curated
- target: concept-von-neumann-algebras
  type: prerequisite
  label: is a prerequisite for
  note: Hilbert Spaces is a prerequisite for Von Neumann Algebras.
  directed: true
  weight: 0.95
  hidden: false
  layer: curated
- target: result-inequalities
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Hilbert Spaces to Inequalities (V.19); 1 occurrence(s) are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 243
  count: 1
  evidence_en:
  - (which can be shown to converge by the cauchyschwarz inequality [V.19]). (ii) L 2 [ 0 , 2 π] is the set of all functions
    f defined on
- target: section-article-i-3-some-fundamental-mathematical-definitions-4-2-linear-maps-and-matrices-10518ab
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Hilbert Spaces to Linear Maps and Matrices (I.3 §4.2); 1 occurrence(s) are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 242
  count: 1
  evidence_en:
  - The theory of vector spaces [I.3 §2.3] and linear maps [I.3 §4.2] underpins a large part of mathematics. However, angles
    cannot be defined using vector space
- target: concept-linear-operators
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Hilbert Spaces to Linear Operators and Their Properties (III.50); 1 occurrence(s)
    are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 244
  count: 1
  evidence_en:
  - 'For this and other reasons, the study of linear operators [III.50] on Hilbert spaces is a major branch of mathematics:
    see operator algebras [IV.15].'
- target: concept-metric-spaces
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Hilbert Spaces to Metric Spaces (III.56); 1 occurrence(s) are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 243
  count: 1
  evidence_en:
  - This definition of distance satisfies the axioms for a metric space [III.56]. From the notion of angle, we can say what
    it is for v and w to be orthogonal to each
- target: concept-banach-spaces
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Hilbert Spaces to Normed Spaces and Banach Spaces (III.62); 1 occurrence(s) are
    aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 243
  count: 1
  evidence_en:
  - erty of completeness , which is briefly discussed at the end of [III.62]. A complete inner product space is called a Hilbert
    space .
- target: field-operator-algebras
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Hilbert Spaces to Operator Algebras (IV.15); 1 occurrence(s) are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 244
  count: 1
  evidence_en:
  - 'ators [III.50] on Hilbert spaces is a major branch of mathematics: see operator algebras [IV.15]. III.38'
- target: section-article-i-3-some-fundamental-mathematical-definitions-2-3-vector-spaces-106b051
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Hilbert Spaces to Vector Spaces (I.3 §2.3); 1 occurrence(s) are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 242
  count: 1
  evidence_en:
  - Hilbert Spaces The theory of vector spaces [I.3 §2.3] and linear maps [I.3 §4.2] underpins a large part of mathematics.
math_content_version: 0.5.0
source_catalog_id: concept-hilbert-spaces
definition_count: 5
theory_statement_count: 0
formula_count: 15
concept_marker_count: 8
expanded_reference_count: 7
formula_confidence:
  high: 8
  low: 2
  medium: 5
---

# Hilbert Spaces

> 中文：**希尔伯特空间**

## Overview

Hilbert Spaces is presented as a central concept associated with Analysis. The knowledge card records its mathematical role, motivating questions, representative structure, and links to neighboring topics.

## Knowledge-map coordinates

- Type: **Mathematical concept**
- Branch: **Analysis**
- Source location: **III.37**
- Printed page: **219**
- PDF page: **242**

## Guiding questions

- Does a limit exist?
- Can error be controlled?
- What does the spectrum of a function or operator reveal?

## Direct connections

- **has ambient space** → **Linear Operators and Their Properties**: Hilbert Spaces has ambient space Linear Operators and Their Properties.
- **belongs to** → **Analysis**: Hilbert Spaces belongs to Analysis.
- **is a prerequisite for** → **Von Neumann Algebras**: Hilbert Spaces is a prerequisite for Von Neumann Algebras.
- **book cross-reference** → **Inequalities**: The source explicitly points from Hilbert Spaces to Inequalities (1 aggregated occurrence).
- **book cross-reference** → **Linear Maps and Matrices**: The source explicitly points from Hilbert Spaces to Linear Maps and Matrices (1 aggregated occurrence).
- **book cross-reference** → **Linear Operators and Their Properties**: The source explicitly points from Hilbert Spaces to Linear Operators and Their Properties (1 aggregated occurrence).
- **book cross-reference** → **Metric Spaces**: The source explicitly points from Hilbert Spaces to Metric Spaces (1 aggregated occurrence).
- **book cross-reference** → **Normed Spaces and Banach Spaces**: The source explicitly points from Hilbert Spaces to Normed Spaces and Banach Spaces (1 aggregated occurrence).
- **book cross-reference** → **Operator Algebras**: The source explicitly points from Hilbert Spaces to Operator Algebras (1 aggregated occurrence).
- **book cross-reference** → **Vector Spaces**: The source explicitly points from Hilbert Spaces to Vector Spaces (1 aggregated occurrence).

## Provenance and scope

This is an original structural synopsis based on the source hierarchy, page coordinates, and explicit cross-references. It is not a reproduction or paragraph-by-paragraph translation of the book.

<!-- MATH-CONTENT:START -->

# Hilbert Spaces: complete mathematical theory card

> 中文: **希尔伯特空间**

## Source and coverage

- **Source location:** III.37
- **Branch:** analysis
- **Definition statements:** 5
- **Theory statements:** 0
- **Formulae:** 15
- **Concept markers:** 8
- **Explicit references:** 7

## Rigorous definitions and definitional statements

### D1. an inner product space

- **Chinese term:** inner product 空间
- **Evidence:** PDF p.242-244; confidence `high`

In a general vector space, any function ⟨ v, w ⟩ of pairs of vectors v and w that has these two properties is called an inner product, and a vector space with an inner product is called an inner product space.

### D2. Definition 2

- **Chinese term:** Definition 2
- **Evidence:** PDF p.242-244; confidence `medium`

From the notion of angle, we can say what it is for v and w to be orthogonal to each other: this simply means that ⟨ v, w ⟩= 0.

### D3. Hilbert space

- **Chinese term:** Hilbert 空间
- **Evidence:** PDF p.242-244; confidence `high`

A complete inner product space is called a Hilbert space.

### D4. define

- **Chinese term:** define
- **Evidence:** PDF p.242-244; confidence `high`

The inner product of two functions f and g in L 2 [0, 2 π] is defined to be 2 π f(x)g(x) d x.

### D5. trigonometric function

- **Chinese term:** trigonometric 函数
- **Evidence:** PDF p.242-244; confidence `medium`

This means a set of vectors e i with the following three properties: • ∥ e i ∥= 1 for every i; • ⟨ e i, e j ⟩= 0 whenever i ̸= j; and • every vector v in the space can be expressed as a i λ i e i. convergent sum of the form The trigonometric functions do not quite form an orthonormal basis of L 2 [0, 2 π] but suitable multiples of them do.


## Formulae and mathematical expressions

Formulae are transcribed from the PDF math fonts, script positions, and layout into Markdown LaTeX. Each item retains its Unicode source transcription, page, and confidence; `low` and `medium` items should be checked against the source page. Formula candidates that are incomplete or contain mixed prose are retained as plain-text source fragments instead of being sent to the math renderer.

### F1. mathematical-expression · PDF p.243 · `high`

$$
(i) ℓ_{2}
$$

- **Source transcription:** `(i) ℓ2`
- **Context:** (i) ℓ2 is the natural infinite-dimensional generaliza-
- **Transcription note:** clean mathematical typography

### F2. mathematical-expression · PDF p.243 · `high`

$$
(a_{1}, a_{2}, a_{3},... )
$$

- **Source transcription:** `(a1, a2, a3,...)`
- **Context:** is the set of all sequences (a1, a2, a3,...) such
- **Transcription note:** clean mathematical typography

### F3. mathematical-expression · PDF p.243 · `low`

$$
|a_{1}|^{2} + |a_{2}|^{2} + |a_{3}|^{2} + \cdot \cdot \cdot
$$

- **Source transcription:** `|a1|2+ |a2|2+ |a3|2+ · · ·`
- **Context:** tion of Rnwith the standard scalar product. It is the set of all sequences (a1, a2, a3,...) such converges. The inner product of (a1, a2, a3,...) and (b1, b2, b3,...) is a1b1 + a2b2 + a3b3 + · · ·
- **Transcription note:** expression appears truncated

### F4. equation-or-identity · PDF p.243 · `high`

$$
\langle \lambda u + \mu v, w\rangle = \lambda \langle u, w\rangle + \mu \langle v, w\rangle
$$

- **Source transcription:** `⟨λu + μv, w⟩= λ⟨u, w⟩+ μ⟨v, w⟩`
- **Context:** the following two. (i) It is linear in each variable separately. That is, vectors u, v, and w and any two scalars λ and μ, and similarly ⟨u, λv + μw⟩= λ⟨u, v⟩+ μ⟨u, w⟩.
- **Transcription note:** clean mathematical typography

### F5. inequality · PDF p.243 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
(b_{1}, b_{2}, b_{3}, . . . ) is a_{1}b_{1} + a_{2}b_{2} + a_{3}b_{3} + \cdot \cdot \cdot
```

- **Source transcription:** `(b1, b2, b3,...) is a1b1 + a2b2 + a3b3 + · · ·`
- **Context:** that the infinite sum |a1|2+ |a2|2+ |a3|2+ · · · converges. The inner product of (a1, a2, a3,...) (which can be shown to converge by the cauchyschwarz inequality [V.19]).
- **Transcription note:** expression appears truncated

### F6. equation-or-identity · PDF p.243 · `high`

$$
\langle u, \lambda v + \mu w\rangle = \lambda \langle u, v\rangle + \mu \langle u, w\rangle.
$$

- **Source transcription:** `⟨u, λv + μw⟩= λ⟨u, v⟩+ μ⟨u, w⟩.`
- **Context:** ⟨λu + μv, w⟩= λ⟨u, w⟩+ μ⟨v, w⟩for any three vectors u, v, and w and any two scalars λ and μ, (ii) The scalar product ⟨v, v⟩of any vector v with itself is always a nonnegative real number, and is
- **Transcription note:** clean mathematical typography

### F7. definition · PDF p.243 · `high`

$$
L_{2}[0, 2\pi ]
$$

- **Source transcription:** `L2[0, 2π]`
- **Context:** (ii) L2[0, 2π] is the set of all functions f defined on
- **Transcription note:** clean mathematical typography

### F8. mathematical-expression · PDF p.243 · `medium`

$$
[0, 2\pi ]
$$

- **Source transcription:** `[0, 2π]`
- **Context:** the interval [0, 2π] of all real numbers between 0
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F9. mathematical-expression · PDF p.243 · `high`

$$
|f (x)|^{2}dx
$$

- **Source transcription:** `|f (x)|2dx`
- **Context:** the interval [0, 2π] of all real numbers between 0 2π and 2π, such that the integral makes sense and is finite. The inner product of
- **Transcription note:** clean mathematical typography

### F10. equation-or-identity · PDF p.243 · `high`

$$
\text{and} \langle u, \lambda v \lambda \text{and} + \mu \mu w, \langle \lambda u\rangle =+\mu v, w\lambda ¯\langle u, v\rangle =\rangle + \lambda ¯\mu \langle u, w\langle u, w\rangle +\rangle \mu \langle v, w\rangle,
$$

- **Source transcription:** `and ⟨u, λv λ and + μ μw, ⟨λu⟩=+μv, wλ¯⟨u, v⟩=⟩+ λ ¯μ⟨u, w⟨u, w⟩+⟩μ⟨v, w⟩,`
- **Context:** the following modification. (i′) For any three vectors u, v, and w and any two the inner product is conjugate-linear in the second variable.
- **Transcription note:** clean mathematical typography

### F11. definition · PDF p.243 · `medium`

$$
\langle v, w\rangle /∥v∥∥w∥
$$

- **Source transcription:** `⟨v, w⟩/∥v∥∥w∥`
- **Context:** ⟨v, w⟩/∥v∥∥w∥. Once length has been defined, we can
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F12. mathematical-expression · PDF p.243 · `medium`

$$
∥v -w∥.
$$

- **Source transcription:** `∥v -w∥.`
- **Context:** v and w is the length of their difference, or ∥v -w∥.
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F13. equation-or-identity · PDF p.243 · `medium`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
• ∥• ⟨ee\frac{i}{i}, e∥=_{j}⟩= 1 for every 0 whenever i; i ̸= j
```

- **Source transcription:** `• ∥• ⟨eeii, e∥=j⟩= 1 for every 0 whenever i; i ̸= j`
- **Context:** an orthonormal basis. This means a set of vectors ei with the following three properties: • every vector v in the space can be expressed as a iλiei.
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F14. equation-or-identity · PDF p.243 · `high`

$$
\langle v, w\rangle = 0.
$$

- **Source transcription:** `⟨v, w⟩= 0.`
- **Context:** other: this simply means that ⟨v, w⟩= 0.
- **Transcription note:** clean mathematical typography

### F15. mathematical-expression · PDF p.244 · `medium`

$$
(0, 0)
$$

- **Source transcription:** `(0, 0)`
- **Context:** two paths that begin and end at (0, 0) are homotopic,
- **Transcription note:** fragment, residual prose, or long multi-line expression


## Theorems, propositions, and theory statements

No explicit theorem-like statement was detected in this source interval.

## Mathematical concept inventory

- **conjugate-linear — conjugate-linear** · PDF p.243
- **define — define** · PDF p.243
- **norm — norm** · PDF p.243
- **completeness — 完备性** · PDF p.243
- **Hilbert space — Hilbert 空间** · PDF p.243
- **trigonometric function — trigonometric 函数** · PDF p.243
- **orthonormal basis — orthonormal basis** · PDF p.243
- **an inner product space — inner product 空间** · PDF p.242

## Expanded source cross-references

### R1. Vector Spaces (I.3 §2.3)

- **Chinese title:** Vector Spaces
- **Graph node:** `section-article-i-3-some-fundamental-mathematical-definitions-2-3-vector-spaces-106b051`
- **Occurrences:** 1
- **Evidence PDF pages:** 242
> Hilbert Spaces The theory of vector spaces [I.3 §2.3] and linear maps [I.3 §4.2] underpins a large part of mathematics.

### R2. Linear Maps and Matrices (I.3 §4.2)

- **Chinese title:** Linear Maps and Matrices
- **Graph node:** `section-article-i-3-some-fundamental-mathematical-definitions-4-2-linear-maps-and-matrices-10518ab`
- **Occurrences:** 1
- **Evidence PDF pages:** 242
> The theory of vector spaces [I.3 §2.3] and linear maps [I.3 §4.2] underpins a large part of mathematics. However, angles cannot be defined using vector space

### R3. Linear Operators and Their Properties (III.50)

- **Chinese title:** 线性算子及其性质
- **Graph node:** `concept-linear-operators`
- **Occurrences:** 1
- **Evidence PDF pages:** 244
> For this and other reasons, the study of linear operators [III.50] on Hilbert spaces is a major branch of mathematics: see operator algebras [IV.15].

### R4. Metric Spaces (III.56)

- **Chinese title:** 度量空间
- **Graph node:** `concept-metric-spaces`
- **Occurrences:** 1
- **Evidence PDF pages:** 243
> This definition of distance satisfies the axioms for a metric space [III.56]. From the notion of angle, we can say what it is for v and w to be orthogonal to each

### R5. Normed Spaces and Banach Spaces (III.62)

- **Chinese title:** 赋范空间与巴拿赫空间
- **Graph node:** `concept-banach-spaces`
- **Occurrences:** 1
- **Evidence PDF pages:** 243
> erty of completeness, which is briefly discussed at the end of [III.62]. A complete inner product space is called a Hilbert space.

### R6. Operator Algebras (IV.15)

- **Chinese title:** 算子代数
- **Graph node:** `field-operator-algebras`
- **Occurrences:** 1
- **Evidence PDF pages:** 244
> ators [III.50] on Hilbert spaces is a major branch of mathematics: see operator algebras [IV.15]. III.38

### R7. Inequalities (V.19)

- **Chinese title:** 不等式
- **Graph node:** `result-inequalities`
- **Occurrences:** 1
- **Evidence PDF pages:** 243
> (which can be shown to converge by the cauchyschwarz inequality [V.19]). (ii) L 2 [0, 2 π] is the set of all functions f defined on


## Verification boundary

Definition sentences, theory statements, and concept markers come from the PDF text layer; formulae are transcribed from math-font and geometric information. Every item retains a PDF page and confidence flag. Complex matrices, fractions, radicals, scripts, and multiline expressions should still be checked against the source PDF.

<!-- MATH-CONTENT:END -->
