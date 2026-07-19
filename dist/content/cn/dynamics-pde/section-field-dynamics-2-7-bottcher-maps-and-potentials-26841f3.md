---
id: section-field-dynamics-2-7-bottcher-maps-and-potentials-26841f3
lang: cn
name: Böttcher 映射与势
name_other: Böttcher Maps and Potentials
name_cn: Böttcher 映射与势
name_en: Böttcher Maps and Potentials
kind: section
kind_label: 原文章节
branch: dynamics-pde
branch_name: 微分方程与动力系统
summary: 本节围绕“Böttcher 映射与势”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“动力系统”以及微分方程与动力系统知识体系中的位置。
summary_cn: 本节围绕“Böttcher 映射与势”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“动力系统”以及微分方程与动力系统知识体系中的位置。
summary_en: Within “Dynamics,” this section develops the topic's definitions, questions, examples, and conceptual relationships
  for “Böttcher Maps and Potentials.” It is indexed as part of Differential Equations & Dynamics and connected to the source
  hierarchy and every explicit cross-reference detected in the book.
intuition: ''
objects:
- Böttcher 映射
- potential
- Green’s func
- tion
- equipotentials
- Böttcher 映射
- inverse
- Böttcher coordinates
- Potentials
- totally disconnected
- 多项式 Connected的External Rays
- Julia 集合
- radial 直线
- external
- argument的ray
- lands
- landing 点
- nonlanding
- parameter plane
- plane
- bifurcation 集合
- 局部连通性
- 曼德博集合
- locally
- connected
key_ideas: []
questions:
- 解是否存在且唯一？
- 长期行为是否稳定？
- 奇性或混沌何时出现？
section: IV.14 §2.7
book_page: 502
book_page_end: 505
pdf_page: 525
pdf_page_end: 528
author: Bodil Branner
status: null
status_cn: null
status_en: null
level: 4
value: 1.9200000000000002
color: '#fb923c'
keywords:
- Böttcher 映射与势
- Böttcher Maps and Potentials
- IV.14 §2.7
- 动力系统
- Dynamics
- Böttcher 映射
- potential
- Green’s func
- tion
- equipotentials
- inverse
- Böttcher coordinates
- Potentials
- totally disconnected
- 多项式 Connected的External Rays
- Julia 集合
- radial 直线
- external
- argument的ray
- lands
- landing 点
- nonlanding
- parameter plane
- plane
- bifurcation 集合
- 局部连通性
- 曼德博集合
- locally
- connected
source_synopsis_en: ''
outline: []
parent: section-field-dynamics-2-holomorphic-dynamics-0289c56
parent_article: field-dynamics
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: 1557f0955341fda3a6baad9cd1ae725f4f22889c43bfcbc6835961b97eee1ffb
source_character_count: 13246
content_path: cn/dynamics-pde/section-field-dynamics-2-7-bottcher-maps-and-potentials-26841f3.md
relations:
- target: section-field-dynamics-2-holomorphic-dynamics-0289c56
  type: belongs_to
  label: 归属
  note: “Böttcher 映射与势”是“全纯动力系统”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: concept-dimension
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“Böttcher 映射与势”显式引用“维数（III.17）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 527
  count: 1
  evidence_en:
  - totally disconnected, and with no isolated points is called a cantor set [III.17], since such a set is homeomorphic to
    Cantor’s middle-thirds set. Note that in this
- target: section-field-stochastic-processes-5-1-harmonic-functions-c02ddc1
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“Böttcher 映射与势”显式引用“Harmonic Functions（IV.24 §5.1）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 526
  count: 1
  evidence_en:
  - tion . It has the same level sets as | ϕ P (z) | , but has the advantage that it is a harmonic function [IV.24 §5.1].
    Clearly, g P is defined whenever ϕ P is defined. But
math_content_version: 0.5.0
source_catalog_id: section-field-dynamics-2-7-bottcher-maps-and-potentials-26841f3
definition_count: 13
theory_statement_count: 4
formula_count: 62
concept_marker_count: 25
expanded_reference_count: 2
formula_confidence:
  medium: 6
  high: 45
  low: 11
---

# Böttcher 映射与势

> English: **Böttcher Maps and Potentials**

## 概览

本节围绕“Böttcher 映射与势”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“动力系统”以及微分方程与动力系统知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**微分方程与动力系统**
- 原书位置：**IV.14 §2.7**
- 书中页码：**502**
- PDF 页码：**525**
- 作者：**Bodil Branner**
- 所属文章：**动力系统** / Dynamics

## 核心问题

- 解是否存在且唯一？
- 长期行为是否稳定？
- 奇性或混沌何时出现？

## 直接联系

- **归属** → **全纯动力系统**：“Böttcher 映射与势”是“全纯动力系统”之下的原文章节节点。
- **书内交叉引用** → **维数**：原书在“Böttcher 映射与势”中显式指向“维数”（聚合 1 次）。
- **书内交叉引用** → **调和函数**：原书在“Böttcher 映射与势”中显式指向“调和函数”（聚合 1 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# Böttcher Maps and Potentials：完整数学理论卡

> English: **Böttcher Maps and Potentials**

## 来源与覆盖

- **原书位置:** IV.14 §2.7
- **数学分支:** dynamics-pde
- **定义陈述:** 13
- **理论陈述:** 4
- **公式:** 62
- **概念标记:** 25
- **显式引用:** 2

## 严谨定义与定义性陈述

### D1. radial 直线

- **英文术语:** radial lines
- **证据位置:** PDF p.525-528; confidence `medium`

**中文结构化表述：** “radial 直线”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> The function ψ - 2, which we used to change variables, maps circles of radius greater than 1 onto ellipses, and takes radial lines R 0 (θ) that consists of all complex numbers of some given argument θ and modulus greater than 1 to half-branches of hyperbolas.

### D2. Böttcher coordinates

- **英文术语:** Böttcher coordinates
- **证据位置:** PDF p.525-528; confidence `medium`

**中文结构化表述：** “Böttcher coordinates”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> (The map ψ - 2 described above is the inverse of the Böttcher map in the case c = - 2, rather than the map itself.) After the change of variables, the new coordinates are called Böttcher coordinates.

### D3. potential

- **英文术语:** potential
- **证据位置:** PDF p.525-528; confidence `high`

**中文结构化表述：** 原文将该对象命名为“potential”；严格条件见英文陈述。

**原文严谨表述：**

> This function is called the potential, or Green’s function.

### D4. equipotentials

- **英文术语:** equipotentials
- **证据位置:** PDF p.525-528; confidence `medium`

**中文结构化表述：** “equipotentials”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> The level sets of g P are called equipotentials.

### D5. totally disconnected

- **英文术语:** totally disconnected
- **证据位置:** PDF p.525-528; confidence `medium`

**中文结构化表述：** “totally disconnected”的严格含义由下列英文陈述给出。

**原文严谨表述：**

> Branches of Mathematics out to be totally disconnected, which means that the connected components of K c are points.

### D6. totally disconnected

- **英文术语:** totally disconnected
- **证据位置:** PDF p.525-528; confidence `high`

**中文结构化表述：** 原文将该对象命名为“totally disconnected”；严格条件见英文陈述。

**原文严谨表述：**

> A set which is compact, totally disconnected, and with no isolated points is called a cantor set [III.17], since such a set is homeomorphic to Cantor’s middle-thirds set.

### D7. Definition 7

- **英文术语:** Definition 7
- **证据位置:** PDF p.525-528; confidence `medium`

**中文结构化表述：** “”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> As before, let R 0 (θ) denote the half-line that consists of all complex numbers of argument θ and modulus greater than 1.

### D8. argument的ray

- **英文术语:** ray of argument
- **证据位置:** PDF p.525-528; confidence `high`

**中文结构化表述：** “argument的ray”采用英文陈述中给出的记号。

**原文严谨表述：**

> This curve is denoted by R P (θ), and is known as the external ray of argument θ of P.

### D9. external

- **英文术语:** external
- **证据位置:** PDF p.525-528; confidence `medium`

**中文结构化表述：** “external”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> We say that an external ray lands if ψ P (r e 2 π i θ) converges to a limit as r ↘ 1.

### D10. landing 点

- **英文术语:** landing point
- **证据位置:** PDF p.525-528; confidence `high`

**中文结构化表述：** 当满足以下条件时，称该对象为“landing 点”： this happens, then the limit is called the landing point 。

**原文严谨表述：**

> If this happens, then the limit is called the landing point.

### D11. Böttcher 映射

- **英文术语:** Böttcher map
- **证据位置:** PDF p.525-528; confidence `medium`

**中文结构化表述：** Böttcher 映射 的充要条件为：K P is locally connected 。

**原文严谨表述：**

> For an arbitrary connected filled Julia set K P, we have the following result of Carathéodory: the inverse ψ P of the Böttcher map has a continuous extension from {w : | w | > 1} to {w : | w | ⩾ 1} if and only if K P is locally connected.

### D12. Definition 12

- **英文术语:** Definition 12
- **证据位置:** PDF p.525-528; confidence `medium`

**中文结构化表述：** “”的严格含义由下列英文陈述给出。

**原文严谨表述：**

> To understand what this means, imagine a set that is shaped like a comb.

### D13. connected

- **英文术语:** connected
- **证据位置:** PDF p.525-528; confidence `high`

**中文结构化表述：** 当满足以下条件时，称该对象为“connected”： every point has arbitrarily small connected neighborhoods。

**原文严谨表述：**

> A connected set X is called locally connected if every point has arbitrarily small connected neighborhoods.


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. mathematical-expression · PDF p.525 · `medium`

$$
\varphi -2 \psi -2
$$

- **原始转写:** `ϕ -2ψ-2`
- **英文上下文:** Branches of Mathematics (a) (b) Figure 5 (a) Some equipotentials and external rays R0(θ)
- **转写说明:** fragment, residual prose, or long multi-line expression

### F2. mathematical-expression · PDF p.525 · `high`

$$
R_{0}(\theta )
$$

- **原始转写:** `R0(θ)`
- **英文上下文:** Figure 5 (a) Some equipotentials and external rays R0(θ)
- **转写说明:** clean mathematical typography

### F3. mathematical-expression · PDF p.525 · `high`

$$
A_{0}(\infty )
$$

- **原始转写:** `A0(∞)`
- **英文上下文:** of Q0 in A0(∞), the set of complex numbers of modulus
- **转写说明:** clean mathematical typography

### F4. mathematical-expression · PDF p.525 · `high`

$$
R_{- 2} (\theta )
$$

- **原始转写:** `R-2(θ)`
- **英文上下文:** external rays R-2(θ) of Q-2 in A-2(∞), the set of complex
- **转写说明:** clean mathematical typography

### F5. mathematical-expression · PDF p.525 · `high`

$$
A_{- 2} (\infty )
$$

- **原始转写:** `A-2(∞)`
- **英文上下文:** external rays R-2(θ) of Q-2 in A-2(∞), the set of complex
- **转写说明:** clean mathematical typography

### F6. equation-or-identity · PDF p.525 · `high`

$$
K_{- 2} = J_{- 2} = [-2, 2]
$$

- **原始转写:** `K-2 = J-2 = [-2, 2]`
- **英文上下文:** numbers not in K-2 = J-2 = [-2, 2]. The external rays that
- **转写说明:** clean mathematical typography

### F7. equation-or-identity · PDF p.525 · `high`

$$
p_{12}, \text{where} p = 0, 1,..., 11.
$$

- **原始转写:** `12p, where p = 0, 1,..., 11.`
- **英文上下文:** numbers not in K-2 = J-2 = [-2, 2]. The external rays that are drawn have arguments θ = The polynomial Q-2(z) is not topologically equivalent to Q0(w) = w2, but when z is big enough, it
- **转写说明:** clean mathematical typography

### F8. mathematical-expression · PDF p.525 · `high`

$$
Q_{- 2} (z)
$$

- **原始转写:** `Q-2(z)`
- **英文上下文:** The polynomial Q-2(z) is not topologically equiv-
- **转写说明:** clean mathematical typography

### F9. equation-or-identity · PDF p.525 · `high`

$$
Q_{0}(w) = w^{2}
$$

- **原始转写:** `Q0(w) = w2`
- **英文上下文:** alent to Q0(w) = w2, but when z is big enough, it
- **转写说明:** clean mathematical typography

### F10. equation-or-identity · PDF p.525 · `high`

$$
Q_{- 2} (z) = z^{2} -2.
$$

- **原始转写:** `Q-2(z) = z2-2.`
- **英文上下文:** Consider the quadratic polynomial Q-2(z) = z2-2.
- **转写说明:** clean mathematical typography

### F11. mathematical-expression · PDF p.525 · `medium`

$$
[-2, 2]
$$

- **原始转写:** `[-2, 2]`
- **英文上下文:** If z belongs to the interval [-2, 2], then z2belongs to
- **转写说明:** fragment, residual prose, or long multi-line expression

### F12. mathematical-expression · PDF p.525 · `medium`

$$
[0, 4]
$$

- **原始转写:** `[0, 4]`
- **英文上下文:** the interval [0, 4], so Q-2(z) also belongs to the inter-
- **转写说明:** fragment, residual prose, or long multi-line expression

### F13. mathematical-expression · PDF p.525 · `high`

$$
K_{- 2}.
$$

- **原始转写:** `K-2.`
- **英文上下文:** the filled Julia set K-2.
- **转写说明:** clean mathematical typography

### F14. equation-or-identity · PDF p.525 · `high`

$$
z = w + 1/w
$$

- **原始转写:** `z = w + 1/w`
- **英文上下文:** pose that z = w + 1/w. Then when w changes to w2,
- **转写说明:** clean mathematical typography

### F15. mathematical-expression · PDF p.526 · `high`

$$
w^{2} + 1/w^{2}
$$

- **原始转写:** `w2+ 1/w2`
- **英文上下文:** z changes to w2+ 1/w2. But this equals
- **转写说明:** clean mathematical typography

### F16. mathematical-expression · PDF p.526 · `high`

$$
(\varphi _{P}(z)/z) \to 1 as z \to \infty
$$

- **原始转写:** `(ϕP(z)/z) →1 as z →∞`
- **英文上下文:** Dynamics z changes to w2+ 1/w2. But this equals written ψP. (w + 1/w)2-2 = z2-2 = Q-2(z).
- **转写说明:** clean mathematical typography

### F17. equation-or-identity · PDF p.526 · `high`

$$
(w + 1/w)^{2} -2 = z^{2} -2 = Q_{- 2} (z).
$$

- **原始转写:** `(w + 1/w)2-2 = z2-2 = Q-2(z).`
- **英文上下文:** that (ϕP(z)/z) →1 as z →∞. The inverse of ϕP is written ψP. The reason this does not show that Q0 and Q-2 are 2.7.2
- **转写说明:** clean mathematical typography

### F18. equation-or-identity · PDF p.526 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
w^{2} -wz + 1 =
```

- **原始转写:** `w2-wz + 1 =`
- **英文上下文:** w + 1/w, then w2-wz + 1 = 0. Solving this quad-
- **转写说明:** expression appears truncated

### F19. mathematical-expression · PDF p.526 · `high`

$$
w + 1/w
$$

- **原始转写:** `w + 1/w`
- **英文上下文:** w + 1/w, then w2-wz + 1 = 0. Solving this quad-
- **转写说明:** clean mathematical typography

### F20. mathematical-expression · PDF p.526 · `high`

$$
(z_{2} \pm z^{2} -4), which
$$

- **原始转写:** `2(z ±z2-4), which`
- **英文上下文:** it will escape to infinity. The larger the modulus of z, ratic equation we find that w =1 the faster the iterates will tend to infinity. If instead leaves us with the problem of which square root to take.
- **转写说明:** clean mathematical typography

### F21. inequality · PDF p.526 · `high`

$$
|w| <
$$

- **原始转写:** `|w| <`
- **英文上下文:** It can be shown that for one choice |w| < 1 and for the
- **转写说明:** clean mathematical typography

### F22. inequality · PDF p.526 · `high`

$$
|w| >
$$

- **原始转写:** `|w| >`
- **英文上下文:** other choice |w| > 1, as long as z does not lie in the
- **转写说明:** clean mathematical typography

### F23. mathematical-expression · PDF p.526 · `high`

$$
z, P(z), P^{2}(z),...
$$

- **原始转写:** `z, P(z), P2(z),...`
- **英文上下文:** that the iterates z, P(z), P2(z),... tend to infinity. It
- **转写说明:** clean mathematical typography

### F24. equation-or-identity · PDF p.526 · `high`

$$
\varphi _{P}(P_{k}(z)) = \varphi _{P}(z)_{d k} \varphi ^{P}(P(z)) = \varphi ^{P}(z)^{d} that
$$

- **原始转写:** `ϕP(Pk(z)) = ϕP(z)dk ϕP(P(z)) = ϕP(z)dthat`
- **英文上下文:** that the iterates z, P(z), P2(z),... tend to infinity. It interval [-2, 2]. If we always choose the square root function of z is a continuous function (in fact, holomorthe iterates tend to infinity depends not on |z| but
- **转写说明:** clean mathematical typography

### F25. mathematical-expression · PDF p.526 · `medium`

$$
\mathbb{C} \ [-2, 2]
$$

- **原始转写:** `C \ [-2, 2]`
- **英文上下文:** phic) from the set C \ [-2, 2] of complex numbers not
- **转写说明:** fragment, residual prose, or long multi-line expression

### F26. mathematical-expression · PDF p.526 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
|\varphi _{P}(z)|
```

- **原始转写:** `|ϕP(z)|`
- **英文上下文:** on |ϕP(z)|: the larger the value of |ϕP(z)|, the faster
- **转写说明:** clean mathematical typography

### F27. inequality · PDF p.526 · `high`

$$
{w : |w| > 1}
$$

- **原始转写:** `{w : |w| > 1}`
- **英文上下文:** in [-2, 2] to the set {w : |w| > 1} of complex numbers
- **转写说明:** clean mathematical typography

### F28. mathematical-expression · PDF p.526 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
|\varphi _{P}|,
```

- **原始转写:** `|ϕP|,`
- **英文上下文:** the convergence. For this reason, the level sets of |ϕP|,
- **转写说明:** clean mathematical typography

### F29. equation-or-identity · PDF p.526 · `high`

$$
{z \in \mathbb{C} : |\varphi _{P}(z)| = r}
$$

- **原始转写:** `{z ∈C : |ϕP(z)| = r}`
- **英文上下文:** the convergence. For this reason, the level sets of |ϕP|, of modulus greater than 1. Once this is established, it follows that the behavior important.
- **转写说明:** clean mathematical typography

### F30. equation-or-identity · PDF p.526 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
g_{P}(z) =
```

- **原始转写:** `gP(z) =`
- **英文上下文:** tion ϕP itself but at the function gP(z) = log |ϕP(z)|.
- **转写说明:** expression appears truncated

### F31. mathematical-expression · PDF p.526 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
|\varphi _{P}(z)|.
```

- **原始转写:** `|ϕP(z)|.`
- **英文上下文:** tion ϕP itself but at the function gP(z) = log |ϕP(z)|.
- **转写说明:** clean mathematical typography

### F32. definition · PDF p.526 · `medium`

$$
[-2, 2].
$$

- **原始转写:** `[-2, 2].`
- **英文上下文:** filled Julia set K-2 and the Julia set J-2 are both equal Clearly, gP is defined whenever ϕP is defined. But we can in fact extend the definition of gP to the whole Let us write ψ-2(w) for w + 1/w. The function ψ-2,
- **转写说明:** fragment, residual prose, or long multi-line expression

### F33. mathematical-expression · PDF p.526 · `high`

$$
\psi _{- 2},
$$

- **原始转写:** `ψ-2,`
- **英文上下文:** Let us write ψ-2(w) for w + 1/w. The function ψ-2,
- **转写说明:** clean mathematical typography

### F34. mathematical-expression · PDF p.526 · `high`

$$
\psi _{- 2} (w)
$$

- **原始转写:** `ψ-2(w)`
- **英文上下文:** Let us write ψ-2(w) for w + 1/w. The function ψ-2,
- **转写说明:** clean mathematical typography

### F35. mathematical-expression · PDF p.526 · `high`

$$
A_{P}(\infty )
$$

- **原始转写:** `AP(∞)`
- **英文上下文:** of the attracting basin AP(∞). Given any z for which
- **转写说明:** clean mathematical typography

### F36. mathematical-expression · PDF p.526 · `high`

$$
P^{k}(z)
$$

- **原始转写:** `Pk(z)`
- **英文上下文:** the iterates Pk(z) tend to infinity, one chooses some
- **转写说明:** clean mathematical typography

### F37. mathematical-expression · PDF p.526 · `high`

$$
\varphi _{P}(P^{k}(z))
$$

- **原始转写:** `ϕP(Pk(z))`
- **英文上下文:** the iterates Pk(z) tend to infinity, one chooses some radius greater than 1 onto ellipses, and takes radial half-branches of hyperbolas. Since the ratio of ψ-2(w) from which it is easy to deduce that the value of
- **转写说明:** clean mathematical typography

### F38. mathematical-expression · PDF p.526 · `high`

$$
g_{P}(z)
$$

- **原始转写:** `gP(z)`
- **英文上下文:** the iterates Pk(z) tend to infinity, one chooses some radius greater than 1 onto ellipses, and takes radial half-branches of hyperbolas. Since the ratio of ψ-2(w) from which it is easy to deduce that the value of
- **转写说明:** clean mathematical typography

### F39. mathematical-expression · PDF p.526 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
d^{- k} \log |\varphi _{P}(P^{k}(z))|
```

- **原始转写:** `d-klog |ϕP(Pk(z))|`
- **英文上下文:** the iterates Pk(z) tend to infinity, one chooses some radius greater than 1 onto ellipses, and takes radial half-branches of hyperbolas. Since the ratio of ψ-2(w) from which it is easy to deduce that the value of
- **转写说明:** clean mathematical typography

### F40. equation-or-identity · PDF p.526 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
\varphi _{P}(P_{k}(z))_{d} \varphi _{P}(P^{k + 1} (z)) =
```

- **原始转写:** `ϕP(Pk(z))d ϕP(Pk+1(z)) =`
- **英文上下文:** the iterates Pk(z) tend to infinity, one chooses some radius greater than 1 onto ellipses, and takes radial half-branches of hyperbolas. Since the ratio of ψ-2(w) from which it is easy to deduce that the value of
- **转写说明:** expression appears truncated

### F41. equation-or-identity · PDF p.526 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
|\varphi _{P}(P^{k + 1} (z))| = d \log |\varphi _{P}(P^{k}(z))|,
```

- **原始转写:** `|ϕP(Pk+1(z))| = d log |ϕP(Pk(z))|,`
- **英文上下文:** the iterates Pk(z) tend to infinity, one chooses some radius greater than 1 onto ellipses, and takes radial half-branches of hyperbolas. Since the ratio of ψ-2(w) from which it is easy to deduce that the value of
- **转写说明:** clean mathematical typography

### F42. equation-or-identity · PDF p.526 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
g_{P}(P(z)) =
```

- **原始转写:** `gP(P(z)) =`
- **英文上下文:** by P onto the equipotential of potential gP(P(z)) =
- **转写说明:** expression appears truncated

### F43. mathematical-expression · PDF p.526 · `high`

$$
dg_{P}(z)
$$

- **原始转写:** `dgP(z)`
- **英文上下文:** dgP(z). As we shall see, useful information about the
- **转写说明:** clean mathematical typography

### F44. equation-or-identity · PDF p.526 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
\varphi _{c}(Q_{c}(z)) =
```

- **原始转写:** `ϕc(Qc(z)) =`
- **英文上下文:** that Qc turns into Q0, in the sense that ϕc(Qc(z)) =
- **转写说明:** expression appears truncated

### F45. mathematical-expression · PDF p.526 · `high`

$$
\varphi _{c}(z)^{2}
$$

- **原始转写:** `ϕc(z)2`
- **英文上下文:** ϕc(z)2. (The map ψ-2 described above is the inverse
- **转写说明:** clean mathematical typography

### F46. inequality · PDF p.526 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
> 1, then it maps it to {z :
```

- **原始转写:** `> 1, then it maps it to {z :`
- **英文上下文:** of P. Therefore, if all the critical points of P belong to Potentials
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F47. equation-or-identity · PDF p.526 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
|\varphi _{P}(z)| = r}
```

- **原始转写:** `|ϕP(z)| = r}`
- **英文上下文:** |ϕP(z)| = r}, which is the equipotential of poten-
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F48. mathematical-expression · PDF p.526 · `high`

$$
z \mapsto z^{d}
$$

- **原始转写:** `z ↦zd`
- **英文上下文:** into the function z ↦zdfor large enough z, in the
- **转写说明:** clean mathematical typography

### F49. equation-or-identity · PDF p.526 · `high`

$$
\varphi _{P}(P(z)) = \varphi _{P}(z)^{d}
$$

- **原始转写:** `ϕP(P(z)) = ϕP(z)d`
- **英文上下文:** into the function z ↦zdfor large enough z, in the this can happen only if the curve crosses a critical point of P. Therefore, if all the critical points of P belong to Potentials
- **转写说明:** clean mathematical typography

### F50. equation-or-identity · PDF p.527 · `high`

$$
K_{c} = J_{c}
$$

- **原始转写:** `Kc = Jc`
- **英文上下文:** case Kc = Jc. For Qc we have the following dichotomy:
- **转写说明:** clean mathematical typography

### F51. equation-or-identity · PDF p.527 · `high`

$$
0 \in K_{- 2} = [-2, 2]
$$

- **原始转写:** `0 ∈K-2 = [-2, 2]`
- **英文上下文:** 0 ∈K-2 = [-2, 2]), then it cannot happen. In this case,
- **转写说明:** clean mathematical typography

### F52. definition · PDF p.527 · `high`

$$
A_{0}(\infty ) = {w \in \mathbb{C} : |w| > 1}
$$

- **原始转写:** `A0(∞) = {w ∈C : |w| > 1}`
- **英文上下文:** the Böttcher map ϕP can be defined on the whole of the attracting basin AP(∞), and it is a bijection from AP(∞) the polynomial zd. There are equipotentials of potential t for every t > 0 and they are all simple closed
- **转写说明:** clean mathematical typography

### F53. mathematical-expression · PDF p.527 · `high`

$$
R_{P}(\theta )
$$

- **原始转写:** `RP(θ)`
- **英文上下文:** curve is denoted by RP(θ), and is known as the external
- **转写说明:** clean mathematical typography

### F54. inequality · PDF p.527 · `high`

$$
{z : |z| > 1}
$$

- **原始转写:** `{z : |z| > 1}`
- **英文上下文:** {z : |z| > 1}: if you know the potential at a certain
- **转写说明:** clean mathematical typography

### F55. mathematical-expression · PDF p.527 · `high`

$$
R_{0}(d\theta ).
$$

- **原始转写:** `R0(dθ).`
- **英文上下文:** R0(θ), then zdlies on the half-line R0(dθ).
- **转写说明:** clean mathematical typography

### F56. mathematical-expression · PDF p.527 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
\psi _{P}(r
```

- **原始转写:** `ψP(r`
- **英文上下文:** We say that an external ray lands if ψP(re2πiθ) con-
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F57. mathematical-expression · PDF p.528 · `high`

$$
A_{c}(\infty )
$$

- **原始转写:** `Ac(∞)`
- **英文上下文:** belongs to the attracting basin Ac(∞). This dichotomy
- **转写说明:** clean mathematical typography

### F58. definition · PDF p.528 · `high`

$$
\psi _{- 2} (w) = w + 1/w,
$$

- **原始转写:** `ψ-2(w) = w + 1/w,`
- **英文上下文:** extended to a function defined on the larger set {w : M consists of the c-values for which Jc is connected. That is, then we have ψ-2(e2πiθ) = 2 cos(2πθ), which is the
- **转写说明:** clean mathematical typography

### F59. definition · PDF p.528 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
|w| \ge 1}
```

- **原始转写:** `|w| ⩾1}`
- **英文上下文:** extended to a function defined on the larger set {w : M consists of the c-values for which Jc is connected. That is, then we have ψ-2(e2πiθ) = 2 cos(2πθ), which is the
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F60. mathematical-expression · PDF p.528 · `medium`

$$
(2\pi \theta )
$$

- **原始转写:** `(2πθ)`
- **英文上下文:** then we have ψ-2(e2πiθ) = 2 cos(2πθ), which is the
- **转写说明:** fragment, residual prose, or long multi-line expression

### F61. mathematical-expression · PDF p.528 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
\psi _{- 2} (
```

- **原始转写:** `ψ-2(`
- **英文上下文:** then we have ψ-2(e2πiθ) = 2 cos(2πθ), which is the
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F62. inequality · PDF p.528 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
|w| > 1} to {w : |w| \ge 1}
```

- **原始转写:** `|w| > 1} to {w : |w| ⩾1}`
- **英文上下文:** Böttcher map has a continuous extension from {w : to M or not. We have therefore made a start toward our goal, but the division of the plane into M and C \ M connected. To understand what this means, imagine a
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters


## 定理、命题与理论陈述

### T1. 理论陈述 · PDF p.525-528 · `medium`

**中文导读：** 这是“Böttcher Maps and Potentials”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> It can be shown that for one choice | w | < 1 and for the other choice | w | > 1, as long as z does not lie in the interval [- 2, 2].

### T2. 公式性陈述 · PDF p.525-528 · `medium`

**中文导读：** 这是“Böttcher Maps and Potentials”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> It follows from the formula ϕ P (P(z)) = ϕ P (z) d that ϕ P (P k (z)) = ϕ P (z) d k.

### T3. 理论陈述 · PDF p.525-528 · `medium`

**中文导读：** 这是“Böttcher Maps and Potentials”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> It can be shown that all rational rays land.

### T4. 公式性陈述 · PDF p.525-528 · `medium`

**中文导读：** 这是“Böttcher Maps and Potentials”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> If we use the formula ψ - 2 (w) = w + 1 /w, then we have ψ - 2 (e 2 π i θ) = 2 cos (2 πθ), which is the landing point of the external ray R - 2 (θ).


## 数学概念清单

- **Böttcher 映射 — Böttcher Maps** · PDF p.525
- **potential — potential** · PDF p.526
- **Green’s func — Green’s func-** · PDF p.526
- **tion — tion** · PDF p.526
- **equipotentials — equipotentials** · PDF p.526
- **Böttcher 映射 — Böttcher map** · PDF p.526
- **inverse — inverse** · PDF p.526
- **Böttcher coordinates — Böttcher coordinates** · PDF p.526
- **Potentials — Potentials** · PDF p.526
- **totally disconnected — totally disconnected** · PDF p.527
- **多项式 Connected的External Rays — External Rays of Polynomials with Connected** · PDF p.527
- **Julia 集合 — Julia Set** · PDF p.527
- **radial 直线 — radial lines** · PDF p.527
- **external — external** · PDF p.527
- **argument的ray — ray of argument** · PDF p.527
- **lands — lands** · PDF p.527
- **landing 点 — landing point** · PDF p.527
- **nonlanding — nonlanding** · PDF p.528
- **parameter plane — parameter plane** · PDF p.528
- **plane — plane** · PDF p.528
- **bifurcation 集合 — bifurcation set** · PDF p.528
- **局部连通性 — Local Connectedness** · PDF p.528
- **曼德博集合 — Mandelbrot set** · PDF p.528
- **locally — locally** · PDF p.528
- **connected — connected** · PDF p.528

## 展开的原书交叉引用

### R1. 维数 (III.17)

- **对应英文:** Dimension
- **图谱节点:** `concept-dimension`
- **出现次数:** 1
- **证据 PDF 页:** 527
> 原文在 PDF 第 527 页显式引用“维数（III.17）”。

### R2. Harmonic Functions (IV.24 §5.1)

- **对应英文:** Harmonic Functions
- **图谱节点:** `section-field-stochastic-processes-5-1-harmonic-functions-c02ddc1`
- **出现次数:** 1
- **证据 PDF 页:** 526
> 原文在 PDF 第 526 页显式引用“Harmonic Functions（IV.24 §5.1）”。


## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
