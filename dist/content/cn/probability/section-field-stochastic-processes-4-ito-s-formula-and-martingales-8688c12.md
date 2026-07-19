---
id: section-field-stochastic-processes-4-ito-s-formula-and-martingales-8688c12
lang: cn
name: Itô 公式与鞅
name_other: Itô’s Formula and Martingales
name_cn: Itô 公式与鞅
name_en: Itô’s Formula and Martingales
kind: section
kind_label: 原文章节
branch: probability
branch_name: 概率与统计
summary: 本节围绕“Itô 公式与鞅”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“随机过程”以及概率与统计知识体系中的位置。
summary_cn: 本节围绕“Itô 公式与鞅”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“随机过程”以及概率与统计知识体系中的位置。
summary_en: Within “Stochastic Processes,” this section develops the topic's definitions, questions, examples, and conceptual
  relationships for “Itô’s Formula and Martingales.” It is indexed as part of Probability & Statistics and connected to the
  source hierarchy and every explicit cross-reference detected in the book.
intuition: ''
objects:
- second
- stochastic integral
- Itô’S 公式
- Itô term
- martingale
- independent
- 二次 varia
- tion
- gradient
- martingale 问题
- well-posed
key_ideas: []
questions:
- 事件发生的概率多大？
- 平均与波动如何刻画？
- 数据能支持什么推断？
section: IV.24 §4
book_page: 651
book_page_end: 652
pdf_page: 674
pdf_page_end: 675
author: Jean-François Le Gall
status: null
status_cn: null
status_en: null
level: 3
value: 2.45
color: '#60a5fa'
keywords:
- Itô 公式与鞅
- Itô’s Formula and Martingales
- IV.24 §4
- 随机过程
- Stochastic Processes
- second
- stochastic integral
- Itô’S 公式
- Itô term
- martingale
- independent
- 二次 varia
- tion
- gradient
- martingale 问题
- well-posed
source_synopsis_en: ''
outline: []
parent: field-stochastic-processes
parent_article: field-stochastic-processes
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: fc378405da137b908120608c25c4fc8b073983b8103f025d2bb371a298f70c78
source_character_count: 8696
content_path: cn/probability/section-field-stochastic-processes-4-ito-s-formula-and-martingales-8688c12.md
relations:
- target: field-stochastic-processes
  type: belongs_to
  label: 归属
  note: “Itô 公式与鞅”是“随机过程”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: section-article-i-3-some-fundamental-mathematical-definitions-5-5-integration-9b3e904
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“Itô 公式与鞅”显式引用“Integration（I.3 §5.5）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 674
  count: 1
  evidence_en:
  - n the fundamental theorem of calculus [I.3 §5.5] implies that this argument is indeed correct if the
- target: section-article-i-3-some-fundamental-mathematical-definitions-5-4-partial-differential-equations-ae45c9a
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“Itô 公式与鞅”显式引用“偏微分方程（I.3 §5.4）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 675
  count: 1
  evidence_en:
  - cian Δ f (for reasons that are explained in some fundamental mathematical definitions [I.3 §5.4]), and we therefore arrive
    at the formula
- target: section-application-finance-2-3-risk-neutral-pricing-c5cea7f
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“Itô 公式与鞅”显式引用“Risk-Neutral Pricing（VII.9 §2.3）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 675
  count: 1
  evidence_en:
  - and Varadhan (1979), and also the mathematics of money [VII.9 §2.3]). The introduction of a suitable martingale problem
    is often the most convenient way
math_content_version: 0.5.0
source_catalog_id: section-field-stochastic-processes-4-ito-s-formula-and-martingales-8688c12
definition_count: 5
theory_statement_count: 11
formula_count: 53
concept_marker_count: 11
expanded_reference_count: 3
formula_confidence:
  high: 45
  medium: 5
  low: 3
---

# Itô 公式与鞅

> English: **Itô’s Formula and Martingales**

## 概览

本节围绕“Itô 公式与鞅”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“随机过程”以及概率与统计知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**概率与统计**
- 原书位置：**IV.24 §4**
- 书中页码：**651**
- PDF 页码：**674**
- 作者：**Jean-François Le Gall**
- 所属文章：**随机过程** / Stochastic Processes

## 核心问题

- 事件发生的概率多大？
- 平均与波动如何刻画？
- 数据能支持什么推断？

## 直接联系

- **归属** → **随机过程**：“Itô 公式与鞅”是“随机过程”之下的原文章节节点。
- **书内交叉引用** → **积分**：原书在“Itô 公式与鞅”中显式指向“积分”（聚合 1 次）。
- **书内交叉引用** → **偏微分方程**：原书在“Itô 公式与鞅”中显式指向“偏微分方程”（聚合 1 次）。
- **书内交叉引用** → **风险中性定价**：原书在“Itô 公式与鞅”中显式指向“风险中性定价”（聚合 1 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# Itô’s Formula and Martingales：完整数学理论卡

> English: **Itô’s Formula and Martingales**

## 来源与覆盖

- **原书位置:** IV.24 §4
- **数学分支:** probability
- **定义陈述:** 5
- **理论陈述:** 11
- **公式:** 53
- **概念标记:** 11
- **显式引用:** 3

## 严谨定义与定义性陈述

### D1. stochastic integral

- **英文术语:** stochastic integral
- **证据位置:** PDF p.674-675; confidence `high`

**中文结构化表述：** 原文将该对象命名为“stochastic integral”；严格条件见英文陈述。

**原文严谨表述：**

> This suggests that the first sum should also converge to a limit, which indeed it does: the limit is called the stochastic integral and is t 0 f ′ (B s) d B s.

### D2. Itô’S 公式

- **英文术语:** Itô’s formula
- **证据位置:** PDF p.674-675; confidence `medium`

**中文结构化表述：** “Itô’S 公式”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> More precisely, one ends up with written the formula t t f ′ (B s) d B s + 1 f ′′ (B s) d s, f(B t) = f(B 0) + (1) which is known as Itô’s formula.

### D3. gradient

- **英文术语:** gradient
- **证据位置:** PDF p.674-675; confidence `high`

**中文结构化表述：** 原文将该对象命名为“gradient”；严格条件见英文陈述。

**原文严谨表述：**

> It is called the gradient of f at y (or “grad f ” for short).

### D4. martingale 问题

- **英文术语:** martingale problem
- **证据位置:** PDF p.674-675; confidence `high`

**中文结构化表述：** “martingale 问题”按英文陈述中的等式、集合或公理条件定义。

**原文严谨表述：**

> To state a martingale problem for a stochastic process (X t) t ⩾ 0 is to give a collection of martingales defined as functionals of this stochastic process—just as M f above is defined as a certain function of (B s) s ⩾ 0.

### D5. martingale 问题

- **英文术语:** martingale problem
- **证据位置:** PDF p.674-675; confidence `medium`

**中文结构化表述：** 当满足以下条件时，称该对象为“martingale 问题”： it characterizes the distribution of the given stochastic process。

**原文严谨表述：**

> The martingale problem is said to be well-posed if it characterizes the distribution of the given stochastic process.


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. mathematical-expression · PDF p.674 · `high`

$$
f^{\\text{prime}}(x)
$$

- **原始转写:** `f′(x)`
- **英文上下文:** that we are told the values of f′(x) at 0, 1/n, 2/n,...,
- **转写说明:** clean mathematical typography

### F2. mathematical-expression · PDF p.674 · `medium`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
, 1/n, 2/n, . . . ,
```

- **原始转写:** `, 1/n, 2/n,...,`
- **英文上下文:** that we are told the values of f′(x) at 0, 1/n, 2/n,...,
- **转写说明:** fragment, residual prose, or long multi-line expression

### F3. mathematical-expression · PDF p.674 · `medium`

$$
(n -1)/n
$$

- **原始转写:** `(n -1)/n`
- **英文上下文:** (n -1)/n for some large positive integer n and are
- **转写说明:** fragment, residual prose, or long multi-line expression

### F4. mathematical-expression · PDF p.674 · `medium`

$$
f(1) -f(0)
$$

- **原始转写:** `f(1) -f(0)`
- **英文上下文:** asked to estimate f(1) -f(0). If the derivative f′
- **转写说明:** fragment, residual prose, or long multi-line expression

### F5. equation-or-identity · PDF p.674 · `high`

$$
f(x_{j + 1} ) -f(x_{j}) = (x_{j + 1} -x_{j})f^{\\text{prime}}(x_{j})
$$

- **原始转写:** `f(xj+1) -f(xj) = (xj+1 -xj)f′(xj)`
- **英文上下文:** (n -1)/n for some large positive integer n and are asked to estimate f(1) -f(0). If the derivative f′ did not vary too rapidly, then we would expect the difference f((j + 1)/n) -f(j/n) to be approximately
- **转写说明:** clean mathematical typography

### F6. mathematical-expression · PDF p.674 · `high`

$$
(x_{2 j + 1} -x_{j})^{2}f \\text{prime} \\text{prime} (x_{j}).
$$

- **原始转写:** `2(xj+1 -xj)2f ′′(xj).`
- **英文上下文:** n, is typically +1 n-1 \sum
- **转写说明:** clean mathematical typography

### F7. mathematical-expression · PDF p.674 · `high`

$$
f((j + 1)/n) -f(j/n)
$$

- **原始转写:** `f((j + 1)/n) -f(j/n)`
- **英文上下文:** f(xj+1) -f(xj) = (xj+1 -xj)f′(xj) did not vary too rapidly, then we would expect the (1/n)f′(j/n), so a good approximation ought to be (Of course, now we are assuming that the second deriva-
- **转写说明:** clean mathematical typography

### F8. mathematical-expression · PDF p.674 · `high`

$$
(1/n)f^{\\text{prime}}(j/n)
$$

- **原始转写:** `(1/n)f′(j/n)`
- **英文上下文:** (1/n)f′(j/n), so a good approximation ought to be
- **转写说明:** clean mathematical typography

### F9. mathematical-expression · PDF p.674 · `medium`

$$
n -1
$$

- **原始转写:** `n -1`
- **英文上下文:** (1/n)f′(j/n), so a good approximation ought to be (Of course, now we are assuming that the second derivative f′′exists and is continuous.) Notice that in the f′(0) + f′
- **转写说明:** fragment, residual prose, or long multi-line expression

### F10. mathematical-expression · PDF p.674 · `high`

$$
+ f^{\\text{prime}} + \cdot \cdot \cdot + f^{\\text{prime}}
$$

- **原始转写:** `+ f′+ · · · + f′`
- **英文上下文:** tive f′′exists and is continuous.) Notice that in the f′(0) + f′. example f(x) = x2just considered, f′′(x) = 2 for
- **转写说明:** clean mathematical typography

### F11. mathematical-expression · PDF p.674 · `high`

$$
f^{\\text{prime}}(0) + f^{\\text{prime}}
$$

- **原始转写:** `f′(0) + f′`
- **英文上下文:** n -1 tive f′′exists and is continuous.) Notice that in the + f′ + · · · + f′
- **转写说明:** clean mathematical typography

### F12. equation-or-identity · PDF p.674 · `high`

$$
f(x) = x^{2}
$$

- **原始转写:** `f(x) = x2`
- **英文上下文:** example f(x) = x2just considered, f′′(x) = 2 for
- **转写说明:** clean mathematical typography

### F13. equation-or-identity · PDF p.674 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
f^{′′} (x) =
```

- **原始转写:** `f′′(x) =`
- **英文上下文:** example f(x) = x2just considered, f′′(x) = 2 for
- **转写说明:** expression appears truncated

### F14. mathematical-expression · PDF p.674 · `high`

$$
f(x_{n}) -f(x_{0})
$$

- **原始转写:** `f(xn) -f(x0)`
- **英文上下文:** f(xn) -f(x0) is well-approximated by
- **转写说明:** clean mathematical typography

### F15. mathematical-expression · PDF p.674 · `high`

$$
(x_{j + 1} -x_{j})f^{\\text{prime}}(x_{j}) +1
$$

- **原始转写:** `(xj+1 -xj)f′(xj) +1`
- **英文上下文:** n-1 \sum (xj+1 -xj)2f′′(xj). j=0
- **转写说明:** clean mathematical typography

### F16. equation-or-identity · PDF p.674 · `high`

$$
(x_{j = 0 j + 1} -x_{j})^{2}f^{\\text{prime} \\text{prime} } (x_{j}).
$$

- **原始转写:** `j=0(xj+1 -xj)2f′′(xj).`
- **英文上下文:** \sum (xj+1 -xj)f′(xj) +1 t 0f ′′(Bs) ds. This suggests that the
- **转写说明:** clean mathematical typography

### F17. equation-or-identity · PDF p.674 · `high`

$$
j=0
$$

- **原始转写:** `j=0`
- **英文上下文:** x0, x1, x2,..., xn are the positions of a random walk with step size 1/√n. Suppose that f is a function with a well-behaved derivative, and that we know the val- Now let us think about what happens to these two
- **转写说明:** clean mathematical typography

### F18. mathematical-expression · PDF p.674 · `high`

$$
f^{\\text{prime}}(x) at x_{0}, x_{1},..., x_{n - 1}
$$

- **原始转写:** `f′(x) at x0, x1,..., xn-1`
- **英文上下文:** a well-behaved derivative, and that we know the val- Now let us think about what happens to these two Brownian motion Bt. A relatively straightforward argument, based on the fact that (xj+1 -xj)2is just the
- **转写说明:** clean mathematical typography

### F19. mathematical-expression · PDF p.674 · `high`

$$
f(x_{n}) -f(x_{0}).
$$

- **原始转写:** `f(xn) -f(x0).`
- **英文上下文:** a well-behaved derivative, and that we know the val- Now let us think about what happens to these two Brownian motion Bt. A relatively straightforward argument, based on the fact that (xj+1 -xj)2is just the
- **转写说明:** clean mathematical typography

### F20. mathematical-expression · PDF p.674 · `high`

$$
(x_{j + 1} -x_{j})^{2}
$$

- **原始转写:** `(xj+1 -xj)2`
- **英文上下文:** ment, based on the fact that (xj+1 -xj)2is just the
- **转写说明:** clean mathematical typography

### F21. mathematical-expression · PDF p.674 · `high`

$$
f(x_{j + 1} ) -f(x_{j})
$$

- **原始转写:** `f(xj+1) -f(xj)`
- **英文上下文:** then we will comment that f(xj+1) -f(xj) is approx-
- **转写说明:** clean mathematical typography

### F22. probability · PDF p.674 · `high`

$$
(x_{j + 1} -x_{j})f^{\\text{prime}}(x_{j})
$$

- **原始转写:** `(xj+1 -xj)f′(xj)`
- **英文上下文:** then we will comment that f(xj+1) -f(xj) is approxreciprocal of the number of steps, shows that the limiting distribution of the second sum exists and is given by the integral1
- **转写说明:** clean mathematical typography

### F23. mathematical-expression · PDF p.674 · `high`

$$
f_{0} \\text{prime} \\text{prime} (B_{s})
$$

- **原始转写:** `0f ′′(Bs)`
- **英文上下文:** 0f ′′(Bs) ds. This suggests that the
- **转写说明:** clean mathematical typography

### F24. limit · PDF p.674 · `high`

$$
(x_{1} -x_{0})f^{\\text{prime}}(x_{0}) + (x+ \cdot \cdot \cdot +_{2} -x_{1})f (x^{\\text{prime}}(x_{n} -_{1})x_{n - 1} )f_{\\text{prime}}(x_{n - 1} ).
$$

- **原始转写:** `(x1 -x0)f′(x0) + (x+ · · · +2 -x1)f (x′(xn -1)xn-1)f′(xn-1).`
- **英文上下文:** estimate of first sum should also converge to a limit, which indeed written the formula
- **转写说明:** clean mathematical typography

### F25. mathematical-expression · PDF p.674 · `high`

$$
f_{0} \\text{prime} (B_{s})
$$

- **原始转写:** `0f ′(Bs)`
- **英文上下文:** 0f ′(Bs) dBs. More precisely, one ends up with
- **转写说明:** clean mathematical typography

### F26. mathematical-expression · PDF p.674 · `high`

$$
f^{\\text{prime}}(B_{s}) dB_{s} +1
$$

- **原始转写:** `f′(Bs) dBs +1`
- **英文上下文:** t f′′(Bs) ds, (1)
- **转写说明:** clean mathematical typography

### F27. mathematical-expression · PDF p.674 · `high`

$$
f^{\\text{prime} \\text{prime} } (B_{s}) ds,
$$

- **原始转写:** `f′′(Bs) ds,`
- **英文上下文:** t f′(Bs) dBs +1 (1)
- **转写说明:** clean mathematical typography

### F28. equation-or-identity · PDF p.674 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
f(B_{t}) = f(B_{0}) +
```

- **原始转写:** `f(Bt) = f(B0) +`
- **英文上下文:** Now it is not obvious that this will still be a good estimate. The reason is that, typically, the random walk will have gone backwards and forwards, covering the same ground several times before reaching its eventual des-
- **转写说明:** expression appears truncated

### F29. equation-or-identity · PDF p.674 · `high`

$$
f (x_{j + 1} ) -f(x_{j}) = x^{2}
$$

- **原始转写:** `f (xj+1) -f(xj) = x2`
- **英文上下文:** f (x) = x2and let x0 = 0. In this case, Why, one might wonder, is this interesting? If we j+1-x2 wish to estimate the difference between two values of a
- **转写说明:** clean mathematical typography

### F30. mathematical-expression · PDF p.674 · `high`

$$
-_{j + 1}x^{2}
$$

- **原始转写:** `j+1-x2`
- **英文上下文:** Why, one might wonder, is this interesting? If we f (xj+1) -f(xj) = x2 wish to estimate the difference between two values of a j
- **转写说明:** clean mathematical typography

### F31. mathematical-expression · PDF p.674 · `high`

$$
(x_{j + 1} -x_{j})2x_{j} + (x_{j + 1} -x_{j})^{2}.
$$

- **原始转写:** `(xj+1 -xj)2xj + (xj+1 -xj)2.`
- **英文上下文:** and a simple calculation shows that this is equal to smooth path rather than a very wiggly one? The point, For any fixed sample path, the two sides of the above formula are just numbers, but if we think of Bt as a ran-
- **转写说明:** clean mathematical typography

### F32. mathematical-expression · PDF p.675 · `high`

$$
\nabla f(B_{s}) \cdot dB_{s} +1
$$

- **原始转写:** `∇f(Bs) · dBs +1`
- **英文上下文:** t f(Bt) = f(B0) + Δf (Bs) ds.
- **转写说明:** clean mathematical typography

### F33. definition · PDF p.675 · `high`

$$
\Delta f (B_{s}) ds.
$$

- **原始转写:** `Δf (Bs) ds.`
- **英文上下文:** ∇f(Bs) · dBs +1 f(Bt) = f(B0) + The stochastic integral term is defined formally in terms of one-dimensional stochastic integrals in the
- **转写说明:** clean mathematical typography

### F34. inequality · PDF p.675 · `high`

$$
s \le t,
$$

- **原始转写:** `s ⩽t,`
- **英文上下文:** cess (Mt)t⩾0 with the property that, whenever s ⩽t,
- **转写说明:** clean mathematical typography

### F35. inequality · PDF p.675 · `high`

$$
(M_{t})_{t \ge 0}
$$

- **原始转写:** `(Mt)t⩾0`
- **英文上下文:** cess (Mt)t⩾0 with the property that, whenever s ⩽t,
- **转写说明:** clean mathematical typography

### F36. mathematical-expression · PDF p.675 · `high`

$$
\partial f(B_{s}) dB^{j}
$$

- **原始转写:** `∂f(Bs) dBj`
- **英文上下文:** d \sum ∇f(Bs) · dBs = s.
- **转写说明:** clean mathematical typography

### F37. equation-or-identity · PDF p.675 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
\nabla f(B_{s}) \cdot dB_{s} =
```

- **原始转写:** `∇f(Bs) · dBs =`
- **英文上下文:** ∂f (Bs) dBj s. ∂xj
- **转写说明:** expression appears truncated

### F38. equation-or-identity · PDF p.675 · `high`

$$
\partial x_{j = 1 j}
$$

- **原始转写:** `j=1∂xj`
- **英文上下文:** ∇f(Bs) · dBs = s. Since stochastic integrals are martingales, the stochastic process
- **转写说明:** clean mathematical typography

### F39. mathematical-expression · PDF p.675 · `high`

$$
M_{t} -M_{s}
$$

- **原始转写:** `Mt -Ms`
- **英文上下文:** Mt -Ms is not independent of the values of Mr with
- **转写说明:** clean mathematical typography

### F40. mathematical-expression · PDF p.675 · `high`

$$
M_{t} -M_{s},
$$

- **原始转写:** `Mt -Ms,`
- **英文上下文:** r ⩽s: all one knows is that the expectation of Mt -Ms,
- **转写说明:** clean mathematical typography

### F41. equation-or-identity · PDF p.675 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
=_{t} f(B_{t}) -1
```

- **原始转写:** `t= f(Bt) -1`
- **英文上下文:** chastic process t Mf Δf(Bs) ds
- **转写说明:** clean mathematical typography

### F42. mathematical-expression · PDF p.675 · `high`

$$
\Delta f(B_{s}) ds
$$

- **原始转写:** `Δf(Bs) ds`
- **英文上下文:** t= f(Bt) -1 Mf is (under appropriate conditions on f) a martingale. This observation leads to the martingale problem for
- **转写说明:** clean mathematical typography

### F43. inequality · PDF p.675 · `high`

$$
(X_{t})_{t \ge 0}
$$

- **原始转写:** `(Xt)t⩾0`
- **英文上下文:** a stochastic process (Xt)t⩾0 is to give a collection of
- **转写说明:** clean mathematical typography

### F44. inequality · PDF p.675 · `high`

$$
(B_{s})_{s \ge 0}
$$

- **原始转写:** `(Bs)s⩾0`
- **英文上下文:** tion of (Bs)s⩾0. The martingale problem is said to be
- **转写说明:** clean mathematical typography

### F45. inequality · PDF p.675 · `high`

$$
\beta = (\beta _{t})_{t \ge 0}
$$

- **原始转写:** `β = (βt)t⩾0`
- **英文上下文:** β = (βt)t⩾0 such that, for every t ⩾0,
- **转写说明:** clean mathematical typography

### F46. inequality · PDF p.675 · `high`

$$
t \ge 0,
$$

- **原始转写:** `t ⩾0,`
- **英文上下文:** β = (βt)t⩾0 such that, for every t ⩾0,
- **转写说明:** clean mathematical typography

### F47. inequality · PDF p.675 · `high`

$$
(B_{t})_{t \ge 0}
$$

- **原始转写:** `(Bt)t⩾0`
- **英文上下文:** ing about the distribution of the process (Bt)t⩾0 apart
- **转写说明:** clean mathematical typography

### F48. equation-or-identity · PDF p.675 · `high`

$$
f^{\\text{prime}}(B_{s}) dB_{s} = \beta _{t}
$$

- **原始转写:** `f′(Bs) dBs = βt`
- **英文上下文:** β = (βt)t⩾0 such that, for every t ⩾0, t 0f ′(Bs)2 ds. This is in fact true for any continuous martingale—not
- **转写说明:** clean mathematical typography

### F49. mathematical-expression · PDF p.675 · `high`

$$
._{0 f \\text{prime} (B s ) 2 d s}
$$

- **原始转写:** `0f ′(Bs)2 ds.`
- **英文上下文:** t f′(Bs) dBs = βt This is in fact true for any continuous martingale—not just one given by a stochastic integral—and the relevant
- **转写说明:** clean mathematical typography

### F50. equation-or-identity · PDF p.675 · `high`

$$
x = (x_{1},..., x_{d}) \text{and} y = (y_{1},..., y_{d})
$$

- **原始转写:** `x = (x1,..., xd) and y = (y1,..., yd)`
- **英文上下文:** It is straightforward to generalize the previous derivation of Itô’s formula to multidimensional Brownian to Rdand are close together, then the first approximation to f(x) -f(y) is now
- **转写说明:** clean mathematical typography

### F51. mathematical-expression · PDF p.675 · `medium`

$$
f(x) -f(y)
$$

- **原始转写:** `f(x) -f(y)`
- **英文上下文:** motion. If x = (x1,..., xd) and y = (y1,..., yd) belong to Rdand are close together, then the first approximad \sum
- **转写说明:** fragment, residual prose, or long multi-line expression

### F52. equation-or-identity · PDF p.675 · `high`

$$
(x_{i = 1 i} -y_{i})\partial _{i}f(y),
$$

- **原始转写:** `i=1(xi -yi)∂if(y),`
- **英文上下文:** d \sum where ∂if(y) denotes the ith partial derivative of f, evaluated at y. The vector of partial derivatives at
- **转写说明:** clean mathematical typography

### F53. mathematical-expression · PDF p.675 · `high`

$$
\partial _{i}f(y)
$$

- **原始转写:** `∂if(y)`
- **英文上下文:** where ∂if(y) denotes the ith partial derivative of f,
- **转写说明:** clean mathematical typography


## 定理、命题与理论陈述

### T1. 公式性陈述 · PDF p.674-675 · `medium`

**中文导读：** 这是“Itô’s Formula and Martingales”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Itô’s Formula and Martingales Let f be a real-valued differentiable function.

### T2. 定理 · PDF p.674-675 · `high`

**中文导读：** 这是“Itô’s Formula and Martingales”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> If the derivative f ′ did not vary too rapidly, then we would expect the difference f((j + 1)/n) - f(j/n) to be approximately (1 /n)f ′ (j/n), so a good approximation ought to be n - 1 f ′ (0) + f ′ + f ′ + · · · + f ′. n n n n the fundamental theorem of calculus [I.3 §5.5] implies that this argument is indeed correct if the derivative f ′ is continuous.

### T3. 理论陈述 · PDF p.674-675 · `medium`

**中文导读：** 这是“Itô’s Formula and Martingales”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> In this case, f (x j + 1) - f(x j) = x 2 j + 1 - x 2 j and a simple calculation shows that this is equal to (x j + 1 - x j) 2 x j + (x j + 1 - x j) 2.

### T4. 理论陈述 · PDF p.674-675 · `medium`

**中文导读：** 这是“Itô’s Formula and Martingales”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> A relatively straightforward argument, based on the fact that (x j + 1 - x j) 2 is just the reciprocal of the number of steps, shows that the limiting distribution of the second sum exists and is given t by the integral 1 0 f ′′ (B s) d s.

### T5. 公式性陈述 · PDF p.674-675 · `medium`

**中文导读：** 这是“Itô’s Formula and Martingales”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> More precisely, one ends up with written the formula t t f ′ (B s) d B s + 1 f ′′ (B s) d s, f(B t) = f(B 0) + (1) which is known as Itô’s formula.

### T6. 定理 · PDF p.674-675 · `high`

**中文导读：** 这是“Itô’s Formula and Martingales”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Note the similarity to the fundamental theorem of calculus.

### T7. 公式性陈述 · PDF p.674-675 · `medium`

**中文导读：** 这是“Itô’s Formula and Martingales”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> For any fixed sample path, the two sides of the above formula are just numbers, but if we think of B t as a random variable, then they too become random variables.

### T8. 公式性陈述 · PDF p.674-675 · `medium`

**中文导读：** 这是“Itô’s Formula and Martingales”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> The reason Itô’s formula is so useful is that stochastic integrals have properties that allow one to prove many facts about them.

### T9. 公式性陈述 · PDF p.674-675 · `medium`

**中文导读：** 这是“Itô’s Formula and Martingales”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> In a certain sense, the stochastic integral term in Itô’s formula behaves like a Brownian motion “run at a varying speed,” rather like the example just given.

### T10. 公式性陈述 · PDF p.674-675 · `medium`

**中文导读：** 这是“Itô’s Formula and Martingales”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> It is straightforward to generalize the previous derivation of Itô’s formula to multidimensional Brownian motion.

### T11. 公式性陈述 · PDF p.674-675 · `medium`

**中文导读：** 这是“Itô’s Formula and Martingales”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Branches of Mathematics derivative of f, it naturally generalizes to the Laplacian Δ f (for reasons that are explained in some fundamental mathematical definitions [I.3 §5.4]), and we therefore arrive at the formula t t ∇ f(B s) · d B s + 1 f(B t) = f(B 0) + Δ f (B s) d s.


## 数学概念清单

- **second — second** · PDF p.674
- **stochastic integral — stochastic integral** · PDF p.674
- **Itô’S 公式 — Itô’s formula** · PDF p.674
- **Itô term — Itô term** · PDF p.674
- **martingale — martingale** · PDF p.675
- **independent — independent** · PDF p.675
- **二次 varia — quadratic varia-** · PDF p.675
- **tion — tion** · PDF p.675
- **gradient — gradient** · PDF p.675
- **martingale 问题 — martingale problem** · PDF p.675
- **well-posed — well-posed** · PDF p.675

## 展开的原书交叉引用

### R1. 偏微分方程 (I.3 §5.4)

- **对应英文:** Partial Differential Equations
- **图谱节点:** `section-article-i-3-some-fundamental-mathematical-definitions-5-4-partial-differential-equations-ae45c9a`
- **出现次数:** 1
- **证据 PDF 页:** 675
> 原文在 PDF 第 675 页显式引用“偏微分方程（I.3 §5.4）”。

### R2. Integration (I.3 §5.5)

- **对应英文:** Integration
- **图谱节点:** `section-article-i-3-some-fundamental-mathematical-definitions-5-5-integration-9b3e904`
- **出现次数:** 1
- **证据 PDF 页:** 674
> 原文在 PDF 第 674 页显式引用“Integration（I.3 §5.5）”。

### R3. Risk-Neutral Pricing (VII.9 §2.3)

- **对应英文:** Risk-Neutral Pricing
- **图谱节点:** `section-application-finance-2-3-risk-neutral-pricing-c5cea7f`
- **出现次数:** 1
- **证据 PDF 页:** 675
> 原文在 PDF 第 675 页显式引用“Risk-Neutral Pricing（VII.9 §2.3）”。


## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
