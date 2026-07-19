---
id: section-field-partial-differential-equations-2-4-the-cauchy-kovalevskaya-theorem-fb803ae
lang: cn
name: 柯西–柯瓦列夫斯卡娅定理
name_other: The Cauchy-Kovalevskaya Theorem
name_cn: 柯西–柯瓦列夫斯卡娅定理
name_en: The Cauchy-Kovalevskaya Theorem
kind: section
kind_label: 原文章节
branch: dynamics-pde
branch_name: 微分方程与动力系统
summary: 本节围绕“柯西–柯瓦列夫斯卡娅定理”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“偏微分方程”以及微分方程与动力系统知识体系中的位置。
summary_cn: 本节围绕“柯西–柯瓦列夫斯卡娅定理”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“偏微分方程”以及微分方程与动力系统知识体系中的位置。
summary_en: Within “Partial Differential Equations,” this section situates a major result or conjecture and its role in the
  surrounding theory for “The Cauchy-Kovalevskaya Theorem.” It is indexed as part of Differential Equations & Dynamics and
  connected to the source hierarchy and every explicit cross-reference detected in the book.
intuition: ''
objects:
- 有限 speed
- propagation
- spacelike hypersurface
- ill-posed
- well-posed
key_ideas: []
questions:
- 解是否存在且唯一？
- 长期行为是否稳定？
- 奇性或混沌何时出现？
section: IV.12 §2.4
book_page: 467
book_page_end: 468
pdf_page: 490
pdf_page_end: 491
author: Sergiu Klainerman
status: null
status_cn: null
status_en: null
level: 4
value: 1.9200000000000002
color: '#fb923c'
keywords:
- 柯西–柯瓦列夫斯卡娅定理
- The Cauchy-Kovalevskaya Theorem
- IV.12 §2.4
- 偏微分方程
- Partial Differential Equations
- 有限 speed
- propagation
- spacelike hypersurface
- ill-posed
- well-posed
source_synopsis_en: ''
outline: []
parent: section-field-partial-differential-equations-2-general-equations-59a8417
parent_article: field-partial-differential-equations
content_status: deep-source-theory-card
translation_quality: curated
source_kind: theorem
source_sha256: 0eb900ec6982642602c1c5efd6d5d694eedb540d31100739d8d1d2dbe2bebbb0
source_character_count: 5056
content_path: cn/dynamics-pde/section-field-partial-differential-equations-2-4-the-cauchy-kovalevskaya-theorem-fb803ae.md
relations:
- target: section-field-partial-differential-equations-2-general-equations-59a8417
  type: belongs_to
  label: 归属
  note: “柯西–柯瓦列夫斯卡娅定理”是“一般方程”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: section-article-i-3-some-fundamental-mathematical-definitions-5-6-holomorphic-functions-bc85223
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“柯西–柯瓦列夫斯卡娅定理”显式引用“Holomorphic Functions（I.3 §5.6）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 491
  count: 1
  evidence_en:
  - unless they are identically zero (see some fundamental mathematical definitions [I.3 §5.6]). Therefore, it is impossible
    to discuss the wave equation properly
math_content_version: 0.5.0
source_catalog_id: section-field-partial-differential-equations-2-4-the-cauchy-kovalevskaya-theorem-fb803ae
definition_count: 4
theory_statement_count: 7
formula_count: 11
concept_marker_count: 5
expanded_reference_count: 1
formula_confidence:
  medium: 1
  high: 9
  low: 1
---

# 柯西–柯瓦列夫斯卡娅定理

> English: **The Cauchy-Kovalevskaya Theorem**

## 概览

本节围绕“柯西–柯瓦列夫斯卡娅定理”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“偏微分方程”以及微分方程与动力系统知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**微分方程与动力系统**
- 原书位置：**IV.12 §2.4**
- 书中页码：**467**
- PDF 页码：**490**
- 作者：**Sergiu Klainerman**
- 所属文章：**偏微分方程** / Partial Differential Equations

## 核心问题

- 解是否存在且唯一？
- 长期行为是否稳定？
- 奇性或混沌何时出现？

## 直接联系

- **归属** → **一般方程**：“柯西–柯瓦列夫斯卡娅定理”是“一般方程”之下的原文章节节点。
- **书内交叉引用** → **全纯函数**：原书在“柯西–柯瓦列夫斯卡娅定理”中显式指向“全纯函数”（聚合 1 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# The Cauchy-Kovalevskaya Theorem：完整数学理论卡

> English: **The Cauchy-Kovalevskaya Theorem**

## 来源与覆盖

- **原书位置:** IV.12 §2.4
- **数学分支:** dynamics-pde
- **定义陈述:** 4
- **理论陈述:** 7
- **公式:** 11
- **概念标记:** 5
- **显式引用:** 1

## 严谨定义与定义性陈述

### D1. 有限 speed

- **英文术语:** finite speed of
- **证据位置:** PDF p.490-491; confidence `medium`

**中文结构化表述：** “有限 speed”的严格含义由下列英文陈述给出。

**原文严谨表述：**

> A fundamental feature of this equation is finite speed of propagation, which means, roughly speaking, that if at some time t a solution u is zero outside some bounded set, then the same must be true at all later times.

### D2. Definition 2

- **英文术语:** Definition 2
- **证据位置:** PDF p.490-491; confidence `medium`

**中文结构化表述：** “”的严格含义由下列英文陈述给出。

**原文严谨表述：**

> This means a hypersurface ψ(t, x) = 0 such that at every point p = (t 0, x 0) that belongs to it the normal vector at p lies inside the light cone (either in the future direction or in the past direction).

### D3. well-posed

- **英文术语:** well-posed
- **证据位置:** PDF p.490-491; confidence `medium`

**中文结构化表述：** 当满足以下条件时，称该对象为“well-posed”： both existence and uniqueness of solutions can be established for arbitrary data that belongs to a specified large space of functions, which includes the class of smooth functions。

**原文严谨表述：**

> A given problem for a PDE is said to be well-posed if both existence and uniqueness of solutions can be established for arbitrary data that belongs to a specified large space of functions, which includes the class of smooth functions.

### D4. ill-posed

- **英文术语:** ill-posed
- **证据位置:** PDF p.490-491; confidence `high`

**中文结构化表述：** 原文将该对象命名为“ill-posed”；严格条件见英文陈述。

**原文严谨表述：**

> A problem that is not well-posed is called ill-posed.


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. equation-or-identity · PDF p.491 · `medium`

$$
\psi (t, x) = 0 \text{such that} at \text{every} point p = (t_{0}, x_{0})
$$

- **原始转写:** `ψ(t, x) = 0 such that at every point p = (t0, x0)`
- **英文上下文:** Branches of Mathematics a spacelike hypersurface. This means a hypersurface belongs to it the normal vector at p lies inside the light cone (either in the future direction or in the past
- **转写说明:** fragment, residual prose, or long multi-line expression

### F2. mathematical-expression · PDF p.491 · `high`

$$
|\partial _{i}\psi (p)|^{2}
$$

- **原始转写:** `|∂iψ(p)|2`
- **英文上下文:** d \sum |∂tψ(p)| >.
- **转写说明:** clean mathematical typography

### F3. inequality · PDF p.491 · `high`

$$
|\partial _{t}\psi (p)| >_{i = 1}
$$

- **原始转写:** `|∂tψ(p)| >i=1`
- **英文上下文:** \sum |∂iψ(p)|2 This condition is clearly satisfied by a hyperplane of the form t = t0, but any other hypersurface close to this
- **转写说明:** clean mathematical typography

### F4. mathematical-expression · PDF p.491 · `high`

$$
C_{\alpha \alpha}(x -x_{0})^{\alpha}
$$

- **原始转写:** `αCα(x -x0)α`
- **英文上下文:** lyticity assumptions, the following straightforward way of finding solutions works: look for a formal expansion of the kind u(x) = constants Cα recursively from simple algebraic formu-
- **转写说明:** clean mathematical typography

### F5. equation-or-identity · PDF p.491 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
u(x) =
```

- **原始转写:** `u(x) =`
- **英文上下文:** of finding solutions works: look for a formal expansion αCα(x -x0)α by determining the constants Cα recursively from simple algebraic formulas arising from the equation and initial conditions on
- **转写说明:** expression appears truncated

### F6. equation-or-identity · PDF p.491 · `high`

$$
t = t_{0}
$$

- **原始转写:** `t = t0`
- **英文上下文:** form t = t0, but any other hypersurface close to this
- **转写说明:** clean mathematical typography

### F7. inequality · PDF p.491 · `high`

$$
|\partial _{t}\psi (p)| <_{i = 1}
$$

- **原始转写:** `|∂tψ(p)| <i=1`
- **英文上下文:** \sum |∂iψ(p)|2 That is, we cannot, for general non-real-analytic initial conditions, find a solution of the IVP. An example of a
- **转写说明:** clean mathematical typography

### F8. mathematical-expression · PDF p.491 · `high`

$$
x_{0} \in H.
$$

- **原始转写:** `x0 ∈H.`
- **英文上下文:** H. More precisely, the theorem ensures that the naive expansion obtained in this way converges in a small It turns out, however, that the analyticity conditions required by the CK theorem are much too restrictive,
- **转写说明:** clean mathematical typography

### F9. equation-or-identity · PDF p.491 · `high`

$$
□u = 0.
$$

- **原始转写:** `□u = 0.`
- **英文上下文:** apparent when we consider the wave equation □u = 0.
- **转写说明:** clean mathematical typography

### F10. equation-or-identity · PDF p.491 · `high`

$$
u|_{H} = u_{0}, n[u]|_{H} = u_{1}
$$

- **原始转写:** `u|H = u0, n[u]|H = u1`
- **英文上下文:** u|H = u0, n[u]|H = u1, for arbitrary smooth initial
- **转写说明:** clean mathematical typography

### F11. mathematical-expression · PDF p.491 · `high`

$$
\mathbb{R}^{d + 1}
$$

- **原始转写:** `Rd+1`
- **英文上下文:** equation □u = 0 in Rd+1has a unique solution for
- **转写说明:** clean mathematical typography


## 定理、命题与理论陈述

### T1. 定理 · PDF p.490-491 · `high`

**中文导读：** 这是“The Cauchy-Kovalevskaya Theorem”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> The answer is yes, provided that we restrict ourselves to the real-analytic situation, which is covered by an appropriate extension of the Cauchy-Kovalevskaya theorem.

### T2. 定理 · PDF p.490-491 · `high`

**中文导读：** 这是“The Cauchy-Kovalevskaya Theorem”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Theorem (Cauchy-Kovalevskaya (CK)).

### T3. 定理 · PDF p.490-491 · `high`

**中文导读：** 这是“The Cauchy-Kovalevskaya Theorem”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> In the special case of linear equations, an important companion theorem, due to Holmgren, asserts that the analytic solution given by the CK theorem is unique in the class of all smooth solutions and smooth noncharacteristic hypersurfaces H.

### T4. 定理 · PDF p.490-491 · `high`

**中文导读：** 这是“The Cauchy-Kovalevskaya Theorem”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> The CK theorem shows that, given the noncharacteristic condition and the analyticity assumptions, the following straightforward way of finding solutions works: look for a formal expansion α C α (x - x 0) α by determining the of the kind u(x) = constants C α recursively from simple algebraic formulas arising from the equation and initial conditions on H.

### T5. 定理 · PDF p.490-491 · `high`

**中文导读：** 这是“The Cauchy-Kovalevskaya Theorem”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> More precisely, the theorem ensures that the naive expansion obtained in this way converges in a small neighborhood of x 0 ∈H.

### T6. 定理 · PDF p.490-491 · `high`

**中文导读：** 这是“The Cauchy-Kovalevskaya Theorem”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> It turns out, however, that the analyticity conditions required by the CK theorem are much too restrictive, and therefore the apparent generality of the result is misleading.

### T7. 理论陈述 · PDF p.490-491 · `medium`

**中文导读：** 这是“The Cauchy-Kovalevskaya Theorem”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> But this, according to our heuristic principle (which can easily be made rigorous in this case), must be real analytic everywhere in the interior of B, contradicting our assumptions about the initial data.


## 数学概念清单

- **有限 speed — finite speed of** · PDF p.491
- **propagation — propagation** · PDF p.491
- **spacelike hypersurface — spacelike hypersurface** · PDF p.491
- **ill-posed — ill-posed** · PDF p.491
- **well-posed — well-posed** · PDF p.490

## 展开的原书交叉引用

### R1. Holomorphic Functions (I.3 §5.6)

- **对应英文:** Holomorphic Functions
- **图谱节点:** `section-article-i-3-some-fundamental-mathematical-definitions-5-6-holomorphic-functions-bc85223`
- **出现次数:** 1
- **证据 PDF 页:** 491
> 原文在 PDF 第 491 页显式引用“Holomorphic Functions（I.3 §5.6）”。


## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
