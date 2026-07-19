---
id: section-concept-exp-log-1-exponentiation-4fc858c
lang: cn
name: 幂运算
name_other: Exponentiation
name_cn: 幂运算
name_en: Exponentiation
kind: section
kind_label: 原文章节
branch: analysis
branch_name: 分析
summary: 本节围绕“幂运算”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“指数函数与对数函数”以及分析知识体系中的位置。
summary_cn: 本节围绕“幂运算”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“指数函数与对数函数”以及分析知识体系中的位置。
summary_en: Within “The Exponential and Logarithmic Functions,” this section develops the topic's definitions, questions,
  examples, and conceptual relationships for “Exponentiation.” It is indexed as part of Analysis and connected to the source
  hierarchy and every explicit cross-reference detected in the book.
intuition: ''
objects:
- functional 方程
- increasing
- 估计
- a的powers
- 幂运算
- 数 M
- 2 3 / 2 √ be 8
key_ideas: []
questions:
- 极限是否存在？
- 误差能否被控制？
- 函数或算子的谱揭示什么？
section: III.25 §1
book_page: 199
book_page_end: 200
pdf_page: 222
pdf_page_end: 223
author: null
status: null
status_cn: null
status_en: null
level: 3
value: 2.45
color: '#fb7185'
keywords:
- 幂运算
- Exponentiation
- III.25 §1
- 指数函数与对数函数
- The Exponential and Logarithmic Functions
- functional 方程
- increasing
- 估计
- a的powers
- 数 M
- 2 3 / 2 √ be 8
source_synopsis_en: ''
outline: []
parent: concept-exp-log
parent_article: concept-exp-log
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: bad40f41d5b8677c056e88dd84ba71021e19bb4e8322d1ef30be1acba41616fd
source_character_count: 4881
content_path: cn/analysis/section-concept-exp-log-1-exponentiation-4fc858c.md
relations:
- target: concept-exp-log
  type: belongs_to
  label: 归属
  note: “幂运算”是“指数函数与对数函数”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: section-article-i-3-some-fundamental-mathematical-definitions-5-2-continuity-64b0827
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“幂运算”显式引用“连续性（I.3 §5.2）”，聚合 1 次。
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
source_catalog_id: section-concept-exp-log-1-exponentiation-4fc858c
definition_count: 5
theory_statement_count: 4
formula_count: 14
concept_marker_count: 7
expanded_reference_count: 1
formula_confidence:
  high: 10
  low: 2
  medium: 2
---

# 幂运算

> English: **Exponentiation**

## 概览

本节围绕“幂运算”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“指数函数与对数函数”以及分析知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**分析**
- 原书位置：**III.25 §1**
- 书中页码：**199**
- PDF 页码：**222**
- 所属文章：**指数函数与对数函数** / Exponential and Logarithmic Functions

## 核心问题

- 极限是否存在？
- 误差能否被控制？
- 函数或算子的谱揭示什么？

## 直接联系

- **归属** → **指数函数与对数函数**：“幂运算”是“指数函数与对数函数”之下的原文章节节点。
- **书内交叉引用** → **连续性**：原书在“幂运算”中显式指向“连续性”（聚合 1 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# Exponentiation：完整数学理论卡

> English: **Exponentiation**

## 来源与覆盖

- **原书位置:** III.25 §1
- **数学分支:** analysis
- **定义陈述:** 5
- **理论陈述:** 4
- **公式:** 14
- **概念标记:** 7
- **显式引用:** 1

## 严谨定义与定义性陈述

### D1. a的powers

- **英文术语:** the powers of a
- **证据位置:** PDF p.222-223; confidence `high`

**中文结构化表述：** 原文将该对象命名为“a的powers”；严格条件见英文陈述。

**原文严谨表述：**

> This product is called “ a to the m,” and numbers of the form a m are called the powers of a.

### D2. 幂运算

- **英文术语:** exponentiation
- **证据位置:** PDF p.222-223; confidence `medium`

**中文结构化表述：** “幂运算”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> The process of raising a number to a power is known as exponentiation.

### D3. 数 M

- **英文术语:** number m
- **证据位置:** PDF p.222-223; confidence `high`

**中文结构化表述：** 当满足以下条件时，称该对象为“数 M”： one looks at a small example and temporarily reverts to the old, cumbersome notation。

**原文严谨表述：**

> (The number m is called the exponent.) A fundamental fact about exponentiation is the following identity: a m + n = a m · a n This says that exponentiation “turns addition into multiplication.” It is easy to see why this identity must be true if one looks at a small example and temporarily reverts to the old, cumbersome notation.

### D4. 2 3 / 2 √ be 8

- **英文术语:** 2 3 / 2 to √ be 8
- **证据位置:** PDF p.222-223; confidence `medium`

**中文结构化表述：** “2 3 / 2 √ be 8”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> It turns out to be convenient to take 2 3 / 2 to be positive, so we define 2 3 / 2 to √ be 8.

### D5. Definition 5

- **英文术语:** Definition 5
- **证据位置:** PDF p.222-223; confidence `medium`

**中文结构化表述：** “”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> It follows that as we choose fractions p/q and r/s that are closer and closer together, so the resulting numbers 2 p/q and 2 r/s converge to some √ 2. limit, and this limit we call 2


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. equation-or-identity · PDF p.222 · `high`

$$
a^{m + n} = a^{m} \cdot a^{n}
$$

- **原始转写:** `am+n= am· an`
- **英文上下文:** Functions Exponentiation 27= 2 × 2 × 2 × 2 × 2 × 2 × 2 = (2 × 2 × 2) × (2 × 2 × 2 × 2)
- **转写说明:** clean mathematical typography

### F2. equation-or-identity · PDF p.222 · `high`

$$
2^{7} === 2 ( 22_{3} \times \times \times 2 2 2 \times \times _{4} 2. 2 \times ) \times 2 \times (2 2 \times \times 2 2 \times \times 2 2 \times 2)
$$

- **原始转写:** `27=== 2 (223 × ×× 2 2 2 × ×4 2. 2 ×) × 2 × (2 2 × × 2 2 × × 2 2 × 2)`
- **英文上下文:** Exponentiation am+n= am· an
- **转写说明:** clean mathematical typography

### F3. inequality · PDF p.223 · `high`

$$
.4 <
$$

- **原始转写:** `.4 <`
- **英文上下文:** √ 2 < 1.5 the order property tells 2 should lie between 27/5 and 23/2, and in gen-
- **转写说明:** clean mathematical typography

### F4. inequality · PDF p.223 · `high`

$$
2 < 1.
$$

- **原始转写:** `2 < 1.`
- **英文上下文:** 2 < 1.5 the order property tells
- **转写说明:** clean mathematical typography

### F5. inequality · PDF p.223 · `high`

$$
2 < r/s
$$

- **原始转写:** `2 < r/s`
- **英文上下文:** √ 2 should lie between eral that if p/q < 2p/qand 2r/s. It can be shown that if two rational num-
- **转写说明:** clean mathematical typography

### F6. inequality · PDF p.223 · `high`

$$
p/q <
$$

- **原始转写:** `p/q <`
- **英文上下文:** 2 should lie between 2 < r/s then 2 2p/qand 2r/s. It can be shown that if two rational numbers p/q and r/s are very close to each other, then 2p/q
- **转写说明:** clean mathematical typography

### F7. definition · PDF p.223 · `high`

$$
Therefore, 22_{3 / 2}^{3 / 2} \cdot 2^{3 / 2} = 2^{3 / 2 + 3 / 2} = 2^{3} = 8.
$$

- **原始转写:** `Therefore, 223/32/2· 23/2= 23/2+3/2= 23= 8.`
- **英文上下文:** ble choice for what 23/2should be. If the fundamental property is to be preserved, then we must have 8. It turns out to be convenient to take 23/2to be positive, so we define 23/2to
- **转写说明:** clean mathematical typography

### F8. equation-or-identity · PDF p.223 · `high`

$$
2 = 2^{1} = 2^{1 + 0} = 2^{1} \cdot 2^{0} = 2 \cdot 2^{0}.
$$

- **原始转写:** `2 = 21= 21+0= 21· 20= 2 · 20.`
- **英文上下文:** to be 1: if we wish to keep the fundamental property, then Dividing both sides by 2 gives the answer 20= 1. What we are doing with these kinds of arguments
- **转写说明:** clean mathematical typography

### F9. equation-or-identity · PDF p.223 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
=^{0} 1.
```

- **原始转写:** `0= 1.`
- **英文上下文:** Dividing both sides by 2 gives the answer 20= 1.
- **转写说明:** clean mathematical typography

### F10. equation-or-identity · PDF p.223 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
f(t + u) =
```

- **原始转写:** `f(t + u) =`
- **英文上下文:** we are given is the fundamental property f(t + u) =
- **转写说明:** expression appears truncated

### F11. equation-or-identity · PDF p.223 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
f(1) =
```

- **原始转写:** `f(1) =`
- **英文上下文:** f (t)f (u) together with one value, f(1) = 2, to get us
- **转写说明:** expression appears truncated

### F12. mathematical-expression · PDF p.223 · `medium`

$$
f(0)
$$

- **原始转写:** `f(0)`
- **英文上下文:** tive. For instance, to show that f(0) should be 1, we
- **转写说明:** fragment, residual prose, or long multi-line expression

### F13. equation-or-identity · PDF p.223 · `high`

$$
f(0)f(1) = f(1)
$$

- **原始转写:** `f(0)f(1) = f(1)`
- **英文上下文:** note that f(0)f(1) = f(1), and we have already shown
- **转写说明:** clean mathematical typography

### F14. mathematical-expression · PDF p.223 · `medium`

$$
f (3/2)
$$

- **原始转写:** `f (3/2)`
- **英文上下文:** √ 8. The rest of the proof is in a similar spirit to these arguments, and the conclusion is that f(p/q) must be the qth root of 2p. More gener-
- **转写说明:** fragment, residual prose, or long multi-line expression


## 定理、命题与理论陈述

### T1. 公式性陈述 · PDF p.222-223 · `medium`

**中文导读：** 这是“Exponentiation”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> (The number m is called the exponent.) A fundamental fact about exponentiation is the following identity: a m + n = a m · a n This says that exponentiation “turns addition into multiplication.” It is easy to see why this identity must be true if one looks at a small example and temporarily reverts to the old, cumbersome notation.

### T2. 理论陈述 · PDF p.222-223 · `medium`

**中文导读：** 这是“Exponentiation”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> A similar argument shows that 2 0 should be defined to be 1: if we wish to keep the fundamental property, then 2 = 2 1 = 2 1 + 0 = 2 1 · 2 0 = 2 · 2 0.

### T3. 理论陈述 · PDF p.222-223 · `medium`

**中文导读：** 这是“Exponentiation”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Let us see how the first property can in principle be √ 2.

### T4. 理论陈述 · PDF p.222-223 · `medium`

**中文导读：** 这是“Exponentiation”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> It can be shown that if two rational numbers p/q and r/s are very close to each other, then 2 p/q and 2 r/s are also close.


## 数学概念清单

- **functional 方程 — functional equation** · PDF p.223
- **increasing — increasing** · PDF p.223
- **估计 — estimates** · PDF p.223
- **a的powers — the powers of a** · PDF p.222
- **幂运算 — exponentiation** · PDF p.222
- **数 M — number m** · PDF p.222
- **2 3 / 2 √ be 8 — 2 3 / 2 to √ be 8** · PDF p.222

## 展开的原书交叉引用

### R1. 连续性 (I.3 §5.2)

- **对应英文:** Continuity
- **图谱节点:** `section-article-i-3-some-fundamental-mathematical-definitions-5-2-continuity-64b0827`
- **出现次数:** 1
- **证据 PDF 页:** 223
> 原文在 PDF 第 223 页显式引用“连续性（I.3 §5.2）”。


## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
