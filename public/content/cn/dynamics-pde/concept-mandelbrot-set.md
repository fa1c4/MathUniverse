---
id: concept-mandelbrot-set
lang: cn
name: 曼德博集合
name_other: Mandelbrot Set
name_cn: 曼德博集合
name_en: Mandelbrot Set
kind: concept
kind_label: 数学概念
branch: dynamics-pde
branch_name: 微分方程与动力系统
summary: 由二次复迭代不逃逸参数组成的分形集合，是复动力系统的标志性对象。
summary_cn: 由二次复迭代不逃逸参数组成的分形集合，是复动力系统的标志性对象。
summary_en: Mandelbrot Set is presented as a central concept associated with Differential Equations & Dynamics. The knowledge
  card records its mathematical role, motivating questions, representative structure, and links to neighboring topics.
intuition: ''
objects:
- iterating
- Julia 集合
- 曼德博集合
key_ideas: []
questions:
- 解是否存在且唯一？
- 长期行为是否稳定？
section: III.52
book_page: 244
book_page_end: 244
pdf_page: 267
pdf_page_end: 267
author: null
status: null
status_cn: null
status_en: null
level: 2
value: 3.2
color: '#fb923c'
keywords:
- 曼德博集合
- Mandelbrot Set
- III.52
- 微分方程与动力系统
- Differential Equations & Dynamics
- iterating
- Julia 集合
source_synopsis_en: Mandelbrot Set is presented as a central concept associated with Differential Equations & Dynamics. The
  knowledge card records its mathematical role, motivating questions, representative structure, and links to neighboring topics.
outline: []
parent: null
parent_article: null
content_status: deep-source-theory-card
translation_quality: curated
source_kind: null
source_sha256: 1ea5fde48c5c8ba956702b679ab50aabd6b1e855d5d41d3691996861497bd1aa
source_character_count: null
content_path: cn/dynamics-pde/concept-mandelbrot-set.md
relations:
- target: branch-dynamics-pde
  type: belongs_to
  label: 归属
  note: 曼德博集合在本图中主要归入微分方程与动力系统。
  directed: true
  weight: 0.55
  hidden: true
  layer: curated
- target: section-field-dynamics-2-5-julia-sets-of-polynomials-d78ec94
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“曼德博集合”显式引用“Julia Sets of Polynomials（IV.14 §2.5）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 267
  count: 1
  evidence_en:
  - of all z 0 for which the sequence remains bounded. Julia sets often have a fractal shape (see [IV.14 §2.5]). To define
    a Julia set, one fixes C and considers dif-
- target: section-field-dynamics-2-8-the-mandelbrot-set-m-c706f9b
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“曼德博集合”显式引用“The Mandelbrot Set M（IV.14 §2.8）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 267
  count: 1
  evidence_en:
  - very general information about dynamical systems. See dynamics [IV.14 §2.8] for more details. III.53
math_content_version: 0.5.0
source_catalog_id: concept-mandelbrot-set
definition_count: 0
theory_statement_count: 1
formula_count: 5
concept_marker_count: 3
expanded_reference_count: 2
formula_confidence:
  high: 3
  low: 2
---

# 曼德博集合

> English: **Mandelbrot Set**

## 概览

由二次复迭代不逃逸参数组成的分形集合，是复动力系统的标志性对象。

## 知识地图坐标

- 类型：**数学概念**
- 分支：**微分方程与动力系统**
- 原书位置：**III.52**
- 书中页码：**244**
- PDF 页码：**267**

## 核心问题

- 解是否存在且唯一？
- 长期行为是否稳定？

## 直接联系

- **归属** → **微分方程与动力系统**：曼德博集合在本图中主要归入微分方程与动力系统。
- **书内交叉引用** → **多项式的 Julia 集**：原书在“曼德博集合”中显式指向“多项式的 Julia 集”（聚合 1 次）。
- **书内交叉引用** → **曼德博集合 M**：原书在“曼德博集合”中显式指向“曼德博集合 M”（聚合 1 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# 曼德博集合：完整数学理论卡

> English: **The Mandelbrot Set**

## 来源与覆盖

- **原书位置:** III.52
- **数学分支:** dynamics-pde
- **定义陈述:** 0
- **理论陈述:** 1
- **公式:** 5
- **概念标记:** 3
- **显式引用:** 2

## 严谨定义与定义性陈述

本条目未检测到显式定义句；请结合下方理论陈述与公式阅读。

## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. equation-or-identity · PDF p.267 · `high`

$$
f(z) = z^{2} + C
$$

- **原始转写:** `f(z) = z2+ C`
- **英文上下文:** a formula f(z) = z2+ C for some complex number C.
- **转写说明:** clean mathematical typography

### F2. equation-or-identity · PDF p.267 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
z_{1} = f(z_{0}), z_{2} =
```

- **原始转写:** `z1 = f(z0), z2 =`
- **英文上下文:** applying, the function f. So we let z1 = f(z0), z2 =
- **转写说明:** expression appears truncated

### F3. mathematical-expression · PDF p.267 · `high`

$$
f (z_{1})
$$

- **原始转写:** `f (z1)`
- **英文上下文:** f (z1), and so on. Sometimes the resulting sequence will
- **转写说明:** clean mathematical typography

### F4. equation-or-identity · PDF p.267 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
(_{2}1 - z_{1} = z^{2}
```

- **原始转写:** `2(1 - z1 = z2`
- **英文上下文:** tends to infinity, whereas if we start with z0 equal to √ 0+ 2 = z0 so the sequence is bounded since all its terms are equal to z0.
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F5. equation-or-identity · PDF p.267 · `high`

$$
+_{0} 2 = z_{0}
$$

- **原始转写:** `0+ 2 = z0`
- **英文上下文:** 7), then we find that z1 = z2 2(1 -i sequence is bounded since all its terms are equal to z0. The Julia set associated with the constant C is the set
- **转写说明:** clean mathematical typography


## 定理、命题与理论陈述

### T1. 公式性陈述 · PDF p.267 · `medium`

**中文导读：** 这是“曼德博集合”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Suppose we have a complex polynomial f defined by a formula f(z) = z 2 + C for some complex number C.


## 数学概念清单

- **iterating — iterating** · PDF p.267
- **Julia 集合 — Julia set** · PDF p.267
- **曼德博集合 — Mandelbrot set** · PDF p.267

## 展开的原书交叉引用

### R1. Julia Sets of Polynomials (IV.14 §2.5)

- **对应英文:** Julia Sets of Polynomials
- **图谱节点:** `section-field-dynamics-2-5-julia-sets-of-polynomials-d78ec94`
- **出现次数:** 1
- **证据 PDF 页:** 267
> 原文在 PDF 第 267 页显式引用“Julia Sets of Polynomials（IV.14 §2.5）”。

### R2. The Mandelbrot Set M (IV.14 §2.8)

- **对应英文:** The Mandelbrot Set M
- **图谱节点:** `section-field-dynamics-2-8-the-mandelbrot-set-m-c706f9b`
- **出现次数:** 1
- **证据 PDF 页:** 267
> 原文在 PDF 第 267 页显式引用“The Mandelbrot Set M（IV.14 §2.8）”。


## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
