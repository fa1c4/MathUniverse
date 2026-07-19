---
id: section-concept-probability-distributions-1-discrete-distributions-bf41d00
lang: en
name: Discrete Distributions
name_other: 离散分布
name_cn: 离散分布
name_en: Discrete Distributions
kind: section
kind_label: Source section
branch: probability
branch_name: Probability & Statistics
summary: Within “Probability Distributions,” this section develops the topic's definitions, questions, examples, and conceptual
  relationships for “Discrete Distributions.” It is indexed as part of Probability & Statistics and connected to the source
  hierarchy and every explicit cross-reference detected in the book.
summary_cn: 本节围绕“离散分布”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“概率分布”以及概率与统计知识体系中的位置。
summary_en: Within “Probability Distributions,” this section develops the topic's definitions, questions, examples, and conceptual
  relationships for “Discrete Distributions.” It is indexed as part of Probability & Statistics and connected to the source
  hierarchy and every explicit cross-reference detected in the book.
intuition: ''
objects:
- sample space
- probability distribution
- binomial distribution
- geometric distribution
- uniform distribution
- Bernoulli distribution with
- parameter
- Poisson distribution
key_ideas: []
questions:
- How likely is an event?
- How should averages and fluctuations be described?
- What inferences are supported by the data?
section: III.71 §1
book_page: 263
book_page_end: 264
pdf_page: 286
pdf_page_end: 287
author: James Norris
status: null
status_cn: null
status_en: null
level: 3
value: 2.45
color: '#60a5fa'
keywords:
- 离散分布
- Discrete Distributions
- III.71 §1
- 概率分布
- Probability Distributions
- sample space
- probability distribution
- binomial distribution
- geometric distribution
- uniform distribution
- Bernoulli distribution with
- parameter
- Poisson distribution
source_synopsis_en: ''
outline: []
parent: concept-probability-distributions
parent_article: concept-probability-distributions
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: d2e5b3571bf682d4af9523b37505cb6d975972b13bc236dd9ac0e48838631de6
source_character_count: 5466
content_path: en/probability/section-concept-probability-distributions-1-discrete-distributions-bf41d00.md
relations:
- target: concept-probability-distributions
  type: belongs_to
  label: belongs to
  note: Discrete Distributions is a source-section node nested under Probability Distributions.
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
math_content_version: 0.5.0
source_catalog_id: section-concept-probability-distributions-1-discrete-distributions-bf41d00
definition_count: 2
theory_statement_count: 1
formula_count: 9
concept_marker_count: 8
expanded_reference_count: 0
formula_confidence:
  medium: 2
  high: 7
---

# Discrete Distributions

> 中文：**离散分布**

## Overview

Within “Probability Distributions,” this section develops the topic's definitions, questions, examples, and conceptual relationships for “Discrete Distributions.” It is indexed as part of Probability & Statistics and connected to the source hierarchy and every explicit cross-reference detected in the book.

## Knowledge-map coordinates

- Type: **Source section**
- Branch: **Probability & Statistics**
- Source location: **III.71 §1**
- Printed page: **263**
- PDF page: **286**
- Author: **James Norris**
- Parent article: **Probability Distributions** / 概率分布

## Guiding questions

- How likely is an event?
- How should averages and fluctuations be described?
- What inferences are supported by the data?

## Direct connections

- **belongs to** → **Probability Distributions**: Discrete Distributions is a source-section node nested under Probability Distributions.

## Provenance and scope

This is an original structural synopsis based on the source hierarchy, page coordinates, and explicit cross-references. It is not a reproduction or paragraph-by-paragraph translation of the book.

<!-- MATH-CONTENT:START -->

# Discrete Distributions: complete mathematical theory card

> 中文: **Discrete Distributions**

## Source and coverage

- **Source location:** III.71 §1
- **Branch:** probability
- **Definition statements:** 2
- **Theory statements:** 1
- **Formulae:** 9
- **Concept markers:** 8
- **Explicit references:** 0

## Rigorous definitions and definitional statements

### D1. binomial distribution

- **Chinese term:** binomial 分布
- **Evidence:** PDF p.286-287; confidence `high`

So, the probability n p k (1 - p) n - k. of having exactly k successes is p k = k This is called the binomial distribution with parameters n and p.

### D2. geometric distribution

- **Chinese term:** 几何分布
- **Evidence:** PDF p.286-287; confidence `high`

It is called the geometric distribution of parameter p.


## Formulae and mathematical expressions

Formulae are transcribed from the PDF math fonts, script positions, and layout into Markdown LaTeX. Each item retains its Unicode source transcription, page, and confidence; `low` and `medium` items should be checked against the source page. Formula candidates that are incomplete or contain mixed prose are retained as plain-text source fragments instead of being sent to the math renderer.

### F1. mathematical-expression · PDF p.286 · `medium`

$$
k!(n -k)!,
$$

- **Source transcription:** `k!(n -k)!,`
- **Context:** n n! = k
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F2. mathematical-expression · PDF p.286 · `high`

$$
2^{- n}.
$$

- **Source transcription:** `2-n.`
- **Context:** n k
- **Transcription note:** clean mathematical typography

### F3. probability · PDF p.286 · `high`

$$
p^{k}(1 -p)^{n - k}
$$

- **Source transcription:** `pk(1 -p)n-k`
- **Context:** and n -k failures is pk(1 -p)n-k. So, the probability
- **Transcription note:** clean mathematical typography

### F4. mathematical-expression · PDF p.286 · `high`

$$
p^{k}(1 -p)^{n - k}.
$$

- **Source transcription:** `pk(1 -p)n-k.`
- **Context:** n k 2. Notice that our sample space is now the set of
- **Transcription note:** clean mathematical typography

### F5. mathematical-expression · PDF p.286 · `medium`

$$
{0, 1}
$$

- **Source transcription:** `{0, 1}`
- **Context:** heads, we could use the set {0, 1} instead: after one
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F6. equation-or-identity · PDF p.286 · `high`

$$
p_{k} = (1-p)^{k - 1} p.
$$

- **Source transcription:** `pk = (1-p)k-1p.`
- **Context:** k-1 failures followed by a success is pk = (1-p)k-1p.
- **Transcription note:** clean mathematical typography

### F7. probability · PDF p.286 · `high`

$$
\frac{\infty}{k}_{= 1} p_{k}
$$

- **Source transcription:** `∞k=1pk`
- **Context:** If Ω is a set of size n, then the uniform distribution to 1 is requiring that a certain infinite series (the series ability of 1/n to each element of Ω. However, it is often Now let us imagine a somewhat more complicated
- **Transcription note:** clean mathematical typography

### F8. probability · PDF p.287 · `high`

$$
p = \lambda /n.
$$

- **Source transcription:** `p = λ/n.`
- **Context:** each with probability p of success. That is, we have the binomial distribution with parameters n and p, where Notice that as n gets larger, p gets smaller. Also, the approximations just made become better and better. It
- **Transcription note:** clean mathematical typography

### F9. definition · PDF p.287 · `high`

$$
\lambda ^{- \lambda k}/k
$$

- **Source transcription:** `-λλk/k`
- **Context:** converge to pk = e-λλk/k!. These numbers define a dis-
- **Transcription note:** clean mathematical typography


## Theorems, propositions, and theory statements

### T1. Formula / identity · PDF p.286-287 · `medium`

Therefore, this formula gives us the distribution of the number of experiments up to the first success.


## Mathematical concept inventory

- **sample space — sample 空间** · PDF p.286
- **probability distribution — 概率分布** · PDF p.286
- **binomial distribution — binomial 分布** · PDF p.286
- **geometric distribution — 几何分布** · PDF p.286
- **uniform distribution — uniform 分布** · PDF p.286
- **Bernoulli distribution with — Bernoulli 分布** · PDF p.286
- **parameter — parameter** · PDF p.286
- **Poisson distribution — Poisson 分布** · PDF p.287

## Expanded source cross-references

No explicit bracketed cross-reference was detected in this source interval.

## Verification boundary

Definition sentences, theory statements, and concept markers come from the PDF text layer; formulae are transcribed from math-font and geometric information. Every item retains a PDF page and confidence flag. Complex matrices, fractions, radicals, scripts, and multiline expressions should still be checked against the source PDF.

<!-- MATH-CONTENT:END -->
