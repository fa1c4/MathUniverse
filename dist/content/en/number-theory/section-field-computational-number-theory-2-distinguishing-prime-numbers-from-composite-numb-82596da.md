---
id: section-field-computational-number-theory-2-distinguishing-prime-numbers-from-composite-numb-82596da
lang: en
name: Distinguishing Prime Numbers from Composite Numbers
name_other: 区分素数与合数
name_cn: 区分素数与合数
name_en: Distinguishing Prime Numbers from Composite Numbers
kind: section
kind_label: Source section
branch: number-theory
branch_name: Number Theory
summary: Within “Computational Number Theory,” this section develops the topic's definitions, questions, examples, and conceptual
  relationships for “Distinguishing Prime Numbers from Composite Numbers.” It is indexed as part of Number Theory and connected
  to the source hierarchy and every explicit cross-reference detected in the book.
summary_cn: 本节围绕“区分素数与合数”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“计算数论”以及数论知识体系中的位置。
summary_en: Within “Computational Number Theory,” this section develops the topic's definitions, questions, examples, and
  conceptual relationships for “Distinguishing Prime Numbers from Composite Numbers.” It is indexed as part of Number Theory
  and connected to the source hierarchy and every explicit cross-reference detected in the book.
intuition: ''
objects:
- cannot
- strong Fer every
- mat congruence
- Carmichael numbers
- probabilistic
- are
- prime
- use
- this the “powermod” algorithm
key_ideas: []
questions:
- Do integer solutions exist?
- How are primes distributed?
- Can local information determine a global solution?
section: IV.3 §2
book_page: 349
book_page_end: 353
pdf_page: 372
pdf_page_end: 376
author: Carl Pomerance
status: null
status_cn: null
status_en: null
level: 3
value: 2.45
color: '#facc15'
keywords:
- 区分素数与合数
- Distinguishing Prime Numbers from Composite Numbers
- IV.3 §2
- 计算数论
- Computational Number Theory
- cannot
- strong Fer every
- mat congruence
- Carmichael numbers
- probabilistic
- are
- prime
- use
- this the “powermod” algorithm
source_synopsis_en: ''
outline: []
parent: field-computational-number-theory
parent_article: field-computational-number-theory
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: 591285851d2abb56a4cee9303e072dda76906c658cfc38a6f6e201bf410c7cf4
source_character_count: 19296
content_path: en/number-theory/section-field-computational-number-theory-2-distinguishing-prime-numbers-from-composite-numb-82596da.md
relations:
- target: field-computational-number-theory
  type: belongs_to
  label: belongs to
  note: Distinguishing Prime Numbers from Composite Numbers is a source-section node nested under Computational Number Theory.
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: concept-elliptic-curves
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Distinguishing Prime Numbers from Composite Numbers to Elliptic Curves (III.21);
    1 occurrence(s) are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 376
  count: 1
  evidence_en:
  - just too tough. For example, using the arithmetic of elliptic curves [III.21] we can come up with bona fide proofs of
    primality for huge numbers. This algorithm
- target: concept-modular-arithmetic
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Distinguishing Prime Numbers from Composite Numbers to Modular Arithmetic (III.58);
    2 occurrence(s) are aggregated.
  directed: true
  weight: 0.48
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 373
  count: 2
  evidence_en:
  - ( mod n) . (The meaning of this and similar statements is explained in modular arithmetic [III.58].) This cannot hold
    when n is composite, for if p is a prime
  - compute a ! mod b . How about fermat’s little theorem [III.58]? Note that 2 7 = 128, which is 2 more than a multiple of
    7. Or
- target: result-pnt-rh
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Distinguishing Prime Numbers from Composite Numbers to The Prime Number Theorem
    and the Riemann Hypothesis (V.26); 2 occurrence(s) are aggregated.
  directed: true
  weight: 0.48
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 375
  count: 2
  evidence_en:
  - to log n log log n there are about log n primes (via the prime number theorem [V.26] discussed later in this article);
    so, heuristically, the probability that n is com-
  - his proof assumes a generalization of the riemann hypothesis [V.26]. (We discuss the Riemann hypothesis below; the generalization
    that Miller assumes is
- target: section-field-algebraic-numbers-13-roots-of-unity-06b6cc5
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Distinguishing Prime Numbers from Composite Numbers to Roots of Unity (IV.1 §13);
    1 occurrence(s) are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 376
  count: 1
  evidence_en:
  - certain regular n -gons with straightedge and compass (see algebraic numbers [IV.1 §13]). It was indeed satisfying to
    us to bring in a famous tool of Gauss to say
math_content_version: 0.5.0
source_catalog_id: section-field-computational-number-theory-2-distinguishing-prime-numbers-from-composite-numb-82596da
definition_count: 3
theory_statement_count: 23
formula_count: 45
concept_marker_count: 10
expanded_reference_count: 4
formula_confidence:
  low: 12
  high: 27
  medium: 6
---

# Distinguishing Prime Numbers from Composite Numbers

> 中文：**区分素数与合数**

## Overview

Within “Computational Number Theory,” this section develops the topic's definitions, questions, examples, and conceptual relationships for “Distinguishing Prime Numbers from Composite Numbers.” It is indexed as part of Number Theory and connected to the source hierarchy and every explicit cross-reference detected in the book.

## Knowledge-map coordinates

- Type: **Source section**
- Branch: **Number Theory**
- Source location: **IV.3 §2**
- Printed page: **349**
- PDF page: **372**
- Author: **Carl Pomerance**
- Parent article: **Computational Number Theory** / 计算数论

## Guiding questions

- Do integer solutions exist?
- How are primes distributed?
- Can local information determine a global solution?

## Direct connections

- **belongs to** → **Computational Number Theory**: Distinguishing Prime Numbers from Composite Numbers is a source-section node nested under Computational Number Theory.
- **book cross-reference** → **Elliptic Curves**: The source explicitly points from Distinguishing Prime Numbers from Composite Numbers to Elliptic Curves (1 aggregated occurrence).
- **book cross-reference** → **Modular Arithmetic**: The source explicitly points from Distinguishing Prime Numbers from Composite Numbers to Modular Arithmetic (2 aggregated occurrences).
- **book cross-reference** → **Prime Number Theorem and the Riemann Hypothesis**: The source explicitly points from Distinguishing Prime Numbers from Composite Numbers to Prime Number Theorem and the Riemann Hypothesis (2 aggregated occurrences).
- **book cross-reference** → **Roots of Unity**: The source explicitly points from Distinguishing Prime Numbers from Composite Numbers to Roots of Unity (1 aggregated occurrence).

## Provenance and scope

This is an original structural synopsis based on the source hierarchy, page coordinates, and explicit cross-references. It is not a reproduction or paragraph-by-paragraph translation of the book.

<!-- MATH-CONTENT:START -->

# Distinguishing Prime Numbers from Composite Numbers: complete mathematical theory card

> 中文: **Distinguishing Prime Numbers from Composite Numbers**

## Source and coverage

- **Source location:** IV.3 §2
- **Branch:** number-theory
- **Definition statements:** 3
- **Theory statements:** 23
- **Formulae:** 45
- **Concept markers:** 10
- **Explicit references:** 4

## Rigorous definitions and definitional statements

### D1. are

- **Chinese term:** 是
- **Evidence:** PDF p.372-376; confidence `medium`

The next possibility, 17, has a square that is greater than 269, which means that if 269 were a multiple of 17, then it would also have to be a multiple of some number less than 17.

### D2. this the “powermod” algorithm

- **Chinese term:** this “powermod” 算法
- **Evidence:** PDF p.372-376; confidence `medium`

We call this the “powermod” algorithm.

### D3. Carmichael numbers

- **Chinese term:** Carmichael 数
- **Evidence:** PDF p.372-376; confidence `medium`

These numbers n are called Carmichael numbers, and unfortunately (from the point of view of testing primality) there are infinitely many of them, a result due to Alford, Granville, and me.


## Formulae and mathematical expressions

Formulae are transcribed from the PDF math fonts, script positions, and layout into Markdown LaTeX. Each item retains its Unicode source transcription, page, and confidence; `low` and `medium` items should be checked against the source page. Formula candidates that are incomplete or contain mixed prose are retained as plain-text source fragments instead of being sent to the math renderer.

### F1. mathematical-expression · PDF p.373 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
a^{n} \equiv a (
```

- **Source transcription:** `an≡a (`
- **Context:** an≡a (mod n). If computing a large factorial modulo
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F2. mathematical-expression · PDF p.373 · `high`

$$
\equiv ^{91}2r^{2}
$$

- **Source transcription:** `91≡2r2`
- **Context:** a remainder r1, say, then 291≡2r2
- **Transcription note:** clean mathematical typography

### F3. mathematical-expression · PDF p.373 · `high`

$$
(_{1}\operatorname{mod} 91)
$$

- **Source transcription:** `1(mod 91)`
- **Context:** that if we had already computed 245mod 91, obtaining a remainder r1, say, then 291≡2r2 it is just a short additional calculation to get to our goal, yet the power 45 is only half as big. How to continue
- **Transcription note:** clean mathematical typography

### F4. mathematical-expression · PDF p.373 · `high`

$$
\equiv ^{45}2r^{2}
$$

- **Source transcription:** `45≡2r2`
- **Context:** less than half of 45. If 222mod 91 = r2, then 245≡2r2
- **Transcription note:** clean mathematical typography

### F5. equation-or-identity · PDF p.373 · `high`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
= 720,
```

- **Source transcription:** `= 720,`
- **Context:** of Wilson might just fit the bill. Note that 6! = 720,
- **Transcription note:** clean mathematical typography

### F6. mathematical-expression · PDF p.373 · `medium`

$$
(n -1)
$$

- **Source transcription:** `(n -1)`
- **Context:** theorem asserts that if n is prime, then (n -1)! ≡-1
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F7. mathematical-expression · PDF p.373 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
\equiv -1 (
```

- **Source transcription:** `≡-1 (`
- **Context:** 268! ≡-1 (mod 269), as we have already seen that
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F8. mathematical-expression · PDF p.373 · `high`

$$
2^{1} \equiv 2, 2^{2} \equiv 4, 2^{5} \equiv 32, 2^{11} \equiv 46,
$$

- **Source transcription:** `21≡2,22≡4,25≡32,211≡46,`
- **Context:** So, let us try to illustrate Fermat’s little theorem, taking a = 2 and n = 91. Our sequence of powers is 222≡23, 245≡57,
- **Transcription note:** clean mathematical typography

### F9. mathematical-expression · PDF p.373 · `high`

$$
2^{22} \equiv 23, 2^{45} \equiv 57, 2^{91} \equiv 37,
$$

- **Source transcription:** `222≡23,245≡57,291≡37,`
- **Context:** 25≡32, 211≡46, where each congruence is modulo 91, and each term in the sequence is found by squaring the prior one mod 91
- **Transcription note:** clean mathematical typography

### F10. mathematical-expression · PDF p.374 · `high`

$$
\equiv ^{91}3
$$

- **Source transcription:** `91≡3`
- **Context:** 2 to 3. The answer you should come to is that 391≡3
- **Transcription note:** clean mathematical typography

### F11. equation-or-identity · PDF p.374 · `high`

$$
n -1 = 2^{s}t
$$

- **Source transcription:** `n -1 = 2st`
- **Context:** not divisible by n. Write n -1 = 2st, where t is odd.
- **Transcription note:** clean mathematical typography

### F12. mathematical-expression · PDF p.374 · `high`

$$
a^{2 i t} \equiv -1 (\operatorname{mod} n)
$$

- **Source transcription:** `a2it≡-1 (mod n)`
- **Context:** argue heuristically that they continue to behave as if either at≡1 (mod n) or
- **Transcription note:** clean mathematical typography

### F13. mathematical-expression · PDF p.374 · `high`

$$
a^{t} \equiv 1 (\operatorname{mod} n)
$$

- **Source transcription:** `at≡1 (mod n)`
- **Context:** (Of course, for this particular number, it is obviously argue heuristically that they continue to behave as if a2it≡-1 (mod n) or
- **Transcription note:** clean mathematical typography

### F14. equation-or-identity · PDF p.374 · `high`

$$
n = 561,
$$

- **Source transcription:** `n = 561,`
- **Context:** tive side, there are some composites, such as n = 561,
- **Transcription note:** clean mathematical typography

### F15. equation-or-identity · PDF p.374 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
i = 0, 1, . . . , s -
```

- **Source transcription:** `i = 0, 1,..., s -`
- **Context:** for some i = 0, 1,..., s -1. Call this the strong Fer-
- **Transcription note:** expression appears truncated

### F16. inequality · PDF p.374 · `high`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
a with 1 \le a \le n -1.
```

- **Source transcription:** `a with 1 ⩽a ⩽n -1.`
- **Context:** if one were to choose randomly among all pairs a, n for which an≡a (mod n), with a < n and n bounded If you want only to be able to distinguish between by a large number x, almost certainly (as x grows) you
- **Transcription note:** clean mathematical typography

### F17. mathematical-expression · PDF p.374 · `medium`

$$
[1, n -1]
$$

- **Source transcription:** `[1, n -1]`
- **Context:** a at random from [1, n -1], and begin trying to verify
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F18. mathematical-expression · PDF p.374 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
x^{2} \equiv 1 (
```

- **Source transcription:** `x2≡1 (`
- **Context:** tions to the congruence x2≡1 (mod n), namely ±1.
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F19. inequality · PDF p.374 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
\le a \le n-
```

- **Source transcription:** `⩽a ⩽n-`
- **Context:** we pick some number a with 1 ⩽a ⩽n-1 and discover
- **Transcription note:** expression appears truncated

### F20. mathematical-expression · PDF p.374 · `high`

$$
a^{n - 1} \equiv 1 (\operatorname{mod} n)
$$

- **Source transcription:** `an-1≡1 (mod n)`
- **Context:** is less than one chance in a trillion. Thus we have a we pick some number a with 1 ⩽a ⩽n-1 and discover remarkable probabilistic test for primality. If it tells us x2= an-1≡1 (mod n); so, by the simple property
- **Transcription note:** clean mathematical typography

### F21. equation-or-identity · PDF p.374 · `high`

$$
x = a^{(n - 1 )/ 2}
$$

- **Source transcription:** `x = a(n-1)/2`
- **Context:** is less than one chance in a trillion. Thus we have a we pick some number a with 1 ⩽a ⩽n-1 and discover remarkable probabilistic test for primality. If it tells us x2= an-1≡1 (mod n); so, by the simple property
- **Transcription note:** clean mathematical typography

### F22. equation-or-identity · PDF p.374 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
x^{2} = a^{n - 1} \equiv 1 (
```

- **Source transcription:** `x2= an-1≡1 (`
- **Context:** x2= an-1≡1 (mod n); so, by the simple property
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F23. mathematical-expression · PDF p.374 · `high`

$$
a^{(n - 1 )/ 2}
$$

- **Source transcription:** `a(n-1)/2`
- **Context:** be ±1. Therefore, if we calculate a(n-1)/2and discover
- **Transcription note:** clean mathematical typography

### F24. equation-or-identity · PDF p.374 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
a = 2, n =
```

- **Source transcription:** `a = 2, n =`
- **Context:** Let us try this idea with a = 2, n = 561. We
- **Transcription note:** expression appears truncated

### F25. mathematical-expression · PDF p.374 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
\equiv ^{560}1 (
```

- **Source transcription:** `560≡1 (`
- **Context:** know already that 2560≡1 (mod 561), so what is
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F26. mathematical-expression · PDF p.374 · `high`

$$
\equiv ^{140}67
$$

- **Source transcription:** `140≡67`
- **Context:** root of 1 and computing this we find that 2140≡67
- **Transcription note:** clean mathematical typography

### F27. mathematical-expression · PDF p.375 · `high`

$$
(x + 1)^{7}
$$

- **Source transcription:** `(x + 1)7`
- **Context:** 0 (mod n). For example, (x + 1)7is equal to
- **Transcription note:** clean mathematical typography

### F28. mathematical-expression · PDF p.375 · `high`

$$
x^{7} + 7x^{6} + 21x^{5} + 35x^{4} + 35x^{3} + 21x^{2} + 7x + 1,
$$

- **Source transcription:** `x7+ 7x6+ 21x5+ 35x4+ 35x3+ 21x2+ 7x + 1,`
- **Context:** Branches of Mathematics 0 (mod n). For example, (x + 1)7is equal to and we see each internal coefficient is a multiple of 7. Thus, we have (x + 1)7≡x7+ 1 (mod 7). (Two poly-
- **Transcription note:** clean mathematical typography

### F29. mathematical-expression · PDF p.375 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
(x + 1)^{7} \equiv x^{7} + 1 (
```

- **Source transcription:** `(x + 1)7≡x7+ 1 (`
- **Context:** Thus, we have (x + 1)7≡x7+ 1 (mod 7). (Two poly-
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F30. mathematical-expression · PDF p.375 · `high`

$$
(x + a)^{n} \equiv x^{n} + a^{n} \equiv x^{n} + a (\operatorname{mod} n).
$$

- **Source transcription:** `(x + a)n≡xn+ an≡xn+ a (mod n).`
- **Context:** and a is any integer, then via this binomial-theorem idea and Fermat’s little theorem we have It is an easy exercise to show that this congruence in the simple case a = 1 is actually equivalent to primality.
- **Transcription note:** clean mathematical typography

### F31. mathematical-expression · PDF p.375 · `high`

$$
n^{- 4 / 3}
$$

- **Source transcription:** `n-4/3`
- **Context:** posite, but that none of these primes help us to prove it, is about 4-log n< n-4/3. Since the infinite sum converges, perhaps a stopping point of log n log log n is sufficient, at least for large n.
- **Transcription note:** clean mathematical typography

### F32. inequality · PDF p.375 · `high`

$$
< n^{n - 4 / 3}
$$

- **Source transcription:** `n< n-4/3`
- **Context:** is about 4-log n< n-4/3. Since the infinite sum
- **Transcription note:** clean mathematical typography

### F33. mathematical-expression · PDF p.375 · `medium`

$$
g(x) \equiv h(x) (\operatorname{mod} f(x))
$$

- **Source transcription:** `g(x) ≡h(x) (mod f(x))`
- **Context:** nomial by another to find a quotient and a remainder, just as we do with integers. It makes sense, for ing that g(x) and h(x) leave the same remainder when divided by f(x). We will write g(x) ≡h(x)
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F34. mathematical-expression · PDF p.375 · `medium`

$$
g(x) \equiv h(x)
$$

- **Source transcription:** `g(x) ≡h(x)`
- **Context:** example, to say that g(x) ≡h(x) (mod f(x)), meaning that g(x) and h(x) leave the same remainder (mod n, f (x)) if the remainders upon division by f (x) are congruent mod n. As with the powermod algo-
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F35. mathematical-expression · PDF p.375 · `medium`

$$
f(x)
$$

- **Source transcription:** `f(x)`
- **Context:** example, to say that g(x) ≡h(x) (mod f(x)), meaning that g(x) and h(x) leave the same remainder (mod n, f (x)) if the remainders upon division by f (x) are congruent mod n. As with the powermod algo-
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F36. inequality · PDF p.375 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
a \le 2(
```

- **Source transcription:** `a ⩽2(`
- **Context:** holds for every positive integer a ⩽2(log n)2, then n
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F37. mathematical-expression · PDF p.375 · `high`

$$
g(x)^{n} (\operatorname{mod} n, f (x))
$$

- **Source transcription:** `g(x)n(mod n, f (x))`
- **Context:** are congruent mod n. As with the powermod algorithm for integer congruences, we can quickly compute not too big. This is exactly what Agrawal et al. propose. They have an auxiliary polynomial f(x) of not-too-high
- **Transcription note:** clean mathematical typography

### F38. mathematical-expression · PDF p.375 · `high`

$$
(x + a)^{n} \equiv x^{n} + a (\operatorname{mod} n, f (x))
$$

- **Source transcription:** `(x + a)n≡xn+ a (mod n, f (x))`
- **Context:** They have an auxiliary polynomial f(x) of not-too-high degree such that, if for each a = 1, 2,..., B, for a not-too-high bound B, then n must be in a set that contains the primes and
- **Transcription note:** clean mathematical typography

### F39. equation-or-identity · PDF p.375 · `high`

$$
a = 1, 2,..., B
$$

- **Source transcription:** `a = 1, 2,..., B`
- **Context:** for each a = 1, 2,..., B, for a not-too-high bound B,
- **Transcription note:** clean mathematical typography

### F40. mathematical-expression · PDF p.375 · `high`

$$
(x + a)^{n}
$$

- **Source transcription:** `(x + a)n`
- **Context:** consider the polynomial (x + a)nand expand it in the
- **Transcription note:** clean mathematical typography

### F41. mathematical-expression · PDF p.375 · `medium`

$$
(n -j)
$$

- **Source transcription:** `(n -j)`
- **Context:** has the coefficient n!/(j!(n -j)!) for some j between
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F42. mathematical-expression · PDF p.375 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
n)^{10 . 5}
```

- **Source transcription:** `n)10.5`
- **Context:** about (log n)10.5for the algorithm. Using a numeri-
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F43. mathematical-expression · PDF p.375 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
n)^{7 . 5}
```

- **Source transcription:** `n)7.5`
- **Context:** to (log n)7.5. Recently, Lenstra and I presented a not-so-
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F44. mathematical-expression · PDF p.376 · `high`

$$
n^{1 / 2},
$$

- **Source transcription:** `n1/2,`
- **Context:** what miraculously, one can take the integers up to n1/2,
- **Transcription note:** clean mathematical typography

### F45. mathematical-expression · PDF p.376 · `high`

$$
n^{1 / 4}
$$

- **Source transcription:** `n1/4`
- **Context:** break them into n1/4subintervals of length n1/4, and
- **Transcription note:** clean mathematical typography


## Theorems, propositions, and theory statements

### T1. Theory statement · PDF p.372-376 · `medium`

What we would like is a simply computed criterion that primes satisfy and composites do not, or vice versa.

### T2. Theorem · PDF p.372-376 · `high`

An old theorem of Wilson might just fit the bill.

### T3. Theorem · PDF p.372-376 · `high`

Wilson’s theorem asserts that if n is prime, then (n - 1)! ≡- 1 (mod n).

### T4. Theory statement · PDF p.372-376 · `medium`

Thus, we have an ironclad criterion for primality.

### T5. Theory statement · PDF p.372-376 · `medium`

However, the Wilson criterion does not meet the standard of being simply computed, since we know no especially rapid way of computing factorials modulo another number.

### T6. Theorem · PDF p.372-376 · `high`

It is hard to prove that something cannot be done, and in fact there is no theorem that says we cannot compute a! mod b in polynomial time.

### T7. Theorem · PDF p.372-376 · `high`

So, Wilson’s theorem initially seems promising, but in fact it is no help at all unless we can find a fast way to compute a! mod b.

### T8. Theorem · PDF p.372-376 · `high`

How about fermat’s little theorem [III.58]?

### T9. Theorem · PDF p.372-376 · `high`

So, let us try to illustrate Fermat’s little theorem, taking a = 2 and n = 91.

### T10. Theorem · PDF p.372-376 · `high`

Wait a second: does Fermat’s little theorem not say that we are supposed to get 2 for the final residue?

### T11. Theory statement · PDF p.372-376 · `medium`

Computational Number Theory Quite remarkably, here is an example of a computation that proves that n is composite, yet it does not reveal any nontrivial factorization!

### T12. Theorem · PDF p.372-376 · `high`

The answer you should come to is that 3 91 ≡ 3 (mod 91) : that is, the congruence for Fermat’s little theorem holds.

### T13. Theorem · PDF p.372-376 · `high`

So, as it stands, Fermat’s little theorem can sometimes be used to recognize composites, but it cannot be used to recognize primes.

### T14. Theorem · PDF p.372-376 · `high`

There are two interesting further points to be made regarding Fermat’s little theorem.

### T15. Theorem · PDF p.372-376 · `high`

It is possible to combine Fermat’s little theorem with another elementary property of (odd) prime numbers.

### T16. Theory statement · PDF p.372-376 · `medium`

So now we have found a square root of 1 that is not ± 1, which proves that 561 is composite.

### T17. Theory statement · PDF p.372-376 · `medium`

Here is the general principle that we have illustrated.

### T18. Theorem · PDF p.372-376 · `high`

Indeed, if n were composite, the Monier-Rabin theorem says that the chance that the strong Fermat congruence would hold for twenty random bases is at most 4 - 20, which is less than one chance in a trillion.

### T19. Theorem · PDF p.372-376 · `high`

Up to log n log log n there are about log n primes (via the prime number theorem [V.26] discussed later in this article); so, heuristically, the probability that n is composite, but that none of these primes help us to prove it, is about 4 - log n < n - 4 / 3.

### T20. Theorem · PDF p.372-376 · `high`

Their idea begins with a combination of the binomial theorem and Fermat’s little theorem.

### T21. Theorem · PDF p.372-376 · `high`

Given an integer a, consider the polynomial (x + a) n and expand it in the usual way through the binomial theorem.

### T22. Theorem · PDF p.372-376 · `high`

(Two polynomials are congruent mod n if corresponding coefficients are congruent mod n.) In general, if n is prime and a is any integer, then via this binomial-theorem idea and Fermat’s little theorem we have (x + a) n ≡ x n + a n ≡ x n + a (mod n).

### T23. Theory statement · PDF p.372-376 · `medium`

It is an easy exercise to show that this congruence in the simple case a = 1 is actually equivalent to primality. n - 4 / 3 But as with the Wilson criterion we know no way of quickly verifying that all these coefficients are indeed divisible by n.


## Mathematical concept inventory

- **cannot — cannot** · PDF p.373
- **strong Fer- — strong Fer** · PDF p.374
- **every — every** · PDF p.374
- **mat congruence — mat congruence** · PDF p.374
- **Carmichael numbers — Carmichael 数** · PDF p.374
- **probabilistic — 概率** · PDF p.374
- **are — 是** · PDF p.375
- **prime — prime** · PDF p.375
- **use — use** · PDF p.375
- **this the “powermod” algorithm — this “powermod” 算法** · PDF p.372

## Expanded source cross-references

### R1. Modular Arithmetic (III.58)

- **Chinese title:** 模算术
- **Graph node:** `concept-modular-arithmetic`
- **Occurrences:** 2
- **Evidence PDF pages:** 373
> (mod n). (The meaning of this and similar statements is explained in modular arithmetic [III.58].) This cannot hold when n is composite, for if p is a prime
> compute a! mod b. How about fermat’s little theorem [III.58]? Note that 2 7 = 128, which is 2 more than a multiple of 7. Or

### R2. The Prime Number Theorem and the Riemann Hypothesis (V.26)

- **Chinese title:** 素数定理与黎曼猜想
- **Graph node:** `result-pnt-rh`
- **Occurrences:** 2
- **Evidence PDF pages:** 375
> to log n log log n there are about log n primes (via the prime number theorem [V.26] discussed later in this article); so, heuristically, the probability that n is com-
> his proof assumes a generalization of the riemann hypothesis [V.26]. (We discuss the Riemann hypothesis below; the generalization that Miller assumes is

### R3. Elliptic Curves (III.21)

- **Chinese title:** 椭圆曲线
- **Graph node:** `concept-elliptic-curves`
- **Occurrences:** 1
- **Evidence PDF pages:** 376
> just too tough. For example, using the arithmetic of elliptic curves [III.21] we can come up with bona fide proofs of primality for huge numbers. This algorithm

### R4. Roots of Unity (IV.1 §13)

- **Chinese title:** Roots of Unity
- **Graph node:** `section-field-algebraic-numbers-13-roots-of-unity-06b6cc5`
- **Occurrences:** 1
- **Evidence PDF pages:** 376
> certain regular n -gons with straightedge and compass (see algebraic numbers [IV.1 §13]). It was indeed satisfying to us to bring in a famous tool of Gauss to say


## Verification boundary

Definition sentences, theory statements, and concept markers come from the PDF text layer; formulae are transcribed from math-font and geometric information. Every item retains a PDF page and confidence flag. Complex matrices, fractions, radicals, scripts, and multiline expressions should still be checked against the source PDF.

<!-- MATH-CONTENT:END -->
