---
id: concept-linear-operators
lang: cn
name: 线性算子及其性质
name_other: Linear Operators and Their Properties
name_cn: 线性算子及其性质
name_en: Linear Operators and Their Properties
kind: concept
kind_label: 数学概念
branch: analysis
branch_name: 分析
summary: 研究向量空间尤其函数空间上的线性变换、连续性、谱与紧性。
summary_cn: 研究向量空间尤其函数空间上的线性变换、连续性、谱与紧性。
summary_en: Linear Operators and Their Properties is presented as a central concept associated with Analysis. The knowledge
  card records its mathematical role, motivating questions, representative structure, and links to neighboring topics.
intuition: ''
objects:
- fam
- ilies
- multipliers
- Banach 代数
- preserve
- isometry
- unitary
- adjoint
- 厄米
- self-adjoint
- transpose
- conjugate trans
- pose
- orthogonal
- symmetric
- inverse
- 正态
- orthogonal 投影
- idempotent
- projection
- T 1与T 2的product
key_ideas: []
questions:
- 极限是否存在？
- 误差能否被控制？
section: III.50
book_page: 239
book_page_end: 241
pdf_page: 262
pdf_page_end: 264
author: null
status: null
status_cn: null
status_en: null
level: 2
value: 3.2
color: '#fb7185'
keywords:
- 线性算子及其性质
- Linear Operators and Their Properties
- III.50
- 分析
- Analysis
- fam
- ilies
- multipliers
- Banach 代数
- preserve
- isometry
- unitary
- adjoint
- 厄米
- self-adjoint
- transpose
- conjugate trans
- pose
- orthogonal
- symmetric
- inverse
- 正态
- orthogonal 投影
- idempotent
- projection
- T 1与T 2的product
source_synopsis_en: Linear Operators and Their Properties is presented as a central concept associated with Analysis. The
  knowledge card records its mathematical role, motivating questions, representative structure, and links to neighboring topics.
outline:
- number: '1'
  title_en: Some Examples of Linear Operators
  title_cn: 线性算子的一些例子
  pdf_page: 262
  book_page: 239
- number: '2'
  title_en: Algebras of Operators
  title_cn: 算子代数
  pdf_page: 262
  book_page: 239
- number: '3'
  title_en: Properties of Operators Defined on a Hilbert Space
  title_cn: 希尔伯特空间上算子的性质
  pdf_page: 263
  book_page: 240
- number: '3.1'
  title_en: Unitary and Orthogonal Maps
  title_cn: 酉映射与正交映射
  pdf_page: 263
  book_page: 240
- number: '3.2'
  title_en: Hermitian and Self-Adjoint Maps
  title_cn: 厄米映射与自伴映射
  pdf_page: 263
  book_page: 240
- number: '3.3'
  title_en: Properties of Matrices
  title_cn: 矩阵的性质
  pdf_page: 263
  book_page: 240
- number: '3.4'
  title_en: The Spectral Theorem
  title_cn: 谱定理
  pdf_page: 263
  book_page: 240
- number: '3.5'
  title_en: Projections
  title_cn: 投影
  pdf_page: 263
  book_page: 240
parent: null
parent_article: null
content_status: deep-source-theory-card
translation_quality: curated
source_kind: null
source_sha256: 4aa31dff3ffcf381beeed92bbb5371211615e34731a6e2790376c54a88d63472
source_character_count: null
content_path: cn/analysis/concept-linear-operators.md
relations:
- target: branch-analysis
  type: belongs_to
  label: 归属
  note: 线性算子及其性质在本图中主要归入分析。
  directed: true
  weight: 0.55
  hidden: true
  layer: curated
- target: concept-spectrum
  type: studies
  label: 研究/使用
  note: 谱描述线性算子何时可逆以及其固有模式。
  directed: true
  weight: 1.0
  hidden: false
  layer: curated
- target: section-article-i-3-some-fundamental-mathematical-definitions-5-3-differentiation-fb9ce5a
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“线性算子及其性质”显式引用“Differentiation（I.3 §5.3）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 262
  count: 1
  evidence_en:
  - Similarly, many partial differential operators, such as the gradient [I.3 §5.3] and the laplacian [I.3 §5.4], are linear
    operators when viewed appropriately.
- target: concept-fourier-transform
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“线性算子及其性质”显式引用“傅里叶变换（III.27）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 262
  count: 1
  evidence_en:
  - A good example of a linear operator defined by a kernel is the fourier transform [III.27] F , which takes a function in
    L 2 ( R ) to another such function. It is defined
- target: concept-function-spaces
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“线性算子及其性质”显式引用“函数空间（III.29）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 262
  count: 1
  evidence_en:
  - be a continuous function from X to X . (ii) If X is a space of functions [III.29] defined on the closed interval [ 0 ,
    1 ] and w is some fixed function, then
- target: concept-hilbert-spaces
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“线性算子及其性质”显式引用“希尔伯特空间（III.37）”，聚合 2 次。
  directed: true
  weight: 0.48
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 263
  count: 2
  evidence_en:
  - 'bra is particularly important when X is a hilbert space [III.37] H : subalgebras of B(H) have a very rich structure,
    which is discussed in operator algebras [IV.15].'
  - dimensional space H , then the spectral theorem asserts that H has an orthonormal basis [III.37] of eigenvectors of T
    . In other words, there is a basis of H consisting
- target: section-concept-lie-theory-1-lie-groups-cacc2b5
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“线性算子及其性质”显式引用“Lie Groups（III.48 §1）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 263
  count: 1
  evidence_en:
  - tary maps form a group. If H is n dimensional, then this group is an important lie group [III.48 §1] called U(n) . If
    H is a real Hilbert space (as opposed to a com-
- target: section-article-i-3-some-fundamental-mathematical-definitions-4-2-linear-maps-and-matrices-10518ab
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“线性算子及其性质”显式引用“Linear Maps and Matrices（I.3 §4.2）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 262
  count: 1
  evidence_en:
  - 'Some Examples of Linear Operators A linear map [I.3 §4.2] between two vector spaces [I.3 §2.3] V and W is a function
    T : V → W that satisfies'
- target: concept-measures
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“线性算子及其性质”显式引用“测度（III.55）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 263
  count: 1
  evidence_en:
  - tions that are square-integrable with respect to some measure [III.55], and the map φTφ - 1 is a multiplier on H ′ .
- target: concept-banach-spaces
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“线性算子及其性质”显式引用“赋范空间与巴拿赫空间（III.62）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 262
  count: 1
  evidence_en:
  - Let us begin with some examples of linear operators. (i) If X is a banach space [III.62] whose elements are infinite sequences,
    then we can define a “shift” S from X
- target: field-operator-algebras
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“线性算子及其性质”显式引用“算子代数（IV.15）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 263
  count: 1
  evidence_en:
  - '[III.37] H : subalgebras of B(H) have a very rich structure, which is discussed in operator algebras [IV.15]. Properties
    of Operators'
- target: section-article-i-3-some-fundamental-mathematical-definitions-5-4-partial-differential-equations-ae45c9a
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“线性算子及其性质”显式引用“偏微分方程（I.3 §5.4）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 262
  count: 1
  evidence_en:
  - Similarly, many partial differential operators, such as the gradient [I.3 §5.3] and the laplacian [I.3 §5.4], are linear
    operators when viewed appropriately.
- target: section-article-i-3-some-fundamental-mathematical-definitions-2-3-vector-spaces-106b051
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“线性算子及其性质”显式引用“Vector Spaces（I.3 §2.3）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 262
  count: 1
  evidence_en:
  - 'A linear map [I.3 §4.2] between two vector spaces [I.3 §2.3] V and W is a function T : V → W that satisfies the condition
    T(λ 1 v 1 + λ 2 v 2 ) = λ 1 Tv 1 + λ 2 Tv 2 . Two'
math_content_version: 0.5.0
source_catalog_id: concept-linear-operators
definition_count: 11
theory_statement_count: 10
formula_count: 27
concept_marker_count: 21
expanded_reference_count: 11
formula_confidence:
  high: 20
  low: 4
  medium: 3
---

# 线性算子及其性质

> English: **Linear Operators and Their Properties**

## 概览

研究向量空间尤其函数空间上的线性变换、连续性、谱与紧性。

## 知识地图坐标

- 类型：**数学概念**
- 分支：**分析**
- 原书位置：**III.50**
- 书中页码：**239**
- PDF 页码：**262**

## 核心问题

- 极限是否存在？
- 误差能否被控制？

## 原文章节结构

- **1 线性算子的一些例子** （PDF p.262）
- **2 算子代数** （PDF p.262）
- **3 希尔伯特空间上算子的性质** （PDF p.263）
- **3.1 酉映射与正交映射** （PDF p.263）
- **3.2 厄米映射与自伴映射** （PDF p.263）
- **3.3 矩阵的性质** （PDF p.263）
- **3.4 谱定理** （PDF p.263）
- **3.5 投影** （PDF p.263）

## 直接联系

- **归属** → **分析**：线性算子及其性质在本图中主要归入分析。
- **研究/使用** → **谱**：谱描述线性算子何时可逆以及其固有模式。
- **书内交叉引用** → **微分**：原书在“线性算子及其性质”中显式指向“微分”（聚合 1 次）。
- **书内交叉引用** → **傅里叶变换**：原书在“线性算子及其性质”中显式指向“傅里叶变换”（聚合 1 次）。
- **书内交叉引用** → **函数空间**：原书在“线性算子及其性质”中显式指向“函数空间”（聚合 1 次）。
- **书内交叉引用** → **希尔伯特空间**：原书在“线性算子及其性质”中显式指向“希尔伯特空间”（聚合 2 次）。
- **书内交叉引用** → **李群**：原书在“线性算子及其性质”中显式指向“李群”（聚合 1 次）。
- **书内交叉引用** → **线性映射与矩阵**：原书在“线性算子及其性质”中显式指向“线性映射与矩阵”（聚合 1 次）。
- **书内交叉引用** → **测度**：原书在“线性算子及其性质”中显式指向“测度”（聚合 1 次）。
- **书内交叉引用** → **赋范空间与巴拿赫空间**：原书在“线性算子及其性质”中显式指向“赋范空间与巴拿赫空间”（聚合 1 次）。
- **书内交叉引用** → **算子代数**：原书在“线性算子及其性质”中显式指向“算子代数”（聚合 1 次）。
- **书内交叉引用** → **偏微分方程**：原书在“线性算子及其性质”中显式指向“偏微分方程”（聚合 1 次）。
- **书内交叉引用** → **向量空间**：原书在“线性算子及其性质”中显式指向“向量空间”（聚合 1 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# 线性算子及其性质：完整数学理论卡

> English: **Linear Operators and Their Properties**

## 来源与覆盖

- **原书位置:** III.50
- **数学分支:** analysis
- **定义陈述:** 11
- **理论陈述:** 10
- **公式:** 27
- **概念标记:** 21
- **显式引用:** 11

## 严谨定义与定义性陈述

### D1. multipliers

- **英文术语:** multipliers
- **证据位置:** PDF p.262-264; confidence `medium`

**中文结构化表述：** “multipliers”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> Such maps are called multipliers.

### D2. Definition 2

- **英文术语:** Definition 2
- **证据位置:** PDF p.262-264; confidence `high`

**中文结构化表述：** “”按英文陈述中的等式、集合或公理条件定义。

**原文严谨表述：**

> Roughly speaking, this means that it is a Banach space (the norm of an operator T is defined to be the supremum of ∥ Tx ∥ over all x such that ∥ x ∥ ⩽ 1) in which the elements can be multiplied as well as added.

### D3. T 1与T 2的product

- **英文术语:** product of T 1 and T 2
- **证据位置:** PDF p.262-264; confidence `high`

**中文结构化表述：** “T 1与T 2的product”按英文陈述中的等式、集合或公理条件定义。

**原文严谨表述：**

> The product of T 1 and T 2 is defined to be the composition T 1 T 2, and it is easily seen to satisfy the inequality ∥ T 1 T 2 ∥ ⩽ ∥ T 1 ∥∥ T 2 ∥.

### D4. orthogonal

- **英文术语:** orthogonal
- **证据位置:** PDF p.262-264; confidence `high`

**中文结构化表述：** 当满足以下条件时，称该对象为“orthogonal”： H is a real Hilbert space (as opposed to a complex one), then the word “orthogonal” is used instead of “unitary” and the corresponding Lie group is called O(n) 。

**原文严谨表述：**

> If H is a real Hilbert space (as opposed to a complex one), then the word “orthogonal” is used instead of “unitary” and the corresponding Lie group is called O(n).

### D5. adjoint

- **英文术语:** adjoint
- **证据位置:** PDF p.262-264; confidence `high`

**中文结构化表述：** 原文将该对象命名为“adjoint”；严格条件见英文陈述。

**原文严谨表述：**

> This operator is unique, and it is called the adjoint of T.

### D6. adjoint

- **英文术语:** adjoint
- **证据位置:** PDF p.262-264; confidence `medium`

**中文结构化表述：** adjoint 的充要条件为：⟨ Tx, y ⟩= ⟨ x, Ty ⟩ for every x and y 。

**原文严谨表述：**

> A second property that T can have is that of equaling its own adjoint, which is the case if and only if ⟨ Tx, y ⟩= ⟨ x, Ty ⟩ for every x and y.

### D7. self-adjoint

- **英文术语:** self-adjoint
- **证据位置:** PDF p.262-264; confidence `medium`

**中文结构化表述：** “self-adjoint”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> Such operators are called Hermitian or, when the scalars are real, self-adjoint.

### D8. self-adjoint

- **英文术语:** self-adjoint
- **证据位置:** PDF p.262-264; confidence `medium`

**中文结构化表述：** “self-adjoint”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> An n × n matrix A is unitary if AA ∗ is the identity, orthogonal if A is real and AA T is the identity, Hermitian if A = A ∗, and self-adjoint if A = A T (in which case we say that A is symmetric).

### D9. Definition 9

- **英文术语:** Definition 9
- **证据位置:** PDF p.262-264; confidence `medium`

**中文结构化表述：** 的充要条件为：its matrix A has the corresponding property。

**原文严谨表述：**

> The operator T has one of these four properties if and only if its matrix A has the corresponding property.

### D10. 正态

- **英文术语:** normal
- **证据位置:** PDF p.262-264; confidence `high`

**中文结构化表述：** 原文将该对象命名为“正态”；严格条件见英文陈述。

**原文严谨表述：**

> An operator with this property is called normal.

### D11. projection

- **英文术语:** projection
- **证据位置:** PDF p.262-264; confidence `high`

**中文结构化表述：** 当满足以下条件时，称该对象为“projection”： the algebra is an algebra of operators on a space X, then T is called a projection 。

**原文严谨表述：**

> If the algebra is an algebra of operators on a space X, then T is called a projection.


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. definition · PDF p.262 · `high`

$$
Tf (x) = K(x, y)f(y) dy.
$$

- **原始转写:** `Tf (x) =K(x, y)f(y) dy.`
- **英文上下文:** operator T is defined to be the supremum of ∥Tx∥over intrinsic property of the map itself.) (1) \sum
- **转写说明:** clean mathematical typography

### F2. equation-or-identity · PDF p.262 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
(Av)_{i} =
```

- **原始转写:** `(Av)i =`
- **英文上下文:** \sum Aijvj, j ∞
- **转写说明:** expression appears truncated

### F3. mathematical-expression · PDF p.262 · `high`

$$
T : V \to W
$$

- **原始转写:** `T : V →W`
- **英文上下文:** [I.3 §2.3] V and W is a function T : V →W that satisfies
- **转写说明:** clean mathematical typography

### F4. definition · PDF p.262 · `high`

$$
T(\lambda _{1}v_{1} + \lambda _{2}v_{2}) = \lambda _{1}Tv_{1} + \lambda _{2}Tv_{2}
$$

- **原始转写:** `T(λ1v1 + λ2v2) = λ1Tv1 + λ2Tv2`
- **英文上下文:** [I.3 §2.3] V and W is a function T : V →W that satisfies nel is the fourier transform [III.27] F, which takes a function in L2(R) to another such function. It is defined phrases that are used almost interchangeably with “lin-
- **转写说明:** clean mathematical typography

### F5. definition · PDF p.262 · `high`

$$
L^{2}(\mathbb{R})
$$

- **原始转写:** `L2(R)`
- **英文上下文:** function in L2(R) to another such function. It is defined
- **转写说明:** clean mathematical typography

### F6. mathematical-expression · PDF p.262 · `high`

$$
f(x)e^{- i \alpha x} dx.
$$

- **原始转写:** `f(x)e-iαxdx.`
- **英文上下文:** j ∞ (Ff)(α) = -∞
- **转写说明:** clean mathematical typography

### F7. equation-or-identity · PDF p.262 · `high`

$$
(Ff )(\alpha ) =_{-\infty}
$$

- **原始转写:** `(Ff)(α) =-∞`
- **英文上下文:** ∞ f(x)e-iαxdx. Algebras of Operators
- **转写说明:** clean mathematical typography

### F8. equation-or-identity · PDF p.262 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
K(\alpha , x) =
```

- **原始转写:** `K(α, x) =`
- **英文上下文:** The kernel in this case is the function K(α, x) = e-iαx.
- **转写说明:** expression appears truncated

### F9. equation-or-identity · PDF p.262 · `high`

$$
(\lambda f + \mu g) = \lambda Df + \mu Dg.
$$

- **原始转写:** `(λf + μg) = λ Df + μ Dg.`
- **英文上下文:** and we write Df for its derivative, then we can think it tends to be the word of choice when the linear map is between infinite-dimensional spaces, especially when it In order to regard D as an operator, we need to require
- **转写说明:** clean mathematical typography

### F10. mathematical-expression · PDF p.262 · `high`

$$
(a_{1}, a_{2}, a_{3},... )
$$

- **原始转写:** `(a1, a2, a3,...)`
- **英文上下文:** to X, which takes the sequence (a1, a2, a3,...) to the
- **转写说明:** clean mathematical typography

### F11. mathematical-expression · PDF p.262 · `high`

$$
(0, a_{1}, a_{2}, a_{3},... )
$$

- **原始转写:** `(0, a1, a2, a3,...)`
- **英文上下文:** sequence (0, a1, a2, a3,...). (In other words, it puts a
- **转写说明:** clean mathematical typography

### F12. mathematical-expression · PDF p.262 · `medium`

$$
[0, 1]
$$

- **原始转写:** `[0, 1]`
- **英文上下文:** closed interval [0, 1] and w is some fixed function, then
- **转写说明:** fragment, residual prose, or long multi-line expression

### F13. mathematical-expression · PDF p.262 · `medium`

$$
x \mapsto f(x)w(x)
$$

- **原始转写:** `x ↦f(x)w(x)`
- **英文上下文:** (which is shorthand for the function x ↦f(x)w(x)) is
- **转写说明:** fragment, residual prose, or long multi-line expression

### F14. inequality · PDF p.263 · `high`

$$
∥x∥\le
$$

- **原始转写:** `∥x∥⩽`
- **英文上下文:** all x such that ∥x∥⩽1) in which the elements can be
- **转写说明:** clean mathematical typography

### F15. inequality · PDF p.263 · `high`

$$
∥T_{1}T_{2}∥\le ∥T_{1}∥∥T_{2}∥
$$

- **原始转写:** `∥T1T2∥⩽∥T1∥∥T2∥`
- **英文上下文:** to satisfy the inequality ∥T1T2∥⩽∥T1∥∥T2∥. This alge-
- **转写说明:** clean mathematical typography

### F16. definition · PDF p.263 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
)_{ij} = A_{ji}
```

- **原始转写:** `)ij = Aji`
- **英文上下文:** ATdefined by (AT)ij = Aji, and the conjugate trans-
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F17. definition · PDF p.263 · `high`

$$
(A^{\ast})_{ij} = A_{ji}. An n \times n
$$

- **原始转写:** `(A∗)ij = Aji. An n × n`
- **英文上下文:** ties of the matrix A. The transpose of A is the matrix ATdefined by (AT)ij = Aji, and the conjugate transmatrix A is unitary if AA∗is the identity, orthogonal if A is real and AATis the identity, Hermitian if A = A∗,
- **转写说明:** clean mathematical typography

### F18. equation-or-identity · PDF p.263 · `high`

$$
A = A^{\ast},
$$

- **原始转写:** `A = A∗,`
- **英文上下文:** A is real and AATis the identity, Hermitian if A = A∗,
- **转写说明:** clean mathematical typography

### F19. equation-or-identity · PDF p.263 · `high`

$$
∥Tx∥= ∥x∥
$$

- **原始转写:** `∥Tx∥= ∥x∥`
- **英文上下文:** that ∥Tx∥= ∥x∥for every x, and therefore that T is
- **转写说明:** clean mathematical typography

### F20. mathematical-expression · PDF p.263 · `high`

$$
\phi T\phi ^{- 1}
$$

- **原始转写:** `φTφ-1`
- **英文上下文:** measure [III.55], and the map φTφ-1is a multiplier
- **转写说明:** clean mathematical typography

### F21. equation-or-identity · PDF p.263 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
⟨Tx, y⟩=
```

- **原始转写:** `⟨Tx, y⟩=`
- **英文上下文:** tor T∗from H to H with the property that ⟨Tx, y⟩=
- **转写说明:** expression appears truncated

### F22. mathematical-expression · PDF p.263 · `high`

$$
\langle x, T^{\ast} y\rangle
$$

- **原始转写:** `⟨x, T∗y⟩`
- **英文上下文:** ⟨x, T∗y⟩for every x and y. This operator is unique,
- **转写说明:** clean mathematical typography

### F23. equation-or-identity · PDF p.263 · `high`

$$
T^{2} = T
$$

- **原始转写:** `T2= T`
- **英文上下文:** that T2= T. If the algebra is an algebra of operators on
- **转写说明:** clean mathematical typography

### F24. equation-or-identity · PDF p.263 · `high`

$$
\langle Tx, y\rangle = \langle x, Ty\rangle
$$

- **原始转写:** `⟨Tx, y⟩= ⟨x, Ty⟩`
- **英文上下文:** which is the case if and only if ⟨Tx, y⟩= ⟨x, Ty⟩for
- **转写说明:** clean mathematical typography

### F25. equation-or-identity · PDF p.263 · `high`

$$
T(Tx) = T^{2}x = Tx
$$

- **原始转写:** `T(Tx) = T2x = Tx`
- **英文上下文:** left fixed by T (since T(Tx) = T2x = Tx). A projection
- **转写说明:** clean mathematical typography

### F26. mathematical-expression · PDF p.263 · `high`

$$
L^{2}[0, 1]
$$

- **原始转写:** `L2[0, 1]`
- **英文上下文:** space L2[0, 1], where the function one multiplies by is
- **转写说明:** clean mathematical typography

### F27. mathematical-expression · PDF p.263 · `medium`

$$
x-Tx
$$

- **原始转写:** `x-Tx`
- **英文上下文:** is orthogonal if Tx is always orthogonal to x-Tx. This
- **转写说明:** fragment, residual prose, or long multi-line expression


## 定理、命题与理论陈述

### T1. 公式性陈述 · PDF p.262-264 · `medium`

**中文导读：** 这是“线性算子及其性质”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> The following formula uses K to define a linear map T : Tf (x) = K(x, y)f(y) d y.

### T2. 公式性陈述 · PDF p.262-264 · `medium`

**中文导读：** 这是“线性算子及其性质”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> (1) Note the formal similarity between this and the formula ∑ A ij v j, (Av) i = j which defines the product of a matrix with a column vector.

### T3. 公式性陈述 · PDF p.262-264 · `medium`

**中文导读：** 这是“线性算子及其性质”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> It is defined by the formula ∞ f(x) e - i αx d x.

### T4. 理论陈述 · PDF p.262-264 · `medium`

**中文导读：** 这是“线性算子及其性质”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> In particular, this implies that ∥ Tx ∥= ∥ x ∥ for every x, and therefore that T is an isometry (that is, a map that preserves distances).

### T5. 公式性陈述 · PDF p.262-264 · `medium`

**中文导读：** 这是“线性算子及其性质”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> An n × n matrix A is unitary if AA ∗ is the identity, orthogonal if A is real and AA T is the identity, Hermitian if A = A ∗, and self-adjoint if A = A T (in which case we say that A is symmetric).

### T6. 定理 · PDF p.262-264 · `high`

**中文导读：** 这是“线性算子及其性质”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> 3.4 The Spectral Theorem Notice that the adjoint of a unitary operator is the inverse of that operator.

### T7. 定理 · PDF p.262-264 · `high`

**中文导读：** 这是“线性算子及其性质”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Normal operators are important because of the famous spectral theorem.

### T8. 定理 · PDF p.262-264 · `high`

**中文导读：** 这是“线性算子及其性质”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> If T is a normal operator on a finitedimensional space H, then the spectral theorem asserts that H has an orthonormal basis [III.37] of eigenvectors of T.

### T9. 定理 · PDF p.262-264 · `high`

**中文导读：** 这是“线性算子及其性质”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> This is an extremely useful theorem in linear algebra.

### T10. 定理 · PDF p.262-264 · `high`

**中文导读：** 这是“线性算子及其性质”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> In general, if T is a normal operator on a Hilbert space H, then the spectral theorem tells us that there is something like a “basis” for H, with respect to which T is a multiplier.


## 数学概念清单

- **fam — fam-** · PDF p.262
- **ilies — ilies** · PDF p.262
- **multipliers — multipliers** · PDF p.262
- **Banach 代数 — Banach algebra** · PDF p.262
- **preserve — preserve** · PDF p.263
- **isometry — isometry** · PDF p.263
- **unitary — unitary** · PDF p.263
- **adjoint — adjoint** · PDF p.263
- **厄米 — Hermitian** · PDF p.263
- **self-adjoint — self-adjoint** · PDF p.263
- **transpose — transpose** · PDF p.263
- **conjugate trans — conjugate trans-** · PDF p.263
- **pose — pose** · PDF p.263
- **orthogonal — orthogonal** · PDF p.263
- **symmetric — symmetric** · PDF p.263
- **inverse — inverse** · PDF p.263
- **正态 — normal** · PDF p.263
- **orthogonal 投影 — orthogonal projections** · PDF p.263
- **idempotent — idempotent** · PDF p.263
- **projection — projection** · PDF p.263
- **T 1与T 2的product — product of T 1 and T 2** · PDF p.262

## 展开的原书交叉引用

### R1. 希尔伯特空间 (III.37)

- **对应英文:** Hilbert Spaces
- **图谱节点:** `concept-hilbert-spaces`
- **出现次数:** 2
- **证据 PDF 页:** 263
> 原文在 PDF 第 263 页显式引用“希尔伯特空间（III.37）”。

### R2. Vector Spaces (I.3 §2.3)

- **对应英文:** Vector Spaces
- **图谱节点:** `section-article-i-3-some-fundamental-mathematical-definitions-2-3-vector-spaces-106b051`
- **出现次数:** 1
- **证据 PDF 页:** 262
> 原文在 PDF 第 262 页显式引用“Vector Spaces（I.3 §2.3）”。

### R3. Linear Maps and Matrices (I.3 §4.2)

- **对应英文:** Linear Maps and Matrices
- **图谱节点:** `section-article-i-3-some-fundamental-mathematical-definitions-4-2-linear-maps-and-matrices-10518ab`
- **出现次数:** 1
- **证据 PDF 页:** 262
> 原文在 PDF 第 262 页显式引用“Linear Maps and Matrices（I.3 §4.2）”。

### R4. Differentiation (I.3 §5.3)

- **对应英文:** Differentiation
- **图谱节点:** `section-article-i-3-some-fundamental-mathematical-definitions-5-3-differentiation-fb9ce5a`
- **出现次数:** 1
- **证据 PDF 页:** 262
> 原文在 PDF 第 262 页显式引用“Differentiation（I.3 §5.3）”。

### R5. 偏微分方程 (I.3 §5.4)

- **对应英文:** Partial Differential Equations
- **图谱节点:** `section-article-i-3-some-fundamental-mathematical-definitions-5-4-partial-differential-equations-ae45c9a`
- **出现次数:** 1
- **证据 PDF 页:** 262
> 原文在 PDF 第 262 页显式引用“偏微分方程（I.3 §5.4）”。

### R6. 傅里叶变换 (III.27)

- **对应英文:** The Fourier Transform
- **图谱节点:** `concept-fourier-transform`
- **出现次数:** 1
- **证据 PDF 页:** 262
> 原文在 PDF 第 262 页显式引用“傅里叶变换（III.27）”。

### R7. 函数空间 (III.29)

- **对应英文:** Function Spaces
- **图谱节点:** `concept-function-spaces`
- **出现次数:** 1
- **证据 PDF 页:** 262
> 原文在 PDF 第 262 页显式引用“函数空间（III.29）”。

### R8. Lie Groups (III.48 §1)

- **对应英文:** Lie Groups
- **图谱节点:** `section-concept-lie-theory-1-lie-groups-cacc2b5`
- **出现次数:** 1
- **证据 PDF 页:** 263
> 原文在 PDF 第 263 页显式引用“Lie Groups（III.48 §1）”。

### R9. 测度 (III.55)

- **对应英文:** Measures
- **图谱节点:** `concept-measures`
- **出现次数:** 1
- **证据 PDF 页:** 263
> 原文在 PDF 第 263 页显式引用“测度（III.55）”。

### R10. 赋范空间与巴拿赫空间 (III.62)

- **对应英文:** Normed Spaces and Banach Spaces
- **图谱节点:** `concept-banach-spaces`
- **出现次数:** 1
- **证据 PDF 页:** 262
> 原文在 PDF 第 262 页显式引用“赋范空间与巴拿赫空间（III.62）”。

### R11. 算子代数 (IV.15)

- **对应英文:** Operator Algebras
- **图谱节点:** `field-operator-algebras`
- **出现次数:** 1
- **证据 PDF 页:** 263
> 原文在 PDF 第 263 页显式引用“算子代数（IV.15）”。


## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
