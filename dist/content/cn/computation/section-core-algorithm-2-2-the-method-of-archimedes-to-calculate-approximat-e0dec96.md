---
id: section-core-algorithm-2-2-the-method-of-archimedes-to-calculate-approximat-e0dec96
lang: cn
name: 阿基米德计算 π 的方法：近似与有限性
name_other: 'The Method of Archimedes to Calculate π : Approximation and Finiteness'
name_cn: 阿基米德计算 π 的方法：近似与有限性
name_en: 'The Method of Archimedes to Calculate π : Approximation and Finiteness'
kind: section
kind_label: 原文章节
branch: computation
branch_name: 计算、算法与数值
summary: 本节围绕“阿基米德计算 π 的方法：近似与有限性”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“算法的发展”以及计算、算法与数值知识体系中的位置。
summary_cn: 本节围绕“阿基米德计算 π 的方法：近似与有限性”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“算法的发展”以及计算、算法与数值知识体系中的位置。
summary_en: 'Within “Algorithms,” this section develops the topic''s definitions, questions, examples, and conceptual relationships
  for “The Method of Archimedes to Calculate π : Approximation and Finiteness.” It is indexed as part of Computation, Algorithms
  & Numerics and connected to the source hierarchy and every explicit cross-reference detected in the book.'
intuition: ''
objects:
- converges
- 离散算法
- 数值算法
key_ideas: []
questions:
- 问题是否可计算？
- 算法需要多少时间和空间？
- 近似误差是否稳定？
section: II.4 §2.2
book_page: 108
book_page_end: 109
pdf_page: 131
pdf_page_end: 132
author: Jean-Luc Chabert
status: null
status_cn: null
status_en: null
level: 4
value: 1.9200000000000002
color: '#8b5cf6'
keywords:
- 阿基米德计算 π 的方法：近似与有限性
- 'The Method of Archimedes to Calculate π : Approximation and Finiteness'
- II.4 §2.2
- 算法的发展
- Algorithms
- converges
- 离散算法
- 数值算法
source_synopsis_en: ''
outline: []
parent: section-core-algorithm-2-three-historical-examples-712c042
parent_article: history-algorithms
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: 1bfb64ec7e4ed36f9577180567b9f9cadc3c589174e7fb28e176302d77747245
source_character_count: 2188
content_path: cn/computation/section-core-algorithm-2-2-the-method-of-archimedes-to-calculate-approximat-e0dec96.md
relations:
- target: section-core-algorithm-2-three-historical-examples-712c042
  type: belongs_to
  label: 归属
  note: “阿基米德计算 π 的方法：近似与有限性”是“三个历史实例”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: field-numerical-analysis
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“阿基米德计算 π 的方法：近似与有限性”显式引用“数值分析（IV.21）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 132
  count: 1
  evidence_en:
  - are algorithms that are used to compute numbers that are not integers (see numerical analysis [IV.21]). 2.3
- target: concept-pi
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“阿基米德计算 π 的方法：近似与有限性”显式引用“圆周率 π（III.70）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 132
  count: 1
  evidence_en:
  - Algorithms the eighteenth century (see [III.70]). Let us see how Archimedes, in the third century b.c.e. , obtained the
math_content_version: 0.5.0
source_catalog_id: section-core-algorithm-2-2-the-method-of-archimedes-to-calculate-approximat-e0dec96
definition_count: 1
theory_statement_count: 0
formula_count: 6
concept_marker_count: 3
expanded_reference_count: 2
formula_confidence:
  high: 6
---

# 阿基米德计算 π 的方法：近似与有限性

> English: **The Method of Archimedes to Calculate π : Approximation and Finiteness**

## 概览

本节围绕“阿基米德计算 π 的方法：近似与有限性”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“算法的发展”以及计算、算法与数值知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**计算、算法与数值**
- 原书位置：**II.4 §2.2**
- 书中页码：**108**
- PDF 页码：**131**
- 作者：**Jean-Luc Chabert**
- 所属文章：**算法的发展** / Algorithms

## 核心问题

- 问题是否可计算？
- 算法需要多少时间和空间？
- 近似误差是否稳定？

## 直接联系

- **归属** → **三个历史实例**：“阿基米德计算 π 的方法：近似与有限性”是“三个历史实例”之下的原文章节节点。
- **书内交叉引用** → **数值分析**：原书在“阿基米德计算 π 的方法：近似与有限性”中显式指向“数值分析”（聚合 1 次）。
- **书内交叉引用** → **圆周率 π**：原书在“阿基米德计算 π 的方法：近似与有限性”中显式指向“圆周率 π”（聚合 1 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# The Method of Archimedes to Calculate π : Approximation and Finiteness：完整数学理论卡

> English: **The Method of Archimedes to Calculate π : Approximation and Finiteness**

## 来源与覆盖

- **原书位置:** II.4 §2.2
- **数学分支:** computation
- **定义陈述:** 1
- **理论陈述:** 0
- **公式:** 6
- **概念标记:** 3
- **显式引用:** 2

## 严谨定义与定义性陈述

### D1. Definition 1

- **英文术语:** Definition 1
- **证据位置:** PDF p.131-132; confidence `medium`

**中文结构化表述：** “”采用英文陈述中给出的记号。

**原文严谨表述：**

> Approximation and Finiteness The ratio of the circumference of a circle to the diameter is a constant that has been denoted by π since II.4.


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. mathematical-expression · PDF p.132 · `high`

$$
3 +^{10}
$$

- **原始转写:** `3 +10`
- **英文上下文:** 3 +10
- **转写说明:** clean mathematical typography

### F2. inequality · PDF p.132 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
\le _{71}\pi \le 3 + 1
```

- **原始转写:** `71⩽π ⩽3 + 1`
- **英文上下文:** ninety-six-sided polygons, obtaining the estimates 3 +10 7. This process clearly involves iteration, but is it right
- **转写说明:** clean mathematical typography

### F3. equation-or-identity · PDF p.132 · `high`

$$
p -1 = 0,
$$

- **原始转写:** `p -1 = 0,`
- **英文上下文:** than 10p -1). This gives him the equation 10p -1 = 0,
- **转写说明:** clean mathematical typography

### F4. equation-or-identity · PDF p.132 · `high`

$$
x = 2.1 + q,
$$

- **原始转写:** `x = 2.1 + q,`
- **英文上下文:** for x. He then repeats the process, writing x = 2.1 + q,
- **转写说明:** clean mathematical typography

### F5. equation-or-identity · PDF p.132 · `high`

$$
f(x) = 0
$$

- **原始转写:** `f(x) = 0`
- **英文上下文:** self did not do so. A root x of the equation f(x) = 0
- **转写说明:** clean mathematical typography

### F6. equation-or-identity · PDF p.132 · `high`

$$
y = f(x)
$$

- **原始转写:** `y = f(x)`
- **英文上下文:** y = f(x) intersects the x-axis. If you start with an
- **转写说明:** clean mathematical typography


## 定理、命题与理论陈述

本条目未检测到显式定理性陈述。

## 数学概念清单

- **converges — converges** · PDF p.132
- **离散算法 — discrete algorithms** · PDF p.132
- **数值算法 — numerical algorithms** · PDF p.132

## 展开的原书交叉引用

### R1. 圆周率 π (III.70)

- **对应英文:** π
- **图谱节点:** `concept-pi`
- **出现次数:** 1
- **证据 PDF 页:** 132
> 原文在 PDF 第 132 页显式引用“圆周率 π（III.70）”。

### R2. 数值分析 (IV.21)

- **对应英文:** Numerical Analysis
- **图谱节点:** `field-numerical-analysis`
- **出现次数:** 1
- **证据 PDF 页:** 132
> 原文在 PDF 第 132 页显式引用“数值分析（IV.21）”。


## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
