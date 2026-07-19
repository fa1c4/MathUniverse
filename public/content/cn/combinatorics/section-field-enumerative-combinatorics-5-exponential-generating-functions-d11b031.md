---
id: section-field-enumerative-combinatorics-5-exponential-generating-functions-d11b031
lang: cn
name: 指数生成函数
name_other: Exponential Generating Functions
name_cn: 指数生成函数
name_en: Exponential Generating Functions
kind: section
kind_label: 原文章节
branch: combinatorics
branch_name: 组合数学
summary: 本节围绕“指数生成函数”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“枚举与代数组合”以及组合数学知识体系中的位置。
summary_cn: 本节围绕“指数生成函数”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“枚举与代数组合”以及组合数学知识体系中的位置。
summary_en: Within “Enumerative and Algebraic Combinatorics,” this section develops the topic's definitions, questions, examples,
  and conceptual relationships for “Exponential Generating Functions.” It is indexed as part of Combinatorics and connected
  to the source hierarchy and every explicit cross-reference detected in the book.
intuition: ''
objects:
- ordinary generating func
- tions
- 集合
- exponential generating
- 函数
- irreducible
- école
- Québecoise
- frères
- 集合 partition
- nonempty
- nonempty 集合
- recurrences
- cycles
- 朴素
- weighted
- rising factorial
- increasing sequences
- unlabeled
- labeled
- equivalent
- orbits
- up
- down
- zigzag
key_ideas: []
questions:
- 对象有多少个？
- 满足约束的最大结构是什么？
- 随机结构通常长什么样？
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
- ordinary generating func
- tions
- 集合
- exponential generating
- 函数
- irreducible
- école
- Québecoise
- frères
- 集合 partition
- nonempty
- nonempty 集合
- recurrences
- cycles
- 朴素
- weighted
- rising factorial
- increasing sequences
- unlabeled
- labeled
- equivalent
- orbits
- up
- down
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
content_path: cn/combinatorics/section-field-enumerative-combinatorics-5-exponential-generating-functions-d11b031.md
relations:
- target: field-enumerative-combinatorics
  type: belongs_to
  label: 归属
  note: “指数生成函数”是“枚举与代数组合”之下的原文章节节点。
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

# 指数生成函数

> English: **Exponential Generating Functions**

## 概览

本节围绕“指数生成函数”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“枚举与代数组合”以及组合数学知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**组合数学**
- 原书位置：**IV.18 §5**
- 书中页码：**557**
- PDF 页码：**580**
- 作者：**Doron Zeilberger**
- 所属文章：**枚举与代数组合** / Enumerative and Algebraic Combinatorics

## 核心问题

- 对象有多少个？
- 满足约束的最大结构是什么？
- 随机结构通常长什么样？

## 直接联系

- **归属** → **枚举与代数组合**：“指数生成函数”是“枚举与代数组合”之下的原文章节节点。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# Exponential Generating Functions：完整数学理论卡

> English: **Exponential Generating Functions**

## 来源与覆盖

- **原书位置:** IV.18 §5
- **数学分支:** combinatorics
- **定义陈述:** 4
- **理论陈述:** 7
- **公式:** 62
- **概念标记:** 25
- **显式引用:** 0

## 严谨定义与定义性陈述

### D1. irreducible

- **英文术语:** irreducible
- **证据位置:** PDF p.580-582; confidence `high`

**中文结构化表述：** “irreducible”按英文陈述中的等式、集合或公理条件定义。

**原文严谨表述：**

> The EGF of a sequence {a(n)} ∞ n = 0 is defined to be ∞ ∑ a(n) x n. n! n = 0 Labeled objects can be often viewed as sets of smaller irreducible objects.

### D2. Québecoise

- **英文术语:** Québecoise
- **证据位置:** PDF p.580-582; confidence `medium`

**中文结构化表述：** “Québecoise”的严格含义由下列英文陈述给出。

**原文严谨表述：**

> It was fully “categorized” by means of Joyal’s theory of species, which grew to be a beautiful theory of enumeration in the hands of the école Québecoise (the Labelle and Bergeron frères, Leroux, and others).

### D3. Definition 3

- **英文术语:** Definition 3
- **证据位置:** PDF p.580-582; confidence `medium`

**中文结构化表述：** “”的严格含义由下列英文陈述给出。

**原文严谨表述：**

> Branches of Mathematics same as (a 2, a 3,..., a n, a 1), which is the same as (a 3,..., a n, a 1, a 2), etc., which means that we can pick the first entry arbitrarily, after which we have (n - 1)! choices for placing the remaining entries.

### D4. zigzag

- **英文术语:** zigzag
- **证据位置:** PDF p.580-582; confidence `high`

**中文结构化表述：** 当满足以下条件时，称该对象为“zigzag”： a 1 < a 2 > a 3 < a 4 > a 5 < · · · 。

**原文严谨表述：**

> A permutation of a 1 · · · a n is called up-down (or sometimes zigzag) if a 1 < a 2 > a 3 < a 4 > a 5 < · · ·.


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. equation-or-identity · PDF p.580 · `high`

$$
a(k)b(n_{k = 0} -k),
$$

- **原始转写:** `k=0a(k)b(n -k),`
- **英文上下文:** n c(n) = ger between 0 and n), which forces the size of the second component to be n -k,
- **转写说明:** clean mathematical typography

### F2. equation-or-identity · PDF p.580 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
c(n) =
```

- **原始转写:** `c(n) =`
- **英文上下文:** \sum n a(k)b(n -k), k
- **转写说明:** expression appears truncated

### F3. mathematical-expression · PDF p.580 · `medium`

$$
n -k,
$$

- **原始转写:** `n -k,`
- **英文上下文:** k=0 ger between 0 and n), which forces the size of the
- **转写说明:** fragment, residual prose, or long multi-line expression

### F4. mathematical-expression · PDF p.580 · `medium`

$$
a(k)b(n -k)
$$

- **原始转写:** `a(k)b(n -k)`
- **英文上下文:** k and B families, respectively, using the available n ∞
- **转写说明:** fragment, residual prose, or long multi-line expression

### F5. mathematical-expression · PDF p.580 · `medium`

$$
c(n)
$$

- **原始转写:** `c(n)`
- **英文上下文:** \sum a(k) xk b(n -k)
- **转写说明:** fragment, residual prose, or long multi-line expression

### F6. mathematical-expression · PDF p.580 · `high`

$$
a(k)x_{k} b(n -k)
$$

- **原始转写:** `a(k)xk b(n -k)`
- **英文上下文:** \sum c(n) n!xn = (n -k)!xn-k
- **转写说明:** clean mathematical typography

### F7. equation-or-identity · PDF p.580 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
n! x^{n} =
```

- **原始转写:** `n!xn =`
- **英文上下文:** a(k) xk b(n -k) (n -k)!xn-k k!
- **转写说明:** expression appears truncated

### F8. mathematical-expression · PDF p.580 · `high`

$$
(n -k)!x^{n - k}
$$

- **原始转写:** `(n -k)!xn-k`
- **英文上下文:** xk b(n -k) n!xn = k! n=0
- **转写说明:** clean mathematical typography

### F9. equation-or-identity · PDF p.580 · `high`

$$
a(k)^{n = 0 k = 0}
$$

- **原始转写:** `n=0k=a(k)0`
- **英文上下文:** (n -k)!xn-k k! b(n -k) xk
- **转写说明:** clean mathematical typography

### F10. mathematical-expression · PDF p.580 · `high`

$$
b(n(n - -k)k)!x^{n - k}
$$

- **原始转写:** `b(n(n - -k)k)!xn-k`
- **英文上下文:** \sum a(k). =
- **转写说明:** clean mathematical typography

### F11. equation-or-identity · PDF p.580 · `high`

$$
k=0
$$

- **原始转写:** `k=0`
- **英文上下文:** = k! n-k=0 EGF(B) = exp[EGF(A)].
- **转写说明:** clean mathematical typography

### F12. equation-or-identity · PDF p.580 · `high`

$$
n-k=0
$$

- **原始转写:** `n-k=0`
- **英文上下文:** k! k=0 EGF(B) = exp[EGF(A)].
- **转写说明:** clean mathematical typography

### F13. mathematical-expression · PDF p.580 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
(A)]^{k}/k
```

- **原始转写:** `(A)]k/k`
- **英文上下文:** objects is [EGF(A)]k/k!, since there are exactly k! ways
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F14. mathematical-expression · PDF p.580 · `high`

$$
{a(n)}^{\infty}
$$

- **原始转写:** `{a(n)}∞`
- **英文上下文:** The EGF of a sequence {a(n)}∞
- **转写说明:** clean mathematical typography

### F15. equation-or-identity · PDF p.580 · `high`

$$
n=0
$$

- **原始转写:** `n=0`
- **英文上下文:** combinatorial family A, then The EGF of a sequence {a(n)}∞ for many years, and was also implicit in many older Labeled objects can be often viewed as sets of smaller
- **转写说明:** clean mathematical typography

### F16. equation-or-identity · PDF p.580 · `high`

$$
(B) = \exp[EGF(A)].
$$

- **原始转写:** `(B) = exp[EGF(A)].`
- **英文上下文:** k=0 n-k=0
- **转写说明:** clean mathematical typography

### F17. equation-or-identity · PDF p.580 · `high`

$$
a(n)_{n = 0}
$$

- **原始转写:** `n=0a(n)`
- **英文上下文:** combinatorial family A, then The EGF of a sequence {a(n)}∞ for many years, and was also implicit in many older Labeled objects can be often viewed as sets of smaller
- **转写说明:** clean mathematical typography

### F18. mathematical-expression · PDF p.581 · `high`

$$
(a_{2}, a_{3},..., a_{n}, a_{1})
$$

- **原始转写:** `(a2, a3,..., an, a1)`
- **英文上下文:** IV. Branches of Mathematics (a3,..., an, a1, a2), etc., which means that we can pick the first entry arbitrarily, after which we have (n -1)!
- **转写说明:** clean mathematical typography

### F19. mathematical-expression · PDF p.581 · `high`

$$
(a_{3},..., a_{n}, a_{1}, a_{2})
$$

- **原始转写:** `(a3,..., an, a1, a2)`
- **英文上下文:** (a3,..., an, a1, a2), etc., which means that we can pick
- **转写说明:** clean mathematical typography

### F20. mathematical-expression · PDF p.581 · `medium`

$$
(n -1)
$$

- **原始转写:** `(n -1)`
- **英文上下文:** the first entry arbitrarily, after which we have (n -1)!
- **转写说明:** fragment, residual prose, or long multi-line expression

### F21. equation-or-identity · PDF p.581 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
(n_{n = 1} -1)!x_{n} =
```

- **原始转写:** `n=1(n -1)!xn=`
- **英文上下文:** \sum n=1 = -log(1 -x) = log(1 -x)-1.
- **转写说明:** expression appears truncated

### F22. equation-or-identity · PDF p.581 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
= -^{n =}\log^{1}(1 -x) = \log(1 -x)^{- 1} .
```

- **原始转写:** `= -n=log1(1 -x) = log(1 -x)-1.`
- **英文上下文:** n! n=1 Using the fundamental theorem, we get that the EGF of permutations is
- **转写说明:** clean mathematical typography

### F23. equation-or-identity · PDF p.581 · `high`

$$
b(n)_{n = 0}
$$

- **原始转写:** `n=0b(n)`
- **英文上下文:** ∞ \sum where b(n) (so-called Bell numbers) denotes the number of set partitions of an n-element set.
- **转写说明:** clean mathematical typography

### F24. equation-or-identity · PDF p.581 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
(\log(1 -x)^{- 1} ) = (1 -x)^{- 1} =
```

- **原始转写:** `(log(1 -x)-1) = (1 -x)-1=`
- **英文上下文:** \sum n! xn= n!xn,
- **转写说明:** expression appears truncated

### F25. equation-or-identity · PDF p.581 · `high`

$$
x_{n = 0}^{n} =_{n = 0}
$$

- **原始转写:** `n=0xn=n=0`
- **英文上下文:** n! exp(log(1 -x)-1) = (1 -x)-1= and voilà we have a beautiful new proof that the number of permutations on n objects is n!.
- **转写说明:** clean mathematical typography

### F26. mathematical-expression · PDF p.581 · `high`

$$
A, {A_{1},..., A_{r} }
$$

- **原始转写:** `A, {A1,..., Ar}`
- **英文上下文:** disjoint nonempty subsets of A, {A1,..., Ar}, such that
- **转写说明:** clean mathematical typography

### F27. mathematical-expression · PDF p.581 · `medium`

$$
{1, 2}
$$

- **原始转写:** `{1, 2}`
- **英文上下文:** partitions of the 2-element set {1, 2} are {{1}, {2}} and
- **转写说明:** fragment, residual prose, or long multi-line expression

### F28. mathematical-expression · PDF p.581 · `medium`

$$
{{1}, {2}}
$$

- **原始转写:** `{{1}, {2}}`
- **英文上下文:** partitions of the 2-element set {1, 2} are {{1}, {2}} and
- **转写说明:** fragment, residual prose, or long multi-line expression

### F29. mathematical-expression · PDF p.581 · `medium`

$$
{{1, 2}}.
$$

- **原始转写:** `{{1, 2}}.`
- **英文上下文:** the union of all the Ai equals A. For example, the set partitions of the 2-element set {1, 2} are {{1}, {2}} and The atomic objects in this example are nonempty sets. (We think of a set A as being the “trivial” partition of
- **转写说明:** fragment, residual prose, or long multi-line expression

### F30. mathematical-expression · PDF p.581 · `medium`

$$
{1,..., n}
$$

- **原始转写:** `{1,..., n}`
- **英文上下文:** {1,..., n} with exactly k cycles, which we shall denote
- **转写说明:** fragment, residual prose, or long multi-line expression

### F31. equation-or-identity · PDF p.581 · `high`

$$
c(n, k)\alpha _{k = 0}^{k}
$$

- **原始转写:** `k=0c(n, k)αk`
- **英文上下文:** by c(n, k). Here we are fixing n and letting k vary, so n the generating function is Cn(α) = we have to do to calculate this is go from naive count-
- **转写说明:** clean mathematical typography

### F32. equation-or-identity · PDF p.581 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
C_{n}(\alpha ) =
```

- **原始转写:** `Cn(α) =`
- **英文上下文:** the generating function is Cn(α) =
- **转写说明:** expression appears truncated

### F33. equation-or-identity · PDF p.581 · `high`

$$
a(0) = 0.
$$

- **原始转写:** `a(0) = 0.`
- **英文上下文:** Clearly, when n = 0 this cannot be done, so a(0) = 0.
- **转写说明:** clean mathematical typography

### F34. equation-or-identity · PDF p.581 · `high`

$$
n!x^{n} = e^{x} -1.
$$

- **原始转写:** `n!xn = ex -1.`
- **英文上下文:** ∞ \sum A(x) = 0 + n=1
- **转写说明:** clean mathematical typography

### F35. equation-or-identity · PDF p.581 · `high`

$$
A(x) = 0 +_{n = 1}
$$

- **原始转写:** `A(x) = 0 +n=1`
- **英文上下文:** \sum n!xn = ex -1. It follows immediately from the fundamental theorem that
- **转写说明:** clean mathematical typography

### F36. mathematical-expression · PDF p.581 · `high`

$$
(1-x)^{- 1}
$$

- **原始转写:** `(1-x)-1`
- **英文上下文:** is α log(1-x)-1, so the weighted EGF for permutations
- **转写说明:** clean mathematical typography

### F37. equation-or-identity · PDF p.581 · `high`

$$
b(n)_{n = 0}x^{n} = e^{e x - 1},
$$

- **原始转写:** `n=0b(n)xn= eex-1,`
- **英文上下文:** ∞ \sum an identity of Bell. Nowadays, with computer algebra systems, this can be used immediately to crank out the
- **转写说明:** clean mathematical typography

### F38. mathematical-expression · PDF p.581 · `high`

$$
(\alpha )_{n}
$$

- **原始转写:** `(α)n`
- **英文上下文:** ∞ \sum (1) exp(α · log(1 -x)-1) = (1 -x)-α=
- **转写说明:** clean mathematical typography

### F39. equation-or-identity · PDF p.581 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
(\alpha \cdot \log(1 -x)^{- 1} ) = (1 -x)^{- \alpha} =
```

- **原始转写:** `(α · log(1 -x)-1) = (1 -x)-α=`
- **英文上下文:** (α)n (1) n!xn, n=0
- **转写说明:** expression appears truncated

### F40. equation-or-identity · PDF p.581 · `high`

$$
(\alpha )_{n} = \alpha (\alpha + 1) \cdot \cdot \cdot (\alpha + n -1)
$$

- **原始转写:** `(α)n = α(α + 1) · · · (α + n -1)`
- **英文上下文:** n=0 where is the so-called rising factorial. We have therefore derived the far less trivial result that the number of
- **转写说明:** clean mathematical typography

### F41. mathematical-expression · PDF p.581 · `high`

$$
(\alpha )_{n}.
$$

- **原始转写:** `(α)n.`
- **英文上下文:** the coefficient of αkin (α)n.
- **转写说明:** clean mathematical typography

### F42. equation-or-identity · PDF p.581 · `high`

$$
z^{2} + \cos^{2}z = 1.
$$

- **原始转写:** `2z + cos2z = 1.`
- **英文上下文:** I used this technique to give a combinatorial proof of the Pythagorean theorem in the form The functions sin z and cos z are the weighted EGFs for increasing sequences of odd and even lengths, respec-
- **转写说明:** clean mathematical typography

### F43. mathematical-expression · PDF p.581 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
(-1)^{[}
```

- **原始转写:** `(-1)[`
- **英文上下文:** tively, with weight (-1)[length/2]. Hence the left-hand
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F44. inequality · PDF p.581 · `high`

$$
a_{1} < \cdot \cdot \cdot < a_{k},
$$

- **原始转写:** `a1 < · · · < ak,`
- **英文上下文:** side is the weighted EGF for ordered pairs of increasing sequences b1 < · · · < br,
- **转写说明:** clean mathematical typography

### F45. inequality · PDF p.581 · `high`

$$
b_{1} < \cdot \cdot \cdot < b_{r},
$$

- **原始转写:** `b1 < · · · < br,`
- **英文上下文:** sequences a1 < · · · < ak,
- **转写说明:** clean mathematical typography

### F46. mathematical-expression · PDF p.581 · `high`

$$
(n -1)!, \text{since} (a_{1}, a_{2},..., a_{n})
$$

- **原始转写:** `(n -1)!, since (a1, a2,..., an)`
- **英文上下文:** disjoint union of cycles, so the atomic objects are now cycles. How many n-cycles are there? The answer IV. Branches of Mathematics
- **转写说明:** clean mathematical typography

### F47. mathematical-expression · PDF p.582 · `high`

$$
{a_{1},..., a_{k}} \text{and} {b_{1},..., b_{r} }
$$

- **原始转写:** `{a1,..., ak} and {b1,..., br}`
- **英文上下文:** such that k and r have the same parity, the sets mers was Pólya’s initial motivation (see mathematics and chemistry [VII.1 §2.3]). of the two sets is {1, 2,..., k + r}. There is a killer
- **转写说明:** clean mathematical typography

### F48. mathematical-expression · PDF p.582 · `high`

$$
{1, 2,..., k + r}
$$

- **原始转写:** `{1, 2,..., k + r}`
- **英文上下文:** of the two sets is {1, 2,..., k + r}. There is a killer
- **转写说明:** clean mathematical typography

### F49. inequality · PDF p.582 · `high`

$$
a_{k} < b_{r}
$$

- **原始转写:** `ak < br`
- **英文上下文:** If ak < br then map the pair to
- **转写说明:** clean mathematical typography

### F50. inequality · PDF p.582 · `high`

$$
b_{1} < \cdot \cdot \cdot < b_{r - 1}.
$$

- **原始转写:** `b1 < · · · < br-1.`
- **英文上下文:** count these equivalence classes. But what is the equiva1 < · · · < ak < br, alence? The answer is that there is always a symmetry group [I.3 §2.1] involved, and it leads to a natural
- **转写说明:** clean mathematical typography

### F51. inequality · PDF p.582 · `high`

$$
a_{1} < \cdot \cdot \cdot < a_{k} < b_{r},
$$

- **原始转写:** `a1 < · · · < ak < br,`
- **英文上下文:** If ak < br then map the pair to count these equivalence classes. But what is the equivb1 < · · · < br-1. alence? The answer is that there is always a symme-
- **转写说明:** clean mathematical typography

### F52. inequality · PDF p.582 · `high`

$$
b_{1} < \cdot \cdot \cdot < b_{r} < a_{k}.
$$

- **原始转写:** `b1 < · · · < br < ak.`
- **英文上下文:** equivalence relation. Let the symmetry group be G, and a1 < · · · < ak-1, let the set of labeled objects be A. Then two objects a For example, the pair
- **转写说明:** clean mathematical typography

### F53. inequality · PDF p.582 · `high`

$$
a_{1} < \cdot \cdot \cdot < a_{k - 1},
$$

- **原始转写:** `a1 < · · · < ak-1,`
- **英文上下文:** and otherwise map it to equivalence relation. Let the symmetry group be G, and b1 < · · · < br < ak. let the set of labeled objects be A. Then two objects a
- **转写说明:** clean mathematical typography

### F54. equation-or-identity · PDF p.582 · `high`

$$
b = g(a)
$$

- **原始转写:** `b = g(a)`
- **英文上下文:** and b of A are regarded as equivalent if b = g(a) for
- **转写说明:** clean mathematical typography

### F55. equation-or-identity · PDF p.582 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
(-1)^{2} \cdot (-1)^{4} =
```

- **原始转写:** `(-1)2· (-1)4=`
- **英文上下文:** whose sign is (-1)2· (-1)4= 1, goes to the pair
- **转写说明:** expression appears truncated

### F56. equation-or-identity · PDF p.582 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
(-1)^{2} \cdot (-1)^{3} = -
```

- **原始转写:** `(-1)2· (-1)3= -`
- **英文上下文:** whose sign is (-1)2· (-1)3= -1 (and vice versa).
- **转写说明:** expression appears truncated

### F57. mathematical-expression · PDF p.582 · `high`

$$
a_{1} \cdot \cdot \cdot a_{n}
$$

- **原始转写:** `a1 · · · an`
- **英文上下文:** down permutations. A permutation of a1 · · · an is
- **转写说明:** clean mathematical typography

### F58. inequality · PDF p.582 · `high`

$$
a_{1} < a_{2} >
$$

- **原始转写:** `a1 < a2 >`
- **英文上下文:** called up-down (or sometimes zigzag) if a1 < a2 >
- **转写说明:** clean mathematical typography

### F59. inequality · PDF p.582 · `low`

$$
a_{3} < a_{4} > a_{5} < \cdot \cdot \cdot
$$

- **原始转写:** `a3 < a4 > a5 < · · ·`
- **英文上下文:** a3 < a4 > a5 < · · ·. Let an be the number of up-down
- **转写说明:** expression appears truncated

### F60. equation-or-identity · PDF p.582 · `high`

$$
a(n)_{n = 0}x^{n} = sec x + \tan x.
$$

- **原始转写:** `n=0a(n)xn= sec x + tan x.`
- **英文上下文:** ∞ \sum ilies. If instead we were to ask each person “How big This is equivalent to saying that
- **转写说明:** clean mathematical typography

### F61. equation-or-identity · PDF p.582 · `high`

$$
a(n) = 1 + \sin x.
$$

- **原始转写:** `a(n)= 1 + sin x.`
- **英文上下文:** \sum of that number, then the calculation would come out cos x · just right, since a family of size k would get a credit
- **转写说明:** clean mathematical typography

### F62. equation-or-identity · PDF p.582 · `high`

$$
x \cdot _{n = 0}
$$

- **原始转写:** `x ·n=0`
- **英文上下文:** xn = 1 + sin x. of 1/k for each of its members, and would therefore Can you find the appropriate set and the killer involu-
- **转写说明:** clean mathematical typography


## 定理、命题与理论陈述

### T1. 定理 · PDF p.580-582 · `high`

**中文导读：** 这是“Exponential Generating Functions”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Summing from k = 0 to k = ∞ we get the “fundamental theorem of exponential generating functions.” If B is a labeled combinatorial family that can be viewed as sets of “connected components” that belong to a combinatorial family A, then EGF (B) = exp [EGF (A)].

### T2. 定理 · PDF p.580-582 · `high`

**中文导读：** 这是“Exponential Generating Functions”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> This useful theorem was part of the physics folklore for many years, and was also implicit in many older combinatorial proofs.

### T3. 定理 · PDF p.580-582 · `high`

**中文导读：** 这是“Exponential Generating Functions”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> A(x) = 0 + n = 1 It follows immediately from the fundamental theorem that ∞ ∑ b(n) x n = e e x - 1, n! n = 0 an identity of Bell.

### T4. 公式性陈述 · PDF p.580-582 · `medium`

**中文导读：** 这是“Exponential Generating Functions”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> How about an EGF-style proof of Levi Ben Gerson’s celebrated formula for the number of permutations on n objects, n!

### T5. 定理 · PDF p.580-582 · `high`

**中文导读：** 这是“Exponential Generating Functions”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Using the fundamental theorem, we get that the EGF of permutations is ∞ ∞ ∑ ∑ n! exp (log (1 - x) - 1) = (1 - x) - 1 = x n = n! x n, n = 0 n = 0 and voilà we have a beautiful new proof that the number of permutations on n objects is n!.

### T6. 定理 · PDF p.580-582 · `high`

**中文导读：** 这是“Exponential Generating Functions”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> The fundamental theorem of exponential generating functions carries over word-forword to weighted counting.

### T7. 定理 · PDF p.580-582 · `high`

**中文导读：** 这是“Exponential Generating Functions”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> About ten years ago (Ehrenpreis and Zeilberger 1994) I used this technique to give a combinatorial proof of the Pythagorean theorem in the form sin 2 z + cos 2 z = 1.


## 数学概念清单

- **ordinary generating func — ordinary generating func-** · PDF p.580
- **tions — tions** · PDF p.580
- **集合 — sets** · PDF p.580
- **exponential generating — exponential generating** · PDF p.580
- **函数 — function** · PDF p.580
- **irreducible — irreducible** · PDF p.580
- **école — école** · PDF p.581
- **Québecoise — Québecoise** · PDF p.581
- **frères — frères** · PDF p.581
- **集合 partition — set partition** · PDF p.581
- **nonempty — nonempty** · PDF p.581
- **nonempty 集合 — nonempty sets** · PDF p.581
- **recurrences — recurrences** · PDF p.581
- **cycles — cycles** · PDF p.581
- **朴素 — naive** · PDF p.581
- **weighted — weighted** · PDF p.581
- **rising factorial — rising factorial** · PDF p.581
- **increasing sequences — increasing sequences** · PDF p.581
- **unlabeled — unlabeled** · PDF p.582
- **labeled — labeled** · PDF p.582
- **equivalent — equivalent** · PDF p.582
- **orbits — orbits** · PDF p.582
- **up — up-** · PDF p.582
- **down — down** · PDF p.582
- **zigzag — zigzag** · PDF p.582

## 展开的原书交叉引用

本条目没有检测到显式方括号交叉引用。

## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
