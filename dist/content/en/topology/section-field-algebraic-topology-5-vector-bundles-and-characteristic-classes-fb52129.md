---
id: section-field-algebraic-topology-5-vector-bundles-and-characteristic-classes-fb52129
lang: en
name: Vector Bundles and Characteristic Classes
name_other: 向量丛与特征类
name_cn: 向量丛与特征类
name_en: Vector Bundles and Characteristic Classes
kind: section
kind_label: Source section
branch: topology
branch_name: Topology
summary: Within “Algebraic Topology,” this section develops the topic's definitions, questions, examples, and conceptual relationships
  for “Vector Bundles and Characteristic Classes.” It is indexed as part of Topology and connected to the source hierarchy
  and every explicit cross-reference detected in the book.
summary_cn: 本节围绕“向量丛与特征类”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“代数拓扑”以及拓扑知识体系中的位置。
summary_en: Within “Algebraic Topology,” this section develops the topic's definitions, questions, examples, and conceptual
  relationships for “Vector Bundles and Characteristic Classes.” It is indexed as part of Topology and connected to the source
  hierarchy and every explicit cross-reference detected in the book.
intuition: ''
objects:
- fiber
- over
- fiber bundle
- base space
- total space
- vector
- bundle
- rank
- line bundle
- nontrivial
- Euler characteristic
- tangent
- section
- vector field
- characteristic
- classes
- Euler
- class
- complex
- Chern classes
- Pontryagin classes
key_ideas: []
questions:
- Can two spaces be continuously deformed into one another?
- How can computable invariants be constructed?
- How do local structures assemble globally?
section: IV.6 §5
book_page: 392
book_page_end: 394
pdf_page: 415
pdf_page_end: 417
author: Burt Totaro
status: null
status_cn: null
status_en: null
level: 3
value: 2.45
color: '#2dd4bf'
keywords:
- 向量丛与特征类
- Vector Bundles and Characteristic Classes
- IV.6 §5
- 代数拓扑
- Algebraic Topology
- fiber
- over
- fiber bundle
- base space
- total space
- vector
- bundle
- rank
- line bundle
- nontrivial
- Euler characteristic
- tangent
- section
- vector field
- characteristic
- classes
- Euler
- class
- complex
- Chern classes
- Pontryagin classes
source_synopsis_en: ''
outline: []
parent: field-algebraic-topology
parent_article: field-algebraic-topology
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: 8d15cb4b4c65fea3c09d9a871284ad027b1480b5b8ce933ecb820eff53fdc20a
source_character_count: 7693
content_path: en/topology/section-field-algebraic-topology-5-vector-bundles-and-characteristic-classes-fb52129.md
relations:
- target: field-algebraic-topology
  type: belongs_to
  label: belongs to
  note: Vector Bundles and Characteristic Classes is a source-section node nested under Algebraic Topology.
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: section-field-differential-topology-2-5-dimension-4-f80495a
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Vector Bundles and Characteristic Classes to Dimension 4 (IV.7 §2.5); 1 occurrence(s)
    are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 417
  count: 1
  evidence_en:
  - fails badly in dimension 4, as Donaldson discovered in the 1980s (see differential topology [IV.7 §2.5]). K -Theory and
    Generalized
math_content_version: 0.5.0
source_catalog_id: section-field-algebraic-topology-5-vector-bundles-and-characteristic-classes-fb52129
definition_count: 9
theory_statement_count: 5
formula_count: 21
concept_marker_count: 22
expanded_reference_count: 1
formula_confidence:
  high: 15
  low: 1
  medium: 5
---

# Vector Bundles and Characteristic Classes

> 中文：**向量丛与特征类**

## Overview

Within “Algebraic Topology,” this section develops the topic's definitions, questions, examples, and conceptual relationships for “Vector Bundles and Characteristic Classes.” It is indexed as part of Topology and connected to the source hierarchy and every explicit cross-reference detected in the book.

## Knowledge-map coordinates

- Type: **Source section**
- Branch: **Topology**
- Source location: **IV.6 §5**
- Printed page: **392**
- PDF page: **415**
- Author: **Burt Totaro**
- Parent article: **Algebraic Topology** / 代数拓扑

## Guiding questions

- Can two spaces be continuously deformed into one another?
- How can computable invariants be constructed?
- How do local structures assemble globally?

## Direct connections

- **belongs to** → **Algebraic Topology**: Vector Bundles and Characteristic Classes is a source-section node nested under Algebraic Topology.
- **book cross-reference** → **Dimension 4**: The source explicitly points from Vector Bundles and Characteristic Classes to Dimension 4 (1 aggregated occurrence).

## Provenance and scope

This is an original structural synopsis based on the source hierarchy, page coordinates, and explicit cross-references. It is not a reproduction or paragraph-by-paragraph translation of the book.

<!-- MATH-CONTENT:START -->

# Vector Bundles and Characteristic Classes: complete mathematical theory card

> 中文: **Vector Bundles and Characteristic Classes**

## Source and coverage

- **Source location:** IV.6 §5
- **Branch:** topology
- **Definition statements:** 9
- **Theory statements:** 5
- **Formulae:** 21
- **Concept markers:** 22
- **Explicit references:** 1

## Rigorous definitions and definitional statements

### D1. fiber bundle

- **Chinese term:** fiber bundle
- **Evidence:** PDF p.415-417; confidence `medium`

We say that p is a fiber bundle, with fiber F, if every fiber of p is homeomorphic to the same space F.

### D2. total space

- **Chinese term:** total 空间
- **Evidence:** PDF p.415-417; confidence `medium`

We call B the base space and E the total space.

### D3. vector

- **Chinese term:** vector
- **Evidence:** PDF p.415-417; confidence `high`

This dimension is called the rank of the vector bundle.

### D4. line bundle

- **Chinese term:** 直线 bundle
- **Evidence:** PDF p.415-417; confidence `medium`

A line bundle means a vector bundle of rank 1; for example, we can view the Möbius strip (not including its boundary) as a line bundle over the circle S 1.

### D5. fiber bundle

- **Chinese term:** fiber bundle
- **Evidence:** PDF p.415-417; confidence `medium`

For any fiber bundle, a section means a continuous map from the base space B to the total space E that maps each point x in B to some point in the fiber over x.

### D6. vector field

- **Chinese term:** vector 域
- **Evidence:** PDF p.415-417; confidence `high`

A section of the tangent bundle of a manifold is called a vector field.

### D7. vector field

- **Chinese term:** vector 域
- **Evidence:** PDF p.415-417; confidence `medium`

The tangent bundle of an n -manifold M is trivial if and only if we can find n vector fields that are linearly independent at every point of M.

### D8. Euler characteristic

- **Chinese term:** Euler characteristic
- **Evidence:** PDF p.415-417; confidence `high`

Since the dimension of TM is precisely double that of M, the discussion of intersection numbers in section 1 gives a well-defined integer M 2 = M · M, the self-intersection number of M inside TM; this is called the Euler characteristic χ(M).

### D9. Chern classes

- **Chinese term:** Chern classes
- **Evidence:** PDF p.415-417; confidence `high`

The Pontryagin classes of a real vector bundle are defined to be the Chern classes of the associated complex vector bundle.


## Formulae and mathematical expressions

Formulae are transcribed from the PDF math fonts, script positions, and layout into Markdown LaTeX. Each item retains its Unicode source transcription, page, and confidence; `low` and `medium` items should be checked against the source page. Formula candidates that are incomplete or contain mixed prose are retained as plain-text source fragments instead of being sent to the math renderer.

### F1. mathematical-expression · PDF p.415 · `high`

$$
p : E \to B
$$

- **Source transcription:** `p : E →B`
- **Context:** in B, and p : E →B is a continuous map, then the fiber
- **Transcription note:** clean mathematical typography

### F2. mathematical-expression · PDF p.416 · `high`

$$
S^{1} \times \mathbb{R}
$$

- **Source transcription:** `S1× R`
- **Context:** trivial line bundle S1× R. (There are many ways of con-
- **Transcription note:** clean mathematical typography

### F3. equation-or-identity · PDF p.416 · `high`

$$
M^{2} = M \cdot M
$$

- **Source transcription:** `M2= M · M`
- **Context:** M2= M · M, the self-intersection number of M inside
- **Transcription note:** clean mathematical typography

### F4. inequality · PDF p.416 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
\le x \le 1}
```

- **Source transcription:** `⩽x ⩽1}`
- **Context:** structing it: one is to take the strip {(x, y) : 0 ⩽x ⩽1}
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F5. mathematical-expression · PDF p.416 · `medium`

$$
(0, y)
$$

- **Source transcription:** `(0, y)`
- **Context:** and identify each point (0, y) with the point (1, -y).
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F6. mathematical-expression · PDF p.416 · `medium`

$$
(1, -y).
$$

- **Source transcription:** `(1, -y).`
- **Context:** and identify each point (0, y) with the point (1, -y).
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F7. mathematical-expression · PDF p.416 · `medium`

$$
(1, 0)
$$

- **Source transcription:** `(1, 0)`
- **Context:** (x, 0), which is a circle since (0, 0) and (1, 0) have been
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F8. mathematical-expression · PDF p.416 · `medium`

$$
(x, 0)
$$

- **Source transcription:** `(x, 0)`
- **Context:** (x, 0), which is a circle since (0, 0) and (1, 0) have been
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F9. mathematical-expression · PDF p.416 · `medium`

$$
(0, 0)
$$

- **Source transcription:** `(0, 0)`
- **Context:** (x, 0), which is a circle since (0, 0) and (1, 0) have been
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F10. mathematical-expression · PDF p.416 · `high`

$$
TM \to M
$$

- **Source transcription:** `TM →M`
- **Context:** bundle TM →M is a vector bundle of rank n. We can
- **Transcription note:** clean mathematical typography

### F11. mathematical-expression · PDF p.416 · `high`

$$
M \times \mathbb{R}^{N}
$$

- **Source transcription:** `M × RN`
- **Context:** TM is the subspace of M × RNof pairs (x, v) such that
- **Transcription note:** clean mathematical typography

### F12. definition · PDF p.416 · `high`

$$
H^{n} (X)
$$

- **Source transcription:** `Hn(X)`
- **Context:** define a cohomology class χ(E) in Hn(X), the Euler
- **Transcription note:** clean mathematical typography

### F13. mathematical-expression · PDF p.416 · `high`

$$
S^{1} \times S^{1}
$$

- **Source transcription:** `S1× S1`
- **Context:** like the circle S1and the torus S1× S1, do have trivial
- **Transcription note:** clean mathematical typography

### F14. equation-or-identity · PDF p.416 · `high`

$$
H^{n} (X) =\mathbb{Z}
$$

- **Source transcription:** `Hn(X) = Z`
- **Context:** class of the tangent bundle in Hn(X) = Z is the Euler
- **Transcription note:** clean mathematical typography

### F15. mathematical-expression · PDF p.417 · `high`

$$
c_{1}(E),..., c_{n}(E)
$$

- **Source transcription:** `c1(E),..., cn(E)`
- **Context:** the Chern classes of E are a sequence c1(E),..., cn(E)
- **Transcription note:** clean mathematical typography

### F16. mathematical-expression · PDF p.417 · `high`

$$
c_{i}(E)
$$

- **Source transcription:** `ci(E)`
- **Context:** of cohomology classes on X, with ci(E) belonging to
- **Transcription note:** clean mathematical typography

### F17. mathematical-expression · PDF p.417 · `high`

$$
H^{2 i} (X)
$$

- **Source transcription:** `H2i(X)`
- **Context:** H2i(X), which all vanish if the bundle is trivial. The
- **Transcription note:** clean mathematical typography

### F18. mathematical-expression · PDF p.417 · `high`

$$
c_{n}(E)
$$

- **Source transcription:** `cn(E)`
- **Context:** top Chern class, cn(E), is simply the Euler class of E:
- **Transcription note:** clean mathematical typography

### F19. inequality · PDF p.417 · `high`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
\le j \le n,
```

- **Source transcription:** `⩽j ⩽n,`
- **Context:** classes have a similar interpretation. For any 1 ⩽j ⩽n,
- **Transcription note:** clean mathematical typography

### F20. mathematical-expression · PDF p.417 · `high`

$$
(n + 1 -j)
$$

- **Source transcription:** `(n + 1 -j)`
- **Context:** have codimension 2(n + 1 -j) (assuming, for example,
- **Transcription note:** clean mathematical typography

### F21. mathematical-expression · PDF p.417 · `high`

$$
c_{n + 1 - j} (E)
$$

- **Source transcription:** `cn+1-j(E)`
- **Context:** that X is a manifold). The Chern class cn+1-j(E) is pre-
- **Transcription note:** clean mathematical typography


## Theorems, propositions, and theory statements

### T1. Theorem · PDF p.415-417 · `high`

Figure 13 The hairy ball theorem.

### T2. Theorem · PDF p.415-417 · `high`

This is a famous theorem of topology known as the “hairy ball theorem”: it is impossible to comb the hair on a coconut (see figure 13).

### T3. Theorem · PDF p.415-417 · `high`

One of the inspirations for the theory of characteristic classes was the Gauss-Bonnet theorem, generalized to all dimensions in the 1940s.

### T4. Theorem · PDF p.415-417 · `high`

The theorem expresses the Euler characteristic of a closed manifold with a Riemannian metric as the integral over the manifold of a certain curvature function.

### T5. Theorem · PDF p.415-417 · `high`

A triumph of differential topology is Sullivan’s 1977 theorem that there are only finitely many smooth closed simply connected manifolds of dimension at least 5 with any given homotopy type and given Pontryagin classes of the tangent bundle.


## Mathematical concept inventory

- **fiber — fiber** · PDF p.415
- **over — over** · PDF p.415
- **fiber bundle — fiber bundle** · PDF p.415
- **base space — base 空间** · PDF p.415
- **total space — total 空间** · PDF p.415
- **vector — vector** · PDF p.415
- **bundle — bundle** · PDF p.415
- **rank — rank** · PDF p.416
- **line bundle — 直线 bundle** · PDF p.416
- **nontrivial — nontrivial** · PDF p.416
- **Euler characteristic — Euler characteristic** · PDF p.416
- **tangent — tangent** · PDF p.416
- **section — section** · PDF p.416
- **vector field — vector 域** · PDF p.416
- **characteristic — characteristic** · PDF p.416
- **classes — classes** · PDF p.416
- **Euler — 欧拉** · PDF p.416
- **class — class** · PDF p.416
- **complex — 复** · PDF p.417
- **Chern classes — Chern classes** · PDF p.417
- **Pontrya- — Pontrya** · PDF p.417
- **gin classes — gin classes** · PDF p.417

## Expanded source cross-references

### R1. Dimension 4 (IV.7 §2.5)

- **Chinese title:** Dimension 4
- **Graph node:** `section-field-differential-topology-2-5-dimension-4-f80495a`
- **Occurrences:** 1
- **Evidence PDF pages:** 417
> fails badly in dimension 4, as Donaldson discovered in the 1980s (see differential topology [IV.7 §2.5]). K -Theory and Generalized


## Verification boundary

Definition sentences, theory statements, and concept markers come from the PDF text layer; formulae are transcribed from math-font and geometric information. Every item retains a PDF page and confidence flag. Complex matrices, fractions, radicals, scripts, and multiline expressions should still be checked against the source PDF.

<!-- MATH-CONTENT:END -->
