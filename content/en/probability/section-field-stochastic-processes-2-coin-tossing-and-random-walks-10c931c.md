---
id: section-field-stochastic-processes-2-coin-tossing-and-random-walks-10c931c
lang: en
name: Coin Tossing and Random Walks
name_other: 抛硬币与随机游走
name_cn: 抛硬币与随机游走
name_en: Coin Tossing and Random Walks
kind: section
kind_label: Source section
branch: probability
branch_name: Probability & Statistics
summary: Within “Stochastic Processes,” this section develops the topic's definitions, questions, examples, and conceptual
  relationships for “Coin Tossing and Random Walks.” It is indexed as part of Probability & Statistics and connected to the
  source hierarchy and every explicit cross-reference detected in the book.
summary_cn: 本节围绕“抛硬币与随机游走”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“随机过程”以及概率与统计知识体系中的位置。
summary_en: Within “Stochastic Processes,” this section develops the topic's definitions, questions, examples, and conceptual
  relationships for “Coin Tossing and Random Walks.” It is indexed as part of Probability & Statistics and connected to the
  source hierarchy and every explicit cross-reference detected in the book.
intuition: ''
objects:
- random walks
key_ideas: []
questions:
- How likely is an event?
- How should averages and fluctuations be described?
- What inferences are supported by the data?
section: IV.24 §2
book_page: 648
book_page_end: 649
pdf_page: 671
pdf_page_end: 672
author: Jean-François Le Gall
status: null
status_cn: null
status_en: null
level: 3
value: 2.45
color: '#60a5fa'
keywords:
- 抛硬币与随机游走
- Coin Tossing and Random Walks
- IV.24 §2
- 随机过程
- Stochastic Processes
- random walks
source_synopsis_en: ''
outline: []
parent: field-stochastic-processes
parent_article: field-stochastic-processes
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: ded914527b744685853e87da0007298ed033489d063dc4e65d7cbabf5c2eb51d
source_character_count: 3151
content_path: en/probability/section-field-stochastic-processes-2-coin-tossing-and-random-walks-10c931c.md
relations:
- target: field-stochastic-processes
  type: belongs_to
  label: belongs to
  note: Coin Tossing and Random Walks is a source-section node nested under Stochastic Processes.
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: section-concept-probability-distributions-1-discrete-distributions-bf41d00
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Coin Tossing and Random Walks to Discrete Distributions (III.71 §1); 1 occurrence(s)
    are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 671
  count: 1
  evidence_en:
  - of this kind depends in a very simple way on the wellknown binomial distribution [III.71 §1]. (To be pre- IV.
- target: section-concept-probability-distributions-4-random-variables-mean-and-variance-b470cd0
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Coin Tossing and Random Walks to Random Variables, Mean, and Variance (III.71 §4);
    1 occurrence(s) are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 671
  count: 1
  evidence_en:
  - 'to divide by √ n is that √ n is the standard deviation [III.71 §4] of S n . This one can think of as its “typical size”:
    thus, when we divide by it, the “renormalized”'
- target: section-concept-probability-distributions-5-the-normal-distribution-and-the-central-limit-th-f28336a
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Coin Tossing and Random Walks to The Normal Distribution and the Central Limit Theorem
    (III.71 §5); 1 occurrence(s) are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 671
  count: 1
  evidence_en:
  - To see what “correspondingly” means here, we appeal to the central limit theorem [III.71 §5], which tells us about the
    limiting behavior of the distribution
math_content_version: 0.5.0
source_catalog_id: section-field-stochastic-processes-2-coin-tossing-and-random-walks-10c931c
definition_count: 2
theory_statement_count: 2
formula_count: 13
concept_marker_count: 1
expanded_reference_count: 3
formula_confidence:
  low: 2
  high: 11
---

# Coin Tossing and Random Walks

> 中文：**抛硬币与随机游走**

## Overview

Within “Stochastic Processes,” this section develops the topic's definitions, questions, examples, and conceptual relationships for “Coin Tossing and Random Walks.” It is indexed as part of Probability & Statistics and connected to the source hierarchy and every explicit cross-reference detected in the book.

## Knowledge-map coordinates

- Type: **Source section**
- Branch: **Probability & Statistics**
- Source location: **IV.24 §2**
- Printed page: **648**
- PDF page: **671**
- Author: **Jean-François Le Gall**
- Parent article: **Stochastic Processes** / 随机过程

## Guiding questions

- How likely is an event?
- How should averages and fluctuations be described?
- What inferences are supported by the data?

## Direct connections

- **belongs to** → **Stochastic Processes**: Coin Tossing and Random Walks is a source-section node nested under Stochastic Processes.
- **book cross-reference** → **Discrete Distributions**: The source explicitly points from Coin Tossing and Random Walks to Discrete Distributions (1 aggregated occurrence).
- **book cross-reference** → **Random Variables, Mean, and Variance**: The source explicitly points from Coin Tossing and Random Walks to Random Variables, Mean, and Variance (1 aggregated occurrence).
- **book cross-reference** → **The Normal Distribution and the Central Limit Theorem**: The source explicitly points from Coin Tossing and Random Walks to The Normal Distribution and the Central Limit Theorem (1 aggregated occurrence).

## Provenance and scope

This is an original structural synopsis based on the source hierarchy, page coordinates, and explicit cross-references. It is not a reproduction or paragraph-by-paragraph translation of the book.

<!-- MATH-CONTENT:START -->

# Coin Tossing and Random Walks: complete mathematical theory card

> 中文: **Coin Tossing and Random Walks**

## Source and coverage

- **Source location:** IV.24 §2
- **Branch:** probability
- **Definition statements:** 2
- **Theory statements:** 2
- **Formulae:** 13
- **Concept markers:** 1
- **Explicit references:** 3

## Rigorous definitions and definitional statements

### D1. Definition 1

- **Chinese term:** Definition 1
- **Evidence:** PDF p.671-672; confidence `medium`

To see what “correspondingly” means here, we appeal to the central limit theorem [III.71 §5], which tells us about the limiting behavior of the distribution of S n when n gets large.

### D2. Definition 2

- **Chinese term:** Definition 2
- **Evidence:** PDF p.671-672; confidence `medium`

That is, the limiting behavior of the distribution of (1 / √ n)S n is Gaussian with mean 0 and standard deviation 1.


## Formulae and mathematical expressions

Formulae are transcribed from the PDF math fonts, script positions, and layout into Markdown LaTeX. Each item retains its Unicode source transcription, page, and confidence; `low` and `medium` items should be checked against the source page. Formula candidates that are incomplete or contain mixed prose are retained as plain-text source fragments instead of being sent to the math renderer.

### F1. probability · PDF p.671 · `low`

$$
2_{- n}
$$

- **Source transcription:** `2-n`
- **Context:** cise, the binomial distribution tells you that the probability that the number of heads after n tosses is k is which is also a sum of n of the εi, so the distribution of Sm+n -Sm is the same as that of Sn. Note too that it
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F2. probability · PDF p.671 · `high`

$$
k, \text{then} S_{n} = k -(n -k) = 2k -n
$$

- **Source transcription:** `k, then Sn = k -(n -k) = 2k -n`
- **Context:** cise, the binomial distribution tells you that the probability that the number of heads after n tosses is k is which is also a sum of n of the εi, so the distribution of Sm+n -Sm is the same as that of Sn. Note too that it
- **Transcription note:** clean mathematical typography

### F3. inequality · PDF p.671 · `high`

$$
m > 0 \text{then} S_{m + n} -S_{m} = \varepsilon _{m + 1} +\cdot \cdot \cdot +\varepsilon _{m + n},
$$

- **Source transcription:** `m > 0 then Sm+n -Sm = εm+1 +· · ·+εm+n,`
- **Context:** cise, the binomial distribution tells you that the probability that the number of heads after n tosses is k is which is also a sum of n of the εi, so the distribution of Sm+n -Sm is the same as that of Sn. Note too that it
- **Transcription note:** clean mathematical typography

### F4. mathematical-expression · PDF p.671 · `high`

$$
S_{m + n} -S_{m}
$$

- **Source transcription:** `Sm+n -Sm`
- **Context:** of Sm+n -Sm is the same as that of Sn. Note too that it
- **Transcription note:** clean mathematical typography

### F5. probability · PDF p.671 · `high`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
(1/\sqrt{}n)S_{n}
```

- **Source transcription:** `(1/√n)Sn`
- **Context:** distribution of (1/√n)Sn: the reason it is appropriate
- **Transcription note:** clean mathematical typography

### F6. mathematical-expression · PDF p.671 · `high`

$$
S_{n - 1}
$$

- **Source transcription:** `Sn-1`
- **Context:** that S0 must be 0 and that Sn and Sn-1 always differ
- **Transcription note:** clean mathematical typography

### F7. inequality · PDF p.671 · `high`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
a < (1/\sqrt{}n)S_{n} < b
```

- **Source transcription:** `a < (1/√n)Sn < b`
- **Context:** The precise information that the central limit theorem gives us is that for any real numbers a and b with √ 2π
- **Transcription note:** clean mathematical typography

### F8. inequality · PDF p.671 · `high`

$$
a < b
$$

- **Source transcription:** `a < b`
- **Context:** The precise information that the central limit theorem gives us is that for any real numbers a and b with √ 2π
- **Transcription note:** clean mathematical typography

### F9. limit · PDF p.671 · `high`

$$
d^{- x 2 / 2}x
$$

- **Source transcription:** `-x2/2dx`
- **Context:** The precise information that the central limit theorem gives us is that for any real numbers a and b with √ 2π
- **Transcription note:** clean mathematical typography

### F10. probability · PDF p.671 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
S_{m + n} -
```

- **Source transcription:** `Sm+n -`
- **Context:** standard deviation 1. Since the distribution of Sm+n -
- **Transcription note:** expression appears truncated

### F11. probability · PDF p.671 · `high`

$$
S_{n} = \varepsilon _{1} + \cdot \cdot \cdot + \varepsilon _{n}
$$

- **Source transcription:** `Sn = ε1 + · · · + εn`
- **Context:** can write Sn = ε1 + · · · + εn. The distribution of sums
- **Transcription note:** clean mathematical typography

### F12. probability · PDF p.671 · `high`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
(1/\sqrt{}n)(S_{m + n} -S_{m} )
```

- **Source transcription:** `(1/√n)(Sm+n -Sm)`
- **Context:** Sm is the same as that of Sn (as we saw earlier), this also tells us the limiting behavior of the distribution of
- **Transcription note:** clean mathematical typography

### F13. equation-or-identity · PDF p.672 · `high`

$$
n = 100.
$$

- **Source transcription:** `n = 100.`
- **Context:** Figure 2 The rescaled random walk S(n)for n = 100.
- **Transcription note:** clean mathematical typography


## Theorems, propositions, and theory statements

### T1. Theorem · PDF p.671-672 · `high`

To see what “correspondingly” means here, we appeal to the central limit theorem [III.71 §5], which tells us about the limiting behavior of the distribution of S n when n gets large.

### T2. Theorem · PDF p.671-672 · `high`

The precise information that the central limit theorem gives us is that for any real numbers a and b with a < b, the probability that a < (1 / √ n)S n < b tends to b e - x 2 / 2 d x √ 2 π a as n tends to ∞.


## Mathematical concept inventory

- **random walks — 随机游走** · PDF p.671

## Expanded source cross-references

### R1. Discrete Distributions (III.71 §1)

- **Chinese title:** Discrete Distributions
- **Graph node:** `section-concept-probability-distributions-1-discrete-distributions-bf41d00`
- **Occurrences:** 1
- **Evidence PDF pages:** 671
> of this kind depends in a very simple way on the wellknown binomial distribution [III.71 §1]. (To be pre- IV.

### R2. Random Variables, Mean, and Variance (III.71 §4)

- **Chinese title:** Random Variables, Mean, and Variance
- **Graph node:** `section-concept-probability-distributions-4-random-variables-mean-and-variance-b470cd0`
- **Occurrences:** 1
- **Evidence PDF pages:** 671
> to divide by √ n is that √ n is the standard deviation [III.71 §4] of S n. This one can think of as its “typical size”: thus, when we divide by it, the “renormalized”

### R3. The Normal Distribution and the Central Limit Theorem (III.71 §5)

- **Chinese title:** The Normal Distribution and the Central Limit Theorem
- **Graph node:** `section-concept-probability-distributions-5-the-normal-distribution-and-the-central-limit-th-f28336a`
- **Occurrences:** 1
- **Evidence PDF pages:** 671
> To see what “correspondingly” means here, we appeal to the central limit theorem [III.71 §5], which tells us about the limiting behavior of the distribution


## Verification boundary

Definition sentences, theory statements, and concept markers come from the PDF text layer; formulae are transcribed from math-font and geometric information. Every item retains a PDF page and confidence flag. Complex matrices, fractions, radicals, scripts, and multiline expressions should still be checked against the source PDF.

<!-- MATH-CONTENT:END -->
