---
id: section-concept-simplex-algorithm-2-how-the-algorithm-works-e07110a
lang: cn
name: 算法如何工作
name_other: How the Algorithm Works
name_cn: 算法如何工作
name_en: How the Algorithm Works
kind: section
kind_label: 原文章节
branch: computation
branch_name: 计算、算法与数值
summary: 本节围绕“算法如何工作”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“单纯形算法”以及计算、算法与数值知识体系中的位置。
summary_cn: 本节围绕“算法如何工作”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“单纯形算法”以及计算、算法与数值知识体系中的位置。
summary_en: Within “The Simplex Algorithm,” this section focuses on computation, algorithms, efficiency, or constructive procedures
  for “How the Algorithm Works.” It is indexed as part of Computation, Algorithms & Numerics and connected to the source hierarchy
  and every explicit cross-reference detected in the book.
intuition: ''
objects:
- tableau
- pivot
- Hirsch con
- jecture
- coefficient 1 3
key_ideas: []
questions:
- 问题是否可计算？
- 算法需要多少时间和空间？
- 近似误差是否稳定？
section: III.84 §2
book_page: 289
book_page_end: 289
pdf_page: 312
pdf_page_end: 312
author: Richard Weber
status: null
status_cn: null
status_en: null
level: 3
value: 2.45
color: '#8b5cf6'
keywords:
- 算法如何工作
- How the Algorithm Works
- III.84 §2
- 单纯形算法
- The Simplex Algorithm
- tableau
- pivot
- Hirsch con
- jecture
- coefficient 1 3
source_synopsis_en: ''
outline: []
parent: concept-simplex-algorithm
parent_article: concept-simplex-algorithm
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: 6df7054681090a96f14b9b894745d24886e083ba542a6aea2afb648127e8b55e
source_character_count: 3001
content_path: cn/computation/section-concept-simplex-algorithm-2-how-the-algorithm-works-e07110a.md
relations:
- target: concept-simplex-algorithm
  type: belongs_to
  label: 归属
  note: “算法如何工作”是“单纯形算法”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
math_content_version: 0.5.0
source_catalog_id: section-concept-simplex-algorithm-2-how-the-algorithm-works-e07110a
definition_count: 3
theory_statement_count: 3
formula_count: 16
concept_marker_count: 5
expanded_reference_count: 0
formula_confidence:
  high: 14
  medium: 1
  low: 1
---

# 算法如何工作

> English: **How the Algorithm Works**

## 概览

本节围绕“算法如何工作”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“单纯形算法”以及计算、算法与数值知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**计算、算法与数值**
- 原书位置：**III.84 §2**
- 书中页码：**289**
- PDF 页码：**312**
- 作者：**Richard Weber**
- 所属文章：**单纯形算法** / Simplex Algorithm

## 核心问题

- 问题是否可计算？
- 算法需要多少时间和空间？
- 近似误差是否稳定？

## 直接联系

- **归属** → **单纯形算法**：“算法如何工作”是“单纯形算法”之下的原文章节节点。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# How the Algorithm Works：完整数学理论卡

> English: **How the Algorithm Works**

## 来源与覆盖

- **原书位置:** III.84 §2
- **数学分支:** computation
- **定义陈述:** 3
- **理论陈述:** 3
- **公式:** 16
- **概念标记:** 5
- **显式引用:** 0

## 严谨定义与定义性陈述

### D1. Definition 1

- **英文术语:** Definition 1
- **证据位置:** PDF p.312; confidence `medium`

**中文结构化表述：** “”的严格含义由下列英文陈述给出。

**原文严谨表述：**

> George Dantzig invented the simplex algorithm in 1947 as a means of solving the Air Force’s diet problem mentioned at the start.

### D2. Definition 2

- **英文术语:** Definition 2
- **证据位置:** PDF p.312; confidence `medium`

**中文结构化表述：** “”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> The word “program” was not yet used to mean computer code, but was a military term for a logistic plan or schedule.

### D3. coefficient 1 3

- **英文术语:** coefficient 1 3
- **证据位置:** PDF p.312; confidence `high`

**中文结构化表述：** 原文将该对象命名为“coefficient 1 3”；严格条件见英文陈述。

**原文严谨表述：**

> The coefficient 1 3 is called a “shadow price,” because it is what we should be willing to pay per unit increase in b 1.


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. equation-or-identity · PDF p.312 · `high`

$$
x_{1} = 2 +\frac{1}{3}x_{3} -^{2}
$$

- **原始转写:** `x1 = 2 +13x3 -2`
- **英文上下文:** x2 = 1 +1 2x1 -1 2x3, 3x4,
- **转写说明:** clean mathematical typography

### F2. equation-or-identity · PDF p.312 · `high`

$$
x_{2} = 1 +\frac{1}{2}x_{1} -^{1}
$$

- **原始转写:** `x2 = 1 +12x1 -1`
- **英文上下文:** Dictionary 2 Dictionary 3 x1 = 2 +1 3x3 -2
- **转写说明:** clean mathematical typography

### F3. equation-or-identity · PDF p.312 · `high`

$$
x_{4} = 3 -\frac{3}{2}x_{1} + 1
$$

- **原始转写:** `x4 = 3 -32x1 + 1`
- **英文上下文:** 2x3, 3x4, x2 = 2 -1 3x3 -1
- **转写说明:** clean mathematical typography

### F4. equation-or-identity · PDF p.312 · `high`

$$
x_{2} = 2 -\frac{1}{3}x_{3} -^{1}
$$

- **原始转写:** `x2 = 2 -13x3 -1`
- **英文上下文:** x4 = 3 -3 2x1 + 1 2x3, 3x4,
- **转写说明:** clean mathematical typography

### F5. equation-or-identity · PDF p.312 · `high`

$$
x_{5} = 6 -\frac{3}{2}x_{1} -^{1}
$$

- **原始转写:** `x5 = 6 -32x1 -1`
- **英文上下文:** 2x3, 3x4, x5 = 3 -x3 + x4,
- **转写说明:** clean mathematical typography

### F6. equation-or-identity · PDF p.312 · `high`

$$
c_{T}xx_{5} = = 3 6 - -x\frac{1}{3}_{3}x +_{3} - x_{4 4},
$$

- **原始转写:** `cTxx5 = = 3 6 - -x133x +3 - x44,`
- **英文上下文:** x5 = 6 -3 2x1 -1 3x4. 3ϵ1 + 4
- **转写说明:** clean mathematical typography

### F7. equation-or-identity · PDF p.312 · `high`

$$
c^{T}x = 2 + 2x_{1} -x_{3}.
$$

- **原始转写:** `cTx = 2 + 2x1 -x3.`
- **英文上下文:** tioned at the start. The word “program” was not yet used to mean computer code, but was a military term for a logistic plan or schedule. The fundamental fact on which the algorithm relies is that if an LP has a bounded
- **转写说明:** clean mathematical typography

### F8. mathematical-expression · PDF p.312 · `medium`

$$
(2, 2, 0, 0, 3)
$$

- **原始转写:** `(2, 2, 0, 0, 3)`
- **英文上下文:** solution (2, 2, 0, 0, 3), which is vertex C. Once more, we
- **转写说明:** fragment, residual prose, or long multi-line expression

### F9. inequality · PDF p.312 · `high`

$$
x_{3}, x_{4} \ge 0,
$$

- **原始转写:** `x3, x4 ⩾0,`
- **英文上下文:** algorithm now stops because, as we require x3, x4 ⩾0,
- **转写说明:** clean mathematical typography

### F10. mathematical-expression · PDF p.312 · `high`

$$
(ϵ_{1}, ϵ_{2}, ϵ_{3})
$$

- **原始转写:** `(ϵ1, ϵ2, ϵ3)`
- **英文上下文:** (ϵ1, ϵ2, ϵ3), then the maximum value of cTx will change
- **转写说明:** clean mathematical typography

### F11. definition · PDF p.312 · `high`

$$
ϵ_{3 1} + 4
$$

- **原始转写:** `3ϵ1 + 4`
- **英文上下文:** 3x3 -4 3x4. 3ϵ2. The coefficient 1 3is called a “shadow
- **转写说明:** clean mathematical typography

### F12. equation-or-identity · PDF p.312 · `high`

$$
x = (x_{1}, x_{2}, x_{3}, x_{4}, x_{5}) = (0, 0, 2, 4, 5)
$$

- **原始转写:** `x = (x1, x2, x3, x4, x5) = (0, 0, 2, 4, 5)`
- **英文上下文:** Now that we have an overview, let us look at the details. Suppose that at step 0 we pick the BFS of In running the simplex algorithm the serious work ing to vertex O. At step 1 we wish to know whether
- **转写说明:** clean mathematical typography

### F13. matrix · PDF p.312 · `high`

$$
c_{T}xxxx\frac{3}{4}_{5} = = = = 2 4 5 x + - -_{1} + xx2 2x\frac{1}{1} - -x_{1} +_{2}.2x xx^{2},_{2}^{2},,
$$

- **原始转写:** `cTxxxx345 = = = = 2 4 5 x + - -1 + xx2 2x11 - -x1 +2.2x xx2,22,,`
- **英文上下文:** the matrix A, such as the fact that most of its entries are zero. The dictionary data is often held in a so-called able that is to be increased from 0. Starting at O, and depending on which of x1 and x2 we choose as the first
- **转写说明:** clean mathematical typography

### F14. equation-or-identity · PDF p.312 · `high`

$$
x_{3} = 0
$$

- **原始转写:** `x3 = 0`
- **英文上下文:** we cannot increase x2 beyond 1, at which point x3 = 0
- **转写说明:** clean mathematical typography

### F15. equation-or-identity · PDF p.312 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
x_{4} = 3, x_{5} =
```

- **原始转写:** `x4 = 3, x5 =`
- **英文上下文:** and x4 = 3, x5 = 6. Increasing x2 as much as pos-
- **转写说明:** expression appears truncated

### F16. equation-or-identity · PDF p.312 · `high`

$$
x = (0, 1, 0, 3, 6)
$$

- **原始转写:** `x = (0, 1, 0, 3, 6)`
- **英文上下文:** x = (0, 1, 0, 3, 6), which is vertex B. Now we are ready
- **转写说明:** clean mathematical typography


## 定理、命题与理论陈述

### T1. 理论陈述 · PDF p.312 · `medium`

**中文导读：** 这是“How the Algorithm Works”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> The last equation in the dictionary shows that we can increase the value of c T x by increasing either x 1 or x 2 from 0.

### T2. 理论陈述 · PDF p.312 · `medium`

**中文导读：** 这是“How the Algorithm Works”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> This shows that c T x can be increased by increasing x 1 from 0, but that x 1 can increase no further than 2 because at that point x 4 = 0.

### T3. 理论陈述 · PDF p.312 · `medium`

**中文导读：** 这是“How the Algorithm Works”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> The algorithm now stops because, as we require x 3, x 4 ⩾ 0, the bottom line of dictionary 3 proves that c T x ⩽ 6 for all feasible x.


## 数学概念清单

- **tableau — tableau** · PDF p.312
- **pivot — pivot** · PDF p.312
- **Hirsch con — Hirsch con-** · PDF p.312
- **jecture — jecture** · PDF p.312
- **coefficient 1 3 — coefficient 1 3** · PDF p.312

## 展开的原书交叉引用

本条目没有检测到显式方括号交叉引用。

## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
