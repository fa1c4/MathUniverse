---
id: section-concept-probability-distributions-3-continuous-probability-distributions-e38f592
lang: cn
name: 连续型概率分布
name_other: Continuous Probability Distributions
name_cn: 连续型概率分布
name_en: Continuous Probability Distributions
kind: section
kind_label: 原文章节
branch: probability
branch_name: 概率与统计
summary: 本节围绕“连续型概率分布”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“概率分布”以及概率与统计知识体系中的位置。
summary_cn: 本节围绕“连续型概率分布”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“概率分布”以及概率与统计知识体系中的位置。
summary_en: Within “Probability Distributions,” this section develops the topic's definitions, questions, examples, and conceptual
  relationships for “Continuous Probability Distributions.” It is indexed as part of Probability & Statistics and connected
  to the source hierarchy and every explicit cross-reference detected in the book.
intuition: ''
objects:
- uniform 分布
- density
- 概率 density
- 随机变量
- expo
- nential 分布 parameter
- 分布
- memorylessness
- independent
- 含义
- expectation
- variance
key_ideas: []
questions:
- 事件发生的概率多大？
- 平均与波动如何刻画？
- 数据能支持什么推断？
section: III.71 §3
book_page: 264
book_page_end: 265
pdf_page: 287
pdf_page_end: 288
author: James Norris
status: null
status_cn: null
status_en: null
level: 3
value: 2.45
color: '#60a5fa'
keywords:
- 连续型概率分布
- Continuous Probability Distributions
- III.71 §3
- 概率分布
- Probability Distributions
- uniform 分布
- density
- 概率 density
- 随机变量
- expo
- nential 分布 parameter
- 分布
- memorylessness
- independent
- 含义
- expectation
- variance
source_synopsis_en: ''
outline: []
parent: concept-probability-distributions
parent_article: concept-probability-distributions
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: 4a84ea3b4ea6fa325ad358d85e18493df9d093bc98d9165c71818416cf0febc1
source_character_count: 3450
content_path: cn/probability/section-concept-probability-distributions-3-continuous-probability-distributions-e38f592.md
relations:
- target: concept-probability-distributions
  type: belongs_to
  label: 归属
  note: “连续型概率分布”是“概率分布”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: concept-exp-log
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“连续型概率分布”显式引用“指数函数与对数函数（III.25）”，聚合 1 次。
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
math_content_version: 0.5.0
source_catalog_id: section-concept-probability-distributions-3-continuous-probability-distributions-e38f592
definition_count: 2
theory_statement_count: 0
formula_count: 15
concept_marker_count: 12
expanded_reference_count: 1
formula_confidence:
  medium: 2
  low: 6
  high: 7
---

# 连续型概率分布

> English: **Continuous Probability Distributions**

## 概览

本节围绕“连续型概率分布”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“概率分布”以及概率与统计知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**概率与统计**
- 原书位置：**III.71 §3**
- 书中页码：**264**
- PDF 页码：**287**
- 作者：**James Norris**
- 所属文章：**概率分布** / Probability Distributions

## 核心问题

- 事件发生的概率多大？
- 平均与波动如何刻画？
- 数据能支持什么推断？

## 直接联系

- **归属** → **概率分布**：“连续型概率分布”是“概率分布”之下的原文章节节点。
- **书内交叉引用** → **指数函数与对数函数**：原书在“连续型概率分布”中显式指向“指数函数与对数函数”（聚合 1 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# Continuous Probability Distributions：完整数学理论卡

> English: **Continuous Probability Distributions**

## 来源与覆盖

- **原书位置:** III.71 §3
- **数学分支:** probability
- **定义陈述:** 2
- **理论陈述:** 0
- **公式:** 15
- **概念标记:** 12
- **显式引用:** 1

## 严谨定义与定义性陈述

### D1. nential 分布 parameter

- **英文术语:** nential distribution with parameter
- **证据位置:** PDF p.287-288; confidence `high`

**中文结构化表述：** 原文将该对象命名为“nential 分布 parameter”；严格条件见英文陈述。

**原文严谨表述：**

> Probability Distributions [a, b], we now calculate b b λ e - λx d x = e - λa - e - λb. f (x) d x = a a The resulting probability distribution is called the exponential distribution with parameter λ.

### D2. 随机变量

- **英文术语:** random variable
- **证据位置:** PDF p.287-288; confidence `medium`

**中文结构化表述：** “随机变量”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> Random Variables, Mean, and Variance


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. mathematical-expression · PDF p.287 · `medium`

$$
[0, 1]
$$

- **原始转写:** `[0, 1]`
- **英文上下文:** the interval [0, 1]. We would like to capture the idea
- **转写说明:** fragment, residual prose, or long multi-line expression

### F2. probability · PDF p.287 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
])_{2} =_{1 / 3} 1 dx = 1
```

- **原始转写:** `2]) =1/31 dx = 1`
- **英文上下文:** integral P([1 3, 1 6. More generally, the probability associated with an interval [a, b] will just
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F3. mathematical-expression · PDF p.287 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
P([^{1}
```

- **原始转写:** `P([1`
- **英文上下文:** 2] say, by calculating the 1/2 3, 1 1/31 dx = 1
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F4. mathematical-expression · PDF p.287 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
,^{- \lambda x}
```

- **原始转写:** `-λx,`
- **英文上下文:** stant λ. Consider the density function f(x) = λe-λx,
- **转写说明:** clean mathematical typography

### F5. equation-or-identity · PDF p.287 · `high`

$$
f(x) = \lambda
$$

- **原始转写:** `f(x) = λ`
- **英文上下文:** stant λ. Consider the density function f(x) = λe-λx,
- **转写说明:** clean mathematical typography

### F6. probability · PDF p.288 · `medium`

$$
[a, b]
$$

- **原始转写:** `[a, b]`
- **英文上下文:** Probability Distributions number of 1s in the sequence ω. We then write b
- **转写说明:** fragment, residual prose, or long multi-line expression

### F7. equation-or-identity · PDF p.288 · `high`

$$
\lambda e^{- \lambda x} dx = e^{- \lambda a} -e^{- \lambda b}.
$$

- **原始转写:** `λe-λxdx = e-λa-e-λb.`
- **英文上下文:** b f (x) dx = a
- **转写说明:** clean mathematical typography

### F8. equation-or-identity · PDF p.288 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
f (x) dx =
```

- **原始转写:** `f (x) dx =`
- **英文上下文:** b λe-λxdx = e-λa-e-λb. a
- **转写说明:** expression appears truncated

### F9. mathematical-expression · PDF p.288 · `high`

$$
G(s + t)/G(s)
$$

- **原始转写:** `G(s + t)/G(s)`
- **英文上下文:** G(s + t)/G(s), so this has to equal G(t). Equivalently,
- **转写说明:** clean mathematical typography

### F10. probability · PDF p.288 · `high`

$$
G(s + t) = G(s)G(t)
$$

- **原始转写:** `G(s + t) = G(s)G(t)`
- **英文上下文:** G(s + t)/G(s), so this has to equal G(t). Equivalently, the distribution of X would not provide the answer, whereas our richer model of regarding X as a function that have this property are exponential functions
- **转写说明:** clean mathematical typography

### F11. equation-or-identity · PDF p.288 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
G(t) =
```

- **原始转写:** `G(t) =`
- **英文上下文:** [III.25], that is, functions of the form G(t) = e-λtfor
- **转写说明:** expression appears truncated

### F12. mathematical-expression · PDF p.288 · `high`

$$
X_{i}(\omega ) \in A_{i}
$$

- **原始转写:** `Xi(ω) ∈Ai`
- **英文上下文:** say, meaning that the subset of Ω where Xi(ω) ∈Ai
- **转写说明:** clean mathematical typography

### F13. probability · PDF p.288 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
P(X_{1} \in
```

- **原始转写:** `P(X1 ∈`
- **英文上下文:** for all i has probability given by the product P(X1 ∈
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F14. mathematical-expression · PDF p.288 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
A_{1}) \times \cdot \cdot \cdot \times P(X_{n} \in A_{n})
```

- **原始转写:** `A1) × · · · × P(Xn ∈An)`
- **英文上下文:** 0f (x) dx, from which it is easy to deduce that equal f (x) = λe-λx. Ai.
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F15. equation-or-identity · PDF p.288 · `high`

$$
f (x) = \lambda e^{- \lambda x}.
$$

- **原始转写:** `f (x) = λe-λx.`
- **英文上下文:** equal A1) × · · · × P(Xn ∈An) for all possible sets of values Ai. We shall come to the third, and most important, dis-
- **转写说明:** clean mathematical typography


## 定理、命题与理论陈述

本条目未检测到显式定理性陈述。

## 数学概念清单

- **uniform 分布 — uniform distribution** · PDF p.287
- **density — density** · PDF p.287
- **概率 density — probability density** · PDF p.287
- **随机变量 — random variable** · PDF p.288
- **expo — expo-** · PDF p.288
- **nential 分布 parameter — nential distribution with parameter** · PDF p.288
- **分布 — distribution** · PDF p.288
- **memorylessness — memorylessness** · PDF p.288
- **independent — independent** · PDF p.288
- **含义 — mean** · PDF p.288
- **expectation — expectation** · PDF p.288
- **variance — variance** · PDF p.288

## 展开的原书交叉引用

### R1. 指数函数与对数函数 (III.25)

- **对应英文:** The Exponential and Logarithmic Functions
- **图谱节点:** `concept-exp-log`
- **出现次数:** 1
- **证据 PDF 页:** 288
> 原文在 PDF 第 288 页显式引用“指数函数与对数函数（III.25）”。


## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
