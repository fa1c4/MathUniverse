---
id: section-concept-local-global-number-2-numbers-are-like-functions-ebcfd9f
lang: cn
name: 数如同函数
name_other: Numbers Are Like Functions
name_cn: 数如同函数
name_en: Numbers Are Like Functions
kind: section
kind_label: 原文章节
branch: number-theory
branch_name: 数论
summary: 本节围绕“数如同函数”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“数论中的局部与整体”以及数论知识体系中的位置。
summary_cn: 本节围绕“数如同函数”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“数论中的局部与整体”以及数论知识体系中的位置。
summary_en: Within “Local and Global in Number Theory,” this section develops the topic's definitions, questions, examples,
  and conceptual relationships for “Numbers Are Like Functions.” It is indexed as part of Number Theory and connected to the
  source hierarchy and every explicit cross-reference detected in the book.
intuition: ''
objects:
- 能够 be factored
- 素数
- 所有
- adic expansion
- adic expansions
- adic 数
- every prime 数
- 数
- 作为的thought
- adic 数，是平方
- num
- ber
- adic 数，是平方
- 若干
- adic 数 (which may depend
- rational
key_ideas: []
questions:
- 整数解是否存在？
- 素数如何分布？
- 局部信息能否决定整体解？
section: III.51 §2
book_page: 241
book_page_end: 243
pdf_page: 264
pdf_page_end: 266
author: Fernando Q. Gouvêa
status: null
status_cn: null
status_en: null
level: 3
value: 2.45
color: '#facc15'
keywords:
- 数如同函数
- Numbers Are Like Functions
- III.51 §2
- 数论中的局部与整体
- Local and Global in Number Theory
- 能够 be factored
- 素数
- 所有
- adic expansion
- adic expansions
- adic 数
- every prime 数
- 数
- 作为的thought
- adic 数，是平方
- num
- ber
- 若干
- adic 数 (which may depend
- rational
source_synopsis_en: ''
outline: []
parent: concept-local-global-number
parent_article: concept-local-global-number
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: c1abb23a44809b514856d9fc196b39ba91715bf8ed9cb1fb14533092adf82a3f
source_character_count: 6723
content_path: cn/number-theory/section-concept-local-global-number-2-numbers-are-like-functions-ebcfd9f.md
relations:
- target: concept-local-global-number
  type: belongs_to
  label: 归属
  note: “数如同函数”是“数论中的局部与整体”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: concept-irrational-transcendental
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“数如同函数”显式引用“无理数与超越数（III.41）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 264
  count: 1
  evidence_en:
  - functions like sin (x) were more like transcendental numbers [III.41] such as e or π . Dedekind and Weber pushed the idea
    that “functions
- target: result-riemann-roch
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“数如同函数”显式引用“黎曼–罗赫定理（V.31）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 264
  count: 1
  evidence_en:
  - tions were like more complicated kinds of number. elliptic functions [V.31], for example, were similar to certain kinds
    of algebraic number. On the other hand,
math_content_version: 0.5.0
source_catalog_id: section-concept-local-global-number-2-numbers-are-like-functions-ebcfd9f
definition_count: 5
theory_statement_count: 0
formula_count: 16
concept_marker_count: 16
expanded_reference_count: 2
formula_confidence:
  high: 11
  low: 2
  medium: 3
---

# 数如同函数

> English: **Numbers Are Like Functions**

## 概览

本节围绕“数如同函数”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“数论中的局部与整体”以及数论知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**数论**
- 原书位置：**III.51 §2**
- 书中页码：**241**
- PDF 页码：**264**
- 作者：**Fernando Q. Gouvêa**
- 所属文章：**数论中的局部与整体** / Local and Global in Number Theory

## 核心问题

- 整数解是否存在？
- 素数如何分布？
- 局部信息能否决定整体解？

## 直接联系

- **归属** → **数论中的局部与整体**：“数如同函数”是“数论中的局部与整体”之下的原文章节节点。
- **书内交叉引用** → **无理数与超越数**：原书在“数如同函数”中显式指向“无理数与超越数”（聚合 1 次）。
- **书内交叉引用** → **黎曼–罗赫定理**：原书在“数如同函数”中显式指向“黎曼–罗赫定理”（聚合 1 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# Numbers Are Like Functions：完整数学理论卡

> English: **Numbers Are Like Functions**

## 来源与覆盖

- **原书位置:** III.51 §2
- **数学分支:** number-theory
- **定义陈述:** 5
- **理论陈述:** 0
- **公式:** 16
- **概念标记:** 16
- **显式引用:** 2

## 严谨定义与定义性陈述

### D1. 所有

- **英文术语:** all
- **证据位置:** PDF p.264-266; confidence `medium`

**中文结构化表述：** “所有”的严格含义由下列英文陈述给出。

**原文严谨表述：**

> After all, an expression like 34 291 really means 34 291 = 1 + 9 · 10 + 2 · 10 2 + 4 · 10 3 + 3 · 10 4.

### D2. Definition 2

- **英文术语:** Definition 2
- **证据位置:** PDF p.264-266; confidence `medium`

**中文结构化表述：** “”的严格含义由下列英文陈述给出。

**原文严谨表述：**

> It is not clear quite what the equals sign means here, but in any case we have obtained an infinite expansion in powers of 11.

### D3. adic expansion

- **英文术语:** -adic expansion
- **证据位置:** PDF p.264-266; confidence `high`

**中文结构化表述：** 原文将该对象命名为“adic expansion”；严格条件见英文陈述。

**原文严谨表述：**

> It is called the 11 -adic expansion of 1 2.

### D4. adic expansions

- **英文术语:** -adic expansions
- **证据位置:** PDF p.264-266; confidence `medium`

**中文结构化表述：** “adic expansions”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> These we call their p -adic expansions.

### D5. Definition 5

- **英文术语:** Definition 5
- **证据位置:** PDF p.264-266; confidence `medium`

**中文结构化表述：** “”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> 718..., what we mean is that e = 2 + 7 · 10 - 1 + 1 · 10 - 2 + 8 · 10 - 3 + · · ·.


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. equation-or-identity · PDF p.265 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
=_{2} 6+5\cdot 11+5\cdot 11^{2} +5\cdot 11^{3} +5\cdot 11^{4} +5\cdot 11^{5} +\cdot \cdot \cdot .
```

- **原始转写:** `2= 6+5·11+5·112 +5·113 +5·114 +5·115 +· · ·.`
- **英文上下文:** of the remaining terms will have coefficient 5. In other words, It is not clear quite what the equals sign means here, but in any case we have obtained an infinite expansion
- **转写说明:** clean mathematical typography

### F2. equation-or-identity · PDF p.265 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
= 1 + 9 \cdot 10 + 2 \cdot 10^{2} + 4 \cdot 10^{3} + 3 \cdot 10^{4}.
```

- **原始转写:** `= 1 + 9 · 10 + 2 · 102+ 4 · 103+ 3 · 104.`
- **英文上下文:** the right direction. After all, an expression like 34 291 really means If we allow ourselves to think of 10 as being something like the variable x, this looks exactly like a polynomial.
- **转写说明:** clean mathematical typography

### F3. equation-or-identity · PDF p.265 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
\times 6 = 12 = 1 +
```

- **原始转写:** `× 6 = 12 = 1 +`
- **英文上下文:** all the rearranging (2 × 6 = 12 = 1 + 11, so carry a 1,
- **转写说明:** expression appears truncated

### F4. mathematical-expression · PDF p.265 · `medium`

$$
(x -a)
$$

- **原始转写:** `(x -a)`
- **英文上下文:** terms of different expressions (x -a), we can write
- **转写说明:** fragment, residual prose, or long multi-line expression

### F5. equation-or-identity · PDF p.265 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
= 4 + 4 \cdot 11 + 8 \cdot 11^{2} + 3 \cdot 11^{3} + 2 \cdot 11^{4}.
```

- **原始转写:** `= 4 + 4 · 11 + 8 · 112+ 3 · 113+ 2 · 114.`
- **英文上下文:** terms of different expressions (x -a), we can write numbers in other bases. For example, It is easy to see how to find this expansion. First, divide 34 291 by 11, and look at the remainder. It is 4. That
- **转写说明:** clean mathematical typography

### F6. equation-or-identity · PDF p.265 · `high`

$$
-4 = 34 287 = 3117 \cdot 11.
$$

- **原始转写:** `-4 = 34 287 = 3117 · 11.`
- **英文上下文:** is our first term. Next, subtract 4 from the original number to get something divisible by 11: Now divide 3117 by 11 to find the next remainder, which will give the second term. Keep repeating this
- **转写说明:** clean mathematical typography

### F7. mathematical-expression · PDF p.265 · `medium`

$$
(x -2)
$$

- **原始转写:** `(x -2)`
- **英文上下文:** (x -2), because 10 can be factored, while (x -2) can-
- **转写说明:** fragment, residual prose, or long multi-line expression

### F8. mathematical-expression · PDF p.265 · `high`

$$
(x^{2} -3x + 2),
$$

- **原始转写:** `(x2-3x + 2),`
- **英文上下文:** ing to express a polynomial in powers of (x2-3x + 2),
- **转写说明:** clean mathematical typography

### F9. mathematical-expression · PDF p.265 · `medium`

$$
(x-1)(x-2)
$$

- **原始转写:** `(x-1)(x-2)`
- **英文上下文:** which factors as (x-1)(x-2). Such an expansion is not
- **转写说明:** fragment, residual prose, or long multi-line expression

### F10. mathematical-expression · PDF p.265 · `high`

$$
-_{2}r
$$

- **原始转写:** `2-r`
- **英文上下文:** is to find the remainder, that is, to find a number r (between 0 and 10) such that1 Well,1 2-6 = -11
- **转写说明:** clean mathematical typography

### F11. equation-or-identity · PDF p.265 · `high`

$$
-_{2}6 = -\frac{11}{2}= -^{1}
$$

- **原始转写:** `2-6 = -112= -1`
- **英文上下文:** 2-r is divisible by 11. Well,1 2· 11. So the first term is 6. (To see what is meant by divisibility here, consider what
- **转写说明:** clean mathematical typography

### F12. equation-or-identity · PDF p.265 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
= 2.718 . . . ,
```

- **原始转写:** `= 2.718...,`
- **英文上下文:** their decimal expansions. When we write e = 2.718...,
- **转写说明:** clean mathematical typography

### F13. equation-or-identity · PDF p.265 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
r = 6.)
```

- **原始转写:** `r = 6.)`
- **英文上下文:** 22, which has a factor of 11 in the denominator. It is this that is not allowed and that does not happen when Now we repeat with the quotient, which was -1 2. We
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F14. equation-or-identity · PDF p.265 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
= 2 + 7 \cdot 10^{- 1} + 1 \cdot 10^{- 2} + 8 \cdot 10^{- 3} + \cdot \cdot \cdot .
```

- **原始转写:** `= 2 + 7 · 10-1+ 1 · 10-2+ 8 · 10-3+ · · ·.`
- **英文上下文:** their decimal expansions. When we write e = 2.718..., what we mean is that The set of all such expansions is the set of all real numbers. It contains all the rational numbers, but is much
- **转写说明:** clean mathematical typography

### F15. equation-or-identity · PDF p.265 · `high`

$$
-_{2}5 = -\frac{11}{2}= -^{1}
$$

- **原始转写:** `2-5 = -112= -1`
- **英文上下文:** 2. We see that -1 2· 11. So the second term will be 5 · 11. But now we find ourselves having to do
- **转写说明:** clean mathematical typography

### F16. equation-or-identity · PDF p.266 · `high`

$$
x = y^{2}
$$

- **原始转写:** `x = y2`
- **英文上下文:** y, so x = y2. Since all rational numbers are also p-adic,
- **转写说明:** clean mathematical typography


## 定理、命题与理论陈述

本条目未检测到显式定理性陈述。

## 数学概念清单

- **能够 be factored — can be factored** · PDF p.265
- **素数 — prime number** · PDF p.265
- **所有 — all** · PDF p.265
- **adic expansion — -adic expansion** · PDF p.265
- **adic expansions — -adic expansions** · PDF p.265
- **adic 数 — -adic numbers** · PDF p.265
- **every prime 数 — for every prime number** · PDF p.266
- **数 — the number** · PDF p.266
- **作为的thought — thought of as a** · PDF p.266
- **adic 数，是平方 — -adic number, is a square** · PDF p.266
- **num — the num-** · PDF p.266
- **ber — ber** · PDF p.266
- **adic 数，是平方 — -adic number, is the square of** · PDF p.266
- **若干 — some** · PDF p.266
- **adic 数 (which may depend — -adic number (which may depend on** · PDF p.266
- **rational — rational** · PDF p.266

## 展开的原书交叉引用

### R1. 无理数与超越数 (III.41)

- **对应英文:** Irrational and Transcendental Numbers
- **图谱节点:** `concept-irrational-transcendental`
- **出现次数:** 1
- **证据 PDF 页:** 264
> 原文在 PDF 第 264 页显式引用“无理数与超越数（III.41）”。

### R2. 黎曼-罗赫定理 (V.31)

- **对应英文:** The Riemann-Roch Theorem
- **图谱节点:** `result-riemann-roch`
- **出现次数:** 1
- **证据 PDF 页:** 264
> 原文在 PDF 第 264 页显式引用“黎曼-罗赫定理（V.31）”。


## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
