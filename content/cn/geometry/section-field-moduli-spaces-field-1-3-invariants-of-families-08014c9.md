---
id: section-field-moduli-spaces-field-1-3-invariants-of-families-08014c9
lang: cn
name: 族的不变量
name_other: Invariants of Families
name_cn: 族的不变量
name_en: Invariants of Families
kind: section
kind_label: 原文章节
branch: geometry
branch_name: 几何
summary: 本节围绕“族的不变量”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“模空间理论”以及几何知识体系中的位置。
summary_cn: 本节围绕“族的不变量”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“模空间理论”以及几何知识体系中的位置。
summary_en: Within “Moduli Spaces,” this section develops the topic's definitions, questions, examples, and conceptual relationships
  for “Invariants of Families.” It is indexed as part of Geometry and connected to the source hierarchy and every explicit
  cross-reference detected in the book.
intuition: ''
objects:
- degree
- winding num
- bers
- twice
- Euler class
- iso
- morphism
key_ideas: []
questions:
- 空间局部与整体怎样连接？
- 曲率如何控制形状？
- 几何对象如何分类？
section: IV.8 §1.3
book_page: 410
book_page_end: 411
pdf_page: 433
pdf_page_end: 434
author: David D. Ben-Zvi
status: null
status_cn: null
status_en: null
level: 4
value: 1.9200000000000002
color: '#38bdf8'
keywords:
- 族的不变量
- Invariants of Families
- IV.8 §1.3
- 模空间理论
- Moduli Spaces
- degree
- winding num
- bers
- twice
- Euler class
- iso
- morphism
source_synopsis_en: ''
outline: []
parent: section-field-moduli-spaces-field-1-warmup-the-moduli-space-of-lines-in-the-plane-859c8fc
parent_article: field-moduli-spaces-field
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: 80a7f4d9a436cae5cee30964eecdcaff36eac707c91cad09bd1537ee27c0fb89
source_character_count: 2759
content_path: cn/geometry/section-field-moduli-spaces-field-1-3-invariants-of-families-08014c9.md
relations:
- target: section-field-moduli-spaces-field-1-warmup-the-moduli-space-of-lines-in-the-plane-859c8fc
  type: belongs_to
  label: 归属
  note: “族的不变量”是“热身：平面中直线的模空间”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: section-field-algebraic-topology-4-homology-groups-and-the-cohomology-ring-66693a7
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“族的不变量”显式引用“Homology Groups and the Cohomology Ring（IV.6 §4）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 434
  count: 1
  evidence_en:
  - invariant of φ . What it does depend on is the class that φ belongs to in the first cohomology group [IV.6 §4] of X ,
    H 1 (X, Z ) . Equivalently, to any line bundle on a
- target: section-field-algebraic-topology-5-vector-bundles-and-characteristic-classes-fb52129
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“族的不变量”显式引用“Vector Bundles and Characteristic Classes（IV.6 §5）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 434
  count: 1
  evidence_en:
  - Euler class of the bundle. This is the first example of a characteristic class [IV.6 §5] for vector bundles. It demonstrates
    that if we understand the topology of
math_content_version: 0.5.0
source_catalog_id: section-field-moduli-spaces-field-1-3-invariants-of-families-08014c9
definition_count: 2
theory_statement_count: 0
formula_count: 4
concept_marker_count: 7
expanded_reference_count: 2
formula_confidence:
  medium: 1
  high: 3
---

# 族的不变量

> English: **Invariants of Families**

## 概览

本节围绕“族的不变量”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“模空间理论”以及几何知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**几何**
- 原书位置：**IV.8 §1.3**
- 书中页码：**410**
- PDF 页码：**433**
- 作者：**David D. Ben-Zvi**
- 所属文章：**模空间理论** / Moduli Spaces

## 核心问题

- 空间局部与整体怎样连接？
- 曲率如何控制形状？
- 几何对象如何分类？

## 直接联系

- **归属** → **热身：平面中直线的模空间**：“族的不变量”是“热身：平面中直线的模空间”之下的原文章节节点。
- **书内交叉引用** → **同调群与上同调环**：原书在“族的不变量”中显式指向“同调群与上同调环”（聚合 1 次）。
- **书内交叉引用** → **向量丛与特征类**：原书在“族的不变量”中显式指向“向量丛与特征类”（聚合 1 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# Invariants of Families：完整数学理论卡

> English: **Invariants of Families**

## 来源与覆盖

- **原书位置:** IV.8 §1.3
- **数学分支:** geometry
- **定义陈述:** 2
- **理论陈述:** 0
- **公式:** 4
- **概念标记:** 7
- **显式引用:** 2

## 严谨定义与定义性陈述

### D1. degree

- **英文术语:** degree
- **证据位置:** PDF p.433-434; confidence `medium`

**中文结构化表述：** “degree”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> (If it goes backwards n times, then we say that the degree is - n.) Another way to think of the degree is as the number of times a typical point in S 1 is passed by f(x) as x goes around the circle, where we count this as + 1 if it is passed in the counterclockwise direction and - 1 if it is passed in the clockwise direction.

### D2. degree

- **英文术语:** degree
- **证据位置:** PDF p.433-434; confidence `high`

**中文结构化表述：** “degree”按英文陈述中的等式、集合或公理条件定义。

**原文严谨表述：**

> The degree of the resulting composite map will be twice the number of times that γ, and hence C, winds around 0, so half this number is defined to be the winding number of γ.


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. mathematical-expression · PDF p.433 · `medium`

$$
[0, \pi ]
$$

- **原始转写:** `[0, π]`
- **英文上下文:** interval [0, π], could be used to parametrize the mod-
- **转写说明:** fragment, residual prose, or long multi-line expression

### F2. mathematical-expression · PDF p.433 · `high`

$$
f : S^{1} \to X
$$

- **原始转写:** `f : S1→X`
- **英文上下文:** able to say, for any map f : S1→X, what the wind-
- **转写说明:** clean mathematical typography

### F3. mathematical-expression · PDF p.434 · `high`

$$
CP^{2} (\text{or} CP^{n}).
$$

- **原始转写:** `CP2(or CPn).`
- **英文上下文:** in complex projective space [III.72] CP2(or CPn).
- **转写说明:** clean mathematical typography

### F4. mathematical-expression · PDF p.434 · `high`

$$
(X,^{1}\mathbb{Z})
$$

- **原始转写:** `1(X, Z)`
- **英文上下文:** of X, H1(X, Z). Equivalently, to any line bundle on a
- **转写说明:** clean mathematical typography


## 定理、命题与理论陈述

本条目未检测到显式定理性陈述。

## 数学概念清单

- **degree — degree** · PDF p.433
- **winding num — winding num-** · PDF p.433
- **bers — bers** · PDF p.433
- **twice — twice** · PDF p.433
- **Euler class — Euler class** · PDF p.434
- **iso — iso-** · PDF p.434
- **morphism — morphism** · PDF p.434

## 展开的原书交叉引用

### R1. Homology Groups and the Cohomology Ring (IV.6 §4)

- **对应英文:** Homology Groups and the Cohomology Ring
- **图谱节点:** `section-field-algebraic-topology-4-homology-groups-and-the-cohomology-ring-66693a7`
- **出现次数:** 1
- **证据 PDF 页:** 434
> 原文在 PDF 第 434 页显式引用“Homology Groups and the Cohomology Ring（IV.6 §4）”。

### R2. Vector Bundles and Characteristic Classes (IV.6 §5)

- **对应英文:** Vector Bundles and Characteristic Classes
- **图谱节点:** `section-field-algebraic-topology-5-vector-bundles-and-characteristic-classes-fb52129`
- **出现次数:** 1
- **证据 PDF 页:** 434
> 原文在 PDF 第 434 页显式引用“Vector Bundles and Characteristic Classes（IV.6 §5）”。


## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
