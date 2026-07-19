---
id: section-method-experimental-math-2-5-solving-partial-differential-equations-e07e3f1
lang: cn
name: 求解偏微分方程
name_other: Solving Partial Differential Equations
name_cn: 求解偏微分方程
name_en: Solving Partial Differential Equations
kind: section
kind_label: 原文章节
branch: dynamics-pde
branch_name: 微分方程与动力系统
summary: 本节围绕“求解偏微分方程”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“实验数学”以及微分方程与动力系统知识体系中的位置。
summary_cn: 本节围绕“求解偏微分方程”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“实验数学”以及微分方程与动力系统知识体系中的位置。
summary_en: 'Within “Mathematics: An Experimental Science,” this section develops the topic''s definitions, questions, examples,
  and conceptual relationships for “Solving Partial Differential Equations.” It is indexed as part of Differential Equations
  & Dynamics and connected to the source hierarchy and every explicit cross-reference detected in the book.'
intuition: ''
objects: []
key_ideas: []
questions:
- 解是否存在且唯一？
- 长期行为是否稳定？
- 奇性或混沌何时出现？
section: VIII.5 §2.5
book_page: 993
book_page_end: 994
pdf_page: 1016
pdf_page_end: 1017
author: Herbert S. Wilf
status: null
status_cn: null
status_en: null
level: 4
value: 1.9200000000000002
color: '#fb923c'
keywords:
- 求解偏微分方程
- Solving Partial Differential Equations
- VIII.5 §2.5
- 实验数学
- 'Mathematics: An Experimental Science'
source_synopsis_en: ''
outline: []
parent: section-method-experimental-math-2-some-of-the-tools-in-the-toolbox-15284af
parent_article: method-experimental-math
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: 39b6cf3ddbae010d3d3ad5eca3811421dd0211cb4a35a1ee85991bb4d581016d
source_character_count: 1019
content_path: cn/dynamics-pde/section-method-experimental-math-2-5-solving-partial-differential-equations-e07e3f1.md
relations:
- target: section-method-experimental-math-2-some-of-the-tools-in-the-toolbox-15284af
  type: belongs_to
  label: 归属
  note: “求解偏微分方程”是“工具箱中的一些工具”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: section-concept-waves-solitons-2-1-some-model-equations-12c6156
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“求解偏微分方程”显式引用“Some Model Equations（III.49 §2.1）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 1017
  count: 1
  evidence_en:
  - PDE, so in principle the method of characteristics [III.49 §2.1] gives the solution. As those who have tried that method
    know, it can be fraught with technical
math_content_version: 0.5.0
source_catalog_id: section-method-experimental-math-2-5-solving-partial-differential-equations-e07e3f1
definition_count: 0
theory_statement_count: 1
formula_count: 5
concept_marker_count: 0
expanded_reference_count: 1
formula_confidence:
  high: 5
---

# 求解偏微分方程

> English: **Solving Partial Differential Equations**

## 概览

本节围绕“求解偏微分方程”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“实验数学”以及微分方程与动力系统知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**微分方程与动力系统**
- 原书位置：**VIII.5 §2.5**
- 书中页码：**993**
- PDF 页码：**1016**
- 作者：**Herbert S. Wilf**
- 所属文章：**实验数学** / Mathematics as an Experimental Science

## 核心问题

- 解是否存在且唯一？
- 长期行为是否稳定？
- 奇性或混沌何时出现？

## 直接联系

- **归属** → **工具箱中的一些工具**：“求解偏微分方程”是“工具箱中的一些工具”之下的原文章节节点。
- **书内交叉引用** → **一些模型方程**：原书在“求解偏微分方程”中显式指向“一些模型方程”（聚合 1 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# Solving Partial Differential Equations：完整数学理论卡

> English: **Solving Partial Differential Equations**

## 来源与覆盖

- **原书位置:** VIII.5 §2.5
- **数学分支:** dynamics-pde
- **定义陈述:** 0
- **理论陈述:** 1
- **公式:** 5
- **概念标记:** 0
- **显式引用:** 1

## 严谨定义与定义性陈述

本条目未检测到显式定义句；请结合下方理论陈述与公式阅读。

## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. equation-or-identity · PDF p.1017 · `high`

$$
(1 -=\alpha x y(\beta - +\alpha ^{\\text{prime}} \beta y)_{\\text{prime}}y)\partial u(x, y)\partial u(x, y)\partial x
$$

- **原始转写:** `(1 -=αx y(β - +α′ βy)′y)∂u(x, y)∂u(x, y)∂x`
- **英文上下文:** available for solving PDEs. I used the Maple command pdsolve to handle the equation + (γ + (β′+ γ′)y)u(x, y) ∂y
- **转写说明:** clean mathematical typography

### F2. mathematical-expression · PDF p.1017 · `high`

$$
\partial y + (\gamma + (\beta ^{\\text{prime}}+ \gamma ^{\\text{prime}})y)u(x, y)
$$

- **原始转写:** `∂y+ (γ + (β′+ γ′)y)u(x, y)`
- **英文上下文:** ∂x = y(β + β′y)∂u(x, y) with u(0, y) = 1. pdsolve found that (1 -αx)-γ/α
- **转写说明:** clean mathematical typography

### F3. equation-or-identity · PDF p.1017 · `high`

$$
u(0, y) = 1.
$$

- **原始转写:** `u(0, y) = 1.`
- **英文上下文:** with u(0, y) = 1. pdsolve found that
- **转写说明:** clean mathematical typography

### F4. mathematical-expression · PDF p.1017 · `high`

$$
(1 -\alpha x)^{- \gamma /\alpha}
$$

- **原始转写:** `(1 -αx)-γ/α`
- **英文上下文:** ∂y with u(0, y) = 1. pdsolve found that u(x, y)= (1 + (β′/β)y(1 -(1 -αx)-β/α))1+γ′/β′
- **转写说明:** clean mathematical typography

### F5. equation-or-identity · PDF p.1017 · `high`

$$
u(x, y)=(1 + (\beta ^{\\text{prime}}/\beta )y(1 -(1 -\alpha x)^{- \beta /\alpha} ))^{1 + \gamma \\text{prime} /\beta \\text{prime} }
$$

- **原始转写:** `u(x, y)=(1 + (β′/β)y(1 -(1 -αx)-β/α))1+γ′/β′`
- **英文上下文:** with u(0, y) = 1. pdsolve found that (1 -αx)-γ/α is the solution, and that enabled me to find explicit formulas for certain combinatorial quantities, with much
- **转写说明:** clean mathematical typography


## 定理、命题与理论陈述

### T1. 理论陈述 · PDF p.1016-1017 · `medium`

**中文导读：** 这是“Solving Partial Differential Equations”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> It was a first-order linear PDE, so in principle the method of characteristics [III.49 §2.1] gives the solution.


## 数学概念清单

未检测到独立的斜体定义标记。

## 展开的原书交叉引用

### R1. Some Model Equations (III.49 §2.1)

- **对应英文:** Some Model Equations
- **图谱节点:** `section-concept-waves-solitons-2-1-some-model-equations-12c6156`
- **出现次数:** 1
- **证据 PDF 页:** 1017
> 原文在 PDF 第 1017 页显式引用“Some Model Equations（III.49 §2.1）”。


## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
