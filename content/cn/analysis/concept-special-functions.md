---
id: concept-special-functions
lang: cn
name: 特殊函数
name_other: Special Functions
name_cn: 特殊函数
name_en: Special Functions
kind: concept
kind_label: 数学概念
branch: analysis
branch_name: 分析
summary: 由微分方程、积分或级数定义并在多领域反复出现的函数族。
summary_cn: 由微分方程、积分或级数定义并在多领域反复出现的函数族。
summary_en: Special Functions is presented as a central concept associated with Analysis. The knowledge card records its mathematical
  role, motivating questions, representative structure, and links to neighboring topics.
intuition: ''
objects:
- T. W. Körner
- logarithm
- 现代分析的Course
- Handbook
- 数学函数
- Legendre 多项式
- Rodriguez’s 公式
- Sturm-Liouville equa
- tion
- Legendre’s 方程
- doubly periodic
- 椭圆函数
- Gaussian
- 正态
- Chebyshev 多项式
- error 函数
- P L L th Legendre 多项式
key_ideas: []
questions:
- 极限是否存在？
- 误差能否被控制？
section: III.85
book_page: 290
book_page_end: 294
pdf_page: 313
pdf_page_end: 317
author: T. W. Körner
status: null
status_cn: null
status_en: null
level: 2
value: 3.2
color: '#fb7185'
keywords:
- 特殊函数
- Special Functions
- III.85
- 分析
- Analysis
- T. W. Körner
- logarithm
- 现代分析的Course
- Handbook
- 数学函数
- Legendre 多项式
- Rodriguez’s 公式
- Sturm-Liouville equa
- tion
- Legendre’s 方程
- doubly periodic
- 椭圆函数
- Gaussian
- 正态
- Chebyshev 多项式
- error 函数
- P L L th Legendre 多项式
source_synopsis_en: Special Functions is presented as a central concept associated with Analysis. The knowledge card records
  its mathematical role, motivating questions, representative structure, and links to neighboring topics.
outline: []
parent: null
parent_article: null
content_status: deep-source-theory-card
translation_quality: curated
source_kind: null
source_sha256: 049ef2d9d745e7ec3a33146a2da2e794abb5725b95a4b3b7084a7173f8f41111
source_character_count: null
content_path: cn/analysis/concept-special-functions.md
relations:
- target: branch-analysis
  type: belongs_to
  label: 归属
  note: 特殊函数在本图中主要归入分析。
  directed: true
  weight: 0.55
  hidden: true
  layer: curated
- target: concept-exp-log
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“特殊函数”显式引用“指数函数与对数函数（III.25）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 316
  count: 1
  evidence_en:
  - nomials, trigonometric functions, and exponential functions [III.25]). We have been able to look at only a few properties
- target: concept-gamma-function
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“特殊函数”显式引用“伽马函数（III.31）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 313
  count: 1
  evidence_en:
  - At a more advanced level, integration by parts shows that the gamma function [III.31] (introduced by euler [VI.19])
- target: section-article-i-3-some-fundamental-mathematical-definitions-5-5-integration-9b3e904
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“特殊函数”显式引用“Integration（I.3 §5.5）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 313
  count: 1
  evidence_en:
  - However, the fundamental theorem of calculus [I.3 §5.5] tells us that equation (1) does indeed have a solution, namely
- target: section-article-i-3-some-fundamental-mathematical-definitions-5-4-partial-differential-equations-ae45c9a
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“特殊函数”显式引用“偏微分方程（I.3 §5.4）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 314
  count: 1
  evidence_en:
  - potential ψ of Earth by looking at solutions of laplace’s equation [I.3 §5.4] Δ ψ = 0. Since Earth is an oblate spheroid
    that is nearly spherical, we use spher-
- target: field-stochastic-processes
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“特殊函数”显式引用“随机过程（IV.24）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 316
  count: 1
  evidence_en:
  - ity and the study of diffusion processes (see [III.71 §5] and [IV.24]). The partial differential equation ∂ 2 φ
- target: section-concept-probability-distributions-5-the-normal-distribution-and-the-central-limit-th-f28336a
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“特殊函数”显式引用“The Normal Distribution and the Central Limit Theorem（III.71 §5）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 316
  count: 1
  evidence_en:
  - Gaussian or normal function and appears in probability and the study of diffusion processes (see [III.71 §5] and [IV.24]).
    The partial differential equation
- target: concept-trigonometric-functions
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“特殊函数”显式引用“三角函数（III.92）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 316
  count: 1
  evidence_en:
  - that parallels that of the trigonometric functions [III.92]. The function E(x) = ( 2 π) - 1 / 2 e - x 2 / 2 is called
    the
math_content_version: 0.5.0
source_catalog_id: concept-special-functions
definition_count: 5
theory_statement_count: 10
formula_count: 128
concept_marker_count: 17
expanded_reference_count: 7
formula_confidence:
  high: 88
  low: 29
  medium: 11
---

# 特殊函数

> English: **Special Functions**

## 概览

由微分方程、积分或级数定义并在多领域反复出现的函数族。

## 知识地图坐标

- 类型：**数学概念**
- 分支：**分析**
- 原书位置：**III.85**
- 书中页码：**290**
- PDF 页码：**313**
- 作者：**T. W. Körner**

## 核心问题

- 极限是否存在？
- 误差能否被控制？

## 直接联系

- **归属** → **分析**：特殊函数在本图中主要归入分析。
- **书内交叉引用** → **指数函数与对数函数**：原书在“特殊函数”中显式指向“指数函数与对数函数”（聚合 1 次）。
- **书内交叉引用** → **伽马函数**：原书在“特殊函数”中显式指向“伽马函数”（聚合 1 次）。
- **书内交叉引用** → **积分**：原书在“特殊函数”中显式指向“积分”（聚合 1 次）。
- **书内交叉引用** → **偏微分方程**：原书在“特殊函数”中显式指向“偏微分方程”（聚合 1 次）。
- **书内交叉引用** → **随机过程**：原书在“特殊函数”中显式指向“随机过程”（聚合 1 次）。
- **书内交叉引用** → **正态分布与中心极限定理**：原书在“特殊函数”中显式指向“正态分布与中心极限定理”（聚合 1 次）。
- **书内交叉引用** → **三角函数**：原书在“特殊函数”中显式指向“三角函数”（聚合 1 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# 特殊函数：完整数学理论卡

> English: **Special Functions**

## 来源与覆盖

- **原书位置:** III.85
- **数学分支:** analysis
- **定义陈述:** 5
- **理论陈述:** 10
- **公式:** 128
- **概念标记:** 17
- **显式引用:** 7

## 严谨定义与定义性陈述

### D1. P L L th Legendre 多项式

- **英文术语:** P l the l th Legendre polynomial
- **证据位置:** PDF p.313-317; confidence `medium`

**中文结构化表述：** “P L L th Legendre 多项式”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> We call P l the l th Legendre polynomial.

### D2. Legendre’s 方程

- **英文术语:** Legendre’s equation
- **证据位置:** PDF p.313-317; confidence `medium`

**中文结构化表述：** “Legendre’s 方程”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> The reader is invited to verify that, if we define Q n inductively by setting Q 0 (x) = 1 and Q 1 (x) = x, and using the “three-term recurrence relation” (n + 1)Q n + 1 (x) - (2 n + 1)xQ n (x) + nQ n - 1 (x) = 0, then Q n (1) = 1 and Q n is a polynomial that satisfies Legendre’s equation (5) (with l = n), from which it follows that Q n is the Legendre polynomial of degree n.

### D3. tion

- **英文术语:** tion
- **证据位置:** PDF p.313-317; confidence `medium`

**中文结构化表述：** “tion”的严格含义由下列英文陈述给出。

**原文严谨表述：**

> Then, if we write Q(x) = (x - α 1)(x - α 2) · · · (x - α m), we know that P(x)Q(x) does not change sign on [- 1, 1] and so P n (x)Q(x) d x ≠ 0. - 1 By equation (8) this means that the degree m of Q is at least n and so (since a polynomial of degree n can have at most n zeros) P n must have exactly n distinct zeros and they must all lie in the interval [- 1, 1]. gauss [VI.26] made use of these facts to obtain a powerful method of numerical integration.

### D4. 椭圆函数

- **英文术语:** elliptic functions
- **证据位置:** PDF p.313-317; confidence `medium`

**中文结构化表述：** “椭圆函数”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> Functions like F are called elliptic functions and have a theory that parallels that of the trigonometric functions [III.92].

### D5. Gaussian

- **英文术语:** Gaussian
- **证据位置:** PDF p.313-317; confidence `high`

**中文结构化表述：** 原文将该对象命名为“Gaussian”；严格条件见英文陈述。

**原文严谨表述：**

> The function E(x) = (2 π) - 1 / 2 e - x 2 / 2 is called the Gaussian or normal function and appears in probability and the study of diffusion processes (see [III.71 §5] and [IV.24]).


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. equation-or-identity · PDF p.313 · `high`

$$
f^{\\text{prime}}(x) = 1/x
$$

- **原始转写:** `f′(x) = 1/x`
- **英文上下文:** III. Mathematical Concepts solve the differential equation (1) for all x > 0, subject to the condition f(1) = 0.
- **转写说明:** clean mathematical typography

### F2. equation-or-identity · PDF p.313 · `high`

$$
f(1) = 0.
$$

- **原始转写:** `f(1) = 0.`
- **英文上下文:** for all x > 0, subject to the condition f(1) = 0.
- **转写说明:** clean mathematical typography

### F3. equation-or-identity · PDF p.313 · `high`

$$
f(x) = P(x)/Q(x), \text{where} P \text{and} Q
$$

- **原始转写:** `f(x) = P(x)/Q(x), where P and Q`
- **英文上下文:** (1) for all x > 0, subject to the condition f(1) = 0. polynomials with no common factors, then we find that x(Q(x)P′(x) -P(x)Q′(x)) = Q(x)2.
- **转写说明:** clean mathematical typography

### F4. equation-or-identity · PDF p.313 · `high`

$$
x(Q(x)P^{\\text{prime}}(x) -P(x)Q^{\\text{prime}}(x)) = Q(x)^{2}.
$$

- **原始转写:** `x(Q(x)P′(x) -P(x)Q′(x)) = Q(x)2.`
- **英文上下文:** If we try f(x) = P(x)/Q(x), where P and Q are polynomials with no common factors, then we find that By comparing coefficients we can show that Q(0) = P(0) = 0, which shows that, contrary to our assump-
- **转写说明:** clean mathematical typography

### F5. equation-or-identity · PDF p.313 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
Q(0) =
```

- **原始转写:** `Q(0) =`
- **英文上下文:** By comparing coefficients we can show that Q(0) =
- **转写说明:** expression appears truncated

### F6. equation-or-identity · PDF p.313 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
P(0) =
```

- **原始转写:** `P(0) =`
- **英文上下文:** P(0) = 0, which shows that, contrary to our assump-
- **转写说明:** expression appears truncated

### F7. equation-or-identity · PDF p.313 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
F(x) =
```

- **原始转写:** `F(x) =`
- **英文上下文:** x tdt. Further study shows that the function F has many useful properties. For example, using the substitution
- **转写说明:** expression appears truncated

### F8. equation-or-identity · PDF p.313 · `high`

$$
u = t/a
$$

- **原始转写:** `u = t/a`
- **英文上下文:** Further study shows that the function F has many useful properties. For example, using the substitution ab a
- **转写说明:** clean mathematical typography

### F9. mathematical-expression · PDF p.313 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
tdt +
```

- **原始转写:** `tdt +`
- **英文上下文:** ab a tdt F(ab) =
- **转写说明:** expression appears truncated

### F10. equation-or-identity · PDF p.313 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
F(ab) =
```

- **原始转写:** `F(ab) =`
- **英文上下文:** tdt + tdt a
- **转写说明:** expression appears truncated

### F11. equation-or-identity · PDF p.313 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
= F(a)t +dt F(b), +
```

- **原始转写:** `= F(a)t +dt F(b), +`
- **英文上下文:** a b and, using the formula for differentiating an inverse function, we find that F-1is the solution of the differ-
- **转写说明:** expression appears truncated

### F12. equation-or-identity · PDF p.313 · `high`

$$
g^{\\text{prime}}(x) = g(x).
$$

- **原始转写:** `g′(x) = g(x).`
- **英文上下文:** function, we find that F-1is the solution of the differential equation We therefore give the function a name (the logarithm) and add it to our list of standard functions.
- **转写说明:** clean mathematical typography

### F13. definition · PDF p.313 · `high`

$$
Γ (x) = t^{x - 1} e^{- t} dt,
$$

- **原始转写:** `Γ (x) =tx-1e-tdt,`
- **英文上下文:** [VI.19]) ∞ defined for all x > 0, has the property that Γ (x) = (x -1)Γ (x -1)
- **转写说明:** clean mathematical typography

### F14. definition · PDF p.313 · `high`

$$
Γ (x) = (x -1)Γ (x -1)
$$

- **原始转写:** `Γ (x) = (x -1)Γ (x -1)`
- **英文上下文:** Γ (x) = defined for all x > 0, has the property that for all x > 1, and therefore Γ (n) = (n -1)! for all integers n ⩾1 (since Γ (1) = 1). As one might expect
- **转写说明:** clean mathematical typography

### F15. equation-or-identity · PDF p.313 · `high`

$$
Γ (n) = (n -1)
$$

- **原始转写:** `Γ (n) = (n -1)`
- **英文上下文:** for all x > 1, and therefore Γ (n) = (n -1)! for all
- **转写说明:** clean mathematical typography

### F16. equation-or-identity · PDF p.313 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
Γ (1) =
```

- **原始转写:** `Γ (1) =`
- **英文上下文:** integers n ⩾1 (since Γ (1) = 1). As one might expect
- **转写说明:** expression appears truncated

### F17. equation-or-identity · PDF p.314 · `high`

$$
\frac{\infty}{j}_{= 0} a_{j}x^{j},
$$

- **原始转写:** `∞j=0ajxj,`
- **英文上下文:** (1 -x2)y′′(x) -2xy′(x) + l(l + 1)y(x) = 0. (5) ∞ \sum
- **转写说明:** clean mathematical typography

### F18. equation-or-identity · PDF p.314 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
P_{l}(1) =
```

- **原始转写:** `Pl(1) =`
- **英文上下文:** such that Pl(1) = 1. We call Pl the lth Legendre polyno-
- **转写说明:** expression appears truncated

### F19. mathematical-expression · PDF p.314 · `high`

$$
P_{n}(\cos \theta )
$$

- **原始转写:** `Pn(cos θ)`
- **英文上下文:** ∞ \sum ψ(r, θ) = An
- **转写说明:** clean mathematical typography

### F20. equation-or-identity · PDF p.314 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
\psi (r, \theta ) =
```

- **原始转写:** `ψ(r, θ) =`
- **英文上下文:** \sum Pn(cos θ) An.
- **转写说明:** expression appears truncated

### F21. equation-or-identity · PDF p.314 · `high`

$$
r_{n = 0}^{n + 1}
$$

- **原始转写:** `n=0rn+1`
- **英文上下文:** An. (x2-1)v′ n(x) = 2nxv(x).
- **转写说明:** clean mathematical typography

### F22. mathematical-expression · PDF p.314 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
\phi (r, \theta ) \to
```

- **原始转写:** `φ(r, θ) →`
- **英文上下文:** we also demand that φ(r, θ) →0 as r →∞. Notice that
- **转写说明:** clean mathematical typography

### F23. definition · PDF p.314 · `high`

$$
Q_{0}(x) = 1
$$

- **原始转写:** `Q0(x) = 1`
- **英文上下文:** that, if we define Qn inductively by setting Q0(x) = 1
- **转写说明:** clean mathematical typography

### F24. recurrence · PDF p.314 · `high`

$$
Q_{1}(x) = x
$$

- **原始转写:** `Q1(x) = x`
- **英文上下文:** and Q1(x) = x, and using the “three-term recurrence
- **转写说明:** clean mathematical typography

### F25. equation-or-identity · PDF p.314 · `high`

$$
(n + 1)Q_{n + 1} (x) -(2n + 1)xQ_{n}(x) + nQ_{n - 1} (x) = 0,
$$

- **原始转写:** `(n + 1)Qn+1(x) -(2n + 1)xQn(x) + nQn-1(x) = 0,`
- **英文上下文:** is symmetric about its axis of rotation, we may suppose that ψ depends only on r and θ. Under these assumptions, Laplace’s equation takes the form then Qn(1) = 1 and Qn is a polynomial that satis-
- **转写说明:** clean mathematical typography

### F26. equation-or-identity · PDF p.314 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
Q_{n}(1) =
```

- **原始转写:** `Qn(1) =`
- **英文上下文:** then Qn(1) = 1 and Qn is a polynomial that satis-
- **转写说明:** expression appears truncated

### F27. mathematical-expression · PDF p.314 · `high`

$$
r^{2} \partial \psi
$$

- **原始转写:** `r2 ∂ψ`
- **英文上下文:** +∂ sin θ ∂ψ = 0. (2)
- **转写说明:** clean mathematical typography

### F28. mathematical-expression · PDF p.314 · `medium`

$$
\theta \partial \psi
$$

- **原始转写:** `θ ∂ψ`
- **英文上下文:** sin θ ∂ +∂ r2 ∂ψ = 0.
- **转写说明:** fragment, residual prose, or long multi-line expression

### F29. equation-or-identity · PDF p.314 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
= 0.
```

- **原始转写:** `= 0.`
- **英文上下文:** sin θ ∂ψ r2 ∂ψ (2) fies Legendre’s equation (5) (with l = n), from which it
- **转写说明:** clean mathematical typography

### F30. mathematical-expression · PDF p.314 · `medium`

$$
\partial r \partial r \partial \theta \partial \theta
$$

- **原始转写:** `∂r∂r∂θ∂θ`
- **英文上下文:** (2) fies Legendre’s equation (5) (with l = n), from which it follows that Qn is the Legendre polynomial of degree n. Following the standard technique of separation of vari-
- **转写说明:** fragment, residual prose, or long multi-line expression

### F31. equation-or-identity · PDF p.314 · `high`

$$
v_{n}(x) = (x^{2} -1)^{n}
$$

- **原始转写:** `vn(x) = (x2-1)n`
- **英文上下文:** follows that Qn is the Legendre polynomial of degree n. Following the standard technique of separation of variables, we look for solutions of the form ψ(r, θ) = R(r)Θ(θ). After a little calculation, equation (2) yields
- **转写说明:** clean mathematical typography

### F32. equation-or-identity · PDF p.314 · `high`

$$
(x^{2} -1)v\frac{\\text{prime} }{n}(x) = 2nxv(x).
$$

- **原始转写:** `(x2-1)vn′(x) = 2nxv(x).`
- **英文上下文:** rn+1 n=0 satisfies Legenn
- **转写说明:** clean mathematical typography

### F33. equation-or-identity · PDF p.314 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
r (r 2R^{′}(r)) = -
```

- **原始转写:** `r (r 2R′(r)) = -`
- **英文上下文:** d Differentiating both sides of this equation n + 1 times dθ (sin θΘ′(θ)). (3) R(r)
- **转写说明:** expression appears truncated

### F34. mathematical-expression · PDF p.314 · `high`

$$
\theta (\sin \theta Θ^{\\text{prime}}(\theta )). (3)
$$

- **原始转写:** `θ (sin θΘ′(θ)). (3)`
- **英文上下文:** Differentiating both sides of this equation n + 1 times dr (r 2R′(r)) = - R(r) sin θΘ(θ)
- **转写说明:** clean mathematical typography

### F35. mathematical-expression · PDF p.314 · `medium`

$$
R(r)
$$

- **原始转写:** `R(r)`
- **英文上下文:** dr (r 2R′(r)) = - dθ (sin θΘ′(θ)). (3) sin θΘ(θ) using Leibniz’s rule, we see that v(n)
- **转写说明:** fragment, residual prose, or long multi-line expression

### F36. mathematical-expression · PDF p.314 · `medium`

$$
\theta Θ(\theta )
$$

- **原始转写:** `θΘ(θ)`
- **英文上下文:** dθ (sin θΘ′(θ)). (3) R(r) using Leibniz’s rule, we see that v(n) Since one side of equation (3) depends on r alone
- **转写说明:** fragment, residual prose, or long multi-line expression

### F37. equation-or-identity · PDF p.314 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
v_{n}(x) =
```

- **原始转写:** `vn(x) =`
- **英文上下文:** dre’s equation (5) with l = n. Differentiating vn(x) =
- **转写说明:** expression appears truncated

### F38. mathematical-expression · PDF p.314 · `high`

$$
(x -1)^{n}(x + 1)^{n} n
$$

- **原始转写:** `(x -1)n(x + 1)nn`
- **英文上下文:** (x -1)n(x + 1)nn times using Leibniz’s rule and
- **转写说明:** clean mathematical typography

### F39. equation-or-identity · PDF p.314 · `high`

$$
r (r 2R^{\\text{prime}}(r)) = k
$$

- **原始转写:** `r (r 2R′(r)) = k`
- **英文上下文:** when x = 1, we see that vn d v(n) R(r)
- **转写说明:** clean mathematical typography

### F40. mathematical-expression · PDF p.314 · `high`

$$
v^{(n)}
$$

- **原始转写:** `v(n)`
- **英文上下文:** d dr (r 2R′(r)) = k R(r) n
- **转写说明:** clean mathematical typography

### F41. equation-or-identity · PDF p.314 · `high`

$$
(1) = 2^{n}n
$$

- **原始转写:** `(1) = 2nn`
- **英文上下文:** (1) = 2nn!. Putting all this information together,
- **转写说明:** clean mathematical typography

### F42. equation-or-identity · PDF p.314 · `high`

$$
R(r) = r^{l} \text{\text{whenever}} l(l + 1) = k
$$

- **原始转写:** `R(r) = rlwhenever l(l + 1) = k`
- **英文上下文:** dr (r 2R′(r)) = k v(n) corresponding equation for Θ is then d
- **转写说明:** clean mathematical typography

### F43. mathematical-expression · PDF p.314 · `high`

$$
x (x^{2} -1)^{n}.
$$

- **原始转写:** `x (x2 -1)n.`
- **英文上下文:** (1) = 2nn!. Putting all this information together, d 2nn!v(n) Pn(x) =
- **转写说明:** clean mathematical typography

### F44. mathematical-expression · PDF p.314 · `high`

$$
2^{n}n!v^{(n)}
$$

- **原始转写:** `2nn!v(n)`
- **英文上下文:** d dx (x2 -1)n. Pn(x) = (x) =
- **转写说明:** clean mathematical typography

### F45. equation-or-identity · PDF p.314 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
P_{n}(x) =
```

- **原始转写:** `Pn(x) =`
- **英文上下文:** dx (x2 -1)n. 2nn!v(n) (x) = n
- **转写说明:** expression appears truncated

### F46. equation-or-identity · PDF p.314 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
(x) =
```

- **原始转写:** `(x) =`
- **英文上下文:** 2nn!v(n) Pn(x) = n 2nn!
- **转写说明:** expression appears truncated

### F47. equation-or-identity · PDF p.314 · `high`

$$
\sin \theta Θ(\theta ) \theta (\sin \theta Θ^{\\text{prime}}(\theta )) = -l(l + 1).
$$

- **原始转写:** `sin θΘ(θ)θ (sin θΘ′(θ)) = -l(l + 1).`
- **英文上下文:** corresponding equation for Θ is then d tion. Setting l = n and y = Pn and rewriting slightly, We now make the substitution x = cos θ, y(x) = Θ(θ)
- **转写说明:** clean mathematical typography

### F48. equation-or-identity · PDF p.314 · `high`

$$
y = P_{n}
$$

- **原始转写:** `y = Pn`
- **英文上下文:** tion. Setting l = n and y = Pn and rewriting slightly,
- **转写说明:** clean mathematical typography

### F49. equation-or-identity · PDF p.314 · `high`

$$
\theta, y(x) = Θ(\theta )
$$

- **原始转写:** `θ, y(x) = Θ(θ)`
- **英文上下文:** We now make the substitution x = cos θ, y(x) = Θ(θ)
- **转写说明:** clean mathematical typography

### F50. mathematical-expression · PDF p.314 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
x ((1 -x^{2})P ′
```

- **原始转写:** `x ((1 -x2)P ′`
- **英文上下文:** 2nn! d n(x)) + n(n + 1)Pn(x) = 0. (6)
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F51. equation-or-identity · PDF p.314 · `high`

$$
(1 -x^{2})y^{\\text{prime} \\text{prime} } (x) -2xy^{\\text{prime}}(x) + l(l + 1)y(x) = 0.
$$

- **原始转写:** `(1 -x2)y′′(x) -2xy′(x) + l(l + 1)y(x) = 0.`
- **英文上下文:** we obtain the equation to convert (4) to Legendre’s equation (5) ∞
- **转写说明:** clean mathematical typography

### F52. equation-or-identity · PDF p.314 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
(x))_{n} + n(n + 1)P_{n}(x) = 0.
```

- **原始转写:** `n(x)) + n(n + 1)Pn(x) = 0.`
- **英文上下文:** d dx ((1 -x2)P ′ (6)
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F53. mathematical-expression · PDF p.315 · `high`

$$
e_{j}(x)
$$

- **原始转写:** `ej(x)`
- **英文上下文:** then ej(x) is a polynomial of degree n that takes the
- **转写说明:** clean mathematical typography

### F54. equation-or-identity · PDF p.315 · `high`

$$
x = x_{j}
$$

- **原始转写:** `x = xj`
- **英文上下文:** value 1 when x = xj and 0 when x = xk with k ≠j.
- **转写说明:** clean mathematical typography

### F55. equation-or-identity · PDF p.315 · `high`

$$
x = x_{k}
$$

- **原始转写:** `x = xk`
- **英文上下文:** value 1 when x = xj and 0 when x = xk with k ≠j.
- **转写说明:** clean mathematical typography

### F56. mathematical-expression · PDF p.315 · `medium`

$$
k \ne j.
$$

- **原始转写:** `k ≠j.`
- **英文上下文:** value 1 when x = xj and 0 when x = xk with k ≠j.
- **转写说明:** fragment, residual prose, or long multi-line expression

### F57. mathematical-expression · PDF p.315 · `high`

$$
P_{n}(x)P_{m} (x) dx
$$

- **原始转写:** `Pn(x)Pm(x) dx`
- **英文上下文:** If m and n are positive integers, then, using (6) and integrating by parts, we obtain -n(n + 1) -1
- **转写说明:** clean mathematical typography

### F58. mathematical-expression · PDF p.315 · `high`

$$
-n(n + 1)
$$

- **原始转写:** `-n(n + 1)`
- **英文上下文:** integrating by parts, we obtain Pn(x)Pm(x) dx -1 d
- **转写说明:** clean mathematical typography

### F59. equation-or-identity · PDF p.315 · `high`

$$
Q(x) = R(x_{1})e_{1}(x) + R(x+ R(x_{2})e_{2}(x)_{n + 1} + \cdot \cdot \cdot )e_{n + 1} (x) -R(x)
$$

- **原始转写:** `Q(x) = R(x1)e1(x) + R(x+ R(x2)e2(x)n+1 + · · ·)en+1(x) -R(x)`
- **英文上下文:** Thus, if R is any polynomial of degree at most n, the polynomial Q given by has degree at most n, and R -Q vanishes at the n + 1 points xj. It follows that R = Q, so
- **转写说明:** clean mathematical typography

### F60. mathematical-expression · PDF p.315 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
(x))_{n}P_{m} (x) dx
```

- **原始转写:** `n(x))Pm(x) dx`
- **英文上下文:** d dx ((1 -x2)P ′ = -1
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F61. equation-or-identity · PDF p.315 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
= [(1 -x^{2})P\frac{′}{n}(x)P_{m} (x)]^{1}
```

- **原始转写:** `= [(1 -x2)Pn′(x)Pm(x)]1`
- **英文上下文:** = -1 (1 -x2)P′
- **转写说明:** clean mathematical typography

### F62. mathematical-expression · PDF p.315 · `high`

$$
(1 -x^{2})P\frac{\\text{prime} }{n}(x)P\frac{\\text{prime} }{m}(x) dx
$$

- **原始转写:** `(1 -x2)Pn′(x)P ′m(x) dx`
- **英文上下文:** = [(1 -x2)P′ -1 +
- **转写说明:** clean mathematical typography

### F63. equation-or-identity · PDF p.315 · `high`

$$
R(x) = R(x_{1})e_{1}(x) + R(x_{2})e_{2}(x)+ R(x + \cdot \cdot \cdot _{n + 1})e_{n + 1} (x).
$$

- **原始转写:** `R(x) = R(x1)e1(x) + R(x2)e2(x)+ R(x + · · ·n+1)en+1(x).`
- **英文上下文:** has degree at most n, and R -Q vanishes at the n + 1 points xj. It follows that R = Q, so If we write aj = -1ej(x) dx, then
- **转写说明:** clean mathematical typography

### F64. mathematical-expression · PDF p.315 · `high`

$$
(1 -x^{2})P\frac{\\text{prime} }{n}(x)P\frac{\\text{prime} }{m}(x) dx.
$$

- **原始转写:** `(1 -x2)Pn′(x)Pm ′(x) dx.`
- **英文上下文:** + -1 =
- **转写说明:** clean mathematical typography

### F65. equation-or-identity · PDF p.315 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
a_{j} =
```

- **原始转写:** `aj =`
- **英文上下文:** R(x) = R(x1)e1(x) + R(x2)e2(x) + · · · + R(xn+1)en+1(x). -1ej(x) dx, then R(x) dx = a1R(x1)+a2R(x2)+· · ·+an+1R(xn+1).
- **转写说明:** expression appears truncated

### F66. mathematical-expression · PDF p.315 · `high`

$$
e_{- 1 j}(x) dx
$$

- **原始转写:** `-1ej(x) dx`
- **英文上下文:** + R(xn+1)en+1(x). If we write aj = R(x) dx = a1R(x1)+a2R(x2)+· · ·+an+1R(xn+1). -1
- **转写说明:** clean mathematical typography

### F67. mathematical-expression · PDF p.315 · `high`

$$
n(n + 1) P_{n}(x)P_{m} (x) dx
$$

- **原始转写:** `n(n + 1)Pn(x)Pm(x) dx`
- **英文上下文:** -1 Thus, by symmetry, = m(m + 1)
- **转写说明:** clean mathematical typography

### F68. equation-or-identity · PDF p.315 · `high`

$$
R(x) dx = a_{1}R(x_{1})+a_{2}R(x_{2})+\cdot \cdot \cdot +a_{n + 1} R(x_{n + 1} ).
$$

- **原始转写:** `R(x) dx = a1R(x1)+a2R(x2)+· · ·+an+1R(xn+1).`
- **英文上下文:** If we write aj = -1ej(x) dx, then -1 It is natural to hope that the approximation
- **转写说明:** clean mathematical typography

### F69. mathematical-expression · PDF p.315 · `high`

$$
P_{n}(x)P_{m} (x) dx,
$$

- **原始转写:** `Pn(x)Pm(x) dx,`
- **英文上下文:** -1 = m(m + 1) and, if m ≠n,
- **转写说明:** clean mathematical typography

### F70. equation-or-identity · PDF p.315 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
= m(m + 1)
```

- **原始转写:** `= m(m + 1)`
- **英文上下文:** n(n + 1) -1 Pn(x)Pm(x) dx,
- **转写说明:** clean mathematical typography

### F71. mathematical-expression · PDF p.315 · `medium`

$$
m \ne n,
$$

- **原始转写:** `m ≠n,`
- **英文上下文:** Pn(x)Pm(x) dx, -1 Pn(x)Pm(x) dx = 0.
- **转写说明:** fragment, residual prose, or long multi-line expression

### F72. mathematical-expression · PDF p.315 · `high`

$$
f(x) dx \approx a_{1}f(x_{1})+a_{2}f(x_{2})+\cdot \cdot \cdot +a_{n + 1} f (x_{n + 1} ),
$$

- **原始转写:** `f(x) dx ≈a1f(x1)+a2f(x2)+· · ·+an+1f (xn+1),`
- **英文上下文:** -1 It is natural to hope that the approximation (9)
- **转写说明:** clean mathematical typography

### F73. equation-or-identity · PDF p.315 · `high`

$$
P_{n}(x)P_{m} (x) dx = 0.
$$

- **原始转写:** `Pn(x)Pm(x) dx = 0.`
- **英文上下文:** -1 and, if m ≠n, The “orthogonality relation” given by (7) has impor-
- **转写说明:** clean mathematical typography

### F74. equation-or-identity · PDF p.315 · `high`

$$
Q(x) =_{r = 0}^{n - 1} a_{r} P_{r} (x)
$$

- **原始转写:** `Q(x) =nr=-01ar Pr (x)`
- **英文上下文:** exactly r, we know that any polynomial Q of degree n -1 or less can be written and so n-1
- **转写说明:** clean mathematical typography

### F75. mathematical-expression · PDF p.315 · `high`

$$
(n + 1)
$$

- **原始转写:** `(n + 1)`
- **英文上下文:** (n + 1)st Legendre polynomial. Suppose that P is a
- **转写说明:** clean mathematical typography

### F76. equation-or-identity · PDF p.315 · `high`

$$
P(x) = Q(x)P_{n + 1} (x) + R(x),
$$

- **原始转写:** `P(x) = Q(x)Pn+1(x) + R(x),`
- **英文上下文:** (n + 1)st Legendre polynomial. Suppose that P is a polynomial of degree at most 2n + 1. Then we can write where Q and R are polynomials of degree at most n and Pn+1 is the (n + 1)st Legendre polynomial. Now Pn+1 is
- **转写说明:** clean mathematical typography

### F77. mathematical-expression · PDF p.315 · `medium`

$$
n-1
$$

- **原始转写:** `n-1`
- **英文上下文:** r=0 and so \sum Pn(x)Q(x) dx =
- **转写说明:** fragment, residual prose, or long multi-line expression

### F78. equation-or-identity · PDF p.315 · `high`

$$
P_{r = 0 n}(x)P_{r} (x) dx = 0.
$$

- **原始转写:** `r=0Pn(x)Pr (x) dx = 0.`
- **英文上下文:** Pn(x)Q(x) dx = ar Thus, Pn is orthogonal to all polynomials of lower degree.
- **转写说明:** clean mathematical typography

### F79. equation-or-identity · PDF p.315 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
P_{n}(x)Q(x) dx =
```

- **原始转写:** `Pn(x)Q(x) dx =`
- **英文上下文:** n-1 \sum ar Pn(x)Pr (x) dx = 0.
- **转写说明:** expression appears truncated

### F80. mathematical-expression · PDF p.315 · `high`

$$
P_{n + 1}
$$

- **原始转写:** `Pn+1`
- **英文上下文:** Pn+1 is the (n + 1)st Legendre polynomial. Now Pn+1 is
- **转写说明:** clean mathematical typography

### F81. definition · PDF p.315 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
Q), P_{n + 1} (x_{j}) =
```

- **原始转写:** `Q), Pn+1(xj) =`
- **英文上下文:** particular, to Q), Pn+1(xj) = 0 by the definition of xj,
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F82. mathematical-expression · PDF p.315 · `high`

$$
P_{n}(x)
$$

- **原始转写:** `Pn(x)`
- **英文上下文:** Suppose that the points where Pn(x) changes sign in
- **转写说明:** clean mathematical typography

### F83. mathematical-expression · PDF p.315 · `medium`

$$
R(x) dx
$$

- **原始转写:** `R(x) dx`
- **英文上下文:** P(x) dx = Pn+1(x)Q(x) dx + -1
- **转写说明:** fragment, residual prose, or long multi-line expression

### F84. definition · PDF p.315 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
P(x) dx =
```

- **原始转写:** `P(x) dx =`
- **英文上下文:** particular, to Q), Pn+1(xj) = 0 by the definition of xj, and the approximation (9) is an equality for R. Thus, Pn+1(x)Q(x) dx + R(x) dx
- **转写说明:** expression appears truncated

### F85. mathematical-expression · PDF p.315 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
P_{n + 1} (x)Q(x) dx +
```

- **原始转写:** `Pn+1(x)Q(x) dx +`
- **英文上下文:** and the approximation (9) is an equality for R. Thus, P(x) dx = R(x) dx -1
- **转写说明:** expression appears truncated

### F86. mathematical-expression · PDF p.315 · `medium`

$$
[-1, 1]
$$

- **原始转写:** `[-1, 1]`
- **英文上下文:** the interval [-1, 1] are α1,..., αm. Then, if we write
- **转写说明:** fragment, residual prose, or long multi-line expression

### F87. equation-or-identity · PDF p.315 · `high`

$$
Q(x) = (x -\alpha _{1})(x -\alpha _{2}) \cdot \cdot \cdot (x -\alpha _{m} ),
$$

- **原始转写:** `Q(x) = (x -α1)(x -α2) · · · (x -αm),`
- **英文上下文:** Suppose that the points where Pn(x) changes sign in the interval [-1, 1] are α1,..., αm. Then, if we write we know that P(x)Q(x) does not change sign on [-1, 1] and so
- **转写说明:** clean mathematical typography

### F88. equation-or-identity · PDF p.315 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
= 0^{n}\frac{j}{n}_{j}\frac{=}{+}_{=}^{+} +\frac{1}{1}_{1}^{1}aa_{j j}^{n j = + 1}(PP(x^{1}a_{n +}^{j}R(x_{j 1}).(x_{j}^{j}))Q(x_{j}) + R(x_{j}))
```

- **原始转写:** `= 0nnjj==++ +1111aanj=+jj1(PP(x1anj+R(xj1).(xjj))Q(xj) + R(xj))`
- **英文上下文:** -1 We have shown that the “quadrature formula” (9) is actually exact for all polynomials of degree at most
- **转写说明:** clean mathematical typography

### F89. mathematical-expression · PDF p.315 · `high`

$$
P_{n}(x)Q(x) dx \ne 0.
$$

- **原始转写:** `Pn(x)Q(x) dx ≠0.`
- **英文上下文:** we know that P(x)Q(x) does not change sign on [-1, 1] and so -1 By equation (8) this means that the degree m of Q is at
- **转写说明:** clean mathematical typography

### F90. mathematical-expression · PDF p.315 · `medium`

$$
[-1, 1].
$$

- **原始转写:** `[-1, 1].`
- **英文上下文:** and they must all lie in the interval [-1, 1].
- **转写说明:** fragment, residual prose, or long multi-line expression

### F91. mathematical-expression · PDF p.315 · `high`

$$
x_{1}, x_{2},..., x_{n + 1}
$$

- **原始转写:** `x1, x2,..., xn+1`
- **英文上下文:** x1, x2,..., xn+1 are distinct points on [-1, 1]. If we set
- **转写说明:** clean mathematical typography

### F92. equation-or-identity · PDF p.315 · `high`

$$
e_{j}(x) =_{i \ne j} xx_{j} - -xx_{i}^{i}
$$

- **原始转写:** `ej(x) =i≠jxxj - -xxii`
- **英文上下文:** x1, x2,..., xn+1 are distinct points on [-1, 1]. If we set III. Mathematical Concepts then ej(x) is a polynomial of degree n that takes the
- **转写说明:** clean mathematical typography

### F93. equation-or-identity · PDF p.316 · `high`

$$
(z_{n =-\infty m =-\infty} -n -mi)^{3}.
$$

- **原始转写:** `n=-∞m=-∞(z -n -mi)3.`
- **英文上下文:** \sum F(z) = F(z + 1) = F(z), F(z + i) = F(z)
- **转写说明:** clean mathematical typography

### F94. equation-or-identity · PDF p.316 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
F(z) =
```

- **原始转写:** `F(z) =`
- **英文上下文:** \sum (z -n -mi)3. n=-∞
- **转写说明:** expression appears truncated

### F95. equation-or-identity · PDF p.316 · `high`

$$
n\theta + i \sin n\theta = (\cos \theta + i \sin \theta )^{n}.
$$

- **原始转写:** `nθ + i sin nθ = (cos θ + i sin θ)n.`
- **英文上下文:** Consider de Moivre’s formula Observe that, while the real function cosec2x satisfies cosec2(x + π) = cosec2(x) and is periodic with period Using the binomial expansion, we see that
- **转写说明:** clean mathematical typography

### F96. equation-or-identity · PDF p.316 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
(x^{2} + \pi ) =
```

- **原始转写:** `2(x + π) =`
- **英文上下文:** cosec2(x + π) = cosec2(x) and is periodic with period
- **转写说明:** expression appears truncated

### F97. mathematical-expression · PDF p.316 · `high`

$$
\cos^{r n - r} \theta \sin^{r} \theta,
$$

- **原始转写:** `rcosn-rθ sinrθ,`
- **英文上下文:** \sum n cos nθ + i sin nθ = r
- **转写说明:** clean mathematical typography

### F98. equation-or-identity · PDF p.316 · `high`

$$
F(z + i) = F(z)
$$

- **原始转写:** `F(z + i) = F(z)`
- **英文上下文:** m=-∞ F(z + 1) = F(z), ∂2φ ∂x2 (x, t) = K ∂φ
- **转写说明:** clean mathematical typography

### F99. equation-or-identity · PDF p.316 · `high`

$$
F(z + 1) = F(z),
$$

- **原始转写:** `F(z + 1) = F(z),`
- **英文上下文:** n=-∞ m=-∞ F(z + i) = F(z) ∂2φ
- **转写说明:** clean mathematical typography

### F100. equation-or-identity · PDF p.316 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
n\theta + i \sin n\theta =
```

- **原始转写:** `nθ + i sin nθ =`
- **英文上下文:** n ircosn-rθ sinrθ, r r=0
- **转写说明:** expression appears truncated

### F101. equation-or-identity · PDF p.316 · `high`

$$
r=0
$$

- **原始转写:** `r=0`
- **英文上下文:** cos nθ + i sin nθ = r and is doubly periodic with periods 1 and i. Functions and, taking real parts,
- **转写说明:** clean mathematical typography

### F102. mathematical-expression · PDF p.316 · `high`

$$
(^{⌊ n/ 2 ⌋}-1)^{r} \cos^{n - 2 r} \theta \sin^{2 r} \theta.
$$

- **原始转写:** `⌊n/2⌋(-1)rcosn-2rθ sin2rθ.`
- **英文上下文:** cos nθ = 2r
- **转写说明:** clean mathematical typography

### F103. definition · PDF p.316 · `high`

$$
n\theta =_{r = 0}
$$

- **原始转写:** `nθ =r=0`
- **英文上下文:** that parallels that of the trigonometric functions (-1)rcosn-2rθ sin2rθ. The function E(x) = (2π)-1/2e-x2/2is called the Since sin2θ = 1 -cos2θ, we have
- **转写说明:** clean mathematical typography

### F104. definition · PDF p.316 · `high`

$$
-x^{2}/2
$$

- **原始转写:** `-x2/2`
- **英文上下文:** The function E(x) = (2π)-1/2e-x2/2is called the
- **转写说明:** clean mathematical typography

### F105. definition · PDF p.316 · `high`

$$
E(x) = (2\pi )^{- 1 / 2}
$$

- **原始转写:** `E(x) = (2π)-1/2`
- **英文上下文:** The function E(x) = (2π)-1/2e-x2/2is called the
- **转写说明:** clean mathematical typography

### F106. equation-or-identity · PDF p.316 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
\theta ^{2} = 1 -
```

- **原始转写:** `2θ = 1 -`
- **英文上下文:** Since sin2θ = 1 -cos2θ, we have
- **转写说明:** expression appears truncated

### F107. mathematical-expression · PDF p.316 · `high`

$$
(^{⌊ n/ 2 ⌋}-1)^{r} \cos^{n - 2 r} \theta (1 -\cos^{2}\theta )^{r}
$$

- **原始转写:** `⌊n/2⌋(-1)rcosn-2rθ(1 -cos2θ)r`
- **英文上下文:** cos nθ = 2r
- **转写说明:** clean mathematical typography

### F108. equation-or-identity · PDF p.316 · `high`

$$
n\theta == T^{r}\frac{=}{n}(^{0}\cos \theta ),
$$

- **原始转写:** `nθ == Trn=(0cos θ),`
- **英文上下文:** ity and the study of diffusion processes (see [III.71 §5] (-1)rcosn-2rθ(1 -cos2θ)r where Tn is a polynomial of degree n called the nth Chebyshev polynomial. The Chebyshev polynomials
- **转写说明:** clean mathematical typography

### F109. equation-or-identity · PDF p.316 · `high`

$$
\partial \partial x^{2}\phi _{2} (x, t) = K \partial \phi
$$

- **原始转写:** `∂∂x2φ2 (x, t) = K ∂φ`
- **英文上下文:** F(z + 1) = F(z), F(z + i) = F(z) ∂t (x, t) x
- **转写说明:** clean mathematical typography

### F110. mathematical-expression · PDF p.316 · `medium`

$$
\partial t (x, t)
$$

- **原始转写:** `∂t (x, t)`
- **英文上下文:** ∂2φ ∂x2 (x, t) = K ∂φ x exp(-t2) dt.
- **转写说明:** fragment, residual prose, or long multi-line expression

### F111. equation-or-identity · PDF p.316 · `high`

$$
\phi (x, t) = \psi (x, t) = (Kt)^{- 1 / 2} E(x(Kt)^{- 1 / 2} )
$$

- **原始转写:** `φ(x, t) = ψ(x, t) = (Kt)-1/2E(x(Kt)-1/2)`
- **英文上下文:** play an important role in numerical analysis. a reasonable model for diffusion. It is easy to check that The next collection of functions requires us to calculate with infinite sums. Readers may treat our calcula-
- **转写说明:** clean mathematical typography

### F112. definition · PDF p.316 · `high`

$$
h(x) =_{n =-\infty} (x -n\pi )^{2}
$$

- **原始转写:** `h(x) =n=-∞(x -nπ)2`
- **英文上下文:** \sum when t = 0. By considering the behavior of ψ(x, t) as “the effect at x of a disturbance at the origin becomes is well-defined for each real x that is not a multiple of
- **转写说明:** clean mathematical typography

### F113. mathematical-expression · PDF p.316 · `high`

$$
x^{1 / 2}
$$

- **原始转写:** `x1/2`
- **英文上下文:** noticeable only after a time of the order x1/2.” Living
- **转写说明:** clean mathematical typography

### F114. definition · PDF p.316 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
h(x + \pi ) = h(x) and h(^{1}
```

- **原始转写:** `h(x + π) = h(x) and h(1`
- **英文上下文:** is well-defined for each real x that is not a multiple of noticeable only after a time of the order x1/2.” Living 2π -x) = h(1
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F115. equation-or-identity · PDF p.316 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
\pi _{2} -x) =
```

- **原始转写:** `2π -x) =`
- **英文上下文:** noticeable only after a time of the order x1/2.” Living π. Note also that h(x + π) = h(x) and h(1 h(1 cells depend on diffusion processes and the result just
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F116. equation-or-identity · PDF p.316 · `high`

$$
h(\frac{1}{2}\pi + x). Set f (x) = h(x) -cosec^{2}(\pi x)
$$

- **原始转写:** `h(12π + x). Set f (x) = h(x) -cosec2(πx)`
- **英文上下文:** π. Note also that h(x + π) = h(x) and h(1 2π -x) = given suggests (correctly) that such processes are very that there are constants K1 and K2 such that
- **转写说明:** clean mathematical typography

### F117. inequality · PDF p.316 · `high`

$$
(x_{n = 1} -n\pi )^{2} < K^{1}
$$

- **原始转写:** `n=1(x -nπ)2 < K1`
- **英文上下文:** ∞ \sum be multi-celled. and
- **转写说明:** clean mathematical typography

### F118. inequality · PDF p.316 · `high`

$$
0 < cosec^{2}x - 1
$$

- **原始转写:** `0 < cosec2x -1`
- **英文上下文:** and Statisticians constantly use the related error function x2 < K2 for all 0 < x ⩽
- **转写说明:** clean mathematical typography

### F119. inequality · PDF p.316 · `high`

$$
x_{2} < K^{2}
$$

- **原始转写:** `x2 < K2`
- **英文上下文:** Statisticians constantly use the related error function 0 < cosec2x -1 for all 0 < x ⩽ 2π, we deduce that there is a con-
- **转写说明:** clean mathematical typography

### F120. mathematical-expression · PDF p.316 · `high`

$$
(-t^{2}) dt.
$$

- **原始转写:** `(-t2) dt.`
- **英文上下文:** ∂t (x, t) x erf(x) = π1/2
- **转写说明:** clean mathematical typography

### F121. equation-or-identity · PDF p.316 · `high`

$$
(x) =\pi _{1 / 2}
$$

- **原始转写:** `(x) =π1/2`
- **英文上下文:** x exp(-t2) dt.
- **转写说明:** clean mathematical typography

### F122. inequality · PDF p.316 · `high`

$$
< x \le
$$

- **原始转写:** `< x ⩽`
- **英文上下文:** 0 < cosec2x -1 x2 < K2 2π, we deduce that there is a con- There is a famous theorem of liouville [VI.39] that
- **转写说明:** clean mathematical typography

### F123. inequality · PDF p.316 · `high`

$$
|f(x)| < K
$$

- **原始转写:** `|f(x)| < K`
- **英文上下文:** stant K such that |f(x)| < K for all 0 < x < π. Simple
- **转写说明:** clean mathematical typography

### F124. inequality · PDF p.316 · `high`

$$
< x < \pi
$$

- **原始转写:** `< x < π`
- **英文上下文:** stant K such that |f(x)| < K for all 0 < x < π. Simple
- **转写说明:** clean mathematical typography

### F125. equation-or-identity · PDF p.316 · `high`

$$
f (x) =\frac{1}{4}(f(\frac{1}{2}x) + f(\frac{1}{2}(x + \pi ))).
$$

- **原始转写:** `f (x) =14(f(12x) + f(12(x + π))).`
- **英文上下文:** calculations show that tion of elementary functions (such as quotients of poly- (10) nomials, trigonometric functions, and exponential
- **转写说明:** clean mathematical typography

### F126. inequality · PDF p.316 · `high`

$$
|f(x)| <
$$

- **原始转写:** `|f(x)| <`
- **英文上下文:** A single application of (10) shows that |f(x)| <
- **转写说明:** clean mathematical typography

### F127. equation-or-identity · PDF p.316 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
f (x) = 0. Thuscosec_{2}x =
```

- **原始转写:** `f (x) = 0. Thuscosec2x =`
- **英文上下文:** for all 0 < x < π, and repeated applications show that We have been able to look at only a few properties small sample shows how much interesting mathemat- (x -nπ)2
- **转写说明:** expression appears truncated

### F128. equation-or-identity · PDF p.316 · `high`

$$
(x_{n =-\infty} -n\pi )^{2}
$$

- **原始转写:** `n=-∞(x -nπ)2`
- **英文上下文:** cosec2x = small sample shows how much interesting mathematfor all real noninteger x. particular functions rather than functions in general.
- **转写说明:** clean mathematical typography


## 定理、命题与理论陈述

### T1. 理论陈述 · PDF p.313-317 · `medium`

**中文导读：** 这是“特殊函数”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> By comparing coefficients we can show that Q(0) = P(0) = 0, which shows that, contrary to our assumptions, both P(x) and Q(x) are divisible by x.

### T2. 定理 · PDF p.313-317 · `high`

**中文导读：** 这是“特殊函数”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> However, the fundamental theorem of calculus [I.3 §5.5] tells us that equation (1) does indeed have a solution, namely x t d t.

### T3. 理论陈述 · PDF p.313-317 · `medium`

**中文导读：** 这是“特殊函数”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> F(x) = Further study shows that the function F has many useful properties.

### T4. 公式性陈述 · PDF p.313-317 · `medium`

**中文导读：** 这是“特殊函数”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> For example, using the substitution u = t/a, we find that ab a t d t + t d t F(ab) = a a b t d t + u d u = = F(a) + F(b), and, using the formula for differentiating an inverse function, we find that F - 1 is the solution of the differential equation g ′ (x) = g(x).

### T5. 理论陈述 · PDF p.313-317 · `medium`

**中文导读：** 这是“特殊函数”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> At a more advanced level, integration by parts shows that the gamma function [III.31] (introduced by euler [VI.19]) ∞ t x - 1 e - t d t, Γ (x) = defined for all x > 0, has the property that Γ (x) = (x - 1)Γ (x - 1) for all x > 1, and therefore Γ (n) = (n - 1)! for all integers n ⩾ 1 (since Γ (1) = 1).

### T6. 公式性陈述 · PDF p.313-317 · `medium`

**中文导读：** 这是“特殊函数”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Putting all this information together, n we obtain Rodriguez’s formula d d x (x 2 - 1) n.

### T7. 公式性陈述 · PDF p.313-317 · `medium`

**中文导读：** 这是“特殊函数”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Thus, P(x) d x = P n + 1 (x)Q(x) d x + R(x) d x - 1 - 1 - 1 n + 1 ∑ a j R(x j) = 0 + j = 1 n + 1 ∑ a j (P n + 1 (x j)Q(x j) + R(x j)) = j = 1 n + 1 ∑ a j P(x j). = j = 1 We have shown that the “quadrature formula” (9) is actually exact for all polynomials of degree at most 2 n + 1, provided we choose the x j to be the numbers suggested by Gauss.

### T8. 公式性陈述 · PDF p.313-317 · `medium`

**中文导读：** 这是“特殊函数”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Consider de Moivre’s formula cos nθ + i sin nθ = (cos θ + i sin θ) n.

### T9. 理论陈述 · PDF p.313-317 · `medium`

**中文导读：** 这是“特殊函数”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> (10) A single application of (10) shows that | f(x) | < 2 K for all 0 < x < π, and repeated applications show that f (x) = 0.

### T10. 定理 · PDF p.313-317 · `high`

**中文导读：** 这是“特殊函数”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Statisticians constantly use the related error function x exp (- t 2) d t. erf (x) = π 1 / 2 There is a famous theorem of liouville [VI.39] that shows that erf (x) cannot be expressed as a composition of elementary functions (such as quotients of polynomials, trigonometric functions, and exponential functions [III.25]).


## 数学概念清单

- **T. W. Körner — T. W. Körner** · PDF p.313
- **logarithm — logarithm** · PDF p.313
- **现代分析的Course — A Course of Modern Analysis** · PDF p.314
- **Handbook — Handbook of** · PDF p.314
- **数学函数 — Mathematical Functions** · PDF p.314
- **Legendre 多项式 — Legendre polynomials** · PDF p.314
- **Rodriguez’s 公式 — Rodriguez’s formula** · PDF p.314
- **Sturm-Liouville equa — Sturm-Liouville equa-** · PDF p.314
- **tion — tion** · PDF p.314
- **Legendre’s 方程 — Legendre’s equation** · PDF p.314
- **doubly periodic — doubly periodic** · PDF p.316
- **椭圆函数 — elliptic functions** · PDF p.316
- **Gaussian — Gaussian** · PDF p.316
- **正态 — normal** · PDF p.316
- **Chebyshev 多项式 — Chebyshev polynomial** · PDF p.316
- **error 函数 — error function** · PDF p.316
- **P L L th Legendre 多项式 — P l the l th Legendre polynomial** · PDF p.313

## 展开的原书交叉引用

### R1. 偏微分方程 (I.3 §5.4)

- **对应英文:** Partial Differential Equations
- **图谱节点:** `section-article-i-3-some-fundamental-mathematical-definitions-5-4-partial-differential-equations-ae45c9a`
- **出现次数:** 1
- **证据 PDF 页:** 314
> 原文在 PDF 第 314 页显式引用“偏微分方程（I.3 §5.4）”。

### R2. Integration (I.3 §5.5)

- **对应英文:** Integration
- **图谱节点:** `section-article-i-3-some-fundamental-mathematical-definitions-5-5-integration-9b3e904`
- **出现次数:** 1
- **证据 PDF 页:** 313
> 原文在 PDF 第 313 页显式引用“Integration（I.3 §5.5）”。

### R3. 指数函数与对数函数 (III.25)

- **对应英文:** The Exponential and Logarithmic Functions
- **图谱节点:** `concept-exp-log`
- **出现次数:** 1
- **证据 PDF 页:** 316
> 原文在 PDF 第 316 页显式引用“指数函数与对数函数（III.25）”。

### R4. 伽马函数 (III.31)

- **对应英文:** The Gamma Function
- **图谱节点:** `concept-gamma-function`
- **出现次数:** 1
- **证据 PDF 页:** 313
> 原文在 PDF 第 313 页显式引用“伽马函数（III.31）”。

### R5. The Normal Distribution and the Central Limit Theorem (III.71 §5)

- **对应英文:** The Normal Distribution and the Central Limit Theorem
- **图谱节点:** `section-concept-probability-distributions-5-the-normal-distribution-and-the-central-limit-th-f28336a`
- **出现次数:** 1
- **证据 PDF 页:** 316
> 原文在 PDF 第 316 页显式引用“The Normal Distribution and the Central Limit Theorem（III.71 §5）”。

### R6. 三角函数 (III.92)

- **对应英文:** Trigonometric Functions
- **图谱节点:** `concept-trigonometric-functions`
- **出现次数:** 1
- **证据 PDF 页:** 316
> 原文在 PDF 第 316 页显式引用“三角函数（III.92）”。

### R7. 随机过程 (IV.24)

- **对应英文:** Stochastic Processes
- **图谱节点:** `field-stochastic-processes`
- **出现次数:** 1
- **证据 PDF 页:** 316
> 原文在 PDF 第 316 页显式引用“随机过程（IV.24）”。


## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
