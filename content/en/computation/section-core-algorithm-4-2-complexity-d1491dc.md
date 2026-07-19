---
id: section-core-algorithm-4-2-complexity-d1491dc
lang: en
name: Complexity
name_other: 复杂性
name_cn: 复杂性
name_en: Complexity
kind: section
kind_label: Source section
branch: computation
branch_name: Computation, Algorithms & Numerics
summary: Within “Algorithms,” this section develops the topic's definitions, questions, examples, and conceptual relationships
  for “Complexity.” It is indexed as part of Computation, Algorithms & Numerics and connected to the source hierarchy and
  every explicit cross-reference detected in the book.
summary_cn: 本节围绕“复杂性”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“算法的发展”以及计算、算法与数值知识体系中的位置。
summary_en: Within “Algorithms,” this section develops the topic's definitions, questions, examples, and conceptual relationships
  for “Complexity.” It is indexed as part of Computation, Algorithms & Numerics and connected to the source hierarchy and
  every explicit cross-reference detected in the book.
intuition: ''
objects:
- complexity
- time complexity
- space complexity
- Complexity theory
- The Complexity of Euclid’s Algorithm
- randomness
- quantum algorithm
- pseudorandom
key_ideas: []
questions:
- Is the problem computable?
- How much time and memory does an algorithm require?
- Is the approximation error stable?
section: II.4 §4.2
book_page: 114
book_page_end: 115
pdf_page: 137
pdf_page_end: 138
author: Jean-Luc Chabert
status: null
status_cn: null
status_en: null
level: 4
value: 1.9200000000000002
color: '#8b5cf6'
keywords:
- 复杂性
- Complexity
- II.4 §4.2
- 算法的发展
- Algorithms
- complexity
- time complexity
- space complexity
- Complexity theory
- The Complexity of Euclid’s Algorithm
- randomness
- quantum algorithm
- pseudorandom
source_synopsis_en: ''
outline: []
parent: section-core-algorithm-4-properties-of-algorithms-0ed51aa
parent_article: history-algorithms
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: 5d7a30037705779b5c9a0fad4809426c3a0d4c6509d7eed24dc0a2616e8d5828
source_character_count: 4239
content_path: en/computation/section-core-algorithm-4-2-complexity-d1491dc.md
relations:
- target: section-core-algorithm-4-properties-of-algorithms-0ed51aa
  type: belongs_to
  label: belongs to
  note: Complexity is a source-section node nested under Properties of Algorithms.
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: field-computational-complexity
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Complexity to Computational Complexity (IV.20); 1 occurrence(s) are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 137
  count: 1
  evidence_en:
  - out various tasks. It is discussed in detail in computational complexity [IV.20]—here we shall give a hint of it by examining
    the complexity of one algorithm.
math_content_version: 0.5.0
source_catalog_id: section-core-algorithm-4-2-complexity-d1491dc
definition_count: 0
theory_statement_count: 1
formula_count: 15
concept_marker_count: 8
expanded_reference_count: 1
formula_confidence:
  high: 9
  low: 6
---

# Complexity

> 中文：**复杂性**

## Overview

Within “Algorithms,” this section develops the topic's definitions, questions, examples, and conceptual relationships for “Complexity.” It is indexed as part of Computation, Algorithms & Numerics and connected to the source hierarchy and every explicit cross-reference detected in the book.

## Knowledge-map coordinates

- Type: **Source section**
- Branch: **Computation, Algorithms & Numerics**
- Source location: **II.4 §4.2**
- Printed page: **114**
- PDF page: **137**
- Author: **Jean-Luc Chabert**
- Parent article: **Algorithms** / 算法的发展

## Guiding questions

- Is the problem computable?
- How much time and memory does an algorithm require?
- Is the approximation error stable?

## Direct connections

- **belongs to** → **Properties of Algorithms**: Complexity is a source-section node nested under Properties of Algorithms.
- **book cross-reference** → **Computational Complexity**: The source explicitly points from Complexity to Computational Complexity (1 aggregated occurrence).

## Provenance and scope

This is an original structural synopsis based on the source hierarchy, page coordinates, and explicit cross-references. It is not a reproduction or paragraph-by-paragraph translation of the book.

<!-- MATH-CONTENT:START -->

# Complexity: complete mathematical theory card

> 中文: **Complexity**

## Source and coverage

- **Source location:** II.4 §4.2
- **Branch:** computation
- **Definition statements:** 0
- **Theory statements:** 1
- **Formulae:** 15
- **Concept markers:** 8
- **Explicit references:** 1

## Rigorous definitions and definitional statements

No explicit definition sentence was detected in this source interval; use the theory statements and formulae below.

## Formulae and mathematical expressions

Formulae are transcribed from the PDF math fonts, script positions, and layout into Markdown LaTeX. Each item retains its Unicode source transcription, page, and confidence; `low` and `medium` items should be checked against the source page. Formula candidates that are incomplete or contain mixed prose are retained as plain-text source fragments instead of being sent to the math renderer.

### F1. inequality · PDF p.137 · `high`

$$
< b \le a
$$

- **Source transcription:** `< b ⩽a`
- **Context:** is that if 0 < b ⩽a, then the remainder in the divi-
- **Transcription note:** clean mathematical typography

### F2. inequality · PDF p.137 · `high`

$$
b \ge a/
$$

- **Source transcription:** `b ⩾a/`
- **Context:** if b ⩾a/2 then the remainder is a -b, which is at
- **Transcription note:** clean mathematical typography

### F3. inequality · PDF p.137 · `high`

$$
b \le a/
$$

- **Source transcription:** `b ⩽a/`
- **Context:** most a/2, whereas if b ⩽a/2 then we know that the
- **Transcription note:** clean mathematical typography

### F4. equation-or-identity · PDF p.138 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
= 5 \times 38 -9 \times
```

- **Source transcription:** `= 5 × 38 -9 ×`
- **Context:** Rearranging this, we find that 1 = 5 × 38 -9 × 21, and
- **Transcription note:** expression appears truncated

### F5. equation-or-identity · PDF p.138 · `high`

$$
ua + vb = d
$$

- **Source transcription:** `ua + vb = d`
- **Context:** such that ua + vb = d. However, a closer look at it
- **Transcription note:** clean mathematical typography

### F6. equation-or-identity · PDF p.138 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
f (n) =
```

- **Source transcription:** `f (n) =`
- **Context:** between 1030and 1031have f (n) = 0. There does not
- **Transcription note:** expression appears truncated

### F7. equation-or-identity · PDF p.138 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
a = 38, b =
```

- **Source transcription:** `a = 38, b =`
- **Context:** set a = 38, b = 21, and find integers u and v such that
- **Transcription note:** expression appears truncated

### F8. equation-or-identity · PDF p.138 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
38u + 21v =
```

- **Source transcription:** `38u + 21v =`
- **Context:** 38u + 21v = 1. We begin by writing down the first step
- **Transcription note:** expression appears truncated

### F9. equation-or-identity · PDF p.138 · `high`

$$
38 = 1 \times 21 + 17.
$$

- **Source transcription:** `38 = 1 × 21 + 17.`
- **Context:** as there are so many numbers between 1030and 1031. However, if one chooses a random sample of 10 000 numbers between 1030and 1031and does the calcula- This tells us that 17 = 38 -21. Now we write down the
- **Transcription note:** clean mathematical typography

### F10. equation-or-identity · PDF p.138 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
= 38 -
```

- **Source transcription:** `= 38 -`
- **Context:** This tells us that 17 = 38 -21. Now we write down the
- **Transcription note:** expression appears truncated

### F11. equation-or-identity · PDF p.138 · `high`

$$
21 = 1 \times 17 + 4.
$$

- **Source transcription:** `21 = 1 × 17 + 4.`
- **Context:** second step: the proportion of those numbers with f (n) = 0 will be roughly the same as the proportion of all numbers in We know how to write 17 in terms of 38 and 21, so let
- **Transcription note:** clean mathematical typography

### F12. probability · PDF p.138 · `high`

$$
21 = 1 \times (38 -21) + 4.
$$

- **Source transcription:** `21 = 1 × (38 -21) + 4.`
- **Context:** absolute certainty but instead are satisfied with a very small error probability, then you can achieve your goal with much more modest computational resources. Rearranging this, we discover that 4 = 2×21-38. Now
- **Transcription note:** clean mathematical typography

### F13. equation-or-identity · PDF p.138 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
= 2\times 21-
```

- **Source transcription:** `= 2×21-`
- **Context:** Rearranging this, we discover that 4 = 2×21-38. Now
- **Transcription note:** expression appears truncated

### F14. equation-or-identity · PDF p.138 · `high`

$$
17 = 4 \times 4 + 1.
$$

- **Source transcription:** `17 = 4 × 4 + 1.`
- **Context:** we write down the third step of Euclid’s algorithm: 5.1.1 How, though, does one use a deterministic computer to We know how to write 17 and 4 in terms of 38 and 21,
- **Transcription note:** clean mathematical typography

### F15. equation-or-identity · PDF p.138 · `high`

$$
38 -21 = 4 \times (2 \times 21 -38) + 1.
$$

- **Source transcription:** `38 -21 = 4 × (2 × 21 -38) + 1.`
- **Context:** so let us substitute again: 1031? The answer is that one does not in fact need to: it is almost always good enough to make a pseudorandom Modern Aspects of Algorithms
- **Transcription note:** clean mathematical typography


## Theorems, propositions, and theory statements

### T1. Theory statement · PDF p.137-138 · `medium`

This implies that the number of divisions needed is never more than log φ a + 1, where φ is the golden ratio.


## Mathematical concept inventory

- **complexity — 复杂性** · PDF p.137
- **time complexity — time 复杂性** · PDF p.137
- **space complexity — 空间复杂性** · PDF p.137
- **Complexity theory — 复杂性理论** · PDF p.137
- **The Complexity of Euclid’s Algorithm — 欧几里得的算法的复杂性** · PDF p.137
- **randomness — randomness** · PDF p.138
- **quantum algorithm — 量子算法** · PDF p.138
- **pseudorandom — pseudorandom** · PDF p.138

## Expanded source cross-references

### R1. Computational Complexity (IV.20)

- **Chinese title:** 计算复杂性
- **Graph node:** `field-computational-complexity`
- **Occurrences:** 1
- **Evidence PDF pages:** 137
> out various tasks. It is discussed in detail in computational complexity [IV.20]—here we shall give a hint of it by examining the complexity of one algorithm.


## Verification boundary

Definition sentences, theory statements, and concept markers come from the PDF text layer; formulae are transcribed from math-font and geometric information. Every item retains a PDF page and confidence flag. Complex matrices, fractions, radicals, scripts, and multiline expressions should still be checked against the source PDF.

<!-- MATH-CONTENT:END -->
