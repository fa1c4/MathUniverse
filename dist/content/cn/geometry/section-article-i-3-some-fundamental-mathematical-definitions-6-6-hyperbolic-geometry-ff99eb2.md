---
id: section-article-i-3-some-fundamental-mathematical-definitions-6-6-hyperbolic-geometry-ff99eb2
lang: cn
name: 双曲几何
name_other: Hyperbolic Geometry
name_cn: 双曲几何
name_en: Hyperbolic Geometry
kind: section
kind_label: 原文章节
branch: geometry
branch_name: 几何
summary: 本节围绕“双曲几何”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“若干基础数学定义”以及几何知识体系中的位置。
summary_cn: 本节围绕“双曲几何”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“若干基础数学定义”以及几何知识体系中的位置。
summary_en: Within “Some Fundamental Mathematical Definitions,” this section develops the topic's definitions, questions,
  examples, and conceptual relationships for “Hyperbolic Geometry.” It is indexed as part of Geometry and connected to the
  source hierarchy and every explicit cross-reference detected in the book.
intuition: ''
objects:
- 一
- 射影特殊
- 线性群
- 特殊线性群
- hyperbolic 直线
- parallel postulate
- less
- disk 模型
- open unit disk
- hyperboloid 模型
key_ideas: []
questions:
- 空间局部与整体怎样连接？
- 曲率如何控制形状？
- 几何对象如何分类？
section: I.3 §6.6
book_page: 41
book_page_end: 43
pdf_page: 64
pdf_page_end: 66
author: null
status: null
status_cn: null
status_en: null
level: 4
value: 1.9200000000000002
color: '#38bdf8'
keywords:
- 双曲几何
- Hyperbolic Geometry
- I.3 §6.6
- 若干基础数学定义
- Some Fundamental Mathematical Definitions
- 一
- 射影特殊
- 线性群
- 特殊线性群
- hyperbolic 直线
- parallel postulate
- less
- disk 模型
- open unit disk
- hyperboloid 模型
source_synopsis_en: ''
outline: []
parent: section-article-i-3-some-fundamental-mathematical-definitions-6-what-is-geometry-66d1c14
parent_article: overview-fundamental-definitions
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: e78401596338cba815157df55a41b847d14a855f40a76f96186500e0eb527bd2
source_character_count: 8145
content_path: cn/geometry/section-article-i-3-some-fundamental-mathematical-definitions-6-6-hyperbolic-geometry-ff99eb2.md
relations:
- target: section-article-i-3-some-fundamental-mathematical-definitions-6-what-is-geometry-66d1c14
  type: belongs_to
  label: 归属
  note: “双曲几何”是“什么是几何？”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: core-hyperbolic-geometry
  type: explains
  label: 解释
  note: 原文章节“双曲几何”直接解释或展开知识节点“双曲几何”。
  directed: true
  weight: 0.78
  hidden: false
  layer: source-alignment
- target: concept-curvature
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“双曲几何”显式引用“曲率（III.13）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 65
  count: 1
  evidence_en:
  - very small. These properties of angle sums reflect the fact that the sphere has positive curvature [III.13], the Euclidean
    plane is “flat,” and the hyperbolic plane has
- target: concept-determinants
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“双曲几何”显式引用“行列式（III.15）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 64
  count: 1
  evidence_en:
  - the set of all matrices ( a b c d ) with determinant [III.15] ad - bc equal to 1. (These form a group because the
math_content_version: 0.5.0
source_catalog_id: section-article-i-3-some-fundamental-mathematical-definitions-6-6-hyperbolic-geometry-ff99eb2
definition_count: 5
theory_statement_count: 1
formula_count: 10
concept_marker_count: 10
expanded_reference_count: 2
formula_confidence:
  low: 3
  high: 6
  medium: 1
---

# 双曲几何

> English: **Hyperbolic Geometry**

## 概览

本节围绕“双曲几何”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“若干基础数学定义”以及几何知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**几何**
- 原书位置：**I.3 §6.6**
- 书中页码：**41**
- PDF 页码：**64**
- 所属文章：**若干基础数学定义** / Some Fundamental Mathematical Definitions

## 核心问题

- 空间局部与整体怎样连接？
- 曲率如何控制形状？
- 几何对象如何分类？

## 直接联系

- **归属** → **什么是几何？**：“双曲几何”是“什么是几何？”之下的原文章节节点。
- **解释** → **双曲几何**：原文章节“双曲几何”直接解释或展开知识节点“双曲几何”。
- **书内交叉引用** → **曲率**：原书在“双曲几何”中显式指向“曲率”（聚合 1 次）。
- **书内交叉引用** → **行列式**：原书在“双曲几何”中显式指向“行列式”（聚合 1 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# 双曲几何：完整数学理论卡

> English: **Hyperbolic Geometry**

## 来源与覆盖

- **原书位置:** I.3 §6.6
- **数学分支:** geometry
- **定义陈述:** 5
- **理论陈述:** 1
- **公式:** 10
- **概念标记:** 10
- **显式引用:** 2

## 严谨定义与定义性陈述

### D1. 特殊线性群

- **英文术语:** special linear group
- **证据位置:** PDF p.64-66; confidence `high`

**中文结构化表述：** 原文将该对象命名为“特殊线性群”；严格条件见英文陈述。

**原文严谨表述：**

> The group of transformations that produces hyperbolic geometry is called PSL 2 (R), the projective special linear group in two dimensions.

### D2. 一

- **英文术语:** one
- **证据位置:** PDF p.64-66; confidence `high`

**中文结构化表述：** 原文将该对象命名为“一”；严格条件见英文陈述。

**原文严谨表述：**

> Once we have done this, we have what is called a model of two-dimensional hyperbolic geometry.

### D3. hyperboloid 模型

- **英文术语:** hyperboloid model
- **证据位置:** PDF p.64-66; confidence `medium`

**中文结构化表述：** “hyperboloid 模型”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> For example, there is a natural way of associating with each rotation of R 3 a transformation of R 2 with a “point at infinity” added, so the extended plane can be used as a model of spherical geometry.) The three most commonly used models of hyperbolic geometry are called the half-plane model, the disk model, and the hyperboloid model.

### D4. 一

- **英文术语:** one
- **证据位置:** PDF p.64-66; confidence `medium`

**中文结构化表述：** “一”的严格含义由下列英文陈述给出。

**原文严谨表述：**

> Figure 2 shows a tessellation of the disk by shapes that are congruent in the sense that any one can be turned into any other by means of a transformation from the group.

### D5. hyperboloid 模型

- **英文术语:** hyperboloid model
- **证据位置:** PDF p.64-66; confidence `high`

**中文结构化表述：** 原文将该对象命名为“hyperboloid 模型”；严格条件见英文陈述。

**原文严谨表述：**

> The hyperboloid model is the model that explains why the geometry is called hyperbolic.


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. mathematical-expression · PDF p.64 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
)_{- 5 2} and (\frac{-}{5}\frac{3 1}{-}_{2})
```

- **原始转写:** `-5 2) and (-53 1 -2)`
- **英文上下文:** c d) with determinant [III.15] odd. For example, a typical hyperbolic line takes the c d), the corresponding trans-
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F2. mathematical-expression · PDF p.64 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
)_{c d}
```

- **原始转写:** `c d)`
- **英文上下文:** -5 2) and (-3 1 5 -2) are equivalent.
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F3. definition · PDF p.64 · `high`

$$
(_{2}\mathbb{R})
$$

- **原始转写:** `2(R)`
- **英文上下文:** bolic geometry is called PSL2(R), the projective special
- **转写说明:** clean mathematical typography

### F4. mathematical-expression · PDF p.65 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
z + 1)/(z +
```

- **原始转写:** `z + 1)/(z +`
- **英文上下文:** takes z to -(iz + 1)/(z + i) maps the unit disk to the
- **转写说明:** expression appears truncated

### F5. mathematical-expression · PDF p.65 · `medium`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
\pi -\alpha -
```

- **原始转写:** `π -α -`
- **英文上下文:** hyperbolic triangle with angles α, β, and γ is π -α -
- **转写说明:** fragment, residual prose, or long multi-line expression

### F6. mathematical-expression · PDF p.65 · `high`

$$
(x, y, z) \in \mathbb{R}^{3}
$$

- **原始转写:** `(x, y, z) ∈R3`
- **英文上下文:** the hyperboloid consisting of all points (x, y, z) ∈R3
- **转写说明:** clean mathematical typography

### F7. mathematical-expression · PDF p.65 · `high`

$$
\alpha + \beta + \gamma
$$

- **原始转写:** `α + β + γ`
- **英文上下文:** β -γ. Thus, in the hyperbolic plane α + β + γ is always
- **转写说明:** clean mathematical typography

### F8. equation-or-identity · PDF p.65 · `high`

$$
x^{2}+y^{2} +1 = z^{2}
$$

- **原始转写:** `x2+y2+1 = z2`
- **英文上下文:** such that z > 0 and x2+y2+1 = z2. This is the hyper-
- **转写说明:** clean mathematical typography

### F9. transform · PDF p.65 · `high`

$$
x^{2}+1 = z^{2}
$$

- **原始转写:** `x2+1 = z2`
- **英文上下文:** x2+1 = z2in the plane y = 0. A general transformation
- **转写说明:** clean mathematical typography

### F10. mathematical-expression · PDF p.65 · `high`

$$
(z^{\theta} -a)/(1 -az)
$$

- **原始转写:** `θ(z -a)/(1 -az)`
- **英文上下文:** each z in D to the point eiθ(z -a)/(1 -az)¯. It is not
- **转写说明:** clean mathematical typography


## 定理、命题与理论陈述

### T1. 理论陈述 · PDF p.64-66 · `medium`

**中文导读：** 这是“双曲几何”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> This shows that the two models give the same geometry and can be used to transfer results from one to the other.


## 数学概念清单

- **一 — one** · PDF p.64
- **射影特殊 — projective special** · PDF p.64
- **线性群 — linear group** · PDF p.64
- **特殊线性群 — special linear group** · PDF p.64
- **hyperbolic 直线 — hyperbolic line** · PDF p.64
- **parallel postulate — parallel postulate** · PDF p.65
- **less — less** · PDF p.65
- **disk 模型 — disk model** · PDF p.65
- **open unit disk — open unit disk** · PDF p.65
- **hyperboloid 模型 — hyperboloid model** · PDF p.65

## 展开的原书交叉引用

### R1. 曲率 (III.13)

- **对应英文:** Curvature
- **图谱节点:** `concept-curvature`
- **出现次数:** 1
- **证据 PDF 页:** 65
> 原文在 PDF 第 65 页显式引用“曲率（III.13）”。

### R2. 行列式 (III.15)

- **对应英文:** Determinants
- **图谱节点:** `concept-determinants`
- **出现次数:** 1
- **证据 PDF 页:** 64
> 原文在 PDF 第 64 页显式引用“行列式（III.15）”。


## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
