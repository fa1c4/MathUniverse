---
id: concept-fourier-transform
lang: cn
name: 傅里叶变换
name_other: Fourier Transform
name_cn: 傅里叶变换
name_en: Fourier Transform
kind: concept
kind_label: 数学概念
branch: analysis
branch_name: 分析
summary: 把函数从位置或时间表述转换到频率表述，使卷积、微分和振荡结构更易分析。
summary_cn: 把函数从位置或时间表述转换到频率表述，使卷积、微分和振荡结构更易分析。
summary_en: Fourier Transform is presented as a central concept associated with Analysis. The knowledge card records its mathematical
  role, motivating questions, representative structure, and links to neighboring topics.
intuition: ''
objects:
- Terence Tao
- even
- odd
- superposition
- scalar multiples
- order的harmonic
- smooth
- Pontryagin
- dual
- plane waves
- frequency
- amplitude
- Fourier coefficients
- frequencies
- Taylor coefficient
- 傅里叶变换
- Fourier
- inversion 公式
- generalized
- diagonalizes
- multiplier
- 能量 level
- Fourier multiplier
- pseudodiffer
- ential 算子
- 估计
- paraproducts
- Plancherel identity
- char
- acter
key_ideas: []
questions:
- 极限是否存在？
- 误差能否被控制？
section: III.27
book_page: 204
book_page_end: 208
pdf_page: 227
pdf_page_end: 231
author: Terence Tao
status: null
status_cn: null
status_en: null
level: 2
value: 3.2
color: '#fb7185'
keywords:
- 傅里叶变换
- Fourier Transform
- III.27
- 分析
- Analysis
- Terence Tao
- even
- odd
- superposition
- scalar multiples
- order的harmonic
- smooth
- Pontryagin
- dual
- plane waves
- frequency
- amplitude
- Fourier coefficients
- frequencies
- Taylor coefficient
- Fourier
- inversion 公式
- generalized
- diagonalizes
- multiplier
- 能量 level
- Fourier multiplier
- pseudodiffer
- ential 算子
- 估计
- paraproducts
- Plancherel identity
- char
- acter
- 表示
- 相等
- convolution 公式
- convolution
- correlations
- uncertainty 原理
- N - 1 ∑ f j (z) = 1 f(ω K z)ω - jk
source_synopsis_en: Fourier Transform is presented as a central concept associated with Analysis. The knowledge card records
  its mathematical role, motivating questions, representative structure, and links to neighboring topics.
outline: []
parent: null
parent_article: null
content_status: deep-source-theory-card
translation_quality: curated
source_kind: null
source_sha256: 9054b5b9b42de7bbfeb307cd7b79af0b87cb299c77cb85d872549623441f9cc1
source_character_count: null
content_path: cn/analysis/concept-fourier-transform.md
relations:
- target: branch-analysis
  type: belongs_to
  label: 归属
  note: 傅里叶变换在本图中主要归入分析。
  directed: true
  weight: 0.55
  hidden: true
  layer: curated
- target: concept-fft
  type: implemented_by
  label: 由其高效实现
  note: 快速傅里叶变换高效实现离散傅里叶变换。
  directed: true
  weight: 1.0
  hidden: false
  layer: curated
- target: concept-wavelets
  type: prerequisite
  label: 先修
  note: 理解后者通常需要先掌握前者的核心思想。
  directed: true
  weight: 0.95
  hidden: false
  layer: curated
- target: concept-heat-equation
  type: solves
  label: 用于求解
  note: 傅里叶方法把热方程分解为独立频率模式。
  directed: true
  weight: 1.0
  hidden: false
  layer: curated
- target: concept-probability-distributions
  type: used_by
  label: 被使用
  note: 概率分布的特征函数本质上是傅里叶变换。
  directed: true
  weight: 1.0
  hidden: false
  layer: curated
- target: section-article-i-3-some-fundamental-mathematical-definitions-4-3-eigenvalues-and-eigenvectors-49008f3
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“傅里叶变换”显式引用“Eigenvalues and Eigenvectors（I.3 §4.3）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 227
  count: 1
  evidence_en:
  - linear combinations of an orthonormal basis [III.37], or as linear combinations of eigenvectors [I.3 §4.3] of a matrix
    or linear operator [III.50].
- target: concept-function-spaces
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“傅里叶变换”显式引用“函数空间（III.29）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 230
  count: 1
  evidence_en:
  - measured by a possibly different norm. For a further discussion of this point, see function spaces [III.29]. One particularly
    important and striking estimate of this
- target: section-article-i-3-some-fundamental-mathematical-definitions-2-1-groups-0aca589
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“傅里叶变换”显式引用“Groups（I.3 §2.1）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 227
  count: 1
  evidence_en:
  - quency or energy. The symmetry will usually be associated with a group [I.3 §2.1] G , which is usually Abelian. (In the
    case considered above, it is the two-element
- target: field-harmonic-analysis
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“傅里叶变换”显式引用“调和分析（IV.11）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 228
  count: 1
  evidence_en:
  - In fact, a significant portion of harmonic analysis [IV.11] is devoted to questions of this kind, and to developing tools
    for answering them.
- target: concept-hilbert-spaces
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“傅里叶变换”显式引用“希尔伯特空间（III.37）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 227
  count: 1
  evidence_en:
  - linear algebra, such as the representation of a vector as linear combinations of an orthonormal basis [III.37], or as
    linear combinations of eigenvectors [I.3 §4.3] of
- target: section-article-i-3-some-fundamental-mathematical-definitions-5-6-holomorphic-functions-bc85223
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“傅里叶变换”显式引用“Holomorphic Functions（I.3 §5.6）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 228
  count: 1
  evidence_en:
  - 'Taylor series expansion of a holomorphic function [I.3 §5.6]. If f is holomorphic on the closed unit disk { z ∈ C : |
    z | ⩽ 1 } , then one can write'
- target: concept-linear-operators
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“傅里叶变换”显式引用“线性算子及其性质（III.50）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 227
  count: 1
  evidence_en:
  - or as linear combinations of eigenvectors [I.3 §4.3] of a matrix or linear operator [III.50]. For a more complicated example,
    let us fix a positive
- target: field-operator-algebras
  type: cross_reference
  label: 书内交叉引用
  note: 原书在“傅里叶变换”中显式指向“算子代数”（聚合 1 次）。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 230
  count: 1
- target: result-additive-number-theory
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“傅里叶变换”显式引用“加法数论中的问题与结果（V.27）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 230
  count: 1
  evidence_en:
  - distribution [III.71 §5]; one can even use such methods to establish vinogradov’s theorem [V.27], that every sufficiently
    large odd number is the sum of three
- target: field-representation-theory
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“傅里叶变换”显式引用“表示论（IV.9）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 227
  count: 1
  evidence_en:
  - tool in the study of groups, and more precisely in the representation theory [IV.9] of groups, which concerns different
    ways in which a group can be regarded
- target: concept-special-functions
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“傅里叶变换”显式引用“特殊函数（III.85）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 230
  count: 1
  evidence_en:
  - as well as expansions of functions in terms of special polynomials [III.85] such as orthogonal polynomials or spherical
    harmonics [III.87].
- target: concept-spectrum
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“傅里叶变换”显式引用“谱（III.86）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 230
  count: 1
  evidence_en:
  - waves by (generalized) eigenfunctions of that operator. This leads to the subject of spectral theory [III.86] and functional
    calculus; one can also study the alge-
- target: concept-spherical-harmonics
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“傅里叶变换”显式引用“球谐函数（III.87）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 230
  count: 1
  evidence_en:
  - polynomials [III.85] such as orthogonal polynomials or spherical harmonics [III.87]. The Fourier transform decomposes
    a function ex-
- target: section-concept-probability-distributions-5-the-normal-distribution-and-the-central-limit-th-f28336a
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“傅里叶变换”显式引用“The Normal Distribution and the Central Limit Theorem（III.71 §5）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 230
  count: 1
  evidence_en:
  - random variables will eventually resemble a gaussian distribution [III.71 §5]; one can even use such methods to establish
    vinogradov’s theorem [V.27], that
- target: concept-transforms
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“傅里叶变换”显式引用“变换（III.91）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 230
  count: 1
  evidence_en:
  - or the Mellin transform (for more about other transforms, see the article transforms [III.91]), which are very similar
    algebraically to the Fourier transform and
- target: concept-trigonometric-functions
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“傅里叶变换”显式引用“三角函数（III.92）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 227
  count: 1
  evidence_en:
  - tant examples is a decomposition into the trigonometric functions [III.92] sin (nx) and cos (nx) . They are also often
    related to physical concepts such as fre-
- target: application-wavelet-applications
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“傅里叶变换”显式引用“小波及其应用（VII.3）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 230
  count: 1
  evidence_en:
  - to some variants of the Fourier transform, such as wavelet transforms [VII.3], which are better suited to a number of
    problems in applied and computational
math_content_version: 0.5.0
source_catalog_id: concept-fourier-transform
definition_count: 6
theory_statement_count: 18
formula_count: 65
concept_marker_count: 37
expanded_reference_count: 16
formula_confidence:
  medium: 6
  high: 52
  low: 7
---

# 傅里叶变换

> English: **Fourier Transform**

## 概览

把函数从位置或时间表述转换到频率表述，使卷积、微分和振荡结构更易分析。

## 知识地图坐标

- 类型：**数学概念**
- 分支：**分析**
- 原书位置：**III.27**
- 书中页码：**204**
- PDF 页码：**227**
- 作者：**Terence Tao**

## 核心问题

- 极限是否存在？
- 误差能否被控制？

## 直接联系

- **归属** → **分析**：傅里叶变换在本图中主要归入分析。
- **由其高效实现** → **快速傅里叶变换**：快速傅里叶变换高效实现离散傅里叶变换。
- **先修** → **小波**：理解后者通常需要先掌握前者的核心思想。
- **用于求解** → **热方程**：傅里叶方法把热方程分解为独立频率模式。
- **被使用** → **概率分布**：概率分布的特征函数本质上是傅里叶变换。
- **书内交叉引用** → **特征值与特征向量**：原书在“傅里叶变换”中显式指向“特征值与特征向量”（聚合 1 次）。
- **书内交叉引用** → **函数空间**：原书在“傅里叶变换”中显式指向“函数空间”（聚合 1 次）。
- **书内交叉引用** → **群**：原书在“傅里叶变换”中显式指向“群”（聚合 1 次）。
- **书内交叉引用** → **调和分析**：原书在“傅里叶变换”中显式指向“调和分析”（聚合 1 次）。
- **书内交叉引用** → **希尔伯特空间**：原书在“傅里叶变换”中显式指向“希尔伯特空间”（聚合 1 次）。
- **书内交叉引用** → **全纯函数**：原书在“傅里叶变换”中显式指向“全纯函数”（聚合 1 次）。
- **书内交叉引用** → **线性算子及其性质**：原书在“傅里叶变换”中显式指向“线性算子及其性质”（聚合 1 次）。
- **书内交叉引用** → **算子代数**：原书在“傅里叶变换”中显式指向“算子代数”（聚合 1 次）。
- **书内交叉引用** → **加法数论中的问题与结果**：原书在“傅里叶变换”中显式指向“加法数论中的问题与结果”（聚合 1 次）。
- **书内交叉引用** → **表示论**：原书在“傅里叶变换”中显式指向“表示论”（聚合 1 次）。
- **书内交叉引用** → **特殊函数**：原书在“傅里叶变换”中显式指向“特殊函数”（聚合 1 次）。
- **书内交叉引用** → **谱**：原书在“傅里叶变换”中显式指向“谱”（聚合 1 次）。
- **书内交叉引用** → **球谐函数**：原书在“傅里叶变换”中显式指向“球谐函数”（聚合 1 次）。
- **书内交叉引用** → **正态分布与中心极限定理**：原书在“傅里叶变换”中显式指向“正态分布与中心极限定理”（聚合 1 次）。
- **书内交叉引用** → **变换**：原书在“傅里叶变换”中显式指向“变换”（聚合 1 次）。
- **书内交叉引用** → **三角函数**：原书在“傅里叶变换”中显式指向“三角函数”（聚合 1 次）。
- **书内交叉引用** → **小波及其应用**：原书在“傅里叶变换”中显式指向“小波及其应用”（聚合 1 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# 傅里叶变换：完整数学理论卡

> English: **The Fourier Transform**

## 来源与覆盖

- **原书位置:** III.27
- **数学分支:** analysis
- **定义陈述:** 6
- **理论陈述:** 18
- **公式:** 65
- **概念标记:** 37
- **显式引用:** 16

## 严谨定义与定义性陈述

### D1. even

- **英文术语:** even
- **证据位置:** PDF p.227-231; confidence `high`

**中文结构化表述：** 当满足以下条件时，称该对象为“even”： f(- x) = f(x) for every x, and it is called odd if f(- x) = - f(x) for every x 。

**原文严谨表述：**

> For instance, f is called even if f(- x) = f(x) for every x, and it is called odd if f(- x) = - f(x) for every x.

### D2. order的harmonic

- **英文术语:** harmonic of order
- **证据位置:** PDF p.227-231; confidence `medium`

**中文结构化表述：** “order的harmonic”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> If f is such a function and j is an integer between 0 and n - 1, then we say that f is a harmonic of order j if it has the following property.

### D3. N - 1 ∑ f j (z) = 1 f(ω K z)ω - jk

- **英文术语:** n - 1 ∑ f j (z) = 1 f(ω k z)ω - jk
- **证据位置:** PDF p.227-231; confidence `medium`

**中文结构化表述：** “N - 1 ∑ f j (z) = 1 f(ω K z)ω - jk”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> If we define n - 1 ∑ f j (z) = 1 f(ω k z)ω - jk, n k = 0 then it is a simple exercise to prove that n - 1 ∑ f j (z) f(z) = j = 0 j ω - jk = n if k = 0 for every z (use the fact that and 0 otherwise), and that f j (ωz) = ω j f j (z) for every z.

### D4. Pontryagin

- **英文术语:** Pontryagin
- **证据位置:** PDF p.227-231; confidence `medium`

**中文结构化表述：** “Pontryagin”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> The group Z is known as the Pontryagin dual of T.

### D5. 傅里叶变换

- **英文术语:** Fourier transform
- **证据位置:** PDF p.227-231; confidence `medium`

**中文结构化表述：** “傅里叶变换”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> These notational differences have some minor benefits and drawbacks, but they are all equivalent to each other. where R d f(x) e - 2 π i x · ξ d x. f(ξ) ˆ = The function f(ξ) ˆ is known as the Fourier transform of f, and the second formula is known as the Fourier inversion formula.

### D6. 傅里叶变换

- **英文术语:** Fourier transform
- **证据位置:** PDF p.227-231; confidence `medium`

**中文结构化表述：** “傅里叶变换”的严格含义由下列英文陈述给出。

**原文严谨表述：**

> This relationship means that the Fourier transform controls certain correlations of a function with itself and with other functions, which makes the Fourier transform an important tool in understanding the randomness and uniform distribution properties of various objects in probability theory, harmonic analysis, and number theory.


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. mathematical-expression · PDF p.227 · `medium`

$$
\iota : x \mapsto x
$$

- **原始转写:** `ι : x ↦x`
- **英文上下文:** real line: one is the identity map ι : x ↦x and the
- **转写说明:** fragment, residual prose, or long multi-line expression

### F2. mathematical-expression · PDF p.227 · `medium`

$$
\rho : x \mapsto -x
$$

- **原始转写:** `ρ : x ↦-x`
- **英文上下文:** other is the reflection ρ : x ↦-x. Now any transfor-
- **转写说明:** fragment, residual prose, or long multi-line expression

### F3. definition · PDF p.227 · `high`

$$
g(x) = f (\phi (x))
$$

- **原始转写:** `g(x) = f (φ(x))`
- **英文上下文:** tion of the functions defined on the real line: given a function f, the transformed function is the function transformed function is just f(x), while if φ = ρ then it is f(-x). If f is either even or odd, then both the
- **转写说明:** clean mathematical typography

### F4. definition · PDF p.227 · `high`

$$
\phi = \iota
$$

- **原始转写:** `φ = ι`
- **英文上下文:** tion of the functions defined on the real line: given a function f, the transformed function is the function transformed function is just f(x), while if φ = ρ then it is f(-x). If f is either even or odd, then both the
- **转写说明:** clean mathematical typography

### F5. mathematical-expression · PDF p.227 · `medium`

$$
f(-x)
$$

- **原始转写:** `f(-x)`
- **英文上下文:** it is f(-x). If f is either even or odd, then both the
- **转写说明:** fragment, residual prose, or long multi-line expression

### F6. definition · PDF p.227 · `high`

$$
f(-x) = f(x)
$$

- **原始转写:** `f(-x) = f(x)`
- **英文上下文:** f is called even if f(-x) = f(x) for every x, and it
- **转写说明:** clean mathematical typography

### F7. definition · PDF p.227 · `high`

$$
f(-x) = -f(x)
$$

- **原始转写:** `f(-x) = -f(x)`
- **英文上下文:** is called odd if f(-x) = -f(x) for every x. Further-
- **转写说明:** clean mathematical typography

### F8. equation-or-identity · PDF p.227 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
f(x) = x^{3} + 3x^{2} + 3x +
```

- **原始转写:** `f(x) = x3+ 3x2+ 3x +`
- **英文上下文:** the function f(x) = x3+ 3x2+ 3x + 1 is neither even
- **转写说明:** expression appears truncated

### F9. mathematical-expression · PDF p.227 · `high`

$$
(x) + f
$$

- **原始转写:** `(x) + f`
- **英文上下文:** nor odd, but it can be written as fe(x) + fo(x), where
- **转写说明:** clean mathematical typography

### F10. equation-or-identity · PDF p.227 · `high`

$$
f_{e}(x) = 3x^{2} + 1 \text{and} f_{o}(x) = x^{3} + 3x
$$

- **原始转写:** `fe(x) = 3x2+ 1 and fo(x) = x3+ 3x`
- **英文上下文:** the function f(x) = x3+ 3x2+ 3x + 1 is neither even nor odd, but it can be written as fe(x) + fo(x), where function f, the decomposition is unique and is given by the formulas
- **转写说明:** clean mathematical typography

### F11. equation-or-identity · PDF p.227 · `high`

$$
f_{e}(x) =\frac{1}{2}(f(x) + f(-x))
$$

- **原始转写:** `fe(x) =12(f(x) + f(-x))`
- **英文上下文:** function f, the decomposition is unique and is given by the formulas and fo(x) =1
- **转写说明:** clean mathematical typography

### F12. equation-or-identity · PDF p.227 · `high`

$$
f (\omega z) = \omega ^{j}f (z)
$$

- **原始转写:** `f (ωz) = ωjf (z)`
- **英文上下文:** positive power of ω gives 1). Then f (ωz) = ωjf (z)
- **转写说明:** clean mathematical typography

### F13. equation-or-identity · PDF p.227 · `high`

$$
f_{o}(x) =\frac{1}{2}(f(x) -f(-x)).
$$

- **原始转写:** `fo(x) =12(f(x) -f(-x)).`
- **英文上下文:** 2(f(x) + f(-x)) and III. Mathematical Concepts
- **转写说明:** clean mathematical typography

### F14. definition · PDF p.228 · `high`

$$
f_{j}(z) =1^{n - 1}
$$

- **原始转写:** `fj(z) =1n-1`
- **英文上下文:** which again turns out to be unique. If we define zero very quickly and it is easy to show that the Fourier f(ωkz)ω-jk, series
- **转写说明:** clean mathematical typography

### F15. equation-or-identity · PDF p.228 · `high`

$$
f (n)z_{n =-\infty}^{n}
$$

- **原始转写:** `n=-∞f (n)z^n`
- **英文上下文:** n=-∞f (n)z^n converges. The issue becomes
- **转写说明:** clean mathematical typography

### F16. equation-or-identity · PDF p.228 · `high`

$$
f(\omega _{k = 0}^{k}z)\omega ^{- jk},
$$

- **原始转写:** `k=0f(ωkz)ω-jk,`
- **英文上下文:** \sum fj(z) =1 merely continuous). Then one must be careful to specthen it is a simple exercise to prove that
- **转写说明:** clean mathematical typography

### F17. equation-or-identity · PDF p.228 · `high`

$$
f(z) =^{n j = - 0 1} f^{j}(z)_{j}\omega ^{- jk} = n \text{if} k = 0
$$

- **原始转写:** `f(z) =nj=-01fj(z)jω-jk = n if k = 0`
- **英文上下文:** then it is a simple exercise to prove that ify the precise sense in which the series converges. for every z (use the fact that The group of symmetries associated with this ver-
- **转写说明:** clean mathematical typography

### F18. equation-or-identity · PDF p.228 · `high`

$$
f_{j}(\omega z) = \omega ^{j}f_{j}(z)
$$

- **原始转写:** `fj(ωz) = ωjfj(z)`
- **英文上下文:** and 0 otherwise), and that fj(ωz) = ωjfj(z) for every
- **转写说明:** clean mathematical typography

### F19. mathematical-expression · PDF p.228 · `high`

$$
1, \omega,..., \omega ^{n - 1}
$$

- **原始转写:** `1, ω,..., ωn-1`
- **英文上下文:** 1, ω,..., ωn-1, or the cyclic group of order n. The root
- **转写说明:** clean mathematical typography

### F20. mathematical-expression · PDF p.228 · `medium`

$$
\pi j/n.
$$

- **原始转写:** `πj/n.`
- **英文上下文:** ωjis associated with the rotation of the complex plane important here as well, namely the additive group Z of all integers. If we take two of our basic symmetric func- Now let us consider infinite groups. Let f be a
- **转写说明:** fragment, residual prose, or long multi-line expression

### F21. mathematical-expression · PDF p.228 · `high`

$$
z^{m + n}
$$

- **原始转写:** `zm+n`
- **英文上下文:** obtain the function zm+n, so the map n →znis an iso-
- **转写说明:** clean mathematical typography

### F22. mathematical-expression · PDF p.228 · `high`

$$
n \to z^{n}
$$

- **原始转写:** `n →zn`
- **英文上下文:** obtain the function zm+n, so the map n →znis an iso-
- **转写说明:** clean mathematical typography

### F23. equation-or-identity · PDF p.228 · `high`

$$
{z \in \mathbb{C} : |z| = 1}
$$

- **原始转写:** `{z ∈C : |z| = 1}`
- **英文上下文:** {z ∈C : |z| = 1}. To avoid technical issues we shall
- **转写说明:** clean mathematical typography

### F24. equation-or-identity · PDF p.228 · `high`

$$
f (z) = cz^{n}
$$

- **原始转写:** `f (z) = czn`
- **英文上下文:** f (z) = cznfor some integer n and some constant
- **转写说明:** clean mathematical typography

### F25. definition · PDF p.228 · `high`

$$
\omega = e^{2 \pi i /n}
$$

- **原始转写:** `ω = e2πi/n`
- **英文上下文:** c, then f will have rotational symmetry of order n. related areas of harmonic analysis, the most important Fourier transform is defined on the Euclidean space Rd. all complex numbers z. After our earlier examples, it
- **转写说明:** clean mathematical typography

### F26. definition · PDF p.228 · `high`

$$
f(\omega z) = f(z)
$$

- **原始转写:** `f(ωz) = f(z)`
- **英文上下文:** c, then f will have rotational symmetry of order n. related areas of harmonic analysis, the most important Fourier transform is defined on the Euclidean space Rd. all complex numbers z. After our earlier examples, it
- **转写说明:** clean mathematical typography

### F27. mathematical-expression · PDF p.228 · `high`

$$
f :\mathbb{R}^{d} \to \mathbb{C}
$$

- **原始转写:** `f : Rd→C`
- **英文上下文:** Among all functions f : Rd→C, the ones considered to
- **转写说明:** clean mathematical typography

### F28. equation-or-identity · PDF p.228 · `high`

$$
f(x) = c_{\xi}
$$

- **原始转写:** `f(x) = cξ`
- **英文上下文:** be “basic” are the plane waves f(x) = cξe2πix·ξ, where
- **转写说明:** clean mathematical typography

### F29. mathematical-expression · PDF p.228 · `high`

$$
\xi \in \mathbb{R}^{d}
$$

- **原始转写:** `ξ ∈Rd`
- **英文上下文:** ξ ∈Rdis a vector (known as the frequency of the plane
- **转写说明:** clean mathematical typography

### F30. transform · PDF p.228 · `high`

$$
f(z) =_{n =-\infty} f(n)z^{n},
$$

- **原始转写:** `f(z) =n=-∞f(n)z^n,`
- **英文上下文:** ∞ \sum Notice that sets of the form Hλ = {x : x · ξ = λ} are where the numbers f(n)^, called the Fourier coefficients
- **转写说明:** clean mathematical typography

### F31. equation-or-identity · PDF p.228 · `high`

$$
H_{\lambda} = {x : x \cdot \xi = \lambda }
$$

- **原始转写:** `Hλ = {x : x · ξ = λ}`
- **英文上下文:** Notice that sets of the form Hλ = {x : x · ξ = λ} are
- **转写说明:** clean mathematical typography

### F32. mathematical-expression · PDF p.228 · `high`

$$
H_{\lambda + 2 \pi}.
$$

- **原始转写:** `Hλ+2π.`
- **英文上下文:** f on Hλ is always equal to the value taken on Hλ+2π.
- **转写说明:** clean mathematical typography

### F33. equation-or-identity · PDF p.228 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
f(n)^ =
```

- **原始转写:** `f(n)^ =`
- **英文上下文:** f on Hλ is always equal to the value taken on Hλ+2π. f(eiθ)e-inθdθ. This explains the name “plane waves.” It turns out that 2π
- **转写说明:** expression appears truncated

### F34. mathematical-expression · PDF p.228 · `high`

$$
f(e^{i \theta} )e^{- i n\theta} d\theta.
$$

- **原始转写:** `f(eiθ)e-inθdθ.`
- **英文上下文:** 2π f on Hλ is always equal to the value taken on Hλ+2π. f(n)^ = This explains the name “plane waves.” It turns out that
- **转写说明:** clean mathematical typography

### F35. inequality · PDF p.228 · `high`

$$
{z \in \mathbb{C} : |z| \le 1}
$$

- **原始转写:** `{z ∈C : |z| ⩽1}`
- **英文上下文:** {z ∈C : |z| ⩽1}, then one can write
- **转写说明:** clean mathematical typography

### F36. equation-or-identity · PDF p.228 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
f(x) = f(\xi )^ e^{2 \pi i x \cdot \xi} d\xi,
```

- **原始转写:** `f(x) =f(ξ)^e2πix·ξdξ,`
- **英文上下文:** ∞ n=-∞f (n)z^n converges. The issue becomes Rd
- **转写说明:** clean mathematical typography

### F37. definition · PDF p.228 · `high`

$$
f(z) =_{n = 0}
$$

- **原始转写:** `f(z) =n=0`
- **英文上下文:** \sum anzn, 1. In some texts, the Fourier transform is defined slightly difwhere the Taylor coefficient an is given by the formula
- **转写说明:** clean mathematical typography

### F38. mathematical-expression · PDF p.228 · `medium`

$$
f(z)
$$

- **原始转写:** `f(z)`
- **英文上下文:** where the Taylor coefficient an is given by the formula ferently, with factors such as 2π and -1 being moved to other places. These notational differences have some minor benefits and an =
- **转写说明:** fragment, residual prose, or long multi-line expression

### F39. equation-or-identity · PDF p.228 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
a_{n} =
```

- **原始转写:** `an =`
- **英文上下文:** f(z) places. These notational differences have some minor benefits and zn+1 dz. drawbacks, but they are all equivalent to each other.
- **转写说明:** expression appears truncated

### F40. equation-or-identity · PDF p.228 · `high`

$$
z_{| z |= 1 n + 1} dz.
$$

- **原始转写:** `|z|=1zn+1 dz.`
- **英文上下文:** places. These notational differences have some minor benefits and an = ∞ n=-∞f (n)z^n converges. The issue becomes
- **转写说明:** clean mathematical typography

### F41. transform · PDF p.229 · `high`

$$
f(x)_{\mathbb{R} d}e^{- 2 \pi i x \cdot \xi} dx.
$$

- **原始转写:** `Rd f(x)e-2πix·ξ dx.`
- **英文上下文:** where f(ξ)^ = The function f(ξ)^ is known as the Fourier transform
- **转写说明:** clean mathematical typography

### F42. transform · PDF p.229 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
f(\xi )^ =
```

- **原始转写:** `f(ξ)^ =`
- **英文上下文:** where Rd f(x)e-2πix·ξ dx. The function f(ξ)^ is known as the Fourier transform of f, and the second formula is known as the Fourier
- **转写说明:** expression appears truncated

### F43. mathematical-expression · PDF p.229 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
f(\xi )^ e^{2 \pi i x \cdot \xi} d\xi
```

- **原始转写:** `f(ξ)^e2πix·ξdξ`
- **英文上下文:** of plane waves, and the Laplacian has a very simple effect on each plane wave. To be explicit about it, Δf(x) = Δ Rd
- **转写说明:** clean mathematical typography

### F44. equation-or-identity · PDF p.229 · `high`

$$
\Delta f(x) = \Delta
$$

- **原始转写:** `Δf(x) = Δ`
- **英文上下文:** effect on each plane wave. To be explicit about it, f(ξ)^e2πix·ξdξ Rd f(ξ)^Δe2πix·ξdξ
- **转写说明:** clean mathematical typography

### F45. mathematical-expression · PDF p.229 · `high`

$$
f(\xi )^ \Delta e^{2 \pi i x \cdot \xi} d\xi
$$

- **原始转写:** `f(ξ)^Δe2πix·ξdξ`
- **英文上下文:** Δf(x) = Δ Rd =
- **转写说明:** clean mathematical typography

### F46. mathematical-expression · PDF p.229 · `high`

$$
(_{\mathbb{R} d}-4\pi ^{2}|\xi |^{2}) ^f(\xi )e^{2 \pi i x \cdot \xi} d\xi,
$$

- **原始转写:** `Rd(-4π2|ξ|2) ^f(ξ)e2πix·ξ dξ,`
- **英文上下文:** = Rd which gives us a formula for the Laplacian of a gen-
- **转写说明:** clean mathematical typography

### F47. transform · PDF p.229 · `high`

$$
\Delta f(x) = \Delta f(\xi )e^{2 \pi i x \cdot \xi} d\xi.
$$

- **原始转写:** `Δf(x) =Δf(ξ)e2πix·ξdξ.`
- **英文上下文:** plane waves. But any such representation is unique, and the Fourier inversion formula tells us that Rd Therefore,
- **转写说明:** clean mathematical typography

### F48. definition · PDF p.229 · `high`

$$
\Delta f(\xi ) = (-4\pi ^{2}|\xi |^{2})f(\xi ),
$$

- **原始转写:** `Δf(ξ) = (-4π2|ξ|2)f(ξ),`
- **英文上下文:** Rd Therefore, a fact that can also be derived directly from the definition of the Fourier transform using integration by
- **转写说明:** clean mathematical typography

### F49. equation-or-identity · PDF p.229 · `high`

$$
\Delta f(x) =_{j = 1} \partial x\partial ^{2}f_{2}
$$

- **原始转写:** `Δf(x) =j=1∂x∂2f2`
- **英文上下文:** d \sum where we think of the vector x in coordinate form, x = (x1,..., xd), and of f as a function f(x1,..., xd) of d
- **转写说明:** clean mathematical typography

### F50. mathematical-expression · PDF p.229 · `high`

$$
-4\pi ^{2}|\xi |^{2}
$$

- **原始转写:** `-4π2|ξ|2`
- **英文上下文:** the multiplier -4π2|ξ|2. The quantity -4π2|ξ|2can be
- **转写说明:** clean mathematical typography

### F51. mathematical-expression · PDF p.229 · `high`

$$
(x_{1},..., x_{d})
$$

- **原始转写:** `(x1,..., xd)`
- **英文上下文:** j=1 where we think of the vector x in coordinate form, x = real variables. To avoid technicalities let us consider only those functions that are smooth enough for the
- **转写说明:** clean mathematical typography

### F52. mathematical-expression · PDF p.229 · `high`

$$
f(x_{1},..., x_{d}) of d
$$

- **原始转写:** `f(x1,..., xd) of d`
- **英文上下文:** j=1 where we think of the vector x in coordinate form, x = real variables. To avoid technicalities let us consider only those functions that are smooth enough for the
- **转写说明:** clean mathematical typography

### F53. equation-or-identity · PDF p.229 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
f(x) =
```

- **原始转写:** `f(x) =`
- **英文上下文:** wave such as f(x) = e2πix·ξ, there is a very simple
- **转写说明:** expression appears truncated

### F54. equation-or-identity · PDF p.229 · `high`

$$
\Delta e^{2 \pi i x \cdot \xi} = -4\pi ^{2}|\xi |^{2}e^{2 \pi i x \cdot \xi}.
$$

- **原始转写:** `Δe2πix·ξ= -4π2|ξ|2e2πix·ξ.`
- **英文上下文:** wave such as f(x) = e2πix·ξ, there is a very simple relationship: That is, the effect of the Laplacian on the plane wave e2πix·ξis to multiply it by the scalar -4π2|ξ|2. In
- **转写说明:** clean mathematical typography

### F55. equation-or-identity · PDF p.229 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
\Delta ^{n}f(\xi ) = (-4\pi ^{2}|\xi |^{2})^{n} ^f(\xi )
```

- **原始转写:** `Δnf(ξ) = (-4π2|ξ|2)n ^f(ξ)`
- **英文上下文:** the above formula to compute higher powers of the Laplacian: \int for n = 0, 1, 2,....
- **转写说明:** clean mathematical typography

### F56. equation-or-identity · PDF p.229 · `high`

$$
n = 0, 1, 2,....
$$

- **原始转写:** `n = 0, 1, 2,....`
- **英文上下文:** Δnf(ξ) = (-4π2|ξ|2)n ^f(ξ) \int Indeed, we are now in a position to develop more general functions of the Laplacian. For instance, we can
- **转写说明:** clean mathematical typography

### F57. equation-or-identity · PDF p.229 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
-\Delta f(\xi ) = 2\pi |\xi |f(\xi ).^
```

- **原始转写:** `-Δf(ξ) = 2π|ξ|f(ξ).^`
- **英文上下文:** -Δf(ξ) = 2π|ξ|f(ξ).^
- **转写说明:** clean mathematical typography

### F58. equation-or-identity · PDF p.229 · `high`

$$
-\Delta f(\xi ) = 2\pi |\xi |f(\xi ).
$$

- **原始转写:** `-Δf(ξ) = 2π|ξ|f(ξ).`
- **英文上下文:** take a square root as follows: \int This leads to the theory of fractional differential operators (which are in turn a special case of pseudodiffer-
- **转写说明:** clean mathematical typography

### F59. mathematical-expression · PDF p.229 · `high`

$$
(\mathbb{R}^{d})^{\ast}
$$

- **原始转写:** `(Rd)∗`
- **英文上下文:** be (Rd)∗, the dual vector space to Rd. But this subtlety is not too
- **转写说明:** clean mathematical typography

### F60. mathematical-expression · PDF p.230 · `medium`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
(f (x), g(x)) \mapsto
```

- **原始转写:** `(f (x), g(x)) ↦`
- **英文上下文:** of the pointwise product operation (f (x), g(x)) ↦
- **转写说明:** fragment, residual prose, or long multi-line expression

### F61. equation-or-identity · PDF p.230 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
|_{\mathbb{R} d}f (x)|^{2} dx =
```

- **原始转写:** `Rd |f (x)|2 dx =`
- **英文上下文:** type is the Plancherel identity, of a plane wave is replaced by the notion of a char- Rd | ^f(ξ)|2 dξ, acter (if the group is Abelian) or a representation (if
- **转写说明:** expression appears truncated

### F62. transform · PDF p.230 · `high`

$$
|_{\mathbb{R} d} ^f(\xi )|^{2} d\xi,
$$

- **原始转写:** `Rd | ^f(ξ)|2 dξ,`
- **英文上下文:** of a plane wave is replaced by the notion of a char- Rd |f (x)|2 dx = acter (if the group is Abelian) or a representation (if which shows that the L2-norm of a Fourier transform is
- **转写说明:** clean mathematical typography

### F63. mathematical-expression · PDF p.230 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
f(\xi )^ g(\xi )^ e^{2 \pi i x \cdot \xi} d\xi.
```

- **原始转写:** `f(ξ)^g(ξ)^e2πix·ξdξ.`
- **英文上下文:** important series expansions, notably Dirichlet series, as well as expansions of functions in terms of special Rd f (y)g(x -y) dy = polynomials [III.85] such as orthogonal polynomials
- **转写说明:** clean mathematical typography

### F64. equation-or-identity · PDF p.230 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
f (y)g(x_{\mathbb{R} d} -y) dy =
```

- **原始转写:** `Rd f (y)g(x -y) dy =`
- **英文上下文:** as well as expansions of functions in terms of special f(ξ)^g(ξ)^e2πix·ξdξ. polynomials [III.85] such as orthogonal polynomials Rd
- **转写说明:** expression appears truncated

### F65. transform · PDF p.230 · `high`

$$
f \ast g(x) =_{\mathbb{R} d} f(y)g(x -y) dy
$$

- **原始转写:** `f ∗g(x) =Rd f(y)g(x -y) dy`
- **英文上下文:** This formula allows one to analyze the convolution The Fourier transform decomposes a function exactly into many components, each of which has a precise frequency. In some applications it is more useful
- **转写说明:** clean mathematical typography


## 定理、命题与理论陈述

### T1. 公式性陈述 · PDF p.227-231 · `medium`

**中文导读：** 这是“傅里叶变换”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> We have a group of two transformations of the real line: one is the identity map ι : x ↦ x and the other is the reflection ρ : x ↦- x.

### T2. 公式性陈述 · PDF p.227-231 · `medium`

**中文导读：** 这是“傅里叶变换”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> In fact, inspired by this, we can give a general formula for a decomposition of f into harmonics, which again turns out to be unique.

### T3. 公式性陈述 · PDF p.227-231 · `medium`

**中文导读：** 这是“傅里叶变换”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Indeed, one can write ∞ ∑ f(n)z ˆ n, f(z) = n =-∞ where the numbers f(n) ˆ, called the Fourier coefficients of f at the frequencies n, are given by the formula 2 π f(e i θ) e - i nθ d θ. f(n) ˆ = 2 π This formula can be thought of as the limiting case n → ∞ of the previous decomposition, restricted to the unit circle.

### T4. 公式性陈述 · PDF p.227-231 · `medium`

**中文导读：** 这是“傅里叶变换”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> If f is holomorphic on the closed unit disk {z ∈ C : | z | ⩽ 1}, then one can write ∞ ∑ a n z n, f(z) = n = 0 where the Taylor coefficient a n is given by the formula f(z) a n = z n + 1 d z.

### T5. 公式性陈述 · PDF p.227-231 · `medium`

**中文导读：** 这是“傅里叶变换”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> These notational differences have some minor benefits and drawbacks, but they are all equivalent to each other. where R d f(x) e - 2 π i x · ξ d x. f(ξ) ˆ = The function f(ξ) ˆ is known as the Fourier transform of f, and the second formula is known as the Fourier inversion formula.

### T6. 公式性陈述 · PDF p.227-231 · `medium`

**中文导读：** 这是“傅里叶变换”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Given a function f : R d → C, its Laplacian Δ f is defined by the formula d ∑ ∂ 2 f Δ f(x) =, ∂x 2 j j = 1 where we think of the vector x in coordinate form, x = (x 1,..., x d), and of f as a function f(x 1,..., x d) of d real variables.

### T7. 公式性陈述 · PDF p.227-231 · `medium`

**中文导读：** 这是“傅里叶变换”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> To avoid technicalities let us consider only those functions that are smooth enough for the above formula to make sense without any difficulty.

### T8. 公式性陈述 · PDF p.227-231 · `medium`

**中文导读：** 这是“傅里叶变换”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> To be explicit about it, f(ξ) ˆ e 2 π i x · ξ d ξ Δ f(x) = Δ R d f(ξ) ˆ Δ e 2 π i x · ξ d ξ = R d R d (- 4 π 2 | ξ | 2) ˆ f(ξ) e 2 π i x · ξ d ξ, = which gives us a formula for the Laplacian of a general function.

### T9. 公式性陈述 · PDF p.227-231 · `medium`

**中文导读：** 这是“傅里叶变换”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> This formula represents Δ f as a superposition of plane waves.

### T10. 公式性陈述 · PDF p.227-231 · `medium`

**中文导读：** 这是“傅里叶变换”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> But any such representation is unique, and the Fourier inversion formula tells us that Δ f(ξ) e 2 π i x · ξ d ξ. Δ f(x) = R d Therefore, Δ f(ξ) = (- 4 π 2 | ξ | 2) f(ξ), ˆ a fact that can also be derived directly from the definition of the Fourier transform using integration by parts.

### T11. 公式性陈述 · PDF p.227-231 · `medium`

**中文导读：** 这是“傅里叶变换”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> This identity shows that the Fourier transform diagonalizes the Laplacian: the operation of taking the Laplacian, when viewed using the Fourier transform, is nothing more than multiplication of a function F(ξ) by the multiplier - 4 π 2 | ξ | 2.

### T12. 公式性陈述 · PDF p.227-231 · `medium`

**中文导读：** 这是“傅里叶变换”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> For instance, we can iterate the above formula to compute higher powers of the Laplacian: Δ n f(ξ) = (- 4 π 2 | ξ | 2) n ˆ f(ξ) ∫ for n = 0, 1, 2,....

### T13. 公式性陈述 · PDF p.227-231 · `medium`

**中文导读：** 这是“傅里叶变换”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> One particularly important and striking estimate of this type is the Plancherel identity, R d | f (x) | 2 d x = R d | ˆ f(ξ) | 2 d ξ, which shows that the L 2 -norm of a Fourier transform is actually equal to the L 2 -norm of the original function.

### T14. 公式性陈述 · PDF p.227-231 · `medium`

**中文导读：** 这是“傅里叶变换”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> A variant of the Plancherel identity is the convolution formula : f(ξ) ˆ g(ξ) ˆ e 2 π i x · ξ d ξ.

### T15. 公式性陈述 · PDF p.227-231 · `medium`

**中文导读：** 这是“傅里叶变换”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> R d f (y)g(x - y) d y = R d This formula allows one to analyze the convolution f ∗ g(x) = R d f(y)g(x - y) d y of two functions f and g in terms of their Fourier transforms; in particular, if the Fourier coefficients of f or g are small, then we expect the convolution f ∗ g to be small as well.

### T16. 定理 · PDF p.227-231 · `high`

**中文导读：** 这是“傅里叶变换”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> For instance, one can pursue the above ideas to establish the central limit theorem, which asserts that the sum of many independent random variables will eventually resemble a gaussian distribution [III.71 §5]; one can even use such methods to establish vinogradov’s theorem [V.27], that every sufficiently large odd number is the sum of three primes.

### T17. 理论陈述 · PDF p.227-231 · `medium`

**中文导读：** 这是“傅里叶变换”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Such decompositions can have the advantage of being less constrained by the uncertainty principle, which asserts that it is impossible for both a function and its Fourier transform to be concentrated in very small regions of R d.

### T18. 理论陈述 · PDF p.227-231 · `medium`

**中文导读：** 这是“傅里叶变换”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> The uncertainty principle, being fundamental to quantum mechanics, also connects the Fourier transform to mathematical physics, and in particular to the connections between classical and quantum physics, which can be studied rigorously using the methods of geometric quantization and microlocal analysis.


## 数学概念清单

- **Terence Tao — Terence Tao** · PDF p.227
- **even — even** · PDF p.227
- **odd — odd** · PDF p.227
- **superposition — superposition** · PDF p.227
- **scalar multiples — scalar multiples** · PDF p.227
- **order的harmonic — harmonic of order** · PDF p.227
- **smooth — smooth** · PDF p.228
- **Pontryagin — Pontryagin** · PDF p.228
- **dual — dual** · PDF p.228
- **plane waves — plane waves** · PDF p.228
- **frequency — frequency** · PDF p.228
- **amplitude — amplitude** · PDF p.228
- **Fourier coefficients — Fourier coefficients** · PDF p.228
- **frequencies — frequencies** · PDF p.228
- **Taylor coefficient — Taylor coefficient** · PDF p.228
- **傅里叶变换 — Fourier transform** · PDF p.229
- **Fourier — Fourier** · PDF p.229
- **inversion 公式 — inversion formula** · PDF p.229
- **generalized — generalized** · PDF p.229
- **diagonalizes — diagonalizes** · PDF p.229
- **multiplier — multiplier** · PDF p.229
- **能量 level — energy level** · PDF p.229
- **Fourier multiplier — Fourier multiplier** · PDF p.229
- **pseudodiffer — pseudodiffer-** · PDF p.229
- **ential 算子 — ential operators** · PDF p.229
- **估计 — estimates** · PDF p.230
- **paraproducts — paraproducts** · PDF p.230
- **Plancherel identity — Plancherel identity** · PDF p.230
- **char — char-** · PDF p.230
- **acter — acter** · PDF p.230
- **表示 — representation** · PDF p.230
- **相等 — equal** · PDF p.230
- **convolution 公式 — convolution formula** · PDF p.230
- **convolution — convolution** · PDF p.230
- **correlations — correlations** · PDF p.230
- **uncertainty 原理 — uncertainty principle** · PDF p.230
- **N - 1 ∑ f j (z) = 1 f(ω K z)ω - jk — n - 1 ∑ f j (z) = 1 f(ω k z)ω - jk** · PDF p.227

## 展开的原书交叉引用

### R1. Groups (I.3 §2.1)

- **对应英文:** Groups
- **图谱节点:** `section-article-i-3-some-fundamental-mathematical-definitions-2-1-groups-0aca589`
- **出现次数:** 1
- **证据 PDF 页:** 227
> 原文在 PDF 第 227 页显式引用“Groups（I.3 §2.1）”。

### R2. Eigenvalues and Eigenvectors (I.3 §4.3)

- **对应英文:** Eigenvalues and Eigenvectors
- **图谱节点:** `section-article-i-3-some-fundamental-mathematical-definitions-4-3-eigenvalues-and-eigenvectors-49008f3`
- **出现次数:** 1
- **证据 PDF 页:** 227
> 原文在 PDF 第 227 页显式引用“Eigenvalues and Eigenvectors（I.3 §4.3）”。

### R3. Holomorphic Functions (I.3 §5.6)

- **对应英文:** Holomorphic Functions
- **图谱节点:** `section-article-i-3-some-fundamental-mathematical-definitions-5-6-holomorphic-functions-bc85223`
- **出现次数:** 1
- **证据 PDF 页:** 228
> 原文在 PDF 第 228 页显式引用“Holomorphic Functions（I.3 §5.6）”。

### R4. 函数空间 (III.29)

- **对应英文:** Function Spaces
- **图谱节点:** `concept-function-spaces`
- **出现次数:** 1
- **证据 PDF 页:** 230
> 原文在 PDF 第 230 页显式引用“函数空间（III.29）”。

### R5. 希尔伯特空间 (III.37)

- **对应英文:** Hilbert Spaces
- **图谱节点:** `concept-hilbert-spaces`
- **出现次数:** 1
- **证据 PDF 页:** 227
> 原文在 PDF 第 227 页显式引用“希尔伯特空间（III.37）”。

### R6. 线性算子及其性质 (III.50)

- **对应英文:** Linear Operators and Their Properties
- **图谱节点:** `concept-linear-operators`
- **出现次数:** 1
- **证据 PDF 页:** 227
> 原文在 PDF 第 227 页显式引用“线性算子及其性质（III.50）”。

### R7. The Normal Distribution and the Central Limit Theorem (III.71 §5)

- **对应英文:** The Normal Distribution and the Central Limit Theorem
- **图谱节点:** `section-concept-probability-distributions-5-the-normal-distribution-and-the-central-limit-th-f28336a`
- **出现次数:** 1
- **证据 PDF 页:** 230
> 原文在 PDF 第 230 页显式引用“The Normal Distribution and the Central Limit Theorem（III.71 §5）”。

### R8. 特殊函数 (III.85)

- **对应英文:** Special Functions
- **图谱节点:** `concept-special-functions`
- **出现次数:** 1
- **证据 PDF 页:** 230
> 原文在 PDF 第 230 页显式引用“特殊函数（III.85）”。

### R9. 谱 (III.86)

- **对应英文:** The Spectrum
- **图谱节点:** `concept-spectrum`
- **出现次数:** 1
- **证据 PDF 页:** 230
> 原文在 PDF 第 230 页显式引用“谱（III.86）”。

### R10. 球谐函数 (III.87)

- **对应英文:** Spherical Harmonics
- **图谱节点:** `concept-spherical-harmonics`
- **出现次数:** 1
- **证据 PDF 页:** 230
> 原文在 PDF 第 230 页显式引用“球谐函数（III.87）”。

### R11. 变换 (III.91)

- **对应英文:** Transforms
- **图谱节点:** `concept-transforms`
- **出现次数:** 1
- **证据 PDF 页:** 230
> 原文在 PDF 第 230 页显式引用“变换（III.91）”。

### R12. 三角函数 (III.92)

- **对应英文:** Trigonometric Functions
- **图谱节点:** `concept-trigonometric-functions`
- **出现次数:** 1
- **证据 PDF 页:** 227
> 原文在 PDF 第 227 页显式引用“三角函数（III.92）”。

### R13. 调和分析 (IV.11)

- **对应英文:** Harmonic Analysis
- **图谱节点:** `field-harmonic-analysis`
- **出现次数:** 1
- **证据 PDF 页:** 228
> 原文在 PDF 第 228 页显式引用“调和分析（IV.11）”。

### R14. 表示论 (IV.9)

- **对应英文:** Representation Theory
- **图谱节点:** `field-representation-theory`
- **出现次数:** 1
- **证据 PDF 页:** 227
> 原文在 PDF 第 227 页显式引用“表示论（IV.9）”。

### R15. 加法数论中的问题与结果 (V.27)

- **对应英文:** Problems and Results in Additive Number Theory
- **图谱节点:** `result-additive-number-theory`
- **出现次数:** 1
- **证据 PDF 页:** 230
> 原文在 PDF 第 230 页显式引用“加法数论中的问题与结果（V.27）”。

### R16. 小波及其应用 (VII.3)

- **对应英文:** Wavelets and Applications
- **图谱节点:** `application-wavelet-applications`
- **出现次数:** 1
- **证据 PDF 页:** 230
> 原文在 PDF 第 230 页显式引用“小波及其应用（VII.3）”。


## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
