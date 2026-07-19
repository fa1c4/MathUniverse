---
id: section-field-algebraic-numbers-1-the-square-root-of-2-7e13a2f
lang: cn
name: 2 的平方根
name_other: The Square Root of 2
name_cn: 2 的平方根
name_en: The Square Root of 2
kind: section
kind_label: 原文章节
branch: number-theory
branch_name: 数论
summary: 本节围绕“2 的平方根”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“代数数论”以及数论知识体系中的位置。
summary_cn: 本节围绕“2 的平方根”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“代数数论”以及数论知识体系中的位置。
summary_en: Within “Algebraic Numbers,” this section develops the topic's definitions, questions, examples, and conceptual
  relationships for “The Square Root of 2.” It is indexed as part of Number Theory and connected to the source hierarchy and
  every explicit cross-reference detected in the book.
intuition: ''
objects:
- zero
- 数
- obstructions
- best approximant
- plus
- minus
- 特殊值的解析公式
- of
key_ideas: []
questions:
- 整数解是否存在？
- 素数如何分布？
- 局部信息能否决定整体解？
section: IV.1 §1
book_page: 315
book_page_end: 316
pdf_page: 338
pdf_page_end: 339
author: Barry Mazur
status: null
status_cn: null
status_en: null
level: 3
value: 2.45
color: '#facc15'
keywords:
- 2 的平方根
- The Square Root of 2
- IV.1 §1
- 代数数论
- Algebraic Numbers
- zero
- 数
- obstructions
- best approximant
- plus
- minus
- 特殊值的解析公式
- of
source_synopsis_en: ''
outline: []
parent: field-algebraic-numbers
parent_article: field-algebraic-numbers
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: f46ab1e3314330544873fa01c59271f1f93d8a901d4757fbbc216d79bdb0c2a3
source_character_count: 3077
content_path: cn/number-theory/section-field-algebraic-numbers-1-the-square-root-of-2-7e13a2f.md
relations:
- target: field-algebraic-numbers
  type: belongs_to
  label: 归属
  note: “2 的平方根”是“代数数论”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: concept-euclidean-algorithm
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“2 的平方根”显式引用“欧几里得算法与连分数（III.22）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 338
  count: 1
  evidence_en:
  - as a limit of various infinite sequences, one of which is given by the elegant continued fraction [III.22] √
- target: concept-l-functions
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“2 的平方根”显式引用“L 函数（III.47）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 339
  count: 1
  evidence_en:
  - general theory of analytic formulas for special values of L -functions [III.47], which plays the role of a bridge between
    the more algebraic and the more analytic sides
math_content_version: 0.5.0
source_catalog_id: section-field-algebraic-numbers-1-the-square-root-of-2-7e13a2f
definition_count: 1
theory_statement_count: 2
formula_count: 15
concept_marker_count: 8
expanded_reference_count: 2
formula_confidence:
  high: 8
  low: 5
  medium: 2
---

# 2 的平方根

> English: **The Square Root of 2**

## 概览

本节围绕“2 的平方根”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“代数数论”以及数论知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**数论**
- 原书位置：**IV.1 §1**
- 书中页码：**315**
- PDF 页码：**338**
- 作者：**Barry Mazur**
- 所属文章：**代数数论** / Algebraic Numbers

## 核心问题

- 整数解是否存在？
- 素数如何分布？
- 局部信息能否决定整体解？

## 直接联系

- **归属** → **代数数论**：“2 的平方根”是“代数数论”之下的原文章节节点。
- **书内交叉引用** → **欧几里得算法与连分数**：原书在“2 的平方根”中显式指向“欧几里得算法与连分数”（聚合 1 次）。
- **书内交叉引用** → **L 函数**：原书在“2 的平方根”中显式指向“L 函数”（聚合 1 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# The Square Root of 2：完整数学理论卡

> English: **The Square Root of 2**

## 来源与覆盖

- **原书位置:** IV.1 §1
- **数学分支:** number-theory
- **定义陈述:** 1
- **理论陈述:** 2
- **公式:** 15
- **概念标记:** 8
- **显式引用:** 2

## 严谨定义与定义性陈述

### D1. Definition 1

- **英文术语:** Definition 1
- **证据位置:** PDF p.338-339; confidence `medium`

**中文结构化表述：** “”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> The Golden Mean


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. equation-or-identity · PDF p.338 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
2 = |1 -i|,
```

- **原始转写:** `2 = |1 -i|,`
- **英文上下文:** 2 in various forms, e.g., √ (1)
- **转写说明:** clean mathematical typography

### F2. equation-or-identity · PDF p.338 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
2 = 1 +
```

- **原始转写:** `2 = 1 +`
- **英文上下文:** √. (2)
- **转写说明:** expression appears truncated

### F3. mathematical-expression · PDF p.338 · `high`

$$
...^{2 +}
$$

- **原始转写:** `2+...`
- **英文上下文:** 2+...
- **转写说明:** clean mathematical typography

### F4. equation-or-identity · PDF p.338 · `high`

$$
2X^{2} -Y^{2} = \pm 1
$$

- **原始转写:** `2X2-Y2= ±1`
- **英文上下文:** 2 + 2+... (3) ⎫
- **转写说明:** clean mathematical typography

### F5. equation-or-identity · PDF p.338 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
=_{2 5}= 1 1 + +\frac{1}{2}= 1.5,
```

- **原始转写:** `25== 1 1 + + 12= 1.5,`
- **英文上下文:** (3) ⎫ = 1.4, 2 +1
- **转写说明:** clean mathematical typography

### F6. equation-or-identity · PDF p.338 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
= 1.4,
```

- **原始转写:** `= 1.4,`
- **英文上下文:** 2= 1.5, 5= 1 + 2 +1 (4)
- **转写说明:** clean mathematical typography

### F7. equation-or-identity · PDF p.338 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
= 1.416 . . . .
```

- **原始转写:** `= 1.416....`
- **英文上下文:** ⎪⎪⎪⎪⎪⎪⎪⎪⎪⎭ 12= 1 + 2 + 2+1
- **转写说明:** clean mathematical typography

### F8. equation-or-identity · PDF p.338 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
=_{12} 1 +
```

- **原始转写:** `12= 1 +`
- **英文上下文:** (4) ⎪⎪⎪⎪⎪⎪⎪⎪⎪⎭ = 1.416.... 2 +
- **转写说明:** expression appears truncated

### F9. equation-or-identity · PDF p.338 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
X^{2} -Y^{2} =
```

- **原始转写:** `X2-Y2=`
- **英文上下文:** and you get 2X2-Y2= 0, an equation all of whose
- **转写说明:** expression appears truncated

### F10. equation-or-identity · PDF p.338 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
Y/X =
```

- **原始转写:** `Y/X =`
- **英文上下文:** positive real-number solutions (X, Y) have the ratio numbers but rather as obstructions to simple answers to questions in geometry. fractions (4) (these being alternately larger and smaller
- **转写说明:** expression appears truncated

### F11. limit · PDF p.338 · `high`

$$
2 = 1.414...
$$

- **原始转写:** `2 = 1.414...`
- **英文上下文:** √ 2 in the limit. Even
- **转写说明:** clean mathematical typography

### F12. limit · PDF p.338 · `medium`

$$
a/d
$$

- **原始转写:** `a/d`
- **英文上下文:** 2 in the limit. Even √
- **转写说明:** fragment, residual prose, or long multi-line expression

### F13. equation-or-identity · PDF p.339 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
2 + 1)= 1 -_{1}
```

- **原始转写:** `2 + 1)= 1 -1`
- **英文上下文:** √ log(3-1 5+ 1
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F14. mathematical-expression · PDF p.339 · `high`

$$
+ \cdot \cdot \cdot \pm _{9}\frac{1}{n}+ \cdot \cdot \cdot. (5)
$$

- **原始转写:** `9+ · · · ± 1n+ · · ·. (5)`
- **英文上下文:** 5+ 1 7+ 1 Here the n range over positive odd numbers, and the sign of the term ±1/n is plus if n has a remainder of
- **转写说明:** clean mathematical typography

### F15. mathematical-expression · PDF p.339 · `medium`

$$
\pm 1/n
$$

- **原始转写:** `±1/n`
- **英文上下文:** sign of the term ±1/n is plus if n has a remainder of
- **转写说明:** fragment, residual prose, or long multi-line expression


## 定理、命题与理论陈述

### T1. 公式性陈述 · PDF p.338-339 · `medium`

**中文导读：** 这是“The Square Root of 2”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> This elegant formula (5), which you are invited to “check out” at least to one digit accuracy with a calculator, is an instance of the powerful and general theory of analytic formulas for special values of L -functions [III.47], which plays the role of a bridge between the more algebraic and the more analytic sides of the story.

### T2. 公式性陈述 · PDF p.338-339 · `medium`

**中文导读：** 这是“The Square Root of 2”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> When we allude to this, below, we will call it “the analytic formula,” for short.


## 数学概念清单

- **zero — zero** · PDF p.338
- **数 — numbers** · PDF p.338
- **obstructions — obstructions** · PDF p.338
- **best approximant — best approximant** · PDF p.338
- **plus — plus** · PDF p.339
- **minus — minus** · PDF p.339
- **特殊值的解析公式 — analytic formulas for special values** · PDF p.339
- **of — of** · PDF p.339

## 展开的原书交叉引用

### R1. 欧几里得算法与连分数 (III.22)

- **对应英文:** The Euclidean Algorithm and Continued Fractions
- **图谱节点:** `concept-euclidean-algorithm`
- **出现次数:** 1
- **证据 PDF 页:** 338
> 原文在 PDF 第 338 页显式引用“欧几里得算法与连分数（III.22）”。

### R2. L 函数 (III.47)

- **对应英文:** L-Functions
- **图谱节点:** `concept-l-functions`
- **出现次数:** 1
- **证据 PDF 页:** 339
> 原文在 PDF 第 339 页显式引用“L 函数（III.47）”。


## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
