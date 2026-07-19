---
id: concept-transforms
lang: cn
name: 变换
name_other: Transforms
name_cn: 变换
name_en: Transforms
kind: concept
kind_label: 数学概念
branch: analysis
branch_name: 分析
summary: 把函数或数据换到另一种表示域，以简化运算、揭示结构或实现反演。
summary_cn: 把函数或数据换到另一种表示域，以简化运算、揭示结构或实现反演。
summary_en: Transforms is presented as a central concept associated with Analysis. The knowledge card records its mathematical
  role, motivating questions, representative structure, and links to neighboring topics.
intuition: ''
objects:
- T. W. Körner
- 傅里叶变换
- Fourier inversion
- 公式
- Fourier trans的唯一性
- form
- Heisenberg uncertainty principles
- Laplace transform
- Gelfand transform
- radians
- commutative Banach algebras
- integral transforms
- sign
- Radon
- x
- ray transform
- length
- tomography 问题
- 与B的this convolution
- F与G ∞ F(t - S)G(S) D S的convolution
key_ideas: []
questions:
- 极限是否存在？
- 误差能否被控制？
section: III.91
book_page: 303
book_page_end: 307
pdf_page: 326
pdf_page_end: 330
author: T. W. Körner
status: null
status_cn: null
status_en: null
level: 2
value: 3.2
color: '#fb7185'
keywords:
- 变换
- Transforms
- III.91
- 分析
- Analysis
- T. W. Körner
- 傅里叶变换
- Fourier inversion
- 公式
- Fourier trans的唯一性
- form
- Heisenberg uncertainty principles
- Laplace transform
- Gelfand transform
- radians
- commutative Banach algebras
- integral transforms
- sign
- Radon
- x
- ray transform
- length
- tomography 问题
- 与B的this convolution
- F与G ∞ F(t - S)G(S) D S的convolution
source_synopsis_en: Transforms is presented as a central concept associated with Analysis. The knowledge card records its
  mathematical role, motivating questions, representative structure, and links to neighboring topics.
outline: []
parent: null
parent_article: null
content_status: deep-source-theory-card
translation_quality: curated
source_kind: null
source_sha256: 4b5a8642331ee5d75698f5b5fb48628df18c10cabf18736f9835124b4faa8c35
source_character_count: null
content_path: cn/analysis/concept-transforms.md
relations:
- target: branch-analysis
  type: belongs_to
  label: 归属
  note: 变换在本图中主要归入分析。
  directed: true
  weight: 0.55
  hidden: true
  layer: curated
- target: concept-fourier-transform
  type: includes
  label: 包含实例
  note: 傅里叶变换是众多积分变换中的核心实例。
  directed: true
  weight: 1.0
  hidden: false
  layer: curated
- target: result-carleson
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“变换”显式引用“卡尔松定理（V.5）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 328
  count: 1
  evidence_en:
  - pretation and proof for wider classes of functions took much longer to settle (see carleson’s theorem [V.5]). Aspects
    of the question are still open today.
- target: section-article-i-3-some-fundamental-mathematical-definitions-4-3-eigenvalues-and-eigenvectors-49008f3
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“变换”显式引用“Eigenvalues and Eigenvectors（I.3 §4.3）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 329
  count: 1
  evidence_en:
  - the quantity e - i kθ . In other words, the functions e k are eigenfunctions [I.3 §4.3] for T . We can use the Fourier
    sum formula to obtain the formula
- target: section-field-representation-theory-3-fourier-analysis-9c39c87
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“变换”显式引用“Fourier Analysis（IV.9 §3）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 330
  count: 1
  evidence_en:
  - transform [III.27], spherical harmonics [III.87], representation theory [IV.9 §3], and wavelets and applications [VII.3].)
- target: concept-fourier-transform
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“变换”显式引用“傅里叶变换（III.27）”，聚合 2 次。
  directed: true
  weight: 0.48
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 329
  - 330
  count: 2
  evidence_en:
  - that occur in physics and some parts of probability theory. For more on the Fourier transform, see [III.27]. III. Mathematical
    Concepts
  - by those who developed them. (See also the fourier transform [III.27], spherical harmonics [III.87], representation theory
    [IV.9 §3], and wavelets and
- target: section-field-enumerative-combinatorics-2-4-generatingfunctionology-7d754d8
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“变换”显式引用“Generatingfunctionology（IV.18 §2.4）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 327
  count: 1
  evidence_en:
  - 'not standard: most mathematicians would simply talk about generating functions [IV.18 §§2.4, 3].) The next two examples
    show how we can use G -transforms'
- target: section-article-i-3-some-fundamental-mathematical-definitions-5-6-holomorphic-functions-bc85223
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“变换”显式引用“Holomorphic Functions（I.3 §5.6）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 330
  count: 1
  evidence_en:
  - we see that L F can be considered as a weighted average of holomorphic [I.3 §5.6] (that is, complex differentiable) functions
    and this can be used to show
- target: field-operator-algebras
  type: cross_reference
  label: 书内交叉引用
  note: 原书在“变换”中显式指向“算子代数”（聚合 1 次）。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 330
  count: 1
- target: section-article-i-3-some-fundamental-mathematical-definitions-5-4-partial-differential-equations-ae45c9a
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“变换”显式引用“偏微分方程（I.3 §5.4）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 329
  count: 1
  evidence_en:
  - tions, we can use the F -transform to solve important classes of partial differential equations [I.3 §5.4] that occur
    in physics and some parts of probability
- target: result-pnt-rh
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“变换”显式引用“素数定理与黎曼猜想（V.26）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 330
  count: 1
  evidence_en:
  - in number theory, such as the prime number theorem [V.26], are most easily obtained by clever uses of the Laplace transform.
- target: concept-spherical-harmonics
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“变换”显式引用“球谐函数（III.87）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 330
  count: 1
  evidence_en:
  - by those who developed them. (See also the fourier transform [III.27], spherical harmonics [III.87], representation theory
    [IV.9 §3], and wavelets and
- target: application-wavelet-applications
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“变换”显式引用“小波及其应用（VII.3）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 330
  count: 1
  evidence_en:
  - resentation theory [IV.9 §3], and wavelets and applications [VII.3].)
math_content_version: 0.5.0
source_catalog_id: concept-transforms
definition_count: 4
theory_statement_count: 11
formula_count: 111
concept_marker_count: 20
expanded_reference_count: 10
formula_confidence:
  high: 90
  low: 15
  medium: 6
---

# 变换

> English: **Transforms**

## 概览

把函数或数据换到另一种表示域，以简化运算、揭示结构或实现反演。

## 知识地图坐标

- 类型：**数学概念**
- 分支：**分析**
- 原书位置：**III.91**
- 书中页码：**303**
- PDF 页码：**326**
- 作者：**T. W. Körner**

## 核心问题

- 极限是否存在？
- 误差能否被控制？

## 直接联系

- **归属** → **分析**：变换在本图中主要归入分析。
- **包含实例** → **傅里叶变换**：傅里叶变换是众多积分变换中的核心实例。
- **书内交叉引用** → **卡尔松定理**：原书在“变换”中显式指向“卡尔松定理”（聚合 1 次）。
- **书内交叉引用** → **特征值与特征向量**：原书在“变换”中显式指向“特征值与特征向量”（聚合 1 次）。
- **书内交叉引用** → **傅里叶分析**：原书在“变换”中显式指向“傅里叶分析”（聚合 1 次）。
- **书内交叉引用** → **傅里叶变换**：原书在“变换”中显式指向“傅里叶变换”（聚合 2 次）。
- **书内交叉引用** → **生成函数学**：原书在“变换”中显式指向“生成函数学”（聚合 1 次）。
- **书内交叉引用** → **全纯函数**：原书在“变换”中显式指向“全纯函数”（聚合 1 次）。
- **书内交叉引用** → **算子代数**：原书在“变换”中显式指向“算子代数”（聚合 1 次）。
- **书内交叉引用** → **偏微分方程**：原书在“变换”中显式指向“偏微分方程”（聚合 1 次）。
- **书内交叉引用** → **素数定理与黎曼猜想**：原书在“变换”中显式指向“素数定理与黎曼猜想”（聚合 1 次）。
- **书内交叉引用** → **球谐函数**：原书在“变换”中显式指向“球谐函数”（聚合 1 次）。
- **书内交叉引用** → **小波及其应用**：原书在“变换”中显式指向“小波及其应用”（聚合 1 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# 变换：完整数学理论卡

> English: **Transforms**

## 来源与覆盖

- **原书位置:** III.91
- **数学分支:** analysis
- **定义陈述:** 4
- **理论陈述:** 11
- **公式:** 111
- **概念标记:** 20
- **显式引用:** 10

## 严谨定义与定义性陈述

### D1. Definition 1

- **英文术语:** Definition 1
- **证据位置:** PDF p.326-330; confidence `high`

**中文结构化表述：** 原文将该对象命名为“”；严格条件见英文陈述。

**原文严谨表述：**

> This sequence is called the convolution of the sequences a and b.

### D2. 与B的this convolution

- **英文术语:** this the convolution of a and b
- **证据位置:** PDF p.326-330; confidence `medium`

**中文结构化表述：** “与B的this convolution”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> (Again, we call this the convolution of a and b.) There is a well-known problem in which we are asked how many ways there are of making change for r units of currency using notes of given denominations.

### D3. 傅里叶变换

- **英文术语:** Fourier transform
- **证据位置:** PDF p.326-330; confidence `medium`

**中文结构化表述：** “傅里叶变换”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> If F is a reasonably well-behaved function F : R → C, then we define its Fourier transform F F by the formula ∞ F(t) e - i λs d s.

### D4. F与G ∞ F(t - S)G(S) D S的convolution

- **英文术语:** the convolution of F and G by ∞ F(t - s)G(s) d s
- **证据位置:** PDF p.326-330; confidence `medium`

**中文结构化表述：** “F与G ∞ F(t - S)G(S) D S的convolution”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> In this context we define the convolution of F and G by ∞ F(t - s)G(s) d s.


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. transform · PDF p.326 · `high`

$$
P_{a}(t) = a_{0} + a_{1}t + \cdot \cdot \cdot + a_{n}t^{n}.
$$

- **原始转写:** `Pa(t) = a0 + a1t + · · · + antn.`
- **英文上下文:** Transforms T. W. Körner Q(t) = b0 + b1t + · · · + bntn Pa(t)Pb(t) = Pa∗b(t),
- **转写说明:** clean mathematical typography

### F2. equation-or-identity · PDF p.326 · `high`

$$
Q(t) = b_{0} + b_{1}t + \cdot \cdot \cdot + b_{n}t^{n}
$$

- **原始转写:** `Q(t) = b0 + b1t + · · · + bntn`
- **英文上下文:** T. W. Körner Pa(t) = a0 + a1t + · · · + antn. Pa(t)Pb(t) = Pa∗b(t), ck = a0bk + a1bk-1 + · · · + akb0,
- **转写说明:** clean mathematical typography

### F3. equation-or-identity · PDF p.326 · `high`

$$
P_{a}(t)P_{b}(t) = P_{a \ast b} (t),
$$

- **原始转写:** `Pa(t)Pb(t) = Pa∗b(t),`
- **英文上下文:** Pa(t) = a0 + a1t + · · · + antn. Q(t) = b0 + b1t + · · · + bntn ck = a0bk + a1bk-1 + · · · + akb0, 6if 1 ⩽u ⩽6, and 0
- **转写说明:** clean mathematical typography

### F4. equation-or-identity · PDF p.326 · `high`

$$
c_{k} = a_{0}b_{k} + a_{1}b_{k - 1} + \cdot \cdot \cdot + a_{k}b_{0},
$$

- **原始转写:** `ck = a0bk + a1bk-1 + · · · + akb0,`
- **英文上下文:** Q(t) = b0 + b1t + · · · + bntn Pa(t)Pb(t) = Pa∗b(t), 6if 1 ⩽u ⩽6, and 0 Pc(t) = Pa(t)Pb(t)
- **转写说明:** clean mathematical typography

### F5. inequality · PDF p.326 · `high`

$$
\text{if} 1_{6} \le u \le
$$

- **原始转写:** `6if 1 ⩽u ⩽`
- **英文上下文:** Pa(t)Pb(t) = Pa∗b(t), ck = a0bk + a1bk-1 + · · · + akb0, Pc(t) = Pa(t)Pb(t) 6(t + t2 + · · · + t6))2.
- **转写说明:** clean mathematical typography

### F6. equation-or-identity · PDF p.326 · `high`

$$
P^{c}(t) == ( P\frac{a}{1}_{6}(t)P(t + t^{b}(t)^{2} + \cdot \cdot \cdot + t^{6}))^{2}.
$$

- **原始转写:** `Pc(t) == (Pa16(t)P(t + tb(t)2 + · · · + t6))2.`
- **英文上下文:** ck = a0bk + a1bk-1 + · · · + akb0, 6if 1 ⩽u ⩽6, and 0 36(t(t + 1)(t2 + t + 1))(t(t4 + t2 + 1)(t3 + 1)) =
- **转写说明:** clean mathematical typography

### F7. equation-or-identity · PDF p.326 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
= P\frac{36}{A}(t(t(t)P +_{B}(t), 1)(t^{2} + t + 1))(t(t^{4} + t^{2} + 1)(t^{3} + 1))
```

- **原始转写:** `= P36A(t(t(t)P +B(t), 1)(t2 + t + 1))(t(t4 + t2 + 1)(t3 + 1))`
- **英文上下文:** 6(t + t2 + · · · + t6))2. = (1 6, A2 = A3 = 6, and Au = 0 otherwise,
- **转写说明:** clean mathematical typography

### F8. equation-or-identity · PDF p.326 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
, and^{6} A^{u} =_{6} 0 otherwise,, and B_{v} = 0
```

- **原始转写:** `6, and Au =6 0 otherwise,, and Bv = 0`
- **英文上下文:** = PA(t)PB(t), 6, A2 = A3 =
- **转写说明:** clean mathematical typography

### F9. equation-or-identity · PDF p.326 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
,_{6} A_{2} = A_{3} =
```

- **原始转写:** `6, A2 = A3 =`
- **英文上下文:** = = PA(t)PB(t), 6, and Au = 0 otherwise, 6, and Bv = 0
- **转写说明:** expression appears truncated

### F10. mathematical-expression · PDF p.327 · `high`

$$
(r_{2} +1)
$$

- **原始转写:** `2(r +1)`
- **英文上下文:** III. Mathematical Concepts Thus we can make change for r dollars in1 when r is odd and1 2(r +2) ways when r is even. In this
- **转写说明:** clean mathematical typography

### F11. mathematical-expression · PDF p.327 · `high`

$$
(r_{2} +2)
$$

- **原始转写:** `2(r +2)`
- **英文上下文:** 2(r +2) ways when r is even. In this
- **转写说明:** clean mathematical typography

### F12. mathematical-expression · PDF p.327 · `high`

$$
t+t^{2}+\cdot \cdot \cdot +t^{6},
$$

- **原始转写:** `t+t2+· · ·+t6,`
- **英文上下文:** considering the roots of the polynomial t+t2+· · ·+t6,
- **转写说明:** clean mathematical typography

### F13. equation-or-identity · PDF p.327 · `high`

$$
a_{r = 0 r}x^{r}
$$

- **原始转写:** `r=0arxr`
- **英文上下文:** r=0arxr. (These names are
- **转写说明:** clean mathematical typography

### F14. definition · PDF p.327 · `high`

$$
\frac{\infty}{r}_{= 0} a_{r}t^{r}
$$

- **原始转写:** `∞r=0artr`
- **英文上下文:** These general ideas are easily extended to infinite sequences. If a is the sequence a0, a1,..., we can define an “infinite polynomial” (Ga)(t) to be the moment, we shall proceed formally, without worry-
- **转写说明:** clean mathematical typography

### F15. mathematical-expression · PDF p.327 · `medium`

$$
(Ga)(t)
$$

- **原始转写:** `(Ga)(t)`
- **英文上下文:** an “infinite polynomial” (Ga)(t) to be
- **转写说明:** fragment, residual prose, or long multi-line expression

### F16. equation-or-identity · PDF p.327 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
u_{0} = 0, u_{1} =
```

- **原始转写:** `u0 = 0, u1 =`
- **英文上下文:** sequence un such that u0 = 0, u1 = 1, and
- **转写说明:** expression appears truncated

### F17. equation-or-identity · PDF p.327 · `high`

$$
(Ga)(t)(Gb)(t) = (G(a \ast b))(t),
$$

- **原始转写:** `(Ga)(t)(Gb)(t) = (G(a ∗b))(t),`
- **英文上下文:** ing in what sense the sum exists. Observe that, much as before, where the infinite sequence c = a ∗b is given by ck = a0bk + a1bk-1 + · · · + akb0.
- **转写说明:** clean mathematical typography

### F18. equation-or-identity · PDF p.327 · `high`

$$
u_{n + 2} -5u_{n + 1} + 6u_{n} = 0
$$

- **原始转写:** `un+2 -5un+1 + 6un = 0`
- **英文上下文:** Taylor series. Consider first the problem of finding a sequence un such that u0 = 0, u1 = 1, and for all n ⩾0. Observe that we must have un+2tn+2-5un+1tn+2+ 6untn+2= 0
- **转写说明:** clean mathematical typography

### F19. equation-or-identity · PDF p.327 · `high`

$$
c = a \ast b
$$

- **原始转写:** `c = a ∗b`
- **英文上下文:** where the infinite sequence c = a ∗b is given by
- **转写说明:** clean mathematical typography

### F20. equation-or-identity · PDF p.327 · `high`

$$
c_{k} = a_{0}b_{k} + a_{1}b_{k - 1} + \cdot \cdot \cdot + a_{k}b_{0}.
$$

- **原始转写:** `ck = a0bk + a1bk-1 + · · · + akb0.`
- **英文上下文:** (Ga)(t)(Gb)(t) = (G(a ∗b))(t), where the infinite sequence c = a ∗b is given by (Again, we call this the convolution of a and b.) There is a well-known problem in which we are asked
- **转写说明:** clean mathematical typography

### F21. equation-or-identity · PDF p.327 · `high`

$$
u_{n + 2} t^{n + 2} -5u_{n + 1} t^{n + 2} + 6u_{n}t^{n + 2} = 0
$$

- **原始转写:** `un+2tn+2-5un+1tn+2+ 6untn+2= 0`
- **英文上下文:** un+2 -5un+1 + 6un = 0 for all n ⩾0. Observe that we must have for all n ⩾0, so that summing over all n ⩾0 yields ((Gu)(t)-u1t-u0)-5(t(Gu)(t)-u0)+6t2(Gu)(t) = 0.
- **转写说明:** clean mathematical typography

### F22. equation-or-identity · PDF p.327 · `high`

$$
((Gu)(t)-u_{1}t-u_{0})-5(t(Gu)(t)-u_{0})+6t^{2}(Gu)(t) = 0.
$$

- **原始转写:** `((Gu)(t)-u1t-u0)-5(t(Gu)(t)-u0)+6t2(Gu)(t) = 0.`
- **英文上下文:** un+2tn+2-5un+1tn+2+ 6untn+2= 0 for all n ⩾0, so that summing over all n ⩾0 yields Recalling that u0 = 0, u1 = 1, and rearranging, we obtain
- **转写说明:** clean mathematical typography

### F23. equation-or-identity · PDF p.327 · `high`

$$
(6t^{2} -5t + 1)(Gu)(t) = t.
$$

- **原始转写:** `(6t2-5t + 1)(Gu)(t) = t.`
- **英文上下文:** Recalling that u0 = 0, u1 = 1, and rearranging, we obtain Thus, using partial fractions, we obtain t
- **转写说明:** clean mathematical typography

### F24. equation-or-identity · PDF p.327 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
(Gu)(t) =6t^{2} -5t + 1=
```

- **原始转写:** `(Gu)(t) =6t2-5t + 1=`
- **英文上下文:** t (1 -2t)(1 -3t) -1
- **转写说明:** expression appears truncated

### F25. mathematical-expression · PDF p.327 · `medium`

$$
(1 -2t)(1 -3t)
$$

- **原始转写:** `(1 -2t)(1 -3t)`
- **英文上下文:** (Gu)(t) = 6t2-5t + 1= -1 1 -2t+
- **转写说明:** fragment, residual prose, or long multi-line expression

### F26. mathematical-expression · PDF p.327 · `high`

$$
1 -2(t2+t)_{r}1 -+3t(3t)_{r}
$$

- **原始转写:** `1 -2(t2+t)r1 -+3t(3t)r`
- **英文上下文:** (1 -2t)(1 -3t) -1 = - r=0
- **转写说明:** clean mathematical typography

### F27. equation-or-identity · PDF p.327 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
= -_{r = 0}^{r =} (3^{0 r} -2^{r})t^{r r =}.^{0}
```

- **原始转写:** `= -r=r0=(30r-2r)trr=.0`
- **英文上下文:** (2t)r+ (3t)r Next consider the rather trivial problem of finding a sequence un such that u0 = 1 and
- **转写说明:** clean mathematical typography

### F28. equation-or-identity · PDF p.327 · `high`

$$
t^{r} =1 -t,
$$

- **原始转写:** `tr=1 -t,`
- **英文上下文:** ∞ \sum (Ga)(t) = r=0
- **转写说明:** clean mathematical typography

### F29. equation-or-identity · PDF p.327 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
(Ga)(t) =_{r = 0} t_{2 r} =
```

- **原始转写:** `(Ga)(t) =r=0t2r=`
- **英文上下文:** tr= 1 -t, (Gb)(t) = 1 -t2,
- **转写说明:** expression appears truncated

### F30. equation-or-identity · PDF p.327 · `high`

$$
u_{r} = 3^{r} -2^{r}.
$$

- **原始转写:** `ur = 3r-2r.`
- **英文上下文:** (2t)r+ (3t)r Next consider the rather trivial problem of finding a sequence un such that u0 = 1 and
- **转写说明:** clean mathematical typography

### F31. equation-or-identity · PDF p.327 · `high`

$$
1_{r = 0} -t^{2},
$$

- **原始转写:** `r=01 -t2,`
- **英文上下文:** t2r= (Gb)(t) = and so, using partial fractions, (Gc)(t) = (G(a ∗b))(t) = (Ga)(t)(Gb)(t)
- **转写说明:** clean mathematical typography

### F32. equation-or-identity · PDF p.327 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
(Gb)(t) =
```

- **原始转写:** `(Gb)(t) =`
- **英文上下文:** \sum t2r= 1 -t2, r=0
- **转写说明:** expression appears truncated

### F33. equation-or-identity · PDF p.327 · `high`

$$
(n + 1)u_{n + 1} + u_{n} = 0
$$

- **原始转写:** `(n + 1)un+1 + un = 0`
- **英文上下文:** Next consider the rather trivial problem of finding a sequence un such that u0 = 1 and for all n ⩾0. For every t we have (n + 1)un+1tn+ untn= 0
- **转写说明:** clean mathematical typography

### F34. equation-or-identity · PDF p.327 · `high`

$$
(Gc)(t) = ((G1 -(a \ast t)(b1))(t) -t_{2} =)= (Ga)(t)(Gb)(t)
$$

- **原始转写:** `(Gc)(t) = ((G1 -(a ∗t)(b1))(t) -t2 =)= (Ga)(t)(Gb)(t)`
- **英文上下文:** r=0 and so, using partial fractions, = (1 -t)2(1 + t)
- **转写说明:** clean mathematical typography

### F35. equation-or-identity · PDF p.327 · `high`

$$
(n + 1)u_{n + 1} t^{n} + u_{n}t^{n} = 0
$$

- **原始转写:** `(n + 1)un+1tn+ untn= 0`
- **英文上下文:** (n + 1)un+1 + un = 0 for all n ⩾0. For every t we have and so, summing over all n and assuming that the usual laws of differentiation apply to infinite sums, we obtain
- **转写说明:** clean mathematical typography

### F36. mathematical-expression · PDF p.327 · `high`

$$
4(1 + t)(1 -+t)^{2}(1 + t)
$$

- **原始转写:** `4(1 + t)(1 -+t)2(1 + t)`
- **英文上下文:** (1 -t)(1 -t2)= = 2(1 -t)2 + 4(1 -t)
- **转写说明:** clean mathematical typography

### F37. mathematical-expression · PDF p.327 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
2(1 -t)^{2} +
```

- **原始转写:** `2(1 -t)2 +`
- **英文上下文:** = 4(1 + t)+ 4(1 -t) ∞
- **转写说明:** expression appears truncated

### F38. mathematical-expression · PDF p.327 · `medium`

$$
4(1 -t)
$$

- **原始转写:** `4(1 -t)`
- **英文上下文:** 4(1 + t)+ 2(1 -t)2 + ∞
- **转写说明:** fragment, residual prose, or long multi-line expression

### F39. equation-or-identity · PDF p.327 · `high`

$$
(Gu)^{\\text{prime}}(t) + (Gu)(t) = 0.
$$

- **原始转写:** `(Gu)′(t) + (Gu)(t) = 0.`
- **英文上下文:** and so, summing over all n and assuming that the usual laws of differentiation apply to infinite sums, we obtain This differential equation gives (Gu)(t) = Ae-tfor some constant A. Setting t = 0, we obtain
- **转写说明:** clean mathematical typography

### F40. mathematical-expression · PDF p.327 · `high`

$$
(-1)^{r}t^{r} +1
$$

- **原始转写:** `(-1)rtr+1`
- **英文上下文:** =1 (r + 1)tr+1 tr r=0
- **转写说明:** clean mathematical typography

### F41. mathematical-expression · PDF p.327 · `high`

$$
(r + 1)t^{r} +1
$$

- **原始转写:** `(r + 1)tr+1`
- **英文上下文:** \sum =1 (-1)rtr+1 tr
- **转写说明:** clean mathematical typography

### F42. equation-or-identity · PDF p.327 · `high`

$$
(Gu)(t) = A
$$

- **原始转写:** `(Gu)(t) = A`
- **英文上下文:** This differential equation gives (Gu)(t) = Ae-tfor
- **转写说明:** clean mathematical typography

### F43. equation-or-identity · PDF p.327 · `high`

$$
r=0
$$

- **原始转写:** `r=0`
- **英文上下文:** (-1)rtr+1 tr r=0
- **转写说明:** clean mathematical typography

### F44. equation-or-identity · PDF p.327 · `high`

$$
2_{r = 0}r + 3 + (-1)^{r}
$$

- **原始转写:** `r=02r + 3 + (-1)r`
- **英文上下文:** ∞ \sum III. Mathematical Concepts Thus we can make change for r dollars in1
- **转写说明:** clean mathematical typography

### F45. equation-or-identity · PDF p.327 · `high`

$$
1 = u_{0} = (Gu)(0) = Ae^{0} = A.
$$

- **原始转写:** `1 = u0 = (Gu)(0) = Ae0= A.`
- **英文上下文:** This differential equation gives (Gu)(t) = Ae-tfor some constant A. Setting t = 0, we obtain
- **转写说明:** clean mathematical typography

### F46. mathematical-expression · PDF p.328 · `high`

$$
(-1)^{r}
$$

- **原始转写:** `(-1)r`
- **英文上下文:** ∞ \sum periodic function tr,
- **转写说明:** clean mathematical typography

### F47. equation-or-identity · PDF p.328 · `high`

$$
a_{r =-\infty r}
$$

- **原始转写:** `r=-∞ar`
- **英文上下文:** r=-∞areirθ. We thus have the
- **转写说明:** clean mathematical typography

### F48. transform · PDF p.328 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
(Gu)(t) = e^{- t} =
```

- **原始转写:** `(Gu)(t) = e-t=`
- **英文上下文:** periodic function tr, r! “Fourier series transform” (once again, the name is
- **转写说明:** expression appears truncated

### F49. transform · PDF p.328 · `high`

$$
u_{r} = (-1)^{r}/r
$$

- **原始转写:** `ur = (-1)r/r`
- **英文上下文:** r=0 nonstandard) H given by We can write down some of the correspondences between sequences and their G-transforms:
- **转写说明:** clean mathematical typography

### F50. equation-or-identity · PDF p.328 · `high`

$$
(H a)(\theta ) =_{r =-\infty}
$$

- **原始转写:** `(H a)(θ) =r=-∞`
- **英文上下文:** \sum ar eirθ. ∞
- **转写说明:** clean mathematical typography

### F51. transform · PDF p.328 · `high`

$$
(a^{0} + b^{0}, a^{1} +(a(0 b_{1}(a, a^{1}, 2, a_{0}^{0}a, a, a_{2}^{2} +,_{1}^{1} 3, a, a ba\frac{2}{2}\frac{2}{2}a,... ),... ),... ),... ) \ast b ←\to ←\to ←\to ←\to ←\to ((t(((GGGGGaaaaa)(t))(t),))(t)(_{\\text{prime}})(t),(t). +G (bG)(t),b)(t),
$$

- **原始转写:** `(a0 + b0, a1 +(a(0 b1(a, a1, 2, a00a, a, a22 +,11 3, a, a ba2222a,...),...),...),...) ∗b ←→ ←→ ←→ ←→ ←→((t(((GGGGGaaaaa)(t))(t),))(t)(′)(t),(t). +G (bG)(t),b)(t),`
- **英文上下文:** We can write down some of the correspondences between sequences and their G-transforms: It is also important that we can recover the sequence a from its G-transform. One way of seeing this is to note
- **转写说明:** clean mathematical typography

### F52. equation-or-identity · PDF p.328 · `high`

$$
f = H a
$$

- **原始转写:** `f = H a`
- **英文上下文:** a 2π-periodic complex-valued function f = H a on
- **转写说明:** clean mathematical typography

### F53. equation-or-identity · PDF p.328 · `high`

$$
f(\theta ) =_{r =-\infty}
$$

- **原始转写:** `f(θ) =r=-∞`
- **英文上下文:** \sum ar eirθ, π
- **转写说明:** clean mathematical typography

### F54. equation-or-identity · PDF p.328 · `high`

$$
a_{r} =(Ga)^{(r)} (0)
$$

- **原始转写:** `ar =(Ga)(r)(0)`
- **英文上下文:** then, arguing formally, that. 2π
- **转写说明:** clean mathematical typography

### F55. mathematical-expression · PDF p.328 · `high`

$$
a_{r} e^{i (r - k)\theta} d\theta
$$

- **原始转写:** `ar ei(r-k)θdθ`
- **英文上下文:** \sum f(θ)e-ikθdθ = 2π -π
- **转写说明:** clean mathematical typography

### F56. equation-or-identity · PDF p.328 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
f(\theta )e^{- i k\theta} d\theta =
```

- **原始转写:** `f(θ)e-ikθdθ =`
- **英文上下文:** ∞ \sum ar ei(r-k)θdθ 2π
- **转写说明:** expression appears truncated

### F57. equation-or-identity · PDF p.328 · `high`

$$
e_{r =-\infty - \pi}^{i (r - k)\theta} d\theta ^{- \pi r =-\infty}
$$

- **原始转写:** `r=-∞-πei(r-k)θdθ-πr=-∞`
- **英文上下文:** 2π -π π ∞
- **转写说明:** clean mathematical typography

### F58. equation-or-identity · PDF p.328 · `high`

$$
(r_{r =-\infty - \pi} -k)\theta + i \sin(r -k)\theta d\theta = a_{k}.
$$

- **原始转写:** `r=-∞-π(r -k)θ + i sin(r -k)θ dθ = ak.`
- **英文上下文:** \sum ar π f(θ)e-ikθdθ,
- **转写说明:** clean mathematical typography

### F59. equation-or-identity · PDF p.328 · `high`

$$
f (k)^ =_{- \pi}
$$

- **原始转写:** `f (k)^ =-π`
- **英文上下文:** π f(θ)e-ikθdθ, ∞ \sum
- **转写说明:** clean mathematical typography

### F60. mathematical-expression · PDF p.328 · `high`

$$
f(\theta )e^{- i k\theta} d\theta,
$$

- **原始转写:** `f(θ)e-ikθdθ,`
- **英文上下文:** r=-∞ π f (k)^ = 2π
- **转写说明:** clean mathematical typography

### F61. equation-or-identity · PDF p.328 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
f(\theta ) =_{r =-\infty} f(r)^ e^{i r\theta}.
```

- **原始转写:** `f(θ) =r=-∞f(r)^eirθ.`
- **英文上下文:** ∞ \sum
- **转写说明:** clean mathematical typography

### F62. mathematical-expression · PDF p.328 · `high`

$$
(a_{r} )
$$

- **原始转写:** `(ar)`
- **英文上下文:** to “two-sided sequences” (ar), where r runs through
- **转写说明:** clean mathematical typography

### F63. equation-or-identity · PDF p.328 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
\frac{\infty}{r}_{=-\infty} a_{r}t^{r} . If |t|
```

- **原始转写:** `∞r=-∞artr. If |t|`
- **英文上下文:** all integers rather than just the nonnegative ones, and much longer to settle (see carleson’s theorem [V.5]). to the resulting sums Aspects of the question are still open today.
- **转写说明:** clean mathematical typography

### F64. mathematical-expression · PDF p.328 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
|t^{r}|
```

- **原始转写:** `|tr|`
- **英文上下文:** |tr| is large when r is large and negative, while if |t|
- **转写说明:** clean mathematical typography

### F65. definition · PDF p.328 · `high`

$$
\frac{\infty}{r}_{=-\infty} a_{r}t^{r}
$$

- **原始转写:** `∞r=-∞artr`
- **英文上下文:** tive. In many cases, the best we can hope for is that vice versa without explicit calculation. For example, if ar rm+3forms a bounded sequence, then the rules for It is not very useful to talk about functions defined at
- **转写说明:** clean mathematical typography

### F66. definition · PDF p.328 · `high`

$$
t = -1 \text{and} t = 1.
$$

- **原始转写:** `t = -1 and t = 1.`
- **英文上下文:** tive. In many cases, the best we can hope for is that vice versa without explicit calculation. For example, if ar rm+3forms a bounded sequence, then the rules for It is not very useful to talk about functions defined at
- **转写说明:** clean mathematical typography

### F67. mathematical-expression · PDF p.328 · `high`

$$
a_{r} r^{m + 3}
$$

- **原始转写:** `ar rm+3`
- **英文上下文:** ar rm+3forms a bounded sequence, then the rules for
- **转写说明:** clean mathematical typography

### F68. mathematical-expression · PDF p.328 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
r^{m} ^f(r)
```

- **原始转写:** `rm ^f(r)`
- **英文上下文:** parts shows that the numbers rm ^f(r) form a bounded
- **转写说明:** clean mathematical typography

### F69. equation-or-identity · PDF p.328 · `high`

$$
\frac{\infty}{r}_{=-\infty} a_{r} z^{r}
$$

- **原始转写:** `∞r=-∞ar zr`
- **英文上下文:** plex numbers where r runs through all integers, then sequence. we consider the sum Suppose that f represents a signal fed into a “black
- **转写说明:** clean mathematical typography

### F70. equation-or-identity · PDF p.328 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
|z| =
```

- **原始转写:** `|z| =`
- **英文上下文:** |z| = 1). Since any such z can be written
- **转写说明:** expression appears truncated

### F71. equation-or-identity · PDF p.328 · `high`

$$
z = e^{i \theta} = \cos \theta + i \sin \theta
$$

- **原始转写:** `z = eiθ= cos θ + i sin θ`
- **英文上下文:** |z| = 1). Since any such z can be written a resultant signal Tf. Many important black boxes in physics and engineering have the “infinite linearity” ∞
- **转写说明:** clean mathematical typography

### F72. equation-or-identity · PDF p.329 · `high`

$$
(\theta ) = c_{r} Tg_{r} (\theta )
$$

- **原始转写:** `(θ) =cr Tgr (θ)`
- **英文上下文:** \sum T r=-∞
- **转写说明:** clean mathematical typography

### F73. mathematical-expression · PDF p.329 · `high`

$$
F(s)e^{- i rs/N} dse^{i rt/N}
$$

- **原始转写:** `F(s)e-irs/Ndseirt/N`
- **英文上下文:** ∞ \sum F(t) = 2πN
- **转写说明:** clean mathematical typography

### F74. equation-or-identity · PDF p.329 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
F(t) =
```

- **原始转写:** `F(t) =`
- **英文上下文:** \sum F(s)e-irs/Ndseirt/N 2πN -πN
- **转写说明:** expression appears truncated

### F75. equation-or-identity · PDF p.329 · `high`

$$
r=-\infty
$$

- **原始转写:** `r=-∞`
- **英文上下文:** cr Tgr (θ) T r=-∞ for all well-behaved function gr and constants cr. Many
- **转写说明:** clean mathematical typography

### F76. equation-or-identity · PDF p.329 · `high`

$$
r=-\infty -\pi N
$$

- **原始转写:** `r=-∞-πN`
- **英文上下文:** F(t) = 2πN when |t| < πN. If we let N →∞, we obtain, more or less formally,
- **转写说明:** clean mathematical typography

### F77. inequality · PDF p.329 · `high`

$$
|t| < \pi N
$$

- **原始转写:** `|t| < πN`
- **英文上下文:** when |t| < πN. If we let N →∞, we obtain, more or
- **转写说明:** clean mathematical typography

### F78. equation-or-identity · PDF p.329 · `high`

$$
Te_{k}(\theta ) = \gamma _{k}e_{k}(\theta )
$$

- **原始转写:** `Tek(θ) = γkek(θ)`
- **英文上下文:** for all well-behaved function gr and constants cr. Many such systems also have the key property that for some constant γk, where we have written ek(θ) for the quantity e-ikθ. In other words, the functions ek are
- **转写说明:** clean mathematical typography

### F79. mathematical-expression · PDF p.329 · `high`

$$
(FF)(s)e^{i st} ds,
$$

- **原始转写:** `(FF)(s)eistds,`
- **英文上下文:** less formally, ∞ F(t) = 2π
- **转写说明:** clean mathematical typography

### F80. equation-or-identity · PDF p.329 · `high`

$$
F(t) =_{-\infty}
$$

- **原始转写:** `F(t) =-∞`
- **英文上下文:** ∞ (FF)(s)eistds, which translates to the marvelous formula (FFF)(t) = 2πF(-t).
- **转写说明:** clean mathematical typography

### F81. mathematical-expression · PDF p.329 · `high`

$$
e_{k}(\theta )
$$

- **原始转写:** `ek(θ)`
- **英文上下文:** for some constant γk, where we have written ek(θ) for
- **转写说明:** clean mathematical typography

### F82. transform · PDF p.329 · `high`

$$
(FFF)(t) = 2\pi F(-t).
$$

- **原始转写:** `(FFF)(t) = 2πF(-t).`
- **英文上下文:** -∞ which translates to the marvelous formula Like the Fourier sum formula, this Fourier inversion formula can be proved under a wide range of circum-
- **转写说明:** clean mathematical typography

### F83. mathematical-expression · PDF p.329 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
f(r)Te^_{r}
```

- **原始转写:** `f(r)Te^r`
- **英文上下文:** ∞ \sum Tf(θ) = (θ)
- **转写说明:** clean mathematical typography

### F84. mathematical-expression · PDF p.329 · `medium`

$$
(\theta )
$$

- **原始转写:** `(θ)`
- **英文上下文:** f(r)Te^r Tf(θ) = r=-∞ ∞
- **转写说明:** fragment, residual prose, or long multi-line expression

### F85. equation-or-identity · PDF p.329 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
Tf(\theta ) =
```

- **原始转写:** `Tf(θ) =`
- **英文上下文:** \sum f(r)Te^r (θ) r=-∞
- **转写说明:** expression appears truncated

### F86. equation-or-identity · PDF p.329 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
\gamma _{r =-\infty r}^{r =-\infty}f(r)e^_{r} (\theta ).
```

- **原始转写:** `r=-∞r=-∞γrf(r)e^r (θ).`
- **英文上下文:** Tf(θ) = (θ) In this context, it makes sense to think of f as the weighted sum of simple signals ek of frequency k.
- **转写说明:** clean mathematical typography

### F87. equation-or-identity · PDF p.329 · `high`

$$
FF = FG
$$

- **原始转写:** `FF = FG`
- **英文上下文:** we often need only the observation that FF = FG
- **转写说明:** clean mathematical typography

### F88. mathematical-expression · PDF p.329 · `high`

$$
F :\mathbb{R} \to \mathbb{C}
$$

- **原始转写:** `F : R →C`
- **英文上下文:** sonably well-behaved function F : R →C, then we
- **转写说明:** clean mathematical typography

### F89. definition · PDF p.329 · `high`

$$
FF(\lambda ) =_{-\infty} F(t)e^{- i \lambda s} ds.
$$

- **原始转写:** `FF(λ) =-∞F(t)e-iλsds.`
- **英文上下文:** define its Fourier transform FF by the formula ∞ Much of the analysis that is typically taught in the first year or two of a university mathematics course was
- **转写说明:** clean mathematical typography

### F90. mathematical-expression · PDF p.329 · `medium`

$$
(FF)(\lambda )
$$

- **原始转写:** `(FF)(λ)`
- **英文上下文:** 2πr. In the same way, (FF)(λ) gives a measure of the
- **转写说明:** fragment, residual prose, or long multi-line expression

### F91. definition · PDF p.329 · `high`

$$
F(t)FF(t \ast + +F G(t)G(t)F(t)_{\\text{prime}} u)(t) ←\to ←\to ←\to ←\to ←\to ((i(e\lambda FFF_{-}F_{i u\lambda}F)(\lambda ),F)(\lambda )F)(\lambda )(F(\lambda ).(FF)(\lambda ), +F (G)(\lambda ),FG)(\lambda ),
$$

- **原始转写:** `F(t)FF(t ∗ + +F G(t)G(t)F(t)′ u)(t) ←→ ←→ ←→ ←→ ←→((i(eλFFF-FiuλF)(λ),F)(λ)F)(λ)(F(λ).(FF)(λ), +F (G)(λ),FG)(λ),`
- **英文上下文:** topics. Using that analysis, it is not hard to obtain the correspondences In this context we define the convolution of F and G by ∞
- **转写说明:** clean mathematical typography

### F92. transform · PDF p.329 · `high`

$$
F \ast G(t) =_{-\infty}
$$

- **原始转写:** `F ∗G(t) =-∞`
- **英文上下文:** ∞ F(t -s)G(s) ds. There is an element of truth in the saying that the importance of the Fourier transform is that it converts
- **转写说明:** clean mathematical typography

### F93. definition · PDF p.329 · `medium`

$$
F(t -s)G(s) ds.
$$

- **原始转写:** `F(t -s)G(s) ds.`
- **英文上下文:** In this context we define the convolution of F and G by ∞ F ∗G(t) = -∞
- **转写说明:** fragment, residual prose, or long multi-line expression

### F94. transform · PDF p.329 · `high`

$$
F(s)e^{- (x + i y)s} ds
$$

- **原始转写:** `F(s)e-(x+iy)sds`
- **英文上下文:** can compute the Laplace transform ∞ (LF)(x + iy) = -∞
- **转写说明:** clean mathematical typography

### F95. equation-or-identity · PDF p.329 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
(LF)(x + iy) =
```

- **原始转写:** `(LF)(x + iy) =`
- **英文上下文:** ∞ F(s)e-(x+iy)sds -∞
- **转写说明:** expression appears truncated

### F96. mathematical-expression · PDF p.329 · `high`

$$
F(s)^{-\infty}e^{- (x + i y)s} ds
$$

- **原始转写:** `-∞F(s)e-(x+iy)sds`
- **英文上下文:** F(s)e-(x+iy)sds (LF)(x + iy) = = whenever x and y are real and x is sufficiently large. If
- **转写说明:** clean mathematical typography

### F97. mathematical-expression · PDF p.329 · `high`

$$
F(s)e^{- zs} ds,
$$

- **原始转写:** `F(s)e-zsds,`
- **英文上下文:** we use the more natural notation ∞ (LF)(z) = -∞
- **转写说明:** clean mathematical typography

### F98. equation-or-identity · PDF p.329 · `high`

$$
(LF)(z) =_{-\infty}
$$

- **原始转写:** `(LF)(z) =-∞`
- **英文上下文:** ∞ F(s)e-zsds,
- **转写说明:** clean mathematical typography

### F99. definition · PDF p.330 · `high`

$$
\mathbb{R} \to [-1, 1]
$$

- **原始转写:** `R →[-1, 1]`
- **英文上下文:** in some form. One way to define the sine function sin : others. One of the most important of these new transforms is In almost all branches of mathematics one measures
- **转写说明:** clean mathematical typography

### F100. definition · PDF p.330 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
\le \theta < 2\pi
```

- **原始转写:** `⩽θ < 2π`
- **英文上下文:** This definition makes sense when 0 ⩽θ < 2π. One
- **转写说明:** clean mathematical typography

### F101. definition · PDF p.330 · `high`

$$
F(t) ←\to _{-\infty} F(s)K(\lambda -s) ds
$$

- **原始转写:** `F(t) ←→-∞F(s)K(λ -s) ds`
- **英文上下文:** ∞ then defines sin θ to be the length PB, where P is the tant that this length be taken with the correct sign. If or, more generally,
- **转写说明:** clean mathematical typography

### F102. inequality · PDF p.330 · `high`

$$
0 < \theta < \pi
$$

- **原始转写:** `0 < θ < π`
- **英文上下文:** 0 < θ < π then we take the positive sign, whereas if
- **转写说明:** clean mathematical typography

### F103. inequality · PDF p.330 · `high`

$$
\pi < \theta < 2\pi
$$

- **原始转写:** `π < θ < 2π`
- **英文上下文:** π < θ < 2π we take the negative sign. In other words,
- **转写说明:** clean mathematical typography

### F104. definition · PDF p.330 · `high`

$$
F(t) ←\to _{-\infty} F(s)\kappa (s, \lambda ) ds.
$$

- **原始转写:** `F(t) ←→-∞F(s)κ(s, λ) ds.`
- **英文上下文:** ∞ π < θ < 2π we take the negative sign. In other words, Another interesting transform is the Radon or x- The sine function is, at the moment, defined on the
- **转写说明:** clean mathematical typography

### F105. definition · PDF p.330 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
[0, 2\pi )
```

- **原始转写:** `[0, 2π)`
- **英文上下文:** interval [0, 2π). To define it on all of R one simply
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F106. mathematical-expression · PDF p.330 · `high`

$$
(2\pi n + \theta )
$$

- **原始转写:** `(2πn + θ)`
- **英文上下文:** it satisfies the relation sin θ = sin(2πn + θ) for any
- **转写说明:** clean mathematical typography

### F107. equation-or-identity · PDF p.330 · `high`

$$
y = f(x)
$$

- **原始转写:** `y = f(x)`
- **英文上下文:** The formula for the arc-length of a curve y = f(x)
- **转写说明:** clean mathematical typography

### F108. equation-or-identity · PDF p.330 · `high`

$$
y = a \text{and} y = b
$$

- **原始转写:** `y = a and y = b`
- **英文上下文:** The formula for the arc-length of a curve y = f(x) ∞ (Rf)(u, v) = f(tu + v) dt,
- **转写说明:** clean mathematical typography

### F109. mathematical-expression · PDF p.330 · `high`

$$
f(t_{-\infty}u + v) dt,
$$

- **原始转写:** `-∞f(tu + v) dt,`
- **英文上下文:** between y = a and y = b is (Rf)(u, v) = which tells us how much radiation is absorbed along the line in direction u that goes through a vector v per-
- **转写说明:** clean mathematical typography

### F110. equation-or-identity · PDF p.330 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
(Rf )(u, v) =
```

- **原始转写:** `(Rf)(u, v) =`
- **英文上下文:** ∞ between y = a and y = b is f(tu + v) dt, -∞
- **转写说明:** expression appears truncated

### F111. equation-or-identity · PDF p.330 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
= (x,
```

- **原始转写:** `= (x,`
- **英文上下文:** length of the circle between the points P = (x, sin θ)
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters


## 定理、命题与理论陈述

### T1. 公式性陈述 · PDF p.326-330 · `medium`

**中文导读：** 这是“变换”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> If ∞ ∑ a r e i rθ, f(θ) = r =-∞ then, arguing formally, π π ∞ ∑ f(θ) e - i kθ d θ = a r e i (r - k)θ d θ 2 π 2 π - π - π r =-∞ π ∞ ∑ a r e i (r - k)θ d θ = 2 π - π r =-∞ π ∞ ∑ a r cos (r - k)θ + i sin (r - k)θ d θ = a k. = 2 π - π r =-∞ If we write π f(θ) e - i kθ d θ, f (k) ˆ = 2 π - π then we obtain the celebrated Fourier sum formula ∞ ∑ f(r) ˆ e i rθ.

### T2. 定理 · PDF p.326-330 · `high`

**中文导读：** 这是“变换”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> (1) f(θ) = r =-∞ dirichlet [VI.36] proved that this formula holds in its natural interpretation for reasonably well-behaved functions, but the question of the appropriate interpretation and proof for wider classes of functions took much longer to settle (see carleson’s theorem [V.5]).

### T3. 理论陈述 · PDF p.326-330 · `medium`

**中文导读：** 这是“变换”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> For example, if a r r m + 3 forms a bounded sequence, then the rules for term-by-term differentiation show that H a is continuously m times differentiable, and if f is m times continuously differentiable, then repeated integration by parts shows that the numbers r m ˆ f(r) form a bounded sequence.

### T4. 公式性陈述 · PDF p.326-330 · `medium`

**中文导读：** 这是“变换”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> We can use the Fourier sum formula to obtain the formula ∞ ∑ f(r)Te ˆ r Tf(θ) = (θ) r =-∞ ∞ ∑ γ r f(r)e ˆ r (θ). = r =-∞ In this context, it makes sense to think of f as the weighted sum of simple signals e k of frequency k.

### T5. 公式性陈述 · PDF p.326-330 · `medium`

**中文导读：** 这是“变换”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> If F is a reasonably well-behaved function F : R → C, then we define its Fourier transform F F by the formula ∞ F(t) e - i λs d s.

### T6. 公式性陈述 · PDF p.326-330 · `medium`

**中文导读：** 这是“变换”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Mathematical Concepts By rescaling the Fourier sum formula (1), we obtain the formula πN ∞ ∑ F(s) e - i rs/N d s e i rt/N F(t) = 2 πN - πN r =-∞ when | t | < πN.

### T7. 公式性陈述 · PDF p.326-330 · `medium`

**中文导读：** 这是“变换”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> If we let N →∞, we obtain, more or less formally, ∞ (F F)(s) e i st d s, F(t) = 2 π -∞ which translates to the marvelous formula (FF F)(t) = 2 πF(- t).

### T8. 公式性陈述 · PDF p.326-330 · `medium`

**中文导读：** 这是“变换”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Like the Fourier sum formula, this Fourier inversion formula can be proved under a wide range of circumstances, though often at the price of reinterpreting the formula in novel ways.

### T9. 公式性陈述 · PDF p.326-330 · `medium`

**中文导读：** 这是“变换”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Beautiful though the Fourier inversion formula is, it should be noted that, both in practice and in theory, we often need only the observation that F F = F G implies F = G.

### T10. 公式性陈述 · PDF p.326-330 · `medium`

**中文导读：** 这是“变换”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> The uniqueness of the Fourier transform is often easier to prove and more convenient to use, and it holds over a wider range of conditions than the inversion formula.

### T11. 定理 · PDF p.326-330 · `high`

**中文导读：** 这是“变换”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Many of the deepest results in number theory, such as the prime number theorem [V.26], are most easily obtained by clever uses of the Laplace transform.


## 数学概念清单

- **T. W. Körner — T. W. Körner** · PDF p.326
- **傅里叶变换 — Fourier transform** · PDF p.329
- **Fourier inversion — Fourier inversion** · PDF p.329
- **公式 — formula** · PDF p.329
- **Fourier trans的唯一性 — uniqueness of the Fourier trans-** · PDF p.329
- **form — form** · PDF p.329
- **Heisenberg uncertainty principles — Heisenberg uncertainty principles** · PDF p.329
- **Laplace transform — Laplace transform** · PDF p.329
- **Gelfand transform — Gelfand transform** · PDF p.330
- **radians — radians** · PDF p.330
- **commutative Banach algebras — commutative Banach algebras** · PDF p.330
- **integral transforms — integral transforms** · PDF p.330
- **sign — sign** · PDF p.330
- **Radon — Radon** · PDF p.330
- **x — x-** · PDF p.330
- **ray transform — ray transform** · PDF p.330
- **length — length** · PDF p.330
- **tomography 问题 — tomography problem** · PDF p.330
- **与B的this convolution — this the convolution of a and b** · PDF p.326
- **F与G ∞ F(t - S)G(S) D S的convolution — the convolution of F and G by ∞ F(t - s)G(s) d s** · PDF p.326

## 展开的原书交叉引用

### R1. 傅里叶变换 (III.27)

- **对应英文:** The Fourier Transform
- **图谱节点:** `concept-fourier-transform`
- **出现次数:** 2
- **证据 PDF 页:** 329, 330
> 原文在 PDF 第 329 页显式引用“傅里叶变换（III.27）”。
> 原文在 PDF 第 330 页显式引用“傅里叶变换（III.27）”。

### R2. Eigenvalues and Eigenvectors (I.3 §4.3)

- **对应英文:** Eigenvalues and Eigenvectors
- **图谱节点:** `section-article-i-3-some-fundamental-mathematical-definitions-4-3-eigenvalues-and-eigenvectors-49008f3`
- **出现次数:** 1
- **证据 PDF 页:** 329
> 原文在 PDF 第 329 页显式引用“Eigenvalues and Eigenvectors（I.3 §4.3）”。

### R3. 偏微分方程 (I.3 §5.4)

- **对应英文:** Partial Differential Equations
- **图谱节点:** `section-article-i-3-some-fundamental-mathematical-definitions-5-4-partial-differential-equations-ae45c9a`
- **出现次数:** 1
- **证据 PDF 页:** 329
> 原文在 PDF 第 329 页显式引用“偏微分方程（I.3 §5.4）”。

### R4. Holomorphic Functions (I.3 §5.6)

- **对应英文:** Holomorphic Functions
- **图谱节点:** `section-article-i-3-some-fundamental-mathematical-definitions-5-6-holomorphic-functions-bc85223`
- **出现次数:** 1
- **证据 PDF 页:** 330
> 原文在 PDF 第 330 页显式引用“Holomorphic Functions（I.3 §5.6）”。

### R5. 球谐函数 (III.87)

- **对应英文:** Spherical Harmonics
- **图谱节点:** `concept-spherical-harmonics`
- **出现次数:** 1
- **证据 PDF 页:** 330
> 原文在 PDF 第 330 页显式引用“球谐函数（III.87）”。

### R6. Generatingfunctionology (IV.18 §2.4)

- **对应英文:** Generatingfunctionology
- **图谱节点:** `section-field-enumerative-combinatorics-2-4-generatingfunctionology-7d754d8`
- **出现次数:** 1
- **证据 PDF 页:** 327
> 原文在 PDF 第 327 页显式引用“Generatingfunctionology（IV.18 §2.4）”。

### R7. Fourier Analysis (IV.9 §3)

- **对应英文:** Fourier Analysis
- **图谱节点:** `section-field-representation-theory-3-fourier-analysis-9c39c87`
- **出现次数:** 1
- **证据 PDF 页:** 330
> 原文在 PDF 第 330 页显式引用“Fourier Analysis（IV.9 §3）”。

### R8. 素数定理与黎曼猜想 (V.26)

- **对应英文:** The Prime Number Theorem and the Riemann Hypothesis
- **图谱节点:** `result-pnt-rh`
- **出现次数:** 1
- **证据 PDF 页:** 330
> 原文在 PDF 第 330 页显式引用“素数定理与黎曼猜想（V.26）”。

### R9. 卡尔松定理 (V.5)

- **对应英文:** Carleson’s Theorem
- **图谱节点:** `result-carleson`
- **出现次数:** 1
- **证据 PDF 页:** 328
> 原文在 PDF 第 328 页显式引用“卡尔松定理（V.5）”。

### R10. 小波及其应用 (VII.3)

- **对应英文:** Wavelets and Applications
- **图谱节点:** `application-wavelet-applications`
- **出现次数:** 1
- **证据 PDF 页:** 330
> 原文在 PDF 第 330 页显式引用“小波及其应用（VII.3）”。


## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
