---
id: concept-exp-log
lang: en
name: Exponential and Logarithmic Functions
name_other: 指数函数与对数函数
name_cn: 指数函数与对数函数
name_en: Exponential and Logarithmic Functions
kind: concept
kind_label: Mathematical concept
branch: analysis
branch_name: Analysis
summary: Exponential and Logarithmic Functions is presented as a central concept associated with Analysis. The knowledge card
  records its mathematical role, motivating questions, representative structure, and links to neighboring topics.
summary_cn: 把加法与乘法互相转换，并描述连续增长、衰减和尺度。
summary_en: Exponential and Logarithmic Functions is presented as a central concept associated with Analysis. The knowledge
  card records its mathematical role, motivating questions, representative structure, and links to neighboring topics.
intuition: ''
objects:
- functional equation
- increasing
- estimates
- Taylor series
- compounded
- then
- the powers of a
- exponentiation
- number m
- 2 3 / 2 to √ be 8
key_ideas: []
questions:
- Does a limit exist?
- Can error be controlled?
- What does the spectrum of a function or operator reveal?
section: III.25
book_page: 199
book_page_end: 202
pdf_page: 222
pdf_page_end: 225
author: null
status: null
status_cn: null
status_en: null
level: 2
value: 3.2
color: '#fb7185'
keywords:
- 指数函数与对数函数
- Exponential and Logarithmic Functions
- III.25
- 分析
- Analysis
- functional equation
- increasing
- estimates
- Taylor series
- compounded
- then
- the powers of a
- exponentiation
- number m
- 2 3 / 2 to √ be 8
source_synopsis_en: Exponential and Logarithmic Functions is presented as a central concept associated with Analysis. The
  knowledge card records its mathematical role, motivating questions, representative structure, and links to neighboring topics.
outline:
- number: '1'
  title_en: Exponentiation
  title_cn: 幂运算
  pdf_page: 222
  book_page: 199
- number: '2'
  title_en: The Exponential Function
  title_cn: 指数函数
  pdf_page: 223
  book_page: 200
- number: '3'
  title_en: Extending the Definition to Complex Numbers
  title_cn: 将定义推广到复数
  pdf_page: 224
  book_page: 201
- number: '4'
  title_en: The Logarithm Function
  title_cn: 对数函数
  pdf_page: 225
  book_page: 202
parent: null
parent_article: null
content_status: deep-source-theory-card
translation_quality: curated
source_kind: null
source_sha256: 191ee37d3acfaa920450fdf735f0dd06722b61dbdead3e016260ef5a7e6486c7
source_character_count: null
content_path: en/analysis/concept-exp-log.md
relations:
- target: branch-analysis
  type: belongs_to
  label: belongs to
  note: Exponential and Logarithmic Functions belongs to Analysis.
  directed: true
  weight: 0.55
  hidden: true
  layer: curated
- target: concept-c-star-algebras
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Exponential and Logarithmic Functions to C*-Algebras (III.12); 1 occurrence(s) are
    aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 225
  count: 1
  evidence_en:
  - iting arguments. So, for example, if x is an element of a banach algebra [III.12] A , then exp (x) makes sense. (Here,
    the power series definition is the easiest, though
- target: section-article-i-3-some-fundamental-mathematical-definitions-5-2-continuity-64b0827
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Exponential and Logarithmic Functions to Continuity (I.3 §5.2); 1 occurrence(s)
    are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 223
  count: 1
  evidence_en:
  - f(s) is less than f(t) . Alternatively, one can assume that f is continuous [I.3 §5.2]. Let us see how the first property
    can in principle be
math_content_version: 0.5.0
source_catalog_id: concept-exp-log
definition_count: 9
theory_statement_count: 10
formula_count: 63
concept_marker_count: 10
expanded_reference_count: 2
formula_confidence:
  high: 40
  low: 17
  medium: 6
---

# Exponential and Logarithmic Functions

> 中文：**指数函数与对数函数**

## Overview

Exponential and Logarithmic Functions is presented as a central concept associated with Analysis. The knowledge card records its mathematical role, motivating questions, representative structure, and links to neighboring topics.

## Knowledge-map coordinates

- Type: **Mathematical concept**
- Branch: **Analysis**
- Source location: **III.25**
- Printed page: **199**
- PDF page: **222**

## Guiding questions

- Does a limit exist?
- Can error be controlled?
- What does the spectrum of a function or operator reveal?

## Source article outline

- **1 Exponentiation** (PDF p.222)
- **2 The Exponential Function** (PDF p.223)
- **3 Extending the Definition to Complex Numbers** (PDF p.224)
- **4 The Logarithm Function** (PDF p.225)

## Direct connections

- **belongs to** → **Analysis**: Exponential and Logarithmic Functions belongs to Analysis.
- **book cross-reference** → **C*-Algebras**: The source explicitly points from Exponential and Logarithmic Functions to C*-Algebras (1 aggregated occurrence).
- **book cross-reference** → **Continuity**: The source explicitly points from Exponential and Logarithmic Functions to Continuity (1 aggregated occurrence).

## Provenance and scope

This is an original structural synopsis based on the source hierarchy, page coordinates, and explicit cross-references. It is not a reproduction or paragraph-by-paragraph translation of the book.

<!-- MATH-CONTENT:START -->

# The Exponential and Logarithmic Functions: complete mathematical theory card

> 中文: **指数函数与对数函数**

## Source and coverage

- **Source location:** III.25
- **Branch:** analysis
- **Definition statements:** 9
- **Theory statements:** 10
- **Formulae:** 63
- **Concept markers:** 10
- **Explicit references:** 2

## Rigorous definitions and definitional statements

### D1. the powers of a

- **Chinese term:** a的powers
- **Evidence:** PDF p.222-225; confidence `high`

This product is called “ a to the m,” and numbers of the form a m are called the powers of a.

### D2. exponentiation

- **Chinese term:** 幂运算
- **Evidence:** PDF p.222-225; confidence `medium`

The process of raising a number to a power is known as exponentiation.

### D3. number m

- **Chinese term:** 数 M
- **Evidence:** PDF p.222-225; confidence `high`

(The number m is called the exponent.) A fundamental fact about exponentiation is the following identity: a m + n = a m · a n This says that exponentiation “turns addition into multiplication.” It is easy to see why this identity must be true if one looks at a small example and temporarily reverts to the old, cumbersome notation.

### D4. 2 3 / 2 to √ be 8

- **Chinese term:** 2 3 / 2 √ be 8
- **Evidence:** PDF p.222-225; confidence `medium`

It turns out to be convenient to take 2 3 / 2 to be positive, so we define 2 3 / 2 to √ be 8.

### D5. Definition 5

- **Chinese term:** Definition 5
- **Evidence:** PDF p.222-225; confidence `high`

It follows that as we choose fractions p/q and r/s that are closer and closer together, so the resulting numbers 2 p/q and 2 r/s converge to some √ 2. limit, and this limit we call 2 The Exponential Function One of the hallmarks of a truly important concept in mathematics is that it can be defined in many different but equivalent ways.

### D6. Definition 6

- **Chinese term:** Definition 6
- **Evidence:** PDF p.222-225; confidence `medium`

There is yet another way to define the exponential 2 should function, and this one comes much closer to telling us what it really means.

### D7. then

- **Chinese term:** then
- **Evidence:** PDF p.222-225; confidence `medium`

If x is any real number, then n) n also converges to a limit, and this we define (1 + x to be exp (x).

### D8. then

- **Chinese term:** then
- **Evidence:** PDF p.222-225; confidence `medium`

Here is a sketch of an argument that shows that if we define exp (x) in this way, then we obtain the main property that we need if our definition is to be a good one, namely exp (x) exp (y) = exp (x + y).

### D9. Definition 9

- **Chinese term:** Definition 9
- **Evidence:** PDF p.222-225; confidence `medium`

Because the vertical line through 1 is tangent to the circle, this means that the number is very close indeed to a number that lies on the circle and has argument π/n (since the argument of a number on the circle is the length of the circular arc from 1 to that number, and in this case the circular arc is almost straight).


## Formulae and mathematical expressions

Formulae are transcribed from the PDF math fonts, script positions, and layout into Markdown LaTeX. Each item retains its Unicode source transcription, page, and confidence; `low` and `medium` items should be checked against the source page. Formula candidates that are incomplete or contain mixed prose are retained as plain-text source fragments instead of being sent to the math renderer.

### F1. equation-or-identity · PDF p.222 · `high`

$$
a^{m + n} = a^{m} \cdot a^{n}
$$

- **Source transcription:** `am+n= am· an`
- **Context:** Functions Exponentiation 27= 2 × 2 × 2 × 2 × 2 × 2 × 2 = (2 × 2 × 2) × (2 × 2 × 2 × 2)
- **Transcription note:** clean mathematical typography

### F2. equation-or-identity · PDF p.222 · `high`

$$
2^{7} === 2 ( 22_{3} \times \times \times 2 2 2 \times \times _{4} 2. 2 \times ) \times 2 \times (2 2 \times \times 2 2 \times \times 2 2 \times 2)
$$

- **Source transcription:** `27=== 2 (223 × ×× 2 2 2 × ×4 2. 2 ×) × 2 × (2 2 × × 2 2 × × 2 2 × 2)`
- **Context:** Exponentiation am+n= am· an
- **Transcription note:** clean mathematical typography

### F3. inequality · PDF p.223 · `high`

$$
.4 <
$$

- **Source transcription:** `.4 <`
- **Context:** √ 2 < 1.5 the order property tells 2 should lie between 27/5 and 23/2, and in gen-
- **Transcription note:** clean mathematical typography

### F4. inequality · PDF p.223 · `high`

$$
2 < 1.
$$

- **Source transcription:** `2 < 1.`
- **Context:** 2 < 1.5 the order property tells
- **Transcription note:** clean mathematical typography

### F5. inequality · PDF p.223 · `high`

$$
2 < r/s
$$

- **Source transcription:** `2 < r/s`
- **Context:** √ 2 should lie between eral that if p/q < 2p/qand 2r/s. It can be shown that if two rational num-
- **Transcription note:** clean mathematical typography

### F6. inequality · PDF p.223 · `high`

$$
p/q <
$$

- **Source transcription:** `p/q <`
- **Context:** 2 should lie between 2 < r/s then 2 2p/qand 2r/s. It can be shown that if two rational numbers p/q and r/s are very close to each other, then 2p/q
- **Transcription note:** clean mathematical typography

### F7. definition · PDF p.223 · `high`

$$
Therefore, 22_{3 / 2}^{3 / 2} \cdot 2^{3 / 2} = 2^{3 / 2 + 3 / 2} = 2^{3} = 8.
$$

- **Source transcription:** `Therefore, 223/32/2· 23/2= 23/2+3/2= 23= 8.`
- **Context:** ble choice for what 23/2should be. If the fundamental property is to be preserved, then we must have 8. It turns out to be convenient to take 23/2to be positive, so we define 23/2to
- **Transcription note:** clean mathematical typography

### F8. equation-or-identity · PDF p.223 · `high`

$$
2 = 2^{1} = 2^{1 + 0} = 2^{1} \cdot 2^{0} = 2 \cdot 2^{0}.
$$

- **Source transcription:** `2 = 21= 21+0= 21· 20= 2 · 20.`
- **Context:** to be 1: if we wish to keep the fundamental property, then Dividing both sides by 2 gives the answer 20= 1. What we are doing with these kinds of arguments
- **Transcription note:** clean mathematical typography

### F9. equation-or-identity · PDF p.223 · `high`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
=^{0} 1.
```

- **Source transcription:** `0= 1.`
- **Context:** Dividing both sides by 2 gives the answer 20= 1.
- **Transcription note:** clean mathematical typography

### F10. equation-or-identity · PDF p.223 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
(x) =
```

- **Source transcription:** `(x) =`
- **Context:** not the best, is that exp(x) = ex, where e is a number
- **Transcription note:** expression appears truncated

### F11. equation-or-identity · PDF p.223 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
f(t + u) =
```

- **Source transcription:** `f(t + u) =`
- **Context:** we are given is the fundamental property f(t + u) =
- **Transcription note:** expression appears truncated

### F12. equation-or-identity · PDF p.223 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
f(1) =
```

- **Source transcription:** `f(1) =`
- **Context:** f (t)f (u) together with one value, f(1) = 2, to get us
- **Transcription note:** expression appears truncated

### F13. equation-or-identity · PDF p.223 · `high`

$$
f^{\\text{prime}}(x) = f(x)
$$

- **Source transcription:** `f′(x) = f(x)`
- **Context:** of the differential equation f′(x) = f(x) that satisfies
- **Transcription note:** clean mathematical typography

### F14. equation-or-identity · PDF p.223 · `high`

$$
f(0) = 1.
$$

- **Source transcription:** `f(0) = 1.`
- **Context:** the initial condition f(0) = 1.
- **Transcription note:** clean mathematical typography

### F15. mathematical-expression · PDF p.223 · `medium`

$$
f(0)
$$

- **Source transcription:** `f(0)`
- **Context:** tive. For instance, to show that f(0) should be 1, we
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F16. equation-or-identity · PDF p.223 · `high`

$$
f(0)f(1) = f(1)
$$

- **Source transcription:** `f(0)f(1) = f(1)`
- **Context:** note that f(0)f(1) = f(1), and we have already shown
- **Transcription note:** clean mathematical typography

### F17. mathematical-expression · PDF p.223 · `medium`

$$
f (3/2)
$$

- **Source transcription:** `f (3/2)`
- **Context:** √ 8. The rest of the proof is in a similar spirit to these arguments, and the conclusion is that f(p/q) must be the qth root of 2p. More gener-
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F18. limit · PDF p.223 · `high`

$$
+ x^{3}
$$

- **Source transcription:** `+ x3`
- **Context:** chosen in textbooks, is as the limit of a power series: exp(x) = 1 + x +x2 3!+ · · ·, known as the Taylor series of exp(x). It is not immedi-
- **Transcription note:** clean mathematical typography

### F19. definition · PDF p.223 · `high`

$$
(x) = 1 + x +x^{2}
$$

- **Source transcription:** `(x) = 1 + x +x2`
- **Context:** A third way to define exp(x), and one that is often chosen in textbooks, is as the limit of a power series: 2!+ x3 3!+ · · ·,
- **Transcription note:** clean mathematical typography

### F20. definition · PDF p.223 · `high`

$$
+ \cdot \cdot \cdot,
$$

- **Source transcription:** `+ · · ·,`
- **Context:** exp(x) = 1 + x +x2 2!+ x3 known as the Taylor series of exp(x). It is not immediately obvious that the right-hand side of this definition
- **Transcription note:** clean mathematical typography

### F21. equation-or-identity · PDF p.223 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
(x+y) =
```

- **Source transcription:** `(x+y) =`
- **Context:** yields the basic properties exp(x+y) = exp(x) exp(y),
- **Transcription note:** expression appears truncated

### F22. definition · PDF p.223 · `high`

$$
(0) = 1, \text{and} (d/dx) \exp(x) = \exp(x).
$$

- **Source transcription:** `(0) = 1, and (d/dx) exp(x) = exp(x).`
- **Context:** ex. However, with a bit of work one can verify that it yields the basic properties exp(x+y) = exp(x) exp(y), There is yet another way to define the exponential function, and this one comes much closer to telling us
- **Transcription note:** clean mathematical typography

### F23. mathematical-expression · PDF p.224 · `high`

$$
(1.1)^{10}
$$

- **Source transcription:** `(1.1)10`
- **Context:** with is $100 times (1.1)10, since each year it multiplies
- **Transcription note:** clean mathematical typography

### F24. definition · PDF p.224 · `high`

$$
1 + z +z^{2}
$$

- **Source transcription:** `1 + z +z2`
- **Context:** Extending the Definition to Complex Numbers 2!+ z3 3!+ · · ·.
- **Transcription note:** clean mathematical typography

### F25. mathematical-expression · PDF p.224 · `high`

$$
+ z^{3}
$$

- **Source transcription:** `+ z3`
- **Context:** Complex Numbers 1 + z +z2 3!+ · · ·. 1 -θ2
- **Transcription note:** clean mathematical typography

### F26. mathematical-expression · PDF p.224 · `high`

$$
+ \cdot \cdot \cdot.
$$

- **Source transcription:** `+ · · ·.`
- **Context:** 1 + z +z2 2!+ z3 1 -θ2 2!+ θ4
- **Transcription note:** clean mathematical typography

### F27. mathematical-expression · PDF p.224 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
)_{120}^{120}
```

- **Source transcription:** `120)120`
- **Context:** 120)120, which is approximately 2.707. If you
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F28. mathematical-expression · PDF p.224 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
(1 +
```

- **Source transcription:** `(1 +`
- **Context:** we obtain 120)120, which is approximately 2.707. If you compounded it daily, you could increase this to approximately 2.718, which is suspiciously close to e. In fact,
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F29. mathematical-expression · PDF p.224 · `high`

$$
+ \theta ^{5}
$$

- **Source transcription:** `+ θ5`
- **Context:** 2!+ θ4 θ -θ3 4!+ · · · + i,
- **Transcription note:** clean mathematical typography

### F30. mathematical-expression · PDF p.224 · `high`

$$
1 -\theta ^{2}
$$

- **Source transcription:** `1 -θ2`
- **Context:** 2!+ z3 3!+ · · ·. 2!+ θ4 θ -θ3
- **Transcription note:** clean mathematical typography

### F31. mathematical-expression · PDF p.224 · `high`

$$
+ \theta ^{4}
$$

- **Source transcription:** `+ θ4`
- **Context:** 3!+ · · ·. 1 -θ2 θ -θ3 3!+ θ5
- **Transcription note:** clean mathematical typography

### F32. mathematical-expression · PDF p.224 · `high`

$$
\theta -\theta ^{3}
$$

- **Source transcription:** `θ -θ3`
- **Context:** 1 -θ2 2!+ θ4 3!+ θ5 4!+ · · · + i
- **Transcription note:** clean mathematical typography

### F33. mathematical-expression · PDF p.224 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
+ \cdot \cdot \cdot +
```

- **Source transcription:** `+ · · · +`
- **Context:** θ -θ3 3!+ θ5, 5!-· · ·
- **Transcription note:** expression appears truncated

### F34. mathematical-expression · PDF p.224 · `medium`

$$
-\cdot \cdot \cdot
$$

- **Source transcription:** `-· · ·`
- **Context:** 4!+ · · · + i,
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F35. definition · PDF p.224 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
(1 +^{1}
```

- **Source transcription:** `(1 +1`
- **Context:** e can be defined as the limit, as n tends to infinity, of and sin(θ), tells us that exp(iθ) = cos(θ) + i sin(θ), n)n. the formula for the point with argument θ on the unit
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F36. mathematical-expression · PDF p.224 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
)_{n}^{n}.
```

- **Source transcription:** `n)n.`
- **Context:** and sin(θ), tells us that exp(iθ) = cos(θ) + i sin(θ), the number (1 +1 the formula for the point with argument θ on the unit It is not instantly obvious that this expression really
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F37. limit · PDF p.224 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
(\pi ) = -1 and \sin(\pi ) = 0).
```

- **Source transcription:** `(π) = -1 and sin(π) = 0).`
- **Context:** n)m as n tends to infinity is 1, while for any of (1 +1 fixed n, the limit as m tends to infinity is ∞. When it This formula is so striking that one feels that it ought
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F38. definition · PDF p.224 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
(1 +^{x}
```

- **Source transcription:** `(1 +x`
- **Context:** algebraic manipulations. And indeed there is a good n)n also converges to a limit, and this we define n tends to infinity. Let us concentrate just on the case Here is a sketch of an argument that shows that if
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F39. definition · PDF p.224 · `medium`

$$
(x).
$$

- **Source transcription:** `(x).`
- **Context:** algebraic manipulations. And indeed there is a good n)n also converges to a limit, and this we define n tends to infinity. Let us concentrate just on the case Here is a sketch of an argument that shows that if
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F40. definition · PDF p.224 · `high`

$$
(1 + z/n)^{n}
$$

- **Source transcription:** `(1 + z/n)n`
- **Context:** idea and define exp(z) to be the limit of (1 + z/n)nas
- **Transcription note:** clean mathematical typography

### F41. equation-or-identity · PDF p.224 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
(y) =
```

- **Source transcription:** `(y) =`
- **Context:** one, namely exp(x) exp(y) = exp(x + y). Let us take
- **Transcription note:** expression appears truncated

### F42. mathematical-expression · PDF p.224 · `high`

$$
(x + y)
$$

- **Source transcription:** `(x + y)`
- **Context:** one, namely exp(x) exp(y) = exp(x + y). Let us take
- **Transcription note:** clean mathematical typography

### F43. mathematical-expression · PDF p.224 · `high`

$$
1 +x
$$

- **Source transcription:** `1 +x`
- **Context:** n 1 +y, 1 + iπ/n? On the Argand diagram this number is very
- **Transcription note:** clean mathematical typography

### F44. mathematical-expression · PDF p.224 · `high`

$$
1 +y
$$

- **Source transcription:** `1 +y`
- **Context:** n 1 +x,
- **Transcription note:** clean mathematical typography

### F45. mathematical-expression · PDF p.224 · `high`

$$
n+ xy
$$

- **Source transcription:** `n+ xy`
- **Context:** the number is very close indeed to a number that lies on n+ y 1 +x.
- **Transcription note:** clean mathematical typography

### F46. mathematical-expression · PDF p.224 · `high`

$$
n+ y
$$

- **Source transcription:** `n+ y`
- **Context:** n the number is very close indeed to a number that lies on n+ xy 1 +x
- **Transcription note:** clean mathematical typography

### F47. mathematical-expression · PDF p.224 · `medium`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
y/n is smaller than 1 + x/n + xy/n + y/n_{2}, and + xy/n (1 +^{2} xy/nto 1 +_{2} x/n)_{n} +
```

- **Source transcription:** `y/n is smaller than 1 + x/n + xy/n + y/n2, and + xy/n (1 +2 xy/nto 1 +2 x/n)n +`
- **Context:** n2 of a number on the circle is the length of the circular arc is almost straight). Therefore, multiplication by 1 + be shown to converge to 1 (as here the increase in n
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F48. mathematical-expression · PDF p.224 · `high`

$$
1 +x + y
$$

- **Source transcription:** `1 +x + y`
- **Context:** argument can be used to justify the formula exp(iθ) = n cos(θ) + i sin(θ)..
- **Transcription note:** clean mathematical typography

### F49. mathematical-expression · PDF p.224 · `high`

$$
(\theta ) + i \sin(\theta ).
$$

- **Source transcription:** `(θ) + i sin(θ).`
- **Context:** n 1 +x + y.
- **Transcription note:** clean mathematical typography

### F50. equation-or-identity · PDF p.225 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
(z + w) =
```

- **Source transcription:** `(z + w) =`
- **Context:** We know already that exp(z + w) = exp(z) exp(w), so
- **Transcription note:** expression appears truncated

### F51. definition · PDF p.225 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
\exp(b) (s) + \log(t). Write s = \exp(a) and t =
```

- **Source transcription:** `exp(b)(s) + log(t). Write s = exp(a) and t =`
- **Context:** Mathematical Concepts Let us use the first definition of log to see why log(st) The result follows. In general, the properties of log closely follow those
- **Transcription note:** expression appears truncated

### F52. mathematical-expression · PDF p.225 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
(w) -1)/w
```

- **Source transcription:** `(w) -1)/w`
- **Context:** zero of exp(z)(exp(w) -1)/w. It is therefore enough
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F53. definition · PDF p.225 · `high`

$$
\log(st)(s) = === a \log \log a, \log +(( b.\exp\exp(t)(a)(a = + b \exp b)), \text{and}(b))
$$

- **Source transcription:** `log(st)(s) = === a log log a, log +((b.expexp(t)(a)(a = + b exp b)), and(b))`
- **Context:** Mathematical Concepts Let us use the first definition of log to see why log(st) The result follows. In general, the properties of log closely follow those
- **Transcription note:** clean mathematical typography

### F54. mathematical-expression · PDF p.225 · `high`

$$
(1 + w/n)^{n}
$$

- **Source transcription:** `(1 + w/n)n`
- **Context:** a large n and consider (1 + w/n)n. It is not hard to
- **Transcription note:** clean mathematical typography

### F55. definition · PDF p.225 · `high`

$$
1 + w when w
$$

- **Source transcription:** `1 + w when w`
- **Context:** small, then the interest on the interest is negligible. This, in essence, is why (1 + w/n)nis approximately One can extend the definition of the exponential function yet further. The main ingredients one needs
- **Transcription note:** clean mathematical typography

### F56. definition · PDF p.225 · `high`

$$
(1) = 2\pi
$$

- **Source transcription:** `(1) = 2π`
- **Context:** what is log(1)? Normally we would like to say 0, but we could, perversely, say that 1 = e2πiand claim that Because of this difficulty, there is no single best way to define the logarithmic function on the entire com-
- **Transcription note:** clean mathematical typography

### F57. inequality · PDF p.225 · `high`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
\le \theta < 2\pi ,
```

- **Source transcription:** `⩽θ < 2π,`
- **Context:** vention is to write z = reiθwith r > 0 and 0 ⩽θ < 2π,
- **Transcription note:** clean mathematical typography

### F58. equation-or-identity · PDF p.225 · `high`

$$
t = \exp(u).
$$

- **Source transcription:** `t = exp(u).`
- **Context:** exp. That is, if t is a positive real number, then the statement u = log(t) is equivalent to the (ii) Let t be a positive real number. Then t
- **Transcription note:** clean mathematical typography

### F59. equation-or-identity · PDF p.225 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
(t) =
```

- **Source transcription:** `(t) =`
- **Context:** dx x. 2x2 + 1 3x3 -· · ·.
- **Transcription note:** expression appears truncated

### F60. definition · PDF p.225 · `high`

$$
x_{2}^{2} +\frac{1}{3}x^{3} -\cdot \cdot \cdot.
$$

- **Source transcription:** `2x2 + 13x3 -· · ·.`
- **Context:** x. log(t) = (iii) If |x| < 1 then log(1 + x) = x -1 This defines log(t) for 0 < t < 2. If t ⩾2 then
- **Transcription note:** clean mathematical typography

### F61. definition · PDF p.225 · `high`

$$
|x| < 1 \text{then} \log(1 + x) = x -^{1}
$$

- **Source transcription:** `|x| < 1 then log(1 + x) = x -1`
- **Context:** 2x2 + 1 3x3 -· · ·. This defines log(t) for 0 < t < 2. If t ⩾2 then log(t) can be defined as -log(1/t).
- **Transcription note:** clean mathematical typography

### F62. definition · PDF p.225 · `medium`

$$
(1/t).
$$

- **Source transcription:** `(1/t).`
- **Context:** log(t) can be defined as -log(1/t).
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F63. equation-or-identity · PDF p.225 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
(st) =
```

- **Source transcription:** `(st) =`
- **Context:** functional equation for exp, namely log(st) = log(s) +
- **Transcription note:** expression appears truncated


## Theorems, propositions, and theory statements

### T1. Formula / identity · PDF p.222-225 · `medium`

(The number m is called the exponent.) A fundamental fact about exponentiation is the following identity: a m + n = a m · a n This says that exponentiation “turns addition into multiplication.” It is easy to see why this identity must be true if one looks at a small example and temporarily reverts to the old, cumbersome notation.

### T2. Theory statement · PDF p.222-225 · `medium`

A similar argument shows that 2 0 should be defined to be 1: if we wish to keep the fundamental property, then 2 = 2 1 = 2 1 + 0 = 2 1 · 2 0 = 2 · 2 0.

### T3. Theory statement · PDF p.222-225 · `medium`

Let us see how the first property can in principle be √ 2.

### T4. Theory statement · PDF p.222-225 · `medium`

It can be shown that if two rational numbers p/q and r/s are very close to each other, then 2 p/q and 2 r/s are also close.

### T5. Theory statement · PDF p.222-225 · `medium`

Here is a sketch of an argument that shows that if we define exp (x) in this way, then we obtain the main property that we need if our definition is to be a good one, namely exp (x) exp (y) = exp (x + y).

### T6. Formula / identity · PDF p.222-225 · `medium`

Setting z = i θ, for a real number θ, and splitting the resulting expression into its real and imaginary parts, we obtain 1 - θ 2 2! + θ 4 θ - θ 3 3! + θ 5 4! + · · · + i, 5! -· · · which, using the power-series expansions for cos (θ) and sin (θ), tells us that exp (i θ) = cos (θ) + i sin (θ), the formula for the point with argument θ on the unit circle in the complex plane.

### T7. Formula / identity · PDF p.222-225 · `medium`

In particular, if we take θ = π, we obtain the famous formula e i π = - 1 (since cos (π) = - 1 and sin (π) = 0).

### T8. Formula / identity · PDF p.222-225 · `medium`

This formula is so striking that one feels that it ought to hold for a good reason, rather than being a mere fact that one notices after carrying out some formal algebraic manipulations.

### T9. Formula / identity · PDF p.222-225 · `medium`

The same argument can be used to justify the formula exp (i θ) = cos (θ) + i sin (θ).

### T10. Theorem · PDF p.222-225 · `high`

Remarkably, this difficulty, far from being a blow to mathematics, is an entirely positive phenomenon that lies behind several remarkable theorems in complex analysis, such as Cauchy’s residue theorem, which allows one to evaluate very general path integrals.


## Mathematical concept inventory

- **functional equation — functional 方程** · PDF p.223
- **increasing — increasing** · PDF p.223
- **estimates — 估计** · PDF p.223
- **Taylor series — Taylor series** · PDF p.223
- **compounded — compounded** · PDF p.224
- **then — then** · PDF p.225
- **the powers of a — a的powers** · PDF p.222
- **exponentiation — 幂运算** · PDF p.222
- **number m — 数 M** · PDF p.222
- **2 3 / 2 to √ be 8 — 2 3 / 2 √ be 8** · PDF p.222

## Expanded source cross-references

### R1. Continuity (I.3 §5.2)

- **Chinese title:** 连续性
- **Graph node:** `section-article-i-3-some-fundamental-mathematical-definitions-5-2-continuity-64b0827`
- **Occurrences:** 1
- **Evidence PDF pages:** 223
> f(s) is less than f(t). Alternatively, one can assume that f is continuous [I.3 §5.2]. Let us see how the first property can in principle be

### R2. C*-Algebras (III.12)

- **Chinese title:** C* 代数
- **Graph node:** `concept-c-star-algebras`
- **Occurrences:** 1
- **Evidence PDF pages:** 225
> iting arguments. So, for example, if x is an element of a banach algebra [III.12] A, then exp (x) makes sense. (Here, the power series definition is the easiest, though


## Verification boundary

Definition sentences, theory statements, and concept markers come from the PDF text layer; formulae are transcribed from math-font and geometric information. Every item retains a PDF page and confidence flag. Complex matrices, fractions, radicals, scripts, and multiline expressions should still be checked against the source PDF.

<!-- MATH-CONTENT:END -->
