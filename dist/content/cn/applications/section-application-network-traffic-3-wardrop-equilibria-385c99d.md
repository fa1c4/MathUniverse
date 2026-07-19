---
id: section-application-network-traffic-3-wardrop-equilibria-385c99d
lang: cn
name: Wardrop 均衡
name_other: Wardrop Equilibria
name_cn: Wardrop 均衡
name_en: Wardrop Equilibria
kind: section
kind_label: 原文章节
branch: applications
branch_name: 跨学科应用
summary: 本节围绕“Wardrop 均衡”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“网络流量数学”以及跨学科应用知识体系中的位置。
summary_cn: 本节围绕“Wardrop 均衡”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“网络流量数学”以及跨学科应用知识体系中的位置。
summary_en: Within “The Mathematics of Traffic in Networks,” this section develops the topic's definitions, questions, examples,
  and conceptual relationships for “Wardrop Equilibria.” It is indexed as part of Applications & Interdisciplinary Mathematics
  and connected to the source hierarchy and every explicit cross-reference detected in the book.
intuition: ''
objects:
- Wardrop equilibrium
- objective 函数
- 非
key_ideas: []
questions:
- 现实系统如何建模？
- 模型的假设和误差是什么？
- 数学结构如何产生可操作结论？
section: VII.4 §3
book_page: 865
book_page_end: 866
pdf_page: 888
pdf_page_end: 889
author: Frank Kelly
status: null
status_cn: null
status_en: null
level: 3
value: 2.45
color: '#84cc16'
keywords:
- Wardrop 均衡
- Wardrop Equilibria
- VII.4 §3
- 网络流量数学
- The Mathematics of Traffic in Networks
- Wardrop equilibrium
- objective 函数
- 非
source_synopsis_en: ''
outline: []
parent: application-network-traffic
parent_article: application-network-traffic
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: 915210583acaf14a8afb372fd95a5108a3653f7191475d72ac7f20cb0d4e36d3
source_character_count: 6580
content_path: cn/applications/section-application-network-traffic-3-wardrop-equilibria-385c99d.md
relations:
- target: application-network-traffic
  type: belongs_to
  label: 归属
  note: “Wardrop 均衡”是“网络流量数学”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: section-article-i-3-some-fundamental-mathematical-definitions-5-5-integration-9b3e904
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“Wardrop 均衡”显式引用“Integration（I.3 §5.5）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 888
  count: 1
  evidence_en:
  - with respect to y j is D j (y j ) , by the fundamental theorem of calculus [I.3 §5.5], and the function to be minimized
    is the sum of these integrals over all links.
- target: concept-lagrange-multipliers
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“Wardrop 均衡”显式引用“优化与拉格朗日乘子（III.64）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 888
  count: 1
  evidence_en:
  - To find a solution to the optimization problem, we will use the method of lagrange multipliers [III.64]. Define the function
math_content_version: 0.5.0
source_catalog_id: section-application-network-traffic-3-wardrop-equilibria-385c99d
definition_count: 2
theory_statement_count: 2
formula_count: 26
concept_marker_count: 3
expanded_reference_count: 2
formula_confidence:
  high: 22
  medium: 2
  low: 2
---

# Wardrop 均衡

> English: **Wardrop Equilibria**

## 概览

本节围绕“Wardrop 均衡”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“网络流量数学”以及跨学科应用知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**跨学科应用**
- 原书位置：**VII.4 §3**
- 书中页码：**865**
- PDF 页码：**888**
- 作者：**Frank Kelly**
- 所属文章：**网络流量数学** / Mathematics of Traffic in Networks

## 核心问题

- 现实系统如何建模？
- 模型的假设和误差是什么？
- 数学结构如何产生可操作结论？

## 直接联系

- **归属** → **网络流量数学**：“Wardrop 均衡”是“网络流量数学”之下的原文章节节点。
- **书内交叉引用** → **积分**：原书在“Wardrop 均衡”中显式指向“积分”（聚合 1 次）。
- **书内交叉引用** → **优化与拉格朗日乘子**：原书在“Wardrop 均衡”中显式指向“优化与拉格朗日乘子”（聚合 1 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# Wardrop Equilibria：完整数学理论卡

> English: **Wardrop Equilibria**

## 来源与覆盖

- **原书位置:** VII.4 §3
- **数学分支:** applications
- **定义陈述:** 2
- **理论陈述:** 2
- **公式:** 26
- **概念标记:** 3
- **显式引用:** 2

## 严谨定义与定义性陈述

### D1. Definition 1

- **英文术语:** Definition 1
- **证据位置:** PDF p.888-889; confidence `medium`

**中文结构化表述：** “”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> What does this mean mathematically?

### D2. 非

- **英文术语:** not
- **证据位置:** PDF p.888-889; confidence `medium`

**中文结构化表述：** “非”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> The result does not mean that average delays in the network will be minimal: a striking illustration of this fact is provided by Braess’s paradox (Braess 1968), which we describe next.


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. inequality · PDF p.888 · `high`

$$
xHx^{j \in} \ge ^{J} =0, y, f, AxD^{j}(u) = d y.u
$$

- **原始转写:** `xHxj∈ ⩾J =0, y, f, AxDj(u) = d y.u`
- **英文上下文:** \sum Minimize yj Dj(u) du
- **转写说明:** clean mathematical typography

### F2. equation-or-identity · PDF p.888 · `high`

$$
Hx = f, Ax = y
$$

- **原始转写:** `Hx = f, Ax = y`
- **英文上下文:** insist that x ⩾0. The constraints Hx = f, Ax = y just
- **转写说明:** clean mathematical typography

### F3. mathematical-expression · PDF p.888 · `high`

$$
D_{j \in J j}(y_{j})A_{jr}.
$$

- **原始转写:** `j∈JDj(yj)Ajr.`
- **英文上下文:** This much is fairly natural, but the function to be \sum rests on the fact that the rate of change of the integral Now the driver using route r could have used any
- **转写说明:** clean mathematical typography

### F4. mathematical-expression · PDF p.888 · `high`

$$
D_{j}(u) du
$$

- **原始转写:** `Dj(u) du`
- **英文上下文:** Hx = f, Ax = y. yj \sum
- **转写说明:** clean mathematical typography

### F5. mathematical-expression · PDF p.888 · `high`

$$
D_{j}(y_{j})
$$

- **原始转写:** `Dj(yj)`
- **英文上下文:** with respect to yj is Dj(yj), by the fundamental
- **转写说明:** clean mathematical typography

### F6. inequality · PDF p.888 · `high`

$$
D_{j}(y_{j})A_{jr} \le
$$

- **原始转写:** `Dj(yj)Ajr ⩽`
- **英文上下文:** \sum Dj(yj)Ajr ′ minimized is the sum of these integrals over all links.
- **转写说明:** clean mathematical typography

### F7. mathematical-expression · PDF p.888 · `high`

$$
D_{j}(y_{j})A_{jr \\text{prime} }
$$

- **原始转写:** `Dj(yj)Ajr ′`
- **英文上下文:** \sum Dj(yj)Ajr ⩽ minimized is the sum of these integrals over all links. j∈J
- **转写说明:** clean mathematical typography

### F8. mathematical-expression · PDF p.888 · `high`

$$
j\in J
$$

- **原始转写:** `j∈J`
- **英文上下文:** Dj(yj)Ajr ′ minimized is the sum of these integrals over all links. j∈J We shall see that the link between Wardrop equilibria
- **转写说明:** clean mathematical typography

### F9. definition · PDF p.888 · `medium`

$$
s(r).
$$

- **原始转写:** `s(r).`
- **英文上下文:** and the optimization problem is a direct consequence of this observation. To find a solution to the optimization problem, we Define a Wardrop equilibrium (Wardrop 1952) to be
- **转写说明:** fragment, residual prose, or long multi-line expression

### F10. equation-or-identity · PDF p.888 · `high`

$$
x = (x_{r}, r \in R)
$$

- **原始转写:** `x = (xr, r ∈R)`
- **英文上下文:** a vector x = (xr, r ∈R) of nonnegative numbers
- **转写说明:** clean mathematical typography

### F11. definition · PDF p.888 · `medium`

$$
L(x, y; \lambda, \mu )
$$

- **原始转写:** `L(x, y; λ, μ)`
- **英文上下文:** Define the function source-destination pair, \sum
- **转写说明:** fragment, residual prose, or long multi-line expression

### F12. mathematical-expression · PDF p.888 · `high`

$$
D_{j}(y_{j})A_{jr \\text{prime} },
$$

- **原始转写:** `Dj(yj)Ajr ′,`
- **英文上下文:** xr > 0 ⇒ Dj(yj)Ajr ⩽ j∈J
- **转写说明:** clean mathematical typography

### F13. inequality · PDF p.888 · `high`

$$
x_{r} > 0 \Rightarrow
$$

- **原始转写:** `xr > 0 ⇒`
- **英文上下文:** \sum Dj(yj)Ajr ⩽ Dj(yj)Ajr ′,
- **转写说明:** clean mathematical typography

### F14. mathematical-expression · PDF p.888 · `high`

$$
D_{j \in J j}(u) du + \lambda \cdot (f -Hx) -\mu \cdot (y -Ax),
$$

- **原始转写:** `j∈JDj(u) du + λ · (f -Hx) -μ · (y -Ax),`
- **英文上下文:** yj \sum
- **转写说明:** clean mathematical typography

### F15. inequality · PDF p.888 · `high`

$$
y = Ax
$$

- **原始转写:** `y = Ax`
- **英文上下文:** where y = Ax. The inequality expresses the defining
- **转写说明:** clean mathematical typography

### F16. inequality · PDF p.888 · `high`

$$
\lambda = (\lambda _{s}, s \in S), \mu = (\mu _{j}, j \in J)
$$

- **原始转写:** `λ = (λs, s ∈S), μ = (μj, j ∈J)`
- **英文上下文:** j∈J where y = Ax. The inequality expresses the defining characteristic of a Wardrop equilibrium: that if a route Lagrange multipliers, to be fixed later. The idea is that if
- **转写说明:** clean mathematical typography

### F17. equation-or-identity · PDF p.889 · `high`

$$
Ax = y
$$

- **原始转写:** `Ax = y`
- **英文上下文:** constraints Hx = f and Ax = y are consistent with the
- **转写说明:** clean mathematical typography

### F18. equation-or-identity · PDF p.889 · `high`

$$
Hx = f
$$

- **原始转写:** `Hx = f`
- **英文上下文:** constraints Hx = f and Ax = y are consistent with the
- **转写说明:** clean mathematical typography

### F19. equation-or-identity · PDF p.889 · `high`

$$
\partial y\partial L_{j} = D_{j}(y_{j}) -\mu _{j}.
$$

- **原始转写:** `∂y∂Lj= Dj(yj) -μj.`
- **英文上下文:** To minimize the function L we need to differentiate. First, Second, \sum
- **转写说明:** clean mathematical typography

### F20. matrix · PDF p.889 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
\partial x\partial L_{r} = -\lambda _{s(r)} +
```

- **原始转写:** `∂x∂Lr= -λs(r) +`
- **英文上下文:** Second, \sum j∈J Note that the form of the matrix H causes the derivative
- **转写说明:** expression appears truncated

### F21. equation-or-identity · PDF p.889 · `high`

$$
\mu _{j} = D_{j}(y_{j})
$$

- **原始转写:** `μj = Dj(yj)`
- **英文上下文:** allow us to deduce that a minimum of L, over all x ⩾0 and all y, occurs when and \sum
- **转写说明:** clean mathematical typography

### F22. equation-or-identity · PDF p.889 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
\lambda _{s(r)} =
```

- **原始转写:** `λs(r) =`
- **英文上下文:** and \sum μjAjr if xr > 0
- **转写说明:** expression appears truncated

### F23. inequality · PDF p.889 · `high`

$$
if_{j \in J}^{j \in J} x x_{r}^{r} > = 0 0.
$$

- **原始转写:** `jj∈∈JJif x xrr > = 0 0.`
- **英文上下文:** λs(r) = μjAjr The equality condition for λs(r) is straightforward: if xr > 0 then small variations up or down in xr should
- **转写说明:** clean mathematical typography

### F24. inequality · PDF p.889 · `high`

$$
\lambda _{s(r)}.
$$

- **原始转写:** `λs(r).`
- **英文上下文:** this we deduce the inequality condition for λs(r).
- **转写说明:** clean mathematical typography

### F25. mathematical-expression · PDF p.889 · `high`

$$
A_{j \in J jr} x_{r} below f_{s}
$$

- **原始转写:** `j∈JAjrxrbelow fs`
- **英文上下文:** a cost: now one charges a price λs for any shortfall of the sum excess of the sum results on convex optimization it is known that there
- **转写说明:** clean mathematical typography

### F26. mathematical-expression · PDF p.889 · `high`

$$
A_{j \in J jr} x_{r} over y_{j}
$$

- **原始转写:** `j∈JAjrxrover yj`
- **英文上下文:** a cost: now one charges a price λs for any shortfall of the sum excess of the sum results on convex optimization it is known that there
- **转写说明:** clean mathematical typography


## 定理、命题与理论陈述

### T1. 定理 · PDF p.888-889 · `high`

**中文导读：** 这是“Wardrop Equilibria”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Its importance rests on the fact that the rate of change of the integral y j D j (u) d u with respect to y j is D j (y j), by the fundamental theorem of calculus [I.3 §5.5], and the function to be minimized is the sum of these integrals over all links.

### T2. 理论陈述 · PDF p.888-889 · `medium`

**中文导读：** 这是“Wardrop Equilibria”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Our solution for the Lagrange multipliers shows that they have a simple interpretation: μ j is the delay on link j and λ s is the minimum delay over all routes serving the node pair s.


## 数学概念清单

- **Wardrop equilibrium — Wardrop equilibrium** · PDF p.888
- **objective 函数 — objective function** · PDF p.889
- **非 — not** · PDF p.889

## 展开的原书交叉引用

### R1. Integration (I.3 §5.5)

- **对应英文:** Integration
- **图谱节点:** `section-article-i-3-some-fundamental-mathematical-definitions-5-5-integration-9b3e904`
- **出现次数:** 1
- **证据 PDF 页:** 888
> 原文在 PDF 第 888 页显式引用“Integration（I.3 §5.5）”。

### R2. 优化与拉格朗日乘子 (III.64)

- **对应英文:** Optimization and Lagrange Multipliers
- **图谱节点:** `concept-lagrange-multipliers`
- **出现次数:** 1
- **证据 PDF 页:** 888
> 原文在 PDF 第 888 页显式引用“优化与拉格朗日乘子（III.64）”。


## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
