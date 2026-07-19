---
id: section-concept-variational-methods-2-3-systems-8af318e
lang: cn
name: 系统
name_other: Systems
name_cn: 系统
name_en: Systems
kind: section
kind_label: 原文章节
branch: analysis
branch_name: 分析
summary: 本节围绕“系统”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“变分方法”以及分析知识体系中的位置。
summary_cn: 本节围绕“系统”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“变分方法”以及分析知识体系中的位置。
summary_en: Within “Variational Methods,” this section develops the topic's definitions, questions, examples, and conceptual
  relationships for “Systems.” It is indexed as part of Analysis and connected to the source hierarchy and every explicit
  cross-reference detected in the book.
intuition: ''
objects:
- Christoffel symbols
- geodesics
- length
- minimizing 曲线是 geodesics
key_ideas: []
questions:
- 极限是否存在？
- 误差能否被控制？
- 函数或算子的谱揭示什么？
section: III.94 §2.3
book_page: 311
book_page_end: 312
pdf_page: 334
pdf_page_end: 335
author: Lawrence C. Evans
status: null
status_cn: null
status_en: null
level: 4
value: 1.9200000000000002
color: '#fb7185'
keywords:
- 系统
- Systems
- III.94 §2.3
- 变分方法
- Variational Methods
- Christoffel symbols
- geodesics
- length
- minimizing 曲线是 geodesics
source_synopsis_en: ''
outline: []
parent: section-concept-variational-methods-2-one-dimensional-problems-0391947
parent_article: concept-variational-methods
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: e72608d8d31df2b0fce5af1c6688404357300766be897db3349d6e902af90dd7
source_character_count: 1587
content_path: cn/analysis/section-concept-variational-methods-2-3-systems-8af318e.md
relations:
- target: section-concept-variational-methods-2-one-dimensional-problems-0391947
  type: belongs_to
  label: 归属
  note: “系统”是“一维问题”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: section-article-i-3-some-fundamental-mathematical-definitions-6-10-riemannian-metrics-47fe301
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“系统”显式引用“Riemannian Metrics（I.3 §6.10）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 334
  count: 1
  evidence_en:
  - so that F[ u ] is the length of the curve u in the riemannian metric [I.3 §6.10] determined by the g ij . When u 0 is
    a curve of constant unit speed, the Euler-Lagrange
math_content_version: 0.5.0
source_catalog_id: section-concept-variational-methods-2-3-systems-8af318e
definition_count: 1
theory_statement_count: 1
formula_count: 15
concept_marker_count: 4
expanded_reference_count: 1
formula_confidence:
  high: 6
  low: 9
---

# 系统

> English: **Systems**

## 概览

本节围绕“系统”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“变分方法”以及分析知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**分析**
- 原书位置：**III.94 §2.3**
- 书中页码：**311**
- PDF 页码：**334**
- 作者：**Lawrence C. Evans**
- 所属文章：**变分方法** / Variational Methods

## 核心问题

- 极限是否存在？
- 误差能否被控制？
- 函数或算子的谱揭示什么？

## 直接联系

- **归属** → **一维问题**：“系统”是“一维问题”之下的原文章节节点。
- **书内交叉引用** → **黎曼度量**：原书在“系统”中显式指向“黎曼度量”（聚合 1 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# Systems：完整数学理论卡

> English: **Systems**

## 来源与覆盖

- **原书位置:** III.94 §2.3
- **数学分支:** analysis
- **定义陈述:** 1
- **理论陈述:** 1
- **公式:** 15
- **概念标记:** 4
- **显式引用:** 1

## 严谨定义与定义性陈述

### D1. geodesics

- **英文术语:** geodesics
- **证据位置:** PDF p.334-335; confidence `medium`

**中文结构化表述：** “geodesics”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> Solutions of this system of ordinary differential equations are called geodesics.


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. equation-or-identity · PDF p.334 · `high`

$$
F[u] = L(u^{\\text{prime}}, u, x) dx,
$$

- **原始转写:** `F[u] =L(u′, u, x) dx,`
- **英文上下文:** 0= -W ′(u0), Systems (5) I
- **转写说明:** clean mathematical typography

### F2. mathematical-expression · PDF p.334 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
-(L_{v k} (u\frac{′}{0}, u_{0}, x))^{′} + L_{z k} (u^{′}
```

- **原始转写:** `-(Lvk(u0′, u0, x))′ + Lzk(u′`
- **英文上下文:** (5) I 0, u0, x) = 0, (6)
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F3. equation-or-identity · PDF p.334 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
,_{0} u_{0}, x) = 0,
```

- **原始转写:** `0, u0, x) = 0,`
- **英文上下文:** 0, u0, x))′ + Lzk(u′ -(Lvk(u′ (6) 0, u0, x). These equations form
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F4. mathematical-expression · PDF p.334 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
,_{0} u_{0}, x)
```

- **原始转写:** `0, u0, x)`
- **英文上下文:** 0, u0, x) = 0, (6) 0,..., um 0).
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F5. mathematical-expression · PDF p.334 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
g_{ij} (z)v^{i}v^{j})^{1 / 2} ,
```

- **原始转写:** `gij(z)vivj)1/2,`
- **英文上下文:** m \sum L(v, z, x) = (i,j=1
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F6. equation-or-identity · PDF p.334 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
L(v, z, x) = (_{i,j = 1}
```

- **原始转写:** `L(v, z, x) = (i,j=1`
- **英文上下文:** \sum gij(z)vivj)1/2, m
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F7. equation-or-identity · PDF p.334 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
)_{0}^{′}(u\frac{j}{0})^{′} = 0
```

- **原始转写:** `0)′(uj0)′ = 0`
- **英文上下文:** \sum 0)′′ + (uk Γk
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F8. mathematical-expression · PDF p.334 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
)_{0}^{′′} +
```

- **原始转写:** `0)′′ +`
- **英文上下文:** m \sum 0)′ = 0 0)′(uj
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F9. mathematical-expression · PDF p.334 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
(u^{k}
```

- **原始转写:** `(uk`
- **英文上下文:** 0)′ = 0 0)′(uj Γk ij(ui
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F10. mathematical-expression · PDF p.334 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
(u_{ij}^{i}
```

- **原始转写:** `ij(ui`
- **英文上下文:** (uk Γk (k = 1,..., m) i,j=1
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F11. equation-or-identity · PDF p.334 · `high`

$$
(k = 1,..., m)
$$

- **原始转写:** `(k = 1,..., m)`
- **英文上下文:** Γk ij(ui i,j=1 ij, called Christoffel symbols,
- **转写说明:** clean mathematical typography

### F12. equation-or-identity · PDF p.334 · `high`

$$
i,j=1
$$

- **原始转写:** `i,j=1`
- **英文上下文:** ij(ui (k = 1,..., m) ij, called Christoffel symbols,
- **转写说明:** clean mathematical typography

### F13. mathematical-expression · PDF p.335 · `high`

$$
m_{2}|v|^{2} -W(z),
$$

- **原始转写:** `2m|v|2 -W(z),`
- **英文上下文:** called geodesics. Thus, we have deduced that lengthminimizing curves are geodesics. A physical example is L(v, z, x) =1 for which the Euler-Lagrange equation is
- **转写说明:** clean mathematical typography

### F14. equation-or-identity · PDF p.335 · `high`

$$
L(v, z, x) =^{1}
$$

- **原始转写:** `L(v, z, x) =1`
- **英文上下文:** minimizing curves are geodesics. 2m|v|2 -W(z), for which the Euler-Lagrange equation is mu′′
- **转写说明:** clean mathematical typography

### F15. equation-or-identity · PDF p.335 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
= -\nabla _{0}W(u_{0}).
```

- **原始转写:** `0= -∇W(u0).`
- **英文上下文:** for which the Euler-Lagrange equation is mu′′ This is Newton’s second law of motion for a particle in Rmmoving under the influence of the potential
- **转写说明:** clean mathematical typography


## 定理、命题与理论陈述

### T1. 理论陈述 · PDF p.334-335 · `high`

**中文导读：** 这是“Systems”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> This is Newton’s second law of motion for a particle in R m moving under the influence of the potential energy W.


## 数学概念清单

- **Christoffel symbols — Christoffel symbols** · PDF p.334
- **geodesics — geodesics** · PDF p.335
- **length — length-** · PDF p.335
- **minimizing 曲线是 geodesics — minimizing curves are geodesics** · PDF p.335

## 展开的原书交叉引用

### R1. Riemannian Metrics (I.3 §6.10)

- **对应英文:** Riemannian Metrics
- **图谱节点:** `section-article-i-3-some-fundamental-mathematical-definitions-6-10-riemannian-metrics-47fe301`
- **出现次数:** 1
- **证据 PDF 页:** 334
> 原文在 PDF 第 334 页显式引用“Riemannian Metrics（I.3 §6.10）”。


## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
