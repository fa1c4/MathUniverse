---
id: section-core-algorithm-4-1-iteration-versus-recursion-8b4adfe
lang: en
name: Iteration versus Recursion
name_other: 迭代与递归
name_cn: 迭代与递归
name_en: Iteration versus Recursion
kind: section
kind_label: Source section
branch: computation
branch_name: Computation, Algorithms & Numerics
summary: Within “Algorithms,” this section develops the topic's definitions, questions, examples, and conceptual relationships
  for “Iteration versus Recursion.” It is indexed as part of Computation, Algorithms & Numerics and connected to the source
  hierarchy and every explicit cross-reference detected in the book.
summary_cn: 本节围绕“迭代与递归”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“算法的发展”以及计算、算法与数值知识体系中的位置。
summary_en: Within “Algorithms,” this section develops the topic's definitions, questions, examples, and conceptual relationships
  for “Iteration versus Recursion.” It is indexed as part of Computation, Algorithms & Numerics and connected to the source
  hierarchy and every explicit cross-reference detected in the book.
intuition: ''
objects:
- The Tower of Hanoi
- The Extended Euclid Algorithm
- Bézout’s lemma
- extended Euclid algorithm
key_ideas: []
questions:
- Is the problem computable?
- How much time and memory does an algorithm require?
- Is the approximation error stable?
section: II.4 §4.1
book_page: 113
book_page_end: 114
pdf_page: 136
pdf_page_end: 137
author: Jean-Luc Chabert
status: null
status_cn: null
status_en: null
level: 4
value: 1.9200000000000002
color: '#8b5cf6'
keywords:
- 迭代与递归
- Iteration versus Recursion
- II.4 §4.1
- 算法的发展
- Algorithms
- The Tower of Hanoi
- The Extended Euclid Algorithm
- Bézout’s lemma
- extended Euclid algorithm
source_synopsis_en: ''
outline: []
parent: section-core-algorithm-4-properties-of-algorithms-0ed51aa
parent_article: history-algorithms
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: 0ee927344fa8e1eb08b6029bd732717e94e45a78115195595eccbd5f06851971
source_character_count: 6084
content_path: en/computation/section-core-algorithm-4-1-iteration-versus-recursion-8b4adfe.md
relations:
- target: section-core-algorithm-4-properties-of-algorithms-0ed51aa
  type: belongs_to
  label: belongs to
  note: Iteration versus Recursion is a source-section node nested under Properties of Algorithms.
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
math_content_version: 0.5.0
source_catalog_id: section-core-algorithm-4-1-iteration-versus-recursion-8b4adfe
definition_count: 1
theory_statement_count: 3
formula_count: 16
concept_marker_count: 5
expanded_reference_count: 0
formula_confidence:
  medium: 4
  high: 9
  low: 3
---

# Iteration versus Recursion

> 中文：**迭代与递归**

## Overview

Within “Algorithms,” this section develops the topic's definitions, questions, examples, and conceptual relationships for “Iteration versus Recursion.” It is indexed as part of Computation, Algorithms & Numerics and connected to the source hierarchy and every explicit cross-reference detected in the book.

## Knowledge-map coordinates

- Type: **Source section**
- Branch: **Computation, Algorithms & Numerics**
- Source location: **II.4 §4.1**
- Printed page: **113**
- PDF page: **136**
- Author: **Jean-Luc Chabert**
- Parent article: **Algorithms** / 算法的发展

## Guiding questions

- Is the problem computable?
- How much time and memory does an algorithm require?
- Is the approximation error stable?

## Direct connections

- **belongs to** → **Properties of Algorithms**: Iteration versus Recursion is a source-section node nested under Properties of Algorithms.

## Provenance and scope

This is an original structural synopsis based on the source hierarchy, page coordinates, and explicit cross-references. It is not a reproduction or paragraph-by-paragraph translation of the book.

<!-- MATH-CONTENT:START -->

# Iteration versus Recursion: complete mathematical theory card

> 中文: **Iteration versus Recursion**

## Source and coverage

- **Source location:** II.4 §4.1
- **Branch:** computation
- **Definition statements:** 1
- **Theory statements:** 3
- **Formulae:** 16
- **Concept markers:** 5
- **Explicit references:** 0

## Rigorous definitions and definitional statements

### D1. Definition 1

- **Chinese term:** Definition 1
- **Evidence:** PDF p.136-137; confidence `medium`

The first is iteration : one computes the first terms, then one obtains succeeding terms by means of a recurrence formula.


## Formulae and mathematical expressions

Formulae are transcribed from the PDF math fonts, script positions, and layout into Markdown LaTeX. Each item retains its Unicode source transcription, page, and confidence; `low` and `medium` items should be checked against the source page. Formula candidates that are incomplete or contain mixed prose are retained as plain-text source fragments instead of being sent to the math renderer.

### F1. mathematical-expression · PDF p.136 · `medium`

$$
1 \cdot 2 \cdot
$$

- **Source transcription:** `1 · 2 ·`
- **Context:** two different ways of carrying out the computation. n -1 disks. Here is a procedure H(n) for n disks: move = The Tower of Hanoi
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F2. mathematical-expression · PDF p.136 · `medium`

$$
H(n-1)
$$

- **Source transcription:** `H(n-1)`
- **Context:** know a procedure H(n-1) that solves the problem for
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F3. definition · PDF p.137 · `high`

$$
(u^{\\text{prime}}, v^{\\text{prime}})
$$

- **Source transcription:** `(u′, v′)`
- **Context:** II. The Origins of Modern Mathematics can be defined using recursion. Suppose we can find a d. Since a = qb + r, we can substitute r = a -qb into this equation and deduce that d = u′b + v′(a -qb) =
- **Transcription note:** clean mathematical typography

### F4. definition · PDF p.137 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
u^{′}b+v^{′}r =
```

- **Source transcription:** `u′b+v′r =`
- **Context:** II. The Origins of Modern Mathematics can be defined using recursion. Suppose we can find a d. Since a = qb + r, we can substitute r = a -qb into this equation and deduce that d = u′b + v′(a -qb) =
- **Transcription note:** expression appears truncated

### F5. equation-or-identity · PDF p.137 · `high`

$$
a = qb + r
$$

- **Source transcription:** `a = qb + r`
- **Context:** d. Since a = qb + r, we can substitute r = a -qb into
- **Transcription note:** clean mathematical typography

### F6. equation-or-identity · PDF p.137 · `high`

$$
r = a -qb
$$

- **Source transcription:** `r = a -qb`
- **Context:** d. Since a = qb + r, we can substitute r = a -qb into
- **Transcription note:** clean mathematical typography

### F7. equation-or-identity · PDF p.137 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
v_{′}a+(u_{′}-v_{′}q)b d = u^{′}b + v^{′}(a -qb) =
```

- **Source transcription:** `v′a+(u′-v′q)b d = u′b + v′(a -qb) =`
- **Context:** pair (u′, v′) that works for b and r: that is, u′b+v′r = d. Since a = qb + r, we can substitute r = a -qb into we have ua + vb = d. Since a pair (u, v) that works for a and b can be easily calculated from a pair (u′, v′)
- **Transcription note:** expression appears truncated

### F8. equation-or-identity · PDF p.137 · `high`

$$
u = v^{\\text{prime}}\text{and} v = u^{\\text{prime}}-v^{\\text{prime}}q,
$$

- **Source transcription:** `u = v′and v = u′-v′q,`
- **Context:** pair (u′, v′) that works for b and r: that is, u′b+v′r = d. Since a = qb + r, we can substitute r = a -qb into we have ua + vb = d. Since a pair (u, v) that works for a and b can be easily calculated from a pair (u′, v′)
- **Transcription note:** clean mathematical typography

### F9. equation-or-identity · PDF p.137 · `high`

$$
ua + vb = d
$$

- **Source transcription:** `ua + vb = d`
- **Context:** we have ua + vb = d. Since a pair (u, v) that works
- **Transcription note:** clean mathematical typography

### F10. equation-or-identity · PDF p.137 · `high`

$$
H_{AB} (n) = H_{AC} (n -1)H_{AB} (1)H_{BC} (n -1).
$$

- **Source transcription:** `HAB(n) = HAC(n -1)HAB(1)HBC(n -1).`
- **Context:** rules, then we can represent this recursion symbolically as Thus, HAB(n) is deduced from HAC(n-1) and HBC(n- 1), which are clearly equivalent to HAB(n -1). Since
- **Transcription note:** clean mathematical typography

### F11. mathematical-expression · PDF p.137 · `medium`

$$
(n-1)
$$

- **Source transcription:** `(n-1)`
- **Context:** Thus, HAB(n) is deduced from HAC(n-1) and HBC(n-
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F12. equation-or-identity · PDF p.137 · `high`

$$
b+0r = d
$$

- **Source transcription:** `b+0r = d`
- **Context:** r = 0, in which case we know that 1b+0r = d. Once we
- **Transcription note:** clean mathematical typography

### F13. inequality · PDF p.137 · `high`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
\le r < b
```

- **Source transcription:** `⩽r < b`
- **Context:** can write a = qb + r with 0 ⩽r < b. The algo-
- **Transcription note:** clean mathematical typography

### F14. equation-or-identity · PDF p.137 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
(a, b) =
```

- **Source transcription:** `(a, b) =`
- **Context:** rithm depended on the observation that gcd(a, b) =
- **Transcription note:** expression appears truncated

### F15. mathematical-expression · PDF p.137 · `medium`

$$
(a, 0).
$$

- **Source transcription:** `(a, 0).`
- **Context:** which stops when we reach a pair of the form (a, 0).
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F16. equation-or-identity · PDF p.137 · `high`

$$
ua + vb = d = \gcd(a, b).
$$

- **Source transcription:** `ua + vb = d = gcd(a, b).`
- **Context:** tive integers (a, b) there exist (not necessarily positive) integers u and v such that How can we obtain such integers u and v? The answer is given by the extended Euclid algorithm, which again
- **Transcription note:** clean mathematical typography


## Theorems, propositions, and theory statements

### T1. Formula / identity · PDF p.136-137 · `medium`

The first is iteration : one computes the first terms, then one obtains succeeding terms by means of a recurrence formula.

### T2. Lemma · PDF p.136-137 · `medium`

An important extension of Euclid’s algorithm is Bé- zout’s lemma, which states that for any pair of positive integers (a, b) there exist (not necessarily positive) integers u and v such that ua + vb = d = gcd (a, b).

### T3. Lemma · PDF p.136-137 · `medium`

Notice, incidentally, that the fact that this procedure exists is a proof of Bézout’s lemma.


## Mathematical concept inventory

- **The Tower of Hanoi — Hanoi的Tower** · PDF p.136
- **The Extended Euclid Algorithm — Extended Euclid 算法** · PDF p.137
- **Bé- — Bé** · PDF p.137
- **zout’s lemma — zout’s lemma** · PDF p.137
- **extended Euclid algorithm — extended Euclid 算法** · PDF p.137

## Expanded source cross-references

No explicit bracketed cross-reference was detected in this source interval.

## Verification boundary

Definition sentences, theory statements, and concept markers come from the PDF text layer; formulae are transcribed from math-font and geometric information. Every item retains a PDF page and confidence flag. Complex matrices, fractions, radicals, scripts, and multiline expressions should still be checked against the source PDF.

<!-- MATH-CONTENT:END -->
