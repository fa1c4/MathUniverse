---
id: section-application-information-transmission-3-the-existence-of-good-encoding-and-decoding-func-7e6f290
lang: cn
name: 良好编解码函数的存在性
name_other: The Existence of Good Encoding and Decoding Functions
name_cn: 良好编解码函数的存在性
name_en: The Existence of Good Encoding and Decoding Functions
kind: section
kind_label: 原文章节
branch: applications
branch_name: 跨学科应用
summary: 本节围绕“良好编解码函数的存在性”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“可靠信息传输”以及跨学科应用知识体系中的位置。
summary_cn: 本节围绕“良好编解码函数的存在性”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“可靠信息传输”以及跨学科应用知识体系中的位置。
summary_en: Within “Reliable Transmission of Information,” this section develops the topic's definitions, questions, examples,
  and conceptual relationships for “The Existence of Good Encoding and Decoding Functions.” It is indexed as part of Applications
  & Interdisciplinary Mathematics and connected to the source hierarchy and every explicit cross-reference detected in the
  book.
intuition: ''
objects:
- Hamming distance
- 解码
- codewords
- Shannon capacity
- Ham
- radius的ming ball
- 关于
- entropy 函数
- Reed-Solomon 码
- 会
key_ideas: []
questions:
- 现实系统如何建模？
- 模型的假设和误差是什么？
- 数学结构如何产生可操作结论？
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
- 解码
- codewords
- Shannon capacity
- Ham
- radius的ming ball
- 关于
- entropy 函数
- Reed-Solomon 码
- 会
source_synopsis_en: ''
outline: []
parent: application-information-transmission
parent_article: application-information-transmission
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: cb7f3b6fa2e2f177a787be5305198f84bd21b03f57c45155b455a83aa3f9846b
source_character_count: 11010
content_path: cn/applications/section-application-information-transmission-3-the-existence-of-good-encoding-and-decoding-func-7e6f290.md
relations:
- target: application-information-transmission
  type: belongs_to
  label: 归属
  note: “良好编解码函数的存在性”是“可靠信息传输”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: concept-gamma-function
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“良好编解码函数的存在性”显式引用“伽马函数（III.31）”，聚合 1 次。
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
  label: 书内交叉引用
  note: 原书从“良好编解码函数的存在性”显式引用“Probabilistic Combinatorics（IV.19 §3）”，聚合 1 次。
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
  label: 书内交叉引用
  note: 原书从“良好编解码函数的存在性”显式引用“Random Variables, Mean, and Variance（III.71 §4）”，聚合 1 次。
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

# 良好编解码函数的存在性

> English: **The Existence of Good Encoding and Decoding Functions**

## 概览

本节围绕“良好编解码函数的存在性”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“可靠信息传输”以及跨学科应用知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**跨学科应用**
- 原书位置：**VII.6 §3**
- 书中页码：**881**
- PDF 页码：**904**
- 作者：**Madhu Sudan**
- 所属文章：**可靠信息传输** / Reliable Transmission of Information

## 核心问题

- 现实系统如何建模？
- 模型的假设和误差是什么？
- 数学结构如何产生可操作结论？

## 直接联系

- **归属** → **可靠信息传输**：“良好编解码函数的存在性”是“可靠信息传输”之下的原文章节节点。
- **书内交叉引用** → **伽马函数**：原书在“良好编解码函数的存在性”中显式指向“伽马函数”（聚合 1 次）。
- **书内交叉引用** → **概率组合学**：原书在“良好编解码函数的存在性”中显式指向“概率组合学”（聚合 1 次）。
- **书内交叉引用** → **随机变量、均值与方差**：原书在“良好编解码函数的存在性”中显式指向“随机变量、均值与方差”（聚合 1 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# The Existence of Good Encoding and Decoding Functions：完整数学理论卡

> English: **The Existence of Good Encoding and Decoding Functions**

## 来源与覆盖

- **原书位置:** VII.6 §3
- **数学分支:** applications
- **定义陈述:** 5
- **理论陈述:** 6
- **公式:** 47
- **概念标记:** 10
- **显式引用:** 3

## 严谨定义与定义性陈述

### D1. codewords

- **英文术语:** codewords
- **证据位置:** PDF p.904-906; confidence `medium`

**中文结构化表述：** “codewords”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> The possible encoded messages are called codewords : that is, a codeword is a string of length n that arises as E(m) for some message m ∈ Σ k.

### D2. Hamming distance

- **英文术语:** Hamming distance
- **证据位置:** PDF p.904-906; confidence `high`

**中文结构化表述：** “Hamming distance”按英文陈述中的等式、集合或公理条件定义。

**原文严谨表述：**

> Given an alphabet Σ and two strings x = (x 1, x 2,..., x n) and y = (y 1, y 2,..., y n) belonging to Σ n, the Hamming distance between x and y is defined to be the number of coordinates i for which x i ̸= y i.

### D3. Shannon capacity

- **英文术语:** Shannon capacity
- **证据位置:** PDF p.904-906; confidence `medium`

**中文结构化表述：** “Shannon capacity”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> Because of this result, the constant C is known as the Shannon capacity of the channel.

### D4. entropy 函数

- **英文术语:** entropy function
- **证据位置:** PDF p.904-906; confidence `high`

**中文结构化表述：** 原文将该对象命名为“entropy 函数”；严格条件见英文陈述。

**原文严谨表述：**

> (Note that H(α) is positive, because α and 1 - α are less than 1 and therefore have negative logarithms.) The function H is called the entropy function.

### D5. Definition 5

- **英文术语:** Definition 5
- **证据位置:** PDF p.904-906; confidence `medium`

**中文结构化表述：** 的充要条件为：the rate of the channel is less than its capacity。

**原文严谨表述：**

> For a wide variety of channels, and for a wide variety of models of (probabilistic) error, his theory pins down the capacity of the channel and shows that reliable communication is possible if and only if the rate of the channel is less than its capacity.


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. equation-or-identity · PDF p.904 · `high`

$$
x = (x_{1}, x_{2},..., x_{n}) \text{and} y = (y_{1}, y_{2},..., y_{n})
$$

- **原始转写:** `x = (x1, x2,..., xn) and y = (y1, y2,..., yn)`
- **英文上下文:** natural in this context. Given an alphabet Σ and two and Decoding Functions belonging to Σn, the Hamming distance between x and In this section we will describe results that demonstrate
- **转写说明:** clean mathematical typography

### F2. definition · PDF p.904 · `high`

$$
x_{i} \ne y_{i}
$$

- **原始转写:** `xi ̸= yi`
- **英文上下文:** y is defined to be the number of coordinates i for the existence of encoding and decoding functions that describe these results, first proved by Shannon, it will the third and sixth places and are identical otherwise,
- **转写说明:** clean mathematical typography

### F3. definition · PDF p.904 · `medium`

$$
let n = 6. The strings abccad \text{and} \Sigma = { abdcaba, b, c, d} \text{and}
$$

- **原始转写:** `let n = 6. The strings abccad and Σ = {abdcaba, b, c, d} and`
- **英文上下文:** y is defined to be the number of coordinates i for the existence of encoding and decoding functions that describe these results, first proved by Shannon, it will the third and sixth places and are identical otherwise,
- **转写说明:** fragment, residual prose, or long multi-line expression

### F4. probability · PDF p.904 · `high`

$$
m \in \Sigma ^{k}.
$$

- **原始转写:** `m ∈Σk.`
- **英文上下文:** sage m′. It is a good exercise in basic probability to that is, a codeword is a string of length n that arises as see that such a choice almost always leads to a code 2, this prob-
- **转写说明:** clean mathematical typography

### F5. probability · PDF p.904 · `medium`

$$
E(m)
$$

- **原始转写:** `E(m)`
- **英文上下文:** sage m′. It is a good exercise in basic probability to that is, a codeword is a string of length n that arises as see that such a choice almost always leads to a code 2, this prob-
- **转写说明:** fragment, residual prose, or long multi-line expression

### F6. probability · PDF p.905 · `high`

$$
(p + ϵ)n
$$

- **原始转写:** `(p + ϵ)n`
- **英文上下文:** probability that the number of errors exceeds (p + ϵ)n
- **转写说明:** clean mathematical typography

### F7. probability · PDF p.905 · `high`

$$
.^{- cϵ 2 n}
$$

- **原始转写:** `-cϵ2n.`
- **英文上下文:** Claim. There exists a constant c > 0 such that the probability that the number of errors exceeds (p + ϵ)n The same can be said of the probability that the number of errors is less than (p -ϵ)n, but we shall not use
- **转写说明:** clean mathematical typography

### F8. mathematical-expression · PDF p.905 · `medium`

$$
(p -ϵ)n
$$

- **原始转写:** `(p -ϵ)n`
- **英文上下文:** ber of errors is less than (p -ϵ)n, but we shall not use
- **转写说明:** fragment, residual prose, or long multi-line expression

### F9. mathematical-expression · PDF p.905 · `high`

$$
-cϵ^{2}n
$$

- **原始转写:** `-cϵ2n`
- **英文上下文:** When n is large, 2-cϵ2nis extremely small, so the
- **转写说明:** clean mathematical typography

### F10. mathematical-expression · PDF p.905 · `high`

$$
(p + ϵ)n.
$$

- **原始转写:** `(p + ϵ)n.`
- **英文上下文:** number of errors is almost certainly at most (p + ϵ)n.
- **转写说明:** clean mathematical typography

### F11. mathematical-expression · PDF p.905 · `medium`

$$
\Sigma -SC(p)
$$

- **原始转写:** `Σ-SC(p)`
- **英文上下文:** have resulted in this sequence. For the model Σ-SC(p)
- **转写说明:** fragment, residual prose, or long multi-line expression

### F12. inequality · PDF p.905 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
p < 1 -1/|\Sigma |
```

- **原始转写:** `p < 1 -1/|Σ|`
- **英文上下文:** with p < 1 -1/|Σ|, it is easily verified that this will be
- **转写说明:** clean mathematical typography

### F13. mathematical-expression · PDF p.905 · `high`

$$
E(m^{\\text{prime}})
$$

- **原始转写:** `E(m′)`
- **英文上下文:** ming distance from y will almost certainly choose E(m), provided that there is no message m′such that The second idea, which allows us to say that this will almost certainly be the case, is that “Hamming balls are
- **转写说明:** clean mathematical typography

### F14. mathematical-expression · PDF p.905 · `high`

$$
y than (p + ϵ)n.
$$

- **原始转写:** `y than (p + ϵ)n.`
- **英文上下文:** ming distance from y will almost certainly choose E(m), provided that there is no message m′such that The second idea, which allows us to say that this will almost certainly be the case, is that “Hamming balls are
- **转写说明:** clean mathematical typography

### F15. mathematical-expression · PDF p.905 · `high`

$$
E(m^{\\text{prime}}),
$$

- **原始转写:** `E(m′),`
- **英文上下文:** imum distance is attained by both E(m) and E(m′),
- **转写说明:** clean mathematical typography

### F16. mathematical-expression · PDF p.905 · `high`

$$
{0, 1}^{n}
$$

- **原始转写:** `{0, 1}n`
- **英文上下文:** small.” Let z be a sequence in {0, 1}n. Then the Ham-
- **转写说明:** clean mathematical typography

### F17. mathematical-expression · PDF p.905 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
+ \cdot \cdot \cdot +
```

- **原始转写:** `+ · · · +`
- **英文上下文:** + r If r = αn and α <1
- **转写说明:** expression appears truncated

### F18. inequality · PDF p.905 · `high`

$$
r = \alpha n \text{and} \alpha <^{1}
$$

- **原始转写:** `r = αn and α <1`
- **英文上下文:** + · · · + r 2, then this number is at most a
- **转写说明:** clean mathematical typography

### F19. equation-or-identity · PDF p.905 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
=1 -\alpha
```

- **原始转写:** `=1 -α`
- **英文上下文:**, because each term is at least r n -r
- **转写说明:** clean mathematical typography

### F20. mathematical-expression · PDF p.905 · `medium`

$$
n -r
$$

- **原始转写:** `n -r`
- **英文上下文:** r =1 -α α
- **转写说明:** fragment, residual prose, or long multi-line expression

### F21. mathematical-expression · PDF p.905 · `medium`

$$
{0, 1}
$$

- **原始转写:** `{0, 1}`
- **英文上下文:** case of the binary alphabet {0, 1}. In this case we are
- **转写说明:** fragment, residual prose, or long multi-line expression

### F22. mathematical-expression · PDF p.905 · `medium`

$$
r!(n -r)!.
$$

- **原始转写:** `r!(n -r)!.`
- **英文上下文:** n n! = r
- **转写说明:** fragment, residual prose, or long multi-line expression

### F23. mathematical-expression · PDF p.905 · `high`

$$
{0, 1}^{n},
$$

- **原始转写:** `{0, 1}n,`
- **英文上下文:** choosing a random function E from {0, 1}kto {0, 1}n,
- **转写说明:** clean mathematical typography

### F24. mathematical-expression · PDF p.905 · `high`

$$
{0, 1}^{k}
$$

- **原始转写:** `{0, 1}k`
- **英文上下文:** choosing a random function E from {0, 1}kto {0, 1}n,
- **转写说明:** clean mathematical typography

### F25. equation-or-identity · PDF p.905 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
= (n/
```

- **原始转写:** `= (n/`
- **英文上下文:** approximation n! = (n/e)n, then we find that this is
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F26. equation-or-identity · PDF p.905 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
(H(\alpha )1/\alpha (1 = - -\alpha ))\alpha \log^{n}, which is 2_{2} \alpha -(1 -^{H(\alpha )n}\alpha ) \log, where_{2}(1 -\alpha ).
```

- **原始转写:** `(H(α)1/α(1 = - -α))α logn, which is 22 α -(1 -H(α)nα) log, where2(1 -α).`
- **英文上下文:** If we now use stirling’s formula [III.31] or the looser approximation n! = (n/e)n, then we find that this is (Note that H(α) is positive, because α and 1-α are less than 1 and therefore have negative logarithms.) The
- **转写说明:** clean mathematical typography

### F27. mathematical-expression · PDF p.905 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
[0,^{1}
```

- **原始转写:** `[0,1`
- **英文上下文:** uous and strictly increasing on the interval [0,1
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F28. inequality · PDF p.905 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
)_{2} = 1. So, if \alpha < 1
```

- **原始转写:** `2) = 1. So, if α < 1`
- **英文上下文:** 2] with H(0) = 0 and H(1 2, then H(α) < 1, and therefore 2H(α)nis exponentially smaller than 2n:
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F29. equation-or-identity · PDF p.905 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
H(0) = 0 and H(^{1}
```

- **原始转写:** `H(0) = 0 and H(1`
- **英文上下文:** uous and strictly increasing on the interval [0,1 2] with 2) = 1. So, if α < 1 2, then H(α) < 1,
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F30. inequality · PDF p.905 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
, then_{2} H(\alpha ) < 1,
```

- **原始转写:** `2, then H(α) < 1,`
- **英文上下文:** H(0) = 0 and H(1 2) = 1. So, if α < 1 and therefore 2H(α)nis exponentially smaller than 2n: this is what is meant by saying that the Hamming ball
- **转写说明:** clean mathematical typography

### F31. inequality · PDF p.906 · `high`

$$
p + ϵ <
$$

- **原始转写:** `p + ϵ <`
- **英文上下文:** Reliable Transmission of Information 2. Then the probability that a single randomly chosen sequence E(m′) lies Let us now turn to the task of designing encoding
- **转写说明:** clean mathematical typography

### F32. mathematical-expression · PDF p.906 · `high`

$$
2^{H(p + 2 ϵ)n - n}
$$

- **原始转写:** `H(p+2ϵ)n2-n`
- **英文上下文:** at most 2H(p+2ϵ)n2-n. (The 2ϵ is to compensate for
- **转写说明:** clean mathematical typography

### F33. mathematical-expression · PDF p.906 · `high`

$$
2^{k H(p + 2 ϵ)n} 2^{- n}
$$

- **原始转写:** `k2H(p+2ϵ)n2-n`
- **英文上下文:** lies in the ball is at most 2k2H(p+2ϵ)n2-n. Therefore, if
- **转写说明:** clean mathematical typography

### F34. inequality · PDF p.906 · `high`

$$
k \le n(1 -H(p + 2ϵ) -ϵ)
$$

- **原始转写:** `k ⩽n(1 -H(p + 2ϵ) -ϵ)`
- **英文上下文:** lies in the ball is at most 2k2H(p+2ϵ)n2-n. Therefore, if of expanding graphs [III.24], but we will not describe that here. 2-ϵn, which is exponentially small.
- **转写说明:** clean mathematical typography

### F35. mathematical-expression · PDF p.906 · `high`

$$
2^{- ϵn}
$$

- **原始转写:** `2-ϵn`
- **英文上下文:** 2-ϵn, which is exponentially small.
- **转写说明:** clean mathematical typography

### F36. mathematical-expression · PDF p.906 · `high`

$$
E : \Sigma ^{k} \to \Sigma ^{n}
$$

- **原始转写:** `E : Σk→Σn`
- **英文上下文:** ing function E : Σk→Σn, where Σ is a finite field
- **转写说明:** clean mathematical typography

### F37. inequality · PDF p.906 · `high`

$$
p <^{1}
$$

- **原始转写:** `p <1`
- **英文上下文:** ptfor a prime p and a positive integer t.) These codes of the binary symmetric channel is always positive if were introduced by Reed and Solomon (1960) and have 2.
- **转写说明:** clean mathematical typography

### F38. equation-or-identity · PDF p.906 · `high`

$$
m = (m_{0}, m_{1},..., m_{k - 1} ) \in \Sigma ^{k}
$$

- **原始转写:** `m = (m0, m1,..., mk-1) ∈Σk`
- **英文上下文:** of n distinct field elements α1,..., αn wide variety of channels, and for a wide variety of models of (probabilistic) error, his theory pins down the ciate with the message the polynomial M(x) = m0 +
- **转写说明:** clean mathematical typography

### F39. equation-or-identity · PDF p.906 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
M(x) = m_{0} +
```

- **原始转写:** `M(x) = m0 +`
- **英文上下文:** ciate with the message the polynomial M(x) = m0 +
- **转写说明:** expression appears truncated

### F40. mathematical-expression · PDF p.906 · `high`

$$
m_{1}x + \cdot \cdot \cdot + m_{k - 1} x^{k - 1}
$$

- **原始转写:** `m1x + · · · + mk-1xk-1`
- **英文上下文:** ciate with the message the polynomial M(x) = m0 + capacity of the channel and shows that reliable comchannel is less than its capacity. Shannon’s proof is other words, to encode a sequence m, you treat the
- **转写说明:** clean mathematical typography

### F41. equation-or-identity · PDF p.906 · `high`

$$
E(m) = M(\alpha _{1}), M(\alpha _{2}),..., M(\alpha _{n})
$$

- **原始转写:** `E(m) = M(α1), M(α2),..., M(αn)`
- **英文上下文:** ciate with the message the polynomial M(x) = m0 + capacity of the channel and shows that reliable comchannel is less than its capacity. Shannon’s proof is other words, to encode a sequence m, you treat the
- **转写说明:** clean mathematical typography

### F42. mathematical-expression · PDF p.906 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
E : {0, 1}^{k} \to
```

- **原始转写:** `E : {0, 1}k→`
- **英文上下文:** can consider every encoding function E : {0, 1}k→
- **转写说明:** clean mathematical typography

### F43. mathematical-expression · PDF p.906 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
\alpha ^{3} -\alpha ^{2} + 5\alpha +
```

- **原始转写:** `α3-α2+ 5α +`
- **英文上下文:** out 3α3-α2+ 5α + 4, you start with 3, multiply by
- **转写说明:** expression appears truncated

### F44. mathematical-expression · PDF p.906 · `high`

$$
M_{1}(x)
$$

- **原始转写:** `M1(x)`
- **英文上下文:** tance of at least n -(k -1). To see this, let M1(x) and
- **转写说明:** clean mathematical typography

### F45. mathematical-expression · PDF p.906 · `medium`

$$
n -(k -1)
$$

- **原始转写:** `n -(k -1)`
- **英文上下文:** tance of at least n -(k -1). To see this, let M1(x) and
- **转写说明:** fragment, residual prose, or long multi-line expression

### F46. mathematical-expression · PDF p.906 · `high`

$$
M_{2}(x)
$$

- **原始转写:** `M2(x)`
- **英文上下文:** M2(x) be the polynomials associated with m1 and m2.
- **转写说明:** clean mathematical typography

### F47. equation-or-identity · PDF p.906 · `high`

$$
p(x) = M_{1}(x) -M_{2}(x)
$$

- **原始转写:** `p(x) = M1(x) -M2(x)`
- **英文上下文:** tion of errors, and to do both of these with efficient algorithms. Efficient Encoding and Decoding Codes for Large Alphabets Using Algebra
- **转写说明:** clean mathematical typography


## 定理、命题与理论陈述

### T1. 理论陈述 · PDF p.904-906 · `high`

**中文导读：** 这是“The Existence of Good Encoding and Decoding Functions”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> The first idea is a precise form of the law of large numbers [III.71 §4].

### T2. 公式性陈述 · PDF p.904-906 · `medium`

**中文导读：** 这是“The Existence of Good Encoding and Decoding Functions”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> (n - r)!. = r If we now use stirling’s formula [III.31] or the looser approximation n! = (n/ e) n, then we find that this is about (1 /α(1 - α)) n, which is 2 H(α)n, where H(α) = - α log 2 α - (1 - α) log 2 (1 - α).

### T3. 定理 · PDF p.904-906 · `high`

**中文导读：** 这是“The Existence of Good Encoding and Decoding Functions”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Shannon’s theorem and proof are significantly more general than the above example demonstrates.

### T4. 理论陈述 · PDF p.904-906 · `medium`

**中文导读：** 这是“The Existence of Good Encoding and Decoding Functions”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> For a wide variety of channels, and for a wide variety of models of (probabilistic) error, his theory pins down the capacity of the channel and shows that reliable communication is possible if and only if the rate of the channel is less than its capacity.

### T5. 定理 · PDF p.904-906 · `high`

**中文导读：** 这是“The Existence of Good Encoding and Decoding Functions”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Finally, the decoding algorithm seems to involve a brute-force search for the nearest codeword, a problem which seems to be the most serious obstacle to obtaining a computationally efficient version of Shannon’s theorem that can be used in practice.

### T6. 定理 · PDF p.904-906 · `high`

**中文导读：** 这是“The Existence of Good Encoding and Decoding Functions”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> What the theorem definitely does give us is a significant insight into the limitations and potential utility of the communication channel.


## 数学概念清单

- **Hamming distance — Hamming distance** · PDF p.904
- **解码 — decoding** · PDF p.904
- **codewords — codewords** · PDF p.904
- **Shannon capacity — Shannon capacity** · PDF p.905
- **Ham — Ham-** · PDF p.905
- **radius的ming ball — ming ball of radius** · PDF p.905
- **关于 — about** · PDF p.905
- **entropy 函数 — entropy function** · PDF p.905
- **Reed-Solomon 码 — Reed-Solomon codes** · PDF p.906
- **会 — does** · PDF p.906

## 展开的原书交叉引用

### R1. 伽马函数 (III.31)

- **对应英文:** The Gamma Function
- **图谱节点:** `concept-gamma-function`
- **出现次数:** 1
- **证据 PDF 页:** 905
> 原文在 PDF 第 905 页显式引用“伽马函数（III.31）”。

### R2. Random Variables, Mean, and Variance (III.71 §4)

- **对应英文:** Random Variables, Mean, and Variance
- **图谱节点:** `section-concept-probability-distributions-4-random-variables-mean-and-variance-b470cd0`
- **出现次数:** 1
- **证据 PDF 页:** 905
> 原文在 PDF 第 905 页显式引用“Random Variables, Mean, and Variance（III.71 §4）”。

### R3. Probabilistic Combinatorics (IV.19 §3)

- **对应英文:** Probabilistic Combinatorics
- **图谱节点:** `section-field-extremal-combinatorics-3-probabilistic-combinatorics-234d8d1`
- **出现次数:** 1
- **证据 PDF 页:** 904
> 原文在 PDF 第 904 页显式引用“Probabilistic Combinatorics（IV.19 §3）”。


## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
