---
id: concept-spherical-harmonics
lang: cn
name: 球谐函数
name_other: Spherical Harmonics
name_cn: 球谐函数
name_en: Spherical Harmonics
kind: concept
kind_label: 数学概念
branch: analysis
branch_name: 分析
summary: 球面上拉普拉斯算子的特征函数，用于角向频率分解。
summary_cn: 球面上拉普拉斯算子的特征函数，用于角向频率分解。
summary_en: Spherical Harmonics is presented as a central concept associated with Analysis. The knowledge card records its
  mathematical role, motivating questions, representative structure, and links to neighboring topics.
intuition: ''
objects:
- harmonic
- homogeneous
- spherical harmonic
- order
- 维数
- Haar measure
- Laplace-Beltrami
- 算子
- Beltrami
- spherical Radon transform
- Kähler 流形
- 线性
- 辛空间
- signed area
- Funk-Hecke 公式
- F( e i θ
key_ideas: []
questions:
- 极限是否存在？
- 误差能否被控制？
section: III.87
book_page: 295
book_page_end: 297
pdf_page: 318
pdf_page_end: 320
author: null
status: null
status_cn: null
status_en: null
level: 2
value: 3.2
color: '#fb7185'
keywords:
- 球谐函数
- Spherical Harmonics
- III.87
- 分析
- Analysis
- harmonic
- homogeneous
- spherical harmonic
- order
- 维数
- Haar measure
- Laplace-Beltrami
- 算子
- Beltrami
- spherical Radon transform
- Kähler 流形
- 线性
- 辛空间
- signed area
- Funk-Hecke 公式
- F( e i θ
source_synopsis_en: Spherical Harmonics is presented as a central concept associated with Analysis. The knowledge card records
  its mathematical role, motivating questions, representative structure, and links to neighboring topics.
outline: []
parent: null
parent_article: null
content_status: deep-source-theory-card
translation_quality: curated
source_kind: null
source_sha256: e03ebd7a3e79d4c9fbe75da60dcc04a5c92ba8e0150b07de08353462e68a2b84
source_character_count: null
content_path: cn/analysis/concept-spherical-harmonics.md
relations:
- target: branch-analysis
  type: belongs_to
  label: 归属
  note: 球谐函数在本图中主要归入分析。
  directed: true
  weight: 0.55
  hidden: true
  layer: curated
- target: concept-spectrum
  type: eigenfunctions
  label: 特征函数
  note: 球谐函数是球面拉普拉斯算子的特征函数。
  directed: true
  weight: 1.0
  hidden: false
  layer: curated
- target: section-article-i-3-some-fundamental-mathematical-definitions-4-3-eigenvalues-and-eigenvectors-49008f3
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“球谐函数”显式引用“Eigenvalues and Eigenvectors（I.3 §4.3）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 319
  count: 1
  evidence_en:
  - operator . It turns out that the spherical harmonics are the eigenvectors [I.3 §4.3] of the Beltrami operator. More precisely,
    a spherical harmonic of dimen-
- target: concept-fourier-transform
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“球谐函数”显式引用“傅里叶变换（III.27）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 318
  count: 1
  evidence_en:
  - Spherical Harmonics The starting point for fourier analysis [III.27] is the observation that a wide class of periodic
    functions
- target: concept-hilbert-spaces
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“球谐函数”显式引用“希尔伯特空间（III.37）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 319
  count: 1
  evidence_en:
  - From these three properties it is easy to deduce that L 2 (S, μ) has an orthonormal basis [III.37] consisting of spherical
    harmonics.
- target: section-article-i-3-some-fundamental-mathematical-definitions-5-4-partial-differential-equations-ae45c9a
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“球谐函数”显式引用“偏微分方程（I.3 §5.4）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 319
  count: 1
  evidence_en:
  - p(x, y) is one that satisfies the laplace equation [I.3 §5.4] Δ p = 0, where Δ p stands for ∂x 2 + ∂ 2 p
- target: section-concept-linear-operators-3-properties-of-operators-defined-on-a-hilbert-spa-0053464
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“球谐函数”显式引用“Properties of Operators Defined on a Hilbert Space（III.50 §3）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 320
  count: 1
  evidence_en:
  - erties of spherical harmonics. (See linear operators and their properties [III.50 §3] for an amplification of this remark.)
- target: concept-division-algebras
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“球谐函数”显式引用“四元数、八元数与赋范除代数（III.76）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 319
  count: 1
  evidence_en:
  - see quaternions, octonions, and normed division algebras [III.76]), so we cannot talk about characters. This makes it
    less obvious what the “nice” functions
- target: section-article-i-3-some-fundamental-mathematical-definitions-6-10-riemannian-metrics-47fe301
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“球谐函数”显式引用“Riemannian Metrics（I.3 §6.10）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 319
  count: 1
  evidence_en:
  - defined on R n , can be generalized to functions defined on any riemannian manifold [I.3 §6.10] M . The generalization,
    denoted Δ M , is called the Laplace-Beltrami
- target: concept-special-functions
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“球谐函数”显式引用“特殊函数（III.85）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 320
  count: 1
  evidence_en:
  - Spherical harmonics give a way of linking chebyshev and legendre polynomials [III.85], and showing that both of them are
    natural concepts. The Cheby-
- target: concept-trigonometric-functions
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“球谐函数”显式引用“三角函数（III.92）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 318
  count: 1
  evidence_en:
  - linear combinations of the trigonometric functions [III.92] sin nθ and cos nθ , or, equivalently, as sums of ∞
math_content_version: 0.5.0
source_catalog_id: concept-spherical-harmonics
definition_count: 6
theory_statement_count: 1
formula_count: 44
concept_marker_count: 16
expanded_reference_count: 9
formula_confidence:
  high: 35
  low: 8
  medium: 1
---

# 球谐函数

> English: **Spherical Harmonics**

## 概览

球面上拉普拉斯算子的特征函数，用于角向频率分解。

## 知识地图坐标

- 类型：**数学概念**
- 分支：**分析**
- 原书位置：**III.87**
- 书中页码：**295**
- PDF 页码：**318**

## 核心问题

- 极限是否存在？
- 误差能否被控制？

## 直接联系

- **归属** → **分析**：球谐函数在本图中主要归入分析。
- **特征函数** → **谱**：球谐函数是球面拉普拉斯算子的特征函数。
- **书内交叉引用** → **特征值与特征向量**：原书在“球谐函数”中显式指向“特征值与特征向量”（聚合 1 次）。
- **书内交叉引用** → **傅里叶变换**：原书在“球谐函数”中显式指向“傅里叶变换”（聚合 1 次）。
- **书内交叉引用** → **希尔伯特空间**：原书在“球谐函数”中显式指向“希尔伯特空间”（聚合 1 次）。
- **书内交叉引用** → **偏微分方程**：原书在“球谐函数”中显式指向“偏微分方程”（聚合 1 次）。
- **书内交叉引用** → **希尔伯特空间上算子的性质**：原书在“球谐函数”中显式指向“希尔伯特空间上算子的性质”（聚合 1 次）。
- **书内交叉引用** → **四元数、八元数与赋范除代数**：原书在“球谐函数”中显式指向“四元数、八元数与赋范除代数”（聚合 1 次）。
- **书内交叉引用** → **黎曼度量**：原书在“球谐函数”中显式指向“黎曼度量”（聚合 1 次）。
- **书内交叉引用** → **特殊函数**：原书在“球谐函数”中显式指向“特殊函数”（聚合 1 次）。
- **书内交叉引用** → **三角函数**：原书在“球谐函数”中显式指向“三角函数”（聚合 1 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# 球谐函数：完整数学理论卡

> English: **Spherical Harmonics**

## 来源与覆盖

- **原书位置:** III.87
- **数学分支:** analysis
- **定义陈述:** 6
- **理论陈述:** 1
- **公式:** 44
- **概念标记:** 16
- **显式引用:** 9

## 严谨定义与定义性陈述

### D1. F(e i θ

- **英文术语:** F(e i θ
- **证据位置:** PDF p.318-320; confidence `medium`

**中文结构化表述：** “F(e i θ”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> A typical point on the circle has the form e i θ, and we define F(e i θ) to be f(θ).

### D2. Definition 2

- **英文术语:** Definition 2
- **证据位置:** PDF p.318-320; confidence `high`

**中文结构化表述：** “”的严格含义由下列英文陈述给出。

**原文严谨表述：**

> The answer is that they are the characters of T, which means that they are the only nonzero continuous complex-valued functions defined on T that satisfy the relation φ(zw) = φ(z)φ(w) for every z and w in T.

### D3. Definition 3

- **英文术语:** Definition 3
- **证据位置:** PDF p.318-320; confidence `medium`

**中文结构化表述：** “”的严格含义由下列英文陈述给出。

**原文严谨表述：**

> Basically, this means that if f is an integrable function from S to R, then S f(x) d μ is its average.

### D4. Laplace-Beltrami

- **英文术语:** Laplace-Beltrami
- **证据位置:** PDF p.318-320; confidence `high`

**中文结构化表述：** 原文将该对象命名为“Laplace-Beltrami”；严格条件见英文陈述。

**原文严谨表述：**

> The generalization, denoted Δ M, is called the Laplace-Beltrami operator for M, and its behavior gives one a great deal of information about the geometry of M.

### D5. Laplace-Beltrami

- **英文术语:** Laplace-Beltrami
- **证据位置:** PDF p.318-320; confidence `high`

**中文结构化表述：** 原文将该对象命名为“Laplace-Beltrami”；严格条件见英文陈述。

**原文严谨表述：**

> In particular, the Laplace-Beltrami operator can be defined for the sphere S d - 1, where it is called simply the Beltrami operator.

### D6. spherical Radon transform

- **英文术语:** spherical Radon transform
- **证据位置:** PDF p.318-320; confidence `high`

**中文结构化表述：** “spherical Radon transform”按英文陈述中的等式、集合或公理条件定义。

**原文严谨表述：**

> A good example is the spherical Radon transform, which is defined as follows.


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. equation-or-identity · PDF p.318 · `high`

$$
\frac{\infty}{n}_{=-\infty} a_{n}e^{i n\theta}.
$$

- **原始转写:** `∞n=-∞aneinθ.`
- **英文上下文:** λ dP, a kind of integral with respect to a Spherical Harmonics ∞ n=-∞aneinθ and we write z for eiθ,
- **转写说明:** clean mathematical typography

### F2. equation-or-identity · PDF p.318 · `high`

$$
\frac{\infty}{n}_{=-\infty} a_{n}e^{i n\theta}
$$

- **原始转写:** `∞n=-∞aneinθ`
- **英文上下文:** ∞ n=-∞aneinθ. 1+ · · · + x2 d= 1)? Is
- **转写说明:** clean mathematical typography

### F3. integral · PDF p.318 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
\int\frac{\infty}{n}_{=-\infty} a_{n}z_{n} z for e^{i \theta} ,
```

- **原始转写:** `∞n=-∞anzn z for eiθ,`
- **英文上下文:** ∞ n=-∞aneinθ. 1+ · · · + x2 d= 1)? Is
- **转写说明:** clean mathematical typography

### F4. equation-or-identity · PDF p.318 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
+ \cdot \cdot \cdot +_{1} x\frac{2}{d}=
```

- **原始转写:** `1+ · · · + xd2=`
- **英文上下文:** ∞ n=-∞anzn. Therefore, if we consider
- **转写说明:** expression appears truncated

### F5. mathematical-expression · PDF p.319 · `medium`

$$
p(x, y, z)
$$

- **原始转写:** `p(x, y, z)`
- **英文上下文:** very easily to higher dimensions. For example, in three dimensions a harmonic polynomial is a polynomial ∂2p ∂y2 + ∂2p
- **转写说明:** fragment, residual prose, or long multi-line expression

### F6. equation-or-identity · PDF p.319 · `high`

$$
S^{1} = T
$$

- **原始转写:** `S1= T`
- **英文上下文:** ference between the sphere S2and the circle S1= T. We
- **转写说明:** clean mathematical typography

### F7. mathematical-expression · PDF p.319 · `high`

$$
\partial ^{2}p \partial y_{2} + \partial ^{2}p
$$

- **原始转写:** `∂2p∂y2 + ∂2p`
- **英文上下文:** p(x, y, z) such that ∂x2 + ∂2p ∂z2 = 0. A spherical harmonic of order n and dimension d is the
- **转写说明:** clean mathematical typography

### F8. mathematical-expression · PDF p.319 · `high`

$$
\partial x_{2} + \partial ^{2}p
$$

- **原始转写:** `∂x2 + ∂2p`
- **英文上下文:** very easily to higher dimensions. For example, in three dimensions a harmonic polynomial is a polynomial ∂2p ∂y2 + ∂2p
- **转写说明:** clean mathematical typography

### F9. equation-or-identity · PDF p.319 · `high`

$$
\partial z_{2} = 0.
$$

- **原始转写:** `∂z2 = 0.`
- **英文上下文:** ∂2p ∂y2 + ∂2p A spherical harmonic of order n and dimension d is the restriction to the sphere Sd-1of a harmonic polynomial
- **转写说明:** clean mathematical typography

### F10. mathematical-expression · PDF p.319 · `high`

$$
S^{d - 1}
$$

- **原始转写:** `Sd-1`
- **英文上下文:** restriction to the sphere Sd-1of a harmonic polynomial
- **转写说明:** clean mathematical typography

### F11. equation-or-identity · PDF p.319 · `high`

$$
S = S^{d - 1}.
$$

- **原始转写:** `S = Sd-1.`
- **英文上下文:** to denote Haar measure on the unit sphere S = Sd-1.
- **转写说明:** clean mathematical typography

### F12. mathematical-expression · PDF p.319 · `high`

$$
f(x)_{S} d\mu
$$

- **原始转写:** `Sf(x) dμ`
- **英文上下文:** Basically, this means that if f is an integrable function from S to R, then (i) Orthogonality. If p and q are spherical harmonics of dimension d, and if they have different degrees,
- **转写说明:** clean mathematical typography

### F13. equation-or-identity · PDF p.319 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
x^{2} + y^{2} =
```

- **原始转写:** `x2+ y2=`
- **英文上下文:** point in S1as (x, y) with x2+ y2= 1, or equiva-
- **转写说明:** expression appears truncated

### F14. equation-or-identity · PDF p.319 · `high`

$$
p(x)q(x)_{S} d\mu = 0.
$$

- **原始转写:** `Sp(x)q(x) dμ = 0.`
- **英文上下文:** of dimension d, and if they have different degrees, then →R that (ii) Completeness. Every function f
- **转写说明:** clean mathematical typography

### F15. mathematical-expression · PDF p.319 · `high`

$$
|_{S}f(x)|^{2}\to d\mu \mathbb{R} that
$$

- **原始转写:** `S|f(x)|2→ dμR that`
- **英文上下文:** then Sp(x)q(x) dμ = 0. belongs to L2(S, μ) (meaning that ∞
- **转写说明:** clean mathematical typography

### F16. mathematical-expression · PDF p.319 · `high`

$$
L^{2}(S, \mu )
$$

- **原始转写:** `L2(S, μ)`
- **英文上下文:** : S S|f(x)|2 dμ exists ∞ n=0Hn (with
- **转写说明:** clean mathematical typography

### F17. equation-or-identity · PDF p.319 · `high`

$$
\frac{\infty}{n}_{= 0} H_{n}
$$

- **原始转写:** `∞n=0Hn`
- **英文上下文:** S|f(x)|2 dμ exists belongs to L2(S, μ) (meaning that harmonic of order n. (iii) Finite-dimensionality of decomposition. For each
- **转写说明:** clean mathematical typography

### F18. equation-or-identity · PDF p.319 · `high`

$$
\theta ^{2} = x^{2} -y^{2},
$$

- **原始转写:** `2θ = x2-y2,`
- **英文上下文:** and y, respectively, cos 2θ = cos2θ -sin2θ = x2-y2,
- **转写说明:** clean mathematical typography

### F19. mathematical-expression · PDF p.319 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
L^{2}(S, \mu )), where H_{n}
```

- **原始转写:** `L2(S, μ)), where Hn`
- **英文上下文:** S|f(x)|2 dμ exists belongs to L2(S, μ) (meaning that harmonic of order n. (iii) Finite-dimensionality of decomposition. For each
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F20. equation-or-identity · PDF p.319 · `high`

$$
x^{2} -y^{2} = 2x^{2} -1 = 1 -2y^{2},
$$

- **原始转写:** `x2-y2= 2x2-1 = 1 -2y2,`
- **英文上下文:** and so on. (Note that x2-y2= 2x2-1 = 1 -2y2,
- **转写说明:** clean mathematical typography

### F21. mathematical-expression · PDF p.319 · `high`

$$
\partial ^{2}p \partial y_{2}.
$$

- **原始转写:** `∂2p∂y2.`
- **英文上下文:** [I.3 §5.4] Δp = 0, where Δp stands for ∂x2 + ∂2p and ∂2p/∂y2= -2, so x2-y2is, as we would hope, a harmonic polynomial. Since the Laplacian Δ is a lin-
- **转写说明:** clean mathematical typography

### F22. equation-or-identity · PDF p.319 · `high`

$$
p(x, y) = x^{2} -y^{2}, \text{then} \partial ^{2}p/\partial x^{2} = 2
$$

- **原始转写:** `p(x, y) = x2-y2, then ∂2p/∂x2= 2`
- **英文上下文:** [I.3 §5.4] Δp = 0, where Δp stands for ∂x2 + ∂2p and ∂2p/∂y2= -2, so x2-y2is, as we would hope, a harmonic polynomial. Since the Laplacian Δ is a lin-
- **转写说明:** clean mathematical typography

### F23. mathematical-expression · PDF p.319 · `high`

$$
x^{2} -y^{2}
$$

- **原始转写:** `x2-y2`
- **英文上下文:** and ∂2p/∂y2= -2, so x2-y2is, as we would hope,
- **转写说明:** clean mathematical typography

### F24. equation-or-identity · PDF p.319 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
\partial ^{2}p/\partial y^{2} = -
```

- **原始转写:** `∂2p/∂y2= -`
- **英文上下文:** and ∂2p/∂y2= -2, so x2-y2is, as we would hope,
- **转写说明:** expression appears truncated

### F25. mathematical-expression · PDF p.319 · `high`

$$
\lambda ^{n}p(x, y)
$$

- **原始转写:** `λnp(x, y)`
- **英文上下文:** always equal to λnp(x, y). For example, x3-3xy2
- **转写说明:** clean mathematical typography

### F26. mathematical-expression · PDF p.319 · `high`

$$
x^{3} -3xy^{2}
$$

- **原始转写:** `x3-3xy2`
- **英文上下文:** always equal to λnp(x, y). For example, x3-3xy2
- **转写说明:** clean mathematical typography

### F27. mathematical-expression · PDF p.319 · `high`

$$
-n(n + d -2)
$$

- **原始转写:** `-n(n + d -2)`
- **英文上下文:** -n(n + d -2). (Notice that the second derivative of
- **转写说明:** clean mathematical typography

### F28. mathematical-expression · PDF p.319 · `high`

$$
x^{3} -3xy^{2},
$$

- **原始转写:** `x3-3xy2,`
- **英文上下文:** form A cos nθ + B sin nθ. The polynomial x3-3xy2,
- **转写说明:** clean mathematical typography

### F29. mathematical-expression · PDF p.319 · `high`

$$
n\theta + B
$$

- **原始转写:** `nθ + B`
- **英文上下文:** form A cos nθ + B sin nθ. The polynomial x3-3xy2,
- **转写说明:** clean mathematical typography

### F30. definition · PDF p.320 · `high`

$$
\Delta p = 0, \text{and} p(x, y, z) p(x, y, z) = 3x^{2} - =1 everywhere on 2x^{2} -y^{2} -z^{2} \text{then} S^{2},
$$

- **原始转写:** `Δp = 0, and p(x, y, z) p(x, y, z) = 3x2- =1 everywhere on 2x2-y2-z2then S2,`
- **英文上下文:** in x that are equal to spherical harmonics of dimenelementary) definition of spherical harmonics. This deftor is self-adjoint, explains many of the important propsince x2+y2+z2= 1. Therefore, 3x2-1 is a Legendre
- **转写说明:** clean mathematical typography

### F31. equation-or-identity · PDF p.320 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
x^{2}+y^{2} +z^{2} =
```

- **原始转写:** `x2+y2+z2=`
- **英文上下文:** since x2+y2+z2= 1. Therefore, 3x2-1 is a Legendre
- **转写说明:** expression appears truncated

### F32. mathematical-expression · PDF p.320 · `high`

$$
a_{n \in \mathbb{Z} n}
$$

- **原始转写:** `n∈Zan`
- **英文上下文:** n∈Zaneinθ, then the derivative of
- **转写说明:** clean mathematical typography

### F33. mathematical-expression · PDF p.320 · `high`

$$
na_{n \in \mathbb{Z} n}e^{i n\theta}. Writing ^f(n) \text{and} !
$$

- **原始转写:** `n∈Znaneinθ. Writing ^f(n) and!`
- **英文上下文:** and we write it as orders are orthogonal, the polynomials just described f′(n) for the nth f is
- **转写说明:** clean mathematical typography

### F34. mathematical-expression · PDF p.320 · `high`

$$
f^{\\text{prime}}(n)
$$

- **原始转写:** `f′(n)`
- **英文上下文:** orders are orthogonal, the polynomials just described n∈Znaneinθ. Writing ^f(n) and! f is also satisfy certain orthogonality relations. When one
- **转写说明:** clean mathematical typography

### F35. equation-or-identity · PDF p.320 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
f^{′}(n) = nf(n)^
```

- **原始转写:** `f′(n) = nf(n)^`
- **英文上下文:** f′(n) = nf(n)^, which tells us that to differentiate
- **转写说明:** clean mathematical typography

### F36. transform · PDF p.320 · `high`

$$
g(n) = n
$$

- **原始转写:** `g(n) = n`
- **英文上下文:** transform pointwise by the function g(n) = n. This
- **转写说明:** clean mathematical typography

### F37. transform · PDF p.320 · `high`

$$
(\mathbb{R}^{2 n}, \omega _{0}).
$$

- **原始转写:** `(R2n, ω0).`
- **英文上下文:** etry is based on the geometry of the so-called linear transform. More generally, any transform T of the form Sw(x · y)f(y) dμ(y), where w is a suitable Tf(x) =
- **转写说明:** clean mathematical typography

### F38. transform · PDF p.320 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
Tf(x) =
```

- **原始转写:** `Tf(x) =`
- **英文上下文:** transform. More generally, any transform T of the form symplectic space (R2n, ω0). function (or generalized function), is diagonalized by Given two vectors v
- **转写说明:** expression appears truncated

### F39. transform · PDF p.320 · `high`

$$
w(x_{S} \cdot y)f(y) d\mu (y), \text{where} w
$$

- **原始转写:** `Sw(x · y)f(y) dμ(y), where w`
- **英文上下文:** transform. More generally, any transform T of the form symplectic space (R2n, ω0). function (or generalized function), is diagonalized by Given two vectors v
- **转写说明:** clean mathematical typography

### F40. mathematical-expression · PDF p.320 · `high`

$$
\omega _{0}(v, v^{\\text{prime}})
$$

- **原始转写:** `ω0(v, v′)`
- **英文上下文:** in the plane R2, the signed area ω0(v, v′) of the
- **转写说明:** clean mathematical typography

### F41. equation-or-identity · PDF p.320 · `low`

$$
\omega _{0}(v, v^{\\text{prime}}) = v^{\\text{prime}}\cdot Jv, \text{where} J is the 2 \times
$$

- **原始转写:** `ω0(v, v′) = v′· Jv, where J is the 2 ×`
- **英文上下文:** It can also be written using matrices and inner products shev polynomials are those polynomials in x that are also spherical harmonics of dimension 2: that is, that are equal on S1to homogeneous harmonic polynomials
- **转写说明:** expression appears truncated

### F42. transform · PDF p.320 · `high`

$$
A :\mathbb{R}^{2} \to \mathbb{R}^{2}
$$

- **原始转写:** `A : R2→R2`
- **英文上下文:** If a linear transformation A : R2→R2is area preserv-
- **转写说明:** clean mathematical typography

### F43. mathematical-expression · PDF p.320 · `high`

$$
x^{3} -3x
$$

- **原始转写:** `x3-3x`
- **英文上下文:** tion 4x3-3x, so 4x3-3x is a Chebyshev polyno-
- **转写说明:** clean mathematical typography

### F44. equation-or-identity · PDF p.320 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
\omega _{0}(Av, Av^{′}) =
```

- **原始转写:** `ω0(Av, Av′) =`
- **英文上下文:** ing and orientation preserving, then ω0(Av, Av′) =
- **转写说明:** expression appears truncated


## 定理、命题与理论陈述

### T1. 公式性陈述 · PDF p.318-320 · `medium`

**中文导读：** 这是“球谐函数”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> The eigenvalue associated with a given spherical harmonic can be calculated by the so-called Funk-Hecke formula.


## 数学概念清单

- **harmonic — harmonic** · PDF p.319
- **homogeneous — homogeneous** · PDF p.319
- **spherical harmonic — spherical harmonic** · PDF p.319
- **order — order** · PDF p.319
- **维数 — dimension** · PDF p.319
- **Haar measure — Haar measure** · PDF p.319
- **Laplace-Beltrami — Laplace-Beltrami** · PDF p.319
- **算子 — operator** · PDF p.319
- **Beltrami — Beltrami** · PDF p.319
- **spherical Radon transform — spherical Radon transform** · PDF p.320
- **Kähler 流形 — Kähler manifolds** · PDF p.320
- **线性 — linear** · PDF p.320
- **辛空间 — symplectic space** · PDF p.320
- **signed area — signed area** · PDF p.320
- **Funk-Hecke 公式 — Funk-Hecke formula** · PDF p.320
- **F(e i θ — F(e i θ** · PDF p.318

## 展开的原书交叉引用

### R1. Eigenvalues and Eigenvectors (I.3 §4.3)

- **对应英文:** Eigenvalues and Eigenvectors
- **图谱节点:** `section-article-i-3-some-fundamental-mathematical-definitions-4-3-eigenvalues-and-eigenvectors-49008f3`
- **出现次数:** 1
- **证据 PDF 页:** 319
> 原文在 PDF 第 319 页显式引用“Eigenvalues and Eigenvectors（I.3 §4.3）”。

### R2. 偏微分方程 (I.3 §5.4)

- **对应英文:** Partial Differential Equations
- **图谱节点:** `section-article-i-3-some-fundamental-mathematical-definitions-5-4-partial-differential-equations-ae45c9a`
- **出现次数:** 1
- **证据 PDF 页:** 319
> 原文在 PDF 第 319 页显式引用“偏微分方程（I.3 §5.4）”。

### R3. Riemannian Metrics (I.3 §6.10)

- **对应英文:** Riemannian Metrics
- **图谱节点:** `section-article-i-3-some-fundamental-mathematical-definitions-6-10-riemannian-metrics-47fe301`
- **出现次数:** 1
- **证据 PDF 页:** 319
> 原文在 PDF 第 319 页显式引用“Riemannian Metrics（I.3 §6.10）”。

### R4. 傅里叶变换 (III.27)

- **对应英文:** The Fourier Transform
- **图谱节点:** `concept-fourier-transform`
- **出现次数:** 1
- **证据 PDF 页:** 318
> 原文在 PDF 第 318 页显式引用“傅里叶变换（III.27）”。

### R5. 希尔伯特空间 (III.37)

- **对应英文:** Hilbert Spaces
- **图谱节点:** `concept-hilbert-spaces`
- **出现次数:** 1
- **证据 PDF 页:** 319
> 原文在 PDF 第 319 页显式引用“希尔伯特空间（III.37）”。

### R6. Properties of Operators Defined on a Hilbert Space (III.50 §3)

- **对应英文:** Properties of Operators Defined on a Hilbert Space
- **图谱节点:** `section-concept-linear-operators-3-properties-of-operators-defined-on-a-hilbert-spa-0053464`
- **出现次数:** 1
- **证据 PDF 页:** 320
> 原文在 PDF 第 320 页显式引用“Properties of Operators Defined on a Hilbert Space（III.50 §3）”。

### R7. 四元数、八元数与赋范除代数 (III.76)

- **对应英文:** Quaternions, Octonions, and Normed Division Algebras
- **图谱节点:** `concept-division-algebras`
- **出现次数:** 1
- **证据 PDF 页:** 319
> 原文在 PDF 第 319 页显式引用“四元数、八元数与赋范除代数（III.76）”。

### R8. 特殊函数 (III.85)

- **对应英文:** Special Functions
- **图谱节点:** `concept-special-functions`
- **出现次数:** 1
- **证据 PDF 页:** 320
> 原文在 PDF 第 320 页显式引用“特殊函数（III.85）”。

### R9. 三角函数 (III.92)

- **对应英文:** Trigonometric Functions
- **图谱节点:** `concept-trigonometric-functions`
- **出现次数:** 1
- **证据 PDF 页:** 318
> 原文在 PDF 第 318 页显式引用“三角函数（III.92）”。


## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
