---
id: section-concept-variational-methods-2-2-generalization-the-euler-lagrange-equations-92f483c
lang: cn
name: 推广：欧拉–拉格朗日方程
name_other: 'Generalization: The Euler-Lagrange Equations'
name_cn: 推广：欧拉–拉格朗日方程
name_en: 'Generalization: The Euler-Lagrange Equations'
kind: section
kind_label: 原文章节
branch: analysis
branch_name: 分析
summary: 本节围绕“推广：欧拉–拉格朗日方程”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“变分方法”以及分析知识体系中的位置。
summary_cn: 本节围绕“推广：欧拉–拉格朗日方程”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“变分方法”以及分析知识体系中的位置。
summary_en: 'Within “Variational Methods,” this section develops the topic''s definitions, questions, examples, and conceptual
  relationships for “Generalization: The Euler-Lagrange Equations.” It is indexed as part of Analysis and connected to the
  source hierarchy and every explicit cross-reference detected in the book.'
intuition: ''
objects:
- Lagrangian
- 系统
- 函数 u 0
key_ideas: []
questions:
- 极限是否存在？
- 误差能否被控制？
- 函数或算子的谱揭示什么？
section: III.94 §2.2
book_page: 311
book_page_end: 311
pdf_page: 334
pdf_page_end: 334
author: Lawrence C. Evans
status: null
status_cn: null
status_en: null
level: 4
value: 1.9200000000000002
color: '#fb7185'
keywords:
- 推广：欧拉–拉格朗日方程
- 'Generalization: The Euler-Lagrange Equations'
- III.94 §2.2
- 变分方法
- Variational Methods
- Lagrangian
- 系统
- 函数 u 0
source_synopsis_en: ''
outline: []
parent: section-concept-variational-methods-2-one-dimensional-problems-0391947
parent_article: concept-variational-methods
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: bf9a094127106e6191215aee8121b85221f82001f66c984a9e13d06b350aaa20
source_character_count: 1986
content_path: cn/analysis/section-concept-variational-methods-2-2-generalization-the-euler-lagrange-equations-92f483c.md
relations:
- target: section-concept-variational-methods-2-one-dimensional-problems-0391947
  type: belongs_to
  label: 归属
  note: “推广：欧拉–拉格朗日方程”是“一维问题”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
math_content_version: 0.5.0
source_catalog_id: section-concept-variational-methods-2-2-generalization-the-euler-lagrange-equations-92f483c
definition_count: 1
theory_statement_count: 2
formula_count: 17
concept_marker_count: 3
expanded_reference_count: 0
formula_confidence:
  low: 8
  high: 6
  medium: 3
---

# 推广：欧拉–拉格朗日方程

> English: **Generalization: The Euler-Lagrange Equations**

## 概览

本节围绕“推广：欧拉–拉格朗日方程”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“变分方法”以及分析知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**分析**
- 原书位置：**III.94 §2.2**
- 书中页码：**311**
- PDF 页码：**334**
- 作者：**Lawrence C. Evans**
- 所属文章：**变分方法** / Variational Methods

## 核心问题

- 极限是否存在？
- 误差能否被控制？
- 函数或算子的谱揭示什么？

## 直接联系

- **归属** → **一维问题**：“推广：欧拉–拉格朗日方程”是“一维问题”之下的原文章节节点。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# Generalization: The Euler-Lagrange Equations：完整数学理论卡

> English: **Generalization: The Euler-Lagrange Equations**

## 来源与覆盖

- **原书位置:** III.94 §2.2
- **数学分支:** analysis
- **定义陈述:** 1
- **理论陈述:** 2
- **公式:** 17
- **概念标记:** 3
- **显式引用:** 0

## 严谨定义与定义性陈述

### D1. 函数 u 0

- **英文术语:** function u 0
- **证据位置:** PDF p.334; confidence `high`

**中文结构化表述：** 原文将该对象命名为“函数 u 0”；严格条件见英文陈述。

**原文严谨表述：**

> This nonlinear ordinary differential equation for the function u 0 is called the Euler-Lagrange equation.


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. mathematical-expression · PDF p.334 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
-(L_{v}(u\frac{′}{0}, u_{0}, x))^{′} + L_{z}(u^{′}
```

- **原始转写:** `-(Lv(u′0, u0, x))′ + Lz(u′`
- **英文上下文:** that can be computed in terms of the gij. Solutions 0, u0, x). This expression 0, u0, x) = 0 (4)
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F2. equation-or-identity · PDF p.334 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
, u_{0 0}, x) = 0
```

- **原始转写:** `0, u0, x) = 0`
- **英文上下文:** 0, u0, x))′ + Lz(u′ -(Lv(u′ (4) 2mv2 -W(z), which
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F3. mathematical-expression · PDF p.334 · `high`

$$
mv_{2}^{2} -W(z)
$$

- **原始转写:** `2mv2 -W(z)`
- **英文上下文:** 0, u0, x) = 0 (4) mu′′ 0= -W ′(u0),
- **转写说明:** clean mathematical typography

### F4. equation-or-identity · PDF p.334 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
= -_{0}W ′(u_{0}),
```

- **原始转写:** `0= -W ′(u0),`
- **英文上下文:** 2mv2 -W(z), which mu′′ Systems L(u′, u, x) dx,
- **转写说明:** clean mathematical typography

### F5. equation-or-identity · PDF p.334 · `high`

$$
F[u] = L(u^{\\text{prime}}, u, x) dx,
$$

- **原始转写:** `F[u] =L(u′, u, x) dx,`
- **英文上下文:** those discussed above. We obtain the equations tional (1) by a more general functional of the form (3) one for each k. Here Lvk and Lzk represent the partial
- **转写说明:** clean mathematical typography

### F6. equation-or-identity · PDF p.334 · `high`

$$
L = L(v, z, x)
$$

- **原始转写:** `L = L(v, z, x)`
- **英文上下文:** where L = L(v, z, x) is a given function, sometimes
- **转写说明:** clean mathematical typography

### F7. mathematical-expression · PDF p.334 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
(u^{′}
```

- **原始转写:** `(u′`
- **英文上下文:** derivatives of L with respect to the kth variables of u′ where L = L(v, z, x) is a given function, sometimes called the Lagrangian. Then F[u] can be interpreted as a system of coupled ordinary differential equations for
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F8. definition · PDF p.334 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
u_{0} = (u^{1}
```

- **原始转写:** `u0 = (u1`
- **英文上下文:** a system of coupled ordinary differential equations for the “energy” (or “action”) of a given function u defined on the interval I. For a geometric example, put
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F9. mathematical-expression · PDF p.334 · `medium`

$$
F[u]
$$

- **原始转写:** `F[u]`
- **英文上下文:** so that F[u] is the length of the curve u in the rieman-
- **转写说明:** fragment, residual prose, or long multi-line expression

### F10. definition · PDF p.334 · `high`

$$
F[u_{0} + tw]
$$

- **原始转写:** `F[u0 + tw]`
- **英文上下文:** nian metric [I.3 §6.10] determined by the gij. When u0 define f (t) = is a curve of constant unit speed, the Euler-Lagrange
- **转写说明:** clean mathematical typography

### F11. mathematical-expression · PDF p.334 · `medium`

$$
f (t)
$$

- **原始转写:** `f (t)`
- **英文上下文:** first example. We select a smooth function w as above, nian metric [I.3 §6.10] determined by the gij. When u0 F[u0 + tw], observe that f has a =
- **转写说明:** fragment, residual prose, or long multi-line expression

### F12. equation-or-identity · PDF p.334 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
t)(0) =
```

- **原始转写:** `t)(0) =`
- **英文上下文:** (df /dt)(0) = 0. As in the previous calculation, we then
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F13. mathematical-expression · PDF p.334 · `high`

$$
(-(L_{v})^{\\text{prime}}+ L_{z})w dx.
$$

- **原始转写:** `(-(Lv)′+ Lz)w dx.`
- **英文上下文:** df Lvw′+ Lzw dx = dt (0) = I
- **转写说明:** clean mathematical typography

### F14. equation-or-identity · PDF p.334 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
L_{v}w^{′}+ L_{z}w dx =
```

- **原始转写:** `Lvw′+ Lzw dx =`
- **英文上下文:** explicitly compute this derivative: df (-(Lv)′+ Lz)w dx. dt (0) =
- **转写说明:** expression appears truncated

### F15. equation-or-identity · PDF p.334 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
t (0) =
```

- **原始转写:** `t (0) =`
- **英文上下文:** Lvw′+ Lzw dx = (-(Lv)′+ Lz)w dx. I
- **转写说明:** expression appears truncated

### F16. mathematical-expression · PDF p.334 · `medium`

$$
\partial L/\partial z
$$

- **原始转写:** `∂L/∂z`
- **英文上下文:** for certain expressions Γk Here, Lv and Lz stand for the partial derivatives ∂L/∂v that can be computed in terms of the gij. Solutions 0, u0, x). This expression
- **转写说明:** fragment, residual prose, or long multi-line expression

### F17. mathematical-expression · PDF p.334 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
, u_{0 0}, x)
```

- **原始转写:** `0, u0, x)`
- **英文上下文:** and ∂L/∂z, evaluated at (u′ that can be computed in terms of the gij. Solutions 0, u0, x))′ + Lz(u′ -(Lv(u′
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters


## 定理、命题与理论陈述

### T1. 理论陈述 · PDF p.334 · `high`

**中文导读：** 这是“Generalization: The Euler-Lagrange Equations”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> The Euler-Lagrange equation (4) is then mu ′′ 0 = - W ′ (u 0), which is Newton’s second law of motion.

### T2. 理论陈述 · PDF p.334 · `high`

**中文导读：** 这是“Generalization: The Euler-Lagrange Equations”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> The calculus of variations provides us with an elegant derivation of this fundamental law of physics.


## 数学概念清单

- **Lagrangian — Lagrangian** · PDF p.334
- **系统 — system** · PDF p.334
- **函数 u 0 — function u 0** · PDF p.334

## 展开的原书交叉引用

本条目没有检测到显式方括号交叉引用。

## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
