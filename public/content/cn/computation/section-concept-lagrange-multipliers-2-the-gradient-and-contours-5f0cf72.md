---
id: section-concept-lagrange-multipliers-2-the-gradient-and-contours-5f0cf72
lang: cn
name: 梯度与等高线
name_other: The Gradient and Contours
name_cn: 梯度与等高线
name_en: The Gradient and Contours
kind: section
kind_label: 原文章节
branch: computation
branch_name: 计算、算法与数值
summary: 本节围绕“梯度与等高线”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“优化与拉格朗日乘子”以及计算、算法与数值知识体系中的位置。
summary_cn: 本节围绕“梯度与等高线”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“优化与拉格朗日乘子”以及计算、算法与数值知识体系中的位置。
summary_en: Within “Optimization and Lagrange Multipliers,” this section develops the topic's definitions, questions, examples,
  and conceptual relationships for “The Gradient and Contours.” It is indexed as part of Computation, Algorithms & Numerics
  and connected to the source hierarchy and every explicit cross-reference detected in the book.
intuition: ''
objects:
- con
- tour 直线
key_ideas: []
questions:
- 问题是否可计算？
- 算法需要多少时间和空间？
- 近似误差是否稳定？
section: III.64 §2
book_page: 256
book_page_end: 256
pdf_page: 279
pdf_page_end: 279
author: Keith Ball
status: null
status_cn: null
status_en: null
level: 3
value: 2.45
color: '#8b5cf6'
keywords:
- 梯度与等高线
- The Gradient and Contours
- III.64 §2
- 优化与拉格朗日乘子
- Optimization and Lagrange Multipliers
- con
- tour 直线
source_synopsis_en: ''
outline: []
parent: concept-lagrange-multipliers
parent_article: concept-lagrange-multipliers
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: 38374e15be9110bb6f00bee24f0cf1410dbc55e140445c9be72c6b6d5f5e8ad9
source_character_count: 1227
content_path: cn/computation/section-concept-lagrange-multipliers-2-the-gradient-and-contours-5f0cf72.md
relations:
- target: concept-lagrange-multipliers
  type: belongs_to
  label: 归属
  note: “梯度与等高线”是“优化与拉格朗日乘子”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
math_content_version: 0.5.0
source_catalog_id: section-concept-lagrange-multipliers-2-the-gradient-and-contours-5f0cf72
definition_count: 1
theory_statement_count: 1
formula_count: 7
concept_marker_count: 2
expanded_reference_count: 0
formula_confidence:
  high: 4
  medium: 3
---

# 梯度与等高线

> English: **The Gradient and Contours**

## 概览

本节围绕“梯度与等高线”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“优化与拉格朗日乘子”以及计算、算法与数值知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**计算、算法与数值**
- 原书位置：**III.64 §2**
- 书中页码：**256**
- PDF 页码：**279**
- 作者：**Keith Ball**
- 所属文章：**优化与拉格朗日乘子** / Optimization and Lagrange Multipliers

## 核心问题

- 问题是否可计算？
- 算法需要多少时间和空间？
- 近似误差是否稳定？

## 直接联系

- **归属** → **优化与拉格朗日乘子**：“梯度与等高线”是“优化与拉格朗日乘子”之下的原文章节节点。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# The Gradient and Contours：完整数学理论卡

> English: **The Gradient and Contours**

## 来源与覆盖

- **原书位置:** III.64 §2
- **数学分支:** computation
- **定义陈述:** 1
- **理论陈述:** 1
- **公式:** 7
- **概念标记:** 2
- **显式引用:** 0

## 严谨定义与定义性陈述

### D1. tour 直线

- **英文术语:** tour lines
- **证据位置:** PDF p.279; confidence `medium`

**中文结构化表述：** “tour 直线”的严格含义由下列英文陈述给出。

**原文严谨表述：**

> One of the most common ways of representing surfaces (landscapes on maps, for example) is by means of contour lines, or curves of constant height.


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. equation-or-identity · PDF p.279 · `high`

$$
4y - x = 7
$$

- **原始转写:** `4y - x = 7`
- **英文上下文:** III. Mathematical Concepts Figure 1 A contour plot. -1 4y - x = -7
- **转写说明:** clean mathematical typography

### F2. equation-or-identity · PDF p.279 · `high`

$$
4y - x = -7
$$

- **原始转写:** `4y - x = -7`
- **英文上下文:** 4y - x = 7 -1 -2 -3
- **转写说明:** clean mathematical typography

### F3. mathematical-expression · PDF p.279 · `medium`

$$
-3-3 -2 -1
$$

- **原始转写:** `-3-3-2-1`
- **英文上下文:** 4y - x = -7 -2 Figure 2 Constrained optimization. Constrained Optimization
- **转写说明:** fragment, residual prose, or long multi-line expression

### F4. equation-or-identity · PDF p.279 · `high`

$$
F(x, y) = V
$$

- **原始转写:** `F(x, y) = V`
- **英文上下文:** we plot several curves of the form F(x, y) = V, for var-
- **转写说明:** clean mathematical typography

### F5. equation-or-identity · PDF p.279 · `high`

$$
F(x, y) = 2x + 10y -x^{2} + 2xy -3y^{2},
$$

- **原始转写:** `F(x, y) = 2x + 10y -x2+ 2xy -3y2,`
- **英文上下文:** ious “representative” values of V. For the function we considered earlier, the values 0, 8, 14, 18, 19 yield the contour plot shown in figure 1. The 14 contour, for example, contains all
- **转写说明:** clean mathematical typography

### F6. mathematical-expression · PDF p.279 · `medium`

$$
(4, 3)
$$

- **原始转写:** `(4, 3)`
- **英文上下文:** hump whose peak occurs at (4, 3) and has height 19.
- **转写说明:** fragment, residual prose, or long multi-line expression

### F7. mathematical-expression · PDF p.279 · `medium`

$$
h \cdot \nabla F
$$

- **原始转写:** `h · ∇F`
- **英文上下文:** the scalar product h · ∇F equal to 0: the direction per-
- **转写说明:** fragment, residual prose, or long multi-line expression


## 定理、命题与理论陈述

### T1. 理论陈述 · PDF p.279 · `medium`

**中文导读：** 这是“The Gradient and Contours”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> The vector equation (1) shows that the direction h in which F is instantaneously constant is the direction which makes the scalar product h · ∇ F equal to 0: the direction perpendicular to ∇ F.


## 数学概念清单

- **con — con-** · PDF p.279
- **tour 直线 — tour lines** · PDF p.279

## 展开的原书交叉引用

本条目没有检测到显式方括号交叉引用。

## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
