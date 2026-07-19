---
id: section-application-network-traffic-3-wardrop-equilibria-385c99d
lang: en
name: Wardrop Equilibria
name_other: Wardrop 均衡
name_cn: Wardrop 均衡
name_en: Wardrop Equilibria
kind: section
kind_label: Source section
branch: applications
branch_name: Applications & Interdisciplinary Mathematics
summary: Within “The Mathematics of Traffic in Networks,” this section develops the topic's definitions, questions, examples,
  and conceptual relationships for “Wardrop Equilibria.” It is indexed as part of Applications & Interdisciplinary Mathematics
  and connected to the source hierarchy and every explicit cross-reference detected in the book.
summary_cn: 本节围绕“Wardrop 均衡”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“网络流量数学”以及跨学科应用知识体系中的位置。
summary_en: Within “The Mathematics of Traffic in Networks,” this section develops the topic's definitions, questions, examples,
  and conceptual relationships for “Wardrop Equilibria.” It is indexed as part of Applications & Interdisciplinary Mathematics
  and connected to the source hierarchy and every explicit cross-reference detected in the book.
intuition: ''
objects:
- Wardrop equilibrium
- objective function
- not
key_ideas: []
questions:
- How should a real system be modeled?
- What assumptions and errors does the model contain?
- How can mathematical structure produce actionable conclusions?
section: VII.4 §3
book_page: 865
book_page_end: 866
pdf_page: 888
pdf_page_end: 889
author: Frank Kelly
status: null
status_cn: null
status_en: null
level: 3
value: 2.45
color: '#84cc16'
keywords:
- Wardrop 均衡
- Wardrop Equilibria
- VII.4 §3
- 网络流量数学
- The Mathematics of Traffic in Networks
- Wardrop equilibrium
- objective function
- not
source_synopsis_en: ''
outline: []
parent: application-network-traffic
parent_article: application-network-traffic
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: 915210583acaf14a8afb372fd95a5108a3653f7191475d72ac7f20cb0d4e36d3
source_character_count: 6580
content_path: en/applications/section-application-network-traffic-3-wardrop-equilibria-385c99d.md
relations:
- target: application-network-traffic
  type: belongs_to
  label: belongs to
  note: Wardrop Equilibria is a source-section node nested under Mathematics of Traffic in Networks.
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: section-article-i-3-some-fundamental-mathematical-definitions-5-5-integration-9b3e904
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Wardrop Equilibria to Integration (I.3 §5.5); 1 occurrence(s) are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 888
  count: 1
  evidence_en:
  - with respect to y j is D j (y j ) , by the fundamental theorem of calculus [I.3 §5.5], and the function to be minimized
    is the sum of these integrals over all links.
- target: concept-lagrange-multipliers
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Wardrop Equilibria to Optimization and Lagrange Multipliers (III.64); 1 occurrence(s)
    are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 888
  count: 1
  evidence_en:
  - To find a solution to the optimization problem, we will use the method of lagrange multipliers [III.64]. Define the function
math_content_version: 0.5.0
source_catalog_id: section-application-network-traffic-3-wardrop-equilibria-385c99d
definition_count: 2
theory_statement_count: 2
formula_count: 26
concept_marker_count: 3
expanded_reference_count: 2
formula_confidence:
  high: 22
  medium: 2
  low: 2
---

# Wardrop Equilibria

> 中文：**Wardrop 均衡**

## Overview

Within “The Mathematics of Traffic in Networks,” this section develops the topic's definitions, questions, examples, and conceptual relationships for “Wardrop Equilibria.” It is indexed as part of Applications & Interdisciplinary Mathematics and connected to the source hierarchy and every explicit cross-reference detected in the book.

## Knowledge-map coordinates

- Type: **Source section**
- Branch: **Applications & Interdisciplinary Mathematics**
- Source location: **VII.4 §3**
- Printed page: **865**
- PDF page: **888**
- Author: **Frank Kelly**
- Parent article: **Mathematics of Traffic in Networks** / 网络流量数学

## Guiding questions

- How should a real system be modeled?
- What assumptions and errors does the model contain?
- How can mathematical structure produce actionable conclusions?

## Direct connections

- **belongs to** → **Mathematics of Traffic in Networks**: Wardrop Equilibria is a source-section node nested under Mathematics of Traffic in Networks.
- **book cross-reference** → **Integration**: The source explicitly points from Wardrop Equilibria to Integration (1 aggregated occurrence).
- **book cross-reference** → **Optimization and Lagrange Multipliers**: The source explicitly points from Wardrop Equilibria to Optimization and Lagrange Multipliers (1 aggregated occurrence).

## Provenance and scope

This is an original structural synopsis based on the source hierarchy, page coordinates, and explicit cross-references. It is not a reproduction or paragraph-by-paragraph translation of the book.

<!-- MATH-CONTENT:START -->

# Wardrop Equilibria: complete mathematical theory card

> 中文: **Wardrop Equilibria**

## Source and coverage

- **Source location:** VII.4 §3
- **Branch:** applications
- **Definition statements:** 2
- **Theory statements:** 2
- **Formulae:** 26
- **Concept markers:** 3
- **Explicit references:** 2

## Rigorous definitions and definitional statements

### D1. Definition 1

- **Chinese term:** Definition 1
- **Evidence:** PDF p.888-889; confidence `medium`

What does this mean mathematically?

### D2. not

- **Chinese term:** 非
- **Evidence:** PDF p.888-889; confidence `medium`

The result does not mean that average delays in the network will be minimal: a striking illustration of this fact is provided by Braess’s paradox (Braess 1968), which we describe next.


## Formulae and mathematical expressions

Formulae are transcribed from the PDF math fonts, script positions, and layout into Markdown LaTeX. Each item retains its Unicode source transcription, page, and confidence; `low` and `medium` items should be checked against the source page. Formula candidates that are incomplete or contain mixed prose are retained as plain-text source fragments instead of being sent to the math renderer.

### F1. inequality · PDF p.888 · `high`

$$
xHx^{j \in} \ge ^{J} =0, y, f, AxD^{j}(u) = d y.u
$$

- **Source transcription:** `xHxj∈ ⩾J =0, y, f, AxDj(u) = d y.u`
- **Context:** \sum Minimize yj Dj(u) du
- **Transcription note:** clean mathematical typography

### F2. equation-or-identity · PDF p.888 · `high`

$$
Hx = f, Ax = y
$$

- **Source transcription:** `Hx = f, Ax = y`
- **Context:** insist that x ⩾0. The constraints Hx = f, Ax = y just
- **Transcription note:** clean mathematical typography

### F3. mathematical-expression · PDF p.888 · `high`

$$
D_{j \in J j}(y_{j})A_{jr}.
$$

- **Source transcription:** `j∈JDj(yj)Ajr.`
- **Context:** This much is fairly natural, but the function to be \sum rests on the fact that the rate of change of the integral Now the driver using route r could have used any
- **Transcription note:** clean mathematical typography

### F4. mathematical-expression · PDF p.888 · `high`

$$
D_{j}(u) du
$$

- **Source transcription:** `Dj(u) du`
- **Context:** Hx = f, Ax = y. yj \sum
- **Transcription note:** clean mathematical typography

### F5. mathematical-expression · PDF p.888 · `high`

$$
D_{j}(y_{j})
$$

- **Source transcription:** `Dj(yj)`
- **Context:** with respect to yj is Dj(yj), by the fundamental
- **Transcription note:** clean mathematical typography

### F6. inequality · PDF p.888 · `high`

$$
D_{j}(y_{j})A_{jr} \le
$$

- **Source transcription:** `Dj(yj)Ajr ⩽`
- **Context:** \sum Dj(yj)Ajr ′ minimized is the sum of these integrals over all links.
- **Transcription note:** clean mathematical typography

### F7. mathematical-expression · PDF p.888 · `high`

$$
D_{j}(y_{j})A_{jr \\text{prime} }
$$

- **Source transcription:** `Dj(yj)Ajr ′`
- **Context:** \sum Dj(yj)Ajr ⩽ minimized is the sum of these integrals over all links. j∈J
- **Transcription note:** clean mathematical typography

### F8. mathematical-expression · PDF p.888 · `high`

$$
j\in J
$$

- **Source transcription:** `j∈J`
- **Context:** Dj(yj)Ajr ′ minimized is the sum of these integrals over all links. j∈J We shall see that the link between Wardrop equilibria
- **Transcription note:** clean mathematical typography

### F9. definition · PDF p.888 · `medium`

$$
s(r).
$$

- **Source transcription:** `s(r).`
- **Context:** and the optimization problem is a direct consequence of this observation. To find a solution to the optimization problem, we Define a Wardrop equilibrium (Wardrop 1952) to be
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F10. equation-or-identity · PDF p.888 · `high`

$$
x = (x_{r}, r \in R)
$$

- **Source transcription:** `x = (xr, r ∈R)`
- **Context:** a vector x = (xr, r ∈R) of nonnegative numbers
- **Transcription note:** clean mathematical typography

### F11. definition · PDF p.888 · `medium`

$$
L(x, y; \lambda, \mu )
$$

- **Source transcription:** `L(x, y; λ, μ)`
- **Context:** Define the function source-destination pair, \sum
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F12. mathematical-expression · PDF p.888 · `high`

$$
D_{j}(y_{j})A_{jr \\text{prime} },
$$

- **Source transcription:** `Dj(yj)Ajr ′,`
- **Context:** xr > 0 ⇒ Dj(yj)Ajr ⩽ j∈J
- **Transcription note:** clean mathematical typography

### F13. inequality · PDF p.888 · `high`

$$
x_{r} > 0 \Rightarrow
$$

- **Source transcription:** `xr > 0 ⇒`
- **Context:** \sum Dj(yj)Ajr ⩽ Dj(yj)Ajr ′,
- **Transcription note:** clean mathematical typography

### F14. mathematical-expression · PDF p.888 · `high`

$$
D_{j \in J j}(u) du + \lambda \cdot (f -Hx) -\mu \cdot (y -Ax),
$$

- **Source transcription:** `j∈JDj(u) du + λ · (f -Hx) -μ · (y -Ax),`
- **Context:** yj \sum
- **Transcription note:** clean mathematical typography

### F15. inequality · PDF p.888 · `high`

$$
y = Ax
$$

- **Source transcription:** `y = Ax`
- **Context:** where y = Ax. The inequality expresses the defining
- **Transcription note:** clean mathematical typography

### F16. inequality · PDF p.888 · `high`

$$
\lambda = (\lambda _{s}, s \in S), \mu = (\mu _{j}, j \in J)
$$

- **Source transcription:** `λ = (λs, s ∈S), μ = (μj, j ∈J)`
- **Context:** j∈J where y = Ax. The inequality expresses the defining characteristic of a Wardrop equilibrium: that if a route Lagrange multipliers, to be fixed later. The idea is that if
- **Transcription note:** clean mathematical typography

### F17. equation-or-identity · PDF p.889 · `high`

$$
Ax = y
$$

- **Source transcription:** `Ax = y`
- **Context:** constraints Hx = f and Ax = y are consistent with the
- **Transcription note:** clean mathematical typography

### F18. equation-or-identity · PDF p.889 · `high`

$$
Hx = f
$$

- **Source transcription:** `Hx = f`
- **Context:** constraints Hx = f and Ax = y are consistent with the
- **Transcription note:** clean mathematical typography

### F19. equation-or-identity · PDF p.889 · `high`

$$
\partial y\partial L_{j} = D_{j}(y_{j}) -\mu _{j}.
$$

- **Source transcription:** `∂y∂Lj= Dj(yj) -μj.`
- **Context:** To minimize the function L we need to differentiate. First, Second, \sum
- **Transcription note:** clean mathematical typography

### F20. matrix · PDF p.889 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
\partial x\partial L_{r} = -\lambda _{s(r)} +
```

- **Source transcription:** `∂x∂Lr= -λs(r) +`
- **Context:** Second, \sum j∈J Note that the form of the matrix H causes the derivative
- **Transcription note:** expression appears truncated

### F21. equation-or-identity · PDF p.889 · `high`

$$
\mu _{j} = D_{j}(y_{j})
$$

- **Source transcription:** `μj = Dj(yj)`
- **Context:** allow us to deduce that a minimum of L, over all x ⩾0 and all y, occurs when and \sum
- **Transcription note:** clean mathematical typography

### F22. equation-or-identity · PDF p.889 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
\lambda _{s(r)} =
```

- **Source transcription:** `λs(r) =`
- **Context:** and \sum μjAjr if xr > 0
- **Transcription note:** expression appears truncated

### F23. inequality · PDF p.889 · `high`

$$
if_{j \in J}^{j \in J} x x_{r}^{r} > = 0 0.
$$

- **Source transcription:** `jj∈∈JJif x xrr > = 0 0.`
- **Context:** λs(r) = μjAjr The equality condition for λs(r) is straightforward: if xr > 0 then small variations up or down in xr should
- **Transcription note:** clean mathematical typography

### F24. inequality · PDF p.889 · `high`

$$
\lambda _{s(r)}.
$$

- **Source transcription:** `λs(r).`
- **Context:** this we deduce the inequality condition for λs(r).
- **Transcription note:** clean mathematical typography

### F25. mathematical-expression · PDF p.889 · `high`

$$
A_{j \in J jr} x_{r} below f_{s}
$$

- **Source transcription:** `j∈JAjrxrbelow fs`
- **Context:** a cost: now one charges a price λs for any shortfall of the sum excess of the sum results on convex optimization it is known that there
- **Transcription note:** clean mathematical typography

### F26. mathematical-expression · PDF p.889 · `high`

$$
A_{j \in J jr} x_{r} over y_{j}
$$

- **Source transcription:** `j∈JAjrxrover yj`
- **Context:** a cost: now one charges a price λs for any shortfall of the sum excess of the sum results on convex optimization it is known that there
- **Transcription note:** clean mathematical typography


## Theorems, propositions, and theory statements

### T1. Theorem · PDF p.888-889 · `high`

Its importance rests on the fact that the rate of change of the integral y j D j (u) d u with respect to y j is D j (y j), by the fundamental theorem of calculus [I.3 §5.5], and the function to be minimized is the sum of these integrals over all links.

### T2. Theory statement · PDF p.888-889 · `medium`

Our solution for the Lagrange multipliers shows that they have a simple interpretation: μ j is the delay on link j and λ s is the minimum delay over all routes serving the node pair s.


## Mathematical concept inventory

- **Wardrop equilibrium — Wardrop equilibrium** · PDF p.888
- **objective function — objective 函数** · PDF p.889
- **not — 非** · PDF p.889

## Expanded source cross-references

### R1. Integration (I.3 §5.5)

- **Chinese title:** Integration
- **Graph node:** `section-article-i-3-some-fundamental-mathematical-definitions-5-5-integration-9b3e904`
- **Occurrences:** 1
- **Evidence PDF pages:** 888
> with respect to y j is D j (y j), by the fundamental theorem of calculus [I.3 §5.5], and the function to be minimized is the sum of these integrals over all links.

### R2. Optimization and Lagrange Multipliers (III.64)

- **Chinese title:** 优化与拉格朗日乘子
- **Graph node:** `concept-lagrange-multipliers`
- **Occurrences:** 1
- **Evidence PDF pages:** 888
> To find a solution to the optimization problem, we will use the method of lagrange multipliers [III.64]. Define the function


## Verification boundary

Definition sentences, theory statements, and concept markers come from the PDF text layer; formulae are transcribed from math-font and geometric information. Every item retains a PDF page and confidence flag. Complex matrices, fractions, radicals, scripts, and multiline expressions should still be checked against the source PDF.

<!-- MATH-CONTENT:END -->
