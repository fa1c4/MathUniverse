---
id: section-result-atiyah-singer-3-an-example-d28ba70
lang: cn
name: 一个例子
name_other: An Example
name_cn: 一个例子
name_en: An Example
kind: section
kind_label: 原文章节
branch: topology
branch_name: 拓扑
summary: 本节围绕“一个例子”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“阿蒂亚–辛格指标定理”以及拓扑知识体系中的位置。
summary_cn: 本节围绕“一个例子”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“阿蒂亚–辛格指标定理”以及拓扑知识体系中的位置。
summary_en: Within “The Atiyah-Singer Index Theorem,” this section organizes representative examples and shows what they reveal
  for “An Example.” It is indexed as part of Topology and connected to the source hierarchy and every explicit cross-reference
  detected in the book.
intuition: ''
objects:
- polyno
- mial
- either
- 或
- square-integrable
- Bott periodicity 定理
- Bott invariant
- analytical
- winding 数
- Bott generator
key_ideas: []
questions:
- 两个空间是否可连续变形为彼此？
- 怎样构造可计算的不变量？
- 局部结构如何拼成整体？
section: V.2 §3
book_page: 682
book_page_end: 683
pdf_page: 705
pdf_page_end: 706
author: Nigel Higson and John Roe
status: null
status_cn: null
status_en: null
level: 3
value: 2.45
color: '#2dd4bf'
keywords:
- 一个例子
- An Example
- V.2 §3
- 阿蒂亚–辛格指标定理
- The Atiyah-Singer Index Theorem
- polyno
- mial
- either
- 或
- square-integrable
- Bott periodicity 定理
- Bott invariant
- analytical
- winding 数
- Bott generator
source_synopsis_en: ''
outline: []
parent: result-atiyah-singer
parent_article: result-atiyah-singer
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: 33ca1e2f6ad77a414d078f7490a73eb1c4da98e204ec89c0c11e402b9ef69d57
source_character_count: 3810
content_path: cn/topology/section-result-atiyah-singer-3-an-example-d28ba70.md
relations:
- target: result-atiyah-singer
  type: belongs_to
  label: 归属
  note: “一个例子”是“阿蒂亚–辛格指标定理”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
math_content_version: 0.5.0
source_catalog_id: section-result-atiyah-singer-3-an-example-d28ba70
definition_count: 2
theory_statement_count: 9
formula_count: 12
concept_marker_count: 10
expanded_reference_count: 0
formula_confidence:
  high: 11
  low: 1
---

# 一个例子

> English: **An Example**

## 概览

本节围绕“一个例子”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“阿蒂亚–辛格指标定理”以及拓扑知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**拓扑**
- 原书位置：**V.2 §3**
- 书中页码：**682**
- PDF 页码：**705**
- 作者：**Nigel Higson and John Roe**
- 所属文章：**阿蒂亚–辛格指标定理** / Atiyah–Singer Index Theorem

## 核心问题

- 两个空间是否可连续变形为彼此？
- 怎样构造可计算的不变量？
- 局部结构如何拼成整体？

## 直接联系

- **归属** → **阿蒂亚–辛格指标定理**：“一个例子”是“阿蒂亚–辛格指标定理”之下的原文章节节点。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# An Example：完整数学理论卡

> English: **An Example**

## 来源与覆盖

- **原书位置:** V.2 §3
- **数学分支:** topology
- **定义陈述:** 2
- **理论陈述:** 9
- **公式:** 12
- **概念标记:** 10
- **显式引用:** 0

## 严谨定义与定义性陈述

### D1. square-integrable

- **英文术语:** square-integrable
- **证据位置:** PDF p.705-706; confidence `medium`

**中文结构化表述：** “square-integrable”的严格含义由下列英文陈述给出。

**原文严谨表述：**

> Let us also agree to consider only solutions f of the equation or its adjoint that are square-integrable, which means that | f(x) | 2 d x < ∞.

### D2. Bott invariant

- **英文术语:** Bott invariant
- **证据位置:** PDF p.705-706; confidence `medium`

**中文结构化表述：** Bott invariant 的充要条件为：the Bott invariants of the two maps agree。

**原文严谨表述：**

> Furthermore, Bott’s theorem asserts that, provided that k ⩾ n, one such map can be continuously deformed into another if and only if the Bott invariants of the two maps agree.


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. mathematical-expression · PDF p.705 · `high`

$$
a_{j}(x)
$$

- **原始转写:** `aj(x)`
- **英文上下文:** for which the coefficients aj(x) and b(x) are polyno-
- **转写说明:** clean mathematical typography

### F2. mathematical-expression · PDF p.705 · `high`

$$
\xi _{1}a_{1}(x) + \cdot \cdot \cdot + i\xi _{n}a_{n}(x) + b(x)
$$

- **原始转写:** `ξ1a1(x) + · · · + iξnan(x) + b(x)`
- **英文上下文:** mial functions of x, with aj of degree m -1 or less and b of degree m or less. The expression is then a polynomial in both x and ξ of degree m or less. Let us strengthen the hypothesis of ellipticity by
- **转写说明:** clean mathematical typography

### F3. inequality · PDF p.705 · `high`

$$
|f(x)|^{2}dx < \infty.
$$

- **原始转写:** `|f(x)|2dx < ∞.`
- **英文上下文:** agree to consider only solutions f of the equation or its adjoint that are square-integrable, which means that All these extra hypotheses are types of boundary conditions (the behaviors of the equation and its solutions
- **转写说明:** clean mathematical typography

### F4. equation-or-identity · PDF p.705 · `high`

$$
x+ xf = 0.
$$

- **原始转写:** `x+ xf = 0.`
- **英文上下文:** A simple example is the equation df (1) The general solution to this ordinary differential equa-
- **转写说明:** clean mathematical typography

### F5. mathematical-expression · PDF p.705 · `high`

$$
-x^{2}/2
$$

- **原始转写:** `-x2/2`
- **英文上下文:** square-integrable function e-x2/2. By contrast, the solu-
- **转写说明:** clean mathematical typography

### F6. equation-or-identity · PDF p.705 · `high`

$$
-ddxf+ xf = 0
$$

- **原始转写:** `-ddxf+ xf = 0`
- **英文上下文:** square-integrable function e-x2/2. By contrast, the solutions of the adjoint equation are multiples of the function e+x2/2, which is not square-integrable. Thus the index of this differential
- **转写说明:** clean mathematical typography

### F7. mathematical-expression · PDF p.705 · `high`

$$
+x^{2}/2
$$

- **原始转写:** `+x2/2`
- **英文上下文:** are multiples of the function e+x2/2, which is not
- **转写说明:** clean mathematical typography

### F8. mathematical-expression · PDF p.705 · `high`

$$
(_{k}\mathbb{C})
$$

- **原始转写:** `k(C)`
- **英文上下文:** to the set GLk(C) of invertible k × k complex matrices.
- **转写说明:** clean mathematical typography

### F9. mathematical-expression · PDF p.705 · `high`

$$
S^{2 n - 1}
$$

- **原始转写:** `S2n-1`
- **英文上下文:** of all maps from the sphere S2n-1into GLk(C).
- **转写说明:** clean mathematical typography

### F10. mathematical-expression · PDF p.705 · `high`

$$
(_{k}\mathbb{C}).
$$

- **原始转写:** `k(C).`
- **英文上下文:** of all maps from the sphere S2n-1into GLk(C).
- **转写说明:** clean mathematical typography

### F11. mathematical-expression · PDF p.706 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
S^{2 n - 1} \to
```

- **原始转写:** `S2n-1→`
- **英文上下文:** S2n-1→GLk(C). Furthermore, Bott’s theorem asserts
- **转写说明:** clean mathematical typography

### F12. equation-or-identity · PDF p.706 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
n = k =
```

- **原始转写:** `n = k =`
- **英文上下文:** n = k = 1, where we are dealing with maps from the
- **转写说明:** expression appears truncated


## 定理、命题与理论陈述

### T1. 定理 · PDF p.705-706 · `high`

**中文导读：** 这是“An Example”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Moreover, every such map comes from an elliptic equation (possibly of a more general type than we have discussed up to now, but an equation to which the basic regularity theorem guaranteeing the existence of the Fredholm index applies).

### T2. 定理 · PDF p.705-706 · `high`

**中文导读：** 这是“An Example”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> A remarkable theorem of Bott provides the answer.

### T3. 定理 · PDF p.705-706 · `high`

**中文导读：** 这是“An Example”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> The Bott periodicity theorem associates an integer, which we shall call the Bott invariant, with each map V.2.

### T4. 定理 · PDF p.705-706 · `high`

**中文导读：** 这是“An Example”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> The Atiyah-Singer Index Theorem S 2 n - 1 → GL k (C).

### T5. 定理 · PDF p.705-706 · `high`

**中文导读：** 这是“An Example”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Furthermore, Bott’s theorem asserts that, provided that k ⩾ n, one such map can be continuously deformed into another if and only if the Bott invariants of the two maps agree.

### T6. 定理 · PDF p.705-706 · `high`

**中文导读：** 这是“An Example”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> The index theorem for equations of the type that we are considering in this section asserts that the Fredholm index of an elliptic equation is equal to the Bott invariant of its symbol.

### T7. 公式性陈述 · PDF p.705-706 · `medium`

**中文导读：** 这是“An Example”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> For instance, in the case of the simple example (1) considered above, the symbol i ξ + x corresponds to the identity map from the unit circle in (x, ξ) -space to the unit circle in C.

### T8. 定理 · PDF p.705-706 · `high`

**中文导读：** 这是“An Example”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> The proof of the index theorem depends strongly on Bott periodicity and proceeds as follows.

### T9. 定理 · PDF p.705-706 · `high`

**中文导读：** 这是“An Example”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Because elliptic equations are classified topologically by the Bott invariant, and because the Bott invariant and the Fredholm index have analogous algebraic properties, one need only verify the theorem in a single example: that corresponding to a symbol with Bott invariant 1.


## 数学概念清单

- **polyno — polyno-** · PDF p.705
- **mial — mial** · PDF p.705
- **either — either** · PDF p.705
- **或 — or** · PDF p.705
- **square-integrable — square-integrable** · PDF p.705
- **Bott periodicity 定理 — Bott periodicity theorem** · PDF p.705
- **Bott invariant — Bott invariant** · PDF p.705
- **analytical — analytical** · PDF p.706
- **winding 数 — winding number** · PDF p.706
- **Bott generator — Bott generator** · PDF p.706

## 展开的原书交叉引用

本条目没有检测到显式方括号交叉引用。

## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
