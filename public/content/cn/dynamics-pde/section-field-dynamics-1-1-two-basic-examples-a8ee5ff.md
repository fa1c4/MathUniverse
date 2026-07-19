---
id: section-field-dynamics-1-1-two-basic-examples-a8ee5ff
lang: cn
name: 两个基本例子
name_other: Two Basic Examples
name_cn: 两个基本例子
name_en: Two Basic Examples
kind: section
kind_label: 原文章节
branch: dynamics-pde
branch_name: 微分方程与动力系统
summary: 本节围绕“两个基本例子”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“动力系统”以及微分方程与动力系统知识体系中的位置。
summary_cn: 本节围绕“两个基本例子”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“动力系统”以及微分方程与动力系统知识体系中的位置。
summary_en: Within “Dynamics,” this section organizes representative examples and shows what they reveal for “Two Basic Examples.”
  It is indexed as part of Differential Equations & Dynamics and connected to the source hierarchy and every explicit cross-reference
  detected in the book.
intuition: ''
objects: []
key_ideas: []
questions:
- 解是否存在且唯一？
- 长期行为是否稳定？
- 奇性或混沌何时出现？
section: IV.14 §1.1
book_page: 493
book_page_end: 494
pdf_page: 516
pdf_page_end: 517
author: Bodil Branner
status: null
status_cn: null
status_en: null
level: 4
value: 1.9200000000000002
color: '#fb923c'
keywords:
- 两个基本例子
- Two Basic Examples
- IV.14 §1.1
- 动力系统
- Dynamics
source_synopsis_en: ''
outline: []
parent: section-field-dynamics-1-introduction-ad94eaa
parent_article: field-dynamics
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: 0f244e72fd6119f54ad39c0f6ec83631675fa9b85a7d730ad0c91406b3124086
source_character_count: 3479
content_path: cn/dynamics-pde/section-field-dynamics-1-1-two-basic-examples-a8ee5ff.md
relations:
- target: section-field-dynamics-1-introduction-ad94eaa
  type: belongs_to
  label: 归属
  note: “两个基本例子”是“引言”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: section-core-algorithm-2-3-the-newton-raphson-method-recurrence-formulas-65af597
  type: cross_reference
  label: 书内交叉引用
  note: '原书从“两个基本例子”显式引用“The Newton-Raphson Method: Recurrence Formulas（II.4 §2.3）”，聚合 1 次。'
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 517
  count: 1
  evidence_en:
  - it comes to guiding satellites and other space missions. (ii) newton’s method [II.4 §2.3] for solving equations is quite
    different and does not involve differen-
- target: result-three-body
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“两个基本例子”显式引用“三体问题（V.33）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 517
  count: 1
  evidence_en:
  - of equations can no longer be solved explicitly (see the three-body problem [V.33]). Nevertheless, Newton’s equations
    are of great practical importance when
math_content_version: 0.5.0
source_catalog_id: section-field-dynamics-1-1-two-basic-examples-a8ee5ff
definition_count: 0
theory_statement_count: 2
formula_count: 12
concept_marker_count: 0
expanded_reference_count: 2
formula_confidence:
  high: 8
  low: 3
  medium: 1
---

# 两个基本例子

> English: **Two Basic Examples**

## 概览

本节围绕“两个基本例子”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“动力系统”以及微分方程与动力系统知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**微分方程与动力系统**
- 原书位置：**IV.14 §1.1**
- 书中页码：**493**
- PDF 页码：**516**
- 作者：**Bodil Branner**
- 所属文章：**动力系统** / Dynamics

## 核心问题

- 解是否存在且唯一？
- 长期行为是否稳定？
- 奇性或混沌何时出现？

## 直接联系

- **归属** → **引言**：“两个基本例子”是“引言”之下的原文章节节点。
- **书内交叉引用** → **牛顿–拉夫森法：递推公式**：原书在“两个基本例子”中显式指向“牛顿–拉夫森法：递推公式”（聚合 1 次）。
- **书内交叉引用** → **三体问题**：原书在“两个基本例子”中显式指向“三体问题”（聚合 1 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# Two Basic Examples：完整数学理论卡

> English: **Two Basic Examples**

## 来源与覆盖

- **原书位置:** IV.14 §1.1
- **数学分支:** dynamics-pde
- **定义陈述:** 0
- **理论陈述:** 2
- **公式:** 12
- **概念标记:** 0
- **显式引用:** 2

## 严谨定义与定义性陈述

本条目未检测到显式定义句；请结合下方理论陈述与公式阅读。

## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. mathematical-expression · PDF p.516 · `high`

$$
∥_{j \ne i}rr_{j}^{j} - -rr_{i}^{i}∥^{3}.
$$

- **原始转写:** `j≠i∥rrjj - -rrii∥3.`
- **英文上下文:** Two Basic Examples \sum rj(t) -ri(t)
- **转写说明:** clean mathematical typography

### F2. mathematical-expression · PDF p.516 · `high`

$$
r_{j}(t) -r_{i}(t)
$$

- **原始转写:** `rj(t) -ri(t)`
- **英文上下文:** j≠i \sum mir′′ i(t) = g
- **转写说明:** clean mathematical typography

### F3. equation-or-identity · PDF p.516 · `high`

$$
(t)_{i} = g
$$

- **原始转写:** `i(t) = g`
- **英文上下文:** rj(t) -ri(t) mir′′ mimj ∥rj(t) -ri(t)∥3,
- **转写说明:** clean mathematical typography

### F4. mathematical-expression · PDF p.516 · `high`

$$
∥_{j \ne i}r_{j}(t) -r_{i}(t)∥^{3},
$$

- **原始转写:** `j≠i∥rj(t) -ri(t)∥3,`
- **英文上下文:** i(t) = g mimj
- **转写说明:** clean mathematical typography

### F5. equation-or-identity · PDF p.517 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
f(x) =
```

- **原始转写:** `f(x) =`
- **英文上下文:** that is, a solution to the equation f(x) = 0. Newton’s
- **转写说明:** expression appears truncated

### F6. definition · PDF p.517 · `high`

$$
N_{f} (x) = x -ff(x)_{\\text{prime}}(x).
$$

- **原始转写:** `Nf (x) = x -ff(x)′(x).`
- **英文上下文:** that is, a solution to the equation f(x) = 0. Newton’s idea was to define a new function: To put this more geometrically, Nf (x) is the x-coordinate of the point where the tangent line to the graph
- **转写说明:** clean mathematical typography

### F7. mathematical-expression · PDF p.517 · `high`

$$
N_{f} (x)
$$

- **原始转写:** `Nf (x)`
- **英文上下文:** To put this more geometrically, Nf (x) is the x-coordi-
- **转写说明:** clean mathematical typography

### F8. definition · PDF p.517 · `medium`

$$
(x, f(x))
$$

- **原始转写:** `(x, f(x))`
- **英文上下文:** To put this more geometrically, Nf (x) is the x-coordinate of the point where the tangent line to the graph (If f′(x) = 0, then this tangent line is horizontal and Nf (x) is not defined.)
- **转写说明:** fragment, residual prose, or long multi-line expression

### F9. definition · PDF p.517 · `high`

$$
y = f(x)
$$

- **原始转写:** `y = f(x)`
- **英文上下文:** To put this more geometrically, Nf (x) is the x-coordinate of the point where the tangent line to the graph (If f′(x) = 0, then this tangent line is horizontal and Nf (x) is not defined.)
- **转写说明:** clean mathematical typography

### F10. equation-or-identity · PDF p.517 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
(If f^{′}(x) =
```

- **原始转写:** `(If f′(x) =`
- **英文上下文:** (If f′(x) = 0, then this tangent line is horizontal and
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F11. equation-or-identity · PDF p.517 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
x_{0}, x_{1}, x_{2}, . . . , where x_{1} = N_{f} (x_{0}), x_{2} =
```

- **原始转写:** `x0, x1, x2,..., where x1 = Nf (x0), x2 =`
- **英文上下文:** we start with some value x0 and form the sequence obtained by repeated application of Nf, that is, the Nf (x1), and so on, we can expect that this sequence will converge to a zero of f. And this is true: if the
- **转写说明:** expression appears truncated

### F12. mathematical-expression · PDF p.517 · `high`

$$
N_{f} (x_{1})
$$

- **原始转写:** `Nf (x1)`
- **英文上下文:** Nf (x1), and so on, we can expect that this sequence
- **转写说明:** clean mathematical typography


## 定理、命题与理论陈述

### T1. 理论陈述 · PDF p.516-517 · `high`

**中文导读：** 这是“Two Basic Examples”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Each body is represented by a single point, namely its center of mass, and the motion is determined by Newton’s universal law of gravitation —also called the inverse square law.

### T2. 理论陈述 · PDF p.516-517 · `high`

**中文导读：** 这是“Two Basic Examples”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Since a unit vector in the direction from r i to r j is (r j - r i)/ ∥ r j - r i ∥, we obtain a force of ∑ r j - r i g m i m j ∥ r j - r i ∥ 3. j ≠ i (There is a cube on the bottom rather than a square in order to compensate for the magnitude of r j - r i.) A solution to the N -body problem is a set of differentiable vector functions (r 1 (t),..., r N (t)), depending on time t, that satisfy the N differential equations ∑ r j (t) - r i (t) m i r ′′ i (t) = g m i m j ∥ r j (t) - r i (t) ∥ 3, j ≠ i which result from Newton’s second law, which states that force = mass × acceleration.


## 数学概念清单

未检测到独立的斜体定义标记。

## 展开的原书交叉引用

### R1. The Newton-Raphson Method: Recurrence Formulas (II.4 §2.3)

- **对应英文:** The Newton-Raphson Method: Recurrence Formulas
- **图谱节点:** `section-core-algorithm-2-3-the-newton-raphson-method-recurrence-formulas-65af597`
- **出现次数:** 1
- **证据 PDF 页:** 517
> 原文在 PDF 第 517 页显式引用“The Newton-Raphson Method: Recurrence Formulas（II.4 §2.3）”。

### R2. 三体问题 (V.33)

- **对应英文:** The Three-Body Problem
- **图谱节点:** `result-three-body`
- **出现次数:** 1
- **证据 PDF 页:** 517
> 原文在 PDF 第 517 页显式引用“三体问题（V.33）”。


## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
