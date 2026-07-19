---
id: section-field-partial-differential-equations-2-general-equations-59a8417
lang: cn
name: 一般方程
name_other: General Equations
name_cn: 一般方程
name_en: General Equations
kind: section
kind_label: 原文章节
branch: dynamics-pde
branch_name: 微分方程与动力系统
summary: 本节围绕“一般方程”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“偏微分方程”以及微分方程与动力系统知识体系中的位置。
summary_cn: 本节围绕“一般方程”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“偏微分方程”以及微分方程与动力系统知识体系中的位置。
summary_en: Within “Partial Differential Equations,” this section develops the topic's definitions, questions, examples, and
  conceptual relationships for “General Equations.” It is indexed as part of Differential Equations & Dynamics and connected
  to the source hierarchy and every explicit cross-reference detected in the book.
intuition: ''
objects:
- degree
- semilinear
- quasilinear 方程
- 完全非线性方程
- Monge-Ampère 方程
- Hessian matrix
key_ideas: []
questions:
- 解是否存在且唯一？
- 长期行为是否稳定？
- 奇性或混沌何时出现？
section: IV.12 §2
book_page: 461
book_page_end: 462
pdf_page: 484
pdf_page_end: 485
author: Sergiu Klainerman
status: null
status_cn: null
status_en: null
level: 3
value: 2.45
color: '#fb923c'
keywords:
- 一般方程
- General Equations
- IV.12 §2
- 偏微分方程
- Partial Differential Equations
- degree
- semilinear
- quasilinear 方程
- 完全非线性方程
- Monge-Ampère 方程
- Hessian matrix
source_synopsis_en: ''
outline: []
parent: field-partial-differential-equations
parent_article: field-partial-differential-equations
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: 0fc0d24213ba808ed5f747a6a3815164a58e8b0c7c8b796fbf51e4cc86304e87
source_character_count: 3983
content_path: cn/dynamics-pde/section-field-partial-differential-equations-2-general-equations-59a8417.md
relations:
- target: field-partial-differential-equations
  type: belongs_to
  label: 归属
  note: “一般方程”是“偏微分方程”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: concept-calabi-yau
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“一般方程”显式引用“卡拉比–丘流形（III.6）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 485
  count: 1
  evidence_en:
  - to the complex geometry of calabi-yau manifolds [III.6]. Fully nonlinear equations are among the most difficult and least
    well-understood of all PDEs.
- target: section-field-dynamics-1-2-continuous-dynamical-systems-51d20cf
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“一般方程”显式引用“Continuous Dynamical Systems（IV.14 §1.2）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 485
  count: 1
  evidence_en:
  - even first-order) system of equations by increasing the number of unknowns. See the discussion in dynamics [IV.14 §1.2].
    IV.
- target: section-article-i-3-some-fundamental-mathematical-definitions-5-3-differentiation-fb9ce5a
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“一般方程”显式引用“Differentiation（I.3 §5.3）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 485
  count: 1
  evidence_en:
  - 'where u : R n → R is the unknown function, D u is the gradient [I.3 §5.3] of u , D 2 u = (∂ i ∂ j u) 1 ⩽ i,j ⩽ n is the
    Hessian matrix of u , and F : R n × R × R n → R is a'
math_content_version: 0.5.0
source_catalog_id: section-field-partial-differential-equations-2-general-equations-59a8417
definition_count: 2
theory_statement_count: 0
formula_count: 7
concept_marker_count: 6
expanded_reference_count: 3
formula_confidence:
  high: 7
---

# 一般方程

> English: **General Equations**

## 概览

本节围绕“一般方程”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“偏微分方程”以及微分方程与动力系统知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**微分方程与动力系统**
- 原书位置：**IV.12 §2**
- 书中页码：**461**
- PDF 页码：**484**
- 作者：**Sergiu Klainerman**
- 所属文章：**偏微分方程** / Partial Differential Equations

## 核心问题

- 解是否存在且唯一？
- 长期行为是否稳定？
- 奇性或混沌何时出现？

## 直接联系

- **归属** → **偏微分方程**：“一般方程”是“偏微分方程”之下的原文章节节点。
- **书内交叉引用** → **卡拉比–丘流形**：原书在“一般方程”中显式指向“卡拉比–丘流形”（聚合 1 次）。
- **书内交叉引用** → **连续动力系统**：原书在“一般方程”中显式指向“连续动力系统”（聚合 1 次）。
- **书内交叉引用** → **微分**：原书在“一般方程”中显式指向“微分”（聚合 1 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# General Equations：完整数学理论卡

> English: **General Equations**

## 来源与覆盖

- **原书位置:** IV.12 §2
- **数学分支:** dynamics-pde
- **定义陈述:** 2
- **理论陈述:** 0
- **公式:** 7
- **概念标记:** 6
- **显式引用:** 3

## 严谨定义与定义性陈述

### D1. Definition 1

- **英文术语:** Definition 1
- **证据位置:** PDF p.484-485; confidence `medium`

**中文结构化表述：** “”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> The simplest distinction, which we have already made, is between scalar equations, such as (1)-(5), which consist of only one equation and one unknown, and systems of equations, such as (12) and (13).

### D2. degree

- **英文术语:** degree
- **证据位置:** PDF p.484-485; confidence `high`

**中文结构化表述：** “degree”按英文陈述中的等式、集合或公理条件定义。

**原文严谨表述：**

> Another simple but important concept is that of the order of a PDE, which is defined to be the highest derivative that appears in the equation; this concept is analogous to that of the degree of a polynomial.


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. mathematical-expression · PDF p.485 · `high`

$$
F_{11} (\partial _{1}u, \partial _{2}u)\partial ^{2}
$$

- **原始转写:** `F11(∂1u, ∂2u)∂2`
- **英文上下文:** product rule to expand the equation, then it takes the quasilinear form 1u + F12(∂1u, ∂2u)∂1∂2u + F22(∂1u, ∂2u)∂2
- **转写说明:** clean mathematical typography

### F2. mathematical-expression · PDF p.485 · `high`

$$
u_{1} + F_{12} (\partial _{1}u, \partial + F\frac{2}{22}u)\partial (\partial _{1 1}u, \partial \partial _{2}u_{2}u)\partial _{2}
$$

- **原始转写:** `1u + F12(∂1u, ∂+ F222u)∂(∂11u, ∂∂2u2u)∂2`
- **英文上下文:** quasilinear form F11(∂1u, ∂2u)∂2 2u = 0 for some explicit algebraic functions F11, F12, F22 of the
- **转写说明:** clean mathematical typography

### F3. equation-or-identity · PDF p.485 · `high`

$$
u_{2} = 0
$$

- **原始转写:** `2u = 0`
- **英文上下文:** 1u + F12(∂1u, ∂2u)∂1∂2u + F22(∂1u, ∂2u)∂2 for some explicit algebraic functions F11, F12, F22 of the lower-order derivatives of u. While quasilinear equa-
- **转写说明:** clean mathematical typography

### F4. equation-or-identity · PDF p.485 · `high`

$$
(D^{2}u) = F(x, u, Du),
$$

- **原始转写:** `(D2u) = F(x, u, Du),`
- **英文上下文:** no linearity properties whatsoever. A typical example is the Monge-Ampère equation where u : Rn→R is the unknown function, Du is the gradient [I.3 §5.3] of u, D2u = (∂i∂ju)1⩽i,j⩽n is the
- **转写说明:** clean mathematical typography

### F5. mathematical-expression · PDF p.485 · `high`

$$
u :\mathbb{R}^{n} \to \mathbb{R}
$$

- **原始转写:** `u : Rn→R`
- **英文上下文:** where u : Rn→R is the unknown function, Du is the
- **转写说明:** clean mathematical typography

### F6. inequality · PDF p.485 · `high`

$$
u, D^{2}u = (\partial _{i}\partial _{j}u)_{1 \le i,j \le n}
$$

- **原始转写:** `u, D2u = (∂i∂ju)1⩽i,j⩽n`
- **英文上下文:** det(D2u) = F(x, u, Du), where u : Rn→R is the unknown function, Du is the Hessian matrix of u, and F : Rn× R × Rn→R is a given function. This equation arises in many geometric
- **转写说明:** clean mathematical typography

### F7. matrix · PDF p.485 · `high`

$$
F :\mathbb{R}^{n} \times \mathbb{R} \times \mathbb{R}^{n} \to \mathbb{R}
$$

- **原始转写:** `F : Rn× R × Rn→R`
- **英文上下文:** Hessian matrix of u, and F : Rn× R × Rn→R is a
- **转写说明:** clean mathematical typography


## 定理、命题与理论陈述

本条目未检测到显式定理性陈述。

## 数学概念清单

- **degree — degree** · PDF p.485
- **semilinear — semilinear** · PDF p.485
- **quasilinear 方程 — quasilinear equations** · PDF p.485
- **完全非线性方程 — fully nonlinear equations** · PDF p.485
- **Monge-Ampère 方程 — Monge-Ampère equation** · PDF p.485
- **Hessian matrix — Hessian matrix** · PDF p.485

## 展开的原书交叉引用

### R1. Differentiation (I.3 §5.3)

- **对应英文:** Differentiation
- **图谱节点:** `section-article-i-3-some-fundamental-mathematical-definitions-5-3-differentiation-fb9ce5a`
- **出现次数:** 1
- **证据 PDF 页:** 485
> 原文在 PDF 第 485 页显式引用“Differentiation（I.3 §5.3）”。

### R2. 卡拉比-丘流形 (III.6)

- **对应英文:** Calabi-Yau Manifolds
- **图谱节点:** `concept-calabi-yau`
- **出现次数:** 1
- **证据 PDF 页:** 485
> 原文在 PDF 第 485 页显式引用“卡拉比-丘流形（III.6）”。

### R3. Continuous Dynamical Systems (IV.14 §1.2)

- **对应英文:** Continuous Dynamical Systems
- **图谱节点:** `section-field-dynamics-1-2-continuous-dynamical-systems-51d20cf`
- **出现次数:** 1
- **证据 PDF 页:** 485
> 原文在 PDF 第 485 页显式引用“Continuous Dynamical Systems（IV.14 §1.2）”。


## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
