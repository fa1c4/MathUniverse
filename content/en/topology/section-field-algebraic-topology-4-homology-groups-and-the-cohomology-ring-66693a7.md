---
id: section-field-algebraic-topology-4-homology-groups-and-the-cohomology-ring-66693a7
lang: en
name: Homology Groups and the Cohomology Ring
name_other: 同调群与上同调环
name_cn: 同调群与上同调环
name_en: Homology Groups and the Cohomology Ring
kind: section
kind_label: Source section
branch: topology
branch_name: Topology
summary: Within “Algebraic Topology,” this section develops the topic's definitions, questions, examples, and conceptual relationships
  for “Homology Groups and the Cohomology Ring.” It is indexed as part of Topology and connected to the source hierarchy and
  every explicit cross-reference detected in the book.
summary_cn: 本节围绕“同调群与上同调环”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“代数拓扑”以及拓扑知识体系中的位置。
summary_en: Within “Algebraic Topology,” this section develops the topic's definitions, questions, examples, and conceptual
  relationships for “Homology Groups and the Cohomology Ring.” It is indexed as part of Topology and connected to the source
  hierarchy and every explicit cross-reference detected in the book.
intuition: ''
objects:
- Abelian
- graded
- intersection
- cohomology group
- '[f(A)]'
key_ideas: []
questions:
- Can two spaces be continuously deformed into one another?
- How can computable invariants be constructed?
- How do local structures assemble globally?
section: IV.6 §4
book_page: 389
book_page_end: 392
pdf_page: 412
pdf_page_end: 415
author: Burt Totaro
status: null
status_cn: null
status_en: null
level: 3
value: 2.45
color: '#2dd4bf'
keywords:
- 同调群与上同调环
- Homology Groups and the Cohomology Ring
- IV.6 §4
- 代数拓扑
- Algebraic Topology
- Abelian
- graded
- intersection
- cohomology group
- '[f(A)]'
source_synopsis_en: ''
outline: []
parent: field-algebraic-topology
parent_article: field-algebraic-topology
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: e490ef3ad69c9108eeba565a337709f8e6d96a9c1bb718ab45737b425e40cdea
source_character_count: 13860
content_path: en/topology/section-field-algebraic-topology-4-homology-groups-and-the-cohomology-ring-66693a7.md
relations:
- target: field-algebraic-topology
  type: belongs_to
  label: belongs to
  note: Homology Groups and the Cohomology Ring is a source-section node nested under Algebraic Topology.
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: section-field-algebraic-geometry-6-bezout-s-theorem-and-intersection-theory-21d9148
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Homology Groups and the Cohomology Ring to Bézout’s Theorem and Intersection Theory
    (IV.4 §6); 1 occurrence(s) are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 415
  count: 1
  evidence_en:
  - theorem on intersections of complex algebraic curves (see algebraic geometry [IV.4 §6]). An algebraic curve of degree
    d in CP 2 represents d times the class of a line
- target: concept-projective-space
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Homology Groups and the Cohomology Ring to Projective Space (III.72); 1 occurrence(s)
    are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 414
  count: 1
  evidence_en:
  - 'is not hard to show that the cohomology of the complex projective plane [III.72] CP 2 has a basis given by three basic
    submanifolds: a point, which belongs'
- target: section-concept-rings-ideals-modules-1-rings-f9476d9
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Homology Groups and the Cohomology Ring to Rings (III.81 §1); 1 occurrence(s) are
    aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 414
  count: 1
  evidence_en:
  - way that, taken together, the cohomology groups of X form a ring [III.81 §1]. (Of course, we could do this for the homology
    groups, but the cohomology groups form
math_content_version: 0.5.0
source_catalog_id: section-field-algebraic-topology-4-homology-groups-and-the-cohomology-ring-66693a7
definition_count: 5
theory_statement_count: 5
formula_count: 40
concept_marker_count: 5
expanded_reference_count: 3
formula_confidence:
  medium: 14
  high: 23
  low: 3
---

# Homology Groups and the Cohomology Ring

> 中文：**同调群与上同调环**

## Overview

Within “Algebraic Topology,” this section develops the topic's definitions, questions, examples, and conceptual relationships for “Homology Groups and the Cohomology Ring.” It is indexed as part of Topology and connected to the source hierarchy and every explicit cross-reference detected in the book.

## Knowledge-map coordinates

- Type: **Source section**
- Branch: **Topology**
- Source location: **IV.6 §4**
- Printed page: **389**
- PDF page: **412**
- Author: **Burt Totaro**
- Parent article: **Algebraic Topology** / 代数拓扑

## Guiding questions

- Can two spaces be continuously deformed into one another?
- How can computable invariants be constructed?
- How do local structures assemble globally?

## Direct connections

- **belongs to** → **Algebraic Topology**: Homology Groups and the Cohomology Ring is a source-section node nested under Algebraic Topology.
- **book cross-reference** → **Bézout’s Theorem and Intersection Theory**: The source explicitly points from Homology Groups and the Cohomology Ring to Bézout’s Theorem and Intersection Theory (1 aggregated occurrence).
- **book cross-reference** → **Projective Space**: The source explicitly points from Homology Groups and the Cohomology Ring to Projective Space (1 aggregated occurrence).
- **book cross-reference** → **Rings**: The source explicitly points from Homology Groups and the Cohomology Ring to Rings (1 aggregated occurrence).

## Provenance and scope

This is an original structural synopsis based on the source hierarchy, page coordinates, and explicit cross-references. It is not a reproduction or paragraph-by-paragraph translation of the book.

<!-- MATH-CONTENT:START -->

# Homology Groups and the Cohomology Ring: complete mathematical theory card

> 中文: **Homology Groups and the Cohomology Ring**

## Source and coverage

- **Source location:** IV.6 §4
- **Branch:** topology
- **Definition statements:** 5
- **Theory statements:** 5
- **Formulae:** 40
- **Concept markers:** 5
- **Explicit references:** 3

## Rigorous definitions and definitional statements

### D1. Definition 1

- **Chinese term:** Definition 1
- **Evidence:** PDF p.412-415; confidence `medium`

So the fact that the zeroth homology group of the torus is isomorphic to Z means that the torus is connected.

### D2. [f(A)]

- **Chinese term:** [f()]
- **Evidence:** PDF p.412-415; confidence `high`

Another important property of homology groups is that they are “functorial” in the sense that a continuous map f from a space X to a space Y leads in a natural way to a homomorphism f ∗ from H i (X) to H i (Y) for each i : f ∗ ([A]) is defined to be [f(A)].

### D3. cohomology group

- **Chinese term:** 上同调群
- **Evidence:** PDF p.412-415; confidence `medium`

Then we define the i th cohomology group H i (X) to be the homology group H n - i (X).

### D4. Definition 4

- **Chinese term:** Definition 4
- **Evidence:** PDF p.412-415; confidence `medium`

(This means that the dimension of S is n - i.) We write [S] for the corresponding cohomology class.

### D5. intersection

- **Chinese term:** 交
- **Evidence:** PDF p.412-415; confidence `medium`

For complex submanifolds of a complex manifold, intersection numbers are always + 1, not - 1, and so this means that D and E meet in exactly de points.


## Formulae and mathematical expressions

Formulae are transcribed from the PDF math fonts, script positions, and layout into Markdown LaTeX. Each item retains its Unicode source transcription, page, and confidence; `low` and `medium` items should be checked against the source page. Formula candidates that are incomplete or contain mixed prose are retained as plain-text source fragments instead of being sent to the math renderer.

### F1. mathematical-expression · PDF p.413 · `medium`

$$
\mathbb{Z}\mathbb{Z}//22 \mathbb{Z}\mathbb{Z}//22
$$

- **Source transcription:** `ZZ//22ZZ//22`
- **Context:** Z π4 Z/2 Z/4 × Z/3
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F2. mathematical-expression · PDF p.413 · `medium`

$$
\mathbb{Z}/2
$$

- **Source transcription:** `Z/2`
- **Context:** Z/2 Z/4 × Z/3
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F3. mathematical-expression · PDF p.413 · `medium`

$$
\mathbb{Z}/4 \times \mathbb{Z}/3 \mathbb{Z}/4 \times \mathbb{Z}/3
$$

- **Source transcription:** `Z/4 × Z/3Z/4 × Z/3`
- **Context:** Z/2 π6
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F4. mathematical-expression · PDF p.413 · `medium`

$$
\mathbb{Z}\mathbb{Z}//22 \mathbb{Z}/2
$$

- **Source transcription:** `ZZ//22Z/2`
- **Context:** S9 Z Z/8 × Z/3
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F5. mathematical-expression · PDF p.413 · `medium`

$$
\mathbb{Z}/2 \mathbb{Z}/2 \mathbb{Z} \times \mathbb{Z}/4 \times \mathbb{Z}/3
$$

- **Source transcription:** `Z/2Z/2Z × Z/4 × Z/3`
- **Context:** π6 π7 π8 Z/2
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F6. mathematical-expression · PDF p.413 · `medium`

$$
\mathbb{Z}/2 \mathbb{Z}/2 \mathbb{Z}/2 \times \mathbb{Z}/2
$$

- **Source transcription:** `Z/2Z/2Z/2 × Z/2`
- **Context:** Z × Z/4 × Z/3 π8 π9 Z/3
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F7. mathematical-expression · PDF p.413 · `medium`

$$
\mathbb{Z}/2 \mathbb{Z}/2
$$

- **Source transcription:** `Z/2Z/2`
- **Context:** Z Z/8 × Z/3 Z/2
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F8. mathematical-expression · PDF p.413 · `medium`

$$
\mathbb{Z}/8 \times \mathbb{Z}/3
$$

- **Source transcription:** `Z/8 × Z/3`
- **Context:** Z/2 Z
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F9. mathematical-expression · PDF p.413 · `medium`

$$
\mathbb{Z}/2 \mathbb{Z}/8 \times \mathbb{Z}/3
$$

- **Source transcription:** `Z/2Z/8 × Z/3`
- **Context:** Z/2 Z
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F10. mathematical-expression · PDF p.413 · `medium`

$$
\mathbb{Z}/3 \mathbb{Z}/3 \mathbb{Z}/2 \times \mathbb{Z}/2
$$

- **Source transcription:** `Z/3Z/3Z/2 × Z/2`
- **Context:** Z/2 × Z/2 π9 π10 Z/3 × Z/5
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F11. mathematical-expression · PDF p.413 · `medium`

$$
\mathbb{Z}/3 \times \mathbb{Z}/5 \mathbb{Z}/3 \times \mathbb{Z}/5 \mathbb{Z}/8 \times \mathbb{Z}/3 \times \mathbb{Z}/3
$$

- **Source transcription:** `Z/3 × Z/5Z/3 × Z/5Z/8 × Z/3 × Z/3`
- **Context:** Z/2 × Z/2 π10 A Figure 9 The circle A represents zero
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F12. definition · PDF p.413 · `medium`

$$
\mathbb{Z}/8 \times \mathbb{Z}/3 \mathbb{Z}/2 \mathbb{Z}/2
$$

- **Source transcription:** `Z/8 × Z/3Z/2Z/2`
- **Context:** Z Z/2 ogy class of [A ∪B]. (More generally, the definition of homology allows us to add up any collection of sub-
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F13. definition · PDF p.413 · `medium`

$$
[A \cup B]
$$

- **Source transcription:** `[A ∪B]`
- **Context:** ogy class of [A ∪B]. (More generally, the definition of
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F14. mathematical-expression · PDF p.413 · `high`

$$
H_{i}(S^{n} )
$$

- **Source transcription:** `Hi(Sn)`
- **Context:** ogy groups of a sphere, Hi(Sn), are isomorphic to the
- **Transcription note:** clean mathematical typography

### F15. mathematical-expression · PDF p.413 · `high`

$$
H_{i}(S^{1}\times S^{1})
$$

- **Source transcription:** `Hi(S1×S1)`
- **Context:** Hi(S1×S1) are isomorphic to Z for i = 0, to Z2for i = 1,
- **Transcription note:** clean mathematical typography

### F16. equation-or-identity · PDF p.413 · `high`

$$
i = 1,
$$

- **Source transcription:** `i = 1,`
- **Context:** Hi(S1×S1) are isomorphic to Z for i = 0, to Z2for i = 1,
- **Transcription note:** clean mathematical typography

### F17. mathematical-expression · PDF p.413 · `high`

$$
(n + 1)
$$

- **Source transcription:** `(n + 1)`
- **Context:** a compact oriented (n + 1)-dimensional submanifold
- **Transcription note:** clean mathematical typography

### F18. definition · PDF p.413 · `high`

$$
[\partial B] = 0 in H_{n}(X)
$$

- **Source transcription:** `[∂B] = 0 in Hn(X)`
- **Context:** of X with a boundary, then this boundary ∂B will be equivalent to zero (which is the same as saying that The group operation is easy to define: if A and B are two disjoint submanifolds of X, giving rise to homol-
- **Transcription note:** clean mathematical typography

### F19. mathematical-expression · PDF p.413 · `high`

$$
[A] + [B]
$$

- **Source transcription:** `[A] + [B]`
- **Context:** ogy classes [A] and [B], then [A] + [B] is the homol-
- **Transcription note:** clean mathematical typography

### F20. mathematical-expression · PDF p.414 · `high`

$$
\pi _{2}(S^{1} \times S^{1})
$$

- **Source transcription:** `π2(S1× S1)`
- **Context:** π2(S1× S1) is the trivial group: there are no interest-
- **Transcription note:** clean mathematical typography

### F21. equation-or-identity · PDF p.414 · `high`

$$
Aand^{2}= B A_{2} \cdot = A B^{\\text{prime}} \cdot = B 0,_{\\text{prime}} A= 0. \cdot B = [point],
$$

- **Source transcription:** `Aand2= B A2 ·= A B′ ·= B 0,′ A= 0. · B = [point],`
- **Context:** B\int B
- **Transcription note:** clean mathematical typography

### F22. mathematical-expression · PDF p.414 · `high`

$$
[A] \in H^{i}(X)
$$

- **Source transcription:** `[A] ∈Hi(X)`
- **Context:** a so-called graded ring. In particular, if [A] ∈Hi(X)
- **Transcription note:** clean mathematical typography

### F23. mathematical-expression · PDF p.414 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
[B] \in H^{j}(X), then [A] \cdot [B] \in H^{i + j} (X).)
```

- **Source transcription:** `[B] ∈Hj(X), then [A] · [B] ∈Hi+j(X).)`
- **Context:** a so-called graded ring. In particular, if [A] ∈Hi(X) X to a space Y leads in a natural way to a homomorphism f∗from Hi(X) to Hi(Y) for each i: f∗([A]) is The multiplication of cohomology classes has a rich
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F24. definition · PDF p.414 · `high`

$$
f_{\ast} from H_{i}(X) to H_{i}(Y)
$$

- **Source transcription:** `f∗from Hi(X) to Hi(Y)`
- **Context:** X to a space Y leads in a natural way to a homomorand [B] ∈Hj(X), then [A] · [B] ∈Hi+j(X).) The multiplication of cohomology classes has a rich defined to be [f(A)]. In other words, f∗([A]) is the
- **Transcription note:** clean mathematical typography

### F25. definition · PDF p.414 · `high`

$$
i: f_{\ast}([A])
$$

- **Source transcription:** `i: f∗([A])`
- **Context:** X to a space Y leads in a natural way to a homomorand [B] ∈Hj(X), then [A] · [B] ∈Hi+j(X).) The multiplication of cohomology classes has a rich defined to be [f(A)]. In other words, f∗([A]) is the
- **Transcription note:** clean mathematical typography

### F26. definition · PDF p.414 · `high`

$$
f_{\ast}([A])
$$

- **Source transcription:** `f∗([A])`
- **Context:** defined to be [f(A)]. In other words, f∗([A]) is the
- **Transcription note:** clean mathematical typography

### F27. definition · PDF p.414 · `high`

$$
H^{i}(X)
$$

- **Source transcription:** `Hi(X)`
- **Context:** define the ith cohomology group Hi(X) to be the
- **Transcription note:** clean mathematical typography

### F28. mathematical-expression · PDF p.414 · `high`

$$
H_{n - i} (X)
$$

- **Source transcription:** `Hn-i(X)`
- **Context:** homology group Hn-i(X). Thus, one way to write down
- **Transcription note:** clean mathematical typography

### F29. mathematical-expression · PDF p.414 · `high`

$$
H^{i + j} (X)
$$

- **Source transcription:** `Hi+j(X)`
- **Context:** S ∩T in Hi+j(X). (In addition, the submanifold S ∩T
- **Transcription note:** clean mathematical typography

### F30. mathematical-expression · PDF p.414 · `high`

$$
H^{4}(CP^{2})
$$

- **Source transcription:** `H4(CP2)`
- **Context:** to H4(CP2) because it is a submanifold of codimen-
- **Transcription note:** clean mathematical typography

### F31. equation-or-identity · PDF p.414 · `high`

$$
CP^{1} = S^{2}
$$

- **Source transcription:** `CP1= S2`
- **Context:** sion 4; a complex projective line CP1= S2, which
- **Transcription note:** clean mathematical typography

### F32. mathematical-expression · PDF p.414 · `high`

$$
H^{2}(CP^{2})
$$

- **Source transcription:** `H2(CP2)`
- **Context:** belongs to H2(CP2); and the whole manifold CP2, which
- **Transcription note:** clean mathematical typography

### F33. mathematical-expression · PDF p.414 · `high`

$$
H^{0}(CP^{2})
$$

- **Source transcription:** `H0(CP2)`
- **Context:** is in H0(CP2) and represents the identity element 1 of
- **Transcription note:** clean mathematical typography

### F34. equation-or-identity · PDF p.414 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
[CP^{1}][CP^{1}] = [
```

- **Source transcription:** `[CP1][CP1] = [`
- **Context:** ring is described by saying that [CP1][CP1] = [point],
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F35. mathematical-expression · PDF p.415 · `medium`

$$
[D \cap E]
$$

- **Source transcription:** `[D ∩E]`
- **Context:** cohomology class [D ∩E] equals
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F36. equation-or-identity · PDF p.415 · `high`

$$
[D] \cdot [E] = (d[CP^{1}])(e[CP^{1}]) = de[point].
$$

- **Source transcription:** `[D] · [E] = (d[CP1])(e[CP1]) = de[point].`
- **Context:** and E of degrees d and e meet transversely, then the cohomology class [D ∩E] equals For complex submanifolds of a complex manifold, intersection numbers are always +1, not -1, and so this
- **Transcription note:** clean mathematical typography

### F37. mathematical-expression · PDF p.415 · `high`

$$
f : S^{3} \to S^{2}
$$

- **Source transcription:** `f : S3→S2`
- **Context:** least when i > 0. The Hopf map f : S3→S2also
- **Transcription note:** clean mathematical typography

### F38. mathematical-expression · PDF p.415 · `high`

$$
H^{2}(Y)
$$

- **Source transcription:** `H2(Y)`
- **Context:** ular, the product of any element of H2(Y) with itself is
- **Transcription note:** clean mathematical typography

### F39. equation-or-identity · PDF p.415 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
[CP^{1}][CP^{1}] =
```

- **Source transcription:** `[CP1][CP1] =`
- **Context:** zero, unlike what happens in CP2where [CP1][CP1] =
- **Transcription note:** expression appears truncated

### F40. mathematical-expression · PDF p.415 · `high`

$$
\pi _{3}(S^{2})
$$

- **Source transcription:** `π3(S2)`
- **Context:** [point]. Therefore f is nonzero in π3(S2). A more care-
- **Transcription note:** clean mathematical typography


## Theorems, propositions, and theory statements

### T1. Theory statement · PDF p.412-415 · `medium`

Algebraic Topology π 2 (S 1 × S 1) is the trivial group: there are no interesting maps from the 2-sphere to the 2-torus, but homology shows that there are interesting maps from other closed 2-manifolds to the 2-torus.

### T2. Theory statement · PDF p.412-415 · `medium`

By moving S slightly (which does not change its class in H i (X)) we can assume that S and T intersect transversely, which implies that the intersection of S and T is a smooth submanifold of codimension i + j in X.

### T3. Formula / identity · PDF p.412-415 · `medium`

For another example, it is not hard to show that the cohomology of the complex projective plane [III.72] CP 2 has a basis given by three basic submanifolds: a point, which belongs to H 4 (CP 2) because it is a submanifold of codimension 4; a complex projective line CP 1 = S 2, which belongs to H 2 (CP 2); and the whole manifold CP 2, which is in H 0 (CP 2) and represents the identity element 1 of the cohomology ring.

### T4. Theorem · PDF p.412-415 · `high`

First of all, it implies Bézout’s theorem on intersections of complex algebraic curves (see algebraic geometry [IV.4 §6]).

### T5. Theory statement · PDF p.412-415 · `medium`

A more careful version of this argument shows that π 3 (S 2) is isomorphic to the integers, and the Hopf map f : S 3 → S 2 is a generator of this group.


## Mathematical concept inventory

- **Abelian — Abelian** · PDF p.413
- **graded — graded** · PDF p.414
- **intersection — 交** · PDF p.414
- **cohomology group — 上同调群** · PDF p.414
- **[f(A)] — [f()]** · PDF p.412

## Expanded source cross-references

### R1. Projective Space (III.72)

- **Chinese title:** 射影空间
- **Graph node:** `concept-projective-space`
- **Occurrences:** 1
- **Evidence PDF pages:** 414
> is not hard to show that the cohomology of the complex projective plane [III.72] CP 2 has a basis given by three basic submanifolds: a point, which belongs

### R2. Rings (III.81 §1)

- **Chinese title:** Rings
- **Graph node:** `section-concept-rings-ideals-modules-1-rings-f9476d9`
- **Occurrences:** 1
- **Evidence PDF pages:** 414
> way that, taken together, the cohomology groups of X form a ring [III.81 §1]. (Of course, we could do this for the homology groups, but the cohomology groups form

### R3. Bézout’s Theorem and Intersection Theory (IV.4 §6)

- **Chinese title:** Bézout’s Theorem and Intersection Theory
- **Graph node:** `section-field-algebraic-geometry-6-bezout-s-theorem-and-intersection-theory-21d9148`
- **Occurrences:** 1
- **Evidence PDF pages:** 415
> theorem on intersections of complex algebraic curves (see algebraic geometry [IV.4 §6]). An algebraic curve of degree d in CP 2 represents d times the class of a line


## Verification boundary

Definition sentences, theory statements, and concept markers come from the PDF text layer; formulae are transcribed from math-font and geometric information. Every item retains a PDF page and confidence flag. Complex matrices, fractions, radicals, scripts, and multiline expressions should still be checked against the source PDF.

<!-- MATH-CONTENT:END -->
