---
id: section-article-i-3-some-fundamental-mathematical-definitions-5-5-integration-9b3e904
lang: en
name: Integration
name_other: 积分
name_cn: 积分
name_en: Integration
kind: section
kind_label: Source section
branch: analysis
branch_name: Analysis
summary: Within “Some Fundamental Mathematical Definitions,” this section develops the topic's definitions, questions, examples,
  and conceptual relationships for “Integration.” It is indexed as part of Analysis and connected to the source hierarchy
  and every explicit cross-reference detected in the book.
summary_cn: 本节围绕“积分”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“若干基础数学定义”以及分析知识体系中的位置。
summary_en: Within “Some Fundamental Mathematical Definitions,” this section develops the topic's definitions, questions,
  examples, and conceptual relationships for “Integration.” It is indexed as part of Analysis and connected to the source
  hierarchy and every explicit cross-reference detected in the book.
intuition: ''
objects:
- definition
- integration
- integral
- the fundamental theorem of calculus
- Cauchy-Riemann equations
- Heaviside step function
- be differentiated and F ′ (x) = f(x
key_ideas: []
questions:
- Does a limit exist?
- Can error be controlled?
- What does the spectrum of a function or operator reveal?
section: I.3 §5.5
book_page: 35
book_page_end: 37
pdf_page: 58
pdf_page_end: 60
author: null
status: null
status_cn: null
status_en: null
level: 4
value: 1.9200000000000002
color: '#fb7185'
keywords:
- 积分
- Integration
- I.3 §5.5
- 若干基础数学定义
- Some Fundamental Mathematical Definitions
- definition
- integration
- integral
- the fundamental theorem of calculus
- Cauchy-Riemann equations
- Heaviside step function
- be differentiated and F ′ (x) = f(x
source_synopsis_en: ''
outline: []
parent: section-article-i-3-some-fundamental-mathematical-definitions-5-basic-concepts-of-mathematical-analysis-c06d5d0
parent_article: overview-fundamental-definitions
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: 41dd43267ecbf91d88246919e5391a7614be9e3a18ef3929400e905a2fcfffe3
source_character_count: 7520
content_path: en/analysis/section-article-i-3-some-fundamental-mathematical-definitions-5-5-integration-9b3e904.md
relations:
- target: section-article-i-3-some-fundamental-mathematical-definitions-5-basic-concepts-of-mathematical-analysis-c06d5d0
  type: belongs_to
  label: belongs to
  note: Integration is a source-section node nested under Basic Concepts of Mathematical Analysis.
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: core-integral
  type: explains
  label: explains
  note: The source section Integration directly explains or develops the knowledge node Integral.
  directed: true
  weight: 0.78
  hidden: false
  layer: source-alignment
math_content_version: 0.5.0
source_catalog_id: section-article-i-3-some-fundamental-mathematical-definitions-5-5-integration-9b3e904
definition_count: 5
theory_statement_count: 2
formula_count: 21
concept_marker_count: 8
expanded_reference_count: 0
formula_confidence:
  high: 14
  low: 5
  medium: 2
---

# Integration

> 中文：**积分**

## Overview

Within “Some Fundamental Mathematical Definitions,” this section develops the topic's definitions, questions, examples, and conceptual relationships for “Integration.” It is indexed as part of Analysis and connected to the source hierarchy and every explicit cross-reference detected in the book.

## Knowledge-map coordinates

- Type: **Source section**
- Branch: **Analysis**
- Source location: **I.3 §5.5**
- Printed page: **35**
- PDF page: **58**
- Parent article: **Some Fundamental Mathematical Definitions** / 若干基础数学定义

## Guiding questions

- Does a limit exist?
- Can error be controlled?
- What does the spectrum of a function or operator reveal?

## Direct connections

- **belongs to** → **Basic Concepts of Mathematical Analysis**: Integration is a source-section node nested under Basic Concepts of Mathematical Analysis.
- **explains** → **Integral**: The source section Integration directly explains or develops the knowledge node Integral.

## Provenance and scope

This is an original structural synopsis based on the source hierarchy, page coordinates, and explicit cross-references. It is not a reproduction or paragraph-by-paragraph translation of the book.

<!-- MATH-CONTENT:START -->

# Integration: complete mathematical theory card

> 中文: **Integration**

## Source and coverage

- **Source location:** I.3 §5.5
- **Branch:** analysis
- **Definition statements:** 5
- **Theory statements:** 2
- **Formulae:** 21
- **Concept markers:** 8
- **Explicit references:** 0

## Rigorous definitions and definitional statements

### D1. integration

- **Chinese term:** 积分
- **Evidence:** PDF p.58-60; confidence `medium`

Here, integration simply means the opposite of differentiation: to find the integral of a function f is to find a function g such that g ′ (t) = f(t).

### D2. Definition 2

- **Chinese term:** Definition 2
- **Evidence:** PDF p.58-60; confidence `medium`

It is known that there is no nice function (which means, roughly speaking, a function built up out of standard ones such as polynomials, exponentials, logarithms, and trigonometric functions) with e - t 2 as its derivative, yet the question still makes good sense and has a definite answer.

### D3. integration

- **Chinese term:** 积分
- **Evidence:** PDF p.58-60; confidence `high`

However, this does not remove the difficulty, since Φ(t) is defined as the integral of e - t 2 / 2.) In order to define integration in situations like this where antidifferentiation runs into difficulties, we must fall back on messy approximations of the kind discussed earlier.

### D4. integration

- **Chinese term:** 积分
- **Evidence:** PDF p.58-60; confidence `medium`

This process is what is known as (Riemann) integration.

### D5. be differentiated and F ′ (x) = f(x

- **Chinese term:** be differentiated与F ′ (x) = f(x
- **Evidence:** PDF p.58-60; confidence `high`

More precisely, if f is continuous and x a f(t) d t for some a, then F can F(x) is defined to be be differentiated and F ′ (x) = f(x).


## Formulae and mathematical expressions

Formulae are transcribed from the PDF math fonts, script positions, and layout into Markdown LaTeX. Each item retains its Unicode source transcription, page, and confidence; `low` and `medium` items should be checked against the source page. Formula candidates that are incomplete or contain mixed prose are retained as plain-text source fragments instead of being sent to the math renderer.

### F1. mathematical-expression · PDF p.59 · `high`

$$
at + u
$$

- **Source transcription:** `at + u`
- **Context:** at + u, for example—and in order to work out how far
- **Transcription note:** clean mathematical typography

### F2. mathematical-expression · PDF p.59 · `high`

$$
at_{2}^{2} + ut
$$

- **Source transcription:** `2at2 + ut`
- **Context:** 2at2 + ut for the distance traveled at time
- **Transcription note:** clean mathematical typography

### F3. equation-or-identity · PDF p.59 · `high`

$$
g^{\\text{prime}}(t) = f(t)
$$

- **Source transcription:** `g′(t) = f(t)`
- **Context:** a function g such that g′(t) = f(t). This makes sense,
- **Transcription note:** clean mathematical typography

### F4. mathematical-expression · PDF p.59 · `high`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
,^{- t 2 / 2}
```

- **Source transcription:** `-t2/2,`
- **Context:** heard of a function Φ(t) that differentiates to e-t2/2,
- **Transcription note:** clean mathematical typography

### F5. mathematical-expression · PDF p.59 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
2)/
```

- **Source transcription:** `2)/`
- **Context:** √ 2 differentiates to from which it follows that Φ(t
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F6. definition · PDF p.59 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
.)^{- t 2 / 2}
```

- **Source transcription:** `-t2/2.)`
- **Context:** Φ(t) is defined as the integral of e-t2/2.)
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F7. definition · PDF p.60 · `high`

$$
f(_{S}x) dx
$$

- **Source transcription:** `Sf(x) dx`
- **Context:** Some Fundamental Mathematical Definitions this means that we would like to approximate it by func- (x, y, z), then vector notation such as tions of the form g(w) = λw + μ, where λ and μ are
- **Transcription note:** clean mathematical typography

### F8. equation-or-identity · PDF p.60 · `high`

$$
g(w) = \lambda w + \mu
$$

- **Source transcription:** `g(w) = λw + μ`
- **Context:** tions of the form g(w) = λw + μ, where λ and μ are
- **Transcription note:** clean mathematical typography

### F9. equation-or-identity · PDF p.60 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
and \mu = f(z) -zf^{′}(z).) \lambda = f^{′}(z)
```

- **Source transcription:** `and μ = f(z) -zf′(z).) λ = f′(z)`
- **Context:** complex numbers. (The approximation near z will be deduce from the context that an ordinary “x” denotes We have been at pains to distinguish integration from Let us regard this situation geometrically. If λ ̸= 0
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F10. equation-or-identity · PDF p.60 · `high`

$$
g(w) = f(z) + f^{\\text{prime}}(z)(w -z)
$$

- **Source transcription:** `g(w) = f(z) + f′(z)(w -z)`
- **Context:** complex numbers. (The approximation near z will be deduce from the context that an ordinary “x” denotes We have been at pains to distinguish integration from Let us regard this situation geometrically. If λ ̸= 0
- **Transcription note:** clean mathematical typography

### F11. equation-or-identity · PDF p.60 · `high`

$$
\lambda \ne 0
$$

- **Source transcription:** `λ ̸= 0`
- **Context:** Let us regard this situation geometrically. If λ ̸= 0
- **Transcription note:** clean mathematical typography

### F12. transform · PDF p.60 · `medium`

$$
F(x)
$$

- **Source transcription:** `F(x)`
- **Context:** it in the form a + bi or reiθ), but to specify a genaf(t) dt for some a, then F can eral linear transformation of the plane takes four (see be differentiated and F′(x) = f(x). That is, if you inte-
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F13. equation-or-identity · PDF p.60 · `high`

$$
F^{\\text{prime}}(x) = f(x)
$$

- **Source transcription:** `F′(x) = f(x)`
- **Context:** be differentiated and F′(x) = f(x). That is, if you inte-
- **Transcription note:** clean mathematical typography

### F14. inequality · PDF p.60 · `high`

$$
a < x,
$$

- **Source transcription:** `a < x,`
- **Context:** around, if F has a continuous derivative f and a < x,
- **Transcription note:** clean mathematical typography

### F15. equation-or-identity · PDF p.60 · `high`

$$
f (t)_{a} dt = F(x) -F(a)
$$

- **Source transcription:** `af (t) dt = F(x) -F(a)`
- **Context:** x Riemann equations. Instead of writing f(z) let us write then u(x + iy) + iv(x + iy), where x and y are the real
- **Transcription note:** clean mathematical typography

### F16. mathematical-expression · PDF p.60 · `high`

$$
u(x + iy) + iv(x + iy), \text{where} x \text{and} y
$$

- **Source transcription:** `u(x + iy) + iv(x + iy), where x and y`
- **Context:** af (t) dt = F(x) -F(a). This almost says that if then you differentiate F and then integrate it again, you get and imaginary parts of z and u(x + iy) and v(x + iy)
- **Transcription note:** clean mathematical typography

### F17. matrix · PDF p.60 · `medium`

$$
F(a)
$$

- **Source transcription:** `F(a)`
- **Context:** number a and what you get is the function F with the linear approximation to f near z has the matrix To get an idea of the sort of exceptions that arise if one does not assume continuity, consider the so-called
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F18. matrix · PDF p.60 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
(^{a b}
```

- **Source transcription:** `(a b`
- **Context:** is therefore not continuous. The integral J(x) of this The matrix of an expansion and rotation always has the function is 0 when x < 0 and x when x ⩾0, and for almost all values of x we have J′(x) = H(x). However,
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F19. equation-or-identity · PDF p.60 · `high`

$$
J^{\\text{prime}}(x) = H(x)
$$

- **Source transcription:** `J′(x) = H(x)`
- **Context:** almost all values of x we have J′(x) = H(x). However,
- **Transcription note:** clean mathematical typography

### F20. equation-or-identity · PDF p.60 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
J^{′}(0) =
```

- **Source transcription:** `J′(0) =`
- **Context:** differentiable there and one cannot say that J′(0) =
- **Transcription note:** expression appears truncated

### F21. equation-or-identity · PDF p.60 · `high`

$$
H(0) = 1.
$$

- **Source transcription:** `H(0) = 1.`
- **Context:** differentiable there and one cannot say that J′(0) = These are the Cauchy-Riemann equations. One consequence of these equations is that 5.6
- **Transcription note:** clean mathematical typography


## Theorems, propositions, and theory statements

### T1. Formula / identity · PDF p.58-60 · `medium`

In a typical question, one is given an explicit formula for the speed at time t —something like at + u, for example—and in order to work out how far the car has gone one “integrates” this function to obtain 2 at 2 + ut for the distance traveled at time the formula 1 t.

### T2. Theorem · PDF p.58-60 · `high`

We have been at pains to distinguish integration from antidifferentiation, but a famous theorem, known as the fundamental theorem of calculus, asserts that the two procedures do, in fact, give the same answer, at least when the function in question has certain continuity properties that all “sensible” functions have.


## Mathematical concept inventory

- **definition — 定义** · PDF p.59
- **integration — 积分** · PDF p.59
- **integral — 积分** · PDF p.59
- **the fundamental theorem of calculus — calculus的基本定理** · PDF p.60
- **Cauchy- — Cauchy** · PDF p.60
- **Riemann equations — 黎曼方程** · PDF p.60
- **Heaviside step function — Heaviside step 函数** · PDF p.60
- **be differentiated and F ′ (x) = f(x — be differentiated与F ′ (x) = f(x** · PDF p.58

## Expanded source cross-references

No explicit bracketed cross-reference was detected in this source interval.

## Verification boundary

Definition sentences, theory statements, and concept markers come from the PDF text layer; formulae are transcribed from math-font and geometric information. Every item retains a PDF page and confidence flag. Complex matrices, fractions, radicals, scripts, and multiline expressions should still be checked against the source PDF.

<!-- MATH-CONTENT:END -->
