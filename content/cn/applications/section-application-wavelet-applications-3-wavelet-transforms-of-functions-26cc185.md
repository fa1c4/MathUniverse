---
id: section-application-wavelet-applications-3-wavelet-transforms-of-functions-26cc185
lang: cn
name: 函数的小波变换
name_other: Wavelet Transforms of Functions
name_cn: 函数的小波变换
name_en: Wavelet Transforms of Functions
kind: section
kind_label: 原文章节
branch: applications
branch_name: 跨学科应用
summary: 本节围绕“函数的小波变换”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“小波及其应用”以及跨学科应用知识体系中的位置。
summary_cn: 本节围绕“函数的小波变换”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“小波及其应用”以及跨学科应用知识体系中的位置。
summary_en: Within “Wavelets and Applications,” this section develops the topic's definitions, questions, examples, and conceptual
  relationships for “Wavelet Transforms of Functions.” It is indexed as part of Applications & Interdisciplinary Mathematics
  and connected to the source hierarchy and every explicit cross-reference detected in the book.
intuition: ''
objects:
- single
- Haar wavelet
- orthogonal
- wavelet coefficients
- 近似概形
- order
- first-order
- second-order
- orthonormal basis
- basis
- orthonormality
- 具有
- vanishing
- moments
- 所有
- biorthogonal
- multiwavelets
- interval 小波
- irregularly spaced
- Mexican hat
- 小波
- redundant
- Con
- tinuous wavelet 族
- wavelet frames
- 2 j/ 2 ψ( 2 j x - K
key_ideas: []
questions:
- 现实系统如何建模？
- 模型的假设和误差是什么？
- 数学结构如何产生可操作结论？
section: VII.3 §3
book_page: 851
book_page_end: 855
pdf_page: 874
pdf_page_end: 878
author: Ingrid Daubechies
status: null
status_cn: null
status_en: null
level: 3
value: 2.45
color: '#84cc16'
keywords:
- 函数的小波变换
- Wavelet Transforms of Functions
- VII.3 §3
- 小波及其应用
- Wavelets and Applications
- single
- Haar wavelet
- orthogonal
- wavelet coefficients
- 近似概形
- order
- first-order
- second-order
- orthonormal basis
- basis
- orthonormality
- 具有
- vanishing
- moments
- 所有
- biorthogonal
- multiwavelets
- interval 小波
- irregularly spaced
- Mexican hat
- 小波
- redundant
- Con
- tinuous wavelet 族
- wavelet frames
- 2 j/ 2 ψ( 2 j x - K
source_synopsis_en: ''
outline: []
parent: application-wavelet-applications
parent_article: application-wavelet-applications
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: 4986cd6ae577dc40da43adfbaaa9123aa2461ad6736f51a2a0265d9374421e14
source_character_count: 18164
content_path: cn/applications/section-application-wavelet-applications-3-wavelet-transforms-of-functions-26cc185.md
relations:
- target: application-wavelet-applications
  type: belongs_to
  label: 归属
  note: “函数的小波变换”是“小波及其应用”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: concept-function-spaces
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“函数的小波变换”显式引用“函数空间（III.29）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 874
  count: 1
  evidence_en:
  - closer to f . (In more precise mathematical terms, if p < ∞ and f belongs to the function space [III.29] L p , then P
    j (f ) converges to f in L p .)
math_content_version: 0.5.0
source_catalog_id: section-application-wavelet-applications-3-wavelet-transforms-of-functions-26cc185
definition_count: 9
theory_statement_count: 2
formula_count: 65
concept_marker_count: 26
expanded_reference_count: 1
formula_confidence:
  high: 44
  medium: 7
  low: 14
---

# 函数的小波变换

> English: **Wavelet Transforms of Functions**

## 概览

本节围绕“函数的小波变换”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“小波及其应用”以及跨学科应用知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**跨学科应用**
- 原书位置：**VII.3 §3**
- 书中页码：**851**
- PDF 页码：**874**
- 作者：**Ingrid Daubechies**
- 所属文章：**小波及其应用** / Wavelets and Applications

## 核心问题

- 现实系统如何建模？
- 模型的假设和误差是什么？
- 数学结构如何产生可操作结论？

## 直接联系

- **归属** → **小波及其应用**：“函数的小波变换”是“小波及其应用”之下的原文章节节点。
- **书内交叉引用** → **函数空间**：原书在“函数的小波变换”中显式指向“函数空间”（聚合 1 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# Wavelet Transforms of Functions：完整数学理论卡

> English: **Wavelet Transforms of Functions**

## 来源与覆盖

- **原书位置:** VII.3 §3
- **数学分支:** applications
- **定义陈述:** 9
- **理论陈述:** 2
- **公式:** 65
- **概念标记:** 26
- **显式引用:** 1

## 严谨定义与定义性陈述

### D1. 所有

- **英文术语:** all
- **证据位置:** PDF p.874-878; confidence `medium`

**中文结构化表述：** “所有”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> The difference P j + 1 (f) - P j (f) of the two approximation functions, over all of [0, 1], consists of a juxtaposition of such up-and-down (or down-and-up) step functions, and can therefore be written as a sum of translates of the same up-and-down function, with appropriate coefficients: 2 j - 1 ∑ a j,k U j (x - 2 - j k), P j + 1 (f)(x) - P j (f)(x) = k = 0 where ⎧ ⎪⎪⎪⎨ for x between 0 and 2 - (j + 1), for x between 2 - (j + 1) and 2 × 2 - (j + 1), U j (x) = - 1 ⎪⎪⎪⎩ for all other x.

### D2. 具有

- **英文术语:** have
- **证据位置:** PDF p.874-878; confidence `medium`

**中文结构化表述：** “具有”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> The Influence of Mathematics layer of detail consists of a sum of simple “difference contributions” that all have width proportional to the scale.

### D3. orthogonal

- **英文术语:** orthogonal
- **证据位置:** PDF p.874-878; confidence `medium`

**中文结构化表述：** “orthogonal”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> The functions H(2 j x - k) constitute an orthogonal set of functions, meaning H(2 j x - k)H(2 j ′ x - k ′) d x is that the inner product zero except when j = j ′ and k = k ′; if we define H j,k (x) = 2 j/ 2 H(2 j x - k), then we also have that [H j,k (x)] 2 d x = 1.

### D4. order

- **英文术语:** of order
- **证据位置:** PDF p.874-878; confidence `medium`

**中文结构化表述：** 当满足以下条件时，称该对象为“order”： ∥ f - A N f ∥ 2 ⩽ CN - L for all functions f in F, where C typically depends on f but must be independent of N 。

**原文严谨表述：**

> An approximation scheme is said to be of order L for a class of functions F if ∥ f - A N f ∥ 2 ⩽ CN - L for all functions f in F, where C typically depends on f but must be independent of N.

### D5. Definition 5

- **英文术语:** Definition 5
- **证据位置:** PDF p.874-878; confidence `medium`

**中文结构化表述：** “”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> In the Haar case, applied to functions f that differ from zero only between 0 and 1, the building blocks consist of the function ϕ that takes the value 1 on [0, 1] and 0 outside, together with the families {H j,k; k = 0,..., 2 j - 1} for j = 0, 1, 2,....

### D6. Haar wavelet

- **英文术语:** Haar wavelet
- **证据位置:** PDF p.874-878; confidence `medium`

**中文结构化表述：** “Haar wavelet”的严格含义由下列英文陈述给出。

**原文严谨表述：**

> This means or ∥ f - A Haar N that approximation by Haar wavelets is a first-order approximation scheme.

### D7. 2 j/ 2 ψ(2 j x - K

- **英文术语:** 2 j/ 2 ψ(2 j x - k
- **证据位置:** PDF p.874-878; confidence `high`

**中文结构化表述：** “2 j/ 2 ψ(2 j x - K”按英文陈述中的等式、集合或公理条件定义。

**原文严谨表述：**

> As in the case of H, ψ j,k (x) is defined to be 2 j/ 2 ψ(2 j x - k).

### D8. orthonormality

- **英文术语:** orthonormality
- **证据位置:** PDF p.874-878; confidence `medium`

**中文结构化表述：** “orthonormality”的严格含义由下列英文陈述给出。

**原文严谨表述：**

> The basis part means that every function can be written as a (possibly infinite) linear combination of the ψ j,k; the orthonormality means that the ψ j,k are orthogonal to each other, except if they are equal, in which case their inner product is 1.

### D9. biorthogonal

- **英文术语:** biorthogonal
- **证据位置:** PDF p.874-878; confidence `medium`

**中文结构化表述：** “biorthogonal”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> Such wavelet bases are called biorthogonal.


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. mathematical-expression · PDF p.875 · `high`

$$
H(2^{j}x -k)
$$

- **原始转写:** `H(2jx -k)`
- **英文上下文:** not in a wavelet context). The functions H(2jx -k)
- **转写说明:** clean mathematical typography

### F2. definition · PDF p.875 · `high`

$$
H(2^{j}x -k)H(2^{j \\text{prime} } x -k^{\\text{prime}}) dx
$$

- **原始转写:** `H(2jx -k)H(2j′x -k′) dx`
- **英文上下文:** not in a wavelet context). The functions H(2jx -k) constitute an orthogonal set of functions, meaning that the inner product zero except when j = j′and k = k′; if we define
- **转写说明:** clean mathematical typography

### F3. definition · PDF p.875 · `high`

$$
k = k^{\\text{prime}}
$$

- **原始转写:** `k = k′`
- **英文上下文:** zero except when j = j′and k = k′; if we define
- **转写说明:** clean mathematical typography

### F4. definition · PDF p.875 · `high`

$$
j = j^{\\text{prime}}
$$

- **原始转写:** `j = j′`
- **英文上下文:** zero except when j = j′and k = k′; if we define
- **转写说明:** clean mathematical typography

### F5. mathematical-expression · PDF p.875 · `high`

$$
P_{3}(f )
$$

- **原始转写:** `P3(f)`
- **英文上下文:** mation P3(f), which is constant on every interval between
- **转写说明:** clean mathematical typography

### F6. definition · PDF p.875 · `high`

$$
H_{j,k} (x) = 2^{j/ 2} H(2^{j}x -k)
$$

- **原始转写:** `Hj,k(x) = 2j/2H(2jx -k)`
- **英文上下文:** that the inner product zero except when j = j′and k = k′; if we define [Hj,k(x)]2dx = 1. A consequence of this is that the wavelet coefficients wj,k(f) that appear when we write
- **转写说明:** clean mathematical typography

### F7. mathematical-expression · PDF p.875 · `high`

$$
(l + 1)/
$$

- **原始转写:** `(l + 1)/`
- **英文上下文:** l/8 and (l + 1)/8, with l = 0, 1,..., 7, and exactly equal to
- **转写说明:** clean mathematical typography

### F8. equation-or-identity · PDF p.875 · `high`

$$
l = 0, 1,...,
$$

- **原始转写:** `l = 0, 1,...,`
- **英文上下文:** l/8 and (l + 1)/8, with l = 0, 1,..., 7, and exactly equal to
- **转写说明:** clean mathematical typography

### F9. mathematical-expression · PDF p.875 · `high`

$$
[H_{j,k} (x)]^{2}
$$

- **原始转写:** `[Hj,k(x)]2`
- **英文上下文:** [Hj,k(x)]2dx = 1. A consequence of this is that the
- **转写说明:** clean mathematical typography

### F10. mathematical-expression · PDF p.875 · `high`

$$
w_{j,k} (f )
$$

- **原始转写:** `wj,k(f)`
- **英文上下文:** wavelet coefficients wj,k(f) that appear when we write
- **转写说明:** clean mathematical typography

### F11. mathematical-expression · PDF p.875 · `high`

$$
P_{j + 1} (f )(x) -P_{j}(f )(x)
$$

- **原始转写:** `Pj+1(f)(x) -Pj(f)(x)`
- **英文上下文:** [Hj,k(x)]2dx = 1. A consequence of this is that the wavelet coefficients wj,k(f) that appear when we write f as a linear combination by the formula wj,k(f) =
- **转写说明:** clean mathematical typography

### F12. mathematical-expression · PDF p.875 · `high`

$$
P_{j + 1} (f) -P_{j}(f)
$$

- **原始转写:** `Pj+1(f) -Pj(f)`
- **英文上下文:** The difference Pj+1(f) -Pj(f) of the two approxima-
- **转写说明:** clean mathematical typography

### F13. mathematical-expression · PDF p.875 · `high`

$$
w_{k j,k} (f )H_{j,k} (x)
$$

- **原始转写:** `kwj,k(f)Hj,k(x)`
- **英文上下文:** [Hj,k(x)]2dx = 1. A consequence of this is that the wavelet coefficients wj,k(f) that appear when we write f as a linear combination by the formula wj,k(f) =
- **转写说明:** clean mathematical typography

### F14. mathematical-expression · PDF p.875 · `medium`

$$
[0, 1]
$$

- **原始转写:** `[0, 1]`
- **英文上下文:** tion functions, over all of [0, 1], consists of a juxta-
- **转写说明:** fragment, residual prose, or long multi-line expression

### F15. mathematical-expression · PDF p.875 · `high`

$$
f(x)H_{j,k} (x) dx.
$$

- **原始转写:** `f(x)Hj,k(x) dx.`
- **英文上下文:** f as a linear combination by the formula wj,k(f) = Haar wavelets are a good tool for exposition, but for most applications, including image compression, they
- **转写说明:** clean mathematical typography

### F16. equation-or-identity · PDF p.875 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
w_{j,k} (f ) =
```

- **原始转写:** `wj,k(f) =`
- **英文上下文:** kwj,k(f)Hj,k(x) are given f as a linear combination f(x)Hj,k(x) dx. Haar wavelets are a good tool for exposition, but for
- **转写说明:** expression appears truncated

### F17. mathematical-expression · PDF p.875 · `high`

$$
a_{j,k}^{2 j - 1} U_{j}(x -2^{- j} k),
$$

- **原始转写:** `2j-1aj,kUj(x -2-jk),`
- **英文上下文:** translates of the same up-and-down function, with appropriate coefficients: Pj+1(f)(x) -Pj(f)(x) = k=0
- **转写说明:** clean mathematical typography

### F18. equation-or-identity · PDF p.875 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
P_{j + 1} (f)(x) -P_{j}(f)(x) =
```

- **原始转写:** `Pj+1(f)(x) -Pj(f)(x) =`
- **英文上下文:** \sum aj,kUj(x -2-jk), k=0 where
- **转写说明:** expression appears truncated

### F19. equation-or-identity · PDF p.875 · `high`

$$
k=0
$$

- **原始转写:** `k=0`
- **英文上下文:** aj,kUj(x -2-jk), Pj+1(f)(x) -Pj(f)(x) = where ⎧
- **转写说明:** clean mathematical typography

### F20. mathematical-expression · PDF p.875 · `high`

$$
P_{j}(f )
$$

- **原始转写:** `Pj(f)`
- **英文上下文:** (i.e., as the j in Pj(f) increases), the difference between
- **转写说明:** clean mathematical typography

### F21. mathematical-expression · PDF p.875 · `medium`

$$
\text{for} x x between 2 between 0 \text{and} 2^{- (j + 1 ) -}\text{and} 2^{(j + 1 )} \times, 2^{- (j + 1 )},
$$

- **原始转写:** `for x x between 2 between 0 and 2-(j+1)-and 2(j+1) ×, 2-(j+1),`
- **英文上下文:** ⎧ ⎪⎪⎪⎨ Uj(x) = -1
- **转写说明:** fragment, residual prose, or long multi-line expression

### F22. equation-or-identity · PDF p.875 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
U_{j}(x) =
```

- **原始转写:** `Uj(x) =`
- **英文上下文:** for x between 0 and 2-(j+1), for x between 2-(j+1)and 2 × 2-(j+1), -1 ⎪⎪⎪⎩
- **转写说明:** expression appears truncated

### F23. equation-or-identity · PDF p.875 · `high`

$$
U_{j}(x) = H(2^{j}x)
$$

- **原始转写:** `Uj(x) = H(2jx)`
- **英文上下文:** 2and 1; indeed, Uj(x) = H(2jx). It follows
- **转写说明:** clean mathematical typography

### F24. mathematical-expression · PDF p.875 · `high`

$$
P_{J}(f)(x)-P_{0}(f )(x)
$$

- **原始转写:** `PJ(f)(x)-P0(f)(x)`
- **英文上下文:** combination of the functions H(2jx -k), with k ranging from 0 to 2j-1; adding many such differences, for combination of the collection of functions H(2jx -k), with j ranging from 0 to J -1 and k ranging from 0 to
- **转写说明:** clean mathematical typography

### F25. mathematical-expression · PDF p.875 · `high`

$$
H(2^{j}x -k),
$$

- **原始转写:** `H(2jx -k),`
- **英文上下文:** combination of the collection of functions H(2jx -k),
- **转写说明:** clean mathematical typography

### F26. mathematical-expression · PDF p.875 · `high`

$$
f -P_{0}(f )
$$

- **原始转写:** `f -P0(f)`
- **英文上下文:** and closer to f; one finds that f -P0(f) (i.e., the dif-
- **转写说明:** clean mathematical typography

### F27. equation-or-identity · PDF p.875 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
∥f -A_{N} f ∥_{2} =
```

- **原始转写:** `∥f -ANf ∥2 =`
- **英文上下文:** Then one examines how the distance ∥f -ANf ∥2 =
- **转写说明:** expression appears truncated

### F28. mathematical-expression · PDF p.875 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
|f(x) -A_{N} f(x)|^{2}dx]^{1 / 2}
```

- **原始转写:** `|f(x) -ANf(x)|2dx]1/2`
- **英文上下文:** by the L2-norm (though other norms can also be used). Then one examines how the distance ∥f -ANf ∥2 = [ity. An approximation scheme is said to be of order L
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F29. inequality · PDF p.875 · `high`

$$
∥f -A_{N} f∥_{2} \le CN^{- L}
$$

- **原始转写:** `∥f -ANf∥2 ⩽CN-L`
- **英文上下文:** for a class of functions F if ∥f -ANf∥2 ⩽CN-Lfor all
- **转写说明:** clean mathematical typography

### F30. mathematical-expression · PDF p.876 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
[k2^{- 3} , (k + 1)2^{- 3} )
```

- **原始转写:** `[k2-3, (k + 1)2-3)`
- **英文上下文:** [k2-3, (k + 1)2-3). The best approximation of f by a piecewise-constant function is shown in (b); the best by a continuous
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F31. definition · PDF p.876 · `medium`

$$
∥f -P
$$

- **原始转写:** `∥f -P`
- **英文上下文:** defined on the interval [0, 1]. Typically ∥f -PHaar
- **转写说明:** fragment, residual prose, or long multi-line expression

### F32. mathematical-expression · PDF p.876 · `high`

$$
(f )∥_{2}
$$

- **原始转写:** `(f)∥2`
- **英文上下文:** x j (f), the
- **转写说明:** clean mathematical typography

### F33. mathematical-expression · PDF p.876 · `high`

$$
C2^{- j}
$$

- **原始转写:** `C2-j`
- **英文上下文:** equals about C2-j; for an approximation scheme of
- **转写说明:** clean mathematical typography

### F34. mathematical-expression · PDF p.876 · `high`

$$
C^{\\text{prime}}2^{- 2 j}.
$$

- **原始转写:** `C′2-2j.`
- **英文上下文:** order 2, that same difference would be about C′2-2j.
- **转写说明:** clean mathematical typography

### F35. mathematical-expression · PDF p.876 · `medium`

$$
(f )
$$

- **原始转写:** `(f)`
- **英文上下文:** (f)∥2 j
- **转写说明:** fragment, residual prose, or long multi-line expression

### F36. inequality · PDF p.876 · `high`

$$
L -1 \text{and} N \ge N_{0}, \text{then} A_{N} p = p.
$$

- **原始转写:** `L -1 and N ⩾N0, then ANp = p.`
- **英文上下文:** some N0 such that if p is any polynomial of degree at to a higher-order approximation scheme like this, then the difference Pj+1(f)(x)-Pj(f)(x) would be so small In the Haar case, applied to functions f that differ
- **转写说明:** clean mathematical typography

### F37. equation-or-identity · PDF p.876 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
{H_{j,k} ; k =
```

- **原始转写:** `{Hj,k; k =`
- **英文上下文:** and 0 outside, together with the families {Hj,k; k =
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F38. equation-or-identity · PDF p.876 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
0, . . . , 2^{j} -1} for j = 0, 1, 2, . . .
```

- **原始转写:** `0,..., 2j-1} for j = 0, 1, 2,...`
- **英文上下文:** and 0 outside, together with the families {Hj,k; k = points where the function was not as smooth, and so only in those places would a contribution be needed PHaar
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F39. equation-or-identity · PDF p.876 · `high`

$$
+ 2^{0} + 2^{1} + \cdot \cdot \cdot + 2^{j - 1} = 2^{j}
$$

- **原始转写:** `+ 20+ 21+ · · · + 2j-1= 2j`
- **英文上下文:** first 1 + 20+ 21+ · · · + 2j-1= 2jbuilding blocks ϕ,
- **转写说明:** clean mathematical typography

### F40. mathematical-expression · PDF p.876 · `high`

$$
H_{0, 0}, H_{1, 0}, H_{1, 1}, H_{2, 0},..., H_{j - 1, 2 j - 1 - 1}
$$

- **原始转写:** `H0,0, H1,0, H1,1, H2,0,..., Hj-1,2j-1-1`
- **英文上下文:** first 1 + 20+ 21+ · · · + 2j-1= 2jbuilding blocks ϕ, This is a powerful motivation to develop a framework similar to that for Haar, but with fancier “genwavelets are orthogonal to each other, this is also the
- **转写说明:** clean mathematical typography

### F41. equation-or-identity · PDF p.876 · `high`

$$
(f) = A^{Haar}
$$

- **原始转写:** `(f) = AHaar`
- **英文上下文:** successive Pj(f) associated with higher-order approxest to f, so that PHaar. Figure 7 shows (for j
- **转写说明:** clean mathematical typography

### F42. equation-or-identity · PDF p.876 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
j = 3) both A^{Haar}
```

- **原始转写:** `j = 3) both AHaar`
- **英文上下文:** imation schemes. This can be done, and was done in an 2j f and APL 2j f, which is the best approx-
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F43. equation-or-identity · PDF p.876 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
k2^{- j} , k = 0, 1, . . . , 2^{j}-
```

- **原始转写:** `k2-j, k = 0, 1,..., 2j-`
- **英文上下文:** with breakpoints at k2-j, k = 0, 1,..., 2j-1. It turns out
- **转写说明:** expression appears truncated

### F44. inequality · PDF p.876 · `high`

$$
f ∥_{2} \le CN^{- 1} \text{for} N = 2^{j}(f)∥^{2} \le C2^{- j},
$$

- **原始转写:** `f ∥2 ⩽CN-1for N = 2j(f)∥2 ⩽C2-j,`
- **英文上下文:** in appropriate linear combinations. The correspondif f is smooth, is of the form ∥f -PHaar or ∥f -AHaar (possibly infinite) linear combinations of wavelets ψj,k
- **转写说明:** clean mathematical typography

### F45. mathematical-expression · PDF p.876 · `high`

$$
∥f -A^{Haar}
$$

- **原始转写:** `∥f -AHaar`
- **英文上下文:** j f ∥2 ⩽CN-1for N = 2j. This means (possibly infinite) linear combinations of wavelets ψj,k N
- **转写说明:** clean mathematical typography

### F46. mathematical-expression · PDF p.876 · `high`

$$
H, \psi _{j,k} (x)
$$

- **原始转写:** `H, ψj,k(x)`
- **英文上下文:** derived from a wavelet ψ. As in the case of H, ψj,k(x)
- **转写说明:** clean mathematical typography

### F47. definition · PDF p.876 · `high`

$$
\psi (^{j/ 2}2^{j}x -k)
$$

- **原始转写:** `j/2ψ(2jx -k)`
- **英文上下文:** is defined to be 2j/2ψ(2jx -k). Thus, the functions
- **转写说明:** clean mathematical typography

### F48. inequality · PDF p.876 · `high`

$$
f_{N}∥_{2} \le CN^{- 2} \text{for} N = 2^{j}
$$

- **原始转写:** `Nf∥2 ⩽CN-2 for N = 2j`
- **英文上下文:** piecewise-linear functions is a second-order scheme: ψj,k are again normalized translates and dilates of a for smooth f, ∥f -APL single function; this is due to our using systematically
- **转写说明:** clean mathematical typography

### F49. mathematical-expression · PDF p.876 · `medium`

$$
f, ∥f -A
$$

- **原始转写:** `f, ∥f -A`
- **英文上下文:** for smooth f, ∥f -APL
- **转写说明:** fragment, residual prose, or long multi-line expression

### F50. mathematical-expression · PDF p.877 · `high`

$$
L^{2}(\mathbb{R})
$$

- **原始转写:** `L2(R)`
- **英文上下文:** L2(R). The basis part means that every function can
- **转写说明:** clean mathematical typography

### F51. mathematical-expression · PDF p.877 · `high`

$$
\psi _{j \\text{prime},k} (x)P_{j}(f )(x) dx
$$

- **原始转写:** `ψj′,k(x)Pj(f)(x) dx`
- **英文上下文:** all polynomials of degree less than L. If the functions ψj,k are orthogonal, then 0 whenever j′ >
- **转写说明:** clean mathematical typography

### F52. equation-or-identity · PDF p.877 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
\psi _{j,k} (x) =
```

- **原始转写:** `ψj,k(x) =`
- **英文上下文:** Figure 8 Six different choices of ψ for which the ψj,k(x) =
- **转写说明:** expression appears truncated

### F53. mathematical-expression · PDF p.877 · `high`

$$
2^{j/ 2} \psi (2^{j}x -k), j, k \in \mathbb{Z}
$$

- **原始转写:** `2j/2ψ(2jx -k), j, k ∈Z`
- **英文上下文:** 2j/2ψ(2jx -k), j, k ∈Z, constitute an orthonormal basis
- **转写说明:** clean mathematical typography

### F54. mathematical-expression · PDF p.877 · `high`

$$
\psi ^{[ 2 n]}
$$

- **原始转写:** `ψ[2n]`
- **英文上下文:** ple of a family ψ[2n], of which the wavelets for n = 2,
- **转写说明:** clean mathematical typography

### F55. equation-or-identity · PDF p.877 · `high`

$$
n = 2,
$$

- **原始转写:** `n = 2,`
- **英文上下文:** ple of a family ψ[2n], of which the wavelets for n = 2,
- **转写说明:** clean mathematical typography

### F56. equation-or-identity · PDF p.877 · `medium`

$$
\psi _{j,k} (x)p(x) dx = 0 \text{for} sufficiently large j
$$

- **原始转写:** `ψj,k(x)p(x) dx = 0 for sufficiently large j`
- **英文上下文:** j. The ψj,k can thus be associated with an approximation scheme of order L only if for all polynomials p of degree less than L. By scal-
- **转写说明:** fragment, residual prose, or long multi-line expression

### F57. equation-or-identity · PDF p.877 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
x^{l}\psi (x) dx = 0 for l = 0, 1, . . . , L -
```

- **原始转写:** `xlψ(x) dx = 0 for l = 0, 1,..., L -`
- **英文上下文:** for all polynomials p of degree less than L. By scaling and translating, this reduces to the requirement requirement is met, ψ is said to have L vanishing moments.
- **转写说明:** expression appears truncated

### F58. transform · PDF p.877 · `high`

$$
\psi ^{[ M ]}
$$

- **原始转写:** `ψ[M]`
- **英文上下文:** wavelets are not supported on an interval; however, the Fourier transform of the Meyer wavelet ψ[M]is supported vanish. The Battle-Lemarié wavelet ψ[BL]is twice differentiable, is piecewise polynomial of degree 3, and has
- **转写说明:** clean mathematical typography

### F59. transform · PDF p.877 · `medium`

$$
[-8\pi /3, -2\pi /3] \cup [2\pi /3, 8\pi /3];
$$

- **原始转写:** `[-8π/3, -2π/3] ∪[2π/3, 8π/3];`
- **英文上下文:** wavelets are not supported on an interval; however, the Fourier transform of the Meyer wavelet ψ[M]is supported vanish. The Battle-Lemarié wavelet ψ[BL]is twice differentiable, is piecewise polynomial of degree 3, and has
- **转写说明:** fragment, residual prose, or long multi-line expression

### F60. mathematical-expression · PDF p.877 · `high`

$$
\psi ^{[ 12 ]}
$$

- **原始转写:** `ψ[12]`
- **英文上下文:** ular for ψ[4], ψ[6], and ψ[12]in figure 8, an algorithm
- **转写说明:** clean mathematical typography

### F61. mathematical-expression · PDF p.877 · `high`

$$
\psi ^{[ 4 ]}, \psi ^{[ 6 ]}
$$

- **原始转写:** `ψ[4], ψ[6]`
- **英文上下文:** ular for ψ[4], ψ[6], and ψ[12]in figure 8, an algorithm
- **转写说明:** clean mathematical typography

### F62. mathematical-expression · PDF p.877 · `high`

$$
P_{j + 1,k}
$$

- **原始转写:** `Pj+1,k`
- **英文上下文:** ing two numbers from Pj+1,k to obtain an average or
- **转写说明:** clean mathematical typography

### F63. mathematical-expression · PDF p.877 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
\psi ^{[ 2 n]} .)
```

- **原始转写:** `ψ[2n].)`
- **英文上下文:** erally, 2n finer-level numbers are used for ψ[2n].)
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F64. equation-or-identity · PDF p.877 · `high`

$$
\psi _{-\infty j,k} (x)\psi _{j \\text{prime},k \\text{prime} } (x) dx = 0 unless j = j^{\\text{prime}} \text{and} k = k^{\\text{prime}}.
$$

- **原始转写:** `-∞ψj,k(x)ψj′,k′(x) dx = 0 unless j = j′and k = k′.`
- **英文上下文:** ψ, such that ∞ The approximation order of the scheme that approximates functions f by linear combinations of the ψj,k
- **转写说明:** clean mathematical typography

### F65. mathematical-expression · PDF p.878 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
\psi ^{[ 4 ]} , \psi ^{[ 6 ]} , \psi ^{[ 12 ]} , \psi ^{[}
```

- **原始转写:** `ψ[4], ψ[6], ψ[12], ψ[`
- **英文上下文:** their power: the wavelets ψ[4], ψ[6], ψ[12], ψ[M], and
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters


## 定理、命题与理论陈述

### T1. 理论陈述 · PDF p.874-878 · `medium`

**中文导读：** 这是“Wavelet Transforms of Functions”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> It follows that each difference P j + 1 (f)(x) - P j (f)(x) is a linear combination of the functions H(2 j x - k), with k ranging from 0 to 2 j - 1; adding many such differences, for successive j, shows that P J (f)(x) - P 0 (f)(x) is a linear combination of the collection of functions H(2 j x - k), with j ranging from 0 to J - 1 and k ranging from 0 to 2 j - 1.

### T2. 公式性陈述 · PDF p.874-878 · `medium`

**中文导读：** 这是“Wavelet Transforms of Functions”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> A consequence of this is that the wavelet coefficients w j,k (f) that appear when we write the “ j th layer” P j + 1 (f)(x) - P j (f)(x) of the function k w j,k (f)H j,k (x) are given f as a linear combination by the formula w j,k (f) = f(x)H j,k (x) d x.


## 数学概念清单

- **single — single** · PDF p.875
- **Haar wavelet — Haar wavelet** · PDF p.875
- **orthogonal — orthogonal** · PDF p.875
- **wavelet coefficients — wavelet coefficients** · PDF p.875
- **近似概形 — approximation schemes** · PDF p.875
- **order — of order** · PDF p.875
- **first-order — first-order** · PDF p.876
- **second-order — second-order** · PDF p.876
- **orthonormal basis — orthonormal basis** · PDF p.877
- **basis — basis** · PDF p.877
- **orthonormality — orthonormality** · PDF p.877
- **具有 — have** · PDF p.877
- **vanishing — vanishing** · PDF p.877
- **moments — moments** · PDF p.877
- **所有 — all** · PDF p.877
- **biorthogonal — biorthogonal** · PDF p.878
- **multiwavelets — multiwavelets** · PDF p.878
- **interval 小波 — interval wavelets** · PDF p.878
- **irregularly spaced — irregularly spaced** · PDF p.878
- **Mexican hat — Mexican hat** · PDF p.878
- **小波 — wavelets** · PDF p.878
- **redundant — redundant** · PDF p.878
- **Con — Con-** · PDF p.878
- **tinuous wavelet 族 — tinuous wavelet families** · PDF p.878
- **wavelet frames — wavelet frames** · PDF p.878
- **2 j/ 2 ψ(2 j x - K — 2 j/ 2 ψ(2 j x - k** · PDF p.874

## 展开的原书交叉引用

### R1. 函数空间 (III.29)

- **对应英文:** Function Spaces
- **图谱节点:** `concept-function-spaces`
- **出现次数:** 1
- **证据 PDF 页:** 874
> 原文在 PDF 第 874 页显式引用“函数空间（III.29）”。


## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
