---
id: concept-function-spaces
lang: cn
name: 函数空间
name_other: Function Spaces
name_cn: 函数空间
name_en: Function Spaces
kind: concept
kind_label: 数学概念
branch: analysis
branch_name: 分析
summary: 把函数视作向量或点，并用范数、内积和光滑性组织它们。
summary_cn: 把函数视作向量或点，并用范数、内积和光滑性组织它们。
summary_en: Function Spaces is presented as a central concept associated with Analysis. The knowledge card records its mathematical
  role, motivating questions, representative structure, and links to neighboring topics.
intuition: ''
objects:
- Terence Tao
- magnitude
- 函数空间
- norms
- 如何
- much
- which constant
- 如何大
- norm
- supremum norm
- essential supre
- mum
- Banach
- 代数
- unitary 变换
- Sobolev norms
- 与
- Sobolev 空间
- Lipschitz-continuous
- Plancherel 定理
- trigonometric 多项式
- Fourier
- coefficient
- orthonormal basis
- Sobolev
- embedding 定理
- 连续线性 functionals
- dual
- conjugate exponent
- adjoint 算子
key_ideas: []
questions:
- 极限是否存在？
- 误差能否被控制？
section: III.29
book_page: 210
book_page_end: 213
pdf_page: 233
pdf_page_end: 236
author: Terence Tao
status: null
status_cn: null
status_en: null
level: 2
value: 3.2
color: '#fb7185'
keywords:
- 函数空间
- Function Spaces
- III.29
- 分析
- Analysis
- Terence Tao
- magnitude
- norms
- 如何
- much
- which constant
- 如何大
- norm
- supremum norm
- essential supre
- mum
- Banach
- 代数
- unitary 变换
- Sobolev norms
- 与
- Sobolev 空间
- Lipschitz-continuous
- Plancherel 定理
- trigonometric 多项式
- Fourier
- coefficient
- orthonormal basis
- Sobolev
- embedding 定理
- 连续线性 functionals
- dual
- conjugate exponent
- adjoint 算子
- Young’s inequality
- convolution
- 伽马函数
source_synopsis_en: Function Spaces is presented as a central concept associated with Analysis. The knowledge card records
  its mathematical role, motivating questions, representative structure, and links to neighboring topics.
outline:
- number: '1'
  title_en: What Is a Function Space?
  title_cn: 什么是函数空间？
  pdf_page: 233
  book_page: 210
- number: '2'
  title_en: Examples of Function Spaces
  title_cn: 函数空间的例子
  pdf_page: 233
  book_page: 210
- number: '3'
  title_en: Properties of Function Spaces
  title_cn: 函数空间的性质
  pdf_page: 235
  book_page: 212
parent: null
parent_article: null
content_status: deep-source-theory-card
translation_quality: curated
source_kind: null
source_sha256: 2817fc230ac0e64153ba2b34d49d276acee4d6a3244245c222518697c240ea55
source_character_count: null
content_path: cn/analysis/concept-function-spaces.md
relations:
- target: branch-analysis
  type: belongs_to
  label: 归属
  note: 函数空间在本图中主要归入分析。
  directed: true
  weight: 0.55
  hidden: true
  layer: curated
- target: concept-distributions
  type: prerequisite
  label: 先修
  note: 理解后者通常需要先掌握前者的核心思想。
  directed: true
  weight: 0.95
  hidden: false
  layer: curated
- target: concept-variational-methods
  type: prerequisite
  label: 先修
  note: 理解后者通常需要先掌握前者的核心思想。
  directed: true
  weight: 0.95
  hidden: false
  layer: curated
- target: concept-compactness
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“函数空间”显式引用“紧致性与紧化（III.9）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 234
  count: 1
  evidence_en:
  - associated with very rough functions. Continuous functions on a compact [III.9] interval such as [ - 1 , 1 ] are bounded,
    so the most natural norm to place on this
- target: section-article-i-3-some-fundamental-mathematical-definitions-5-2-continuity-64b0827
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“函数空间”显式引用“连续性（I.3 §5.2）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 234
  count: 1
  evidence_en:
  - This space consists of all continuous functions [I.3 §5.2] from [ - 1 , 1 ] to R , and is sometimes denoted C[ - 1 , 1
    ] . Continuous functions are regular enough to
- target: concept-distributions
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“函数空间”显式引用“广义函数（III.18）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 234
  count: 1
  evidence_en:
  - be k times differentiable in the usual sense, but in the weaker sense of distributions [III.18]. For instance, the function
    f(x) = | x | is not differentiable at zero,
- target: concept-duality
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“函数空间”显式引用“对偶性（III.19）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 235
  count: 1
  evidence_en:
  - Another very useful concept is that of duality [III.19]. Given a function space X , one can define the dual space X ∗
    , which is formally defined as the class
- target: field-high-dimensional-geometry
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“函数空间”显式引用“高维几何及其概率类比（IV.26）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 233
  count: 1
  evidence_en:
  - between the different notions of magnitude (e.g., the isoperimetric inequality [IV.26] allows one to place an upper limit
    on the possible volume if one knows the
- target: concept-hilbert-spaces
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“函数空间”显式引用“希尔伯特空间（III.37）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 234
  count: 1
  evidence_en:
  - 'Particularly important among these norms is the L 2 -norm, since L 2 [ - 1 , 1 ] is a hilbert space [III.37]. This space
    is exceptionally rich in symmetries: there'
- target: concept-banach-spaces
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“函数空间”显式引用“赋范空间与巴拿赫空间（III.62）”，聚合 2 次。
  directed: true
  weight: 0.48
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 233
  count: 2
  evidence_en:
  - qualitatively and quantitatively. Formally, a function space is a normed space [III.62] X , the elements of which are
    functions (with some fixed
  - are not just normed spaces but also banach spaces [III.62]. The norm ∥ f ∥ X of a function f in X is the function space’s
    way of measuring how large f is. It is com-
math_content_version: 0.5.0
source_catalog_id: concept-function-spaces
definition_count: 6
theory_statement_count: 5
formula_count: 71
concept_marker_count: 33
expanded_reference_count: 7
formula_confidence:
  high: 59
  medium: 9
  low: 3
---

# 函数空间

> English: **Function Spaces**

## 概览

把函数视作向量或点，并用范数、内积和光滑性组织它们。

## 知识地图坐标

- 类型：**数学概念**
- 分支：**分析**
- 原书位置：**III.29**
- 书中页码：**210**
- PDF 页码：**233**
- 作者：**Terence Tao**

## 核心问题

- 极限是否存在？
- 误差能否被控制？

## 原文章节结构

- **1 什么是函数空间？** （PDF p.233）
- **2 函数空间的例子** （PDF p.233）
- **3 函数空间的性质** （PDF p.235）

## 直接联系

- **归属** → **分析**：函数空间在本图中主要归入分析。
- **先修** → **广义函数**：理解后者通常需要先掌握前者的核心思想。
- **先修** → **变分方法**：理解后者通常需要先掌握前者的核心思想。
- **书内交叉引用** → **紧致性与紧化**：原书在“函数空间”中显式指向“紧致性与紧化”（聚合 1 次）。
- **书内交叉引用** → **连续性**：原书在“函数空间”中显式指向“连续性”（聚合 1 次）。
- **书内交叉引用** → **广义函数**：原书在“函数空间”中显式指向“广义函数”（聚合 1 次）。
- **书内交叉引用** → **对偶性**：原书在“函数空间”中显式指向“对偶性”（聚合 1 次）。
- **书内交叉引用** → **高维几何及其概率类比**：原书在“函数空间”中显式指向“高维几何及其概率类比”（聚合 1 次）。
- **书内交叉引用** → **希尔伯特空间**：原书在“函数空间”中显式指向“希尔伯特空间”（聚合 1 次）。
- **书内交叉引用** → **赋范空间与巴拿赫空间**：原书在“函数空间”中显式指向“赋范空间与巴拿赫空间”（聚合 2 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# 函数空间：完整数学理论卡

> English: **Function Spaces**

## 来源与覆盖

- **原书位置:** III.29
- **数学分支:** analysis
- **定义陈述:** 6
- **理论陈述:** 5
- **公式:** 71
- **概念标记:** 33
- **显式引用:** 7

## 严谨定义与定义性陈述

### D1. 函数空间

- **英文术语:** function spaces
- **证据位置:** PDF p.233-236; confidence `medium`

**中文结构化表述：** “函数空间”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> Function Spaces C 0 [- 1, 1] 2.1 This space consists of all continuous functions [I.3 §5.2] from [- 1, 1] to R, and is sometimes denoted C[- 1, 1].

### D2. supremum norm

- **英文术语:** supremum norm
- **证据位置:** PDF p.233-236; confidence `high`

**中文结构化表述：** supremum norm 的充要条件为：∥ f n - f ∥ ∞ tends to 0 as n tends to ∞ 。

**原文严谨表述：**

> (Formally, it is defined to be sup {| f(x) | : x ∈ [- 1, 1]}, but for continuous functions on [- 1, 1] the two definitions are equivalent.) The supremum norm is the norm associated with uniform convergence: a sequence f 1, f 2,... converges uniformly to f if and only if ∥ f n - f ∥ ∞ tends to 0 as n tends to ∞.

### D3. norm

- **英文术语:** norm
- **证据位置:** PDF p.233-236; confidence `high`

**中文结构化表述：** “norm”按英文陈述中的等式、集合或公理条件定义。

**原文严谨表述：**

> Instead, the right norm here is the C 1 - norm ∥ f ∥ C 1 [- 1, 1], which is defined to be ∥ f ∥ ∞ + ∥ f ′ ∥ ∞.

### D4. much

- **英文术语:** much
- **证据位置:** PDF p.233-236; confidence `medium`

**中文结构化表述：** “much”的严格含义由下列英文陈述给出。

**原文严谨表述：**

> However, this means that if there is a tiny set of x for which | f(x) | is very large, then ∥ f ∥ ∞ is very large, even if a typical value of | f(x) | is much smaller.

### D5. norm

- **英文术语:** norm
- **证据位置:** PDF p.233-236; confidence `medium`

**中文结构化表述：** “norm”的严格含义由下列英文陈述给出。

**原文严谨表述：**

> The norm ∥ f ∥ ∞ of a measurable function f is its essential supremum : roughly speaking this means the largest value of | f(x) | if you ignore sets of measure zero.

### D6. Definition 6

- **英文术语:** Definition 6
- **证据位置:** PDF p.233-236; confidence `medium`

**中文结构化表述：** “”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> The space L ∞ [- 1, 1] consists of those measurable functions f for which ∥ f ∥ ∞ is finite.


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. mathematical-expression · PDF p.233 · `high`

$$
f : [-1, 1] \to \mathbb{R}
$$

- **原始转写:** `f : [-1, 1] →R`
- **英文上下文:** f : [-1, 1] →R from the interval [-1, 1] to the real line
- **转写说明:** clean mathematical typography

### F2. mathematical-expression · PDF p.233 · `medium`

$$
[-1, 1]
$$

- **原始转写:** `[-1, 1]`
- **英文上下文:** f : [-1, 1] →R from the interval [-1, 1] to the real line
- **转写说明:** fragment, residual prose, or long multi-line expression

### F3. definition · PDF p.233 · `medium`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
|x -y|
```

- **原始转写:** `|x -y|`
- **英文上下文:** of magnitude to define a distance |x -y| between two
- **转写说明:** fragment, residual prose, or long multi-line expression

### F4. mathematical-expression · PDF p.233 · `medium`

$$
[-1, 1] to\mathbb{R}.
$$

- **原始转写:** `[-1, 1] to R.`
- **英文上下文:** We now present a sample of commonly used function spaces. For simplicity we shall consider only spaces of 1. The more smoothly a function varies, the more “regular” it is considered to be.
- **转写说明:** fragment, residual prose, or long multi-line expression

### F5. mathematical-expression · PDF p.234 · `high`

$$
C^{0}[-1, 1]
$$

- **原始转写:** `C0[-1, 1]`
- **英文上下文:** III.29. Function Spaces of x for which |f(x)| is very large, then ∥f∥∞is very 2.1
- **转写说明:** clean mathematical typography

### F6. mathematical-expression · PDF p.234 · `high`

$$
∥f∥_{\infty}
$$

- **原始转写:** `∥f∥∞`
- **英文上下文:** of x for which |f(x)| is very large, then ∥f∥∞is very
- **转写说明:** clean mathematical typography

### F7. mathematical-expression · PDF p.234 · `medium`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
|f(x)|
```

- **原始转写:** `|f(x)|`
- **英文上下文:** of x for which |f(x)| is very large, then ∥f∥∞is very
- **转写说明:** fragment, residual prose, or long multi-line expression

### F8. mathematical-expression · PDF p.234 · `medium`

$$
[-1, 1]
$$

- **原始转写:** `[-1, 1]`
- **英文上下文:** [I.3 §5.2] from [-1, 1] to R, and is sometimes denoted
- **转写说明:** fragment, residual prose, or long multi-line expression

### F9. mathematical-expression · PDF p.234 · `medium`

$$
C[-1, 1]
$$

- **原始转写:** `C[-1, 1]`
- **英文上下文:** C[-1, 1]. Continuous functions are regular enough to
- **转写说明:** fragment, residual prose, or long multi-line expression

### F10. equation-or-identity · PDF p.234 · `high`

$$
∥f∥_{p} = |f(x)|^{p} dx^{1 /p}
$$

- **原始转写:** `∥f∥p =|f(x)|pdx1/p`
- **英文上下文:** the space of Lipschitz-continuous functions). We need [-1, 1]. However, this means that if there is a tiny set -1 The Sobolev Spaces Wk,p[-1, 1]
- **转写说明:** clean mathematical typography

### F11. definition · PDF p.234 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
\le p < \infty
```

- **原始转写:** `⩽p < ∞`
- **英文上下文:** This is defined for 1 ⩽p < ∞and for any measurable f.
- **转写说明:** clean mathematical typography

### F12. mathematical-expression · PDF p.234 · `high`

$$
L^{p}[-1, 1]
$$

- **原始转写:** `Lp[-1, 1]`
- **英文上下文:** The function space Lp[-1, 1] is the class of measurable
- **转写说明:** clean mathematical typography

### F13. definition · PDF p.234 · `high`

$$
{|f(x)| : x \in [-1, 1]}
$$

- **原始转写:** `{|f(x)| : x ∈[-1, 1]}`
- **英文上下文:** is the largest possible value of |f(x)|. (Formally, it is ∥f∥∞of a measurable function f is its essential supremum: roughly speaking this means the largest value of tinuous functions on [-1, 1] the two definitions are
- **转写说明:** clean mathematical typography

### F14. mathematical-expression · PDF p.234 · `high`

$$
L^{\infty} [-1, 1]
$$

- **原始转写:** `L∞[-1, 1]`
- **英文上下文:** ity. The space L∞[-1, 1] consists of those measurable
- **转写说明:** clean mathematical typography

### F15. mathematical-expression · PDF p.234 · `high`

$$
∥f_{n} -f∥_{\infty}
$$

- **原始转写:** `∥fn -f∥∞`
- **英文上下文:** formly to f if and only if ∥fn -f∥∞tends to 0 as n
- **转写说明:** clean mathematical typography

### F16. mathematical-expression · PDF p.234 · `high`

$$
L^{2}[-1, 1]
$$

- **原始转写:** `L2[-1, 1]`
- **英文上下文:** L2-norm, since L2[-1, 1] is a hilbert space [III.37].
- **转写说明:** clean mathematical typography

### F17. transform · PDF p.234 · `high`

$$
C^{1}[-1, 1]
$$

- **原始转写:** `C1[-1, 1]`
- **英文上下文:** L2-norm, since L2[-1, 1] is a hilbert space [III.37]. This space is exceptionally rich in symmetries: there 2.2 is a wide variety of unitary transformations, that is,
- **转写说明:** clean mathematical typography

### F18. definition · PDF p.234 · `high`

$$
f \in L^{2}[-1, 1].
$$

- **原始转写:** `f ∈L2[-1, 1].`
- **英文上下文:** invertible linear maps T defined on L2[-1, 1] such that ship than C0[-1, 1]: not only must a function f in C1[-1, 1] be continuous but it must also have a derivative that is continuous. The supremum norm here is
- **转写说明:** clean mathematical typography

### F19. definition · PDF p.234 · `high`

$$
∥Tf∥_{2} = ∥f∥_{2}
$$

- **原始转写:** `∥Tf∥2 = ∥f∥2`
- **英文上下文:** invertible linear maps T defined on L2[-1, 1] such that ship than C0[-1, 1]: not only must a function f in C1[-1, 1] be continuous but it must also have a derivative that is continuous. The supremum norm here is
- **转写说明:** clean mathematical typography

### F20. mathematical-expression · PDF p.234 · `high`

$$
W^{k,p} [-1, 1]
$$

- **原始转写:** `Wk,p[-1, 1]`
- **英文上下文:** The Sobolev Spaces Wk,p[-1, 1]
- **转写说明:** clean mathematical typography

### F21. definition · PDF p.234 · `high`

$$
∥f∥_{C 1 [ - 1, 1 ]}
$$

- **原始转写:** `∥f∥C1[-1,1]`
- **英文上下文:** norm here is the C1-norm ∥f∥C1[-1,1], which is defined
- **转写说明:** clean mathematical typography

### F22. definition · PDF p.234 · `high`

$$
∥f ∥_{\infty} + ∥f^{\\text{prime}}∥_{\infty}.
$$

- **原始转写:** `∥f ∥∞+ ∥f′∥∞.`
- **英文上下文:** norm here is the C1-norm ∥f∥C1[-1,1], which is defined be differentiable or even continuous. To incorporate such information one often turns to the Sobolev norms Notice that the C1-norm measures both the size of
- **转写说明:** clean mathematical typography

### F23. inequality · PDF p.234 · `high`

$$
∥f∥_{W k,p [ - 1, 1 ]}, defined \text{for} 1 \le p \le \infty \text{and} k \ge
$$

- **原始转写:** `∥f∥W k,p[-1,1], defined for 1 ⩽p ⩽∞and k ⩾`
- **英文上下文:** such information one often turns to the Sobolev norms Notice that the C1-norm measures both the size of a function and the size of its derivative. (Merely controlling the latter would be unsatisfactory, since it
- **转写说明:** clean mathematical typography

### F24. equation-or-identity · PDF p.234 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
∥f∥_{W k,p [ - 1 , 1 ]} =
```

- **原始转写:** `∥f∥W k,p[-1,1] =`
- **英文上下文:** djf. dxj p
- **转写说明:** expression appears truncated

### F25. equation-or-identity · PDF p.234 · `high`

$$
j=0
$$

- **原始转写:** `j=0`
- **英文上下文:** dxj p
- **转写说明:** clean mathematical typography

### F26. mathematical-expression · PDF p.234 · `high`

$$
C^{2}[-1, 1]
$$

- **原始转写:** `C2[-1, 1]`
- **英文上下文:** the space C2[-1, 1] of twice continuously differen-
- **转写说明:** clean mathematical typography

### F27. mathematical-expression · PDF p.234 · `high`

$$
C^{\infty} [-1, 1]
$$

- **原始转写:** `C∞[-1, 1]`
- **英文上下文:** space C∞[-1, 1] of infinitely differentiable functions.
- **转写说明:** clean mathematical typography

### F28. mathematical-expression · PDF p.234 · `high`

$$
C^{0,\alpha} [-1, 1]
$$

- **原始转写:** `C0,α[-1, 1]`
- **英文上下文:** such as C0,α[-1, 1], the space of α-Hölder continuous
- **转写说明:** clean mathematical typography

### F29. equation-or-identity · PDF p.234 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
f(x) = |x|
```

- **原始转写:** `f(x) = |x|`
- **英文上下文:** the function f(x) = |x| is not differentiable at zero,
- **转写说明:** clean mathematical typography

### F30. mathematical-expression · PDF p.234 · `high`

$$
f^{\\text{prime}}(x)
$$

- **原始转写:** `f′(x)`
- **英文上下文:** f′(x) which is -1 when x < 0 and +1 when x > 0.
- **转写说明:** clean mathematical typography

### F31. inequality · PDF p.234 · `high`

$$
x > 0.
$$

- **原始转写:** `x > 0.`
- **英文上下文:** f′(x) which is -1 when x < 0 and +1 when x > 0.
- **转写说明:** clean mathematical typography

### F32. mathematical-expression · PDF p.234 · `high`

$$
f^{\\text{prime}}(0)
$$

- **原始转写:** `f′(0)`
- **英文上下文:** measure zero, we do not need to specify f′(0)), and
- **转写说明:** clean mathematical typography

### F33. mathematical-expression · PDF p.234 · `high`

$$
W^{1, \infty} [-1, 1]
$$

- **原始转写:** `W1,∞[-1, 1]`
- **英文上下文:** therefore f lies in W1,∞[-1, 1] (which turns out to be
- **转写说明:** clean mathematical typography

### F34. mathematical-expression · PDF p.235 · `medium`

$$
[-1, 1]
$$

- **原始转写:** `[-1, 1]`
- **英文上下文:** true if one replaces the interval [-1, 1] by a set of infi-
- **转写说明:** fragment, residual prose, or long multi-line expression

### F35. inequality · PDF p.235 · `high`

$$
∥f∥_{\infty} \le ∥f∥_{W 1, 1 [ - 1, 1 ]},
$$

- **原始转写:** `∥f∥∞⩽∥f∥W 1,1[-1,1],`
- **英文上下文:** embedded into spaces with low regularity but high integrability. A sample estimate of this type is which tells us that if the integrals of |f(x)| and |f′(x)| are both finite, then f must be bounded (which is a
- **转写说明:** clean mathematical typography

### F36. mathematical-expression · PDF p.235 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
|f^{′}(x)|
```

- **原始转写:** `|f′(x)|`
- **英文上下文:** which tells us that if the integrals of |f(x)| and |f′(x)|
- **转写说明:** clean mathematical typography

### F37. mathematical-expression · PDF p.235 · `medium`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
|f(x)|
```

- **原始转写:** `|f(x)|`
- **英文上下文:** which tells us that if the integrals of |f(x)| and |f′(x)|
- **转写说明:** fragment, residual prose, or long multi-line expression

### F38. definition · PDF p.235 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
∥f∥_{1}).
```

- **原始转写:** `∥f∥1).`
- **英文上下文:** are both finite, then f must be bounded (which is a far stronger integrability condition than the finiteness Another very useful concept is that of duality [III.19]. Given a function space X, one can define the
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F39. mathematical-expression · PDF p.235 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
\omega : X \to \mathbb{R} (or \omega : X \to \mathbb{C}
```

- **原始转写:** `ω : X →R (or ω : X →C`
- **英文上下文:** cisely all maps ω : X →R (or ω : X →C, if the function
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F40. mathematical-expression · PDF p.235 · `high`

$$
L^{p}[-1, 1]
$$

- **原始转写:** `Lp[-1, 1]`
- **英文上下文:** that every linear functional ω on the space Lp[-1, 1]
- **转写说明:** clean mathematical typography

### F41. mathematical-expression · PDF p.235 · `high`

$$
L^{2}[-1, 1]
$$

- **原始转写:** `L2[-1, 1]`
- **英文上下文:** result about L2[-1, 1] is the Plancherel theorem, which
- **转写说明:** clean mathematical typography

### F42. equation-or-identity · PDF p.235 · `high`

$$
\omega (f ) = f(x)g(x) dx
$$

- **原始转写:** `ω(f) =f(x)g(x) dx`
- **英文上下文:** that every linear functional ω on the space Lp[-1, 1] is of the form -1 for some function g in Lq[-1, 1], where q is the dual
- **转写说明:** clean mathematical typography

### F43. equation-or-identity · PDF p.235 · `high`

$$
(a_{n})\frac{\infty}{n}_{=-\infty}
$$

- **原始转写:** `(an)∞n=-∞`
- **英文上下文:** result about L2[-1, 1] is the Plancherel theorem, which asserts, among other things, that there are numbers N \sum
- **转写说明:** clean mathematical typography

### F44. mathematical-expression · PDF p.235 · `high`

$$
L^{q}[-1, 1]
$$

- **原始转写:** `Lq[-1, 1]`
- **英文上下文:** for some function g in Lq[-1, 1], where q is the dual
- **转写说明:** clean mathematical typography

### F45. mathematical-expression · PDF p.235 · `high`

$$
N \to \infty.
$$

- **原始转写:** `N →∞.`
- **英文上下文:** aneπinx →0 n=-N This shows that any function in L2[-1, 1] can be
- **转写说明:** clean mathematical typography

### F46. equation-or-identity · PDF p.235 · `high`

$$
n=-N
$$

- **原始转写:** `n=-N`
- **英文上下文:** →0 as N →∞. This shows that any function in L2[-1, 1] can be approximated to any desired accuracy in L2by a
- **转写说明:** clean mathematical typography

### F47. definition · PDF p.235 · `high`

$$
1/p + 1/q = 1.
$$

- **原始转写:** `1/p + 1/q = 1.`
- **英文上下文:** for some function g in Lq[-1, 1], where q is the dual or conjugate exponent of p, defined by the equation One can sometimes analyze functions in a function space by looking instead at how the linear function-
- **转写说明:** clean mathematical typography

### F48. transform · PDF p.235 · `high`

$$
a_{n =- N n}
$$

- **原始转写:** `n=-Nan`
- **英文上下文:** n=-Naneπinx. The number an is the nth Fourier
- **转写说明:** clean mathematical typography

### F49. mathematical-expression · PDF p.235 · `high`

$$
T : X \to Y
$$

- **原始转写:** `T : X →Y`
- **英文上下文:** T : X →Y from one function space to another by
- **转写说明:** clean mathematical typography

### F50. mathematical-expression · PDF p.235 · `high`

$$
T^{\ast} : Y^{\ast} \to X^{\ast},
$$

- **原始转写:** `T∗: Y∗→X∗,`
- **英文上下文:** first considering the adjoint operator T∗: Y∗→X∗,
- **转写说明:** clean mathematical typography

### F51. equation-or-identity · PDF p.235 · `high`

$$
f(n)^ =1 f(x)e^{- \pi i nx} dx.
$$

- **原始转写:** `f(n)^ =1f(x)e-πinxdx.`
- **英文上下文:** form coefficientf(n)^ of f. It is given by the formula -1 One can regard this result as saying that the func-
- **转写说明:** clean mathematical typography

### F52. definition · PDF p.235 · `high`

$$
\omega : Y \to \mathbb{R}
$$

- **原始转写:** `ω : Y →R`
- **英文上下文:** defined for all linear functionals ω : Y →R by letting
- **转写说明:** clean mathematical typography

### F53. definition · PDF p.235 · `high`

$$
T^{\ast} \omega (x) = \omega (Tx).
$$

- **原始转写:** `T∗ω(x) = ω(Tx).`
- **英文上下文:** defined for all linear functionals ω : Y →R by letting T∗ω be the functional on X defined by the formula We mention one more important fact about function spaces, which is that certain function spaces X
- **转写说明:** clean mathematical typography

### F54. inequality · PDF p.235 · `high`

$$
< p < \infty
$$

- **原始转写:** `< p < ∞`
- **英文上下文:** spaces Lp[-1, 1] with 1 < p < ∞“lie between” the
- **转写说明:** clean mathematical typography

### F55. definition · PDF p.235 · `high`

$$
L^{1}[-1, 1]
$$

- **原始转写:** `L1[-1, 1]`
- **英文上下文:** spaces L1[-1, 1] and L∞[-1, 1]. The precise definition
- **转写说明:** clean mathematical typography

### F56. definition · PDF p.235 · `high`

$$
L^{\infty} [-1, 1]
$$

- **原始转写:** `L∞[-1, 1]`
- **英文上下文:** spaces L1[-1, 1] and L∞[-1, 1]. The precise definition
- **转写说明:** clean mathematical typography

### F57. mathematical-expression · PDF p.235 · `high`

$$
C^{1}[-1, 1]
$$

- **原始转写:** `C1[-1, 1]`
- **英文上下文:** high-regularity space such as C1[-1, 1] automatically
- **转写说明:** clean mathematical typography

### F58. mathematical-expression · PDF p.235 · `high`

$$
C^{0}[-1, 1],
$$

- **原始转写:** `C0[-1, 1],`
- **英文上下文:** belongs to a low-regularity space such as C0[-1, 1],
- **转写说明:** clean mathematical typography

### F59. inequality · PDF p.236 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
\le p, q, r \le \infty
```

- **原始转写:** `⩽p, q, r ⩽∞`
- **英文上下文:** ing statement. Let 1 ⩽p, q, r ⩽∞satisfy the equation
- **转写说明:** clean mathematical typography

### F60. mathematical-expression · PDF p.236 · `high`

$$
L^{p}(\mathbb{R})
$$

- **原始转写:** `Lp(R)`
- **英文上下文:** a number that is not a positive integer, but, as it turns ing statement. Let 1 ⩽p, q, r ⩽∞satisfy the equation out, it is not just possible to do so, but also extremely Lq(R), respectively, and let f ∗g be the convolution of f
- **转写说明:** clean mathematical typography

### F61. equation-or-identity · PDF p.236 · `high`

$$
1/p + 1/q = 1/r + 1, let f \text{and} g
$$

- **原始转写:** `1/p + 1/q = 1/r + 1, let f and g`
- **英文上下文:** a number that is not a positive integer, but, as it turns ing statement. Let 1 ⩽p, q, r ⩽∞satisfy the equation out, it is not just possible to do so, but also extremely Lq(R), respectively, and let f ∗g be the convolution of f
- **转写说明:** clean mathematical typography

### F62. mathematical-expression · PDF p.236 · `high`

$$
L^{q}(\mathbb{R})
$$

- **原始转写:** `Lq(R)`
- **英文上下文:** Lq(R), respectively, and let f ∗g be the convolution of f
- **转写说明:** clean mathematical typography

### F63. equation-or-identity · PDF p.236 · `high`

$$
f \ast g(x)_{1} =_{/r}
$$

- **原始转写:** `f ∗g(x)1 =/r`
- **英文上下文:** The gamma function, written Γ, is a function that -∞f(y)g(x -y) dy. Then |f ∗g(x)|rdx values, but that makes sense for any real number, and
- **转写说明:** clean mathematical typography

### F64. mathematical-expression · PDF p.236 · `high`

$$
f(y)g(x_{-\infty} -y) dy
$$

- **原始转写:** `-∞f(y)g(x -y) dy`
- **英文上下文:** ∞ The gamma function, written Γ, is a function that and g: that is, f ∗g(x) = agrees with the factorial function at positive integer
- **转写说明:** clean mathematical typography

### F65. mathematical-expression · PDF p.236 · `high`

$$
|_{-\infty}f \ast g(x)|^{r} dx
$$

- **原始转写:** `-∞|f ∗g(x)|rdx`
- **英文上下文:** ∞ 1/r even for any complex number. Actually, for various rea-
- **转写说明:** clean mathematical typography

### F66. mathematical-expression · PDF p.236 · `high`

$$
1/p \infty
$$

- **原始转写:** `1/p ∞`
- **英文上下文:** even for any complex number. Actually, for various rea- ∞ 1/q |f(x)|pdx
- **转写说明:** clean mathematical typography

### F67. mathematical-expression · PDF p.236 · `medium`

$$
1/q
$$

- **原始转写:** `1/q`
- **英文上下文:** ∞ 1/p ∞ |f(x)|pdx |g(x)|qdx
- **转写说明:** fragment, residual prose, or long multi-line expression

### F68. definition · PDF p.236 · `high`

$$
Γ (n) = (n-1)
$$

- **原始转写:** `Γ (n) = (n-1)`
- **英文上下文:** sons it is natural to define Γ so that Γ (n) = (n-1)! for
- **转写说明:** clean mathematical typography

### F69. definition · PDF p.236 · `high`

$$
|f(x)|^{p} dx
$$

- **原始转写:** `|f(x)|pdx`
- **英文上下文:** 1/p ∞ 1/q |g(x)|qdx sons it is natural to define Γ so that Γ (n) = (n-1)! for
- **转写说明:** clean mathematical typography

### F70. definition · PDF p.236 · `high`

$$
|g(x)|^{q} dx
$$

- **原始转写:** `|g(x)|qdx`
- **英文上下文:** 1/q |f(x)|pdx sons it is natural to define Γ so that Γ (n) = (n-1)! for.
- **转写说明:** clean mathematical typography

### F71. equation-or-identity · PDF p.236 · `high`

$$
n = 2, 3,...
$$

- **原始转写:** `n = 2, 3,...`
- **英文上下文:** n = 2, 3,.... Let us start by writing
- **转写说明:** clean mathematical typography


## 定理、命题与理论陈述

### T1. 公式性陈述 · PDF p.233-236 · `medium`

**中文导读：** 这是“函数空间”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> It is common, though not universal, for the norm to be defined by a simple formula and for the space X to consist precisely of those functions f for which the resulting definition ∥ f ∥ X makes sense and is finite.

### T2. 定理 · PDF p.233-236 · `high`

**中文导读：** 这是“函数空间”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> For instance, one basic result about L 2 [- 1, 1] is the Plancherel theorem, which asserts, among other things, that there are numbers (a n) ∞ n =-∞ such that f - N ∑ a n e π i nx → 0 as N →∞. n =- N This shows that any function in L 2 [- 1, 1] can be approximated to any desired accuracy in L 2 by a trigonometric polynomial : that is, an expression of the N n =- N a n e π i nx.

### T3. 公式性陈述 · PDF p.233-236 · `medium`

**中文导读：** 这是“函数空间”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> It is given by the formula f(n) ˆ = 1 f(x) e - π i nx d x. - 1 One can regard this result as saying that the functions e π i nx form a very good basis for L 2 [- 1, 1].

### T4. 定理 · PDF p.233-236 · `high`

**中文导读：** 这是“函数空间”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Mathematical Concepts true if one replaces the interval [- 1, 1] by a set of infinite measure, such as the real line R.) These inclusions cannot be reversed; however, one does have the Sobolev embedding theorem, which allows one to “trade” regularity for integrability.

### T5. 公式性陈述 · PDF p.233-236 · `medium`

**中文导读：** 这是“函数空间”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Similarly, one can often analyze a continuous linear operator T : X → Y from one function space to another by first considering the adjoint operator T ∗ : Y ∗ → X ∗, defined for all linear functionals ω : Y → R by letting T ∗ ω be the functional on X defined by the formula T ∗ ω(x) = ω(Tx).


## 数学概念清单

- **Terence Tao — Terence Tao** · PDF p.233
- **magnitude — magnitude** · PDF p.233
- **函数空间 — function spaces** · PDF p.233
- **norms — norms** · PDF p.233
- **如何 — how** · PDF p.233
- **much — much** · PDF p.233
- **which constant — by which constant** · PDF p.233
- **如何大 — how large** · PDF p.233
- **norm — norm** · PDF p.234
- **supremum norm — supremum norm** · PDF p.234
- **essential supre — essential supre-** · PDF p.234
- **mum — mum** · PDF p.234
- **Banach — Banach** · PDF p.234
- **代数 — algebra** · PDF p.234
- **unitary 变换 — unitary transformations** · PDF p.234
- **Sobolev norms — Sobolev norms** · PDF p.234
- **与 — and** · PDF p.234
- **Sobolev 空间 — Sobolev space** · PDF p.234
- **Lipschitz-continuous — Lipschitz-continuous** · PDF p.234
- **Plancherel 定理 — Plancherel theorem** · PDF p.235
- **trigonometric 多项式 — trigonometric polynomial** · PDF p.235
- **Fourier — Fourier** · PDF p.235
- **coefficient — coefficient** · PDF p.235
- **orthonormal basis — orthonormal basis** · PDF p.235
- **Sobolev — Sobolev** · PDF p.235
- **embedding 定理 — embedding theorem** · PDF p.235
- **连续线性 functionals — continuous linear functionals** · PDF p.235
- **dual — dual** · PDF p.235
- **conjugate exponent — conjugate exponent** · PDF p.235
- **adjoint 算子 — adjoint operator** · PDF p.235
- **Young’s inequality — Young’s inequality** · PDF p.236
- **convolution — convolution** · PDF p.236
- **伽马函数 — gamma function** · PDF p.236

## 展开的原书交叉引用

### R1. 赋范空间与巴拿赫空间 (III.62)

- **对应英文:** Normed Spaces and Banach Spaces
- **图谱节点:** `concept-banach-spaces`
- **出现次数:** 2
- **证据 PDF 页:** 233
> 原文在 PDF 第 233 页显式引用“赋范空间与巴拿赫空间（III.62）”。

### R2. 连续性 (I.3 §5.2)

- **对应英文:** Continuity
- **图谱节点:** `section-article-i-3-some-fundamental-mathematical-definitions-5-2-continuity-64b0827`
- **出现次数:** 1
- **证据 PDF 页:** 234
> 原文在 PDF 第 234 页显式引用“连续性（I.3 §5.2）”。

### R3. 广义函数 (III.18)

- **对应英文:** Distributions
- **图谱节点:** `concept-distributions`
- **出现次数:** 1
- **证据 PDF 页:** 234
> 原文在 PDF 第 234 页显式引用“广义函数（III.18）”。

### R4. 对偶性 (III.19)

- **对应英文:** Duality
- **图谱节点:** `concept-duality`
- **出现次数:** 1
- **证据 PDF 页:** 235
> 原文在 PDF 第 235 页显式引用“对偶性（III.19）”。

### R5. 希尔伯特空间 (III.37)

- **对应英文:** Hilbert Spaces
- **图谱节点:** `concept-hilbert-spaces`
- **出现次数:** 1
- **证据 PDF 页:** 234
> 原文在 PDF 第 234 页显式引用“希尔伯特空间（III.37）”。

### R6. 紧致性与紧化 (III.9)

- **对应英文:** Compactness and Compactification
- **图谱节点:** `concept-compactness`
- **出现次数:** 1
- **证据 PDF 页:** 234
> 原文在 PDF 第 234 页显式引用“紧致性与紧化（III.9）”。

### R7. 高维几何及其概率类比 (IV.26)

- **对应英文:** High-Dimensional Geometry and Its Probabilistic Analogues
- **图谱节点:** `field-high-dimensional-geometry`
- **出现次数:** 1
- **证据 PDF 页:** 233
> 原文在 PDF 第 233 页显式引用“高维几何及其概率类比（IV.26）”。


## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
