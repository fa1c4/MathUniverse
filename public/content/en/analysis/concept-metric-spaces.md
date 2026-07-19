---
id: concept-metric-spaces
lang: en
name: Metric Spaces
name_other: 度量空间
name_cn: 度量空间
name_en: Metric Spaces
kind: concept
kind_label: Mathematical concept
branch: analysis
branch_name: Analysis
summary: Metric Spaces is presented as a central concept associated with Analysis. The knowledge card records its mathematical
  role, motivating questions, representative structure, and links to neighboring topics.
summary_cn: 带距离函数的集合，为收敛、连续和几何提供统一框架。
summary_en: Metric Spaces is presented as a central concept associated with Analysis. The knowledge card records its mathematical
  role, motivating questions, representative structure, and links to neighboring topics.
intuition: ''
objects:
- symmetric
- triangle inequality
- metric
- space
- Euclidean distance
- Euclidean space
- Hamming distance
- geodesic
key_ideas: []
questions:
- Does a limit exist?
- Can error be controlled?
- What does the spectrum of a function or operator reveal?
section: III.56
book_page: 247
book_page_end: 248
pdf_page: 270
pdf_page_end: 271
author: null
status: null
status_cn: null
status_en: null
level: 2
value: 3.2
color: '#fb7185'
keywords:
- 度量空间
- Metric Spaces
- III.56
- 分析
- Analysis
- symmetric
- triangle inequality
- metric
- space
- Euclidean distance
- Euclidean space
- Hamming distance
- geodesic
source_synopsis_en: Metric Spaces is presented as a central concept associated with Analysis. The knowledge card records its
  mathematical role, motivating questions, representative structure, and links to neighboring topics.
outline: []
parent: null
parent_article: null
content_status: deep-source-theory-card
translation_quality: curated
source_kind: null
source_sha256: 4d1545f498bfdb435fb5b28a2bf3074de7962ce4a564559305ba13f769ae870b
source_character_count: null
content_path: en/analysis/concept-metric-spaces.md
relations:
- target: branch-analysis
  type: belongs_to
  label: belongs to
  note: Metric Spaces belongs to Analysis.
  directed: true
  weight: 0.55
  hidden: true
  layer: curated
- target: concept-compactness
  type: supports
  label: provides a foundation for
  note: Metric Spaces provides a foundation for Compactness and Compactification.
  directed: true
  weight: 1.0
  hidden: false
  layer: curated
- target: section-article-i-3-some-fundamental-mathematical-definitions-6-6-hyperbolic-geometry-ff99eb2
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Metric Spaces to Hyperbolic Geometry (I.3 §6.6); 1 occurrence(s) are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 271
  count: 1
  evidence_en:
  - In particular, the discovery of the hyperbolic metric [I.3 §§6.6, 6.10] in the early nineteenth century demonstrated that
    the parallel postulate
- target: section-article-i-3-some-fundamental-mathematical-definitions-6-10-riemannian-metrics-47fe301
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Metric Spaces to Riemannian Metrics (I.3 §6.10); 1 occurrence(s) are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 271
  count: 1
  evidence_en:
  - for thousands of years. See riemannian metrics [I.3 §6.10]. III.57
math_content_version: 0.5.0
source_catalog_id: concept-metric-spaces
definition_count: 6
theory_statement_count: 6
formula_count: 10
concept_marker_count: 8
expanded_reference_count: 2
formula_confidence:
  high: 10
---

# Metric Spaces

> 中文：**度量空间**

## Overview

Metric Spaces is presented as a central concept associated with Analysis. The knowledge card records its mathematical role, motivating questions, representative structure, and links to neighboring topics.

## Knowledge-map coordinates

- Type: **Mathematical concept**
- Branch: **Analysis**
- Source location: **III.56**
- Printed page: **247**
- PDF page: **270**

## Guiding questions

- Does a limit exist?
- Can error be controlled?
- What does the spectrum of a function or operator reveal?

## Direct connections

- **belongs to** → **Analysis**: Metric Spaces belongs to Analysis.
- **provides a foundation for** → **Compactness and Compactification**: Metric Spaces provides a foundation for Compactness and Compactification.
- **book cross-reference** → **Hyperbolic Geometry**: The source explicitly points from Metric Spaces to Hyperbolic Geometry (1 aggregated occurrence).
- **book cross-reference** → **Riemannian Metrics**: The source explicitly points from Metric Spaces to Riemannian Metrics (1 aggregated occurrence).

## Provenance and scope

This is an original structural synopsis based on the source hierarchy, page coordinates, and explicit cross-references. It is not a reproduction or paragraph-by-paragraph translation of the book.

<!-- MATH-CONTENT:START -->

# Metric Spaces: complete mathematical theory card

> 中文: **度量空间**

## Source and coverage

- **Source location:** III.56
- **Branch:** analysis
- **Definition statements:** 6
- **Theory statements:** 6
- **Formulae:** 10
- **Concept markers:** 8
- **Explicit references:** 2

## Rigorous definitions and definitional statements

### D1. Definition 1

- **Chinese term:** Definition 1
- **Evidence:** PDF p.270-271; confidence `medium`

There are many contexts in mathematics, especially in analysis, where one would like to say that two mathematical objects are close, and understand precisely what that means.

### D2. Definition 2

- **Chinese term:** Definition 2
- **Evidence:** PDF p.270-271; confidence `medium`

(P1) d(x, y) ⩾ 0 with equality if and only if x = y.

### D3. triangle inequality

- **Chinese term:** triangle inequality
- **Evidence:** PDF p.270-271; confidence `high`

The third is called the triangle inequality : if you imagine x, y, and z as the vertices of a triangle, it says that the length of any side never exceeds the sum of the lengths of the other two sides.

### D4. metric

- **Chinese term:** metric
- **Evidence:** PDF p.270-271; confidence `high`

A function d defined on pairs of points (x, y) from a set X is called a metric if it has properties (P1)-(P3) above.

### D5. Euclidean distance

- **Chinese term:** Euclidean distance
- **Evidence:** PDF p.270-271; confidence `high`

This metric is called the Euclidean distance and the resulting metric space is called Euclidean space.

### D6. Hamming distance

- **Chinese term:** Hamming distance
- **Evidence:** PDF p.270-271; confidence `high`

The Hamming distance between two such strings is defined to be the number of places where the strings are different.


## Formulae and mathematical expressions

Formulae are transcribed from the PDF math fonts, script positions, and layout into Markdown LaTeX. Each item retains its Unicode source transcription, page, and confidence; `low` and `medium` items should be checked against the source page. Formula candidates that are incomplete or contain mixed prose are retained as plain-text source fragments instead of being sent to the math renderer.

### F1. mathematical-expression · PDF p.271 · `high`

$$
(x_{1}, x_{2})
$$

- **Source transcription:** `(x1, x2)`
- **Context:** points (x1, x2) and (y1, y2) in a plane, then the task
- **Transcription note:** clean mathematical typography

### F2. mathematical-expression · PDF p.271 · `high`

$$
(y_{1}, y_{2})
$$

- **Source transcription:** `(y1, y2)`
- **Context:** points (x1, x2) and (y1, y2) in a plane, then the task
- **Transcription note:** clean mathematical typography

### F3. mathematical-expression · PDF p.271 · `high`

$$
(y_{1} -x_{1})^{2} + (y_{2} -x_{2})^{2},
$$

- **Source transcription:** `(y1 -x1)2+ (y2 -x2)2,`
- **Context:** is straightforward: the distance between them is by the Pythagorean theorem, and it makes sense to say that the points are close if this distance is small.
- **Transcription note:** clean mathematical typography

### F4. definition · PDF p.271 · `high`

$$
(x_{1},..., x_{n}) \text{and} (y_{1},..., y_{n})
$$

- **Source transcription:** `(x1,..., xn) and (y1,..., yn)`
- **Context:** that the points are close if this distance is small. Now suppose that we have two points in n-dimenple matter to generalize the formula just given when n = 2 and define the distance between them to be
- **Transcription note:** clean mathematical typography

### F5. definition · PDF p.271 · `high`

$$
(y_{1} -x_{1})^{2} + (y_{2} -x_{2})^{2} + \cdot \cdot \cdot + (y_{n} -x_{n})^{2}.
$$

- **Source transcription:** `(y1 -x1)2+ (y2 -x2)2+ · · · + (yn -xn)2.`
- **Context:** n = 2 and define the distance between them to be Of course, the fact that the formula can be easily generalized is not in itself a guarantee that the resulting
- **Transcription note:** clean mathematical typography

### F6. equation-or-identity · PDF p.271 · `high`

$$
x = y.
$$

- **Source transcription:** `x = y.`
- **Context:** (P1) d(x, y) ⩾0 with equality if and only if x = y.
- **Transcription note:** clean mathematical typography

### F7. inequality · PDF p.271 · `high`

$$
d(x, y) \ge
$$

- **Source transcription:** `d(x, y) ⩾`
- **Context:** (P1) d(x, y) ⩾0 with equality if and only if x = y.
- **Transcription note:** clean mathematical typography

### F8. inequality · PDF p.271 · `high`

$$
(P3) d(x, y)+d(y, z) \ge d(x, z) x \text{and} y.
$$

- **Source transcription:** `(P3) d(x, y)+d(y, z) ⩾d(x, z) x and y.`
- **Context:** of distance to have. (P1) d(x, y) ⩾0 with equality if and only if x = y. y, and z. The first of these properties says that the distance
- **Transcription note:** clean mathematical typography

### F9. equation-or-identity · PDF p.271 · `high`

$$
d(x, y) = d(y, x)
$$

- **Source transcription:** `d(x, y) = d(y, x)`
- **Context:** of distance to have. (P1) d(x, y) ⩾0 with equality if and only if x = y. y, and z. The first of these properties says that the distance
- **Transcription note:** clean mathematical typography

### F10. mathematical-expression · PDF p.271 · `high`

$$
(x_{1},..., x_{n})
$$

- **Source transcription:** `(x1,..., xn)`
- **Context:** of all sequences (x1,..., xn) of n real numbers. It
- **Transcription note:** clean mathematical typography


## Theorems, propositions, and theory statements

### T1. Theorem · PDF p.270-271 · `high`

If the two objects are the points (x 1, x 2) and (y 1, y 2) in a plane, then the task is straightforward: the distance between them is (y 1 - x 1) 2 + (y 2 - x 2) 2, by the Pythagorean theorem, and it makes sense to say that the points are close if this distance is small.

### T2. Formula / identity · PDF p.270-271 · `medium`

It is a simple matter to generalize the formula just given when n = 2 and define the distance between them to be (y 1 - x 1) 2 + (y 2 - x 2) 2 + · · · + (y n - x n) 2.

### T3. Formula / identity · PDF p.270-271 · `medium`

Of course, the fact that the formula can be easily generalized is not in itself a guarantee that the resulting notion is a sensible definition of distance.

### T4. Theorem · PDF p.270-271 · `high`

This abstraction of the usual notion of distance is very useful, and there are many important examples of metrics that are not necessarily derived from the Pythagorean theorem.

### T5. Theorem · PDF p.270-271 · `high`

Mathematical Concepts can be shown that the formula derived above from the Pythagorean theorem gives a notion of distance that does indeed satisfy properties (P1)-(P3).

### T6. Theory statement · PDF p.270-271 · `medium`

Many useful metrics come from this general idea of a shortest route, which guarantees that property (P3) will hold.


## Mathematical concept inventory

- **symmetric — symmetric** · PDF p.271
- **triangle inequality — triangle inequality** · PDF p.271
- **metric — metric** · PDF p.271
- **space — 空间** · PDF p.271
- **Euclidean distance — Euclidean distance** · PDF p.271
- **Euclidean space — Euclidean 空间** · PDF p.271
- **Hamming distance — Hamming distance** · PDF p.271
- **geodesic — geodesic** · PDF p.271

## Expanded source cross-references

### R1. Riemannian Metrics (I.3 §6.10)

- **Chinese title:** Riemannian Metrics
- **Graph node:** `section-article-i-3-some-fundamental-mathematical-definitions-6-10-riemannian-metrics-47fe301`
- **Occurrences:** 1
- **Evidence PDF pages:** 271
> for thousands of years. See riemannian metrics [I.3 §6.10]. III.57

### R2. Hyperbolic Geometry (I.3 §6.6)

- **Chinese title:** 双曲几何
- **Graph node:** `section-article-i-3-some-fundamental-mathematical-definitions-6-6-hyperbolic-geometry-ff99eb2`
- **Occurrences:** 1
- **Evidence PDF pages:** 271
> In particular, the discovery of the hyperbolic metric [I.3 §§6.6, 6.10] in the early nineteenth century demonstrated that the parallel postulate


## Verification boundary

Definition sentences, theory statements, and concept markers come from the PDF text layer; formulae are transcribed from math-font and geometric information. Every item retains a PDF page and confidence flag. Complex matrices, fractions, radicals, scripts, and multiline expressions should still be checked against the source PDF.

<!-- MATH-CONTENT:END -->
