---
id: section-field-numerical-analysis-6-numerical-optimization-77bcab6
lang: cn
name: 数值优化
name_other: Numerical Optimization
name_cn: 数值优化
name_en: Numerical Optimization
kind: section
kind_label: 原文章节
branch: computation
branch_name: 计算、算法与数值
summary: 本节围绕“数值优化”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“数值分析”以及计算、算法与数值知识体系中的位置。
summary_cn: 本节围绕“数值优化”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“数值分析”以及计算、算法与数值知识体系中的位置。
summary_en: Within “Numerical Analysis,” this section develops the topic's definitions, questions, examples, and conceptual
  relationships for “Numerical Optimization.” It is indexed as part of Computation, Algorithms & Numerics and connected to
  the source hierarchy and every explicit cross-reference detected in the book.
intuition: ''
objects:
- 牛顿法
- superlinearly
- linearly
- geometrically
- Hessian
- KKT conditions
- 直线 searches
- trust regions
- quasi-Newton meth
- ods
- BFGS
- mula
- objective 函数
- feasible region
- automatic differen
- tiation
- vertex
key_ideas: []
questions:
- 问题是否可计算？
- 算法需要多少时间和空间？
- 近似误差是否稳定？
section: IV.21 §6
book_page: 612
book_page_end: 614
pdf_page: 635
pdf_page_end: 637
author: Lloyd N. Trefethen
status: null
status_cn: null
status_en: null
level: 3
value: 2.45
color: '#8b5cf6'
keywords:
- 数值优化
- Numerical Optimization
- IV.21 §6
- 数值分析
- Numerical Analysis
- 牛顿法
- superlinearly
- linearly
- geometrically
- Hessian
- KKT conditions
- 直线 searches
- trust regions
- quasi-Newton meth
- ods
- BFGS
- mula
- objective 函数
- feasible region
- automatic differen
- tiation
- vertex
source_synopsis_en: ''
outline: []
parent: field-numerical-analysis
parent_article: field-numerical-analysis
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: d907f1204f6035692f98b15dad5ad78d85cbc52834ff80e63d2b7c68ef0b41ff
source_character_count: 9294
content_path: cn/computation/section-field-numerical-analysis-6-numerical-optimization-77bcab6.md
relations:
- target: field-numerical-analysis
  type: belongs_to
  label: 归属
  note: “数值优化”是“数值分析”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: concept-lagrange-multipliers
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“数值优化”显式引用“优化与拉格朗日乘子（III.64）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 636
  count: 1
  evidence_en:
  - conditions for solutions to such problems is nontrivial, a matter involving lagrange multipliers [III.64] and a distinction
    between active and inactive constraints.
- target: concept-simplex-algorithm
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“数值优化”显式引用“单纯形算法（III.84）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 636
  count: 1
  evidence_en:
  - U.S. Air Force in the war, Dantzig invented in 1947 the famous simplex algorithm [III.84] for solving linear programs.
    A linear program is nothing more than
math_content_version: 0.5.0
source_catalog_id: section-field-numerical-analysis-6-numerical-optimization-77bcab6
definition_count: 2
theory_statement_count: 1
formula_count: 24
concept_marker_count: 17
expanded_reference_count: 2
formula_confidence:
  high: 22
  low: 2
---

# 数值优化

> English: **Numerical Optimization**

## 概览

本节围绕“数值优化”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“数值分析”以及计算、算法与数值知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**计算、算法与数值**
- 原书位置：**IV.21 §6**
- 书中页码：**612**
- PDF 页码：**635**
- 作者：**Lloyd N. Trefethen**
- 所属文章：**数值分析** / Numerical Analysis

## 核心问题

- 问题是否可计算？
- 算法需要多少时间和空间？
- 近似误差是否稳定？

## 直接联系

- **归属** → **数值分析**：“数值优化”是“数值分析”之下的原文章节节点。
- **书内交叉引用** → **优化与拉格朗日乘子**：原书在“数值优化”中显式指向“优化与拉格朗日乘子”（聚合 1 次）。
- **书内交叉引用** → **单纯形算法**：原书在“数值优化”中显式指向“单纯形算法”（聚合 1 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# Numerical Optimization：完整数学理论卡

> English: **Numerical Optimization**

## 来源与覆盖

- **原书位置:** IV.21 §6
- **数学分支:** computation
- **定义陈述:** 2
- **理论陈述:** 1
- **公式:** 24
- **概念标记:** 17
- **显式引用:** 2

## 严谨定义与定义性陈述

### D1. 牛顿法

- **英文术语:** Newton’s method
- **证据位置:** PDF p.635-637; confidence `medium`

**中文结构化表述：** “牛顿法”的严格含义由下列英文陈述给出。

**原文严谨表述：**

> Newton’s method then takes the matrix form x (k + 1) = x (k) - (J(x (k))) - 1 F(x (k)), which in practice means that to get x (k + 1) from x (k), we solve a linear system of equations: J(x (k))(x (k + 1) - x (k)) = - F(x (k)).

### D2. vertex

- **英文术语:** vertex
- **证据位置:** PDF p.635-637; confidence `high`

**中文结构化表述：** 当满足以下条件时，称该对象为“vertex”： it is the unique solution of some subset of the equations that define the constraints.) The simplex algorithm proceeds by moving systematically downhill from one vertex to another until an optimal point is reached。

**原文严谨表述：**

> (A point is called a vertex if it is the unique solution of some subset of the equations that define the constraints.) The simplex algorithm proceeds by moving systematically downhill from one vertex to another until an optimal point is reached.


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. mathematical-expression · PDF p.635 · `high`

$$
x^{(k)} \approx x_{\ast}
$$

- **原始转写:** `x(k)≈x∗`
- **英文上下文:** kth step, given an estimate x(k)≈x∗, use the derivative
- **转写说明:** clean mathematical typography

### F2. definition · PDF p.635 · `high`

$$
F^{\\text{prime}}(x^{(k)} )
$$

- **原始转写:** `F′(x(k))`
- **英文上下文:** F′(x(k)) to define a linear approximation from which to
- **转写说明:** clean mathematical typography

### F3. mathematical-expression · PDF p.635 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
x^{(k + 1 )} :
```

- **原始转写:** `x(k+1):`
- **英文上下文:** derive a better estimate x(k+1):
- **转写说明:** clean mathematical typography

### F4. definition · PDF p.635 · `high`

$$
x^{(k + 1 )} = x^{(k)} -F(x^{(k)} )/F^{\\text{prime}}(x^{(k)} ).
$$

- **原始转写:** `x(k+1)= x(k)-F(x(k))/F′(x(k)).`
- **英文上下文:** F′(x(k)) to define a linear approximation from which to derive a better estimate x(k+1): Newton (1669) and Raphson (1690) applied this idea to polynomials, and Simpson (1740) generalized it to
- **转写说明:** clean mathematical typography

### F5. matrix · PDF p.635 · `high`

$$
x^{(k)} \in \mathbb{R}^{n}
$$

- **原始转写:** `x(k)∈Rn`
- **英文上下文:** at a point x(k)∈Rnis the n × n Jacobian matrix with
- **转写说明:** clean mathematical typography

### F6. matrix · PDF p.635 · `high`

$$
J_{ij} (x^{(k)} ) =\partial F^{i}
$$

- **原始转写:** `Jij(x(k)) =∂Fi`
- **英文上下文:** at a point x(k)∈Rnis the n × n Jacobian matrix with entries (x(k)), 1 ⩽i, j ⩽n.
- **转写说明:** clean mathematical typography

### F7. definition · PDF p.635 · `high`

$$
\partial x_{j}(x^{(k)} ), 1 \le i, j \le n.
$$

- **原始转写:** `∂xj(x(k)),1 ⩽i, j ⩽n.`
- **英文上下文:** entries Jij(x(k)) =∂Fi This matrix defines a linear approximation to F(x) that is accurate for x ≈x(k). Newton’s method then takes
- **转写说明:** clean mathematical typography

### F8. mathematical-expression · PDF p.635 · `high`

$$
x \approx x^{(k)}
$$

- **原始转写:** `x ≈x(k)`
- **英文上下文:** is accurate for x ≈x(k). Newton’s method then takes
- **转写说明:** clean mathematical typography

### F9. matrix · PDF p.635 · `high`

$$
x^{(k + 1 )} = x^{(k)} -(J(x^{(k)} ))^{- 1} F(x^{(k)} ),
$$

- **原始转写:** `x(k+1)= x(k)-(J(x(k)))-1F(x(k)),`
- **英文上下文:** is accurate for x ≈x(k). Newton’s method then takes the matrix form which in practice means that to get x(k+1)from x(k), we solve a linear system of equations:
- **转写说明:** clean mathematical typography

### F10. mathematical-expression · PDF p.635 · `high`

$$
x^{(k)},
$$

- **原始转写:** `x(k),`
- **英文上下文:** which in practice means that to get x(k+1)from x(k),
- **转写说明:** clean mathematical typography

### F11. mathematical-expression · PDF p.635 · `high`

$$
x^{(k + 1 )}
$$

- **原始转写:** `x(k+1)`
- **英文上下文:** which in practice means that to get x(k+1)from x(k),
- **转写说明:** clean mathematical typography

### F12. equation-or-identity · PDF p.635 · `high`

$$
J(x^{(k)} )(x^{(k + 1 )} -x^{(k)} ) = -F(x^{(k)} ).
$$

- **原始转写:** `J(x(k))(x(k+1)-x(k)) = -F(x(k)).`
- **英文上下文:** which in practice means that to get x(k+1)from x(k), we solve a linear system of equations: As long as J is Lipschitz continuous and nonsingular at x∗and the initial guess is good enough, the
- **转写说明:** clean mathematical typography

### F13. equation-or-identity · PDF p.635 · `high`

$$
∥x^{(k + 1 )} -x_{\ast}∥= O(∥x^{(k)} -x_{\ast}∥^{2}).
$$

- **原始转写:** `∥x(k+1)-x∗∥= O(∥x(k)-x∗∥2).`
- **英文上下文:** lar at x∗and the initial guess is good enough, the convergence of this iteration is quadratic: (1) Students often think it might be a good idea to develop
- **转写说明:** clean mathematical typography

### F14. mathematical-expression · PDF p.635 · `high`

$$
x \in \mathbb{R}^{n}
$$

- **原始转写:** `x ∈Rn`
- **英文上下文:** imizing a scalar function f of a variable x ∈Rn: to
- **转写说明:** clean mathematical typography

### F15. equation-or-identity · PDF p.635 · `high`

$$
g(x) = \nabla f(x)
$$

- **原始转写:** `g(x) = ∇f(x)`
- **英文上下文:** g(x) = ∇f(x), an n-vector. The derivative of g is the
- **转写说明:** clean mathematical typography

### F16. matrix · PDF p.635 · `high`

$$
\partial ^{2}f
$$

- **原始转写:** `∂2f`
- **英文上下文:** g(x) = ∇f(x), an n-vector. The derivative of g is the Jacobian matrix known as the Hessian of f, with entries Hij(x(k)) = (x(k)),
- **转写说明:** clean mathematical typography

### F17. inequality · PDF p.635 · `high`

$$
(x^{(k)} ), 1 \le i, j \le n,
$$

- **原始转写:** `(x(k)),1 ⩽i, j ⩽n,`
- **英文上下文:** ∂2f Hij(x(k)) = ∂xi∂xj
- **转写说明:** clean mathematical typography

### F18. matrix · PDF p.635 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
H_{ij} (x^{(k)} ) =
```

- **原始转写:** `Hij(x(k)) =`
- **英文上下文:** Jacobian matrix known as the Hessian of f, with entries ∂2f (x(k)), 1 ⩽i, j ⩽n,
- **转写说明:** expression appears truncated

### F19. mathematical-expression · PDF p.635 · `high`

$$
\partial x_{i}\partial x_{j}
$$

- **原始转写:** `∂xi∂xj`
- **英文上下文:** (x(k)), 1 ⩽i, j ⩽n,
- **转写说明:** clean mathematical typography

### F20. mathematical-expression · PDF p.636 · `high`

$$
f :\mathbb{R}^{n} \to \mathbb{R}
$$

- **原始转写:** `f : Rn→R`
- **英文上下文:** f : Rn→R is to be minimized subject to certain equal-
- **转写说明:** clean mathematical typography

### F21. inequality · PDF p.636 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
c_{j}(x) =
```

- **原始转写:** `cj(x) =`
- **英文上下文:** ity constraints cj(x) = 0 and inequality constraints
- **转写说明:** expression appears truncated

### F22. inequality · PDF p.636 · `high`

$$
d_{j}(x) \ge
$$

- **原始转写:** `dj(x) ⩾`
- **英文上下文:** dj(x) ⩾0, where {cj} and {dj} are also functions from
- **转写说明:** clean mathematical typography

### F23. mathematical-expression · PDF p.636 · `high`

$$
{c_{j}}
$$

- **原始转写:** `{cj}`
- **英文上下文:** dj(x) ⩾0, where {cj} and {dj} are also functions from
- **转写说明:** clean mathematical typography

### F24. mathematical-expression · PDF p.636 · `high`

$$
{d_{j}}
$$

- **原始转写:** `{dj}`
- **英文上下文:** dj(x) ⩾0, where {cj} and {dj} are also functions from
- **转写说明:** clean mathematical typography


## 定理、命题与理论陈述

### T1. 公式性陈述 · PDF p.635-637 · `medium`

**中文导读：** 这是“Numerical Optimization”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> An illustration of the urgency of this subject at the time is the fact that in 1970 the optimal rank-two symmetric positivedefinite quasi-Newton updating formula was published independently by no fewer than four different authors, namely Broyden, Fletcher, Goldfarb, and Shanno; their discovery has been known ever since as the BFGS formula.


## 数学概念清单

- **牛顿法 — Newton’s method** · PDF p.635
- **superlinearly — superlinearly** · PDF p.635
- **linearly — linearly** · PDF p.635
- **geometrically — geometrically** · PDF p.635
- **Hessian — Hessian** · PDF p.635
- **KKT conditions — KKT conditions** · PDF p.636
- **直线 searches — line searches** · PDF p.636
- **trust regions — trust regions** · PDF p.636
- **quasi-Newton meth — quasi-Newton meth-** · PDF p.636
- **ods — ods** · PDF p.636
- **BFGS — BFGS for-** · PDF p.636
- **mula — mula** · PDF p.636
- **objective 函数 — objective function** · PDF p.636
- **feasible region — feasible region** · PDF p.636
- **automatic differen — automatic differen-** · PDF p.636
- **tiation — tiation** · PDF p.636
- **vertex — vertex** · PDF p.636

## 展开的原书交叉引用

### R1. 优化与拉格朗日乘子 (III.64)

- **对应英文:** Optimization and Lagrange Multipliers
- **图谱节点:** `concept-lagrange-multipliers`
- **出现次数:** 1
- **证据 PDF 页:** 636
> 原文在 PDF 第 636 页显式引用“优化与拉格朗日乘子（III.64）”。

### R2. 单纯形算法 (III.84)

- **对应英文:** The Simplex Algorithm
- **图谱节点:** `concept-simplex-algorithm`
- **出现次数:** 1
- **证据 PDF 页:** 636
> 原文在 PDF 第 636 页显式引用“单纯形算法（III.84）”。


## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
