---
id: section-field-dynamics-2-7-bottcher-maps-and-potentials-26841f3
lang: en
name: Böttcher Maps and Potentials
name_other: Böttcher 映射与势
name_cn: Böttcher 映射与势
name_en: Böttcher Maps and Potentials
kind: section
kind_label: Source section
branch: dynamics-pde
branch_name: Differential Equations & Dynamics
summary: Within “Dynamics,” this section develops the topic's definitions, questions, examples, and conceptual relationships
  for “Böttcher Maps and Potentials.” It is indexed as part of Differential Equations & Dynamics and connected to the source
  hierarchy and every explicit cross-reference detected in the book.
summary_cn: 本节围绕“Böttcher 映射与势”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“动力系统”以及微分方程与动力系统知识体系中的位置。
summary_en: Within “Dynamics,” this section develops the topic's definitions, questions, examples, and conceptual relationships
  for “Böttcher Maps and Potentials.” It is indexed as part of Differential Equations & Dynamics and connected to the source
  hierarchy and every explicit cross-reference detected in the book.
intuition: ''
objects:
- Böttcher Maps
- potential
- Green’s function
- equipotentials
- Böttcher map
- inverse
- Böttcher coordinates
- Potentials
- totally disconnected
- External Rays of Polynomials with Connected
- Julia Set
- radial lines
- external
- ray of argument
- lands
- landing point
- nonlanding
- parameter plane
- plane
- bifurcation set
- Local Connectedness
- Mandelbrot set
- locally
- connected
key_ideas: []
questions:
- Do solutions exist and are they unique?
- Is long-term behavior stable?
- When do singularities or chaos appear?
section: IV.14 §2.7
book_page: 502
book_page_end: 505
pdf_page: 525
pdf_page_end: 528
author: Bodil Branner
status: null
status_cn: null
status_en: null
level: 4
value: 1.9200000000000002
color: '#fb923c'
keywords:
- Böttcher 映射与势
- Böttcher Maps and Potentials
- IV.14 §2.7
- 动力系统
- Dynamics
- Böttcher Maps
- potential
- Green’s function
- equipotentials
- Böttcher map
- inverse
- Böttcher coordinates
- Potentials
- totally disconnected
- External Rays of Polynomials with Connected
- Julia Set
- radial lines
- external
- ray of argument
- lands
- landing point
- nonlanding
- parameter plane
- plane
- bifurcation set
- Local Connectedness
- Mandelbrot set
- locally
- connected
source_synopsis_en: ''
outline: []
parent: section-field-dynamics-2-holomorphic-dynamics-0289c56
parent_article: field-dynamics
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: 1557f0955341fda3a6baad9cd1ae725f4f22889c43bfcbc6835961b97eee1ffb
source_character_count: 13246
content_path: en/dynamics-pde/section-field-dynamics-2-7-bottcher-maps-and-potentials-26841f3.md
relations:
- target: section-field-dynamics-2-holomorphic-dynamics-0289c56
  type: belongs_to
  label: belongs to
  note: Böttcher Maps and Potentials is a source-section node nested under Holomorphic Dynamics.
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: concept-dimension
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Böttcher Maps and Potentials to Dimension (III.17); 1 occurrence(s) are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 527
  count: 1
  evidence_en:
  - totally disconnected, and with no isolated points is called a cantor set [III.17], since such a set is homeomorphic to
    Cantor’s middle-thirds set. Note that in this
- target: section-field-stochastic-processes-5-1-harmonic-functions-c02ddc1
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Böttcher Maps and Potentials to Harmonic Functions (IV.24 §5.1); 1 occurrence(s)
    are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 526
  count: 1
  evidence_en:
  - tion . It has the same level sets as | ϕ P (z) | , but has the advantage that it is a harmonic function [IV.24 §5.1].
    Clearly, g P is defined whenever ϕ P is defined. But
math_content_version: 0.5.0
source_catalog_id: section-field-dynamics-2-7-bottcher-maps-and-potentials-26841f3
definition_count: 13
theory_statement_count: 4
formula_count: 62
concept_marker_count: 25
expanded_reference_count: 2
formula_confidence:
  medium: 6
  high: 45
  low: 11
---

# Böttcher Maps and Potentials

> 中文：**Böttcher 映射与势**

## Overview

Within “Dynamics,” this section develops the topic's definitions, questions, examples, and conceptual relationships for “Böttcher Maps and Potentials.” It is indexed as part of Differential Equations & Dynamics and connected to the source hierarchy and every explicit cross-reference detected in the book.

## Knowledge-map coordinates

- Type: **Source section**
- Branch: **Differential Equations & Dynamics**
- Source location: **IV.14 §2.7**
- Printed page: **502**
- PDF page: **525**
- Author: **Bodil Branner**
- Parent article: **Dynamics** / 动力系统

## Guiding questions

- Do solutions exist and are they unique?
- Is long-term behavior stable?
- When do singularities or chaos appear?

## Direct connections

- **belongs to** → **Holomorphic Dynamics**: Böttcher Maps and Potentials is a source-section node nested under Holomorphic Dynamics.
- **book cross-reference** → **Dimension**: The source explicitly points from Böttcher Maps and Potentials to Dimension (1 aggregated occurrence).
- **book cross-reference** → **Harmonic Functions**: The source explicitly points from Böttcher Maps and Potentials to Harmonic Functions (1 aggregated occurrence).

## Provenance and scope

This is an original structural synopsis based on the source hierarchy, page coordinates, and explicit cross-references. It is not a reproduction or paragraph-by-paragraph translation of the book.

<!-- MATH-CONTENT:START -->

# Böttcher Maps and Potentials: complete mathematical theory card

> 中文: **Böttcher Maps and Potentials**

## Source and coverage

- **Source location:** IV.14 §2.7
- **Branch:** dynamics-pde
- **Definition statements:** 13
- **Theory statements:** 4
- **Formulae:** 62
- **Concept markers:** 25
- **Explicit references:** 2

## Rigorous definitions and definitional statements

### D1. radial lines

- **Chinese term:** radial 直线
- **Evidence:** PDF p.525-528; confidence `medium`

The function ψ - 2, which we used to change variables, maps circles of radius greater than 1 onto ellipses, and takes radial lines R 0 (θ) that consists of all complex numbers of some given argument θ and modulus greater than 1 to half-branches of hyperbolas.

### D2. Böttcher coordinates

- **Chinese term:** Böttcher coordinates
- **Evidence:** PDF p.525-528; confidence `medium`

(The map ψ - 2 described above is the inverse of the Böttcher map in the case c = - 2, rather than the map itself.) After the change of variables, the new coordinates are called Böttcher coordinates.

### D3. potential

- **Chinese term:** potential
- **Evidence:** PDF p.525-528; confidence `high`

This function is called the potential, or Green’s function.

### D4. equipotentials

- **Chinese term:** equipotentials
- **Evidence:** PDF p.525-528; confidence `medium`

The level sets of g P are called equipotentials.

### D5. totally disconnected

- **Chinese term:** totally disconnected
- **Evidence:** PDF p.525-528; confidence `medium`

Branches of Mathematics out to be totally disconnected, which means that the connected components of K c are points.

### D6. totally disconnected

- **Chinese term:** totally disconnected
- **Evidence:** PDF p.525-528; confidence `high`

A set which is compact, totally disconnected, and with no isolated points is called a cantor set [III.17], since such a set is homeomorphic to Cantor’s middle-thirds set.

### D7. Definition 7

- **Chinese term:** Definition 7
- **Evidence:** PDF p.525-528; confidence `medium`

As before, let R 0 (θ) denote the half-line that consists of all complex numbers of argument θ and modulus greater than 1.

### D8. ray of argument

- **Chinese term:** argument的ray
- **Evidence:** PDF p.525-528; confidence `high`

This curve is denoted by R P (θ), and is known as the external ray of argument θ of P.

### D9. external

- **Chinese term:** external
- **Evidence:** PDF p.525-528; confidence `medium`

We say that an external ray lands if ψ P (r e 2 π i θ) converges to a limit as r ↘ 1.

### D10. landing point

- **Chinese term:** landing 点
- **Evidence:** PDF p.525-528; confidence `high`

If this happens, then the limit is called the landing point.

### D11. Böttcher map

- **Chinese term:** Böttcher 映射
- **Evidence:** PDF p.525-528; confidence `medium`

For an arbitrary connected filled Julia set K P, we have the following result of Carathéodory: the inverse ψ P of the Böttcher map has a continuous extension from {w : | w | > 1} to {w : | w | ⩾ 1} if and only if K P is locally connected.

### D12. Definition 12

- **Chinese term:** Definition 12
- **Evidence:** PDF p.525-528; confidence `medium`

To understand what this means, imagine a set that is shaped like a comb.

### D13. connected

- **Chinese term:** connected
- **Evidence:** PDF p.525-528; confidence `high`

A connected set X is called locally connected if every point has arbitrarily small connected neighborhoods.


## Formulae and mathematical expressions

Formulae are transcribed from the PDF math fonts, script positions, and layout into Markdown LaTeX. Each item retains its Unicode source transcription, page, and confidence; `low` and `medium` items should be checked against the source page. Formula candidates that are incomplete or contain mixed prose are retained as plain-text source fragments instead of being sent to the math renderer.

### F1. mathematical-expression · PDF p.525 · `medium`

$$
\varphi -2 \psi -2
$$

- **Source transcription:** `ϕ -2ψ-2`
- **Context:** Branches of Mathematics (a) (b) Figure 5 (a) Some equipotentials and external rays R0(θ)
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F2. mathematical-expression · PDF p.525 · `high`

$$
R_{0}(\theta )
$$

- **Source transcription:** `R0(θ)`
- **Context:** Figure 5 (a) Some equipotentials and external rays R0(θ)
- **Transcription note:** clean mathematical typography

### F3. mathematical-expression · PDF p.525 · `high`

$$
A_{0}(\infty )
$$

- **Source transcription:** `A0(∞)`
- **Context:** of Q0 in A0(∞), the set of complex numbers of modulus
- **Transcription note:** clean mathematical typography

### F4. mathematical-expression · PDF p.525 · `high`

$$
R_{- 2} (\theta )
$$

- **Source transcription:** `R-2(θ)`
- **Context:** external rays R-2(θ) of Q-2 in A-2(∞), the set of complex
- **Transcription note:** clean mathematical typography

### F5. mathematical-expression · PDF p.525 · `high`

$$
A_{- 2} (\infty )
$$

- **Source transcription:** `A-2(∞)`
- **Context:** external rays R-2(θ) of Q-2 in A-2(∞), the set of complex
- **Transcription note:** clean mathematical typography

### F6. equation-or-identity · PDF p.525 · `high`

$$
K_{- 2} = J_{- 2} = [-2, 2]
$$

- **Source transcription:** `K-2 = J-2 = [-2, 2]`
- **Context:** numbers not in K-2 = J-2 = [-2, 2]. The external rays that
- **Transcription note:** clean mathematical typography

### F7. equation-or-identity · PDF p.525 · `high`

$$
p_{12}, \text{where} p = 0, 1,..., 11.
$$

- **Source transcription:** `12p, where p = 0, 1,..., 11.`
- **Context:** numbers not in K-2 = J-2 = [-2, 2]. The external rays that are drawn have arguments θ = The polynomial Q-2(z) is not topologically equivalent to Q0(w) = w2, but when z is big enough, it
- **Transcription note:** clean mathematical typography

### F8. mathematical-expression · PDF p.525 · `high`

$$
Q_{- 2} (z)
$$

- **Source transcription:** `Q-2(z)`
- **Context:** The polynomial Q-2(z) is not topologically equiv-
- **Transcription note:** clean mathematical typography

### F9. equation-or-identity · PDF p.525 · `high`

$$
Q_{0}(w) = w^{2}
$$

- **Source transcription:** `Q0(w) = w2`
- **Context:** alent to Q0(w) = w2, but when z is big enough, it
- **Transcription note:** clean mathematical typography

### F10. equation-or-identity · PDF p.525 · `high`

$$
Q_{- 2} (z) = z^{2} -2.
$$

- **Source transcription:** `Q-2(z) = z2-2.`
- **Context:** Consider the quadratic polynomial Q-2(z) = z2-2.
- **Transcription note:** clean mathematical typography

### F11. mathematical-expression · PDF p.525 · `medium`

$$
[-2, 2]
$$

- **Source transcription:** `[-2, 2]`
- **Context:** If z belongs to the interval [-2, 2], then z2belongs to
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F12. mathematical-expression · PDF p.525 · `medium`

$$
[0, 4]
$$

- **Source transcription:** `[0, 4]`
- **Context:** the interval [0, 4], so Q-2(z) also belongs to the inter-
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F13. mathematical-expression · PDF p.525 · `high`

$$
K_{- 2}.
$$

- **Source transcription:** `K-2.`
- **Context:** the filled Julia set K-2.
- **Transcription note:** clean mathematical typography

### F14. equation-or-identity · PDF p.525 · `high`

$$
z = w + 1/w
$$

- **Source transcription:** `z = w + 1/w`
- **Context:** pose that z = w + 1/w. Then when w changes to w2,
- **Transcription note:** clean mathematical typography

### F15. mathematical-expression · PDF p.526 · `high`

$$
w^{2} + 1/w^{2}
$$

- **Source transcription:** `w2+ 1/w2`
- **Context:** z changes to w2+ 1/w2. But this equals
- **Transcription note:** clean mathematical typography

### F16. mathematical-expression · PDF p.526 · `high`

$$
(\varphi _{P}(z)/z) \to 1 as z \to \infty
$$

- **Source transcription:** `(ϕP(z)/z) →1 as z →∞`
- **Context:** Dynamics z changes to w2+ 1/w2. But this equals written ψP. (w + 1/w)2-2 = z2-2 = Q-2(z).
- **Transcription note:** clean mathematical typography

### F17. equation-or-identity · PDF p.526 · `high`

$$
(w + 1/w)^{2} -2 = z^{2} -2 = Q_{- 2} (z).
$$

- **Source transcription:** `(w + 1/w)2-2 = z2-2 = Q-2(z).`
- **Context:** that (ϕP(z)/z) →1 as z →∞. The inverse of ϕP is written ψP. The reason this does not show that Q0 and Q-2 are 2.7.2
- **Transcription note:** clean mathematical typography

### F18. equation-or-identity · PDF p.526 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
w^{2} -wz + 1 =
```

- **Source transcription:** `w2-wz + 1 =`
- **Context:** w + 1/w, then w2-wz + 1 = 0. Solving this quad-
- **Transcription note:** expression appears truncated

### F19. mathematical-expression · PDF p.526 · `high`

$$
w + 1/w
$$

- **Source transcription:** `w + 1/w`
- **Context:** w + 1/w, then w2-wz + 1 = 0. Solving this quad-
- **Transcription note:** clean mathematical typography

### F20. mathematical-expression · PDF p.526 · `high`

$$
(z_{2} \pm z^{2} -4), which
$$

- **Source transcription:** `2(z ±z2-4), which`
- **Context:** it will escape to infinity. The larger the modulus of z, ratic equation we find that w =1 the faster the iterates will tend to infinity. If instead leaves us with the problem of which square root to take.
- **Transcription note:** clean mathematical typography

### F21. inequality · PDF p.526 · `high`

$$
|w| <
$$

- **Source transcription:** `|w| <`
- **Context:** It can be shown that for one choice |w| < 1 and for the
- **Transcription note:** clean mathematical typography

### F22. inequality · PDF p.526 · `high`

$$
|w| >
$$

- **Source transcription:** `|w| >`
- **Context:** other choice |w| > 1, as long as z does not lie in the
- **Transcription note:** clean mathematical typography

### F23. mathematical-expression · PDF p.526 · `high`

$$
z, P(z), P^{2}(z),...
$$

- **Source transcription:** `z, P(z), P2(z),...`
- **Context:** that the iterates z, P(z), P2(z),... tend to infinity. It
- **Transcription note:** clean mathematical typography

### F24. equation-or-identity · PDF p.526 · `high`

$$
\varphi _{P}(P_{k}(z)) = \varphi _{P}(z)_{d k} \varphi ^{P}(P(z)) = \varphi ^{P}(z)^{d} that
$$

- **Source transcription:** `ϕP(Pk(z)) = ϕP(z)dk ϕP(P(z)) = ϕP(z)dthat`
- **Context:** that the iterates z, P(z), P2(z),... tend to infinity. It interval [-2, 2]. If we always choose the square root function of z is a continuous function (in fact, holomorthe iterates tend to infinity depends not on |z| but
- **Transcription note:** clean mathematical typography

### F25. mathematical-expression · PDF p.526 · `medium`

$$
\mathbb{C} \ [-2, 2]
$$

- **Source transcription:** `C \ [-2, 2]`
- **Context:** phic) from the set C \ [-2, 2] of complex numbers not
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F26. mathematical-expression · PDF p.526 · `high`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
|\varphi _{P}(z)|
```

- **Source transcription:** `|ϕP(z)|`
- **Context:** on |ϕP(z)|: the larger the value of |ϕP(z)|, the faster
- **Transcription note:** clean mathematical typography

### F27. inequality · PDF p.526 · `high`

$$
{w : |w| > 1}
$$

- **Source transcription:** `{w : |w| > 1}`
- **Context:** in [-2, 2] to the set {w : |w| > 1} of complex numbers
- **Transcription note:** clean mathematical typography

### F28. mathematical-expression · PDF p.526 · `high`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
|\varphi _{P}|,
```

- **Source transcription:** `|ϕP|,`
- **Context:** the convergence. For this reason, the level sets of |ϕP|,
- **Transcription note:** clean mathematical typography

### F29. equation-or-identity · PDF p.526 · `high`

$$
{z \in \mathbb{C} : |\varphi _{P}(z)| = r}
$$

- **Source transcription:** `{z ∈C : |ϕP(z)| = r}`
- **Context:** the convergence. For this reason, the level sets of |ϕP|, of modulus greater than 1. Once this is established, it follows that the behavior important.
- **Transcription note:** clean mathematical typography

### F30. equation-or-identity · PDF p.526 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
g_{P}(z) =
```

- **Source transcription:** `gP(z) =`
- **Context:** tion ϕP itself but at the function gP(z) = log |ϕP(z)|.
- **Transcription note:** expression appears truncated

### F31. mathematical-expression · PDF p.526 · `high`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
|\varphi _{P}(z)|.
```

- **Source transcription:** `|ϕP(z)|.`
- **Context:** tion ϕP itself but at the function gP(z) = log |ϕP(z)|.
- **Transcription note:** clean mathematical typography

### F32. definition · PDF p.526 · `medium`

$$
[-2, 2].
$$

- **Source transcription:** `[-2, 2].`
- **Context:** filled Julia set K-2 and the Julia set J-2 are both equal Clearly, gP is defined whenever ϕP is defined. But we can in fact extend the definition of gP to the whole Let us write ψ-2(w) for w + 1/w. The function ψ-2,
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F33. mathematical-expression · PDF p.526 · `high`

$$
\psi _{- 2},
$$

- **Source transcription:** `ψ-2,`
- **Context:** Let us write ψ-2(w) for w + 1/w. The function ψ-2,
- **Transcription note:** clean mathematical typography

### F34. mathematical-expression · PDF p.526 · `high`

$$
\psi _{- 2} (w)
$$

- **Source transcription:** `ψ-2(w)`
- **Context:** Let us write ψ-2(w) for w + 1/w. The function ψ-2,
- **Transcription note:** clean mathematical typography

### F35. mathematical-expression · PDF p.526 · `high`

$$
A_{P}(\infty )
$$

- **Source transcription:** `AP(∞)`
- **Context:** of the attracting basin AP(∞). Given any z for which
- **Transcription note:** clean mathematical typography

### F36. mathematical-expression · PDF p.526 · `high`

$$
P^{k}(z)
$$

- **Source transcription:** `Pk(z)`
- **Context:** the iterates Pk(z) tend to infinity, one chooses some
- **Transcription note:** clean mathematical typography

### F37. mathematical-expression · PDF p.526 · `high`

$$
\varphi _{P}(P^{k}(z))
$$

- **Source transcription:** `ϕP(Pk(z))`
- **Context:** the iterates Pk(z) tend to infinity, one chooses some radius greater than 1 onto ellipses, and takes radial half-branches of hyperbolas. Since the ratio of ψ-2(w) from which it is easy to deduce that the value of
- **Transcription note:** clean mathematical typography

### F38. mathematical-expression · PDF p.526 · `high`

$$
g_{P}(z)
$$

- **Source transcription:** `gP(z)`
- **Context:** the iterates Pk(z) tend to infinity, one chooses some radius greater than 1 onto ellipses, and takes radial half-branches of hyperbolas. Since the ratio of ψ-2(w) from which it is easy to deduce that the value of
- **Transcription note:** clean mathematical typography

### F39. mathematical-expression · PDF p.526 · `high`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
d^{- k} \log |\varphi _{P}(P^{k}(z))|
```

- **Source transcription:** `d-klog |ϕP(Pk(z))|`
- **Context:** the iterates Pk(z) tend to infinity, one chooses some radius greater than 1 onto ellipses, and takes radial half-branches of hyperbolas. Since the ratio of ψ-2(w) from which it is easy to deduce that the value of
- **Transcription note:** clean mathematical typography

### F40. equation-or-identity · PDF p.526 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
\varphi _{P}(P_{k}(z))_{d} \varphi _{P}(P^{k + 1} (z)) =
```

- **Source transcription:** `ϕP(Pk(z))d ϕP(Pk+1(z)) =`
- **Context:** the iterates Pk(z) tend to infinity, one chooses some radius greater than 1 onto ellipses, and takes radial half-branches of hyperbolas. Since the ratio of ψ-2(w) from which it is easy to deduce that the value of
- **Transcription note:** expression appears truncated

### F41. equation-or-identity · PDF p.526 · `high`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
|\varphi _{P}(P^{k + 1} (z))| = d \log |\varphi _{P}(P^{k}(z))|,
```

- **Source transcription:** `|ϕP(Pk+1(z))| = d log |ϕP(Pk(z))|,`
- **Context:** the iterates Pk(z) tend to infinity, one chooses some radius greater than 1 onto ellipses, and takes radial half-branches of hyperbolas. Since the ratio of ψ-2(w) from which it is easy to deduce that the value of
- **Transcription note:** clean mathematical typography

### F42. equation-or-identity · PDF p.526 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
g_{P}(P(z)) =
```

- **Source transcription:** `gP(P(z)) =`
- **Context:** by P onto the equipotential of potential gP(P(z)) =
- **Transcription note:** expression appears truncated

### F43. mathematical-expression · PDF p.526 · `high`

$$
dg_{P}(z)
$$

- **Source transcription:** `dgP(z)`
- **Context:** dgP(z). As we shall see, useful information about the
- **Transcription note:** clean mathematical typography

### F44. equation-or-identity · PDF p.526 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
\varphi _{c}(Q_{c}(z)) =
```

- **Source transcription:** `ϕc(Qc(z)) =`
- **Context:** that Qc turns into Q0, in the sense that ϕc(Qc(z)) =
- **Transcription note:** expression appears truncated

### F45. mathematical-expression · PDF p.526 · `high`

$$
\varphi _{c}(z)^{2}
$$

- **Source transcription:** `ϕc(z)2`
- **Context:** ϕc(z)2. (The map ψ-2 described above is the inverse
- **Transcription note:** clean mathematical typography

### F46. inequality · PDF p.526 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
> 1, then it maps it to {z :
```

- **Source transcription:** `> 1, then it maps it to {z :`
- **Context:** of P. Therefore, if all the critical points of P belong to Potentials
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F47. equation-or-identity · PDF p.526 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
|\varphi _{P}(z)| = r}
```

- **Source transcription:** `|ϕP(z)| = r}`
- **Context:** |ϕP(z)| = r}, which is the equipotential of poten-
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F48. mathematical-expression · PDF p.526 · `high`

$$
z \mapsto z^{d}
$$

- **Source transcription:** `z ↦zd`
- **Context:** into the function z ↦zdfor large enough z, in the
- **Transcription note:** clean mathematical typography

### F49. equation-or-identity · PDF p.526 · `high`

$$
\varphi _{P}(P(z)) = \varphi _{P}(z)^{d}
$$

- **Source transcription:** `ϕP(P(z)) = ϕP(z)d`
- **Context:** into the function z ↦zdfor large enough z, in the this can happen only if the curve crosses a critical point of P. Therefore, if all the critical points of P belong to Potentials
- **Transcription note:** clean mathematical typography

### F50. equation-or-identity · PDF p.527 · `high`

$$
K_{c} = J_{c}
$$

- **Source transcription:** `Kc = Jc`
- **Context:** case Kc = Jc. For Qc we have the following dichotomy:
- **Transcription note:** clean mathematical typography

### F51. equation-or-identity · PDF p.527 · `high`

$$
0 \in K_{- 2} = [-2, 2]
$$

- **Source transcription:** `0 ∈K-2 = [-2, 2]`
- **Context:** 0 ∈K-2 = [-2, 2]), then it cannot happen. In this case,
- **Transcription note:** clean mathematical typography

### F52. definition · PDF p.527 · `high`

$$
A_{0}(\infty ) = {w \in \mathbb{C} : |w| > 1}
$$

- **Source transcription:** `A0(∞) = {w ∈C : |w| > 1}`
- **Context:** the Böttcher map ϕP can be defined on the whole of the attracting basin AP(∞), and it is a bijection from AP(∞) the polynomial zd. There are equipotentials of potential t for every t > 0 and they are all simple closed
- **Transcription note:** clean mathematical typography

### F53. mathematical-expression · PDF p.527 · `high`

$$
R_{P}(\theta )
$$

- **Source transcription:** `RP(θ)`
- **Context:** curve is denoted by RP(θ), and is known as the external
- **Transcription note:** clean mathematical typography

### F54. inequality · PDF p.527 · `high`

$$
{z : |z| > 1}
$$

- **Source transcription:** `{z : |z| > 1}`
- **Context:** {z : |z| > 1}: if you know the potential at a certain
- **Transcription note:** clean mathematical typography

### F55. mathematical-expression · PDF p.527 · `high`

$$
R_{0}(d\theta ).
$$

- **Source transcription:** `R0(dθ).`
- **Context:** R0(θ), then zdlies on the half-line R0(dθ).
- **Transcription note:** clean mathematical typography

### F56. mathematical-expression · PDF p.527 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
\psi _{P}(r
```

- **Source transcription:** `ψP(r`
- **Context:** We say that an external ray lands if ψP(re2πiθ) con-
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F57. mathematical-expression · PDF p.528 · `high`

$$
A_{c}(\infty )
$$

- **Source transcription:** `Ac(∞)`
- **Context:** belongs to the attracting basin Ac(∞). This dichotomy
- **Transcription note:** clean mathematical typography

### F58. definition · PDF p.528 · `high`

$$
\psi _{- 2} (w) = w + 1/w,
$$

- **Source transcription:** `ψ-2(w) = w + 1/w,`
- **Context:** extended to a function defined on the larger set {w : M consists of the c-values for which Jc is connected. That is, then we have ψ-2(e2πiθ) = 2 cos(2πθ), which is the
- **Transcription note:** clean mathematical typography

### F59. definition · PDF p.528 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
|w| \ge 1}
```

- **Source transcription:** `|w| ⩾1}`
- **Context:** extended to a function defined on the larger set {w : M consists of the c-values for which Jc is connected. That is, then we have ψ-2(e2πiθ) = 2 cos(2πθ), which is the
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F60. mathematical-expression · PDF p.528 · `medium`

$$
(2\pi \theta )
$$

- **Source transcription:** `(2πθ)`
- **Context:** then we have ψ-2(e2πiθ) = 2 cos(2πθ), which is the
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F61. mathematical-expression · PDF p.528 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
\psi _{- 2} (
```

- **Source transcription:** `ψ-2(`
- **Context:** then we have ψ-2(e2πiθ) = 2 cos(2πθ), which is the
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F62. inequality · PDF p.528 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
|w| > 1} to {w : |w| \ge 1}
```

- **Source transcription:** `|w| > 1} to {w : |w| ⩾1}`
- **Context:** Böttcher map has a continuous extension from {w : to M or not. We have therefore made a start toward our goal, but the division of the plane into M and C \ M connected. To understand what this means, imagine a
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters


## Theorems, propositions, and theory statements

### T1. Theory statement · PDF p.525-528 · `medium`

It can be shown that for one choice | w | < 1 and for the other choice | w | > 1, as long as z does not lie in the interval [- 2, 2].

### T2. Formula / identity · PDF p.525-528 · `medium`

It follows from the formula ϕ P (P(z)) = ϕ P (z) d that ϕ P (P k (z)) = ϕ P (z) d k.

### T3. Theory statement · PDF p.525-528 · `medium`

It can be shown that all rational rays land.

### T4. Formula / identity · PDF p.525-528 · `medium`

If we use the formula ψ - 2 (w) = w + 1 /w, then we have ψ - 2 (e 2 π i θ) = 2 cos (2 πθ), which is the landing point of the external ray R - 2 (θ).


## Mathematical concept inventory

- **Böttcher Maps — Böttcher 映射** · PDF p.525
- **potential — potential** · PDF p.526
- **Green’s func- — Green’s func** · PDF p.526
- **tion — tion** · PDF p.526
- **equipotentials — equipotentials** · PDF p.526
- **Böttcher map — Böttcher 映射** · PDF p.526
- **inverse — inverse** · PDF p.526
- **Böttcher coordinates — Böttcher coordinates** · PDF p.526
- **Potentials — Potentials** · PDF p.526
- **totally disconnected — totally disconnected** · PDF p.527
- **External Rays of Polynomials with Connected — 多项式 Connected的External Rays** · PDF p.527
- **Julia Set — Julia 集合** · PDF p.527
- **radial lines — radial 直线** · PDF p.527
- **external — external** · PDF p.527
- **ray of argument — argument的ray** · PDF p.527
- **lands — lands** · PDF p.527
- **landing point — landing 点** · PDF p.527
- **nonlanding — nonlanding** · PDF p.528
- **parameter plane — parameter plane** · PDF p.528
- **plane — plane** · PDF p.528
- **bifurcation set — bifurcation 集合** · PDF p.528
- **Local Connectedness — 局部连通性** · PDF p.528
- **Mandelbrot set — 曼德博集合** · PDF p.528
- **locally — locally** · PDF p.528
- **connected — connected** · PDF p.528

## Expanded source cross-references

### R1. Dimension (III.17)

- **Chinese title:** 维数
- **Graph node:** `concept-dimension`
- **Occurrences:** 1
- **Evidence PDF pages:** 527
> totally disconnected, and with no isolated points is called a cantor set [III.17], since such a set is homeomorphic to Cantor’s middle-thirds set. Note that in this

### R2. Harmonic Functions (IV.24 §5.1)

- **Chinese title:** Harmonic Functions
- **Graph node:** `section-field-stochastic-processes-5-1-harmonic-functions-c02ddc1`
- **Occurrences:** 1
- **Evidence PDF pages:** 526
> tion. It has the same level sets as | ϕ P (z) |, but has the advantage that it is a harmonic function [IV.24 §5.1]. Clearly, g P is defined whenever ϕ P is defined. But


## Verification boundary

Definition sentences, theory statements, and concept markers come from the PDF text layer; formulae are transcribed from math-font and geometric information. Every item retains a PDF page and confidence flag. Complex matrices, fractions, radicals, scripts, and multiline expressions should still be checked against the source PDF.

<!-- MATH-CONTENT:END -->
