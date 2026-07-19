---
id: section-article-i-4-the-general-goals-of-mathematical-research-6-2-estimates-0186e44
lang: cn
name: 估计
name_other: Estimates
name_cn: 估计
name_en: Estimates
kind: section
kind_label: 原文章节
branch: foundations
branch_name: 基础、逻辑与集合
summary: 本节围绕“估计”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“数学研究的一般目标”以及基础、逻辑与集合知识体系中的位置。
summary_cn: 本节围绕“估计”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“数学研究的一般目标”以及基础、逻辑与集合知识体系中的位置。
summary_en: Within “The General Goals of Mathematical Research,” this section develops the topic's definitions, questions,
  examples, and conceptual relationships for “Estimates.” It is indexed as part of Foundations, Logic & Set Theory and connected
  to the source hierarchy and every explicit cross-reference detected in the book.
intuition: ''
objects:
- 估计
- approximately
- 二
- lower 约束
- upper 约束
- roughly
- error
- logarithmic integral
- self-avoiding walk
key_ideas: []
questions:
- 哪些命题能够被证明？
- 公理之间是否相容或独立？
- 无限对象应如何组织？
section: I.4 §6.2
book_page: 62
book_page_end: 63
pdf_page: 85
pdf_page_end: 86
author: null
status: null
status_cn: null
status_en: null
level: 4
value: 1.9200000000000002
color: '#a78bfa'
keywords:
- 估计
- Estimates
- I.4 §6.2
- 数学研究的一般目标
- The General Goals of Mathematical Research
- approximately
- 二
- lower 约束
- upper 约束
- roughly
- error
- logarithmic integral
- self-avoiding walk
source_synopsis_en: ''
outline: []
parent: section-article-i-4-the-general-goals-of-mathematical-research-6-counting-and-measuring-db69146
parent_article: overview-research-goals
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: 02bd2550d7005e13a72da6ca2026c8578910fcfee2eaae6a115ca30729d5549a
source_character_count: 5146
content_path: cn/foundations/section-article-i-4-the-general-goals-of-mathematical-research-6-2-estimates-0186e44.md
relations:
- target: section-article-i-4-the-general-goals-of-mathematical-research-6-counting-and-measuring-db69146
  type: belongs_to
  label: 归属
  note: “估计”是“计数与测量”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: field-analytic-number-theory
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“估计”显式引用“解析数论（IV.2）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 86
  count: 1
  evidence_en:
  - find ourselves in the area known as analytic number theory [IV.2], a branch of mathematics with many fascinating results.
    In particular, the famous prime num-
- target: result-pnt-rh
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“估计”显式引用“素数定理与黎曼猜想（V.26）”，聚合 2 次。
  directed: true
  weight: 0.48
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 86
  count: 2
  evidence_en:
  - cinating results. In particular, the famous prime number theorem [V.26], proved by hadamard [VI.65] and de la vallée poussin
    [VI.67] at the end of the nine-
  - How accurate is this estimate? Nobody knows, but the riemann hypothesis [V.26], perhaps the most famous unsolved problem
    in mathematics, is equiva-
math_content_version: 0.5.0
source_catalog_id: section-article-i-4-the-general-goals-of-mathematical-research-6-2-estimates-0186e44
definition_count: 2
theory_statement_count: 5
formula_count: 16
concept_marker_count: 9
expanded_reference_count: 2
formula_confidence:
  high: 9
  medium: 3
  low: 4
---

# 估计

> English: **Estimates**

## 概览

本节围绕“估计”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“数学研究的一般目标”以及基础、逻辑与集合知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**基础、逻辑与集合**
- 原书位置：**I.4 §6.2**
- 书中页码：**62**
- PDF 页码：**85**
- 所属文章：**数学研究的一般目标** / The General Goals of Mathematical Research

## 核心问题

- 哪些命题能够被证明？
- 公理之间是否相容或独立？
- 无限对象应如何组织？

## 直接联系

- **归属** → **计数与测量**：“估计”是“计数与测量”之下的原文章节节点。
- **书内交叉引用** → **解析数论**：原书在“估计”中显式指向“解析数论”（聚合 1 次）。
- **书内交叉引用** → **素数定理与黎曼猜想**：原书在“估计”中显式指向“素数定理与黎曼猜想”（聚合 2 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# Estimates：完整数学理论卡

> English: **Estimates**

## 来源与覆盖

- **原书位置:** I.4 §6.2
- **数学分支:** foundations
- **定义陈述:** 2
- **理论陈述:** 5
- **公式:** 16
- **概念标记:** 9
- **显式引用:** 2

## 严谨定义与定义性陈述

### D1. lower 约束

- **英文术语:** lower bound
- **证据位置:** PDF p.85-86; confidence `medium`

**中文结构化表述：** “lower 约束”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> If we succeed, then we call L a lower bound for t and U an upper bound.

### D2. logarithmic integral

- **英文术语:** logarithmic integral
- **证据位置:** PDF p.85-86; confidence `medium`

**中文结构化表述：** “logarithmic integral”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> This would n suggest that π(n) should be about 0 d t/ log t, a function of n that is known as the logarithmic integral of n, or li (n).


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. inequality · PDF p.85 · `high`

$$
L(n) \le t(n) \le U(n)
$$

- **原始转写:** `L(n) ⩽t(n) ⩽U(n)`
- **英文上下文:** approximately equal to t(n). If even that is too hard, one can try to find two easily calculated functions L we succeed, then we call L a lower bound for t and U an upper bound. Here are a few examples of quanti-
- **转写说明:** clean mathematical typography

### F2. mathematical-expression · PDF p.86 · `medium`

$$
(0, 0)
$$

- **原始转写:** `(0, 0)`
- **英文上下文:** length n that start at (0, 0). There is no known formula
- **转写说明:** fragment, residual prose, or long multi-line expression

### F3. equation-or-identity · PDF p.86 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
\pi (20) =
```

- **原始转写:** `π(20) =`
- **英文上下文:** exactly: for example, π(20) = 8 since the primes less
- **转写说明:** expression appears truncated

### F4. limit · PDF p.86 · `high`

$$
S(n)^{1 /n}
$$

- **原始转写:** `S(n)1/n`
- **英文上下文:** easy to prove that S(n)1/nconverges to a limit c. The
- **转写说明:** clean mathematical typography

### F5. inequality · PDF p.86 · `high`

$$
a^{2} + b^{2} \le t^{2}
$$

- **原始转写:** `a2+ b2⩽t2`
- **英文上下文:** (a, b) of integers such that a2+ b2⩽t2. A circle of
- **转写说明:** clean mathematical typography

### F6. mathematical-expression · PDF p.86 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
|C(t) -\pi t^{2}|
```

- **原始转写:** `|C(t) -πt2|`
- **英文上下文:** teenth century, states that π(n) is approximately equal To make this question more precise, let us set ϵ(t) to to n/ log n, in the sense that the ratio of π(n) to n/ log n converges to 1 as n tends to infinity.
- **转写说明:** clean mathematical typography

### F7. mathematical-expression · PDF p.86 · `medium`

$$
ϵ(t)
$$

- **原始转写:** `ϵ(t)`
- **英文上下文:** teenth century, states that π(n) is approximately equal To make this question more precise, let us set ϵ(t) to to n/ log n, in the sense that the ratio of π(n) to n/ log n converges to 1 as n tends to infinity.
- **转写说明:** fragment, residual prose, or long multi-line expression

### F8. mathematical-expression · PDF p.86 · `high`

$$
d_{0}t/ \log t
$$

- **原始转写:** `0dt/ log t`
- **英文上下文:** n suggest that π(n) should be about was proved by Huxley in 2003 (the latest in a long line tion of n that is known as the logarithmic integral of n,
- **转写说明:** clean mathematical typography

### F9. mathematical-expression · PDF p.86 · `medium`

$$
(n).
$$

- **原始转写:** `(n).`
- **英文上下文:** of successive improvements), is that ϵ(t) is at most At131/208(log t)2.26for some constant A. How accurate is this estimate? Nobody knows, but the riemann hypothesis [V.26], perhaps the most
- **转写说明:** fragment, residual prose, or long multi-line expression

### F10. mathematical-expression · PDF p.86 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
t)^{2 . 26}
```

- **原始转写:** `t)2.26`
- **英文上下文:** At131/208(log t)2.26for some constant A.
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F11. mathematical-expression · PDF p.86 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
At^{131 / 208} (
```

- **原始转写:** `At131/208(`
- **英文上下文:** At131/208(log t)2.26for some constant A.
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F12. mathematical-expression · PDF p.86 · `high`

$$
(a_{0}, b_{0}),(a_{1}, b_{1}),(a_{2}, b_{2}),...,
$$

- **原始转写:** `(a0, b0),(a1, b1),(a2, b2),...,`
- **英文上下文:** (ii) A self-avoiding walk of length n in the plane to know not just how large the set is, but also what a typical object in the set looks like. Many questions of (an, bn) with the following properties.
- **转写说明:** clean mathematical typography

### F13. mathematical-expression · PDF p.86 · `high`

$$
(a_{n}, b_{n})
$$

- **原始转写:** `(an, bn)`
- **英文上下文:** (an, bn) with the following properties.
- **转写说明:** clean mathematical typography

### F14. mathematical-expression · PDF p.86 · `high`

$$
(a_{i}, b_{i}) from (a_{i - 1}, b_{i - 1} )
$$

- **原始转写:** `(ai, bi) from (ai-1, bi-1)`
- **英文上下文:** • The numbers ai and bi are all integers. each object. Here are two examples. (i) What is the average distance between the startby taking a horizontal or vertical step of length 1.
- **转写说明:** clean mathematical typography

### F15. equation-or-identity · PDF p.86 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
a_{i - 1} \pm 1 and b a_{i} =_{i} = b a_{i - i}\frac{-}{1}._{1} and b_{i} = b_{i - 1} \pm 1 or a_{i} =
```

- **原始转写:** `ai-1 ± 1 and b ai =i = b ai-i1-.1 and bi = bi-1 ± 1 or ai =`
- **英文上下文:** by taking a horizontal or vertical step of length 1. ing point and the endpoint of a self-avoiding walk of walks of length n that start at (0, 0), and the numerical • No two of the points (ai, bi) are equal.
- **转写说明:** expression appears truncated

### F16. mathematical-expression · PDF p.86 · `high`

$$
(a_{i}, b_{i})
$$

- **原始转写:** `(ai, bi)`
- **英文上下文:** • No two of the points (ai, bi) are equal.
- **转写说明:** clean mathematical typography


## 定理、命题与理论陈述

### T1. 公式性陈述 · PDF p.85-86 · `medium`

**中文导读：** 这是“Estimates”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Is there a formula for the number t(n) of ways of writing n as a sum of ten sixth powers, for example?

### T2. 公式性陈述 · PDF p.85-86 · `medium`

**中文导读：** 这是“Estimates”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> It is generally believed that the answer to this question is no, and certainly no such formula has been discovered.

### T3. 公式性陈述 · PDF p.85-86 · `medium`

**中文导读：** 这是“Estimates”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> However, there does not seem to be a useful formula for π(n), and although it is easy to think of a brute-force algorithm for computing π(n) —look at every number up to n, test whether it is prime, and keep count as you go along—such a procedure takes a prohibitively long time if n is at all large.

### T4. 定理 · PDF p.85-86 · `high`

**中文导读：** 这是“Estimates”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> In particular, the famous prime number theorem [V.26], proved by hadamard [VI.65] and de la vallée poussin [VI.67] at the end of the nineteenth century, states that π(n) is approximately equal to n/ log n, in the sense that the ratio of π(n) to n/ log n converges to 1 as n tends to infinity.

### T5. 公式性陈述 · PDF p.85-86 · `medium`

**中文导读：** 这是“Estimates”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> There is no known formula for S(n), and it is very unlikely that such a formula exists.


## 数学概念清单

- **估计 — estimates** · PDF p.85
- **approximately — approximately** · PDF p.85
- **二 — two** · PDF p.85
- **lower 约束 — lower bound** · PDF p.85
- **upper 约束 — upper bound** · PDF p.85
- **roughly — roughly** · PDF p.86
- **error — error** · PDF p.86
- **logarithmic integral — logarithmic integral** · PDF p.86
- **self-avoiding walk — self-avoiding walk** · PDF p.86

## 展开的原书交叉引用

### R1. 素数定理与黎曼猜想 (V.26)

- **对应英文:** The Prime Number Theorem and the Riemann Hypothesis
- **图谱节点:** `result-pnt-rh`
- **出现次数:** 2
- **证据 PDF 页:** 86
> 原文在 PDF 第 86 页显式引用“素数定理与黎曼猜想（V.26）”。

### R2. 解析数论 (IV.2)

- **对应英文:** Analytic Number Theory
- **图谱节点:** `field-analytic-number-theory`
- **出现次数:** 1
- **证据 PDF 页:** 86
> 原文在 PDF 第 86 页显式引用“解析数论（IV.2）”。


## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
