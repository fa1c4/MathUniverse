---
id: section-article-i-3-some-fundamental-mathematical-definitions-5-6-holomorphic-functions-bc85223
lang: cn
name: 全纯函数
name_other: Holomorphic Functions
name_cn: 全纯函数
name_en: Holomorphic Functions
kind: section
kind_label: 原文章节
branch: analysis
branch_name: 分析
summary: 本节围绕“全纯函数”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“若干基础数学定义”以及分析知识体系中的位置。
summary_cn: 本节围绕“全纯函数”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“若干基础数学定义”以及分析知识体系中的位置。
summary_en: Within “Some Fundamental Mathematical Definitions,” this section develops the topic's definitions, questions,
  examples, and conceptual relationships for “Holomorphic Functions.” It is indexed as part of Analysis and connected to the
  source hierarchy and every explicit cross-reference detected in the book.
intuition: ''
objects:
- com
- plex 分析
- holomorphic
- lin
- ear 近似
- path
- 积分
- simply connected domain
- 拓扑
- Taylor
- expansion
- 解析 continua
- tion
key_ideas: []
questions:
- 极限是否存在？
- 误差能否被控制？
- 函数或算子的谱揭示什么？
section: I.3 §5.6
book_page: 37
book_page_end: 38
pdf_page: 60
pdf_page_end: 61
author: null
status: null
status_cn: null
status_en: null
level: 4
value: 1.9200000000000002
color: '#fb7185'
keywords:
- 全纯函数
- Holomorphic Functions
- I.3 §5.6
- 若干基础数学定义
- Some Fundamental Mathematical Definitions
- com
- plex 分析
- holomorphic
- lin
- ear 近似
- path
- 积分
- simply connected domain
- 拓扑
- Taylor
- expansion
- 解析 continua
- tion
source_synopsis_en: ''
outline: []
parent: section-article-i-3-some-fundamental-mathematical-definitions-5-basic-concepts-of-mathematical-analysis-c06d5d0
parent_article: overview-fundamental-definitions
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: e7309324837b7c9f7ee70470967b74aaade86aed600f1744f8f4cd5254e94b91
source_character_count: 7973
content_path: cn/analysis/section-article-i-3-some-fundamental-mathematical-definitions-5-6-holomorphic-functions-bc85223.md
relations:
- target: section-article-i-3-some-fundamental-mathematical-definitions-5-basic-concepts-of-mathematical-analysis-c06d5d0
  type: belongs_to
  label: 归属
  note: “全纯函数”是“数学分析的基本概念”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: field-algebraic-topology
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“全纯函数”显式引用“代数拓扑（IV.6）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 61
  count: 1
  evidence_en:
  - see section 6.4 of this article and algebraic topology [IV.6]. A very surprising fact, which can be deduced from
- target: section-field-analytic-number-theory-3-the-analysis-in-analytic-number-theory-2e2ebee
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“全纯函数”显式引用“The “Analysis” in Analytic Number Theory（IV.2 §3）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 61
  count: 1
  evidence_en:
  - tent with the ones that you have just specified. This is how the famous riemann zeta function [IV.2 §3] is conventionally
    defined.
- target: concept-topological-spaces
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“全纯函数”显式引用“拓扑空间（III.90）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 61
  count: 1
  evidence_en:
  - simply connected domain , which means an open set [III.90] with no holes in it. If there are holes, then two path integrals
    may differ if the paths go around
math_content_version: 0.5.0
source_catalog_id: section-article-i-3-some-fundamental-mathematical-definitions-5-6-holomorphic-functions-bc85223
definition_count: 7
theory_statement_count: 8
formula_count: 25
concept_marker_count: 13
expanded_reference_count: 3
formula_confidence:
  medium: 5
  low: 2
  high: 18
---

# 全纯函数

> English: **Holomorphic Functions**

## 概览

本节围绕“全纯函数”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“若干基础数学定义”以及分析知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**分析**
- 原书位置：**I.3 §5.6**
- 书中页码：**37**
- PDF 页码：**60**
- 所属文章：**若干基础数学定义** / Some Fundamental Mathematical Definitions

## 核心问题

- 极限是否存在？
- 误差能否被控制？
- 函数或算子的谱揭示什么？

## 直接联系

- **归属** → **数学分析的基本概念**：“全纯函数”是“数学分析的基本概念”之下的原文章节节点。
- **书内交叉引用** → **代数拓扑**：原书在“全纯函数”中显式指向“代数拓扑”（聚合 1 次）。
- **书内交叉引用** → **解析数论中的“分析”**：原书在“全纯函数”中显式指向“解析数论中的“分析””（聚合 1 次）。
- **书内交叉引用** → **拓扑空间**：原书在“全纯函数”中显式指向“拓扑空间”（聚合 1 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# Holomorphic Functions：完整数学理论卡

> English: **Holomorphic Functions**

## 来源与覆盖

- **原书位置:** I.3 §5.6
- **数学分支:** analysis
- **定义陈述:** 7
- **理论陈述:** 8
- **公式:** 25
- **概念标记:** 13
- **显式引用:** 3

## 严谨定义与定义性陈述

### D1. holomorphic

- **英文术语:** holomorphic
- **证据位置:** PDF p.60-61; confidence `medium`

**中文结构化表述：** “holomorphic”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> Functions of this kind are called holomorphic.

### D2. tion

- **英文术语:** tion
- **证据位置:** PDF p.60-61; confidence `high`

**中文结构化表述：** “tion”按英文陈述中的等式、集合或公理条件定义。

**原文严谨表述：**

> At first, there seems to be nothing special about such functions, since the definition of a derivative in this context is no different from the definition for functions of a real variable: if f is a function then the derivative f ′ (z) at a complex number z is defined to be the limit as h tends to zero of (f(z + h) - f(z))/h.

### D3. ear 近似

- **英文术语:** ear approximation
- **证据位置:** PDF p.60-61; confidence `medium`

**中文结构化表述：** “ear 近似”的严格含义由下列英文陈述给出。

**原文严谨表述：**

> Recall from that section that differentiation means linear approximation.

### D4. tion

- **英文术语:** tion
- **证据位置:** PDF p.60-61; confidence `medium`

**中文结构化表述：** “tion”的严格含义由下列英文陈述给出。

**原文严谨表述：**

> In the case of a complex function, this means that we would like to approximate it by functions of the form g(w) = λw + μ, where λ and μ are complex numbers.

### D5. tion

- **英文术语:** tion
- **证据位置:** PDF p.60-61; confidence `medium`

**中文结构化表述：** “tion”的严格含义由下列英文陈述给出。

**原文严谨表述：**

> This means that many transformations of the plane that we would ordinarily consider to be linear, such as reflections, shears, or stretches, are ruled out.

### D6. simply connected domain

- **英文术语:** simply connected domain
- **证据位置:** PDF p.60-61; confidence `high`

**中文结构化表述：** “simply connected domain”的严格含义由下列英文陈述给出。

**原文严谨表述：**

> It is not necessary for the function f to be defined on the whole of C for Cauchy’s theorem to be valid: everything remains true if we restrict attention to a simply connected domain, which means an open set [III.90] with no holes in it.

### D7. expansion

- **英文术语:** expansion
- **证据位置:** PDF p.60-61; confidence `high`

**中文结构化表述：** 原文将该对象命名为“expansion”；严格条件见英文陈述。

**原文严谨表述：**

> This is called the Taylor expansion of f.


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. mathematical-expression · PDF p.60 · `medium`

$$
\partial u\partial v\partial x\partial x \partial y\partial y\partial u\partial v
$$

- **原始转写:** `∂u∂v∂x∂x∂y∂y∂u∂v`
- **英文上下文:** ⎞ ⎛ -b a), from which we deduce that ∂x= ∂v
- **转写说明:** fragment, residual prose, or long multi-line expression

### F2. mathematical-expression · PDF p.60 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
)_{- b a}
```

- **原始转写:** `-b a)`
- **英文上下文:** -b a), from which we deduce that
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F3. equation-or-identity · PDF p.60 · `high`

$$
\partial x= \partial v
$$

- **原始转写:** `∂x= ∂v`
- **英文上下文:** ∂y -b a), from which we deduce that ∂y= -∂v ∂u
- **转写说明:** clean mathematical typography

### F4. equation-or-identity · PDF p.60 · `high`

$$
\partial y= -\partial v
$$

- **原始转写:** `∂y= -∂v`
- **英文上下文:** -b a), from which we deduce that ∂x= ∂v ∂u
- **转写说明:** clean mathematical typography

### F5. mathematical-expression · PDF p.60 · `medium`

$$
\partial x.
$$

- **原始转写:** `∂x.`
- **英文上下文:** ∂u and ∂y ∂2u
- **转写说明:** fragment, residual prose, or long multi-line expression

### F6. equation-or-identity · PDF p.60 · `high`

$$
\partial ^{2}v \partial y\partial x\partial ^{2}v = 0.
$$

- **原始转写:** `∂2v∂y∂x∂2v= 0.`
- **英文上下文:** ∂2u ∂x2 + ∂2u ∂x∂y- ∂y2 =
- **转写说明:** clean mathematical typography

### F7. mathematical-expression · PDF p.60 · `high`

$$
\partial \partial x^{2}u_{2} + \partial ^{2}u
$$

- **原始转写:** `∂∂x2u2 + ∂2u`
- **英文上下文:** ∂x. ∂y ∂2v
- **转写说明:** clean mathematical typography

### F8. mathematical-expression · PDF p.60 · `medium`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
\partial x\partial y-
```

- **原始转写:** `∂x∂y-`
- **英文上下文:** ∂2v ∂y∂x= 0. ∂y2 =
- **转写说明:** fragment, residual prose, or long multi-line expression

### F9. equation-or-identity · PDF p.60 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
\partial y2 =
```

- **原始转写:** `∂y2 =`
- **英文上下文:** ∂y∂x= 0. ∂x∂y-
- **转写说明:** expression appears truncated

### F10. definition · PDF p.60 · `high`

$$
f^{\\text{prime}}(z)
$$

- **原始转写:** `f′(z)`
- **英文上下文:** f′(z) at a complex number z is defined to be the limit
- **转写说明:** clean mathematical typography

### F11. definition · PDF p.60 · `high`

$$
(f(z + h) -f(z))/h
$$

- **原始转写:** `(f(z + h) -f(z))/h`
- **英文上下文:** f′(z) at a complex number z is defined to be the limit tiability and that we should expect holomorphic functions to have interesting properties. For the remainder we look at this definition in a slightly different way (one
- **转写说明:** clean mathematical typography

### F12. inequality · PDF p.61 · `high`

$$
f \text{where} f(x) = 0 when x < 0 \text{and} f (x) = x^{2}
$$

- **原始转写:** `f where f(x) = 0 when x < 0 and f (x) = x2`
- **英文上下文:** Introduction real-valued functions: consider, for example, the funcwhen x ⩾0.) It follows that f′is holomorphic, so it too can be differentiated twice. Continuing, one finds
- **转写说明:** clean mathematical typography

### F13. equation-or-identity · PDF p.61 · `high`

$$
z_{0}, z_{1},..., z_{n} with z_{0} = u \text{and} z_{n} = w
$$

- **原始转写:** `z0, z1,..., zn with z0 = u and zn = w`
- **英文上下文:** method is as follows. Let w be another complex number and let us try to work out F(w). We take a sequence all small. We can then approximate F(zi+1) -F(zi) by (zi+1 -zi)f(zi). It follows that F(w) -F(u), which
- **转写说明:** clean mathematical typography

### F14. mathematical-expression · PDF p.61 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
|z_{1} -z_{0}|, |z_{2} -z_{1}|, . . . , |z_{n} -z_{n - 1} |
```

- **原始转写:** `|z1 -z0|, |z2 -z1|,..., |zn -zn-1|`
- **英文上下文:** method is as follows. Let w be another complex number and let us try to work out F(w). We take a sequence all small. We can then approximate F(zi+1) -F(zi) by (zi+1 -zi)f(zi). It follows that F(w) -F(u), which
- **转写说明:** clean mathematical typography

### F15. mathematical-expression · PDF p.61 · `high`

$$
F(z_{i + 1} ) -F(z_{i})
$$

- **原始转写:** `F(zi+1) -F(zi)`
- **英文上下文:** all small. We can then approximate F(zi+1) -F(zi) by
- **转写说明:** clean mathematical typography

### F16. mathematical-expression · PDF p.61 · `medium`

$$
F(w) -F(u)
$$

- **原始转写:** `F(w) -F(u)`
- **英文上下文:** with the differences |z1 -z0|, |z2 -z1|,..., |zn -zn-1| all small. We can then approximate F(zi+1) -F(zi) by equals F(zn) -F(z0), is approximated by the sum of all the (zi+1 -zi)f(zi). (Since we have added together
- **转写说明:** fragment, residual prose, or long multi-line expression

### F17. mathematical-expression · PDF p.61 · `high`

$$
(z_{i + 1} -z_{i})f(z_{i})
$$

- **原始转写:** `(zi+1 -zi)f(zi)`
- **英文上下文:** with the differences |z1 -z0|, |z2 -z1|,..., |zn -zn-1| all small. We can then approximate F(zi+1) -F(zi) by equals F(zn) -F(z0), is approximated by the sum of all the (zi+1 -zi)f(zi). (Since we have added together
- **转写说明:** clean mathematical typography

### F18. mathematical-expression · PDF p.61 · `high`

$$
F(z_{n}) -F(z_{0})
$$

- **原始转写:** `F(zn) -F(z0)`
- **英文上下文:** equals F(zn) -F(z0), is approximated by the sum of
- **转写说明:** clean mathematical typography

### F19. limit · PDF p.61 · `high`

$$
\delta z = z_{i + 1} -z_{i}
$$

- **原始转写:** `δz = zi+1 -zi`
- **英文上下文:** steps of δz = zi+1 -zi. In the limit as n goes to infinity
- **转写说明:** clean mathematical typography

### F20. definition · PDF p.61 · `high`

$$
f(z) =_{n = 0} a_{n}(z -w)^{n},
$$

- **原始转写:** `f(z) =n=0an(z -w)n,`
- **英文上下文:** ∞ \sum valid everywhere in that disk. This is called the Taylor expansion of f.
- **转写说明:** clean mathematical typography

### F21. limit · PDF p.61 · `high`

$$
f(z)_{P} dz.
$$

- **原始转写:** `Pf(z) dz.`
- **英文上下文:** steps of δz = zi+1 -zi. In the limit as n goes to infinity and the steps δz go to zero we obtain a so-called path integral, which is denoted The above argument has the consequence that if the
- **转写说明:** clean mathematical typography

### F22. mathematical-expression · PDF p.61 · `high`

$$
f(z)_{P 1} dz
$$

- **原始转写:** `P1f(z) dz`
- **英文上下文:** Pf(z) dz is zero. Equivalently, if two paths P1 and P2 have the same starting point u and the same endpoint w, then the path integrals P2f(z) dz are the same, since they both give the
- **转写说明:** clean mathematical typography

### F23. mathematical-expression · PDF p.61 · `high`

$$
f(z)_{P 2}
$$

- **原始转写:** `P2f(z)`
- **英文上下文:** P2f(z) dz are the same, since they both give the
- **转写说明:** clean mathematical typography

### F24. mathematical-expression · PDF p.61 · `medium`

$$
F(w) -F(u).
$$

- **原始转写:** `F(w) -F(u).`
- **英文上下文:** P2f(z) dz are the same, since they both give the and Of course, in order to establish this, we made the big assumption that f was the derivative of a function
- **转写说明:** fragment, residual prose, or long multi-line expression

### F25. inequality · PDF p.61 · `high`

$$
|f (z)| \le C
$$

- **原始转写:** `|f (z)| ⩽C`
- **英文上下文:** is, if there is some constant C such that |f (z)| ⩽C
- **转写说明:** clean mathematical typography


## 定理、命题与理论陈述

### T1. 理论陈述 · PDF p.60-61 · `medium`

**中文导读：** 这是“Holomorphic Functions”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> A similar argument shows that v does as well.

### T2. 定理 · PDF p.60-61 · `high`

**中文导读：** 这是“Holomorphic Functions”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> The first is related to the fundamental theorem of calculus (discussed in the previous subsection).

### T3. 定理 · PDF p.60-61 · `high`

**中文导读：** 这是“Holomorphic Functions”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Cauchy’s theorem says that the same conclusion is true if f is holomorphic.

### T4. 定理 · PDF p.60-61 · `high`

**中文导读：** 这是“Holomorphic Functions”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> It is not necessary for the function f to be defined on the whole of C for Cauchy’s theorem to be valid: everything remains true if we restrict attention to a simply connected domain, which means an open set [III.90] with no holes in it.

### T5. 定理 · PDF p.60-61 · `high`

**中文导读：** 这是“Holomorphic Functions”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> A very surprising fact, which can be deduced from Cauchy’s theorem, is that if f is holomorphic then it can be differentiated twice.

### T6. 公式性陈述 · PDF p.60-61 · `medium`

**中文导读：** 这是“Holomorphic Functions”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> That is, if f is defined and differentiable everywhere on an open disk of radius R about w, then it will be given by a formula of the form ∞ ∑ a n (z - w) n, f(z) = n = 0 valid everywhere in that disk.

### T7. 定理 · PDF p.60-61 · `high`

**中文导读：** 这是“Holomorphic Functions”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Finally, we mention a theorem of liouville [VI.39], which states that if f is a holomorphic function defined on the whole complex plane, and if f is bounded (that is, if there is some constant C such that | f (z) | ⩽ C for every complex number z), then f must be constant.

### T8. 定理 · PDF p.60-61 · `high`

**中文导读：** 这是“Holomorphic Functions”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> (However, if you use the power series to define an extension of the function sin (x) to the complex plane, then the function you obtain is unbounded, as Liouville’s theorem predicts.) What Is Geometry?


## 数学概念清单

- **com — com-** · PDF p.60
- **plex 分析 — plex analysis** · PDF p.60
- **holomorphic — holomorphic** · PDF p.60
- **lin — lin-** · PDF p.60
- **ear 近似 — ear approximation** · PDF p.60
- **path — path** · PDF p.61
- **积分 — integral** · PDF p.61
- **simply connected domain — simply connected domain** · PDF p.61
- **拓扑 — topology** · PDF p.61
- **Taylor — Taylor** · PDF p.61
- **expansion — expansion** · PDF p.61
- **解析 continua — analytic continua-** · PDF p.61
- **tion — tion** · PDF p.61

## 展开的原书交叉引用

### R1. 拓扑空间 (III.90)

- **对应英文:** Topological Spaces
- **图谱节点:** `concept-topological-spaces`
- **出现次数:** 1
- **证据 PDF 页:** 61
> 原文在 PDF 第 61 页显式引用“拓扑空间（III.90）”。

### R2. The “Analysis” in Analytic Number Theory (IV.2 §3)

- **对应英文:** The “Analysis” in Analytic Number Theory
- **图谱节点:** `section-field-analytic-number-theory-3-the-analysis-in-analytic-number-theory-2e2ebee`
- **出现次数:** 1
- **证据 PDF 页:** 61
> 原文在 PDF 第 61 页显式引用“The “Analysis” in Analytic Number Theory（IV.2 §3）”。

### R3. 代数拓扑 (IV.6)

- **对应英文:** Algebraic Topology
- **图谱节点:** `field-algebraic-topology`
- **出现次数:** 1
- **证据 PDF 页:** 61
> 原文在 PDF 第 61 页显式引用“代数拓扑（IV.6）”。


## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
