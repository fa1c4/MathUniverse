---
id: section-article-i-3-some-fundamental-mathematical-definitions-5-2-continuity-64b0827
lang: cn
name: 连续性
name_other: Continuity
name_cn: 连续性
name_en: Continuity
kind: section
kind_label: 原文章节
branch: analysis
branch_name: 分析
summary: 本节围绕“连续性”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“若干基础数学定义”以及分析知识体系中的位置。
summary_cn: 本节围绕“连续性”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“若干基础数学定义”以及分析知识体系中的位置。
summary_en: Within “Some Fundamental Mathematical Definitions,” this section develops the topic's definitions, questions,
  examples, and conceptual relationships for “Continuity.” It is indexed as part of Analysis and connected to the source hierarchy
  and every explicit cross-reference detected in the book.
intuition: ''
objects:
- approximate
- continu
- ous
- however
- 连续在
- 连续
key_ideas: []
questions:
- 极限是否存在？
- 误差能否被控制？
- 函数或算子的谱揭示什么？
section: I.3 §5.2
book_page: 32
book_page_end: 33
pdf_page: 55
pdf_page_end: 56
author: null
status: null
status_cn: null
status_en: null
level: 4
value: 1.9200000000000002
color: '#fb7185'
keywords:
- 连续性
- Continuity
- I.3 §5.2
- 若干基础数学定义
- Some Fundamental Mathematical Definitions
- approximate
- continu
- ous
- however
- 连续在
- 连续
source_synopsis_en: ''
outline: []
parent: section-article-i-3-some-fundamental-mathematical-definitions-5-basic-concepts-of-mathematical-analysis-c06d5d0
parent_article: overview-fundamental-definitions
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: aa92af672fd7fcd04543aeaa8cd4f7be3342fcfb044779b7662fbc477f4decff
source_character_count: 5155
content_path: cn/analysis/section-article-i-3-some-fundamental-mathematical-definitions-5-2-continuity-64b0827.md
relations:
- target: section-article-i-3-some-fundamental-mathematical-definitions-5-basic-concepts-of-mathematical-analysis-c06d5d0
  type: belongs_to
  label: 归属
  note: “连续性”是“数学分析的基本概念”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: core-continuity
  type: explains
  label: 解释
  note: 原文章节“连续性”直接解释或展开知识节点“连续性”。
  directed: true
  weight: 0.78
  hidden: false
  layer: source-alignment
math_content_version: 0.5.0
source_catalog_id: section-article-i-3-some-fundamental-mathematical-definitions-5-2-continuity-64b0827
definition_count: 6
theory_statement_count: 2
formula_count: 20
concept_marker_count: 6
expanded_reference_count: 0
formula_confidence:
  high: 16
  medium: 3
  low: 1
---

# 连续性

> English: **Continuity**

## 概览

本节围绕“连续性”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“若干基础数学定义”以及分析知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**分析**
- 原书位置：**I.3 §5.2**
- 书中页码：**32**
- PDF 页码：**55**
- 所属文章：**若干基础数学定义** / Some Fundamental Mathematical Definitions

## 核心问题

- 极限是否存在？
- 误差能否被控制？
- 函数或算子的谱揭示什么？

## 直接联系

- **归属** → **数学分析的基本概念**：“连续性”是“数学分析的基本概念”之下的原文章节节点。
- **解释** → **连续性**：原文章节“连续性”直接解释或展开知识节点“连续性”。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# 连续性：完整数学理论卡

> English: **Continuity**

## 来源与覆盖

- **原书位置:** I.3 §5.2
- **数学分支:** analysis
- **定义陈述:** 6
- **理论陈述:** 2
- **公式:** 20
- **概念标记:** 6
- **显式引用:** 0

## 严谨定义与定义性陈述

### D1. Definition 1

- **英文术语:** Definition 1
- **证据位置:** PDF p.55-56; confidence `medium`

**中文结构化表述：** “”的严格含义由下列英文陈述给出。

**原文严谨表述：**

> Roughly speaking, this means that if two numbers are close, then so are their squares.

### D2. Definition 2

- **英文术语:** Definition 2
- **证据位置:** PDF p.55-56; confidence `medium`

**中文结构化表述：** “”的严格含义由下列英文陈述给出。

**原文严谨表述：**

> The statement “ x 2 = π 2 to within an accuracy of ϵ ” means that | x 2 - π 2 | < ϵ.

### D3. 连续在

- **英文术语:** continuous at
- **证据位置:** PDF p.55-56; confidence `medium`

**中文结构化表述：** “连续在”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> We say that f is continuous at a if ∀ ϵ > 0 ∃ δ > 0 (| x - a | < δ ⇒| f(x) - f (a) | < ϵ).

### D4. 连续在

- **英文术语:** continuous at
- **证据位置:** PDF p.55-56; confidence `medium`

**中文结构化表述：** 当满足以下条件时，称该对象为“连续在”： it is continuous at every a 。

**原文严谨表述：**

> The function f is said to be continuous if it is continuous at every a.

### D5. Definition 5

- **英文术语:** Definition 5
- **证据位置:** PDF p.55-56; confidence `medium`

**中文结构化表述：** “”的严格含义由下列英文陈述给出。

**原文严谨表述：**

> Roughly speaking, what this means is that f has no “sudden jumps.” (It also rules out certain kinds of very rapid oscillations that would also make accurate estimates difficult.) As with limits, the idea of continuity applies in much more general contexts, and for the same reason.

### D6. 连续

- **英文术语:** continuous
- **证据位置:** PDF p.55-56; confidence `medium`

**中文结构化表述：** “连续”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> It can be shown that a function f is continuous if and only if, whenever I.3.


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. equation-or-identity · PDF p.55 · `high`

$$
x^{2} = \pi ^{2}
$$

- **原始转写:** `x2= π2`
- **英文上下文:** ment “x2= π2to within an accuracy of ϵ” means that
- **转写说明:** clean mathematical typography

### F2. inequality · PDF p.55 · `high`

$$
|x^{2} -\pi ^{2}| < ϵ
$$

- **原始转写:** `|x2-π2| < ϵ`
- **英文上下文:** |x2-π2| < ϵ. To capture the phrase “however accu-
- **转写说明:** clean mathematical typography

### F3. inequality · PDF p.55 · `high`

$$
|x -\pi | < \delta
$$

- **原始转写:** `|x -π| < δ`
- **英文上下文:** such that if |x -π| < δ then it is guaranteed that
- **转写说明:** clean mathematical typography

### F4. inequality · PDF p.55 · `high`

$$
(|x -\pi | < \delta \Rightarrow |x^{2} -\pi ^{2}| < ϵ).
$$

- **原始转写:** `(|x -π| < δ ⇒|x2-π2| < ϵ).`
- **英文上下文:** |x2-π2| < ϵ. Putting everything together, we end up with the following symbolic sentence: ∀ϵ > 0 ∃δ > 0
- **转写说明:** clean mathematical typography

### F5. inequality · PDF p.55 · `high`

$$
\forall ϵ > 0 \exists \delta > 0
$$

- **原始转写:** `∀ϵ > 0∃δ > 0`
- **英文上下文:** with the following symbolic sentence: (|x -π| < δ ⇒|x2-π2| < ϵ). To put that in words: “Given any positive number ϵ there is a positive number δ such that if |x -π| is less
- **转写说明:** clean mathematical typography

### F6. mathematical-expression · PDF p.55 · `medium`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
|x -\pi |
```

- **原始转写:** `|x -π|`
- **英文上下文:** there is a positive number δ such that if |x -π| is less
- **转写说明:** fragment, residual prose, or long multi-line expression

### F7. mathematical-expression · PDF p.55 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
|x^{2} -\pi ^{2}|
```

- **原始转写:** `|x2-π2|`
- **英文上下文:** than δ then |x2-π2| is less than ϵ.” Earlier, we found
- **转写说明:** clean mathematical typography

### F8. mathematical-expression · PDF p.55 · `high`

$$
10^{- 101}.
$$

- **原始转写:** `10-101.`
- **英文上下文:** 10-101.
- **转写说明:** clean mathematical typography

### F9. equation-or-identity · PDF p.55 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
f (x) =
```

- **原始转写:** `f (x) =`
- **英文上下文:** What we have just shown is that the function f (x) =
- **转写说明:** expression appears truncated

### F10. equation-or-identity · PDF p.55 · `high`

$$
x = \pi + \delta
$$

- **原始转写:** `x = π + δ`
- **英文上下文:** imation to π, then we can write x = π + δ for some
- **转写说明:** clean mathematical typography

### F11. equation-or-identity · PDF p.55 · `high`

$$
x^{2} = \pi ^{2} + 2\delta \pi + \delta ^{2}. \text{since} \delta is small, so is 2\delta \pi + \delta ^{2},
$$

- **原始转写:** `x2= π2+ 2δπ + δ2. Since δ is small, so is 2δπ + δ2,`
- **英文上下文:** imation to π, then we can write x = π + δ for some very small number δ (which could be negative). Then so x2is indeed a good approximation to π2. What makes the above reasoning work is that the
- **转写说明:** clean mathematical typography

### F12. inequality · PDF p.55 · `high`

$$
\forall ϵ > 0 \exists \delta > 0 (|x -a| < \delta \Rightarrow |f(x) -f (a)| < ϵ).
$$

- **原始转写:** `∀ϵ > 0∃δ > 0(|x -a| < δ ⇒|f(x) -f (a)| < ϵ).`
- **英文上下文:** alize this idea: let f be any function and let a be any real number. We say that f is continuous at a if This says that however accurate an estimate for f(a) you wish f(x) to be, you can achieve this accuracy if
- **转写说明:** clean mathematical typography

### F13. mathematical-expression · PDF p.55 · `high`

$$
10^{- 100}
$$

- **原始转写:** `10-100`
- **英文上下文:** 10-100of π2? To answer this, we can use our earlier
- **转写说明:** clean mathematical typography

### F14. equation-or-identity · PDF p.55 · `high`

$$
x^{2}-\pi ^{2} = 2\delta \pi +\delta ^{2},
$$

- **原始转写:** `x2-π2= 2δπ+δ2,`
- **英文上下文:** argument. Let x = π+δ again. Then x2-π2= 2δπ+δ2,
- **转写说明:** clean mathematical typography

### F15. inequality · PDF p.55 · `high`

$$
\forall ϵ > 0 \exists \delta > 0 (d(x, a) < \delta \Rightarrow d(f (x), f (a)) < ϵ)
$$

- **原始转写:** `∀ϵ > 0∃δ > 0(d(x, a) < δ ⇒d(f (x), f (a)) < ϵ)`
- **英文上下文:** and a, and similarly for d(f (x), f (a)), one says that f is continuous at a if and that f is continuous if it is continuous at every a in X. In other words, we replace differences such as |x-a|
- **转写说明:** clean mathematical typography

### F16. mathematical-expression · PDF p.55 · `medium`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
|x-a|
```

- **原始转写:** `|x-a|`
- **英文上下文:** X. In other words, we replace differences such as |x-a|
- **转写说明:** fragment, residual prose, or long multi-line expression

### F17. mathematical-expression · PDF p.55 · `medium`

$$
d(x, a).
$$

- **原始转写:** `d(x, a).`
- **英文上下文:** and that f is continuous if it is continuous at every a in X. In other words, we replace differences such as |x-a| Like homomorphisms (which are discussed in section 4.1 above), continuous functions can be regarded
- **转写说明:** fragment, residual prose, or long multi-line expression

### F18. equation-or-identity · PDF p.55 · `high`

$$
f(x) = x^{2}
$$

- **原始转写:** `f(x) = x2`
- **英文上下文:** to π. In mathematical parlance, the function f(x) = x2
- **转写说明:** clean mathematical typography

### F19. definition · PDF p.56 · `high`

$$
f(a_{n}) \to f(x)
$$

- **原始转写:** `f(an) →f(x)`
- **英文上下文:** Some Fundamental Mathematical Definitions therefore be regarded as functions defined on a vecous functions are functions that preserve the structure tor space of dimension greater than 1. As soon as we
- **转写说明:** clean mathematical typography

### F20. definition · PDF p.56 · `high`

$$
a_{n} \to x
$$

- **原始转写:** `an →x`
- **英文上下文:** Some Fundamental Mathematical Definitions therefore be regarded as functions defined on a vecous functions are functions that preserve the structure tor space of dimension greater than 1. As soon as we
- **转写说明:** clean mathematical typography


## 定理、命题与理论陈述

### T1. 理论陈述 · PDF p.55-56 · `medium`

**中文导读：** 这是“连续性”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Then x 2 - π 2 = 2 δπ + δ 2, and an easy calculation shows that this has modulus less than 10 - 100 if δ has modulus less than 10 - 101.

### T2. 理论陈述 · PDF p.55-56 · `medium`

**中文导读：** 这是“连续性”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> It can be shown that a function f is continuous if and only if, whenever I.3.


## 数学概念清单

- **approximate — approximate** · PDF p.55
- **continu — continu-** · PDF p.55
- **ous — ous** · PDF p.55
- **however — however** · PDF p.55
- **连续在 — continuous at** · PDF p.55
- **连续 — continuous** · PDF p.55

## 展开的原书交叉引用

本条目没有检测到显式方括号交叉引用。

## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
