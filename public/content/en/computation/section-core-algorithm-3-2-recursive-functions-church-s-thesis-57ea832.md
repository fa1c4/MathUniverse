---
id: section-core-algorithm-3-2-recursive-functions-church-s-thesis-57ea832
lang: en
name: 'Recursive Functions: Church’s Thesis'
name_other: 递归函数：丘奇论题
name_cn: 递归函数：丘奇论题
name_en: 'Recursive Functions: Church’s Thesis'
kind: section
kind_label: Source section
branch: computation
branch_name: Computation, Algorithms & Numerics
summary: 'Within “Algorithms,” this section develops the topic''s definitions, questions, examples, and conceptual relationships
  for “Recursive Functions: Church’s Thesis.” It is indexed as part of Computation, Algorithms & Numerics and connected to
  the source hierarchy and every explicit cross-reference detected in the book.'
summary_cn: 本节围绕“递归函数：丘奇论题”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“算法的发展”以及计算、算法与数值知识体系中的位置。
summary_en: 'Within “Algorithms,” this section develops the topic''s definitions, questions, examples, and conceptual relationships
  for “Recursive Functions: Church’s Thesis.” It is indexed as part of Computation, Algorithms & Numerics and connected to
  the source hierarchy and every explicit cross-reference detected in the book.'
intuition: ''
objects:
- projection functions
- formal
- substitution
- recursive functions
- primidefinition
- tive recursion
- Primitive Recursive Functions
- primitive recursive function
- Recursive Functions
- effectively computable
- Ackermann function
- recursive
- functions
- minimization
- Effective Calculability
- iteration
- Church’s thesis
- recursion
key_ideas: []
questions:
- Is the problem computable?
- How much time and memory does an algorithm require?
- Is the approximation error stable?
section: II.4 §3.2
book_page: 111
book_page_end: 113
pdf_page: 134
pdf_page_end: 136
author: Jean-Luc Chabert
status: null
status_cn: null
status_en: null
level: 4
value: 1.9200000000000002
color: '#8b5cf6'
keywords:
- 递归函数：丘奇论题
- 'Recursive Functions: Church’s Thesis'
- II.4 §3.2
- 算法的发展
- Algorithms
- projection functions
- formal
- substitution
- recursive functions
- primidefinition
- tive recursion
- Primitive Recursive Functions
- primitive recursive function
- Recursive Functions
- effectively computable
- Ackermann function
- recursive
- functions
- minimization
- Effective Calculability
- iteration
- Church’s thesis
- recursion
source_synopsis_en: ''
outline: []
parent: section-core-algorithm-3-does-an-algorithm-always-exist-6cdeae7
parent_article: history-algorithms
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: 8d1a819f34d487e501e79b98f0f1d596e70a82bcc71b7f542135afe10c29eae1
source_character_count: 8347
content_path: en/computation/section-core-algorithm-3-2-recursive-functions-church-s-thesis-57ea832.md
relations:
- target: section-core-algorithm-3-does-an-algorithm-always-exist-6cdeae7
  type: belongs_to
  label: belongs to
  note: 'Recursive Functions: Church’s Thesis is a source-section node nested under Does an Algorithm Always Exist?.'
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
math_content_version: 0.5.0
source_catalog_id: section-core-algorithm-3-2-recursive-functions-church-s-thesis-57ea832
definition_count: 6
theory_statement_count: 3
formula_count: 27
concept_marker_count: 20
expanded_reference_count: 0
formula_confidence:
  high: 20
  medium: 5
  low: 2
---

# Recursive Functions: Church’s Thesis

> 中文：**递归函数：丘奇论题**

## Overview

Within “Algorithms,” this section develops the topic's definitions, questions, examples, and conceptual relationships for “Recursive Functions: Church’s Thesis.” It is indexed as part of Computation, Algorithms & Numerics and connected to the source hierarchy and every explicit cross-reference detected in the book.

## Knowledge-map coordinates

- Type: **Source section**
- Branch: **Computation, Algorithms & Numerics**
- Source location: **II.4 §3.2**
- Printed page: **111**
- PDF page: **134**
- Author: **Jean-Luc Chabert**
- Parent article: **Algorithms** / 算法的发展

## Guiding questions

- Is the problem computable?
- How much time and memory does an algorithm require?
- Is the approximation error stable?

## Direct connections

- **belongs to** → **Does an Algorithm Always Exist?**: Recursive Functions: Church’s Thesis is a source-section node nested under Does an Algorithm Always Exist?.

## Provenance and scope

This is an original structural synopsis based on the source hierarchy, page coordinates, and explicit cross-references. It is not a reproduction or paragraph-by-paragraph translation of the book.

<!-- MATH-CONTENT:START -->

# Recursive Functions: Church’s Thesis: complete mathematical theory card

> 中文: **Recursive Functions: Church’s Thesis**

## Source and coverage

- **Source location:** II.4 §3.2
- **Branch:** computation
- **Definition statements:** 6
- **Theory statements:** 3
- **Formulae:** 27
- **Concept markers:** 20
- **Explicit references:** 0

## Rigorous definitions and definitional statements

### D1. Recursive Functions

- **Chinese term:** 递归函数
- **Evidence:** PDF p.134-136; confidence `medium`

Roughly speaking, a recursive function is one that can be calculated by means of an algorithm, but the definition of recursive functions is different, and is completely precise.

### D2. functions

- **Chinese term:** 函数
- **Evidence:** PDF p.134-136; confidence `medium`

To give an idea of what this means, let us consider addition and multiplication as functions from N × N to N.

### D3. Definition 3

- **Chinese term:** Definition 3
- **Evidence:** PDF p.134-136; confidence `medium`

We can define the function “prod” in terms of the function “sum” by means of the following two rules: prod (1, y) equals y and prod (x + 1, y) equals sum (prod (x, y), y).

### D4. substitution

- **Chinese term:** substitution
- **Evidence:** PDF p.134-136; confidence `medium`

For example, (x + y) 2 = prod (sum (x, y), sum (x, y)), so we can obtain the function (x, y) ↦ (x + y) 2 from the functions “sum” and “prod” by means of substitution.

### D5. tive recursion

- **Chinese term:** tive 递归
- **Evidence:** PDF p.134-136; confidence `high`

The second method of construction is called primitive recursion.

### D6. Definition 6

- **Chinese term:** Definition 6
- **Evidence:** PDF p.134-136; confidence `medium`

This means that the values of A(x, y) are extremely large even when x and y are fairly small.


## Formulae and mathematical expressions

Formulae are transcribed from the PDF math fonts, script positions, and layout into Markdown LaTeX. Each item retains its Unicode source transcription, page, and confidence; `low` and `medium` items should be checked against the source page. Formula candidates that are incomplete or contain mixed prose are retained as plain-text source fragments instead of being sent to the math renderer.

### F1. definition · PDF p.134 · `high`

$$
(x_{1},..., x_{n}) in\mathbb{N}^{n}
$$

- **Source transcription:** `(x1,..., xn) in Nn`
- **Context:** Another rough definition of a recursive function is as follows: a recursive function is one that has an induc- φ(1, x2,..., xn) = ψ(x2,..., xn)
- **Transcription note:** clean mathematical typography

### F2. definition · PDF p.134 · `high`

$$
(x_{1},..., x_{n}) \mapsto \phi (\psi _{1}(x_{1},..., x_{n}),..., \psi _{m} (x_{1},..., x_{n})).
$$

- **Source transcription:** `(x1,..., xn) ↦φ(ψ1(x1,..., xn),..., ψm(x1,..., xn)).`
- **Context:** one defines an n-ary function by peano [VI.62] tried to formalize mathematical reason- 1931 and 1936, gödel [VI.92], church [VI.89], and so we can obtain the function (x, y) ↦(x + y)2
- **Transcription note:** clean mathematical typography

### F3. definition · PDF p.134 · `medium`

$$
(x + y)^{2} = prod(sum(x, y), sum(x, y)),
$$

- **Source transcription:** `(x + y)2= prod(sum(x, y), sum(x, y)),`
- **Context:** one defines an n-ary function by peano [VI.62] tried to formalize mathematical reason- 1931 and 1936, gödel [VI.92], church [VI.89], and so we can obtain the function (x, y) ↦(x + y)2
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F4. mathematical-expression · PDF p.134 · `high`

$$
(x, y) \mapsto (x + y)^{2}
$$

- **Source transcription:** `(x, y) ↦(x + y)2`
- **Context:** so we can obtain the function (x, y) ↦(x + y)2
- **Transcription note:** clean mathematical typography

### F5. mathematical-expression · PDF p.134 · `high`

$$
(n + 1)
$$

- **Source transcription:** `(n + 1)`
- **Context:** (n -1)-ary function ψ and an (n + 1)-ary function μ,
- **Transcription note:** clean mathematical typography

### F6. mathematical-expression · PDF p.134 · `medium`

$$
(n -1)
$$

- **Source transcription:** `(n -1)`
- **Context:** (n -1)-ary function ψ and an (n + 1)-ary function μ,
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F7. equation-or-identity · PDF p.134 · `high`

$$
\phi (1, x_{2},..., x_{n}) = \psi (x_{2},..., x_{n})
$$

- **Source transcription:** `φ(1, x2,..., xn) = ψ(x2,..., xn)`
- **Context:** follows: a recursive function is one that has an inducktakes a sequence (x1,..., xn) in Nn and
- **Transcription note:** clean mathematical typography

### F8. mathematical-expression · PDF p.135 · `high`

$$
A(x + 1, y)
$$

- **Source transcription:** `A(x + 1, y)`
- **Context:** the function that takes y to A(x + 1, y) “iterates” the
- **Transcription note:** clean mathematical typography

### F9. equation-or-identity · PDF p.135 · `high`

$$
\phi (k + 1, x^{2}=,..., x \mu (k, \phi (k, x^{n})_{2},..., x_{n}), x_{2},..., x_{n}).
$$

- **Source transcription:** `φ(k + 1, x2=,..., x μ(k, φ(k, xn)2,..., xn), x2,..., xn).`
- **Context:** and In other words, ψ tells you the “initial values” of φ (the values when the first coordinate is 1) and μ tells
- **Transcription note:** clean mathematical typography

### F10. equation-or-identity · PDF p.135 · `high`

$$
A(4, y + 1) = 2^{A( 4,y)},
$$

- **Source transcription:** `A(4, y + 1) = 2A(4,y),`
- **Context:** y are fairly small. For example, A(4, y + 1) = 2A(4,y),
- **Transcription note:** clean mathematical typography

### F11. mathematical-expression · PDF p.135 · `medium`

$$
A(4, y)
$$

- **Source transcription:** `A(4, y)`
- **Context:** so in general A(4, y) is given by an “exponential tower”
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F12. equation-or-identity · PDF p.135 · `high`

$$
A(4, 1) = 2, A(4, 2) = 2^{2} = 4,
$$

- **Source transcription:** `A(4, 1) = 2, A(4, 2) = 22= 4,`
- **Context:** of height y. We have A(4, 1) = 2, A(4, 2) = 22= 4,
- **Transcription note:** clean mathematical typography

### F13. equation-or-identity · PDF p.135 · `high`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
= 16, A(4, 4) = 2^{16}
```

- **Source transcription:** `= 16, A(4, 4) = 216`
- **Context:** of height y. We have A(4, 1) = 2, A(4, 2) = 22= 4, A(4, 3) = 24 = 65 536, and A(4, 5) = 265 536, which is too large a number for its
- **Transcription note:** clean mathematical typography

### F14. equation-or-identity · PDF p.135 · `high`

$$
A(4, 3) = 2^{4}
$$

- **Source transcription:** `A(4, 3) = 24`
- **Context:** so in general A(4, y) is given by an “exponential tower” of height y. We have A(4, 1) = 2, A(4, 2) = 22= 4, = 16, A(4, 4) = 216 = 65 536, and
- **Transcription note:** clean mathematical typography

### F15. mathematical-expression · PDF p.135 · `high`

$$
\phi (k + 1, x_{2},..., x_{n})
$$

- **Source transcription:** `φ(k + 1, x2,..., xn)`
- **Context:** In other words, ψ tells you the “initial values” of φ (the values when the first coordinate is 1) and μ tells uct example was simpler because we did not have a dependence on k.)
- **Transcription note:** clean mathematical typography

### F16. equation-or-identity · PDF p.135 · `high`

$$
A(4, 5) = 2
$$

- **Source transcription:** `A(4, 5) = 2`
- **Context:** A(4, 5) = 265 536, which is too large a number for its
- **Transcription note:** clean mathematical typography

### F17. mathematical-expression · PDF p.135 · `high`

$$
\phi (k, x_{2},..., x_{n}), x_{2},..., x_{n} \text{and} k
$$

- **Source transcription:** `φ(k, x2,..., xn), x2,..., xn and k`
- **Context:** In other words, ψ tells you the “initial values” of φ (the values when the first coordinate is 1) and μ tells uct example was simpler because we did not have a dependence on k.)
- **Transcription note:** clean mathematical typography

### F18. equation-or-identity · PDF p.135 · `high`

$$
A(y) = A(y, y)
$$

- **Source transcription:** `A(y) = A(y, y)`
- **Context:** onal” function A(y) = A(y, y) that is not primi-
- **Transcription note:** clean mathematical typography

### F19. mathematical-expression · PDF p.135 · `medium`

$$
A(x, y).
$$

- **Source transcription:** `A(x, y).`
- **Context:** onal” function A(y) = A(y, y) that is not primitive recursive because it grows faster than any of the If we are trying to understand in a precise way which functions can be calculated algorithmically, then our
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F20. mathematical-expression · PDF p.135 · `high`

$$
g(x_{1},..., x_{n})
$$

- **Source transcription:** `g(x1,..., xn)`
- **Context:** by taking g(x1,..., xn) to be the smallest y such that
- **Transcription note:** clean mathematical typography

### F21. equation-or-identity · PDF p.135 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
f(x_{1}, . . . , x_{n}, y) =
```

- **Source transcription:** `f(x1,..., xn, y) =`
- **Context:** f(x1,..., xn, y) = 0. (If there is no such y, one regards
- **Transcription note:** expression appears truncated

### F22. definition · PDF p.135 · `high`

$$
(x_{1},..., x_{n})
$$

- **Source transcription:** `(x1,..., xn)`
- **Context:** g as undefined for (x1,..., xn). We shall ignore this
- **Transcription note:** clean mathematical typography

### F23. recurrence · PDF p.135 · `medium`

$$
(iii)(ii) A( A(x, A(xand1 y >, y)+ 11), y = = 1. 2 \text{\text{for} \text{every}} y+1 +) = 2 \text{\text{for} \text{every}} A(x, A(x x; y+;1, y)) \text{\text{whenever}} x > 1
$$

- **Source transcription:** `(iii)(ii) A(A(x, A(xand1 y >, y)+ 11), y = = 1. 2 for every y+1 +) = 2 for every A(x, A(x x; y+;1, y)) whenever x > 1`
- **Context:** lar. It is the function A(x, y) that is determined by the following recurrence rules: For example, A(2, y + 1) = A(1, A(2, y)) = A(2, y) + 2. From this and the fact that A(2, 1) = 2 it follows that
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F24. equation-or-identity · PDF p.135 · `high`

$$
A(2, y + 1) = A(1, A(2, y)) = A(2, y) + 2.
$$

- **Source transcription:** `A(2, y + 1) = A(1, A(2, y)) = A(2, y) + 2.`
- **Context:** (iii) A(x+1, y+1) = A(x, A(x+1, y)) whenever x > 1 and y > 1. From this and the fact that A(2, 1) = 2 it follows that A(2, y) = 2y for every y. In a similar way one can
- **Transcription note:** clean mathematical typography

### F25. equation-or-identity · PDF p.135 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
A(2, 1) =
```

- **Source transcription:** `A(2, 1) =`
- **Context:** From this and the fact that A(2, 1) = 2 it follows that
- **Transcription note:** expression appears truncated

### F26. equation-or-identity · PDF p.135 · `high`

$$
A(2, y) = 2y
$$

- **Source transcription:** `A(2, y) = 2y`
- **Context:** A(2, y) = 2y for every y. In a similar way one can
- **Transcription note:** clean mathematical typography

### F27. equation-or-identity · PDF p.135 · `high`

$$
A(3, y) = 2^{y}
$$

- **Source transcription:** `A(3, y) = 2y`
- **Context:** show that A(3, y) = 2y, and in general that for each x
- **Transcription note:** clean mathematical typography


## Theorems, propositions, and theory statements

### T1. Theory statement · PDF p.134-136 · `medium`

Since you also know the “base case” prod (1, y), a simple inductive argument shows that these simple rules completely determine the function “prod.” We have just seen how one function can be “recursively defined” in terms of another.

### T2. Theory statement · PDF p.134-136 · `medium`

It can be shown that for every primitive recursive function φ there is some x such that the function A(x, y) grows faster than φ(y).

### T3. Theory statement · PDF p.134-136 · `medium`

If we are trying to understand in a precise way which functions can be calculated algorithmically, then our definition will surely have to encompass functions like the Ackermann function, since they can in principle be computed.


## Mathematical concept inventory

- **projection functions — projection 函数** · PDF p.134
- **formal — 形式化** · PDF p.134
- **substitution — substitution** · PDF p.134
- **recursive func- — 递归 func** · PDF p.134
- **tions — tions** · PDF p.134
- **primi- — primi** · PDF p.134
- **definition — 定义** · PDF p.134
- **tive recursion — tive 递归** · PDF p.134
- **Primitive Recursive Functions — Primitive 递归函数** · PDF p.134
- **primitive recursive function — primitive 递归函数** · PDF p.135
- **Recursive Functions — 递归函数** · PDF p.135
- **effectively computable — effectively computable** · PDF p.135
- **Ackermann function — Ackermann 函数** · PDF p.135
- **recursive — 递归** · PDF p.135
- **functions — 函数** · PDF p.135
- **minimization — minimization** · PDF p.135
- **Effective Calculability — Effective Calculability** · PDF p.135
- **iteration — 迭代** · PDF p.136
- **Church’s thesis — 丘奇的 thesis** · PDF p.136
- **recursion — 递归** · PDF p.136

## Expanded source cross-references

No explicit bracketed cross-reference was detected in this source interval.

## Verification boundary

Definition sentences, theory statements, and concept markers come from the PDF text layer; formulae are transcribed from math-font and geometric information. Every item retains a PDF page and confidence flag. Complex matrices, fractions, radicals, scripts, and multiline expressions should still be checked against the source PDF.

<!-- MATH-CONTENT:END -->
