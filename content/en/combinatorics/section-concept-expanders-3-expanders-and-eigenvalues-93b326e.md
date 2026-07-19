---
id: section-concept-expanders-3-expanders-and-eigenvalues-93b326e
lang: en
name: Expanders and Eigenvalues
name_other: 扩展图与特征值
name_cn: 扩展图与特征值
name_en: Expanders and Eigenvalues
kind: section
kind_label: Source section
branch: combinatorics
branch_name: Combinatorics
summary: Within “Expanders,” this section develops the topic's definitions, questions, examples, and conceptual relationships
  for “Expanders and Eigenvalues.” It is indexed as part of Combinatorics and connected to the source hierarchy and every
  explicit cross-reference detected in the book.
summary_cn: 本节围绕“扩展图与特征值”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“扩展图”以及组合数学知识体系中的位置。
summary_en: Within “Expanders,” this section develops the topic's definitions, questions, examples, and conceptual relationships
  for “Expanders and Eigenvalues.” It is indexed as part of Combinatorics and connected to the source hierarchy and every
  explicit cross-reference detected in the book.
intuition: ''
objects:
- adjacency matrix
- spectral gaps
- explicit
key_ideas: []
questions:
- How many objects are there?
- What is the largest structure satisfying the constraints?
- What does a typical random structure look like?
section: III.24 §3
book_page: 198
book_page_end: 198
pdf_page: 221
pdf_page_end: 221
author: Avi Wigderson
status: null
status_cn: null
status_en: null
level: 3
value: 2.45
color: '#34d399'
keywords:
- 扩展图与特征值
- Expanders and Eigenvalues
- III.24 §3
- 扩展图
- Expanders
- adjacency matrix
- spectral gaps
- explicit
source_synopsis_en: ''
outline: []
parent: concept-expanders
parent_article: concept-expanders
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: 7e70e4866146cea379f4344c6f5a5d744e8dfe115128e2f9bfe2882fd5abe3a2
source_character_count: 4006
content_path: en/combinatorics/section-concept-expanders-3-expanders-and-eigenvalues-93b326e.md
relations:
- target: concept-expanders
  type: belongs_to
  label: belongs to
  note: Expanders and Eigenvalues is a source-section node nested under Expanders.
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: section-article-i-3-some-fundamental-mathematical-definitions-4-3-eigenvalues-and-eigenvectors-49008f3
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Expanders and Eigenvalues to Eigenvalues and Eigenvectors (I.3 §4.3); 2 occurrence(s)
    are aggregated.
  directed: true
  weight: 0.48
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 221
  count: 2
  evidence_en:
  - and symmetric, and therefore has n real eigenvalues [I.3 §4.3] λ 1 , λ 2 , . . . , λ n , which we name in such a way that
    λ 1 ⩾ λ 2 ⩾ · · · ⩾ λ n . Moreover, eigenvectors
  - that λ 1 ⩾ λ 2 ⩾ · · · ⩾ λ n . Moreover, eigenvectors [I.3 §4.3] with distinct eigenvalues are orthogonal. It turns out
    that these eigenvalues encode a great deal
- target: section-field-computational-complexity-3-the-p-versus-np-question-013dc38
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Expanders and Eigenvalues to The P versus NP Question (IV.20 §3); 1 occurrence(s)
    are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 221
  count: 1
  evidence_en:
  - an exponentially long task. And, indeed, this problem turns out to be co-np complete [IV.20 §§3, 4]. However, we shall
    now describe a closely related property
math_content_version: 0.5.0
source_catalog_id: section-concept-expanders-3-expanders-and-eigenvalues-93b326e
definition_count: 3
theory_statement_count: 4
formula_count: 12
concept_marker_count: 3
expanded_reference_count: 2
formula_confidence:
  medium: 6
  high: 6
---

# Expanders and Eigenvalues

> 中文：**扩展图与特征值**

## Overview

Within “Expanders,” this section develops the topic's definitions, questions, examples, and conceptual relationships for “Expanders and Eigenvalues.” It is indexed as part of Combinatorics and connected to the source hierarchy and every explicit cross-reference detected in the book.

## Knowledge-map coordinates

- Type: **Source section**
- Branch: **Combinatorics**
- Source location: **III.24 §3**
- Printed page: **198**
- PDF page: **221**
- Author: **Avi Wigderson**
- Parent article: **Expanders** / 扩展图

## Guiding questions

- How many objects are there?
- What is the largest structure satisfying the constraints?
- What does a typical random structure look like?

## Direct connections

- **belongs to** → **Expanders**: Expanders and Eigenvalues is a source-section node nested under Expanders.
- **book cross-reference** → **Eigenvalues and Eigenvectors**: The source explicitly points from Expanders and Eigenvalues to Eigenvalues and Eigenvectors (2 aggregated occurrences).
- **book cross-reference** → **The P versus NP Question**: The source explicitly points from Expanders and Eigenvalues to The P versus NP Question (1 aggregated occurrence).

## Provenance and scope

This is an original structural synopsis based on the source hierarchy, page coordinates, and explicit cross-references. It is not a reproduction or paragraph-by-paragraph translation of the book.

<!-- MATH-CONTENT:START -->

# Expanders and Eigenvalues: complete mathematical theory card

> 中文: **Expanders and Eigenvalues**

## Source and coverage

- **Source location:** III.24 §3
- **Branch:** combinatorics
- **Definition statements:** 3
- **Theory statements:** 4
- **Formulae:** 12
- **Concept markers:** 3
- **Explicit references:** 2

## Rigorous definitions and definitional statements

### D1. adjacency matrix

- **Chinese term:** adjacency matrix
- **Evidence:** PDF p.221; confidence `high`

Given a graph G with n vertices, its adjacency matrix A is the n × n matrix where A uv is defined to be 1 if u is joined to v and 0 otherwise.

### D2. spectral gaps

- **Chinese term:** spectral 间隙
- **Evidence:** PDF p.221; confidence `medium`

From this it follows that an infinite family of d -regular graphs is a family of expanders if and only if there is some constant a > 0 such that the spectral gaps d - λ 2 are at least a for every graph in the family.

### D3. Definition 3

- **Chinese term:** Definition 3
- **Evidence:** PDF p.221; confidence `medium`

Another important parameter of a d -regular graph G is the largest absolute value of any eigenvalue apart from λ 1; this parameter is denoted by λ(G).


## Formulae and mathematical expressions

Formulae are transcribed from the PDF math fonts, script positions, and layout into Markdown LaTeX. Each item retains its Unicode source transcription, page, and confidence; `low` and `medium` items should be checked against the source page. Formula candidates that are incomplete or contain mixed prose are retained as plain-text source fragments instead of being sent to the math renderer.

### F1. mathematical-expression · PDF p.221 · `medium`

$$
d|A| |B|/n
$$

- **Source transcription:** `d|A| |B|/n`
- **Context:** of edges from A to B to be about d|A| |B|/n. It can be
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F2. mathematical-expression · PDF p.221 · `medium`

$$
G, E(A, B)
$$

- **Source transcription:** `G, E(A, B)`
- **Context:** graph G, E(A, B) will differ from this expected amount
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F3. mathematical-expression · PDF p.221 · `medium`

$$
\lambda (G)
$$

- **Source transcription:** `λ(G)`
- **Context:** graph G, E(A, B) will differ from this expected amount \int |A| |B|. Therefore, if λ(G) is a small fraction of d, then between any two reasonably large
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F4. mathematical-expression · PDF p.221 · `medium`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
|A| |B|
```

- **Source transcription:** `|A| |B|`
- **Context:** \int by at most λ(G) fraction of d, then between any two reasonably large sets A and B we get roughly the number of edges that
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F5. mathematical-expression · PDF p.221 · `medium`

$$
d -1 -g(n)
$$

- **Source transcription:** `d -1 -g(n)`
- **Context:** √ always at least 2 g that tends to zero as n increases. Friedman proved that almost all d-regular graphs G with n vertices have
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F6. inequality · PDF p.221 · `high`

$$
\lambda _{1} \ge \lambda _{2} \ge \cdot \cdot \cdot \ge \lambda _{n}
$$

- **Source transcription:** `λ1 ⩾λ2 ⩾· · · ⩾λn`
- **Context:** that λ1 ⩾λ2 ⩾· · · ⩾λn. Moreover, eigenvectors
- **Transcription note:** clean mathematical typography

### F7. inequality · PDF p.221 · `high`

$$
\lambda (G) \le 2 d -1 + h(n), \text{where} h(n)
$$

- **Source transcription:** `λ(G) ⩽2d -1 + h(n), where h(n)`
- **Context:** that almost all d-regular graphs G with n vertices have √ a typical d-regular graph comes very close to matching the best possible bound for λ(G). The proof was
- **Transcription note:** clean mathematical typography

### F8. mathematical-expression · PDF p.221 · `medium`

$$
d -1.
$$

- **Source transcription:** `d -1.`
- **Context:** structed, for each d such that d -1 is a prime power, a √ family of d-regular graphs G with λ(G) = 2 Applications of Expanders
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F9. equation-or-identity · PDF p.221 · `high`

$$
\lambda (G) = 2
$$

- **Source transcription:** `λ(G) = 2`
- **Context:** family of d-regular graphs G with λ(G) = 2
- **Transcription note:** clean mathematical typography

### F10. mathematical-expression · PDF p.221 · `high`

$$
(d_{2} -\lambda _{2})
$$

- **Source transcription:** `2(d -λ2)`
- **Context:** More precisely, it can be shown that c lies between \int 2d(d -λ2). From this it follows that an infinite family of d-regular graphs is a family of
- **Transcription note:** clean mathematical typography

### F11. mathematical-expression · PDF p.221 · `high`

$$
2d(d -\lambda _{2})
$$

- **Source transcription:** `2d(d -λ2)`
- **Context:** 2d(d -λ2). From this it follows that
- **Transcription note:** clean mathematical typography

### F12. mathematical-expression · PDF p.221 · `high`

$$
d -\lambda _{2}
$$

- **Source transcription:** `d -λ2`
- **Context:** such that the spectral gaps d -λ2 are at least a for
- **Transcription note:** clean mathematical typography


## Theorems, propositions, and theory statements

### T1. Theory statement · PDF p.221 · `medium`

More precisely, it can be shown that c lies between ∫ 2 (d - λ 2) and 2 d(d - λ 2).

### T2. Theory statement · PDF p.221 · `medium`

If G were random, a small calculation shows that we would expect the number E(A, B) of edges from A to B to be about d | A | | B | /n.

### T3. Theory statement · PDF p.221 · `medium`

It can be shown that, for any two disjoint sets in any d -regular graph G, E(A, B) will differ from this expected amount ∫ by at most λ(G) | A | | B |.

### T4. Theory statement · PDF p.221 · `medium`

This shows that graphs for which λ(G) is small “behave like random graphs.” It is natural to ask how small λ(G) can be in d - regular graphs.


## Mathematical concept inventory

- **adjacency matrix — adjacency matrix** · PDF p.221
- **spectral gaps — spectral 间隙** · PDF p.221
- **explicit — 显式** · PDF p.221

## Expanded source cross-references

### R1. Eigenvalues and Eigenvectors (I.3 §4.3)

- **Chinese title:** Eigenvalues and Eigenvectors
- **Graph node:** `section-article-i-3-some-fundamental-mathematical-definitions-4-3-eigenvalues-and-eigenvectors-49008f3`
- **Occurrences:** 2
- **Evidence PDF pages:** 221
> and symmetric, and therefore has n real eigenvalues [I.3 §4.3] λ 1, λ 2,..., λ n, which we name in such a way that λ 1 ⩾ λ 2 ⩾ · · · ⩾ λ n. Moreover, eigenvectors
> that λ 1 ⩾ λ 2 ⩾ · · · ⩾ λ n. Moreover, eigenvectors [I.3 §4.3] with distinct eigenvalues are orthogonal. It turns out that these eigenvalues encode a great deal

### R2. The P versus NP Question (IV.20 §3)

- **Chinese title:** The P versus NP Question
- **Graph node:** `section-field-computational-complexity-3-the-p-versus-np-question-013dc38`
- **Occurrences:** 1
- **Evidence PDF pages:** 221
> an exponentially long task. And, indeed, this problem turns out to be co-np complete [IV.20 §§3, 4]. However, we shall now describe a closely related property


## Verification boundary

Definition sentences, theory statements, and concept markers come from the PDF text layer; formulae are transcribed from math-font and geometric information. Every item retains a PDF page and confidence flag. Complex matrices, fractions, radicals, scripts, and multiline expressions should still be checked against the source PDF.

<!-- MATH-CONTENT:END -->
