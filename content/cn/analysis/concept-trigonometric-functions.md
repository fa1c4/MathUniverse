---
id: concept-trigonometric-functions
lang: cn
name: 三角函数
name_other: Trigonometric Functions
name_cn: 三角函数
name_en: Trigonometric Functions
kind: concept
kind_label: 数学概念
branch: analysis
branch_name: 分析
summary: 描述圆周、角度和周期振荡的函数。
summary_cn: 描述圆周、角度和周期振荡的函数。
summary_en: Trigonometric Functions is presented as a central concept associated with Analysis. The knowledge card records
  its mathematical role, motivating questions, representative structure, and links to neighboring topics.
intuition: ''
objects:
- Ben Green
- 复
- characters
- orthogonality 关系
- See
key_ideas: []
questions:
- 极限是否存在？
- 误差能否被控制？
section: III.92
book_page: 307
book_page_end: 309
pdf_page: 330
pdf_page_end: 332
author: Ben Green
status: null
status_cn: null
status_en: null
level: 2
value: 3.2
color: '#fb7185'
keywords:
- 三角函数
- Trigonometric Functions
- III.92
- 分析
- Analysis
- Ben Green
- 复
- characters
- orthogonality 关系
- See
source_synopsis_en: Trigonometric Functions is presented as a central concept associated with Analysis. The knowledge card
  records its mathematical role, motivating questions, representative structure, and links to neighboring topics.
outline: []
parent: null
parent_article: null
content_status: deep-source-theory-card
translation_quality: curated
source_kind: null
source_sha256: 12b1cd1eb34627050b8255db1df3c33119cec2cfc86fdc9282ded316aad82f23
source_character_count: null
content_path: cn/analysis/concept-trigonometric-functions.md
relations:
- target: branch-analysis
  type: belongs_to
  label: 归属
  note: 三角函数在本图中主要归入分析。
  directed: true
  weight: 0.55
  hidden: true
  layer: curated
- target: concept-countability
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“三角函数”显式引用“可数集与不可数集（III.11）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 332
  count: 1
  evidence_en:
  - See countable and uncountable sets [III.11] III.93
- target: concept-exp-log
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“三角函数”显式引用“指数函数与对数函数（III.25）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 331
  count: 1
  evidence_en:
  - 'x their relation with the exponential function [III.25]: e z = 1 + z + z 2'
- target: concept-fourier-transform
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“三角函数”显式引用“傅里叶变换（III.27）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 331
  count: 1
  evidence_en:
  - natural objects with which to do a fourier analysis [III.27] of 2 π -periodic functions on R . Because sin and (1)
- target: section-article-i-3-some-fundamental-mathematical-definitions-5-6-holomorphic-functions-bc85223
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“三角函数”显式引用“Holomorphic Functions（I.3 §5.6）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 331
  count: 1
  evidence_en:
  - therefore allows us to extend sin to a holomorphic function [I.3 §5.6] on C . If the sine function is analytic, then what
    is its deriva-
- target: section-article-i-3-some-fundamental-mathematical-definitions-4-1-homomorphisms-isomorphisms-and-automorphisms-6e68d91
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“三角函数”显式引用“Homomorphisms, Isomorphisms, and Automorphisms（I.3 §4.1）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 331
  count: 1
  evidence_en:
  - The exponential functions θ ↦ e i nθ are characters , that is, homomorphisms [I.3 §4.1] from R / 2 π Z to the unit circle
    S 1 (which form groups under addition mod 2 π
math_content_version: 0.5.0
source_catalog_id: concept-trigonometric-functions
definition_count: 1
theory_statement_count: 4
formula_count: 32
concept_marker_count: 5
expanded_reference_count: 5
formula_confidence:
  high: 27
  medium: 4
  low: 1
---

# 三角函数

> English: **Trigonometric Functions**

## 概览

描述圆周、角度和周期振荡的函数。

## 知识地图坐标

- 类型：**数学概念**
- 分支：**分析**
- 原书位置：**III.92**
- 书中页码：**307**
- PDF 页码：**330**
- 作者：**Ben Green**

## 核心问题

- 极限是否存在？
- 误差能否被控制？

## 直接联系

- **归属** → **分析**：三角函数在本图中主要归入分析。
- **书内交叉引用** → **可数集与不可数集**：原书在“三角函数”中显式指向“可数集与不可数集”（聚合 1 次）。
- **书内交叉引用** → **指数函数与对数函数**：原书在“三角函数”中显式指向“指数函数与对数函数”（聚合 1 次）。
- **书内交叉引用** → **傅里叶变换**：原书在“三角函数”中显式指向“傅里叶变换”（聚合 1 次）。
- **书内交叉引用** → **全纯函数**：原书在“三角函数”中显式指向“全纯函数”（聚合 1 次）。
- **书内交叉引用** → **同态、同构与自同构**：原书在“三角函数”中显式指向“同态、同构与自同构”（聚合 1 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# 三角函数：完整数学理论卡

> English: **Trigonometric Functions**

## 来源与覆盖

- **原书位置:** III.92
- **数学分支:** analysis
- **定义陈述:** 1
- **理论陈述:** 4
- **公式:** 32
- **概念标记:** 5
- **显式引用:** 5

## 严谨定义与定义性陈述

### D1. Definition 1

- **英文术语:** Definition 1
- **证据位置:** PDF p.330-332; confidence `medium`

**中文结构化表述：** “”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> What do we mean by the length of the arc AB?


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. mathematical-expression · PDF p.330 · `high`

$$
1 -x^{2}
$$

- **原始转写:** `1 -x2`
- **英文上下文:** 1 -x2, at least if (x, y) lies in the upper-right
- **转写说明:** clean mathematical typography

### F2. equation-or-identity · PDF p.330 · `high`

$$
S = 1 + (dx/dy)^{2}dy.
$$

- **原始转写:** `S =1 + (dx/dy)2dy.`
- **英文上下文:** b a
- **转写说明:** clean mathematical typography

### F3. equation-or-identity · PDF p.330 · `high`

$$
1 + (dx/dy)^{2} = 1
$$

- **原始转写:** `1 + (dx/dy)2= 1`
- **英文上下文:** # 1 -y2. Since the arc-
- **转写说明:** clean mathematical typography

### F4. mathematical-expression · PDF p.330 · `high`

$$
1 -y^{2}
$$

- **原始转写:** `1 -y2`
- **英文上下文:** # 1 + (dx/dy)2= 1
- **转写说明:** clean mathematical typography

### F5. mathematical-expression · PDF p.331 · `high`

$$
\mathbb{R} \to [-1, 1]
$$

- **原始转写:** `R →[-1, 1]`
- **英文上下文:** sin : R →[-1, 1] as the unique solution y to the differ-
- **转写说明:** clean mathematical typography

### F6. equation-or-identity · PDF p.331 · `high`

$$
y^{\\text{prime} \\text{prime} } = -y
$$

- **原始转写:** `y′′= -y`
- **英文上下文:** ential equation y′′= -y that also satisfies the initial
- **转写说明:** clean mathematical typography

### F7. mathematical-expression · PDF p.331 · `medium`

$$
(0,1)
$$

- **原始转写:** `(0,1)`
- **英文上下文:** y B θ
- **转写说明:** fragment, residual prose, or long multi-line expression

### F8. equation-or-identity · PDF p.331 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
y(0) = 0, y^{′}(0) =
```

- **原始转写:** `y(0) = 0, y′(0) =`
- **英文上下文:** value conditions y(0) = 0, y′(0) = 1. This is a very
- **转写说明:** expression appears truncated

### F9. equation-or-identity · PDF p.331 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
= -^{′′}
```

- **原始转写:** `′′= -`
- **英文上下文:** that sin′′= -sin using (1)).
- **转写说明:** clean mathematical typography

### F10. mathematical-expression · PDF p.331 · `medium`

$$
(-1,0)
$$

- **原始转写:** `(-1,0)`
- **英文上下文:** O P (0,-1) Figure 1 Interpreting trigonometric
- **转写说明:** fragment, residual prose, or long multi-line expression

### F11. equation-or-identity · PDF p.331 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
=^{z} 1 + z +z^{2}
```

- **原始转写:** `z= 1 + z +z2`
- **英文上下文:** display the most important side of sin and cos, which is their relation with the exponential function [III.25]: 2!+ z3 3!+ · · ·.
- **转写说明:** clean mathematical typography

### F12. mathematical-expression · PDF p.331 · `high`

$$
+ z^{3}
$$

- **原始转写:** `+ z3`
- **英文上下文:** their relation with the exponential function [III.25]: ez= 1 + z +z2 3!+ · · ·. Comparing this with (2) and (3), one gets the famous
- **转写说明:** clean mathematical typography

### F13. mathematical-expression · PDF p.331 · `high`

$$
+ \cdot \cdot \cdot.
$$

- **原始转写:** `+ · · ·.`
- **英文上下文:** ez= 1 + z +z2 2!+ z3 Comparing this with (2) and (3), one gets the famous formula
- **转写说明:** clean mathematical typography

### F14. equation-or-identity · PDF p.331 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
=^{i \theta} \cos \theta + i \sin \theta .
```

- **原始转写:** `iθ= cos θ + i sin θ.`
- **英文上下文:** Comparing this with (2) and (3), one gets the famous formula The exponential functions θ ↦einθare characters, that is, homomorphisms [I.3 §4.1] from R/2πZ to the unit
- **转写说明:** clean mathematical typography

### F15. mathematical-expression · PDF p.331 · `medium`

$$
(0,-1)
$$

- **原始转写:** `(0,-1)`
- **英文上下文:** P (-1,0) Figure 1 Interpreting trigonometric functions geometrically.
- **转写说明:** fragment, residual prose, or long multi-line expression

### F16. mathematical-expression · PDF p.331 · `medium`

$$
\mathbb{R}/2\pi \mathbb{Z}
$$

- **原始转写:** `R/2πZ`
- **英文上下文:** is, homomorphisms [I.3 §4.1] from R/2πZ to the unit
- **转写说明:** fragment, residual prose, or long multi-line expression

### F17. equation-or-identity · PDF p.331 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
= (1, 0)
```

- **原始转写:** `= (1, 0)`
- **英文上下文:** and A = (1, 0) is θ, this gives the formula
- **转写说明:** clean mathematical typography

### F18. equation-or-identity · PDF p.331 · `high`

$$
1 -y^{2} = \theta
$$

- **原始转写:** `1 -y2 = θ`
- **英文上下文:** dy for 0 ⩽θ ⩽π/2 (we do not care about what x is). This can be regarded as giving a precise, even if implicit,
- **转写说明:** clean mathematical typography

### F19. inequality · PDF p.331 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
\le \theta \le \pi /
```

- **原始转写:** `⩽θ ⩽π/`
- **英文上下文:** for 0 ⩽θ ⩽π/2 (we do not care about what x is). This
- **转写说明:** clean mathematical typography

### F20. mathematical-expression · PDF p.331 · `high`

$$
a_{0} + a_{1} \cos x + b_{1} \sin x + a_{2} \cos 2x + b_{2} \sin 2x + \cdot \cdot \cdot.
$$

- **原始转写:** `a0 + a1 cos x + b1 sin x + a2 cos 2x + b2 sin 2x + · · ·.`
- **英文上下文:** such a function f(x) not into exponentials, but as a series Under favorable circumstances (if the function f is sufficiently smooth, say) one can recover the coefficients
- **转写说明:** clean mathematical typography

### F21. definition · PDF p.331 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
\le \theta \le \pi /2.
```

- **原始转写:** `⩽θ ⩽π/2.`
- **英文上下文:** definition of sin θ for 0 ⩽θ ⩽π/2.
- **转写说明:** clean mathematical typography

### F22. mathematical-expression · PDF p.331 · `high`

$$
-z^{7}
$$

- **原始转写:** `-z7`
- **英文上下文:** sin z = z -z3 3!+ z5 7!+ · · ·. This infinite series converges for all real z. The result-
- **转写说明:** clean mathematical typography

### F23. definition · PDF p.331 · `high`

$$
z = z -z^{3}
$$

- **原始转写:** `z = z -z3`
- **英文上下文:** ways. Another definition (whose equivalence to the first one is not obvious) is 3!+ z5 5!-z7
- **转写说明:** clean mathematical typography

### F24. mathematical-expression · PDF p.331 · `high`

$$
+ z^{5}
$$

- **原始转写:** `+ z5`
- **英文上下文:** one is not obvious) is sin z = z -z3 5!-z7 7!+ · · ·.
- **转写说明:** clean mathematical typography

### F25. inequality · PDF p.331 · `high`

$$
n = m, n, m \ge 0, n \ne m,
$$

- **原始转写:** `n = m, n, m ⩾0, n ≠m,`
- **英文上下文:** (2) ⎨ and 2π
- **转写说明:** clean mathematical typography

### F26. equation-or-identity · PDF p.331 · `high`

$$
nx \sin mx dx = 0
$$

- **原始转写:** `nx sin mx dx = 0`
- **英文上下文:** and 2π for all n, m ⩾0. π
- **转写说明:** clean mathematical typography

### F27. inequality · PDF p.331 · `high`

$$
n, m \ge 0.
$$

- **原始转写:** `n, m ⩾0.`
- **英文上下文:** 2π cos nx sin mx dx = 0 π Thus, for example, we have
- **转写说明:** clean mathematical typography

### F28. equation-or-identity · PDF p.331 · `high`

$$
a_{n} =1 f(x) \cos nx dx.
$$

- **原始转写:** `an =1f(x) cos nx dx.`
- **英文上下文:** Thus, for example, we have 2π π Such decompositions into trigonometric functions ulti-
- **转写说明:** clean mathematical typography

### F29. mathematical-expression · PDF p.331 · `high`

$$
-z^{6}
$$

- **原始转写:** `-z6`
- **英文上下文:** cos(z) = 1 -z2 2!+ z4 6!+ · · ·, which may be obtained by differentiating the series for
- **转写说明:** clean mathematical typography

### F30. equation-or-identity · PDF p.331 · `high`

$$
(z) = 1 -z^{2}
$$

- **原始转写:** `(z) = 1 -z2`
- **英文上下文:** metrically or using a power series. The power series is 2!+ z4 4!-z6
- **转写说明:** clean mathematical typography

### F31. mathematical-expression · PDF p.331 · `high`

$$
+ z^{4}
$$

- **原始转写:** `+ z4`
- **英文上下文:** is cos(z) = 1 -z2 4!-z6 6!+ · · ·,
- **转写说明:** clean mathematical typography

### F32. mathematical-expression · PDF p.331 · `high`

$$
+ \cdot \cdot \cdot,
$$

- **原始转写:** `+ · · ·,`
- **英文上下文:** 2!+ z4 4!-z6 which may be obtained by differentiating the series for sin term by term (naturally, this is an operation that
- **转写说明:** clean mathematical typography


## 定理、命题与理论陈述

### T1. 公式性陈述 · PDF p.330-332 · `medium`

**中文导读：** 这是“三角函数”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> (Otherwise one must be careful about sign.) The formula for the arc-length of a curve y = f(x) between y = a and y = b is b 1 + (d x/ d y) 2 d y.

### T2. 公式性陈述 · PDF p.330-332 · `medium`

**中文导读：** 这是“三角函数”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Since the arcthe circle, length of the circle between the points P = (x, sin θ) y (0,1) B θ A O P (-1,0) (0,-1) Figure 1 Interpreting trigonometric functions geometrically. and A = (1, 0) is θ, this gives the formula sin θ d y 1 - y 2 = θ for 0 ⩽ θ ⩽ π/ 2 (we do not care about what x is).

### T3. 公式性陈述 · PDF p.330-332 · `medium`

**中文导读：** 这是“三角函数”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> If one differentiates again, one gets the formula (d 2 / d z 2) sin z = - sin z.

### T4. 公式性陈述 · PDF p.330-332 · `medium`

**中文导读：** 这是“三角函数”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Comparing this with (2) and (3), one gets the famous formula e i θ = cos θ + i sin θ.


## 数学概念清单

- **Ben Green — Ben Green** · PDF p.330
- **复 — complex** · PDF p.331
- **characters — characters** · PDF p.331
- **orthogonality 关系 — orthogonality relations** · PDF p.331
- **See — See** · PDF p.332

## 展开的原书交叉引用

### R1. Homomorphisms, Isomorphisms, and Automorphisms (I.3 §4.1)

- **对应英文:** Homomorphisms, Isomorphisms, and Automorphisms
- **图谱节点:** `section-article-i-3-some-fundamental-mathematical-definitions-4-1-homomorphisms-isomorphisms-and-automorphisms-6e68d91`
- **出现次数:** 1
- **证据 PDF 页:** 331
> 原文在 PDF 第 331 页显式引用“Homomorphisms, Isomorphisms, and Automorphisms（I.3 §4.1）”。

### R2. Holomorphic Functions (I.3 §5.6)

- **对应英文:** Holomorphic Functions
- **图谱节点:** `section-article-i-3-some-fundamental-mathematical-definitions-5-6-holomorphic-functions-bc85223`
- **出现次数:** 1
- **证据 PDF 页:** 331
> 原文在 PDF 第 331 页显式引用“Holomorphic Functions（I.3 §5.6）”。

### R3. 可数集与不可数集 (III.11)

- **对应英文:** Countable and Uncountable Sets
- **图谱节点:** `concept-countability`
- **出现次数:** 1
- **证据 PDF 页:** 332
> 原文在 PDF 第 332 页显式引用“可数集与不可数集（III.11）”。

### R4. 指数函数与对数函数 (III.25)

- **对应英文:** The Exponential and Logarithmic Functions
- **图谱节点:** `concept-exp-log`
- **出现次数:** 1
- **证据 PDF 页:** 331
> 原文在 PDF 第 331 页显式引用“指数函数与对数函数（III.25）”。

### R5. 傅里叶变换 (III.27)

- **对应英文:** The Fourier Transform
- **图谱节点:** `concept-fourier-transform`
- **出现次数:** 1
- **证据 PDF 页:** 331
> 原文在 PDF 第 331 页显式引用“傅里叶变换（III.27）”。


## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
