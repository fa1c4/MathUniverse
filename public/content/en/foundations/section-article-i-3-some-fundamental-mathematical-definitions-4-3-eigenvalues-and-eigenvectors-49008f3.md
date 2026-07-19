---
id: section-article-i-3-some-fundamental-mathematical-definitions-4-3-eigenvalues-and-eigenvectors-49008f3
lang: en
name: Eigenvalues and Eigenvectors
name_other: 特征值与特征向量
name_cn: 特征值与特征向量
name_en: Eigenvalues and Eigenvectors
kind: section
kind_label: Source section
branch: foundations
branch_name: Foundations, Logic & Set Theory
summary: Within “Some Fundamental Mathematical Definitions,” this section develops the topic's definitions, questions, examples,
  and conceptual relationships for “Eigenvalues and Eigenvectors.” It is indexed as part of Foundations, Logic & Set Theory
  and connected to the source hierarchy and every explicit cross-reference detected in the book.
summary_cn: 本节围绕“特征值与特征向量”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“若干基础数学定义”以及基础、逻辑与集合知识体系中的位置。
summary_en: Within “Some Fundamental Mathematical Definitions,” this section develops the topic's definitions, questions,
  examples, and conceptual relationships for “Eigenvalues and Eigenvectors.” It is indexed as part of Foundations, Logic &
  Set Theory and connected to the source hierarchy and every explicit cross-reference detected in the book.
intuition: ''
objects:
- eigenvector
- eigenvalue
key_ideas: []
questions:
- Which statements are provable?
- Are axiom systems consistent or independent?
- How should infinite objects be organized?
section: I.3 §4.3
book_page: 30
book_page_end: 30
pdf_page: 53
pdf_page_end: 53
author: null
status: null
status_cn: null
status_en: null
level: 4
value: 1.9200000000000002
color: '#a78bfa'
keywords:
- 特征值与特征向量
- Eigenvalues and Eigenvectors
- I.3 §4.3
- 若干基础数学定义
- Some Fundamental Mathematical Definitions
- eigenvector
- eigenvalue
source_synopsis_en: ''
outline: []
parent: section-article-i-3-some-fundamental-mathematical-definitions-4-functions-between-algebraic-structures-831788c
parent_article: overview-fundamental-definitions
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: eb28cbe2cecb26819c9bc276259a792e7b24ebe577f46a2bd6a51b53d1ced12b
source_character_count: 3287
content_path: en/foundations/section-article-i-3-some-fundamental-mathematical-definitions-4-3-eigenvalues-and-eigenvectors-49008f3.md
relations:
- target: section-article-i-3-some-fundamental-mathematical-definitions-4-functions-between-algebraic-structures-831788c
  type: belongs_to
  label: belongs to
  note: Eigenvalues and Eigenvectors is a source-section node nested under Functions between Algebraic Structures.
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: core-eigen
  type: explains
  label: explains
  note: The source section Eigenvalues and Eigenvectors directly explains or develops the knowledge node Eigenvalues & Eigenvectors.
  directed: true
  weight: 0.78
  hidden: false
  layer: source-alignment
- target: concept-exp-log
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Eigenvalues and Eigenvectors to The Exponential and Logarithmic Functions (III.25);
    1 occurrence(s) are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 53
  count: 1
  evidence_en:
  - 'The second example concerns the interesting property of the exponential function [III.25] e x : that its derivative is
    the same function. In other words, if'
- target: application-algorithm-design
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Eigenvalues and Eigenvectors to The Mathematics of Algorithm Design (VII.5); 1 occurrence(s)
    are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 53
  count: 1
  evidence_en:
  - order. Details can be found in the mathematics of algorithm design [VII.5]. The second example concerns the interesting
    prop-
math_content_version: 0.5.0
source_catalog_id: section-article-i-3-some-fundamental-mathematical-definitions-4-3-eigenvalues-and-eigenvectors-49008f3
definition_count: 1
theory_statement_count: 0
formula_count: 10
concept_marker_count: 2
expanded_reference_count: 2
formula_confidence:
  high: 9
  low: 1
---

# Eigenvalues and Eigenvectors

> 中文：**特征值与特征向量**

## Overview

Within “Some Fundamental Mathematical Definitions,” this section develops the topic's definitions, questions, examples, and conceptual relationships for “Eigenvalues and Eigenvectors.” It is indexed as part of Foundations, Logic & Set Theory and connected to the source hierarchy and every explicit cross-reference detected in the book.

## Knowledge-map coordinates

- Type: **Source section**
- Branch: **Foundations, Logic & Set Theory**
- Source location: **I.3 §4.3**
- Printed page: **30**
- PDF page: **53**
- Parent article: **Some Fundamental Mathematical Definitions** / 若干基础数学定义

## Guiding questions

- Which statements are provable?
- Are axiom systems consistent or independent?
- How should infinite objects be organized?

## Direct connections

- **belongs to** → **Functions between Algebraic Structures**: Eigenvalues and Eigenvectors is a source-section node nested under Functions between Algebraic Structures.
- **explains** → **Eigenvalues & Eigenvectors**: The source section Eigenvalues and Eigenvectors directly explains or develops the knowledge node Eigenvalues & Eigenvectors.
- **book cross-reference** → **Exponential and Logarithmic Functions**: The source explicitly points from Eigenvalues and Eigenvectors to Exponential and Logarithmic Functions (1 aggregated occurrence).
- **book cross-reference** → **Mathematics of Algorithm Design**: The source explicitly points from Eigenvalues and Eigenvectors to Mathematics of Algorithm Design (1 aggregated occurrence).

## Provenance and scope

This is an original structural synopsis based on the source hierarchy, page coordinates, and explicit cross-references. It is not a reproduction or paragraph-by-paragraph translation of the book.

<!-- MATH-CONTENT:START -->

# Eigenvalues and Eigenvectors: complete mathematical theory card

> 中文: **Eigenvalues and Eigenvectors**

## Source and coverage

- **Source location:** I.3 §4.3
- **Branch:** foundations
- **Definition statements:** 1
- **Theory statements:** 0
- **Formulae:** 10
- **Concept markers:** 2
- **Explicit references:** 2

## Rigorous definitions and definitional statements

### D1. eigenvalue

- **Chinese term:** eigenvalue
- **Evidence:** PDF p.53; confidence `high`

The scalar in question is called the eigenvalue corresponding to v.


## Formulae and mathematical expressions

Formulae are transcribed from the PDF math fonts, script positions, and layout into Markdown LaTeX. Each item retains its Unicode source transcription, page, and confidence; `low` and `medium` items should be checked against the source page. Formula candidates that are incomplete or contain mixed prose are retained as plain-text source fragments instead of being sent to the math renderer.

### F1. mathematical-expression · PDF p.53 · `high`

$$
S : V \to V
$$

- **Source transcription:** `S : V →V`
- **Context:** Let V be a vector space and let S : V →V be a lin-
- **Transcription note:** clean mathematical typography

### F2. equation-or-identity · PDF p.53 · `high`

$$
Sv = \lambda v
$$

- **Source transcription:** `Sv = λv`
- **Context:** v; that is, Sv = λv for some scalar λ. The scalar in
- **Transcription note:** clean mathematical typography

### F3. equation-or-identity · PDF p.53 · `high`

$$
f(x) = e^{x}, \text{then} f^{\\text{prime}}(x) = f(x)
$$

- **Source transcription:** `f(x) = ex, then f′(x) = f(x)`
- **Context:** erty of the exponential function [III.25] ex: that its derivative is the same function. In other words, if as we saw earlier, can be thought of as a linear map, and if f′(x) = f(x) then this map leaves the func-
- **Transcription note:** clean mathematical typography

### F4. equation-or-identity · PDF p.53 · `high`

$$
f^{\\text{prime}}(x) = f(x)
$$

- **Source transcription:** `f′(x) = f(x)`
- **Context:** and if f′(x) = f(x) then this map leaves the func-
- **Transcription note:** clean mathematical typography

### F5. equation-or-identity · PDF p.53 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
g(x) =
```

- **Source transcription:** `g(x) =`
- **Context:** tor with eigenvalue 1. More generally, if g(x) = eλx,
- **Transcription note:** expression appears truncated

### F6. equation-or-identity · PDF p.53 · `high`

$$
g^{\\text{prime}}(x) = \lambda e^{\lambda x} = \lambda g(x), so g
$$

- **Source transcription:** `g′(x) = λeλx= λg(x), so g`
- **Context:** tion f unchanged, which says that f is an eigenvector with eigenvalue 1. More generally, if g(x) = eλx, the differentiation map, with eigenvalue λ. Many linear differential equations can be thought of as asking for
- **Transcription note:** clean mathematical typography

### F7. equation-or-identity · PDF p.53 · `high`

$$
T(v_{i}) = \lambda _{i}v_{i}
$$

- **Source transcription:** `T(vi) = λivi`
- **Context:** eigenvalue λi. That is, suppose that T(vi) = λivi for
- **Transcription note:** clean mathematical typography

### F8. mathematical-expression · PDF p.53 · `high`

$$
a_{1}v_{1} + \cdot \cdot \cdot + a_{n}v_{n},
$$

- **Source transcription:** `a1v1 + · · · + anvn,`
- **Context:** one way of writing it in the form a1v1 + · · · + anvn,
- **Transcription note:** clean mathematical typography

### F9. equation-or-identity · PDF p.53 · `high`

$$
T(w) = \lambda _{1}a_{1}v_{1} + \cdot \cdot \cdot + \lambda _{n}a_{n}v_{n}.
$$

- **Source transcription:** `T(w) = λ1a1v1 + · · · + λnanvn.`
- **Context:** one way of writing it in the form a1v1 + · · · + anvn, and then Roughly speaking, this says that T stretches the part of w in direction vi by a factor of λi. But now it is easy
- **Transcription note:** clean mathematical typography

### F10. equation-or-identity · PDF p.53 · `high`

$$
T^{m} (w) = \lambda \frac{m}{1}a_{1}v_{1} + \cdot \cdot \cdot + \lambda ^{m}
$$

- **Source transcription:** `Tm(w) = λm1a1v1 + · · · + λm`
- **Context:** to say what happens if we apply T not just once but m times to w. The result will be nanvn. In other words, now the amount by which we stretch in
- **Transcription note:** clean mathematical typography


## Theorems, propositions, and theory statements

No explicit theorem-like statement was detected in this source interval.

## Mathematical concept inventory

- **eigenvector — eigenvector** · PDF p.53
- **eigenvalue — eigenvalue** · PDF p.53

## Expanded source cross-references

### R1. The Exponential and Logarithmic Functions (III.25)

- **Chinese title:** 指数函数与对数函数
- **Graph node:** `concept-exp-log`
- **Occurrences:** 1
- **Evidence PDF pages:** 53
> The second example concerns the interesting property of the exponential function [III.25] e x : that its derivative is the same function. In other words, if

### R2. The Mathematics of Algorithm Design (VII.5)

- **Chinese title:** 算法设计的数学
- **Graph node:** `application-algorithm-design`
- **Occurrences:** 1
- **Evidence PDF pages:** 53
> order. Details can be found in the mathematics of algorithm design [VII.5]. The second example concerns the interesting prop-


## Verification boundary

Definition sentences, theory statements, and concept markers come from the PDF text layer; formulae are transcribed from math-font and geometric information. Every item retains a PDF page and confidence flag. Complex matrices, fractions, radicals, scripts, and multiline expressions should still be checked against the source PDF.

<!-- MATH-CONTENT:END -->
