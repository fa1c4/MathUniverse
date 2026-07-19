---
id: section-application-medical-statistics-5-full-parametric-models-21ca52e
lang: en
name: Full Parametric Models
name_other: 完全参数模型
name_cn: 完全参数模型
name_en: Full Parametric Models
kind: section
kind_label: Source section
branch: applications
branch_name: Applications & Interdisciplinary Mathematics
summary: Within “Mathematics and Medical Statistics,” this section develops the topic's definitions, questions, examples,
  and conceptual relationships for “Full Parametric Models.” It is indexed as part of Applications & Interdisciplinary Mathematics
  and connected to the source hierarchy and every explicit cross-reference detected in the book.
summary_cn: 本节围绕“完全参数模型”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“医学统计”以及跨学科应用知识体系中的位置。
summary_en: Within “Mathematics and Medical Statistics,” this section develops the topic's definitions, questions, examples,
  and conceptual relationships for “Full Parametric Models.” It is indexed as part of Applications & Interdisciplinary Mathematics
  and connected to the source hierarchy and every explicit cross-reference detected in the book.
intuition: ''
objects:
- likelihood
- maximum-likelihood estimate
- Cox regression model
- baseline hazard function
key_ideas: []
questions:
- How should a real system be modeled?
- What assumptions and errors does the model contain?
- How can mathematical structure produce actionable conclusions?
section: VII.11 §5
book_page: 924
book_page_end: 925
pdf_page: 947
pdf_page_end: 948
author: David J. Spiegelhalter
status: null
status_cn: null
status_en: null
level: 3
value: 2.45
color: '#84cc16'
keywords:
- 完全参数模型
- Full Parametric Models
- VII.11 §5
- 医学统计
- Mathematics and Medical Statistics
- likelihood
- maximum-likelihood estimate
- Cox regression model
- baseline hazard function
source_synopsis_en: ''
outline: []
parent: application-medical-statistics
parent_article: application-medical-statistics
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: b05edecb140910291b2baf342c1e92199ec2d60ec7dd84047a7a58134d72c78c
source_character_count: 6298
content_path: en/applications/section-application-medical-statistics-5-full-parametric-models-21ca52e.md
relations:
- target: application-medical-statistics
  type: belongs_to
  label: belongs to
  note: Full Parametric Models is a source-section node nested under Mathematics and Medical Statistics.
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: section-article-i-3-some-fundamental-mathematical-definitions-5-5-integration-9b3e904
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Full Parametric Models to Integration (I.3 §5.5); 1 occurrence(s) are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 947
  count: 1
  evidence_en:
  - From this and the fundamental theorem of calculus [I.3 §5.5] it follows that p(t | θ) = - d S(t | θ)/ d t . The hazard
    function h(t | θ) d t is the risk of death in the
math_content_version: 0.5.0
source_catalog_id: section-application-medical-statistics-5-full-parametric-models-21ca52e
definition_count: 4
theory_statement_count: 1
formula_count: 19
concept_marker_count: 4
expanded_reference_count: 1
formula_confidence:
  high: 12
  low: 3
  medium: 4
---

# Full Parametric Models

> 中文：**完全参数模型**

## Overview

Within “Mathematics and Medical Statistics,” this section develops the topic's definitions, questions, examples, and conceptual relationships for “Full Parametric Models.” It is indexed as part of Applications & Interdisciplinary Mathematics and connected to the source hierarchy and every explicit cross-reference detected in the book.

## Knowledge-map coordinates

- Type: **Source section**
- Branch: **Applications & Interdisciplinary Mathematics**
- Source location: **VII.11 §5**
- Printed page: **924**
- PDF page: **947**
- Author: **David J. Spiegelhalter**
- Parent article: **Mathematics and Medical Statistics** / 医学统计

## Guiding questions

- How should a real system be modeled?
- What assumptions and errors does the model contain?
- How can mathematical structure produce actionable conclusions?

## Direct connections

- **belongs to** → **Mathematics and Medical Statistics**: Full Parametric Models is a source-section node nested under Mathematics and Medical Statistics.
- **book cross-reference** → **Integration**: The source explicitly points from Full Parametric Models to Integration (1 aggregated occurrence).

## Provenance and scope

This is an original structural synopsis based on the source hierarchy, page coordinates, and explicit cross-references. It is not a reproduction or paragraph-by-paragraph translation of the book.

<!-- MATH-CONTENT:START -->

# Full Parametric Models: complete mathematical theory card

> 中文: **Full Parametric Models**

## Source and coverage

- **Source location:** VII.11 §5
- **Branch:** applications
- **Definition statements:** 4
- **Theory statements:** 1
- **Formulae:** 19
- **Concept markers:** 4
- **Explicit references:** 1

## Rigorous definitions and definitional statements

### D1. Definition 1

- **Chinese term:** Definition 1
- **Evidence:** PDF p.947-948; confidence `medium`

That is, we assume that the survival function belongs to some natural class of functions, each of which can be fully parametrized by a small number of parameters, collectively denoted by θ.

### D2. Definition 2

- **Chinese term:** Definition 2
- **Evidence:** PDF p.947-948; confidence `medium`

For example, suppose we assume an exponential survival function with mean survival time θ, so that the probability of surviving beyond time t is S(t | θ) = e - t/θ.

### D3. Definition 3

- **Chinese term:** Definition 3
- **Evidence:** PDF p.947-948; confidence `medium`

For instance, were the mean postdiagnosis survival to be θ = 1000 days, an exponential model would imply a constant 1/1000 risk of dying each day, regardless of how long the patient had already survived after diagnosis.

### D4. likelihood

- **Chinese term:** likelihood
- **Evidence:** PDF p.947-948; confidence `medium`

Mathematics and Medical Statistics (a) (b) Log-likelihood -1 Likelihood -2 -3 Mean survival Mean survival Figure 2 Likelihood and log-likelihood for mean survival time θ for lymphoma patients presenting with clinical symptoms. of failures.


## Formulae and mathematical expressions

Formulae are transcribed from the PDF math fonts, script positions, and layout into Markdown LaTeX. Each item retains its Unicode source transcription, page, and confidence; `low` and `medium` items should be checked against the source page. Formula candidates that are incomplete or contain mixed prose are retained as plain-text source fragments instead of being sent to the math renderer.

### F1. probability · PDF p.947 · `high`

$$
h(t|\theta ) = p(t|\theta )/S(t|\theta ).
$$

- **Source transcription:** `h(t|θ) = p(t|θ)/S(t|θ).`
- **Context:** to time t. Using the laws of elementary probability we find that For example, suppose we assume an exponential survival function with mean survival time θ, so that the
- **Transcription note:** clean mathematical typography

### F2. probability · PDF p.947 · `high`

$$
.^{- t/\theta}
$$

- **Source transcription:** `-t/θ.`
- **Context:** probability of surviving beyond time t is S(t|θ) = e-t/θ.
- **Transcription note:** clean mathematical typography

### F3. probability · PDF p.947 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
S(t|\theta ) =
```

- **Source transcription:** `S(t|θ) =`
- **Context:** probability of surviving beyond time t is S(t|θ) = e-t/θ.
- **Transcription note:** expression appears truncated

### F4. mathematical-expression · PDF p.947 · `high`

$$
/\theta ^{- t/\theta}
$$

- **Source transcription:** `-t/θ/θ`
- **Context:** The density is p(t|θ) = e-t/θ/θ. Therefore, the haz-
- **Transcription note:** clean mathematical typography

### F5. equation-or-identity · PDF p.947 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
p(t|\theta ) =
```

- **Source transcription:** `p(t|θ) =`
- **Context:** The density is p(t|θ) = e-t/θ/θ. Therefore, the haz-
- **Transcription note:** expression appears truncated

### F6. equation-or-identity · PDF p.947 · `high`

$$
h(t|\theta ) = 1/\theta
$$

- **Source transcription:** `h(t|θ) = 1/θ`
- **Context:** ard function is a constant h(t|θ) = 1/θ, so that 1/θ
- **Transcription note:** clean mathematical typography

### F7. mathematical-expression · PDF p.947 · `medium`

$$
p(t|\theta )
$$

- **Source transcription:** `p(t|θ)`
- **Context:** tion p(t|θ) but considers it as a function of θ rather
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F8. mathematical-expression · PDF p.947 · `medium`

$$
S(t|\theta )
$$

- **Source transcription:** `S(t|θ)`
- **Context:** a censored time contributes S(t|θ). If, for example, we
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F9. mathematical-expression · PDF p.947 · `high`

$$
/\theta ^{- t/\theta},
$$

- **Source transcription:** `-t/θ/θ,`
- **Context:** an observed failure time contributes p(t|θ) = e-t/θ/θ,
- **Transcription note:** clean mathematical typography

### F10. equation-or-identity · PDF p.947 · `high`

$$
L(\theta ) =_{i \in} \theta ^{- 1} e^{- t i /\theta}
$$

- **Source transcription:** `L(θ) =i∈θ-1e-ti/θ`
- **Context:** e-ti/θ= θ-nOe-T/θ. i∈Cens Here “Obs” and “Cens” indicate the sets of observed
- **Transcription note:** clean mathematical typography

### F11. equation-or-identity · PDF p.947 · `high`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
=^{- t i /\theta} \theta ^{- n O} e^{- T/\theta} .
```

- **Source transcription:** `-ti/θ= θ-nOe-T/θ.`
- **Context:** θ-1e-ti/θ L(θ) =
- **Transcription note:** clean mathematical typography

### F12. equation-or-identity · PDF p.947 · `high`

$$
LL(\theta ) = -T/\theta -n_{O} \log \theta.
$$

- **Source transcription:** `LL(θ) = -T/θ -nO log θ.`
- **Context:** 68.3 years: figure 2 shows both the likelihood and its logarithm We note that the vertical axis for the likelihood is unlabeled since only relative likelihood is important.
- **Transcription note:** clean mathematical typography

### F13. equation-or-identity · PDF p.947 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
S(t|\theta ) = p(x|\theta ) dx = 1 -
```

- **Source transcription:** `S(t|θ) =p(x|θ) dx = 1 -`
- **Context:** ∞ t p(x|θ) dx.
- **Transcription note:** expression appears truncated

### F14. mathematical-expression · PDF p.947 · `medium`

$$
p(x|\theta ) dx.
$$

- **Source transcription:** `p(x|θ) dx.`
- **Context:** S(t|θ) = p(x|θ) dx = 1 - t From this and the fundamental theorem of calcu-
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F15. equation-or-identity · PDF p.947 · `high`

$$
\theta ^ = T/n
$$

- **Source transcription:** `θ^ = T/n`
- **Context:** and equating to 0 reveals that θ^ = T/nObs = 3.4 years,
- **Transcription note:** clean mathematical typography

### F16. equation-or-identity · PDF p.947 · `high`

$$
p(t|\theta ) = -dS(t|\theta )/dt
$$

- **Source transcription:** `p(t|θ) = -dS(t|θ)/dt`
- **Context:** t From this and the fundamental theorem of calcuhazard function h(t|θ) dt is the risk of death in the VII.
- **Transcription note:** clean mathematical typography

### F17. mathematical-expression · PDF p.947 · `medium`

$$
h(t|\theta )
$$

- **Source transcription:** `h(t|θ)`
- **Context:** hazard function h(t|θ) dt is the risk of death in the
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F18. mathematical-expression · PDF p.948 · `high`

$$
h_{0}(t)
$$

- **Source transcription:** `h0(t)`
- **Context:** Here h0(t) is a baseline hazard function and β is typ-
- **Transcription note:** clean mathematical typography

### F19. equation-or-identity · PDF p.948 · `high`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
=^{\beta \cdot x}
```

- **Source transcription:** `β·x=`
- **Context:** risk factor vector is x = 0, since then eβ·x= 1. More
- **Transcription note:** clean mathematical typography


## Theorems, propositions, and theory statements

### T1. Theorem · PDF p.947-948 · `high`

That is, ∞ t S(t | θ) = p(x | θ) d x = 1 - p(x | θ) d x. t From this and the fundamental theorem of calculus [I.3 §5.5] it follows that p(t | θ) = - d S(t | θ)/ d t.


## Mathematical concept inventory

- **likelihood — likelihood** · PDF p.947
- **maximum-likelihood estimate — maximum-likelihood estimate** · PDF p.947
- **Cox regression model — Cox regression 模型** · PDF p.948
- **baseline hazard function — baseline hazard 函数** · PDF p.948

## Expanded source cross-references

### R1. Integration (I.3 §5.5)

- **Chinese title:** Integration
- **Graph node:** `section-article-i-3-some-fundamental-mathematical-definitions-5-5-integration-9b3e904`
- **Occurrences:** 1
- **Evidence PDF pages:** 947
> From this and the fundamental theorem of calculus [I.3 §5.5] it follows that p(t | θ) = - d S(t | θ)/ d t. The hazard function h(t | θ) d t is the risk of death in the


## Verification boundary

Definition sentences, theory statements, and concept markers come from the PDF text layer; formulae are transcribed from math-font and geometric information. Every item retains a PDF page and confidence flag. Complex matrices, fractions, radicals, scripts, and multiline expressions should still be checked against the source PDF.

<!-- MATH-CONTENT:END -->
