---
id: section-field-high-dimensional-geometry-6-deviation-in-probability-affeb8e
lang: cn
name: 概率中的偏差
name_other: Deviation in Probability
name_cn: 概率中的偏差
name_en: Deviation in Probability
kind: section
kind_label: 原文章节
branch: geometry
branch_name: 几何
summary: 本节围绕“概率中的偏差”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“高维几何及其概率类比”以及几何知识体系中的位置。
summary_cn: 本节围绕“概率中的偏差”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“高维几何及其概率类比”以及几何知识体系中的位置。
summary_en: Within “High-Dimensional Geometry and Its Probabilistic Analogues,” this section develops the topic's definitions,
  questions, examples, and conceptual relationships for “Deviation in Probability.” It is indexed as part of Geometry and
  connected to the source hierarchy and every explicit cross-reference detected in the book.
intuition: ''
objects:
- 标准正态曲线
- 中心极限定理
- uniform
- chance
- volume
- 所有
- any
- 新
- independently
- uniformly
- convex
- rapid mixing
key_ideas: []
questions:
- 空间局部与整体怎样连接？
- 曲率如何控制形状？
- 几何对象如何分类？
section: IV.26 §6
book_page: 677
book_page_end: 680
pdf_page: 700
pdf_page_end: 703
author: Keith Ball
status: null
status_cn: null
status_en: null
level: 3
value: 2.45
color: '#38bdf8'
keywords:
- 概率中的偏差
- Deviation in Probability
- IV.26 §6
- 高维几何及其概率类比
- High-Dimensional Geometry and Its Probabilistic Analogues
- 标准正态曲线
- 中心极限定理
- uniform
- chance
- volume
- 所有
- any
- 新
- independently
- uniformly
- convex
- rapid mixing
source_synopsis_en: ''
outline: []
parent: field-high-dimensional-geometry
parent_article: field-high-dimensional-geometry
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: b3111151c7c4516519de926bdd0fb02de24ab6d42522d76af3138d177d6a5294
source_character_count: 12022
content_path: cn/geometry/section-field-high-dimensional-geometry-6-deviation-in-probability-affeb8e.md
relations:
- target: field-high-dimensional-geometry
  type: belongs_to
  label: 归属
  note: “概率中的偏差”是“高维几何及其概率类比”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: concept-probability-distributions
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“概率中的偏差”显式引用“概率分布（III.71）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 700
  count: 1
  evidence_en:
  - basic probabilistic concepts are discussed in probability distributions [III.71].) The coin-tossing principle, or its
    generalization to other random experiments, is
- target: concept-simplex-algorithm
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“概率中的偏差”显式引用“单纯形算法（III.84）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 702
  count: 1
  evidence_en:
  - ume calculation. The problem may sound specialized, but it arises in linear programming [III.84] (which alone is sufficient
    reason to justify the expenditure of
math_content_version: 0.5.0
source_catalog_id: section-field-high-dimensional-geometry-6-deviation-in-probability-affeb8e
definition_count: 6
theory_statement_count: 14
formula_count: 11
concept_marker_count: 12
expanded_reference_count: 2
formula_confidence:
  medium: 3
  low: 2
  high: 6
---

# 概率中的偏差

> English: **Deviation in Probability**

## 概览

本节围绕“概率中的偏差”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“高维几何及其概率类比”以及几何知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**几何**
- 原书位置：**IV.26 §6**
- 书中页码：**677**
- PDF 页码：**700**
- 作者：**Keith Ball**
- 所属文章：**高维几何及其概率类比** / High-Dimensional Geometry and Its Probabilistic Analogues

## 核心问题

- 空间局部与整体怎样连接？
- 曲率如何控制形状？
- 几何对象如何分类？

## 直接联系

- **归属** → **高维几何及其概率类比**：“概率中的偏差”是“高维几何及其概率类比”之下的原文章节节点。
- **书内交叉引用** → **概率分布**：原书在“概率中的偏差”中显式指向“概率分布”（聚合 1 次）。
- **书内交叉引用** → **单纯形算法**：原书在“概率中的偏差”中显式指向“单纯形算法”（聚合 1 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# Deviation in Probability：完整数学理论卡

> English: **Deviation in Probability**

## 来源与覆盖

- **原书位置:** IV.26 §6
- **数学分支:** geometry
- **定义陈述:** 6
- **理论陈述:** 14
- **公式:** 11
- **概念标记:** 12
- **显式引用:** 2

## 严谨定义与定义性陈述

### D1. 所有

- **英文术语:** all
- **证据位置:** PDF p.700-703; confidence `high`

**中文结构化表述：** 原文将该对象命名为“所有”；严格条件见英文陈述。

**原文严谨表述：**

> The number 2 is called the closer and closer to expected number of heads per toss.

### D2. 所有

- **英文术语:** all
- **证据位置:** PDF p.700-703; confidence `high`

**中文结构化表述：** 原文将该对象命名为“所有”；严格条件见英文陈述。

**原文严谨表述：**

> (Independence and other basic probabilistic concepts are discussed in probability distributions [III.71].) The coin-tossing principle, or its generalization to other random experiments, is called the strong law of large numbers.

### D3. 所有

- **英文术语:** all
- **证据位置:** PDF p.700-703; confidence `medium`

**中文结构化表述：** “所有”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> Instead of thinking of them as independent random choices, we can consider the point (x 1,..., x n) as a randomly chosen point inside the cube that consists of all points whose coordinates lie between - 1 and 1.

### D4. 所有

- **英文术语:** all
- **证据位置:** PDF p.700-703; confidence `medium`

**中文结构化表述：** “所有”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> The expresn sion (1 / √ n) i = 1 x i measures the distance of the random point from a certain (n - 1) -dimensional “plane,” which consists of all points whose coordinates add up to zero (the two-dimensional case is shown in fign ure 11).

### D5. 所有

- **英文术语:** all
- **证据位置:** PDF p.700-703; confidence `medium`

**中文结构化表述：** “所有”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> The present situation is really the same, because each part of the shaded set consists of those points that are more than ε away from whichever half of the cube lies on the other side of the plane.

### D6. rapid mixing

- **英文术语:** rapid mixing
- **证据位置:** PDF p.700-703; confidence `high`

**中文结构化表述：** 原文将该对象命名为“rapid mixing”；严格条件见英文陈述。

**原文严谨表述：**

> In order to guarantee this rapid mixing, as it is called, we need an isoperimetric principle or deviation principle.


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. mathematical-expression · PDF p.701 · `medium`

$$
(1,1)
$$

- **原始转写:** `(1,1)`
- **英文上下文:** IV. Branches of Mathematics (-1,1) ε
- **转写说明:** fragment, residual prose, or long multi-line expression

### F2. mathematical-expression · PDF p.701 · `medium`

$$
(-1,1)
$$

- **原始转写:** `(-1,1)`
- **英文上下文:** Branches of Mathematics (1,1) ε Plane: x + y = 0
- **转写说明:** fragment, residual prose, or long multi-line expression

### F3. mathematical-expression · PDF p.701 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
2\pi \exp(-^{1}
```

- **原始转写:** `2πexp(-1`
- **英文上下文:** the so-called standard normal curve, whose equation is 2x2). √
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F4. mathematical-expression · PDF p.701 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
x_{2}^{2}).
```

- **原始转写:** `2x2).`
- **英文上下文:** is 2πexp(-1 √ y =
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F5. mathematical-expression · PDF p.701 · `high`

$$
-2n\varepsilon ^{2}
$$

- **原始转写:** `-2nε2`
- **英文上下文:** is at most e-2nε2. This closely resembles the geometric
- **转写说明:** clean mathematical typography

### F6. mathematical-expression · PDF p.701 · `high`

$$
(x_{1},..., x_{n})
$$

- **原始转写:** `(x1,..., xn)`
- **英文上下文:** can consider the point (x1,..., xn) as a randomly cho-
- **转写说明:** clean mathematical typography

### F7. mathematical-expression · PDF p.701 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
\sqrt{}n.
```

- **原始转写:** `√n.`
- **英文上下文:** and the ball contain essentially the same information; what is different is that the cube is bigger than the ball In the case of the ball we were able to prove a deviation estimate for any set occupying half the ball, not
- **转写说明:** clean mathematical typography

### F8. mathematical-expression · PDF p.701 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
(1/\sqrt{}n)
```

- **原始转写:** `(1/√n)`
- **英文上下文:** whose coordinates lie between -1 and 1. The expresn i=1ximeasures the distance of the random point from a certain (n -1)-dimensional “plane,”
- **转写说明:** clean mathematical typography

### F9. equation-or-identity · PDF p.701 · `high`

$$
x_{i = 1 i}
$$

- **原始转写:** `i=1xi`
- **英文上下文:** i=1ximeasures the distance of the ran-
- **转写说明:** clean mathematical typography

### F10. mathematical-expression · PDF p.701 · `medium`

$$
(n -1)
$$

- **原始转写:** `(n -1)`
- **英文上下文:** dom point from a certain (n -1)-dimensional “plane,”
- **转写说明:** fragment, residual prose, or long multi-line expression

### F11. mathematical-expression · PDF p.702 · `high`

$$
-\varepsilon ^{2}/16
$$

- **原始转写:** `-ε2/16`
- **英文上下文:** C is less than 2e-ε2/16. This statement looks like the
- **转写说明:** clean mathematical typography


## 定理、命题与理论陈述

### T1. 理论陈述 · PDF p.700-703 · `high`

**中文导读：** 这是“Deviation in Probability”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> (Independence and other basic probabilistic concepts are discussed in probability distributions [III.71].) The coin-tossing principle, or its generalization to other random experiments, is called the strong law of large numbers.

### T2. 理论陈述 · PDF p.700-703 · `high`

**中文导读：** 这是“Deviation in Probability”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> The strong law of large numbers for coin tosses is fairly simple to demonstrate.

### T3. 理论陈述 · PDF p.700-703 · `high`

**中文导读：** 这是“Deviation in Probability”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> As we would expect from the strong law of large numbers, the taller bars are concentrated near the middle.

### T4. 定理 · PDF p.700-703 · `high`

**中文导读：** 这是“Deviation in Probability”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> It is a shifted and rescaled copy of 0.15 Probability 0.10 0.05 Number of heads Figure 10 Twenty tosses of a fair coin. the so-called standard normal curve, whose equation is 2 π exp (- 1 2 x 2). √ y = The fact that the curve approximates coin-tossing probabilities is an example of the most important principle in probability theory: the central limit theorem.

### T5. 理论陈述 · PDF p.700-703 · `medium`

**中文导读：** 这是“Deviation in Probability”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> This states that whenever we add up a large number of small independent random quantities, the result has a distribution that is approximated by a normal curve.

### T6. 定理 · PDF p.700-703 · `high`

**中文导读：** 这是“Deviation in Probability”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> The simplest way to see why a version of the central limit theorem might apply to geometry is to replace the toss of a coin by a different random experiment.

### T7. 理论陈述 · PDF p.700-703 · `medium`

**中文导读：** 这是“Deviation in Probability”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> When we discussed the geometric deviation principle, we estimated the volume of the set of points (5) which were more than ε away from a set C which occupied half the ball.

### T8. 定理 · PDF p.700-703 · `high`

**中文导读：** 这是“Deviation in Probability”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Arguments akin to the central limit theorem show that if we cut the cube in half with a plane, then the set of points which lie more than a distance ε from one of the halves has volume no more than e - ε 2.

### T9. 理论陈述 · PDF p.700-703 · `medium`

**中文导读：** 这是“Deviation in Probability”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> The estimate implies that if you take any plane through the center of the cube, then most points in the cube will be at a distance of less than 2 from it.

### T10. 理论陈述 · PDF p.700-703 · `medium`

**中文导读：** 这是“Deviation in Probability”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Among other things, the argument uses a principle which goes back to the early days of large-deviation theory in the work of Donsker and Varadhan.

### T11. 理论陈述 · PDF p.700-703 · `medium`

**中文导读：** 这是“Deviation in Probability”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> In principle, more or less precise estimates are known for the probability that a sum of independent random variables deviates from its expectation by a given amount, in terms of the original distribution of the variables.

### T12. 理论陈述 · PDF p.700-703 · `medium`

**中文导读：** 这是“Deviation in Probability”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> In principle, one can calculate the volume of a set by laying over it a very fine grid, and counting how many grid points fall into the set.

### T13. 理论陈述 · PDF p.700-703 · `medium`

**中文导读：** 这是“Deviation in Probability”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> In order to guarantee this rapid mixing, as it is called, we need an isoperimetric principle or deviation principle.

### T14. 理论陈述 · PDF p.700-703 · `medium`

**中文导读：** 这是“Deviation in Probability”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> A geometric deviation principle of the kind alluded to above would make it possible to estimate the efficiency of these random walks almost perfectly.


## 数学概念清单

- **标准正态曲线 — standard normal curve** · PDF p.701
- **中心极限定理 — central limit theorem** · PDF p.701
- **uniform — uniform** · PDF p.701
- **chance — chance** · PDF p.701
- **volume — volume** · PDF p.701
- **所有 — all** · PDF p.701
- **any — any** · PDF p.701
- **新 — new** · PDF p.702
- **independently — independently** · PDF p.702
- **uniformly — uniformly** · PDF p.702
- **convex — convex** · PDF p.702
- **rapid mixing — rapid mixing** · PDF p.702

## 展开的原书交叉引用

### R1. 概率分布 (III.71)

- **对应英文:** Probability Distributions
- **图谱节点:** `concept-probability-distributions`
- **出现次数:** 1
- **证据 PDF 页:** 700
> 原文在 PDF 第 700 页显式引用“概率分布（III.71）”。

### R2. 单纯形算法 (III.84)

- **对应英文:** The Simplex Algorithm
- **图谱节点:** `concept-simplex-algorithm`
- **出现次数:** 1
- **证据 PDF 页:** 702
> 原文在 PDF 第 702 页显式引用“单纯形算法（III.84）”。


## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
