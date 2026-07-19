---
id: section-core-algorithm-4-1-iteration-versus-recursion-8b4adfe
lang: cn
name: 迭代与递归
name_other: Iteration versus Recursion
name_cn: 迭代与递归
name_en: Iteration versus Recursion
kind: section
kind_label: 原文章节
branch: computation
branch_name: 计算、算法与数值
summary: 本节围绕“迭代与递归”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“算法的发展”以及计算、算法与数值知识体系中的位置。
summary_cn: 本节围绕“迭代与递归”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“算法的发展”以及计算、算法与数值知识体系中的位置。
summary_en: Within “Algorithms,” this section develops the topic's definitions, questions, examples, and conceptual relationships
  for “Iteration versus Recursion.” It is indexed as part of Computation, Algorithms & Numerics and connected to the source
  hierarchy and every explicit cross-reference detected in the book.
intuition: ''
objects:
- Hanoi的Tower
- Extended Euclid 算法
- Bé
- zout’s lemma
- extended Euclid 算法
key_ideas: []
questions:
- 问题是否可计算？
- 算法需要多少时间和空间？
- 近似误差是否稳定？
section: II.4 §4.1
book_page: 113
book_page_end: 114
pdf_page: 136
pdf_page_end: 137
author: Jean-Luc Chabert
status: null
status_cn: null
status_en: null
level: 4
value: 1.9200000000000002
color: '#8b5cf6'
keywords:
- 迭代与递归
- Iteration versus Recursion
- II.4 §4.1
- 算法的发展
- Algorithms
- Hanoi的Tower
- Extended Euclid 算法
- Bé
- zout’s lemma
- extended Euclid 算法
source_synopsis_en: ''
outline: []
parent: section-core-algorithm-4-properties-of-algorithms-0ed51aa
parent_article: history-algorithms
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: 0ee927344fa8e1eb08b6029bd732717e94e45a78115195595eccbd5f06851971
source_character_count: 6084
content_path: cn/computation/section-core-algorithm-4-1-iteration-versus-recursion-8b4adfe.md
relations:
- target: section-core-algorithm-4-properties-of-algorithms-0ed51aa
  type: belongs_to
  label: 归属
  note: “迭代与递归”是“算法的性质”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
math_content_version: 0.5.0
source_catalog_id: section-core-algorithm-4-1-iteration-versus-recursion-8b4adfe
definition_count: 1
theory_statement_count: 3
formula_count: 16
concept_marker_count: 5
expanded_reference_count: 0
formula_confidence:
  medium: 4
  high: 9
  low: 3
---

# 迭代与递归

> English: **Iteration versus Recursion**

## 概览

本节围绕“迭代与递归”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“算法的发展”以及计算、算法与数值知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**计算、算法与数值**
- 原书位置：**II.4 §4.1**
- 书中页码：**113**
- PDF 页码：**136**
- 作者：**Jean-Luc Chabert**
- 所属文章：**算法的发展** / Algorithms

## 核心问题

- 问题是否可计算？
- 算法需要多少时间和空间？
- 近似误差是否稳定？

## 直接联系

- **归属** → **算法的性质**：“迭代与递归”是“算法的性质”之下的原文章节节点。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# Iteration versus Recursion：完整数学理论卡

> English: **Iteration versus Recursion**

## 来源与覆盖

- **原书位置:** II.4 §4.1
- **数学分支:** computation
- **定义陈述:** 1
- **理论陈述:** 3
- **公式:** 16
- **概念标记:** 5
- **显式引用:** 0

## 严谨定义与定义性陈述

### D1. Definition 1

- **英文术语:** Definition 1
- **证据位置:** PDF p.136-137; confidence `medium`

**中文结构化表述：** “”的严格含义由下列英文陈述给出。

**原文严谨表述：**

> The first is iteration : one computes the first terms, then one obtains succeeding terms by means of a recurrence formula.


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. mathematical-expression · PDF p.136 · `medium`

$$
1 \cdot 2 \cdot
$$

- **原始转写:** `1 · 2 ·`
- **英文上下文:** two different ways of carrying out the computation. n -1 disks. Here is a procedure H(n) for n disks: move = The Tower of Hanoi
- **转写说明:** fragment, residual prose, or long multi-line expression

### F2. mathematical-expression · PDF p.136 · `medium`

$$
H(n-1)
$$

- **原始转写:** `H(n-1)`
- **英文上下文:** know a procedure H(n-1) that solves the problem for
- **转写说明:** fragment, residual prose, or long multi-line expression

### F3. definition · PDF p.137 · `high`

$$
(u^{\\text{prime}}, v^{\\text{prime}})
$$

- **原始转写:** `(u′, v′)`
- **英文上下文:** II. The Origins of Modern Mathematics can be defined using recursion. Suppose we can find a d. Since a = qb + r, we can substitute r = a -qb into this equation and deduce that d = u′b + v′(a -qb) =
- **转写说明:** clean mathematical typography

### F4. definition · PDF p.137 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
u^{′}b+v^{′}r =
```

- **原始转写:** `u′b+v′r =`
- **英文上下文:** II. The Origins of Modern Mathematics can be defined using recursion. Suppose we can find a d. Since a = qb + r, we can substitute r = a -qb into this equation and deduce that d = u′b + v′(a -qb) =
- **转写说明:** expression appears truncated

### F5. equation-or-identity · PDF p.137 · `high`

$$
a = qb + r
$$

- **原始转写:** `a = qb + r`
- **英文上下文:** d. Since a = qb + r, we can substitute r = a -qb into
- **转写说明:** clean mathematical typography

### F6. equation-or-identity · PDF p.137 · `high`

$$
r = a -qb
$$

- **原始转写:** `r = a -qb`
- **英文上下文:** d. Since a = qb + r, we can substitute r = a -qb into
- **转写说明:** clean mathematical typography

### F7. equation-or-identity · PDF p.137 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
v_{′}a+(u_{′}-v_{′}q)b d = u^{′}b + v^{′}(a -qb) =
```

- **原始转写:** `v′a+(u′-v′q)b d = u′b + v′(a -qb) =`
- **英文上下文:** pair (u′, v′) that works for b and r: that is, u′b+v′r = d. Since a = qb + r, we can substitute r = a -qb into we have ua + vb = d. Since a pair (u, v) that works for a and b can be easily calculated from a pair (u′, v′)
- **转写说明:** expression appears truncated

### F8. equation-or-identity · PDF p.137 · `high`

$$
u = v^{\\text{prime}}\text{and} v = u^{\\text{prime}}-v^{\\text{prime}}q,
$$

- **原始转写:** `u = v′and v = u′-v′q,`
- **英文上下文:** pair (u′, v′) that works for b and r: that is, u′b+v′r = d. Since a = qb + r, we can substitute r = a -qb into we have ua + vb = d. Since a pair (u, v) that works for a and b can be easily calculated from a pair (u′, v′)
- **转写说明:** clean mathematical typography

### F9. equation-or-identity · PDF p.137 · `high`

$$
ua + vb = d
$$

- **原始转写:** `ua + vb = d`
- **英文上下文:** we have ua + vb = d. Since a pair (u, v) that works
- **转写说明:** clean mathematical typography

### F10. equation-or-identity · PDF p.137 · `high`

$$
H_{AB} (n) = H_{AC} (n -1)H_{AB} (1)H_{BC} (n -1).
$$

- **原始转写:** `HAB(n) = HAC(n -1)HAB(1)HBC(n -1).`
- **英文上下文:** rules, then we can represent this recursion symbolically as Thus, HAB(n) is deduced from HAC(n-1) and HBC(n- 1), which are clearly equivalent to HAB(n -1). Since
- **转写说明:** clean mathematical typography

### F11. mathematical-expression · PDF p.137 · `medium`

$$
(n-1)
$$

- **原始转写:** `(n-1)`
- **英文上下文:** Thus, HAB(n) is deduced from HAC(n-1) and HBC(n-
- **转写说明:** fragment, residual prose, or long multi-line expression

### F12. equation-or-identity · PDF p.137 · `high`

$$
b+0r = d
$$

- **原始转写:** `b+0r = d`
- **英文上下文:** r = 0, in which case we know that 1b+0r = d. Once we
- **转写说明:** clean mathematical typography

### F13. inequality · PDF p.137 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
\le r < b
```

- **原始转写:** `⩽r < b`
- **英文上下文:** can write a = qb + r with 0 ⩽r < b. The algo-
- **转写说明:** clean mathematical typography

### F14. equation-or-identity · PDF p.137 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
(a, b) =
```

- **原始转写:** `(a, b) =`
- **英文上下文:** rithm depended on the observation that gcd(a, b) =
- **转写说明:** expression appears truncated

### F15. mathematical-expression · PDF p.137 · `medium`

$$
(a, 0).
$$

- **原始转写:** `(a, 0).`
- **英文上下文:** which stops when we reach a pair of the form (a, 0).
- **转写说明:** fragment, residual prose, or long multi-line expression

### F16. equation-or-identity · PDF p.137 · `high`

$$
ua + vb = d = \gcd(a, b).
$$

- **原始转写:** `ua + vb = d = gcd(a, b).`
- **英文上下文:** tive integers (a, b) there exist (not necessarily positive) integers u and v such that How can we obtain such integers u and v? The answer is given by the extended Euclid algorithm, which again
- **转写说明:** clean mathematical typography


## 定理、命题与理论陈述

### T1. 公式性陈述 · PDF p.136-137 · `medium`

**中文导读：** 这是“Iteration versus Recursion”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> The first is iteration : one computes the first terms, then one obtains succeeding terms by means of a recurrence formula.

### T2. 引理 · PDF p.136-137 · `medium`

**中文导读：** 这是“Iteration versus Recursion”条目中的引理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> An important extension of Euclid’s algorithm is Bé- zout’s lemma, which states that for any pair of positive integers (a, b) there exist (not necessarily positive) integers u and v such that ua + vb = d = gcd (a, b).

### T3. 引理 · PDF p.136-137 · `medium`

**中文导读：** 这是“Iteration versus Recursion”条目中的引理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Notice, incidentally, that the fact that this procedure exists is a proof of Bézout’s lemma.


## 数学概念清单

- **Hanoi的Tower — The Tower of Hanoi** · PDF p.136
- **Extended Euclid 算法 — The Extended Euclid Algorithm** · PDF p.137
- **Bé — Bé-** · PDF p.137
- **zout’s lemma — zout’s lemma** · PDF p.137
- **extended Euclid 算法 — extended Euclid algorithm** · PDF p.137

## 展开的原书交叉引用

本条目没有检测到显式方括号交叉引用。

## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
