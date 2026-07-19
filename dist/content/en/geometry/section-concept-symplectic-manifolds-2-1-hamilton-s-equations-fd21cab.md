---
id: section-concept-symplectic-manifolds-2-1-hamilton-s-equations-fd21cab
lang: en
name: Hamilton’s Equations
name_other: 哈密顿方程
name_cn: 哈密顿方程
name_en: Hamilton’s Equations
kind: section
kind_label: Source section
branch: geometry
branch_name: Geometry
summary: Within “Symplectic Manifolds,” this section develops the topic's definitions, questions, examples, and conceptual
  relationships for “Hamilton’s Equations.” It is indexed as part of Geometry and connected to the source hierarchy and every
  explicit cross-reference detected in the book.
summary_cn: 本节围绕“哈密顿方程”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“辛流形”以及几何知识体系中的位置。
summary_en: Within “Symplectic Manifolds,” this section develops the topic's definitions, questions, examples, and conceptual
  relationships for “Hamilton’s Equations.” It is indexed as part of Geometry and connected to the source hierarchy and every
  explicit cross-reference detected in the book.
intuition: ''
objects:
- Liouville’s theorem
- momentum
- phase plane
- vector field
- evolution map
- area preserving
- divergence free
- Hamiltonian
key_ideas: []
questions:
- How do local and global geometry interact?
- How does curvature control shape?
- How can geometric objects be classified?
section: III.88 §2.1
book_page: 298
book_page_end: 299
pdf_page: 321
pdf_page_end: 322
author: Gabriel P. Paternain
status: null
status_cn: null
status_en: null
level: 4
value: 1.9200000000000002
color: '#38bdf8'
keywords:
- 哈密顿方程
- Hamilton’s Equations
- III.88 §2.1
- 辛流形
- Symplectic Manifolds
- Liouville’s theorem
- momentum
- phase plane
- vector field
- evolution map
- area preserving
- divergence free
- Hamiltonian
source_synopsis_en: ''
outline: []
parent: concept-symplectic-manifolds
parent_article: concept-symplectic-manifolds
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: 4f48e9b39c297f30fd1daec19d09aa893d0428b01f962c4da12a3d4ace48ea16
source_character_count: 2994
content_path: en/geometry/section-concept-symplectic-manifolds-2-1-hamilton-s-equations-fd21cab.md
relations:
- target: concept-symplectic-manifolds
  type: belongs_to
  label: belongs to
  note: Hamilton’s Equations is a source-section node nested under Symplectic Manifolds.
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: section-article-i-3-some-fundamental-mathematical-definitions-5-3-differentiation-fb9ce5a
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Hamilton’s Equations to Differentiation (I.3 §5.3); 1 occurrence(s) are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 322
  count: 1
  evidence_en:
  - (6) where ∇ H is the usual gradient [I.3 §5.3] of H and J was defined in (2). From (6), (1), and the antisymmetry
- target: result-ergodic
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Hamilton’s Equations to Ergodic Theorems (V.9); 1 occurrence(s) are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 322
  count: 1
  evidence_en:
  - century and it was a driving force in the development of ergodic theory [V.9], which studies recurrence properties of
    measure-preserving transformations.
math_content_version: 0.5.0
source_catalog_id: section-concept-symplectic-manifolds-2-1-hamilton-s-equations-fd21cab
definition_count: 1
theory_statement_count: 3
formula_count: 27
concept_marker_count: 9
expanded_reference_count: 2
formula_confidence:
  high: 21
  medium: 2
  low: 4
---

# Hamilton’s Equations

> 中文：**哈密顿方程**

## Overview

Within “Symplectic Manifolds,” this section develops the topic's definitions, questions, examples, and conceptual relationships for “Hamilton’s Equations.” It is indexed as part of Geometry and connected to the source hierarchy and every explicit cross-reference detected in the book.

## Knowledge-map coordinates

- Type: **Source section**
- Branch: **Geometry**
- Source location: **III.88 §2.1**
- Printed page: **298**
- PDF page: **321**
- Author: **Gabriel P. Paternain**
- Parent article: **Symplectic Manifolds** / 辛流形

## Guiding questions

- How do local and global geometry interact?
- How does curvature control shape?
- How can geometric objects be classified?

## Direct connections

- **belongs to** → **Symplectic Manifolds**: Hamilton’s Equations is a source-section node nested under Symplectic Manifolds.
- **book cross-reference** → **Differentiation**: The source explicitly points from Hamilton’s Equations to Differentiation (1 aggregated occurrence).
- **book cross-reference** → **Ergodic Theorems**: The source explicitly points from Hamilton’s Equations to Ergodic Theorems (1 aggregated occurrence).

## Provenance and scope

This is an original structural synopsis based on the source hierarchy, page coordinates, and explicit cross-references. It is not a reproduction or paragraph-by-paragraph translation of the book.

<!-- MATH-CONTENT:START -->

# Hamilton’s Equations: complete mathematical theory card

> 中文: **Hamilton’s Equations**

## Source and coverage

- **Source location:** III.88 §2.1
- **Branch:** geometry
- **Definition statements:** 1
- **Theory statements:** 3
- **Formulae:** 27
- **Concept markers:** 9
- **Explicit references:** 2

## Rigorous definitions and definitional statements

### D1. vector field

- **Chinese term:** vector 域
- **Evidence:** PDF p.321-322; confidence `medium`

If we define the momentum p as p = ml 2 q ˙, then we may transform this second-order differential equation into a first-order system in the phase plane R 2, namely d d t (q, p) = X(q, p), (3) R 2 is given by R 2 where the vector field X : → the formula X(q, p) = (p/ml 2, - mgl sin q).


## Formulae and mathematical expressions

Formulae are transcribed from the PDF math fonts, script positions, and layout into Markdown LaTeX. Each item retains its Unicode source transcription, page, and confidence; `low` and `medium` items should be checked against the source page. Formula candidates that are incomplete or contain mixed prose are retained as plain-text source fragments instead of being sent to the math renderer.

### F1. mathematical-expression · PDF p.321 · `high`

$$
t_{2} + g
$$

- **Source transcription:** `t2 + g`
- **Context:** at time t. The equation of motion is d2q lsin q = 0,
- **Transcription note:** clean mathematical typography

### F2. equation-or-identity · PDF p.321 · `high`

$$
l\sin q = 0,
$$

- **Source transcription:** `lsin q = 0,`
- **Context:** d2q dt2 + g
- **Transcription note:** clean mathematical typography

### F3. equation-or-identity · PDF p.322 · `high`

$$
p = ml^{2}q
$$

- **Source transcription:** `p = ml2q`
- **Context:** the momentum p as p = ml2q˙, then we may trans-
- **Transcription note:** clean mathematical typography

### F4. transform · PDF p.322 · `high`

$$
t (q, p) = X(q, p),
$$

- **Source transcription:** `t (q, p) = X(q, p),`
- **Context:** properties of measure-preserving transformations. d (3) Symplectic maps or canonical transformations play
- **Transcription note:** clean mathematical typography

### F5. equation-or-identity · PDF p.322 · `high`

$$
X(q, p) = (p/ml^{2}, -mgl \sin q)
$$

- **Source transcription:** `X(q, p) = (p/ml2, -mgl sin q)`
- **Context:** → one to replace a complicated system by an equivalent system that is simpler to analyze. to (3) with initial condition (q(0), p(0)). Then for any
- **Transcription note:** clean mathematical typography

### F6. mathematical-expression · PDF p.322 · `high`

$$
(q(0), p(0)) \in \mathbb{R}^{2}
$$

- **Source transcription:** `(q(0), p(0)) ∈R2`
- **Context:** → one to replace a complicated system by an equivalent system that is simpler to analyze. to (3) with initial condition (q(0), p(0)). Then for any
- **Transcription note:** clean mathematical typography

### F7. mathematical-expression · PDF p.322 · `medium`

$$
(q(t), p(t))
$$

- **Source transcription:** `(q(t), p(t))`
- **Context:** → one to replace a complicated system by an equivalent system that is simpler to analyze. to (3) with initial condition (q(0), p(0)). Then for any
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F8. mathematical-expression · PDF p.322 · `medium`

$$
(q(0), p(0))
$$

- **Source transcription:** `(q(0), p(0))`
- **Context:** to (3) with initial condition (q(0), p(0)). Then for any
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F9. mathematical-expression · PDF p.322 · `high`

$$
\mathbb{R}^{2} \to \mathbb{R}^{2}
$$

- **Source transcription:** `R2→R2`
- **Context:** 2.2 fixed time t we obtain an evolution map (or flow) φt : What is the difference between a symplectic map and a has the remarkable property of being area preserving.
- **Transcription note:** clean mathematical typography

### F10. equation-or-identity · PDF p.322 · `high`

$$
\phi _{t}(q(0), p(0)) = (q(t), p(t))
$$

- **Source transcription:** `φt(q(0), p(0)) = (q(t), p(t))`
- **Context:** 2.2 fixed time t we obtain an evolution map (or flow) φt : What is the difference between a symplectic map and a has the remarkable property of being area preserving.
- **Transcription note:** clean mathematical typography

### F11. equation-or-identity · PDF p.322 · `high`

$$
p (-mgl \sin q) = 0.
$$

- **Source transcription:** `p (-mgl sin q) = 0.`
- **Context:** ml2 + d other using a symplectic map. This means that we are dq looking for a symplectic map φ : U →V such that φ
- **Transcription note:** clean mathematical typography

### F12. mathematical-expression · PDF p.322 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
ml2 +
```

- **Source transcription:** `ml2 +`
- **Context:** d p other using a symplectic map. This means that we are dp (-mgl sin q) = 0.
- **Transcription note:** expression appears truncated

### F13. mathematical-expression · PDF p.322 · `high`

$$
\phi : U \to V
$$

- **Source transcription:** `φ : U →V`
- **Context:** looking for a symplectic map φ : U →V such that φ
- **Transcription note:** clean mathematical typography

### F14. mathematical-expression · PDF p.322 · `high`

$$
(\mathbb{R}^{2}, \omega _{0}).
$$

- **Source transcription:** `(R2, ω0).`
- **Context:** is a homeomorphism onto its image. We know such a In fact, for every time t, φt is a symplectic map on φ must be volume preserving, so we clearly have the restriction that the volume of U should be at most
- **Transcription note:** clean mathematical typography

### F15. inequality · PDF p.322 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
B(R) = {x \in \mathbb{R}^{2 n} : |x| <
```

- **Source transcription:** `B(R) = {x ∈R2n: |x| <`
- **Context:** the volume of V, but is this restriction all that matwith finitely many degrees of freedom can be reformulated in a similar fashion, so that the evolution R}, which has radius R and center at the origin, and
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F16. mathematical-expression · PDF p.322 · `high`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
H :\mathbb{R}^{2 n} \to
```

- **Source transcription:** `H : R2n→`
- **Context:** 170 years ago. Given any smooth function H : R2n→
- **Transcription note:** clean mathematical typography

### F17. equation-or-identity · PDF p.322 · `high`

$$
t = \partial H
$$

- **Source transcription:** `t= ∂H`
- **Context:** symplectic map dqi, i = 1,..., n,
- **Transcription note:** clean mathematical typography

### F18. equation-or-identity · PDF p.322 · `high`

$$
i = 1,..., n,
$$

- **Source transcription:** `i = 1,..., n,`
- **Context:** dt= ∂H, (4) (q, p) ↦(aq1, aq2, q3,..., qn, p1/a, p2/a, p3,..., pn)
- **Transcription note:** clean mathematical typography

### F19. mathematical-expression · PDF p.322 · `high`

$$
(q, p) \mapsto (aq_{1}, aq_{2}, q_{3},..., q_{n}, p_{1}/a, p_{2}/a, p_{3},..., p_{n})
$$

- **Source transcription:** `(q, p) ↦(aq1, aq2, q3,..., qn, p1/a, p2/a, p3,..., pn)`
- **Context:** i = 1,..., n, (4) ∂pi will do the trick when a is sufficiently small and pos-
- **Transcription note:** clean mathematical typography

### F20. equation-or-identity · PDF p.322 · `high`

$$
dt = -\partial p\partial H^{i}
$$

- **Source transcription:** `dt= -∂p∂Hi`
- **Context:** (4) (q, p) ↦(aq1, aq2, q3,..., qn, p1/a, p2/a, p3,..., pn) dpi,
- **Transcription note:** clean mathematical typography

### F21. equation-or-identity · PDF p.322 · `high`

$$
\partial q_{i} i = 1,..., n,
$$

- **Source transcription:** `∂qii = 1,..., n,`
- **Context:** dpi, instead we consider the infinite-volume cylinder will (under some mild growth assumptions on H, which
- **Transcription note:** clean mathematical typography

### F22. mathematical-expression · PDF p.322 · `high`

$$
(\mathbb{R}^{2 n}, \omega _{0})
$$

- **Source transcription:** `(R2n, ω0)`
- **Context:** R2n→R2n, which are symplectic maps on (R2n, ω0) for
- **Transcription note:** clean mathematical typography

### F23. mathematical-expression · PDF p.322 · `high`

$$
\mathbb{R}^{2 n} \to \mathbb{R}^{2 n}
$$

- **Source transcription:** `R2n→R2n`
- **Context:** R2n→R2n, which are symplectic maps on (R2n, ω0) for
- **Transcription note:** clean mathematical typography

### F24. mathematical-expression · PDF p.322 · `high`

$$
(q, p) \mapsto (aq_{1}, q_{2}/a, q_{3},..., q_{n}, ap_{1}, p_{2}/a, p_{3},..., p_{n}).
$$

- **Source transcription:** `(q, p) ↦(aq1, q2/a, q3,..., qn, ap1, p2/a, p3,..., pn).`
- **Context:** We could try with a similar linear map like every time t. To see the connection with the symplectic form ω0, observe that we may rewrite (4) and (5) in the following equivalent form:
- **Transcription note:** clean mathematical typography

### F25. equation-or-identity · PDF p.322 · `high`

$$
t= J\nabla H(x),
$$

- **Source transcription:** `t= J∇H(x),`
- **Context:** and for a small it embeds B(R) into Z(r). However, it dx (6) is symplectic only if a = 1, so it will give a symplectic
- **Transcription note:** clean mathematical typography

### F26. mathematical-expression · PDF p.322 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
\omega _{0}(\phi ^{′}
```

- **Source transcription:** `ω0(φ′`
- **Context:** theorem of Gromov from 1985 asserts that it is not is symplectic for every t (the main trick is to compute t(x)v, φ′ t(x)v′) in t and check
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F27. mathematical-expression · PDF p.322 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
(x)v, \phi _{t}\frac{′}{t}(x)v^{′}) in t
```

- **Source transcription:** `t(x)v, φ′t(x)v′) in t`
- **Context:** is symplectic for every t (the main trick is to compute the derivative of ω0(φ′ possible to find such a map. that it equals zero).
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters


## Theorems, propositions, and theory statements

### T1. Formula / identity · PDF p.321-322 · `medium`

If we define the momentum p as p = ml 2 q ˙, then we may transform this second-order differential equation into a first-order system in the phase plane R 2, namely d d t (q, p) = X(q, p), (3) R 2 is given by R 2 where the vector field X : → the formula X(q, p) = (p/ml 2, - mgl sin q).

### T2. Theorem · PDF p.321-322 · `high`

The preservation of volume by Hamiltonian systems (a result known as Liouville’s theorem) attracted considerable attention in the nineteenth century and it was a driving force in the development of ergodic theory [V.9], which studies recurrence properties of measure-preserving transformations.

### T3. Theorem · PDF p.321-322 · `high`

2.2 Gromov’s Nonsqueezing Theorem


## Mathematical concept inventory

- **Liouville’s theo- — Liouville’s theo** · PDF p.322
- **momentum — momentum** · PDF p.322
- **rem — rem** · PDF p.322
- **phase plane — 相 plane** · PDF p.322
- **vector field — vector 域** · PDF p.322
- **evolution map — evolution 映射** · PDF p.322
- **area preserving — area preserving** · PDF p.322
- **divergence free — 发散自由** · PDF p.322
- **Hamiltonian — Hamiltonian** · PDF p.322

## Expanded source cross-references

### R1. Differentiation (I.3 §5.3)

- **Chinese title:** Differentiation
- **Graph node:** `section-article-i-3-some-fundamental-mathematical-definitions-5-3-differentiation-fb9ce5a`
- **Occurrences:** 1
- **Evidence PDF pages:** 322
> (6) where ∇ H is the usual gradient [I.3 §5.3] of H and J was defined in (2). From (6), (1), and the antisymmetry

### R2. Ergodic Theorems (V.9)

- **Chinese title:** 遍历定理
- **Graph node:** `result-ergodic`
- **Occurrences:** 1
- **Evidence PDF pages:** 322
> century and it was a driving force in the development of ergodic theory [V.9], which studies recurrence properties of measure-preserving transformations.


## Verification boundary

Definition sentences, theory statements, and concept markers come from the PDF text layer; formulae are transcribed from math-font and geometric information. Every item retains a PDF page and confidence flag. Complex matrices, fractions, radicals, scripts, and multiline expressions should still be checked against the source PDF.

<!-- MATH-CONTENT:END -->
