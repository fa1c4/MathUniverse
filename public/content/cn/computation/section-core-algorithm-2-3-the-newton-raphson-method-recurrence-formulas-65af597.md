---
id: section-core-algorithm-2-3-the-newton-raphson-method-recurrence-formulas-65af597
lang: cn
name: 牛顿–拉夫森法：递推公式
name_other: 'The Newton-Raphson Method: Recurrence Formulas'
name_cn: 牛顿–拉夫森法：递推公式
name_en: 'The Newton-Raphson Method: Recurrence Formulas'
kind: section
kind_label: 原文章节
branch: computation
branch_name: 计算、算法与数值
summary: 本节围绕“牛顿–拉夫森法：递推公式”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“算法的发展”以及计算、算法与数值知识体系中的位置。
summary_cn: 本节围绕“牛顿–拉夫森法：递推公式”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“算法的发展”以及计算、算法与数值知识体系中的位置。
summary_en: 'Within “Algorithms,” this section develops the topic''s definitions, questions, examples, and conceptual relationships
  for “The Newton-Raphson Method: Recurrence Formulas.” It is indexed as part of Computation, Algorithms & Numerics and connected
  to the source hierarchy and every explicit cross-reference detected in the book.'
intuition: ''
objects:
- Tangents与收敛
- tangent
- 方法
- 二次
- 复
- attrac的domain
- tion
- fractal 集合
- 递推公式
- 牛顿-拉夫森法
key_ideas: []
questions:
- 问题是否可计算？
- 算法需要多少时间和空间？
- 近似误差是否稳定？
section: II.4 §2.3
book_page: 109
book_page_end: 110
pdf_page: 132
pdf_page_end: 133
author: Jean-Luc Chabert
status: null
status_cn: null
status_en: null
level: 4
value: 1.9200000000000002
color: '#8b5cf6'
keywords:
- 牛顿–拉夫森法：递推公式
- 'The Newton-Raphson Method: Recurrence Formulas'
- II.4 §2.3
- 算法的发展
- Algorithms
- Tangents与收敛
- tangent
- 方法
- 二次
- 复
- attrac的domain
- tion
- fractal 集合
- 递推公式
- 牛顿-拉夫森法
source_synopsis_en: ''
outline: []
parent: section-core-algorithm-2-three-historical-examples-712c042
parent_article: history-algorithms
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: 4a51c11def488e67baf347852e75f07181b504bd2e48643af7c69ff6f5374d3c
source_character_count: 5859
content_path: cn/computation/section-core-algorithm-2-3-the-newton-raphson-method-recurrence-formulas-65af597.md
relations:
- target: section-core-algorithm-2-three-historical-examples-712c042
  type: belongs_to
  label: 归属
  note: “牛顿–拉夫森法：递推公式”是“三个历史实例”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: field-dynamics
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“牛顿–拉夫森法：递推公式”显式引用“动力系统（IV.14）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 133
  count: 1
  evidence_en:
  - called fractal sets . Newton’s method and fractal sets are discussed further in dynamics [IV.14]. 2.3.2
math_content_version: 0.5.0
source_catalog_id: section-core-algorithm-2-3-the-newton-raphson-method-recurrence-formulas-65af597
definition_count: 2
theory_statement_count: 4
formula_count: 21
concept_marker_count: 10
expanded_reference_count: 1
formula_confidence:
  high: 13
  medium: 3
  low: 5
---

# 牛顿–拉夫森法：递推公式

> English: **The Newton-Raphson Method: Recurrence Formulas**

## 概览

本节围绕“牛顿–拉夫森法：递推公式”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“算法的发展”以及计算、算法与数值知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**计算、算法与数值**
- 原书位置：**II.4 §2.3**
- 书中页码：**109**
- PDF 页码：**132**
- 作者：**Jean-Luc Chabert**
- 所属文章：**算法的发展** / Algorithms

## 核心问题

- 问题是否可计算？
- 算法需要多少时间和空间？
- 近似误差是否稳定？

## 直接联系

- **归属** → **三个历史实例**：“牛顿–拉夫森法：递推公式”是“三个历史实例”之下的原文章节节点。
- **书内交叉引用** → **动力系统**：原书在“牛顿–拉夫森法：递推公式”中显式指向“动力系统”（聚合 1 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# The Newton-Raphson Method: Recurrence Formulas：完整数学理论卡

> English: **The Newton-Raphson Method: Recurrence Formulas**

## 来源与覆盖

- **原书位置:** II.4 §2.3
- **数学分支:** computation
- **定义陈述:** 2
- **理论陈述:** 4
- **公式:** 21
- **概念标记:** 10
- **显式引用:** 1

## 严谨定义与定义性陈述

### D1. 复

- **英文术语:** complex
- **证据位置:** PDF p.132-133; confidence `medium`

**中文结构化表述：** “复”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> We define the domain of attraction, denoted A(z), to be the set of all complex numbers z 0 such that the resulting sequence does indeed converge to z.

### D2. Definition 2

- **英文术语:** Definition 2
- **证据位置:** PDF p.132-133; confidence `medium`

**中文结构化表述：** “”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> Note that if a 0 is close to √ c, then c/a 0 is also close, √ c lies between them, and a 1 = 1 2 (a 0 + c/a 0) is their arithmetic mean.


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. equation-or-identity · PDF p.132 · `high`

$$
p = x -a
$$

- **原始转写:** `p = x -a`
- **英文上下文:** approximate value a for x and set p = x -a, as we
- **转写说明:** clean mathematical typography

### F2. mathematical-expression · PDF p.132 · `medium`

$$
(a, 0)
$$

- **原始转写:** `(a, 0)`
- **英文上下文:** the origin from (0, 0) to the point (a, 0). Then when
- **转写说明:** fragment, residual prose, or long multi-line expression

### F3. mathematical-expression · PDF p.132 · `medium`

$$
(0, 0)
$$

- **原始转写:** `(0, 0)`
- **英文上下文:** the origin from (0, 0) to the point (a, 0). Then when
- **转写说明:** fragment, residual prose, or long multi-line expression

### F4. equation-or-identity · PDF p.132 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
x^{3} -2x -5 =
```

- **原始转写:** `x3-2x -5 =`
- **英文上下文:** erence to the example x3-2x -5 = 0. His explanation
- **转写说明:** expression appears truncated

### F5. equation-or-identity · PDF p.132 · `high`

$$
x = 2 + p
$$

- **原始转写:** `x = 2 + p`
- **英文上下文:** mately equal to 2. He therefore writes x = 2 + p and
- **转写说明:** clean mathematical typography

### F6. mathematical-expression · PDF p.132 · `medium`

$$
(0, g(0))
$$

- **原始转写:** `(0, g(0))`
- **英文上下文:** is the tangent line to g at the point (0, g(0)). Thus, the
- **转写说明:** fragment, residual prose, or long multi-line expression

### F7. equation-or-identity · PDF p.132 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
p^{3} + 6p^{2} + 10p -1 =
```

- **原始转写:** `p3+ 6p2+ 10p -1 =`
- **英文上下文:** be p3+ 6p2+ 10p -1 = 0. Because x is close to 2, p is
- **转写说明:** expression appears truncated

### F8. mathematical-expression · PDF p.133 · `high`

$$
z^{2} -1
$$

- **原始转写:** `z2-1`
- **英文上下文:** attraction of the roots ±1 of the polynomial z2-1
- **转写说明:** clean mathematical typography

### F9. equation-or-identity · PDF p.133 · `high`

$$
y = f(x)
$$

- **原始转写:** `y = f(x)`
- **英文上下文:** gents. Indeed, the tangent to the curve y = f(x) at the
- **转写说明:** clean mathematical typography

### F10. equation-or-identity · PDF p.133 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
y -f(a) =
```

- **原始转写:** `y -f(a) =`
- **英文上下文:** point of x-coordinate a has the equation y -f(a) =
- **转写说明:** expression appears truncated

### F11. mathematical-expression · PDF p.133 · `high`

$$
f^{\\text{prime}}(a)(x -a)
$$

- **原始转写:** `f′(a)(x -a)`
- **英文上下文:** f′(a)(x -a), and it cuts the x-axis at the point with
- **转写说明:** clean mathematical typography

### F12. mathematical-expression · PDF p.133 · `high`

$$
a -f (a)/f^{\\text{prime}}(a)
$$

- **原始转写:** `a -f (a)/f′(a)`
- **英文上下文:** x-coordinate a -f (a)/f′(a). What we now call the
- **转写说明:** clean mathematical typography

### F13. equation-or-identity · PDF p.133 · `high`

$$
a_{0} = a
$$

- **原始转写:** `a0 = a`
- **英文上下文:** mula. One starts with an initial approximation a0 = a
- **转写说明:** clean mathematical typography

### F14. recurrence · PDF p.133 · `high`

$$
a_{n + 1} = a_{n} -ff(a_{\\text{prime}}(a\frac{n}{n})).
$$

- **原始转写:** `an+1 = an -ff(a′(ann)).`
- **英文上下文:** and then defines successive approximations using the recurrence formula As an example, let us consider the function f (x) = x2-c. Here, Newton’s method provides a sequence of
- **转写说明:** clean mathematical typography

### F15. equation-or-identity · PDF p.133 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
f (x) =
```

- **原始转写:** `f (x) =`
- **英文上下文:** As an example, let us consider the function f (x) =
- **转写说明:** expression appears truncated

### F16. mathematical-expression · PDF p.133 · `high`

$$
x^{2} -c
$$

- **原始转写:** `x2-c`
- **英文上下文:** x2-c. Here, Newton’s method provides a sequence of
- **转写说明:** clean mathematical typography

### F17. recurrence · PDF p.133 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
a_{n + 1} =
```

- **原始转写:** `an+1 =`
- **英文上下文:** the recurrence formula an+1 =
- **转写说明:** expression appears truncated

### F18. recurrence · PDF p.133 · `high`

$$
(a_{2 n} + c/a_{n})
$$

- **原始转写:** `2(an + c/an)`
- **英文上下文:** x2-c. Here, Newton’s method provides a sequence of approximations of the square root√c of c, given by the recurrence formula an+1 = we obtain by substituting x2+ c for f in the general
- **转写说明:** clean mathematical typography

### F19. mathematical-expression · PDF p.133 · `high`

$$
x^{2} + c
$$

- **原始转写:** `x2+ c`
- **英文上下文:** we obtain by substituting x2+ c for f in the general
- **转写说明:** clean mathematical typography

### F20. equation-or-identity · PDF p.133 · `high`

$$
a_{1} =^{1}
$$

- **原始转写:** `a1 =1`
- **英文上下文:** close,√c lies between them, and a1 =1
- **转写说明:** clean mathematical typography

### F21. mathematical-expression · PDF p.133 · `high`

$$
(a_{2 0} + c/a_{0})
$$

- **原始转写:** `2(a0 + c/a0)`
- **英文上下文:** century. Note that if a0 is close to√c, then c/a0 is also close,√c lies between them, and a1 =1 their arithmetic mean. Does an Algorithm Always Exist?
- **转写说明:** clean mathematical typography


## 定理、命题与理论陈述

### T1. 公式性陈述 · PDF p.132-133 · `medium`

**中文导读：** 这是“The Newton-Raphson Method: Recurrence Formulas”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> For particular examples, he gave single formulas that could be used at each step, but his basic observation applies in general and leads to a general formula for every case, which one can easily obtain using the interpretation in terms of tangents.

### T2. 公式性陈述 · PDF p.132-133 · `medium`

**中文导读：** 这是“The Newton-Raphson Method: Recurrence Formulas”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> What we now call the Newton-Raphson method springs from this simple formula.

### T3. 公式性陈述 · PDF p.132-133 · `medium`

**中文导读：** 这是“The Newton-Raphson Method: Recurrence Formulas”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> One starts with an initial approximation a 0 = a and then defines successive approximations using the recurrence formula a n + 1 = a n - f(a n) f ′ (a n).

### T4. 公式性陈述 · PDF p.132-133 · `medium`

**中文导读：** 这是“The Newton-Raphson Method: Recurrence Formulas”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Here, Newton’s method provides a sequence of approximations of the square root √ c of c, given by 2 (a n + c/a n) (which the recurrence formula a n + 1 = we obtain by substituting x 2 + c for f in the general formula above).


## 数学概念清单

- **Tangents与收敛 — Tangents and Convergence** · PDF p.132
- **tangent — tangent** · PDF p.133
- **方法 — method** · PDF p.133
- **二次 — quadratic** · PDF p.133
- **复 — complex** · PDF p.133
- **attrac的domain — domain of attrac-** · PDF p.133
- **tion — tion** · PDF p.133
- **fractal 集合 — fractal sets** · PDF p.133
- **递推公式 — Recurrence Formulas** · PDF p.133
- **牛顿-拉夫森法 — Newton-Raphson method** · PDF p.133

## 展开的原书交叉引用

### R1. 动力系统 (IV.14)

- **对应英文:** Dynamics
- **图谱节点:** `field-dynamics`
- **出现次数:** 1
- **证据 PDF 页:** 133
> 原文在 PDF 第 133 页显式引用“动力系统（IV.14）”。


## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
