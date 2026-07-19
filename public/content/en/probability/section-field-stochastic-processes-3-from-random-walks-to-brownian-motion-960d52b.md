---
id: section-field-stochastic-processes-3-from-random-walks-to-brownian-motion-960d52b
lang: en
name: From Random Walks to Brownian Motion
name_other: 从随机游走到布朗运动
name_cn: 从随机游走到布朗运动
name_en: From Random Walks to Brownian Motion
kind: section
kind_label: Source section
branch: probability
branch_name: Probability & Statistics
summary: Within “Stochastic Processes,” this section develops the topic's definitions, questions, examples, and conceptual
  relationships for “From Random Walks to Brownian Motion.” It is indexed as part of Probability & Statistics and connected
  to the source hierarchy and every explicit cross-reference detected in the book.
summary_cn: 本节围绕“从随机游走到布朗运动”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“随机过程”以及概率与统计知识体系中的位置。
summary_en: Within “Stochastic Processes,” this section develops the topic's definitions, questions, examples, and conceptual
  relationships for “From Random Walks to Brownian Motion.” It is indexed as part of Probability & Statistics and connected
  to the source hierarchy and every explicit cross-reference detected in the book.
intuition: ''
objects:
- discrete-time
- linear
- Brownian motion starting at
- Paul Lévy’s arcsine law
- rotational invariance
key_ideas: []
questions:
- How likely is an event?
- How should averages and fluctuations be described?
- What inferences are supported by the data?
section: IV.24 §3
book_page: 649
book_page_end: 651
pdf_page: 672
pdf_page_end: 674
author: Jean-François Le Gall
status: null
status_cn: null
status_en: null
level: 3
value: 2.45
color: '#60a5fa'
keywords:
- 从随机游走到布朗运动
- From Random Walks to Brownian Motion
- IV.24 §3
- 随机过程
- Stochastic Processes
- discrete-time
- linear
- Brownian motion starting at
- Paul Lévy’s arcsine law
- rotational invariance
source_synopsis_en: ''
outline: []
parent: field-stochastic-processes
parent_article: field-stochastic-processes
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: 280791c62831c01cec8ffd1eb9fb8df3b197384cb71ad04a6d15177d29dafb86
source_character_count: 7729
content_path: en/probability/section-field-stochastic-processes-3-from-random-walks-to-brownian-motion-960d52b.md
relations:
- target: field-stochastic-processes
  type: belongs_to
  label: belongs to
  note: From Random Walks to Brownian Motion is a source-section node nested under Stochastic Processes.
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: section-concept-probability-distributions-3-continuous-probability-distributions-e38f592
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from From Random Walks to Brownian Motion to Continuous Probability Distributions (III.71
    §3); 1 occurrence(s) are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 673
  count: 1
  evidence_en:
  - deduction from the basic fact that the density function [III.71 §3] of a vector made up of d independent one-dimensional
    Gaussian random variables is
- target: concept-hilbert-spaces
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from From Random Walks to Brownian Motion to Hilbert Spaces (III.37); 1 occurrence(s)
    are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 673
  count: 1
  evidence_en:
  - That is, if we choose a different orthonormal basis [III.37] as our coordinate system, then we obtain the same stochastic
    process. The proof of this is a simple
- target: field-critical-phenomena
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from From Random Walks to Brownian Motion to Probabilistic Models of Critical Phenomena
    (IV.25); 1 occurrence(s) are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 673
  count: 1
  evidence_en:
  - models. (See the introduction to probabilistic models of critical phenomena [IV.25] for a discussion of universality.)
math_content_version: 0.5.0
source_catalog_id: section-field-stochastic-processes-3-from-random-walks-to-brownian-motion-960d52b
definition_count: 4
theory_statement_count: 1
formula_count: 17
concept_marker_count: 5
expanded_reference_count: 3
formula_confidence:
  high: 10
  medium: 4
  low: 3
---

# From Random Walks to Brownian Motion

> 中文：**从随机游走到布朗运动**

## Overview

Within “Stochastic Processes,” this section develops the topic's definitions, questions, examples, and conceptual relationships for “From Random Walks to Brownian Motion.” It is indexed as part of Probability & Statistics and connected to the source hierarchy and every explicit cross-reference detected in the book.

## Knowledge-map coordinates

- Type: **Source section**
- Branch: **Probability & Statistics**
- Source location: **IV.24 §3**
- Printed page: **649**
- PDF page: **672**
- Author: **Jean-François Le Gall**
- Parent article: **Stochastic Processes** / 随机过程

## Guiding questions

- How likely is an event?
- How should averages and fluctuations be described?
- What inferences are supported by the data?

## Direct connections

- **belongs to** → **Stochastic Processes**: From Random Walks to Brownian Motion is a source-section node nested under Stochastic Processes.
- **book cross-reference** → **Continuous Probability Distributions**: The source explicitly points from From Random Walks to Brownian Motion to Continuous Probability Distributions (1 aggregated occurrence).
- **book cross-reference** → **Hilbert Spaces**: The source explicitly points from From Random Walks to Brownian Motion to Hilbert Spaces (1 aggregated occurrence).
- **book cross-reference** → **Probabilistic Models of Critical Phenomena**: The source explicitly points from From Random Walks to Brownian Motion to Probabilistic Models of Critical Phenomena (1 aggregated occurrence).

## Provenance and scope

This is an original structural synopsis based on the source hierarchy, page coordinates, and explicit cross-references. It is not a reproduction or paragraph-by-paragraph translation of the book.

<!-- MATH-CONTENT:START -->

# From Random Walks to Brownian Motion: complete mathematical theory card

> 中文: **From Random Walks to Brownian Motion**

## Source and coverage

- **Source location:** IV.24 §3
- **Branch:** probability
- **Definition statements:** 4
- **Theory statements:** 1
- **Formulae:** 17
- **Concept markers:** 5
- **Explicit references:** 3

## Rigorous definitions and definitional statements

### D1. Definition 1

- **Chinese term:** Definition 1
- **Evidence:** PDF p.672-674; confidence `medium`

(In other words, B 0 (ω) = x for every ω in the underlying probability space.) • The sample paths are continuous. • Given any s < t the distribution of B t - B s is Gaussian with mean 0 and variance t - s. • Moreover, B t - B s is independent of the process up to time s.

### D2. Definition 2

- **Chinese term:** Definition 2
- **Evidence:** PDF p.672-674; confidence `medium`

We have not yet said what it means for the rescaled random walks S (n) to “converge” to Brownian motion.

### D3. Paul Lévy’s arcsine law

- **Chinese term:** Paul Lévy’s arcsine law
- **Evidence:** PDF p.672-674; confidence `high`

The probability distribution for X is known explicitly, and is called Paul Lévy’s arcsine law : b d x ∫ P[a ⩽ X ⩽ b] = x(1 - x). π a Perhaps surprisingly, X is more likely to be close to 0 or 1 than to 1 2.

### D4. Definition 4

- **Chinese term:** Definition 4
- **Evidence:** PDF p.672-674; confidence `medium`

A typical result is that if each individual step has mean 0 (as is the case when we have + 1 or - 1 with probability 1 2) and finite variance, then the limiting process will always be a simple rescaling of Brownian motion.


## Formulae and mathematical expressions

Formulae are transcribed from the PDF math fonts, script positions, and layout into Markdown LaTeX. Each item retains its Unicode source transcription, page, and confidence; `low` and `medium` items should be checked against the source page. Formula candidates that are incomplete or contain mixed prose are retained as plain-text source fragments instead of being sent to the math renderer.

### F1. inequality · PDF p.672 · `high`

$$
(B_{t})_{t \ge 0}
$$

- **Source transcription:** `(Bt)t⩾0`
- **Context:** Brownian motion starting at x is a collection (Bt)t⩾0
- **Transcription note:** clean mathematical typography

### F2. equation-or-identity · PDF p.672 · `high`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
• B_{0} = x
```

- **Source transcription:** `• B0 = x`
- **Context:** • B0 = x. (In other words, B0(ω) = x for every ω in
- **Transcription note:** clean mathematical typography

### F3. equation-or-identity · PDF p.672 · `high`

$$
B_{0}(\omega ) = x
$$

- **Source transcription:** `B0(ω) = x`
- **Context:** • B0 = x. (In other words, B0(ω) = x for every ω in
- **Transcription note:** clean mathematical typography

### F4. probability · PDF p.672 · `high`

$$
B_{t} -B_{s}
$$

- **Source transcription:** `Bt -Bs`
- **Context:** • Given any s < t the distribution of Bt -Bs is
- **Transcription note:** clean mathematical typography

### F5. mathematical-expression · PDF p.672 · `medium`

$$
t -s.
$$

- **Source transcription:** `t -s.`
- **Context:** Gaussian with mean 0 and variance t -s.
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F6. mathematical-expression · PDF p.672 · `medium`

$$
[0, 1]
$$

- **Source transcription:** `[0, 1]`
- **Context:** obtain the graph of a random function S(n)from [0, 1]
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F7. mathematical-expression · PDF p.672 · `high`

$$
S^{(n)} (1)
$$

- **Source transcription:** `S(n)(1)`
- **Context:** to R, and the standard deviation of S(n)(1) will be 1.
- **Transcription note:** clean mathematical typography

### F8. mathematical-expression · PDF p.673 · `high`

$$
d^{- x 2 / 2}x.
$$

- **Source transcription:** `-x2/2dx.`
- **Context:** to b √ 2π
- **Transcription note:** clean mathematical typography

### F9. mathematical-expression · PDF p.673 · `high`

$$
S^{(n)} (t)
$$

- **Source transcription:** `S(n)(t)`
- **Context:** times t between 0 and 1 for which S(n)(t) is positive, or
- **Transcription note:** clean mathematical typography

### F10. mathematical-expression · PDF p.673 · `medium`

$$
x(1 -x).
$$

- **Source transcription:** `x(1 -x).`
- **Context:** \int P[a ⩽X ⩽b] = π a
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F11. inequality · PDF p.673 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
P[a \le X \le b] =
```

- **Source transcription:** `P[a ⩽X ⩽b] =`
- **Context:** dx \int x(1 -x). π
- **Transcription note:** expression appears truncated

### F12. mathematical-expression · PDF p.673 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
\frac{2}{d}^{1 +\cdot \cdot \cdot + x )/ 2} .
```

- **Source transcription:** `1+···+xd2)/2.`
- **Context:** one-dimensional Gaussian random variables is (2π)d/2 e-(x2 Since the quantity x2 1+ · · · + x2
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F13. mathematical-expression · PDF p.673 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
(2\pi )^{d/ 2} e^{- (x 2}
```

- **Source transcription:** `(2π)d/2 e-(x2`
- **Context:** tion [III.71 §3] of a vector made up of d independent one-dimensional Gaussian random variables is 1+···+x2 d)/2.
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F14. mathematical-expression · PDF p.673 · `high`

$$
+ \cdot \cdot \cdot +_{1} x^{2}
$$

- **Source transcription:** `1+ · · · + x2`
- **Context:** d)/2. Since the quantity x2 dis just the square of the distance from 0 to (x1,..., xd), the density does
- **Transcription note:** clean mathematical typography

### F15. mathematical-expression · PDF p.673 · `high`

$$
(x_{1},..., x_{d})
$$

- **Source transcription:** `(x1,..., xd)`
- **Context:** the distance from 0 to (x1,..., xd), the density does
- **Transcription note:** clean mathematical typography

### F16. mathematical-expression · PDF p.674 · `high`

$$
f(x_{n}) -f(x_{0}),
$$

- **Source transcription:** `f(xn) -f(x0),`
- **Context:** about 1, this is a significant fraction of f(xn) -f(x0),
- **Transcription note:** clean mathematical typography

### F17. mathematical-expression · PDF p.674 · `medium`

$$
[0, 1].
$$

- **Source transcription:** `[0, 1].`
- **Context:** motion over the time interval [0, 1].
- **Transcription note:** fragment, residual prose, or long multi-line expression


## Theorems, propositions, and theory statements

### T1. Theory statement · PDF p.672-674 · `high`

The probability distribution for X is known explicitly, and is called Paul Lévy’s arcsine law : b d x ∫ P[a ⩽ X ⩽ b] = x(1 - x). π a Perhaps surprisingly, X is more likely to be close to 0 or 1 than to 1 2.


## Mathematical concept inventory

- **discrete-time — discrete-time** · PDF p.672
- **linear — 线性** · PDF p.672
- **Brownian motion starting at — 布朗运动 starting 在** · PDF p.672
- **Paul Lévy’s arcsine law — Paul Lévy’s arcsine law** · PDF p.673
- **rotational invariance — rotational invariance** · PDF p.673

## Expanded source cross-references

### R1. Hilbert Spaces (III.37)

- **Chinese title:** 希尔伯特空间
- **Graph node:** `concept-hilbert-spaces`
- **Occurrences:** 1
- **Evidence PDF pages:** 673
> That is, if we choose a different orthonormal basis [III.37] as our coordinate system, then we obtain the same stochastic process. The proof of this is a simple

### R2. Continuous Probability Distributions (III.71 §3)

- **Chinese title:** Continuous Probability Distributions
- **Graph node:** `section-concept-probability-distributions-3-continuous-probability-distributions-e38f592`
- **Occurrences:** 1
- **Evidence PDF pages:** 673
> deduction from the basic fact that the density function [III.71 §3] of a vector made up of d independent one-dimensional Gaussian random variables is

### R3. Probabilistic Models of Critical Phenomena (IV.25)

- **Chinese title:** 临界现象的概率模型
- **Graph node:** `field-critical-phenomena`
- **Occurrences:** 1
- **Evidence PDF pages:** 673
> models. (See the introduction to probabilistic models of critical phenomena [IV.25] for a discussion of universality.)


## Verification boundary

Definition sentences, theory statements, and concept markers come from the PDF text layer; formulae are transcribed from math-font and geometric information. Every item retains a PDF page and confidence flag. Complex matrices, fractions, radicals, scripts, and multiline expressions should still be checked against the source PDF.

<!-- MATH-CONTENT:END -->
