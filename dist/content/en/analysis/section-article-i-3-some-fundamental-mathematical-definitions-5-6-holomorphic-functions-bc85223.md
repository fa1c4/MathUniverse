---
id: section-article-i-3-some-fundamental-mathematical-definitions-5-6-holomorphic-functions-bc85223
lang: en
name: Holomorphic Functions
name_other: 全纯函数
name_cn: 全纯函数
name_en: Holomorphic Functions
kind: section
kind_label: Source section
branch: analysis
branch_name: Analysis
summary: Within “Some Fundamental Mathematical Definitions,” this section develops the topic's definitions, questions, examples,
  and conceptual relationships for “Holomorphic Functions.” It is indexed as part of Analysis and connected to the source
  hierarchy and every explicit cross-reference detected in the book.
summary_cn: 本节围绕“全纯函数”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“若干基础数学定义”以及分析知识体系中的位置。
summary_en: Within “Some Fundamental Mathematical Definitions,” this section develops the topic's definitions, questions,
  examples, and conceptual relationships for “Holomorphic Functions.” It is indexed as part of Analysis and connected to the
  source hierarchy and every explicit cross-reference detected in the book.
intuition: ''
objects:
- complex analysis
- holomorphic
- linear approximation
- path
- integral
- simply connected domain
- topology
- Taylor
- expansion
- analytic continuation
key_ideas: []
questions:
- Does a limit exist?
- Can error be controlled?
- What does the spectrum of a function or operator reveal?
section: I.3 §5.6
book_page: 37
book_page_end: 38
pdf_page: 60
pdf_page_end: 61
author: null
status: null
status_cn: null
status_en: null
level: 4
value: 1.9200000000000002
color: '#fb7185'
keywords:
- 全纯函数
- Holomorphic Functions
- I.3 §5.6
- 若干基础数学定义
- Some Fundamental Mathematical Definitions
- complex analysis
- holomorphic
- linear approximation
- path
- integral
- simply connected domain
- topology
- Taylor
- expansion
- analytic continuation
source_synopsis_en: ''
outline: []
parent: section-article-i-3-some-fundamental-mathematical-definitions-5-basic-concepts-of-mathematical-analysis-c06d5d0
parent_article: overview-fundamental-definitions
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: e7309324837b7c9f7ee70470967b74aaade86aed600f1744f8f4cd5254e94b91
source_character_count: 7973
content_path: en/analysis/section-article-i-3-some-fundamental-mathematical-definitions-5-6-holomorphic-functions-bc85223.md
relations:
- target: section-article-i-3-some-fundamental-mathematical-definitions-5-basic-concepts-of-mathematical-analysis-c06d5d0
  type: belongs_to
  label: belongs to
  note: Holomorphic Functions is a source-section node nested under Basic Concepts of Mathematical Analysis.
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: field-algebraic-topology
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Holomorphic Functions to Algebraic Topology (IV.6); 1 occurrence(s) are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 61
  count: 1
  evidence_en:
  - see section 6.4 of this article and algebraic topology [IV.6]. A very surprising fact, which can be deduced from
- target: section-field-analytic-number-theory-3-the-analysis-in-analytic-number-theory-2e2ebee
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Holomorphic Functions to The “Analysis” in Analytic Number Theory (IV.2 §3); 1 occurrence(s)
    are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 61
  count: 1
  evidence_en:
  - tent with the ones that you have just specified. This is how the famous riemann zeta function [IV.2 §3] is conventionally
    defined.
- target: concept-topological-spaces
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Holomorphic Functions to Topological Spaces (III.90); 1 occurrence(s) are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 61
  count: 1
  evidence_en:
  - simply connected domain , which means an open set [III.90] with no holes in it. If there are holes, then two path integrals
    may differ if the paths go around
math_content_version: 0.5.0
source_catalog_id: section-article-i-3-some-fundamental-mathematical-definitions-5-6-holomorphic-functions-bc85223
definition_count: 7
theory_statement_count: 8
formula_count: 25
concept_marker_count: 13
expanded_reference_count: 3
formula_confidence:
  medium: 5
  low: 2
  high: 18
---

# Holomorphic Functions

> 中文：**全纯函数**

## Overview

Within “Some Fundamental Mathematical Definitions,” this section develops the topic's definitions, questions, examples, and conceptual relationships for “Holomorphic Functions.” It is indexed as part of Analysis and connected to the source hierarchy and every explicit cross-reference detected in the book.

## Knowledge-map coordinates

- Type: **Source section**
- Branch: **Analysis**
- Source location: **I.3 §5.6**
- Printed page: **37**
- PDF page: **60**
- Parent article: **Some Fundamental Mathematical Definitions** / 若干基础数学定义

## Guiding questions

- Does a limit exist?
- Can error be controlled?
- What does the spectrum of a function or operator reveal?

## Direct connections

- **belongs to** → **Basic Concepts of Mathematical Analysis**: Holomorphic Functions is a source-section node nested under Basic Concepts of Mathematical Analysis.
- **book cross-reference** → **Algebraic Topology**: The source explicitly points from Holomorphic Functions to Algebraic Topology (1 aggregated occurrence).
- **book cross-reference** → **The “Analysis” in Analytic Number Theory**: The source explicitly points from Holomorphic Functions to The “Analysis” in Analytic Number Theory (1 aggregated occurrence).
- **book cross-reference** → **Topological Spaces**: The source explicitly points from Holomorphic Functions to Topological Spaces (1 aggregated occurrence).

## Provenance and scope

This is an original structural synopsis based on the source hierarchy, page coordinates, and explicit cross-references. It is not a reproduction or paragraph-by-paragraph translation of the book.

<!-- MATH-CONTENT:START -->

# Holomorphic Functions: complete mathematical theory card

> 中文: **Holomorphic Functions**

## Source and coverage

- **Source location:** I.3 §5.6
- **Branch:** analysis
- **Definition statements:** 7
- **Theory statements:** 8
- **Formulae:** 25
- **Concept markers:** 13
- **Explicit references:** 3

## Rigorous definitions and definitional statements

### D1. holomorphic

- **Chinese term:** holomorphic
- **Evidence:** PDF p.60-61; confidence `medium`

Functions of this kind are called holomorphic.

### D2. tion

- **Chinese term:** tion
- **Evidence:** PDF p.60-61; confidence `high`

At first, there seems to be nothing special about such functions, since the definition of a derivative in this context is no different from the definition for functions of a real variable: if f is a function then the derivative f ′ (z) at a complex number z is defined to be the limit as h tends to zero of (f(z + h) - f(z))/h.

### D3. ear approximation

- **Chinese term:** ear 近似
- **Evidence:** PDF p.60-61; confidence `medium`

Recall from that section that differentiation means linear approximation.

### D4. tion

- **Chinese term:** tion
- **Evidence:** PDF p.60-61; confidence `medium`

In the case of a complex function, this means that we would like to approximate it by functions of the form g(w) = λw + μ, where λ and μ are complex numbers.

### D5. tion

- **Chinese term:** tion
- **Evidence:** PDF p.60-61; confidence `medium`

This means that many transformations of the plane that we would ordinarily consider to be linear, such as reflections, shears, or stretches, are ruled out.

### D6. simply connected domain

- **Chinese term:** simply connected domain
- **Evidence:** PDF p.60-61; confidence `high`

It is not necessary for the function f to be defined on the whole of C for Cauchy’s theorem to be valid: everything remains true if we restrict attention to a simply connected domain, which means an open set [III.90] with no holes in it.

### D7. expansion

- **Chinese term:** expansion
- **Evidence:** PDF p.60-61; confidence `high`

This is called the Taylor expansion of f.


## Formulae and mathematical expressions

Formulae are transcribed from the PDF math fonts, script positions, and layout into Markdown LaTeX. Each item retains its Unicode source transcription, page, and confidence; `low` and `medium` items should be checked against the source page. Formula candidates that are incomplete or contain mixed prose are retained as plain-text source fragments instead of being sent to the math renderer.

### F1. mathematical-expression · PDF p.60 · `medium`

$$
\partial u\partial v\partial x\partial x \partial y\partial y\partial u\partial v
$$

- **Source transcription:** `∂u∂v∂x∂x∂y∂y∂u∂v`
- **Context:** ⎞ ⎛ -b a), from which we deduce that ∂x= ∂v
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F2. mathematical-expression · PDF p.60 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
)_{- b a}
```

- **Source transcription:** `-b a)`
- **Context:** -b a), from which we deduce that
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F3. equation-or-identity · PDF p.60 · `high`

$$
\partial x= \partial v
$$

- **Source transcription:** `∂x= ∂v`
- **Context:** ∂y -b a), from which we deduce that ∂y= -∂v ∂u
- **Transcription note:** clean mathematical typography

### F4. equation-or-identity · PDF p.60 · `high`

$$
\partial y= -\partial v
$$

- **Source transcription:** `∂y= -∂v`
- **Context:** -b a), from which we deduce that ∂x= ∂v ∂u
- **Transcription note:** clean mathematical typography

### F5. mathematical-expression · PDF p.60 · `medium`

$$
\partial x.
$$

- **Source transcription:** `∂x.`
- **Context:** ∂u and ∂y ∂2u
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F6. equation-or-identity · PDF p.60 · `high`

$$
\partial ^{2}v \partial y\partial x\partial ^{2}v = 0.
$$

- **Source transcription:** `∂2v∂y∂x∂2v= 0.`
- **Context:** ∂2u ∂x2 + ∂2u ∂x∂y- ∂y2 =
- **Transcription note:** clean mathematical typography

### F7. mathematical-expression · PDF p.60 · `high`

$$
\partial \partial x^{2}u_{2} + \partial ^{2}u
$$

- **Source transcription:** `∂∂x2u2 + ∂2u`
- **Context:** ∂x. ∂y ∂2v
- **Transcription note:** clean mathematical typography

### F8. mathematical-expression · PDF p.60 · `medium`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
\partial x\partial y-
```

- **Source transcription:** `∂x∂y-`
- **Context:** ∂2v ∂y∂x= 0. ∂y2 =
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F9. equation-or-identity · PDF p.60 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
\partial y2 =
```

- **Source transcription:** `∂y2 =`
- **Context:** ∂y∂x= 0. ∂x∂y-
- **Transcription note:** expression appears truncated

### F10. definition · PDF p.60 · `high`

$$
f^{\\text{prime}}(z)
$$

- **Source transcription:** `f′(z)`
- **Context:** f′(z) at a complex number z is defined to be the limit
- **Transcription note:** clean mathematical typography

### F11. definition · PDF p.60 · `high`

$$
(f(z + h) -f(z))/h
$$

- **Source transcription:** `(f(z + h) -f(z))/h`
- **Context:** f′(z) at a complex number z is defined to be the limit tiability and that we should expect holomorphic functions to have interesting properties. For the remainder we look at this definition in a slightly different way (one
- **Transcription note:** clean mathematical typography

### F12. inequality · PDF p.61 · `high`

$$
f \text{where} f(x) = 0 when x < 0 \text{and} f (x) = x^{2}
$$

- **Source transcription:** `f where f(x) = 0 when x < 0 and f (x) = x2`
- **Context:** Introduction real-valued functions: consider, for example, the funcwhen x ⩾0.) It follows that f′is holomorphic, so it too can be differentiated twice. Continuing, one finds
- **Transcription note:** clean mathematical typography

### F13. equation-or-identity · PDF p.61 · `high`

$$
z_{0}, z_{1},..., z_{n} with z_{0} = u \text{and} z_{n} = w
$$

- **Source transcription:** `z0, z1,..., zn with z0 = u and zn = w`
- **Context:** method is as follows. Let w be another complex number and let us try to work out F(w). We take a sequence all small. We can then approximate F(zi+1) -F(zi) by (zi+1 -zi)f(zi). It follows that F(w) -F(u), which
- **Transcription note:** clean mathematical typography

### F14. mathematical-expression · PDF p.61 · `high`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
|z_{1} -z_{0}|, |z_{2} -z_{1}|, . . . , |z_{n} -z_{n - 1} |
```

- **Source transcription:** `|z1 -z0|, |z2 -z1|,..., |zn -zn-1|`
- **Context:** method is as follows. Let w be another complex number and let us try to work out F(w). We take a sequence all small. We can then approximate F(zi+1) -F(zi) by (zi+1 -zi)f(zi). It follows that F(w) -F(u), which
- **Transcription note:** clean mathematical typography

### F15. mathematical-expression · PDF p.61 · `high`

$$
F(z_{i + 1} ) -F(z_{i})
$$

- **Source transcription:** `F(zi+1) -F(zi)`
- **Context:** all small. We can then approximate F(zi+1) -F(zi) by
- **Transcription note:** clean mathematical typography

### F16. mathematical-expression · PDF p.61 · `medium`

$$
F(w) -F(u)
$$

- **Source transcription:** `F(w) -F(u)`
- **Context:** with the differences |z1 -z0|, |z2 -z1|,..., |zn -zn-1| all small. We can then approximate F(zi+1) -F(zi) by equals F(zn) -F(z0), is approximated by the sum of all the (zi+1 -zi)f(zi). (Since we have added together
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F17. mathematical-expression · PDF p.61 · `high`

$$
(z_{i + 1} -z_{i})f(z_{i})
$$

- **Source transcription:** `(zi+1 -zi)f(zi)`
- **Context:** with the differences |z1 -z0|, |z2 -z1|,..., |zn -zn-1| all small. We can then approximate F(zi+1) -F(zi) by equals F(zn) -F(z0), is approximated by the sum of all the (zi+1 -zi)f(zi). (Since we have added together
- **Transcription note:** clean mathematical typography

### F18. mathematical-expression · PDF p.61 · `high`

$$
F(z_{n}) -F(z_{0})
$$

- **Source transcription:** `F(zn) -F(z0)`
- **Context:** equals F(zn) -F(z0), is approximated by the sum of
- **Transcription note:** clean mathematical typography

### F19. limit · PDF p.61 · `high`

$$
\delta z = z_{i + 1} -z_{i}
$$

- **Source transcription:** `δz = zi+1 -zi`
- **Context:** steps of δz = zi+1 -zi. In the limit as n goes to infinity
- **Transcription note:** clean mathematical typography

### F20. definition · PDF p.61 · `high`

$$
f(z) =_{n = 0} a_{n}(z -w)^{n},
$$

- **Source transcription:** `f(z) =n=0an(z -w)n,`
- **Context:** ∞ \sum valid everywhere in that disk. This is called the Taylor expansion of f.
- **Transcription note:** clean mathematical typography

### F21. limit · PDF p.61 · `high`

$$
f(z)_{P} dz.
$$

- **Source transcription:** `Pf(z) dz.`
- **Context:** steps of δz = zi+1 -zi. In the limit as n goes to infinity and the steps δz go to zero we obtain a so-called path integral, which is denoted The above argument has the consequence that if the
- **Transcription note:** clean mathematical typography

### F22. mathematical-expression · PDF p.61 · `high`

$$
f(z)_{P 1} dz
$$

- **Source transcription:** `P1f(z) dz`
- **Context:** Pf(z) dz is zero. Equivalently, if two paths P1 and P2 have the same starting point u and the same endpoint w, then the path integrals P2f(z) dz are the same, since they both give the
- **Transcription note:** clean mathematical typography

### F23. mathematical-expression · PDF p.61 · `high`

$$
f(z)_{P 2}
$$

- **Source transcription:** `P2f(z)`
- **Context:** P2f(z) dz are the same, since they both give the
- **Transcription note:** clean mathematical typography

### F24. mathematical-expression · PDF p.61 · `medium`

$$
F(w) -F(u).
$$

- **Source transcription:** `F(w) -F(u).`
- **Context:** P2f(z) dz are the same, since they both give the and Of course, in order to establish this, we made the big assumption that f was the derivative of a function
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F25. inequality · PDF p.61 · `high`

$$
|f (z)| \le C
$$

- **Source transcription:** `|f (z)| ⩽C`
- **Context:** is, if there is some constant C such that |f (z)| ⩽C
- **Transcription note:** clean mathematical typography


## Theorems, propositions, and theory statements

### T1. Theory statement · PDF p.60-61 · `medium`

A similar argument shows that v does as well.

### T2. Theorem · PDF p.60-61 · `high`

The first is related to the fundamental theorem of calculus (discussed in the previous subsection).

### T3. Theorem · PDF p.60-61 · `high`

Cauchy’s theorem says that the same conclusion is true if f is holomorphic.

### T4. Theorem · PDF p.60-61 · `high`

It is not necessary for the function f to be defined on the whole of C for Cauchy’s theorem to be valid: everything remains true if we restrict attention to a simply connected domain, which means an open set [III.90] with no holes in it.

### T5. Theorem · PDF p.60-61 · `high`

A very surprising fact, which can be deduced from Cauchy’s theorem, is that if f is holomorphic then it can be differentiated twice.

### T6. Formula / identity · PDF p.60-61 · `medium`

That is, if f is defined and differentiable everywhere on an open disk of radius R about w, then it will be given by a formula of the form ∞ ∑ a n (z - w) n, f(z) = n = 0 valid everywhere in that disk.

### T7. Theorem · PDF p.60-61 · `high`

Finally, we mention a theorem of liouville [VI.39], which states that if f is a holomorphic function defined on the whole complex plane, and if f is bounded (that is, if there is some constant C such that | f (z) | ⩽ C for every complex number z), then f must be constant.

### T8. Theorem · PDF p.60-61 · `high`

(However, if you use the power series to define an extension of the function sin (x) to the complex plane, then the function you obtain is unbounded, as Liouville’s theorem predicts.) What Is Geometry?


## Mathematical concept inventory

- **com- — com** · PDF p.60
- **plex analysis — plex 分析** · PDF p.60
- **holomorphic — holomorphic** · PDF p.60
- **lin- — lin** · PDF p.60
- **ear approximation — ear 近似** · PDF p.60
- **path — path** · PDF p.61
- **integral — 积分** · PDF p.61
- **simply connected domain — simply connected domain** · PDF p.61
- **topology — 拓扑** · PDF p.61
- **Taylor — Taylor** · PDF p.61
- **expansion — expansion** · PDF p.61
- **analytic continua- — 解析 continua** · PDF p.61
- **tion — tion** · PDF p.61

## Expanded source cross-references

### R1. Topological Spaces (III.90)

- **Chinese title:** 拓扑空间
- **Graph node:** `concept-topological-spaces`
- **Occurrences:** 1
- **Evidence PDF pages:** 61
> simply connected domain, which means an open set [III.90] with no holes in it. If there are holes, then two path integrals may differ if the paths go around

### R2. The “Analysis” in Analytic Number Theory (IV.2 §3)

- **Chinese title:** The “Analysis” in Analytic Number Theory
- **Graph node:** `section-field-analytic-number-theory-3-the-analysis-in-analytic-number-theory-2e2ebee`
- **Occurrences:** 1
- **Evidence PDF pages:** 61
> tent with the ones that you have just specified. This is how the famous riemann zeta function [IV.2 §3] is conventionally defined.

### R3. Algebraic Topology (IV.6)

- **Chinese title:** 代数拓扑
- **Graph node:** `field-algebraic-topology`
- **Occurrences:** 1
- **Evidence PDF pages:** 61
> see section 6.4 of this article and algebraic topology [IV.6]. A very surprising fact, which can be deduced from


## Verification boundary

Definition sentences, theory statements, and concept markers come from the PDF text layer; formulae are transcribed from math-font and geometric information. Every item retains a PDF page and confidence flag. Complex matrices, fractions, radicals, scripts, and multiline expressions should still be checked against the source PDF.

<!-- MATH-CONTENT:END -->
