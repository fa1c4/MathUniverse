---
id: section-field-enumerative-combinatorics-1-1-enumeration-336266f
lang: en
name: Enumeration
name_other: 枚举
name_cn: 枚举
name_en: Enumeration
kind: section
kind_label: Source section
branch: combinatorics
branch_name: Combinatorics
summary: Within “Enumerative and Algebraic Combinatorics,” this section develops the topic's definitions, questions, examples,
  and conceptual relationships for “Enumeration.” It is indexed as part of Combinatorics and connected to the source hierarchy
  and every explicit cross-reference detected in the book.
summary_cn: 本节围绕“枚举”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“枚举与代数组合”以及组合数学知识体系中的位置。
summary_en: Within “Enumerative and Algebraic Combinatorics,” this section develops the topic's definitions, questions, examples,
  and conceptual relationships for “Enumeration.” It is indexed as part of Combinatorics and connected to the source hierarchy
  and every explicit cross-reference detected in the book.
intuition: ''
objects:
- infinitely
- answer
- legal bracketing
- three
- defined
- tree
- labeled
- simple
- connected
- polynomial-time algorithm
- if
- then
- else
- else if
- is odd, then
- self-avoiding walk
key_ideas: []
questions:
- How many objects are there?
- What is the largest structure satisfying the constraints?
- What does a typical random structure look like?
section: IV.18 §1.1
book_page: 550
book_page_end: 551
pdf_page: 573
pdf_page_end: 574
author: Doron Zeilberger
status: null
status_cn: null
status_en: null
level: 4
value: 1.9200000000000002
color: '#34d399'
keywords:
- 枚举
- Enumeration
- IV.18 §1.1
- 枚举与代数组合
- Enumerative and Algebraic Combinatorics
- infinitely
- answer
- legal bracketing
- three
- defined
- tree
- labeled
- simple
- connected
- polynomial-time algorithm
- if
- then
- else
- else if
- is odd, then
- self-avoiding walk
source_synopsis_en: ''
outline: []
parent: section-field-enumerative-combinatorics-1-introduction-08f6b88
parent_article: field-enumerative-combinatorics
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: f4d15ab956aab1aa91966cb0f0b69a2527e89156d5bc38343a719e7811528412
source_character_count: 5171
content_path: en/combinatorics/section-field-enumerative-combinatorics-1-1-enumeration-336266f.md
relations:
- target: section-field-enumerative-combinatorics-1-introduction-08f6b88
  type: belongs_to
  label: belongs to
  note: Enumeration is a source-section node nested under Introduction.
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: field-computational-complexity
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Enumeration to Computational Complexity (IV.20); 1 occurrence(s) are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 574
  count: 1
  evidence_en:
  - 'came along: computer science. Here one is interested in the computational complexity [IV.20] of algorithms: that is,
    in the number of steps it takes to execute them.'
- target: concept-graphs
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Enumeration to Graphs (III.34); 1 occurrence(s) are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 574
  count: 1
  evidence_en:
  - n vertices, then a n = n n - 2 . (A tree is a connected graph [III.34] without cycles, and it is labeled if the vertices
    have distinct names.)
- target: concept-permutation-groups
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Enumeration to Permutation Groups (III.68); 1 occurrence(s) are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 573
  count: 1
  evidence_en:
  - (ii) Rabbi Levi Ben Gerson. If A n is the set of permutations [III.68] on { 1 , . . . , n } , then a n = n !. (iii) Catalan.
    If A n is the set of legal bracketings with n
- target: field-critical-phenomena
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Enumeration to Probabilistic Models of Critical Phenomena (IV.25); 1 occurrence(s)
    are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 574
  count: 1
  evidence_en:
  - by and large, weighted enumeration of lattice models (see phase transitions and universality [IV.25]). About fifty years
    ago, another important customer
math_content_version: 0.5.0
source_catalog_id: section-field-enumerative-combinatorics-1-1-enumeration-336266f
definition_count: 1
theory_statement_count: 3
formula_count: 28
concept_marker_count: 16
expanded_reference_count: 4
formula_confidence:
  high: 23
  medium: 3
  low: 2
---

# Enumeration

> 中文：**枚举**

## Overview

Within “Enumerative and Algebraic Combinatorics,” this section develops the topic's definitions, questions, examples, and conceptual relationships for “Enumeration.” It is indexed as part of Combinatorics and connected to the source hierarchy and every explicit cross-reference detected in the book.

## Knowledge-map coordinates

- Type: **Source section**
- Branch: **Combinatorics**
- Source location: **IV.18 §1.1**
- Printed page: **550**
- PDF page: **573**
- Author: **Doron Zeilberger**
- Parent article: **Enumerative and Algebraic Combinatorics** / 枚举与代数组合

## Guiding questions

- How many objects are there?
- What is the largest structure satisfying the constraints?
- What does a typical random structure look like?

## Direct connections

- **belongs to** → **Introduction**: Enumeration is a source-section node nested under Introduction.
- **book cross-reference** → **Computational Complexity**: The source explicitly points from Enumeration to Computational Complexity (1 aggregated occurrence).
- **book cross-reference** → **Graphs**: The source explicitly points from Enumeration to Graphs (1 aggregated occurrence).
- **book cross-reference** → **Permutation Groups**: The source explicitly points from Enumeration to Permutation Groups (1 aggregated occurrence).
- **book cross-reference** → **Probabilistic Models of Critical Phenomena**: The source explicitly points from Enumeration to Probabilistic Models of Critical Phenomena (1 aggregated occurrence).

## Provenance and scope

This is an original structural synopsis based on the source hierarchy, page coordinates, and explicit cross-references. It is not a reproduction or paragraph-by-paragraph translation of the book.

<!-- MATH-CONTENT:START -->

# Enumeration: complete mathematical theory card

> 中文: **Enumeration**

## Source and coverage

- **Source location:** IV.18 §1.1
- **Branch:** combinatorics
- **Definition statements:** 1
- **Theory statements:** 3
- **Formulae:** 28
- **Concept markers:** 16
- **Explicit references:** 4

## Rigorous definitions and definitional statements

### D1. answer

- **Chinese term:** answer
- **Evidence:** PDF p.573-574; confidence `medium`

To be precise, given an infinite sequence of sets {A n} ∞ n = 0, where each set A n consists of objects satisfying some combinatorial specifications that depend on the parameter n, answer the question: How many elements does A n have?


## Formulae and mathematical expressions

Formulae are transcribed from the PDF math fonts, script positions, and layout into Markdown LaTeX. Each item retains its Unicode source transcription, page, and confidence; `low` and `medium` items should be checked against the source page. Formula candidates that are incomplete or contain mixed prose are retained as plain-text source fragments instead of being sent to the math renderer.

### F1. mathematical-expression · PDF p.573 · `high`

$$
{A_{n}}^{\infty}
$$

- **Source transcription:** `{An}∞`
- **Context:** the sets in an infinite family. To be precise, given an infinite sequence of sets n=0, where each set An consists of objects satisfying some combinatorial specifications that depend
- **Transcription note:** clean mathematical typography

### F2. mathematical-expression · PDF p.573 · `high`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
|A_{n}|
```

- **Source transcription:** `|An|`
- **Context:** instead of |An|. That is, an will stand for the number
- **Transcription note:** clean mathematical typography

### F3. mathematical-expression · PDF p.573 · `medium`

$$
{1,..., n},
$$

- **Source transcription:** `{1,..., n},`
- **Context:** (i) I Ching. If An is the set of all subsets of {1,..., n},
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F4. equation-or-identity · PDF p.573 · `high`

$$
a_{n} = 2^{n}.
$$

- **Source transcription:** `an = 2n.`
- **Context:** of elements of An. (i) I Ching. If An is the set of all subsets of {1,..., n}, (ii) Rabbi Levi Ben Gerson. If An is the set of permutations [III.68] on {1,..., n}, then an = n!.
- **Transcription note:** clean mathematical typography

### F5. equation-or-identity · PDF p.573 · `high`

$$
{1,..., n}, \text{then} a_{n} = n
$$

- **Source transcription:** `{1,..., n}, then an = n`
- **Context:** then an = 2n. (ii) Rabbi Levi Ben Gerson. If An is the set of permu- (iii) Catalan. If An is the set of legal bracketings with n opening brackets and n closing brackets, then an =
- **Transcription note:** clean mathematical typography

### F6. mathematical-expression · PDF p.573 · `high`

$$
(2n)!/(n + 1)!n
$$

- **Source transcription:** `(2n)!/(n + 1)!n`
- **Context:** (iii) Catalan. If An is the set of legal bracketings with n opening brackets and n closing brackets, then an = n opening brackets and n closing brackets such that at no point in the sequence has the number of closing
- **Transcription note:** clean mathematical typography

### F7. mathematical-expression · PDF p.573 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
[ ][ ] and [ [ ] ].)
```

- **Source transcription:** `[][] and [[]].)`
- **Context:** brackets exceeded the number of opening brackets. For instance, when n = 2 the legal bracketings are (iv) leonardo of pisa [VI.6]. Let An be the set of finite sequences that consist only of 1s and 2s and
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F8. mathematical-expression · PDF p.573 · `high`

$$
n+1
$$

- **Source transcription:** `n+1`
- **Context:** √ n+1 1+
- **Transcription note:** clean mathematical typography

### F9. equation-or-identity · PDF p.573 · `high`

$$
a_{n} =1
$$

- **Source transcription:** `an =1`
- **Context:** 1+ 1- √.
- **Transcription note:** clean mathematical typography

### F10. recurrence · PDF p.573 · `high`

$$
a_{n} =_{k = 0}^{⌊ n/ 2 ⌋} n -k
$$

- **Source transcription:** `an =⌊kn/=20⌋n -k`
- **Context:** (iii) an = Fn+1, where Fn is the sequence defined by the recurrence Fn = Fn-1 + Fn-2, subject to the
- **Transcription note:** clean mathematical typography

### F11. equation-or-identity · PDF p.573 · `high`

$$
|A| =_{a \in A}
$$

- **Source transcription:** `|A| =a∈A`
- **Context:** \sum 1. In words: the number of elements in A is the sum over all elements of A of the constant function 1.
- **Transcription note:** clean mathematical typography

### F12. definition · PDF p.573 · `high`

$$
a_{n} = F_{n + 1}
$$

- **Source transcription:** `an = Fn+1`
- **Context:** (iii) an = Fn+1, where Fn is the sequence defined by
- **Transcription note:** clean mathematical typography

### F13. recurrence · PDF p.573 · `high`

$$
F_{n} = F_{n - 1} + F_{n - 2}
$$

- **Source transcription:** `Fn = Fn-1 + Fn-2`
- **Context:** the recurrence Fn = Fn-1 + Fn-2, subject to the
- **Transcription note:** clean mathematical typography

### F14. recurrence · PDF p.573 · `high`

$$
F_{0} = 0, F_{1} = 1.
$$

- **Source transcription:** `F0 = 0, F1 = 1.`
- **Context:** (iii) an = Fn+1, where Fn is the sequence defined by the recurrence Fn = Fn-1 + Fn-2, subject to the
- **Transcription note:** clean mathematical typography

### F15. equation-or-identity · PDF p.574 · `high`

$$
a_{n} = n^{n - 2}
$$

- **Source transcription:** `an = nn-2`
- **Context:** n vertices, then an = nn-2. (A tree is a connected
- **Transcription note:** clean mathematical typography

### F16. equation-or-identity · PDF p.574 · `high`

$$
a_{n} = 2^{n(n - 1 )/ 2}
$$

- **Source transcription:** `an = 2n(n-1)/2`
- **Context:** vertices, then an = 2n(n-1)/2. (A graph is simple if it
- **Transcription note:** clean mathematical typography

### F17. equation-or-identity · PDF p.574 · `high`

$$
2_{k = 0}^{k(k - 1 )/ 2}
$$

- **Source transcription:** `k=02k(k-1)/2`
- **Context:** ∞ \sum The following tools are indispensable to the enumera- (viii) If An is the set of Latin squares of size n (n × n
- **Transcription note:** clean mathematical typography

### F18. mathematical-expression · PDF p.574 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
n (n \times n
```

- **Source transcription:** `n (n × n`
- **Context:** (viii) If An is the set of Latin squares of size n (n × n
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F19. mathematical-expression · PDF p.574 · `medium`

$$
{1,..., n}
$$

- **Source transcription:** `{1,..., n}`
- **Context:** mutation of {1,..., n}), then not even a good approx-
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F20. equation-or-identity · PDF p.574 · `high`

$$
a_{n} = 2^{n}
$$

- **Source transcription:** `an = 2n`
- **Context:** inputs n and outputs an. For example, an = 2nis
- **Transcription note:** clean mathematical typography

### F21. equation-or-identity · PDF p.574 · `high`

$$
else n = a_{n} 0 = \text{then} 2 \cdot a a\frac{n}{n}_{-} =_{1}, 1,
$$

- **Source transcription:** `else n = an 0 = then 2 · a ann- =1, 1,`
- **Context:** shorthand for the recursive algorithm equals the size of A raised to the power the size of B. {0, 1}, equals 2n. which takes O(n) steps. However, using the algorithm
- **Transcription note:** clean mathematical typography

### F22. mathematical-expression · PDF p.574 · `medium`

$$
{1, 2,..., n}
$$

- **Source transcription:** `{1, 2,..., n}`
- **Context:** which can be viewed as functions from {1, 2,..., n} to
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F23. mathematical-expression · PDF p.574 · `high`

$$
{0, 1}, equals 2^{n}.
$$

- **Source transcription:** `{0, 1}, equals 2n.`
- **Context:** which can be viewed as functions from {1, 2,..., n} to else an = 2 · an-1, which takes O(n) steps. However, using the algorithm 2.2
- **Transcription note:** clean mathematical typography

### F24. equation-or-identity · PDF p.574 · `high`

$$
n = 0 \text{then} a_{n} = 1,
$$

- **Source transcription:** `n = 0 then an = 1,`
- **Context:** which takes O(n) steps. However, using the algorithm 2.2 else if n is odd, then an = 2an-1, If
- **Transcription note:** clean mathematical typography

### F25. equation-or-identity · PDF p.574 · `high`

$$
a_{n} = 2a_{n - 1},
$$

- **Source transcription:** `an = 2an-1,`
- **Context:** else if n is odd, then an = 2an-1,
- **Transcription note:** clean mathematical typography

### F26. equation-or-identity · PDF p.574 · `high`

$$
a_{n} = a\frac{2}{n/}_{2}
$$

- **Source transcription:** `an = a2n/2`
- **Context:** else if n is odd, then an = 2an-1, If takes O(log n) steps, much faster than Wilf demands. and if bnk, the number of elements of Bnk, is “nice” (and
- **Transcription note:** clean mathematical typography

### F27. mathematical-expression · PDF p.574 · `high`

$$
O(c^{n})
$$

- **Source transcription:** `O(cn)`
- **Context:** the best algorithm known is exponential, O(cn), and
- **Transcription note:** clean mathematical typography

### F28. mathematical-expression · PDF p.574 · `high`

$$
x_{i - 1}
$$

- **Source transcription:** `xi-1`
- **Context:** is one of the four neighbors of xi-1 and no two of
- **Transcription note:** clean mathematical typography


## Theorems, propositions, and theory statements

### T1. Theorem · PDF p.573-574 · `high`

1.1 Enumeration The fundamental theorem of enumeration, independently discovered by several anonymous cave dwellers, states that ∑ 1. | A | = a ∈ A In words: the number of elements in A is the sum over all elements of A of the constant function 1.

### T2. Formula / identity · PDF p.573-574 · `medium`

While this formula is still useful after all these years, enumerating specific finite sets is no longer considered IV.

### T3. Formula / identity · PDF p.573-574 · `medium`

Wilf arrived at this definition after he refereed a paper proposing a “formula” for the answer to question (viii), and realized that its “computational complexity” exceeds that of the caveman’s formula of direct counting.


## Mathematical concept inventory

- **infinitely — infinitely** · PDF p.573
- **answer — answer** · PDF p.573
- **legal bracketing — legal bracketing** · PDF p.573
- **three — 三** · PDF p.573
- **defined — defined** · PDF p.573
- **tree — tree** · PDF p.574
- **labeled — labeled** · PDF p.574
- **simple — simple** · PDF p.574
- **connected — connected** · PDF p.574
- **polynomial-time algorithm — polynomial-time 算法** · PDF p.574
- **if — if** · PDF p.574
- **then — then** · PDF p.574
- **else — else** · PDF p.574
- **else if — else if** · PDF p.574
- **is odd, then — 是 odd，then** · PDF p.574
- **self-avoiding walk — self-avoiding walk** · PDF p.574

## Expanded source cross-references

### R1. Graphs (III.34)

- **Chinese title:** 图
- **Graph node:** `concept-graphs`
- **Occurrences:** 1
- **Evidence PDF pages:** 574
> n vertices, then a n = n n - 2. (A tree is a connected graph [III.34] without cycles, and it is labeled if the vertices have distinct names.)

### R2. Permutation Groups (III.68)

- **Chinese title:** 置换群
- **Graph node:** `concept-permutation-groups`
- **Occurrences:** 1
- **Evidence PDF pages:** 573
> (ii) Rabbi Levi Ben Gerson. If A n is the set of permutations [III.68] on {1,..., n}, then a n = n!. (iii) Catalan. If A n is the set of legal bracketings with n

### R3. Computational Complexity (IV.20)

- **Chinese title:** 计算复杂性
- **Graph node:** `field-computational-complexity`
- **Occurrences:** 1
- **Evidence PDF pages:** 574
> came along: computer science. Here one is interested in the computational complexity [IV.20] of algorithms: that is, in the number of steps it takes to execute them.

### R4. Probabilistic Models of Critical Phenomena (IV.25)

- **Chinese title:** 临界现象的概率模型
- **Graph node:** `field-critical-phenomena`
- **Occurrences:** 1
- **Evidence PDF pages:** 574
> by and large, weighted enumeration of lattice models (see phase transitions and universality [IV.25]). About fifty years ago, another important customer


## Verification boundary

Definition sentences, theory statements, and concept markers come from the PDF text layer; formulae are transcribed from math-font and geometric information. Every item retains a PDF page and confidence flag. Complex matrices, fractions, radicals, scripts, and multiline expressions should still be checked against the source PDF.

<!-- MATH-CONTENT:END -->
