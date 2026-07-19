---
id: section-article-i-3-some-fundamental-mathematical-definitions-5-2-continuity-64b0827
lang: en
name: Continuity
name_other: 连续性
name_cn: 连续性
name_en: Continuity
kind: section
kind_label: Source section
branch: analysis
branch_name: Analysis
summary: Within “Some Fundamental Mathematical Definitions,” this section develops the topic's definitions, questions, examples,
  and conceptual relationships for “Continuity.” It is indexed as part of Analysis and connected to the source hierarchy and
  every explicit cross-reference detected in the book.
summary_cn: 本节围绕“连续性”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“若干基础数学定义”以及分析知识体系中的位置。
summary_en: Within “Some Fundamental Mathematical Definitions,” this section develops the topic's definitions, questions,
  examples, and conceptual relationships for “Continuity.” It is indexed as part of Analysis and connected to the source hierarchy
  and every explicit cross-reference detected in the book.
intuition: ''
objects:
- approximate
- continuous
- however
- continuous at
- continuous
key_ideas: []
questions:
- Does a limit exist?
- Can error be controlled?
- What does the spectrum of a function or operator reveal?
section: I.3 §5.2
book_page: 32
book_page_end: 33
pdf_page: 55
pdf_page_end: 56
author: null
status: null
status_cn: null
status_en: null
level: 4
value: 1.9200000000000002
color: '#fb7185'
keywords:
- 连续性
- Continuity
- I.3 §5.2
- 若干基础数学定义
- Some Fundamental Mathematical Definitions
- approximate
- continuous
- however
- continuous at
- continuous
source_synopsis_en: ''
outline: []
parent: section-article-i-3-some-fundamental-mathematical-definitions-5-basic-concepts-of-mathematical-analysis-c06d5d0
parent_article: overview-fundamental-definitions
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: aa92af672fd7fcd04543aeaa8cd4f7be3342fcfb044779b7662fbc477f4decff
source_character_count: 5155
content_path: en/analysis/section-article-i-3-some-fundamental-mathematical-definitions-5-2-continuity-64b0827.md
relations:
- target: section-article-i-3-some-fundamental-mathematical-definitions-5-basic-concepts-of-mathematical-analysis-c06d5d0
  type: belongs_to
  label: belongs to
  note: Continuity is a source-section node nested under Basic Concepts of Mathematical Analysis.
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: core-continuity
  type: explains
  label: explains
  note: The source section Continuity directly explains or develops the knowledge node Continuity.
  directed: true
  weight: 0.78
  hidden: false
  layer: source-alignment
math_content_version: 0.5.0
source_catalog_id: section-article-i-3-some-fundamental-mathematical-definitions-5-2-continuity-64b0827
definition_count: 6
theory_statement_count: 2
formula_count: 20
concept_marker_count: 6
expanded_reference_count: 0
formula_confidence:
  high: 16
  medium: 3
  low: 1
---

# Continuity

> 中文：**连续性**

## Overview

Within “Some Fundamental Mathematical Definitions,” this section develops the topic's definitions, questions, examples, and conceptual relationships for “Continuity.” It is indexed as part of Analysis and connected to the source hierarchy and every explicit cross-reference detected in the book.

## Knowledge-map coordinates

- Type: **Source section**
- Branch: **Analysis**
- Source location: **I.3 §5.2**
- Printed page: **32**
- PDF page: **55**
- Parent article: **Some Fundamental Mathematical Definitions** / 若干基础数学定义

## Guiding questions

- Does a limit exist?
- Can error be controlled?
- What does the spectrum of a function or operator reveal?

## Direct connections

- **belongs to** → **Basic Concepts of Mathematical Analysis**: Continuity is a source-section node nested under Basic Concepts of Mathematical Analysis.
- **explains** → **Continuity**: The source section Continuity directly explains or develops the knowledge node Continuity.

## Provenance and scope

This is an original structural synopsis based on the source hierarchy, page coordinates, and explicit cross-references. It is not a reproduction or paragraph-by-paragraph translation of the book.

<!-- MATH-CONTENT:START -->

# Continuity: complete mathematical theory card

> 中文: **连续性**

## Source and coverage

- **Source location:** I.3 §5.2
- **Branch:** analysis
- **Definition statements:** 6
- **Theory statements:** 2
- **Formulae:** 20
- **Concept markers:** 6
- **Explicit references:** 0

## Rigorous definitions and definitional statements

### D1. Definition 1

- **Chinese term:** Definition 1
- **Evidence:** PDF p.55-56; confidence `medium`

Roughly speaking, this means that if two numbers are close, then so are their squares.

### D2. Definition 2

- **Chinese term:** Definition 2
- **Evidence:** PDF p.55-56; confidence `medium`

The statement “ x 2 = π 2 to within an accuracy of ϵ ” means that | x 2 - π 2 | < ϵ.

### D3. continuous at

- **Chinese term:** 连续在
- **Evidence:** PDF p.55-56; confidence `medium`

We say that f is continuous at a if ∀ ϵ > 0 ∃ δ > 0 (| x - a | < δ ⇒| f(x) - f (a) | < ϵ).

### D4. continuous at

- **Chinese term:** 连续在
- **Evidence:** PDF p.55-56; confidence `medium`

The function f is said to be continuous if it is continuous at every a.

### D5. Definition 5

- **Chinese term:** Definition 5
- **Evidence:** PDF p.55-56; confidence `medium`

Roughly speaking, what this means is that f has no “sudden jumps.” (It also rules out certain kinds of very rapid oscillations that would also make accurate estimates difficult.) As with limits, the idea of continuity applies in much more general contexts, and for the same reason.

### D6. continuous

- **Chinese term:** 连续
- **Evidence:** PDF p.55-56; confidence `medium`

It can be shown that a function f is continuous if and only if, whenever I.3.


## Formulae and mathematical expressions

Formulae are transcribed from the PDF math fonts, script positions, and layout into Markdown LaTeX. Each item retains its Unicode source transcription, page, and confidence; `low` and `medium` items should be checked against the source page. Formula candidates that are incomplete or contain mixed prose are retained as plain-text source fragments instead of being sent to the math renderer.

### F1. equation-or-identity · PDF p.55 · `high`

$$
x^{2} = \pi ^{2}
$$

- **Source transcription:** `x2= π2`
- **Context:** ment “x2= π2to within an accuracy of ϵ” means that
- **Transcription note:** clean mathematical typography

### F2. inequality · PDF p.55 · `high`

$$
|x^{2} -\pi ^{2}| < ϵ
$$

- **Source transcription:** `|x2-π2| < ϵ`
- **Context:** |x2-π2| < ϵ. To capture the phrase “however accu-
- **Transcription note:** clean mathematical typography

### F3. inequality · PDF p.55 · `high`

$$
|x -\pi | < \delta
$$

- **Source transcription:** `|x -π| < δ`
- **Context:** such that if |x -π| < δ then it is guaranteed that
- **Transcription note:** clean mathematical typography

### F4. inequality · PDF p.55 · `high`

$$
(|x -\pi | < \delta \Rightarrow |x^{2} -\pi ^{2}| < ϵ).
$$

- **Source transcription:** `(|x -π| < δ ⇒|x2-π2| < ϵ).`
- **Context:** |x2-π2| < ϵ. Putting everything together, we end up with the following symbolic sentence: ∀ϵ > 0 ∃δ > 0
- **Transcription note:** clean mathematical typography

### F5. inequality · PDF p.55 · `high`

$$
\forall ϵ > 0 \exists \delta > 0
$$

- **Source transcription:** `∀ϵ > 0∃δ > 0`
- **Context:** with the following symbolic sentence: (|x -π| < δ ⇒|x2-π2| < ϵ). To put that in words: “Given any positive number ϵ there is a positive number δ such that if |x -π| is less
- **Transcription note:** clean mathematical typography

### F6. mathematical-expression · PDF p.55 · `medium`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
|x -\pi |
```

- **Source transcription:** `|x -π|`
- **Context:** there is a positive number δ such that if |x -π| is less
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F7. mathematical-expression · PDF p.55 · `high`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
|x^{2} -\pi ^{2}|
```

- **Source transcription:** `|x2-π2|`
- **Context:** than δ then |x2-π2| is less than ϵ.” Earlier, we found
- **Transcription note:** clean mathematical typography

### F8. mathematical-expression · PDF p.55 · `high`

$$
10^{- 101}.
$$

- **Source transcription:** `10-101.`
- **Context:** 10-101.
- **Transcription note:** clean mathematical typography

### F9. equation-or-identity · PDF p.55 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
f (x) =
```

- **Source transcription:** `f (x) =`
- **Context:** What we have just shown is that the function f (x) =
- **Transcription note:** expression appears truncated

### F10. equation-or-identity · PDF p.55 · `high`

$$
x = \pi + \delta
$$

- **Source transcription:** `x = π + δ`
- **Context:** imation to π, then we can write x = π + δ for some
- **Transcription note:** clean mathematical typography

### F11. equation-or-identity · PDF p.55 · `high`

$$
x^{2} = \pi ^{2} + 2\delta \pi + \delta ^{2}. \text{since} \delta is small, so is 2\delta \pi + \delta ^{2},
$$

- **Source transcription:** `x2= π2+ 2δπ + δ2. Since δ is small, so is 2δπ + δ2,`
- **Context:** imation to π, then we can write x = π + δ for some very small number δ (which could be negative). Then so x2is indeed a good approximation to π2. What makes the above reasoning work is that the
- **Transcription note:** clean mathematical typography

### F12. inequality · PDF p.55 · `high`

$$
\forall ϵ > 0 \exists \delta > 0 (|x -a| < \delta \Rightarrow |f(x) -f (a)| < ϵ).
$$

- **Source transcription:** `∀ϵ > 0∃δ > 0(|x -a| < δ ⇒|f(x) -f (a)| < ϵ).`
- **Context:** alize this idea: let f be any function and let a be any real number. We say that f is continuous at a if This says that however accurate an estimate for f(a) you wish f(x) to be, you can achieve this accuracy if
- **Transcription note:** clean mathematical typography

### F13. mathematical-expression · PDF p.55 · `high`

$$
10^{- 100}
$$

- **Source transcription:** `10-100`
- **Context:** 10-100of π2? To answer this, we can use our earlier
- **Transcription note:** clean mathematical typography

### F14. equation-or-identity · PDF p.55 · `high`

$$
x^{2}-\pi ^{2} = 2\delta \pi +\delta ^{2},
$$

- **Source transcription:** `x2-π2= 2δπ+δ2,`
- **Context:** argument. Let x = π+δ again. Then x2-π2= 2δπ+δ2,
- **Transcription note:** clean mathematical typography

### F15. inequality · PDF p.55 · `high`

$$
\forall ϵ > 0 \exists \delta > 0 (d(x, a) < \delta \Rightarrow d(f (x), f (a)) < ϵ)
$$

- **Source transcription:** `∀ϵ > 0∃δ > 0(d(x, a) < δ ⇒d(f (x), f (a)) < ϵ)`
- **Context:** and a, and similarly for d(f (x), f (a)), one says that f is continuous at a if and that f is continuous if it is continuous at every a in X. In other words, we replace differences such as |x-a|
- **Transcription note:** clean mathematical typography

### F16. mathematical-expression · PDF p.55 · `medium`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
|x-a|
```

- **Source transcription:** `|x-a|`
- **Context:** X. In other words, we replace differences such as |x-a|
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F17. mathematical-expression · PDF p.55 · `medium`

$$
d(x, a).
$$

- **Source transcription:** `d(x, a).`
- **Context:** and that f is continuous if it is continuous at every a in X. In other words, we replace differences such as |x-a| Like homomorphisms (which are discussed in section 4.1 above), continuous functions can be regarded
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F18. equation-or-identity · PDF p.55 · `high`

$$
f(x) = x^{2}
$$

- **Source transcription:** `f(x) = x2`
- **Context:** to π. In mathematical parlance, the function f(x) = x2
- **Transcription note:** clean mathematical typography

### F19. definition · PDF p.56 · `high`

$$
f(a_{n}) \to f(x)
$$

- **Source transcription:** `f(an) →f(x)`
- **Context:** Some Fundamental Mathematical Definitions therefore be regarded as functions defined on a vecous functions are functions that preserve the structure tor space of dimension greater than 1. As soon as we
- **Transcription note:** clean mathematical typography

### F20. definition · PDF p.56 · `high`

$$
a_{n} \to x
$$

- **Source transcription:** `an →x`
- **Context:** Some Fundamental Mathematical Definitions therefore be regarded as functions defined on a vecous functions are functions that preserve the structure tor space of dimension greater than 1. As soon as we
- **Transcription note:** clean mathematical typography


## Theorems, propositions, and theory statements

### T1. Theory statement · PDF p.55-56 · `medium`

Then x 2 - π 2 = 2 δπ + δ 2, and an easy calculation shows that this has modulus less than 10 - 100 if δ has modulus less than 10 - 101.

### T2. Theory statement · PDF p.55-56 · `medium`

It can be shown that a function f is continuous if and only if, whenever I.3.


## Mathematical concept inventory

- **approximate — approximate** · PDF p.55
- **continu- — continu** · PDF p.55
- **ous — ous** · PDF p.55
- **however — however** · PDF p.55
- **continuous at — 连续在** · PDF p.55
- **continuous — 连续** · PDF p.55

## Expanded source cross-references

No explicit bracketed cross-reference was detected in this source interval.

## Verification boundary

Definition sentences, theory statements, and concept markers come from the PDF text layer; formulae are transcribed from math-font and geometric information. Every item retains a PDF page and confidence flag. Complex matrices, fractions, radicals, scripts, and multiline expressions should still be checked against the source PDF.

<!-- MATH-CONTENT:END -->
