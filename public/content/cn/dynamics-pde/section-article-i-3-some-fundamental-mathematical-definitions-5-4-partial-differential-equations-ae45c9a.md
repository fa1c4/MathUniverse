---
id: section-article-i-3-some-fundamental-mathematical-definitions-5-4-partial-differential-equations-ae45c9a
lang: cn
name: 偏微分方程
name_other: Partial Differential Equations
name_cn: 偏微分方程
name_en: Partial Differential Equations
kind: section
kind_label: 原文章节
branch: dynamics-pde
branch_name: 微分方程与动力系统
summary: 本节围绕“偏微分方程”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“若干基础数学定义”以及微分方程与动力系统知识体系中的位置。
summary_cn: 本节围绕“偏微分方程”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“若干基础数学定义”以及微分方程与动力系统知识体系中的位置。
summary_en: Within “Some Fundamental Mathematical Definitions,” this section develops the topic's definitions, questions,
  examples, and conceptual relationships for “Partial Differential Equations.” It is indexed as part of Differential Equations
  & Dynamics and connected to the source hierarchy and every explicit cross-reference detected in the book.
intuition: ''
objects:
- 热方程
- right now
- Laplacian
- 相等
- quad
- ratic
- conductivity
- Laplace
- 方程
- d’Alembertian
- 波动方程
key_ideas: []
questions:
- 解是否存在且唯一？
- 长期行为是否稳定？
- 奇性或混沌何时出现？
section: I.3 §5.4
book_page: 34
book_page_end: 35
pdf_page: 57
pdf_page_end: 58
author: null
status: null
status_cn: null
status_en: null
level: 4
value: 1.9200000000000002
color: '#fb923c'
keywords:
- 偏微分方程
- Partial Differential Equations
- I.3 §5.4
- 若干基础数学定义
- Some Fundamental Mathematical Definitions
- 热方程
- right now
- Laplacian
- 相等
- quad
- ratic
- conductivity
- Laplace
- 方程
- d’Alembertian
- 波动方程
source_synopsis_en: ''
outline: []
parent: section-article-i-3-some-fundamental-mathematical-definitions-5-basic-concepts-of-mathematical-analysis-c06d5d0
parent_article: overview-fundamental-definitions
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: d6c97fb3029c933ad31ef0aa7e8068da806e7d18f9f7be71e6a1f9b89b5a59aa
source_character_count: 7800
content_path: cn/dynamics-pde/section-article-i-3-some-fundamental-mathematical-definitions-5-4-partial-differential-equations-ae45c9a.md
relations:
- target: section-article-i-3-some-fundamental-mathematical-definitions-5-basic-concepts-of-mathematical-analysis-c06d5d0
  type: belongs_to
  label: 归属
  note: “偏微分方程”是“数学分析的基本概念”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: field-partial-differential-equations
  type: explains
  label: 解释
  note: 原文章节“偏微分方程”直接解释或展开知识节点“偏微分方程”。
  directed: true
  weight: 0.78
  hidden: false
  layer: source-alignment
- target: field-partial-differential-equations
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“偏微分方程”显式引用“偏微分方程（IV.12）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 57
  count: 1
  evidence_en:
  - articles later in the volume (see, in particular, partial differential equations [IV.12]). The first is the heat equation
    , which, as its name sug-
math_content_version: 0.5.0
source_catalog_id: section-article-i-3-some-fundamental-mathematical-definitions-5-4-partial-differential-equations-ae45c9a
definition_count: 4
theory_statement_count: 3
formula_count: 31
concept_marker_count: 11
expanded_reference_count: 1
formula_confidence:
  high: 23
  medium: 3
  low: 5
---

# 偏微分方程

> English: **Partial Differential Equations**

## 概览

本节围绕“偏微分方程”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“若干基础数学定义”以及微分方程与动力系统知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**微分方程与动力系统**
- 原书位置：**I.3 §5.4**
- 书中页码：**34**
- PDF 页码：**57**
- 所属文章：**若干基础数学定义** / Some Fundamental Mathematical Definitions

## 核心问题

- 解是否存在且唯一？
- 长期行为是否稳定？
- 奇性或混沌何时出现？

## 直接联系

- **归属** → **数学分析的基本概念**：“偏微分方程”是“数学分析的基本概念”之下的原文章节节点。
- **解释** → **偏微分方程**：原文章节“偏微分方程”直接解释或展开知识节点“偏微分方程”。
- **书内交叉引用** → **偏微分方程**：原书在“偏微分方程”中显式指向“偏微分方程”（聚合 1 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# 偏微分方程：完整数学理论卡

> English: **Partial Differential Equations**

## 来源与覆盖

- **原书位置:** I.3 §5.4
- **数学分支:** dynamics-pde
- **定义陈述:** 4
- **理论陈述:** 3
- **公式:** 31
- **概念标记:** 11
- **显式引用:** 1

## 严谨定义与定义性陈述

### D1. 方程

- **英文术语:** equation
- **证据位置:** PDF p.57-58; confidence `medium`

**中文结构化表述：** “方程”的严格含义由下列英文陈述给出。

**原文严谨表述：**

> It is one thing to read an equation like this and understand the symbols that make it up, but quite another to see what it really means.

### D2. Laplacian

- **英文术语:** Laplacian
- **证据位置:** PDF p.57-58; confidence `high`

**中文结构化表述：** “Laplacian”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> The symbol Δ, defined by Δ f = ∂ 2 f ∂x 2 + ∂ 2 f ∂y 2 + ∂ 2 f ∂z 2, is known as the Laplacian.

### D3. Definition 3

- **英文术语:** Definition 3
- **证据位置:** PDF p.57-58; confidence `medium`

**中文结构化表述：** “”的严格含义由下列英文陈述给出。

**原文严谨表述：**

> Since h and x are both distances, v 2 has dimensions of (distance / time) 2, which means that v represents a speed, which is, in fact, the speed of propagation of the wave.

### D4. d’Alembertian

- **英文术语:** d’Alembertian
- **证据位置:** PDF p.57-58; confidence `high`

**中文结构化表述：** 原文将该对象命名为“d’Alembertian”；严格条件见英文陈述。

**原文严谨表述：**

> Similar considerations yield the three-dimensional wave equation, which is, as one might now expect, ∂ 2 h ∂t 2 = ∂ 2 h ∂x 2 + ∂ 2 h ∂y 2 + ∂ 2 h ∂z 2, v 2 or, more concisely, ∂ 2 h ∂t 2 = Δ h. v 2 One can be more concise still and write this equation as □ 2 h = 0, where □ 2 h is shorthand for ∂ 2 h Δ h - 1 ∂t 2. v 2 The operation □ 2 is called the d’Alembertian, after d’alembert [VI.20], who was the first to formulate the wave equation.


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. mathematical-expression · PDF p.57 · `high`

$$
(x^{\\text{prime}}, y^{\\text{prime}}, z^{\\text{prime}})
$$

- **原始转写:** `(x′, y′, z′)`
- **英文上下文:** perature at some distant point (x′, y′, z′) will even-
- **转写说明:** clean mathematical typography

### F2. definition · PDF p.57 · `high`

$$
\partial x_{2} + \partial ^{2}f
$$

- **原始转写:** `∂x2 + ∂2f`
- **英文上下文:** symbol Δ, defined by Δf =∂2f ∂y2 + ∂2f ∂z2,
- **转写说明:** clean mathematical typography

### F3. definition · PDF p.57 · `high`

$$
\Delta f =\partial ^{2}f
$$

- **原始转写:** `Δf =∂2f`
- **英文上下文:** appears so often that it has its own shorthand. The symbol Δ, defined by ∂x2 + ∂2f ∂y2 + ∂2f
- **转写说明:** clean mathematical typography

### F4. mathematical-expression · PDF p.57 · `high`

$$
\partial y_{2} + \partial ^{2}f
$$

- **原始转写:** `∂y2 + ∂2f`
- **英文上下文:** Δf =∂2f ∂x2 + ∂2f ∂z2, is known as the Laplacian. What information does Δf
- **转写说明:** clean mathematical typography

### F5. mathematical-expression · PDF p.57 · `high`

$$
\partial z_{2},
$$

- **原始转写:** `∂z2,`
- **英文上下文:** ∂x2 + ∂2f ∂y2 + ∂2f is known as the Laplacian. What information does Δf give us about a function f? The answer is that it cap-
- **转写说明:** clean mathematical typography

### F6. mathematical-expression · PDF p.57 · `high`

$$
(f^{\\text{prime}}(x)-f^{\\text{prime}}(x-h))/h
$$

- **原始转写:** `(f′(x)-f′(x-h))/h`
- **英文上下文:** real numbers to real numbers. Then to obtain a good approximation to the second derivative of f at a point for some small h. (If one substitutes -h for h in the above expression, one obtains the more usual formula,
- **转写说明:** clean mathematical typography

### F7. mathematical-expression · PDF p.57 · `high`

$$
\partial y_{2} + \partial ^{2}T
$$

- **原始转写:** `∂y2 + ∂2T`
- **英文上下文:** ∂2T ∂x2 + ∂2T ∂T ∂t= κ
- **转写说明:** clean mathematical typography

### F8. probability · PDF p.57 · `high`

$$
\partial \partial x^{2}T_{2} + \partial ^{2}T
$$

- **原始转写:** `∂∂x2T2 + ∂2T`
- **英文上下文:** gests, describes the way the distribution of heat in a physical medium changes with time: ∂y2 + ∂2T ∂T
- **转写说明:** clean mathematical typography

### F9. equation-or-identity · PDF p.57 · `high`

$$
\partial T\partial t= \kappa
$$

- **原始转写:** `∂T∂t= κ`
- **英文上下文:** ∂x2 + ∂2T ∂y2 + ∂2T. ∂z2
- **转写说明:** clean mathematical typography

### F10. mathematical-expression · PDF p.57 · `high`

$$
\partial z^{2}
$$

- **原始转写:** `∂z2`
- **英文上下文:** ∂t= κ. Here, T(x, y, z, t) is a function that specifies the temperature at the point (x, y, z) at time t.
- **转写说明:** clean mathematical typography

### F11. mathematical-expression · PDF p.57 · `high`

$$
f^{\\text{prime}}(x -h)
$$

- **原始转写:** `f′(x -h)`
- **英文上下文:** f′(x) and f′(x -h) can themselves be approximated
- **转写说明:** clean mathematical typography

### F12. mathematical-expression · PDF p.57 · `high`

$$
f^{\\text{prime}}(x)
$$

- **原始转写:** `f′(x)`
- **英文上下文:** f′(x) and f′(x -h) can themselves be approximated
- **转写说明:** clean mathematical typography

### F13. mathematical-expression · PDF p.57 · `high`

$$
(f (x+h)-f (x))/h \text{and} (f (x)-f(x-h))/h
$$

- **原始转写:** `(f (x+h)-f (x))/h and (f (x)-f(x-h))/h`
- **英文上下文:** but this one is more convenient here.) The derivatives f′(x) and f′(x -h) can themselves be approximated tively, and if we substitute these approximations into the earlier expression, then we obtain
- **转写说明:** clean mathematical typography

### F14. mathematical-expression · PDF p.57 · `medium`

$$
-f(x) -f(x -h)
$$

- **原始转写:** `-f(x) -f(x -h)`
- **英文上下文:** the earlier expression, then we obtain f(x + h) -f(x), h
- **转写说明:** fragment, residual prose, or long multi-line expression

### F15. mathematical-expression · PDF p.57 · `high`

$$
f(x + h) -f(x)
$$

- **原始转写:** `f(x + h) -f(x)`
- **英文上下文:** tively, and if we substitute these approximations into the earlier expression, then we obtain -f(x) -f(x -h),
- **转写说明:** clean mathematical typography

### F16. mathematical-expression · PDF p.57 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
(f (x+h)-2f(x)+f(x-h))/h_{2}(f(x^{2}. Dividing + h)+
```

- **原始转写:** `(f (x+h)-2f(x)+f(x-h))/h2(f(x2. Dividing + h)+`
- **英文上下文:** h
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F17. mathematical-expression · PDF p.58 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
f (x -h)) -f (x)
```

- **原始转写:** `f (x -h)) -f (x)`
- **英文上下文:** f (x -h)) -f (x): that is, the difference between the
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F18. mathematical-expression · PDF p.58 · `medium`

$$
x -h.
$$

- **原始转写:** `x -h.`
- **英文上下文:** surrounding points x + h and x -h.
- **转写说明:** fragment, residual prose, or long multi-line expression

### F19. equation-or-identity · PDF p.58 · `high`

$$
\partial \partial t^{2}h_{2} = \partial ^{2}h
$$

- **原始转写:** `∂∂t2h2 = ∂2h`
- **英文上下文:** indeed—for example, if that speed is thirty miles per motion of a vibrating string that connects two points ∂x2. v2
- **转写说明:** clean mathematical typography

### F20. mathematical-expression · PDF p.58 · `high`

$$
\partial x_{2}.
$$

- **原始转写:** `∂x2.`
- **英文上下文:** ∂2h ∂t2 = ∂2h v2
- **转写说明:** clean mathematical typography

### F21. mathematical-expression · PDF p.58 · `high`

$$
f(x +h)
$$

- **原始转写:** `f(x +h)`
- **英文上下文:** if f is linear, then the average of f(x -h) and f(x +h)
- **转写说明:** clean mathematical typography

### F22. mathematical-expression · PDF p.58 · `medium`

$$
f(x -h)
$$

- **原始转写:** `f(x -h)`
- **英文上下文:** if f is linear, then the average of f(x -h) and f(x +h)
- **转写说明:** fragment, residual prose, or long multi-line expression

### F23. mathematical-expression · PDF p.58 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
x is f(x + h) \approx f(x) + hf^{′}(x) +
```

- **原始转写:** `x is f(x + h) ≈f(x) + hf′(x) +`
- **英文上下文:** ratic ones: the best quadratic approximation for a funcage height on either side: if the string lies above the tangent line at x, then there will be an upwards force, 2h2f ′′(x), an approximation that one can check is
- **转写说明:** expression appears truncated

### F24. mathematical-expression · PDF p.58 · `high`

$$
h_{2}^{2}f \\text{prime} \\text{prime} (x)
$$

- **原始转写:** `2h2f ′′(x)`
- **英文上下文:** 2h2f ′′(x), an approximation that one can check is
- **转写说明:** clean mathematical typography

### F25. mathematical-expression · PDF p.58 · `high`

$$
\partial y_{2} + \partial ^{2}h
$$

- **原始转写:** `∂y2 + ∂2h`
- **英文上下文:** ∂t2 = ∂2h ∂x2 + ∂2h ∂z2, v2
- **转写说明:** clean mathematical typography

### F26. mathematical-expression · PDF p.58 · `high`

$$
\partial x_{2} + \partial ^{2}h
$$

- **原始转写:** `∂x2 + ∂2h`
- **英文上下文:** ∂2h ∂t2 = ∂2h ∂y2 + ∂2h ∂z2,
- **转写说明:** clean mathematical typography

### F27. equation-or-identity · PDF p.58 · `high`

$$
\partial \partial t^{2}h_{2} = \Delta h.
$$

- **原始转写:** `∂∂t2h2 = Δh.`
- **英文上下文:** ∂z2, v2 ∂2h
- **转写说明:** clean mathematical typography

### F28. equation-or-identity · PDF p.58 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
, \Delta f =
```

- **原始转写:** `, Δf =`
- **英文上下文:** equation, Δf = 0. Intuitively speaking, this says of a
- **转写说明:** expression appears truncated

### F29. equation-or-identity · PDF p.58 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
□^{2}h =
```

- **原始转写:** `□2h =`
- **英文上下文:** as □2h = 0, where □2h is shorthand for
- **转写说明:** expression appears truncated

### F30. mathematical-expression · PDF p.58 · `high`

$$
\Delta h - 1\partial \partial t^{2}h_{2}.
$$

- **原始转写:** `Δh -1∂∂t2h2.`
- **英文上下文:** ∂t2 = Δh. v2 Integration
- **转写说明:** clean mathematical typography

### F31. mathematical-expression · PDF p.58 · `high`

$$
ax + b
$$

- **原始转写:** `ax + b`
- **英文上下文:** implies that f is of the form ax + b. However, for two
- **转写说明:** clean mathematical typography


## 定理、命题与理论陈述

### T1. 公式性陈述 · PDF p.57-58 · `medium`

**中文导读：** 这是“偏微分方程”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> This is not immediately obvious from the formula, but the following (not wholly rigorous) argument in one dimension gives a clue about why second derivatives should be involved.

### T2. 公式性陈述 · PDF p.57-58 · `medium`

**中文导读：** 这是“偏微分方程”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> (If one substitutes - h for h in the above expression, one obtains the more usual formula, but this one is more convenient here.) The derivatives f ′ (x) and f ′ (x - h) can themselves be approximated by (f (x + h) - f (x))/h and (f (x) - f(x - h))/h, respectively, and if we substitute these approximations into the earlier expression, then we obtain f(x + h) - f(x) - f(x) - f(x - h), h h h which equals (f (x + h) - 2 f(x) + f(x - h))/h 2.

### T3. 理论陈述 · PDF p.57-58 · `medium`

**中文导读：** 这是“偏微分方程”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> If f is a function of just one variable x, this says that the second derivative of f is zero, which implies that f is of the form ax + b.


## 数学概念清单

- **热方程 — heat equation** · PDF p.57
- **right now — right now** · PDF p.57
- **Laplacian — Laplacian** · PDF p.57
- **相等 — equal** · PDF p.58
- **quad — quad-** · PDF p.58
- **ratic — ratic** · PDF p.58
- **conductivity — conductivity** · PDF p.58
- **Laplace — Laplace** · PDF p.58
- **方程 — equation** · PDF p.58
- **d’Alembertian — d’Alembertian** · PDF p.58
- **波动方程 — wave equation** · PDF p.58

## 展开的原书交叉引用

### R1. 偏微分方程 (IV.12)

- **对应英文:** Partial Differential Equations
- **图谱节点:** `field-partial-differential-equations`
- **出现次数:** 1
- **证据 PDF 页:** 57
> 原文在 PDF 第 57 页显式引用“偏微分方程（IV.12）”。


## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
