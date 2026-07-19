---
id: section-application-wavelet-applications-2-compressing-an-image-4a2c55c
lang: cn
name: 图像压缩
name_other: Compressing an Image
name_cn: 图像压缩
name_en: Compressing an Image
kind: section
kind_label: 原文章节
branch: applications
branch_name: 跨学科应用
summary: 本节围绕“图像压缩”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“小波及其应用”以及跨学科应用知识体系中的位置。
summary_cn: 本节围绕“图像压缩”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“小波及其应用”以及跨学科应用知识体系中的位置。
summary_en: Within “Wavelets and Applications,” this section develops the topic's definitions, questions, examples, and conceptual
  relationships for “Compressing an Image.” It is indexed as part of Applications & Interdisciplinary Mathematics and connected
  to the source hierarchy and every explicit cross-reference detected in the book.
intuition: ''
objects:
- compressions
- pixels
- picture elements
- their
- extra
- this
- 之前
- last
- first
- whole
- step 函数
- 许多
- wavelet decom
- position
key_ideas: []
questions:
- 现实系统如何建模？
- 模型的假设和误差是什么？
- 数学结构如何产生可操作结论？
section: VII.3 §2
book_page: 848
book_page_end: 851
pdf_page: 871
pdf_page_end: 874
author: Ingrid Daubechies
status: null
status_cn: null
status_en: null
level: 3
value: 2.45
color: '#84cc16'
keywords:
- 图像压缩
- Compressing an Image
- VII.3 §2
- 小波及其应用
- Wavelets and Applications
- compressions
- pixels
- picture elements
- their
- extra
- this
- 之前
- last
- first
- whole
- step 函数
- 许多
- wavelet decom
- position
source_synopsis_en: ''
outline: []
parent: application-wavelet-applications
parent_article: application-wavelet-applications
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: 23410dd0724f0596dee04a2733255065dc539cb371a97581f7f69491bfa6eeaa
source_character_count: 11487
content_path: cn/applications/section-application-wavelet-applications-2-compressing-an-image-4a2c55c.md
relations:
- target: application-wavelet-applications
  type: belongs_to
  label: 归属
  note: “图像压缩”是“小波及其应用”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
math_content_version: 0.5.0
source_catalog_id: section-application-wavelet-applications-2-compressing-an-image-4a2c55c
definition_count: 4
theory_statement_count: 0
formula_count: 26
concept_marker_count: 14
expanded_reference_count: 0
formula_confidence:
  low: 9
  medium: 3
  high: 14
---

# 图像压缩

> English: **Compressing an Image**

## 概览

本节围绕“图像压缩”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“小波及其应用”以及跨学科应用知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**跨学科应用**
- 原书位置：**VII.3 §2**
- 书中页码：**848**
- PDF 页码：**871**
- 作者：**Ingrid Daubechies**
- 所属文章：**小波及其应用** / Wavelets and Applications

## 核心问题

- 现实系统如何建模？
- 模型的假设和误差是什么？
- 数学结构如何产生可操作结论？

## 直接联系

- **归属** → **小波及其应用**：“图像压缩”是“小波及其应用”之下的原文章节节点。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# Compressing an Image：完整数学理论卡

> English: **Compressing an Image**

## 来源与覆盖

- **原书位置:** VII.3 §2
- **数学分支:** applications
- **定义陈述:** 4
- **理论陈述:** 0
- **公式:** 26
- **概念标记:** 14
- **显式引用:** 0

## 严谨定义与定义性陈述

### D1. pixels

- **英文术语:** pixels
- **证据位置:** PDF p.871-874; confidence `medium`

**中文结构化表述：** “pixels”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> Square B has more features, but it too contains (smaller) squares that consist of many similar pixels; again this can be used to describe this region with fewer than the 36 × 36 × 8 bits given by the naive estimate of assigning 8 bits to each pixel.

### D2. pixels

- **英文术语:** pixels
- **证据位置:** PDF p.871-874; confidence `medium`

**中文结构化表述：** “pixels”的严格含义由下列英文陈述给出。

**原文严谨表述：**

> Together with the gray value of the whole square, this means we end up with exactly as many numbers as we had gray values for the original 2 J × 2 J pixels.

### D3. first

- **英文术语:** first
- **证据位置:** PDF p.871-874; confidence `medium`

**中文结构化表述：** “first”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> The data that are retained consist of • a very coarse approximation, and • additional layers giving detail at successively finer scales j, with j ranging from 0 (the coarsest level) to J - 1 (the first superpixel level).

### D4. pixels

- **英文术语:** pixels
- **证据位置:** PDF p.871-874; confidence `medium`

**中文结构化表述：** “pixels”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> Moreover, within each scale j the detail layer consists of many pieces, each of which has a definite localization (indicating to which of the super j -pixels it pertains), and all the pieces have “size” 2 j.


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. equation-or-identity · PDF p.871 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
\times 384 =
```

- **原始转写:** `×384 =`
- **英文上下文:** each of the 256×384 = 98 304 pixels thus gives a total
- **转写说明:** expression appears truncated

### F2. mathematical-expression · PDF p.872 · `medium`

$$
\times 36 \times
$$

- **原始转写:** `× 36 ×`
- **英文上下文:** than the 36 × 36 × 8 bits given by the naive estimate of
- **转写说明:** fragment, residual prose, or long multi-line expression

### F3. mathematical-expression · PDF p.873 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
+ [80 -16 +
```

- **原始转写:** `+ [80 -16 +`
- **英文上下文:** the top-right subsquare is given by 160 + [80 -16 +
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F4. equation-or-identity · PDF p.873 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
(-32)]/2 = 176.
```

- **原始转写:** `(-32)]/2 = 176.`
- **英文上下文:** four subsquares of a square. the top-right subsquare is given by 160 + [80 -16 + It is thus this process, rather than simply averaging over smaller and smaller squares as described above,
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F5. equation-or-identity · PDF p.873 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
\times 256 =
```

- **原始转写:** `× 256 =`
- **英文上下文:** 256 × 256 square requires adding 256 × 256 = 65 536
- **转写说明:** expression appears truncated

### F6. equation-or-identity · PDF p.873 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
\times 128 =
```

- **原始转写:** `×128 =`
- **英文上下文:** requires adding the 256×128 = 32 768 grayscale num-
- **转写说明:** expression appears truncated

### F7. mathematical-expression · PDF p.873 · `high`

$$
\times ^{J}2^{J}
$$

- **原始转写:** `J×2J`
- **英文上下文:** at the pixel level and builds up. If the image has 2J×2J
- **转写说明:** clean mathematical typography

### F8. mathematical-expression · PDF p.873 · `high`

$$
\times ^{J - 1} 2^{J - 1}
$$

- **原始转写:** `J-1× 2J-1`
- **英文上下文:** of 2J-1× 2J-1“superpixels,” each of which is a small
- **转写说明:** clean mathematical typography

### F9. equation-or-identity · PDF p.873 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
168 -152 =
```

- **原始转写:** `168 -152 =`
- **英文上下文:** 168 -152 = 16. Finally, we divide the four squares up
- **转写说明:** expression appears truncated

### F10. mathematical-expression · PDF p.874 · `high`

$$
\times ^{J - 2} 2^{J - 2}
$$

- **原始转写:** `J-2× 2J-2`
- **英文上下文:** into 2J-2× 2J-2“super-superpixels,” each of which is
- **转写说明:** clean mathematical typography

### F11. transform · PDF p.874 · `high`

$$
(2^{2 J} -1)/
$$

- **原始转写:** `(22J-1)/`
- **英文上下文:** transform, is only 8(22J-1)/3. For the 256×256 square
- **转写说明:** clean mathematical typography

### F12. equation-or-identity · PDF p.874 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
f(x) =
```

- **原始转写:** `f(x) =`
- **英文上下文:** look at a function f such that f(x) = 0 except when x
- **转写说明:** expression appears truncated

### F13. mathematical-expression · PDF p.874 · `medium`

$$
[0, 1].
$$

- **原始转写:** `[0, 1].`
- **英文上下文:** belongs to the interval [0, 1].
- **转写说明:** fragment, residual prose, or long multi-line expression

### F14. equation-or-identity · PDF p.874 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
(1 + 2^{2} + \cdot \cdot \cdot + 2^{2 (J - 1 )} ) = 2^{2 J} -
```

- **原始转写:** `(1 + 22+ · · · + 22(J-1)) = 22J-`
- **英文上下文:** Let us now consider successive approximations of f different positions. The total number of differences calby step functions: that is, functions that change value in only finitely many places. More precisely, for each posi-
- **转写说明:** expression appears truncated

### F15. mathematical-expression · PDF p.874 · `medium`

$$
[0, 1]
$$

- **原始转写:** `[0, 1]`
- **英文上下文:** tive integer j, divide the interval [0, 1] up into 2jequal
- **转写说明:** fragment, residual prose, or long multi-line expression

### F16. mathematical-expression · PDF p.874 · `high`

$$
(k+1)2^{- j}
$$

- **原始转写:** `(k+1)2-j`
- **英文上下文:** intervals, denoting the interval from k2-jto (k+1)2-j
- **转写说明:** clean mathematical typography

### F17. mathematical-expression · PDF p.874 · `high`

$$
k2^{- j}
$$

- **原始转写:** `k2-j`
- **英文上下文:** intervals, denoting the interval from k2-jto (k+1)2-j
- **转写说明:** clean mathematical typography

### F18. mathematical-expression · PDF p.874 · `high`

$$
P_{j}(f )
$$

- **原始转写:** `Pj(f)`
- **英文上下文:** function Pj(f) by setting its value on Ij,k to be the aver-
- **转写说明:** clean mathematical typography

### F19. mathematical-expression · PDF p.874 · `high`

$$
P_{3}(f )
$$

- **原始转写:** `P3(f)`
- **英文上下文:** ure 6, which shows the step function P3(f) for a func-
- **转写说明:** clean mathematical typography

### F20. mathematical-expression · PDF p.874 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
f in L_{p}.)
```

- **原始转写:** `f in Lp.)`
- **英文上下文:** p < ∞and f belongs to the function space [III.29] ever a long stretch of Z zeros is encountered, it can be replaced by the statement “insert Z zeros now,” Each approximation Pj(f) of f can be computed eas-
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F21. mathematical-expression · PDF p.874 · `high`

$$
L_{p}, \text{then} P_{j}(f )
$$

- **原始转写:** `Lp, then Pj(f)`
- **英文上下文:** p < ∞and f belongs to the function space [III.29] ever a long stretch of Z zeros is encountered, it can be replaced by the statement “insert Z zeros now,” Each approximation Pj(f) of f can be computed eas-
- **转写说明:** clean mathematical typography

### F22. mathematical-expression · PDF p.874 · `high`

$$
P_{j + 1} (f )
$$

- **原始转写:** `Pj+1(f)`
- **英文上下文:** ily from the approximation Pj+1(f) at the next-finer
- **转写说明:** clean mathematical typography

### F23. mathematical-expression · PDF p.874 · `high`

$$
I_{j + 1, 2 k}
$$

- **原始转写:** `Ij+1,2k`
- **英文上下文:** the two intervals Ij+1,2k and Ij+1,2k+1 gives the value
- **转写说明:** clean mathematical typography

### F24. mathematical-expression · PDF p.874 · `high`

$$
I_{j + 1, 2 k + 1}
$$

- **原始转写:** `Ij+1,2k+1`
- **英文上下文:** the two intervals Ij+1,2k and Ij+1,2k+1 gives the value
- **转写说明:** clean mathematical typography

### F25. mathematical-expression · PDF p.874 · `high`

$$
I_{j + 1,l}
$$

- **原始转写:** `Ij+1,l`
- **英文上下文:** tion, with constant levels on the Ij+1,l, that takes on
- **转写说明:** clean mathematical typography

### F26. mathematical-expression · PDF p.874 · `high`

$$
(I_{j + 1, 2 k}, I_{j + 1, 2 k + 1} ).
$$

- **原始转写:** `(Ij+1,2k, Ij+1,2k+1).`
- **英文上下文:** exactly opposite values on each pair (Ij+1,2k, Ij+1,2k+1).
- **转写说明:** clean mathematical typography


## 定理、命题与理论陈述

本条目未检测到显式定理性陈述。

## 数学概念清单

- **compressions — compressions** · PDF p.871
- **pixels — pixels** · PDF p.871
- **picture elements — picture elements** · PDF p.871
- **their — their** · PDF p.873
- **extra — extra** · PDF p.873
- **this — this** · PDF p.873
- **之前 — before** · PDF p.873
- **last — last** · PDF p.874
- **first — first** · PDF p.874
- **whole — whole** · PDF p.874
- **step 函数 — step functions** · PDF p.874
- **许多 — many** · PDF p.874
- **wavelet decom — wavelet decom-** · PDF p.874
- **position — position** · PDF p.874

## 展开的原书交叉引用

本条目没有检测到显式方括号交叉引用。

## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
