---
id: section-field-analytic-number-theory-2-bounds-for-the-number-of-primes-d60b67e
lang: en
name: Bounds for the Number of Primes
name_other: 素数个数的界
name_cn: 素数个数的界
name_en: Bounds for the Number of Primes
kind: section
kind_label: Source section
branch: number-theory
branch_name: Number Theory
summary: Within “Analytic Number Theory,” this section develops the topic's definitions, questions, examples, and conceptual
  relationships for “Bounds for the Number of Primes.” It is indexed as part of Number Theory and connected to the source
  hierarchy and every explicit cross-reference detected in the book.
summary_cn: 本节围绕“素数个数的界”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“解析数论”以及数论知识体系中的位置。
summary_en: Within “Analytic Number Theory,” this section develops the topic's definitions, questions, examples, and conceptual
  relationships for “Bounds for the Number of Primes.” It is indexed as part of Number Theory and connected to the source
  hierarchy and every explicit cross-reference detected in the book.
intuition: ''
objects:
- all
- absolutely convergent
- its
- inclusionexclusion principle
- can
- does not
key_ideas: []
questions:
- Do integer solutions exist?
- How are primes distributed?
- Can local information determine a global solution?
section: IV.2 §2
book_page: 333
book_page_end: 336
pdf_page: 356
pdf_page_end: 359
author: Andrew Granville
status: null
status_cn: null
status_en: null
level: 3
value: 2.45
color: '#facc15'
keywords:
- 素数个数的界
- Bounds for the Number of Primes
- IV.2 §2
- 解析数论
- Analytic Number Theory
- all
- absolutely convergent
- its
- inclusionexclusion principle
- can
- does not
source_synopsis_en: ''
outline: []
parent: field-analytic-number-theory
parent_article: field-analytic-number-theory
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: ce7b63748703f5374bfc4ddf917e6f1bee18dfa5dbdacab33de79505f22fc16d
source_character_count: 13469
content_path: en/number-theory/section-field-analytic-number-theory-2-bounds-for-the-number-of-primes-d60b67e.md
relations:
- target: field-analytic-number-theory
  type: belongs_to
  label: belongs to
  note: Bounds for the Number of Primes is a source-section node nested under Analytic Number Theory.
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: section-concept-probability-distributions-4-random-variables-mean-and-variance-b470cd0
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Bounds for the Number of Primes to Random Variables, Mean, and Variance (III.71
    §4); 1 occurrence(s) are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 358
  count: 1
  evidence_en:
  - let X 3 , X 4 , . . . be an infinite sequence of random variables [III.71 §4] taking the values 0 or 1, and let the variable
    X n equal 1 with probability 1 / log n (so that
- target: section-concept-probability-distributions-5-the-normal-distribution-and-the-central-limit-th-f28336a
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Bounds for the Number of Primes to The Normal Distribution and the Central Limit
    Theorem (III.71 §5); 1 occurrence(s) are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 359
  count: 1
  evidence_en:
  - '[III.71 §5] one can prove that, with probability 1, there are'
math_content_version: 0.5.0
source_catalog_id: section-field-analytic-number-theory-2-bounds-for-the-number-of-primes-d60b67e
definition_count: 2
theory_statement_count: 14
formula_count: 50
concept_marker_count: 7
expanded_reference_count: 2
formula_confidence:
  high: 29
  medium: 4
  low: 17
---

# Bounds for the Number of Primes

> 中文：**素数个数的界**

## Overview

Within “Analytic Number Theory,” this section develops the topic's definitions, questions, examples, and conceptual relationships for “Bounds for the Number of Primes.” It is indexed as part of Number Theory and connected to the source hierarchy and every explicit cross-reference detected in the book.

## Knowledge-map coordinates

- Type: **Source section**
- Branch: **Number Theory**
- Source location: **IV.2 §2**
- Printed page: **333**
- PDF page: **356**
- Author: **Andrew Granville**
- Parent article: **Analytic Number Theory** / 解析数论

## Guiding questions

- Do integer solutions exist?
- How are primes distributed?
- Can local information determine a global solution?

## Direct connections

- **belongs to** → **Analytic Number Theory**: Bounds for the Number of Primes is a source-section node nested under Analytic Number Theory.
- **book cross-reference** → **Random Variables, Mean, and Variance**: The source explicitly points from Bounds for the Number of Primes to Random Variables, Mean, and Variance (1 aggregated occurrence).
- **book cross-reference** → **The Normal Distribution and the Central Limit Theorem**: The source explicitly points from Bounds for the Number of Primes to The Normal Distribution and the Central Limit Theorem (1 aggregated occurrence).

## Provenance and scope

This is an original structural synopsis based on the source hierarchy, page coordinates, and explicit cross-references. It is not a reproduction or paragraph-by-paragraph translation of the book.

<!-- MATH-CONTENT:START -->

# Bounds for the Number of Primes: complete mathematical theory card

> 中文: **Bounds for the Number of Primes**

## Source and coverage

- **Source location:** IV.2 §2
- **Branch:** number-theory
- **Definition statements:** 2
- **Theory statements:** 14
- **Formulae:** 50
- **Concept markers:** 7
- **Explicit references:** 2

## Rigorous definitions and definitional statements

### D1. all

- **Chinese term:** 所有
- **Evidence:** PDF p.356-359; confidence `medium`

After deleting every second integer up to x other than 2 (which we call “sieving by 2”) one is left with roughly half the integers up to x; after sieving by 3, one is left with roughly two thirds of those that had remained; continuing like this we expect to have about 1 - 1 x (4) p p ⩽ y integers left by the time we have sieved with all the primes up to y.

### D2. Definition 2

- **Chinese term:** Definition 2
- **Evidence:** PDF p.356-359; confidence `medium`

Cramér’s suggestion was that any statement about the distribution of 1s in the sequence that represents the primes will be true if and only if it is true with probability 1 for his random sequences.


## Formulae and mathematical expressions

Formulae are transcribed from the PDF math fonts, script positions, and layout into Markdown LaTeX. Each item retains its Unicode source transcription, page, and confidence; `low` and `medium` items should be checked against the source page. Formula candidates that are incomplete or contain mixed prose are retained as plain-text source fragments instead of being sent to the math renderer.

### F1. mathematical-expression · PDF p.356 · `high`

$$
\cdot \cdot \cdot _{2} p^{a k}
$$

- **Source transcription:** `2· · · pak`
- **Context:** and p1p2 · · · pk+1, and hence their difference, 1, which is impossible. 1pa2 :
- **Transcription note:** clean mathematical typography

### F2. inequality · PDF p.356 · `high`

$$
n\ge 1
$$

- **Source transcription:** `n⩾1`
- **Context:** \sum ns 2· · · pak
- **Transcription note:** clean mathematical typography

### F3. mathematical-expression · PDF p.356 · `high`

$$
(p_{2}^{a 1} \cdot \cdot \cdot p\frac{a}{k}^{k})^{s}
$$

- **Source transcription:** `(pa12· · · pkak)s`
- **Context:** n⩾1 \sum a1,a2,...,ak⩾0
- **Transcription note:** clean mathematical typography

### F4. inequality · PDF p.356 · `high`

$$
a_{1},a_{2},...,a_{k}\ge 0
$$

- **Source transcription:** `a1,a2,...,ak⩾0`
- **Context:** 1pa2 k)s \sum
- **Transcription note:** clean mathematical typography

### F5. mathematical-expression · PDF p.356 · `medium`

$$
\cdot \cdot \cdot
$$

- **Source transcription:** `· · ·`
- **Context:** \sum (pa1 (pa2
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F6. mathematical-expression · PDF p.356 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
(p^{a 1}
```

- **Source transcription:** `(pa1`
- **Context:** \sum · · · (pa2 (pak
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F7. mathematical-expression · PDF p.356 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
(p^{a k}
```

- **Source transcription:** `(pak`
- **Context:** (pa1 (pa2 1)s 2)s
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F8. mathematical-expression · PDF p.356 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
(p^{a 2}
```

- **Source transcription:** `(pa2`
- **Context:** · · · (pa1 (pak 1)s
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F9. mathematical-expression · PDF p.356 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
)_{2}^{s}
```

- **Source transcription:** `2)s`
- **Context:** (pak 1)s k)s a1⩾0
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F10. mathematical-expression · PDF p.356 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
)_{1}^{s}
```

- **Source transcription:** `1)s`
- **Context:** (pa2 (pak 2)s k)s
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F11. mathematical-expression · PDF p.356 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
)_{k}^{s}
```

- **Source transcription:** `k)s`
- **Context:** 1)s 2)s a1⩾0 a2⩾0
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F12. inequality · PDF p.356 · `high`

$$
a_{1}\ge 0
$$

- **Source transcription:** `a1⩾0`
- **Context:** 2)s k)s a2⩾0 ak⩾0
- **Transcription note:** clean mathematical typography

### F13. inequality · PDF p.356 · `high`

$$
a_{2}\ge 0
$$

- **Source transcription:** `a2⩾0`
- **Context:** k)s a1⩾0 ak⩾0 -1
- **Transcription note:** clean mathematical typography

### F14. inequality · PDF p.356 · `high`

$$
a_{k}\ge 0
$$

- **Source transcription:** `ak⩾0`
- **Context:** a1⩾0 a2⩾0 -1 k
- **Transcription note:** clean mathematical typography

### F15. equation-or-identity · PDF p.356 · `high`

$$
j=1
$$

- **Source transcription:** `j=1`
- **Context:**. pjs > 1)
- **Transcription note:** clean mathematical typography

### F16. inequality · PDF p.356 · `high`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
\int^{n + 1}\frac{N}{n}\frac{-}{=}\frac{1}{1}(1/n) \ge
```

- **Source transcription:** `n+1Nn=-11(1/n) ⩾`
- **Context:** > 1) 1(1/t) dt = log N n-s
- **Transcription note:** clean mathematical typography

### F17. inequality · PDF p.356 · `high`

$$
(1/n) \ge
$$

- **Source transcription:** `(1/n) ⩾`
- **Context:** why the left-hand side is infinite when s = 1, note that infinitely many primes. Their beautiful proof by contradiction goes as follows. Suppose that there are only ing, and therefore
- **Transcription note:** clean mathematical typography

### F18. equation-or-identity · PDF p.356 · `high`

$$
(_{1}1/t) dt = \log N
$$

- **Source transcription:** `1(1/t) dt = log N`
- **Context:** N-1 n=1(1/n) ⩾ n-s -1
- **Transcription note:** clean mathematical typography

### F19. mathematical-expression · PDF p.356 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
\infty as N \to \infty .)
```

- **Source transcription:** `∞as N →∞.)`
- **Context:** ing, and therefore finitely many primes, say k of them, which we will denote by p1, p2,..., pk. What are the prime factors of During the proof above, we gave a formula for
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F20. mathematical-expression · PDF p.356 · `high`

$$
n^{- s}
$$

- **Source transcription:** `n-s`
- **Context:** n=1(1/n) ⩾ 1(1/t) dt = log N -1 \sum
- **Transcription note:** clean mathematical typography

### F21. mathematical-expression · PDF p.356 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
p_{1}p_{2} \cdot \cdot \cdot p_{k} +
```

- **Source transcription:** `p1p2 · · · pk +`
- **Context:** p1p2 · · · pk + 1? Since this number is greater than 1 it
- **Transcription note:** expression appears truncated

### F22. mathematical-expression · PDF p.356 · `high`

$$
p_{1}p_{2} \cdot \cdot \cdot p_{k}
$$

- **Source transcription:** `p1p2 · · · pk`
- **Context:** pj for some j (since all primes are contained among it in the obvious way without that assumption: and p1p2 · · · pk+1, and hence their difference, 1, which is impossible.
- **Transcription note:** clean mathematical typography

### F23. inequality · PDF p.356 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
n_{n \ge 1}s =
```

- **Source transcription:** `n⩾1ns =`
- **Context:**. (1) n a positive integer
- **Transcription note:** expression appears truncated

### F24. inequality · PDF p.357 · `high`

$$
p\le y
$$

- **Source transcription:** `p⩽y`
- **Context:** (4) p integers left by the time we have sieved with all the primes up to y. Once y = √x the undeleted integers
- **Transcription note:** clean mathematical typography

### F25. equation-or-identity · PDF p.357 · `high`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
y = \sqrt{}x
```

- **Source transcription:** `y = √x`
- **Context:** primes up to y. Once y = √x the undeleted integers
- **Transcription note:** clean mathematical typography

### F26. mathematical-expression · PDF p.357 · `medium`

$$
s -1,
$$

- **Source transcription:** `s -1,`
- **Context:** ∞ dt ts = so it diverges as s →1+. We deduce that
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F27. equation-or-identity · PDF p.357 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
ts =
```

- **Source transcription:** `ts =`
- **Context:** dt s -1, so it diverges as s →1+. We deduce that
- **Transcription note:** expression appears truncated

### F28. equation-or-identity · PDF p.357 · `high`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
x when y = \sqrt{}x
```

- **Source transcription:** `x when y = √x`
- **Context:** has a prime factor no bigger than its square root. So, is (4) a good approximation for the number of primes up To answer this question, we need to be more precise (2)
- **Transcription note:** clean mathematical typography

### F29. mathematical-expression · PDF p.357 · `high`

$$
s \to 1^{+}
$$

- **Source transcription:** `s →1+`
- **Context:** so it diverges as s →1+. We deduce that
- **Transcription note:** clean mathematical typography

### F30. equation-or-identity · PDF p.357 · `high`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
= 0.
```

- **Source transcription:** `= 0.`
- **Context:** 1 -1 p p prime
- **Transcription note:** clean mathematical typography

### F31. equation-or-identity · PDF p.357 · `high`

$$
p= \infty.
$$

- **Source transcription:** `p= ∞.`
- **Context:** then find that \sum p prime So how numerous are the primes? One way to get an
- **Transcription note:** clean mathematical typography

### F32. inequality · PDF p.357 · `high`

$$
1_{n \ge 1}/n^{2}
$$

- **Source transcription:** `n⩾11/n2`
- **Context:** n⩾11/n2 converges, so the primes are, in this sense,
- **Transcription note:** clean mathematical typography

### F33. mathematical-expression · PDF p.357 · `high`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
y \approx \sqrt{}x
```

- **Source transcription:** `y ≈√x`
- **Context:** y ≈√x. Thus it is not clear whether (4) can be used
- **Transcription note:** clean mathematical typography

### F34. inequality · PDF p.357 · `high`

$$
1_{n \ge 1}/n^{s}
$$

- **Source transcription:** `n⩾11/ns`
- **Context:** more numerous than the squares. This argument works if we replace the power 2 by any s > 1, since then, as we have just observed, the sum 1/(s -1) and in particular converges. In fact, since
- **Transcription note:** clean mathematical typography

### F35. mathematical-expression · PDF p.357 · `medium`

$$
1/(s -1)
$$

- **Source transcription:** `1/(s -1)`
- **Context:** 1/(s -1) and in particular converges. In fact, since
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F36. inequality · PDF p.357 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
1_{n \ge 1}/n(
```

- **Source transcription:** `n⩾11/n(`
- **Context:** n⩾11/n(log n)2 converges, we see that the primes
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F37. inequality · PDF p.357 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
n)^{2} : n \ge 1}
```

- **Source transcription:** `n)2: n ⩾1}`
- **Context:** bers {n(log n)2: n ⩾1}, and hence there are infinitely
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F38. mathematical-expression · PDF p.357 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
x)^{2}.
```

- **Source transcription:** `x)2.`
- **Context:** than or equal to x is at least x/(log x)2.
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F39. inequality · PDF p.357 · `high`

$$
(_{p \le y}1 -1/p)
$$

- **Source transcription:** `p⩽y(1 -1/p)`
- **Context:** expression in (4). Now, by (2), we know that as y gets larger and larger the product fore, for any small positive number ε we can find a
- **Transcription note:** clean mathematical typography

### F40. inequality · PDF p.357 · `high`

$$
(_{p \le y}1 -1/p) < \varepsilon /
$$

- **Source transcription:** `p⩽y(1 -1/p) < ε/`
- **Context:** the product fore, for any small positive number ε we can find a y such that this product is at least 1/2, the product is at least 1/2k.
- **Transcription note:** clean mathematical typography

### F41. mathematical-expression · PDF p.357 · `high`

$$
/2^{k}.
$$

- **Source transcription:** `/2k.`
- **Context:** this product is at least 1/2, the product is at least 1/2k.
- **Transcription note:** clean mathematical typography

### F42. inequality · PDF p.357 · `high`

$$
x \ge 2^{2 k}
$$

- **Source transcription:** `x ⩾22k`
- **Context:** Hence, for any x ⩾22kour error term, 2k, is no bigger
- **Transcription note:** clean mathematical typography

### F43. mathematical-expression · PDF p.358 · `medium`

$$
t-\pi (x)
$$

- **Source transcription:** `t-π(x)`
- **Context:** x dt π(x) = #{primes ⩽x} 5 761 455
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F44. inequality · PDF p.358 · `high`

$$
\pi (x) = \#{\text{primes} \le x}
$$

- **Source transcription:** `π(x) = #{primes ⩽x}`
- **Context:** dt log t-π(x) 5 761 455 50 847 534
- **Transcription note:** clean mathematical typography

### F45. mathematical-expression · PDF p.358 · `high`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
\sqrt{}x.
```

- **Source transcription:** `√x.`
- **Context:** central one it appears that the difference is something this assumption is false. This is one of the main reasons that it is hard to estimate the number of primes In the 1930s, Harald Cramér, the great probabil-
- **Transcription note:** clean mathematical typography

### F46. equation-or-identity · PDF p.358 · `high`

$$
n_{n = 2}\approx
$$

- **Source transcription:** `n=2 n≈`
- **Context:** dt log t. ing about Xm itself. Cramér’s suggestion was that any Let us compare this prediction (rounded to the nearest
- **Transcription note:** clean mathematical typography

### F47. mathematical-expression · PDF p.359 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
x \log x)
```

- **Source transcription:** `x log x)`
- **Context:** dt log t+ O(1s among the first x terms in our sequence. The model tells us that the same should be true of the sequence
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F48. mathematical-expression · PDF p.359 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
t+ O(
```

- **Source transcription:** `t+ O(`
- **Context:** √ dt x log x) 1s among the first x terms in our sequence. The model
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F49. mathematical-expression · PDF p.359 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
x \log x),
```

- **Source transcription:** `x log x),`
- **Context:** dt log t+ O(#{primes up to x} = just as the table suggests.
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F50. equation-or-identity · PDF p.359 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
x} =
```

- **Source transcription:** `x} =`
- **Context:** log t+ O(x log x), just as the table suggests. The Gauss-Cramér model provides a beautiful way
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters


## Theorems, propositions, and theory statements

### T1. Theory statement · PDF p.356-359 · `medium`

Many people dislike this proof, since it does not actually exhibit infinitely many primes: it merely shows that there cannot be finitely many.

### T2. Theorem · PDF p.356-359 · `high`

As we have mentioned, the fundamental theorem of arithmetic implies that there is a one-to-one correspondence between the set of all integers and the set of products of the primes, which, if 2 · · · p a k those are the only primes, is the set {p a 1 1 p a 2 : k a 1, a 2,..., a k ⩾ 0}.

### T3. Theory statement · PDF p.356-359 · `medium`

But, as Euler observed, this implies that a sum involving the elements of the first set should equal the analogous sum involving the elements of the second set: ∑ n s n ⩾ 1 n a positive integer ∑ = 2 · · · p a k (p a 1 1 p a 2 k) s a 1,a 2,...,a k ⩾ 0 ∑ ∑ ∑ · · · = (p a 1 (p a 2 (p a k 1) s 2) s k) s a 1 ⩾ 0 a 2 ⩾ 0 a k ⩾ 0 - 1 k 1 -. = p j s j = 1 The last equality holds because each sum in the secondlast line is the sum of a geometric progression.

### T4. Formula / identity · PDF p.356-359 · `medium`

(To see why the left-hand side is infinite when s = 1, note that n + 1 (1 /n) ⩾ (1 /t) d t since the function 1 /t is decreasn N N - 1 ing, and therefore n = 1 (1 /n) ⩾ 1 (1 /t) d t = log N which tends to ∞ as N →∞.) n - s During the proof above, we gave a formula for under the false assumption that there are only finitely many primes.

### T5. Formula / identity · PDF p.356-359 · `medium`

(1) n s = p s p prime n ⩾ 1 n a positive integer Now, however, we need to be a little careful about whether the two sides of the formula converge.

### T6. Formula / identity · PDF p.356-359 · `medium`

It is safe to write down such a formula when both sides are absolutely convergent, and this is true when s > 1.

### T7. Formula / identity · PDF p.356-359 · `medium`

To answer this question, we need to be more precise (2) about what the formula in (4) is estimating.

### T8. Theory statement · PDF p.356-359 · `medium`

The so-called inclusion- (3) exclusion principle can be used to show that the approximation given in (4) is accurate to within 2 k, where k is the number of primes less than or equal to y.

### T9. Theory statement · PDF p.356-359 · `medium`

Analytic Number Theory Even though the error term in the inclusion-exclusion principle is too large for us to use that method to estimate (4) when y = √ x, we can still hope that (4) is a good approximation for the number of primes up to x : perhaps a different argument would give us a much smaller error term.

### T10. Formula / identity · PDF p.356-359 · `medium`

Table 1 shows the actual numbers of primes up to various powers of 10 together with the difference between these numbers and what Gauss’s formula gives.

### T11. Conjecture · PDF p.356-359 · `medium`

Cramér’s idea is to suppose that this sequence, which represents the primes, has the same properties as a “typical” sequence of 0s and 1s, and to use this principle to make precise conjectures about the primes.

### T12. Formula / identity · PDF p.356-359 · `medium`

However, it is possible to formulate a general principle that takes account of such examples.

### T13. Theorem · PDF p.356-359 · `high`

With the help of the central limit theorem [III.71 §5] one can prove that, with probability 1, there are x √ d t log t + O(x log x) 1s among the first x terms in our sequence.

### T14. Theorem · PDF p.356-359 · `high`

So far, our discussion of the primes has concentrated on upper and lower bounds that follow from their basic definition and a few elementary properties— notably the fundamental theorem of arithmetic.


## Mathematical concept inventory

- **all — 所有** · PDF p.356
- **absolutely convergent — absolutely convergent** · PDF p.357
- **its — its** · PDF p.357
- **inclusion- — inclusion** · PDF p.357
- **exclusion principle — exclusion 原理** · PDF p.357
- **can — 能够** · PDF p.357
- **does not — 会非** · PDF p.358

## Expanded source cross-references

### R1. Random Variables, Mean, and Variance (III.71 §4)

- **Chinese title:** Random Variables, Mean, and Variance
- **Graph node:** `section-concept-probability-distributions-4-random-variables-mean-and-variance-b470cd0`
- **Occurrences:** 1
- **Evidence PDF pages:** 358
> let X 3, X 4,... be an infinite sequence of random variables [III.71 §4] taking the values 0 or 1, and let the variable X n equal 1 with probability 1 / log n (so that

### R2. The Normal Distribution and the Central Limit Theorem (III.71 §5)

- **Chinese title:** The Normal Distribution and the Central Limit Theorem
- **Graph node:** `section-concept-probability-distributions-5-the-normal-distribution-and-the-central-limit-th-f28336a`
- **Occurrences:** 1
- **Evidence PDF pages:** 359
> [III.71 §5] one can prove that, with probability 1, there are


## Verification boundary

Definition sentences, theory statements, and concept markers come from the PDF text layer; formulae are transcribed from math-font and geometric information. Every item retains a PDF page and confidence flag. Complex matrices, fractions, radicals, scripts, and multiline expressions should still be checked against the source PDF.

<!-- MATH-CONTENT:END -->
