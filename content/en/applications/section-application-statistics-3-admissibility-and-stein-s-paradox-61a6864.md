---
id: section-application-statistics-3-admissibility-and-stein-s-paradox-61a6864
lang: en
name: Admissibility and Stein’s Paradox
name_other: 可容许性与 Stein 悖论
name_cn: 可容许性与 Stein 悖论
name_en: Admissibility and Stein’s Paradox
kind: section
kind_label: Source section
branch: applications
branch_name: Applications & Interdisciplinary Mathematics
summary: Within “Mathematical Statistics,” this section develops the topic's definitions, questions, examples, and conceptual
  relationships for “Admissibility and Stein’s Paradox.” It is indexed as part of Applications & Interdisciplinary Mathematics
  and connected to the source hierarchy and every explicit cross-reference detected in the book.
summary_cn: 本节围绕“可容许性与 Stein 悖论”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“数理统计”以及跨学科应用知识体系中的位置。
summary_en: Within “Mathematical Statistics,” this section develops the topic's definitions, questions, examples, and conceptual
  relationships for “Admissibility and Stein’s Paradox.” It is indexed as part of Applications & Interdisciplinary Mathematics
  and connected to the source hierarchy and every explicit cross-reference detected in the book.
intuition: ''
objects:
- inadmissible
- two
- in
- James-Stein estimator
key_ideas: []
questions:
- How should a real system be modeled?
- What assumptions and errors does the model contain?
- How can mathematical structure produce actionable conclusions?
section: VII.10 §3
book_page: 918
book_page_end: 920
pdf_page: 941
pdf_page_end: 943
author: Persi Diaconis
status: null
status_cn: null
status_en: null
level: 3
value: 2.45
color: '#84cc16'
keywords:
- 可容许性与 Stein 悖论
- Admissibility and Stein’s Paradox
- VII.10 §3
- 数理统计
- Mathematical Statistics
- inadmissible
- two
- in
- James-Stein estimator
source_synopsis_en: ''
outline: []
parent: application-statistics
parent_article: application-statistics
content_status: deep-source-theory-card
translation_quality: curated
source_kind: paradox
source_sha256: 9836de5a209a64a1fb186c0bbbc1bc212935d933543dce8e65062de079d20aaf
source_character_count: 7169
content_path: en/applications/section-application-statistics-3-admissibility-and-stein-s-paradox-61a6864.md
relations:
- target: application-statistics
  type: belongs_to
  label: belongs to
  note: Admissibility and Stein’s Paradox is a source-section node nested under Mathematical Statistics.
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
math_content_version: 0.5.0
source_catalog_id: section-application-statistics-3-admissibility-and-stein-s-paradox-61a6864
definition_count: 7
theory_statement_count: 2
formula_count: 35
concept_marker_count: 4
expanded_reference_count: 0
formula_confidence:
  high: 24
  low: 6
  medium: 5
---

# Admissibility and Stein’s Paradox

> 中文：**可容许性与 Stein 悖论**

## Overview

Within “Mathematical Statistics,” this section develops the topic's definitions, questions, examples, and conceptual relationships for “Admissibility and Stein’s Paradox.” It is indexed as part of Applications & Interdisciplinary Mathematics and connected to the source hierarchy and every explicit cross-reference detected in the book.

## Knowledge-map coordinates

- Type: **Source section**
- Branch: **Applications & Interdisciplinary Mathematics**
- Source location: **VII.10 §3**
- Printed page: **918**
- PDF page: **941**
- Author: **Persi Diaconis**
- Parent article: **Mathematical Statistics** / 数理统计

## Guiding questions

- How should a real system be modeled?
- What assumptions and errors does the model contain?
- How can mathematical structure produce actionable conclusions?

## Direct connections

- **belongs to** → **Mathematical Statistics**: Admissibility and Stein’s Paradox is a source-section node nested under Mathematical Statistics.

## Provenance and scope

This is an original structural synopsis based on the source hierarchy, page coordinates, and explicit cross-references. It is not a reproduction or paragraph-by-paragraph translation of the book.

<!-- MATH-CONTENT:START -->

# Admissibility and Stein’s Paradox: complete mathematical theory card

> 中文: **Admissibility and Stein’s Paradox**

## Source and coverage

- **Source location:** VII.10 §3
- **Branch:** applications
- **Definition statements:** 7
- **Theory statements:** 2
- **Formulae:** 35
- **Concept markers:** 4
- **Explicit references:** 0

## Rigorous definitions and definitional statements

### D1. inadmissible

- **Chinese term:** inadmissible
- **Evidence:** PDF p.941-943; confidence `high`

An estimator θ ˆ is called inadmissible if there is a better estimator θ ∗, in the sense that R(θ, θ ∗) < R(θ, θ) ˆ for all θ.

### D2. Definition 2

- **Chinese term:** Definition 2
- **Evidence:** PDF p.941-943; confidence `medium`

The usual estimator is the mean: that is, if x = (x 1,..., x n), then one takes θ(x) ˆ to be (x 1 + · · · + x n)/n.

### D3. in

- **Chinese term:** in
- **Evidence:** PDF p.941-943; confidence `high`

It has been known for a long time that if the loss function L(θ, θ(x)) ˆ is defined to be (θ - θ(x)) ˆ 2, then the mean is an admissible estimator.

### D4. in

- **Chinese term:** in
- **Evidence:** PDF p.941-943; confidence `medium`

Again, the mean of the X i and the mean of the Y i make up an admissible estimator for (θ 1, θ 2).

### D5. James-Stein estimator

- **Chinese term:** James-Stein estimator
- **Evidence:** PDF p.941-943; confidence `high`

For example, if p is the number of parameters (and p ⩾ 3), then the James-Stein estimator is defined to be 1 - p - 2 θ. ˆ θ ˆ JS = ∥ θ ˆ ∥ + Here we are using the notation X + to denote the maximum of X and 0; θ stands for the vector (θ 1,..., θ p) of all the averages and ∥ θ ˆ ∥ is notation for (θ 2 1 + · · · + θ 2 p) 1 / 2.

### D6. in

- **Chinese term:** in
- **Evidence:** PDF p.941-943; confidence `high`

The proof itself has had many ramifications: it gave rise to what is called “Stein’s method” in probability theory—this is a method for proving things like the central limit theorem for complex dependent problems.

### D7. two

- **Chinese term:** 二
- **Evidence:** PDF p.941-943; confidence `medium`

Two popular ones are called empirical Bayes estimates (now widely used in genomics) and hierarchical modeling (now widely used in the assessment of education).


## Formulae and mathematical expressions

Formulae are transcribed from the PDF math fonts, script positions, and layout into Markdown LaTeX. Each item retains its Unicode source transcription, page, and confidence; `low` and `medium` items should be checked against the source page. Formula candidates that are incomplete or contain mixed prose are retained as plain-text source fragments instead of being sent to the math renderer.

### F1. mathematical-expression · PDF p.941 · `high`

$$
P_{\theta}(x)
$$

- **Source transcription:** `Pθ(x)`
- **Context:** We now have the basic ingredients: a family Pθ(x) and
- **Transcription note:** clean mathematical typography

### F2. definition · PDF p.941 · `high`

$$
R(\theta, \theta ^{\ast}) < R(\theta,\theta )
$$

- **Source transcription:** `R(θ, θ∗) < R(θ,θ)`
- **Context:** a loss function L. An estimator θ^ is called inadmissible if there is a better estimator θ∗, in the sense that for all θ. In other words, the expected loss with θ∗is less than
- **Transcription note:** clean mathematical typography

### F3. equation-or-identity · PDF p.941 · `high`

$$
X_{i} = \theta + ϵ_{i},
$$

- **Source transcription:** `Xi = θ + ϵi,`
- **Context:** Here is that story. Consider the basic measurement model 1 ⩽i ⩽n. Here Xi is the ith measurement, θ is the quantity to
- **Transcription note:** clean mathematical typography

### F4. inequality · PDF p.941 · `high`

$$
1 \le i \le n.
$$

- **Source transcription:** `1 ⩽i ⩽n.`
- **Context:** Consider the basic measurement model Xi = θ + ϵi, Here Xi is the ith measurement, θ is the quantity to be estimated, and ϵi is measurement error. The classi-
- **Transcription note:** clean mathematical typography

### F5. mathematical-expression · PDF p.941 · `high`

$$
/^{- x 2 / 2}
$$

- **Source transcription:** `-x2/2/`
- **Context:** are distributed according to the bell-shaped, or Gauss- √ 2π, -∞< x < ∞. In terms of the language we introduced earlier, the measurement
- **Transcription note:** clean mathematical typography

### F6. inequality · PDF p.941 · `high`

$$
2\pi, -\infty < x < \infty
$$

- **Source transcription:** `2π, -∞< x < ∞`
- **Context:** √ ian, curve e-x2/2/ the language we introduced earlier, the measurement space X is Rn, the parameter space Θ is R, and the
- **Transcription note:** clean mathematical typography

### F7. probability · PDF p.941 · `high`

$$
x = (x_{1}, x_{2},..., x_{n})
$$

- **Source transcription:** `x = (x1, x2,..., xn)`
- **Context:** observation x = (x1, x2,..., xn) has probability den-
- **Transcription note:** clean mathematical typography

### F8. equation-or-identity · PDF p.941 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
P_{\theta}(x) = \exp[-^{1}
```

- **Source transcription:** `Pθ(x) = exp[-1`
- **Context:** √ n 1(xi-θ)2]/(2π)n. The usual
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F9. mathematical-expression · PDF p.941 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
2\pi )^{n}
```

- **Source transcription:** `2π)n`
- **Context:** sity Pθ(x) = exp[-1 1(xi-θ)2]/(estimator is the mean: that is, if x = (x1,..., xn), then one takes θ(x)^ to be (x1 + · · · + xn)/n. It has
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F10. mathematical-expression · PDF p.941 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
(x_{1 i}-\theta )^{2}]/(
```

- **Source transcription:** `1(xi-θ)2]/(`
- **Context:** n sity Pθ(x) = exp[-1 2π)n. The usual estimator is the mean: that is, if x = (x1,..., xn),
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F11. equation-or-identity · PDF p.941 · `high`

$$
x = (x_{1},..., x_{n}),
$$

- **Source transcription:** `x = (x1,..., xn),`
- **Context:** estimator is the mean: that is, if x = (x1,..., xn),
- **Transcription note:** clean mathematical typography

### F12. definition · PDF p.941 · `medium`

$$
\theta (x)
$$

- **Source transcription:** `θ(x)`
- **Context:** 2π)n. The usual estimator is the mean: that is, if x = (x1,..., xn), been known for a long time that if the loss function L(θ,θ(x))^ is defined to be (θ -θ(x))^2, then the mean
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F13. definition · PDF p.941 · `high`

$$
(x_{1} + \cdot \cdot \cdot + x_{n})/n
$$

- **Source transcription:** `(x1 + · · · + xn)/n`
- **Context:** 2π)n. The usual estimator is the mean: that is, if x = (x1,..., xn), been known for a long time that if the loss function L(θ,θ(x))^ is defined to be (θ -θ(x))^2, then the mean
- **Transcription note:** clean mathematical typography

### F14. mathematical-expression · PDF p.941 · `high`

$$
(\theta -\theta (x))^{2}
$$

- **Source transcription:** `(θ -θ(x))^2`
- **Context:** then one takes θ(x)^ to be (x1 + · · · + xn)/n. It has been known for a long time that if the loss function is an admissible estimator. It has many other optimal properties as well (for example, it is the best linear un-
- **Transcription note:** clean mathematical typography

### F15. definition · PDF p.941 · `medium`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
L(\theta ,\theta (x))^
```

- **Source transcription:** `L(θ,θ(x))^`
- **Context:** L(θ,θ(x))^ is defined to be (θ -θ(x))^2, then the mean
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F16. mathematical-expression · PDF p.941 · `medium`

$$
L(\theta,\theta (x))
$$

- **Source transcription:** `L(θ,θ(x))`
- **Context:** then one takes θ(x)^ to be (x1 + · · · + xn)/n. It has been known for a long time that if the loss function is an admissible estimator. It has many other optimal properties as well (for example, it is the best linear un-
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F17. equation-or-identity · PDF p.942 · `high`

$$
X_{1},..., X_{n} \text{and} Y_{1},..., Y_{m}, with X_{i} = \theta _{1} + ϵ_{i}
$$

- **Source transcription:** `X1,..., Xn and Y1,..., Ym, with Xi = θ1 + ϵi`
- **Context:** ters, θ1 and θ2, say. This time we have two sets of obseras the initial guess. In the example of table 1, there are eighteen parameters, and the initial guess θ0 was the and Yj
- **Transcription note:** clean mathematical typography

### F18. equation-or-identity · PDF p.942 · `high`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
= \theta _{2} + \eta _{j}
```

- **Source transcription:** `= θ2 + ηj`
- **Context:** = θ2 + ηj. The errors ϵi and ηj are inde-
- **Transcription note:** clean mathematical typography

### F19. mathematical-expression · PDF p.942 · `high`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
L((\theta _{1}\theta _{2}), (\theta ^_{1}(x)\theta ^_{2}(y)))
```

- **Source transcription:** `L((θ1θ2), (θ^1(x)θ^2(y)))`
- **Context:** pendent and normally distributed, as above. The loss to the average 0.265. The number 0.212 that was used for this choice of θ0, ∥θ -θ0∥is the standard deviation squared errors from the two parts. Again, the mean of
- **Transcription note:** clean mathematical typography

### F20. mathematical-expression · PDF p.942 · `high`

$$
-16/∥\theta -\theta _{0}∥
$$

- **Source transcription:** `-16/∥θ -θ0∥`
- **Context:** for the shrinking is equal to 1-16/∥θ -θ0∥. (Note that
- **Transcription note:** clean mathematical typography

### F21. mathematical-expression · PDF p.942 · `high`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
(\theta _{1} -\theta ^_{1}(x))^{2} + (\theta _{2} -\theta ^_{2}(y))^{2}
```

- **Source transcription:** `(θ1 -θ^1(x))2+ (θ2 -θ^2(y))2`
- **Context:** pendent and normally distributed, as above. The loss to the average 0.265. The number 0.212 that was used for this choice of θ0, ∥θ -θ0∥is the standard deviation squared errors from the two parts. Again, the mean of
- **Transcription note:** clean mathematical typography

### F22. mathematical-expression · PDF p.942 · `high`

$$
\theta _{0}, ∥\theta -\theta _{0}∥
$$

- **Source transcription:** `θ0, ∥θ -θ0∥`
- **Context:** for this choice of θ0, ∥θ -θ0∥is the standard deviation
- **Transcription note:** clean mathematical typography

### F23. mathematical-expression · PDF p.942 · `high`

$$
(\theta _{1}, \theta _{2}).
$$

- **Source transcription:** `(θ1, θ2).`
- **Context:** the Xi and the mean of the Yi make up an admissible The mathematics used to prove inadmissibility is an elegant blend of harmonic function theory and tricky Consider the same setup with three parameters, θ1,
- **Transcription note:** clean mathematical typography

### F24. definition · PDF p.942 · `high`

$$
\theta _{2}, \theta _{3}. Again, X_{i} = \theta _{1} + ϵ_{i}, Y_{j} = \theta _{2} + \eta _{j}, Z_{k} = \theta _{3} + \delta _{k}
$$

- **Source transcription:** `θ2, θ3. Again, Xi = θ1 + ϵi, Yj = θ2 + ηj, Zk = θ3 + δk`
- **Context:** Consider the same setup with three parameters, θ1, calculus. The proof itself has had many ramifications: it gave rise to what is called “Stein’s method” in probare independent and all the error terms are normally
- **Transcription note:** clean mathematical typography

### F25. probability · PDF p.942 · `high`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
\theta \theta ^\theta ^_{2 3}^{1}(y)(x)(z) = = = (x (y (z_{1 1}^{1} + \cdot \cdot \cdot + + \cdot \cdot \cdot + + \cdot \cdot \cdot + z x y_{l m}^{n})/l)/n,)/m,
```

- **Source transcription:** `θθ^^θ^213(y)(x)(z) = = = (x (y (z111 + · · · + + · · · + + · · · + z x ylnm)/l)/n,)/m,`
- **Context:** lems. The mathematics is “robust,” since it is applicable to nonnormal error distributions, a variety of different The result has had enormous practical application. It is routinely used in problems where many param-
- **Transcription note:** clean mathematical typography

### F26. definition · PDF p.942 · `medium`

$$
1 -p -2 \theta.
$$

- **Source transcription:** `1 -p -2θ.`
- **Context:** is defined to be ent products at once, and the simultaneous estimate of θ^JS = census undercounts for each of the fifty states in the
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F27. equation-or-identity · PDF p.942 · `high`

$$
\theta ^{JS} = ∥\theta ^∥
$$

- **Source transcription:** `θ^JS =∥θ^∥`
- **Context:** 1 -p -2 θ.^ + United States. The apparent robustness of the method
- **Transcription note:** clean mathematical typography

### F28. mathematical-expression · PDF p.942 · `high`

$$
(\theta _{1},..., \theta _{p})
$$

- **Source transcription:** `(θ1,..., θp)`
- **Context:** imum of X and 0; θ stands for the vector (θ1,..., θp)
- **Transcription note:** clean mathematical typography

### F29. mathematical-expression · PDF p.942 · `medium`

$$
∥\theta ^∥
$$

- **Source transcription:** `∥θ^∥`
- **Context:** of all the averages and ∥θ^∥is notation for (θ2
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F30. mathematical-expression · PDF p.942 · `high`

$$
+ \cdot \cdot \cdot +_{1}
$$

- **Source transcription:** `1+ · · · +`
- **Context:** James-Stein estimator was derived for the bell-shaped of all the averages and ∥θ^∥is notation for (θ2 curve, it seems to work well, without special assump- θ2
- **Transcription note:** clean mathematical typography

### F31. inequality · PDF p.942 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
)_{p}^{1 / 2} .
```

- **Source transcription:** `p)1/2.`
- **Context:** curve, it seems to work well, without special assump- θ2 tions, in problems where its assumptions hold only The James-Stein estimator satisfies the inequality
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F32. mathematical-expression · PDF p.942 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
R(\theta ,\theta ^
```

- **Source transcription:** `R(θ,θ^`
- **Context:** R(θ,θ^JS) < R(θ,θ)^ for all θ, and therefore the usual
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F33. inequality · PDF p.942 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
) < R(\theta ,\theta )^
```

- **Source transcription:** `) < R(θ,θ)^`
- **Context:** R(θ,θ^JS) < R(θ,θ)^ for all θ, and therefore the usual
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F34. mathematical-expression · PDF p.942 · `high`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
∥\theta ^∥^{2}
```

- **Source transcription:** `∥θ^∥2`
- **Context:** The amount of shrinkage is small if ∥θ^∥2is large and
- **Transcription note:** clean mathematical typography

### F35. mathematical-expression · PDF p.942 · `high`

$$
x \mapsto x_{+}
$$

- **Source transcription:** `x ↦x+`
- **Context:** involves the nondifferentiable function x ↦x+.) While
- **Transcription note:** clean mathematical typography


## Theorems, propositions, and theory statements

### T1. Theorem · PDF p.941-943 · `high`

The proof itself has had many ramifications: it gave rise to what is called “Stein’s method” in probability theory—this is a method for proving things like the central limit theorem for complex dependent problems.

### T2. Theory statement · PDF p.941-943 · `medium`

(It can be shown that any admissible estimator in a normal measurement problem is an analytic function of the observations.


## Mathematical concept inventory

- **inadmissible — inadmissible** · PDF p.941
- **two — 二** · PDF p.942
- **in — in** · PDF p.942
- **James-Stein estimator — James-Stein estimator** · PDF p.942

## Expanded source cross-references

No explicit bracketed cross-reference was detected in this source interval.

## Verification boundary

Definition sentences, theory statements, and concept markers come from the PDF text layer; formulae are transcribed from math-font and geometric information. Every item retains a PDF page and confidence flag. Complex matrices, fractions, radicals, scripts, and multiline expressions should still be checked against the source PDF.

<!-- MATH-CONTENT:END -->
