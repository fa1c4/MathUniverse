---
id: section-concept-probability-distributions-4-random-variables-mean-and-variance-b470cd0
lang: en
name: Random Variables, Mean, and Variance
name_other: 随机变量、均值与方差
name_cn: 随机变量、均值与方差
name_en: Random Variables, Mean, and Variance
kind: section
kind_label: Source section
branch: probability
branch_name: Probability & Statistics
summary: Within “Probability Distributions,” this section develops the topic's definitions, questions, examples, and conceptual
  relationships for “Random Variables, Mean, and Variance.” It is indexed as part of Probability & Statistics and connected
  to the source hierarchy and every explicit cross-reference detected in the book.
summary_cn: 本节围绕“随机变量、均值与方差”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“概率分布”以及概率与统计知识体系中的位置。
summary_en: Within “Probability Distributions,” this section develops the topic's definitions, questions, examples, and conceptual
  relationships for “Random Variables, Mean, and Variance.” It is indexed as part of Probability & Statistics and connected
  to the source hierarchy and every explicit cross-reference detected in the book.
intuition: ''
objects:
- event
- standard deviation
- numbers
- sample average
- weak law of large numbers
- strong law of large numbers
- a random variable
key_ideas: []
questions:
- How likely is an event?
- How should averages and fluctuations be described?
- What inferences are supported by the data?
section: III.71 §4
book_page: 265
book_page_end: 266
pdf_page: 288
pdf_page_end: 289
author: James Norris
status: null
status_cn: null
status_en: null
level: 3
value: 2.45
color: '#60a5fa'
keywords:
- 随机变量、均值与方差
- Random Variables, Mean, and Variance
- III.71 §4
- 概率分布
- Probability Distributions
- event
- standard deviation
- numbers
- sample average
- weak law of large numbers
- strong law of large numbers
- a random variable
source_synopsis_en: ''
outline: []
parent: concept-probability-distributions
parent_article: concept-probability-distributions
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: 43cafecbaef3495a549ba22fb2e8bd019561f38c34c8ec201d2164c2e8cb7fee
source_character_count: 6033
content_path: en/probability/section-concept-probability-distributions-4-random-variables-mean-and-variance-b470cd0.md
relations:
- target: concept-probability-distributions
  type: belongs_to
  label: belongs to
  note: Random Variables, Mean, and Variance is a source-section node nested under Probability Distributions.
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
math_content_version: 0.5.0
source_catalog_id: section-concept-probability-distributions-4-random-variables-mean-and-variance-b470cd0
definition_count: 11
theory_statement_count: 5
formula_count: 21
concept_marker_count: 8
expanded_reference_count: 0
formula_confidence:
  high: 11
  low: 7
  medium: 3
---

# Random Variables, Mean, and Variance

> 中文：**随机变量、均值与方差**

## Overview

Within “Probability Distributions,” this section develops the topic's definitions, questions, examples, and conceptual relationships for “Random Variables, Mean, and Variance.” It is indexed as part of Probability & Statistics and connected to the source hierarchy and every explicit cross-reference detected in the book.

## Knowledge-map coordinates

- Type: **Source section**
- Branch: **Probability & Statistics**
- Source location: **III.71 §4**
- Printed page: **265**
- PDF page: **288**
- Author: **James Norris**
- Parent article: **Probability Distributions** / 概率分布

## Guiding questions

- How likely is an event?
- How should averages and fluctuations be described?
- What inferences are supported by the data?

## Direct connections

- **belongs to** → **Probability Distributions**: Random Variables, Mean, and Variance is a source-section node nested under Probability Distributions.

## Provenance and scope

This is an original structural synopsis based on the source hierarchy, page coordinates, and explicit cross-references. It is not a reproduction or paragraph-by-paragraph translation of the book.

<!-- MATH-CONTENT:START -->

# Random Variables, Mean, and Variance: complete mathematical theory card

> 中文: **Random Variables, Mean, and Variance**

## Source and coverage

- **Source location:** III.71 §4
- **Branch:** probability
- **Definition statements:** 11
- **Theory statements:** 5
- **Formulae:** 21
- **Concept markers:** 8
- **Explicit references:** 0

## Rigorous definitions and definitional statements

### D1. event

- **Chinese term:** event
- **Evidence:** PDF p.288-289; confidence `high`

Given a probability space, an event is defined to be a (sufficiently nice) subset of that space.

### D2. a random variable

- **Chinese term:** 随机变量
- **Evidence:** PDF p.288-289; confidence `high`

P (X = k) = p k = k A function like this is called a random variable.

### D3. numbers

- **Chinese term:** 数
- **Evidence:** PDF p.288-289; confidence `medium`

Associated with a random variable X are two important numbers that begin to characterize it, called the mean or expectation E (X) and the variance var (X).

### D4. Definition 4

- **Chinese term:** Definition 4
- **Evidence:** PDF p.288-289; confidence `medium`

The mean tells us how big X is on average.

### D5. standard deviation

- **Chinese term:** 标准偏差
- **Evidence:** PDF p.288-289; confidence `medium`

The variance, or more precisely its square root, ∫ var (X), tells us how far the standard deviation σ = away X lies, typically, from its mean.

### D6. Definition 6

- **Chinese term:** Definition 6
- **Evidence:** PDF p.288-289; confidence `medium`

This gives you some useful information, but by no means a complete picture of how the marks are distributed.

### D7. Definition 7

- **Chinese term:** Definition 7
- **Evidence:** PDF p.288-289; confidence `medium`

To model this situation let the sample space Ω consist of the hundred people and let the probability distribution be the uniform distribution.

### D8. Definition 8

- **Chinese term:** Definition 8
- **Evidence:** PDF p.288-289; confidence `medium`

Then in the first situation, the variance will be small, since almost everybody’s mark is close to the mean of 75%; whereas in the second it is close to 25 2 = 625, since almost everybody’s mark was about 25 away from the mean.

### D9. sample average

- **Chinese term:** sample average
- **Evidence:** PDF p.288-289; confidence `medium`

It follows that if all the X i have the same distribution with mean μ and variance σ 2, then the variance of the sample average ¯ X = n - 1 (X 1 + · · · + X n) is n - 2 (nσ 2) = σ 2 /n, which tends to zero as n tends to infinity.

### D10. sample average

- **Chinese term:** sample average
- **Evidence:** PDF p.288-289; confidence `medium`

Thus, the sample average “converges in probability” to the mean μ.

### D11. numbers

- **Chinese term:** 数
- **Evidence:** PDF p.288-289; confidence `high`

This result is called the weak law of large numbers.


## Formulae and mathematical expressions

Formulae are transcribed from the PDF math fonts, script positions, and layout into Markdown LaTeX. Each item retains its Unicode source transcription, page, and confidence; `low` and `medium` items should be checked against the source page. Formula candidates that are incomplete or contain mixed prose are retained as plain-text source fragments instead of being sent to the math renderer.

### F1. mathematical-expression · PDF p.288 · `high`

$$
p^{k}(1 -p)^{n - k}.
$$

- **Source transcription:** `pk(1 -p)n-k.`
- **Context:** n P(X = k) = pk = k
- **Transcription note:** clean mathematical typography

### F2. equation-or-identity · PDF p.288 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
P(X = k) = p_{k} =
```

- **Source transcription:** `P(X = k) = pk =`
- **Context:** n pk(1 -p)n-k. k P(A) = P(X ∈A) = P({ω ∈Ω : X(ω) ∈A}).
- **Transcription note:** expression appears truncated

### F3. equation-or-identity · PDF p.288 · `high`

$$
P(A) = P(X \in A) = P({\omega \in \Omega : X(\omega ) \in A}).
$$

- **Source transcription:** `P(A) = P(X ∈A) = P({ω ∈Ω : X(ω) ∈A}).`
- **Context:** P(X = k) = pk = k \sum
- **Transcription note:** clean mathematical typography

### F4. definition · PDF p.288 · `high`

$$
P(X = k) = p_{k}
$$

- **Source transcription:** `P(X = k) = pk`
- **Context:** tion of X. If X takes integer values, with distribution Given a probability space, an event is defined to be a (sufficiently nice) subset of that space. For example, if the probability space is the interval [0, 1] with the uni-
- **Transcription note:** clean mathematical typography

### F5. mathematical-expression · PDF p.288 · `high`

$$
(k -\mu )^{2}p_{k},
$$

- **Source transcription:** `(k -μ)2pk,`
- **Context:** \sum E(X) = kpk,
- **Transcription note:** clean mathematical typography

### F6. equation-or-identity · PDF p.288 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
E(X) =
```

- **Source transcription:** `E(X) =`
- **Context:** \sum (k -μ)2pk, kpk, var(X) =
- **Transcription note:** expression appears truncated

### F7. equation-or-identity · PDF p.288 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
(X) =
```

- **Source transcription:** `(X) =`
- **Context:** E(X) = kpk, k
- **Transcription note:** expression appears truncated

### F8. probability · PDF p.288 · `medium`

$$
[0, 1]
$$

- **Source transcription:** `[0, 1]`
- **Context:** the probability space is the interval [0, 1] with the uni-
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F9. probability · PDF p.288 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
,_{2} 1]
```

- **Source transcription:** `2, 1]`
- **Context:** the probability space is the interval [0, 1] with the uniform distribution, then the interval [1 where μ = E(X). The mean tells us how big X is on represents a randomly chosen number between 0 and
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F10. equation-or-identity · PDF p.288 · `high`

$$
\mu = E(X)
$$

- **Source transcription:** `μ = E(X)`
- **Context:** where μ = E(X). The mean tells us how big X is on
- **Transcription note:** clean mathematical typography

### F11. equation-or-identity · PDF p.288 · `high`

$$
(X) = E(X^{2}) -E(X)^{2}.
$$

- **Source transcription:** `(X) = E(X2) -E(X)2.`
- **Context:** \int var(X), tells us how far
- **Transcription note:** clean mathematical typography

### F12. mathematical-expression · PDF p.288 · `high`

$$
p^{k}(1 -p)^{n - k}
$$

- **Source transcription:** `pk(1 -p)n-k`
- **Context:** n heads is pk = ple take an exam and you are told that their average
- **Transcription note:** clean mathematical typography

### F13. equation-or-identity · PDF p.288 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
p_{k} =
```

- **Source transcription:** `pk =`
- **Context:** n pk(1 -p)n-k, and we described that ple take an exam and you are told that their average k
- **Transcription note:** expression appears truncated

### F14. probability · PDF p.288 · `medium`

$$
{0, 1, 2,..., n}.
$$

- **Source transcription:** `{0, 1, 2,..., n}.`
- **Context:** as a distribution on the sample space {0, 1, 2,..., n}.
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F15. equation-or-identity · PDF p.289 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
, then_{2} E(X) =
```

- **Source transcription:** `2, then E(X) =`
- **Context:** ber of heads in n tosses, that is, if X is binomially distributed with parameters n and1 2n. The variance of X is1
- **Transcription note:** expression appears truncated

### F16. probability · PDF p.289 · `high`

$$
\sigma =^{1}
$$

- **Source transcription:** `σ =1`
- **Context:** with which to measure the spread of the distribution √n. This allows us to see that X/n is close to 2with probability close to 1 for large n, in accordance with experience.
- **Transcription note:** clean mathematical typography

### F17. probability · PDF p.289 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
(X_{1}+\cdot \cdot \cdot +X_{n}) = var(X_{1})+\cdot \cdot \cdot +
```

- **Source transcription:** `(X1+· · ·+Xn) = var(X1)+· · ·+`
- **Context:** with experience. More generally, if X1, X2,..., Xn are independent ranvar(Xn). It follows that if all the Xi have the same distribution with mean μ and variance σ2, then the vari-
- **Transcription note:** expression appears truncated

### F18. mathematical-expression · PDF p.289 · `high`

$$
(X_{n})
$$

- **Source transcription:** `(Xn)`
- **Context:** var(Xn). It follows that if all the Xi have the same dis-
- **Transcription note:** clean mathematical typography

### F19. equation-or-identity · PDF p.289 · `high`

$$
X = n^{- 1} (X_{1} + \cdot \cdot \cdot + X_{n})
$$

- **Source transcription:** `X = n-1(X1 + · · · + Xn)`
- **Context:** tribution with mean μ and variance σ2, then the variance of the sample average¯ n-2(nσ2) = σ2/n, which tends to zero as n tends to infinity. This observation can be used to prove that, for
- **Transcription note:** clean mathematical typography

### F20. equation-or-identity · PDF p.289 · `high`

$$
n^{- 2} (n\sigma ^{2}) = \sigma ^{2}/n
$$

- **Source transcription:** `n-2(nσ2) = σ2/n`
- **Context:** n-2(nσ2) = σ2/n, which tends to zero as n tends to
- **Transcription note:** clean mathematical typography

### F21. probability · PDF p.289 · `medium`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
X -\mu |
```

- **Source transcription:** `X -μ|`
- **Context:** infinity. This observation can be used to prove that, for any ϵ > 0, the probability that |¯ tends to zero as n tends to infinity. Thus, the sample average “converges in probability” to the mean μ.
- **Transcription note:** fragment, residual prose, or long multi-line expression


## Theorems, propositions, and theory statements

### T1. Formula / identity · PDF p.288-289 · `medium`

If X is a random variable and it takes values in a set Y, then the distribution of X is the function P defined on subsets of Y by the formula P(A) = P (X ∈ A) = P ({ω ∈ Ω : X(ω) ∈ A}).

### T2. Formula / identity · PDF p.288-289 · `medium`

It is not hard to derive the following useful alternative formula for the variance: var (X) = E (X 2) - E (X) 2.

### T3. Theory statement · PDF p.288-289 · `high`

This result is called the weak law of large numbers.

### T4. Theory statement · PDF p.288-289 · `high`

There is also a strong law of large numbers, which states that, with probability 1, the sample average of the first n variables converges to μ as n tends to infinity.

### T5. Theory statement · PDF p.288-289 · `high`

As its name suggests, the strong law is stronger than the weak law, in the sense that the weak law can be deduced from the strong law.


## Mathematical concept inventory

- **event — event** · PDF p.288
- **standard deviation — 标准偏差** · PDF p.288
- **numbers — 数** · PDF p.288
- **sample average — sample average** · PDF p.289
- **weak law of large num- — 大 num的weak law** · PDF p.289
- **bers — bers** · PDF p.289
- **strong law of large numbers — 大数的strong law** · PDF p.289
- **a random variable — 随机变量** · PDF p.288

## Expanded source cross-references

No explicit bracketed cross-reference was detected in this source interval.

## Verification boundary

Definition sentences, theory statements, and concept markers come from the PDF text layer; formulae are transcribed from math-font and geometric information. Every item retains a PDF page and confidence flag. Complex matrices, fractions, radicals, scripts, and multiline expressions should still be checked against the source PDF.

<!-- MATH-CONTENT:END -->
