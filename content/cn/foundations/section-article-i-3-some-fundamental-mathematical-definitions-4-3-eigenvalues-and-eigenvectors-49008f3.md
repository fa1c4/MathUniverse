---
id: section-article-i-3-some-fundamental-mathematical-definitions-4-3-eigenvalues-and-eigenvectors-49008f3
lang: cn
name: 特征值与特征向量
name_other: Eigenvalues and Eigenvectors
name_cn: 特征值与特征向量
name_en: Eigenvalues and Eigenvectors
kind: section
kind_label: 原文章节
branch: foundations
branch_name: 基础、逻辑与集合
summary: 本节围绕“特征值与特征向量”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“若干基础数学定义”以及基础、逻辑与集合知识体系中的位置。
summary_cn: 本节围绕“特征值与特征向量”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“若干基础数学定义”以及基础、逻辑与集合知识体系中的位置。
summary_en: Within “Some Fundamental Mathematical Definitions,” this section develops the topic's definitions, questions,
  examples, and conceptual relationships for “Eigenvalues and Eigenvectors.” It is indexed as part of Foundations, Logic &
  Set Theory and connected to the source hierarchy and every explicit cross-reference detected in the book.
intuition: ''
objects:
- eigenvector
- eigenvalue
key_ideas: []
questions:
- 哪些命题能够被证明？
- 公理之间是否相容或独立？
- 无限对象应如何组织？
section: I.3 §4.3
book_page: 30
book_page_end: 30
pdf_page: 53
pdf_page_end: 53
author: null
status: null
status_cn: null
status_en: null
level: 4
value: 1.9200000000000002
color: '#a78bfa'
keywords:
- 特征值与特征向量
- Eigenvalues and Eigenvectors
- I.3 §4.3
- 若干基础数学定义
- Some Fundamental Mathematical Definitions
- eigenvector
- eigenvalue
source_synopsis_en: ''
outline: []
parent: section-article-i-3-some-fundamental-mathematical-definitions-4-functions-between-algebraic-structures-831788c
parent_article: overview-fundamental-definitions
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: eb28cbe2cecb26819c9bc276259a792e7b24ebe577f46a2bd6a51b53d1ced12b
source_character_count: 3287
content_path: cn/foundations/section-article-i-3-some-fundamental-mathematical-definitions-4-3-eigenvalues-and-eigenvectors-49008f3.md
relations:
- target: section-article-i-3-some-fundamental-mathematical-definitions-4-functions-between-algebraic-structures-831788c
  type: belongs_to
  label: 归属
  note: “特征值与特征向量”是“代数结构之间的映射”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: core-eigen
  type: explains
  label: 解释
  note: 原文章节“特征值与特征向量”直接解释或展开知识节点“特征值与特征向量”。
  directed: true
  weight: 0.78
  hidden: false
  layer: source-alignment
- target: concept-exp-log
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“特征值与特征向量”显式引用“指数函数与对数函数（III.25）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 53
  count: 1
  evidence_en:
  - 'The second example concerns the interesting property of the exponential function [III.25] e x : that its derivative is
    the same function. In other words, if'
- target: application-algorithm-design
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“特征值与特征向量”显式引用“算法设计的数学（VII.5）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 53
  count: 1
  evidence_en:
  - order. Details can be found in the mathematics of algorithm design [VII.5]. The second example concerns the interesting
    prop-
math_content_version: 0.5.0
source_catalog_id: section-article-i-3-some-fundamental-mathematical-definitions-4-3-eigenvalues-and-eigenvectors-49008f3
definition_count: 1
theory_statement_count: 0
formula_count: 10
concept_marker_count: 2
expanded_reference_count: 2
formula_confidence:
  high: 9
  low: 1
---

# 特征值与特征向量

> English: **Eigenvalues and Eigenvectors**

## 概览

本节围绕“特征值与特征向量”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“若干基础数学定义”以及基础、逻辑与集合知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**基础、逻辑与集合**
- 原书位置：**I.3 §4.3**
- 书中页码：**30**
- PDF 页码：**53**
- 所属文章：**若干基础数学定义** / Some Fundamental Mathematical Definitions

## 核心问题

- 哪些命题能够被证明？
- 公理之间是否相容或独立？
- 无限对象应如何组织？

## 直接联系

- **归属** → **代数结构之间的映射**：“特征值与特征向量”是“代数结构之间的映射”之下的原文章节节点。
- **解释** → **特征值与特征向量**：原文章节“特征值与特征向量”直接解释或展开知识节点“特征值与特征向量”。
- **书内交叉引用** → **指数函数与对数函数**：原书在“特征值与特征向量”中显式指向“指数函数与对数函数”（聚合 1 次）。
- **书内交叉引用** → **算法设计的数学**：原书在“特征值与特征向量”中显式指向“算法设计的数学”（聚合 1 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# Eigenvalues and Eigenvectors：完整数学理论卡

> English: **Eigenvalues and Eigenvectors**

## 来源与覆盖

- **原书位置:** I.3 §4.3
- **数学分支:** foundations
- **定义陈述:** 1
- **理论陈述:** 0
- **公式:** 10
- **概念标记:** 2
- **显式引用:** 2

## 严谨定义与定义性陈述

### D1. eigenvalue

- **英文术语:** eigenvalue
- **证据位置:** PDF p.53; confidence `high`

**中文结构化表述：** 原文将该对象命名为“eigenvalue”；严格条件见英文陈述。

**原文严谨表述：**

> The scalar in question is called the eigenvalue corresponding to v.


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. mathematical-expression · PDF p.53 · `high`

$$
S : V \to V
$$

- **原始转写:** `S : V →V`
- **英文上下文:** Let V be a vector space and let S : V →V be a lin-
- **转写说明:** clean mathematical typography

### F2. equation-or-identity · PDF p.53 · `high`

$$
Sv = \lambda v
$$

- **原始转写:** `Sv = λv`
- **英文上下文:** v; that is, Sv = λv for some scalar λ. The scalar in
- **转写说明:** clean mathematical typography

### F3. equation-or-identity · PDF p.53 · `high`

$$
f(x) = e^{x}, \text{then} f^{\\text{prime}}(x) = f(x)
$$

- **原始转写:** `f(x) = ex, then f′(x) = f(x)`
- **英文上下文:** erty of the exponential function [III.25] ex: that its derivative is the same function. In other words, if as we saw earlier, can be thought of as a linear map, and if f′(x) = f(x) then this map leaves the func-
- **转写说明:** clean mathematical typography

### F4. equation-or-identity · PDF p.53 · `high`

$$
f^{\\text{prime}}(x) = f(x)
$$

- **原始转写:** `f′(x) = f(x)`
- **英文上下文:** and if f′(x) = f(x) then this map leaves the func-
- **转写说明:** clean mathematical typography

### F5. equation-or-identity · PDF p.53 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
g(x) =
```

- **原始转写:** `g(x) =`
- **英文上下文:** tor with eigenvalue 1. More generally, if g(x) = eλx,
- **转写说明:** expression appears truncated

### F6. equation-or-identity · PDF p.53 · `high`

$$
g^{\\text{prime}}(x) = \lambda e^{\lambda x} = \lambda g(x), so g
$$

- **原始转写:** `g′(x) = λeλx= λg(x), so g`
- **英文上下文:** tion f unchanged, which says that f is an eigenvector with eigenvalue 1. More generally, if g(x) = eλx, the differentiation map, with eigenvalue λ. Many linear differential equations can be thought of as asking for
- **转写说明:** clean mathematical typography

### F7. equation-or-identity · PDF p.53 · `high`

$$
T(v_{i}) = \lambda _{i}v_{i}
$$

- **原始转写:** `T(vi) = λivi`
- **英文上下文:** eigenvalue λi. That is, suppose that T(vi) = λivi for
- **转写说明:** clean mathematical typography

### F8. mathematical-expression · PDF p.53 · `high`

$$
a_{1}v_{1} + \cdot \cdot \cdot + a_{n}v_{n},
$$

- **原始转写:** `a1v1 + · · · + anvn,`
- **英文上下文:** one way of writing it in the form a1v1 + · · · + anvn,
- **转写说明:** clean mathematical typography

### F9. equation-or-identity · PDF p.53 · `high`

$$
T(w) = \lambda _{1}a_{1}v_{1} + \cdot \cdot \cdot + \lambda _{n}a_{n}v_{n}.
$$

- **原始转写:** `T(w) = λ1a1v1 + · · · + λnanvn.`
- **英文上下文:** one way of writing it in the form a1v1 + · · · + anvn, and then Roughly speaking, this says that T stretches the part of w in direction vi by a factor of λi. But now it is easy
- **转写说明:** clean mathematical typography

### F10. equation-or-identity · PDF p.53 · `high`

$$
T^{m} (w) = \lambda \frac{m}{1}a_{1}v_{1} + \cdot \cdot \cdot + \lambda ^{m}
$$

- **原始转写:** `Tm(w) = λm1a1v1 + · · · + λm`
- **英文上下文:** to say what happens if we apply T not just once but m times to w. The result will be nanvn. In other words, now the amount by which we stretch in
- **转写说明:** clean mathematical typography


## 定理、命题与理论陈述

本条目未检测到显式定理性陈述。

## 数学概念清单

- **eigenvector — eigenvector** · PDF p.53
- **eigenvalue — eigenvalue** · PDF p.53

## 展开的原书交叉引用

### R1. 指数函数与对数函数 (III.25)

- **对应英文:** The Exponential and Logarithmic Functions
- **图谱节点:** `concept-exp-log`
- **出现次数:** 1
- **证据 PDF 页:** 53
> 原文在 PDF 第 53 页显式引用“指数函数与对数函数（III.25）”。

### R2. 算法设计的数学 (VII.5)

- **对应英文:** The Mathematics of Algorithm Design
- **图谱节点:** `application-algorithm-design`
- **出现次数:** 1
- **证据 PDF 页:** 53
> 原文在 PDF 第 53 页显式引用“算法设计的数学（VII.5）”。


## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
