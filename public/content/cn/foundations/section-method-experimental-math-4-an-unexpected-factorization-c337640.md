---
id: section-method-experimental-math-4-an-unexpected-factorization-c337640
lang: cn
name: 一个意外的因子分解
name_other: An Unexpected Factorization
name_cn: 一个意外的因子分解
name_en: An Unexpected Factorization
kind: section
kind_label: 原文章节
branch: foundations
branch_name: 基础、逻辑与集合
summary: 本节围绕“一个意外的因子分解”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“实验数学”以及基础、逻辑与集合知识体系中的位置。
summary_cn: 本节围绕“一个意外的因子分解”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“实验数学”以及基础、逻辑与集合知识体系中的位置。
summary_en: 'Within “Mathematics: An Experimental Science,” this section develops the topic''s definitions, questions, examples,
  and conceptual relationships for “An Unexpected Factorization.” It is indexed as part of Foundations, Logic & Set Theory
  and connected to the source hierarchy and every explicit cross-reference detected in the book.'
intuition: ''
objects:
- Toeplitz
key_ideas: []
questions:
- 哪些命题能够被证明？
- 公理之间是否相容或独立？
- 无限对象应如何组织？
section: VIII.5 §4
book_page: 995
book_page_end: 997
pdf_page: 1018
pdf_page_end: 1020
author: Herbert S. Wilf
status: null
status_cn: null
status_en: null
level: 3
value: 2.45
color: '#a78bfa'
keywords:
- 一个意外的因子分解
- An Unexpected Factorization
- VIII.5 §4
- 实验数学
- 'Mathematics: An Experimental Science'
- Toeplitz
source_synopsis_en: ''
outline: []
parent: method-experimental-math
parent_article: method-experimental-math
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: 3710cb9fec3ffaeb3d29af0c7f5ed72ed57291bc0a7b7bd7d5c898dbf041560b
source_character_count: 5575
content_path: cn/foundations/section-method-experimental-math-4-an-unexpected-factorization-c337640.md
relations:
- target: method-experimental-math
  type: belongs_to
  label: 归属
  note: “一个意外的因子分解”是“实验数学”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
math_content_version: 0.5.0
source_catalog_id: section-method-experimental-math-4-an-unexpected-factorization-c337640
definition_count: 2
theory_statement_count: 3
formula_count: 26
concept_marker_count: 1
expanded_reference_count: 0
formula_confidence:
  high: 22
  medium: 1
  low: 3
---

# 一个意外的因子分解

> English: **An Unexpected Factorization**

## 概览

本节围绕“一个意外的因子分解”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“实验数学”以及基础、逻辑与集合知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**基础、逻辑与集合**
- 原书位置：**VIII.5 §4**
- 书中页码：**995**
- PDF 页码：**1018**
- 作者：**Herbert S. Wilf**
- 所属文章：**实验数学** / Mathematics as an Experimental Science

## 核心问题

- 哪些命题能够被证明？
- 公理之间是否相容或独立？
- 无限对象应如何组织？

## 直接联系

- **归属** → **实验数学**：“一个意外的因子分解”是“实验数学”之下的原文章节节点。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# An Unexpected Factorization：完整数学理论卡

> English: **An Unexpected Factorization**

## 来源与覆盖

- **原书位置:** VIII.5 §4
- **数学分支:** foundations
- **定义陈述:** 2
- **理论陈述:** 3
- **公式:** 26
- **概念标记:** 1
- **显式引用:** 0

## 严谨定义与定义性陈述

### D1. Definition 1

- **英文术语:** Definition 1
- **证据位置:** PDF p.1018-1020; confidence `medium`

**中文结构化表述：** “”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> Can we say anything in general about what the factors mean?

### D2. Toeplitz

- **英文术语:** Toeplitz
- **证据位置:** PDF p.1018-1020; confidence `high`

**中文结构化表述：** 原文将该对象命名为“Toeplitz”；严格条件见英文陈述。

**原文严谨表述：**

> The key point, as it turns out, is that in Gessel’s determinant (5), the matrix entries depend only on | i - j | (such a matrix is called a Toeplitz matrix).


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. mathematical-expression · PDF p.1019 · `high`

$$
-^{0}-3I2^{2}I+\frac{1}{2} 4_{2}+I_{0}- II\frac{4}{1}_{1}2I+I_{2}^{2} 4I_{3 2}I -^{0}+I^{2}2 II\frac{4}{2}_{1}I-_{2}2I^{3}
$$

- **原始转写:** `0--3I22I+21 42+I0- II1412I+I22 4I32I -0+I22 II241I-22I3`
- **英文上下文:** you I4 2I3 -I2 0I2
- **转写说明:** clean mathematical typography

### F2. mathematical-expression · PDF p.1019 · `high`

$$
I_{2 3} -I_{3}^{2} + I^{2}
$$

- **原始转写:** `2I3 -I23+ I2`
- **英文上下文:** 1I3 + 4I0I1I2I3 -2I1I2 1I2 3,
- **转写说明:** clean mathematical typography

### F3. mathematical-expression · PDF p.1019 · `high`

$$
I_{\nu}(2x)
$$

- **原始转写:** `Iν(2x)`
- **英文上下文:** where now we have abbreviated Iν(2x) simply by Iν.
- **转写说明:** clean mathematical typography

### F4. mathematical-expression · PDF p.1019 · `high`

$$
(I\frac{2}{0}-I_{0}I_{1} -I\frac{2}{1}+ 2I_{1}I_{2} -I\frac{2}{2}-I_{0}I_{3} + I_{1}I_{3})
$$

- **原始转写:** `(I02-I0I1 -I12+ 2I1I2 -I22-I0I3 + I1I3)`
- **英文上下文:** If we ask our CAS to factor this last expression, it (surprisingly) replies with × (I2 0+ I0I1 -I2
- **转写说明:** clean mathematical typography

### F5. mathematical-expression · PDF p.1019 · `high`

$$
\times (I\frac{2}{0}+ I_{0}I_{1} -I\frac{2}{1}-2I_{1}I_{2} -I\frac{2}{2}+ I_{0}I_{3} + I_{1}I_{3}),
$$

- **原始转写:** `× (I02+ I0I1 -I12-2I1I2 -I22+ I0I3 + I1I3),`
- **英文上下文:** 1+ 2I1I2 -I2 2-I0I3 + I1I3) which is actually of the form (A + B)(A -B), as a quick inspection will reveal.
- **转写说明:** clean mathematical typography

### F6. mathematical-expression · PDF p.1019 · `high`

$$
(A + B)(A -B)
$$

- **原始转写:** `(A + B)(A -B)`
- **英文上下文:** which is actually of the form (A + B)(A -B), as a quick
- **转写说明:** clean mathematical typography

### F7. mathematical-expression · PDF p.1019 · `high`

$$
u_{k}(n)
$$

- **原始转写:** `uk(n)`
- **英文上下文:** Now suppose that uk(n) is the number of permuta-
- **转写说明:** clean mathematical typography

### F8. matrix · PDF p.1019 · `medium`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
|i -j|
```

- **原始转写:** `|i -j|`
- **英文上下文:** minant (5), the matrix entries depend only on |i -j|
- **转写说明:** fragment, residual prose, or long multi-line expression

### F9. equation-or-identity · PDF p.1019 · `high`

$$
a_{- i} = a_{i},
$$

- **原始转写:** `a-i = ai,`
- **英文上下文:** follows. If a0, a1,... is some sequence, and a-i = ai,
- **转写说明:** clean mathematical typography

### F10. inequality · PDF p.1019 · `high`

$$
u_{n \ge 0}^{k}(n)x^{2 n} = \det(I_{| i - j |} (2x))_{i,j = 1,...,k},
$$

- **原始转写:** `n⩾0uk(n)x2n= det(I|i-j|(2x))i,j=1,...,k,`
- **英文上下文:** Gessel (1990) states that \sum in which Iν(t) is (the modified Bessel function) (1
- **转写说明:** clean mathematical typography

### F11. equation-or-identity · PDF p.1019 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
=(a \det^{i - j})(a\frac{2}{i,j}_{i}^{m}\frac{=}{-}\frac{1}{j} + a_{i + j - 1} )^{m}
```

- **原始转写:** `=(a deti-j)(a2i,jmi=-1j + ai+j-1)m`
- **英文上下文:** (5) then we have i,j=1det(ai-j -ai+j-1)m i,j=1.
- **转写说明:** clean mathematical typography

### F12. mathematical-expression · PDF p.1019 · `high`

$$
I_{\nu}(t)
$$

- **原始转写:** `Iν(t)`
- **英文上下文:** in which Iν(t) is (the modified Bessel function)
- **转写说明:** clean mathematical typography

### F13. equation-or-identity · PDF p.1019 · `high`

$$
\det_{i,j = 1}(a_{i - j} -a_{i + j - 1} )\frac{m}{i,j}_{= 1}.
$$

- **原始转写:** `i,j=1det(ai-j -ai+j-1)mi,j=1.`
- **英文上下文:** i,j=1 = det(ai-j + ai+j-1)m When we apply this fact to the present situation it correctly reproduces the above factorizations for k = 2, 4,
- **转写说明:** clean mathematical typography

### F14. mathematical-expression · PDF p.1019 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
j!^{2}(jt) +^{2 j} \nu )^{+ \nu}!.
```

- **原始转写:** `j!2(jt) +2j ν)+ν!.`
- **英文上下文:** (1 ∞ Iν(t) = j=0
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F15. equation-or-identity · PDF p.1019 · `high`

$$
I_{\nu}(t) =_{j = 0}
$$

- **原始转写:** `Iν(t) =j=0`
- **英文上下文:** \sum j!(j + ν)!. At any rate, it seems fairly “spectacular” to me that when you place various infinite series such as the above
- **转写说明:** clean mathematical typography

### F16. equation-or-identity · PDF p.1019 · `high`

$$
k = 2, 4,
$$

- **原始转写:** `k = 2, 4,`
- **英文上下文:** rectly reproduces the above factorizations for k = 2, 4,
- **转写说明:** clean mathematical typography

### F17. mathematical-expression · PDF p.1019 · `high`

$$
y_{k}(n)
$$

- **原始转写:** `yk(n)`
- **英文上下文:** Let yk(n) be the number of Young tableaux of n cells
- **转写说明:** clean mathematical typography

### F18. equation-or-identity · PDF p.1019 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
U_{k}(x) =
```

- **原始转写:** `Uk(x) =`
- **英文上下文:** x2n xn. and Yk(x) =
- **转写说明:** expression appears truncated

### F19. equation-or-identity · PDF p.1019 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
Y_{k}(x) =
```

- **原始转写:** `Yk(x) =`
- **英文上下文:** Uk(x) = and n!2 n!
- **转写说明:** expression appears truncated

### F20. inequality · PDF p.1019 · `high`

$$
n\ge 0
$$

- **原始转写:** `n⩾0`
- **英文上下文:** n!2 n! n⩾0 In terms of these two generating functions, the general
- **转写说明:** clean mathematical typography

### F21. equation-or-identity · PDF p.1019 · `high`

$$
U_{k}(x) = Y_{k}(x)Y_{k}(-x)
$$

- **原始转写:** `Uk(x) = Yk(x)Yk(-x)`
- **英文上下文:** In terms of these two generating functions, the general factorization theorem states that (k = 2, 4, 6,...). Why is it useful to have such factorizations? For one
- **转写说明:** clean mathematical typography

### F22. equation-or-identity · PDF p.1019 · `high`

$$
(k = 2, 4, 6,... ).
$$

- **原始转写:** `(k = 2, 4, 6,...).`
- **英文上下文:** factorization theorem states that Uk(x) = Yk(x)Yk(-x) Why is it useful to have such factorizations? For one thing we can equate the coefficients of like powers of x
- **转写说明:** clean mathematical typography

### F23. mathematical-expression · PDF p.1019 · `high`

$$
-_{0}I^{2}
$$

- **原始转写:** `0-I2`
- **英文上下文:** with k = 2. We find that det(I|i-j|(2x))i,j=1,2 = I2 1, which of course factors as (I0 + I1)(I0 -I1). The argu-
- **转写说明:** clean mathematical typography

### F24. equation-or-identity · PDF p.1019 · `high`

$$
(I_{| i - j |} (2x))_{i,j = 1, 2} = I^{2}
$$

- **原始转写:** `(I|i-j|(2x))i,j=1,2 = I2`
- **英文上下文:** Let’s evaluate one of these determinants, say the one with k = 2. We find that 0-I2 1,
- **转写说明:** clean mathematical typography

### F25. mathematical-expression · PDF p.1019 · `high`

$$
(I_{0} + I_{1})(I_{0} -I_{1})
$$

- **原始转写:** `(I0 + I1)(I0 -I1)`
- **英文上下文:** which of course factors as (I0 + I1)(I0 -I1). The argu-
- **转写说明:** clean mathematical typography

### F26. equation-or-identity · PDF p.1020 · `high`

$$
\lambda _{i}(A) = 1.
$$

- **原始转写:** `λi(A) = 1.`
- **英文上下文:** eigenvalues are all equal, and in fact all λi(A) = 1.
- **转写说明:** clean mathematical typography


## 定理、命题与理论陈述

### T1. 定理 · PDF p.1018-1020 · `high`

**中文导读：** 这是“An Unexpected Factorization”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> A spectacular theorem of Gessel (1990) states that ∑ u k (n) x 2 n = det (I | i - j | (2 x)) i,j = 1,...,k, n!

### T2. 定理 · PDF p.1018-1020 · `high`

**中文导读：** 这是“An Unexpected Factorization”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> 2 n! n ⩾ 0 n ⩾ 0 In terms of these two generating functions, the general factorization theorem states that U k (x) = Y k (x)Y k (- x) (k = 2, 4, 6,...).

### T3. 公式性陈述 · PDF p.1018-1020 · `medium`

**中文导读：** 这是“An Unexpected Factorization”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> We then find an interesting explicit formula that relates the number of Young tableaux of n cells whose first row is of length VIII.5.


## 数学概念清单

- **Toeplitz — Toeplitz** · PDF p.1019

## 展开的原书交叉引用

本条目没有检测到显式方括号交叉引用。

## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
