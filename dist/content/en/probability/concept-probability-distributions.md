---
id: concept-probability-distributions
lang: en
name: Probability Distributions
name_other: 概率分布
name_cn: 概率分布
name_en: Probability Distributions
kind: concept
kind_label: Mathematical concept
branch: probability
branch_name: Probability & Statistics
summary: Probability Distributions is presented as a central concept associated with Probability & Statistics. The knowledge
  card records its mathematical role, motivating questions, representative structure, and links to neighboring topics.
summary_cn: 描述随机变量可能取值及其概率或密度。
summary_en: Probability Distributions is presented as a central concept associated with Probability & Statistics. The knowledge
  card records its mathematical role, motivating questions, representative structure, and links to neighboring topics.
intuition: ''
objects:
- of heads
- James Norris
- sample space
- probability distribution
- binomial distribution
- geometric distribution
- uniform distribution
- Bernoulli distribution with
- parameter
- Poisson distribution
- points
- subsets
- something
- every
- probability space
- probability measure
- density
- probability density
- random variable
- exponential distribution with parameter
- distribution
- memorylessness
- independent
- mean
- expectation
- variance
- event
- standard deviation
- numbers
key_ideas: []
questions:
- How likely is an event?
- How should averages and fluctuations be described?
- What inferences are supported by the data?
section: III.71
book_page: 263
book_page_end: 267
pdf_page: 286
pdf_page_end: 290
author: James Norris
status: null
status_cn: null
status_en: null
level: 2
value: 3.2
color: '#60a5fa'
keywords:
- 概率分布
- Probability Distributions
- III.71
- 概率与统计
- Probability & Statistics
- of heads
- James Norris
- sample space
- probability distribution
- binomial distribution
- geometric distribution
- uniform distribution
- Bernoulli distribution with
- parameter
- Poisson distribution
- points
- subsets
- something
- every
- probability space
- probability measure
- density
- probability density
- random variable
- exponential distribution with parameter
- distribution
- memorylessness
- independent
- mean
- expectation
- variance
- event
- standard deviation
- numbers
- sample average
- weak law of large numbers
- strong law of large numbers
- standard normal distribution
- Gaussian distribution
- rotational invariance
- only
- central limit theorem
- line
- whatever
- complex projective
- space
source_synopsis_en: Probability Distributions is presented as a central concept associated with Probability & Statistics.
  The knowledge card records its mathematical role, motivating questions, representative structure, and links to neighboring
  topics.
outline:
- number: '1'
  title_en: Discrete Distributions
  title_cn: 离散分布
  pdf_page: 286
  book_page: 263
- number: '2'
  title_en: Probability Spaces
  title_cn: 概率空间
  pdf_page: 287
  book_page: 264
- number: '3'
  title_en: Continuous Probability Distributions
  title_cn: 连续型概率分布
  pdf_page: 287
  book_page: 264
- number: '4'
  title_en: Random Variables, Mean, and Variance
  title_cn: 随机变量、均值与方差
  pdf_page: 288
  book_page: 265
- number: '5'
  title_en: The Normal Distribution and the Central Limit Theorem
  title_cn: 正态分布与中心极限定理
  pdf_page: 289
  book_page: 266
parent: null
parent_article: null
content_status: deep-source-theory-card
translation_quality: curated
source_kind: null
source_sha256: fb9553c5a83769444324ab84afd9c146ca447e3870edd7d354129bfa7f8368ba
source_character_count: null
content_path: en/probability/concept-probability-distributions.md
relations:
- target: branch-probability
  type: belongs_to
  label: belongs to
  note: Probability Distributions belongs to Probability & Statistics.
  directed: true
  weight: 0.55
  hidden: true
  layer: curated
- target: concept-countability
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Probability Distributions to Countable and Uncountable Sets (III.11); 1 occurrence(s)
    are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 287
  count: 1
  evidence_en:
  - be important that this should be true not just for finite unions but even for countably infinite [III.11] ones as well.
    (Related to this point is the fact that one does
- target: concept-exp-log
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Probability Distributions to The Exponential and Logarithmic Functions (III.25);
    1 occurrence(s) are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 288
  count: 1
  evidence_en:
  - that have this property are exponential functions [III.25], that is, functions of the form G(t) = e - λt for some positive
    λ . Since 1 - G(t) represents the proba-
- target: concept-fourier-transform
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Probability Distributions to The Fourier Transform (III.27); 1 occurrence(s) are
    aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 289
  count: 1
  evidence_en:
  - of mathematical contexts, from probability theory to fourier analysis [III.27] to quantum mechanics. Why should this be?
    The answer, as it is for many such ques-
- target: concept-measures
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Probability Distributions to Measures (III.55); 1 occurrence(s) are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 287
  count: 1
  evidence_en:
  - not attempt to define P (A) for every subset A of Ω but just for measurable subsets [III.55]. For our purposes, III. Mathematical
    Concepts
math_content_version: 0.5.0
source_catalog_id: concept-probability-distributions
definition_count: 22
theory_statement_count: 12
formula_count: 79
concept_marker_count: 45
expanded_reference_count: 4
formula_confidence:
  medium: 12
  high: 47
  low: 20
---

# Probability Distributions

> 中文：**概率分布**

## Overview

Probability Distributions is presented as a central concept associated with Probability & Statistics. The knowledge card records its mathematical role, motivating questions, representative structure, and links to neighboring topics.

## Knowledge-map coordinates

- Type: **Mathematical concept**
- Branch: **Probability & Statistics**
- Source location: **III.71**
- Printed page: **263**
- PDF page: **286**
- Author: **James Norris**

## Guiding questions

- How likely is an event?
- How should averages and fluctuations be described?
- What inferences are supported by the data?

## Source article outline

- **1 Discrete Distributions** (PDF p.286)
- **2 Probability Spaces** (PDF p.287)
- **3 Continuous Probability Distributions** (PDF p.287)
- **4 Random Variables, Mean, and Variance** (PDF p.288)
- **5 The Normal Distribution and the Central Limit Theorem** (PDF p.289)

## Direct connections

- **belongs to** → **Probability & Statistics**: Probability Distributions belongs to Probability & Statistics.
- **book cross-reference** → **Countable and Uncountable Sets**: The source explicitly points from Probability Distributions to Countable and Uncountable Sets (1 aggregated occurrence).
- **book cross-reference** → **Exponential and Logarithmic Functions**: The source explicitly points from Probability Distributions to Exponential and Logarithmic Functions (1 aggregated occurrence).
- **book cross-reference** → **Fourier Transform**: The source explicitly points from Probability Distributions to Fourier Transform (1 aggregated occurrence).
- **book cross-reference** → **Measures**: The source explicitly points from Probability Distributions to Measures (1 aggregated occurrence).

## Provenance and scope

This is an original structural synopsis based on the source hierarchy, page coordinates, and explicit cross-references. It is not a reproduction or paragraph-by-paragraph translation of the book.

<!-- MATH-CONTENT:START -->

# Probability Distributions: complete mathematical theory card

> 中文: **概率分布**

## Source and coverage

- **Source location:** III.71
- **Branch:** probability
- **Definition statements:** 22
- **Theory statements:** 12
- **Formulae:** 79
- **Concept markers:** 45
- **Explicit references:** 4

## Rigorous definitions and definitional statements

### D1. binomial distribution

- **Chinese term:** binomial 分布
- **Evidence:** PDF p.286-290; confidence `high`

So, the probability n p k (1 - p) n - k. of having exactly k successes is p k = k This is called the binomial distribution with parameters n and p.

### D2. geometric distribution

- **Chinese term:** 几何分布
- **Evidence:** PDF p.286-290; confidence `high`

It is called the geometric distribution of parameter p.

### D3. sample space

- **Chinese term:** sample 空间
- **Evidence:** PDF p.286-290; confidence `medium`

The obvious sample space to take consists of a circular disk, the points of which represent where the dart lands.

### D4. probability distribution

- **Chinese term:** 概率分布
- **Evidence:** PDF p.286-290; confidence `medium`

The function P itself is known as a probability measure or probability distribution.

### D5. nential distribution with parameter

- **Chinese term:** nential 分布 parameter
- **Evidence:** PDF p.286-290; confidence `high`

Probability Distributions [a, b], we now calculate b b λ e - λx d x = e - λa - e - λb. f (x) d x = a a The resulting probability distribution is called the exponential distribution with parameter λ.

### D6. probability space

- **Chinese term:** 概率空间
- **Evidence:** PDF p.286-290; confidence `high`

Random Variables, Mean, and Variance Given a probability space, an event is defined to be a (sufficiently nice) subset of that space.

### D7. random variable

- **Chinese term:** 随机变量
- **Evidence:** PDF p.286-290; confidence `high`

P (X = k) = p k = k A function like this is called a random variable.

### D8. random variable

- **Chinese term:** 随机变量
- **Evidence:** PDF p.286-290; confidence `medium`

Associated with a random variable X are two important numbers that begin to characterize it, called the mean or expectation E (X) and the variance var (X).

### D9. mean

- **Chinese term:** 含义
- **Evidence:** PDF p.286-290; confidence `medium`

The mean tells us how big X is on average.

### D10. standard deviation

- **Chinese term:** 标准偏差
- **Evidence:** PDF p.286-290; confidence `medium`

The variance, or more precisely its square root, ∫ var (X), tells us how far the standard deviation σ = away X lies, typically, from its mean.

### D11. mean

- **Chinese term:** 含义
- **Evidence:** PDF p.286-290; confidence `medium`

This gives you some useful information, but by no means a complete picture of how the marks are distributed.

### D12. probability distribution

- **Chinese term:** 概率分布
- **Evidence:** PDF p.286-290; confidence `medium`

To model this situation let the sample space Ω consist of the hundred people and let the probability distribution be the uniform distribution.

### D13. variance

- **Chinese term:** variance
- **Evidence:** PDF p.286-290; confidence `medium`

Then in the first situation, the variance will be small, since almost everybody’s mark is close to the mean of 75%; whereas in the second it is close to 25 2 = 625, since almost everybody’s mark was about 25 away from the mean.

### D14. sample average

- **Chinese term:** sample average
- **Evidence:** PDF p.286-290; confidence `medium`

It follows that if all the X i have the same distribution with mean μ and variance σ 2, then the variance of the sample average ¯ X = n - 1 (X 1 + · · · + X n) is n - 2 (nσ 2) = σ 2 /n, which tends to zero as n tends to infinity.

### D15. sample average

- **Chinese term:** sample average
- **Evidence:** PDF p.286-290; confidence `medium`

Thus, the sample average “converges in probability” to the mean μ.

### D16. numbers

- **Chinese term:** 数
- **Evidence:** PDF p.286-290; confidence `high`

This result is called the weak law of large numbers.

### D17. points

- **Chinese term:** 点
- **Evidence:** PDF p.286-290; confidence `medium`

If n is large and you plot the formula k points (k, p k) on a graph, then you will notice that they lie in a bell-shaped curve that has a sharp peak around the mean np.

### D18. standard deviation

- **Chinese term:** 标准偏差
- **Evidence:** PDF p.286-290; confidence `medium`

To put this differently, if you toss a biased coin a large number of times, then the number of heads, minus its mean and divided by its standard deviation, is close to a standard normal random variable. √ 2 π) e - x 2 / 2 occurs in a huge variety The function (1 / of mathematical contexts, from probability theory to fourier analysis [III.27] to quantum mechanics.

### D19. distribution

- **Chinese term:** 分布
- **Evidence:** PDF p.286-290; confidence `medium`

We could model this as the result of adding two independent normal distributions at right angles to each other: one for the x -coordinate and one for the y -coordinate (each having mean 0 and variance 1, say).

### D20. Definition 20

- **Chinese term:** Definition 20
- **Evidence:** PDF p.286-290; confidence `high`

(This is why it is called “rotationally invariant.”) This very appealing property holds in more dimensions as well.

### D21. variance

- **Chinese term:** variance
- **Evidence:** PDF p.286-290; confidence `medium`

(with finite mean μ and nonzero finite variance σ 2), we have √ lim n →∞ P (X 1 + · · · + X n ⩽ nμ + nσx) x 2 π e - y 2 / 2 d y √ = -∞ for every real number x.

### D22. variance

- **Chinese term:** variance
- **Evidence:** PDF p.286-290; confidence `medium`

This rescales X 1 +· · ·+ X n to have mean 0 and variance 1, and the probability ⩽ x.


## Formulae and mathematical expressions

Formulae are transcribed from the PDF math fonts, script positions, and layout into Markdown LaTeX. Each item retains its Unicode source transcription, page, and confidence; `low` and `medium` items should be checked against the source page. Formula candidates that are incomplete or contain mixed prose are retained as plain-text source fragments instead of being sent to the math renderer.

### F1. probability · PDF p.286 · `medium`

$$
{0, 1, 2,..., n}
$$

- **Source transcription:** `{0, 1, 2,..., n}`
- **Context:** space the set {0, 1, 2,..., n}. The probability that the
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F2. mathematical-expression · PDF p.286 · `medium`

$$
k!(n -k)!,
$$

- **Source transcription:** `k!(n -k)!,`
- **Context:** n n! = k
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F3. mathematical-expression · PDF p.286 · `high`

$$
2^{- n}.
$$

- **Source transcription:** `2-n.`
- **Context:** n k
- **Transcription note:** clean mathematical typography

### F4. probability · PDF p.286 · `high`

$$
p^{k}(1 -p)^{n - k}
$$

- **Source transcription:** `pk(1 -p)n-k`
- **Context:** and n -k failures is pk(1 -p)n-k. So, the probability
- **Transcription note:** clean mathematical typography

### F5. mathematical-expression · PDF p.286 · `high`

$$
p^{k}(1 -p)^{n - k}.
$$

- **Source transcription:** `pk(1 -p)n-k.`
- **Context:** n k 2. Notice that our sample space is now the set of
- **Transcription note:** clean mathematical typography

### F6. mathematical-expression · PDF p.286 · `medium`

$$
{0, 1}
$$

- **Source transcription:** `{0, 1}`
- **Context:** heads, we could use the set {0, 1} instead: after one
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F7. equation-or-identity · PDF p.286 · `high`

$$
p_{k} = (1-p)^{k - 1} p.
$$

- **Source transcription:** `pk = (1-p)k-1p.`
- **Context:** k-1 failures followed by a success is pk = (1-p)k-1p.
- **Transcription note:** clean mathematical typography

### F8. probability · PDF p.286 · `high`

$$
\frac{\infty}{k}_{= 1} p_{k}
$$

- **Source transcription:** `∞k=1pk`
- **Context:** If Ω is a set of size n, then the uniform distribution to 1 is requiring that a certain infinite series (the series ability of 1/n to each element of Ω. However, it is often Now let us imagine a somewhat more complicated
- **Transcription note:** clean mathematical typography

### F9. probability · PDF p.287 · `high`

$$
p = \lambda /n.
$$

- **Source transcription:** `p = λ/n.`
- **Context:** each with probability p of success. That is, we have the binomial distribution with parameters n and p, where Notice that as n gets larger, p gets smaller. Also, the approximations just made become better and better. It
- **Transcription note:** clean mathematical typography

### F10. definition · PDF p.287 · `high`

$$
\lambda ^{- \lambda k}/k
$$

- **Source transcription:** `-λλk/k`
- **Context:** converge to pk = e-λλk/k!. These numbers define a dis-
- **Transcription note:** clean mathematical typography

### F11. mathematical-expression · PDF p.287 · `medium`

$$
[0, 1]
$$

- **Source transcription:** `[0, 1]`
- **Context:** the interval [0, 1]. We would like to capture the idea
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F12. probability · PDF p.287 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
])_{2} =_{1 / 3} 1 dx = 1
```

- **Source transcription:** `2]) =1/31 dx = 1`
- **Context:** integral P([1 3, 1 6. More generally, the probability associated with an interval [a, b] will just
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F13. mathematical-expression · PDF p.287 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
P([^{1}
```

- **Source transcription:** `P([1`
- **Context:** 2] say, by calculating the 1/2 3, 1 1/31 dx = 1
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F14. mathematical-expression · PDF p.287 · `high`

$$
P(A)+P(B)
$$

- **Source transcription:** `P(A)+P(B)`
- **Context:** then P(A∪B) should be P(A)+P(B). From this it follows
- **Transcription note:** clean mathematical typography

### F15. mathematical-expression · PDF p.287 · `medium`

$$
P(A\cup B)
$$

- **Source transcription:** `P(A∪B)`
- **Context:** then P(A∪B) should be P(A)+P(B). From this it follows
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F16. mathematical-expression · PDF p.287 · `high`

$$
P(A_{1} \cup \cdot \cdot \cdot \cup A_{n})
$$

- **Source transcription:** `P(A1 ∪· · ·∪An)`
- **Context:** must be 1). Also, if A and B are disjoint subsets of Ω, then P(A∪B) should be P(A)+P(B). From this it follows is equal to P(A1)+· · ·+P(An). Actually, it turns out to be important that this should be true not just for finite
- **Transcription note:** clean mathematical typography

### F17. mathematical-expression · PDF p.287 · `high`

$$
P(A_{1})+\cdot \cdot \cdot +P(A_{n})
$$

- **Source transcription:** `P(A1)+· · ·+P(An)`
- **Context:** is equal to P(A1)+· · ·+P(An). Actually, it turns out to
- **Transcription note:** clean mathematical typography

### F18. mathematical-expression · PDF p.287 · `high`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
,^{- \lambda x}
```

- **Source transcription:** `-λx,`
- **Context:** stant λ. Consider the density function f(x) = λe-λx,
- **Transcription note:** clean mathematical typography

### F19. equation-or-identity · PDF p.287 · `high`

$$
f(x) = \lambda
$$

- **Source transcription:** `f(x) = λ`
- **Context:** stant λ. Consider the density function f(x) = λe-λx,
- **Transcription note:** clean mathematical typography

### F20. probability · PDF p.288 · `medium`

$$
[a, b]
$$

- **Source transcription:** `[a, b]`
- **Context:** Probability Distributions number of 1s in the sequence ω. We then write b
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F21. mathematical-expression · PDF p.288 · `high`

$$
p^{k}(1 -p)^{n - k}.
$$

- **Source transcription:** `pk(1 -p)n-k.`
- **Context:** n P(X = k) = pk = k
- **Transcription note:** clean mathematical typography

### F22. equation-or-identity · PDF p.288 · `high`

$$
\lambda e^{- \lambda x} dx = e^{- \lambda a} -e^{- \lambda b}.
$$

- **Source transcription:** `λe-λxdx = e-λa-e-λb.`
- **Context:** b f (x) dx = a
- **Transcription note:** clean mathematical typography

### F23. equation-or-identity · PDF p.288 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
P(X = k) = p_{k} =
```

- **Source transcription:** `P(X = k) = pk =`
- **Context:** n pk(1 -p)n-k. k P(A) = P(X ∈A) = P({ω ∈Ω : X(ω) ∈A}).
- **Transcription note:** expression appears truncated

### F24. equation-or-identity · PDF p.288 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
f (x) dx =
```

- **Source transcription:** `f (x) dx =`
- **Context:** b λe-λxdx = e-λa-e-λb. a
- **Transcription note:** expression appears truncated

### F25. equation-or-identity · PDF p.288 · `high`

$$
P(A) = P(X \in A) = P({\omega \in \Omega : X(\omega ) \in A}).
$$

- **Source transcription:** `P(A) = P(X ∈A) = P({ω ∈Ω : X(ω) ∈A}).`
- **Context:** P(X = k) = pk = k \sum
- **Transcription note:** clean mathematical typography

### F26. mathematical-expression · PDF p.288 · `high`

$$
G(s + t)/G(s)
$$

- **Source transcription:** `G(s + t)/G(s)`
- **Context:** G(s + t)/G(s), so this has to equal G(t). Equivalently,
- **Transcription note:** clean mathematical typography

### F27. probability · PDF p.288 · `high`

$$
G(s + t) = G(s)G(t)
$$

- **Source transcription:** `G(s + t) = G(s)G(t)`
- **Context:** G(s + t)/G(s), so this has to equal G(t). Equivalently, the distribution of X would not provide the answer, whereas our richer model of regarding X as a function that have this property are exponential functions
- **Transcription note:** clean mathematical typography

### F28. equation-or-identity · PDF p.288 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
G(t) =
```

- **Source transcription:** `G(t) =`
- **Context:** [III.25], that is, functions of the form G(t) = e-λtfor
- **Transcription note:** expression appears truncated

### F29. mathematical-expression · PDF p.288 · `high`

$$
X_{i}(\omega ) \in A_{i}
$$

- **Source transcription:** `Xi(ω) ∈Ai`
- **Context:** say, meaning that the subset of Ω where Xi(ω) ∈Ai
- **Transcription note:** clean mathematical typography

### F30. probability · PDF p.288 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
P(X_{1} \in
```

- **Source transcription:** `P(X1 ∈`
- **Context:** for all i has probability given by the product P(X1 ∈
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F31. mathematical-expression · PDF p.288 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
A_{1}) \times \cdot \cdot \cdot \times P(X_{n} \in A_{n})
```

- **Source transcription:** `A1) × · · · × P(Xn ∈An)`
- **Context:** 0f (x) dx, from which it is easy to deduce that equal f (x) = λe-λx. Ai.
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F32. equation-or-identity · PDF p.288 · `high`

$$
f (x) = \lambda e^{- \lambda x}.
$$

- **Source transcription:** `f (x) = λe-λx.`
- **Context:** equal A1) × · · · × P(Xn ∈An) for all possible sets of values Ai. We shall come to the third, and most important, dis-
- **Transcription note:** clean mathematical typography

### F33. definition · PDF p.288 · `high`

$$
P(X = k) = p_{k}
$$

- **Source transcription:** `P(X = k) = pk`
- **Context:** tion of X. If X takes integer values, with distribution Given a probability space, an event is defined to be a (sufficiently nice) subset of that space. For example, if the probability space is the interval [0, 1] with the uni-
- **Transcription note:** clean mathematical typography

### F34. mathematical-expression · PDF p.288 · `high`

$$
(k -\mu )^{2}p_{k},
$$

- **Source transcription:** `(k -μ)2pk,`
- **Context:** \sum E(X) = kpk,
- **Transcription note:** clean mathematical typography

### F35. equation-or-identity · PDF p.288 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
E(X) =
```

- **Source transcription:** `E(X) =`
- **Context:** \sum (k -μ)2pk, kpk, var(X) =
- **Transcription note:** expression appears truncated

### F36. equation-or-identity · PDF p.288 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
(X) =
```

- **Source transcription:** `(X) =`
- **Context:** E(X) = kpk, k
- **Transcription note:** expression appears truncated

### F37. probability · PDF p.288 · `medium`

$$
[0, 1]
$$

- **Source transcription:** `[0, 1]`
- **Context:** the probability space is the interval [0, 1] with the uni-
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F38. probability · PDF p.288 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
,_{2} 1]
```

- **Source transcription:** `2, 1]`
- **Context:** the probability space is the interval [0, 1] with the uniform distribution, then the interval [1 where μ = E(X). The mean tells us how big X is on represents a randomly chosen number between 0 and
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F39. equation-or-identity · PDF p.288 · `high`

$$
\mu = E(X)
$$

- **Source transcription:** `μ = E(X)`
- **Context:** where μ = E(X). The mean tells us how big X is on
- **Transcription note:** clean mathematical typography

### F40. equation-or-identity · PDF p.288 · `high`

$$
(X) = E(X^{2}) -E(X)^{2}.
$$

- **Source transcription:** `(X) = E(X2) -E(X)2.`
- **Context:** \int var(X), tells us how far
- **Transcription note:** clean mathematical typography

### F41. mathematical-expression · PDF p.288 · `high`

$$
p^{k}(1 -p)^{n - k}
$$

- **Source transcription:** `pk(1 -p)n-k`
- **Context:** n heads is pk = ple take an exam and you are told that their average
- **Transcription note:** clean mathematical typography

### F42. equation-or-identity · PDF p.288 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
p_{k} =
```

- **Source transcription:** `pk =`
- **Context:** n pk(1 -p)n-k, and we described that ple take an exam and you are told that their average k
- **Transcription note:** expression appears truncated

### F43. probability · PDF p.288 · `medium`

$$
{0, 1, 2,..., n}.
$$

- **Source transcription:** `{0, 1, 2,..., n}.`
- **Context:** as a distribution on the sample space {0, 1, 2,..., n}.
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F44. mathematical-expression · PDF p.289 · `high`

$$
p^{k}(1 -p)^{n - k}
$$

- **Source transcription:** `pk(1 -p)n-k`
- **Context:** pk(1 -p)n-k. If n is large and you plot the
- **Transcription note:** clean mathematical typography

### F45. mathematical-expression · PDF p.289 · `high`

$$
(k, p_{k})
$$

- **Source transcription:** `(k, pk)`
- **Context:** points (k, pk) on a graph, then you will notice that they
- **Transcription note:** clean mathematical typography

### F46. definition · PDF p.289 · `medium`

$$
np(1 -p)
$$

- **Source transcription:** `np(1 -p)`
- **Context:** \int order of magnitude of the distribution. Let us assume for simplicity that np is an integer, and define a new probability distribution
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F47. definition · PDF p.289 · `high`

$$
q_{k} by q_{k} = p_{k + np}
$$

- **Source transcription:** `qk by qk = pk+np`
- **Context:** of the distribution. Let us assume for simplicity that np is an integer, and define a new probability distribution you now rescale the graph, compressing horizontally \int
- **Transcription note:** clean mathematical typography

### F48. definition · PDF p.289 · `high`

$$
(k, q_{k})
$$

- **Source transcription:** `(k, qk)`
- **Context:** of the distribution. Let us assume for simplicity that np is an integer, and define a new probability distribution you now rescale the graph, compressing horizontally \int
- **Transcription note:** clean mathematical typography

### F49. mathematical-expression · PDF p.289 · `high`

$$
2\pi e^{- x 2 / 2}.
$$

- **Source transcription:** `2πe-x2/2.`
- **Context:** the same factor, then the points will all lie close to the graph of √ f(x) =
- **Transcription note:** clean mathematical typography

### F50. probability · PDF p.289 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
f(x) =
```

- **Source transcription:** `f(x) =`
- **Context:** 2πe-x2/2. √ This is the density function of a famous distribution known as the standard normal distribution on R. It is
- **Transcription note:** expression appears truncated

### F51. equation-or-identity · PDF p.289 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
, then_{2} E(X) =
```

- **Source transcription:** `2, then E(X) =`
- **Context:** ber of heads in n tosses, that is, if X is binomially distributed with parameters n and1 2n. The variance of X is1
- **Transcription note:** expression appears truncated

### F52. probability · PDF p.289 · `high`

$$
\sigma =^{1}
$$

- **Source transcription:** `σ =1`
- **Context:** with which to measure the spread of the distribution √n. This allows us to see that X/n is close to 2with probability close to 1 for large n, in accordance with experience.
- **Transcription note:** clean mathematical typography

### F53. probability · PDF p.289 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
(X_{1}+\cdot \cdot \cdot +X_{n}) = var(X_{1})+\cdot \cdot \cdot +
```

- **Source transcription:** `(X1+· · ·+Xn) = var(X1)+· · ·+`
- **Context:** with experience. More generally, if X1, X2,..., Xn are independent ranvar(Xn). It follows that if all the Xi have the same distribution with mean μ and variance σ2, then the vari-
- **Transcription note:** expression appears truncated

### F54. mathematical-expression · PDF p.289 · `high`

$$
(X_{n})
$$

- **Source transcription:** `(Xn)`
- **Context:** var(Xn). It follows that if all the Xi have the same dis-
- **Transcription note:** clean mathematical typography

### F55. probability · PDF p.289 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
2\pi )e^{- x 2 / 2}
```

- **Source transcription:** `2π)e-x2/2`
- **Context:** a standard normal random variable. √ The function (1/ of mathematical contexts, from probability theory to
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F56. transform · PDF p.289 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
(1/
```

- **Source transcription:** `(1/`
- **Context:** √ 2π)e-x2/2occurs in a huge variety of mathematical contexts, from probability theory to fourier analysis [III.27] to quantum mechanics. Why
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F57. equation-or-identity · PDF p.289 · `high`

$$
X = n^{- 1} (X_{1} + \cdot \cdot \cdot + X_{n})
$$

- **Source transcription:** `X = n-1(X1 + · · · + Xn)`
- **Context:** tribution with mean μ and variance σ2, then the variance of the sample average¯ n-2(nσ2) = σ2/n, which tends to zero as n tends to infinity. This observation can be used to prove that, for
- **Transcription note:** clean mathematical typography

### F58. equation-or-identity · PDF p.289 · `high`

$$
n^{- 2} (n\sigma ^{2}) = \sigma ^{2}/n
$$

- **Source transcription:** `n-2(nσ2) = σ2/n`
- **Context:** n-2(nσ2) = σ2/n, which tends to zero as n tends to
- **Transcription note:** clean mathematical typography

### F59. probability · PDF p.289 · `medium`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
X -\mu |
```

- **Source transcription:** `X -μ|`
- **Context:** infinity. This observation can be used to prove that, for any ϵ > 0, the probability that |¯ tends to zero as n tends to infinity. Thus, the sample average “converges in probability” to the mean μ.
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F60. mathematical-expression · PDF p.289 · `high`

$$
-x^{2}/2
$$

- **Source transcription:** `-x2/2`
- **Context:** (1/2π)e-x2/2e-y2/2, which can conveniently be written
- **Transcription note:** clean mathematical typography

### F61. mathematical-expression · PDF p.289 · `high`

$$
-y^{2}/2
$$

- **Source transcription:** `-y2/2`
- **Context:** (1/2π)e-x2/2e-y2/2, which can conveniently be written
- **Transcription note:** clean mathematical typography

### F62. mathematical-expression · PDF p.289 · `medium`

$$
(1/2\pi )
$$

- **Source transcription:** `(1/2π)`
- **Context:** (1/2π)e-x2/2e-y2/2, which can conveniently be written
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F63. mathematical-expression · PDF p.289 · `medium`

$$
-r 2/2
$$

- **Source transcription:** `-r 2/2`
- **Context:** as (1/2π)e-r 2/2, where r denotes the length of (x, y).
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F64. inequality · PDF p.290 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
P_{n \to \infty}(X_{1} + \cdot \cdot \cdot + X_{n} \le n\mu +
```

- **Source transcription:** `n→∞P(X1 + · · · + Xn ⩽nμ +`
- **Context:** to add one “point at infinity” for each possible slope lim nσx) that a line can have. With an appropriate topology, this
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F65. mathematical-expression · PDF p.290 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
n\sigma x)
```

- **Source transcription:** `nσx)`
- **Context:** lim n→∞P(X1 + · · · + Xn ⩽nμ + that a line can have. With an appropriate topology, this x
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F66. definition · PDF p.290 · `high`

$$
2_{-\infty}\pi e^{- y 2 / 2} dy
$$

- **Source transcription:** `-∞2πe-y2/2 dy`
- **Context:** x defines the projective plane as a compactification for every real number x. The expected value of X1 + Taking the third definition, a line in the projective
- **Transcription note:** clean mathematical typography

### F67. mathematical-expression · PDF p.290 · `high`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
\sqrt{}n\sigma ,
```

- **Source transcription:** `√nσ,`
- **Context:** · · · + Xn is nμ and its standard deviation is√nσ,
- **Transcription note:** clean mathematical typography

### F68. mathematical-expression · PDF p.290 · `high`

$$
\cdot \cdot \cdot + X_{n}
$$

- **Source transcription:** `· · · + Xn`
- **Context:** · · · + Xn is nμ and its standard deviation is√nσ,
- **Transcription note:** clean mathematical typography

### F69. probability · PDF p.290 · `high`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
(X_{1} +\cdot \cdot \cdot +X_{n} -n\mu )/\sqrt{}n\sigma
```

- **Source transcription:** `(X1 +· · ·+Xn -nμ)/√nσ`
- **Context:** so another way of thinking about this is to let Yn = site points identified. It is then not hard to see that any two lines meet in exactly one point (since any to have mean 0 and variance 1, and the probability
- **Transcription note:** clean mathematical typography

### F70. probability · PDF p.290 · `high`

$$
X_{1} +\cdot \cdot \cdot +X_{n}
$$

- **Source transcription:** `X1 +· · ·+Xn`
- **Context:** so another way of thinking about this is to let Yn = site points identified. It is then not hard to see that any two lines meet in exactly one point (since any to have mean 0 and variance 1, and the probability
- **Transcription note:** clean mathematical typography

### F71. limit · PDF p.290 · `high`

$$
(z_{1}, z_{2},..., z_{n + 1} )
$$

- **Source transcription:** `(z1, z2,..., zn+1)`
- **Context:** plex projective n-space is the set of all points of the of heights of adults in a given town, have a familiar A useful application of the central limit theorem λ is a nonzero complex scalar. This is the set of all
- **Transcription note:** clean mathematical typography

### F72. limit · PDF p.290 · `high`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
(z_{1}, z_{2}, . . . , z_{n + 1} ) z^{i} is 0, with
```

- **Source transcription:** `(z1, z2,..., zn+1) zi is 0, with`
- **Context:** plex projective n-space is the set of all points of the of heights of adults in a given town, have a familiar A useful application of the central limit theorem λ is a nonzero complex scalar. This is the set of all
- **Transcription note:** clean mathematical typography

### F73. limit · PDF p.290 · `high`

$$
(\lambda z_{1}, \lambda z_{2},..., \lambda z_{n + 1} )
$$

- **Source transcription:** `(λz1, λz2,..., λzn+1)`
- **Context:** plex projective n-space is the set of all points of the of heights of adults in a given town, have a familiar A useful application of the central limit theorem λ is a nonzero complex scalar. This is the set of all
- **Transcription note:** clean mathematical typography

### F74. mathematical-expression · PDF p.290 · `high`

$$
\mathbb{C}^{n + 1}
$$

- **Source transcription:** `Cn+1`
- **Context:** “complex lines” in Cn+1that pass through the origin.
- **Transcription note:** clean mathematical typography

### F75. mathematical-expression · PDF p.290 · `high`

$$
Y_{1} + \cdot \cdot \cdot + Y_{n}
$$

- **Source transcription:** `Y1 + · · · + Yn`
- **Context:** then we can write X as a sum Y1 + · · · + Yn, where
- **Transcription note:** clean mathematical typography

### F76. mathematical-expression · PDF p.290 · `high`

$$
2\pi e^{- y 2 / 2} dy.
$$

- **Source transcription:** `2πe-y2/2 dy.`
- **Context:** A quadratic form is a homogeneous polynomial of √ n→∞P(X ⩽1 2n + 1
- **Transcription note:** clean mathematical typography

### F77. inequality · PDF p.290 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
P_{n \to \infty}(X \le ^{1}
```

- **Source transcription:** `n→∞P(X ⩽1`
- **Context:** √ 2πe-y2/2 dy. 2n + 1
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F78. equation-or-identity · PDF p.290 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
n_{2} + 1 nx) =_{-\infty}
```

- **Source transcription:** `2n + 1nx) =-∞`
- **Context:** 2πe-y2/2 dy. n→∞P(X ⩽1 an example is q(x1, x2, x3) = x2 the coefficients 1, -3, and 4 are integers, but the idea
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F79. equation-or-identity · PDF p.290 · `high`

$$
q(x_{1}, x_{2}, x_{3}) = x^{2}
$$

- **Source transcription:** `q(x1, x2, x3) = x2`
- **Context:** degree 2 in some finite set of unknowns x1, x2,..., xn: -∞ the coefficients 1, -3, and 4 are integers, but the idea generalizes straightforwardly from Z to any ring R.
- **Transcription note:** clean mathematical typography


## Theorems, propositions, and theory statements

### T1. Formula / identity · PDF p.286-290 · `medium`

Therefore, this formula gives us the distribution of the number of experiments up to the first success.

### T2. Formula / identity · PDF p.286-290 · `medium`

If X is a random variable and it takes values in a set Y, then the distribution of X is the function P defined on subsets of Y by the formula P(A) = P (X ∈ A) = P ({ω ∈ Ω : X(ω) ∈ A}).

### T3. Formula / identity · PDF p.286-290 · `medium`

It is not hard to derive the following useful alternative formula for the variance: var (X) = E (X 2) - E (X) 2.

### T4. Theory statement · PDF p.286-290 · `high`

This result is called the weak law of large numbers.

### T5. Theory statement · PDF p.286-290 · `high`

There is also a strong law of large numbers, which states that, with probability 1, the sample average of the first n variables converges to μ as n tends to infinity.

### T6. Theory statement · PDF p.286-290 · `high`

As its name suggests, the strong law is stronger than the weak law, in the sense that the weak law can be deduced from the strong law.

### T7. Theorem · PDF p.286-290 · `high`

Mathematical Concepts The Normal Distribution and the Central Limit Theorem As we have seen, for the binomial distribution with parameters n and p, the probability p k is given by the n p k (1 - p) n - k.

### T8. Formula / identity · PDF p.286-290 · `medium`

If n is large and you plot the formula k points (k, p k) on a graph, then you will notice that they lie in a bell-shaped curve that has a sharp peak around the mean np.

### T9. Formula / identity · PDF p.286-290 · `medium`

If we do this, then the twodimensional “density function” is given by the formula (1 / 2 π) e - x 2 / 2 e - y 2 / 2, which can conveniently be written as (1 / 2 π) e - r 2 / 2, where r denotes the length of (x, y).

### T10. Theorem · PDF p.286-290 · `high`

The central limit theorem states that, for any sequence of independent and identically distributed random variables X 1, X 2,...

### T11. Theorem · PDF p.286-290 · `high`

A useful application of the central limit theorem is to simplify what look like impossibly complicated calculations.

### T12. Theorem · PDF p.286-290 · `high`

Then, by the central limit theorem, x √ 2 π e - y 2 / 2 d y. n →∞ P (X ⩽ 1 2 n + 1 √ lim nx) = -∞ III.72 Projective Space


## Mathematical concept inventory

- **of heads — heads** · PDF p.286
- **James Norris — James Norris** · PDF p.286
- **sample space — sample 空间** · PDF p.286
- **probability distribution — 概率分布** · PDF p.286
- **binomial distribution — binomial 分布** · PDF p.286
- **geometric distribution — 几何分布** · PDF p.286
- **uniform distribution — uniform 分布** · PDF p.286
- **Bernoulli distribution with — Bernoulli 分布** · PDF p.286
- **parameter — parameter** · PDF p.286
- **Poisson distribution — Poisson 分布** · PDF p.287
- **points — 点** · PDF p.287
- **subsets — subsets** · PDF p.287
- **something — something** · PDF p.287
- **every — every** · PDF p.287
- **probability space — 概率空间** · PDF p.287
- **probability measure — 概率 measure** · PDF p.287
- **density — density** · PDF p.287
- **probability density — 概率 density** · PDF p.287
- **random variable — 随机变量** · PDF p.288
- **expo- — expo** · PDF p.288
- **nential distribution with parameter — nential 分布 parameter** · PDF p.288
- **distribution — 分布** · PDF p.288
- **memorylessness — memorylessness** · PDF p.288
- **independent — independent** · PDF p.288
- **mean — 含义** · PDF p.288
- **expectation — expectation** · PDF p.288
- **variance — variance** · PDF p.288
- **event — event** · PDF p.288
- **standard deviation — 标准偏差** · PDF p.288
- **numbers — 数** · PDF p.288
- **sample average — sample average** · PDF p.289
- **weak law of large num- — 大 num的weak law** · PDF p.289
- **bers — bers** · PDF p.289
- **strong law of large numbers — 大数的strong law** · PDF p.289
- **standard normal distribution — 标准正态分布** · PDF p.289
- **Gaussian distribution — Gaussian 分布** · PDF p.289
- **rotational invariance — rotational invariance** · PDF p.289
- **only — only** · PDF p.289
- **central limit theorem — 中心极限定理** · PDF p.290
- **line — 直线** · PDF p.290
- **what- — 什么** · PDF p.290
- **ever — ever** · PDF p.290
- **com- — com** · PDF p.290
- **plex projective — plex 射影** · PDF p.290
- **space — 空间** · PDF p.290

## Expanded source cross-references

### R1. Countable and Uncountable Sets (III.11)

- **Chinese title:** 可数集与不可数集
- **Graph node:** `concept-countability`
- **Occurrences:** 1
- **Evidence PDF pages:** 287
> be important that this should be true not just for finite unions but even for countably infinite [III.11] ones as well. (Related to this point is the fact that one does

### R2. The Exponential and Logarithmic Functions (III.25)

- **Chinese title:** 指数函数与对数函数
- **Graph node:** `concept-exp-log`
- **Occurrences:** 1
- **Evidence PDF pages:** 288
> that have this property are exponential functions [III.25], that is, functions of the form G(t) = e - λt for some positive λ. Since 1 - G(t) represents the proba-

### R3. The Fourier Transform (III.27)

- **Chinese title:** 傅里叶变换
- **Graph node:** `concept-fourier-transform`
- **Occurrences:** 1
- **Evidence PDF pages:** 289
> of mathematical contexts, from probability theory to fourier analysis [III.27] to quantum mechanics. Why should this be? The answer, as it is for many such ques-

### R4. Measures (III.55)

- **Chinese title:** 测度
- **Graph node:** `concept-measures`
- **Occurrences:** 1
- **Evidence PDF pages:** 287
> not attempt to define P (A) for every subset A of Ω but just for measurable subsets [III.55]. For our purposes, III. Mathematical Concepts


## Verification boundary

Definition sentences, theory statements, and concept markers come from the PDF text layer; formulae are transcribed from math-font and geometric information. Every item retains a PDF page and confidence flag. Complex matrices, fractions, radicals, scripts, and multiline expressions should still be checked against the source PDF.

<!-- MATH-CONTENT:END -->
