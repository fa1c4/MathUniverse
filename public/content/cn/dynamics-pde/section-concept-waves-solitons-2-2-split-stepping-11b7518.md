---
id: section-concept-waves-solitons-2-2-split-stepping-11b7518
lang: cn
name: 分步法
name_other: Split-Stepping
name_cn: 分步法
name_en: Split-Stepping
kind: section
kind_label: 原文章节
branch: dynamics-pde
branch_name: 微分方程与动力系统
summary: 本节围绕“分步法”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“线性与非线性波、孤子”以及微分方程与动力系统知识体系中的位置。
summary_cn: 本节围绕“分步法”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“线性与非线性波、孤子”以及微分方程与动力系统知识体系中的位置。
summary_en: Within “Linear and Nonlinear Waves and Solitons,” this section develops the topic's definitions, questions, examples,
  and conceptual relationships for “Split-Stepping.” It is indexed as part of Differential Equations & Dynamics and connected
  to the source hierarchy and every explicit cross-reference detected in the book.
intuition: ''
objects:
- Trotter
- product 公式
- split
- stepping
key_ideas: []
questions:
- 解是否存在且唯一？
- 长期行为是否稳定？
- 奇性或混沌何时出现？
section: III.49 §2.2
book_page: 237
book_page_end: 237
pdf_page: 260
pdf_page_end: 260
author: Richard S. Palais
status: null
status_cn: null
status_en: null
level: 4
value: 1.9200000000000002
color: '#fb923c'
keywords:
- 分步法
- Split-Stepping
- III.49 §2.2
- 线性与非线性波、孤子
- Linear and Nonlinear Waves and Solitons
- Trotter
- product 公式
- split
- stepping
source_synopsis_en: ''
outline: []
parent: section-concept-waves-solitons-2-the-korteweg-de-vries-equation-a8a4f71
parent_article: concept-waves-solitons
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: 22b5aa8a9436695d4ee9c3cc39bebe414b94b9d38c0d5bff5766c4244ea17cf7
source_character_count: 2054
content_path: cn/dynamics-pde/section-concept-waves-solitons-2-2-split-stepping-11b7518.md
relations:
- target: section-concept-waves-solitons-2-the-korteweg-de-vries-equation-a8a4f71
  type: belongs_to
  label: 归属
  note: “分步法”是“Korteweg–de Vries 方程”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
math_content_version: 0.5.0
source_catalog_id: section-concept-waves-solitons-2-2-split-stepping-11b7518
definition_count: 1
theory_statement_count: 1
formula_count: 9
concept_marker_count: 4
expanded_reference_count: 0
formula_confidence:
  high: 7
  low: 2
---

# 分步法

> English: **Split-Stepping**

## 概览

本节围绕“分步法”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“线性与非线性波、孤子”以及微分方程与动力系统知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**微分方程与动力系统**
- 原书位置：**III.49 §2.2**
- 书中页码：**237**
- PDF 页码：**260**
- 作者：**Richard S. Palais**
- 所属文章：**线性与非线性波、孤子** / Linear and Nonlinear Waves and Solitons

## 核心问题

- 解是否存在且唯一？
- 长期行为是否稳定？
- 奇性或混沌何时出现？

## 直接联系

- **归属** → **Korteweg–de Vries 方程**：“分步法”是“Korteweg–de Vries 方程”之下的原文章节节点。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# Split-Stepping：完整数学理论卡

> English: **Split-Stepping**

## 来源与覆盖

- **原书位置:** III.49 §2.2
- **数学分支:** dynamics-pde
- **定义陈述:** 1
- **理论陈述:** 1
- **公式:** 9
- **概念标记:** 4
- **显式引用:** 0

## 严谨定义与定义性陈述

### D1. product 公式

- **英文术语:** product formula
- **证据位置:** PDF p.260; confidence `high`

**中文结构化表述：** 原文将该对象命名为“product 公式”；严格条件见英文陈述。

**原文严谨表述：**

> In the pure-mathematics community it is usually called the Trotter product formula, while in the applied-mathematics and numerical-analysis communities it is called splitstepping.


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. equation-or-identity · PDF p.260 · `high`

$$
u_{t} = -uu_{x} -u_{xxx}
$$

- **原始转写:** `ut = -uux -uxxx`
- **英文上下文:** ut = -uux -uxxx. Why is it that this equation gives
- **转写说明:** clean mathematical typography

### F2. mathematical-expression · PDF p.260 · `high`

$$
u -u_{xxx} \Delta t
$$

- **原始转写:** `u -uxxxΔt`
- **英文上下文:** t + Δt, you first change u to u -uxxxΔt, as would be
- **转写说明:** clean mathematical typography

### F3. mathematical-expression · PDF p.260 · `high`

$$
t + \Delta t
$$

- **原始转写:** `t + Δt`
- **英文上下文:** t + Δt, you first change u to u -uxxxΔt, as would be
- **转写说明:** clean mathematical typography

### F4. equation-or-identity · PDF p.260 · `high`

$$
u_{t} = -u_{xxx}
$$

- **原始转写:** `ut = -uxxx`
- **英文上下文:** required by the equation ut = -uxxx, and then you
- **转写说明:** clean mathematical typography

### F5. mathematical-expression · PDF p.260 · `high`

$$
u -u_{xxx} \Delta t -uu_{x}\Delta t
$$

- **原始转写:** `u -uxxxΔt -uuxΔt`
- **英文上下文:** required by the equation ut = -uxxx, and then you later, Zabusky and Kruskal reexamined the FPU results in a famous paper in which they showed that the FPU change required by the equation ut = -uux. To work
- **转写说明:** clean mathematical typography

### F6. equation-or-identity · PDF p.260 · `high`

$$
u_{t} = -uu_{x}
$$

- **原始转写:** `ut = -uux`
- **英文上下文:** change required by the equation ut = -uux. To work
- **转写说明:** clean mathematical typography

### F7. mathematical-expression · PDF p.260 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
-t)^{- 1}
```

- **原始转写:** `-t)-1`
- **英文上下文:** ux) blows up like the function (TB -t)-1, while at the
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F8. mathematical-expression · PDF p.260 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
-t)^{- 5} .
```

- **原始转写:** `-t)-5.`
- **英文上下文:** same place uxxx blows up like the function (TB -t)-5.
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F9. equation-or-identity · PDF p.260 · `high`

$$
u(x, t) = f(x -ct)
$$

- **原始转写:** `u(x, t) = f(x -ct)`
- **英文上下文:** u(x, t) = f(x -ct) into KdV, obtaining the ordinary
- **转写说明:** clean mathematical typography


## 定理、命题与理论陈述

### T1. 公式性陈述 · PDF p.260 · `medium`

**中文导读：** 这是“Split-Stepping”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> In the pure-mathematics community it is usually called the Trotter product formula, while in the applied-mathematics and numerical-analysis communities it is called splitstepping.


## 数学概念清单

- **Trotter — Trotter** · PDF p.260
- **product 公式 — product formula** · PDF p.260
- **split — split-** · PDF p.260
- **stepping — stepping** · PDF p.260

## 展开的原书交叉引用

本条目没有检测到显式方括号交叉引用。

## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
