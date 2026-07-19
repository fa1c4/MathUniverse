---
id: concept-topological-spaces
lang: en
name: Topological Spaces
name_other: 拓扑空间
name_cn: 拓扑空间
name_en: Topological Spaces
kind: concept
kind_label: Mathematical concept
branch: topology
branch_name: Topology
summary: Topological Spaces is presented as a central concept associated with Topology. The knowledge card records its mathematical
  role, motivating questions, representative structure, and links to neighboring topics.
summary_cn: 用开集体系抽象连续、邻域和收敛，而不必先给出距离。
summary_en: Topological Spaces is presented as a central concept associated with Topology. The knowledge card records its
  mathematical role, motivating questions, representative structure, and links to neighboring topics.
intuition: ''
objects:
- Ben Green
- open set
- open
- topological
- space
- topology
- closed
- too
- Hausdorff
- homeomorphism
- basis
- open balls
- convolution
- connected
- compact
key_ideas: []
questions:
- Can two spaces be continuously deformed into one another?
- How can computable invariants be constructed?
- How do local structures assemble globally?
section: III.90
book_page: 301
book_page_end: 303
pdf_page: 324
pdf_page_end: 326
author: Ben Green
status: null
status_cn: null
status_en: null
level: 2
value: 3.2
color: '#2dd4bf'
keywords:
- 拓扑空间
- Topological Spaces
- III.90
- 拓扑
- Topology
- Ben Green
- open set
- open
- topological
- space
- topology
- closed
- too
- Hausdorff
- homeomorphism
- basis
- open balls
- convolution
- connected
- compact
source_synopsis_en: Topological Spaces is presented as a central concept associated with Topology. The knowledge card records
  its mathematical role, motivating questions, representative structure, and links to neighboring topics.
outline: []
parent: null
parent_article: null
content_status: deep-source-theory-card
translation_quality: curated
source_kind: null
source_sha256: eef8a9a582d50e060340dd9fc063e440d44f1043ef4997535ae66bc8538fdffc
source_character_count: null
content_path: en/topology/concept-topological-spaces.md
relations:
- target: branch-topology
  type: belongs_to
  label: belongs to
  note: Topological Spaces belongs to Topology.
  directed: true
  weight: 0.55
  hidden: true
  layer: curated
- target: concept-homology-cohomology
  type: prerequisite
  label: is a prerequisite for
  note: Topological Spaces is a prerequisite for Homology and Cohomology.
  directed: true
  weight: 0.95
  hidden: false
  layer: curated
- target: concept-homotopy-groups
  type: prerequisite
  label: is a prerequisite for
  note: Topological Spaces is a prerequisite for Homotopy Groups.
  directed: true
  weight: 0.95
  hidden: false
  layer: curated
- target: concept-universal-covers
  type: prerequisite
  label: is a prerequisite for
  note: Topological Spaces is a prerequisite for Universal Covers.
  directed: true
  weight: 0.95
  hidden: false
  layer: curated
- target: field-algebraic-geometry
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Topological Spaces to Algebraic Geometry (IV.4); 1 occurrence(s) are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 326
  count: 1
  evidence_en:
  - The Zariski topology. geometry [IV.4]. It is specified by giving its closed sets (and hence, by complementation, its open
    sets)—these
- target: concept-compactness
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Topological Spaces to Compactness and Compactification (III.9); 1 occurrence(s)
    are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 326
  count: 1
  evidence_en:
  - topology) if and only if it is closed and bounded. See compactness and compactification [III.9] for more information.
- target: section-article-i-3-some-fundamental-mathematical-definitions-5-2-continuity-64b0827
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Topological Spaces to Continuity (I.3 §5.2); 1 occurrence(s) are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 324
  count: 1
  evidence_en:
  - one can understand the notion of a continuous function [I.3 §5.2]. Let us recall a standard definition of what it means
- target: concept-metric-spaces
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Topological Spaces to Metric Spaces (III.56); 1 occurrence(s) are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 325
  count: 1
  evidence_en:
  - 'ture is added one has the notion of a metric space [III.56]: metric spaces are less general than topological spaces.)'
math_content_version: 0.5.0
source_catalog_id: concept-topological-spaces
definition_count: 14
theory_statement_count: 1
formula_count: 23
concept_marker_count: 16
expanded_reference_count: 4
formula_confidence:
  high: 17
  low: 6
---

# Topological Spaces

> 中文：**拓扑空间**

## Overview

Topological Spaces is presented as a central concept associated with Topology. The knowledge card records its mathematical role, motivating questions, representative structure, and links to neighboring topics.

## Knowledge-map coordinates

- Type: **Mathematical concept**
- Branch: **Topology**
- Source location: **III.90**
- Printed page: **301**
- PDF page: **324**
- Author: **Ben Green**

## Guiding questions

- Can two spaces be continuously deformed into one another?
- How can computable invariants be constructed?
- How do local structures assemble globally?

## Direct connections

- **belongs to** → **Topology**: Topological Spaces belongs to Topology.
- **is a prerequisite for** → **Homology and Cohomology**: Topological Spaces is a prerequisite for Homology and Cohomology.
- **is a prerequisite for** → **Homotopy Groups**: Topological Spaces is a prerequisite for Homotopy Groups.
- **is a prerequisite for** → **Universal Covers**: Topological Spaces is a prerequisite for Universal Covers.
- **book cross-reference** → **Algebraic Geometry**: The source explicitly points from Topological Spaces to Algebraic Geometry (1 aggregated occurrence).
- **book cross-reference** → **Compactness and Compactification**: The source explicitly points from Topological Spaces to Compactness and Compactification (1 aggregated occurrence).
- **book cross-reference** → **Continuity**: The source explicitly points from Topological Spaces to Continuity (1 aggregated occurrence).
- **book cross-reference** → **Metric Spaces**: The source explicitly points from Topological Spaces to Metric Spaces (1 aggregated occurrence).

## Provenance and scope

This is an original structural synopsis based on the source hierarchy, page coordinates, and explicit cross-references. It is not a reproduction or paragraph-by-paragraph translation of the book.

<!-- MATH-CONTENT:START -->

# Topological Spaces: complete mathematical theory card

> 中文: **拓扑空间**

## Source and coverage

- **Source location:** III.90
- **Branch:** topology
- **Definition statements:** 14
- **Theory statements:** 1
- **Formulae:** 23
- **Concept markers:** 16
- **Explicit references:** 4

## Rigorous definitions and definitional statements

### D1. Definition 1

- **Chinese term:** Definition 1
- **Evidence:** PDF p.324-326; confidence `medium`

Let us recall a standard definition of what it means for a function f : R → R to be continuous.

### D2. Definition 2

- **Chinese term:** Definition 2
- **Evidence:** PDF p.324-326; confidence `medium`

We say that f is continuous at x if an appropriate δ can be found, regardless of how small ε was chosen to be (δ is allowed, of course, to depend on ε).

### D3. Definition 3

- **Chinese term:** Definition 3
- **Evidence:** PDF p.324-326; confidence `medium`

And f is said to be continuous if it is continuous at every point x on the real line.

### D4. open

- **Chinese term:** open
- **Evidence:** PDF p.324-326; confidence `medium`

A set U ⊂ R is said to be open if for any point x in U there is an interval (a, b) that contains x (that is, a < x < b) and is contained in U.

### D5. topology

- **Chinese term:** 拓扑
- **Evidence:** PDF p.324-326; confidence `high`

The collection U is called a topology on X.

### D6. topological

- **Chinese term:** topological
- **Evidence:** PDF p.324-326; confidence `high`

A subset of a topological space is called closed if and only if its complement is open.

### D7. closed

- **Chinese term:** closed
- **Evidence:** PDF p.324-326; confidence `medium`

Note that “closed” does not mean “not open”: for example, in the space R, the half-open interval [0, 1) is neither open nor closed, and the empty set is both open and closed.

### D8. topological

- **Chinese term:** topological
- **Evidence:** PDF p.324-326; confidence `high`

For instance, a topological space X is called Hausdorff if, for any two distinct points x 1 and x 2 in X, there are disjoint open sets U 1 and U 2 that III.

### D9. topological

- **Chinese term:** topological
- **Evidence:** PDF p.324-326; confidence `medium`

This means that we can define continuity for functions between topological spaces: if X and Y are two topological spaces and if f : X → Y is a function between them, then we simply define f to be continuous if f - 1 (U) is open for every open set U ⊂ Y.

### D10. homeomorphism

- **Chinese term:** homeomorphism
- **Evidence:** PDF p.324-326; confidence `medium`

A continuous map that has a continuous inverse is known as a homeomorphism.

### D11. topology

- **Chinese term:** 拓扑
- **Evidence:** PDF p.324-326; confidence `medium`

For example, is the space S = ((Q × R) ∪ (R × Q)) \ (Q × Q), which consists of all points with exactly one rational coordinate, connected or not (with the subspace topology)?

### D12. open set

- **Chinese term:** open 集合
- **Evidence:** PDF p.324-326; confidence `medium`

We say that a space X is connected if there is no decomposition X = U 1 ∪ U 2 of X into two disjoint, nonempty, open sets.

### D13. open set

- **Chinese term:** open 集合
- **Evidence:** PDF p.324-326; confidence `medium`

We say that X is compact if, given any collection C of open sets U that cover X (i.e., whose union is X), we may find a finite subcollection {U 1,..., U k} ⊆C that still covers X.

### D14. topology

- **Chinese term:** 拓扑
- **Evidence:** PDF p.324-326; confidence `medium`

Specializing this definition to R 2 with the usual topology, it can indeed be proved that a set S ⊆ R 2 is compact (in the subspace topology) if and only if it is closed and bounded.


## Formulae and mathematical expressions

Formulae are transcribed from the PDF math fonts, script positions, and layout into Markdown LaTeX. Each item retains its Unicode source transcription, page, and confidence; `low` and `medium` items should be checked against the source page. Formula candidates that are incomplete or contain mixed prose are retained as plain-text source fragments instead of being sent to the math renderer.

### F1. mathematical-expression · PDF p.325 · `high`

$$
x, x^{\\text{prime}}\in X
$$

- **Source transcription:** `x, x′∈X`
- **Context:** sense only if we can decide when two points x, x′∈X
- **Transcription note:** clean mathematical typography

### F2. mathematical-expression · PDF p.325 · `high`

$$
f : X \to Y
$$

- **Source transcription:** `f : X →Y`
- **Context:** and Y are two topological spaces and if f : X →Y
- **Transcription note:** clean mathematical typography

### F3. mathematical-expression · PDF p.325 · `high`

$$
f^{- 1} (U)
$$

- **Source transcription:** `f-1(U)`
- **Context:** to be continuous if f-1(U) is open for every open set
- **Transcription note:** clean mathematical typography

### F4. inequality · PDF p.325 · `high`

$$
a < x < b
$$

- **Source transcription:** `a < x < b`
- **Context:** contains x (that is, a < x < b) and is contained in U.
- **Transcription note:** clean mathematical typography

### F5. mathematical-expression · PDF p.325 · `high`

$$
f :\mathbb{R} \to \mathbb{R}
$$

- **Source transcription:** `f : R →R`
- **Context:** It is an amusing exercise to check that if f : R →R
- **Transcription note:** clean mathematical typography

### F6. inequality · PDF p.325 · `high`

$$
{(a, b) : a < b}
$$

- **Source transcription:** `{(a, b) : a < b}`
- **Context:** is the collection of open intervals {(a, b) : a < b}, and
- **Transcription note:** clean mathematical typography

### F7. mathematical-expression · PDF p.325 · `high`

$$
(U_{i})_{i \in I}
$$

- **Source transcription:** `(Ui)i∈I`
- **Context:** (Ui)i∈I is a collection of open sets, then so is
- **Transcription note:** clean mathematical typography

### F8. mathematical-expression · PDF p.325 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
U_{i \in I i}).
```

- **Source transcription:** `i∈IUi).`
- **Context:** (Ui)i∈I is a collection of open sets, then so is " • U is closed under taking finite intersections (so if U1,..., Uk are open sets, then so is U1 ∩· · · ∩Uk).
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F9. inequality · PDF p.325 · `high`

$$
{B_{\delta}(x) = {y : |x -y| < \delta }}.
$$

- **Source transcription:** `{Bδ(x) = {y : |x -y| < δ}}.`
- **Context:** is the collection of open intervals {(a, b) : a < b}, and a basis for R2is the collection of open balls: that is, sets Let us give some examples. The discrete topology.
- **Transcription note:** clean mathematical typography

### F10. definition · PDF p.325 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
U_{1} \cap \cdot \cdot \cdot \cap U_{k}).
```

- **Source transcription:** `U1 ∩· · · ∩Uk).`
- **Context:** i∈IUi). • U is closed under taking finite intersections (so if The collection U is called a topology on X. It is easy to verify that the usual open subsets of R satisfy the
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F11. equation-or-identity · PDF p.325 · `high`

$$
X =\mathbb{R}^{d}
$$

- **Source transcription:** `X = Rd`
- **Context:** Let X = Rd, and let U contain all
- **Transcription note:** clean mathematical typography

### F12. mathematical-expression · PDF p.325 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
[0, 1)
```

- **Source transcription:** `[0, 1)`
- **Context:** half-open interval [0, 1) is neither open nor closed, and
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F13. mathematical-expression · PDF p.325 · `high`

$$
B_{\delta}(u)
$$

- **Source transcription:** `Bδ(u)`
- **Context:** Bδ(u) is contained in U. It is only slightly more taxing
- **Transcription note:** clean mathematical typography

### F14. mathematical-expression · PDF p.326 · `high`

$$
{U_{1},..., U_{k}} \subseteq C
$$

- **Source transcription:** `{U1,..., Uk} ⊆C`
- **Context:** {U1,..., Uk} ⊆C that still covers X. Specializing this
- **Transcription note:** clean mathematical typography

### F15. mathematical-expression · PDF p.326 · `high`

$$
S \subseteq \mathbb{R}^{2}
$$

- **Source transcription:** `S ⊆R2`
- **Context:** be proved that a set S ⊆R2is compact (in the subspace
- **Transcription note:** clean mathematical typography

### F16. equation-or-identity · PDF p.326 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
{(z_{1}, z_{2}) : f_{1}(z_{1}, z_{2}) = f_{2}(z_{1}, z_{2})
```

- **Source transcription:** `{(z1, z2) : f1(z1, z2) = f2(z1, z2)`
- **Context:** sets of the form information. = · · · = fk(z1, z2) = 0}, III.91
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F17. equation-or-identity · PDF p.326 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
= \cdot \cdot \cdot = f_{k}(z_{1}, z_{2}) = 0},
```

- **Source transcription:** `= · · · = fk(z1, z2) = 0},`
- **Context:** information. {(z1, z2) : f1(z1, z2) = f2(z1, z2) III.91 where f1,..., fk are polynomials. To show that this
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F18. equation-or-identity · PDF p.326 · `high`

$$
b_{k} = Q^{(k)} (0)/k
$$

- **Source transcription:** `bk = Q(k)(0)/k`
- **Context:** by, for example, taking bk = Q(k)(0)/k!.
- **Transcription note:** clean mathematical typography

### F19. equation-or-identity · PDF p.326 · `high`

$$
a \ast b = c
$$

- **Source transcription:** `a ∗b = c`
- **Context:** say, and try to find an analogue of it in the world of general topological spaces. We give two examples. Connectedness. The rough idea of connectedness is
- **Transcription note:** clean mathematical typography

### F20. definition · PDF p.326 · `high`

$$
S = ((\mathbb{Q} \times \mathbb{R}) \cup (\mathbb{R} \times \mathbb{Q})) \ (\mathbb{Q} \times \mathbb{Q}),
$$

- **Source transcription:** `S = ((Q × R) ∪(R × Q)) \ (Q × Q),`
- **Context:** connected or not? For example, is the space showing v. The probability that their sum is k is given by the number ck defined above. If we take both au and bu to be the probability of throwing u with an ordinary
- **Transcription note:** clean mathematical typography

### F21. equation-or-identity · PDF p.326 · `high`

$$
X = U_{1} \cup U_{2}
$$

- **Source transcription:** `X = U1 ∪U2`
- **Context:** nected if there is no decomposition X = U1 ∪U2 of X
- **Transcription note:** clean mathematical typography

### F22. mathematical-expression · PDF p.326 · `high`

$$
(t(t_{36} + 1)(t^{4} + t^{2} + 1))(t(t^{2} + t + 1)(t^{3} + 1))
$$

- **Source transcription:** `36(t(t + 1)(t4 + t2 + 1))(t(t2 + t + 1)(t3 + 1))`
- **Context:** into two disjoint, nonempty, open sets. We leave it to the reader to decide whether S is connected or not. Compactness. This is one of the most important con-
- **Transcription note:** clean mathematical typography

### F23. transform · PDF p.326 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
Aand^{1} = B A_{1} =^{4} = B_{3} = B_{4} = B_{5} = B_{6} = B_{8} =
```

- **Source transcription:** `Aand1 = B A1 =4 = B3 = B4 = B5 = B6 = B8 =`
- **Context:** notion of a closed and bounded set (in R2, say) to a where A and B are two different sequences, given by given any collection C of open sets U that cover X (i.e., Transforms
- **Transcription note:** expression appears truncated


## Theorems, propositions, and theory statements

### T1. Theorem · PDF p.324-326 · `high`

This is a consequence of Hilbert’s basis theorem.


## Mathematical concept inventory

- **Ben Green — Ben Green** · PDF p.324
- **open set — open 集合** · PDF p.325
- **open — open** · PDF p.325
- **topological — topological** · PDF p.325
- **space — 空间** · PDF p.325
- **topology — 拓扑** · PDF p.325
- **closed — closed** · PDF p.325
- **too — too** · PDF p.325
- **Hausdorff — Hausdorff** · PDF p.325
- **homeomorphism — homeomorphism** · PDF p.325
- **basis — basis** · PDF p.325
- **open balls — open balls** · PDF p.325
- **convolution — convolution** · PDF p.326
- **con- — con** · PDF p.326
- **nected — nected** · PDF p.326
- **compact — compact** · PDF p.326

## Expanded source cross-references

### R1. Continuity (I.3 §5.2)

- **Chinese title:** 连续性
- **Graph node:** `section-article-i-3-some-fundamental-mathematical-definitions-5-2-continuity-64b0827`
- **Occurrences:** 1
- **Evidence PDF pages:** 324
> one can understand the notion of a continuous function [I.3 §5.2]. Let us recall a standard definition of what it means

### R2. Metric Spaces (III.56)

- **Chinese title:** 度量空间
- **Graph node:** `concept-metric-spaces`
- **Occurrences:** 1
- **Evidence PDF pages:** 325
> ture is added one has the notion of a metric space [III.56]: metric spaces are less general than topological spaces.)

### R3. Compactness and Compactification (III.9)

- **Chinese title:** 紧致性与紧化
- **Graph node:** `concept-compactness`
- **Occurrences:** 1
- **Evidence PDF pages:** 326
> topology) if and only if it is closed and bounded. See compactness and compactification [III.9] for more information.

### R4. Algebraic Geometry (IV.4)

- **Chinese title:** 代数几何
- **Graph node:** `field-algebraic-geometry`
- **Occurrences:** 1
- **Evidence PDF pages:** 326
> The Zariski topology. geometry [IV.4]. It is specified by giving its closed sets (and hence, by complementation, its open sets)—these


## Verification boundary

Definition sentences, theory statements, and concept markers come from the PDF text layer; formulae are transcribed from math-font and geometric information. Every item retains a PDF page and confidence flag. Complex matrices, fractions, radicals, scripts, and multiline expressions should still be checked against the source PDF.

<!-- MATH-CONTENT:END -->
