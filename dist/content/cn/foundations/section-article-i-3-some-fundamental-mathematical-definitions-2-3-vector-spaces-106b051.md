---
id: section-article-i-3-some-fundamental-mathematical-definitions-2-3-vector-spaces-106b051
lang: cn
name: 向量空间
name_other: Vector Spaces
name_cn: 向量空间
name_en: Vector Spaces
kind: section
kind_label: 原文章节
branch: foundations
branch_name: 基础、逻辑与集合
summary: 本节围绕“向量空间”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“若干基础数学定义”以及基础、逻辑与集合知识体系中的位置。
summary_cn: 本节围绕“向量空间”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“若干基础数学定义”以及基础、逻辑与集合知识体系中的位置。
summary_en: Within “Some Fundamental Mathematical Definitions,” this section develops the topic's definitions, questions,
  examples, and conceptual relationships for “Vector Spaces.” It is indexed as part of Foundations, Logic & Set Theory and
  connected to the source hierarchy and every explicit cross-reference detected in the book.
intuition: ''
objects:
- zero vector
- basis
- span
- independent
- dimen
- sion
- 无限 dimensional
- over
- latter
key_ideas: []
questions:
- 哪些命题能够被证明？
- 公理之间是否相容或独立？
- 无限对象应如何组织？
section: I.3 §2.3
book_page: 21
book_page_end: 22
pdf_page: 44
pdf_page_end: 45
author: null
status: null
status_cn: null
status_en: null
level: 4
value: 1.9200000000000002
color: '#a78bfa'
keywords:
- 向量空间
- Vector Spaces
- I.3 §2.3
- 若干基础数学定义
- Some Fundamental Mathematical Definitions
- zero vector
- basis
- span
- independent
- dimen
- sion
- 无限 dimensional
- over
- latter
source_synopsis_en: ''
outline: []
parent: section-article-i-3-some-fundamental-mathematical-definitions-2-four-important-algebraic-structures-2b63984
parent_article: overview-fundamental-definitions
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: 05e51f1080d04f37bbbf76c01a4b187e48b12800130f300dae1483d181471802
source_character_count: 7380
content_path: cn/foundations/section-article-i-3-some-fundamental-mathematical-definitions-2-3-vector-spaces-106b051.md
relations:
- target: section-article-i-3-some-fundamental-mathematical-definitions-2-four-important-algebraic-structures-2b63984
  type: belongs_to
  label: 归属
  note: “向量空间”是“四种重要的代数结构”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: core-vector-space
  type: explains
  label: 解释
  note: 原文章节“向量空间”直接解释或展开知识节点“向量空间”。
  directed: true
  weight: 0.78
  hidden: false
  layer: source-alignment
- target: section-field-algebraic-numbers-17-fields-of-algebraic-numbers-and-rings-of-algebra-3980ba9
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“向量空间”显式引用“Fields of Algebraic Numbers and Rings of Algebraic Integers（IV.1 §17）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 45
  count: 1
  evidence_en:
  - 'eralization is important and useful: see, for example, algebraic numbers [IV.1 §17].'
math_content_version: 0.5.0
source_catalog_id: section-article-i-3-some-fundamental-mathematical-definitions-2-3-vector-spaces-106b051
definition_count: 4
theory_statement_count: 2
formula_count: 21
concept_marker_count: 9
expanded_reference_count: 1
formula_confidence:
  high: 12
  medium: 6
  low: 3
---

# 向量空间

> English: **Vector Spaces**

## 概览

本节围绕“向量空间”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“若干基础数学定义”以及基础、逻辑与集合知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**基础、逻辑与集合**
- 原书位置：**I.3 §2.3**
- 书中页码：**21**
- PDF 页码：**44**
- 所属文章：**若干基础数学定义** / Some Fundamental Mathematical Definitions

## 核心问题

- 哪些命题能够被证明？
- 公理之间是否相容或独立？
- 无限对象应如何组织？

## 直接联系

- **归属** → **四种重要的代数结构**：“向量空间”是“四种重要的代数结构”之下的原文章节节点。
- **解释** → **向量空间**：原文章节“向量空间”直接解释或展开知识节点“向量空间”。
- **书内交叉引用** → **代数数域与代数整数环**：原书在“向量空间”中显式指向“代数数域与代数整数环”（聚合 1 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# Vector Spaces：完整数学理论卡

> English: **Vector Spaces**

## 来源与覆盖

- **原书位置:** I.3 §2.3
- **数学分支:** foundations
- **定义陈述:** 4
- **理论陈述:** 2
- **公式:** 21
- **概念标记:** 9
- **显式引用:** 1

## 严谨定义与定义性陈述

### D1. latter

- **英文术语:** latter
- **证据位置:** PDF p.44-45; confidence `medium`

**中文结构化表述：** “latter”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> The latter are known as scalars.

### D2. independent

- **英文术语:** independent
- **证据位置:** PDF p.44-45; confidence `medium`

**中文结构化表述：** “independent”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> If every vector is a linear combination then we say that the vectors v 1, v 2,..., v n span V, and if no vector is a linear combination in more than one way then we say that they are independent.

### D3. basis

- **英文术语:** basis
- **证据位置:** PDF p.44-45; confidence `high`

**中文结构化表述：** 原文将该对象命名为“basis”；严格条件见英文陈述。

**原文严谨表述：**

> The number of elements in a basis is called the dimension of V.

### D4. 无限 dimensional

- **英文术语:** infinite dimensional
- **证据位置:** PDF p.44-45; confidence `high`

**中文结构化表述：** 原文将该对象命名为“无限 dimensional”；严格条件见英文陈述。

**原文严谨表述：**

> A vector space that does not have a finite basis is called infinite dimensional.


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. mathematical-expression · PDF p.44 · `high`

$$
av + bw
$$

- **原始转写:** `av + bw`
- **英文上下文:** multiplication. To form the combination av + bw, first
- **转写说明:** clean mathematical typography

### F2. definition · PDF p.44 · `high`

$$
av + bw.
$$

- **原始转写:** `av + bw.`
- **英文上下文:** these resulting vectors to obtain the full combination the point you reach in the plane if you go a distance a in direction X and a distance b in direction Y (where if The definition of linear combination must obey cer-
- **转写说明:** clean mathematical typography

### F3. mathematical-expression · PDF p.44 · `medium`

$$
a(bv)
$$

- **原始转写:** `a(bv)`
- **英文上下文:** a(bv) and (ab)v are always equal. We also need two
- **转写说明:** fragment, residual prose, or long multi-line expression

### F4. equation-or-identity · PDF p.44 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
(a + b)v = av + bv and a(v + w) =
```

- **原始转写:** `(a + b)v = av + bv and a(v + w) =`
- **英文上下文:** and y stand for the unit vectors in directions X and Y, a(bv) and (ab)v are always equal. We also need two respectively, so their Cartesian coordinates are (1, 0)
- **转写说明:** expression appears truncated

### F5. mathematical-expression · PDF p.44 · `medium`

$$
(1, 0)
$$

- **原始转写:** `(1, 0)`
- **英文上下文:** respectively, so their Cartesian coordinates are (1, 0)
- **转写说明:** fragment, residual prose, or long multi-line expression

### F6. mathematical-expression · PDF p.45 · `high`

$$
av + aw
$$

- **原始转写:** `av + aw`
- **英文上下文:** av + aw for any scalars a and b and any vectors v
- **转写说明:** clean mathematical typography

### F7. mathematical-expression · PDF p.45 · `high`

$$
(x_{1},..., x_{n})
$$

- **原始转写:** `(x1,..., xn)`
- **英文上下文:** space of all sequences (x1,..., xn) of n real num-
- **转写说明:** clean mathematical typography

### F8. mathematical-expression · PDF p.45 · `high`

$$
(y_{1},..., y_{n})
$$

- **原始转写:** `(y1,..., yn)`
- **英文上下文:** bers. To add this to a sequence (y1,..., yn) one sim-
- **转写说明:** clean mathematical typography

### F9. mathematical-expression · PDF p.45 · `high`

$$
(x_{1} + y_{1},..., x_{n} + y_{n})
$$

- **原始转写:** `(x1 + y1,..., xn + yn)`
- **英文上下文:** space of all sequences (x1,..., xn) of n real numbers. To add this to a sequence (y1,..., yn) one simto multiply it by a scalar c one forms the sequence (cx1,..., cxn). This vector space is denoted Rn. Thus,
- **转写说明:** clean mathematical typography

### F10. mathematical-expression · PDF p.45 · `high`

$$
(cx_{1},..., cx_{n})
$$

- **原始转写:** `(cx1,..., cxn)`
- **英文上下文:** (cx1,..., cxn). This vector space is denoted Rn. Thus,
- **转写说明:** clean mathematical typography

### F11. equation-or-identity · PDF p.45 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
x+2y =
```

- **原始转写:** `x+2y =`
- **英文上下文:** pose one is presented with the two equations 3x+2y =
- **转写说明:** expression appears truncated

### F12. equation-or-identity · PDF p.45 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
x -y =
```

- **原始转写:** `x -y =`
- **英文上下文:** 6 and x -y = 7. The usual way to solve such a pair of
- **转写说明:** expression appears truncated

### F13. equation-or-identity · PDF p.45 · `high`

$$
L_{2} = R_{2},
$$

- **原始转写:** `L2 = R2,`
- **英文上下文:** choice of x and y, it is true that L1 = R1 and L2 = R2,
- **转写说明:** clean mathematical typography

### F14. equation-or-identity · PDF p.45 · `high`

$$
L_{1} = R_{1}
$$

- **原始转写:** `L1 = R1`
- **英文上下文:** choice of x and y, it is true that L1 = R1 and L2 = R2,
- **转写说明:** clean mathematical typography

### F15. equation-or-identity · PDF p.45 · `high`

$$
L_{1} + 2L_{2} = R_{1} + 2R_{2}
$$

- **原始转写:** `L1 + 2L2 = R1 + 2R2`
- **英文上下文:** then clearly L1 + 2L2 = R1 + 2R2, as the two sides of
- **转写说明:** clean mathematical typography

### F16. mathematical-expression · PDF p.45 · `high`

$$
a_{1}v_{1} + a_{2}v_{2} + \cdot \cdot \cdot + a_{n}v_{n}
$$

- **原始转写:** `a1v1 + a2v2 + · · · + anvn`
- **英文上下文:** tors v1, v2,..., vn with the following property: every vector in V can be written in exactly one way as a are two ways in which this can fail: there may be a vector that cannot be written as a linear combination
- **转写说明:** clean mathematical typography

### F17. definition · PDF p.45 · `high`

$$
a_{1} = a_{2} = \cdot \cdot \cdot = a_{n} = 0.
$$

- **原始转写:** `a1 = a2 = · · · = an = 0.`
- **英文上下文:** they are independent. An equivalent definition is that v1, v2,..., vn are independent if the only way of writ- The number of elements in a basis is called the dimension of V. It is not immediately obvious that there could
- **转写说明:** clean mathematical typography

### F18. mathematical-expression · PDF p.45 · `medium`

$$
(1, 2), (1, 3)
$$

- **原始转写:** `(1, 2), (1, 3)`
- **英文上下文:** for example, if we take the vectors (1, 2), (1, 3), and
- **转写说明:** fragment, residual prose, or long multi-line expression

### F19. mathematical-expression · PDF p.45 · `medium`

$$
(0, 0)
$$

- **原始转写:** `(0, 0)`
- **英文上下文:** (3, 1), then we can write (0, 0) as the linear combina-
- **转写说明:** fragment, residual prose, or long multi-line expression

### F20. mathematical-expression · PDF p.45 · `medium`

$$
(3, 1)
$$

- **原始转写:** `(3, 1)`
- **英文上下文:** (3, 1), then we can write (0, 0) as the linear combina-
- **转写说明:** fragment, residual prose, or long multi-line expression

### F21. mathematical-expression · PDF p.45 · `medium`

$$
(1, 2)-5(1, 3)-(3, 1)
$$

- **原始转写:** `(1, 2)-5(1, 3)-(3, 1)`
- **英文上下文:** tion 8(1, 2)-5(1, 3)-(3, 1). (To work this out one must
- **转写说明:** fragment, residual prose, or long multi-line expression


## 定理、命题与理论陈述

### T1. 公式性陈述 · PDF p.44-45 · `medium`

**中文导读：** 这是“Vector Spaces”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Addition of vectors must be commutative and associative, with an identity (the zero vector) and an inverse for each v (written - v).

### T2. 理论陈述 · PDF p.44-45 · `high`

**中文导读：** 这是“Vector Spaces”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Scalar multiplication must obey a sort of associative law, namely that a(b v) and (ab) v are always equal.


## 数学概念清单

- **zero vector — zero vector** · PDF p.44
- **basis — basis** · PDF p.45
- **span — span** · PDF p.45
- **independent — independent** · PDF p.45
- **dimen — dimen-** · PDF p.45
- **sion — sion** · PDF p.45
- **无限 dimensional — infinite dimensional** · PDF p.45
- **over — over** · PDF p.45
- **latter — latter** · PDF p.44

## 展开的原书交叉引用

### R1. Fields of Algebraic Numbers and Rings of Algebraic Integers (IV.1 §17)

- **对应英文:** Fields of Algebraic Numbers and Rings of Algebraic Integers
- **图谱节点:** `section-field-algebraic-numbers-17-fields-of-algebraic-numbers-and-rings-of-algebra-3980ba9`
- **出现次数:** 1
- **证据 PDF 页:** 45
> 原文在 PDF 第 45 页显式引用“Fields of Algebraic Numbers and Rings of Algebraic Integers（IV.1 §17）”。


## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
