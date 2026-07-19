---
id: section-field-enumerative-combinatorics-6-polya-redfield-enumeration-294ec21
lang: en
name: Pólya-Redfield Enumeration
name_other: Pólya–Redfield 枚举
name_cn: Pólya–Redfield 枚举
name_en: Pólya-Redfield Enumeration
kind: section
kind_label: Source section
branch: combinatorics
branch_name: Combinatorics
summary: Within “Enumerative and Algebraic Combinatorics,” this section develops the topic's definitions, questions, examples,
  and conceptual relationships for “Pólya-Redfield Enumeration.” It is indexed as part of Combinatorics and connected to the
  source hierarchy and every explicit cross-reference detected in the book.
summary_cn: 本节围绕“Pólya–Redfield 枚举”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“枚举与代数组合”以及组合数学知识体系中的位置。
summary_en: Within “Enumerative and Algebraic Combinatorics,” this section develops the topic's definitions, questions, examples,
  and conceptual relationships for “Pólya-Redfield Enumeration.” It is indexed as part of Combinatorics and connected to the
  source hierarchy and every explicit cross-reference detected in the book.
intuition: ''
objects:
- labeled
- stabilizer
- Burnside’s lemma
- functions
- underlying set
- colors
- last
- cycle-index
- polynomial
- orbits
key_ideas: []
questions:
- How many objects are there?
- What is the largest structure satisfying the constraints?
- What does a typical random structure look like?
section: IV.18 §6
book_page: 559
book_page_end: 560
pdf_page: 582
pdf_page_end: 583
author: Doron Zeilberger
status: null
status_cn: null
status_en: null
level: 3
value: 2.45
color: '#34d399'
keywords:
- Pólya–Redfield 枚举
- Pólya-Redfield Enumeration
- IV.18 §6
- 枚举与代数组合
- Enumerative and Algebraic Combinatorics
- labeled
- stabilizer
- Burnside’s lemma
- functions
- underlying set
- colors
- last
- cycle-index
- polynomial
- orbits
source_synopsis_en: ''
outline: []
parent: field-enumerative-combinatorics
parent_article: field-enumerative-combinatorics
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: 8226111c30896d050b24e184eaeb31dd78a6df960930374adc7c5ebb614f0b64
source_character_count: 6662
content_path: en/combinatorics/section-field-enumerative-combinatorics-6-polya-redfield-enumeration-294ec21.md
relations:
- target: field-enumerative-combinatorics
  type: belongs_to
  label: belongs to
  note: Pólya-Redfield Enumeration is a source-section node nested under Enumerative and Algebraic Combinatorics.
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: section-application-chemistry-2-3-chemical-topology-84d8da5
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Pólya-Redfield Enumeration to Chemical Topology (VII.1 §2.3); 1 occurrence(s) are
    aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 582
  count: 1
  evidence_en:
  - mers was Pólya’s initial motivation (see mathematics and chemistry [VII.1 §2.3]). The main idea is to view unlabeled objects
    as equiv-
- target: section-article-i-3-some-fundamental-mathematical-definitions-2-1-groups-0aca589
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Pólya-Redfield Enumeration to Groups (I.3 §2.1); 1 occurrence(s) are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 582
  count: 1
  evidence_en:
  - alence? The answer is that there is always a symmetry group [I.3 §2.1] involved, and it leads to a natural equivalence
    relation. Let the symmetry group be G , and
- target: concept-modular-arithmetic
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Pólya-Redfield Enumeration to Modular Arithmetic (III.58); 1 occurrence(s) are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 583
  count: 1
  evidence_en:
  - 'ger, we get as a bonus a combinatorial proof of fermat’s little theorem [III.58]: that a p - a is always a multiple of
    p . Perhaps one day there will be an equally'
math_content_version: 0.5.0
source_catalog_id: section-field-enumerative-combinatorics-6-polya-redfield-enumeration-294ec21
definition_count: 4
theory_statement_count: 8
formula_count: 24
concept_marker_count: 10
expanded_reference_count: 3
formula_confidence:
  high: 16
  medium: 4
  low: 4
---

# Pólya-Redfield Enumeration

> 中文：**Pólya–Redfield 枚举**

## Overview

Within “Enumerative and Algebraic Combinatorics,” this section develops the topic's definitions, questions, examples, and conceptual relationships for “Pólya-Redfield Enumeration.” It is indexed as part of Combinatorics and connected to the source hierarchy and every explicit cross-reference detected in the book.

## Knowledge-map coordinates

- Type: **Source section**
- Branch: **Combinatorics**
- Source location: **IV.18 §6**
- Printed page: **559**
- PDF page: **582**
- Author: **Doron Zeilberger**
- Parent article: **Enumerative and Algebraic Combinatorics** / 枚举与代数组合

## Guiding questions

- How many objects are there?
- What is the largest structure satisfying the constraints?
- What does a typical random structure look like?

## Direct connections

- **belongs to** → **Enumerative and Algebraic Combinatorics**: Pólya-Redfield Enumeration is a source-section node nested under Enumerative and Algebraic Combinatorics.
- **book cross-reference** → **Chemical Topology**: The source explicitly points from Pólya-Redfield Enumeration to Chemical Topology (1 aggregated occurrence).
- **book cross-reference** → **Groups**: The source explicitly points from Pólya-Redfield Enumeration to Groups (1 aggregated occurrence).
- **book cross-reference** → **Modular Arithmetic**: The source explicitly points from Pólya-Redfield Enumeration to Modular Arithmetic (1 aggregated occurrence).

## Provenance and scope

This is an original structural synopsis based on the source hierarchy, page coordinates, and explicit cross-references. It is not a reproduction or paragraph-by-paragraph translation of the book.

<!-- MATH-CONTENT:START -->

# Pólya-Redfield Enumeration: complete mathematical theory card

> 中文: **Pólya-Redfield Enumeration**

## Source and coverage

- **Source location:** IV.18 §6
- **Branch:** combinatorics
- **Definition statements:** 4
- **Theory statements:** 8
- **Formulae:** 24
- **Concept markers:** 10
- **Explicit references:** 3

## Rigorous definitions and definitional statements

### D1. Definition 1

- **Chinese term:** Definition 1
- **Evidence:** PDF p.582-583; confidence `medium`

This means that there is some symmetry g in the group G that transforms a to b.

### D2. orbits

- **Chinese term:** orbits
- **Evidence:** PDF p.582-583; confidence `medium`

This is easily seen to be an equivalence relation and the equivalence classes are the sets Orbit (a) = {g(a) | g ∈ G}, a ∈ A, which are known as orbits.

### D3. Definition 3

- **Chinese term:** Definition 3
- **Evidence:** PDF p.582-583; confidence `medium`

But then f(u) = f(gu) = f(g 2 u) = · · ·, which means that, given any cycle of g, f must assign the same color to all members of that cycle.

### D4. colors

- **Chinese term:** colors
- **Evidence:** PDF p.582-583; confidence `medium`

How many necklaces (without a clasp) are there that consist of p beads (where p is a prime) and that use a different colors?


## Formulae and mathematical expressions

Formulae are transcribed from the PDF math fonts, script positions, and layout into Markdown LaTeX. Each item retains its Unicode source transcription, page, and confidence; `low` and `medium` items should be checked against the source page. Formula candidates that are incomplete or contain mixed prose are retained as plain-text source fragments instead of being sent to the math renderer.

### F1. mathematical-expression · PDF p.582 · `high`

$$
a \in A,
$$

- **Source transcription:** `a ∈A,`
- **Context:** counting chemical isomers, since, for example, all the Orbit(a) = {g(a) | g ∈G}, \sum |Orbit(a)|.
- **Transcription note:** clean mathematical typography

### F2. equation-or-identity · PDF p.582 · `high`

$$
(a) = {g(a) | g \in G},
$$

- **Source transcription:** `(a) = {g(a) | g ∈G},`
- **Context:** dence between the orbit of a and the cosets of Fix(a) counting chemical isomers, since, for example, all the a ∈A, \sum
- **Transcription note:** clean mathematical typography

### F3. mathematical-expression · PDF p.582 · `high`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
|_{a \in A}Orbit(a)|.
```

- **Source transcription:** `a∈A|Orbit(a)|.`
- **Context:** a ∈A, \sum Fix(a) = {g ∈G | g(a) = a}.
- **Transcription note:** clean mathematical typography

### F4. mathematical-expression · PDF p.582 · `medium`

$$
n(n-1)/2
$$

- **Source transcription:** `n(n-1)/2`
- **Context:** (example (vi)) is trivially 2n(n-1)/2, but how many un-
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F5. equation-or-identity · PDF p.582 · `high`

$$
(a) = {g \in G | g(a) = a}.
$$

- **Source transcription:** `(a) = {g ∈G | g(a) = a}.`
- **Context:** |Orbit(a)|. a∈A
- **Transcription note:** clean mathematical typography

### F6. equation-or-identity · PDF p.582 · `high`

$$
b = ga
$$

- **Source transcription:** `b = ga`
- **Context:** each element b = ga in the orbit of a, we can asso-
- **Transcription note:** clean mathematical typography

### F7. mathematical-expression · PDF p.583 · `medium`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
(a)|/|G|
```

- **Source transcription:** `(a)|/|G|`
- **Context:** is |G/ Fix(a)|. We can therefore substitute |Fix(a)|/|G|
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F8. mathematical-expression · PDF p.583 · `medium`

$$
{0,..., p -1}
$$

- **Source transcription:** `{0,..., p -1}`
- **Context:** The underlying set is {0,..., p -1}, and the symme-
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F9. mathematical-expression · PDF p.583 · `high`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
|G|_{a \in A} |Fix(a)|.
```

- **Source transcription:** `|G|a∈A|Fix(a)|.`
- **Context:** that the number of orbits is \sum Let us use the notation χ(statement) to stand for 1 if the statement is true and 0 if it is false. Then
- **Transcription note:** clean mathematical typography

### F10. equation-or-identity · PDF p.583 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
|Fix(a)| =
```

- **Source transcription:** `|Fix(a)| =`
- **Context:** \sum χ(g(a) = a) |G|
- **Transcription note:** expression appears truncated

### F11. equation-or-identity · PDF p.583 · `high`

$$
\chi (g(a) = a)
$$

- **Source transcription:** `χ(g(a) = a)`
- **Context:** \sum |Fix(a)| = |G|
- **Transcription note:** clean mathematical typography

### F12. mathematical-expression · PDF p.583 · `medium`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
|G|
```

- **Source transcription:** `|G|`
- **Context:** |Fix(a)| = χ(g(a) = a) |G| a∈A
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F13. mathematical-expression · PDF p.583 · `high`

$$
a\in A
$$

- **Source transcription:** `a∈A`
- **Context:** |G| a∈A g∈G
- **Transcription note:** clean mathematical typography

### F14. equation-or-identity · PDF p.583 · `high`

$$
||GG||_{g g \in \in G G a}^{a \in A g} fix_{\in A}^{\in G}(g),\chi (g(a) = a)
$$

- **Source transcription:** `||GG||agg∈∈∈AGGgafix∈∈GA(g),χ(g(a) = a)`
- **Context:** |G| a∈A where fix(g) is the number of fixed points of g (when g is viewed as a permutation of A). We have just proved
- **Transcription note:** clean mathematical typography

### F15. equation-or-identity · PDF p.583 · `high`

$$
p ((p -1) \cdot a + 1 \cdot a^{p}) = a + a^{p} -a
$$

- **Source transcription:** `p ((p -1) · a + 1 · ap) = a + ap -a`
- **Context:** (all of length 1). It follows that the number of necklaces is. p
- **Transcription note:** clean mathematical typography

### F16. mathematical-expression · PDF p.583 · `high`

$$
a^{p} -a
$$

- **Source transcription:** `ap-a`
- **Context:** mat’s little theorem [III.58]: that ap-a is always a
- **Transcription note:** clean mathematical typography

### F17. mathematical-expression · PDF p.583 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
+ \cdot \cdot \cdot +_{1} x\frac{2}{c})^{\alpha 2} \cdot \cdot \cdot
```

- **Source transcription:** `1+ · · · + xc2)α2 · · ·`
- **Context:** by weighted counting, and c#cycles(g)is replaced by (x1 + · · · + xc)α1· (x2 (assuming that g has α1 1-cycles, α2 2-cycles, etc.). The resulting expression is the celebrated cycle-index
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F18. mathematical-expression · PDF p.583 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
(x_{1} + \cdot \cdot \cdot + x_{c})^{\alpha 1} \cdot (x^{2}
```

- **Source transcription:** `(x1 + · · · + xc)α1· (x2`
- **Context:** are of each color, one simply replaces straight counting by weighted counting, and c#cycles(g)is replaced by c)α2 · · · 1+ · · · + x2
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F19. mathematical-expression · PDF p.583 · `high`

$$
f : U \to C
$$

- **Source transcription:** `f : U →C`
- **Context:** of the set of functions f : U →C. Given a function f
- **Transcription note:** clean mathematical typography

### F20. transform · PDF p.583 · `high`

$$
gf by g(f)(u) = f (g(u)).
$$

- **Source transcription:** `gf by g(f)(u) = f (g(u)).`
- **Context:** try of U gives rise in a natural way to a transformation of the set of functions f : U →C. Given a function f (If we think of f as a coloring, then gf is the new coloring that assigns to u the color that f assigned to g(u).)
- **Transcription note:** clean mathematical typography

### F21. equation-or-identity · PDF p.583 · `high`

$$
f(u) = f(gu)
$$

- **Source transcription:** `f(u) = f(gu)`
- **Context:** oring f that equals gf : that is, f(u) = f(gu) for every
- **Transcription note:** clean mathematical typography

### F22. equation-or-identity · PDF p.583 · `low`

$$
f(u) = f(gu) = f(g^{2}u) = \cdot \cdot \cdot
$$

- **Source transcription:** `f(u) = f(gu) = f(g2u) = · · ·`
- **Context:** in the set of C-colorings of U. Such a fixed point is a coloring f that equals gf : that is, f(u) = f(gu) for every means that, given any cycle of g, f must assign the same color to all members of that cycle. It follows that
- **Transcription note:** expression appears truncated

### F23. equation-or-identity · PDF p.583 · `high`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
c = |C|
```

- **Source transcription:** `c = |C|`
- **Context:** c = |C| is the number of colors.
- **Transcription note:** clean mathematical typography

### F24. mathematical-expression · PDF p.583 · `high`

$$
|G|_{g \in G} c^{\#cycles (g)},
$$

- **Source transcription:** `|G|g∈Gc#cycles(g),`
- **Context:** lence) is \sum since an equivalence class of colorings is simply an orbit of one of the colorings in that class.
- **Transcription note:** clean mathematical typography


## Theorems, propositions, and theory statements

### T1. Formula / identity · PDF p.582-583 · `medium`

We can therefore substitute | Fix (a) | / | G | for 1 / | Orbit (a) | in the previous formula, which implies that the number of orbits is ∑ | Fix (a) |. | G | a ∈ A Let us use the notation χ(statement) to stand for 1 if the statement is true and 0 if it is false.

### T2. Lemma · PDF p.582-583 · `medium`

We have just proved what used to be called Burnside’s lemma, but it goes back to cauchy [VI.29] and frobenius [VI.58].

### T3. Theory statement · PDF p.582-583 · `medium`

It states that the total number of orbits equals the average number of fixed points of g, over all transformations g in G.

### T4. Lemma · PDF p.582-583 · `medium`

Applying Burnside’s lemma, we may deduce that the number of different colorings of U (up to G -equivalence) is ∑ c #cycles (g), | G | g ∈ G since an equivalence class of colorings is simply an orbit of one of the colorings in that class.

### T5. Formula / identity · PDF p.582-583 · `medium`

Since p is a prime, there are p - 1 elements of Z p with one cycle (of length p), and one element (the identity permutation) with p cycles (all of length 1).

### T6. Theorem · PDF p.582-583 · `high`

It follows that the number of necklaces is p ((p - 1) · a + 1 · a p) = a + a p - a. p In particular, since this number is necessarily an integer, we get as a bonus a combinatorial proof of fermat’s little theorem [III.58]: that a p - a is always a multiple of p.

### T7. Theorem · PDF p.582-583 · `high`

Perhaps one day there will be an equally nice combinatorial proof of Fermat’s last theorem.

### T8. Theory statement · PDF p.582-583 · `medium`

6.1 The Principle of Inclusion-Exclusion and


## Mathematical concept inventory

- **labeled — labeled** · PDF p.582
- **stabilizer — stabilizer** · PDF p.582
- **Burnside’s lemma — Burnside’s lemma** · PDF p.583
- **functions — 函数** · PDF p.583
- **underlying set — underlying 集合** · PDF p.583
- **colors — colors** · PDF p.583
- **last — last** · PDF p.583
- **cycle-index — cycle-index** · PDF p.583
- **polynomial — 多项式** · PDF p.583
- **orbits — orbits** · PDF p.582

## Expanded source cross-references

### R1. Groups (I.3 §2.1)

- **Chinese title:** Groups
- **Graph node:** `section-article-i-3-some-fundamental-mathematical-definitions-2-1-groups-0aca589`
- **Occurrences:** 1
- **Evidence PDF pages:** 582
> alence? The answer is that there is always a symmetry group [I.3 §2.1] involved, and it leads to a natural equivalence relation. Let the symmetry group be G, and

### R2. Modular Arithmetic (III.58)

- **Chinese title:** 模算术
- **Graph node:** `concept-modular-arithmetic`
- **Occurrences:** 1
- **Evidence PDF pages:** 583
> ger, we get as a bonus a combinatorial proof of fermat’s little theorem [III.58]: that a p - a is always a multiple of p. Perhaps one day there will be an equally

### R3. Chemical Topology (VII.1 §2.3)

- **Chinese title:** Chemical Topology
- **Graph node:** `section-application-chemistry-2-3-chemical-topology-84d8da5`
- **Occurrences:** 1
- **Evidence PDF pages:** 582
> mers was Pólya’s initial motivation (see mathematics and chemistry [VII.1 §2.3]). The main idea is to view unlabeled objects as equiv-


## Verification boundary

Definition sentences, theory statements, and concept markers come from the PDF text layer; formulae are transcribed from math-font and geometric information. Every item retains a PDF page and confidence flag. Complex matrices, fractions, radicals, scripts, and multiline expressions should still be checked against the source PDF.

<!-- MATH-CONTENT:END -->
