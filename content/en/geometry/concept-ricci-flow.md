---
id: concept-ricci-flow
lang: en
name: Ricci Flow
name_other: 里奇流
name_cn: 里奇流
name_en: Ricci Flow
kind: concept
kind_label: Mathematical concept
branch: geometry
branch_name: Geometry
summary: Ricci Flow is presented as a central concept associated with Geometry. The knowledge card records its mathematical
  role, motivating questions, representative structure, and links to neighboring topics.
summary_cn: 按里奇曲率演化度量的几何偏微分方程，可逐步平滑并分析流形。
summary_en: Ricci Flow is presented as a central concept associated with Geometry. The knowledge card records its mathematical
  role, motivating questions, representative structure, and links to neighboring topics.
intuition: ''
objects:
- Terence Tao
- intrinsic
- coordinate-independent
- Riemannian surface
- Riemannian metric
- the
- geometry of a Riemannian surface has to be very close
- to the geometry of the Euclidean plane at small length
- scales
- disk
- of radius
- centered at
- scalar curvature
- positive scalar curvature
- negative scalar curvature
- vanishing
- Gauss curvature
- Ricci curvature
- Ricci flow
- stretching
- contracting
- hyperbolic space
- conformal
- geometrization conjecture
- singularities
- simply connected
- neck
- pinch
key_ideas: []
questions:
- How do local and global geometry interact?
- How does curvature control shape?
- How can geometric objects be classified?
section: III.78
book_page: 279
book_page_end: 282
pdf_page: 302
pdf_page_end: 305
author: Terence Tao
status: null
status_cn: null
status_en: null
level: 2
value: 3.2
color: '#38bdf8'
keywords:
- 里奇流
- Ricci Flow
- III.78
- 几何
- Geometry
- Terence Tao
- intrinsic
- coordinate-independent
- Riemannian surface
- Riemannian metric
- the
- geometry of a Riemannian surface has to be very close
- to the geometry of the Euclidean plane at small length
- scales
- disk
- of radius
- centered at
- scalar curvature
- positive scalar curvature
- negative scalar curvature
- vanishing
- Gauss curvature
- Ricci curvature
- Ricci flow
- stretching
- contracting
- hyperbolic space
- conformal
- geometrization conjecture
- singularities
- simply connected
- neck
- pinch
source_synopsis_en: Ricci Flow is presented as a central concept associated with Geometry. The knowledge card records its
  mathematical role, motivating questions, representative structure, and links to neighboring topics.
outline: []
parent: null
parent_article: null
content_status: deep-source-theory-card
translation_quality: curated
source_kind: null
source_sha256: 0eeffed313191c1fc2cc9b3a04bd5f44d2ee1a0e9192aeb83cfc09136e888124
source_character_count: null
content_path: en/geometry/concept-ricci-flow.md
relations:
- target: branch-geometry
  type: belongs_to
  label: belongs to
  note: Ricci Flow belongs to Geometry.
  directed: true
  weight: 0.55
  hidden: true
  layer: curated
- target: result-poincare
  type: used_in_proof
  label: is used in the proof of
  note: Ricci Flow is used in the proof of Poincaré Conjecture.
  directed: true
  weight: 1.0
  hidden: false
  layer: curated
- target: section-field-differential-topology-2-3-dimension-2-ecb69d5
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Ricci Flow to Dimension 2 (IV.7 §2.3); 1 occurrence(s) are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 304
  count: 1
  evidence_en:
  - that it is possible to perform “surgeries” (see differential topology [IV.7 §§2.3, 2.4]) on the singularities that develop
    this way, so that the manifold becomes
- target: result-poincare
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Ricci Flow to The Poincaré Conjecture (V.25); 1 occurrence(s) are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 304
  count: 1
  evidence_en:
  - 'theorem proved by Perelman, is the poincaré conjecture [V.25]: any compact three-dimensional manifold that is simply
    connected (meaning that any closed'
- target: section-article-i-3-some-fundamental-mathematical-definitions-6-10-riemannian-metrics-47fe301
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Ricci Flow to Riemannian Metrics (I.3 §6.10); 1 occurrence(s) are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 302
  count: 1
  evidence_en:
  - Ricci flow is a technique that allows one to take an arbitrary riemannian manifold [I.3 §6.10] and smooth out the geometry
    of that manifold to make it look more
- target: result-uniformization
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Ricci Flow to The Uniformization Theorem (V.34); 1 occurrence(s) are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 304
  count: 1
  evidence_en:
  - curvature metric can always be found is known as the uniformization theorem [V.34] and is of fundamental importance in
    the theory of surfaces. In higher
math_content_version: 0.5.0
source_catalog_id: concept-ricci-flow
definition_count: 9
theory_statement_count: 6
formula_count: 12
concept_marker_count: 29
expanded_reference_count: 4
formula_confidence:
  medium: 4
  high: 8
---

# Ricci Flow

> 中文：**里奇流**

## Overview

Ricci Flow is presented as a central concept associated with Geometry. The knowledge card records its mathematical role, motivating questions, representative structure, and links to neighboring topics.

## Knowledge-map coordinates

- Type: **Mathematical concept**
- Branch: **Geometry**
- Source location: **III.78**
- Printed page: **279**
- PDF page: **302**
- Author: **Terence Tao**

## Guiding questions

- How do local and global geometry interact?
- How does curvature control shape?
- How can geometric objects be classified?

## Direct connections

- **belongs to** → **Geometry**: Ricci Flow belongs to Geometry.
- **is used in the proof of** → **Poincaré Conjecture**: Ricci Flow is used in the proof of Poincaré Conjecture.
- **book cross-reference** → **Dimension 2**: The source explicitly points from Ricci Flow to Dimension 2 (1 aggregated occurrence).
- **book cross-reference** → **Poincaré Conjecture**: The source explicitly points from Ricci Flow to Poincaré Conjecture (1 aggregated occurrence).
- **book cross-reference** → **Riemannian Metrics**: The source explicitly points from Ricci Flow to Riemannian Metrics (1 aggregated occurrence).
- **book cross-reference** → **Uniformization Theorem**: The source explicitly points from Ricci Flow to Uniformization Theorem (1 aggregated occurrence).

## Provenance and scope

This is an original structural synopsis based on the source hierarchy, page coordinates, and explicit cross-references. It is not a reproduction or paragraph-by-paragraph translation of the book.

<!-- MATH-CONTENT:START -->

# Ricci Flow: complete mathematical theory card

> 中文: **里奇流**

## Source and coverage

- **Source location:** III.78
- **Branch:** geometry
- **Definition statements:** 9
- **Theory statements:** 6
- **Formulae:** 12
- **Concept markers:** 29
- **Explicit references:** 4

## Rigorous definitions and definitional statements

### D1. coordinate-independent

- **Chinese term:** coordinate-independent
- **Evidence:** PDF p.302-305; confidence `medium`

If a fact regarding a surface does not depend on which atlas one uses, we say that it is intrinsic or coordinate-independent.

### D2. the

- **Chinese term:** the
- **Evidence:** PDF p.302-305; confidence `medium`

To give an example of what the above statement means, take any point x in the surface M, and pick any positive radius r.

### D3. positive scalar curvature

- **Chinese term:** positive scalar 曲率
- **Evidence:** PDF p.302-305; confidence `medium`

In some cases, such as on the sphere, the area | B(x, r) | of a small disk B(x, r) is actually a little bit smaller than πr 2; when this is the case, we say that the surface has positive scalar curvature at x.

### D4. negative scalar curvature

- **Chinese term:** negative scalar 曲率
- **Evidence:** PDF p.302-305; confidence `medium`

In some other cases, such as on a saddle, the area | B(x, r) | of a small disk B(x, r) is a bit larger than πr 2; then we say that the surface has negative scalar curvature at x.

### D5. vature

- **Chinese term:** vature
- **Evidence:** PDF p.302-305; confidence `medium`

In these cases we say that the surface has positive (respectively, negative) Ricci curvature at x in the direction v.

### D6. contracting

- **Chinese term:** contracting
- **Evidence:** PDF p.302-305; confidence `medium`

For instance, in three dimensions it is possible for a point x to have positive Ricci curvature in one direction but negative Ricci curvature in another; intuitively, this means that narrow sectors in the former direction “curve inward,” whereas narrow sectors in the latter direction “curve outward.” Now we can describe Ricci flow informally as the process of stretching the metric g in directions of negative Ricci curvature, and contracting the metric in directions of positive Ricci curvature.

### D7. Ricci flow

- **Chinese term:** 里奇流
- **Evidence:** PDF p.302-305; confidence `medium`

By changing the notion of distance, one also affects the notions of angle and volume (though it turns out that Ricci flow in two dimensions is conformal, which means that the notion of angle remains unaffected by the flow; this fact is closely related to the previously mentioned fact that in two dimensions the Ricci curvature is the same in all directions).

### D8. Ricci flow

- **Chinese term:** 里奇流
- **Evidence:** PDF p.302-305; confidence `medium`

Ricci flow can be described succinctly and precisely by the equation d d t g = - 2 Ric, although we will not define here exactly what it means to differentiate the metric g with respect to the time variable t, or what it means for that derivative to equal the Ricci curvature multiplied by - 2.

### D9. hyperbolic space

- **Chinese term:** hyperbolic 空间
- **Evidence:** PDF p.302-305; confidence `medium`

For instance, in two dimensions the Ricci flow always ends up endowing the manifold with a metric of constant curvature, which could be positive (as in the sphere), zero (as in the cylinder), or negative (as in hyperbolic space); the fact that such a constantcurvature metric can always be found is known as the uniformization theorem [V.34] and is of fundamental importance in the theory of surfaces.


## Formulae and mathematical expressions

Formulae are transcribed from the PDF math fonts, script positions, and layout into Markdown LaTeX. Each item retains its Unicode source transcription, page, and confidence; `low` and `medium` items should be checked against the source page. Formula candidates that are incomplete or contain mixed prose are retained as plain-text source fragments instead of being sent to the math renderer.

### F1. mathematical-expression · PDF p.303 · `medium`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
|B(x, r)|
```

- **Source transcription:** `|B(x, r)|`
- **Context:** In some cases, such as on the sphere, the area |B(x, r)|
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F2. definition · PDF p.303 · `high`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
R(x) = \pi r^{2} -|B(x, r)|
```

- **Source transcription:** `R(x) =πr2-|B(x, r)|`
- **Context:** ture R(x) at any given point x can be defined more precisely by the formula. πr4/24
- **Transcription note:** clean mathematical typography

### F3. mathematical-expression · PDF p.303 · `high`

$$
r\to 0 \pi r^{4}/24
$$

- **Source transcription:** `r→0πr4/24`
- **Context:** R(x) = lim. (For surfaces in an external space, this intrinsic concept of scalar curvature is almost identical to the extrinsic
- **Transcription note:** clean mathematical typography

### F4. mathematical-expression · PDF p.303 · `medium`

$$
B(x, r)
$$

- **Source transcription:** `B(x, r)`
- **Context:** One can refine this notion to that of Ricci curvature Ric(x)(v, v). Consider now an angular sector lar aperture θ (measured in radians) about some direction v (a unit vector) emanating from x. This sector is
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F5. mathematical-expression · PDF p.303 · `medium`

$$
A(x, r, \theta, v)
$$

- **Source transcription:** `A(x, r, θ, v)`
- **Context:** One can refine this notion to that of Ricci curvature Ric(x)(v, v). Consider now an angular sector lar aperture θ (measured in radians) about some direction v (a unit vector) emanating from x. This sector is
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F6. mathematical-expression · PDF p.303 · `medium`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
|A(x, r, \theta , v)|
```

- **Source transcription:** `|A(x, r, θ, v)|`
- **Context:** In Euclidean space, the area |A(x, r, θ, v)| of this sec-
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F7. mathematical-expression · PDF p.303 · `high`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
\theta r_{2} 2 -|A(x, r, \theta , v)|
```

- **Source transcription:** `2θr 2 -|A(x, r, θ, v)|`
- **Context:** tive (respectively, negative) Ricci curvature at x in the direction v. More precisely, we have. Ric(x)(v, v) = lim
- **Transcription note:** clean mathematical typography

### F8. limit · PDF p.303 · `high`

$$
(x)(v, v) = \lim_{r \to 0}
$$

- **Source transcription:** `(x)(v, v) = limr→0`
- **Context:** 2θr 2 -|A(x, r, θ, v)|. θr4/24 θ→0
- **Transcription note:** clean mathematical typography

### F9. mathematical-expression · PDF p.303 · `high`

$$
\theta _{\to} 0 \theta r^{4}/24
$$

- **Source transcription:** `θ→0θr4/24`
- **Context:** Ric(x)(v, v) = lim r→0lim Now it turns out that for surfaces, this more complicated notion of curvature is in fact equal to half
- **Transcription note:** clean mathematical typography

### F10. equation-or-identity · PDF p.303 · `high`

$$
(x)(v, v) =^{1}
$$

- **Source transcription:** `(x)(v, v) =1`
- **Context:** the scalar curvature: Ric(x)(v, v) =1
- **Transcription note:** clean mathematical typography

### F11. mathematical-expression · PDF p.303 · `high`

$$
R(x)_{2}
$$

- **Source transcription:** `2R(x)`
- **Context:** plicated notion of curvature is in fact equal to half the scalar curvature: Ric(x)(v, v) =1 ular, the direction v plays no role in Ricci curvature in two dimensions. However, it is possible to extend
- **Transcription note:** clean mathematical typography

### F12. equation-or-identity · PDF p.304 · `high`

$$
t g = -2 Ric,
$$

- **Source transcription:** `t g = -2 Ric,`
- **Context:** smooth again and one can restart the Ricci flow prod cess. (The surgery may, however, change the topology of the manifold: for instance, it can convert a connected
- **Transcription note:** clean mathematical typography


## Theorems, propositions, and theory statements

### T1. Formula / identity · PDF p.302-305 · `medium`

The scalar curvature R(x) at any given point x can be defined more precisely by the formula πr 2 -| B(x, r) | R(x) = lim. πr 4 / 24 r → 0 (For surfaces in an external space, this intrinsic concept of scalar curvature is almost identical to the extrinsic concept of Gauss curvature, which we will not discuss here.) One can refine this notion to that of Ricci curvature Ric (x)(v, v).

### T2. Theory statement · PDF p.302-305 · `medium`

In principle, one could perform Ricci flow on a manifold for as long a period of time as one wished.

### T3. Theorem · PDF p.302-305 · `high`

For instance, in two dimensions the Ricci flow always ends up endowing the manifold with a metric of constant curvature, which could be positive (as in the sphere), zero (as in the cylinder), or negative (as in hyperbolic space); the fact that such a constantcurvature metric can always be found is known as the uniformization theorem [V.34] and is of fundamental importance in the theory of surfaces.

### T4. Conjecture · PDF p.302-305 · `high`

(The surgery may, however, change the topology of the manifold: for instance, it can convert a connected manifold into two disconnected pieces.) In three dimensions it has recently been shown by Perelman that Ricci flow, when augmented by surgery to remove the singularities, does indeed convert an arbitrary manifold (obeying some mild assumptions) into a finite union of some very symmetric and explicitly describable pieces; the precise statement of this conclusion was known as the geometrization conjecture of Thurston.

### T5. Conjecture · PDF p.302-305 · `high`

One consequence of this conjecture, which is now a rigorous theorem proved by Perelman, is the poincaré conjecture [V.25]: any compact three-dimensional manifold that is simply connected (meaning that any closed loop on the manifold can be contracted smoothly to a point without ever leaving the manifold) can in fact be smoothly deformed into a 3-sphere (which is to four-dimensional Euclidean space as the usual twodimensional sphere is to three-dimensional Euclidean space).

### T6. Conjecture · PDF p.302-305 · `high`

The proof of Poincaré’s conjecture is one of the most impressive recent achievements of modern mathematics.


## Mathematical concept inventory

- **Terence Tao — Terence Tao** · PDF p.302
- **intrinsic — intrinsic** · PDF p.303
- **coordinate-independent — coordinate-independent** · PDF p.303
- **Riemannian surface — 黎曼 surface** · PDF p.303
- **Riemannian metric — 黎曼 metric** · PDF p.303
- **the — the** · PDF p.303
- **geometry of a Riemannian surface has to be very close — 黎曼 surface 具有 be very close的几何** · PDF p.303
- **to the geometry of the Euclidean plane at small length — Euclidean plane 在小 length的几何** · PDF p.303
- **scales — scales** · PDF p.303
- **disk — disk** · PDF p.303
- **of radius — radius** · PDF p.303
- **centered at — centered 在** · PDF p.303
- **scalar curvature — scalar 曲率** · PDF p.303
- **positive scalar curvature — positive scalar 曲率** · PDF p.303
- **negative scalar curvature — negative scalar 曲率** · PDF p.303
- **vanishing — vanishing** · PDF p.303
- **Gauss curvature — Gauss 曲率** · PDF p.303
- **Ricci cur- — Ricci cur** · PDF p.303
- **vature — vature** · PDF p.303
- **Ricci flow — 里奇流** · PDF p.304
- **stretching — stretching** · PDF p.304
- **contracting — contracting** · PDF p.304
- **hyperbolic space — hyperbolic 空间** · PDF p.304
- **conformal — conformal** · PDF p.304
- **geometrization conjecture — geometrization 猜想** · PDF p.304
- **singularities — 奇点** · PDF p.304
- **simply connected — simply connected** · PDF p.304
- **neck — neck** · PDF p.304
- **pinch — pinch** · PDF p.304

## Expanded source cross-references

### R1. Riemannian Metrics (I.3 §6.10)

- **Chinese title:** Riemannian Metrics
- **Graph node:** `section-article-i-3-some-fundamental-mathematical-definitions-6-10-riemannian-metrics-47fe301`
- **Occurrences:** 1
- **Evidence PDF pages:** 302
> Ricci flow is a technique that allows one to take an arbitrary riemannian manifold [I.3 §6.10] and smooth out the geometry of that manifold to make it look more

### R2. Dimension 2 (IV.7 §2.3)

- **Chinese title:** Dimension 2
- **Graph node:** `section-field-differential-topology-2-3-dimension-2-ecb69d5`
- **Occurrences:** 1
- **Evidence PDF pages:** 304
> that it is possible to perform “surgeries” (see differential topology [IV.7 §§2.3, 2.4]) on the singularities that develop this way, so that the manifold becomes

### R3. The Poincaré Conjecture (V.25)

- **Chinese title:** 庞加莱猜想
- **Graph node:** `result-poincare`
- **Occurrences:** 1
- **Evidence PDF pages:** 304
> theorem proved by Perelman, is the poincaré conjecture [V.25]: any compact three-dimensional manifold that is simply connected (meaning that any closed

### R4. The Uniformization Theorem (V.34)

- **Chinese title:** 一致化定理
- **Graph node:** `result-uniformization`
- **Occurrences:** 1
- **Evidence PDF pages:** 304
> curvature metric can always be found is known as the uniformization theorem [V.34] and is of fundamental importance in the theory of surfaces. In higher


## Verification boundary

Definition sentences, theory statements, and concept markers come from the PDF text layer; formulae are transcribed from math-font and geometric information. Every item retains a PDF page and confidence flag. Complex matrices, fractions, radicals, scripts, and multiline expressions should still be checked against the source PDF.

<!-- MATH-CONTENT:END -->
