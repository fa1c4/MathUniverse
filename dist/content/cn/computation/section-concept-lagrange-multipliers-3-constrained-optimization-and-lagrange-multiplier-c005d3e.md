---
id: section-concept-lagrange-multipliers-3-constrained-optimization-and-lagrange-multiplier-c005d3e
lang: cn
name: 约束优化与拉格朗日乘子
name_other: Constrained Optimization and Lagrange Multipliers
name_cn: 约束优化与拉格朗日乘子
name_en: Constrained Optimization and Lagrange Multipliers
kind: section
kind_label: 原文章节
branch: computation
branch_name: 计算、算法与数值
summary: 本节围绕“约束优化与拉格朗日乘子”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“优化与拉格朗日乘子”以及计算、算法与数值知识体系中的位置。
summary_cn: 本节围绕“约束优化与拉格朗日乘子”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“优化与拉格朗日乘子”以及计算、算法与数值知识体系中的位置。
summary_en: Within “Optimization and Lagrange Multipliers,” this section develops the topic's definitions, questions, examples,
  and conceptual relationships for “Constrained Optimization and Lagrange Multipliers.” It is indexed as part of Computation,
  Algorithms & Numerics and connected to the source hierarchy and every explicit cross-reference detected in the book.
intuition: ''
objects:
- over 所有 pairs
- satisfying constraint
- constrained
- unconstrained
- 直线
- 曲线
- Lagrange multiplier
- Lagrangian
key_ideas: []
questions:
- 问题是否可计算？
- 算法需要多少时间和空间？
- 近似误差是否稳定？
section: III.64 §3
book_page: 256
book_page_end: 257
pdf_page: 279
pdf_page_end: 280
author: Keith Ball
status: null
status_cn: null
status_en: null
level: 3
value: 2.45
color: '#8b5cf6'
keywords:
- 约束优化与拉格朗日乘子
- Constrained Optimization and Lagrange Multipliers
- III.64 §3
- 优化与拉格朗日乘子
- Optimization and Lagrange Multipliers
- over 所有 pairs
- satisfying constraint
- constrained
- unconstrained
- 直线
- 曲线
- Lagrange multiplier
- Lagrangian
source_synopsis_en: ''
outline: []
parent: concept-lagrange-multipliers
parent_article: concept-lagrange-multipliers
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: d24b5c75a6ff9da2f5e0e3314c8f8624c82b2da274136f81207e53949f0e41cf
source_character_count: 3126
content_path: cn/computation/section-concept-lagrange-multipliers-3-constrained-optimization-and-lagrange-multiplier-c005d3e.md
relations:
- target: concept-lagrange-multipliers
  type: belongs_to
  label: 归属
  note: “约束优化与拉格朗日乘子”是“优化与拉格朗日乘子”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
math_content_version: 0.5.0
source_catalog_id: section-concept-lagrange-multipliers-3-constrained-optimization-and-lagrange-multiplier-c005d3e
definition_count: 1
theory_statement_count: 0
formula_count: 22
concept_marker_count: 8
expanded_reference_count: 0
formula_confidence:
  high: 15
  low: 4
  medium: 3
---

# 约束优化与拉格朗日乘子

> English: **Constrained Optimization and Lagrange Multipliers**

## 概览

本节围绕“约束优化与拉格朗日乘子”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“优化与拉格朗日乘子”以及计算、算法与数值知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**计算、算法与数值**
- 原书位置：**III.64 §3**
- 书中页码：**256**
- PDF 页码：**279**
- 作者：**Keith Ball**
- 所属文章：**优化与拉格朗日乘子** / Optimization and Lagrange Multipliers

## 核心问题

- 问题是否可计算？
- 算法需要多少时间和空间？
- 近似误差是否稳定？

## 直接联系

- **归属** → **优化与拉格朗日乘子**：“约束优化与拉格朗日乘子”是“优化与拉格朗日乘子”之下的原文章节节点。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# Constrained Optimization and Lagrange Multipliers：完整数学理论卡

> English: **Constrained Optimization and Lagrange Multipliers**

## 来源与覆盖

- **原书位置:** III.64 §3
- **数学分支:** computation
- **定义陈述:** 1
- **理论陈述:** 0
- **公式:** 22
- **概念标记:** 8
- **显式引用:** 0

## 严谨定义与定义性陈述

### D1. Lagrange multiplier

- **英文术语:** Lagrange multiplier
- **证据位置:** PDF p.279-280; confidence `high`

**中文结构化表述：** 原文将该对象命名为“Lagrange multiplier”；严格条件见英文陈述。

**原文严谨表述：**

> (Taking λ = - 1 yields the minimum.) The number λ that we introduced to solve the problem is called a Lagrange multiplier.


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. equation-or-identity · PDF p.279 · `high`

$$
F(x, y) = 4y -x
$$

- **原始转写:** `F(x, y) = 4y -x`
- **英文上下文:** Consider, for example, the following problem. Find the maximum value of over all pairs (x, y) satisfying the constraint G(x, y) = x2-xy + y2-x + y -4 = 0.
- **转写说明:** clean mathematical typography

### F2. definition · PDF p.279 · `high`

$$
G(x, y) = x^{2} -xy + y^{2} -x + y -4 = 0.
$$

- **原始转写:** `G(x, y) = x2-xy + y2-x + y -4 = 0.`
- **英文上下文:** F(x, y) = 4y -x over all pairs (x, y) satisfying the constraint (2) Figure 2 shows the curve in the xy-plane defined by
- **转写说明:** clean mathematical typography

### F3. equation-or-identity · PDF p.279 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
G(x, y) =
```

- **原始转写:** `G(x, y) =`
- **英文上下文:** G(x, y) = 0 (an ellipse), and also a number of contour
- **转写说明:** expression appears truncated

### F4. equation-or-identity · PDF p.280 · `high`

$$
y -x = V
$$

- **原始转写:** `y -x = V`
- **英文上下文:** which the corresponding contour 4y -x = V contains
- **转写说明:** clean mathematical typography

### F5. equation-or-identity · PDF p.280 · `high`

$$
\nabla F = \lambda \nabla G
$$

- **原始转写:** `∇F = λ∇G`
- **英文上下文:** that ∇F = λ∇G. The remarkable fact about this refor-
- **转写说明:** clean mathematical typography

### F6. equation-or-identity · PDF p.280 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
y -x =
```

- **原始转写:** `y -x =`
- **英文上下文:** touches the curve is the one labeled 4y -x = 7. So the
- **转写说明:** expression appears truncated

### F7. mathematical-expression · PDF p.280 · `medium`

$$
(1, 2).
$$

- **原始转写:** `(1, 2).`
- **英文上下文:** It is easy to check that this point is (1, 2).
- **转写说明:** fragment, residual prose, or long multi-line expression

### F8. definition · PDF p.280 · `high`

$$
G_{m} (x_{1},..., x G_{1}(x_{n 1}),..., x_{n}) = 0, G_{2}(x_{1},..., x_{n}) = 0,...,
$$

- **原始转写:** `Gm(x1,..., x G1(xn1),..., xn) = 0, G2(x1,..., xn) = 0,...,`
- **英文上下文:** tion F of many variables x1,..., xn under many conthe optimizing line is tangent to the curve: the line and was chosen to be a contour of the function F. The curve Lagrange multiplier for each constraint and define the
- **转写说明:** clean mathematical typography

### F9. mathematical-expression · PDF p.280 · `high`

$$
L(x_{1},..., x_{n}, \lambda _{1},..., \lambda _{m} )
$$

- **原始转写:** `L(x1,..., xn, λ1,..., λm)`
- **英文上下文:** sion in the previous section we know that these contours are perpendicular to the gradients of F and G, respectively (at the point in question). So the two gradient vectors are parallel to one another and are therefore
- **转写说明:** clean mathematical typography

### F10. equation-or-identity · PDF p.280 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
G_{i}(x_{1}, . . . , x_{n}) =
```

- **原始转写:** `Gi(x1,..., xn) =`
- **英文上下文:** and only if Gi(x1,..., xn) = 0. And the partial deriva-
- **转写说明:** expression appears truncated

### F11. equation-or-identity · PDF p.280 · `high`

$$
G(x, y) = 0.
$$

- **原始转写:** `G(x, y) = 0.`
- **英文上下文:** tives with respect to the xi will all be zero if and only if maximize F(x, y) ∇F = We look for a point (x, y) and a number λ such that
- **转写说明:** clean mathematical typography

### F12. mathematical-expression · PDF p.280 · `medium`

$$
F(x, y)
$$

- **原始转写:** `F(x, y)`
- **英文上下文:** constrained optimization problem tives with respect to the xi will all be zero if and only if subject to G(x, y) = 0. ∇F =
- **转写说明:** fragment, residual prose, or long multi-line expression

### F13. equation-or-identity · PDF p.280 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
\nabla F =
```

- **原始转写:** `∇F =`
- **英文上下文:** maximize F(x, y) subject to G(x, y) = 0. We look for a point (x, y) and a number λ such that perpendicular to all the gradients ∇Gi (and therefore
- **转写说明:** expression appears truncated

### F14. equation-or-identity · PDF p.280 · `high`

$$
\nabla F(x, y) = \lambda \nabla G(x, y)
$$

- **原始转写:** `∇F(x, y) = λ∇G(x, y)`
- **英文上下文:** perpendicular to all the gradients ∇Gi (and therefore lies in all their “contour hypersurfaces”) will be perpenand G(x, y) = 0.
- **转写说明:** clean mathematical typography

### F15. equation-or-identity · PDF p.280 · `high`

$$
4 = \lambda (-x + 2y + 1),
$$

- **原始转写:** `4 = λ(-x + 2y + 1),`
- **英文上下文:** are satisfied. -1 = λ(2x -y -1), Problems of this kind occur frequently in economics, where the objective function F is a cost (which we are
- **转写说明:** clean mathematical typography

### F16. equation-or-identity · PDF p.280 · `high`

$$
-1 = \lambda (2x -y -1),
$$

- **原始转写:** `-1 = λ(2x -y -1),`
- **英文上下文:** partial derivative equations, are satisfied. 4 = λ(-x + 2y + 1), Problems of this kind occur frequently in economics,
- **转写说明:** clean mathematical typography

### F17. equation-or-identity · PDF p.280 · `high`

$$
y =7 -\lambda
$$

- **原始转写:** `y =7 -λ`
- **英文上下文:** from which we conclude that probably trying to minimize), and the constraints force x =2 + λ 3λ,
- **转写说明:** clean mathematical typography

### F18. equation-or-identity · PDF p.280 · `high`

$$
x =2 + \lambda
$$

- **原始转写:** `x =2 + λ`
- **英文上下文:** probably trying to minimize), and the constraints force y =7 -λ 3λ, 3λ.
- **转写说明:** clean mathematical typography

### F19. equation-or-identity · PDF p.280 · `high`

$$
13(1 -\lambda ^{2})= 0,
$$

- **原始转写:** `13(1 -λ2)= 0,`
- **英文上下文:** want to minimize the total cost of supplies of various 0, we obtain various nutritional demands. In this case, the Lagrange 3λ2
- **转写说明:** clean mathematical typography

### F20. mathematical-expression · PDF p.280 · `medium`

$$
(1, 2)
$$

- **原始转写:** `(1, 2)`
- **英文上下文:** stitute λ = 1 into (4), we get the point (1, 2) where F is
- **转写说明:** fragment, residual prose, or long multi-line expression

### F21. equation-or-identity · PDF p.280 · `high`

$$
L(x, y, \lambda ) = F(x, y) -\lambda G(x, y)
$$

- **原始转写:** `L(x, y, λ) = F(x, y) -λG(x, y)`
- **英文上下文:** reformulate the problem by defining the Lagrangian For a further use of Lagrange multipliers, see the mathematics of traffic in networks [VII.4]. and then condensing the equations (3) into a single
- **转写说明:** clean mathematical typography

### F22. equation-or-identity · PDF p.280 · `high`

$$
\nabla L = 0.
$$

- **原始转写:** `∇L = 0.`
- **英文上下文:** equation III.65 If you take a quotient [I.3 §3.3] of the plane R2by a The reason this works is that if we differentiate L with
- **转写说明:** clean mathematical typography


## 定理、命题与理论陈述

本条目未检测到显式定理性陈述。

## 数学概念清单

- **over 所有 pairs — over all pairs** · PDF p.279
- **satisfying constraint — satisfying the constraint** · PDF p.279
- **constrained — constrained** · PDF p.280
- **unconstrained — unconstrained** · PDF p.280
- **直线 — line** · PDF p.280
- **曲线 — curve** · PDF p.280
- **Lagrange multiplier — Lagrange multiplier** · PDF p.280
- **Lagrangian — Lagrangian** · PDF p.280

## 展开的原书交叉引用

本条目没有检测到显式方括号交叉引用。

## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
