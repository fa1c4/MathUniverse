---
id: section-concept-function-spaces-3-properties-of-function-spaces-b75b40c
lang: cn
name: 函数空间的性质
name_other: Properties of Function Spaces
name_cn: 函数空间的性质
name_en: Properties of Function Spaces
kind: section
kind_label: 原文章节
branch: analysis
branch_name: 分析
summary: 本节围绕“函数空间的性质”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“函数空间”以及分析知识体系中的位置。
summary_cn: 本节围绕“函数空间的性质”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“函数空间”以及分析知识体系中的位置。
summary_en: Within “Function Spaces,” this section develops the topic's definitions, questions, examples, and conceptual relationships
  for “Properties of Function Spaces.” It is indexed as part of Analysis and connected to the source hierarchy and every explicit
  cross-reference detected in the book.
intuition: ''
objects:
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
key_ideas: []
questions:
- 极限是否存在？
- 误差能否被控制？
- 函数或算子的谱揭示什么？
section: III.29 §3
book_page: 212
book_page_end: 213
pdf_page: 235
pdf_page_end: 236
author: Terence Tao
status: null
status_cn: null
status_en: null
level: 3
value: 2.45
color: '#fb7185'
keywords:
- 函数空间的性质
- Properties of Function Spaces
- III.29 §3
- 函数空间
- Function Spaces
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
source_synopsis_en: ''
outline: []
parent: concept-function-spaces
parent_article: concept-function-spaces
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: f3ca26b4e19ba21293ab0cc345add2850654e61c636eed3d336940ff50b642bf
source_character_count: 5053
content_path: cn/analysis/section-concept-function-spaces-3-properties-of-function-spaces-b75b40c.md
relations:
- target: concept-function-spaces
  type: belongs_to
  label: 归属
  note: “函数空间的性质”是“函数空间”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: concept-duality
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“函数空间的性质”显式引用“对偶性（III.19）”，聚合 1 次。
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
math_content_version: 0.5.0
source_catalog_id: section-concept-function-spaces-3-properties-of-function-spaces-b75b40c
definition_count: 0
theory_statement_count: 4
formula_count: 38
concept_marker_count: 14
expanded_reference_count: 1
formula_confidence:
  medium: 3
  high: 33
  low: 2
---

# 函数空间的性质

> English: **Properties of Function Spaces**

## 概览

本节围绕“函数空间的性质”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“函数空间”以及分析知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**分析**
- 原书位置：**III.29 §3**
- 书中页码：**212**
- PDF 页码：**235**
- 作者：**Terence Tao**
- 所属文章：**函数空间** / Function Spaces

## 核心问题

- 极限是否存在？
- 误差能否被控制？
- 函数或算子的谱揭示什么？

## 直接联系

- **归属** → **函数空间**：“函数空间的性质”是“函数空间”之下的原文章节节点。
- **书内交叉引用** → **对偶性**：原书在“函数空间的性质”中显式指向“对偶性”（聚合 1 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# Properties of Function Spaces：完整数学理论卡

> English: **Properties of Function Spaces**

## 来源与覆盖

- **原书位置:** III.29 §3
- **数学分支:** analysis
- **定义陈述:** 0
- **理论陈述:** 4
- **公式:** 38
- **概念标记:** 14
- **显式引用:** 1

## 严谨定义与定义性陈述

本条目未检测到显式定义句；请结合下方理论陈述与公式阅读。

## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. mathematical-expression · PDF p.235 · `medium`

$$
[-1, 1]
$$

- **原始转写:** `[-1, 1]`
- **英文上下文:** true if one replaces the interval [-1, 1] by a set of infi-
- **转写说明:** fragment, residual prose, or long multi-line expression

### F2. inequality · PDF p.235 · `high`

$$
∥f∥_{\infty} \le ∥f∥_{W 1, 1 [ - 1, 1 ]},
$$

- **原始转写:** `∥f∥∞⩽∥f∥W 1,1[-1,1],`
- **英文上下文:** embedded into spaces with low regularity but high integrability. A sample estimate of this type is which tells us that if the integrals of |f(x)| and |f′(x)| are both finite, then f must be bounded (which is a
- **转写说明:** clean mathematical typography

### F3. mathematical-expression · PDF p.235 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
|f^{′}(x)|
```

- **原始转写:** `|f′(x)|`
- **英文上下文:** which tells us that if the integrals of |f(x)| and |f′(x)|
- **转写说明:** clean mathematical typography

### F4. mathematical-expression · PDF p.235 · `medium`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
|f(x)|
```

- **原始转写:** `|f(x)|`
- **英文上下文:** which tells us that if the integrals of |f(x)| and |f′(x)|
- **转写说明:** fragment, residual prose, or long multi-line expression

### F5. definition · PDF p.235 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
∥f∥_{1}).
```

- **原始转写:** `∥f∥1).`
- **英文上下文:** are both finite, then f must be bounded (which is a far stronger integrability condition than the finiteness Another very useful concept is that of duality [III.19]. Given a function space X, one can define the
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F6. mathematical-expression · PDF p.235 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
\omega : X \to \mathbb{R} (or \omega : X \to \mathbb{C}
```

- **原始转写:** `ω : X →R (or ω : X →C`
- **英文上下文:** cisely all maps ω : X →R (or ω : X →C, if the function
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F7. mathematical-expression · PDF p.235 · `high`

$$
L^{p}[-1, 1]
$$

- **原始转写:** `Lp[-1, 1]`
- **英文上下文:** that every linear functional ω on the space Lp[-1, 1]
- **转写说明:** clean mathematical typography

### F8. mathematical-expression · PDF p.235 · `high`

$$
L^{2}[-1, 1]
$$

- **原始转写:** `L2[-1, 1]`
- **英文上下文:** result about L2[-1, 1] is the Plancherel theorem, which
- **转写说明:** clean mathematical typography

### F9. equation-or-identity · PDF p.235 · `high`

$$
\omega (f ) = f(x)g(x) dx
$$

- **原始转写:** `ω(f) =f(x)g(x) dx`
- **英文上下文:** that every linear functional ω on the space Lp[-1, 1] is of the form -1 for some function g in Lq[-1, 1], where q is the dual
- **转写说明:** clean mathematical typography

### F10. equation-or-identity · PDF p.235 · `high`

$$
(a_{n})\frac{\infty}{n}_{=-\infty}
$$

- **原始转写:** `(an)∞n=-∞`
- **英文上下文:** result about L2[-1, 1] is the Plancherel theorem, which asserts, among other things, that there are numbers N \sum
- **转写说明:** clean mathematical typography

### F11. mathematical-expression · PDF p.235 · `high`

$$
L^{q}[-1, 1]
$$

- **原始转写:** `Lq[-1, 1]`
- **英文上下文:** for some function g in Lq[-1, 1], where q is the dual
- **转写说明:** clean mathematical typography

### F12. mathematical-expression · PDF p.235 · `high`

$$
N \to \infty.
$$

- **原始转写:** `N →∞.`
- **英文上下文:** aneπinx →0 n=-N This shows that any function in L2[-1, 1] can be
- **转写说明:** clean mathematical typography

### F13. equation-or-identity · PDF p.235 · `high`

$$
n=-N
$$

- **原始转写:** `n=-N`
- **英文上下文:** →0 as N →∞. This shows that any function in L2[-1, 1] can be approximated to any desired accuracy in L2by a
- **转写说明:** clean mathematical typography

### F14. definition · PDF p.235 · `high`

$$
1/p + 1/q = 1.
$$

- **原始转写:** `1/p + 1/q = 1.`
- **英文上下文:** for some function g in Lq[-1, 1], where q is the dual or conjugate exponent of p, defined by the equation One can sometimes analyze functions in a function space by looking instead at how the linear function-
- **转写说明:** clean mathematical typography

### F15. transform · PDF p.235 · `high`

$$
a_{n =- N n}
$$

- **原始转写:** `n=-Nan`
- **英文上下文:** n=-Naneπinx. The number an is the nth Fourier
- **转写说明:** clean mathematical typography

### F16. mathematical-expression · PDF p.235 · `high`

$$
T : X \to Y
$$

- **原始转写:** `T : X →Y`
- **英文上下文:** T : X →Y from one function space to another by
- **转写说明:** clean mathematical typography

### F17. mathematical-expression · PDF p.235 · `high`

$$
T^{\ast} : Y^{\ast} \to X^{\ast},
$$

- **原始转写:** `T∗: Y∗→X∗,`
- **英文上下文:** first considering the adjoint operator T∗: Y∗→X∗,
- **转写说明:** clean mathematical typography

### F18. equation-or-identity · PDF p.235 · `high`

$$
f(n)^ =1 f(x)e^{- \pi i nx} dx.
$$

- **原始转写:** `f(n)^ =1f(x)e-πinxdx.`
- **英文上下文:** form coefficientf(n)^ of f. It is given by the formula -1 One can regard this result as saying that the func-
- **转写说明:** clean mathematical typography

### F19. definition · PDF p.235 · `high`

$$
\omega : Y \to \mathbb{R}
$$

- **原始转写:** `ω : Y →R`
- **英文上下文:** defined for all linear functionals ω : Y →R by letting
- **转写说明:** clean mathematical typography

### F20. definition · PDF p.235 · `high`

$$
T^{\ast} \omega (x) = \omega (Tx).
$$

- **原始转写:** `T∗ω(x) = ω(Tx).`
- **英文上下文:** defined for all linear functionals ω : Y →R by letting T∗ω be the functional on X defined by the formula We mention one more important fact about function spaces, which is that certain function spaces X
- **转写说明:** clean mathematical typography

### F21. inequality · PDF p.235 · `high`

$$
< p < \infty
$$

- **原始转写:** `< p < ∞`
- **英文上下文:** spaces Lp[-1, 1] with 1 < p < ∞“lie between” the
- **转写说明:** clean mathematical typography

### F22. definition · PDF p.235 · `high`

$$
L^{1}[-1, 1]
$$

- **原始转写:** `L1[-1, 1]`
- **英文上下文:** spaces L1[-1, 1] and L∞[-1, 1]. The precise definition
- **转写说明:** clean mathematical typography

### F23. definition · PDF p.235 · `high`

$$
L^{\infty} [-1, 1]
$$

- **原始转写:** `L∞[-1, 1]`
- **英文上下文:** spaces L1[-1, 1] and L∞[-1, 1]. The precise definition
- **转写说明:** clean mathematical typography

### F24. mathematical-expression · PDF p.235 · `high`

$$
C^{1}[-1, 1]
$$

- **原始转写:** `C1[-1, 1]`
- **英文上下文:** high-regularity space such as C1[-1, 1] automatically
- **转写说明:** clean mathematical typography

### F25. mathematical-expression · PDF p.235 · `high`

$$
C^{0}[-1, 1],
$$

- **原始转写:** `C0[-1, 1],`
- **英文上下文:** belongs to a low-regularity space such as C0[-1, 1],
- **转写说明:** clean mathematical typography

### F26. inequality · PDF p.236 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
\le p, q, r \le \infty
```

- **原始转写:** `⩽p, q, r ⩽∞`
- **英文上下文:** ing statement. Let 1 ⩽p, q, r ⩽∞satisfy the equation
- **转写说明:** clean mathematical typography

### F27. mathematical-expression · PDF p.236 · `high`

$$
L^{p}(\mathbb{R})
$$

- **原始转写:** `Lp(R)`
- **英文上下文:** a number that is not a positive integer, but, as it turns ing statement. Let 1 ⩽p, q, r ⩽∞satisfy the equation out, it is not just possible to do so, but also extremely Lq(R), respectively, and let f ∗g be the convolution of f
- **转写说明:** clean mathematical typography

### F28. equation-or-identity · PDF p.236 · `high`

$$
1/p + 1/q = 1/r + 1, let f \text{and} g
$$

- **原始转写:** `1/p + 1/q = 1/r + 1, let f and g`
- **英文上下文:** a number that is not a positive integer, but, as it turns ing statement. Let 1 ⩽p, q, r ⩽∞satisfy the equation out, it is not just possible to do so, but also extremely Lq(R), respectively, and let f ∗g be the convolution of f
- **转写说明:** clean mathematical typography

### F29. mathematical-expression · PDF p.236 · `high`

$$
L^{q}(\mathbb{R})
$$

- **原始转写:** `Lq(R)`
- **英文上下文:** Lq(R), respectively, and let f ∗g be the convolution of f
- **转写说明:** clean mathematical typography

### F30. equation-or-identity · PDF p.236 · `high`

$$
f \ast g(x)_{1} =_{/r}
$$

- **原始转写:** `f ∗g(x)1 =/r`
- **英文上下文:** The gamma function, written Γ, is a function that -∞f(y)g(x -y) dy. Then |f ∗g(x)|rdx values, but that makes sense for any real number, and
- **转写说明:** clean mathematical typography

### F31. mathematical-expression · PDF p.236 · `high`

$$
f(y)g(x_{-\infty} -y) dy
$$

- **原始转写:** `-∞f(y)g(x -y) dy`
- **英文上下文:** ∞ The gamma function, written Γ, is a function that and g: that is, f ∗g(x) = agrees with the factorial function at positive integer
- **转写说明:** clean mathematical typography

### F32. mathematical-expression · PDF p.236 · `high`

$$
|_{-\infty}f \ast g(x)|^{r} dx
$$

- **原始转写:** `-∞|f ∗g(x)|rdx`
- **英文上下文:** ∞ 1/r even for any complex number. Actually, for various rea-
- **转写说明:** clean mathematical typography

### F33. mathematical-expression · PDF p.236 · `high`

$$
1/p \infty
$$

- **原始转写:** `1/p ∞`
- **英文上下文:** even for any complex number. Actually, for various rea- ∞ 1/q |f(x)|pdx
- **转写说明:** clean mathematical typography

### F34. mathematical-expression · PDF p.236 · `medium`

$$
1/q
$$

- **原始转写:** `1/q`
- **英文上下文:** ∞ 1/p ∞ |f(x)|pdx |g(x)|qdx
- **转写说明:** fragment, residual prose, or long multi-line expression

### F35. definition · PDF p.236 · `high`

$$
Γ (n) = (n-1)
$$

- **原始转写:** `Γ (n) = (n-1)`
- **英文上下文:** sons it is natural to define Γ so that Γ (n) = (n-1)! for
- **转写说明:** clean mathematical typography

### F36. definition · PDF p.236 · `high`

$$
|f(x)|^{p} dx
$$

- **原始转写:** `|f(x)|pdx`
- **英文上下文:** 1/p ∞ 1/q |g(x)|qdx sons it is natural to define Γ so that Γ (n) = (n-1)! for
- **转写说明:** clean mathematical typography

### F37. definition · PDF p.236 · `high`

$$
|g(x)|^{q} dx
$$

- **原始转写:** `|g(x)|qdx`
- **英文上下文:** 1/q |f(x)|pdx sons it is natural to define Γ so that Γ (n) = (n-1)! for.
- **转写说明:** clean mathematical typography

### F38. equation-or-identity · PDF p.236 · `high`

$$
n = 2, 3,...
$$

- **原始转写:** `n = 2, 3,...`
- **英文上下文:** n = 2, 3,.... Let us start by writing
- **转写说明:** clean mathematical typography


## 定理、命题与理论陈述

### T1. 定理 · PDF p.235-236 · `high`

**中文导读：** 这是“Properties of Function Spaces”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> For instance, one basic result about L 2 [- 1, 1] is the Plancherel theorem, which asserts, among other things, that there are numbers (a n) ∞ n =-∞ such that f - N ∑ a n e π i nx → 0 as N →∞. n =- N This shows that any function in L 2 [- 1, 1] can be approximated to any desired accuracy in L 2 by a trigonometric polynomial : that is, an expression of the N n =- N a n e π i nx.

### T2. 公式性陈述 · PDF p.235-236 · `medium`

**中文导读：** 这是“Properties of Function Spaces”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> It is given by the formula f(n) ˆ = 1 f(x) e - π i nx d x. - 1 One can regard this result as saying that the functions e π i nx form a very good basis for L 2 [- 1, 1].

### T3. 定理 · PDF p.235-236 · `high`

**中文导读：** 这是“Properties of Function Spaces”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Mathematical Concepts true if one replaces the interval [- 1, 1] by a set of infinite measure, such as the real line R.) These inclusions cannot be reversed; however, one does have the Sobolev embedding theorem, which allows one to “trade” regularity for integrability.

### T4. 公式性陈述 · PDF p.235-236 · `medium`

**中文导读：** 这是“Properties of Function Spaces”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Similarly, one can often analyze a continuous linear operator T : X → Y from one function space to another by first considering the adjoint operator T ∗ : Y ∗ → X ∗, defined for all linear functionals ω : Y → R by letting T ∗ ω be the functional on X defined by the formula T ∗ ω(x) = ω(Tx).


## 数学概念清单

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

### R1. 对偶性 (III.19)

- **对应英文:** Duality
- **图谱节点:** `concept-duality`
- **出现次数:** 1
- **证据 PDF 页:** 235
> 原文在 PDF 第 235 页显式引用“对偶性（III.19）”。


## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
