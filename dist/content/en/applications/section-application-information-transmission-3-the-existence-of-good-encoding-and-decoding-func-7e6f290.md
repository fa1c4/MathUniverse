---
id: section-application-information-transmission-3-the-existence-of-good-encoding-and-decoding-func-7e6f290
lang: en
name: The Existence of Good Encoding and Decoding Functions
name_other: 良好编解码函数的存在性
name_cn: 良好编解码函数的存在性
name_en: The Existence of Good Encoding and Decoding Functions
kind: section
kind_label: Source section
branch: applications
branch_name: Applications & Interdisciplinary Mathematics
summary: Within “Reliable Transmission of Information,” this section develops the topic's definitions, questions, examples,
  and conceptual relationships for “The Existence of Good Encoding and Decoding Functions.” It is indexed as part of Applications
  & Interdisciplinary Mathematics and connected to the source hierarchy and every explicit cross-reference detected in the
  book.
summary_cn: 本节围绕“良好编解码函数的存在性”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“可靠信息传输”以及跨学科应用知识体系中的位置。
summary_en: Within “Reliable Transmission of Information,” this section develops the topic's definitions, questions, examples,
  and conceptual relationships for “The Existence of Good Encoding and Decoding Functions.” It is indexed as part of Applications
  & Interdisciplinary Mathematics and connected to the source hierarchy and every explicit cross-reference detected in the
  book.
intuition: ''
objects:
- Hamming distance
- decoding
- codewords
- Shannon capacity
- Hamming ball of radius
- about
- entropy function
- Reed-Solomon codes
- does
key_ideas: []
questions:
- How should a real system be modeled?
- What assumptions and errors does the model contain?
- How can mathematical structure produce actionable conclusions?
section: VII.6 §3
book_page: 881
book_page_end: 883
pdf_page: 904
pdf_page_end: 906
author: Madhu Sudan
status: null
status_cn: null
status_en: null
level: 3
value: 2.45
color: '#84cc16'
keywords:
- 良好编解码函数的存在性
- The Existence of Good Encoding and Decoding Functions
- VII.6 §3
- 可靠信息传输
- Reliable Transmission of Information
- Hamming distance
- decoding
- codewords
- Shannon capacity
- Hamming ball of radius
- about
- entropy function
- Reed-Solomon codes
- does
source_synopsis_en: ''
outline: []
parent: application-information-transmission
parent_article: application-information-transmission
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: cb7f3b6fa2e2f177a787be5305198f84bd21b03f57c45155b455a83aa3f9846b
source_character_count: 11010
content_path: en/applications/section-application-information-transmission-3-the-existence-of-good-encoding-and-decoding-func-7e6f290.md
relations:
- target: application-information-transmission
  type: belongs_to
  label: belongs to
  note: The Existence of Good Encoding and Decoding Functions is a source-section node nested under Reliable Transmission
    of Information.
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: concept-gamma-function
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from The Existence of Good Encoding and Decoding Functions to The Gamma Function (III.31);
    1 occurrence(s) are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 905
  count: 1
  evidence_en:
  - r If we now use stirling’s formula [III.31] or the looser approximation n ! = (n/ e ) n , then we find that this is
- target: section-field-extremal-combinatorics-3-probabilistic-combinatorics-234d8d1
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from The Existence of Good Encoding and Decoding Functions to Probabilistic Combinatorics
    (IV.19 §3); 1 occurrence(s) are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 904
  count: 1
  evidence_en:
  - 'Shannon’s solution to this is an extremely simple application of the probabilistic method [IV.19 §3]: he picks the encoding
    function at random. That is, for'
- target: section-concept-probability-distributions-4-random-variables-mean-and-variance-b470cd0
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from The Existence of Good Encoding and Decoding Functions to Random Variables, Mean,
    and Variance (III.71 §4); 1 occurrence(s) are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 905
  count: 1
  evidence_en:
  - The first idea is a precise form of the law of large numbers [III.71 §4]. If the error probability is p , then the expected
    number of errors introduced into a code-
math_content_version: 0.5.0
source_catalog_id: section-application-information-transmission-3-the-existence-of-good-encoding-and-decoding-func-7e6f290
definition_count: 5
theory_statement_count: 6
formula_count: 47
concept_marker_count: 10
expanded_reference_count: 3
formula_confidence:
  high: 32
  medium: 8
  low: 7
---

# The Existence of Good Encoding and Decoding Functions

> 中文：**良好编解码函数的存在性**

## Overview

Within “Reliable Transmission of Information,” this section develops the topic's definitions, questions, examples, and conceptual relationships for “The Existence of Good Encoding and Decoding Functions.” It is indexed as part of Applications & Interdisciplinary Mathematics and connected to the source hierarchy and every explicit cross-reference detected in the book.

## Knowledge-map coordinates

- Type: **Source section**
- Branch: **Applications & Interdisciplinary Mathematics**
- Source location: **VII.6 §3**
- Printed page: **881**
- PDF page: **904**
- Author: **Madhu Sudan**
- Parent article: **Reliable Transmission of Information** / 可靠信息传输

## Guiding questions

- How should a real system be modeled?
- What assumptions and errors does the model contain?
- How can mathematical structure produce actionable conclusions?

## Direct connections

- **belongs to** → **Reliable Transmission of Information**: The Existence of Good Encoding and Decoding Functions is a source-section node nested under Reliable Transmission of Information.
- **book cross-reference** → **Gamma Function**: The source explicitly points from The Existence of Good Encoding and Decoding Functions to Gamma Function (1 aggregated occurrence).
- **book cross-reference** → **Probabilistic Combinatorics**: The source explicitly points from The Existence of Good Encoding and Decoding Functions to Probabilistic Combinatorics (1 aggregated occurrence).
- **book cross-reference** → **Random Variables, Mean, and Variance**: The source explicitly points from The Existence of Good Encoding and Decoding Functions to Random Variables, Mean, and Variance (1 aggregated occurrence).

## Provenance and scope

This is an original structural synopsis based on the source hierarchy, page coordinates, and explicit cross-references. It is not a reproduction or paragraph-by-paragraph translation of the book.

<!-- MATH-CONTENT:START -->

# The Existence of Good Encoding and Decoding Functions: complete mathematical theory card

> 中文: **The Existence of Good Encoding and Decoding Functions**

## Source and coverage

- **Source location:** VII.6 §3
- **Branch:** applications
- **Definition statements:** 5
- **Theory statements:** 6
- **Formulae:** 47
- **Concept markers:** 10
- **Explicit references:** 3

## Rigorous definitions and definitional statements

### D1. codewords

- **Chinese term:** codewords
- **Evidence:** PDF p.904-906; confidence `medium`

The possible encoded messages are called codewords : that is, a codeword is a string of length n that arises as E(m) for some message m ∈ Σ k.

### D2. Hamming distance

- **Chinese term:** Hamming distance
- **Evidence:** PDF p.904-906; confidence `high`

Given an alphabet Σ and two strings x = (x 1, x 2,..., x n) and y = (y 1, y 2,..., y n) belonging to Σ n, the Hamming distance between x and y is defined to be the number of coordinates i for which x i ̸= y i.

### D3. Shannon capacity

- **Chinese term:** Shannon capacity
- **Evidence:** PDF p.904-906; confidence `medium`

Because of this result, the constant C is known as the Shannon capacity of the channel.

### D4. entropy function

- **Chinese term:** entropy 函数
- **Evidence:** PDF p.904-906; confidence `high`

(Note that H(α) is positive, because α and 1 - α are less than 1 and therefore have negative logarithms.) The function H is called the entropy function.

### D5. Definition 5

- **Chinese term:** Definition 5
- **Evidence:** PDF p.904-906; confidence `medium`

For a wide variety of channels, and for a wide variety of models of (probabilistic) error, his theory pins down the capacity of the channel and shows that reliable communication is possible if and only if the rate of the channel is less than its capacity.


## Formulae and mathematical expressions

Formulae are transcribed from the PDF math fonts, script positions, and layout into Markdown LaTeX. Each item retains its Unicode source transcription, page, and confidence; `low` and `medium` items should be checked against the source page. Formula candidates that are incomplete or contain mixed prose are retained as plain-text source fragments instead of being sent to the math renderer.

### F1. equation-or-identity · PDF p.904 · `high`

$$
x = (x_{1}, x_{2},..., x_{n}) \text{and} y = (y_{1}, y_{2},..., y_{n})
$$

- **Source transcription:** `x = (x1, x2,..., xn) and y = (y1, y2,..., yn)`
- **Context:** natural in this context. Given an alphabet Σ and two and Decoding Functions belonging to Σn, the Hamming distance between x and In this section we will describe results that demonstrate
- **Transcription note:** clean mathematical typography

### F2. definition · PDF p.904 · `high`

$$
x_{i} \ne y_{i}
$$

- **Source transcription:** `xi ̸= yi`
- **Context:** y is defined to be the number of coordinates i for the existence of encoding and decoding functions that describe these results, first proved by Shannon, it will the third and sixth places and are identical otherwise,
- **Transcription note:** clean mathematical typography

### F3. definition · PDF p.904 · `medium`

$$
let n = 6. The strings abccad \text{and} \Sigma = { abdcaba, b, c, d} \text{and}
$$

- **Source transcription:** `let n = 6. The strings abccad and Σ = {abdcaba, b, c, d} and`
- **Context:** y is defined to be the number of coordinates i for the existence of encoding and decoding functions that describe these results, first proved by Shannon, it will the third and sixth places and are identical otherwise,
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F4. probability · PDF p.904 · `high`

$$
m \in \Sigma ^{k}.
$$

- **Source transcription:** `m ∈Σk.`
- **Context:** sage m′. It is a good exercise in basic probability to that is, a codeword is a string of length n that arises as see that such a choice almost always leads to a code 2, this prob-
- **Transcription note:** clean mathematical typography

### F5. probability · PDF p.904 · `medium`

$$
E(m)
$$

- **Source transcription:** `E(m)`
- **Context:** sage m′. It is a good exercise in basic probability to that is, a codeword is a string of length n that arises as see that such a choice almost always leads to a code 2, this prob-
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F6. probability · PDF p.905 · `high`

$$
(p + ϵ)n
$$

- **Source transcription:** `(p + ϵ)n`
- **Context:** probability that the number of errors exceeds (p + ϵ)n
- **Transcription note:** clean mathematical typography

### F7. probability · PDF p.905 · `high`

$$
.^{- cϵ 2 n}
$$

- **Source transcription:** `-cϵ2n.`
- **Context:** Claim. There exists a constant c > 0 such that the probability that the number of errors exceeds (p + ϵ)n The same can be said of the probability that the number of errors is less than (p -ϵ)n, but we shall not use
- **Transcription note:** clean mathematical typography

### F8. mathematical-expression · PDF p.905 · `medium`

$$
(p -ϵ)n
$$

- **Source transcription:** `(p -ϵ)n`
- **Context:** ber of errors is less than (p -ϵ)n, but we shall not use
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F9. mathematical-expression · PDF p.905 · `high`

$$
-cϵ^{2}n
$$

- **Source transcription:** `-cϵ2n`
- **Context:** When n is large, 2-cϵ2nis extremely small, so the
- **Transcription note:** clean mathematical typography

### F10. mathematical-expression · PDF p.905 · `high`

$$
(p + ϵ)n.
$$

- **Source transcription:** `(p + ϵ)n.`
- **Context:** number of errors is almost certainly at most (p + ϵ)n.
- **Transcription note:** clean mathematical typography

### F11. mathematical-expression · PDF p.905 · `medium`

$$
\Sigma -SC(p)
$$

- **Source transcription:** `Σ-SC(p)`
- **Context:** have resulted in this sequence. For the model Σ-SC(p)
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F12. inequality · PDF p.905 · `high`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
p < 1 -1/|\Sigma |
```

- **Source transcription:** `p < 1 -1/|Σ|`
- **Context:** with p < 1 -1/|Σ|, it is easily verified that this will be
- **Transcription note:** clean mathematical typography

### F13. mathematical-expression · PDF p.905 · `high`

$$
E(m^{\\text{prime}})
$$

- **Source transcription:** `E(m′)`
- **Context:** ming distance from y will almost certainly choose E(m), provided that there is no message m′such that The second idea, which allows us to say that this will almost certainly be the case, is that “Hamming balls are
- **Transcription note:** clean mathematical typography

### F14. mathematical-expression · PDF p.905 · `high`

$$
y than (p + ϵ)n.
$$

- **Source transcription:** `y than (p + ϵ)n.`
- **Context:** ming distance from y will almost certainly choose E(m), provided that there is no message m′such that The second idea, which allows us to say that this will almost certainly be the case, is that “Hamming balls are
- **Transcription note:** clean mathematical typography

### F15. mathematical-expression · PDF p.905 · `high`

$$
E(m^{\\text{prime}}),
$$

- **Source transcription:** `E(m′),`
- **Context:** imum distance is attained by both E(m) and E(m′),
- **Transcription note:** clean mathematical typography

### F16. mathematical-expression · PDF p.905 · `high`

$$
{0, 1}^{n}
$$

- **Source transcription:** `{0, 1}n`
- **Context:** small.” Let z be a sequence in {0, 1}n. Then the Ham-
- **Transcription note:** clean mathematical typography

### F17. mathematical-expression · PDF p.905 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
+ \cdot \cdot \cdot +
```

- **Source transcription:** `+ · · · +`
- **Context:** + r If r = αn and α <1
- **Transcription note:** expression appears truncated

### F18. inequality · PDF p.905 · `high`

$$
r = \alpha n \text{and} \alpha <^{1}
$$

- **Source transcription:** `r = αn and α <1`
- **Context:** + · · · + r 2, then this number is at most a
- **Transcription note:** clean mathematical typography

### F19. equation-or-identity · PDF p.905 · `high`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
=1 -\alpha
```

- **Source transcription:** `=1 -α`
- **Context:**, because each term is at least r n -r
- **Transcription note:** clean mathematical typography

### F20. mathematical-expression · PDF p.905 · `medium`

$$
n -r
$$

- **Source transcription:** `n -r`
- **Context:** r =1 -α α
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F21. mathematical-expression · PDF p.905 · `medium`

$$
{0, 1}
$$

- **Source transcription:** `{0, 1}`
- **Context:** case of the binary alphabet {0, 1}. In this case we are
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F22. mathematical-expression · PDF p.905 · `medium`

$$
r!(n -r)!.
$$

- **Source transcription:** `r!(n -r)!.`
- **Context:** n n! = r
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F23. mathematical-expression · PDF p.905 · `high`

$$
{0, 1}^{n},
$$

- **Source transcription:** `{0, 1}n,`
- **Context:** choosing a random function E from {0, 1}kto {0, 1}n,
- **Transcription note:** clean mathematical typography

### F24. mathematical-expression · PDF p.905 · `high`

$$
{0, 1}^{k}
$$

- **Source transcription:** `{0, 1}k`
- **Context:** choosing a random function E from {0, 1}kto {0, 1}n,
- **Transcription note:** clean mathematical typography

### F25. equation-or-identity · PDF p.905 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
= (n/
```

- **Source transcription:** `= (n/`
- **Context:** approximation n! = (n/e)n, then we find that this is
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F26. equation-or-identity · PDF p.905 · `high`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
(H(\alpha )1/\alpha (1 = - -\alpha ))\alpha \log^{n}, which is 2_{2} \alpha -(1 -^{H(\alpha )n}\alpha ) \log, where_{2}(1 -\alpha ).
```

- **Source transcription:** `(H(α)1/α(1 = - -α))α logn, which is 22 α -(1 -H(α)nα) log, where2(1 -α).`
- **Context:** If we now use stirling’s formula [III.31] or the looser approximation n! = (n/e)n, then we find that this is (Note that H(α) is positive, because α and 1-α are less than 1 and therefore have negative logarithms.) The
- **Transcription note:** clean mathematical typography

### F27. mathematical-expression · PDF p.905 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
[0,^{1}
```

- **Source transcription:** `[0,1`
- **Context:** uous and strictly increasing on the interval [0,1
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F28. inequality · PDF p.905 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
)_{2} = 1. So, if \alpha < 1
```

- **Source transcription:** `2) = 1. So, if α < 1`
- **Context:** 2] with H(0) = 0 and H(1 2, then H(α) < 1, and therefore 2H(α)nis exponentially smaller than 2n:
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F29. equation-or-identity · PDF p.905 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
H(0) = 0 and H(^{1}
```

- **Source transcription:** `H(0) = 0 and H(1`
- **Context:** uous and strictly increasing on the interval [0,1 2] with 2) = 1. So, if α < 1 2, then H(α) < 1,
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F30. inequality · PDF p.905 · `high`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
, then_{2} H(\alpha ) < 1,
```

- **Source transcription:** `2, then H(α) < 1,`
- **Context:** H(0) = 0 and H(1 2) = 1. So, if α < 1 and therefore 2H(α)nis exponentially smaller than 2n: this is what is meant by saying that the Hamming ball
- **Transcription note:** clean mathematical typography

### F31. inequality · PDF p.906 · `high`

$$
p + ϵ <
$$

- **Source transcription:** `p + ϵ <`
- **Context:** Reliable Transmission of Information 2. Then the probability that a single randomly chosen sequence E(m′) lies Let us now turn to the task of designing encoding
- **Transcription note:** clean mathematical typography

### F32. mathematical-expression · PDF p.906 · `high`

$$
2^{H(p + 2 ϵ)n - n}
$$

- **Source transcription:** `H(p+2ϵ)n2-n`
- **Context:** at most 2H(p+2ϵ)n2-n. (The 2ϵ is to compensate for
- **Transcription note:** clean mathematical typography

### F33. mathematical-expression · PDF p.906 · `high`

$$
2^{k H(p + 2 ϵ)n} 2^{- n}
$$

- **Source transcription:** `k2H(p+2ϵ)n2-n`
- **Context:** lies in the ball is at most 2k2H(p+2ϵ)n2-n. Therefore, if
- **Transcription note:** clean mathematical typography

### F34. inequality · PDF p.906 · `high`

$$
k \le n(1 -H(p + 2ϵ) -ϵ)
$$

- **Source transcription:** `k ⩽n(1 -H(p + 2ϵ) -ϵ)`
- **Context:** lies in the ball is at most 2k2H(p+2ϵ)n2-n. Therefore, if of expanding graphs [III.24], but we will not describe that here. 2-ϵn, which is exponentially small.
- **Transcription note:** clean mathematical typography

### F35. mathematical-expression · PDF p.906 · `high`

$$
2^{- ϵn}
$$

- **Source transcription:** `2-ϵn`
- **Context:** 2-ϵn, which is exponentially small.
- **Transcription note:** clean mathematical typography

### F36. mathematical-expression · PDF p.906 · `high`

$$
E : \Sigma ^{k} \to \Sigma ^{n}
$$

- **Source transcription:** `E : Σk→Σn`
- **Context:** ing function E : Σk→Σn, where Σ is a finite field
- **Transcription note:** clean mathematical typography

### F37. inequality · PDF p.906 · `high`

$$
p <^{1}
$$

- **Source transcription:** `p <1`
- **Context:** ptfor a prime p and a positive integer t.) These codes of the binary symmetric channel is always positive if were introduced by Reed and Solomon (1960) and have 2.
- **Transcription note:** clean mathematical typography

### F38. equation-or-identity · PDF p.906 · `high`

$$
m = (m_{0}, m_{1},..., m_{k - 1} ) \in \Sigma ^{k}
$$

- **Source transcription:** `m = (m0, m1,..., mk-1) ∈Σk`
- **Context:** of n distinct field elements α1,..., αn wide variety of channels, and for a wide variety of models of (probabilistic) error, his theory pins down the ciate with the message the polynomial M(x) = m0 +
- **Transcription note:** clean mathematical typography

### F39. equation-or-identity · PDF p.906 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
M(x) = m_{0} +
```

- **Source transcription:** `M(x) = m0 +`
- **Context:** ciate with the message the polynomial M(x) = m0 +
- **Transcription note:** expression appears truncated

### F40. mathematical-expression · PDF p.906 · `high`

$$
m_{1}x + \cdot \cdot \cdot + m_{k - 1} x^{k - 1}
$$

- **Source transcription:** `m1x + · · · + mk-1xk-1`
- **Context:** ciate with the message the polynomial M(x) = m0 + capacity of the channel and shows that reliable comchannel is less than its capacity. Shannon’s proof is other words, to encode a sequence m, you treat the
- **Transcription note:** clean mathematical typography

### F41. equation-or-identity · PDF p.906 · `high`

$$
E(m) = M(\alpha _{1}), M(\alpha _{2}),..., M(\alpha _{n})
$$

- **Source transcription:** `E(m) = M(α1), M(α2),..., M(αn)`
- **Context:** ciate with the message the polynomial M(x) = m0 + capacity of the channel and shows that reliable comchannel is less than its capacity. Shannon’s proof is other words, to encode a sequence m, you treat the
- **Transcription note:** clean mathematical typography

### F42. mathematical-expression · PDF p.906 · `high`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
E : {0, 1}^{k} \to
```

- **Source transcription:** `E : {0, 1}k→`
- **Context:** can consider every encoding function E : {0, 1}k→
- **Transcription note:** clean mathematical typography

### F43. mathematical-expression · PDF p.906 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
\alpha ^{3} -\alpha ^{2} + 5\alpha +
```

- **Source transcription:** `α3-α2+ 5α +`
- **Context:** out 3α3-α2+ 5α + 4, you start with 3, multiply by
- **Transcription note:** expression appears truncated

### F44. mathematical-expression · PDF p.906 · `high`

$$
M_{1}(x)
$$

- **Source transcription:** `M1(x)`
- **Context:** tance of at least n -(k -1). To see this, let M1(x) and
- **Transcription note:** clean mathematical typography

### F45. mathematical-expression · PDF p.906 · `medium`

$$
n -(k -1)
$$

- **Source transcription:** `n -(k -1)`
- **Context:** tance of at least n -(k -1). To see this, let M1(x) and
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F46. mathematical-expression · PDF p.906 · `high`

$$
M_{2}(x)
$$

- **Source transcription:** `M2(x)`
- **Context:** M2(x) be the polynomials associated with m1 and m2.
- **Transcription note:** clean mathematical typography

### F47. equation-or-identity · PDF p.906 · `high`

$$
p(x) = M_{1}(x) -M_{2}(x)
$$

- **Source transcription:** `p(x) = M1(x) -M2(x)`
- **Context:** tion of errors, and to do both of these with efficient algorithms. Efficient Encoding and Decoding Codes for Large Alphabets Using Algebra
- **Transcription note:** clean mathematical typography


## Theorems, propositions, and theory statements

### T1. Theory statement · PDF p.904-906 · `high`

The first idea is a precise form of the law of large numbers [III.71 §4].

### T2. Formula / identity · PDF p.904-906 · `medium`

(n - r)!. = r If we now use stirling’s formula [III.31] or the looser approximation n! = (n/ e) n, then we find that this is about (1 /α(1 - α)) n, which is 2 H(α)n, where H(α) = - α log 2 α - (1 - α) log 2 (1 - α).

### T3. Theorem · PDF p.904-906 · `high`

Shannon’s theorem and proof are significantly more general than the above example demonstrates.

### T4. Theory statement · PDF p.904-906 · `medium`

For a wide variety of channels, and for a wide variety of models of (probabilistic) error, his theory pins down the capacity of the channel and shows that reliable communication is possible if and only if the rate of the channel is less than its capacity.

### T5. Theorem · PDF p.904-906 · `high`

Finally, the decoding algorithm seems to involve a brute-force search for the nearest codeword, a problem which seems to be the most serious obstacle to obtaining a computationally efficient version of Shannon’s theorem that can be used in practice.

### T6. Theorem · PDF p.904-906 · `high`

What the theorem definitely does give us is a significant insight into the limitations and potential utility of the communication channel.


## Mathematical concept inventory

- **Hamming distance — Hamming distance** · PDF p.904
- **decoding — 解码** · PDF p.904
- **codewords — codewords** · PDF p.904
- **Shannon capacity — Shannon capacity** · PDF p.905
- **Ham- — Ham** · PDF p.905
- **ming ball of radius — radius的ming ball** · PDF p.905
- **about — 关于** · PDF p.905
- **entropy function — entropy 函数** · PDF p.905
- **Reed-Solomon codes — Reed-Solomon 码** · PDF p.906
- **does — 会** · PDF p.906

## Expanded source cross-references

### R1. The Gamma Function (III.31)

- **Chinese title:** 伽马函数
- **Graph node:** `concept-gamma-function`
- **Occurrences:** 1
- **Evidence PDF pages:** 905
> r If we now use stirling’s formula [III.31] or the looser approximation n! = (n/ e) n, then we find that this is

### R2. Random Variables, Mean, and Variance (III.71 §4)

- **Chinese title:** Random Variables, Mean, and Variance
- **Graph node:** `section-concept-probability-distributions-4-random-variables-mean-and-variance-b470cd0`
- **Occurrences:** 1
- **Evidence PDF pages:** 905
> The first idea is a precise form of the law of large numbers [III.71 §4]. If the error probability is p, then the expected number of errors introduced into a code-

### R3. Probabilistic Combinatorics (IV.19 §3)

- **Chinese title:** Probabilistic Combinatorics
- **Graph node:** `section-field-extremal-combinatorics-3-probabilistic-combinatorics-234d8d1`
- **Occurrences:** 1
- **Evidence PDF pages:** 904
> Shannon’s solution to this is an extremely simple application of the probabilistic method [IV.19 §3]: he picks the encoding function at random. That is, for


## Verification boundary

Definition sentences, theory statements, and concept markers come from the PDF text layer; formulae are transcribed from math-font and geometric information. Every item retains a PDF page and confidence flag. Complex matrices, fractions, radicals, scripts, and multiline expressions should still be checked against the source PDF.

<!-- MATH-CONTENT:END -->
