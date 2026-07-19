---
id: section-field-numerical-analysis-4-numerical-linear-algebra-a6db6da
lang: cn
name: 数值线性代数
name_other: Numerical Linear Algebra
name_cn: 数值线性代数
name_en: Numerical Linear Algebra
kind: section
kind_label: 原文章节
branch: computation
branch_name: 计算、算法与数值
summary: 本节围绕“数值线性代数”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“数值分析”以及计算、算法与数值知识体系中的位置。
summary_cn: 本节围绕“数值线性代数”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“数值分析”以及计算、算法与数值知识体系中的位置。
summary_en: Within “Numerical Analysis,” this section develops the topic's definitions, questions, examples, and conceptual
  relationships for “Numerical Linear Algebra.” It is indexed as part of Computation, Algorithms & Numerics and connected
  to the source hierarchy and every explicit cross-reference detected in the book.
intuition: ''
objects:
- Gaussian elimi
- nation
- lower-triangular upper
- triangularization
- QR 因子分解
- Gram-Schmidt orthog
- onalization
- piv
- triangular
- oting
- orthogonalization
- orthogonal tri
- angularization
- eigenvalue 分解
- QR 算法
- cubically
- 数值 Recipes
- singular 值分解
- condition 数
- Krylov subspace iterations
- quadrature
- Krylov subspace
- Newton
- Cotes 公式
- Runge
- phenomenon
- Gauss quadrature
- Clenshaw-Curtis quadrature
- precon
- ditioning
key_ideas: []
questions:
- 问题是否可计算？
- 算法需要多少时间和空间？
- 近似误差是否稳定？
section: IV.21 §4
book_page: 606
book_page_end: 609
pdf_page: 629
pdf_page_end: 632
author: Lloyd N. Trefethen
status: null
status_cn: null
status_en: null
level: 3
value: 2.45
color: '#8b5cf6'
keywords:
- 数值线性代数
- Numerical Linear Algebra
- IV.21 §4
- 数值分析
- Numerical Analysis
- Gaussian elimi
- nation
- lower-triangular upper
- triangularization
- QR 因子分解
- Gram-Schmidt orthog
- onalization
- piv
- triangular
- oting
- orthogonalization
- orthogonal tri
- angularization
- eigenvalue 分解
- QR 算法
- cubically
- 数值 Recipes
- singular 值分解
- condition 数
- Krylov subspace iterations
- quadrature
- Krylov subspace
- Newton
- Cotes 公式
- Runge
- phenomenon
- Gauss quadrature
- Clenshaw-Curtis quadrature
- precon
- ditioning
- Adams formu
- las
- multistep 方法
source_synopsis_en: ''
outline: []
parent: field-numerical-analysis
parent_article: field-numerical-analysis
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: 21a3aea90fefd37ccb167e3837836af095d18ec8578afab1c98f5ff881b8c5eb
source_character_count: 12945
content_path: cn/computation/section-field-numerical-analysis-4-numerical-linear-algebra-a6db6da.md
relations:
- target: field-numerical-analysis
  type: belongs_to
  label: 归属
  note: “数值线性代数”是“数值分析”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: concept-hilbert-spaces
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“数值线性代数”显式引用“希尔伯特空间（III.37）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 631
  count: 1
  evidence_en:
  - dard route to determining the norm [III.62] ∥ A ∥= σ 1 (here ∥·∥ is the hilbert space [III.37] or “2” norm), the norm
    of the inverse ∥ A - 1 ∥= 1 /σ n in the case where A
- target: concept-banach-spaces
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“数值线性代数”显式引用“赋范空间与巴拿赫空间（III.62）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 631
  count: 1
  evidence_en:
  - that does not square A . Computing the SVD is the standard route to determining the norm [III.62] ∥ A ∥= σ 1 (here ∥·∥
    is the hilbert space [III.37] or “2” norm), the
- target: section-concept-linear-operators-3-properties-of-operators-defined-on-a-hilbert-spa-0053464
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“数值线性代数”显式引用“Properties of Operators Defined on a Hilbert Space（III.50 §3）”，聚合 3 次。
  directed: true
  weight: 0.56
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 630
  - 631
  count: 3
  evidence_en:
  - 'numerical linear algebra expanded in another direction: the use of algorithms based on orthogonal [III.50 §3] or unitary
    [III.50 §3] matrices, that is, real matrices'
  - the use of algorithms based on orthogonal [III.50 §3] or unitary [III.50 §3] matrices, that is, real matrices with Q -
    1 = Q T or complex ones with Q - 1 = Q ∗ , where
  - the eigenvalue decomposition . In the special case in which A is hermitian [III.50 §3], a complete set of orthonormal
    eigenvectors always exists, giving
math_content_version: 0.5.0
source_catalog_id: section-field-numerical-analysis-4-numerical-linear-algebra-a6db6da
definition_count: 0
theory_statement_count: 6
formula_count: 29
concept_marker_count: 33
expanded_reference_count: 3
formula_confidence:
  high: 29
---

# 数值线性代数

> English: **Numerical Linear Algebra**

## 概览

本节围绕“数值线性代数”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“数值分析”以及计算、算法与数值知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**计算、算法与数值**
- 原书位置：**IV.21 §4**
- 书中页码：**606**
- PDF 页码：**629**
- 作者：**Lloyd N. Trefethen**
- 所属文章：**数值分析** / Numerical Analysis

## 核心问题

- 问题是否可计算？
- 算法需要多少时间和空间？
- 近似误差是否稳定？

## 直接联系

- **归属** → **数值分析**：“数值线性代数”是“数值分析”之下的原文章节节点。
- **书内交叉引用** → **希尔伯特空间**：原书在“数值线性代数”中显式指向“希尔伯特空间”（聚合 1 次）。
- **书内交叉引用** → **赋范空间与巴拿赫空间**：原书在“数值线性代数”中显式指向“赋范空间与巴拿赫空间”（聚合 1 次）。
- **书内交叉引用** → **希尔伯特空间上算子的性质**：原书在“数值线性代数”中显式指向“希尔伯特空间上算子的性质”（聚合 3 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# Numerical Linear Algebra：完整数学理论卡

> English: **Numerical Linear Algebra**

## 来源与覆盖

- **原书位置:** IV.21 §4
- **数学分支:** computation
- **定义陈述:** 0
- **理论陈述:** 6
- **公式:** 29
- **概念标记:** 33
- **显式引用:** 3

## 严谨定义与定义性陈述

本条目未检测到显式定义句；请结合下方理论陈述与公式阅读。

## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. matrix · PDF p.629 · `high`

$$
Ax = b
$$

- **原始转写:** `Ax = b`
- **英文上下文:** Ax = b, where A is an n×n matrix and x and b are col-
- **转写说明:** clean mathematical typography

### F2. inequality · PDF p.630 · `high`

$$
|ℓ_{ij} | \le
$$

- **原始转写:** `|ℓij| ⩽`
- **英文上下文:** then L has the additional property |ℓij| ⩽1 for all i
- **转写说明:** clean mathematical typography

### F3. equation-or-identity · PDF p.630 · `high`

$$
m_{21} = -\alpha
$$

- **原始转写:** `m21 = -α`
- **英文上下文:** with the additional nonzero entry m21 = -α. Further
- **转写说明:** clean mathematical typography

### F4. matrix · PDF p.630 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
MA = U with M = M_{k} \cdot \cdot \cdot M_{2}M_{1}
```

- **原始转写:** `MA = U with M = Mk · · · M2M1`
- **英文上下文:** If k steps convert A to an upper-triangular matrix U, ces, Gaussian elimination is still unstable, even with ancy represents an embarrassing gap at the heart of A = LU.
- **转写说明:** clean mathematical typography

### F5. matrix · PDF p.630 · `high`

$$
L = M^{- 1},
$$

- **原始转写:** `L = M-1,`
- **英文上下文:** If k steps convert A to an upper-triangular matrix U, ces, Gaussian elimination is still unstable, even with ancy represents an embarrassing gap at the heart of A = LU.
- **转写说明:** clean mathematical typography

### F6. equation-or-identity · PDF p.630 · `high`

$$
A = LU.
$$

- **原始转写:** `A = LU.`
- **英文上下文:** setting L = M-1, ancy represents an embarrassing gap at the heart of numerical analysis. Experiments suggest that the fraction of matrices (for example, among random matri-
- **转写说明:** clean mathematical typography

### F7. mathematical-expression · PDF p.630 · `high`

$$
\rho n^{1 / 2}
$$

- **原始转写:** `ρn1/2`
- **英文上下文:** by a factor greater than ρn1/2is in a certain sense expo-
- **转写说明:** clean mathematical typography

### F8. equation-or-identity · PDF p.630 · `high`

$$
Q^{- 1} = Q
$$

- **原始转写:** `Q-1= Q`
- **英文上下文:** with Q-1= QTor complex ones with Q-1= Q∗, where
- **转写说明:** clean mathematical typography

### F9. equation-or-identity · PDF p.630 · `high`

$$
Q^{- 1} = Q^{\ast}
$$

- **原始转写:** `Q-1= Q∗`
- **英文上下文:** with Q-1= QTor complex ones with Q-1= Q∗, where
- **转写说明:** clean mathematical typography

### F10. matrix · PDF p.630 · `high`

$$
A = QR,
$$

- **原始转写:** `A = QR,`
- **英文上下文:** via orthogonal operations: one aims at R and gets Q and P is a permutation matrix, i.e., the identity matrix
- **转写说明:** clean mathematical typography

### F11. matrix · PDF p.630 · `high`

$$
PA = LU,
$$

- **原始转写:** `PA = LU,`
- **英文上下文:** elimination with pivoting is this approach, by applying a succession of elementary matrix operations each of which reflects Rmacross a hyperplane, one reduces A to upper-triangular form
- **转写说明:** clean mathematical typography

### F12. matrix · PDF p.631 · `high`

$$
AX = XD,
$$

- **原始转写:** `AX = XD,`
- **英文上下文:** matrix D whose diagonal entries are the corresponding eigenvalues, we obtain and hence, since X is nonsingular, A = XDX-1,
- **转写说明:** clean mathematical typography

### F13. equation-or-identity · PDF p.631 · `high`

$$
A = XDX^{- 1},
$$

- **原始转写:** `A = XDX-1,`
- **英文上下文:** AX = XD, and hence, since X is nonsingular, the eigenvalue decomposition. In the special case in which A is hermitian [III.50 §3], a complete set of
- **转写说明:** clean mathematical typography

### F14. inequality · PDF p.631 · `high`

$$
m \ge n
$$

- **原始转写:** `m ⩾n`
- **英文上下文:** made famous by Golub and other numerical analysts beginning in around 1965. If A is an m × n matrix with where U is m×n with orthonormal columns, V is n×n and unitary, and Σ is diagonal with diagonal entries
- **转写说明:** clean mathematical typography

### F15. matrix · PDF p.631 · `high`

$$
A = U\Sigma V^{\ast},
$$

- **原始转写:** `A = UΣV∗,`
- **英文上下文:** made famous by Golub and other numerical analysts beginning in around 1965. If A is an m × n matrix with where U is m×n with orthonormal columns, V is n×n and unitary, and Σ is diagonal with diagonal entries
- **转写说明:** clean mathematical typography

### F16. equation-or-identity · PDF p.631 · `high`

$$
A = QDQ^{\ast},
$$

- **原始转写:** `A = QDQ∗,`
- **英文上下文:** which A is hermitian [III.50 §3], a complete set of orthonormal eigenvectors always exists, giving where Q is unitary. The standard algorithm for computing these factorizations was developed in the early
- **转写说明:** clean mathematical typography

### F17. inequality · PDF p.631 · `high`

$$
\sigma _{1} \ge \sigma _{2} \ge \cdot \cdot \cdot \ge \sigma _{n} \ge
$$

- **原始转写:** `σ1 ⩾σ2 ⩾· · · ⩾σn ⩾`
- **英文上下文:** σ1 ⩾σ2 ⩾· · · ⩾σn ⩾0. One could compute the
- **转写说明:** clean mathematical typography

### F18. equation-or-identity · PDF p.631 · `high`

$$
∥A∥= \sigma _{1}
$$

- **原始转写:** `∥A∥= σ1`
- **英文上下文:** dard route to determining the norm [III.62] ∥A∥= σ1
- **转写说明:** clean mathematical typography

### F19. equation-or-identity · PDF p.631 · `high`

$$
∥A^{- 1} ∥= 1/\sigma _{n}
$$

- **原始转写:** `∥A-1∥= 1/σn`
- **英文上下文:** norm of the inverse ∥A-1∥= 1/σn in the case where A
- **转写说明:** clean mathematical typography

### F20. equation-or-identity · PDF p.631 · `high`

$$
\kappa (A) = ∥A∥∥A^{- 1} ∥= \sigma _{1}/\sigma _{n}.
$$

- **原始转写:** `κ(A) = ∥A∥∥A-1∥= σ1/σn.`
- **英文上下文:** is square and nonsingular, or their product, known as the condition number, It is also a step in an extraordinary variety of further computational problems including rank-deficient
- **转写说明:** clean mathematical typography

### F21. mathematical-expression · PDF p.632 · `high`

$$
x \in \mathbb{R}^{n}
$$

- **原始转写:** `x ∈Rn`
- **英文上下文:** x ∈Rnthat satisfies a certain variational property such
- **转写说明:** clean mathematical typography

### F22. matrix · PDF p.632 · `high`

$$
x_{2}^{T}Ax -x^{T}b
$$

- **原始转写:** `2xTAx -xTb`
- **英文上下文:** 1990. Is there a “fast matrix inverse” in store for us? as minimizing1 symmetric positive definite) or being a stationary point of (xTAx)/(xTx) (for solving Ax = λx if A is symmet-
- **转写说明:** clean mathematical typography

### F23. matrix · PDF p.632 · `high`

$$
Ax = b \text{if} A
$$

- **原始转写:** `Ax = b if A`
- **英文上下文:** 1990. Is there a “fast matrix inverse” in store for us? as minimizing1 symmetric positive definite) or being a stationary point of (xTAx)/(xTx) (for solving Ax = λx if A is symmet-
- **转写说明:** clean mathematical typography

### F24. mathematical-expression · PDF p.632 · `high`

$$
(x^{T}Ax)/(x^{T}x)
$$

- **原始转写:** `(xTAx)/(xTx)`
- **英文上下文:** 2xTAx -xTb (for solving Ax = b if A is symmetric positive definite) or being a stationary point Long before much attention was paid to linear algeric). Now if Kk is a k-dimensional subspace of Rnwith
- **转写说明:** clean mathematical typography

### F25. equation-or-identity · PDF p.632 · `high`

$$
Ax = \lambda x \text{if} A
$$

- **原始转写:** `Ax = λx if A`
- **英文上下文:** 2xTAx -xTb (for solving Ax = b if A is symmetric positive definite) or being a stationary point Long before much attention was paid to linear algeric). Now if Kk is a k-dimensional subspace of Rnwith
- **转写说明:** clean mathematical typography

### F26. equation-or-identity · PDF p.632 · `high`

$$
K_{k}(A, q) = span(q, Aq,..., A^{k - 1} q)
$$

- **原始转写:** `Kk(A, q) = span(q, Aq,..., Ak-1q)`
- **英文上下文:** The magical choice of Kk is a Krylov subspace newton [VI.14], and even to archimedes [VI.3]. The classic quadrature formulas are derived from the idea of interpolating data at n + 1 points by a polynomial
- **转写说明:** clean mathematical typography

### F27. inequality · PDF p.632 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
\le j \le n
```

- **原始转写:** `⩽j ⩽n`
- **英文上下文:** polation points become cos(jπ/n), 0 ⩽j ⩽n. This
- **转写说明:** clean mathematical typography

### F28. matrix · PDF p.632 · `high`

$$
MAx = Mb
$$

- **原始转写:** `MAx = Mb`
- **英文上下文:** as Around 1850 another problem of analysis began to get attention: the solution of ODEs. The Adams formufor some nonsingular matrix M. If M is well chosen,
- **转写说明:** clean mathematical typography

### F29. mathematical-expression · PDF p.632 · `high`

$$
O(n^{\alpha})
$$

- **原始转写:** `O(nα)`
- **英文上下文:** A be inverted in O(nα) operations for every α > 2?
- **转写说明:** clean mathematical typography


## 定理、命题与理论陈述

### T1. 公式性陈述 · PDF p.629-632 · `medium`

**中文导读：** 这是“Numerical Linear Algebra”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> This operation can be interpreted as the multiplication of A on the left by the lower-triangular matrix M 1 consisting of the identity with the additional nonzero entry m 21 = - α.

### T2. 公式性陈述 · PDF p.629-632 · `medium`

**中文导读：** 这是“Numerical Linear Algebra”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> The matrix factorization corresponding to Gaussian elimination with pivoting is PA = LU, where U is upper-triangular, L is unit lower-triangular, and P is a permutation matrix, i.e., the identity matrix with permuted rows.

### T3. 定理 · PDF p.629-632 · `high`

**中文导读：** 这是“Numerical Linear Algebra”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Experiments suggest that the fraction of matrices (for example, among random matrices with independent normally distributed entries) for which Gaussian elimination amplifies rounding errors by a factor greater than ρn 1 / 2 is in a certain sense exponentially small as a function of ρ as ρ →∞, where n is the dimension, but a theorem to this effect has never been proved.

### T4. 公式性陈述 · PDF p.629-632 · `medium`

**中文导读：** 这是“Numerical Linear Algebra”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> One can interpret this formula as a matrix expression of the familiar idea of Gram-Schmidt orthogonalization, in which the columns q 1, q 2,... of Q are determined one after another.

### T5. 公式性陈述 · PDF p.629-632 · `medium`

**中文导读：** 这是“Numerical Linear Algebra”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Because polynomials of degree 5 or more cannot be solved by a formula, we know that eigenvalues cannot generally be computed in closed form.

### T6. 理论陈述 · PDF p.629-632 · `medium`

**中文导读：** 这是“Numerical Linear Algebra”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> The QR algorithm is therefore necessarily an iterative one, involving a sequence of QR factorizations that is in principle infinite.


## 数学概念清单

- **Gaussian elimi — Gaussian elimi-** · PDF p.629
- **nation — nation** · PDF p.629
- **lower-triangular upper — lower-triangular upper-** · PDF p.630
- **triangularization — triangularization** · PDF p.630
- **QR 因子分解 — QR factorization** · PDF p.630
- **Gram-Schmidt orthog — Gram-Schmidt orthog-** · PDF p.630
- **onalization — onalization** · PDF p.630
- **piv — piv-** · PDF p.630
- **triangular — triangular** · PDF p.630
- **oting — oting** · PDF p.630
- **orthogonalization — orthogonalization** · PDF p.630
- **orthogonal tri — orthogonal tri-** · PDF p.630
- **angularization — angularization** · PDF p.630
- **eigenvalue 分解 — eigenvalue decomposition** · PDF p.631
- **QR 算法 — QR algorithm** · PDF p.631
- **cubically — cubically** · PDF p.631
- **数值 Recipes — Numerical Recipes** · PDF p.631
- **singular 值分解 — singular value decomposition** · PDF p.631
- **condition 数 — condition number** · PDF p.631
- **Krylov subspace iterations — Krylov subspace iterations** · PDF p.631
- **quadrature — quadrature** · PDF p.632
- **Krylov subspace — Krylov subspace** · PDF p.632
- **Newton — Newton-** · PDF p.632
- **Cotes 公式 — Cotes formulas** · PDF p.632
- **Runge — Runge** · PDF p.632
- **phenomenon — phenomenon** · PDF p.632
- **Gauss quadrature — Gauss quadrature** · PDF p.632
- **Clenshaw-Curtis quadrature — Clenshaw-Curtis quadrature** · PDF p.632
- **precon — precon-** · PDF p.632
- **ditioning — ditioning** · PDF p.632
- **Adams formu — Adams formu-** · PDF p.632
- **las — las** · PDF p.632
- **multistep 方法 — multistep methods** · PDF p.632

## 展开的原书交叉引用

### R1. Properties of Operators Defined on a Hilbert Space (III.50 §3)

- **对应英文:** Properties of Operators Defined on a Hilbert Space
- **图谱节点:** `section-concept-linear-operators-3-properties-of-operators-defined-on-a-hilbert-spa-0053464`
- **出现次数:** 3
- **证据 PDF 页:** 630, 631
> 原文在 PDF 第 630 页显式引用“Properties of Operators Defined on a Hilbert Space（III.50 §3）”。
> 原文在 PDF 第 631 页显式引用“Properties of Operators Defined on a Hilbert Space（III.50 §3）”。

### R2. 希尔伯特空间 (III.37)

- **对应英文:** Hilbert Spaces
- **图谱节点:** `concept-hilbert-spaces`
- **出现次数:** 1
- **证据 PDF 页:** 631
> 原文在 PDF 第 631 页显式引用“希尔伯特空间（III.37）”。

### R3. 赋范空间与巴拿赫空间 (III.62)

- **对应英文:** Normed Spaces and Banach Spaces
- **图谱节点:** `concept-banach-spaces`
- **出现次数:** 1
- **证据 PDF 页:** 631
> 原文在 PDF 第 631 页显式引用“赋范空间与巴拿赫空间（III.62）”。


## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
