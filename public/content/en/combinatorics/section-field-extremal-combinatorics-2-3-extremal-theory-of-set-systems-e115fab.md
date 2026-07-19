---
id: section-field-extremal-combinatorics-2-3-extremal-theory-of-set-systems-e115fab
lang: en
name: Extremal Theory of Set Systems
name_other: 集合系统的极值理论
name_cn: 集合系统的极值理论
name_en: Extremal Theory of Set Systems
kind: section
kind_label: Source section
branch: combinatorics
branch_name: Combinatorics
summary: Within “Extremal and Probabilistic Combinatorics,” this section develops the topic's definitions, questions, examples,
  and conceptual relationships for “Extremal Theory of Set Systems.” It is indexed as part of Combinatorics and connected
  to the source hierarchy and every explicit cross-reference detected in the book.
summary_cn: 本节围绕“集合系统的极值理论”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“极值与概率组合”以及组合数学知识体系中的位置。
summary_en: Within “Extremal and Probabilistic Combinatorics,” this section develops the topic's definitions, questions, examples,
  and conceptual relationships for “Extremal Theory of Set Systems.” It is indexed as part of Combinatorics and connected
  to the source hierarchy and every explicit cross-reference detected in the book.
intuition: ''
objects:
- set systems
- intersecting family
- sumset
- compression
- Cauchy-Davenport theorem
key_ideas: []
questions:
- How many objects are there?
- What is the largest structure satisfying the constraints?
- What does a typical random structure look like?
section: IV.19 §2.3
book_page: 568
book_page_end: 569
pdf_page: 591
pdf_page_end: 592
author: Noga Alon and Michael Krivelevich
status: null
status_cn: null
status_en: null
level: 4
value: 1.9200000000000002
color: '#34d399'
keywords:
- 集合系统的极值理论
- Extremal Theory of Set Systems
- IV.19 §2.3
- 极值与概率组合
- Extremal and Probabilistic Combinatorics
- set systems
- intersecting family
- sumset
- compression
- Cauchy-Davenport theorem
source_synopsis_en: ''
outline: []
parent: section-field-extremal-combinatorics-2-extremal-combinatorics-642f5b2
parent_article: field-extremal-combinatorics
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: c471bcef8550d11582b5dec15eeaba9e43a23c4ba078be0314d665bab61dfd2f
source_character_count: 4863
content_path: en/combinatorics/section-field-extremal-combinatorics-2-3-extremal-theory-of-set-systems-e115fab.md
relations:
- target: section-field-extremal-combinatorics-2-extremal-combinatorics-642f5b2
  type: belongs_to
  label: belongs to
  note: Extremal Theory of Set Systems is a source-section node nested under Extremal Combinatorics.
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
math_content_version: 0.5.0
source_catalog_id: section-field-extremal-combinatorics-2-3-extremal-theory-of-set-systems-e115fab
definition_count: 1
theory_statement_count: 3
formula_count: 16
concept_marker_count: 7
expanded_reference_count: 0
formula_confidence:
  medium: 5
  high: 7
  low: 4
---

# Extremal Theory of Set Systems

> 中文：**集合系统的极值理论**

## Overview

Within “Extremal and Probabilistic Combinatorics,” this section develops the topic's definitions, questions, examples, and conceptual relationships for “Extremal Theory of Set Systems.” It is indexed as part of Combinatorics and connected to the source hierarchy and every explicit cross-reference detected in the book.

## Knowledge-map coordinates

- Type: **Source section**
- Branch: **Combinatorics**
- Source location: **IV.19 §2.3**
- Printed page: **568**
- PDF page: **591**
- Author: **Noga Alon and Michael Krivelevich**
- Parent article: **Extremal and Probabilistic Combinatorics** / 极值与概率组合

## Guiding questions

- How many objects are there?
- What is the largest structure satisfying the constraints?
- What does a typical random structure look like?

## Direct connections

- **belongs to** → **Extremal Combinatorics**: Extremal Theory of Set Systems is a source-section node nested under Extremal Combinatorics.

## Provenance and scope

This is an original structural synopsis based on the source hierarchy, page coordinates, and explicit cross-references. It is not a reproduction or paragraph-by-paragraph translation of the book.

<!-- MATH-CONTENT:START -->

# Extremal Theory of Set Systems: complete mathematical theory card

> 中文: **Extremal Theory of Set Systems**

## Source and coverage

- **Source location:** IV.19 §2.3
- **Branch:** combinatorics
- **Definition statements:** 1
- **Theory statements:** 3
- **Formulae:** 16
- **Concept markers:** 7
- **Explicit references:** 0

## Rigorous definitions and definitional statements

### D1. intersecting family

- **Chinese term:** intersecting family
- **Evidence:** PDF p.591-592; confidence `high`

(To see this, compare a sum that used to involve x i with the corresponding sum that does not involve - x i, and vice versa.) But now, if A is a proper subset of B, then some x i belongs to B and not to A, so ∑ ∑ x i - x i ⩾ x i ⩾ 1. i ∈ B i ∈ A Therefore, the total number of subset sums you can find with any two differing by less than 1 is at most n, by Sperner’s theorem. ⌊ n/ 2 ⌋ A set system is called an intersecting family if any two sets in the system intersect.


## Formulae and mathematical expressions

Formulae are transcribed from the PDF math fonts, script positions, and layout into Markdown LaTeX. Each item retains its Unicode source transcription, page, and confidence; `low` and `medium` items should be checked against the source page. Formula candidates that are incomplete or contain mixed prose are retained as plain-text source fragments instead of being sent to the math renderer.

### F1. mathematical-expression · PDF p.591 · `medium`

$$
{1, 2,..., n}
$$

- **Source transcription:** `{1, 2,..., n}`
- **Context:** of all subsets of the set {1, 2,..., n} of size at most
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F2. mathematical-expression · PDF p.591 · `medium`

$$
n/2
$$

- **Source transcription:** `n/2`
- **Context:** n if n is even and
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F3. mathematical-expression · PDF p.591 · `high`

$$
(n+1)/2
$$

- **Source transcription:** `(n+1)/2`
- **Context:** if n is even and if n is odd.
- **Transcription note:** clean mathematical typography

### F4. mathematical-expression · PDF p.592 · `high`

$$
n-2k+2
$$

- **Source transcription:** `n-2k+2`
- **Context:** colors you can use? It is not difficult to see that n-2k+2
- **Transcription note:** clean mathematical typography

### F5. mathematical-expression · PDF p.592 · `medium`

$$
{1, 2,..., 2k -1}
$$

- **Source transcription:** `{1, 2,..., 2k -1}`
- **Context:** of all subsets of {1, 2,..., 2k -1}, which is clearly an
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F6. mathematical-expression · PDF p.592 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
n -2k +
```

- **Source transcription:** `n -2k +`
- **Context:** largest element is i. There are n -2k + 1 such families,
- **Transcription note:** expression appears truncated

### F7. inequality · PDF p.592 · `high`

$$
x_{i \in B i} -_{i \in A} x_{i} \ge x_{i} \ge 1.
$$

- **Source transcription:** `i∈Bxi -i∈Axi ⩾xi ⩾1.`
- **Context:** \sum been found since, but they are all based on the topolog- Therefore, the total number of subset sums you can topological arguments have become an important part
- **Transcription note:** clean mathematical typography

### F8. definition · PDF p.592 · `medium`

$$
⌊n/2⌋
$$

- **Source transcription:** `⌊n/2⌋`
- **Context:** n, by Sperner’s theorem. 2.4 A set system is called an intersecting family if any two
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F9. inequality · PDF p.592 · `high`

$$
n \ge 2k
$$

- **Source transcription:** `n ⩾2k`
- **Context:** We may assume that n ⩾2k, as otherwise the solution
- **Transcription note:** clean mathematical typography

### F10. mathematical-expression · PDF p.592 · `medium`

$$
nk--11
$$

- **Source transcription:** `nk--11`
- **Context:** Katona. Suppose you arrange the elements randomly flavor, while others are classical problems in number
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F11. definition · PDF p.592 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
{a + b : a \in
```

- **Source transcription:** `{a + b : a ∈`
- **Context:** then the sumset A + B is defined to be {a + b : a ∈
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F12. mathematical-expression · PDF p.592 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
A, b \in B}
```

- **Source transcription:** `A, b ∈B}`
- **Context:**, Therefore, the family itself has size at most (k/n)
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F13. equation-or-identity · PDF p.592 · `high`

$$
A = {1, 3} \text{and} B = {5, 6, 12},
$$

- **Source transcription:** `A = {1, 3} and B = {5, 6, 12},`
- **Context:**, Therefore, the family itself has size at most (k/n)
- **Transcription note:** clean mathematical typography

### F14. equation-or-identity · PDF p.592 · `high`

$$
A + B = {6, 7, 8, 9, 13, 15}
$$

- **Source transcription:** `A + B = {6, 7, 8, 9, 13, 15}`
- **Context:** then A + B = {6, 7, 8, 9, 13, 15}. There are many results
- **Transcription note:** clean mathematical typography

### F15. inequality · PDF p.592 · `high`

$$
n > 2k
$$

- **Source transcription:** `n > 2k`
- **Context:** Let n > 2k be two positive integers. Suppose that you
- **Transcription note:** clean mathematical typography

### F16. mathematical-expression · PDF p.592 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
|A|+|B|-
```

- **Source transcription:** `|A|+|B|-`
- **Context:** is at least the minimum of p and |A|+|B|-1. (Equality
- **Transcription note:** expression appears truncated


## Theorems, propositions, and theory statements

### T1. Theorem · PDF p.591-592 · `high`

(To see this, compare a sum that used to involve x i with the corresponding sum that does not involve - x i, and vice versa.) But now, if A is a proper subset of B, then some x i belongs to B and not to A, so ∑ ∑ x i - x i ⩾ x i ⩾ 1. i ∈ B i ∈ A Therefore, the total number of subset sums you can find with any two differing by less than 1 is at most n, by Sperner’s theorem. ⌊ n/ 2 ⌋ A set system is called an intersecting family if any two sets in the system intersect.

### T2. Conjecture · PDF p.591-592 · `high`

This conjecture was proved by Lovász in 1978.

### T3. Theorem · PDF p.591-592 · `high`

His proof is topological, and uses the Borsuk-Ulam theorem.


## Mathematical concept inventory

- **set sys- — 集合 sys** · PDF p.591
- **tems — tems** · PDF p.591
- **intersecting family — intersecting family** · PDF p.592
- **sumset — sumset** · PDF p.592
- **com- — com** · PDF p.592
- **Cauchy-Davenport theorem — Cauchy-Davenport 定理** · PDF p.592
- **pression — pression** · PDF p.592

## Expanded source cross-references

No explicit bracketed cross-reference was detected in this source interval.

## Verification boundary

Definition sentences, theory statements, and concept markers come from the PDF text layer; formulae are transcribed from math-font and geometric information. Every item retains a PDF page and confidence flag. Complex matrices, fractions, radicals, scripts, and multiline expressions should still be checked against the source PDF.

<!-- MATH-CONTENT:END -->
