---
id: section-application-finance-2-3-risk-neutral-pricing-c5cea7f
lang: en
name: Risk-Neutral Pricing
name_other: 风险中性定价
name_cn: 风险中性定价
name_en: Risk-Neutral Pricing
kind: section
kind_label: Source section
branch: applications
branch_name: Applications & Interdisciplinary Mathematics
summary: Within “The Mathematics of Money,” this section develops the topic's definitions, questions, examples, and conceptual
  relationships for “Risk-Neutral Pricing.” It is indexed as part of Applications & Interdisciplinary Mathematics and connected
  to the source hierarchy and every explicit cross-reference detected in the book.
summary_cn: 本节围绕“风险中性定价”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“货币与金融数学”以及跨学科应用知识体系中的位置。
summary_en: Within “The Mathematics of Money,” this section develops the topic's definitions, questions, examples, and conceptual
  relationships for “Risk-Neutral Pricing.” It is indexed as part of Applications & Interdisciplinary Mathematics and connected
  to the source hierarchy and every explicit cross-reference detected in the book.
intuition: ''
objects:
- risk-neutral pricing
- discounted prices
- equivalent
- risk neutral
- only
- variance gamma model
key_ideas: []
questions:
- How should a real system be modeled?
- What assumptions and errors does the model contain?
- How can mathematical structure produce actionable conclusions?
section: VII.9 §2.3
book_page: 912
book_page_end: 913
pdf_page: 935
pdf_page_end: 936
author: Mark Joshi
status: null
status_cn: null
status_en: null
level: 4
value: 1.9200000000000002
color: '#84cc16'
keywords:
- 风险中性定价
- Risk-Neutral Pricing
- VII.9 §2.3
- 货币与金融数学
- The Mathematics of Money
- risk-neutral pricing
- discounted prices
- equivalent
- risk neutral
- only
- variance gamma model
source_synopsis_en: ''
outline: []
parent: section-application-finance-2-derivatives-pricing-1553829
parent_article: application-finance
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: fe16fe37c90e604671eab8fd4c9b9b2f0bc2a170c2b72aa5e7ca052b6933d008
source_character_count: 4371
content_path: en/applications/section-application-finance-2-3-risk-neutral-pricing-c5cea7f.md
relations:
- target: section-application-finance-2-derivatives-pricing-1553829
  type: belongs_to
  label: belongs to
  note: Risk-Neutral Pricing is a source-section node nested under Derivatives Pricing.
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: section-field-stochastic-processes-4-ito-s-formula-and-martingales-8688c12
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Risk-Neutral Pricing to Itô’s Formula and Martingales (IV.24 §4); 1 occurrence(s)
    are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 935
  count: 1
  evidence_en:
  - 'the ultimate unfair game: the player can only make money. By contrast, a martingale [IV.24 §4] encapsulates the notion
    of a fair game: it is a random process'
- target: section-concept-probability-distributions-2-probability-spaces-de71a72
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Risk-Neutral Pricing to Probability Spaces (III.71 §2); 1 occurrence(s) are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 935
  count: 1
  evidence_en:
  - 'introducing martingales into the analysis: by changing the probability measure [III.71 §2] that one uses. If you look
    back at the definition of arbitrage, you'
math_content_version: 0.5.0
source_catalog_id: section-application-finance-2-3-risk-neutral-pricing-c5cea7f
definition_count: 5
theory_statement_count: 4
formula_count: 2
concept_marker_count: 7
expanded_reference_count: 2
formula_confidence:
  high: 2
---

# Risk-Neutral Pricing

> 中文：**风险中性定价**

## Overview

Within “The Mathematics of Money,” this section develops the topic's definitions, questions, examples, and conceptual relationships for “Risk-Neutral Pricing.” It is indexed as part of Applications & Interdisciplinary Mathematics and connected to the source hierarchy and every explicit cross-reference detected in the book.

## Knowledge-map coordinates

- Type: **Source section**
- Branch: **Applications & Interdisciplinary Mathematics**
- Source location: **VII.9 §2.3**
- Printed page: **912**
- PDF page: **935**
- Author: **Mark Joshi**
- Parent article: **Mathematics of Money** / 货币与金融数学

## Guiding questions

- How should a real system be modeled?
- What assumptions and errors does the model contain?
- How can mathematical structure produce actionable conclusions?

## Direct connections

- **belongs to** → **Derivatives Pricing**: Risk-Neutral Pricing is a source-section node nested under Derivatives Pricing.
- **book cross-reference** → **Itô’s Formula and Martingales**: The source explicitly points from Risk-Neutral Pricing to Itô’s Formula and Martingales (1 aggregated occurrence).
- **book cross-reference** → **Probability Spaces**: The source explicitly points from Risk-Neutral Pricing to Probability Spaces (1 aggregated occurrence).

## Provenance and scope

This is an original structural synopsis based on the source hierarchy, page coordinates, and explicit cross-references. It is not a reproduction or paragraph-by-paragraph translation of the book.

<!-- MATH-CONTENT:START -->

# Risk-Neutral Pricing: complete mathematical theory card

> 中文: **Risk-Neutral Pricing**

## Source and coverage

- **Source location:** VII.9 §2.3
- **Branch:** applications
- **Definition statements:** 5
- **Theory statements:** 4
- **Formulae:** 2
- **Concept markers:** 7
- **Explicit references:** 2

## Rigorous definitions and definitional statements

### D1. Definition 1

- **Chinese term:** Definition 1
- **Evidence:** PDF p.935-936; confidence `medium`

After all, why buy shares if their mean return is no better than that of a bond that carries no risk?

### D2. equivalent

- **Chinese term:** equivalent
- **Evidence:** PDF p.935-936; confidence `medium`

Two measures with the same sets of measure zero are said to be equivalent.

### D3. Definition 3

- **Chinese term:** Definition 3
- **Evidence:** PDF p.935-936; confidence `medium`

This means that we can change the term μ.

### D4. Definition 4

- **Chinese term:** Definition 4
- **Evidence:** PDF p.935-936; confidence `medium`

(The extra 2 σ 2 in the drift comes from the concavity of the coor- - 1 dinate change to log-space.) This means that the expectation has been taken in such a way that shares do not carry any greater return, on average, than bonds.

### D5. risk neutral

- **Chinese term:** risk neutral
- **Evidence:** PDF p.935-936; confidence `medium`

(An investor who does not demand such compensation is said to be risk neutral.) However, now that we are measuring expectations differently, we have managed to build an equivalent model in which this is no longer the case.


## Formulae and mathematical expressions

Formulae are transcribed from the PDF math fonts, script positions, and layout into Markdown LaTeX. Each item retains its Unicode source transcription, page, and confidence; `low` and `medium` items should be checked against the source page. Formula candidates that are incomplete or contain mixed prose are retained as plain-text source fragments instead of being sent to the math renderer.

### F1. equation-or-identity · PDF p.935 · `high`

$$
\mu = r -^{1}
$$

- **Source transcription:** `μ = r -1`
- **Context:** A good value to choose turns out to be μ = r -1
- **Transcription note:** clean mathematical typography

### F2. equation-or-identity · PDF p.936 · `high`

$$
E(S/B_{t}) = S/B_{0}
$$

- **Source transcription:** `E(S/Bt) = S/B0`
- **Context:** With this value of μ, one has ian motion with drift. In particular, market crashes (8) occur. For example, in October 1987 the stock market
- **Transcription note:** clean mathematical typography


## Theorems, propositions, and theory statements

### T1. Theorem · PDF p.935-936 · `high`

A theorem of Girsanov says that if you change the drift of a Brownian motion, then the measure that you derive from it will be equivalent to the measure you had before.

### T2. Theory statement · PDF p.935-936 · `medium`

Of course, this merely shows that the price is nonarbitrageable, rather than that it is the only nonarbitrageable price.

### T3. Theory statement · PDF p.935-936 · `medium`

However, work by Harrison and Kreps (1979) and by Harrison and Pliska (1981) shows that if a system of prices is nonarbitrageable, then there must be an equivalent martingale measure.

### T4. Theorem · PDF p.935-936 · `high`

Not surprisingly, a theorem from pure mathematics, the Feynman- Kac theorem, joins the two approaches together by stating that certain second-order linear partial differential equations can be solved by taking expectations of diffusive processes.


## Mathematical concept inventory

- **risk-neutral pricing — 风险中性定价** · PDF p.935
- **discounted prices — discounted prices** · PDF p.935
- **equivalent — equivalent** · PDF p.935
- **risk neutral — risk neutral** · PDF p.936
- **only — only** · PDF p.936
- **vari- — vari** · PDF p.936
- **ance gamma model — ance gamma 模型** · PDF p.936

## Expanded source cross-references

### R1. Probability Spaces (III.71 §2)

- **Chinese title:** Probability Spaces
- **Graph node:** `section-concept-probability-distributions-2-probability-spaces-de71a72`
- **Occurrences:** 1
- **Evidence PDF pages:** 935
> introducing martingales into the analysis: by changing the probability measure [III.71 §2] that one uses. If you look back at the definition of arbitrage, you

### R2. Itô’s Formula and Martingales (IV.24 §4)

- **Chinese title:** Itô’s Formula and Martingales
- **Graph node:** `section-field-stochastic-processes-4-ito-s-formula-and-martingales-8688c12`
- **Occurrences:** 1
- **Evidence PDF pages:** 935
> the ultimate unfair game: the player can only make money. By contrast, a martingale [IV.24 §4] encapsulates the notion of a fair game: it is a random process


## Verification boundary

Definition sentences, theory statements, and concept markers come from the PDF text layer; formulae are transcribed from math-font and geometric information. Every item retains a PDF page and confidence flag. Complex matrices, fractions, radicals, scripts, and multiline expressions should still be checked against the source PDF.

<!-- MATH-CONTENT:END -->
