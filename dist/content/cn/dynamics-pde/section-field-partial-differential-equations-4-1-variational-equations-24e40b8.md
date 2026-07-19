---
id: section-field-partial-differential-equations-4-1-variational-equations-24e40b8
lang: cn
name: 变分方程
name_other: Variational Equations
name_cn: 变分方程
name_en: Variational Equations
kind: section
kind_label: 原文章节
branch: dynamics-pde
branch_name: 微分方程与动力系统
summary: 本节围绕“变分方程”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“偏微分方程”以及微分方程与动力系统知识体系中的位置。
summary_cn: 本节围绕“变分方程”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“偏微分方程”以及微分方程与动力系统知识体系中的位置。
summary_en: Within “Partial Differential Equations,” this section develops the topic's definitions, questions, examples, and
  conceptual relationships for “Variational Equations.” It is indexed as part of Differential Equations & Dynamics and connected
  to the source hierarchy and every explicit cross-reference detected in the book.
intuition: ''
objects:
- Lagrangian
- action
- 积分
- compact variation
- stationary
- any
- Euler-Lagrange
- 方程
- total 能量
- 做
- length functional
- coercive
- variations的calculus
- subcritical
- 临界
- supercritical
- conservation law
key_ideas: []
questions:
- 解是否存在且唯一？
- 长期行为是否稳定？
- 奇性或混沌何时出现？
section: IV.12 §4.1
book_page: 478
book_page_end: 479
pdf_page: 501
pdf_page_end: 502
author: Sergiu Klainerman
status: null
status_cn: null
status_en: null
level: 4
value: 1.9200000000000002
color: '#fb923c'
keywords:
- 变分方程
- Variational Equations
- IV.12 §4.1
- 偏微分方程
- Partial Differential Equations
- Lagrangian
- action
- 积分
- compact variation
- stationary
- any
- Euler-Lagrange
- 方程
- total 能量
- 做
- length functional
- coercive
- variations的calculus
- subcritical
- 临界
- supercritical
- conservation law
source_synopsis_en: ''
outline: []
parent: section-field-partial-differential-equations-4-the-main-equations-225f65b
parent_article: field-partial-differential-equations
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: b470bcc314424de31f9ab6a3bb238f512086fe4eea3c2ecb39ceb8d835ee4c64
source_character_count: 6468
content_path: cn/dynamics-pde/section-field-partial-differential-equations-4-1-variational-equations-24e40b8.md
relations:
- target: section-field-partial-differential-equations-4-the-main-equations-225f65b
  type: belongs_to
  label: 归属
  note: “变分方程”是“主要方程”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: concept-variational-methods
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“变分方程”显式引用“变分方法（III.94）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 502
  count: 1
  evidence_en:
  - that goes under the name of calculus of variations (see variational methods [III.94] for further discussion). Associated
    with the variational principle is another
math_content_version: 0.5.0
source_catalog_id: section-field-partial-differential-equations-4-1-variational-equations-24e40b8
definition_count: 5
theory_statement_count: 11
formula_count: 36
concept_marker_count: 17
expanded_reference_count: 1
formula_confidence:
  high: 26
  low: 5
  medium: 5
---

# 变分方程

> English: **Variational Equations**

## 概览

本节围绕“变分方程”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“偏微分方程”以及微分方程与动力系统知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**微分方程与动力系统**
- 原书位置：**IV.12 §4.1**
- 书中页码：**478**
- PDF 页码：**501**
- 作者：**Sergiu Klainerman**
- 所属文章：**偏微分方程** / Partial Differential Equations

## 核心问题

- 解是否存在且唯一？
- 长期行为是否稳定？
- 奇性或混沌何时出现？

## 直接联系

- **归属** → **主要方程**：“变分方程”是“主要方程”之下的原文章节节点。
- **书内交叉引用** → **变分方法**：原书在“变分方程”中显式指向“变分方法”（聚合 1 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# Variational Equations：完整数学理论卡

> English: **Variational Equations**

## 来源与覆盖

- **原书位置:** IV.12 §4.1
- **数学分支:** dynamics-pde
- **定义陈述:** 5
- **理论陈述:** 11
- **公式:** 36
- **概念标记:** 17
- **显式引用:** 1

## 严谨定义与定义性陈述

### D1. 做

- **英文术语:** do
- **证据位置:** PDF p.501-502; confidence `medium`

**中文结构化表述：** “做”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> In other words, if T : R 1 + 3 → R 1 + 3 is a function that does not change the metric and we define a new function by ψ(t, x) = φ(T(t, x)), then L [φ] = L [ψ] and S [φ] = S [ψ].

### D2. compact variation

- **英文术语:** compact variation
- **证据位置:** PDF p.501-502; confidence `high`

**中文结构化表述：** “compact variation”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> To deal with this problem, we define a compact variation of φ to be a smooth oneparameter family of functions φ (s) : R 1 + 3 → R, defined for each s in some interval (- ϵ, ϵ), such that φ (0) (x) = R 3 and φ (s) (x) = φ(x) for φ(x) for every x ∈ every (s, x) outside some bounded subset of R 1 + 3.

### D3. compact variation

- **英文术语:** compact variation
- **证据位置:** PDF p.501-502; confidence `medium`

**中文结构化表述：** 当满足以下条件时，称该对象为“compact variation”：, for any compact variation φ (s) of φ, we have d d s S [φ (s)] = 0. s = 0 The variational principle。

**原文严谨表述：**

> A field φ is said to be stationary with respect to S if, for any compact variation φ (s) of φ, we have d d s S [φ (s)] = 0. s = 0 The variational principle.

### D4. total 能量

- **英文术语:** total energy
- **证据位置:** PDF p.501-502; confidence `high`

**中文结构化表述：** 原文将该对象命名为“total 能量”；严格条件见英文陈述。

**原文严谨表述：**

> (The oneparameter group of symmetries for energy, for example, is just translations in time.) In the case of equation (56), the law of conservation of energy takes the form E(t) = E(0), (57) where the quantity E(t), which equals ∑ 2 (∂ t φ) 2 + 1 (∂ i φ) 2 + V(φ) d x, (58) Σ t i = 1 is called the total energy at time t.

### D5. coercive

- **英文术语:** coercive
- **证据位置:** PDF p.501-502; confidence `high`

**中文结构化表述：** “coercive”的严格含义由下列英文陈述给出。

**原文严谨表述：**

> Indeed, if the energy of the initial data at t = 0 is finite (that is, if E(0) < ∞), then ∑ 2 (∂ t φ) 2 + 1 (∂ i φ) 2 d x ⩽ E(0). Σ t i = 1 We say that the energy identity (57) is coercive, which means that it leads to an absolute bound on all solutions with finite initial energy.


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. mathematical-expression · PDF p.501 · `high`

$$
L_{\mathbb{R} 3 + 1}[\phi ].
$$

- **原始转写:** `R3+1 L[φ].`
- **英文上下文:** metric. We associate with L[φ] the so-called action integral: S[φ] = Notice that both L[φ] and S[φ] are invariant under
- **转写说明:** clean mathematical typography

### F2. transform · PDF p.501 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
S[\phi ] =
```

- **原始转写:** `S[φ] =`
- **英文上下文:** integral: R3+1 L[φ]. Notice that both L[φ] and S[φ] are invariant under translations and Lorentz transformations. In other
- **转写说明:** expression appears truncated

### F3. mathematical-expression · PDF p.501 · `high`

$$
T :\mathbb{R}^{1 + 3} \to \mathbb{R}^{1 + 3}
$$

- **原始转写:** `T : R1+3→R1+3`
- **英文上下文:** words, if T : R1+3→R1+3is a function that does not
- **转写说明:** clean mathematical typography

### F4. definition · PDF p.501 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
S\psi (t, x)[\psi ]. = \phi (T(t, x)), then L[\phi ] = L[\psi ] and S[\phi ] =
```

- **原始转写:** `Sψ(t, x)[ψ]. = φ(T(t, x)), then L[φ] = L[ψ] and S[φ] =`
- **英文上下文:** words, if T : R1+3→R1+3is a function that does not change the metric and we define a new function by We shall consider a function φ that minimizes the action integral. From this we wish to deduce that the
- **转写说明:** expression appears truncated

### F5. definition · PDF p.501 · `high`

$$
\phi ^{(s)} :\mathbb{R}^{1 + 3} \to \mathbb{R}
$$

- **原始转写:** `φ(s): R1+3→R`
- **英文上下文:** parameter family of functions φ(s): R1+3→R, defined
- **转写说明:** clean mathematical typography

### F6. equation-or-identity · PDF p.501 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
\phi ^{( 0 )} (x) =
```

- **原始转写:** `φ(0)(x) =`
- **英文上下文:** for each s in some interval (-ϵ, ϵ), such that φ(0)(x) =
- **转写说明:** expression appears truncated

### F7. mathematical-expression · PDF p.501 · `medium`

$$
(-ϵ, ϵ)
$$

- **原始转写:** `(-ϵ, ϵ)`
- **英文上下文:** for each s in some interval (-ϵ, ϵ), such that φ(0)(x) =
- **转写说明:** fragment, residual prose, or long multi-line expression

### F8. definition · PDF p.501 · `high`

$$
\mathbb{R}^{3} \text{and} \phi ^{(s)} (x) = \phi (x)
$$

- **原始转写:** `R3and φ(s)(x) = φ(x)`
- **英文上下文:** parameter family of functions φ(s): R1+3→R, defined for each s in some interval (-ϵ, ϵ), such that φ(0)(x) = φ(x) for every x ∈
- **转写说明:** clean mathematical typography

### F9. mathematical-expression · PDF p.501 · `medium`

$$
\phi (x)
$$

- **原始转写:** `φ(x)`
- **英文上下文:** for each s in some interval (-ϵ, ϵ), such that φ(0)(x) = R3and φ(s)(x) = φ(x) for ∈ every (s, x) outside some bounded subset of R1+3. This
- **转写说明:** fragment, residual prose, or long multi-line expression

### F10. mathematical-expression · PDF p.501 · `high`

$$
\mathbb{R}^{1 + 3}
$$

- **原始转写:** `R1+3`
- **英文上下文:** every (s, x) outside some bounded subset of R1+3. This
- **转写说明:** clean mathematical typography

### F11. definition · PDF p.501 · `high`

$$
\phi ^{(s)} /ds|_{s = 0}
$$

- **原始转写:** `φ(s)/ds|s=0`
- **英文上下文:** allows us to differentiate with respect to s. Given such a variation, we denote the derivative φ. Definition.
- **转写说明:** clean mathematical typography

### F12. mathematical-expression · PDF p.501 · `high`

$$
sS[\phi ^{(s)} ]
$$

- **原始转写:** `sS[φ(s)]`
- **英文上下文:** d = 0. s=0
- **转写说明:** clean mathematical typography

### F13. equation-or-identity · PDF p.501 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
=_{s = 0} 0.
```

- **原始转写:** `s=0= 0.`
- **英文上下文:** d dsS[φ(s)] The variational principle. The variational principle, or principle of least action, states that an acceptable
- **转写说明:** clean mathematical typography

### F14. definition · PDF p.501 · `high`

$$
L[\phi ] =_{\mu,\nu = 0} m^{\mu \nu} \partial _{\mu}\phi \partial _{\nu}\phi -V(\phi ),
$$

- **原始转写:** `L[φ] =μ,ν=0mμν∂μφ∂νφ -V(φ),`
- **英文上下文:** such as \sum with φ a real-valued function defined on R1+3and V some real function of φ such as, for example, V(φ) =
- **转写说明:** clean mathematical typography

### F15. equation-or-identity · PDF p.501 · `high`

$$
□\phi -V^{\\text{prime}}(\phi ) = 0,
$$

- **原始转写:** `□φ -V′(φ) = 0,`
- **英文上下文:** equations. We illustrate this by showing that the nonlinear wave equation in R1+3, namely (56) is the Euler-Lagrange equation associated with the
- **转写说明:** clean mathematical typography

### F16. equation-or-identity · PDF p.501 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
V(\phi ) =
```

- **原始转写:** `V(φ) =`
- **英文上下文:** some real function of φ such as, for example, V(φ) =
- **转写说明:** expression appears truncated

### F17. matrix · PDF p.501 · `high`

$$
x^{\mu}, \mu = 0, 1, 2, 3, \text{and} m^{\mu \nu} = m_{\mu \nu},
$$

- **原始转写:** `xμ, μ = 0, 1, 2, 3, and mμν= mμν,`
- **英文上下文:** some real function of φ such as, for example, V(φ) = φ3. Here ∂μ denotes the partial derivatives with respect as earlier, denotes the 4 × 4 diagonal matrix with diagonal entries (-1, 1, 1, 1), associated with the Minkowski
- **转写说明:** clean mathematical typography

### F18. equation-or-identity · PDF p.501 · `high`

$$
S(s) = S[\phi ^{(s)} ]
$$

- **原始转写:** `S(s) = S[φ(s)]`
- **英文上下文:** we set S(s) = S[φ(s)]. Integration by parts gives
- **转写说明:** clean mathematical typography

### F19. mathematical-expression · PDF p.501 · `medium`

$$
(-1, 1, 1, 1)
$$

- **原始转写:** `(-1, 1, 1, 1)`
- **英文上下文:** nal entries (-1, 1, 1, 1), associated with the Minkowski
- **转写说明:** fragment, residual prose, or long multi-line expression

### F20. mathematical-expression · PDF p.501 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
[_{\mathbb{R} 3 + 1}-m^{\mu \nu} \partial _{\mu}
```

- **原始转写:** `R3+1[-mμν∂μ`
- **英文上下文:** d φ∂νφ -V′(φ)˙ dsS(s)
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F21. mathematical-expression · PDF p.501 · `high`

$$
\phi \partial _{\nu}\phi -V^{\\text{prime}}(\phi )
$$

- **原始转写:** `φ∂νφ -V′(φ)`
- **英文上下文:** d R3+1[-mμν∂μ ˙ dsS(s) φ]
- **转写说明:** clean mathematical typography

### F22. mathematical-expression · PDF p.501 · `medium`

$$
sS(s)
$$

- **原始转写:** `sS(s)`
- **英文上下文:** R3+1[-mμν∂μ ˙ φ∂νφ -V′(φ)˙ φ] =
- **转写说明:** fragment, residual prose, or long multi-line expression

### F23. equation-or-identity · PDF p.501 · `high`

$$
\phi [_{\mathbb{R} 3 + 1}^{s = 0}□\phi -V^{\\text{prime}}(\phi )].
$$

- **原始转写:** `s=0R3+1φ[□φ -V′(φ)].`
- **英文上下文:** φ] =
- **转写说明:** clean mathematical typography

### F24. mathematical-expression · PDF p.501 · `high`

$$
(-1/c^{2}, 1, 1, 1)
$$

- **原始转写:** `(-1/c2, 1, 1, 1)`
- **英文上下文:** diag(-1/c2, 1, 1, 1), where c corresponds to the velocity of light, and
- **转写说明:** clean mathematical typography

### F25. mathematical-expression · PDF p.501 · `high`

$$
c \to \infty.
$$

- **原始转写:** `c →∞.`
- **英文上下文:** 16. This is done by starting with the Minkowski metric m diag(-1/c2, 1, 1, 1), where c corresponds to the velocity of light, and IV. Branches of Mathematics
- **转写说明:** clean mathematical typography

### F26. equation-or-identity · PDF p.502 · `high`

$$
L[\phi ] = m^{\mu \nu} \partial _{\mu}\phi \partial _{\nu}\phi -V(\phi ).
$$

- **原始转写:** `L[φ] = mμν∂μφ∂νφ -V(φ).`
- **英文上下文:** is indeed the Euler-Lagrange equation associated with Examples of such conservation laws are the familiar laws of conservation of energy, conservation of One can similarly show that the Maxwell equations
- **转写说明:** clean mathematical typography

### F27. equation-or-identity · PDF p.502 · `high`

$$
E(t) = E(0),
$$

- **原始转写:** `E(t) = E(0),`
- **英文上下文:** 17. This is true, in general, only for sufficiently short geodesics, i.e., ones that pass through two points close to each other. (57) \sum
- **转写说明:** clean mathematical typography

### F28. mathematical-expression · PDF p.502 · `high`

$$
(\partial _{2 t}\phi )^{2} + 1
$$

- **原始转写:** `2(∂tφ)2 + 1`
- **英文上下文:** (57) \sum (∂iφ)2+ V(φ) dx,
- **转写说明:** clean mathematical typography

### F29. equation-or-identity · PDF p.502 · `high`

$$
(\partial _{i = 1 i}\phi )^{2} + V(\phi )
$$

- **原始转写:** `i=1(∂iφ)2+ V(φ)`
- **英文上下文:** \sum 2(∂tφ)2 + 1
- **转写说明:** clean mathematical typography

### F30. definition · PDF p.502 · `medium`

$$
(t, x, y, z) as (x, y, z)
$$

- **原始转写:** `(t, x, y, z) as (x, y, z)`
- **英文上下文:** is called the total energy at time t. (We write Σt for tions, Yang-Mills equations, wave maps, and Einstein equations. R3.) Observe that (57) provides an extremely important
- **转写说明:** fragment, residual prose, or long multi-line expression

### F31. inequality · PDF p.502 · `high`

$$
E(0) < \infty
$$

- **原始转写:** `E(0) < ∞`
- **英文上下文:** is finite (that is, if E(0) < ∞), then
- **转写说明:** clean mathematical typography

### F32. inequality · PDF p.502 · `high`

$$
(\partial _{i = 1 i}\phi )^{2} dx \le E(0).
$$

- **原始转写:** `i=1(∂iφ)2dx ⩽E(0).`
- **英文上下文:** \sum 2(∂tφ)2 + 1 The Issue of Criticality Rd(2-1|∂φ|2 + |φ|p+1) dx,
- **转写说明:** clean mathematical typography

### F33. equation-or-identity · PDF p.502 · `high`

$$
□\phi -V^{\\text{prime}}(\phi ) = 0, \text{and} take V(\phi )
$$

- **原始转写:** `□φ -V′(φ) = 0, and take V(φ)`
- **英文上下文:** see how this is done, consider again the nonlinear Associated with the variational principle is another fundamental principle. A conservation law for an evobe (1/(p + 1))|φ|p+1. Recall that the energy integral is
- **转写说明:** clean mathematical typography

### F34. mathematical-expression · PDF p.502 · `high`

$$
(1/(p + 1))|\phi |^{p + 1}
$$

- **原始转写:** `(1/(p + 1))|φ|p+1`
- **英文上下文:** be (1/(p + 1))|φ|p+1. Recall that the energy integral is
- **转写说明:** clean mathematical typography

### F35. equation-or-identity · PDF p.502 · `high`

$$
□\phi = |\phi |^{p - 1} \phi
$$

- **原始转写:** `□φ = |φ|p-1φ`
- **英文上下文:** sides of the equation □φ = |φ|p-1φ, we need to assign
- **转写说明:** clean mathematical typography

### F36. mathematical-expression · PDF p.502 · `high`

$$
L^{2 /( 1 - p)}
$$

- **原始转写:** `L2/(1-p)`
- **英文上下文:** a length scale to φ; we find this to be L2/(1-p). Thus the
- **转写说明:** clean mathematical typography


## 定理、命题与理论陈述

### T1. 理论陈述 · PDF p.501-502 · `medium`

**中文导读：** 这是“Variational Equations”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> A field φ is said to be stationary with respect to S if, for any compact variation φ (s) of φ, we have d d s S [φ (s)] = 0. s = 0 The variational principle.

### T2. 理论陈述 · PDF p.501-502 · `medium`

**中文导读：** 这是“Variational Equations”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> The variational principle, or principle of least action, states that an acceptable solution of a given physical system must be stationary with respect to the action integral associated with the Lagrangian of the system.

### T3. 理论陈述 · PDF p.501-502 · `medium`

**中文导读：** 这是“Variational Equations”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> The variational principle enables us to associate with the given Lagrangian a system of PDEs, obtained from the fact that φ is stationary, called the Euler-Lagrange (55) equations.

### T4. 理论陈述 · PDF p.501-502 · `medium`

**中文导读：** 这是“Variational Equations”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Partial Differential Equations In view of the action principle and the arbitrariness of ˙ φ we infer that φ must satisfy equation (56).

### T5. 理论陈述 · PDF p.501-502 · `medium`

**中文导读：** 这是“Variational Equations”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> The variational principle asserts only that the acceptable solutions of a given system are stationary: in general, we have no reason to expect that the desired solutions minimize or maximize the action integral.

### T6. 理论陈述 · PDF p.501-502 · `medium`

**中文导读：** 这是“Variational Equations”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> We also saw earlier that, according to the Dirichlet principle, solutions to the Dirichlet problem (53) minimize the Dirichlet integral (52).

### T7. 理论陈述 · PDF p.501-502 · `medium`

**中文导读：** 这是“Variational Equations”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Associated with the variational principle is another fundamental principle.

### T8. 理论陈述 · PDF p.501-502 · `high`

**中文导读：** 这是“Variational Equations”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> A conservation law for an evolution PDE is a law that says that some quantity, typically an integral quantity depending on the solution, must remain constant over time, for every solution of the equation.

### T9. 理论陈述 · PDF p.501-502 · `high`

**中文导读：** 这是“Variational Equations”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> This is true, in general, only for sufficiently short geodesics, i.e., ones that pass through two points close to each other. sponds a conservation law for the associated Euler- Lagrange PDE.

### T10. 理论陈述 · PDF p.501-502 · `high`

**中文导读：** 这是“Variational Equations”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> (The oneparameter group of symmetries for energy, for example, is just translations in time.) In the case of equation (56), the law of conservation of energy takes the form E(t) = E(0), (57) where the quantity E(t), which equals ∑ 2 (∂ t φ) 2 + 1 (∂ i φ) 2 + V(φ) d x, (58) Σ t i = 1 is called the total energy at time t.

### T11. 公式性陈述 · PDF p.501-502 · `medium`

**中文导读：** 这是“Variational Equations”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Indeed, if the energy of the initial data at t = 0 is finite (that is, if E(0) < ∞), then ∑ 2 (∂ t φ) 2 + 1 (∂ i φ) 2 d x ⩽ E(0). Σ t i = 1 We say that the energy identity (57) is coercive, which means that it leads to an absolute bound on all solutions with finite initial energy.


## 数学概念清单

- **Lagrangian — Lagrangian** · PDF p.501
- **action — action** · PDF p.501
- **积分 — integral** · PDF p.501
- **compact variation — compact variation** · PDF p.501
- **stationary — stationary** · PDF p.501
- **any — any** · PDF p.501
- **Euler-Lagrange — Euler-Lagrange** · PDF p.501
- **方程 — equations** · PDF p.501
- **total 能量 — total energy** · PDF p.502
- **做 — do** · PDF p.502
- **length functional — length functional** · PDF p.502
- **coercive — coercive** · PDF p.502
- **variations的calculus — calculus of variations** · PDF p.502
- **subcritical — subcritical** · PDF p.502
- **临界 — critical** · PDF p.502
- **supercritical — supercritical** · PDF p.502
- **conservation law — conservation law** · PDF p.502

## 展开的原书交叉引用

### R1. 变分方法 (III.94)

- **对应英文:** Variational Methods
- **图谱节点:** `concept-variational-methods`
- **出现次数:** 1
- **证据 PDF 页:** 502
> 原文在 PDF 第 502 页显式引用“变分方法（III.94）”。


## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
