---
id: concept-heat-equation
lang: cn
name: 热方程
name_other: Heat Equation
name_cn: 热方程
name_en: Heat Equation
kind: concept
kind_label: 数学概念
branch: dynamics-pde
branch_name: 微分方程与动力系统
summary: 描述扩散和平滑化过程的典型抛物型偏微分方程。
summary_cn: 描述扩散和平滑化过程的典型抛物型偏微分方程。
summary_en: Heat Equation is presented as a central concept associated with Differential Equations & Dynamics. The knowledge
  card records its mathematical role, motivating questions, representative structure, and links to neighboring topics.
intuition: ''
objects:
- Igor Rodnianski
- Stefan 问题
- Hele-Shaw 问题
- Gauss-Bonnet-Chern 公式
- 初始分布
- boundary conditions
- 能量 iden
- tities
- conservation
- total heat
- Neumann
- every
- 整体 maximum 原理
- heat semigroup
- Harnack inequality
- heat kernel
- parabolic 标度
- Feynman-Kac
- 公式
- ellipticity
- condition
- Laplace-Beltrami 算子
- harmonic 映射 flow
- gradient flow
- sectional 曲率
- monotonicity
- quasilinear
- Gauss-Bonnet 公式
- reaction-diffusion sys
- tems
key_ideas: []
questions:
- 解是否存在且唯一？
- 长期行为是否稳定？
section: III.36
book_page: 216
book_page_end: 219
pdf_page: 239
pdf_page_end: 242
author: Igor Rodnianski
status: null
status_cn: null
status_en: null
level: 2
value: 3.2
color: '#fb923c'
keywords:
- 热方程
- Heat Equation
- III.36
- 微分方程与动力系统
- Differential Equations & Dynamics
- Igor Rodnianski
- Stefan 问题
- Hele-Shaw 问题
- Gauss-Bonnet-Chern 公式
- 初始分布
- boundary conditions
- 能量 iden
- tities
- conservation
- total heat
- Neumann
- every
- 整体 maximum 原理
- heat semigroup
- Harnack inequality
- heat kernel
- parabolic 标度
- Feynman-Kac
- 公式
- ellipticity
- condition
- Laplace-Beltrami 算子
- harmonic 映射 flow
- gradient flow
- sectional 曲率
- monotonicity
- quasilinear
- Gauss-Bonnet 公式
- reaction-diffusion sys
- tems
- Hodge Laplacian
- morphogenesis
- Dirac 算子
- inner product 空间
- index 定理
- Weyl 公式
source_synopsis_en: Heat Equation is presented as a central concept associated with Differential Equations & Dynamics. The
  knowledge card records its mathematical role, motivating questions, representative structure, and links to neighboring topics.
outline: []
parent: null
parent_article: null
content_status: deep-source-theory-card
translation_quality: curated
source_kind: null
source_sha256: bc942c6442520fb3a9aaebc4e54eb8ec3eee34ba1d4f9b589b971a5ef194c3b5
source_character_count: null
content_path: cn/dynamics-pde/concept-heat-equation.md
relations:
- target: branch-dynamics-pde
  type: belongs_to
  label: 归属
  note: 热方程在本图中主要归入微分方程与动力系统。
  directed: true
  weight: 0.55
  hidden: true
  layer: curated
- target: result-atiyah-singer
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“热方程”显式引用“阿蒂亚–辛格指标定理（V.2）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 242
  count: 1
  evidence_en:
  - A proof of a general atiyah-singer index theorem [V.2] involves heat flows associated with an operator given by the square
    of a Dirac operator .
- target: section-application-finance-2-derivatives-pricing-1553829
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“热方程”显式引用“Derivatives Pricing（VII.9 §2）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 239
  count: 1
  evidence_en:
  - (e.g., the Gauss-Bonnet-Chern formula ), the price of stock options (the black-scholes formula [VII.9 §2]), and the topology
    of three-dimensional manifolds ( the
- target: section-article-i-3-some-fundamental-mathematical-definitions-4-3-eigenvalues-and-eigenvectors-49008f3
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“热方程”显式引用“Eigenvalues and Eigenvectors（I.3 §4.3）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 240
  count: 1
  evidence_en:
  - nected with the heat equation is that the trigonometric functions are eigenfunctions [I.3 §4.3] of the Laplacian. A variety
    of more general heat equations can be
- target: concept-navier-stokes
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“热方程”显式引用“欧拉方程与纳维–斯托克斯方程（III.23）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 239
  count: 1
  evidence_en:
  - theory of incompressible viscous fluids (the navierstokes equation [III.23]), geometric flows (e.g., curve shortening,
    and the harmonic-map heat flow prob-
- target: concept-fourier-transform
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“热方程”显式引用“傅里叶变换（III.27）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 239
  count: 1
  evidence_en:
  - after all, another small event that accompanied it was the creation of fourier analysis [III.27]. The propagation of heat
    is based on a simple conti-
- target: concept-hamiltonians
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“热方程”显式引用“哈密顿量（III.35）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 240
  count: 1
  evidence_en:
  - linear, self-adjoint [III.50 §3.2], nonnegative hamiltonian [III.35] H with a discrete set of eigenvalues λ n and corresponding
    eigenfunctions ψ n . That is, one
- target: section-concept-linear-operators-3-2-hermitian-and-self-adjoint-maps-9c21180
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“热方程”显式引用“Hermitian and Self-Adjoint Maps（III.50 §3.2）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 240
  count: 1
  evidence_en:
  - obtained if one replaces the Laplacian by a more general linear, self-adjoint [III.50 §3.2], nonnegative hamiltonian [III.35]
    H with a discrete set of eigenvalues
- target: result-poincare
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“热方程”显式引用“庞加莱猜想（V.25）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 239
  count: 1
  evidence_en:
  - 'and the topology of three-dimensional manifolds ( the poincaré conjecture [V.25]). But the bright future of the heat
    equation could have been predicted at its birth:'
- target: concept-ricci-flow
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“热方程”显式引用“里奇流（III.78）”，聚合 2 次。
  directed: true
  weight: 0.48
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 241
  - 242
  count: 2
  evidence_en:
  - for the heat equation on a manifold that has ricci curvature [III.78] bounded from below. Interest in the heat equations
    on manifolds is in part motivated by
  - mation principle of this kind appears in the threedimensional ricci flow [III.78] ∂
- target: section-article-i-3-some-fundamental-mathematical-definitions-6-10-riemannian-metrics-47fe301
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“热方程”显式引用“Riemannian Metrics（I.3 §6.10）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 241
  count: 1
  evidence_en:
  - √ on riemannian manifolds [I.3 §6.10]. The approprit
- target: field-stochastic-processes
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“热方程”显式引用“随机过程（IV.24）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 239
  count: 1
  evidence_en:
  - shortening, and the harmonic-map heat flow problem), brownian motion [IV.24], liquid filtration in porous media (the Hele-Shaw
    problem ), index theorems
- target: section-concept-linear-operators-3-4-the-spectral-theorem-5c0d472
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“热方程”显式引用“The Spectral Theorem（III.50 §3.4）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 240
  count: 1
  evidence_en:
  - tence of such a decomposition follows from the spectral theorem [III.50 §3.4] for self-adjoint operators. In a similar
    way, heat flows can also be generated by self-
- target: concept-variational-methods
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“热方程”显式引用“变分方法（III.94）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 241
  count: 1
  evidence_en:
  - be particularly helpful. This analysis has led to beautiful applications in the calculus of variations [III.94] and in
    fully nonlinear problems.
math_content_version: 0.5.0
source_catalog_id: concept-heat-equation
definition_count: 3
theory_statement_count: 19
formula_count: 83
concept_marker_count: 36
expanded_reference_count: 13
formula_confidence:
  medium: 12
  high: 62
  low: 9
---

# 热方程

> English: **Heat Equation**

## 概览

描述扩散和平滑化过程的典型抛物型偏微分方程。

## 知识地图坐标

- 类型：**数学概念**
- 分支：**微分方程与动力系统**
- 原书位置：**III.36**
- 书中页码：**216**
- PDF 页码：**239**
- 作者：**Igor Rodnianski**

## 核心问题

- 解是否存在且唯一？
- 长期行为是否稳定？

## 直接联系

- **归属** → **微分方程与动力系统**：热方程在本图中主要归入微分方程与动力系统。
- **书内交叉引用** → **阿蒂亚–辛格指标定理**：原书在“热方程”中显式指向“阿蒂亚–辛格指标定理”（聚合 1 次）。
- **书内交叉引用** → **衍生品定价**：原书在“热方程”中显式指向“衍生品定价”（聚合 1 次）。
- **书内交叉引用** → **特征值与特征向量**：原书在“热方程”中显式指向“特征值与特征向量”（聚合 1 次）。
- **书内交叉引用** → **欧拉方程与纳维–斯托克斯方程**：原书在“热方程”中显式指向“欧拉方程与纳维–斯托克斯方程”（聚合 1 次）。
- **书内交叉引用** → **傅里叶变换**：原书在“热方程”中显式指向“傅里叶变换”（聚合 1 次）。
- **书内交叉引用** → **哈密顿量**：原书在“热方程”中显式指向“哈密顿量”（聚合 1 次）。
- **书内交叉引用** → **厄米映射与自伴映射**：原书在“热方程”中显式指向“厄米映射与自伴映射”（聚合 1 次）。
- **书内交叉引用** → **庞加莱猜想**：原书在“热方程”中显式指向“庞加莱猜想”（聚合 1 次）。
- **书内交叉引用** → **里奇流**：原书在“热方程”中显式指向“里奇流”（聚合 2 次）。
- **书内交叉引用** → **黎曼度量**：原书在“热方程”中显式指向“黎曼度量”（聚合 1 次）。
- **书内交叉引用** → **随机过程**：原书在“热方程”中显式指向“随机过程”（聚合 1 次）。
- **书内交叉引用** → **谱定理**：原书在“热方程”中显式指向“谱定理”（聚合 1 次）。
- **书内交叉引用** → **变分方法**：原书在“热方程”中显式指向“变分方法”（聚合 1 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# 热方程：完整数学理论卡

> English: **The Heat Equation**

## 来源与覆盖

- **原书位置:** III.36
- **数学分支:** dynamics-pde
- **定义陈述:** 3
- **理论陈述:** 19
- **公式:** 83
- **概念标记:** 36
- **显式引用:** 13

## 严谨定义与定义性陈述

### D1. tities

- **英文术语:** tities
- **证据位置:** PDF p.239-242; confidence `medium`

**中文结构化表述：** “tities”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> The first methods of this type are called energy identities.

### D2. conservation

- **英文术语:** conservation of
- **证据位置:** PDF p.239-242; confidence `medium`

**中文结构化表述：** “conservation”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> The simplest two identities of this type are the conservation of total heat of an insulated body, d u(t, x) d x = 0, d t Ω and the energy identity, t |∇ u(s, x) | 2 d x d s u 2 (t, x) d x + 2 Ω Ω u 2 (0, x) d x. = Ω The second identity already captures a fundamental smoothing property of the heat equation: since all three integrands are nonnegative and the first and third integrals are finite, the average of the mean-square gradient of u is finite, even if the initial mean-square gradient is infinite, and it even decreases to zero with t.

### D3. morphogenesis

- **英文术语:** morphogenesis
- **证据位置:** PDF p.239-242; confidence `medium`

**中文结构化表述：** “morphogenesis”的严格含义由下列英文陈述给出。

**原文严谨表述：**

> This was suggested already in the work of turing [VI.94] in his attempt to understand morphogenesis (the formation of inhomogeneous patterns such as animalcoat patterns from a nearly homogeneous initial state) by means of exponential instabilities in the reactiondiffusion equations ∂ ∂ ∂t u = μ Δ u + f(u, v), ∂t v = ν Δ v + g(u, v).


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. mathematical-expression · PDF p.239 · `medium`

$$
CD \partial u\partial t\Delta t\Delta V,
$$

- **原始转写:** `CD ∂u∂tΔtΔV,`
- **英文上下文:** a small volume ΔV over a small interval of time Δt is approximately where C is the heat capacity of the substance and D is its density; but it is also given by the amount
- **转写说明:** fragment, residual prose, or long multi-line expression

### F2. mathematical-expression · PDF p.239 · `high`

$$
\partial u_{\partial \Delta V}\partial n,
$$

- **原始转写:** `∂ΔV∂u∂n,`
- **英文上下文:** of heat entering and exiting through ΔV, which is approximately where K is the heat conductivity constant and n is the unit normal to the boundary of ΔV.
- **转写说明:** clean mathematical typography

### F3. mathematical-expression · PDF p.239 · `medium`

$$
u(t, x)
$$

- **原始转写:** `u(t, x)`
- **英文上下文:** where u(t, x) is the temperature at time t at the point
- **转写说明:** fragment, residual prose, or long multi-line expression

### F4. equation-or-identity · PDF p.239 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
x = (x, y, z):
```

- **原始转写:** `x = (x, y, z):`
- **英文上下文:** Ω is governed by the following classical heat equation, where u(t, x) is the temperature at time t at the point ∂ ∂t u(t, x) -Δu(t, x) = 0.
- **转写说明:** clean mathematical typography

### F5. equation-or-identity · PDF p.239 · `high`

$$
\partial t u(t,\partial x x)_{2} + - \partial \Delta u(t,_{2} x) = 0.
$$

- **原始转写:** `∂t u(t,∂x x)2 + - ∂Δu(t,2 x) = 0.`
- **英文上下文:** x = (x, y, z): ∂ ∂2 ∂y2 + ∂2
- **转写说明:** clean mathematical typography

### F6. mathematical-expression · PDF p.239 · `high`

$$
\partial y_{2} + \partial ^{2}
$$

- **原始转写:** `∂y2 + ∂2`
- **英文上下文:** ∂x2 + ∂2 ∂2 Δ = ∂z2
- **转写说明:** clean mathematical typography

### F7. mathematical-expression · PDF p.239 · `high`

$$
\partial z^{2}
$$

- **原始转写:** `∂z2`
- **英文上下文:** ∂y2 + ∂2 Δ =
- **转写说明:** clean mathematical typography

### F8. inequality · PDF p.240 · `high`

$$
\frac{\infty}{n}_{= 0} C_{n}\psi _{n}
$$

- **原始转写:** `∞n=0Cnψn`
- **英文上下文:** tion in Rnare captured by the Harnack inequality for n=0 d u(t, x) dx = 0,
- **转写说明:** clean mathematical typography

### F9. mathematical-expression · PDF p.240 · `high`

$$
\partial u_{\partial \Delta V}\partial n.
$$

- **原始转写:** `∂ΔV∂u∂n.`
- **英文上下文:** the diameter of ΔV tends to zero of the quantity arise when we write u0 as a sum tral theorem [III.50 §3.4] for self-adjoint operators. In To determine u(t, x), equation (1) needs to be com-
- **转写说明:** clean mathematical typography

### F10. probability · PDF p.240 · `high`

$$
u_{0}(x) = u(0, x)
$$

- **原始转写:** `u0(x) = u(0, x)`
- **英文上下文:** plemented by the initial distribution u0(x) = u(0, x)
- **转写说明:** clean mathematical typography

### F11. mathematical-expression · PDF p.240 · `high`

$$
t \to +\infty
$$

- **原始转写:** `t →+∞`
- **英文上下文:** ticular, the asymptotic behavior of u(t, x) as t →+∞
- **转写说明:** clean mathematical typography

### F12. transform · PDF p.240 · `high`

$$
u_{0}(x)
$$

- **原始转写:** `u0(x)`
- **英文上下文:** u0(x) into its Fourier series
- **转写说明:** clean mathematical typography

### F13. equation-or-identity · PDF p.240 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
u_{0}(x, y, z) =
```

- **原始转写:** `u0(x, y, z) =`
- **英文上下文:** \sum methods that apply to general classes of solutions Ckml sin(πkx) while also being sufficiently robust to be useful in the
- **转写说明:** expression appears truncated

### F14. equation-or-identity · PDF p.240 · `high`

$$
C_{k,m,l = 0 kml} \sin(\pi kx)
$$

- **原始转写:** `k,m,l=0Ckml sin(πkx)`
- **英文上下文:** methods that apply to general classes of solutions u0(x, y, z) = × sin(πmy) sin(πlz), analysis of more complicated heat equations.
- **转写说明:** clean mathematical typography

### F15. mathematical-expression · PDF p.240 · `medium`

$$
\times \sin(\pi my) \sin(\pi lz),
$$

- **原始转写:** `× sin(πmy) sin(πlz),`
- **英文上下文:** while also being sufficiently robust to be useful in the k,m,l=0 analysis of more complicated heat equations. The first methods of this type are called energy iden-
- **转写说明:** fragment, residual prose, or long multi-line expression

### F16. mathematical-expression · PDF p.240 · `high`

$$
C_{kml}^{- \pi 2 (k 2 + m 2 + l 2 )t} \sin(\pi kx)
$$

- **原始转写:** `-π2(k2+m2+l2)tCkml sin(πkx)`
- **英文上下文:** \sum heat equation by a certain quantity, which may depend u(t, x, y, z) = on the given solution, and integrates by parts. The sim-
- **转写说明:** clean mathematical typography

### F17. equation-or-identity · PDF p.240 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
u(t, x, y, z) =
```

- **原始转写:** `u(t, x, y, z) =`
- **英文上下文:** heat equation by a certain quantity, which may depend e-π2(k2+m2+l2)tCkml sin(πkx) on the given solution, and integrates by parts. The simk,m,l=0
- **转写说明:** expression appears truncated

### F18. equation-or-identity · PDF p.240 · `high`

$$
k,m,l=0
$$

- **原始转写:** `k,m,l=0`
- **英文上下文:** u(t, x, y, z) = on the given solution, and integrates by parts. The sim- × sin(πmy) sin(πlz). plest two identities of this type are the conservation of
- **转写说明:** clean mathematical typography

### F19. mathematical-expression · PDF p.240 · `medium`

$$
\times \sin(\pi my) \sin(\pi lz).
$$

- **原始转写:** `× sin(πmy) sin(πlz).`
- **英文上下文:** on the given solution, and integrates by parts. The simk,m,l=0 plest two identities of this type are the conservation of total heat of an insulated body,
- **转写说明:** fragment, residual prose, or long multi-line expression

### F20. equation-or-identity · PDF p.240 · `high`

$$
u(t, x) dx = 0,
$$

- **原始转写:** `u(t, x) dx = 0,`
- **英文上下文:** n=0Cnψn. (The exisd dt Ω
- **转写说明:** clean mathematical typography

### F21. probability · PDF p.240 · `high`

$$
u^{\ast}(x) = C_{000}.
$$

- **原始转写:** `u∗(x) = C000.`
- **英文上下文:** and the energy identity, perature u(t, x) converges to the constant distribution Propagation of heat in an insulated body corresponds to the choice of the Neumann boundary conditions, in
- **转写说明:** clean mathematical typography

### F22. mathematical-expression · PDF p.240 · `high`

$$
u^{2}(t, x) dx + 2
$$

- **原始转写:** `u2(t, x) dx + 2`
- **英文上下文:** t |∇u(s, x)|2dx ds Ω
- **转写说明:** clean mathematical typography

### F23. mathematical-expression · PDF p.240 · `high`

$$
|\nabla u(s, x)|^{2}dx ds
$$

- **原始转写:** `|∇u(s, x)|2dx ds`
- **英文上下文:** Ω t u2(t, x) dx + 2
- **转写说明:** clean mathematical typography

### F24. mathematical-expression · PDF p.240 · `high`

$$
u^{2}(0, x) dx.
$$

- **原始转写:** `u2(0, x) dx.`
- **英文上下文:** Ω =
- **转写说明:** clean mathematical typography

### F25. inequality · PDF p.240 · `high`

$$
t > 0.
$$

- **原始转写:** `t > 0.`
- **英文上下文:** obtained if one replaces the Laplacian by a more general linear, self-adjoint [III.50 §3.2], nonnegative hamiltonian [III.35] H with a discrete set of eigenvalues The second fundamental principle of the heat equa-
- **转写说明:** clean mathematical typography

### F26. inequality · PDF p.240 · `high`

$$
u(t,_{x \in \Omega, 0 \le t \le T} x)
$$

- **原始转写:** `x∈Ω, 0⩽t⩽Tu(t, x)`
- **英文上下文:** λn and corresponding eigenfunctions ψn. That is, one considers the heat flow ∂ ∂t u + Hu = 0.
- **转写说明:** clean mathematical typography

### F27. equation-or-identity · PDF p.240 · `high`

$$
\partial t u + Hu = 0.
$$

- **原始转写:** `∂t u + Hu = 0.`
- **英文上下文:** x∈Ω, 0⩽t⩽Tu(t, x) ∂ The solution u(t) is given by the formula u(t) = which tells us the familiar fact that the hottest spot in
- **转写说明:** clean mathematical typography

### F28. inequality · PDF p.240 · `high`

$$
u(0, x),_{x \in \partial \Omega, 0 \le t \le T} u(t, x)
$$

- **原始转写:** `u(0, x),x∈∂Ω, 0⩽t⩽Tu(t, x)`
- **英文上下文:** ⩽max max,
- **转写说明:** clean mathematical typography

### F29. equation-or-identity · PDF p.240 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
u(t) =
```

- **原始转写:** `u(t) =`
- **英文上下文:** The solution u(t) is given by the formula u(t) =
- **转写说明:** expression appears truncated

### F30. mathematical-expression · PDF p.240 · `high`

$$
u_{0}^{- tH}
$$

- **原始转写:** `-tHu0`
- **英文上下文:** e-tHu0, where e-tHis the heat semigroup generated
- **转写说明:** clean mathematical typography

### F31. equation-or-identity · PDF p.240 · `high`

$$
u(t, x) =_{n = 0}^{- \lambda n t} C_{n}\psi _{n}(x).
$$

- **原始转写:** `u(t, x) =n=0-λntCnψn(x).`
- **英文上下文:** \sum Finally, the diffusive properties of the heat equa- ∞ n=0Cnψn. (The exis-
- **转写说明:** clean mathematical typography

### F32. mathematical-expression · PDF p.241 · `medium`

$$
n/2
$$

- **原始转写:** `n/2`
- **英文上下文:** nonnegative solutions u. It tells us that t1 u(t2, x2) e-|x2-x1|2/4(t2-t1)
- **转写说明:** fragment, residual prose, or long multi-line expression

### F33. mathematical-expression · PDF p.241 · `high`

$$
u(t_{2}, x_{2})
$$

- **原始转写:** `u(t2, x2)`
- **英文上下文:** t1 n/2 e-|x2-x1|2/4(t2-t1) u(t1, x1)⩾
- **转写说明:** clean mathematical typography

### F34. mathematical-expression · PDF p.241 · `high`

$$
-|x_{2}-x_{1}|^{2}/4(t_{2}-t_{1})
$$

- **原始转写:** `-|x2-x1|2/4(t2-t1)`
- **英文上下文:** n/2 u(t2, x2) u(t1, x1)⩾ t2
- **转写说明:** clean mathematical typography

### F35. inequality · PDF p.241 · `high`

$$
u(t_{1}, x_{1})\ge
$$

- **原始转写:** `u(t1, x1)⩾`
- **英文上下文:** u(t2, x2) e-|x2-x1|2/4(t2-t1) t2 when t2 > t1. This tells us that if the temperature at x1
- **转写说明:** clean mathematical typography

### F36. mathematical-expression · PDF p.241 · `high`

$$
a_{ij} (x) \partial
$$

- **原始转写:** `aij(x) ∂`
- **英文上下文:** ∂ ∂t u - u
- **转写说明:** clean mathematical typography

### F37. mathematical-expression · PDF p.241 · `medium`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
\partial t u -
```

- **原始转写:** `∂t u -`
- **英文上下文:** ∂ aij(x) ∂ u = 0,
- **转写说明:** fragment, residual prose, or long multi-line expression

### F38. equation-or-identity · PDF p.241 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
= 0,
```

- **原始转写:** `= 0,`
- **英文上下文:** ∂t u - u ∂xi ∂xj
- **转写说明:** clean mathematical typography

### F39. mathematical-expression · PDF p.241 · `high`

$$
\partial x_{i} \partial x_{j}
$$

- **原始转写:** `∂xi∂xj`
- **英文上下文:** u = 0, i,j=1 where all that is assumed of the coefficients aij is that
- **转写说明:** clean mathematical typography

### F40. inequality · PDF p.241 · `high`

$$
t_{2} > t_{1}
$$

- **原始转写:** `t2 > t1`
- **英文上下文:** when t2 > t1. This tells us that if the temperature at x1
- **转写说明:** clean mathematical typography

### F41. equation-or-identity · PDF p.241 · `high`

$$
i,j=1
$$

- **原始转写:** `i,j=1`
- **英文上下文:** ∂xi ∂xj where all that is assumed of the coefficients aij is that they are bounded and that they satisfy the ellipticity
- **转写说明:** clean mathematical typography

### F42. inequality · PDF p.241 · `high`

$$
a_{i,j ij} \xi ^{i}\xi ^{j} \le \Lambda |\xi |^{2}
$$

- **原始转写:** `i,jaijξiξj ⩽Λ|ξ|2`
- **英文上下文:** they are bounded and that they satisfy the ellipticity condition λ|ξ|2⩽ look at the equations in “nondivergence form”: n
- **转写说明:** clean mathematical typography

### F43. inequality · PDF p.241 · `high`

$$
\lambda |\xi |^{2} \le
$$

- **原始转写:** `λ|ξ|2⩽`
- **英文上下文:** where all that is assumed of the coefficients aij is that they are bounded and that they satisfy the ellipticity i,jaijξiξj ⩽Λ|ξ|2. One can even look at the equations in “nondivergence form”:
- **转写说明:** clean mathematical typography

### F44. mathematical-expression · PDF p.241 · `high`

$$
\partial t u - a_{ij} (x) \partial
$$

- **原始转写:** `∂t u -aij(x) ∂`
- **英文上下文:** \sum ∂ u = 0. ∂xi
- **转写说明:** clean mathematical typography

### F45. equation-or-identity · PDF p.241 · `high`

$$
\partial x_{i}\partial x_{j}u = 0.
$$

- **原始转写:** `∂xi∂xju = 0.`
- **英文上下文:** ∂ ∂t u - i,j=1 Here, the connection between the heat equation and the
- **转写说明:** clean mathematical typography

### F46. mathematical-expression · PDF p.241 · `high`

$$
(4\pi t)^{n/ 2} e^{-| x - y | 2 / 4 t}.
$$

- **原始转写:** `(4πt)n/2 e-|x-y|2/4t.`
- **英文上下文:** important object in the study of the heat equation, called the heat kernel: p(t, x, y) = One of its many uses is that it allows one to construct
- **转写说明:** clean mathematical typography

### F47. equation-or-identity · PDF p.241 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
p(t, x, y) =
```

- **原始转写:** `p(t, x, y) =`
- **英文上下文:** called the heat kernel: (4πt)n/2 e-|x-y|2/4t. One of its many uses is that it allows one to construct solutions of the heat equation in the whole of space
- **转写说明:** expression appears truncated

### F48. equation-or-identity · PDF p.241 · `high`

$$
u(t, x) =_{\mathbb{R} n} p(t, x, y)u_{0}(y) dy.
$$

- **原始转写:** `u(t, x) =Rn p(t, x, y)u0(y) dy.`
- **英文上下文:** solutions of the heat equation in the whole of space (that is, in Rn) from initial data u0, by the formula It also shows that after a time t initial point disturbances become distributed in a ball of radius
- **转写说明:** clean mathematical typography

### F49. equation-or-identity · PDF p.241 · `high`

$$
\partial t u -\Delta _{M} u = 0.
$$

- **原始转写:** `∂t u -ΔMu = 0.`
- **英文上下文:** for M is ∂ If the Riemannian metric is g, then in local coordinates ΔM takes the form
- **转写说明:** clean mathematical typography

### F50. mathematical-expression · PDF p.241 · `high`

$$
g^{ij} (x) g(x) \partial
$$

- **原始转写:** `gij(x) g(x) ∂`
- **英文上下文:** \sum ∂ \int.
- **转写说明:** clean mathematical typography

### F51. equation-or-identity · PDF p.241 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
\Delta _{M} =
```

- **原始转写:** `ΔM =`
- **英文上下文:** \int. ∂xi ∂xj
- **转写说明:** expression appears truncated

### F52. mathematical-expression · PDF p.241 · `high`

$$
\partial x_{j}
$$

- **原始转写:** `∂xj`
- **英文上下文:** ΔM = ∂xi det g(x) i,j=1
- **转写说明:** clean mathematical typography

### F53. mathematical-expression · PDF p.241 · `high`

$$
\partial x_{i}
$$

- **原始转写:** `∂xi`
- **英文上下文:**. ΔM = ∂xj det g(x)
- **转写说明:** clean mathematical typography

### F54. inequality · PDF p.241 · `high`

$$
g(x)_{i,j = 1}
$$

- **原始转写:** `g(x)i,j=1`
- **英文上下文:** ∂xi ∂xj In this case, a version of the Harnack inequality holds for the heat equation on a manifold that has ricci cur-
- **转写说明:** clean mathematical typography

### F55. mathematical-expression · PDF p.241 · `medium`

$$
p(t, x, y)
$$

- **原始转写:** `p(t, x, y)`
- **英文上下文:** heat kernel p(t, x, y). For the n-dimensional Brownian
- **转写说明:** fragment, residual prose, or long multi-line expression

### F56. mathematical-expression · PDF p.241 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
)]_{t}
```

- **原始转写:** `t)]`
- **英文上下文:** 2Bx u(t, x) = E[u0(computed with the help of expectation value E is precisely the solution of the heat equation in Rnwith initial
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F57. equation-or-identity · PDF p.241 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
u(t, x) = E[u_{0}(
```

- **原始转写:** `u(t, x) = E[u0(`
- **英文上下文:** √ 2Bx t)] computed with the help of expectation value E is pre-
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F58. mathematical-expression · PDF p.241 · `high`

$$
\partial t \Phi -\Delta ^{N}
$$

- **原始转写:** `∂t Φ -ΔN`
- **英文上下文:** flows was the harmonic map flow ∂ MΦ = 0, which describes a deformation of the map Φ(t, ·)
- **转写说明:** clean mathematical typography

### F59. equation-or-identity · PDF p.241 · `high`

$$
\Phi _{M} = 0,
$$

- **原始转写:** `MΦ = 0,`
- **英文上下文:** ∂ ∂t Φ -ΔN which describes a deformation of the map Φ(t, ·) between two compact Riemannian manifolds M and N.
- **转写说明:** clean mathematical typography

### F60. mathematical-expression · PDF p.241 · `medium`

$$
\Phi (t, \cdot )
$$

- **原始转写:** `Φ(t, ·)`
- **英文上下文:** which describes a deformation of the map Φ(t, ·)
- **转写说明:** fragment, residual prose, or long multi-line expression

### F61. equation-or-identity · PDF p.241 · `high`

$$
u(t, x) = E
$$

- **原始转写:** `u(t, x) = E`
- **英文上下文:** t), - which connects Brownian motion with solutions of the
- **转写说明:** clean mathematical typography

### F62. mathematical-expression · PDF p.241 · `high`

$$
V(_{s} ) ds u_{0}(_{t} )
$$

- **原始转写:** `V(s) dsu0(t)`
- **英文上下文:** 2Bx exp, u(t, x) = E
- **转写说明:** clean mathematical typography

### F63. equation-or-identity · PDF p.241 · `high`

$$
E[U] =1 |dU|^{2}
$$

- **原始转写:** `E[U] =1|dU|2`
- **英文上下文:** structed by projecting ΔM onto the tangent space of N. This is a gradient flow associated with the energy N; M
- **转写说明:** clean mathematical typography

### F64. equation-or-identity · PDF p.241 · `high`

$$
\partial t u(t, x) -\Delta u(t, x) + V(x)u(t, x) = 0
$$

- **原始转写:** `∂t u(t, x) -Δu(t, x) + V(x)u(t, x) = 0`
- **英文上下文:** heat equation ∂ with initial data u0(x). The three fundamental principles of the heat equa-
- **转写说明:** clean mathematical typography

### F65. mathematical-expression · PDF p.241 · `high`

$$
u_{0}(x).
$$

- **原始转写:** `u0(x).`
- **英文上下文:** with initial data u0(x).
- **转写说明:** clean mathematical typography

### F66. equation-or-identity · PDF p.242 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
=^{- t\lambda i} \operatorname{tr} e^{- t \Delta M} =
```

- **原始转写:** `-tλi= tr e-tΔM=`
- **英文上下文:** ∞ \sum p(t, x, x) dx, M
- **转写说明:** expression appears truncated

### F67. mathematical-expression · PDF p.242 · `medium`

$$
p(t, x, x) dx,
$$

- **原始转写:** `p(t, x, x) dx,`
- **英文上下文:** \sum e-tλi= tr e-tΔM= M i=0
- **转写说明:** fragment, residual prose, or long multi-line expression

### F68. mathematical-expression · PDF p.242 · `high`

$$
\Phi (+\infty, \cdot )
$$

- **原始转写:** `Φ(+∞, ·)`
- **英文上下文:** map Φ(0, ·) to a harmonic map Φ(+∞, ·). The curva-
- **转写说明:** clean mathematical typography

### F69. mathematical-expression · PDF p.242 · `medium`

$$
\Phi (0, \cdot )
$$

- **原始转写:** `Φ(0, ·)`
- **英文上下文:** map Φ(0, ·) to a harmonic map Φ(+∞, ·). The curva-
- **转写说明:** fragment, residual prose, or long multi-line expression

### F70. equation-or-identity · PDF p.242 · `high`

$$
i=0
$$

- **原始转写:** `i=0`
- **英文上下文:** p(t, x, x) dx, M u(t, x) = p(t, x, y)u0(y) dy.
- **转写说明:** clean mathematical typography

### F71. equation-or-identity · PDF p.242 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
\partial u/\partial t -\Delta _{M} u = 0 with u(0, x) = u_{0}(x)
```

- **原始转写:** `∂u/∂t -ΔMu = 0 with u(0, x) = u0(x)`
- **英文上下文:** where p(t, x, y) is such that any solution of the heat ble for the crucial monotonicity properties of the harmonic map heat flow, which come to light through the given by the expression
- **转写说明:** clean mathematical typography

### F72. equation-or-identity · PDF p.242 · `high`

$$
u(t, x) = p(t, x, y)u_{0}(y) dy.
$$

- **原始转写:** `u(t, x) =p(t, x, y)u0(y) dy.`
- **英文上下文:** M i=0 χ(M) = 2π
- **转写说明:** clean mathematical typography

### F73. equation-or-identity · PDF p.242 · `high`

$$
\partial t g_{ij} = -2Ric_{ij} (g).
$$

- **原始转写:** `∂t gij = -2Ricij(g).`
- **英文上下文:** ∂ short-term asymptotics of the heat kernel p(t, x, y). The heat-flow approach to the proof of the index the- This is a quasilinear heat evolution of a family of met-
- **转写说明:** clean mathematical typography

### F74. mathematical-expression · PDF p.242 · `high`

$$
g_{ij} (t)
$$

- **原始转写:** `gij(t)`
- **英文上下文:** rics gij(t) on a given manifold M. In this case the
- **转写说明:** clean mathematical typography

### F75. equation-or-identity · PDF p.242 · `high`

$$
\chi (M) = 2\pi
$$

- **原始转写:** `χ(M) = 2π`
- **英文上下文:** p(t, x, y)u0(y) dy. M R,
- **转写说明:** clean mathematical typography

### F76. equation-or-identity · PDF p.242 · `high`

$$
\partial t u = \mu \Delta u + f(u, v),
$$

- **原始转写:** `∂t u = μΔu + f(u, v),`
- **英文上下文:** ∂ ∂t v = νΔv + g(u, v). III.37
- **转写说明:** clean mathematical typography

### F77. equation-or-identity · PDF p.242 · `high`

$$
\partial t v = \nu \Delta v + g(u, v).
$$

- **原始转写:** `∂t v = νΔv + g(u, v).`
- **英文上下文:** ∂ ∂t u = μΔu + f(u, v), III.37 These examples emphasize the long-term behavior of
- **转写说明:** clean mathematical typography

### F78. equation-or-identity · PDF p.242 · `high`

$$
v = (v_{1},..., v_{n}) \text{and} w = (w_{1},..., w_{n})
$$

- **原始转写:** `v = (v1,..., vn) and w = (w1,..., wn)`
- **英文上下文:** space of all real sequences of length n, as follows. If in the context of planar domains, is captured by Marc Kac’s well-known question, “Can one hear the shape of sequences, then their scalar product, denoted ⟨v, w⟩,
- **转写说明:** clean mathematical typography

### F79. mathematical-expression · PDF p.242 · `high`

$$
v_{1}w_{1} + v_{2}w_{2} + \cdot \cdot \cdot + v_{n}w_{n}
$$

- **原始转写:** `v1w1 + v2w2 + · · · + vnwn`
- **英文上下文:** sequences, then their scalar product, denoted ⟨v, w⟩, a drum?” For manifolds it begins with the Weyl formula ∞ \sum
- **转写说明:** clean mathematical typography

### F80. mathematical-expression · PDF p.242 · `medium`

$$
(3, 2, -1)
$$

- **原始转写:** `(3, 2, -1)`
- **英文上下文:** the scalar product of (3, 2, -1) and (1, 4, 4) is 3 × 1 +
- **转写说明:** fragment, residual prose, or long multi-line expression

### F81. mathematical-expression · PDF p.242 · `medium`

$$
(1, 4, 4)
$$

- **原始转写:** `(1, 4, 4)`
- **英文上下文:** the scalar product of (3, 2, -1) and (1, 4, 4) is 3 × 1 +
- **转写说明:** fragment, residual prose, or long multi-line expression

### F82. equation-or-identity · PDF p.242 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
=^{- t\lambda i}(4\pi t)_{n/ 2} (Vol(M) + O(t))
```

- **原始转写:** `-tλi=(4πt)n/2 (Vol(M) + O(t))`
- **英文上下文:** \sum the scalar product of (3, 2, -1) and (1, 4, 4) is 3 × 1 + 2 × 4 + (-1) × 4 = 7.) i=0
- **转写说明:** clean mathematical typography

### F83. equation-or-identity · PDF p.242 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
2 \times 4 + (-1) \times 4 = 7.)
```

- **原始转写:** `2 × 4 + (-1) × 4 = 7.)`
- **英文上下文:** e-tλi= (4πt)n/2 (Vol(M) + O(t)) i=0 ∞
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters


## 定理、命题与理论陈述

### T1. 猜想 · PDF p.239-242 · `high`

**中文导读：** 这是“热方程”条目中的猜想。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Its influence has subsequently been felt in many corners of mathematics: it provides explanations for such disparate phenomena as the formation of ice (the Stefan problem), the theory of incompressible viscous fluids (the navierstokes equation [III.23]), geometric flows (e.g., curve shortening, and the harmonic-map heat flow problem), brownian motion [IV.24], liquid filtration in porous media (the Hele-Shaw problem), index theorems (e.g., the Gauss-Bonnet-Chern formula), the price of stock options (the black-scholes formula [VII.9 §2]), and the topology of three-dimensional manifolds (the poincaré conjecture [V.25]).

### T2. 理论陈述 · PDF p.239-242 · `medium`

**中文导读：** 这是“热方程”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> The propagation of heat is based on a simple continuity principle.

### T3. 公式性陈述 · PDF p.239-242 · `medium`

**中文导读：** 这是“热方程”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> The solution u(t) is given by the formula u(t) = e - tH u 0, where e - tH is the heat semigroup generated by H, which also takes the more explicit form ∞ ∑ e - λ n t C n ψ n (x). u(t, x) = n = 0 Here the coefficients C n are the Fourier coefficients of u 0 relative to H : that is, they are the coefficients that ∞ arise when we write u 0 as a sum n = 0 C n ψ n.

### T4. 定理 · PDF p.239-242 · `high`

**中文导读：** 这是“热方程”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> (The existence of such a decomposition follows from the spectral theorem [III.50 §3.4] for self-adjoint operators.

### T5. 公式性陈述 · PDF p.239-242 · `medium`

**中文导读：** 这是“热方程”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> To derive an energy identity, one multiplies the heat equation by a certain quantity, which may depend on the given solution, and integrates by parts.

### T6. 公式性陈述 · PDF p.239-242 · `medium`

**中文导读：** 这是“热方程”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> The simplest two identities of this type are the conservation of total heat of an insulated body, d u(t, x) d x = 0, d t Ω and the energy identity, t |∇ u(s, x) | 2 d x d s u 2 (t, x) d x + 2 Ω Ω u 2 (0, x) d x. = Ω The second identity already captures a fundamental smoothing property of the heat equation: since all three integrands are nonnegative and the first and third integrals are finite, the average of the mean-square gradient of u is finite, even if the initial mean-square gradient is infinite, and it even decreases to zero with t.

### T7. 理论陈述 · PDF p.239-242 · `medium`

**中文导读：** 这是“热方程”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> The second fundamental principle of the heat equation is the global maximum principle x ∈ Ω, 0 ⩽ t ⩽ T u(t, x) max ⩽ max u(0, x), x ∈ ∂Ω, 0 ⩽ t ⩽ T u(t, x) max, which tells us the familiar fact that the hottest spot in the body, over all time, is either on its boundary or in the initial distribution.

### T8. 公式性陈述 · PDF p.239-242 · `medium`

**中文导读：** 这是“热方程”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> This form of the Harnack inequality features a very important object in the study of the heat equation, called the heat kernel : (4 πt) n/ 2 e -| x - y | 2 / 4 t. p(t, x, y) = One of its many uses is that it allows one to construct solutions of the heat equation in the whole of space (that is, in R n) from initial data u 0, by the formula u(t, x) = R n p(t, x, y)u 0 (y) d y.

### T9. 理论陈述 · PDF p.239-242 · `medium`

**中文导读：** 这是“热方程”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> It also shows that after a time t initial point disturbances become distributed in a ball of radius around the point of the original disturbance.

### T10. 公式性陈述 · PDF p.239-242 · `medium`

**中文导读：** 这是“热方程”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Among the most profitable applications of this relationship is the Feynman-Kac formula t √ √ 2 B x exp V(s) d s u 0 (u(t, x) = E - which connects Brownian motion with solutions of the heat equation ∂ ∂t u(t, x) - Δ u(t, x) + V(x)u(t, x) = 0 with initial data u 0 (x).

### T11. 理论陈述 · PDF p.239-242 · `medium`

**中文导读：** 这是“热方程”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Under the assumption that the sectional curvature of N is nonpositive, it can be shown that the harmonic map heat flow is regular and converges, as t →+∞, to a harmonic map between M and N, which is a critical III.37.

### T12. 理论陈述 · PDF p.239-242 · `medium`

**中文导读：** 这是“热方程”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> An even more spectacular application of a deformation principle of this kind appears in the threedimensional ricci flow [III.78] ∂ ∂t g ij = - 2Ric ij (g).

### T13. 猜想 · PDF p.239-242 · `high`

**中文导读：** 这是“热方程”条目中的猜想。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> This analysis shows in particular that any three-dimensional simply connected manifold is diffeomorphic to a threedimensional sphere, which gives the proof of the Poincaré conjecture.

### T14. 公式性陈述 · PDF p.239-242 · `medium`

**中文导读：** 这是“热方程”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> The former aspect, in the context of planar domains, is captured by Marc Kac’s well-known question, “Can one hear the shape of a drum?” For manifolds it begins with the Weyl formula ∞ ∑ e - tλ i = (4 πt) n/ 2 (Vol (M) + O(t)) i = 0 as t tends to 0.

### T15. 公式性陈述 · PDF p.239-242 · `medium`

**中文导读：** 这是“热方程”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> The left-hand side of the identity is the trace of the heat kernel of Δ M.

### T16. 公式性陈述 · PDF p.239-242 · `medium`

**中文导读：** 这是“热方程”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> M The right-hand side of the Weyl identity reflects the short-term asymptotics of the heat kernel p(t, x, y).

### T17. 定理 · PDF p.239-242 · `medium`

**中文导读：** 这是“热方程”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> The heat-flow approach to the proof of the index theorems can be viewed as a refinement of both sides of the Weyl identity.

### T18. 公式性陈述 · PDF p.239-242 · `medium`

**中文导读：** 这是“热方程”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> The simplest example of this kind is the Gauss-Bonnet formula χ(M) = 2 π R, M which connects the Euler characteristic of a two-dimensional manifold M and the integral of its scalar curvature.

### T19. 定理 · PDF p.239-242 · `high`

**中文导读：** 这是“热方程”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> A proof of a general atiyah-singer index theorem [V.2] involves heat flows associated with an operator given by the square of a Dirac operator.


## 数学概念清单

- **Igor Rodnianski — Igor Rodnianski** · PDF p.239
- **Stefan 问题 — Stefan problem** · PDF p.239
- **Hele-Shaw 问题 — Hele-Shaw problem** · PDF p.239
- **Gauss-Bonnet-Chern 公式 — Gauss-Bonnet-Chern formula** · PDF p.239
- **初始分布 — initial distribution** · PDF p.240
- **boundary conditions — boundary conditions** · PDF p.240
- **能量 iden — energy iden-** · PDF p.240
- **tities — tities** · PDF p.240
- **conservation — conservation of** · PDF p.240
- **total heat — total heat** · PDF p.240
- **Neumann — Neumann** · PDF p.240
- **every — every** · PDF p.240
- **整体 maximum 原理 — global maximum principle** · PDF p.240
- **heat semigroup — heat semigroup** · PDF p.240
- **Harnack inequality — Harnack inequality** · PDF p.240
- **heat kernel — heat kernel** · PDF p.241
- **parabolic 标度 — parabolic scaling** · PDF p.241
- **Feynman-Kac — Feynman-Kac** · PDF p.241
- **公式 — formula** · PDF p.241
- **ellipticity — ellipticity** · PDF p.241
- **condition — condition** · PDF p.241
- **Laplace-Beltrami 算子 — Laplace-Beltrami operator** · PDF p.241
- **harmonic 映射 flow — harmonic map flow** · PDF p.241
- **gradient flow — gradient flow** · PDF p.241
- **sectional 曲率 — sectional curvature** · PDF p.241
- **monotonicity — monotonicity** · PDF p.242
- **quasilinear — quasilinear** · PDF p.242
- **Gauss-Bonnet 公式 — Gauss-Bonnet formula** · PDF p.242
- **reaction-diffusion sys — reaction-diffusion sys-** · PDF p.242
- **tems — tems** · PDF p.242
- **Hodge Laplacian — Hodge Laplacian** · PDF p.242
- **morphogenesis — morphogenesis** · PDF p.242
- **Dirac 算子 — Dirac operator** · PDF p.242
- **inner product 空间 — inner product space** · PDF p.242
- **index 定理 — index theorems** · PDF p.242
- **Weyl 公式 — Weyl formula** · PDF p.242

## 展开的原书交叉引用

### R1. 里奇流 (III.78)

- **对应英文:** Ricci Flow
- **图谱节点:** `concept-ricci-flow`
- **出现次数:** 2
- **证据 PDF 页:** 241, 242
> 原文在 PDF 第 241 页显式引用“里奇流（III.78）”。
> 原文在 PDF 第 242 页显式引用“里奇流（III.78）”。

### R2. Eigenvalues and Eigenvectors (I.3 §4.3)

- **对应英文:** Eigenvalues and Eigenvectors
- **图谱节点:** `section-article-i-3-some-fundamental-mathematical-definitions-4-3-eigenvalues-and-eigenvectors-49008f3`
- **出现次数:** 1
- **证据 PDF 页:** 240
> 原文在 PDF 第 240 页显式引用“Eigenvalues and Eigenvectors（I.3 §4.3）”。

### R3. Riemannian Metrics (I.3 §6.10)

- **对应英文:** Riemannian Metrics
- **图谱节点:** `section-article-i-3-some-fundamental-mathematical-definitions-6-10-riemannian-metrics-47fe301`
- **出现次数:** 1
- **证据 PDF 页:** 241
> 原文在 PDF 第 241 页显式引用“Riemannian Metrics（I.3 §6.10）”。

### R4. 欧拉方程与纳维-斯托克斯方程 (III.23)

- **对应英文:** The Euler and Navier-Stokes Equations
- **图谱节点:** `concept-navier-stokes`
- **出现次数:** 1
- **证据 PDF 页:** 239
> 原文在 PDF 第 239 页显式引用“欧拉方程与纳维-斯托克斯方程（III.23）”。

### R5. 傅里叶变换 (III.27)

- **对应英文:** The Fourier Transform
- **图谱节点:** `concept-fourier-transform`
- **出现次数:** 1
- **证据 PDF 页:** 239
> 原文在 PDF 第 239 页显式引用“傅里叶变换（III.27）”。

### R6. 哈密顿量 (III.35)

- **对应英文:** Hamiltonians
- **图谱节点:** `concept-hamiltonians`
- **出现次数:** 1
- **证据 PDF 页:** 240
> 原文在 PDF 第 240 页显式引用“哈密顿量（III.35）”。

### R7. Hermitian and Self-Adjoint Maps (III.50 §3.2)

- **对应英文:** Hermitian and Self-Adjoint Maps
- **图谱节点:** `section-concept-linear-operators-3-2-hermitian-and-self-adjoint-maps-9c21180`
- **出现次数:** 1
- **证据 PDF 页:** 240
> 原文在 PDF 第 240 页显式引用“Hermitian and Self-Adjoint Maps（III.50 §3.2）”。

### R8. The Spectral Theorem (III.50 §3.4)

- **对应英文:** The Spectral Theorem
- **图谱节点:** `section-concept-linear-operators-3-4-the-spectral-theorem-5c0d472`
- **出现次数:** 1
- **证据 PDF 页:** 240
> 原文在 PDF 第 240 页显式引用“The Spectral Theorem（III.50 §3.4）”。

### R9. 变分方法 (III.94)

- **对应英文:** Variational Methods
- **图谱节点:** `concept-variational-methods`
- **出现次数:** 1
- **证据 PDF 页:** 241
> 原文在 PDF 第 241 页显式引用“变分方法（III.94）”。

### R10. 随机过程 (IV.24)

- **对应英文:** Stochastic Processes
- **图谱节点:** `field-stochastic-processes`
- **出现次数:** 1
- **证据 PDF 页:** 239
> 原文在 PDF 第 239 页显式引用“随机过程（IV.24）”。

### R11. 阿蒂亚-辛格指标定理 (V.2)

- **对应英文:** The Atiyah-Singer Index Theorem
- **图谱节点:** `result-atiyah-singer`
- **出现次数:** 1
- **证据 PDF 页:** 242
> 原文在 PDF 第 242 页显式引用“阿蒂亚-辛格指标定理（V.2）”。

### R12. 庞加莱猜想 (V.25)

- **对应英文:** The Poincaré Conjecture
- **图谱节点:** `result-poincare`
- **出现次数:** 1
- **证据 PDF 页:** 239
> 原文在 PDF 第 239 页显式引用“庞加莱猜想（V.25）”。

### R13. Derivatives Pricing (VII.9 §2)

- **对应英文:** Derivatives Pricing
- **图谱节点:** `section-application-finance-2-derivatives-pricing-1553829`
- **出现次数:** 1
- **证据 PDF 页:** 239
> 原文在 PDF 第 239 页显式引用“Derivatives Pricing（VII.9 §2）”。


## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
