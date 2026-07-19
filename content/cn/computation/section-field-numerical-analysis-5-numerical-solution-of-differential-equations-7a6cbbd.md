---
id: section-field-numerical-analysis-5-numerical-solution-of-differential-equations-7a6cbbd
lang: cn
name: 微分方程的数值解
name_other: Numerical Solution of Differential Equations
name_cn: 微分方程的数值解
name_en: Numerical Solution of Differential Equations
kind: section
kind_label: 原文章节
branch: computation
branch_name: 计算、算法与数值
summary: 本节围绕“微分方程的数值解”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“数值分析”以及计算、算法与数值知识体系中的位置。
summary_cn: 本节围绕“微分方程的数值解”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“数值分析”以及计算、算法与数值知识体系中的位置。
summary_en: Within “Numerical Analysis,” this section develops the topic's definitions, questions, examples, and conceptual
  relationships for “Numerical Solution of Differential Equations.” It is indexed as part of Computation, Algorithms & Numerics
  and connected to the source hierarchy and every explicit cross-reference detected in the book.
intuition: ''
objects:
- 收敛
- error
- discretization
- truncation error
- Runge-Kutta
- one-step 方法
- 数值 instability
- 基本定理
- 数值分析
- Consistency
- Sta
- bility
- Conver
- gence
- com
- putational fluid 动力系统
- Lax
- Wendroffformula
- Lax 等价性定理
- implicit 公式
key_ideas: []
questions:
- 问题是否可计算？
- 算法需要多少时间和空间？
- 近似误差是否稳定？
section: IV.21 §5
book_page: 609
book_page_end: 612
pdf_page: 632
pdf_page_end: 635
author: Lloyd N. Trefethen
status: null
status_cn: null
status_en: null
level: 3
value: 2.45
color: '#8b5cf6'
keywords:
- 微分方程的数值解
- Numerical Solution of Differential Equations
- IV.21 §5
- 数值分析
- Numerical Analysis
- 收敛
- error
- discretization
- truncation error
- Runge-Kutta
- one-step 方法
- 数值 instability
- 基本定理
- Consistency
- Sta
- bility
- Conver
- gence
- com
- putational fluid 动力系统
- Lax
- Wendroffformula
- Lax 等价性定理
- implicit 公式
source_synopsis_en: ''
outline: []
parent: field-numerical-analysis
parent_article: field-numerical-analysis
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: 4aa6ee547f54cf3165ad5887a715f3930088c0be7f928efea2dfc7f340575a36
source_character_count: 13214
content_path: cn/computation/section-field-numerical-analysis-5-numerical-solution-of-differential-equations-7a6cbbd.md
relations:
- target: field-numerical-analysis
  type: belongs_to
  label: 归属
  note: “微分方程的数值解”是“数值分析”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: section-application-finance-2-derivatives-pricing-1553829
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“微分方程的数值解”显式引用“Derivatives Pricing（VII.9 §2）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 635
  count: 1
  evidence_en:
  - tion); pricing financial options (the black-scholes equation [VII.9 §2]). Numerical Optimization
- target: section-field-general-relativity-1-1-einstein-1905-f34c6a2
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“微分方程的数值解”显式引用“Einstein, 1905（IV.13 §1.1）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 635
  count: 1
  evidence_en:
  - equation); telecommunications ( maxwell’s equations [IV.13 §1.1]); cosmology (the Einstein equations); oil discovery (the
    migration equations); groundwater remedi-
- target: concept-navier-stokes
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“微分方程的数值解”显式引用“欧拉方程与纳维–斯托克斯方程（III.23）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 635
  count: 1
  evidence_en:
  - geostrophic equations); turbine design (the navierstokes equations [III.23]); acoustics (the Helmholtz equation); telecommunications
    ( maxwell’s equations
- target: concept-fourier-transform
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“微分方程的数值解”显式引用“傅里叶变换（III.27）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 634
  count: 1
  evidence_en:
  - 'for linear constant-coefficient problems, by discrete fourier analysis [III.27] in x : “von Neumann analysis.” Experience
    indicated that, as a practical matter, a'
- target: concept-waves-solitons
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“微分方程的数值解”显式引用“线性与非线性波、孤子（III.49）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 635
  count: 1
  evidence_en:
  - water equations); optical fibers (the nonlinear wave equations [III.49]); image enhancement (the Perona- Malik equation);
    metallurgy (the Cahn-Hilliard equa-
- target: concept-schrodinger-equation
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“微分方程的数值解”显式引用“薛定谔方程（III.83）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 635
  count: 1
  evidence_en:
  - 'on the numerical solution of PDEs: chemistry (the schrödinger equation [III.83]); structural mechanics (the equations
    of elasticity); weather prediction (the'
- target: concept-special-functions
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“微分方程的数值解”显式引用“特殊函数（III.85）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 632
  count: 1
  evidence_en:
  - are clustered near the endpoints. (A proof is sketched in special functions [III.85].) Equally good for most purposes
    is Clenshaw-Curtis quadrature , where the inter-
math_content_version: 0.5.0
source_catalog_id: section-field-numerical-analysis-5-numerical-solution-of-differential-equations-7a6cbbd
definition_count: 0
theory_statement_count: 10
formula_count: 30
concept_marker_count: 20
expanded_reference_count: 7
formula_confidence:
  high: 24
  low: 6
---

# 微分方程的数值解

> English: **Numerical Solution of Differential Equations**

## 概览

本节围绕“微分方程的数值解”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“数值分析”以及计算、算法与数值知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**计算、算法与数值**
- 原书位置：**IV.21 §5**
- 书中页码：**609**
- PDF 页码：**632**
- 作者：**Lloyd N. Trefethen**
- 所属文章：**数值分析** / Numerical Analysis

## 核心问题

- 问题是否可计算？
- 算法需要多少时间和空间？
- 近似误差是否稳定？

## 直接联系

- **归属** → **数值分析**：“微分方程的数值解”是“数值分析”之下的原文章节节点。
- **书内交叉引用** → **衍生品定价**：原书在“微分方程的数值解”中显式指向“衍生品定价”（聚合 1 次）。
- **书内交叉引用** → **爱因斯坦，1905**：原书在“微分方程的数值解”中显式指向“爱因斯坦，1905”（聚合 1 次）。
- **书内交叉引用** → **欧拉方程与纳维–斯托克斯方程**：原书在“微分方程的数值解”中显式指向“欧拉方程与纳维–斯托克斯方程”（聚合 1 次）。
- **书内交叉引用** → **傅里叶变换**：原书在“微分方程的数值解”中显式指向“傅里叶变换”（聚合 1 次）。
- **书内交叉引用** → **线性与非线性波、孤子**：原书在“微分方程的数值解”中显式指向“线性与非线性波、孤子”（聚合 1 次）。
- **书内交叉引用** → **薛定谔方程**：原书在“微分方程的数值解”中显式指向“薛定谔方程”（聚合 1 次）。
- **书内交叉引用** → **特殊函数**：原书在“微分方程的数值解”中显式指向“特殊函数”（聚合 1 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# Numerical Solution of Differential Equations：完整数学理论卡

> English: **Numerical Solution of Differential Equations**

## 来源与覆盖

- **原书位置:** IV.21 §5
- **数学分支:** computation
- **定义陈述:** 0
- **理论陈述:** 10
- **公式:** 30
- **概念标记:** 20
- **显式引用:** 7

## 严谨定义与定义性陈述

本条目未检测到显式定义句；请结合下方理论陈述与公式阅读。

## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. inequality · PDF p.632 · `high`

$$
t_{n} = n\Delta t, n \ge 0.
$$

- **原始转写:** `tn = nΔt,n ⩾0.`
- **英文上下文:** elimination has α = 3, and the exponent shrinks as Numerical Solution of Differential Equations vn≈u(tn), n ⩾0.
- **转写说明:** clean mathematical typography

### F2. mathematical-expression · PDF p.632 · `high`

$$
v^{n} \approx u(t_{n}),
$$

- **原始转写:** `vn≈u(tn),`
- **英文上下文:** tn = nΔt, n ⩾0. vn+1= vn+ Δtf(tn, vn),
- **转写说明:** clean mathematical typography

### F3. inequality · PDF p.632 · `high`

$$
n \ge 0.
$$

- **原始转写:** `n ⩾0.`
- **英文上下文:** n ⩾0. vn≈u(tn), vn+1= vn+ Δtf(tn, vn),
- **转写说明:** clean mathematical typography

### F4. equation-or-identity · PDF p.632 · `high`

$$
v^{n + 1} = v^{n} + \Delta tf(t_{n}, v^{n} ),
$$

- **原始转写:** `vn+1= vn+ Δtf(tn, vn),`
- **英文上下文:** vn≈u(tn), n ⩾0.
- **转写说明:** clean mathematical typography

### F5. equation-or-identity · PDF p.633 · `high`

$$
f^{n} = f(t_{n}, v^{n} ),
$$

- **原始转写:** `fn= f(tn, vn),`
- **英文上下文:** or, using the abbreviation fn= f(tn, vn),
- **转写说明:** clean mathematical typography

### F6. equation-or-identity · PDF p.633 · `high`

$$
v^{n + 1} = v^{n} + \Delta tf^{n}.
$$

- **原始转写:** `vn+1= vn+ Δtfn.`
- **英文上下文:** or, using the abbreviation fn= f(tn, vn), Both the ODE itself and its numerical approximation may involve one equation or many, in which case
- **转写说明:** clean mathematical typography

### F7. equation-or-identity · PDF p.633 · `high`

$$
s = 1, 2, 3,
$$

- **原始转写:** `s = 1, 2, 3,`
- **英文上下文:** The classical methods with s = 1, 2, 3, 4 were known to
- **转写说明:** clean mathematical typography

### F8. equation-or-identity · PDF p.633 · `high`

$$
p = 6, 7,
$$

- **原始转写:** `p = 6, 7,`
- **英文上下文:** has been John Butcher. For orders p = 6, 7, 8 the mini-
- **转写说明:** clean mathematical typography

### F9. equation-or-identity · PDF p.633 · `high`

$$
s = 7, 9,
$$

- **原始转写:** `s = 7, 9,`
- **英文上下文:** mal numbers of stages are s = 7, 9, 11, while for p > 8
- **转写说明:** clean mathematical typography

### F10. equation-or-identity · PDF p.633 · `high`

$$
v^{n + 1} = v^{n} +\frac{1}{24}\Delta t(55f n -59f n^{- 1} + 37f n^{- 2} -9f n^{- 3} ).
$$

- **原始转写:** `vn+1= vn+241Δt(55f n -59f n-1 + 37f n-2 -9f n-3).`
- **英文上下文:** cient at generating accurate solutions. For example, the fourth-order Adams-Bashforth formula is The term “fourth-order” reflects a new element in the numerical treatment of problems of analysis: the
- **转写说明:** clean mathematical typography

### F11. mathematical-expression · PDF p.633 · `high`

$$
\Delta t \to 0.
$$

- **原始转写:** `Δt →0.`
- **英文上下文:** appearance of questions of convergence as Δt →0.
- **转写说明:** clean mathematical typography

### F12. mathematical-expression · PDF p.633 · `high`

$$
O((\Delta t)^{4})
$$

- **原始转写:** `O((Δt)4)`
- **英文上下文:** will normally converge at the rate O((Δt)4). The orders
- **转写说明:** clean mathematical typography

### F13. definition · PDF p.633 · `high`

$$
+ stability = convergence.
$$

- **原始转写:** `+ stability = convergence.`
- **英文上下文:** duced what might be called the fundamental theorem of numerical analysis: The theory is based on precise definitions of these three notions along the following lines. Consistency is the
- **转写说明:** clean mathematical typography

### F14. mathematical-expression · PDF p.633 · `high`

$$
t_{n + 1}
$$

- **原始转写:** `tn+1`
- **英文上下文:** step tn to tn+1 with the aid of four evaluations of the
- **转写说明:** clean mathematical typography

### F15. equation-or-identity · PDF p.633 · `high`

$$
a = \Delta tf (t_{n}, v^{n} ),
$$

- **原始转写:** `a = Δtf (tn, vn),`
- **英文上下文:** step tn to tn+1 with the aid of four evaluations of the function f: 2Δt, vn + 1 b = Δtf (tn +1
- **转写说明:** clean mathematical typography

### F16. mathematical-expression · PDF p.633 · `high`

$$
\Delta _{2}t, v^{n} + 1
$$

- **原始转写:** `2Δt, vn + 1`
- **英文上下文:** function f: a = Δtf (tn, vn), b = Δtf (tn +1 2a),
- **转写说明:** clean mathematical typography

### F17. equation-or-identity · PDF p.633 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
b = \Delta tf (t_{n} +^{1}
```

- **原始转写:** `b = Δtf (tn +1`
- **英文上下文:** a = Δtf (tn, vn), 2Δt, vn + 1 2a),
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F18. mathematical-expression · PDF p.633 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
\Delta _{2}t, v^{n} +\frac{2}{1}a),
```

- **原始转写:** `2Δt, vn + 12a),`
- **英文上下文:** 2Δt, vn + 1 b = Δtf (tn +1 c = Δtf (tn +1 2b),
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F19. equation-or-identity · PDF p.633 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
c = \Delta tf (t_{n} +^{1}
```

- **原始转写:** `c = Δtf (tn +1`
- **英文上下文:** 2a), 2Δt, vn + 1 2b), d = Δtf (tn + Δt, vn+ c),
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F20. mathematical-expression · PDF p.633 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
b),_{2}
```

- **原始转写:** `2b),`
- **英文上下文:** 2Δt, vn + 1 c = Δtf (tn +1 d = Δtf (tn + Δt, vn+ c), vn+1= vn+1
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F21. equation-or-identity · PDF p.633 · `high`

$$
v^{n +} d^{1} == \Delta v^{n}tf (t+\frac{n}{1}_{6}(a + + \Delta t, v 2b +^{n} 2+ c),c + d).
$$

- **原始转写:** `vn+d1 == Δ vntf (t+16n(a + + Δt, v 2b +n 2+ c),c + d).`
- **英文上下文:** c = Δtf (tn +1 2b), Runge-Kutta methods tend to be easier to implement but sometimes harder to analyze than multistep for-
- **转写说明:** clean mathematical typography

### F22. equation-or-identity · PDF p.634 · `high`

$$
u_{t} = u_{x}
$$

- **原始转写:** `ut = ux`
- **英文上下文:** solve the linear wave equation ut = ux numerically we
- **转写说明:** clean mathematical typography

### F23. inequality · PDF p.634 · `high`

$$
x_{j} = j\Delta x, t_{n} = n\Delta t, j, n \ge 0,
$$

- **原始转写:** `xj = jΔx,tn = nΔt,j, n ⩾0,`
- **英文上下文:** grid, and mathematics: finite elements. Instead of approximating a differential operator by a difference quoand replace the PDE by algebraic formulas that com-
- **转写说明:** clean mathematical typography

### F24. inequality · PDF p.634 · `high`

$$
j, n \ge 0.
$$

- **原始转写:** `j, n ⩾0.`
- **英文上下文:** vn j≈u(tn, xj), domain of f into elementary sets such as triangles A well-known discretization for this purpose is the Lax-
- **转写说明:** clean mathematical typography

### F25. mathematical-expression · PDF p.634 · `high`

$$
\approx _{j}u(t_{n}, x_{j}),
$$

- **原始转写:** `j≈u(tn, xj),`
- **英文上下文:** simple pieces. For instance, one might partition the vn j, n ⩾0. domain of f into elementary sets such as triangles
- **转写说明:** clean mathematical typography

### F26. mathematical-expression · PDF p.634 · `high`

$$
+_{j} 1
$$

- **原始转写:** `j+ 1`
- **英文上下文:** each piece is a polynomial of small degree. The solution is obtained by solving a variational form of the j-1)+ 1 vn+1
- **转写说明:** clean mathematical typography

### F27. mathematical-expression · PDF p.634 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
)_{j - 1}+ 1
```

- **原始转写:** `j-1)+ 1`
- **英文上下文:** tion is obtained by solving a variational form of the j+ 1 vn+1 = vn
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F28. equation-or-identity · PDF p.634 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
v^{n + 1} = v_{2}^{n} \lambda (v\frac{n}{j}_{+ 1} -v_{2}^{n} \lambda ^{2}(v\frac{n}{j}_{+ 1} -2v\frac{n}{j}+v\frac{n}{j}_{- 1} ),
```

- **原始转写:** `vn+1= vn2λ(vjn+1-vn2λ2(vjn+1-2vjn+vjn-1),`
- **英文上下文:** j+ 1 j-1)+ 1 j PDE within the corresponding finite-dimensional sub-
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F29. equation-or-identity · PDF p.634 · `high`

$$
\lambda = \Delta t/\Delta x
$$

- **原始转写:** `λ = Δt/Δx`
- **英文上下文:** where λ = Δt/Δx, which can be generalized to non-
- **转写说明:** clean mathematical typography

### F30. mathematical-expression · PDF p.634 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
\Delta x, \Delta t \to
```

- **原始转写:** `Δx, Δt →`
- **英文上下文:** rect solution as Δx, Δt →0 (ignoring rounding errors).
- **转写说明:** clean mathematical typography


## 定理、命题与理论陈述

### T1. 公式性陈述 · PDF p.632-635 · `medium`

**中文导读：** 这是“Numerical Solution of Differential Equations”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> (The superscript here is just a superscript, not a power.) The simplest such approximate formula, going back to euler [VI.19], is v n + 1 = v n + Δ tf(t n, v n), or, using the abbreviation f n = f(t n, v n), v n + 1 = v n + Δ tf n.

### T2. 公式性陈述 · PDF p.632-635 · `medium`

**中文导读：** 这是“Numerical Solution of Differential Equations”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> The Adams formulas are higher-order generalizations of Euler’s formula that are much more efficient at generating accurate solutions.

### T3. 公式性陈述 · PDF p.632-635 · `medium`

**中文导读：** 这是“Numerical Solution of Differential Equations”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> For example, the fourth-order Adams-Bashforth formula is v n + 1 = v n + 1 24 Δ t(55 f n - 59 f n - 1 + 37 f n - 2 - 9 f n - 3).

### T4. 公式性陈述 · PDF p.632-635 · `medium`

**中文导读：** 这是“Numerical Solution of Differential Equations”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> The formula above is of fourth order in the sense that it will normally converge at the rate O((Δ t) 4).

### T5. 公式性陈述 · PDF p.632-635 · `medium`

**中文导读：** 这是“Numerical Solution of Differential Equations”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> For example, for any s, it is a trivial matter to derive the coefficients of the s -step Adams-Bashforth formula, which has order of accuracy p = s.

### T6. 定理 · PDF p.632-635 · `high`

**中文导读：** 这是“Numerical Solution of Differential Equations”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> This landmark paper introduced what might be called the fundamental theorem of numerical analysis : consistency + stability = convergence.

### T7. 公式性陈述 · PDF p.632-635 · `medium`

**中文导读：** 这是“Numerical Solution of Differential Equations”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Consistency is the property that the discrete formula has locally positive order of accuracy and thus models the right ODE.

### T8. 定理 · PDF p.632-635 · `high`

**中文导读：** 这是“Numerical Solution of Differential Equations”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> A theory soon appeared that gave rigor to this observation: the Lax equivalence theorem, published by Lax and Richtmyer in 1956, the same year as Dahlquist’s paper.

### T9. 理论陈述 · PDF p.632-635 · `medium`

**中文导读：** 这是“Numerical Solution of Differential Equations”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Mathematically, the key point was the uniform boundedness principle.

### T10. 理论陈述 · PDF p.632-635 · `high`

**中文导读：** 这是“Numerical Solution of Differential Equations”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Here are some examples that illustrate the successful reliance of today’s science and engineering on the numerical solution of PDEs: chemistry (the schrödinger equation [III.83]); structural mechanics (the equations of elasticity); weather prediction (the geostrophic equations); turbine design (the navierstokes equations [III.23]); acoustics (the Helmholtz equation); telecommunications (maxwell’s equations [IV.13 §1.1]); cosmology (the Einstein equations); oil discovery (the migration equations); groundwater remediation (Darcy’s law); integrated circuit design (the drift diffusion equations); tsunami modeling (the shallowwater equations); optical fibers (the nonlinear wave equations [III.49]); image…


## 数学概念清单

- **收敛 — convergence** · PDF p.633
- **error — error** · PDF p.633
- **discretization — discretization** · PDF p.633
- **truncation error — truncation error** · PDF p.633
- **Runge-Kutta — Runge-Kutta** · PDF p.633
- **one-step 方法 — one-step methods** · PDF p.633
- **数值 instability — numerical instability** · PDF p.633
- **基本定理 — fundamental theorem** · PDF p.633
- **数值分析 — of numerical analysis** · PDF p.633
- **Consistency — Consistency** · PDF p.633
- **Sta — Sta-** · PDF p.633
- **bility — bility** · PDF p.633
- **Conver — Conver-** · PDF p.633
- **gence — gence** · PDF p.633
- **com — com-** · PDF p.634
- **putational fluid 动力系统 — putational fluid dynamics** · PDF p.634
- **Lax — Lax-** · PDF p.634
- **Wendroffformula — Wendroffformula** · PDF p.634
- **Lax 等价性定理 — Lax equivalence theorem** · PDF p.634
- **implicit 公式 — implicit formulas** · PDF p.635

## 展开的原书交叉引用

### R1. 欧拉方程与纳维-斯托克斯方程 (III.23)

- **对应英文:** The Euler and Navier-Stokes Equations
- **图谱节点:** `concept-navier-stokes`
- **出现次数:** 1
- **证据 PDF 页:** 635
> 原文在 PDF 第 635 页显式引用“欧拉方程与纳维-斯托克斯方程（III.23）”。

### R2. 傅里叶变换 (III.27)

- **对应英文:** The Fourier Transform
- **图谱节点:** `concept-fourier-transform`
- **出现次数:** 1
- **证据 PDF 页:** 634
> 原文在 PDF 第 634 页显式引用“傅里叶变换（III.27）”。

### R3. 线性与非线性波、孤子 (III.49)

- **对应英文:** Linear and Nonlinear Waves and Solitons
- **图谱节点:** `concept-waves-solitons`
- **出现次数:** 1
- **证据 PDF 页:** 635
> 原文在 PDF 第 635 页显式引用“线性与非线性波、孤子（III.49）”。

### R4. 薛定谔方程 (III.83)

- **对应英文:** The Schrödinger Equation
- **图谱节点:** `concept-schrodinger-equation`
- **出现次数:** 1
- **证据 PDF 页:** 635
> 原文在 PDF 第 635 页显式引用“薛定谔方程（III.83）”。

### R5. 特殊函数 (III.85)

- **对应英文:** Special Functions
- **图谱节点:** `concept-special-functions`
- **出现次数:** 1
- **证据 PDF 页:** 632
> 原文在 PDF 第 632 页显式引用“特殊函数（III.85）”。

### R6. Einstein, 1905 (IV.13 §1.1)

- **对应英文:** Einstein, 1905
- **图谱节点:** `section-field-general-relativity-1-1-einstein-1905-f34c6a2`
- **出现次数:** 1
- **证据 PDF 页:** 635
> 原文在 PDF 第 635 页显式引用“Einstein, 1905（IV.13 §1.1）”。

### R7. Derivatives Pricing (VII.9 §2)

- **对应英文:** Derivatives Pricing
- **图谱节点:** `section-application-finance-2-derivatives-pricing-1553829`
- **出现次数:** 1
- **证据 PDF 页:** 635
> 原文在 PDF 第 635 页显式引用“Derivatives Pricing（VII.9 §2）”。


## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
