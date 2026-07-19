---
id: section-concept-waves-solitons-2-1-some-model-equations-12c6156
lang: cn
name: 一些模型方程
name_other: Some Model Equations
name_cn: 一些模型方程
name_en: Some Model Equations
kind: section
kind_label: 原文章节
branch: dynamics-pde
branch_name: 微分方程与动力系统
summary: 本节围绕“一些模型方程”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“线性与非线性波、孤子”以及微分方程与动力系统知识体系中的位置。
summary_cn: 本节围绕“一些模型方程”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“线性与非线性波、孤子”以及微分方程与动力系统知识体系中的位置。
summary_en: Within “Linear and Nonlinear Waves and Solitons,” this section develops the topic's definitions, questions, examples,
  and conceptual relationships for “Some Model Equations.” It is indexed as part of Differential Equations & Dynamics and
  connected to the source hierarchy and every explicit cross-reference detected in the book.
intuition: ''
objects:
- dispersion 关系
- dispersive
- inviscid Burgers
- 方程
- conservation law
- 一般 conservation law
- characteristics的方法
- characteristic 曲线
- shock
- mation
- wave pro的steepening与breaking
- file
- “breaking time
key_ideas: []
questions:
- 解是否存在且唯一？
- 长期行为是否稳定？
- 奇性或混沌何时出现？
section: III.49 §2.1
book_page: 235
book_page_end: 237
pdf_page: 258
pdf_page_end: 260
author: Richard S. Palais
status: null
status_cn: null
status_en: null
level: 4
value: 1.9200000000000002
color: '#fb923c'
keywords:
- 一些模型方程
- Some Model Equations
- III.49 §2.1
- 线性与非线性波、孤子
- Linear and Nonlinear Waves and Solitons
- dispersion 关系
- dispersive
- inviscid Burgers
- 方程
- conservation law
- 一般 conservation law
- characteristics的方法
- characteristic 曲线
- shock
- mation
- wave pro的steepening与breaking
- file
- “breaking time
source_synopsis_en: ''
outline: []
parent: section-concept-waves-solitons-2-the-korteweg-de-vries-equation-a8a4f71
parent_article: concept-waves-solitons
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: f3e17a74a03418d26626fe67be8e18784c14a015d8020626b6361bedc17d99f1
source_character_count: 5645
content_path: cn/dynamics-pde/section-concept-waves-solitons-2-1-some-model-equations-12c6156.md
relations:
- target: section-concept-waves-solitons-2-the-korteweg-de-vries-equation-a8a4f71
  type: belongs_to
  label: 归属
  note: “一些模型方程”是“Korteweg–de Vries 方程”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: concept-fourier-transform
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“一些模型方程”显式引用“傅里叶变换（III.27）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 259
  count: 1
  evidence_en:
  - stants x 0 and t 0 ). Such equations can be solved using the fourier transform [III.27]. Let us try to find a “plane-wave”
    solution of the form u(x, t) = e i (kx - ωt) . If
- target: section-article-i-3-some-fundamental-mathematical-definitions-5-4-partial-differential-equations-ae45c9a
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“一些模型方程”显式引用“偏微分方程（I.3 §5.4）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 258
  count: 1
  evidence_en:
  - to think briefly about three other evolution equations. The first is the classic wave equation [I.3 §5.4] u tt - c 2 u
    xx = 0 .
math_content_version: 0.5.0
source_catalog_id: section-concept-waves-solitons-2-1-some-model-equations-12c6156
definition_count: 6
theory_statement_count: 3
formula_count: 44
concept_marker_count: 13
expanded_reference_count: 2
formula_confidence:
  high: 31
  medium: 3
  low: 10
---

# 一些模型方程

> English: **Some Model Equations**

## 概览

本节围绕“一些模型方程”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“线性与非线性波、孤子”以及微分方程与动力系统知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**微分方程与动力系统**
- 原书位置：**III.49 §2.1**
- 书中页码：**235**
- PDF 页码：**258**
- 作者：**Richard S. Palais**
- 所属文章：**线性与非线性波、孤子** / Linear and Nonlinear Waves and Solitons

## 核心问题

- 解是否存在且唯一？
- 长期行为是否稳定？
- 奇性或混沌何时出现？

## 直接联系

- **归属** → **Korteweg–de Vries 方程**：“一些模型方程”是“Korteweg–de Vries 方程”之下的原文章节节点。
- **书内交叉引用** → **傅里叶变换**：原书在“一些模型方程”中显式指向“傅里叶变换”（聚合 1 次）。
- **书内交叉引用** → **偏微分方程**：原书在“一些模型方程”中显式指向“偏微分方程”（聚合 1 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# Some Model Equations：完整数学理论卡

> English: **Some Model Equations**

## 来源与覆盖

- **原书位置:** III.49 §2.1
- **数学分支:** dynamics-pde
- **定义陈述:** 6
- **理论陈述:** 3
- **公式:** 44
- **概念标记:** 13
- **显式引用:** 2

## 严谨定义与定义性陈述

### D1. dispersion 关系

- **英文术语:** dispersion relation
- **证据位置:** PDF p.258-260; confidence `high`

**中文结构化表述：** 原文将该对象命名为“dispersion 关系”；严格条件见英文陈述。

**原文严谨表述：**

> This is called the dispersion relation of (1): with the help of the Fourier transform it is not hard to show that every solution is a superposition of solutions of the form e i (kx - ωt), and the dispersion relation tells us how the “wave number” k is related to the “angular frequency” ω in each of these elementary solutions.

### D2. dispersive

- **英文术语:** dispersive
- **证据位置:** PDF p.258-260; confidence `high`

**中文结构化表述：** 原文将该对象命名为“dispersive”；严格条件见英文陈述。

**原文严谨表述：**

> For this reason, the equation (1) is called dispersive.

### D3. inviscid Burgers

- **英文术语:** inviscid Burgers
- **证据位置:** PDF p.258-260; confidence `medium`

**中文结构化表述：** “inviscid Burgers”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> Therefore, if 1 2 u(x, t) 2] ∞ 2 u(x, t) 2 ∞ vanishes at infinity, then -∞ u(x, t) d x is a “constant of the motion.” We say that the inviscid Burgers equation is a conservation law.

### D4. 一般 conservation law

- **英文术语:** general conservation law
- **证据位置:** PDF p.258-260; confidence `medium`

**中文结构化表述：** “一般 conservation law”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> This is known as the general conservation law.

### D5. Definition 5

- **英文术语:** Definition 5
- **证据位置:** PDF p.258-260; confidence `medium`

**中文结构化表述：** “”的严格含义由下列英文陈述给出。

**原文严谨表述：**

> Linear and Nonlinear Waves and Solitons after a finite time the earlier part of the wave “catches up” with the later part, which means that we no longer have a graph of a function.

### D6. “breaking time

- **英文术语:** the “breaking time
- **证据位置:** PDF p.258-260; confidence `high`

**中文结构化表述：** 原文将该对象命名为““breaking time”；严格条件见英文陈述。

**原文严谨表述：**

> The first time at which this sort of problem happens is called the “breaking time,” since one can visualize it as the breaking of a wave.


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. equation-or-identity · PDF p.258 · `high`

$$
u_{tt} -c^{2}u_{xx} = 0.
$$

- **原始转写:** `utt -c2uxx = 0.`
- **英文上下文:** ut + uux + δ2uxxx = 0. Some Model Equations
- **转写说明:** clean mathematical typography

### F2. mathematical-expression · PDF p.259 · `high`

$$
(\partial ^{2}/\partial t^{2}) -c^{2}(\partial ^{2}/\partial x^{2})
$$

- **原始转写:** `(∂2/∂t2) -c2(∂2/∂x2)`
- **英文上下文:** factor the wave operator (∂2/∂t2) -c2(∂2/∂x2) as a
- **转写说明:** clean mathematical typography

### F3. transform · PDF p.259 · `high`

$$
((\partial /\partial t) -c(\partial /\partial x))((\partial /\partial t) + c(\partial /\partial x))
$$

- **原始转写:** `((∂/∂t) -c(∂/∂x))((∂/∂t) + c(∂/∂x))`
- **英文上下文:** To solve the Cauchy problem for this equation, we factor the wave operator (∂2/∂t2) -c2(∂2/∂x2) as a we transform to so-called characteristic coordinates ξ
- **转写说明:** clean mathematical typography

### F4. mathematical-expression · PDF p.259 · `high`

$$
x + ct
$$

- **原始转写:** `x + ct`
- **英文上下文:** x + ct. The equation becomes
- **转写说明:** clean mathematical typography

### F5. transform · PDF p.259 · `medium`

$$
x -ct, \eta
$$

- **原始转写:** `x -ct, η`
- **英文上下文:** we transform to so-called characteristic coordinates ξ x + ct. The equation becomes =
- **转写说明:** fragment, residual prose, or long multi-line expression

### F6. equation-or-identity · PDF p.259 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
\partial ^{2}u/\partial \xi \partial \eta =
```

- **原始转写:** `∂2u/∂ξ∂η =`
- **英文上下文:** ∂2u/∂ξ∂η = 0, which clearly has the general solu-
- **转写说明:** expression appears truncated

### F7. equation-or-identity · PDF p.259 · `high`

$$
u_{t} + uu_{x} = 0.
$$

- **原始转写:** `ut + uux = 0.`
- **英文上下文:** the KdV equation? Then we obtain the inviscid Burgers equation (2) The term uux can be rewritten as (∂/∂x)(1
- **转写说明:** clean mathematical typography

### F8. equation-or-identity · PDF p.259 · `high`

$$
u(\xi, \eta ) = F(\xi ) + G(\eta )
$$

- **原始转写:** `u(ξ, η) = F(ξ) + G(η)`
- **英文上下文:** = ∂2u/∂ξ∂η = 0, which clearly has the general solu- “laboratory coordinates” x, t, the general solution is u(x, t) = F(x -ct) + G(x + ct). If the initial shape
- **转写说明:** clean mathematical typography

### F9. mathematical-expression · PDF p.259 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
u_{2}^{2})
```

- **原始转写:** `2u2)`
- **英文上下文:** (2) The term uux can be rewritten as (∂/∂x)(1 of t. The derivative of this function is equation (2) tells us is equal to
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F10. mathematical-expression · PDF p.259 · `high`

$$
u(x, t)_{-\infty} dx
$$

- **原始转写:** `-∞u(x, t) dx`
- **英文上下文:** (2) The term uux can be rewritten as (∂/∂x)(1 of t. The derivative of this function is equation (2) tells us is equal to
- **转写说明:** clean mathematical typography

### F11. transform · PDF p.259 · `high`

$$
u(x, t) = F(x -ct) + G(x + ct)
$$

- **原始转写:** `u(x, t) = F(x -ct) + G(x + ct)`
- **英文上下文:** tion u(ξ, η) = F(ξ) + G(η). Transforming back to “laboratory coordinates” x, t, the general solution is of the wave is u(x, 0) = u0(x) and its initial velocity is ut(x, 0) = v(x, 0) = v0(x), then an easy algebraic
- **转写说明:** clean mathematical typography

### F12. mathematical-expression · PDF p.259 · `high`

$$
u_{-\infty t} dx
$$

- **原始转写:** `-∞ut dx`
- **英文上下文:** (2) The term uux can be rewritten as (∂/∂x)(1 of t. The derivative of this function is equation (2) tells us is equal to
- **转写说明:** clean mathematical typography

### F13. equation-or-identity · PDF p.259 · `high`

$$
u(x, 0) = u_{0}(x)
$$

- **原始转写:** `u(x, 0) = u0(x)`
- **英文上下文:** of the wave is u(x, 0) = u0(x) and its initial velocity
- **转写说明:** clean mathematical typography

### F14. equation-or-identity · PDF p.259 · `high`

$$
u_{t}(x, 0) = v(x, 0) = v_{0}(x)
$$

- **原始转写:** `ut(x, 0) = v(x, 0) = v0(x)`
- **英文上下文:** u(x, t) = F(x -ct) + G(x + ct). If the initial shape of the wave is u(x, 0) = u0(x) and its initial velocity computation gives the following very explicit formula: u(x, t) =1
- **转写说明:** clean mathematical typography

### F15. mathematical-expression · PDF p.259 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
\partial x (^{1}
```

- **原始转写:** `∂x (1`
- **英文上下文:** ∞ ∂ 2u2) dx, -
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F16. mathematical-expression · PDF p.259 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
u_{-\infty 2}^{2}) dx,
```

- **原始转写:** `-∞2u2) dx,`
- **英文上下文:** ∂ ∂x (1 which equals [-1 -∞. Therefore, if 1
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F17. equation-or-identity · PDF p.259 · `high`

$$
u(x, t) =\frac{1}{2}[u_{0}(x -ct) + u_{0}(x + ct)]_{x x - + ct ct} v_{0}(\xi ) d\xi,
$$

- **原始转写:** `u(x, t) =12[u0(x -ct) + u0(x + ct)] xx-+ctctv0(ξ) dξ,`
- **英文上下文:** is ut(x, 0) = v(x, 0) = v0(x), then an easy algebraic computation gives the following very explicit formula: known as “d’Alembert’s solution” of the Cauchy problem for the wave equation.
- **转写说明:** clean mathematical typography

### F18. mathematical-expression · PDF p.259 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
[-^{1}
```

- **原始转写:** `[-1`
- **英文上下文:** - -∞ -∞. Therefore, if 1 2u(x, t)2]∞
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F19. mathematical-expression · PDF p.259 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
u(x, t)_{2}^{2}]^{\infty} 1
```

- **原始转写:** `2u(x, t)2]∞ 1`
- **英文上下文:** -∞ which equals [-1 2u(x, t)2 ∞
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F20. mathematical-expression · PDF p.259 · `high`

$$
u(x, t)_{-\infty} dx^{2} u(x, t)^{2}
$$

- **原始转写:** `-∞u(x, t) dx2u(x, t)2`
- **英文上下文:** -∞. Therefore, if 1 2u(x, t)2]∞ of the motion.” We say that the inviscid Burgers equation is a conservation law. (The argument we have just
- **转写说明:** clean mathematical typography

### F21. equation-or-identity · PDF p.259 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
F(u) = -(^{1}
```

- **原始转写:** `F(u) = -(1`
- **英文上下文:** partial derivatives with respect to x. This is known as the general conservation law. For example, taking 2u2+δ2uxx) gives rise to the KdV equation.) The inviscid Burgers equation (and other conserva-
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F22. mathematical-expression · PDF p.259 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
u_{2}^{2}+\delta ^{2}u_{xx} )
```

- **原始转写:** `2u2+δ2uxx)`
- **英文上下文:** 2u2+δ2uxx) gives rise to the KdV equation.)
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F23. equation-or-identity · PDF p.259 · `high`

$$
u_{0}(x) = F(x) + G(x), u^{\\text{prime}}
$$

- **原始转写:** `u0(x) = F(x) + G(x), u′`
- **英文上下文:** and the other to the left, both with speed c. It is an easy exercise to derive d’Alembert’s solution using the 0(x) = F′(x) + G′(x), while v0(x) = ut(x, 0) = -cF′(x) +
- **转写说明:** clean mathematical typography

### F24. equation-or-identity · PDF p.259 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
cGF^{′}(x)_{′}(x) +. G^{′}(x), while v_{0}(x) = u_{t}(x, 0) = -cF^{0 ′}(x)(x) = +
```

- **原始转写:** `cGF′(x)′(x) +. G′(x), while v0(x) = ut(x, 0) = -cF0′(x)(x) = +`
- **英文上下文:** easy exercise to derive d’Alembert’s solution using the following hint: since u0(x) = F(x) + G(x), u′ The next equation to think about is ut = -uxxx,
- **转写说明:** expression appears truncated

### F25. equation-or-identity · PDF p.259 · `high`

$$
t(s_{0}) = 0,
$$

- **原始转写:** `t(s0) = 0,`
- **英文上下文:** lem is constant. Suppose that s0 is such that t(s0) = 0,
- **转写说明:** clean mathematical typography

### F26. mathematical-expression · PDF p.259 · `high`

$$
x(s_{0})
$$

- **原始转写:** `x(s0)`
- **英文上下文:** and write x0 for x(s0). Then the constant value that
- **转写说明:** clean mathematical typography

### F27. equation-or-identity · PDF p.259 · `high`

$$
u_{t} = -u_{xxx},
$$

- **原始转写:** `ut = -uxxx,`
- **英文上下文:** cG′(x). The next equation to think about is which we can obtain from the KdV equation if we drop the nonlinear term uux. This equation is not just linear
- **转写说明:** clean mathematical typography

### F28. mathematical-expression · PDF p.259 · `high`

$$
u(x_{0}, 0)
$$

- **原始转写:** `u(x0, 0)`
- **英文上下文:** u(x0, 0), which we also write as u0(x0). The deriva-
- **转写说明:** clean mathematical typography

### F29. mathematical-expression · PDF p.259 · `high`

$$
u_{0}(x_{0})
$$

- **原始转写:** `u0(x0)`
- **英文上下文:** u(x0, 0), which we also write as u0(x0). The deriva-
- **转写说明:** clean mathematical typography

### F30. equation-or-identity · PDF p.259 · `high`

$$
(d/ds)u(x(s), t(s)) = u_{x}x^{\\text{prime}}+ u_{t}t^{\\text{prime}}
$$

- **原始转写:** `(d/ds)u(x(s), t(s)) = uxx′+ utt′`
- **英文上下文:** u(x0, 0), which we also write as u0(x0). The derivative of u along this so-called characteristic curve is solution to be constant along the curve, then we need this to be 0. Therefore, using the fact that ut = -uux,
- **转写说明:** clean mathematical typography

### F31. mathematical-expression · PDF p.259 · `high`

$$
u(x -x_{0}, t -t_{0})
$$

- **原始转写:** `u(x -x0, t -t0)`
- **英文上下文:** is a solution, then so is u(x -x0, t -t0) for any con-
- **转写说明:** clean mathematical typography

### F32. equation-or-identity · PDF p.259 · `high`

$$
u_{t} = -uu_{x},
$$

- **原始转写:** `ut = -uux,`
- **英文上下文:** this to be 0. Therefore, using the fact that ut = -uux,
- **转写说明:** clean mathematical typography

### F33. mathematical-expression · PDF p.259 · `medium`

$$
(kx-\omega t)
$$

- **原始转写:** `(kx-ωt)`
- **英文上下文:** “plane-wave” solution of the form u(x, t) = ei(kx-ωt). If
- **转写说明:** fragment, residual prose, or long multi-line expression

### F34. equation-or-identity · PDF p.259 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
u(x, t) =
```

- **原始转写:** `u(x, t) =`
- **英文上下文:** “plane-wave” solution of the form u(x, t) = ei(kx-ωt). If
- **转写说明:** expression appears truncated

### F35. equation-or-identity · PDF p.259 · `high`

$$
t= x^{\\text{prime}}(s)
$$

- **原始转写:** `t= x′(s)`
- **英文上下文:** this to be 0. Therefore, using the fact that ut = -uux, we find that t′(s)= -ut dx
- **转写说明:** clean mathematical typography

### F36. equation-or-identity · PDF p.259 · `high`

$$
t_{\\text{prime}}(s)= -u^{t}
$$

- **原始转写:** `t′(s)= -ut`
- **英文上下文:** we find that dt= x′(s) dx = u(x(s), t(s)) = u0(x0),
- **转写说明:** clean mathematical typography

### F37. equation-or-identity · PDF p.259 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
= u(x(s), t(s)) = u_{0}(x_{0}),
```

- **原始转写:** `= u(x(s), t(s)) = u0(x0),`
- **英文上下文:** t′(s)= -ut dx ux so the characteristic curve is a straight line of slope
- **转写说明:** clean mathematical typography

### F38. definition · PDF p.259 · `high`

$$
-i\omega e^{i (kx - \omega t)} = ik^{3}e^{i (kx - \omega t)},
$$

- **原始转写:** `-iωei(kx-ωt)= ik3ei(kx-ωt),`
- **英文上下文:** “plane-wave” solution of the form u(x, t) = ei(kx-ωt). If we substitute this into (1), then we obtain the equation and therefore the simple algebraic equation ω+k3= 0. This is called the dispersion relation of (1): with the
- **转写说明:** clean mathematical typography

### F39. equation-or-identity · PDF p.259 · `high`

$$
\omega +k^{3} = 0.
$$

- **原始转写:** `ω+k3= 0.`
- **英文上下文:** and therefore the simple algebraic equation ω+k3= 0.
- **转写说明:** clean mathematical typography

### F40. equation-or-identity · PDF p.259 · `high`

$$
x = x_{0} + u_{0}(x_{0})t.
$$

- **原始转写:** `x = x0 + u0(x0)t.`
- **英文上下文:** so the characteristic curve is a straight line of slope u0(x0). In other words, u has the constant value Note the following geometric interpretation of this last result: to find the wave profile at time t (i.e., the
- **转写说明:** clean mathematical typography

### F41. mathematical-expression · PDF p.259 · `medium`

$$
x \mapsto u(x, t)
$$

- **原始转写:** `x ↦u(x, t)`
- **英文上下文:** graph of the map x ↦u(x, t)), we translate each
- **转写说明:** fragment, residual prose, or long multi-line expression

### F42. mathematical-expression · PDF p.259 · `high`

$$
(x, u_{0}(x))
$$

- **原始转写:** `(x, u0(x))`
- **英文上下文:** point (x, u0(x)) of the initial profile to the right by the
- **转写说明:** clean mathematical typography

### F43. mathematical-expression · PDF p.259 · `high`

$$
u_{0}(x)t
$$

- **原始转写:** `u0(x)t`
- **英文上下文:** amount u0(x)t. Suppose we look at a portion of the
- **转写说明:** clean mathematical typography

### F44. mathematical-expression · PDF p.259 · `high`

$$
u_{0}(x)
$$

- **原始转写:** `u0(x)`
- **英文上下文:** greater speed (since u0(x) is larger), so that the nega-
- **转写说明:** clean mathematical typography


## 定理、命题与理论陈述

### T1. 公式性陈述 · PDF p.258-260 · `medium`

**中文导读：** 这是“Some Model Equations”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> If the initial shape of the wave is u(x, 0) = u 0 (x) and its initial velocity is u t (x, 0) = v(x, 0) = v 0 (x), then an easy algebraic computation gives the following very explicit formula: u(x, t) = 1 2 [u 0 (x - ct) + u 0 (x + ct)] x + ct + 1 v 0 (ξ) d ξ, 2 c x - ct known as “d’Alembert’s solution” of the Cauchy problem for the wave equation.

### T2. 理论陈述 · PDF p.258-260 · `high`

**中文导读：** 这是“Some Model Equations”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Therefore, if 1 2 u(x, t) 2] ∞ 2 u(x, t) 2 ∞ vanishes at infinity, then -∞ u(x, t) d x is a “constant of the motion.” We say that the inviscid Burgers equation is a conservation law.

### T3. 理论陈述 · PDF p.258-260 · `high`

**中文导读：** 这是“Some Model Equations”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> This is known as the general conservation law.


## 数学概念清单

- **dispersion 关系 — dispersion relation** · PDF p.259
- **dispersive — dispersive** · PDF p.259
- **inviscid Burgers — inviscid Burgers** · PDF p.259
- **方程 — equation** · PDF p.259
- **conservation law — conservation law** · PDF p.259
- **一般 conservation law — general conservation law** · PDF p.259
- **characteristics的方法 — method of characteristics** · PDF p.259
- **characteristic 曲线 — characteristic curve** · PDF p.259
- **shock — shock for-** · PDF p.260
- **mation — mation** · PDF p.260
- **wave pro的steepening与breaking — steepening and breaking of the wave pro-** · PDF p.260
- **file — file** · PDF p.260
- **“breaking time — the “breaking time** · PDF p.258

## 展开的原书交叉引用

### R1. 偏微分方程 (I.3 §5.4)

- **对应英文:** Partial Differential Equations
- **图谱节点:** `section-article-i-3-some-fundamental-mathematical-definitions-5-4-partial-differential-equations-ae45c9a`
- **出现次数:** 1
- **证据 PDF 页:** 258
> 原文在 PDF 第 258 页显式引用“偏微分方程（I.3 §5.4）”。

### R2. 傅里叶变换 (III.27)

- **对应英文:** The Fourier Transform
- **图谱节点:** `concept-fourier-transform`
- **出现次数:** 1
- **证据 PDF 页:** 259
> 原文在 PDF 第 259 页显式引用“傅里叶变换（III.27）”。


## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
