---
id: section-field-arithmetic-geometry-3-3-schemes-f1487ae
lang: cn
name: 概形
name_other: Schemes
name_cn: 概形
name_en: Schemes
kind: section
kind_label: 原文章节
branch: number-theory
branch_name: 数论
summary: 本节围绕“概形”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“算术几何”以及数论知识体系中的位置。
summary_cn: 本节围绕“概形”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“算术几何”以及数论知识体系中的位置。
summary_en: Within “Arithmetic Geometry,” this section develops the topic's definitions, questions, examples, and conceptual
  relationships for “Schemes.” It is indexed as part of Number Theory and connected to the source hierarchy and every explicit
  cross-reference detected in the book.
intuition: ''
objects:
- 概形
- affine
- elements
- 函数
- evaluation homomorphism
- 在
- prime
- 所有
- scheme associ
- ated
- any
- 是
- 非
key_ideas: []
questions:
- 整数解是否存在？
- 素数如何分布？
- 局部信息能否决定整体解？
section: IV.5 §3.3
book_page: 377
book_page_end: 379
pdf_page: 400
pdf_page_end: 402
author: Jordan S. Ellenberg
status: null
status_cn: null
status_en: null
level: 4
value: 1.9200000000000002
color: '#facc15'
keywords:
- 概形
- Schemes
- IV.5 §3.3
- 算术几何
- Arithmetic Geometry
- affine
- elements
- 函数
- evaluation homomorphism
- 在
- prime
- 所有
- scheme associ
- ated
- any
- 是
- 非
source_synopsis_en: ''
outline: []
parent: section-field-arithmetic-geometry-3-from-varieties-to-rings-to-schemes-b75024c
parent_article: field-arithmetic-geometry
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: b0f78161fcaaf8e85bb9cdf292699fbebc63226212c0a528a5e2ddd8f0202d99
source_character_count: 6819
content_path: cn/number-theory/section-field-arithmetic-geometry-3-3-schemes-f1487ae.md
relations:
- target: section-field-arithmetic-geometry-3-from-varieties-to-rings-to-schemes-b75024c
  type: belongs_to
  label: 归属
  note: “概形”是“从簇到环再到概形”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: concept-schemes
  type: explains
  label: 解释
  note: 原文章节“概形”直接解释或展开知识节点“概形”。
  directed: true
  weight: 0.78
  hidden: false
  layer: source-alignment
math_content_version: 0.5.0
source_catalog_id: section-field-arithmetic-geometry-3-3-schemes-f1487ae
definition_count: 7
theory_statement_count: 2
formula_count: 10
concept_marker_count: 13
expanded_reference_count: 0
formula_confidence:
  high: 7
  low: 2
  medium: 1
---

# 概形

> English: **Schemes**

## 概览

本节围绕“概形”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“算术几何”以及数论知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**数论**
- 原书位置：**IV.5 §3.3**
- 书中页码：**377**
- PDF 页码：**400**
- 作者：**Jordan S. Ellenberg**
- 所属文章：**算术几何** / Arithmetic Geometry

## 核心问题

- 整数解是否存在？
- 素数如何分布？
- 局部信息能否决定整体解？

## 直接联系

- **归属** → **从簇到环再到概形**：“概形”是“从簇到环再到概形”之下的原文章节节点。
- **解释** → **概形**：原文章节“概形”直接解释或展开知识节点“概形”。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# 概形：完整数学理论卡

> English: **Schemes**

## 来源与覆盖

- **原书位置:** IV.5 §3.3
- **数学分支:** number-theory
- **定义陈述:** 7
- **理论陈述:** 2
- **公式:** 10
- **概念标记:** 13
- **显式引用:** 0

## 严谨定义与定义性陈述

### D1. 函数

- **英文术语:** functions
- **证据位置:** PDF p.400-402; confidence `medium`

**中文结构化表述：** “函数”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> Clearly we cannot mean by this the elements of the ring; for in the case R = Γ (X), the elements of R are functions on X, not points on X.

### D2. ated

- **英文术语:** ated with
- **证据位置:** PDF p.400-402; confidence `medium`

**中文结构化表述：** “ated”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> Branches of Mathematics Spec R, and it is Spec R that we call the scheme associated with R.

### D3. prime

- **英文术语:** prime
- **证据位置:** PDF p.400-402; confidence `high`

**中文结构化表述：** “prime”按英文陈述中的等式、集合或公理条件定义。

**原文严谨表述：**

> (More precisely, Spec R is defined to be a “locally ringed topological space” whose points are the prime ideals of R, but we will not need the full power of this definition for our discussion here.) We are now in a position to elucidate our claim, made in the first section, that a scheme incorporates into one package Diophantine problems over many different rings.

### D4. 在

- **英文术语:** at
- **证据位置:** PDF p.400-402; confidence `medium`

**中文结构化表述：** “在”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> This behavior is what we have in mind when we say that the ring R “packages” information about Diophantine equations over different rings.

### D5. 概形

- **英文术语:** schemes
- **证据位置:** PDF p.400-402; confidence `high`

**中文结构化表述：** “概形”的严格含义由下列英文陈述给出。

**原文严谨表述：**

> It turns out, just as one might hope, that every interesting geometric property of varieties can be computed by means of the coordinate ring, which means it can be defined not only for varieties but also for general schemes.

### D6. 在

- **英文术语:** at
- **证据位置:** PDF p.400-402; confidence `medium`

**中文结构化表述：** 在 的充要条件为：Γ (X) is an integral domain。

**原文严谨表述：**

> We have already seen, for instance, that a variety X is irreducible if and only if Γ (X) is an integral domain.

### D7. 在

- **英文术语:** at
- **证据位置:** PDF p.400-402; confidence `medium`

**中文结构化表述：** 在 的充要条件为：R is an integral domain (or, more precisely, if the quotient of R by its nilradical is an integral domain)。

**原文严谨表述：**

> Thus, we say in general that a scheme Spec R is irreducible if and only if R is an integral domain (or, more precisely, if the quotient of R by its nilradical is an integral domain).


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. mathematical-expression · PDF p.401 · `high`

$$
\mathbb{Z}[x, y]/(x^{2}+y^{2}-1)
$$

- **原始转写:** `Z[x, y]/(x2+y2-1)`
- **英文上下文:** Z[x, y]/(x2+y2-1). We are going to catalog the homo-
- **转写说明:** clean mathematical typography

### F2. mathematical-expression · PDF p.401 · `high`

$$
f : R \to \mathbb{Z}
$$

- **原始转写:** `f : R →Z`
- **英文上下文:** morphisms f : R →Z. To specify f, I merely have to
- **转写说明:** clean mathematical typography

### F3. equation-or-identity · PDF p.401 · `high`

$$
x^{2} + y^{2} -1 = 0
$$

- **原始转写:** `x2+ y2-1 = 0`
- **英文上下文:** choose these values arbitrarily: since x2+ y2-1 = 0
- **转写说明:** clean mathematical typography

### F4. equation-or-identity · PDF p.401 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
f(x)^{2}+f(y)^{2}-1 =
```

- **原始转写:** `f(x)2+f(y)2-1 =`
- **英文上下文:** in R, it must be the case that f(x)2+f(y)2-1 = 0 in Z.
- **转写说明:** expression appears truncated

### F5. equation-or-identity · PDF p.401 · `high`

$$
x^{2} + y^{2} = 1.
$$

- **原始转写:** `x2+ y2= 1.`
- **英文上下文:** tion over Z to the Diophantine equation x2+ y2= 1.
- **转写说明:** clean mathematical typography

### F6. equation-or-identity · PDF p.401 · `high`

$$
R = Γ (X)
$$

- **原始转写:** `R = Γ (X)`
- **英文上下文:** the elements of the ring; for in the case R = Γ (X), the
- **转写说明:** clean mathematical typography

### F7. mathematical-expression · PDF p.401 · `high`

$$
f : R \to S
$$

- **原始转写:** `f : R →S`
- **英文上下文:** ring S, a homomorphism f : R →S yields a solution
- **转写说明:** clean mathematical typography

### F8. equation-or-identity · PDF p.401 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
x^{2} + y^{2} =
```

- **原始转写:** `x2+ y2=`
- **英文上下文:** over S to x2+ y2= 1, and vice versa. In summary,
- **转写说明:** expression appears truncated

### F9. equation-or-identity · PDF p.401 · `high`

$$
S to x^{2} + y^{2} = 1.
$$

- **原始转写:** `S to x2+ y2= 1.`
- **英文上下文:** for each S, there is a one-to-one correspondence between the set of ring homomorphisms from R to S, This behavior is what we have in mind when we say that the ring R “packages” information about Diophantine
- **转写说明:** clean mathematical typography

### F10. mathematical-expression · PDF p.402 · `medium`

$$
(1, 0)
$$

- **原始转写:** `(1, 0)`
- **英文上下文:** tangents at (1, 0), since the vertical line x = 1 should
- **转写说明:** fragment, residual prose, or long multi-line expression


## 定理、命题与理论陈述

### T1. 理论陈述 · PDF p.400-402 · `medium`

**中文导读：** 这是“概形”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> What is more, the same argument shows that, for any ring S, a homomorphism f : R → S yields a solution over S to x 2 + y 2 = 1, and vice versa.

### T2. 公式性陈述 · PDF p.400-402 · `medium`

**中文导读：** 这是“概形”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> At the point (0), the evaluation homomorphism is the identity map Z → Z; so the value of n at (0) is just n.


## 数学概念清单

- **概形 — schemes** · PDF p.401
- **affine — affine** · PDF p.401
- **elements — elements** · PDF p.401
- **函数 — functions** · PDF p.401
- **evaluation homomorphism — evaluation homomorphism** · PDF p.401
- **在 — at** · PDF p.401
- **prime — prime** · PDF p.401
- **所有 — all** · PDF p.401
- **scheme associ — scheme associ-** · PDF p.401
- **ated — ated with** · PDF p.401
- **any — any** · PDF p.401
- **是 — are** · PDF p.401
- **非 — not** · PDF p.402

## 展开的原书交叉引用

本条目没有检测到显式方括号交叉引用。

## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
