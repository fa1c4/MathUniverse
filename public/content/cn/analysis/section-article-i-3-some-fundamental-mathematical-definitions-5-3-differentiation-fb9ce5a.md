---
id: section-article-i-3-some-fundamental-mathematical-definitions-5-3-differentiation-fb9ce5a
lang: cn
name: 微分
name_other: Differentiation
name_cn: 微分
name_en: Differentiation
kind: section
kind_label: 原文章节
branch: analysis
branch_name: 分析
summary: 本节围绕“微分”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“若干基础数学定义”以及分析知识体系中的位置。
summary_cn: 本节围绕“微分”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“若干基础数学定义”以及分析知识体系中的位置。
summary_en: Within “Some Fundamental Mathematical Definitions,” this section develops the topic's definitions, questions,
  examples, and conceptual relationships for “Differentiation.” It is indexed as part of Analysis and connected to the source
  hierarchy and every explicit cross-reference detected in the book.
intuition: ''
objects:
- 线性近似
- approximately
- compared
- partial derivative
- 多个变量
- differentiable
- derivative
- 在
- gradient
key_ideas: []
questions:
- 极限是否存在？
- 误差能否被控制？
- 函数或算子的谱揭示什么？
section: I.3 §5.3
book_page: 33
book_page_end: 34
pdf_page: 56
pdf_page_end: 57
author: null
status: null
status_cn: null
status_en: null
level: 4
value: 1.9200000000000002
color: '#fb7185'
keywords:
- 微分
- Differentiation
- I.3 §5.3
- 若干基础数学定义
- Some Fundamental Mathematical Definitions
- 线性近似
- approximately
- compared
- partial derivative
- 多个变量
- differentiable
- derivative
- 在
- gradient
source_synopsis_en: ''
outline: []
parent: section-article-i-3-some-fundamental-mathematical-definitions-5-basic-concepts-of-mathematical-analysis-c06d5d0
parent_article: overview-fundamental-definitions
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: b500c46753c82b1ae840da02b394bc341a6d868ce98df7c24511017e39181f59
source_character_count: 5995
content_path: cn/analysis/section-article-i-3-some-fundamental-mathematical-definitions-5-3-differentiation-fb9ce5a.md
relations:
- target: section-article-i-3-some-fundamental-mathematical-definitions-5-basic-concepts-of-mathematical-analysis-c06d5d0
  type: belongs_to
  label: 归属
  note: “微分”是“数学分析的基本概念”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: core-derivative
  type: explains
  label: 解释
  note: 原文章节“微分”直接解释或展开知识节点“导数”。
  directed: true
  weight: 0.78
  hidden: false
  layer: source-alignment
math_content_version: 0.5.0
source_catalog_id: section-article-i-3-some-fundamental-mathematical-definitions-5-3-differentiation-fb9ce5a
definition_count: 2
theory_statement_count: 3
formula_count: 27
concept_marker_count: 9
expanded_reference_count: 0
formula_confidence:
  high: 19
  medium: 6
  low: 2
---

# 微分

> English: **Differentiation**

## 概览

本节围绕“微分”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“若干基础数学定义”以及分析知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**分析**
- 原书位置：**I.3 §5.3**
- 书中页码：**33**
- PDF 页码：**56**
- 所属文章：**若干基础数学定义** / Some Fundamental Mathematical Definitions

## 核心问题

- 极限是否存在？
- 误差能否被控制？
- 函数或算子的谱揭示什么？

## 直接联系

- **归属** → **数学分析的基本概念**：“微分”是“数学分析的基本概念”之下的原文章节节点。
- **解释** → **导数**：原文章节“微分”直接解释或展开知识节点“导数”。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# Differentiation：完整数学理论卡

> English: **Differentiation**

## 来源与覆盖

- **原书位置:** I.3 §5.3
- **数学分支:** analysis
- **定义陈述:** 2
- **理论陈述:** 3
- **公式:** 27
- **概念标记:** 9
- **显式引用:** 0

## 严谨定义与定义性陈述

### D1. 在

- **英文术语:** at
- **证据位置:** PDF p.56-57; confidence `medium`

**中文结构化表述：** “在”的严格含义由下列英文陈述给出。

**原文严谨表述：**

> It means that you can make ϵ(h)/h as small as you like if you make h small enough.) The reason these ideas can be generalized is that the notion of a linear map is much more general than simply a function from R to R of the form g(x) = mx + c.

### D2. differentiable

- **英文术语:** differentiable
- **证据位置:** PDF p.56-57; confidence `high`

**中文结构化表述：** “differentiable”按英文陈述中的等式、集合或公理条件定义。

**原文严谨表述：**

> Then u is defined to be differentiable at a point x ∈ R n if there is a linear map T : R n → R m such that, once again, the formula u (x + h) = u (x) + T(h) + ϵ (h) holds, with ϵ (h) small relative to h.


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. equation-or-identity · PDF p.56 · `high`

$$
f^{\\text{prime}}(a) = m
$$

- **原始转写:** `f′(a) = m`
- **英文上下文:** Intuitively speaking, to say that f′(a) = m is to say
- **转写说明:** clean mathematical typography

### F2. equation-or-identity · PDF p.56 · `high`

$$
g(x) = f(a) + m(x -a).
$$

- **原始转写:** `g(x) = f(a) + m(x -a).`
- **英文上下文:** formula for the linear function g that approximates f: ciate a vector (u, v, w) representing the velocity of the wind at that point: u, v, and w are the components of the velocity in the x-, y-, and z-directions.
- **转写说明:** clean mathematical typography

### F3. mathematical-expression · PDF p.56 · `medium`

$$
x-, y
$$

- **原始转写:** `x-, y`
- **英文上下文:** the velocity in the x-, y-, and z-directions.
- **转写说明:** fragment, residual prose, or long multi-line expression

### F4. mathematical-expression · PDF p.56 · `high`

$$
(x + h, y + k, z + l)
$$

- **原始转写:** `(x + h, y + k, z + l)`
- **英文上下文:** choosing three small numbers h, k, and l and looking of writing it, which is a little clearer, is g(a + h) = f(a) + mh, expect the wind vector to be slightly different as well,
- **转写说明:** clean mathematical typography

### F5. equation-or-identity · PDF p.56 · `high`

$$
g(a + h) = f(a) + mh,
$$

- **原始转写:** `g(a + h) = f(a) + mh,`
- **英文上下文:** of writing it, which is a little clearer, is at (x + h, y + k, z + l). At this new point, we would expect the wind vector to be slightly different as well, and to say that g approximates f in a small neighbor-
- **转写说明:** clean mathematical typography

### F6. mathematical-expression · PDF p.56 · `high`

$$
(u + p, v + q, w + r)
$$

- **原始转写:** `(u + p, v + q, w + r)`
- **英文上下文:** expect the wind vector to be slightly different as well, and to say that g approximates f in a small neighborhood of a is to say that f(a+h) is approximately equal small change (p, q, r) in the wind vector depend on the
- **转写说明:** clean mathematical typography

### F7. mathematical-expression · PDF p.56 · `high`

$$
f(a+h)
$$

- **原始转写:** `f(a+h)`
- **英文上下文:** hood of a is to say that f(a+h) is approximately equal
- **转写说明:** clean mathematical typography

### F8. mathematical-expression · PDF p.56 · `high`

$$
f(a) + mh when h
$$

- **原始转写:** `f(a) + mh when h`
- **英文上下文:** hood of a is to say that f(a+h) is approximately equal small change (p, q, r) in the wind vector depend on the small change (h, k, l) in the position vector? Provided One must be a little careful here: after all, if f does
- **转写说明:** clean mathematical typography

### F9. mathematical-expression · PDF p.56 · `high`

$$
f(a) + mh
$$

- **原始转写:** `f(a) + mh`
- **英文上下文:** h) is approximately equal to f(a) + mh. This line of
- **转写说明:** clean mathematical typography

### F10. equation-or-identity · PDF p.56 · `high`

$$
m = f^{\\text{prime}}(a)
$$

- **原始转写:** `m = f′(a)`
- **英文上下文:** the choice m = f′(a). What singles out that particular
- **转写说明:** clean mathematical typography

### F11. matrix · PDF p.56 · `high`

$$
ϵ(h) = f(a+h)-f(a)-mh
$$

- **原始转写:** `ϵ(h) = f(a+h)-f(a)-mh`
- **英文上下文:** value is that f (a+h) is not just close to f(a)+mh, but linear map. In fact, we can express it in matrix form: is small compared with h. That is, ϵ(h)/h →0 as h → 0. (This is a slightly more general notion of limit than
- **转写说明:** clean mathematical typography

### F12. mathematical-expression · PDF p.56 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
ϵ(h)/h \to
```

- **原始转写:** `ϵ(h)/h →`
- **英文上下文:** is small compared with h. That is, ϵ(h)/h →0 as h →
- **转写说明:** clean mathematical typography

### F13. equation-or-identity · PDF p.56 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
⎟⎟⎠=
```

- **原始转写:** `⎟⎟⎠=`
- **英文上下文:** ⎜⎜⎝ ⎟⎟⎠.
- **转写说明:** expression appears truncated

### F14. equation-or-identity · PDF p.56 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
h = l =
```

- **原始转写:** `h = l =`
- **英文上下文:** setting h = l = 0, from which it follows that the rate
- **转写说明:** expression appears truncated

### F15. equation-or-identity · PDF p.56 · `high`

$$
g(x) = mx + c.
$$

- **原始转写:** `g(x) = mx + c.`
- **英文上下文:** ply a function from R to R of the form g(x) = mx + c.
- **转写说明:** clean mathematical typography

### F16. matrix · PDF p.56 · `medium`

$$
(x, y, z).
$$

- **原始转写:** `(x, y, z).`
- **英文上下文:** a12. That is, a12 is the partial derivative ∂u/∂y at the ply a function from R to R of the form g(x) = mx + c. Many functions that arise naturally in mathematics— This tells us how to calculate the matrix, but from
- **转写说明:** fragment, residual prose, or long multi-line expression

### F17. mathematical-expression · PDF p.57 · `medium`

$$
(h, k, l), \text{and} p \text{for} x \text{for} (p, q, r) (x, y, z), u(x) \text{for} (u, v, w), h \text{for}
$$

- **原始转写:** `(h, k, l), and p for x for (p, q, r) (x, y, z), u(x) for (u, v, w), h for`
- **英文上下文:** that p = T(h) + ϵ(h)
- **转写说明:** fragment, residual prose, or long multi-line expression

### F18. equation-or-identity · PDF p.57 · `high`

$$
p = T(h) + ϵ(h)
$$

- **原始转写:** `p = T(h) + ϵ(h)`
- **英文上下文:** (h, k, l), and p for (p, q, r). Then what we are saying is that for some vector ϵ(h) that is small relative to h. Alternatively, we can write
- **转写说明:** clean mathematical typography

### F19. mathematical-expression · PDF p.57 · `medium`

$$
ϵ(h)
$$

- **原始转写:** `ϵ(h)`
- **英文上下文:** for some vector ϵ(h) that is small relative to h. Alter-
- **转写说明:** fragment, residual prose, or long multi-line expression

### F20. equation-or-identity · PDF p.57 · `high`

$$
u(x + h) = u(x) + T(h) + ϵ(h),
$$

- **原始转写:** `u(x + h) = u(x) + T(h) + ϵ(h),`
- **英文上下文:** for some vector ϵ(h) that is small relative to h. Alternatively, we can write a formula that is closely analogous to our earlier formula g(x + h) = g(x) + mh + ϵ(h). This tells us that
- **转写说明:** clean mathematical typography

### F21. equation-or-identity · PDF p.57 · `high`

$$
g(x + h) = g(x) + mh + ϵ(h)
$$

- **原始转写:** `g(x + h) = g(x) + mh + ϵ(h)`
- **英文上下文:** u(x + h) = u(x) + T(h) + ϵ(h), a formula that is closely analogous to our earlier forif we add a small vector h to x, then u(x) will change by roughly T(h).
- **转写说明:** clean mathematical typography

### F22. mathematical-expression · PDF p.57 · `medium`

$$
u(x)
$$

- **原始转写:** `u(x)`
- **英文上下文:** if we add a small vector h to x, then u(x) will change
- **转写说明:** fragment, residual prose, or long multi-line expression

### F23. definition · PDF p.57 · `medium`

$$
T(h).
$$

- **原始转写:** `T(h).`
- **英文上下文:** mula g(x + h) = g(x) + mh + ϵ(h). This tells us that if we add a small vector h to x, then u(x) will change More generally, let u be a function from Rnto Rm. Then u is defined to be differentiable at a point x ∈Rn
- **转写说明:** fragment, residual prose, or long multi-line expression

### F24. definition · PDF p.57 · `high`

$$
x \in \mathbb{R}^{n}
$$

- **原始转写:** `x ∈Rn`
- **英文上下文:** Then u is defined to be differentiable at a point x ∈Rn
- **转写说明:** clean mathematical typography

### F25. mathematical-expression · PDF p.57 · `high`

$$
T :\mathbb{R}^{n} \to \mathbb{R}^{m}
$$

- **原始转写:** `T : Rn→Rm`
- **英文上下文:** if there is a linear map T : Rn→Rmsuch that, once
- **转写说明:** clean mathematical typography

### F26. equation-or-identity · PDF p.57 · `high`

$$
u(x + h) = u(x) + T(h) + ϵ(h)
$$

- **原始转写:** `u(x + h) = u(x) + T(h) + ϵ(h)`
- **英文上下文:** if there is a linear map T : Rn→Rmsuch that, once again, the formula holds, with ϵ(h) small relative to h. The linear map T is the derivative of u at x.
- **转写说明:** clean mathematical typography

### F27. mathematical-expression · PDF p.57 · `high`

$$
f :\mathbb{R}^{n} \to \mathbb{R}
$$

- **原始转写:** `f : Rn→R`
- **英文上下文:** f : Rn→R is differentiable at x, then the derivative
- **转写说明:** clean mathematical typography


## 定理、命题与理论陈述

### T1. 公式性陈述 · PDF p.56-57 · `medium`

**中文导读：** 这是“Differentiation”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> We can even write down a formula for the linear function g that approximates f : g(x) = f(a) + m(x - a).

### T2. 公式性陈述 · PDF p.56-57 · `medium`

**中文导读：** 这是“Differentiation”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Alternatively, we can write u (x + h) = u (x) + T(h) + ϵ (h), a formula that is closely analogous to our earlier formula g(x + h) = g(x) + mh + ϵ(h).

### T3. 公式性陈述 · PDF p.56-57 · `medium`

**中文导读：** 这是“Differentiation”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Then u is defined to be differentiable at a point x ∈ R n if there is a linear map T : R n → R m such that, once again, the formula u (x + h) = u (x) + T(h) + ϵ (h) holds, with ϵ (h) small relative to h.


## 数学概念清单

- **线性近似 — linear approximation** · PDF p.56
- **approximately — approximately** · PDF p.56
- **compared — compared with** · PDF p.56
- **partial derivative — partial derivative** · PDF p.56
- **多个变量 — several variables** · PDF p.56
- **differentiable — differentiable** · PDF p.57
- **derivative — derivative of** · PDF p.57
- **在 — at** · PDF p.57
- **gradient — gradient** · PDF p.57

## 展开的原书交叉引用

本条目没有检测到显式方括号交叉引用。

## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
