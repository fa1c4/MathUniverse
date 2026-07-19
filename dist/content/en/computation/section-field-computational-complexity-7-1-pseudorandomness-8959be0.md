---
id: section-field-computational-complexity-7-1-pseudorandomness-8959be0
lang: en
name: Pseudorandomness
name_other: 伪随机性
name_cn: 伪随机性
name_en: Pseudorandomness
kind: section
kind_label: Source section
branch: computation
branch_name: Computation, Algorithms & Numerics
summary: Within “Computational Complexity,” this section develops the topic's definitions, questions, examples, and conceptual
  relationships for “Pseudorandomness.” It is indexed as part of Computation, Algorithms & Numerics and connected to the source
  hierarchy and every explicit cross-reference detected in the book.
summary_cn: 本节围绕“伪随机性”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“计算复杂性”以及计算、算法与数值知识体系中的位置。
summary_en: Within “Computational Complexity,” this section develops the topic's definitions, questions, examples, and conceptual
  relationships for “Pseudorandomness.” It is indexed as part of Computation, Algorithms & Numerics and connected to the source
  hierarchy and every explicit cross-reference detected in the book.
intuition: ''
objects:
- uniform
- computationally indistinguishable
- statistically close
- 'no'
- pseudorandom
- pseudorandom generator
- seed
- stretch measure
- Hardness versus Randomness
- functions
- hardness
- pseudorandom functions can be
- constructed given any pseudorandom generator
- derandomized
- pseudorandom
- all
- privacy
- resilience
- protocols
- any
- Pseudorandom Functions
- every functionality can be securely implemented
key_ideas: []
questions:
- Is the problem computable?
- How much time and memory does an algorithm require?
- Is the approximation error stable?
section: IV.20 §7.1
book_page: 600
book_page_end: 601
pdf_page: 623
pdf_page_end: 624
author: Oded Goldreich and Avi Wigderson
status: null
status_cn: null
status_en: null
level: 4
value: 1.9200000000000002
color: '#8b5cf6'
keywords:
- 伪随机性
- Pseudorandomness
- IV.20 §7.1
- 计算复杂性
- Computational Complexity
- uniform
- computationally indistinguishable
- statistically close
- 'no'
- pseudorandom
- pseudorandom generator
- seed
- stretch measure
- Hardness versus Randomness
- functions
- hardness
- pseudorandom functions can be
- constructed given any pseudorandom generator
- derandomized
- pseudorandom
- all
- privacy
- resilience
- protocols
- any
- Pseudorandom Functions
- every functionality can be securely implemented
source_synopsis_en: ''
outline: []
parent: section-field-computational-complexity-7-the-bright-side-of-hardness-dfa54c5
parent_article: field-computational-complexity
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: 577649e183b8157d3dd45284700094daa1d59ecaab39dbf62958634a974c956e
source_character_count: 6935
content_path: en/computation/section-field-computational-complexity-7-1-pseudorandomness-8959be0.md
relations:
- target: section-field-computational-complexity-7-the-bright-side-of-hardness-dfa54c5
  type: belongs_to
  label: belongs to
  note: Pseudorandomness is a source-section node nested under The Bright Side of Hardness.
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
math_content_version: 0.5.0
source_catalog_id: section-field-computational-complexity-7-1-pseudorandomness-8959be0
definition_count: 6
theory_statement_count: 3
formula_count: 12
concept_marker_count: 24
expanded_reference_count: 0
formula_confidence:
  low: 4
  high: 8
---

# Pseudorandomness

> 中文：**伪随机性**

## Overview

Within “Computational Complexity,” this section develops the topic's definitions, questions, examples, and conceptual relationships for “Pseudorandomness.” It is indexed as part of Computation, Algorithms & Numerics and connected to the source hierarchy and every explicit cross-reference detected in the book.

## Knowledge-map coordinates

- Type: **Source section**
- Branch: **Computation, Algorithms & Numerics**
- Source location: **IV.20 §7.1**
- Printed page: **600**
- PDF page: **623**
- Author: **Oded Goldreich and Avi Wigderson**
- Parent article: **Computational Complexity** / 计算复杂性

## Guiding questions

- Is the problem computable?
- How much time and memory does an algorithm require?
- Is the approximation error stable?

## Direct connections

- **belongs to** → **The Bright Side of Hardness**: Pseudorandomness is a source-section node nested under The Bright Side of Hardness.

## Provenance and scope

This is an original structural synopsis based on the source hierarchy, page coordinates, and explicit cross-references. It is not a reproduction or paragraph-by-paragraph translation of the book.

<!-- MATH-CONTENT:START -->

# Pseudorandomness: complete mathematical theory card

> 中文: **Pseudorandomness**

## Source and coverage

- **Source location:** IV.20 §7.1
- **Branch:** computation
- **Definition statements:** 6
- **Theory statements:** 3
- **Formulae:** 12
- **Concept markers:** 24
- **Explicit references:** 0

## Rigorous definitions and definitional statements

### D1. random

- **Chinese term:** 随机
- **Evidence:** PDF p.623-624; confidence `medium`

When should we say that a mathematical or physical object behaves randomly?

### D2. pseudorandom

- **Chinese term:** pseudorandom
- **Evidence:** PDF p.623-624; confidence `medium`

In that case, we say that P n is pseudorandom.

### D3. pseudorandom generator

- **Chinese term:** pseudorandom generator
- **Evidence:** PDF p.623-624; confidence `high`

If this distribution is pseudorandom, then φ is called a pseudorandom generator.

### D4. stretch measure

- **Chinese term:** stretch measure
- **Evidence:** PDF p.623-624; confidence `high`

The random string x is called the seed, and if the generator stretches m -bit long seeds into strings of length n = ℓ(m), then we call the function ℓ the stretch measure of the generator.

### D5. pseudorandom generator

- **Chinese term:** pseudorandom generator
- **Evidence:** PDF p.623-624; confidence `medium`

Pseudorandom generators exist if and only if one-way functions exist.

### D6. all

- **Chinese term:** 所有
- **Evidence:** PDF p.623-624; confidence `medium`

But this means we can compute f (x) deterministically and efficiently by taking a majority vote!


## Formulae and mathematical expressions

Formulae are transcribed from the PDF math fonts, script positions, and layout into Markdown LaTeX. Each item retains its Unicode source transcription, page, and confidence; `low` and `medium` items should be checked against the source page. Formula candidates that are incomplete or contain mixed prose are retained as plain-text source fragments instead of being sent to the math renderer.

### F1. probability · PDF p.623 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
f(x) =
```

- **Source transcription:** `f(x) =`
- **Context:** one of the probability that f(x) = 1 when x is chosen
- **Transcription note:** expression appears truncated

### F2. probability · PDF p.623 · `high`

$$
P_{n}(x)
$$

- **Source transcription:** `Pn(x)`
- **Context:** with probability Pn(x), and the other of the probability
- **Transcription note:** clean mathematical typography

### F3. equation-or-identity · PDF p.623 · `high`

$$
n = ℓ(m)
$$

- **Source transcription:** `n = ℓ(m)`
- **Context:** long seeds into strings of length n = ℓ(m), then we call
- **Transcription note:** clean mathematical typography

### F4. mathematical-expression · PDF p.623 · `high`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
\to {_{n}0, 1}
```

- **Source transcription:** `n →{0, 1}`
- **Context:** function f : In →{0, 1} and consider two experiments:
- **Transcription note:** clean mathematical typography

### F5. mathematical-expression · PDF p.623 · `high`

$$
p_{1}(E) \approx p_{2}(E)
$$

- **Source transcription:** `p1(E) ≈p2(E)`
- **Context:** they assign roughly the same probabilities: that is, if p1(E) ≈p2(E)
- **Transcription note:** clean mathematical typography

### F6. mathematical-expression · PDF p.624 · `high`

$$
: I_{n} \to {0, 1}
$$

- **Source transcription:** `: In →{0, 1}`
- **Context:** that every functionality can be securely implemented. any c > 1. Cryptography
- **Transcription note:** clean mathematical typography

### F7. equation-or-identity · PDF p.624 · `high`

$$
BPP = P
$$

- **Source transcription:** `BPP = P`
- **Context:** BPP = P? The theory has developed to give essen-
- **Transcription note:** clean mathematical typography

### F8. inequality · PDF p.624 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
) > 2^{ϵn} ,
```

- **Source transcription:** `) > 2ϵn,`
- **Context:** Theorem. If, for some constant ϵ > 0, S(SAT) > 2ϵn,
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F9. inequality · PDF p.624 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
ϵ > 0, S(
```

- **Source transcription:** `ϵ > 0, S(`
- **Context:** Theorem. If, for some constant ϵ > 0, S(SAT) > 2ϵn,
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F10. equation-or-identity · PDF p.624 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
ℓ(m) =
```

- **Source transcription:** `ℓ(m) =`
- **Context:** 15. In other words, if you can achieve a stretch measure ℓ(m) =
- **Transcription note:** expression appears truncated

### F11. equation-or-identity · PDF p.624 · `high`

$$
ℓ(m) = m^{c}
$$

- **Source transcription:** `ℓ(m) = mc`
- **Context:** m + 1, then you can also achieve a stretch measure of ℓ(m) = mcfor
- **Transcription note:** clean mathematical typography

### F12. inequality · PDF p.624 · `high`

$$
c > 1.
$$

- **Source transcription:** `c > 1.`
- **Context:** m + 1, then you can also achieve a stretch measure of ℓ(m) = mcfor that every functionality can be securely implemented. : In →{0, 1} that is computationally Cryptography
- **Transcription note:** clean mathematical typography


## Theorems, propositions, and theory statements

### T1. Theorem · PDF p.623-624 · `high`

Computational Complexity Theorem.

### T2. Theorem · PDF p.623-624 · `high`

15 This theorem converts computational difficulty, or hardness, into pseudorandomness, and vice versa.

### T3. Theorem · PDF p.623-624 · `high`

More generally, we have the following theorem.


## Mathematical concept inventory

- **uniform — uniform** · PDF p.623
- **computationally indistinguishable — computationally indistinguishable** · PDF p.623
- **statistically close — statistically close** · PDF p.623
- **no — no** · PDF p.623
- **pseudorandom — pseudorandom** · PDF p.623
- **pseudorandom generator — pseudorandom generator** · PDF p.623
- **seed — seed** · PDF p.623
- **stretch measure — stretch measure** · PDF p.623
- **Hardness versus Randomness — Hardness与Randomness的比较** · PDF p.623
- **functions — 函数** · PDF p.624
- **hardness — hardness** · PDF p.624
- **pseudorandom functions can be — pseudorandom 函数能够 be** · PDF p.624
- **constructed given any pseudorandom generator — constructed given any pseudorandom generator** · PDF p.624
- **derandomized — derandomized** · PDF p.624
- **pseudo- — pseudo** · PDF p.624
- **random — 随机** · PDF p.624
- **all — 所有** · PDF p.624
- **pri- — pri** · PDF p.624
- **vacy — vacy** · PDF p.624
- **resilience — resilience** · PDF p.624
- **protocols — protocols** · PDF p.624
- **any — any** · PDF p.624
- **Pseudorandom Functions — Pseudorandom 函数** · PDF p.624
- **every functionality can be securely implemented — every functionality 能够 be securely implemented** · PDF p.624

## Expanded source cross-references

No explicit bracketed cross-reference was detected in this source interval.

## Verification boundary

Definition sentences, theory statements, and concept markers come from the PDF text layer; formulae are transcribed from math-font and geometric information. Every item retains a PDF page and confidence flag. Complex matrices, fractions, radicals, scripts, and multiline expressions should still be checked against the source PDF.

<!-- MATH-CONTENT:END -->
