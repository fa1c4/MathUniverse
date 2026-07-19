---
id: section-field-stochastic-processes-6-stochastic-differential-equations-6f01184
lang: en
name: Stochastic Differential Equations
name_other: 随机微分方程
name_cn: 随机微分方程
name_en: Stochastic Differential Equations
kind: section
kind_label: Source section
branch: probability
branch_name: Probability & Statistics
summary: Within “Stochastic Processes,” this section develops the topic's definitions, questions, examples, and conceptual
  relationships for “Stochastic Differential Equations.” It is indexed as part of Probability & Statistics and connected to
  the source hierarchy and every explicit cross-reference detected in the book.
summary_cn: 本节围绕“随机微分方程”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“随机过程”以及概率与统计知识体系中的位置。
summary_en: Within “Stochastic Processes,” this section develops the topic's definitions, questions, examples, and conceptual
  relationships for “Stochastic Differential Equations.” It is indexed as part of Probability & Statistics and connected to
  the source hierarchy and every explicit cross-reference detected in the book.
intuition: ''
objects:
- stochastic Loewner evolution
- Loewner equation
- critical
- genealogical tree
- volatility
- diffusion
- process
- Galton-Watson tree
- with offspring distribution
- contour function
key_ideas: []
questions:
- How likely is an event?
- How should averages and fluctuations be described?
- What inferences are supported by the data?
section: IV.24 §6
book_page: 654
book_page_end: 655
pdf_page: 677
pdf_page_end: 678
author: Jean-François Le Gall
status: null
status_cn: null
status_en: null
level: 3
value: 2.45
color: '#60a5fa'
keywords:
- 随机微分方程
- Stochastic Differential Equations
- IV.24 §6
- 随机过程
- Stochastic Processes
- stochastic Loewner evolution
- Loewner equation
- critical
- genealogical tree
- volatility
- diffusion
- process
- Galton-Watson tree
- with offspring distribution
- contour function
source_synopsis_en: ''
outline: []
parent: field-stochastic-processes
parent_article: field-stochastic-processes
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: 9524a352d0c267c8cfa690e20be7261326dd512ad86386e63eab4ca7a42060c1
source_character_count: 3832
content_path: en/probability/section-field-stochastic-processes-6-stochastic-differential-equations-6f01184.md
relations:
- target: field-stochastic-processes
  type: belongs_to
  label: belongs to
  note: Stochastic Differential Equations is a source-section node nested under Stochastic Processes.
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: section-application-finance-2-derivatives-pricing-1553829
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Stochastic Differential Equations to Derivatives Pricing (VII.9 §2); 1 occurrence(s)
    are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 678
  count: 1
  evidence_en:
  - An important example can be found in the famous black-scholes model [VII.9 §2] of mathematical finance. In this model,
    the price of a share solves a
math_content_version: 0.5.0
source_catalog_id: section-field-stochastic-processes-6-stochastic-differential-equations-6f01184
definition_count: 2
theory_statement_count: 0
formula_count: 15
concept_marker_count: 10
expanded_reference_count: 1
formula_confidence:
  high: 9
  low: 2
  medium: 4
---

# Stochastic Differential Equations

> 中文：**随机微分方程**

## Overview

Within “Stochastic Processes,” this section develops the topic's definitions, questions, examples, and conceptual relationships for “Stochastic Differential Equations.” It is indexed as part of Probability & Statistics and connected to the source hierarchy and every explicit cross-reference detected in the book.

## Knowledge-map coordinates

- Type: **Source section**
- Branch: **Probability & Statistics**
- Source location: **IV.24 §6**
- Printed page: **654**
- PDF page: **677**
- Author: **Jean-François Le Gall**
- Parent article: **Stochastic Processes** / 随机过程

## Guiding questions

- How likely is an event?
- How should averages and fluctuations be described?
- What inferences are supported by the data?

## Direct connections

- **belongs to** → **Stochastic Processes**: Stochastic Differential Equations is a source-section node nested under Stochastic Processes.
- **book cross-reference** → **Derivatives Pricing**: The source explicitly points from Stochastic Differential Equations to Derivatives Pricing (1 aggregated occurrence).

## Provenance and scope

This is an original structural synopsis based on the source hierarchy, page coordinates, and explicit cross-references. It is not a reproduction or paragraph-by-paragraph translation of the book.

<!-- MATH-CONTENT:START -->

# Stochastic Differential Equations: complete mathematical theory card

> 中文: **Stochastic Differential Equations**

## Source and coverage

- **Source location:** IV.24 §6
- **Branch:** probability
- **Definition statements:** 2
- **Theory statements:** 0
- **Formulae:** 15
- **Concept markers:** 10
- **Explicit references:** 1

## Rigorous definitions and definitional statements

### D1. process

- **Chinese term:** 过程
- **Evidence:** PDF p.677-678; confidence `high`

More precisely, a solution to the above equation is defined to be a continuous stochastic process (X t) that satisfies, for every t ⩾ 0, the integral equation t t X t = X 0 + σ(X s) d B s + b(X s) d s.

### D2. volatility

- **Chinese term:** volatility
- **Evidence:** PDF p.677-678; confidence `high`

In this context, the number σ is called the volatility of the share.


## Formulae and mathematical expressions

Formulae are transcribed from the PDF math fonts, script positions, and layout into Markdown LaTeX. Each item retains its Unicode source transcription, page, and confidence; `low` and `medium` items should be checked against the source page. Formula candidates that are incomplete or contain mixed prose are retained as plain-text source fragments instead of being sent to the math renderer.

### F1. mathematical-expression · PDF p.677 · `high`

$$
(B_{t})
$$

- **Source transcription:** `(Bt)`
- **Context:** of some “one-dimensional water.”) Let (Bt) be a one-
- **Transcription note:** clean mathematical typography

### F2. equation-or-identity · PDF p.677 · `high`

$$
X_{t} = \sigma (X_{t}) dB_{t} + b(X_{t}) dt.
$$

- **Source transcription:** `Xt = σ(Xt) dBt + b(Xt) dt.`
- **Context:** The notation used for the associated stochastic differential equation is (3)
- **Transcription note:** clean mathematical typography

### F3. mathematical-expression · PDF p.678 · `high`

$$
(X_{t})
$$

- **Source transcription:** `(Xt)`
- **Context:** Here (Xt) is an unknown stochastic process. The idea
- **Transcription note:** clean mathematical typography

### F4. mathematical-expression · PDF p.678 · `high`

$$
\sigma (X_{t})
$$

- **Source transcription:** `σ(Xt)`
- **Context:** of a Brownian motion with diffusivity σ(Xt) (which is
- **Transcription note:** clean mathematical typography

### F5. mathematical-expression · PDF p.678 · `high`

$$
b(X_{t})
$$

- **Source transcription:** `b(Xt)`
- **Context:** imposed onto a linear motion at speed b(Xt). More pre-
- **Transcription note:** clean mathematical typography

### F6. equation-or-identity · PDF p.678 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
X_{t} = X_{0} + \sigma (X_{s}) dB_{s} +
```

- **Source transcription:** `Xt = X0 +σ(Xs) dBs +`
- **Context:** t large number of two-dimensional models, and their defb(Xs) ds. inition involves both linear Brownian motion and the
- **Transcription note:** expression appears truncated

### F7. mathematical-expression · PDF p.678 · `high`

$$
b(X_{s}) ds.
$$

- **Source transcription:** `b(Xs) ds.`
- **Context:** Xt = X0 + σ(Xs) dBs + inition involves both linear Brownian motion and the Notice that if σ(x) = 0 for every x, this boils down to
- **Transcription note:** clean mathematical typography

### F8. equation-or-identity · PDF p.678 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
\sigma (x) =
```

- **Source transcription:** `σ(x) =`
- **Context:** Notice that if σ(x) = 0 for every x, this boils down to
- **Transcription note:** expression appears truncated

### F9. equation-or-identity · PDF p.678 · `high`

$$
x^{\\text{prime}}(t) = b(x(t))
$$

- **Source transcription:** `x′(t) = b(x(t))`
- **Context:** the ordinary differential equation x′(t) = b(x(t)). The
- **Transcription note:** clean mathematical typography

### F10. mathematical-expression · PDF p.678 · `high`

$$
\sigma (X_{0 s}) dB_{s}
$$

- **Source transcription:** `0σ(Xs) dBs`
- **Context:** trying to give a general presentation of the relationship t stochastic integral between Brownian motion and discrete models, in this
- **Transcription note:** clean mathematical typography

### F11. equation-or-identity · PDF p.678 · `high`

$$
\sigma (x) = \sigma x \text{and} b(x) = bx, \text{where} \sigma \text{and} b
$$

- **Source transcription:** `σ(x) = σx and b(x) = bx, where σ and b`
- **Context:** stochastic differential equation of the type above with the population to its children. As for the labels, the children of the original ancestor are labeled 1, 2,..., left to constants. This is motivated by the simple idea that the
- **Transcription note:** clean mathematical typography

### F12. mathematical-expression · PDF p.678 · `medium`

$$
(1, 1), (1, 2),...
$$

- **Source transcription:** `(1, 1), (1, 2),...`
- **Context:** right, the children of 1 are labeled (1, 1), (1, 2),..., the
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F13. mathematical-expression · PDF p.678 · `medium`

$$
(2, 1), (2, 2),...
$$

- **Source transcription:** `(2, 1), (2, 2),...`
- **Context:** children of 2 are labeled (2, 1), (2, 2),..., and so on. (For
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F14. mathematical-expression · PDF p.678 · `medium`

$$
(3, 4, 2)
$$

- **Source transcription:** `(3, 4, 2)`
- **Context:** instance, the children of (3, 4, 2), if it is ever born, are
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F15. mathematical-expression · PDF p.678 · `medium`

$$
(3, 4, 2, 1), (3, 4, 2, 2),...
$$

- **Source transcription:** `(3, 4, 2, 1), (3, 4, 2, 2),...`
- **Context:** labeled (3, 4, 2, 1), (3, 4, 2, 2),....) See the left-hand side
- **Transcription note:** fragment, residual prose, or long multi-line expression


## Theorems, propositions, and theory statements

No explicit theorem-like statement was detected in this source interval.

## Mathematical concept inventory

- **stochastic Loewner evolution — stochastic Loewner evolution** · PDF p.678
- **Loewner equation — Loewner 方程** · PDF p.678
- **critical — 临界** · PDF p.678
- **genealogical tree — genealogical tree** · PDF p.678
- **volatility — volatility** · PDF p.678
- **diffusion — diffusion** · PDF p.678
- **process — 过程** · PDF p.678
- **Galton-Watson tree — Galton-Watson tree** · PDF p.678
- **with offspring distribution — offspring 分布** · PDF p.678
- **contour function — contour 函数** · PDF p.678

## Expanded source cross-references

### R1. Derivatives Pricing (VII.9 §2)

- **Chinese title:** Derivatives Pricing
- **Graph node:** `section-application-finance-2-derivatives-pricing-1553829`
- **Occurrences:** 1
- **Evidence PDF pages:** 678
> An important example can be found in the famous black-scholes model [VII.9 §2] of mathematical finance. In this model, the price of a share solves a


## Verification boundary

Definition sentences, theory statements, and concept markers come from the PDF text layer; formulae are transcribed from math-font and geometric information. Every item retains a PDF page and confidence flag. Complex matrices, fractions, radicals, scripts, and multiline expressions should still be checked against the source PDF.

<!-- MATH-CONTENT:END -->
