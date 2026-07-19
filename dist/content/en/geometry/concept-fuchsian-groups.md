---
id: concept-fuchsian-groups
lang: en
name: Fuchsian Groups
name_other: 富克斯群
name_cn: 富克斯群
name_en: Fuchsian Groups
kind: concept
kind_label: Mathematical concept
branch: geometry
branch_name: Geometry
summary: Fuchsian Groups is presented as a central concept associated with Geometry. The knowledge card records its mathematical
  role, motivating questions, representative structure, and links to neighboring topics.
summary_cn: 作用在双曲平面上的离散等距群，用来构造黎曼曲面和研究自守形式。
summary_en: Fuchsian Groups is presented as a central concept associated with Geometry. The knowledge card records its mathematical
  role, motivating questions, representative structure, and links to neighboring topics.
intuition: ''
objects:
- Jeremy Gray
- torus
- tiled
- tessellated
- locally Euclidean
- Fuchsian groups
- Möbius transformations
- conformal
- structures
- uniformization theorem
- disk model
- locally hyperbolic
- Kleinian groups
- discontinuously
- Fuchsian group
key_ideas: []
questions:
- How do local and global geometry interact?
- How does curvature control shape?
- How can geometric objects be classified?
section: III.28
book_page: 208
book_page_end: 210
pdf_page: 231
pdf_page_end: 233
author: Jeremy Gray
status: null
status_cn: null
status_en: null
level: 2
value: 3.2
color: '#38bdf8'
keywords:
- 富克斯群
- Fuchsian Groups
- III.28
- 几何
- Geometry
- Jeremy Gray
- torus
- tiled
- tessellated
- locally Euclidean
- Fuchsian groups
- Möbius transformations
- conformal
- structures
- uniformization theorem
- disk model
- locally hyperbolic
- Kleinian groups
- discontinuously
- Fuchsian group
source_synopsis_en: Fuchsian Groups is presented as a central concept associated with Geometry. The knowledge card records
  its mathematical role, motivating questions, representative structure, and links to neighboring topics.
outline: []
parent: null
parent_article: null
content_status: deep-source-theory-card
translation_quality: curated
source_kind: null
source_sha256: 0556b25b6fef97cf146414c61e9d90788298d32737bec079202cbb1ea12fb454
source_character_count: null
content_path: en/geometry/concept-fuchsian-groups.md
relations:
- target: branch-geometry
  type: belongs_to
  label: belongs to
  note: Fuchsian Groups belongs to Geometry.
  directed: true
  weight: 0.55
  hidden: true
  layer: curated
- target: concept-riemann-surfaces
  type: uniformizes
  label: uniformizes or constructs
  note: Fuchsian Groups uniformizes or constructs Riemann Surfaces.
  directed: true
  weight: 1.0
  hidden: false
  layer: curated
- target: section-article-i-3-some-fundamental-mathematical-definitions-6-6-hyperbolic-geometry-ff99eb2
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Fuchsian Groups to Hyperbolic Geometry (I.3 §6.6); 1 occurrence(s) are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 231
  count: 1
  evidence_en:
  - The way forward here is to use hyperbolic geometry [I.3 §6.6] instead of Euclidean geometry. But we can also work with
    our bare hands. Take the unit disk
- target: concept-riemann-surfaces
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Fuchsian Groups to Riemann Surfaces (III.79); 1 occurrence(s) are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 232
  count: 1
  evidence_en:
  - responding places in different copies of the polygon, then the resulting space is a riemann surface [III.79] of genus
    2.
- target: section-article-i-3-some-fundamental-mathematical-definitions-6-10-riemannian-metrics-47fe301
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Fuchsian Groups to Riemannian Metrics (I.3 §6.10); 1 occurrence(s) are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 232
  count: 1
  evidence_en:
  - bolic geometry. The disk model is defined by means of a riemannian metric [I.3 §6.10] on D , the differential of which
    is given by
math_content_version: 0.5.0
source_catalog_id: concept-fuchsian-groups
definition_count: 7
theory_statement_count: 3
formula_count: 14
concept_marker_count: 16
expanded_reference_count: 3
formula_confidence:
  high: 9
  medium: 2
  low: 3
---

# Fuchsian Groups

> 中文：**富克斯群**

## Overview

Fuchsian Groups is presented as a central concept associated with Geometry. The knowledge card records its mathematical role, motivating questions, representative structure, and links to neighboring topics.

## Knowledge-map coordinates

- Type: **Mathematical concept**
- Branch: **Geometry**
- Source location: **III.28**
- Printed page: **208**
- PDF page: **231**
- Author: **Jeremy Gray**

## Guiding questions

- How do local and global geometry interact?
- How does curvature control shape?
- How can geometric objects be classified?

## Direct connections

- **belongs to** → **Geometry**: Fuchsian Groups belongs to Geometry.
- **uniformizes or constructs** → **Riemann Surfaces**: Fuchsian Groups uniformizes or constructs Riemann Surfaces.
- **book cross-reference** → **Hyperbolic Geometry**: The source explicitly points from Fuchsian Groups to Hyperbolic Geometry (1 aggregated occurrence).
- **book cross-reference** → **Riemann Surfaces**: The source explicitly points from Fuchsian Groups to Riemann Surfaces (1 aggregated occurrence).
- **book cross-reference** → **Riemannian Metrics**: The source explicitly points from Fuchsian Groups to Riemannian Metrics (1 aggregated occurrence).

## Provenance and scope

This is an original structural synopsis based on the source hierarchy, page coordinates, and explicit cross-references. It is not a reproduction or paragraph-by-paragraph translation of the book.

<!-- MATH-CONTENT:START -->

# Fuchsian Groups: complete mathematical theory card

> 中文: **富克斯群**

## Source and coverage

- **Source location:** III.28
- **Branch:** geometry
- **Definition statements:** 7
- **Theory statements:** 3
- **Formulae:** 14
- **Concept markers:** 16
- **Explicit references:** 3

## Rigorous definitions and definitional statements

### D1. Definition 1

- **Chinese term:** Definition 1
- **Evidence:** PDF p.231-233; confidence `medium`

We start with the usual (x, y) coordinate plane and the square in it with vertices at (0, 0), (1, 0), (1, 1), and (0, 1), which consists of the points whose coordinates satisfy 0 ⩽ x ⩽ 1, 0 ⩽ y ⩽ 1.

### D2. Definition 2

- **Chinese term:** Definition 2
- **Evidence:** PDF p.231-233; confidence `medium`

If we shift it m units horizontally and n units vertically, where m and n are integers, we get the square that consists of the points whose coordinates satisfy m ⩽ x ⩽ m + 1, n ⩽ y ⩽ n + 1.

### D3. tessellated

- **Chinese term:** tessellated
- **Evidence:** PDF p.231-233; confidence `medium`

The plane is said to be tiled or tessellated (from the Latin word for a marble chip in a mosaic), and it is easy to see that you can color the squares alternately black and white and get an infinite checkerboard pattern.

### D4. Definition 4

- **Chinese term:** Definition 4
- **Evidence:** PDF p.231-233; confidence `medium`

We say that the points (x, y) and (x ′, y ′) correspond to the same point in a certain new figure if x - x ′ and y - y ′ are both integers.

### D5. locally Euclidean

- **Chinese term:** locally Euclidean
- **Evidence:** PDF p.231-233; confidence `medium`

In mathematical language we say that the geometry on the torus is induced from the geometry on the plane, and therefore that it is locally Euclidean.

### D6. Möbius transformations

- **Chinese term:** Möbius 变换
- **Evidence:** PDF p.231-233; confidence `medium`

Take the group of what are called Möbius transformations, which 4, 1)? are maps of the form z ↦ (az + b)/(cz + d).

### D7. disk model

- **Chinese term:** disk 模型
- **Evidence:** PDF p.231-233; confidence `high`

The disk model is defined by means of a riemannian metric [I.3 §6.10] on D, the differential of which is given by | d z | ∫ 1 -| z | 2. d s = The elements of G move figures around in D in a way that preserves hyperbolic distances.


## Formulae and mathematical expressions

Formulae are transcribed from the PDF math fonts, script positions, and layout into Markdown LaTeX. Each item retains its Unicode source transcription, page, and confidence; `low` and `medium` items should be checked against the source page. Formula candidates that are incomplete or contain mixed prose are retained as plain-text source fragments instead of being sent to the math renderer.

### F1. mathematical-expression · PDF p.231 · `high`

$$
(m, n) + (m^{\\text{prime}}, n^{\\text{prime}})
$$

- **Source transcription:** `(m, n) + (m′, n′)`
- **Context:** the bulk of the work for us. In this case the group is the set of all pairs (m, n) where m and n are integers, The torus and the sphere are but two of an infinite class of surfaces that are closed (they have no bound-
- **Transcription note:** clean mathematical typography

### F2. mathematical-expression · PDF p.231 · `high`

$$
(m + m^{\\text{prime}}, n + n^{\\text{prime}}).
$$

- **Source transcription:** `(m + m′, n + n′).`
- **Context:** the bulk of the work for us. In this case the group is the set of all pairs (m, n) where m and n are integers, The torus and the sphere are but two of an infinite class of surfaces that are closed (they have no bound-
- **Transcription note:** clean mathematical typography

### F3. mathematical-expression · PDF p.231 · `medium`

$$
(0, 0), (1, 0), (1, 1),
$$

- **Source transcription:** `(0, 0), (1, 0), (1, 1),`
- **Context:** and the square in it with vertices at (0, 0), (1, 0), (1, 1),
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F4. mathematical-expression · PDF p.231 · `medium`

$$
(0, 1)
$$

- **Source transcription:** `(0, 1)`
- **Context:** and (0, 1), which consists of the points whose coordin-
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F5. inequality · PDF p.231 · `high`

$$
m \le x \le m + 1,
$$

- **Source transcription:** `m ⩽x ⩽m + 1,`
- **Context:** the points whose coordinates satisfy m ⩽x ⩽m + 1,
- **Transcription note:** clean mathematical typography

### F6. inequality · PDF p.231 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
n \le y \le n+
```

- **Source transcription:** `n ⩽y ⩽n+`
- **Context:** n ⩽y ⩽n+1. As m and n run through all the integers,
- **Transcription note:** expression appears truncated

### F7. mathematical-expression · PDF p.231 · `high`

$$
(x^{\\text{prime}}, y^{\\text{prime}})
$$

- **Source transcription:** `(x′, y′)`
- **Context:** the points (x, y) and (x′, y′) correspond to the same
- **Transcription note:** clean mathematical typography

### F8. mathematical-expression · PDF p.231 · `high`

$$
x -x^{\\text{prime}}
$$

- **Source transcription:** `x -x′`
- **Context:** point in a certain new figure if x -x′and y -y′are
- **Transcription note:** clean mathematical typography

### F9. mathematical-expression · PDF p.231 · `high`

$$
y -y^{\\text{prime}}
$$

- **Source transcription:** `y -y′`
- **Context:** point in a certain new figure if x -x′and y -y′are
- **Transcription note:** clean mathematical typography

### F10. inequality · PDF p.231 · `high`

$$
D = {z : |z| \le 1}
$$

- **Source transcription:** `D = {z : |z| ⩽1}`
- **Context:** in the complex plane, D = {z : |z| ⩽1}. Take the
- **Transcription note:** clean mathematical typography

### F11. mathematical-expression · PDF p.231 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
,_{4} 0) and (\frac{1}{4}, 1)
```

- **Source transcription:** `4, 0) and (14, 1)`
- **Context:** is an integer. So our new space looks a lot like our original square. But what about the points (1 They correspond to the same point in our new space, as do any corresponding pairs of points on the upper and
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F12. transform · PDF p.231 · `high`

$$
z \mapsto (az + b)/(cz + d)
$$

- **Source transcription:** `z ↦(az + b)/(cz + d)`
- **Context:** in the complex plane, D = {z : |z| ⩽1}. Take the group of what are called Möbius transformations, which routine calculation to show that these maps send circles and straight lines to circles and straight lines (they
- **Transcription note:** clean mathematical typography

### F13. mathematical-expression · PDF p.232 · `high`

$$
1| -|dz|z|_{2}.
$$

- **Source transcription:** `1| -|dz|z|2.`
- **Context:** of which is given by with any possible conformal structure. ds = by poincaré [VI.61] in 1881, who discovered them in
- **Transcription note:** clean mathematical typography

### F14. inequality · PDF p.232 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
n > 2),
```

- **Source transcription:** `n > 2),`
- **Context:** tion starting with a regular 4n-sided figure (with n > 2),
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters


## Theorems, propositions, and theory statements

### T1. Theorem · PDF p.231-233 · `high`

The fundamental importance of Fuchsian groups derives from the uniformization theorem, which says that all but the simplest Riemann surfaces arise from some Fuchsian group in the fashion described above.

### T2. Conjecture · PDF p.231-233 · `high`

However, the idea that every Riemann surface might arise from either the sphere, the Euclidean plane, or the hyperbolic plane was something they both came to conjecture.

### T3. Theorem · PDF p.231-233 · `high`

Rigorous proofs of this statement, the uniformization theorem, were to be given only in 1907, by Poincaré and Koebe independently.


## Mathematical concept inventory

- **Jeremy Gray — Jeremy Gray** · PDF p.231
- **torus — torus** · PDF p.231
- **tiled — tiled** · PDF p.231
- **tessellated — tessellated** · PDF p.231
- **locally Euclidean — locally Euclidean** · PDF p.231
- **Fuchsian groups — 富克斯群** · PDF p.231
- **Möbius transformations — Möbius 变换** · PDF p.231
- **conformal — conformal** · PDF p.232
- **structures — 结构** · PDF p.232
- **uniformization theorem — 一致化定理** · PDF p.232
- **disk model — disk 模型** · PDF p.232
- **locally hyper- — locally hyper** · PDF p.232
- **bolic — bolic** · PDF p.232
- **Kleinian groups — Kleinian 群** · PDF p.232
- **discontinuously — discontinuously** · PDF p.233
- **Fuchsian group — Fuchsian 群** · PDF p.233

## Expanded source cross-references

### R1. Riemannian Metrics (I.3 §6.10)

- **Chinese title:** Riemannian Metrics
- **Graph node:** `section-article-i-3-some-fundamental-mathematical-definitions-6-10-riemannian-metrics-47fe301`
- **Occurrences:** 1
- **Evidence PDF pages:** 232
> bolic geometry. The disk model is defined by means of a riemannian metric [I.3 §6.10] on D, the differential of which is given by

### R2. Hyperbolic Geometry (I.3 §6.6)

- **Chinese title:** 双曲几何
- **Graph node:** `section-article-i-3-some-fundamental-mathematical-definitions-6-6-hyperbolic-geometry-ff99eb2`
- **Occurrences:** 1
- **Evidence PDF pages:** 231
> The way forward here is to use hyperbolic geometry [I.3 §6.6] instead of Euclidean geometry. But we can also work with our bare hands. Take the unit disk

### R3. Riemann Surfaces (III.79)

- **Chinese title:** 黎曼曲面
- **Graph node:** `concept-riemann-surfaces`
- **Occurrences:** 1
- **Evidence PDF pages:** 232
> responding places in different copies of the polygon, then the resulting space is a riemann surface [III.79] of genus 2.


## Verification boundary

Definition sentences, theory statements, and concept markers come from the PDF text layer; formulae are transcribed from math-font and geometric information. Every item retains a PDF page and confidence flag. Complex matrices, fractions, radicals, scripts, and multiline expressions should still be checked against the source PDF.

<!-- MATH-CONTENT:END -->
