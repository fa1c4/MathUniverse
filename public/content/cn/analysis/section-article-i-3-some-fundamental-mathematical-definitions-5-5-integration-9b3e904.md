---
id: section-article-i-3-some-fundamental-mathematical-definitions-5-5-integration-9b3e904
lang: cn
name: 积分
name_other: Integration
name_cn: 积分
name_en: Integration
kind: section
kind_label: 原文章节
branch: analysis
branch_name: 分析
summary: 本节围绕“积分”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“若干基础数学定义”以及分析知识体系中的位置。
summary_cn: 本节围绕“积分”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“若干基础数学定义”以及分析知识体系中的位置。
summary_en: Within “Some Fundamental Mathematical Definitions,” this section develops the topic's definitions, questions,
  examples, and conceptual relationships for “Integration.” It is indexed as part of Analysis and connected to the source
  hierarchy and every explicit cross-reference detected in the book.
intuition: ''
objects:
- 定义
- 积分
- 积分
- calculus的基本定理
- Cauchy
- 黎曼方程
- Heaviside step 函数
- be differentiated与F ′ (x) = f(x
key_ideas: []
questions:
- 极限是否存在？
- 误差能否被控制？
- 函数或算子的谱揭示什么？
section: I.3 §5.5
book_page: 35
book_page_end: 37
pdf_page: 58
pdf_page_end: 60
author: null
status: null
status_cn: null
status_en: null
level: 4
value: 1.9200000000000002
color: '#fb7185'
keywords:
- 积分
- Integration
- I.3 §5.5
- 若干基础数学定义
- Some Fundamental Mathematical Definitions
- 定义
- calculus的基本定理
- Cauchy
- 黎曼方程
- Heaviside step 函数
- be differentiated与F ′ (x) = f(x
source_synopsis_en: ''
outline: []
parent: section-article-i-3-some-fundamental-mathematical-definitions-5-basic-concepts-of-mathematical-analysis-c06d5d0
parent_article: overview-fundamental-definitions
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: 41dd43267ecbf91d88246919e5391a7614be9e3a18ef3929400e905a2fcfffe3
source_character_count: 7520
content_path: cn/analysis/section-article-i-3-some-fundamental-mathematical-definitions-5-5-integration-9b3e904.md
relations:
- target: section-article-i-3-some-fundamental-mathematical-definitions-5-basic-concepts-of-mathematical-analysis-c06d5d0
  type: belongs_to
  label: 归属
  note: “积分”是“数学分析的基本概念”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: core-integral
  type: explains
  label: 解释
  note: 原文章节“积分”直接解释或展开知识节点“积分”。
  directed: true
  weight: 0.78
  hidden: false
  layer: source-alignment
math_content_version: 0.5.0
source_catalog_id: section-article-i-3-some-fundamental-mathematical-definitions-5-5-integration-9b3e904
definition_count: 5
theory_statement_count: 2
formula_count: 21
concept_marker_count: 8
expanded_reference_count: 0
formula_confidence:
  high: 14
  low: 5
  medium: 2
---

# 积分

> English: **Integration**

## 概览

本节围绕“积分”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“若干基础数学定义”以及分析知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**分析**
- 原书位置：**I.3 §5.5**
- 书中页码：**35**
- PDF 页码：**58**
- 所属文章：**若干基础数学定义** / Some Fundamental Mathematical Definitions

## 核心问题

- 极限是否存在？
- 误差能否被控制？
- 函数或算子的谱揭示什么？

## 直接联系

- **归属** → **数学分析的基本概念**：“积分”是“数学分析的基本概念”之下的原文章节节点。
- **解释** → **积分**：原文章节“积分”直接解释或展开知识节点“积分”。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# Integration：完整数学理论卡

> English: **Integration**

## 来源与覆盖

- **原书位置:** I.3 §5.5
- **数学分支:** analysis
- **定义陈述:** 5
- **理论陈述:** 2
- **公式:** 21
- **概念标记:** 8
- **显式引用:** 0

## 严谨定义与定义性陈述

### D1. 积分

- **英文术语:** integration
- **证据位置:** PDF p.58-60; confidence `medium`

**中文结构化表述：** “积分”的严格含义由下列英文陈述给出。

**原文严谨表述：**

> Here, integration simply means the opposite of differentiation: to find the integral of a function f is to find a function g such that g ′ (t) = f(t).

### D2. Definition 2

- **英文术语:** Definition 2
- **证据位置:** PDF p.58-60; confidence `medium`

**中文结构化表述：** “”的严格含义由下列英文陈述给出。

**原文严谨表述：**

> It is known that there is no nice function (which means, roughly speaking, a function built up out of standard ones such as polynomials, exponentials, logarithms, and trigonometric functions) with e - t 2 as its derivative, yet the question still makes good sense and has a definite answer.

### D3. 积分

- **英文术语:** integration
- **证据位置:** PDF p.58-60; confidence `high`

**中文结构化表述：** “积分”按英文陈述中的等式、集合或公理条件定义。

**原文严谨表述：**

> However, this does not remove the difficulty, since Φ(t) is defined as the integral of e - t 2 / 2.) In order to define integration in situations like this where antidifferentiation runs into difficulties, we must fall back on messy approximations of the kind discussed earlier.

### D4. 积分

- **英文术语:** integration
- **证据位置:** PDF p.58-60; confidence `medium`

**中文结构化表述：** “积分”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> This process is what is known as (Riemann) integration.

### D5. be differentiated与F ′ (x) = f(x

- **英文术语:** be differentiated and F ′ (x) = f(x
- **证据位置:** PDF p.58-60; confidence `high`

**中文结构化表述：** “be differentiated与F ′ (x) = f(x”按英文陈述中的等式、集合或公理条件定义。

**原文严谨表述：**

> More precisely, if f is continuous and x a f(t) d t for some a, then F can F(x) is defined to be be differentiated and F ′ (x) = f(x).


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. mathematical-expression · PDF p.59 · `high`

$$
at + u
$$

- **原始转写:** `at + u`
- **英文上下文:** at + u, for example—and in order to work out how far
- **转写说明:** clean mathematical typography

### F2. mathematical-expression · PDF p.59 · `high`

$$
at_{2}^{2} + ut
$$

- **原始转写:** `2at2 + ut`
- **英文上下文:** 2at2 + ut for the distance traveled at time
- **转写说明:** clean mathematical typography

### F3. equation-or-identity · PDF p.59 · `high`

$$
g^{\\text{prime}}(t) = f(t)
$$

- **原始转写:** `g′(t) = f(t)`
- **英文上下文:** a function g such that g′(t) = f(t). This makes sense,
- **转写说明:** clean mathematical typography

### F4. mathematical-expression · PDF p.59 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
,^{- t 2 / 2}
```

- **原始转写:** `-t2/2,`
- **英文上下文:** heard of a function Φ(t) that differentiates to e-t2/2,
- **转写说明:** clean mathematical typography

### F5. mathematical-expression · PDF p.59 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
2)/
```

- **原始转写:** `2)/`
- **英文上下文:** √ 2 differentiates to from which it follows that Φ(t
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F6. definition · PDF p.59 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
.)^{- t 2 / 2}
```

- **原始转写:** `-t2/2.)`
- **英文上下文:** Φ(t) is defined as the integral of e-t2/2.)
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F7. definition · PDF p.60 · `high`

$$
f(_{S}x) dx
$$

- **原始转写:** `Sf(x) dx`
- **英文上下文:** Some Fundamental Mathematical Definitions this means that we would like to approximate it by func- (x, y, z), then vector notation such as tions of the form g(w) = λw + μ, where λ and μ are
- **转写说明:** clean mathematical typography

### F8. equation-or-identity · PDF p.60 · `high`

$$
g(w) = \lambda w + \mu
$$

- **原始转写:** `g(w) = λw + μ`
- **英文上下文:** tions of the form g(w) = λw + μ, where λ and μ are
- **转写说明:** clean mathematical typography

### F9. equation-or-identity · PDF p.60 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
and \mu = f(z) -zf^{′}(z).) \lambda = f^{′}(z)
```

- **原始转写:** `and μ = f(z) -zf′(z).) λ = f′(z)`
- **英文上下文:** complex numbers. (The approximation near z will be deduce from the context that an ordinary “x” denotes We have been at pains to distinguish integration from Let us regard this situation geometrically. If λ ̸= 0
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F10. equation-or-identity · PDF p.60 · `high`

$$
g(w) = f(z) + f^{\\text{prime}}(z)(w -z)
$$

- **原始转写:** `g(w) = f(z) + f′(z)(w -z)`
- **英文上下文:** complex numbers. (The approximation near z will be deduce from the context that an ordinary “x” denotes We have been at pains to distinguish integration from Let us regard this situation geometrically. If λ ̸= 0
- **转写说明:** clean mathematical typography

### F11. equation-or-identity · PDF p.60 · `high`

$$
\lambda \ne 0
$$

- **原始转写:** `λ ̸= 0`
- **英文上下文:** Let us regard this situation geometrically. If λ ̸= 0
- **转写说明:** clean mathematical typography

### F12. transform · PDF p.60 · `medium`

$$
F(x)
$$

- **原始转写:** `F(x)`
- **英文上下文:** it in the form a + bi or reiθ), but to specify a genaf(t) dt for some a, then F can eral linear transformation of the plane takes four (see be differentiated and F′(x) = f(x). That is, if you inte-
- **转写说明:** fragment, residual prose, or long multi-line expression

### F13. equation-or-identity · PDF p.60 · `high`

$$
F^{\\text{prime}}(x) = f(x)
$$

- **原始转写:** `F′(x) = f(x)`
- **英文上下文:** be differentiated and F′(x) = f(x). That is, if you inte-
- **转写说明:** clean mathematical typography

### F14. inequality · PDF p.60 · `high`

$$
a < x,
$$

- **原始转写:** `a < x,`
- **英文上下文:** around, if F has a continuous derivative f and a < x,
- **转写说明:** clean mathematical typography

### F15. equation-or-identity · PDF p.60 · `high`

$$
f (t)_{a} dt = F(x) -F(a)
$$

- **原始转写:** `af (t) dt = F(x) -F(a)`
- **英文上下文:** x Riemann equations. Instead of writing f(z) let us write then u(x + iy) + iv(x + iy), where x and y are the real
- **转写说明:** clean mathematical typography

### F16. mathematical-expression · PDF p.60 · `high`

$$
u(x + iy) + iv(x + iy), \text{where} x \text{and} y
$$

- **原始转写:** `u(x + iy) + iv(x + iy), where x and y`
- **英文上下文:** af (t) dt = F(x) -F(a). This almost says that if then you differentiate F and then integrate it again, you get and imaginary parts of z and u(x + iy) and v(x + iy)
- **转写说明:** clean mathematical typography

### F17. matrix · PDF p.60 · `medium`

$$
F(a)
$$

- **原始转写:** `F(a)`
- **英文上下文:** number a and what you get is the function F with the linear approximation to f near z has the matrix To get an idea of the sort of exceptions that arise if one does not assume continuity, consider the so-called
- **转写说明:** fragment, residual prose, or long multi-line expression

### F18. matrix · PDF p.60 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
(^{a b}
```

- **原始转写:** `(a b`
- **英文上下文:** is therefore not continuous. The integral J(x) of this The matrix of an expansion and rotation always has the function is 0 when x < 0 and x when x ⩾0, and for almost all values of x we have J′(x) = H(x). However,
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F19. equation-or-identity · PDF p.60 · `high`

$$
J^{\\text{prime}}(x) = H(x)
$$

- **原始转写:** `J′(x) = H(x)`
- **英文上下文:** almost all values of x we have J′(x) = H(x). However,
- **转写说明:** clean mathematical typography

### F20. equation-or-identity · PDF p.60 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
J^{′}(0) =
```

- **原始转写:** `J′(0) =`
- **英文上下文:** differentiable there and one cannot say that J′(0) =
- **转写说明:** expression appears truncated

### F21. equation-or-identity · PDF p.60 · `high`

$$
H(0) = 1.
$$

- **原始转写:** `H(0) = 1.`
- **英文上下文:** differentiable there and one cannot say that J′(0) = These are the Cauchy-Riemann equations. One consequence of these equations is that 5.6
- **转写说明:** clean mathematical typography


## 定理、命题与理论陈述

### T1. 公式性陈述 · PDF p.58-60 · `medium`

**中文导读：** 这是“Integration”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> In a typical question, one is given an explicit formula for the speed at time t —something like at + u, for example—and in order to work out how far the car has gone one “integrates” this function to obtain 2 at 2 + ut for the distance traveled at time the formula 1 t.

### T2. 定理 · PDF p.58-60 · `high`

**中文导读：** 这是“Integration”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> We have been at pains to distinguish integration from antidifferentiation, but a famous theorem, known as the fundamental theorem of calculus, asserts that the two procedures do, in fact, give the same answer, at least when the function in question has certain continuity properties that all “sensible” functions have.


## 数学概念清单

- **定义 — definition** · PDF p.59
- **积分 — integration** · PDF p.59
- **积分 — integral** · PDF p.59
- **calculus的基本定理 — the fundamental theorem of calculus** · PDF p.60
- **Cauchy — Cauchy-** · PDF p.60
- **黎曼方程 — Riemann equations** · PDF p.60
- **Heaviside step 函数 — Heaviside step function** · PDF p.60
- **be differentiated与F ′ (x) = f(x — be differentiated and F ′ (x) = f(x** · PDF p.58

## 展开的原书交叉引用

本条目没有检测到显式方括号交叉引用。

## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
