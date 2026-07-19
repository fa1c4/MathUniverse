---
id: section-field-enumerative-combinatorics-5-exponential-generating-functions-d11b031
lang: en
name: Exponential Generating Functions
name_other: 指数生成函数
name_cn: 指数生成函数
name_en: Exponential Generating Functions
kind: section
kind_label: Source section
branch: combinatorics
branch_name: Combinatorics
summary: Within “Enumerative and Algebraic Combinatorics,” this section develops the topic's definitions, questions, examples,
  and conceptual relationships for “Exponential Generating Functions.” It is indexed as part of Combinatorics and connected
  to the source hierarchy and every explicit cross-reference detected in the book.
summary_cn: 本节围绕“指数生成函数”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“枚举与代数组合”以及组合数学知识体系中的位置。
summary_en: Within “Enumerative and Algebraic Combinatorics,” this section develops the topic's definitions, questions, examples,
  and conceptual relationships for “Exponential Generating Functions.” It is indexed as part of Combinatorics and connected
  to the source hierarchy and every explicit cross-reference detected in the book.
intuition: ''
objects:
- ordinary generating functions
- sets
- exponential generating
- function
- irreducible
- école
- Québecoise
- frères
- set partition
- nonempty
- nonempty sets
- recurrences
- cycles
- naive
- weighted
- rising factorial
- increasing sequences
- unlabeled
- labeled
- equivalent
- orbits
- updown
- zigzag
key_ideas: []
questions:
- How many objects are there?
- What is the largest structure satisfying the constraints?
- What does a typical random structure look like?
section: IV.18 §5
book_page: 557
book_page_end: 559
pdf_page: 580
pdf_page_end: 582
author: Doron Zeilberger
status: null
status_cn: null
status_en: null
level: 3
value: 2.45
color: '#34d399'
keywords:
- 指数生成函数
- Exponential Generating Functions
- IV.18 §5
- 枚举与代数组合
- Enumerative and Algebraic Combinatorics
- ordinary generating functions
- sets
- exponential generating
- function
- irreducible
- école
- Québecoise
- frères
- set partition
- nonempty
- nonempty sets
- recurrences
- cycles
- naive
- weighted
- rising factorial
- increasing sequences
- unlabeled
- labeled
- equivalent
- orbits
- updown
- zigzag
source_synopsis_en: ''
outline: []
parent: field-enumerative-combinatorics
parent_article: field-enumerative-combinatorics
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: ba57c1de6913bd535805dcac95ed60cb28269087c5ba91477bbb80f7a76c762c
source_character_count: 8289
content_path: en/combinatorics/section-field-enumerative-combinatorics-5-exponential-generating-functions-d11b031.md
relations:
- target: field-enumerative-combinatorics
  type: belongs_to
  label: belongs to
  note: Exponential Generating Functions is a source-section node nested under Enumerative and Algebraic Combinatorics.
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
math_content_version: 0.5.0
source_catalog_id: section-field-enumerative-combinatorics-5-exponential-generating-functions-d11b031
definition_count: 4
theory_statement_count: 7
formula_count: 62
concept_marker_count: 25
expanded_reference_count: 0
formula_confidence:
  high: 43
  low: 11
  medium: 8
---

# Exponential Generating Functions

> 中文：**指数生成函数**

## Overview

Within “Enumerative and Algebraic Combinatorics,” this section develops the topic's definitions, questions, examples, and conceptual relationships for “Exponential Generating Functions.” It is indexed as part of Combinatorics and connected to the source hierarchy and every explicit cross-reference detected in the book.

## Knowledge-map coordinates

- Type: **Source section**
- Branch: **Combinatorics**
- Source location: **IV.18 §5**
- Printed page: **557**
- PDF page: **580**
- Author: **Doron Zeilberger**
- Parent article: **Enumerative and Algebraic Combinatorics** / 枚举与代数组合

## Guiding questions

- How many objects are there?
- What is the largest structure satisfying the constraints?
- What does a typical random structure look like?

## Direct connections

- **belongs to** → **Enumerative and Algebraic Combinatorics**: Exponential Generating Functions is a source-section node nested under Enumerative and Algebraic Combinatorics.

## Provenance and scope

This is an original structural synopsis based on the source hierarchy, page coordinates, and explicit cross-references. It is not a reproduction or paragraph-by-paragraph translation of the book.

<!-- MATH-CONTENT:START -->

# Exponential Generating Functions: complete mathematical theory card

> 中文: **Exponential Generating Functions**

## Source and coverage

- **Source location:** IV.18 §5
- **Branch:** combinatorics
- **Definition statements:** 4
- **Theory statements:** 7
- **Formulae:** 62
- **Concept markers:** 25
- **Explicit references:** 0

## Rigorous definitions and definitional statements

### D1. irreducible

- **Chinese term:** irreducible
- **Evidence:** PDF p.580-582; confidence `high`

The EGF of a sequence {a(n)} ∞ n = 0 is defined to be ∞ ∑ a(n) x n. n! n = 0 Labeled objects can be often viewed as sets of smaller irreducible objects.

### D2. Québecoise

- **Chinese term:** Québecoise
- **Evidence:** PDF p.580-582; confidence `medium`

It was fully “categorized” by means of Joyal’s theory of species, which grew to be a beautiful theory of enumeration in the hands of the école Québecoise (the Labelle and Bergeron frères, Leroux, and others).

### D3. Definition 3

- **Chinese term:** Definition 3
- **Evidence:** PDF p.580-582; confidence `medium`

Branches of Mathematics same as (a 2, a 3,..., a n, a 1), which is the same as (a 3,..., a n, a 1, a 2), etc., which means that we can pick the first entry arbitrarily, after which we have (n - 1)! choices for placing the remaining entries.

### D4. zigzag

- **Chinese term:** zigzag
- **Evidence:** PDF p.580-582; confidence `high`

A permutation of a 1 · · · a n is called up-down (or sometimes zigzag) if a 1 < a 2 > a 3 < a 4 > a 5 < · · ·.


## Formulae and mathematical expressions

Formulae are transcribed from the PDF math fonts, script positions, and layout into Markdown LaTeX. Each item retains its Unicode source transcription, page, and confidence; `low` and `medium` items should be checked against the source page. Formula candidates that are incomplete or contain mixed prose are retained as plain-text source fragments instead of being sent to the math renderer.

### F1. equation-or-identity · PDF p.580 · `high`

$$
a(k)b(n_{k = 0} -k),
$$

- **Source transcription:** `k=0a(k)b(n -k),`
- **Context:** n c(n) = ger between 0 and n), which forces the size of the second component to be n -k,
- **Transcription note:** clean mathematical typography

### F2. equation-or-identity · PDF p.580 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
c(n) =
```

- **Source transcription:** `c(n) =`
- **Context:** \sum n a(k)b(n -k), k
- **Transcription note:** expression appears truncated

### F3. mathematical-expression · PDF p.580 · `medium`

$$
n -k,
$$

- **Source transcription:** `n -k,`
- **Context:** k=0 ger between 0 and n), which forces the size of the
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F4. mathematical-expression · PDF p.580 · `medium`

$$
a(k)b(n -k)
$$

- **Source transcription:** `a(k)b(n -k)`
- **Context:** k and B families, respectively, using the available n ∞
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F5. mathematical-expression · PDF p.580 · `medium`

$$
c(n)
$$

- **Source transcription:** `c(n)`
- **Context:** \sum a(k) xk b(n -k)
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F6. mathematical-expression · PDF p.580 · `high`

$$
a(k)x_{k} b(n -k)
$$

- **Source transcription:** `a(k)xk b(n -k)`
- **Context:** \sum c(n) n!xn = (n -k)!xn-k
- **Transcription note:** clean mathematical typography

### F7. equation-or-identity · PDF p.580 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
n! x^{n} =
```

- **Source transcription:** `n!xn =`
- **Context:** a(k) xk b(n -k) (n -k)!xn-k k!
- **Transcription note:** expression appears truncated

### F8. mathematical-expression · PDF p.580 · `high`

$$
(n -k)!x^{n - k}
$$

- **Source transcription:** `(n -k)!xn-k`
- **Context:** xk b(n -k) n!xn = k! n=0
- **Transcription note:** clean mathematical typography

### F9. equation-or-identity · PDF p.580 · `high`

$$
a(k)^{n = 0 k = 0}
$$

- **Source transcription:** `n=0k=a(k)0`
- **Context:** (n -k)!xn-k k! b(n -k) xk
- **Transcription note:** clean mathematical typography

### F10. mathematical-expression · PDF p.580 · `high`

$$
b(n(n - -k)k)!x^{n - k}
$$

- **Source transcription:** `b(n(n - -k)k)!xn-k`
- **Context:** \sum a(k). =
- **Transcription note:** clean mathematical typography

### F11. equation-or-identity · PDF p.580 · `high`

$$
k=0
$$

- **Source transcription:** `k=0`
- **Context:** = k! n-k=0 EGF(B) = exp[EGF(A)].
- **Transcription note:** clean mathematical typography

### F12. equation-or-identity · PDF p.580 · `high`

$$
n-k=0
$$

- **Source transcription:** `n-k=0`
- **Context:** k! k=0 EGF(B) = exp[EGF(A)].
- **Transcription note:** clean mathematical typography

### F13. mathematical-expression · PDF p.580 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
(A)]^{k}/k
```

- **Source transcription:** `(A)]k/k`
- **Context:** objects is [EGF(A)]k/k!, since there are exactly k! ways
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F14. mathematical-expression · PDF p.580 · `high`

$$
{a(n)}^{\infty}
$$

- **Source transcription:** `{a(n)}∞`
- **Context:** The EGF of a sequence {a(n)}∞
- **Transcription note:** clean mathematical typography

### F15. equation-or-identity · PDF p.580 · `high`

$$
n=0
$$

- **Source transcription:** `n=0`
- **Context:** combinatorial family A, then The EGF of a sequence {a(n)}∞ for many years, and was also implicit in many older Labeled objects can be often viewed as sets of smaller
- **Transcription note:** clean mathematical typography

### F16. equation-or-identity · PDF p.580 · `high`

$$
(B) = \exp[EGF(A)].
$$

- **Source transcription:** `(B) = exp[EGF(A)].`
- **Context:** k=0 n-k=0
- **Transcription note:** clean mathematical typography

### F17. equation-or-identity · PDF p.580 · `high`

$$
a(n)_{n = 0}
$$

- **Source transcription:** `n=0a(n)`
- **Context:** combinatorial family A, then The EGF of a sequence {a(n)}∞ for many years, and was also implicit in many older Labeled objects can be often viewed as sets of smaller
- **Transcription note:** clean mathematical typography

### F18. mathematical-expression · PDF p.581 · `high`

$$
(a_{2}, a_{3},..., a_{n}, a_{1})
$$

- **Source transcription:** `(a2, a3,..., an, a1)`
- **Context:** IV. Branches of Mathematics (a3,..., an, a1, a2), etc., which means that we can pick the first entry arbitrarily, after which we have (n -1)!
- **Transcription note:** clean mathematical typography

### F19. mathematical-expression · PDF p.581 · `high`

$$
(a_{3},..., a_{n}, a_{1}, a_{2})
$$

- **Source transcription:** `(a3,..., an, a1, a2)`
- **Context:** (a3,..., an, a1, a2), etc., which means that we can pick
- **Transcription note:** clean mathematical typography

### F20. mathematical-expression · PDF p.581 · `medium`

$$
(n -1)
$$

- **Source transcription:** `(n -1)`
- **Context:** the first entry arbitrarily, after which we have (n -1)!
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F21. equation-or-identity · PDF p.581 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
(n_{n = 1} -1)!x_{n} =
```

- **Source transcription:** `n=1(n -1)!xn=`
- **Context:** \sum n=1 = -log(1 -x) = log(1 -x)-1.
- **Transcription note:** expression appears truncated

### F22. equation-or-identity · PDF p.581 · `high`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
= -^{n =}\log^{1}(1 -x) = \log(1 -x)^{- 1} .
```

- **Source transcription:** `= -n=log1(1 -x) = log(1 -x)-1.`
- **Context:** n! n=1 Using the fundamental theorem, we get that the EGF of permutations is
- **Transcription note:** clean mathematical typography

### F23. equation-or-identity · PDF p.581 · `high`

$$
b(n)_{n = 0}
$$

- **Source transcription:** `n=0b(n)`
- **Context:** ∞ \sum where b(n) (so-called Bell numbers) denotes the number of set partitions of an n-element set.
- **Transcription note:** clean mathematical typography

### F24. equation-or-identity · PDF p.581 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
(\log(1 -x)^{- 1} ) = (1 -x)^{- 1} =
```

- **Source transcription:** `(log(1 -x)-1) = (1 -x)-1=`
- **Context:** \sum n! xn= n!xn,
- **Transcription note:** expression appears truncated

### F25. equation-or-identity · PDF p.581 · `high`

$$
x_{n = 0}^{n} =_{n = 0}
$$

- **Source transcription:** `n=0xn=n=0`
- **Context:** n! exp(log(1 -x)-1) = (1 -x)-1= and voilà we have a beautiful new proof that the number of permutations on n objects is n!.
- **Transcription note:** clean mathematical typography

### F26. mathematical-expression · PDF p.581 · `high`

$$
A, {A_{1},..., A_{r} }
$$

- **Source transcription:** `A, {A1,..., Ar}`
- **Context:** disjoint nonempty subsets of A, {A1,..., Ar}, such that
- **Transcription note:** clean mathematical typography

### F27. mathematical-expression · PDF p.581 · `medium`

$$
{1, 2}
$$

- **Source transcription:** `{1, 2}`
- **Context:** partitions of the 2-element set {1, 2} are {{1}, {2}} and
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F28. mathematical-expression · PDF p.581 · `medium`

$$
{{1}, {2}}
$$

- **Source transcription:** `{{1}, {2}}`
- **Context:** partitions of the 2-element set {1, 2} are {{1}, {2}} and
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F29. mathematical-expression · PDF p.581 · `medium`

$$
{{1, 2}}.
$$

- **Source transcription:** `{{1, 2}}.`
- **Context:** the union of all the Ai equals A. For example, the set partitions of the 2-element set {1, 2} are {{1}, {2}} and The atomic objects in this example are nonempty sets. (We think of a set A as being the “trivial” partition of
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F30. mathematical-expression · PDF p.581 · `medium`

$$
{1,..., n}
$$

- **Source transcription:** `{1,..., n}`
- **Context:** {1,..., n} with exactly k cycles, which we shall denote
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F31. equation-or-identity · PDF p.581 · `high`

$$
c(n, k)\alpha _{k = 0}^{k}
$$

- **Source transcription:** `k=0c(n, k)αk`
- **Context:** by c(n, k). Here we are fixing n and letting k vary, so n the generating function is Cn(α) = we have to do to calculate this is go from naive count-
- **Transcription note:** clean mathematical typography

### F32. equation-or-identity · PDF p.581 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
C_{n}(\alpha ) =
```

- **Source transcription:** `Cn(α) =`
- **Context:** the generating function is Cn(α) =
- **Transcription note:** expression appears truncated

### F33. equation-or-identity · PDF p.581 · `high`

$$
a(0) = 0.
$$

- **Source transcription:** `a(0) = 0.`
- **Context:** Clearly, when n = 0 this cannot be done, so a(0) = 0.
- **Transcription note:** clean mathematical typography

### F34. equation-or-identity · PDF p.581 · `high`

$$
n!x^{n} = e^{x} -1.
$$

- **Source transcription:** `n!xn = ex -1.`
- **Context:** ∞ \sum A(x) = 0 + n=1
- **Transcription note:** clean mathematical typography

### F35. equation-or-identity · PDF p.581 · `high`

$$
A(x) = 0 +_{n = 1}
$$

- **Source transcription:** `A(x) = 0 +n=1`
- **Context:** \sum n!xn = ex -1. It follows immediately from the fundamental theorem that
- **Transcription note:** clean mathematical typography

### F36. mathematical-expression · PDF p.581 · `high`

$$
(1-x)^{- 1}
$$

- **Source transcription:** `(1-x)-1`
- **Context:** is α log(1-x)-1, so the weighted EGF for permutations
- **Transcription note:** clean mathematical typography

### F37. equation-or-identity · PDF p.581 · `high`

$$
b(n)_{n = 0}x^{n} = e^{e x - 1},
$$

- **Source transcription:** `n=0b(n)xn= eex-1,`
- **Context:** ∞ \sum an identity of Bell. Nowadays, with computer algebra systems, this can be used immediately to crank out the
- **Transcription note:** clean mathematical typography

### F38. mathematical-expression · PDF p.581 · `high`

$$
(\alpha )_{n}
$$

- **Source transcription:** `(α)n`
- **Context:** ∞ \sum (1) exp(α · log(1 -x)-1) = (1 -x)-α=
- **Transcription note:** clean mathematical typography

### F39. equation-or-identity · PDF p.581 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
(\alpha \cdot \log(1 -x)^{- 1} ) = (1 -x)^{- \alpha} =
```

- **Source transcription:** `(α · log(1 -x)-1) = (1 -x)-α=`
- **Context:** (α)n (1) n!xn, n=0
- **Transcription note:** expression appears truncated

### F40. equation-or-identity · PDF p.581 · `high`

$$
(\alpha )_{n} = \alpha (\alpha + 1) \cdot \cdot \cdot (\alpha + n -1)
$$

- **Source transcription:** `(α)n = α(α + 1) · · · (α + n -1)`
- **Context:** n=0 where is the so-called rising factorial. We have therefore derived the far less trivial result that the number of
- **Transcription note:** clean mathematical typography

### F41. mathematical-expression · PDF p.581 · `high`

$$
(\alpha )_{n}.
$$

- **Source transcription:** `(α)n.`
- **Context:** the coefficient of αkin (α)n.
- **Transcription note:** clean mathematical typography

### F42. equation-or-identity · PDF p.581 · `high`

$$
z^{2} + \cos^{2}z = 1.
$$

- **Source transcription:** `2z + cos2z = 1.`
- **Context:** I used this technique to give a combinatorial proof of the Pythagorean theorem in the form The functions sin z and cos z are the weighted EGFs for increasing sequences of odd and even lengths, respec-
- **Transcription note:** clean mathematical typography

### F43. mathematical-expression · PDF p.581 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
(-1)^{[}
```

- **Source transcription:** `(-1)[`
- **Context:** tively, with weight (-1)[length/2]. Hence the left-hand
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F44. inequality · PDF p.581 · `high`

$$
a_{1} < \cdot \cdot \cdot < a_{k},
$$

- **Source transcription:** `a1 < · · · < ak,`
- **Context:** side is the weighted EGF for ordered pairs of increasing sequences b1 < · · · < br,
- **Transcription note:** clean mathematical typography

### F45. inequality · PDF p.581 · `high`

$$
b_{1} < \cdot \cdot \cdot < b_{r},
$$

- **Source transcription:** `b1 < · · · < br,`
- **Context:** sequences a1 < · · · < ak,
- **Transcription note:** clean mathematical typography

### F46. mathematical-expression · PDF p.581 · `high`

$$
(n -1)!, \text{since} (a_{1}, a_{2},..., a_{n})
$$

- **Source transcription:** `(n -1)!, since (a1, a2,..., an)`
- **Context:** disjoint union of cycles, so the atomic objects are now cycles. How many n-cycles are there? The answer IV. Branches of Mathematics
- **Transcription note:** clean mathematical typography

### F47. mathematical-expression · PDF p.582 · `high`

$$
{a_{1},..., a_{k}} \text{and} {b_{1},..., b_{r} }
$$

- **Source transcription:** `{a1,..., ak} and {b1,..., br}`
- **Context:** such that k and r have the same parity, the sets mers was Pólya’s initial motivation (see mathematics and chemistry [VII.1 §2.3]). of the two sets is {1, 2,..., k + r}. There is a killer
- **Transcription note:** clean mathematical typography

### F48. mathematical-expression · PDF p.582 · `high`

$$
{1, 2,..., k + r}
$$

- **Source transcription:** `{1, 2,..., k + r}`
- **Context:** of the two sets is {1, 2,..., k + r}. There is a killer
- **Transcription note:** clean mathematical typography

### F49. inequality · PDF p.582 · `high`

$$
a_{k} < b_{r}
$$

- **Source transcription:** `ak < br`
- **Context:** If ak < br then map the pair to
- **Transcription note:** clean mathematical typography

### F50. inequality · PDF p.582 · `high`

$$
b_{1} < \cdot \cdot \cdot < b_{r - 1}.
$$

- **Source transcription:** `b1 < · · · < br-1.`
- **Context:** count these equivalence classes. But what is the equiva1 < · · · < ak < br, alence? The answer is that there is always a symmetry group [I.3 §2.1] involved, and it leads to a natural
- **Transcription note:** clean mathematical typography

### F51. inequality · PDF p.582 · `high`

$$
a_{1} < \cdot \cdot \cdot < a_{k} < b_{r},
$$

- **Source transcription:** `a1 < · · · < ak < br,`
- **Context:** If ak < br then map the pair to count these equivalence classes. But what is the equivb1 < · · · < br-1. alence? The answer is that there is always a symme-
- **Transcription note:** clean mathematical typography

### F52. inequality · PDF p.582 · `high`

$$
b_{1} < \cdot \cdot \cdot < b_{r} < a_{k}.
$$

- **Source transcription:** `b1 < · · · < br < ak.`
- **Context:** equivalence relation. Let the symmetry group be G, and a1 < · · · < ak-1, let the set of labeled objects be A. Then two objects a For example, the pair
- **Transcription note:** clean mathematical typography

### F53. inequality · PDF p.582 · `high`

$$
a_{1} < \cdot \cdot \cdot < a_{k - 1},
$$

- **Source transcription:** `a1 < · · · < ak-1,`
- **Context:** and otherwise map it to equivalence relation. Let the symmetry group be G, and b1 < · · · < br < ak. let the set of labeled objects be A. Then two objects a
- **Transcription note:** clean mathematical typography

### F54. equation-or-identity · PDF p.582 · `high`

$$
b = g(a)
$$

- **Source transcription:** `b = g(a)`
- **Context:** and b of A are regarded as equivalent if b = g(a) for
- **Transcription note:** clean mathematical typography

### F55. equation-or-identity · PDF p.582 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
(-1)^{2} \cdot (-1)^{4} =
```

- **Source transcription:** `(-1)2· (-1)4=`
- **Context:** whose sign is (-1)2· (-1)4= 1, goes to the pair
- **Transcription note:** expression appears truncated

### F56. equation-or-identity · PDF p.582 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
(-1)^{2} \cdot (-1)^{3} = -
```

- **Source transcription:** `(-1)2· (-1)3= -`
- **Context:** whose sign is (-1)2· (-1)3= -1 (and vice versa).
- **Transcription note:** expression appears truncated

### F57. mathematical-expression · PDF p.582 · `high`

$$
a_{1} \cdot \cdot \cdot a_{n}
$$

- **Source transcription:** `a1 · · · an`
- **Context:** down permutations. A permutation of a1 · · · an is
- **Transcription note:** clean mathematical typography

### F58. inequality · PDF p.582 · `high`

$$
a_{1} < a_{2} >
$$

- **Source transcription:** `a1 < a2 >`
- **Context:** called up-down (or sometimes zigzag) if a1 < a2 >
- **Transcription note:** clean mathematical typography

### F59. inequality · PDF p.582 · `low`

$$
a_{3} < a_{4} > a_{5} < \cdot \cdot \cdot
$$

- **Source transcription:** `a3 < a4 > a5 < · · ·`
- **Context:** a3 < a4 > a5 < · · ·. Let an be the number of up-down
- **Transcription note:** expression appears truncated

### F60. equation-or-identity · PDF p.582 · `high`

$$
a(n)_{n = 0}x^{n} = sec x + \tan x.
$$

- **Source transcription:** `n=0a(n)xn= sec x + tan x.`
- **Context:** ∞ \sum ilies. If instead we were to ask each person “How big This is equivalent to saying that
- **Transcription note:** clean mathematical typography

### F61. equation-or-identity · PDF p.582 · `high`

$$
a(n) = 1 + \sin x.
$$

- **Source transcription:** `a(n)= 1 + sin x.`
- **Context:** \sum of that number, then the calculation would come out cos x · just right, since a family of size k would get a credit
- **Transcription note:** clean mathematical typography

### F62. equation-or-identity · PDF p.582 · `high`

$$
x \cdot _{n = 0}
$$

- **Source transcription:** `x ·n=0`
- **Context:** xn = 1 + sin x. of 1/k for each of its members, and would therefore Can you find the appropriate set and the killer involu-
- **Transcription note:** clean mathematical typography


## Theorems, propositions, and theory statements

### T1. Theorem · PDF p.580-582 · `high`

Summing from k = 0 to k = ∞ we get the “fundamental theorem of exponential generating functions.” If B is a labeled combinatorial family that can be viewed as sets of “connected components” that belong to a combinatorial family A, then EGF (B) = exp [EGF (A)].

### T2. Theorem · PDF p.580-582 · `high`

This useful theorem was part of the physics folklore for many years, and was also implicit in many older combinatorial proofs.

### T3. Theorem · PDF p.580-582 · `high`

A(x) = 0 + n = 1 It follows immediately from the fundamental theorem that ∞ ∑ b(n) x n = e e x - 1, n! n = 0 an identity of Bell.

### T4. Formula / identity · PDF p.580-582 · `medium`

How about an EGF-style proof of Levi Ben Gerson’s celebrated formula for the number of permutations on n objects, n!

### T5. Theorem · PDF p.580-582 · `high`

Using the fundamental theorem, we get that the EGF of permutations is ∞ ∞ ∑ ∑ n! exp (log (1 - x) - 1) = (1 - x) - 1 = x n = n! x n, n = 0 n = 0 and voilà we have a beautiful new proof that the number of permutations on n objects is n!.

### T6. Theorem · PDF p.580-582 · `high`

The fundamental theorem of exponential generating functions carries over word-forword to weighted counting.

### T7. Theorem · PDF p.580-582 · `high`

About ten years ago (Ehrenpreis and Zeilberger 1994) I used this technique to give a combinatorial proof of the Pythagorean theorem in the form sin 2 z + cos 2 z = 1.


## Mathematical concept inventory

- **ordinary generating func- — ordinary generating func** · PDF p.580
- **tions — tions** · PDF p.580
- **sets — 集合** · PDF p.580
- **exponential generating — exponential generating** · PDF p.580
- **function — 函数** · PDF p.580
- **irreducible — irreducible** · PDF p.580
- **école — école** · PDF p.581
- **Québecoise — Québecoise** · PDF p.581
- **frères — frères** · PDF p.581
- **set partition — 集合 partition** · PDF p.581
- **nonempty — nonempty** · PDF p.581
- **nonempty sets — nonempty 集合** · PDF p.581
- **recurrences — recurrences** · PDF p.581
- **cycles — cycles** · PDF p.581
- **naive — 朴素** · PDF p.581
- **weighted — weighted** · PDF p.581
- **rising factorial — rising factorial** · PDF p.581
- **increasing sequences — increasing sequences** · PDF p.581
- **unlabeled — unlabeled** · PDF p.582
- **labeled — labeled** · PDF p.582
- **equivalent — equivalent** · PDF p.582
- **orbits — orbits** · PDF p.582
- **up- — up** · PDF p.582
- **down — down** · PDF p.582
- **zigzag — zigzag** · PDF p.582

## Expanded source cross-references

No explicit bracketed cross-reference was detected in this source interval.

## Verification boundary

Definition sentences, theory statements, and concept markers come from the PDF text layer; formulae are transcribed from math-font and geometric information. Every item retains a PDF page and confidence flag. Complex matrices, fractions, radicals, scripts, and multiline expressions should still be checked against the source PDF.

<!-- MATH-CONTENT:END -->
