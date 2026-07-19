---
id: section-article-i-3-some-fundamental-mathematical-definitions-6-10-riemannian-metrics-47fe301
lang: en
name: Riemannian Metrics
name_other: 黎曼度量
name_cn: 黎曼度量
name_en: Riemannian Metrics
kind: section
kind_label: Source section
branch: geometry
branch_name: Geometry
summary: Within “Some Fundamental Mathematical Definitions,” this section develops the topic's definitions, questions, examples,
  and conceptual relationships for “Riemannian Metrics.” It is indexed as part of Geometry and connected to the source hierarchy
  and every explicit cross-reference detected in the book.
summary_cn: 本节围绕“黎曼度量”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“若干基础数学定义”以及几何知识体系中的位置。
summary_en: Within “Some Fundamental Mathematical Definitions,” this section develops the topic's definitions, questions,
  examples, and conceptual relationships for “Riemannian Metrics.” It is indexed as part of Geometry and connected to the
  source hierarchy and every explicit cross-reference detected in the book.
intuition: ''
objects:
- metric
- manifold
- open
- curvature
- unit disk
- geodesic
- define
- Riemannian metric
key_ideas: []
questions:
- How do local and global geometry interact?
- How does curvature control shape?
- How can geometric objects be classified?
section: I.3 §6.10
book_page: 46
book_page_end: 47
pdf_page: 69
pdf_page_end: 70
author: null
status: null
status_cn: null
status_en: null
level: 4
value: 1.9200000000000002
color: '#38bdf8'
keywords:
- 黎曼度量
- Riemannian Metrics
- I.3 §6.10
- 若干基础数学定义
- Some Fundamental Mathematical Definitions
- metric
- manifold
- open
- curvature
- unit disk
- geodesic
- define
- Riemannian metric
source_synopsis_en: ''
outline: []
parent: section-article-i-3-some-fundamental-mathematical-definitions-6-what-is-geometry-66d1c14
parent_article: overview-fundamental-definitions
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: c4716dc8fd3e206dd101ae1717c5b6bdc271e0518eebdb29ba04bdc9984b05ea
source_character_count: 9328
content_path: en/geometry/section-article-i-3-some-fundamental-mathematical-definitions-6-10-riemannian-metrics-47fe301.md
relations:
- target: section-article-i-3-some-fundamental-mathematical-definitions-6-what-is-geometry-66d1c14
  type: belongs_to
  label: belongs to
  note: Riemannian Metrics is a source-section node nested under What Is Geometry?.
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: concept-metric-spaces
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Riemannian Metrics to Metric Spaces (III.56); 1 occurrence(s) are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 69
  count: 1
  evidence_en:
  - tion of distance (the precise definition can be found in [III.56]). A Riemannian metric is a way of determining infinitesimal
    distances. These infinitesimal distances
- target: concept-ricci-flow
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Riemannian Metrics to Ricci Flow (III.78); 1 occurrence(s) are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 70
  count: 1
  evidence_en:
  - tant concept of curvature , which is discussed in ricci flow [III.78]. Another important definition is that of a geodesic
    , which is the analogue for Riemannian geom-
- target: concept-variational-methods
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Riemannian Metrics to Variational Methods (III.94); 1 occurrence(s) are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 70
  count: 1
  evidence_en:
  - is in variational methods [III.94].) However, since we could have just used this formula to begin with, this
math_content_version: 0.5.0
source_catalog_id: section-article-i-3-some-fundamental-mathematical-definitions-6-10-riemannian-metrics-47fe301
definition_count: 6
theory_statement_count: 3
formula_count: 27
concept_marker_count: 8
expanded_reference_count: 3
formula_confidence:
  high: 23
  medium: 2
  low: 2
---

# Riemannian Metrics

> 中文：**黎曼度量**

## Overview

Within “Some Fundamental Mathematical Definitions,” this section develops the topic's definitions, questions, examples, and conceptual relationships for “Riemannian Metrics.” It is indexed as part of Geometry and connected to the source hierarchy and every explicit cross-reference detected in the book.

## Knowledge-map coordinates

- Type: **Source section**
- Branch: **Geometry**
- Source location: **I.3 §6.10**
- Printed page: **46**
- PDF page: **69**
- Parent article: **Some Fundamental Mathematical Definitions** / 若干基础数学定义

## Guiding questions

- How do local and global geometry interact?
- How does curvature control shape?
- How can geometric objects be classified?

## Direct connections

- **belongs to** → **What Is Geometry?**: Riemannian Metrics is a source-section node nested under What Is Geometry?.
- **book cross-reference** → **Metric Spaces**: The source explicitly points from Riemannian Metrics to Metric Spaces (1 aggregated occurrence).
- **book cross-reference** → **Ricci Flow**: The source explicitly points from Riemannian Metrics to Ricci Flow (1 aggregated occurrence).
- **book cross-reference** → **Variational Methods**: The source explicitly points from Riemannian Metrics to Variational Methods (1 aggregated occurrence).

## Provenance and scope

This is an original structural synopsis based on the source hierarchy, page coordinates, and explicit cross-references. It is not a reproduction or paragraph-by-paragraph translation of the book.

<!-- MATH-CONTENT:START -->

# Riemannian Metrics: complete mathematical theory card

> 中文: **Riemannian Metrics**

## Source and coverage

- **Source location:** I.3 §6.10
- **Branch:** geometry
- **Definition statements:** 6
- **Theory statements:** 3
- **Formulae:** 27
- **Concept markers:** 8
- **Explicit references:** 3

## Rigorous definitions and definitional statements

### D1. manifold

- **Chinese term:** 流形
- **Evidence:** PDF p.69-70; confidence `high`

This segment does not lie in the sphere itself, so to use it as a means of defining length does not sit at all well with the idea of a manifold as an intrinsically defined object.

### D2. metric

- **Chinese term:** metric
- **Evidence:** PDF p.69-70; confidence `medium`

A little less roughly, a metric means a sensible notion of distance (the precise definition can be found in [III.56]).

### D3. Riemannian metric

- **Chinese term:** 黎曼 metric
- **Evidence:** PDF p.69-70; confidence `high`

We have just defined a Riemannian metric, which is usually denoted by d x 2 + d y 2.

### D4. define

- **Chinese term:** define
- **Evidence:** PDF p.69-70; confidence `medium`

This is how we define the square of the distance between (x, y) and (x + d x, y + d y).

### D5. Riemannian metric

- **Chinese term:** 黎曼 metric
- **Evidence:** PDF p.69-70; confidence `high`

Equivalently, the length of a path (x(t), y(t)) with respect to this Riemannian metric is defined as x ′ (t) 2 + y ′ (t) 2 1 - x(t) 2 - y(t) 2 d t.

### D6. Riemannian metric

- **Chinese term:** 黎曼 metric
- **Evidence:** PDF p.69-70; confidence `medium`

A Riemannian metric on a manifold is a way of choosing compatible Riemannian metrics on the charts, where “compatible” means that wherever two charts overlap the distances should be the same.


## Formulae and mathematical expressions

Formulae are transcribed from the PDF math fonts, script positions, and layout into Markdown LaTeX. Each item retains its Unicode source transcription, page, and confidence; `low` and `medium` items should be checked against the source page. Formula candidates that are incomplete or contain mixed prose are retained as plain-text source fragments instead of being sent to the math renderer.

### F1. equation-or-identity · PDF p.69 · `high`

$$
x^{2}+y^{2} +z^{2} = 1
$$

- **Source transcription:** `x2+y2+z2= 1`
- **Context:** the set of all points (x, y, z) such that x2+y2+z2= 1
- **Transcription note:** clean mathematical typography

### F2. mathematical-expression · PDF p.69 · `medium`

$$
(1, 0, 0) \text{and} (0, 1, 0)
$$

- **Source transcription:** `(1, 0, 0) and (0, 1, 0)`
- **Context:** √ 2. However, do we really want to measure the length of the line segment PQ? This segment does not lie in the
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F3. mathematical-expression · PDF p.69 · `high`

$$
(x +\delta x, y +\delta y)
$$

- **Source transcription:** `(x +δx, y +δy)`
- **Context:** belongs to a path and (x +δx, y +δy) is another point
- **Transcription note:** clean mathematical typography

### F4. mathematical-expression · PDF p.69 · `high`

$$
\delta x^{2} + \delta y^{2}
$$

- **Source transcription:** `δx2+ δy2`
- **Context:** on the path, very close to (x, y). Then the distance \int between the two points is length of a sufficiently smooth path, one can choose a
- **Transcription note:** clean mathematical typography

### F5. mathematical-expression · PDF p.69 · `high`

$$
x(t + \delta t)
$$

- **Source transcription:** `x(t + δt)`
- **Context:** when t = 1. If δt is very small, then x(t + δt) is
- **Transcription note:** clean mathematical typography

### F6. mathematical-expression · PDF p.69 · `high`

$$
x(t)+x^{\\text{prime}}(t)\delta t \text{and} y(t +\delta t)
$$

- **Source transcription:** `x(t)+x′(t)δt and y(t +δt)`
- **Context:** point (x(t), y(t)) that starts when t = 0 and ends when t = 1. If δt is very small, then x(t + δt) is mately y(t)+y′(t)δt. Therefore, the distance between (x(t), y(t)) and (x(t + δt), y(t + δt)) is approxi-
- **Transcription note:** clean mathematical typography

### F7. mathematical-expression · PDF p.69 · `high`

$$
y(t)+y^{\\text{prime}}(t)\delta t
$$

- **Source transcription:** `y(t)+y′(t)δt`
- **Context:** mately y(t)+y′(t)δt. Therefore, the distance between
- **Transcription note:** clean mathematical typography

### F8. mathematical-expression · PDF p.69 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
(x(t), y(t))x and_{′}(t)_{2} (x(t+ y_{′} +(t) \delta t), y(t_{2} + \delta t)) is approxi-
```

- **Source transcription:** `(x(t), y(t))x and′(t)2 (x(t+ y′ +(t) δt), y(t2 + δt)) is approxi-`
- **Context:** approximately x(t)+x′(t)δt and y(t +δt) is approximately y(t)+y′(t)δt. Therefore, the distance between mately δt rem. Therefore, letting δt go to zero and integrating
- **Transcription note:** expression appears truncated

### F9. mathematical-expression · PDF p.69 · `high`

$$
x^{\\text{prime}}(t)^{2} + y^{\\text{prime}}(t)^{2}dt
$$

- **Source transcription:** `x′(t)2+ y′(t)2dt`
- **Context:** the formula
- **Transcription note:** clean mathematical typography

### F10. mathematical-expression · PDF p.70 · `high`

$$
x^{\\text{prime}}(t) \text{and} y^{\\text{prime}}(t) as dx/dt \text{and} dy/dt
$$

- **Source transcription:** `x′(t) and y′(t) as dx/dt and dy/dt`
- **Context:** to specify the squared distance between the points for the length of the path. Notice that if we write (x1,..., xn) and (x1 + dx1,..., xn + dxn). The num- \int
- **Transcription note:** clean mathematical typography

### F11. mathematical-expression · PDF p.70 · `high`

$$
(x_{1},..., x_{n}) \text{and} (x_{1} + dx_{1},..., x_{n} + dx_{n})
$$

- **Source transcription:** `(x1,..., xn) and (x1 + dx1,..., xn + dxn)`
- **Context:** for the length of the path. Notice that if we write x′(t) and y′(t) as dx/dt and dy/dt, then we can \int
- **Transcription note:** clean mathematical typography

### F12. matrix · PDF p.70 · `high`

$$
x^{2} + dy^{2}
$$

- **Source transcription:** `x2+ dy2`
- **Context:** \int x′(t)2+ y′(t)2dt as bers Fij(x1,..., xn) form an n×n matrix that depends rewrite
- **Transcription note:** clean mathematical typography

### F13. mathematical-expression · PDF p.70 · `medium`

$$
n\times n
$$

- **Source transcription:** `n×n`
- **Context:** x′(t)2+ y′(t)2dt as dx2+ dy2, which is rewrite \int
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F14. mathematical-expression · PDF p.70 · `high`

$$
F_{ij} (x_{1},..., x_{n})
$$

- **Source transcription:** `Fij(x1,..., xn)`
- **Context:** x′(t)2+ y′(t)2dt as dx2+ dy2, which is rewrite \int
- **Transcription note:** clean mathematical typography

### F15. matrix · PDF p.70 · `high`

$$
(x_{1},..., x_{n})
$$

- **Source transcription:** `(x1,..., xn)`
- **Context:** on the point (x1,..., xn). This matrix is required to be
- **Transcription note:** clean mathematical typography

### F16. mathematical-expression · PDF p.70 · `high`

$$
F_{ji} (x_{1},..., x_{n})
$$

- **Source transcription:** `Fji(x1,..., xn)`
- **Context:** should always equal Fji(x1,..., xn), and the expression
- **Transcription note:** clean mathematical typography

### F17. definition · PDF p.70 · `high`

$$
(x_{1},..., x_{n}).
$$

- **Source transcription:** `(x1,..., xn).`
- **Context:** positive. It should also depend smoothly on the point between the point (x, y) and the infinitesimally close point (x + dx, y + dy). Finally, now that we know how to define many differ-
- **Transcription note:** clean mathematical typography

### F18. definition · PDF p.70 · `high`

$$
(x + dx, y + dy).
$$

- **Source transcription:** `(x + dx, y + dy).`
- **Context:** between the point (x, y) and the infinitesimally close (x1,..., xn). Finally, now that we know how to define many differ- If we want to, we can now prove that the shortest path
- **Transcription note:** clean mathematical typography

### F19. mathematical-expression · PDF p.70 · `high`

$$
(x_{0}, y_{0})
$$

- **Source transcription:** `(x0, y0)`
- **Context:** between two points (x0, y0) and (x1, y1) is a straight
- **Transcription note:** clean mathematical typography

### F20. mathematical-expression · PDF p.70 · `high`

$$
(x_{1}, y_{1})
$$

- **Source transcription:** `(x1, y1)`
- **Context:** between two points (x0, y0) and (x1, y1) is a straight
- **Transcription note:** clean mathematical typography

### F21. mathematical-expression · PDF p.70 · `high`

$$
(x_{1} -x_{0})^{2} + (y_{1} -y_{0})^{2}
$$

- **Source transcription:** `(x1 -x0)2+ (y1 -y0)2`
- **Context:** (x1 -x0)2+ (y1 -y0)2. (A proof can be found
- **Transcription note:** clean mathematical typography

### F22. mathematical-expression · PDF p.70 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
y^{2})/(1-x^{2}-y^{2})
```

- **Source transcription:** `y2)/(1-x2-y2)`
- **Context:** given by the expression (dx2+dy2)/(1-x2-y2). This
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F23. mathematical-expression · PDF p.70 · `high`

$$
1x -^{\\text{prime}}(t)x(t)^{2}+_{2} y-^{\\text{prime}}y(t)(t)_{2}^{2} dt.
$$

- **Source transcription:** `1x -′(t)x(t)2+2 y-′y(t)(t)22 dt.`
- **Context:** the great circles. on any given manifold there is a multitude of possible Riemannian metrics. A major theme in Riemannian
- **Transcription note:** clean mathematical typography

### F24. definition · PDF p.70 · `high`

$$
E(x, y) dx^{2} + 2F(x, y) dx dy + G(x, y) dy^{2}
$$

- **Source transcription:** `E(x, y) dx2+ 2F(x, y) dx dy + G(x, y) dy2`
- **Context:** the plane is an expression of the form For example, on the sphere, if we take the obvious definition of the length of a path, then the resulting metric is particularly symmetric, and this is a highly desirable
- **Transcription note:** clean mathematical typography

### F25. mathematical-expression · PDF p.70 · `high`

$$
E(x, y) \text{and} G(x, y) to be 1/(1 -x^{2} -y^{2}) \text{and} F(x, y)
$$

- **Source transcription:** `E(x, y) and G(x, y) to be 1/(1 -x2-y2) and F(x, y)`
- **Context:** hence lengths of paths. (In the disk model we took the curvature of the sphere is the same everywhere. More generally, one searches for extra conditions to to be 0.) It is important for these distances to be
- **Transcription note:** clean mathematical typography

### F26. mathematical-expression · PDF p.70 · `high`

$$
E(x, y)G(x, y) -F(x, y)^{2}
$$

- **Source transcription:** `E(x, y)G(x, y) -F(x, y)2`
- **Context:** positive, which will turn out to be the case provided tions should be strong enough that there is just one Riemannian metric that satisfies them, or at least that also needs the functions E, F, and G to satisfy certain
- **Transcription note:** clean mathematical typography

### F27. equation-or-identity · PDF p.70 · `high`

$$
F_{i,j = 1 ij} (x_{1},..., x_{n}) dx_{i} dx_{j}.
$$

- **Source transcription:** `i,j=1Fij(x1,..., xn) dxi dxj.`
- **Context:** \sum The previous article introduced many concepts that The General Goals of Mathematical Research
- **Transcription note:** clean mathematical typography


## Theorems, propositions, and theory statements

### T1. Theorem · PDF p.69-70 · `high`

One can therefore use the Pythagorean theorem to calculate the distance between them.

### T2. Formula / identity · PDF p.69-70 · `medium`

Therefore, letting δt go to zero and integrating all the infinitesimal distances along the path, we obtain the formula x ′ (t) 2 + y ′ (t) 2 d t I.4.

### T3. Formula / identity · PDF p.69-70 · `medium`

(A proof can be found is in variational methods [III.94].) However, since we could have just used this formula to begin with, this example does not really illustrate what is distinctive about Riemannian metrics.


## Mathematical concept inventory

- **metric — metric** · PDF p.69
- **manifold — 流形** · PDF p.70
- **open — open** · PDF p.70
- **curvature — 曲率** · PDF p.70
- **unit disk — unit disk** · PDF p.70
- **geodesic — geodesic** · PDF p.70
- **define — define** · PDF p.70
- **Riemannian metric — 黎曼 metric** · PDF p.70

## Expanded source cross-references

### R1. Metric Spaces (III.56)

- **Chinese title:** 度量空间
- **Graph node:** `concept-metric-spaces`
- **Occurrences:** 1
- **Evidence PDF pages:** 69
> tion of distance (the precise definition can be found in [III.56]). A Riemannian metric is a way of determining infinitesimal distances. These infinitesimal distances

### R2. Ricci Flow (III.78)

- **Chinese title:** 里奇流
- **Graph node:** `concept-ricci-flow`
- **Occurrences:** 1
- **Evidence PDF pages:** 70
> tant concept of curvature, which is discussed in ricci flow [III.78]. Another important definition is that of a geodesic, which is the analogue for Riemannian geom-

### R3. Variational Methods (III.94)

- **Chinese title:** 变分方法
- **Graph node:** `concept-variational-methods`
- **Occurrences:** 1
- **Evidence PDF pages:** 70
> is in variational methods [III.94].) However, since we could have just used this formula to begin with, this


## Verification boundary

Definition sentences, theory statements, and concept markers come from the PDF text layer; formulae are transcribed from math-font and geometric information. Every item retains a PDF page and confidence flag. Complex matrices, fractions, radicals, scripts, and multiline expressions should still be checked against the source PDF.

<!-- MATH-CONTENT:END -->
