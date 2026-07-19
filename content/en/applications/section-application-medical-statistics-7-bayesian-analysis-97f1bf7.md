---
id: section-application-medical-statistics-7-bayesian-analysis-97f1bf7
lang: en
name: Bayesian Analysis
name_other: 贝叶斯分析
name_cn: 贝叶斯分析
name_en: Bayesian Analysis
kind: section
kind_label: Source section
branch: applications
branch_name: Applications & Interdisciplinary Mathematics
summary: Within “Mathematics and Medical Statistics,” this section develops the topic's definitions, questions, examples,
  and conceptual relationships for “Bayesian Analysis.” It is indexed as part of Applications & Interdisciplinary Mathematics
  and connected to the source hierarchy and every explicit cross-reference detected in the book.
summary_cn: 本节围绕“贝叶斯分析”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“医学统计”以及跨学科应用知识体系中的位置。
summary_en: Within “Mathematics and Medical Statistics,” this section develops the topic's definitions, questions, examples,
  and conceptual relationships for “Bayesian Analysis.” It is indexed as part of Applications & Interdisciplinary Mathematics
  and connected to the source hierarchy and every explicit cross-reference detected in the book.
intuition: ''
objects:
- Bayes’s theorem
- before
- after
- inverse-Gamma
- distribution
key_ideas: []
questions:
- How should a real system be modeled?
- What assumptions and errors does the model contain?
- How can mathematical structure produce actionable conclusions?
section: VII.11 §7
book_page: 926
book_page_end: 927
pdf_page: 949
pdf_page_end: 950
author: David J. Spiegelhalter
status: null
status_cn: null
status_en: null
level: 3
value: 2.45
color: '#84cc16'
keywords:
- 贝叶斯分析
- Bayesian Analysis
- VII.11 §7
- 医学统计
- Mathematics and Medical Statistics
- Bayes’s theorem
- before
- after
- inverse-Gamma
- distribution
source_synopsis_en: ''
outline: []
parent: application-medical-statistics
parent_article: application-medical-statistics
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: 08d18558cf17b2d5e686b084ea482d165da037eacc4e4feb15681f17a61b5919
source_character_count: 4257
content_path: en/applications/section-application-medical-statistics-7-bayesian-analysis-97f1bf7.md
relations:
- target: application-medical-statistics
  type: belongs_to
  label: belongs to
  note: Bayesian Analysis is a source-section node nested under Mathematics and Medical Statistics.
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: concept-bayesian-analysis
  type: explains
  label: explains
  note: The source section Bayesian Analysis directly explains or develops the knowledge node Bayesian Analysis.
  directed: true
  weight: 0.78
  hidden: false
  layer: source-alignment
- target: section-concept-probability-distributions-4-random-variables-mean-and-variance-b470cd0
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Bayesian Analysis to Random Variables, Mean, and Variance (III.71 §4); 1 occurrence(s)
    are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 949
  count: 1
  evidence_en:
  - The Influence of Mathematics [III.71 §4] with probability distributions and therefore making probabilistic statements
    about them. For exam-
math_content_version: 0.5.0
source_catalog_id: section-application-medical-statistics-7-bayesian-analysis-97f1bf7
definition_count: 4
theory_statement_count: 5
formula_count: 3
concept_marker_count: 5
expanded_reference_count: 1
formula_confidence:
  medium: 2
  high: 1
---

# Bayesian Analysis

> 中文：**贝叶斯分析**

## Overview

Within “Mathematics and Medical Statistics,” this section develops the topic's definitions, questions, examples, and conceptual relationships for “Bayesian Analysis.” It is indexed as part of Applications & Interdisciplinary Mathematics and connected to the source hierarchy and every explicit cross-reference detected in the book.

## Knowledge-map coordinates

- Type: **Source section**
- Branch: **Applications & Interdisciplinary Mathematics**
- Source location: **VII.11 §7**
- Printed page: **926**
- PDF page: **949**
- Author: **David J. Spiegelhalter**
- Parent article: **Mathematics and Medical Statistics** / 医学统计

## Guiding questions

- How should a real system be modeled?
- What assumptions and errors does the model contain?
- How can mathematical structure produce actionable conclusions?

## Direct connections

- **belongs to** → **Mathematics and Medical Statistics**: Bayesian Analysis is a source-section node nested under Mathematics and Medical Statistics.
- **explains** → **Bayesian Analysis**: The source section Bayesian Analysis directly explains or develops the knowledge node Bayesian Analysis.
- **book cross-reference** → **Random Variables, Mean, and Variance**: The source explicitly points from Bayesian Analysis to Random Variables, Mean, and Variance (1 aggregated occurrence).

## Provenance and scope

This is an original structural synopsis based on the source hierarchy, page coordinates, and explicit cross-references. It is not a reproduction or paragraph-by-paragraph translation of the book.

<!-- MATH-CONTENT:START -->

# Bayesian Analysis: complete mathematical theory card

> 中文: **贝叶斯分析**

## Source and coverage

- **Source location:** VII.11 §7
- **Branch:** applications
- **Definition statements:** 4
- **Theory statements:** 5
- **Formulae:** 3
- **Concept markers:** 5
- **Explicit references:** 1

## Rigorous definitions and definitional statements

### D1. Definition 1

- **Chinese term:** Definition 1
- **Evidence:** PDF p.949-950; confidence `medium`

For example, in the Bayesian framework one could express one’s uncertainty about a survival curve by saying that one had assessed that the probability that the mean survival time was greater than three years was 0.

### D2. Definition 2

- **Chinese term:** Definition 2
- **Evidence:** PDF p.949-950; confidence `medium`

As a simple example, suppose that previous studies of lymphoma had suggested that mean survival times of patients presenting with clinical symptoms probably lie between three and six years, with values of around four years being most plausible.

### D3. distribution

- **Chinese term:** 分布
- **Evidence:** PDF p.949-950; confidence `medium`

By integrating the posterior distribution above three years, we find that the posterior probability that the mean survival is greater than three years is 0.90.

### D4. distribution

- **Chinese term:** 分布
- **Evidence:** PDF p.949-950; confidence `medium`

Mathematics and Medical Statistics Likelihood Prior Posterior Mean survival Figure 4 Prior, likelihood, and posterior distributions for mean survival time θ for patients presenting with symptoms.


## Formulae and mathematical expressions

Formulae are transcribed from the PDF math fonts, script positions, and layout into Markdown LaTeX. Each item retains its Unicode source transcription, page, and confidence; `low` and `medium` items should be checked against the source page. Formula candidates that are incomplete or contain mixed prose are retained as plain-text source fragments instead of being sent to the math renderer.

### F1. mathematical-expression · PDF p.949 · `medium`

$$
p(t|\theta )
$$

- **Source transcription:** `p(t|θ)`
- **Context:** at the data) with a likelihood p(t|θ) (how likely you
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F2. probability · PDF p.949 · `medium`

$$
p(\theta |t)
$$

- **Source transcription:** `p(θ|t)`
- **Context:** tribution p(θ|t) (a distribution representing the rela-
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F3. probability · PDF p.949 · `high`

$$
p(\theta |t) = p(t|\theta )p(\theta )/p(t).
$$

- **Source transcription:** `p(θ|t) = p(t|θ)p(θ)/p(t).`
- **Context:** Bayes’s theorem is a basic result in probability theory. It states that, for two random quantities t and θ, In itself this is a very simple fact, but when θ represents parameters in a model, the use of this theorem rep-
- **Transcription note:** clean mathematical typography


## Theorems, propositions, and theory statements

### T1. Theorem · PDF p.949-950 · `high`

Bayesian Analysis Bayes’s theorem is a basic result in probability theory.

### T2. Theory statement · PDF p.949-950 · `medium`

It states that, for two random quantities t and θ, p(θ | t) = p(t | θ)p(θ)/p(t).

### T3. Theorem · PDF p.949-950 · `high`

In itself this is a very simple fact, but when θ represents parameters in a model, the use of this theorem represents a different philosophy of statistical modeling.

### T4. Theorem · PDF p.949-950 · `high`

The major step in using Bayes’s theorem for inference is in considering parameters as random variables VII.

### T5. Theorem · PDF p.949-950 · `high`

To make such an assessment, one can combine a “prior” distribution p(θ) (a distribution representing the relative plausibility of different values of θ before you look at the data) with a likelihood p(t | θ) (how likely you were to observe the data t with that value of θ) and then use Bayes’s theorem to provide a “posterior” distribution p(θ | t) (a distribution representing the relative plausibility of different values of θ after you look at the data).


## Mathematical concept inventory

- **Bayes’s theorem — Bayes’s 定理** · PDF p.949
- **before — 之前** · PDF p.949
- **after — 之后** · PDF p.949
- **inverse-Gamma — inverse-Gamma** · PDF p.949
- **distribution — 分布** · PDF p.949

## Expanded source cross-references

### R1. Random Variables, Mean, and Variance (III.71 §4)

- **Chinese title:** Random Variables, Mean, and Variance
- **Graph node:** `section-concept-probability-distributions-4-random-variables-mean-and-variance-b470cd0`
- **Occurrences:** 1
- **Evidence PDF pages:** 949
> The Influence of Mathematics [III.71 §4] with probability distributions and therefore making probabilistic statements about them. For exam-


## Verification boundary

Definition sentences, theory statements, and concept markers come from the PDF text layer; formulae are transcribed from math-font and geometric information. Every item retains a PDF page and confidence flag. Complex matrices, fractions, radicals, scripts, and multiline expressions should still be checked against the source PDF.

<!-- MATH-CONTENT:END -->
