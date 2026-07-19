---
id: section-field-logic-model-theory-3-compactness-80dd1fc
lang: en
name: Compactness
name_other: 紧致性
name_cn: 紧致性
name_en: Compactness
kind: section
kind_label: Source section
branch: foundations
branch_name: Foundations, Logic & Set Theory
summary: Within “Logic and Model Theory,” this section develops the topic's definitions, questions, examples, and conceptual
  relationships for “Compactness.” It is indexed as part of Foundations, Logic & Set Theory and connected to the source hierarchy
  and every explicit cross-reference detected in the book.
summary_cn: 本节围绕“紧致性”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“逻辑与模型论”以及基础、逻辑与集合知识体系中的位置。
summary_en: Within “Logic and Model Theory,” this section develops the topic's definitions, questions, examples, and conceptual
  relationships for “Compactness.” It is indexed as part of Foundations, Logic & Set Theory and connected to the source hierarchy
  and every explicit cross-reference detected in the book.
intuition: ''
objects:
- satisfiable
- consistent
- infinitesimal
- theory of finite
- fields
- characteristic
- characteristic zero
- algebraically closed
key_ideas: []
questions:
- Which statements are provable?
- Are axiom systems consistent or independent?
- How should infinite objects be organized?
section: IV.23 §3
book_page: 639
book_page_end: 640
pdf_page: 662
pdf_page_end: 663
author: David Marker
status: null
status_cn: null
status_en: null
level: 3
value: 2.45
color: '#a78bfa'
keywords:
- 紧致性
- Compactness
- IV.23 §3
- 逻辑与模型论
- Logic and Model Theory
- satisfiable
- consistent
- infinitesimal
- theory of finite
- fields
- characteristic
- characteristic zero
- algebraically closed
source_synopsis_en: ''
outline: []
parent: field-logic-model-theory
parent_article: field-logic-model-theory
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: 66b359accd95ebacb625907e5064435004b3619cfc38b7ee069934b1049b0199
source_character_count: 6835
content_path: en/foundations/section-field-logic-model-theory-3-compactness-80dd1fc.md
relations:
- target: field-logic-model-theory
  type: belongs_to
  label: belongs to
  note: Compactness is a source-section node nested under Logic and Model Theory.
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: field-algebraic-geometry
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Compactness to Algebraic Geometry (IV.4); 1 occurrence(s) are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 663
  count: 1
  evidence_en:
  - exist. However, good explicit bounds were recently discovered—see algebraic geometry [IV.4] for more details.
- target: result-fundamental-algebra
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Compactness to The Fundamental Theorem of Algebra (V.13); 1 occurrence(s) are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 663
  count: 1
  evidence_en:
  - polynomial with coefficients in the field has a root in the field. ( the fundamental theorem of algebra [V.13] is the
    assertion that C is an algebraically closed field.)
- target: result-nullstellensatz
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Compactness to Hilbert’s Nullstellensatz (V.17); 1 occurrence(s) are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 663
  count: 1
  evidence_en:
  - next result allows us to deduce from hilbert’s nullstellensatz [V.17] a stronger “quantitative version.” It is our first
    example of a statement that does not appear
math_content_version: 0.5.0
source_catalog_id: section-field-logic-model-theory-3-compactness-80dd1fc
definition_count: 8
theory_statement_count: 12
formula_count: 11
concept_marker_count: 8
expanded_reference_count: 3
formula_confidence:
  high: 5
  low: 6
---

# Compactness

> 中文：**紧致性**

## Overview

Within “Logic and Model Theory,” this section develops the topic's definitions, questions, examples, and conceptual relationships for “Compactness.” It is indexed as part of Foundations, Logic & Set Theory and connected to the source hierarchy and every explicit cross-reference detected in the book.

## Knowledge-map coordinates

- Type: **Source section**
- Branch: **Foundations, Logic & Set Theory**
- Source location: **IV.23 §3**
- Printed page: **639**
- PDF page: **662**
- Author: **David Marker**
- Parent article: **Logic and Model Theory** / 逻辑与模型论

## Guiding questions

- Which statements are provable?
- Are axiom systems consistent or independent?
- How should infinite objects be organized?

## Direct connections

- **belongs to** → **Logic and Model Theory**: Compactness is a source-section node nested under Logic and Model Theory.
- **book cross-reference** → **Algebraic Geometry**: The source explicitly points from Compactness to Algebraic Geometry (1 aggregated occurrence).
- **book cross-reference** → **Fundamental Theorem of Algebra**: The source explicitly points from Compactness to Fundamental Theorem of Algebra (1 aggregated occurrence).
- **book cross-reference** → **Hilbert's Nullstellensatz**: The source explicitly points from Compactness to Hilbert's Nullstellensatz (1 aggregated occurrence).

## Provenance and scope

This is an original structural synopsis based on the source hierarchy, page coordinates, and explicit cross-references. It is not a reproduction or paragraph-by-paragraph translation of the book.

<!-- MATH-CONTENT:START -->

# Compactness: complete mathematical theory card

> 中文: **Compactness**

## Source and coverage

- **Source location:** IV.23 §3
- **Branch:** foundations
- **Definition statements:** 8
- **Theory statements:** 12
- **Formulae:** 11
- **Concept markers:** 8
- **Explicit references:** 3

## Rigorous definitions and definitional statements

### D1. satisfiable

- **Chinese term:** satisfiable
- **Evidence:** PDF p.662-663; confidence `high`

Compactness A theory T is called satisfiable if there are structures that satisfy all of the sentences in T (that is, if T has a model), and we call T consistent if we cannot derive a contradiction from T.

### D2. satisfiable

- **Chinese term:** satisfiable
- **Evidence:** PDF p.662-663; confidence `medium`

The reason this is true is that if T is not satisfiable then it is inconsistent (as we have just seen), which means that a contradiction can be proved from T.

### D3. Definition 3

- **Chinese term:** Definition 3
- **Evidence:** PDF p.662-663; confidence `medium`

We also extend our earlier notation M 2 φ from single formulas to collections of formulas, so if M is an L -structure and T is an L -theory, then M 2 T means that every sentence of T is true in M, or in other words that M is a model of T.

### D4. Definition 4

- **Chinese term:** Definition 4
- **Evidence:** PDF p.662-663; confidence `medium`

There exists an L exp -structure M containing an infinite element a (which means that a > 1, a > 1 + 1, a > 1 + 1 + 1, etc.), such that M 2 Th (R exp).

### D5. Definition 5

- **Chinese term:** Definition 5
- **Evidence:** PDF p.662-663; confidence `medium`

To prove this, we add one more constant symbol c to our language and consider the theory T that consists of all the statements of Th (R exp) (that is, all true statements about R exp), together with the infinite sequence of statements c > 1, c > 1 + 1, c > 1 + 1 + 1, and so on.

### D6. infinitesimal

- **Chinese term:** infinitesimal
- **Evidence:** PDF p.662-663; confidence `medium`

The element 1 /a will be an infinitesimal element of M (which means that it satisfies statements that effectively say that it is smaller than 1 /n for every positive integer n).

### D7. theory of finite

- **Chinese term:** 有限的理论
- **Evidence:** PDF p.662-663; confidence `medium`

We call T the theory of finite fields.

### D8. Definition 8

- **Chinese term:** Definition 8
- **Evidence:** PDF p.662-663; confidence `medium`

To prove it, we look at the theory T ′ that consists of T together with the statements 1 + 1 ̸= 0, 1 + 1 + 1 ̸= 0, and so on.


## Formulae and mathematical expressions

Formulae are transcribed from the PDF math fonts, script positions, and layout into Markdown LaTeX. Each item retains its Unicode source transcription, page, and confidence; `low` and `medium` items should be checked against the source page. Formula candidates that are incomplete or contain mixed prose are retained as plain-text source fragments instead of being sent to the math renderer.

### F1. inequality · PDF p.662 · `high`

$$
c > 1, c > 1 + 1,
$$

- **Source transcription:** `c > 1, c > 1 + 1,`
- **Context:** the infinite sequence of statements c > 1, c > 1 + 1,
- **Transcription note:** clean mathematical typography

### F2. inequality · PDF p.662 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
c > 1 + 1 +
```

- **Source transcription:** `c > 1 + 1 +`
- **Context:** c > 1 + 1 + 1, and so on. If Δ is any finite subset of T,
- **Transcription note:** expression appears truncated

### F3. inequality · PDF p.663 · `high`

$$
c > 1+1+\cdot \cdot \cdot +1
$$

- **Source transcription:** `c > 1+1+· · ·+1`
- **Context:** satisfy all the statements of the form c > 1+1+· · ·+1
- **Transcription note:** clean mathematical typography

### F4. equation-or-identity · PDF p.663 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
n = d =
```

- **Source transcription:** `n = d =`
- **Context:** our attention to the case n = d = 2. This is just for
- **Transcription note:** expression appears truncated

### F5. equation-or-identity · PDF p.663 · `high`

$$
F_{i} = a_{i}X^{2} + b_{i}Y^{2} + c_{i}XY + d_{i}X + e_{i}Y + f_{i}.
$$

- **Source transcription:** `Fi = aiX2+ biY2+ ciXY + diX + eiY + fi.`
- **Context:** notational simplicity: the proof is almost identical in larger cases. For each i between 1 and m let For each k write down a formula φk that asserts that there are no polynomials G1,..., Gm with degree at
- **Transcription note:** clean mathematical typography

### F6. equation-or-identity · PDF p.663 · `high`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
= L(+, \cdot , 0, 1)
```

- **Source transcription:** `= L(+, ·, 0, 1)`
- **Context:** For another example, let Lrng = L(+, ·, 0, 1) be the
- **Transcription note:** clean mathematical typography

### F7. equation-or-identity · PDF p.663 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
+ 1 + \cdot \cdot \cdot + 1 =
```

- **Source transcription:** `+ 1 + · · · + 1 =`
- **Context:** prime) such that 1 + 1 + · · · + 1 = 0 in the field, where
- **Transcription note:** expression appears truncated

### F8. equation-or-identity · PDF p.663 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
G_{i}F_{i} =
```

- **Source transcription:** `GiFi =`
- **Context:** no common zero, but it is impossible to find polynomials G1,..., Gm such that Hilbert’s Nullstellensatz. Notice that in the above argument we did not say
- **Transcription note:** expression appears truncated

### F9. equation-or-identity · PDF p.663 · `low`

$$
+ 1 \ne
$$

- **Source transcription:** `+ 1 ̸=`
- **Context:** with the statements 1 + 1 ̸= 0, 1 + 1 + 1 ̸= 0, and so on.
- **Transcription note:** expression appears truncated

### F10. equation-or-identity · PDF p.663 · `low`

$$
+ 1 + 1 \ne
$$

- **Source transcription:** `+ 1 + 1 ̸=`
- **Context:** with the statements 1 + 1 ̸= 0, 1 + 1 + 1 ̸= 0, and so on.
- **Transcription note:** expression appears truncated

### F11. equation-or-identity · PDF p.663 · `high`

$$
g_{i}f_{i} = 1.
$$

- **Source transcription:** `gifi = 1.`
- **Context:** d and no common zero, then there are polynomials g1,..., gm of degree at most l such that IV. Branches of Mathematics
- **Transcription note:** clean mathematical typography


## Theorems, propositions, and theory statements

### T1. Theorem · PDF p.662-663 · `high`

But the completeness theorem then tells us that T ⊢ φ for every φ.

### T2. Theorem · PDF p.662-663 · `high`

This way of reformulating the completeness theorem has the following simple consequence, called the compactness theorem, which turns out to be surprisingly important, as we shall see.

### T3. Theorem · PDF p.662-663 · `high`

Although the compactness theorem is an easy consequence of the completeness theorem, it has many immediate intriguing consequences and lies at the heart of many constructions in model theory.

### T4. Theorem · PDF p.662-663 · `high`

Since we can model every finite subset Δ of T, the compactness theorem tells us that we can model T itself.

### T5. Theorem · PDF p.662-663 · `high`

By the compactness theorem T ′ is satisfiable, but a model of T clearly has to have characteristic zero.

### T6. Theorem · PDF p.662-663 · `high`

The compactness theorem can sometimes be used to show the existence of interesting algebraic bounds.

### T7. Theorem · PDF p.662-663 · `high`

(the fundamental theorem of algebra [V.13] is the assertion that C is an algebraically closed field.) Proposition.

### T8. Theory statement · PDF p.662-663 · `medium`

To see how the proposition is proved, we will restrict our attention to the case n = d = 2.

### T9. Formula / identity · PDF p.662-663 · `medium`

For each k write down a formula φ k that asserts that there are no polynomials G 1,..., G m with degree at F i G i.

### T10. Theory statement · PDF p.662-663 · `medium`

If there is no positive integer l satisfying the conclusion of the proposition, then every finite subset of T is satisfiable.

### T11. Theorem · PDF p.662-663 · `high`

Hence, by the compactness theorem, T is satisfiable.

### T12. Theory statement · PDF p.662-663 · `medium`

This is because the proof does not actually find a bound: it merely shows that some sort of bound must exist.


## Mathematical concept inventory

- **satisfiable — satisfiable** · PDF p.662
- **consistent — consistent** · PDF p.662
- **infinitesimal — infinitesimal** · PDF p.663
- **theory of finite — 有限的理论** · PDF p.663
- **fields — 域** · PDF p.663
- **characteristic — characteristic** · PDF p.663
- **characteristic zero — characteristic zero** · PDF p.663
- **algebraically closed — algebraically closed** · PDF p.663

## Expanded source cross-references

### R1. Algebraic Geometry (IV.4)

- **Chinese title:** 代数几何
- **Graph node:** `field-algebraic-geometry`
- **Occurrences:** 1
- **Evidence PDF pages:** 663
> exist. However, good explicit bounds were recently discovered—see algebraic geometry [IV.4] for more details.

### R2. The Fundamental Theorem of Algebra (V.13)

- **Chinese title:** 代数基本定理
- **Graph node:** `result-fundamental-algebra`
- **Occurrences:** 1
- **Evidence PDF pages:** 663
> polynomial with coefficients in the field has a root in the field. (the fundamental theorem of algebra [V.13] is the assertion that C is an algebraically closed field.)

### R3. Hilbert’s Nullstellensatz (V.17)

- **Chinese title:** 希尔伯特零点定理
- **Graph node:** `result-nullstellensatz`
- **Occurrences:** 1
- **Evidence PDF pages:** 663
> next result allows us to deduce from hilbert’s nullstellensatz [V.17] a stronger “quantitative version.” It is our first example of a statement that does not appear


## Verification boundary

Definition sentences, theory statements, and concept markers come from the PDF text layer; formulae are transcribed from math-font and geometric information. Every item retains a PDF page and confidence flag. Complex matrices, fractions, radicals, scripts, and multiline expressions should still be checked against the source PDF.

<!-- MATH-CONTENT:END -->
