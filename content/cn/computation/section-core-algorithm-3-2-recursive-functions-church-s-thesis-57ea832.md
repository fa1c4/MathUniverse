---
id: section-core-algorithm-3-2-recursive-functions-church-s-thesis-57ea832
lang: cn
name: 递归函数：丘奇论题
name_other: 'Recursive Functions: Church’s Thesis'
name_cn: 递归函数：丘奇论题
name_en: 'Recursive Functions: Church’s Thesis'
kind: section
kind_label: 原文章节
branch: computation
branch_name: 计算、算法与数值
summary: 本节围绕“递归函数：丘奇论题”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“算法的发展”以及计算、算法与数值知识体系中的位置。
summary_cn: 本节围绕“递归函数：丘奇论题”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“算法的发展”以及计算、算法与数值知识体系中的位置。
summary_en: 'Within “Algorithms,” this section develops the topic''s definitions, questions, examples, and conceptual relationships
  for “Recursive Functions: Church’s Thesis.” It is indexed as part of Computation, Algorithms & Numerics and connected to
  the source hierarchy and every explicit cross-reference detected in the book.'
intuition: ''
objects:
- projection 函数
- 形式化
- substitution
- 递归 func
- tions
- primi
- 定义
- tive 递归
- Primitive 递归函数
- primitive 递归函数
- 递归函数
- effectively computable
- Ackermann 函数
- 递归
- 函数
- minimization
- Effective Calculability
- 迭代
- 丘奇的 thesis
- 递归
key_ideas: []
questions:
- 问题是否可计算？
- 算法需要多少时间和空间？
- 近似误差是否稳定？
section: II.4 §3.2
book_page: 111
book_page_end: 113
pdf_page: 134
pdf_page_end: 136
author: Jean-Luc Chabert
status: null
status_cn: null
status_en: null
level: 4
value: 1.9200000000000002
color: '#8b5cf6'
keywords:
- 递归函数：丘奇论题
- 'Recursive Functions: Church’s Thesis'
- II.4 §3.2
- 算法的发展
- Algorithms
- projection 函数
- 形式化
- substitution
- 递归 func
- tions
- primi
- 定义
- tive 递归
- Primitive 递归函数
- primitive 递归函数
- 递归函数
- effectively computable
- Ackermann 函数
- 递归
- 函数
- minimization
- Effective Calculability
- 迭代
- 丘奇的 thesis
source_synopsis_en: ''
outline: []
parent: section-core-algorithm-3-does-an-algorithm-always-exist-6cdeae7
parent_article: history-algorithms
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: 8d1a819f34d487e501e79b98f0f1d596e70a82bcc71b7f542135afe10c29eae1
source_character_count: 8347
content_path: cn/computation/section-core-algorithm-3-2-recursive-functions-church-s-thesis-57ea832.md
relations:
- target: section-core-algorithm-3-does-an-algorithm-always-exist-6cdeae7
  type: belongs_to
  label: 归属
  note: “递归函数：丘奇论题”是“算法总是存在吗？”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
math_content_version: 0.5.0
source_catalog_id: section-core-algorithm-3-2-recursive-functions-church-s-thesis-57ea832
definition_count: 6
theory_statement_count: 3
formula_count: 27
concept_marker_count: 20
expanded_reference_count: 0
formula_confidence:
  high: 20
  medium: 5
  low: 2
---

# 递归函数：丘奇论题

> English: **Recursive Functions: Church’s Thesis**

## 概览

本节围绕“递归函数：丘奇论题”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“算法的发展”以及计算、算法与数值知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**计算、算法与数值**
- 原书位置：**II.4 §3.2**
- 书中页码：**111**
- PDF 页码：**134**
- 作者：**Jean-Luc Chabert**
- 所属文章：**算法的发展** / Algorithms

## 核心问题

- 问题是否可计算？
- 算法需要多少时间和空间？
- 近似误差是否稳定？

## 直接联系

- **归属** → **算法总是存在吗？**：“递归函数：丘奇论题”是“算法总是存在吗？”之下的原文章节节点。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# Recursive Functions: Church’s Thesis：完整数学理论卡

> English: **Recursive Functions: Church’s Thesis**

## 来源与覆盖

- **原书位置:** II.4 §3.2
- **数学分支:** computation
- **定义陈述:** 6
- **理论陈述:** 3
- **公式:** 27
- **概念标记:** 20
- **显式引用:** 0

## 严谨定义与定义性陈述

### D1. 递归函数

- **英文术语:** Recursive Functions
- **证据位置:** PDF p.134-136; confidence `medium`

**中文结构化表述：** “递归函数”的严格含义由下列英文陈述给出。

**原文严谨表述：**

> Roughly speaking, a recursive function is one that can be calculated by means of an algorithm, but the definition of recursive functions is different, and is completely precise.

### D2. 函数

- **英文术语:** functions
- **证据位置:** PDF p.134-136; confidence `medium`

**中文结构化表述：** “函数”的严格含义由下列英文陈述给出。

**原文严谨表述：**

> To give an idea of what this means, let us consider addition and multiplication as functions from N × N to N.

### D3. Definition 3

- **英文术语:** Definition 3
- **证据位置:** PDF p.134-136; confidence `medium`

**中文结构化表述：** “”的严格含义由下列英文陈述给出。

**原文严谨表述：**

> We can define the function “prod” in terms of the function “sum” by means of the following two rules: prod (1, y) equals y and prod (x + 1, y) equals sum (prod (x, y), y).

### D4. substitution

- **英文术语:** substitution
- **证据位置:** PDF p.134-136; confidence `medium`

**中文结构化表述：** “substitution”的严格含义由下列英文陈述给出。

**原文严谨表述：**

> For example, (x + y) 2 = prod (sum (x, y), sum (x, y)), so we can obtain the function (x, y) ↦ (x + y) 2 from the functions “sum” and “prod” by means of substitution.

### D5. tive 递归

- **英文术语:** tive recursion
- **证据位置:** PDF p.134-136; confidence `high`

**中文结构化表述：** 原文将该对象命名为“tive 递归”；严格条件见英文陈述。

**原文严谨表述：**

> The second method of construction is called primitive recursion.

### D6. Definition 6

- **英文术语:** Definition 6
- **证据位置:** PDF p.134-136; confidence `medium`

**中文结构化表述：** “”的严格含义由下列英文陈述给出。

**原文严谨表述：**

> This means that the values of A(x, y) are extremely large even when x and y are fairly small.


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. definition · PDF p.134 · `high`

$$
(x_{1},..., x_{n}) in\mathbb{N}^{n}
$$

- **原始转写:** `(x1,..., xn) in Nn`
- **英文上下文:** Another rough definition of a recursive function is as follows: a recursive function is one that has an induc- φ(1, x2,..., xn) = ψ(x2,..., xn)
- **转写说明:** clean mathematical typography

### F2. definition · PDF p.134 · `high`

$$
(x_{1},..., x_{n}) \mapsto \phi (\psi _{1}(x_{1},..., x_{n}),..., \psi _{m} (x_{1},..., x_{n})).
$$

- **原始转写:** `(x1,..., xn) ↦φ(ψ1(x1,..., xn),..., ψm(x1,..., xn)).`
- **英文上下文:** one defines an n-ary function by peano [VI.62] tried to formalize mathematical reason- 1931 and 1936, gödel [VI.92], church [VI.89], and so we can obtain the function (x, y) ↦(x + y)2
- **转写说明:** clean mathematical typography

### F3. definition · PDF p.134 · `medium`

$$
(x + y)^{2} = prod(sum(x, y), sum(x, y)),
$$

- **原始转写:** `(x + y)2= prod(sum(x, y), sum(x, y)),`
- **英文上下文:** one defines an n-ary function by peano [VI.62] tried to formalize mathematical reason- 1931 and 1936, gödel [VI.92], church [VI.89], and so we can obtain the function (x, y) ↦(x + y)2
- **转写说明:** fragment, residual prose, or long multi-line expression

### F4. mathematical-expression · PDF p.134 · `high`

$$
(x, y) \mapsto (x + y)^{2}
$$

- **原始转写:** `(x, y) ↦(x + y)2`
- **英文上下文:** so we can obtain the function (x, y) ↦(x + y)2
- **转写说明:** clean mathematical typography

### F5. mathematical-expression · PDF p.134 · `high`

$$
(n + 1)
$$

- **原始转写:** `(n + 1)`
- **英文上下文:** (n -1)-ary function ψ and an (n + 1)-ary function μ,
- **转写说明:** clean mathematical typography

### F6. mathematical-expression · PDF p.134 · `medium`

$$
(n -1)
$$

- **原始转写:** `(n -1)`
- **英文上下文:** (n -1)-ary function ψ and an (n + 1)-ary function μ,
- **转写说明:** fragment, residual prose, or long multi-line expression

### F7. equation-or-identity · PDF p.134 · `high`

$$
\phi (1, x_{2},..., x_{n}) = \psi (x_{2},..., x_{n})
$$

- **原始转写:** `φ(1, x2,..., xn) = ψ(x2,..., xn)`
- **英文上下文:** follows: a recursive function is one that has an inducktakes a sequence (x1,..., xn) in Nn and
- **转写说明:** clean mathematical typography

### F8. mathematical-expression · PDF p.135 · `high`

$$
A(x + 1, y)
$$

- **原始转写:** `A(x + 1, y)`
- **英文上下文:** the function that takes y to A(x + 1, y) “iterates” the
- **转写说明:** clean mathematical typography

### F9. equation-or-identity · PDF p.135 · `high`

$$
\phi (k + 1, x^{2}=,..., x \mu (k, \phi (k, x^{n})_{2},..., x_{n}), x_{2},..., x_{n}).
$$

- **原始转写:** `φ(k + 1, x2=,..., x μ(k, φ(k, xn)2,..., xn), x2,..., xn).`
- **英文上下文:** and In other words, ψ tells you the “initial values” of φ (the values when the first coordinate is 1) and μ tells
- **转写说明:** clean mathematical typography

### F10. equation-or-identity · PDF p.135 · `high`

$$
A(4, y + 1) = 2^{A( 4,y)},
$$

- **原始转写:** `A(4, y + 1) = 2A(4,y),`
- **英文上下文:** y are fairly small. For example, A(4, y + 1) = 2A(4,y),
- **转写说明:** clean mathematical typography

### F11. mathematical-expression · PDF p.135 · `medium`

$$
A(4, y)
$$

- **原始转写:** `A(4, y)`
- **英文上下文:** so in general A(4, y) is given by an “exponential tower”
- **转写说明:** fragment, residual prose, or long multi-line expression

### F12. equation-or-identity · PDF p.135 · `high`

$$
A(4, 1) = 2, A(4, 2) = 2^{2} = 4,
$$

- **原始转写:** `A(4, 1) = 2, A(4, 2) = 22= 4,`
- **英文上下文:** of height y. We have A(4, 1) = 2, A(4, 2) = 22= 4,
- **转写说明:** clean mathematical typography

### F13. equation-or-identity · PDF p.135 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
= 16, A(4, 4) = 2^{16}
```

- **原始转写:** `= 16, A(4, 4) = 216`
- **英文上下文:** of height y. We have A(4, 1) = 2, A(4, 2) = 22= 4, A(4, 3) = 24 = 65 536, and A(4, 5) = 265 536, which is too large a number for its
- **转写说明:** clean mathematical typography

### F14. equation-or-identity · PDF p.135 · `high`

$$
A(4, 3) = 2^{4}
$$

- **原始转写:** `A(4, 3) = 24`
- **英文上下文:** so in general A(4, y) is given by an “exponential tower” of height y. We have A(4, 1) = 2, A(4, 2) = 22= 4, = 16, A(4, 4) = 216 = 65 536, and
- **转写说明:** clean mathematical typography

### F15. mathematical-expression · PDF p.135 · `high`

$$
\phi (k + 1, x_{2},..., x_{n})
$$

- **原始转写:** `φ(k + 1, x2,..., xn)`
- **英文上下文:** In other words, ψ tells you the “initial values” of φ (the values when the first coordinate is 1) and μ tells uct example was simpler because we did not have a dependence on k.)
- **转写说明:** clean mathematical typography

### F16. equation-or-identity · PDF p.135 · `high`

$$
A(4, 5) = 2
$$

- **原始转写:** `A(4, 5) = 2`
- **英文上下文:** A(4, 5) = 265 536, which is too large a number for its
- **转写说明:** clean mathematical typography

### F17. mathematical-expression · PDF p.135 · `high`

$$
\phi (k, x_{2},..., x_{n}), x_{2},..., x_{n} \text{and} k
$$

- **原始转写:** `φ(k, x2,..., xn), x2,..., xn and k`
- **英文上下文:** In other words, ψ tells you the “initial values” of φ (the values when the first coordinate is 1) and μ tells uct example was simpler because we did not have a dependence on k.)
- **转写说明:** clean mathematical typography

### F18. equation-or-identity · PDF p.135 · `high`

$$
A(y) = A(y, y)
$$

- **原始转写:** `A(y) = A(y, y)`
- **英文上下文:** onal” function A(y) = A(y, y) that is not primi-
- **转写说明:** clean mathematical typography

### F19. mathematical-expression · PDF p.135 · `medium`

$$
A(x, y).
$$

- **原始转写:** `A(x, y).`
- **英文上下文:** onal” function A(y) = A(y, y) that is not primitive recursive because it grows faster than any of the If we are trying to understand in a precise way which functions can be calculated algorithmically, then our
- **转写说明:** fragment, residual prose, or long multi-line expression

### F20. mathematical-expression · PDF p.135 · `high`

$$
g(x_{1},..., x_{n})
$$

- **原始转写:** `g(x1,..., xn)`
- **英文上下文:** by taking g(x1,..., xn) to be the smallest y such that
- **转写说明:** clean mathematical typography

### F21. equation-or-identity · PDF p.135 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
f(x_{1}, . . . , x_{n}, y) =
```

- **原始转写:** `f(x1,..., xn, y) =`
- **英文上下文:** f(x1,..., xn, y) = 0. (If there is no such y, one regards
- **转写说明:** expression appears truncated

### F22. definition · PDF p.135 · `high`

$$
(x_{1},..., x_{n})
$$

- **原始转写:** `(x1,..., xn)`
- **英文上下文:** g as undefined for (x1,..., xn). We shall ignore this
- **转写说明:** clean mathematical typography

### F23. recurrence · PDF p.135 · `medium`

$$
(iii)(ii) A( A(x, A(xand1 y >, y)+ 11), y = = 1. 2 \text{\text{for} \text{every}} y+1 +) = 2 \text{\text{for} \text{every}} A(x, A(x x; y+;1, y)) \text{\text{whenever}} x > 1
$$

- **原始转写:** `(iii)(ii) A(A(x, A(xand1 y >, y)+ 11), y = = 1. 2 for every y+1 +) = 2 for every A(x, A(x x; y+;1, y)) whenever x > 1`
- **英文上下文:** lar. It is the function A(x, y) that is determined by the following recurrence rules: For example, A(2, y + 1) = A(1, A(2, y)) = A(2, y) + 2. From this and the fact that A(2, 1) = 2 it follows that
- **转写说明:** fragment, residual prose, or long multi-line expression

### F24. equation-or-identity · PDF p.135 · `high`

$$
A(2, y + 1) = A(1, A(2, y)) = A(2, y) + 2.
$$

- **原始转写:** `A(2, y + 1) = A(1, A(2, y)) = A(2, y) + 2.`
- **英文上下文:** (iii) A(x+1, y+1) = A(x, A(x+1, y)) whenever x > 1 and y > 1. From this and the fact that A(2, 1) = 2 it follows that A(2, y) = 2y for every y. In a similar way one can
- **转写说明:** clean mathematical typography

### F25. equation-or-identity · PDF p.135 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
A(2, 1) =
```

- **原始转写:** `A(2, 1) =`
- **英文上下文:** From this and the fact that A(2, 1) = 2 it follows that
- **转写说明:** expression appears truncated

### F26. equation-or-identity · PDF p.135 · `high`

$$
A(2, y) = 2y
$$

- **原始转写:** `A(2, y) = 2y`
- **英文上下文:** A(2, y) = 2y for every y. In a similar way one can
- **转写说明:** clean mathematical typography

### F27. equation-or-identity · PDF p.135 · `high`

$$
A(3, y) = 2^{y}
$$

- **原始转写:** `A(3, y) = 2y`
- **英文上下文:** show that A(3, y) = 2y, and in general that for each x
- **转写说明:** clean mathematical typography


## 定理、命题与理论陈述

### T1. 理论陈述 · PDF p.134-136 · `medium`

**中文导读：** 这是“Recursive Functions: Church’s Thesis”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Since you also know the “base case” prod (1, y), a simple inductive argument shows that these simple rules completely determine the function “prod.” We have just seen how one function can be “recursively defined” in terms of another.

### T2. 理论陈述 · PDF p.134-136 · `medium`

**中文导读：** 这是“Recursive Functions: Church’s Thesis”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> It can be shown that for every primitive recursive function φ there is some x such that the function A(x, y) grows faster than φ(y).

### T3. 理论陈述 · PDF p.134-136 · `medium`

**中文导读：** 这是“Recursive Functions: Church’s Thesis”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> If we are trying to understand in a precise way which functions can be calculated algorithmically, then our definition will surely have to encompass functions like the Ackermann function, since they can in principle be computed.


## 数学概念清单

- **projection 函数 — projection functions** · PDF p.134
- **形式化 — formal** · PDF p.134
- **substitution — substitution** · PDF p.134
- **递归 func — recursive func-** · PDF p.134
- **tions — tions** · PDF p.134
- **primi — primi-** · PDF p.134
- **定义 — definition** · PDF p.134
- **tive 递归 — tive recursion** · PDF p.134
- **Primitive 递归函数 — Primitive Recursive Functions** · PDF p.134
- **primitive 递归函数 — primitive recursive function** · PDF p.135
- **递归函数 — Recursive Functions** · PDF p.135
- **effectively computable — effectively computable** · PDF p.135
- **Ackermann 函数 — Ackermann function** · PDF p.135
- **递归 — recursive** · PDF p.135
- **函数 — functions** · PDF p.135
- **minimization — minimization** · PDF p.135
- **Effective Calculability — Effective Calculability** · PDF p.135
- **迭代 — iteration** · PDF p.136
- **丘奇的 thesis — Church’s thesis** · PDF p.136
- **递归 — recursion** · PDF p.136

## 展开的原书交叉引用

本条目没有检测到显式方括号交叉引用。

## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
