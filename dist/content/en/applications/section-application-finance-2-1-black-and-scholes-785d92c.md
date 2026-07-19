---
id: section-application-finance-2-1-black-and-scholes-785d92c
lang: en
name: Black and Scholes
name_other: Black 与 Scholes
name_cn: Black 与 Scholes
name_en: Black and Scholes
kind: section
kind_label: Source section
branch: applications
branch_name: Applications & Interdisciplinary Mathematics
summary: Within “The Mathematics of Money,” this section develops the topic's definitions, questions, examples, and conceptual
  relationships for “Black and Scholes.” It is indexed as part of Applications & Interdisciplinary Mathematics and connected
  to the source hierarchy and every explicit cross-reference detected in the book.
summary_cn: 本节围绕“Black 与 Scholes”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“货币与金融数学”以及跨学科应用知识体系中的位置。
summary_en: Within “The Mathematics of Money,” this section develops the topic's definitions, questions, examples, and conceptual
  relationships for “Black and Scholes.” It is indexed as part of Applications & Interdisciplinary Mathematics and connected
  to the source hierarchy and every explicit cross-reference detected in the book.
intuition: ''
objects:
- dynamic
- arbitrage
- portfolio
- logarithm
- drift
- volatility
- riskless profit
- Black-Scholes
- equation
key_ideas: []
questions:
- How should a real system be modeled?
- What assumptions and errors does the model contain?
- How can mathematical structure produce actionable conclusions?
section: VII.9 §2.1
book_page: 910
book_page_end: 912
pdf_page: 933
pdf_page_end: 935
author: Mark Joshi
status: null
status_cn: null
status_en: null
level: 4
value: 1.9200000000000002
color: '#84cc16'
keywords:
- Black 与 Scholes
- Black and Scholes
- VII.9 §2.1
- 货币与金融数学
- The Mathematics of Money
- dynamic
- arbitrage
- portfolio
- logarithm
- drift
- volatility
- riskless profit
- Black-Scholes
- equation
source_synopsis_en: ''
outline: []
parent: section-application-finance-2-derivatives-pricing-1553829
parent_article: application-finance
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: 6f667b8707f9a15a9c49d88048e7e91bbde97c1b241e10b40af885bf5979fae4
source_character_count: 6040
content_path: en/applications/section-application-finance-2-1-black-and-scholes-785d92c.md
relations:
- target: section-application-finance-2-derivatives-pricing-1553829
  type: belongs_to
  label: belongs to
  note: Black and Scholes is a source-section node nested under Derivatives Pricing.
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: section-article-i-3-some-fundamental-mathematical-definitions-5-4-partial-differential-equations-ae45c9a
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Black and Scholes to Partial Differential Equations (I.3 §5.4); 1 occurrence(s)
    are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 935
  count: 1
  evidence_en:
  - ables, setting τ = T - t and X = log S , then the BS equation becomes the heat equation [I.3 §5.4] with an extra first-order
    term which can easily be removed. This
- target: field-stochastic-processes
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Black and Scholes to Stochastic Processes (IV.24); 1 occurrence(s) are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 933
  count: 1
  evidence_en:
  - laid down by Bachelier (1900) in his thesis; his mathematical study of brownian motion [IV.24] preceded (1)
math_content_version: 0.5.0
source_catalog_id: section-application-finance-2-1-black-and-scholes-785d92c
definition_count: 5
theory_statement_count: 6
formula_count: 17
concept_marker_count: 9
expanded_reference_count: 2
formula_confidence:
  high: 16
  low: 1
---

# Black and Scholes

> 中文：**Black 与 Scholes**

## Overview

Within “The Mathematics of Money,” this section develops the topic's definitions, questions, examples, and conceptual relationships for “Black and Scholes.” It is indexed as part of Applications & Interdisciplinary Mathematics and connected to the source hierarchy and every explicit cross-reference detected in the book.

## Knowledge-map coordinates

- Type: **Source section**
- Branch: **Applications & Interdisciplinary Mathematics**
- Source location: **VII.9 §2.1**
- Printed page: **910**
- PDF page: **933**
- Author: **Mark Joshi**
- Parent article: **Mathematics of Money** / 货币与金融数学

## Guiding questions

- How should a real system be modeled?
- What assumptions and errors does the model contain?
- How can mathematical structure produce actionable conclusions?

## Direct connections

- **belongs to** → **Derivatives Pricing**: Black and Scholes is a source-section node nested under Derivatives Pricing.
- **book cross-reference** → **Partial Differential Equations**: The source explicitly points from Black and Scholes to Partial Differential Equations (1 aggregated occurrence).
- **book cross-reference** → **Stochastic Processes**: The source explicitly points from Black and Scholes to Stochastic Processes (1 aggregated occurrence).

## Provenance and scope

This is an original structural synopsis based on the source hierarchy, page coordinates, and explicit cross-references. It is not a reproduction or paragraph-by-paragraph translation of the book.

<!-- MATH-CONTENT:START -->

# Black and Scholes: complete mathematical theory card

> 中文: **Black and Scholes**

## Source and coverage

- **Source location:** VII.9 §2.1
- **Branch:** applications
- **Definition statements:** 5
- **Theory statements:** 6
- **Formulae:** 17
- **Concept markers:** 9
- **Explicit references:** 2

## Rigorous definitions and definitional statements

### D1. logarithm

- **Chinese term:** logarithm
- **Evidence:** PDF p.933-935; confidence `medium`

It is natural to model them by means of a Brownian motion with an extra “drift term.” This is what Black and Scholes did, except that it was the logarithm of the share price S = S t that was assumed to follow a Brownian motion W t with a drift.

### D2. drift

- **Chinese term:** drift
- **Evidence:** PDF p.933-935; confidence `high`

(3) Notice that the expectation of log S is log S 0 + μt, so it changes at a rate μ, which is called the drift.

### D3. volatility

- **Chinese term:** volatility
- **Evidence:** PDF p.933-935; confidence `medium`

The term σ is known as the volatility.

### D4. Definition 4

- **Chinese term:** Definition 4
- **Evidence:** PDF p.933-935; confidence `medium`

This means that the expected behavior of the share’s future mean price does not affect the price of the call option; our beliefs about the probability that the option will be used do not affect its price.

### D5. Definition 5

- **Chinese term:** Definition 5
- **Evidence:** PDF p.933-935; confidence `medium`

This means that the value of an option behaves in a similar way to time-reversed heat: it diffuses and spreads out the farther back one gets from the option’s expiry and the more uncertainty there is about the value of the share at time T.


## Formulae and mathematical expressions

Formulae are transcribed from the PDF math fonts, script positions, and layout into Markdown LaTeX. Each item retains its Unicode source transcription, page, and confidence; `low` and `medium` items should be checked against the source page. Formula candidates that are incomplete or contain mixed prose are retained as plain-text source fragments instead of being sent to the math renderer.

### F1. equation-or-identity · PDF p.934 · `high`

$$
(S, t, r, \sigma, T) = S\Phi (d_{1}) -Ke^{- r(T - t)} \Phi (d_{2}),
$$

- **Source transcription:** `(S, t, r, σ, T) = SΦ(d1) -Ke-r(T-t)Φ(d2),`
- **Context:** 100 108 116 124 132 140 Share price (4) d1 =log(S/K) + (r + σ 2/2)(T -t)
- **Transcription note:** clean mathematical typography

### F2. equation-or-identity · PDF p.934 · `high`

$$
d_{1} =\log(S/K) + (r +T - \sigma 2t/2)(T -t)
$$

- **Source transcription:** `d1 =log(S/K) + (r +T - σ 2t/2)(T -t)`
- **Context:** BS(S, t, r, σ, T) = SΦ(d1) -Ke-r(T-t)Φ(d2), (4) d2 =log(S/K) + (r -σ 2/2)(T -t) √
- **Transcription note:** clean mathematical typography

### F3. equation-or-identity · PDF p.934 · `high`

$$
d_{2} =\log(S/K) + (r -T -\sigma 2t/2)(T -t)
$$

- **Source transcription:** `d2 =log(S/K) + (r -T -σ 2t/2)(T -t)`
- **Context:** σ T -t
- **Transcription note:** clean mathematical typography

### F4. equation-or-identity · PDF p.934 · `high`

$$
S = S_{t}
$$

- **Source transcription:** `S = St`
- **Context:** share price S = St that was assumed to follow a Brown-
- **Transcription note:** clean mathematical typography

### F5. mathematical-expression · PDF p.934 · `high`

$$
-\infty, \Phi (x)
$$

- **Source transcription:** `-∞, Φ(x)`
- **Context:** to ∞, Φ(x) tends to 1, and as x tends to -∞, Φ(x) tends
- **Transcription note:** clean mathematical typography

### F6. mathematical-expression · PDF p.934 · `high`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
\infty , \Phi (x)
```

- **Source transcription:** `∞, Φ(x)`
- **Context:** to ∞, Φ(x) tends to 1, and as x tends to -∞, Φ(x) tends
- **Transcription note:** clean mathematical typography

### F7. inequality · PDF p.934 · `high`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
\infty if S_{T} > K
```

- **Source transcription:** `∞if ST > K`
- **Context:** to 0. If we let t tend to T, we find that d1 and d2 tend tively rather than additively. (For example, we measure inflation in terms of percentage increases.) They also if ST < K. It follows that the price C(S, t) converges to
- **Transcription note:** clean mathematical typography

### F8. inequality · PDF p.934 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
(S_{T} /K) > 0) and to -\infty
```

- **Source transcription:** `(ST /K) > 0) and to -∞`
- **Context:** to 0. If we let t tend to T, we find that d1 and d2 tend tively rather than additively. (For example, we measure inflation in terms of percentage increases.) They also if ST < K. It follows that the price C(S, t) converges to
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F9. inequality · PDF p.934 · `high`

$$
S_{T} < K
$$

- **Source transcription:** `ST < K`
- **Context:** if ST < K. It follows that the price C(S, t) converges to
- **Transcription note:** clean mathematical typography

### F10. mathematical-expression · PDF p.934 · `high`

$$
(S_{T} -K, 0)
$$

- **Source transcription:** `(ST -K, 0)`
- **Context:** max(ST -K, 0), which is the value of a call option at
- **Transcription note:** clean mathematical typography

### F11. equation-or-identity · PDF p.934 · `high`

$$
B S_{t} = = \log B_{0}e S_{rt 0}. + \mu t + \sigma W_{t},
$$

- **Source transcription:** `B St = = log B0e Srt0. + μt + σWt,`
- **Context:** figure 1. There are a number of interesting aspects to this (3) and most important result is that the price is unique.
- **Transcription note:** clean mathematical typography

### F12. mathematical-expression · PDF p.934 · `high`

$$
S_{0} + \mu t
$$

- **Source transcription:** `S0 + μt`
- **Context:** Notice that the expectation of log S is log S0 + μt, so it
- **Transcription note:** clean mathematical typography

### F13. mathematical-expression · PDF p.935 · `high`

$$
\sigma _{2} 2S^{2} \partial ^{2}C
$$

- **Source transcription:** `2σ 2S2 ∂2C`
- **Context:** ential equation (PDE) now known as the Black-Scholes equation, or BS equation for short: ∂t+ rS ∂C ∂C
- **Transcription note:** clean mathematical typography

### F14. mathematical-expression · PDF p.935 · `high`

$$
\partial t+ rS \partial C
$$

- **Source transcription:** `∂t+ rS ∂C`
- **Context:** equation, or BS equation for short: 2σ 2S2 ∂2C ∂C ∂S+ 1
- **Transcription note:** clean mathematical typography

### F15. mathematical-expression · PDF p.935 · `high`

$$
\partial C \partial S+ 1
$$

- **Source transcription:** `∂C∂S+ 1`
- **Context:** 2σ 2S2 ∂2C ∂t+ rS ∂C ∂S2 = rC. This part of the proof did not rely on the derivative
- **Transcription note:** clean mathematical typography

### F16. equation-or-identity · PDF p.935 · `high`

$$
\partial S_{2} = rC.
$$

- **Source transcription:** `∂S2 = rC.`
- **Context:** ∂C ∂S+ 1 This part of the proof did not rely on the derivative being a call option: there is in fact a large class of
- **Transcription note:** clean mathematical typography

### F17. equation-or-identity · PDF p.935 · `high`

$$
\tau = T -t
$$

- **Source transcription:** `τ = T -t`
- **Context:** ables, setting τ = T -t and X = log S, then the BS equa-
- **Transcription note:** clean mathematical typography


## Theorems, propositions, and theory statements

### T1. Theory statement · PDF p.933-935 · `medium`

They showed that, under certain reasonable assumptions, it was possible to use the principle of no arbitrage to guarantee a unique price for a call option.

### T2. Theory statement · PDF p.933-935 · `medium`

The result of Black and Scholes was deduced by extending the principle of no arbitrage to encompass the idea that an arbitrage could result not just from static VII.9.

### T3. Theory statement · PDF p.933-935 · `medium`

It is this principle of no dynamic arbitrage that underpins derivatives pricing.

### T4. Formula / identity · PDF p.933-935 · `medium`

In order to properly formulate the principle, we have to use the language of probability theory.

### T5. Formula / identity · PDF p.933-935 · `medium`

There are a number of interesting aspects to this result that go far beyond the formula itself.

### T6. Formula / identity · PDF p.933-935 · `medium`

A second fact, which may seem rather paradoxical, is that μ, the drift, does not appear anywhere in the Black- Scholes formula.


## Mathematical concept inventory

- **dynamic — dynamic** · PDF p.934
- **arbitrage — arbitrage** · PDF p.934
- **portfolio — portfolio** · PDF p.934
- **logarithm — logarithm** · PDF p.934
- **drift — drift** · PDF p.934
- **volatility — volatility** · PDF p.934
- **riskless profit — riskless profit** · PDF p.934
- **Black-Scholes — Black-Scholes** · PDF p.935
- **equation — 方程** · PDF p.935

## Expanded source cross-references

### R1. Partial Differential Equations (I.3 §5.4)

- **Chinese title:** 偏微分方程
- **Graph node:** `section-article-i-3-some-fundamental-mathematical-definitions-5-4-partial-differential-equations-ae45c9a`
- **Occurrences:** 1
- **Evidence PDF pages:** 935
> ables, setting τ = T - t and X = log S, then the BS equation becomes the heat equation [I.3 §5.4] with an extra first-order term which can easily be removed. This

### R2. Stochastic Processes (IV.24)

- **Chinese title:** 随机过程
- **Graph node:** `field-stochastic-processes`
- **Occurrences:** 1
- **Evidence PDF pages:** 933
> laid down by Bachelier (1900) in his thesis; his mathematical study of brownian motion [IV.24] preceded (1)


## Verification boundary

Definition sentences, theory statements, and concept markers come from the PDF text layer; formulae are transcribed from math-font and geometric information. Every item retains a PDF page and confidence flag. Complex matrices, fractions, radicals, scripts, and multiline expressions should still be checked against the source PDF.

<!-- MATH-CONTENT:END -->
