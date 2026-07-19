---
id: section-core-algorithm-2-3-the-newton-raphson-method-recurrence-formulas-65af597
lang: en
name: 'The Newton-Raphson Method: Recurrence Formulas'
name_other: 牛顿–拉夫森法：递推公式
name_cn: 牛顿–拉夫森法：递推公式
name_en: 'The Newton-Raphson Method: Recurrence Formulas'
kind: section
kind_label: Source section
branch: computation
branch_name: Computation, Algorithms & Numerics
summary: 'Within “Algorithms,” this section develops the topic''s definitions, questions, examples, and conceptual relationships
  for “The Newton-Raphson Method: Recurrence Formulas.” It is indexed as part of Computation, Algorithms & Numerics and connected
  to the source hierarchy and every explicit cross-reference detected in the book.'
summary_cn: 本节围绕“牛顿–拉夫森法：递推公式”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“算法的发展”以及计算、算法与数值知识体系中的位置。
summary_en: 'Within “Algorithms,” this section develops the topic''s definitions, questions, examples, and conceptual relationships
  for “The Newton-Raphson Method: Recurrence Formulas.” It is indexed as part of Computation, Algorithms & Numerics and connected
  to the source hierarchy and every explicit cross-reference detected in the book.'
intuition: ''
objects:
- Tangents and Convergence
- tangent
- method
- quadratic
- complex
- domain of attraction
- fractal sets
- Recurrence Formulas
- Newton-Raphson method
key_ideas: []
questions:
- Is the problem computable?
- How much time and memory does an algorithm require?
- Is the approximation error stable?
section: II.4 §2.3
book_page: 109
book_page_end: 110
pdf_page: 132
pdf_page_end: 133
author: Jean-Luc Chabert
status: null
status_cn: null
status_en: null
level: 4
value: 1.9200000000000002
color: '#8b5cf6'
keywords:
- 牛顿–拉夫森法：递推公式
- 'The Newton-Raphson Method: Recurrence Formulas'
- II.4 §2.3
- 算法的发展
- Algorithms
- Tangents and Convergence
- tangent
- method
- quadratic
- complex
- domain of attraction
- fractal sets
- Recurrence Formulas
- Newton-Raphson method
source_synopsis_en: ''
outline: []
parent: section-core-algorithm-2-three-historical-examples-712c042
parent_article: history-algorithms
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: 4a51c11def488e67baf347852e75f07181b504bd2e48643af7c69ff6f5374d3c
source_character_count: 5859
content_path: en/computation/section-core-algorithm-2-3-the-newton-raphson-method-recurrence-formulas-65af597.md
relations:
- target: section-core-algorithm-2-three-historical-examples-712c042
  type: belongs_to
  label: belongs to
  note: 'The Newton-Raphson Method: Recurrence Formulas is a source-section node nested under Three Historical Examples.'
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: field-dynamics
  type: cross_reference
  label: book cross-reference
  note: 'The source explicitly points from The Newton-Raphson Method: Recurrence Formulas to Dynamics (IV.14); 1 occurrence(s)
    are aggregated.'
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 133
  count: 1
  evidence_en:
  - called fractal sets . Newton’s method and fractal sets are discussed further in dynamics [IV.14]. 2.3.2
math_content_version: 0.5.0
source_catalog_id: section-core-algorithm-2-3-the-newton-raphson-method-recurrence-formulas-65af597
definition_count: 2
theory_statement_count: 4
formula_count: 21
concept_marker_count: 10
expanded_reference_count: 1
formula_confidence:
  high: 13
  medium: 3
  low: 5
---

# The Newton-Raphson Method: Recurrence Formulas

> 中文：**牛顿–拉夫森法：递推公式**

## Overview

Within “Algorithms,” this section develops the topic's definitions, questions, examples, and conceptual relationships for “The Newton-Raphson Method: Recurrence Formulas.” It is indexed as part of Computation, Algorithms & Numerics and connected to the source hierarchy and every explicit cross-reference detected in the book.

## Knowledge-map coordinates

- Type: **Source section**
- Branch: **Computation, Algorithms & Numerics**
- Source location: **II.4 §2.3**
- Printed page: **109**
- PDF page: **132**
- Author: **Jean-Luc Chabert**
- Parent article: **Algorithms** / 算法的发展

## Guiding questions

- Is the problem computable?
- How much time and memory does an algorithm require?
- Is the approximation error stable?

## Direct connections

- **belongs to** → **Three Historical Examples**: The Newton-Raphson Method: Recurrence Formulas is a source-section node nested under Three Historical Examples.
- **book cross-reference** → **Dynamics**: The source explicitly points from The Newton-Raphson Method: Recurrence Formulas to Dynamics (1 aggregated occurrence).

## Provenance and scope

This is an original structural synopsis based on the source hierarchy, page coordinates, and explicit cross-references. It is not a reproduction or paragraph-by-paragraph translation of the book.

<!-- MATH-CONTENT:START -->

# The Newton-Raphson Method: Recurrence Formulas: complete mathematical theory card

> 中文: **The Newton-Raphson Method: Recurrence Formulas**

## Source and coverage

- **Source location:** II.4 §2.3
- **Branch:** computation
- **Definition statements:** 2
- **Theory statements:** 4
- **Formulae:** 21
- **Concept markers:** 10
- **Explicit references:** 1

## Rigorous definitions and definitional statements

### D1. complex

- **Chinese term:** 复
- **Evidence:** PDF p.132-133; confidence `medium`

We define the domain of attraction, denoted A(z), to be the set of all complex numbers z 0 such that the resulting sequence does indeed converge to z.

### D2. Definition 2

- **Chinese term:** Definition 2
- **Evidence:** PDF p.132-133; confidence `medium`

Note that if a 0 is close to √ c, then c/a 0 is also close, √ c lies between them, and a 1 = 1 2 (a 0 + c/a 0) is their arithmetic mean.


## Formulae and mathematical expressions

Formulae are transcribed from the PDF math fonts, script positions, and layout into Markdown LaTeX. Each item retains its Unicode source transcription, page, and confidence; `low` and `medium` items should be checked against the source page. Formula candidates that are incomplete or contain mixed prose are retained as plain-text source fragments instead of being sent to the math renderer.

### F1. equation-or-identity · PDF p.132 · `high`

$$
p = x -a
$$

- **Source transcription:** `p = x -a`
- **Context:** approximate value a for x and set p = x -a, as we
- **Transcription note:** clean mathematical typography

### F2. mathematical-expression · PDF p.132 · `medium`

$$
(a, 0)
$$

- **Source transcription:** `(a, 0)`
- **Context:** the origin from (0, 0) to the point (a, 0). Then when
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F3. mathematical-expression · PDF p.132 · `medium`

$$
(0, 0)
$$

- **Source transcription:** `(0, 0)`
- **Context:** the origin from (0, 0) to the point (a, 0). Then when
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F4. equation-or-identity · PDF p.132 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
x^{3} -2x -5 =
```

- **Source transcription:** `x3-2x -5 =`
- **Context:** erence to the example x3-2x -5 = 0. His explanation
- **Transcription note:** expression appears truncated

### F5. equation-or-identity · PDF p.132 · `high`

$$
x = 2 + p
$$

- **Source transcription:** `x = 2 + p`
- **Context:** mately equal to 2. He therefore writes x = 2 + p and
- **Transcription note:** clean mathematical typography

### F6. mathematical-expression · PDF p.132 · `medium`

$$
(0, g(0))
$$

- **Source transcription:** `(0, g(0))`
- **Context:** is the tangent line to g at the point (0, g(0)). Thus, the
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F7. equation-or-identity · PDF p.132 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
p^{3} + 6p^{2} + 10p -1 =
```

- **Source transcription:** `p3+ 6p2+ 10p -1 =`
- **Context:** be p3+ 6p2+ 10p -1 = 0. Because x is close to 2, p is
- **Transcription note:** expression appears truncated

### F8. mathematical-expression · PDF p.133 · `high`

$$
z^{2} -1
$$

- **Source transcription:** `z2-1`
- **Context:** attraction of the roots ±1 of the polynomial z2-1
- **Transcription note:** clean mathematical typography

### F9. equation-or-identity · PDF p.133 · `high`

$$
y = f(x)
$$

- **Source transcription:** `y = f(x)`
- **Context:** gents. Indeed, the tangent to the curve y = f(x) at the
- **Transcription note:** clean mathematical typography

### F10. equation-or-identity · PDF p.133 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
y -f(a) =
```

- **Source transcription:** `y -f(a) =`
- **Context:** point of x-coordinate a has the equation y -f(a) =
- **Transcription note:** expression appears truncated

### F11. mathematical-expression · PDF p.133 · `high`

$$
f^{\\text{prime}}(a)(x -a)
$$

- **Source transcription:** `f′(a)(x -a)`
- **Context:** f′(a)(x -a), and it cuts the x-axis at the point with
- **Transcription note:** clean mathematical typography

### F12. mathematical-expression · PDF p.133 · `high`

$$
a -f (a)/f^{\\text{prime}}(a)
$$

- **Source transcription:** `a -f (a)/f′(a)`
- **Context:** x-coordinate a -f (a)/f′(a). What we now call the
- **Transcription note:** clean mathematical typography

### F13. equation-or-identity · PDF p.133 · `high`

$$
a_{0} = a
$$

- **Source transcription:** `a0 = a`
- **Context:** mula. One starts with an initial approximation a0 = a
- **Transcription note:** clean mathematical typography

### F14. recurrence · PDF p.133 · `high`

$$
a_{n + 1} = a_{n} -ff(a_{\\text{prime}}(a\frac{n}{n})).
$$

- **Source transcription:** `an+1 = an -ff(a′(ann)).`
- **Context:** and then defines successive approximations using the recurrence formula As an example, let us consider the function f (x) = x2-c. Here, Newton’s method provides a sequence of
- **Transcription note:** clean mathematical typography

### F15. equation-or-identity · PDF p.133 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
f (x) =
```

- **Source transcription:** `f (x) =`
- **Context:** As an example, let us consider the function f (x) =
- **Transcription note:** expression appears truncated

### F16. mathematical-expression · PDF p.133 · `high`

$$
x^{2} -c
$$

- **Source transcription:** `x2-c`
- **Context:** x2-c. Here, Newton’s method provides a sequence of
- **Transcription note:** clean mathematical typography

### F17. recurrence · PDF p.133 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
a_{n + 1} =
```

- **Source transcription:** `an+1 =`
- **Context:** the recurrence formula an+1 =
- **Transcription note:** expression appears truncated

### F18. recurrence · PDF p.133 · `high`

$$
(a_{2 n} + c/a_{n})
$$

- **Source transcription:** `2(an + c/an)`
- **Context:** x2-c. Here, Newton’s method provides a sequence of approximations of the square root√c of c, given by the recurrence formula an+1 = we obtain by substituting x2+ c for f in the general
- **Transcription note:** clean mathematical typography

### F19. mathematical-expression · PDF p.133 · `high`

$$
x^{2} + c
$$

- **Source transcription:** `x2+ c`
- **Context:** we obtain by substituting x2+ c for f in the general
- **Transcription note:** clean mathematical typography

### F20. equation-or-identity · PDF p.133 · `high`

$$
a_{1} =^{1}
$$

- **Source transcription:** `a1 =1`
- **Context:** close,√c lies between them, and a1 =1
- **Transcription note:** clean mathematical typography

### F21. mathematical-expression · PDF p.133 · `high`

$$
(a_{2 0} + c/a_{0})
$$

- **Source transcription:** `2(a0 + c/a0)`
- **Context:** century. Note that if a0 is close to√c, then c/a0 is also close,√c lies between them, and a1 =1 their arithmetic mean. Does an Algorithm Always Exist?
- **Transcription note:** clean mathematical typography


## Theorems, propositions, and theory statements

### T1. Formula / identity · PDF p.132-133 · `medium`

For particular examples, he gave single formulas that could be used at each step, but his basic observation applies in general and leads to a general formula for every case, which one can easily obtain using the interpretation in terms of tangents.

### T2. Formula / identity · PDF p.132-133 · `medium`

What we now call the Newton-Raphson method springs from this simple formula.

### T3. Formula / identity · PDF p.132-133 · `medium`

One starts with an initial approximation a 0 = a and then defines successive approximations using the recurrence formula a n + 1 = a n - f(a n) f ′ (a n).

### T4. Formula / identity · PDF p.132-133 · `medium`

Here, Newton’s method provides a sequence of approximations of the square root √ c of c, given by 2 (a n + c/a n) (which the recurrence formula a n + 1 = we obtain by substituting x 2 + c for f in the general formula above).


## Mathematical concept inventory

- **Tangents and Convergence — Tangents与收敛** · PDF p.132
- **tangent — tangent** · PDF p.133
- **method — 方法** · PDF p.133
- **quadratic — 二次** · PDF p.133
- **complex — 复** · PDF p.133
- **domain of attrac- — attrac的domain** · PDF p.133
- **tion — tion** · PDF p.133
- **fractal sets — fractal 集合** · PDF p.133
- **Recurrence Formulas — 递推公式** · PDF p.133
- **Newton-Raphson method — 牛顿-拉夫森法** · PDF p.133

## Expanded source cross-references

### R1. Dynamics (IV.14)

- **Chinese title:** 动力系统
- **Graph node:** `field-dynamics`
- **Occurrences:** 1
- **Evidence PDF pages:** 133
> called fractal sets. Newton’s method and fractal sets are discussed further in dynamics [IV.14]. 2.3.2


## Verification boundary

Definition sentences, theory statements, and concept markers come from the PDF text layer; formulae are transcribed from math-font and geometric information. Every item retains a PDF page and confidence flag. Complex matrices, fractions, radicals, scripts, and multiline expressions should still be checked against the source PDF.

<!-- MATH-CONTENT:END -->
