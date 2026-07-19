---
id: section-field-stochastic-processes-4-ito-s-formula-and-martingales-8688c12
lang: en
name: Itô’s Formula and Martingales
name_other: Itô 公式与鞅
name_cn: Itô 公式与鞅
name_en: Itô’s Formula and Martingales
kind: section
kind_label: Source section
branch: probability
branch_name: Probability & Statistics
summary: Within “Stochastic Processes,” this section develops the topic's definitions, questions, examples, and conceptual
  relationships for “Itô’s Formula and Martingales.” It is indexed as part of Probability & Statistics and connected to the
  source hierarchy and every explicit cross-reference detected in the book.
summary_cn: 本节围绕“Itô 公式与鞅”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“随机过程”以及概率与统计知识体系中的位置。
summary_en: Within “Stochastic Processes,” this section develops the topic's definitions, questions, examples, and conceptual
  relationships for “Itô’s Formula and Martingales.” It is indexed as part of Probability & Statistics and connected to the
  source hierarchy and every explicit cross-reference detected in the book.
intuition: ''
objects:
- second
- stochastic integral
- Itô’s formula
- Itô term
- martingale
- independent
- quadratic variation
- gradient
- martingale problem
- well-posed
key_ideas: []
questions:
- How likely is an event?
- How should averages and fluctuations be described?
- What inferences are supported by the data?
section: IV.24 §4
book_page: 651
book_page_end: 652
pdf_page: 674
pdf_page_end: 675
author: Jean-François Le Gall
status: null
status_cn: null
status_en: null
level: 3
value: 2.45
color: '#60a5fa'
keywords:
- Itô 公式与鞅
- Itô’s Formula and Martingales
- IV.24 §4
- 随机过程
- Stochastic Processes
- second
- stochastic integral
- Itô’s formula
- Itô term
- martingale
- independent
- quadratic variation
- gradient
- martingale problem
- well-posed
source_synopsis_en: ''
outline: []
parent: field-stochastic-processes
parent_article: field-stochastic-processes
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: fc378405da137b908120608c25c4fc8b073983b8103f025d2bb371a298f70c78
source_character_count: 8696
content_path: en/probability/section-field-stochastic-processes-4-ito-s-formula-and-martingales-8688c12.md
relations:
- target: field-stochastic-processes
  type: belongs_to
  label: belongs to
  note: Itô’s Formula and Martingales is a source-section node nested under Stochastic Processes.
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: section-article-i-3-some-fundamental-mathematical-definitions-5-5-integration-9b3e904
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Itô’s Formula and Martingales to Integration (I.3 §5.5); 1 occurrence(s) are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 674
  count: 1
  evidence_en:
  - n the fundamental theorem of calculus [I.3 §5.5] implies that this argument is indeed correct if the
- target: section-article-i-3-some-fundamental-mathematical-definitions-5-4-partial-differential-equations-ae45c9a
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Itô’s Formula and Martingales to Partial Differential Equations (I.3 §5.4); 1 occurrence(s)
    are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 675
  count: 1
  evidence_en:
  - cian Δ f (for reasons that are explained in some fundamental mathematical definitions [I.3 §5.4]), and we therefore arrive
    at the formula
- target: section-application-finance-2-3-risk-neutral-pricing-c5cea7f
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Itô’s Formula and Martingales to Risk-Neutral Pricing (VII.9 §2.3); 1 occurrence(s)
    are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 675
  count: 1
  evidence_en:
  - and Varadhan (1979), and also the mathematics of money [VII.9 §2.3]). The introduction of a suitable martingale problem
    is often the most convenient way
math_content_version: 0.5.0
source_catalog_id: section-field-stochastic-processes-4-ito-s-formula-and-martingales-8688c12
definition_count: 5
theory_statement_count: 11
formula_count: 53
concept_marker_count: 11
expanded_reference_count: 3
formula_confidence:
  high: 45
  medium: 5
  low: 3
---

# Itô’s Formula and Martingales

> 中文：**Itô 公式与鞅**

## Overview

Within “Stochastic Processes,” this section develops the topic's definitions, questions, examples, and conceptual relationships for “Itô’s Formula and Martingales.” It is indexed as part of Probability & Statistics and connected to the source hierarchy and every explicit cross-reference detected in the book.

## Knowledge-map coordinates

- Type: **Source section**
- Branch: **Probability & Statistics**
- Source location: **IV.24 §4**
- Printed page: **651**
- PDF page: **674**
- Author: **Jean-François Le Gall**
- Parent article: **Stochastic Processes** / 随机过程

## Guiding questions

- How likely is an event?
- How should averages and fluctuations be described?
- What inferences are supported by the data?

## Direct connections

- **belongs to** → **Stochastic Processes**: Itô’s Formula and Martingales is a source-section node nested under Stochastic Processes.
- **book cross-reference** → **Integration**: The source explicitly points from Itô’s Formula and Martingales to Integration (1 aggregated occurrence).
- **book cross-reference** → **Partial Differential Equations**: The source explicitly points from Itô’s Formula and Martingales to Partial Differential Equations (1 aggregated occurrence).
- **book cross-reference** → **Risk-Neutral Pricing**: The source explicitly points from Itô’s Formula and Martingales to Risk-Neutral Pricing (1 aggregated occurrence).

## Provenance and scope

This is an original structural synopsis based on the source hierarchy, page coordinates, and explicit cross-references. It is not a reproduction or paragraph-by-paragraph translation of the book.

<!-- MATH-CONTENT:START -->

# Itô’s Formula and Martingales: complete mathematical theory card

> 中文: **Itô’s Formula and Martingales**

## Source and coverage

- **Source location:** IV.24 §4
- **Branch:** probability
- **Definition statements:** 5
- **Theory statements:** 11
- **Formulae:** 53
- **Concept markers:** 11
- **Explicit references:** 3

## Rigorous definitions and definitional statements

### D1. stochastic integral

- **Chinese term:** stochastic integral
- **Evidence:** PDF p.674-675; confidence `high`

This suggests that the first sum should also converge to a limit, which indeed it does: the limit is called the stochastic integral and is t 0 f ′ (B s) d B s.

### D2. Itô’s formula

- **Chinese term:** Itô’S 公式
- **Evidence:** PDF p.674-675; confidence `medium`

More precisely, one ends up with written the formula t t f ′ (B s) d B s + 1 f ′′ (B s) d s, f(B t) = f(B 0) + (1) which is known as Itô’s formula.

### D3. gradient

- **Chinese term:** gradient
- **Evidence:** PDF p.674-675; confidence `high`

It is called the gradient of f at y (or “grad f ” for short).

### D4. martingale problem

- **Chinese term:** martingale 问题
- **Evidence:** PDF p.674-675; confidence `high`

To state a martingale problem for a stochastic process (X t) t ⩾ 0 is to give a collection of martingales defined as functionals of this stochastic process—just as M f above is defined as a certain function of (B s) s ⩾ 0.

### D5. martingale problem

- **Chinese term:** martingale 问题
- **Evidence:** PDF p.674-675; confidence `medium`

The martingale problem is said to be well-posed if it characterizes the distribution of the given stochastic process.


## Formulae and mathematical expressions

Formulae are transcribed from the PDF math fonts, script positions, and layout into Markdown LaTeX. Each item retains its Unicode source transcription, page, and confidence; `low` and `medium` items should be checked against the source page. Formula candidates that are incomplete or contain mixed prose are retained as plain-text source fragments instead of being sent to the math renderer.

### F1. mathematical-expression · PDF p.674 · `high`

$$
f^{\\text{prime}}(x)
$$

- **Source transcription:** `f′(x)`
- **Context:** that we are told the values of f′(x) at 0, 1/n, 2/n,...,
- **Transcription note:** clean mathematical typography

### F2. mathematical-expression · PDF p.674 · `medium`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
, 1/n, 2/n, . . . ,
```

- **Source transcription:** `, 1/n, 2/n,...,`
- **Context:** that we are told the values of f′(x) at 0, 1/n, 2/n,...,
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F3. mathematical-expression · PDF p.674 · `medium`

$$
(n -1)/n
$$

- **Source transcription:** `(n -1)/n`
- **Context:** (n -1)/n for some large positive integer n and are
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F4. mathematical-expression · PDF p.674 · `medium`

$$
f(1) -f(0)
$$

- **Source transcription:** `f(1) -f(0)`
- **Context:** asked to estimate f(1) -f(0). If the derivative f′
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F5. equation-or-identity · PDF p.674 · `high`

$$
f(x_{j + 1} ) -f(x_{j}) = (x_{j + 1} -x_{j})f^{\\text{prime}}(x_{j})
$$

- **Source transcription:** `f(xj+1) -f(xj) = (xj+1 -xj)f′(xj)`
- **Context:** (n -1)/n for some large positive integer n and are asked to estimate f(1) -f(0). If the derivative f′ did not vary too rapidly, then we would expect the difference f((j + 1)/n) -f(j/n) to be approximately
- **Transcription note:** clean mathematical typography

### F6. mathematical-expression · PDF p.674 · `high`

$$
(x_{2 j + 1} -x_{j})^{2}f \\text{prime} \\text{prime} (x_{j}).
$$

- **Source transcription:** `2(xj+1 -xj)2f ′′(xj).`
- **Context:** n, is typically +1 n-1 \sum
- **Transcription note:** clean mathematical typography

### F7. mathematical-expression · PDF p.674 · `high`

$$
f((j + 1)/n) -f(j/n)
$$

- **Source transcription:** `f((j + 1)/n) -f(j/n)`
- **Context:** f(xj+1) -f(xj) = (xj+1 -xj)f′(xj) did not vary too rapidly, then we would expect the (1/n)f′(j/n), so a good approximation ought to be (Of course, now we are assuming that the second deriva-
- **Transcription note:** clean mathematical typography

### F8. mathematical-expression · PDF p.674 · `high`

$$
(1/n)f^{\\text{prime}}(j/n)
$$

- **Source transcription:** `(1/n)f′(j/n)`
- **Context:** (1/n)f′(j/n), so a good approximation ought to be
- **Transcription note:** clean mathematical typography

### F9. mathematical-expression · PDF p.674 · `medium`

$$
n -1
$$

- **Source transcription:** `n -1`
- **Context:** (1/n)f′(j/n), so a good approximation ought to be (Of course, now we are assuming that the second derivative f′′exists and is continuous.) Notice that in the f′(0) + f′
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F10. mathematical-expression · PDF p.674 · `high`

$$
+ f^{\\text{prime}} + \cdot \cdot \cdot + f^{\\text{prime}}
$$

- **Source transcription:** `+ f′+ · · · + f′`
- **Context:** tive f′′exists and is continuous.) Notice that in the f′(0) + f′. example f(x) = x2just considered, f′′(x) = 2 for
- **Transcription note:** clean mathematical typography

### F11. mathematical-expression · PDF p.674 · `high`

$$
f^{\\text{prime}}(0) + f^{\\text{prime}}
$$

- **Source transcription:** `f′(0) + f′`
- **Context:** n -1 tive f′′exists and is continuous.) Notice that in the + f′ + · · · + f′
- **Transcription note:** clean mathematical typography

### F12. equation-or-identity · PDF p.674 · `high`

$$
f(x) = x^{2}
$$

- **Source transcription:** `f(x) = x2`
- **Context:** example f(x) = x2just considered, f′′(x) = 2 for
- **Transcription note:** clean mathematical typography

### F13. equation-or-identity · PDF p.674 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
f^{′′} (x) =
```

- **Source transcription:** `f′′(x) =`
- **Context:** example f(x) = x2just considered, f′′(x) = 2 for
- **Transcription note:** expression appears truncated

### F14. mathematical-expression · PDF p.674 · `high`

$$
f(x_{n}) -f(x_{0})
$$

- **Source transcription:** `f(xn) -f(x0)`
- **Context:** f(xn) -f(x0) is well-approximated by
- **Transcription note:** clean mathematical typography

### F15. mathematical-expression · PDF p.674 · `high`

$$
(x_{j + 1} -x_{j})f^{\\text{prime}}(x_{j}) +1
$$

- **Source transcription:** `(xj+1 -xj)f′(xj) +1`
- **Context:** n-1 \sum (xj+1 -xj)2f′′(xj). j=0
- **Transcription note:** clean mathematical typography

### F16. equation-or-identity · PDF p.674 · `high`

$$
(x_{j = 0 j + 1} -x_{j})^{2}f^{\\text{prime} \\text{prime} } (x_{j}).
$$

- **Source transcription:** `j=0(xj+1 -xj)2f′′(xj).`
- **Context:** \sum (xj+1 -xj)f′(xj) +1 t 0f ′′(Bs) ds. This suggests that the
- **Transcription note:** clean mathematical typography

### F17. equation-or-identity · PDF p.674 · `high`

$$
j=0
$$

- **Source transcription:** `j=0`
- **Context:** x0, x1, x2,..., xn are the positions of a random walk with step size 1/√n. Suppose that f is a function with a well-behaved derivative, and that we know the val- Now let us think about what happens to these two
- **Transcription note:** clean mathematical typography

### F18. mathematical-expression · PDF p.674 · `high`

$$
f^{\\text{prime}}(x) at x_{0}, x_{1},..., x_{n - 1}
$$

- **Source transcription:** `f′(x) at x0, x1,..., xn-1`
- **Context:** a well-behaved derivative, and that we know the val- Now let us think about what happens to these two Brownian motion Bt. A relatively straightforward argument, based on the fact that (xj+1 -xj)2is just the
- **Transcription note:** clean mathematical typography

### F19. mathematical-expression · PDF p.674 · `high`

$$
f(x_{n}) -f(x_{0}).
$$

- **Source transcription:** `f(xn) -f(x0).`
- **Context:** a well-behaved derivative, and that we know the val- Now let us think about what happens to these two Brownian motion Bt. A relatively straightforward argument, based on the fact that (xj+1 -xj)2is just the
- **Transcription note:** clean mathematical typography

### F20. mathematical-expression · PDF p.674 · `high`

$$
(x_{j + 1} -x_{j})^{2}
$$

- **Source transcription:** `(xj+1 -xj)2`
- **Context:** ment, based on the fact that (xj+1 -xj)2is just the
- **Transcription note:** clean mathematical typography

### F21. mathematical-expression · PDF p.674 · `high`

$$
f(x_{j + 1} ) -f(x_{j})
$$

- **Source transcription:** `f(xj+1) -f(xj)`
- **Context:** then we will comment that f(xj+1) -f(xj) is approx-
- **Transcription note:** clean mathematical typography

### F22. probability · PDF p.674 · `high`

$$
(x_{j + 1} -x_{j})f^{\\text{prime}}(x_{j})
$$

- **Source transcription:** `(xj+1 -xj)f′(xj)`
- **Context:** then we will comment that f(xj+1) -f(xj) is approxreciprocal of the number of steps, shows that the limiting distribution of the second sum exists and is given by the integral1
- **Transcription note:** clean mathematical typography

### F23. mathematical-expression · PDF p.674 · `high`

$$
f_{0} \\text{prime} \\text{prime} (B_{s})
$$

- **Source transcription:** `0f ′′(Bs)`
- **Context:** 0f ′′(Bs) ds. This suggests that the
- **Transcription note:** clean mathematical typography

### F24. limit · PDF p.674 · `high`

$$
(x_{1} -x_{0})f^{\\text{prime}}(x_{0}) + (x+ \cdot \cdot \cdot +_{2} -x_{1})f (x^{\\text{prime}}(x_{n} -_{1})x_{n - 1} )f_{\\text{prime}}(x_{n - 1} ).
$$

- **Source transcription:** `(x1 -x0)f′(x0) + (x+ · · · +2 -x1)f (x′(xn -1)xn-1)f′(xn-1).`
- **Context:** estimate of first sum should also converge to a limit, which indeed written the formula
- **Transcription note:** clean mathematical typography

### F25. mathematical-expression · PDF p.674 · `high`

$$
f_{0} \\text{prime} (B_{s})
$$

- **Source transcription:** `0f ′(Bs)`
- **Context:** 0f ′(Bs) dBs. More precisely, one ends up with
- **Transcription note:** clean mathematical typography

### F26. mathematical-expression · PDF p.674 · `high`

$$
f^{\\text{prime}}(B_{s}) dB_{s} +1
$$

- **Source transcription:** `f′(Bs) dBs +1`
- **Context:** t f′′(Bs) ds, (1)
- **Transcription note:** clean mathematical typography

### F27. mathematical-expression · PDF p.674 · `high`

$$
f^{\\text{prime} \\text{prime} } (B_{s}) ds,
$$

- **Source transcription:** `f′′(Bs) ds,`
- **Context:** t f′(Bs) dBs +1 (1)
- **Transcription note:** clean mathematical typography

### F28. equation-or-identity · PDF p.674 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
f(B_{t}) = f(B_{0}) +
```

- **Source transcription:** `f(Bt) = f(B0) +`
- **Context:** Now it is not obvious that this will still be a good estimate. The reason is that, typically, the random walk will have gone backwards and forwards, covering the same ground several times before reaching its eventual des-
- **Transcription note:** expression appears truncated

### F29. equation-or-identity · PDF p.674 · `high`

$$
f (x_{j + 1} ) -f(x_{j}) = x^{2}
$$

- **Source transcription:** `f (xj+1) -f(xj) = x2`
- **Context:** f (x) = x2and let x0 = 0. In this case, Why, one might wonder, is this interesting? If we j+1-x2 wish to estimate the difference between two values of a
- **Transcription note:** clean mathematical typography

### F30. mathematical-expression · PDF p.674 · `high`

$$
-_{j + 1}x^{2}
$$

- **Source transcription:** `j+1-x2`
- **Context:** Why, one might wonder, is this interesting? If we f (xj+1) -f(xj) = x2 wish to estimate the difference between two values of a j
- **Transcription note:** clean mathematical typography

### F31. mathematical-expression · PDF p.674 · `high`

$$
(x_{j + 1} -x_{j})2x_{j} + (x_{j + 1} -x_{j})^{2}.
$$

- **Source transcription:** `(xj+1 -xj)2xj + (xj+1 -xj)2.`
- **Context:** and a simple calculation shows that this is equal to smooth path rather than a very wiggly one? The point, For any fixed sample path, the two sides of the above formula are just numbers, but if we think of Bt as a ran-
- **Transcription note:** clean mathematical typography

### F32. mathematical-expression · PDF p.675 · `high`

$$
\nabla f(B_{s}) \cdot dB_{s} +1
$$

- **Source transcription:** `∇f(Bs) · dBs +1`
- **Context:** t f(Bt) = f(B0) + Δf (Bs) ds.
- **Transcription note:** clean mathematical typography

### F33. definition · PDF p.675 · `high`

$$
\Delta f (B_{s}) ds.
$$

- **Source transcription:** `Δf (Bs) ds.`
- **Context:** ∇f(Bs) · dBs +1 f(Bt) = f(B0) + The stochastic integral term is defined formally in terms of one-dimensional stochastic integrals in the
- **Transcription note:** clean mathematical typography

### F34. inequality · PDF p.675 · `high`

$$
s \le t,
$$

- **Source transcription:** `s ⩽t,`
- **Context:** cess (Mt)t⩾0 with the property that, whenever s ⩽t,
- **Transcription note:** clean mathematical typography

### F35. inequality · PDF p.675 · `high`

$$
(M_{t})_{t \ge 0}
$$

- **Source transcription:** `(Mt)t⩾0`
- **Context:** cess (Mt)t⩾0 with the property that, whenever s ⩽t,
- **Transcription note:** clean mathematical typography

### F36. mathematical-expression · PDF p.675 · `high`

$$
\partial f(B_{s}) dB^{j}
$$

- **Source transcription:** `∂f(Bs) dBj`
- **Context:** d \sum ∇f(Bs) · dBs = s.
- **Transcription note:** clean mathematical typography

### F37. equation-or-identity · PDF p.675 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
\nabla f(B_{s}) \cdot dB_{s} =
```

- **Source transcription:** `∇f(Bs) · dBs =`
- **Context:** ∂f (Bs) dBj s. ∂xj
- **Transcription note:** expression appears truncated

### F38. equation-or-identity · PDF p.675 · `high`

$$
\partial x_{j = 1 j}
$$

- **Source transcription:** `j=1∂xj`
- **Context:** ∇f(Bs) · dBs = s. Since stochastic integrals are martingales, the stochastic process
- **Transcription note:** clean mathematical typography

### F39. mathematical-expression · PDF p.675 · `high`

$$
M_{t} -M_{s}
$$

- **Source transcription:** `Mt -Ms`
- **Context:** Mt -Ms is not independent of the values of Mr with
- **Transcription note:** clean mathematical typography

### F40. mathematical-expression · PDF p.675 · `high`

$$
M_{t} -M_{s},
$$

- **Source transcription:** `Mt -Ms,`
- **Context:** r ⩽s: all one knows is that the expectation of Mt -Ms,
- **Transcription note:** clean mathematical typography

### F41. equation-or-identity · PDF p.675 · `high`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
=_{t} f(B_{t}) -1
```

- **Source transcription:** `t= f(Bt) -1`
- **Context:** chastic process t Mf Δf(Bs) ds
- **Transcription note:** clean mathematical typography

### F42. mathematical-expression · PDF p.675 · `high`

$$
\Delta f(B_{s}) ds
$$

- **Source transcription:** `Δf(Bs) ds`
- **Context:** t= f(Bt) -1 Mf is (under appropriate conditions on f) a martingale. This observation leads to the martingale problem for
- **Transcription note:** clean mathematical typography

### F43. inequality · PDF p.675 · `high`

$$
(X_{t})_{t \ge 0}
$$

- **Source transcription:** `(Xt)t⩾0`
- **Context:** a stochastic process (Xt)t⩾0 is to give a collection of
- **Transcription note:** clean mathematical typography

### F44. inequality · PDF p.675 · `high`

$$
(B_{s})_{s \ge 0}
$$

- **Source transcription:** `(Bs)s⩾0`
- **Context:** tion of (Bs)s⩾0. The martingale problem is said to be
- **Transcription note:** clean mathematical typography

### F45. inequality · PDF p.675 · `high`

$$
\beta = (\beta _{t})_{t \ge 0}
$$

- **Source transcription:** `β = (βt)t⩾0`
- **Context:** β = (βt)t⩾0 such that, for every t ⩾0,
- **Transcription note:** clean mathematical typography

### F46. inequality · PDF p.675 · `high`

$$
t \ge 0,
$$

- **Source transcription:** `t ⩾0,`
- **Context:** β = (βt)t⩾0 such that, for every t ⩾0,
- **Transcription note:** clean mathematical typography

### F47. inequality · PDF p.675 · `high`

$$
(B_{t})_{t \ge 0}
$$

- **Source transcription:** `(Bt)t⩾0`
- **Context:** ing about the distribution of the process (Bt)t⩾0 apart
- **Transcription note:** clean mathematical typography

### F48. equation-or-identity · PDF p.675 · `high`

$$
f^{\\text{prime}}(B_{s}) dB_{s} = \beta _{t}
$$

- **Source transcription:** `f′(Bs) dBs = βt`
- **Context:** β = (βt)t⩾0 such that, for every t ⩾0, t 0f ′(Bs)2 ds. This is in fact true for any continuous martingale—not
- **Transcription note:** clean mathematical typography

### F49. mathematical-expression · PDF p.675 · `high`

$$
._{0 f \\text{prime} (B s ) 2 d s}
$$

- **Source transcription:** `0f ′(Bs)2 ds.`
- **Context:** t f′(Bs) dBs = βt This is in fact true for any continuous martingale—not just one given by a stochastic integral—and the relevant
- **Transcription note:** clean mathematical typography

### F50. equation-or-identity · PDF p.675 · `high`

$$
x = (x_{1},..., x_{d}) \text{and} y = (y_{1},..., y_{d})
$$

- **Source transcription:** `x = (x1,..., xd) and y = (y1,..., yd)`
- **Context:** It is straightforward to generalize the previous derivation of Itô’s formula to multidimensional Brownian to Rdand are close together, then the first approximation to f(x) -f(y) is now
- **Transcription note:** clean mathematical typography

### F51. mathematical-expression · PDF p.675 · `medium`

$$
f(x) -f(y)
$$

- **Source transcription:** `f(x) -f(y)`
- **Context:** motion. If x = (x1,..., xd) and y = (y1,..., yd) belong to Rdand are close together, then the first approximad \sum
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F52. equation-or-identity · PDF p.675 · `high`

$$
(x_{i = 1 i} -y_{i})\partial _{i}f(y),
$$

- **Source transcription:** `i=1(xi -yi)∂if(y),`
- **Context:** d \sum where ∂if(y) denotes the ith partial derivative of f, evaluated at y. The vector of partial derivatives at
- **Transcription note:** clean mathematical typography

### F53. mathematical-expression · PDF p.675 · `high`

$$
\partial _{i}f(y)
$$

- **Source transcription:** `∂if(y)`
- **Context:** where ∂if(y) denotes the ith partial derivative of f,
- **Transcription note:** clean mathematical typography


## Theorems, propositions, and theory statements

### T1. Formula / identity · PDF p.674-675 · `medium`

Itô’s Formula and Martingales Let f be a real-valued differentiable function.

### T2. Theorem · PDF p.674-675 · `high`

If the derivative f ′ did not vary too rapidly, then we would expect the difference f((j + 1)/n) - f(j/n) to be approximately (1 /n)f ′ (j/n), so a good approximation ought to be n - 1 f ′ (0) + f ′ + f ′ + · · · + f ′. n n n n the fundamental theorem of calculus [I.3 §5.5] implies that this argument is indeed correct if the derivative f ′ is continuous.

### T3. Theory statement · PDF p.674-675 · `medium`

In this case, f (x j + 1) - f(x j) = x 2 j + 1 - x 2 j and a simple calculation shows that this is equal to (x j + 1 - x j) 2 x j + (x j + 1 - x j) 2.

### T4. Theory statement · PDF p.674-675 · `medium`

A relatively straightforward argument, based on the fact that (x j + 1 - x j) 2 is just the reciprocal of the number of steps, shows that the limiting distribution of the second sum exists and is given t by the integral 1 0 f ′′ (B s) d s.

### T5. Formula / identity · PDF p.674-675 · `medium`

More precisely, one ends up with written the formula t t f ′ (B s) d B s + 1 f ′′ (B s) d s, f(B t) = f(B 0) + (1) which is known as Itô’s formula.

### T6. Theorem · PDF p.674-675 · `high`

Note the similarity to the fundamental theorem of calculus.

### T7. Formula / identity · PDF p.674-675 · `medium`

For any fixed sample path, the two sides of the above formula are just numbers, but if we think of B t as a random variable, then they too become random variables.

### T8. Formula / identity · PDF p.674-675 · `medium`

The reason Itô’s formula is so useful is that stochastic integrals have properties that allow one to prove many facts about them.

### T9. Formula / identity · PDF p.674-675 · `medium`

In a certain sense, the stochastic integral term in Itô’s formula behaves like a Brownian motion “run at a varying speed,” rather like the example just given.

### T10. Formula / identity · PDF p.674-675 · `medium`

It is straightforward to generalize the previous derivation of Itô’s formula to multidimensional Brownian motion.

### T11. Formula / identity · PDF p.674-675 · `medium`

Branches of Mathematics derivative of f, it naturally generalizes to the Laplacian Δ f (for reasons that are explained in some fundamental mathematical definitions [I.3 §5.4]), and we therefore arrive at the formula t t ∇ f(B s) · d B s + 1 f(B t) = f(B 0) + Δ f (B s) d s.


## Mathematical concept inventory

- **second — second** · PDF p.674
- **stochastic integral — stochastic integral** · PDF p.674
- **Itô’s formula — Itô’S 公式** · PDF p.674
- **Itô term — Itô term** · PDF p.674
- **martingale — martingale** · PDF p.675
- **independent — independent** · PDF p.675
- **quadratic varia- — 二次 varia** · PDF p.675
- **tion — tion** · PDF p.675
- **gradient — gradient** · PDF p.675
- **martingale problem — martingale 问题** · PDF p.675
- **well-posed — well-posed** · PDF p.675

## Expanded source cross-references

### R1. Partial Differential Equations (I.3 §5.4)

- **Chinese title:** 偏微分方程
- **Graph node:** `section-article-i-3-some-fundamental-mathematical-definitions-5-4-partial-differential-equations-ae45c9a`
- **Occurrences:** 1
- **Evidence PDF pages:** 675
> cian Δ f (for reasons that are explained in some fundamental mathematical definitions [I.3 §5.4]), and we therefore arrive at the formula

### R2. Integration (I.3 §5.5)

- **Chinese title:** Integration
- **Graph node:** `section-article-i-3-some-fundamental-mathematical-definitions-5-5-integration-9b3e904`
- **Occurrences:** 1
- **Evidence PDF pages:** 674
> n the fundamental theorem of calculus [I.3 §5.5] implies that this argument is indeed correct if the

### R3. Risk-Neutral Pricing (VII.9 §2.3)

- **Chinese title:** Risk-Neutral Pricing
- **Graph node:** `section-application-finance-2-3-risk-neutral-pricing-c5cea7f`
- **Occurrences:** 1
- **Evidence PDF pages:** 675
> and Varadhan (1979), and also the mathematics of money [VII.9 §2.3]). The introduction of a suitable martingale problem is often the most convenient way


## Verification boundary

Definition sentences, theory statements, and concept markers come from the PDF text layer; formulae are transcribed from math-font and geometric information. Every item retains a PDF page and confidence flag. Complex matrices, fractions, radicals, scripts, and multiline expressions should still be checked against the source PDF.

<!-- MATH-CONTENT:END -->
