---
id: section-field-operator-algebras-1-the-beginnings-of-operator-theory-1311d14
lang: cn
name: 算子理论的开端
name_other: The Beginnings of Operator Theory
name_cn: 算子理论的开端
name_en: The Beginnings of Operator Theory
kind: section
kind_label: 原文章节
branch: analysis
branch_name: 分析
summary: 本节围绕“算子理论的开端”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“算子代数”以及分析知识体系中的位置。
summary_cn: 本节围绕“算子理论的开端”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“算子代数”以及分析知识体系中的位置。
summary_en: Within “Operator Algebras,” this section develops the topic's definitions, questions, examples, and conceptual
  relationships for “The Beginnings of Operator Theory.” It is indexed as part of Analysis and connected to the source hierarchy
  and every explicit cross-reference detected in the book.
intuition: ''
objects:
- 积分方程
- constant
- square-integrable
- 积分
- 算子
- symmetric
- bounded
- unitary
- self-adjoint
- multiplication 算子
- eigenfunction
- 是
- any
- basis
- spectral 定理
key_ideas: []
questions:
- 极限是否存在？
- 误差能否被控制？
- 函数或算子的谱揭示什么？
section: IV.15 §1
book_page: 510
book_page_end: 511
pdf_page: 533
pdf_page_end: 534
author: Nigel Higson and John Roe
status: null
status_cn: null
status_en: null
level: 3
value: 2.45
color: '#fb7185'
keywords:
- 算子理论的开端
- The Beginnings of Operator Theory
- IV.15 §1
- 算子代数
- Operator Algebras
- 积分方程
- constant
- square-integrable
- 积分
- 算子
- symmetric
- bounded
- unitary
- self-adjoint
- multiplication 算子
- eigenfunction
- 是
- any
- basis
- spectral 定理
source_synopsis_en: ''
outline: []
parent: field-operator-algebras
parent_article: field-operator-algebras
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: 5f3fa732d9b1231dee5ea3116429bf126448472471d96d65d46170878ddd2c1b
source_character_count: 5574
content_path: cn/analysis/section-field-operator-algebras-1-the-beginnings-of-operator-theory-1311d14.md
relations:
- target: field-operator-algebras
  type: belongs_to
  label: 归属
  note: “算子理论的开端”是“算子代数”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: section-article-i-3-some-fundamental-mathematical-definitions-4-3-eigenvalues-and-eigenvectors-49008f3
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“算子理论的开端”显式引用“Eigenvalues and Eigenvectors（I.3 §4.3）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 534
  count: 1
  evidence_en:
  - asserts that there is an orthonormal basis consisting of eigenvectors [I.3 §4.3] for K , or equivalently that there is
    a unitary matrix U such that U - 1 TU is diago-
- target: concept-fourier-transform
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“算子理论的开端”显式引用“傅里叶变换（III.27）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 534
  count: 1
  evidence_en:
  - sin ( 2 kπy) , k = 1 , 2 , . . . . In this case, the theory of fourier series [III.27] tells us that a general function
    f (y) on [ 0 , 1 ] can be expanded as the sum of a series
- target: section-article-i-3-some-fundamental-mathematical-definitions-4-1-homomorphisms-isomorphisms-and-automorphisms-6e68d91
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“算子理论的开端”显式引用“Homomorphisms, Isomorphisms, and Automorphisms（I.3 §4.1）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 533
  count: 1
  evidence_en:
  - when a solution does exist. To use a more technical vocabulary, the dimension of the kernel [I.3 §4.1] of the matrix K
    = { k ji } is equal to the dimension of its
math_content_version: 0.5.0
source_catalog_id: section-field-operator-algebras-1-the-beginnings-of-operator-theory-1311d14
definition_count: 2
theory_statement_count: 3
formula_count: 34
concept_marker_count: 15
expanded_reference_count: 3
formula_confidence:
  high: 27
  low: 4
  medium: 3
---

# 算子理论的开端

> English: **The Beginnings of Operator Theory**

## 概览

本节围绕“算子理论的开端”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“算子代数”以及分析知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**分析**
- 原书位置：**IV.15 §1**
- 书中页码：**510**
- PDF 页码：**533**
- 作者：**Nigel Higson and John Roe**
- 所属文章：**算子代数** / Operator Algebras

## 核心问题

- 极限是否存在？
- 误差能否被控制？
- 函数或算子的谱揭示什么？

## 直接联系

- **归属** → **算子代数**：“算子理论的开端”是“算子代数”之下的原文章节节点。
- **书内交叉引用** → **特征值与特征向量**：原书在“算子理论的开端”中显式指向“特征值与特征向量”（聚合 1 次）。
- **书内交叉引用** → **傅里叶变换**：原书在“算子理论的开端”中显式指向“傅里叶变换”（聚合 1 次）。
- **书内交叉引用** → **同态、同构与自同构**：原书在“算子理论的开端”中显式指向“同态、同构与自同构”（聚合 1 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# The Beginnings of Operator Theory：完整数学理论卡

> English: **The Beginnings of Operator Theory**

## 来源与覆盖

- **原书位置:** IV.15 §1
- **数学分支:** analysis
- **定义陈述:** 2
- **理论陈述:** 3
- **公式:** 34
- **概念标记:** 15
- **显式引用:** 3

## 严谨定义与定义性陈述

### D1. 是

- **英文术语:** is
- **证据位置:** PDF p.533-534; confidence `medium`

**中文结构化表述：** 是 的充要条件为：the single linear con- 0 f (y) d y = 0 is satisfied。

**原文严谨表述：**

> On the other hand, for a general function f, solutions exist if and only if the single linear con- 0 f (y) d y = 0 is satisfied.

### D2. 算子

- **英文术语:** operators
- **证据位置:** PDF p.533-534; confidence `medium`

**中文结构化表述：** “算子”的严格含义由下列英文陈述给出。

**原文严谨表述：**

> (Unitary means that U is invertible and preserves the lengths of vectors: ∥ Uv ∥= ∥ v ∥ for all vectors v.) Hilbert obtained an analogous theory for all symmetric integral operators.


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. equation-or-identity · PDF p.533 · `high`

$$
kk\frac{11}{21}uu\frac{1}{1} + + k k\frac{12}{22}uu\frac{2}{2} + \cdot \cdot \cdot + + \cdot \cdot \cdot + k k\frac{1}{2}\frac{n}{n}uu\frac{n}{n} = = f f\frac{1}{2},,
$$

- **原始转写:** `kk1121uu11 + + k k1222uu22 + · · · + + · · · + k k12nnuunn = = f f12,,`
- **英文上下文:** ness of solutions more precise, consider a general system of linear equations of the form... kn1u1 + kn2u2 + · · · + knnun = fn
- **转写说明:** clean mathematical typography

### F2. matrix · PDF p.533 · `high`

$$
k_{n 1} u_{1} + k_{n 2} u_{2} + \cdot \cdot \cdot + k_{nn} u_{n} = f_{n}
$$

- **原始转写:** `kn1u1 + kn2u2 + · · · + knnun = fn`
- **英文上下文:** k21u1 + k22u2 + · · · + k2nun = f2,... consisting of n equations in n unknowns. The scalars kji form a matrix of coefficients and the problem is to
- **转写说明:** clean mathematical typography

### F3. matrix · PDF p.533 · `high`

$$
K = {k_{ji} }
$$

- **原始转写:** `K = {kji}`
- **英文上下文:** the matrix K = {kji} is equal to the dimension of its
- **转写说明:** clean mathematical typography

### F4. equation-or-identity · PDF p.533 · `high`

$$
u(y) - k(y, x)u(x) dx = f(y).
$$

- **原始转写:** `u(y) -k(y, x)u(x) dx = f(y).`
- **英文上下文:** A little more than a hundred years ago, fredholm [VI.66] made a study of integral equations of the type These arose from questions in theoretical physics, and the problem was to solve for the function u in terms of
- **转写说明:** clean mathematical typography

### F5. equation-or-identity · PDF p.533 · `high`

$$
23xxx + + - 3 y2yy - - +45 zzz = = = c. b, a,
$$

- **原始转写:** `23xxx + + - 3 y2yy - - +45 zzz = = = c. b, a,`
- **英文上下文:** of linear equations indicates that the two questions are interconnected. Consider for instance the equations Notice that the left-hand side of the third equation is the sum of the left-hand sides of the first two. As a
- **转写说明:** clean mathematical typography

### F6. equation-or-identity · PDF p.533 · `high`

$$
Ku = f
$$

- **原始转写:** `Ku = f`
- **英文上下文:** of the type u-Ku = f rather than Ku = f. The altered
- **转写说明:** clean mathematical typography

### F7. equation-or-identity · PDF p.533 · `high`

$$
u-Ku = f
$$

- **原始转写:** `u-Ku = f`
- **英文上下文:** of the type u-Ku = f rather than Ku = f. The altered
- **转写说明:** clean mathematical typography

### F8. equation-or-identity · PDF p.533 · `high`

$$
a+b = c.
$$

- **原始转写:** `a+b = c.`
- **英文上下文:** result, no solution to the system exists unless a+b = c.
- **转写说明:** clean mathematical typography

### F9. equation-or-identity · PDF p.533 · `high`

$$
a + b = c
$$

- **原始转写:** `a + b = c`
- **英文上下文:** But if a + b = c, then any solution of the first two
- **转写说明:** clean mathematical typography

### F10. equation-or-identity · PDF p.533 · `high`

$$
u(y) - u(x) dx = f(y).
$$

- **原始转写:** `u(y) -u(x) dx = f(y).`
- **英文上下文:** equations very closely.) A very simple example is To solve this equation, it helps to observe that the quantity
- **转写说明:** clean mathematical typography

### F11. mathematical-expression · PDF p.533 · `high`

$$
u(x)_{0} dx
$$

- **原始转写:** `0u(x) dx`
- **英文上下文:** To solve this equation, it helps to observe that the quantity is a constant. Thus in the homogeneous case (f ≡0),
- **转写说明:** clean mathematical typography

### F12. mathematical-expression · PDF p.533 · `high`

$$
(x + t, y + t, z + t)
$$

- **原始转写:** `(x + t, y + t, z + t)`
- **英文上下文:** tions, solutions, when they exist, are never unique. In the present case, if (x, y, z) is a solution, then so is nomenon (a linear relation among the equations) that IV.
- **转写说明:** clean mathematical typography

### F13. mathematical-expression · PDF p.533 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
f \equiv 0),
```

- **原始转写:** `f ≡0),`
- **英文上下文:** is a constant. Thus in the homogeneous case (f ≡0),
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F14. mathematical-expression · PDF p.534 · `high`

$$
L^{2}[0, 1].
$$

- **原始转写:** `L2[0, 1].`
- **英文上下文:** square-integrable, and the collection of all of them is Fredholm’s work sparked the imagination of hilbert [VI.63], who made a detailed study of the integral With the important concept of Hilbert space avail-
- **转写说明:** clean mathematical typography

### F15. transform · PDF p.534 · `medium`

$$
k(y, x)u(x) dx,
$$

- **原始转写:** `k(y, x)u(x) dx,`
- **英文上下文:** With the important concept of Hilbert space availoperators that transform u(y) into able, it became convenient to examine a much broader in the special case where the real-valued function k
- **转写说明:** fragment, residual prose, or long multi-line expression

### F16. equation-or-identity · PDF p.534 · `high`

$$
k(x, y) = k(y, x)
$$

- **原始转写:** `k(x, y) = k(y, x)`
- **英文上下文:** is symmetric, meaning that k(x, y) = k(y, x). The
- **转写说明:** clean mathematical typography

### F17. equation-or-identity · PDF p.534 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
k(x, y) =
```

- **原始转写:** `k(x, y) =`
- **英文上下文:** The analogue of the symmetry condition k(x, y) =
- **转写说明:** expression appears truncated

### F18. matrix · PDF p.534 · `high`

$$
U^{- 1} TU
$$

- **原始转写:** `U-1TU`
- **英文上下文:** there is a unitary matrix U such that U-1TU is diago-
- **转写说明:** clean mathematical typography

### F19. equation-or-identity · PDF p.534 · `high`

$$
∥Uv∥= ∥v∥
$$

- **原始转写:** `∥Uv∥= ∥v∥`
- **英文上下文:** the lengths of vectors: ∥Uv∥= ∥v∥for all vectors v.)
- **转写说明:** clean mathematical typography

### F20. equation-or-identity · PDF p.534 · `high`

$$
\langle Tu, v\rangle = \langle u, Tv\rangle
$$

- **原始转写:** `⟨Tu, v⟩= ⟨u, Tv⟩`
- **英文上下文:** bounded linear operator T be self-adjoint, which is to the lengths of vectors: ∥Uv∥= ∥v∥for all vectors v.) Hilbert obtained an analogous theory for all symmetthe Hilbert space (the angle brackets denote the inner
- **转写说明:** clean mathematical typography

### F21. mathematical-expression · PDF p.534 · `high`

$$
u_{1}(y), u_{2}(y),...
$$

- **原始转写:** `u1(y), u2(y),...`
- **英文上下文:** ric integral operators. He showed that there exist funcproduct). A simple example of a self-adjoint operator is the multiplication operator by a real-valued function such that
- **转写说明:** clean mathematical typography

### F22. definition · PDF p.534 · `high`

$$
k(y, x)u_{n}(x) dx = \lambda _{n}u_{n}(y).
$$

- **原始转写:** `k(y, x)un(x) dx = λnun(y).`
- **英文上下文:** such that m(y); this is the operator M defined by the formula (Mu)(y) = m(y)u(y). (The finite-dimensional counterpart to a multiplication operator is a diagonal matrix
- **转写说明:** clean mathematical typography

### F23. definition · PDF p.534 · `high`

$$
(Mu)(y) = m(y)u(y)
$$

- **原始转写:** `(Mu)(y) = m(y)u(y)`
- **英文上下文:** m(y); this is the operator M defined by the formula k(y, x)un(x) dx = λnun(y). terpart to a multiplication operator is a diagonal matrix Thus un(y) is an eigenfunction for the integral opera-
- **转写说明:** clean mathematical typography

### F24. mathematical-expression · PDF p.534 · `high`

$$
u_{n}(y)
$$

- **原始转写:** `un(y)`
- **英文上下文:** Thus un(y) is an eigenfunction for the integral opera-
- **转写说明:** clean mathematical typography

### F25. matrix · PDF p.534 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
k_{jj} .)
```

- **原始转写:** `kjj.)`
- **英文上下文:** the matrix entry kjj.)
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F26. mathematical-expression · PDF p.534 · `medium`

$$
\phi (x -y)
$$

- **原始转写:** `φ(x -y)`
- **英文上下文:** φ(x -y) for some periodic function φ. If the range
- **转写说明:** fragment, residual prose, or long multi-line expression

### F27. mathematical-expression · PDF p.534 · `medium`

$$
[0, 1]
$$

- **原始转写:** `[0, 1]`
- **英文上下文:** of integration is [0, 1] and the period of φ is 1, then
- **转写说明:** fragment, residual prose, or long multi-line expression

### F28. mathematical-expression · PDF p.534 · `high`

$$
L^{2}[0, 1]
$$

- **原始转写:** `L2[0, 1]`
- **英文上下文:** “basis” of L2[0, 1], namely a basis of eigenfunctions,
- **转写说明:** clean mathematical typography

### F29. equation-or-identity · PDF p.534 · `high`

$$
(2k\pi y), k = 0, 1, 2,...
$$

- **原始转写:** `(2kπy), k = 0, 1, 2,...`
- **英文上下文:** the eigenfunctions are cos(2kπy), k = 0, 1, 2,..., and
- **转写说明:** clean mathematical typography

### F30. equation-or-identity · PDF p.534 · `high`

$$
(2k\pi y), k = 1, 2,...
$$

- **原始转写:** `(2kπy), k = 1, 2,...`
- **英文上下文:** sin(2kπy), k = 1, 2,.... In this case, the theory of
- **转写说明:** clean mathematical typography

### F31. mathematical-expression · PDF p.534 · `high`

$$
k\pi y + b_{k}
$$

- **原始转写:** `kπy + bk`
- **英文上下文:** (ak cos 2kπy + bk sin 2kπy) of cosines and sines.
- **转写说明:** clean mathematical typography

### F32. equation-or-identity · PDF p.534 · `high`

$$
f(y) = a_{n}u_{n}(y)
$$

- **原始转写:** `f(y) =anun(y)`
- **英文上下文:** has no eigenvectors [I.3 §4.3], since if λ is an eigen- \sum value [I.3 §4.3], then we need yu(y) = λu(y) for every y, which implies that u(y) = 0 for every y not
- **转写说明:** clean mathematical typography

### F33. equation-or-identity · PDF p.534 · `high`

$$
yu(y) = \lambda u(y)
$$

- **原始转写:** `yu(y) = λu(y)`
- **英文上下文:** value [I.3 §4.3], then we need yu(y) = λu(y) for
- **转写说明:** clean mathematical typography

### F34. equation-or-identity · PDF p.534 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
u(y) =
```

- **原始转写:** `u(y) =`
- **英文上下文:** every y, which implies that u(y) = 0 for every y not
- **转写说明:** expression appears truncated


## 定理、命题与理论陈述

### T1. 定理 · PDF p.533-534 · `high`

**中文导读：** 这是“The Beginnings of Operator Theory”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> The general theorem illustrated by our particular numerical example above is that the number of linear conditions that the f j must satisfy if a solution is to exist is equal to the number of arbitrary constants appearing in the general solution when a solution does exist.

### T2. 理论陈述 · PDF p.533-534 · `medium`

**中文导读：** 这是“The Beginnings of Operator Theory”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Now if K is such a matrix, then a standard result from linear algebra asserts that there is an orthonormal basis consisting of eigenvectors [I.3 §4.3] for K, or equivalently that there is a unitary matrix U such that U - 1 TU is diagonal.

### T3. 定理 · PDF p.533-534 · `high`

**中文导读：** 这是“The Beginnings of Operator Theory”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Hilbert’s result is now called the spectral theorem for symmetric integral operators.


## 数学概念清单

- **积分方程 — integral equations** · PDF p.533
- **constant — constant** · PDF p.533
- **square-integrable — square-integrable** · PDF p.534
- **积分 — integral** · PDF p.534
- **算子 — operators** · PDF p.534
- **symmetric — symmetric** · PDF p.534
- **bounded — bounded** · PDF p.534
- **unitary — unitary** · PDF p.534
- **self-adjoint — self-adjoint** · PDF p.534
- **multiplication 算子 — multiplication operator** · PDF p.534
- **eigenfunction — eigenfunction** · PDF p.534
- **是 — is** · PDF p.534
- **any — any** · PDF p.534
- **basis — basis** · PDF p.534
- **spectral 定理 — spectral theorem** · PDF p.534

## 展开的原书交叉引用

### R1. Homomorphisms, Isomorphisms, and Automorphisms (I.3 §4.1)

- **对应英文:** Homomorphisms, Isomorphisms, and Automorphisms
- **图谱节点:** `section-article-i-3-some-fundamental-mathematical-definitions-4-1-homomorphisms-isomorphisms-and-automorphisms-6e68d91`
- **出现次数:** 1
- **证据 PDF 页:** 533
> 原文在 PDF 第 533 页显式引用“Homomorphisms, Isomorphisms, and Automorphisms（I.3 §4.1）”。

### R2. Eigenvalues and Eigenvectors (I.3 §4.3)

- **对应英文:** Eigenvalues and Eigenvectors
- **图谱节点:** `section-article-i-3-some-fundamental-mathematical-definitions-4-3-eigenvalues-and-eigenvectors-49008f3`
- **出现次数:** 1
- **证据 PDF 页:** 534
> 原文在 PDF 第 534 页显式引用“Eigenvalues and Eigenvectors（I.3 §4.3）”。

### R3. 傅里叶变换 (III.27)

- **对应英文:** The Fourier Transform
- **图谱节点:** `concept-fourier-transform`
- **出现次数:** 1
- **证据 PDF 页:** 534
> 原文在 PDF 第 534 页显式引用“傅里叶变换（III.27）”。


## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
