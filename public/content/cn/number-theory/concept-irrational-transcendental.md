---
id: concept-irrational-transcendental
lang: cn
name: 无理数与超越数
name_other: Irrational and Transcendental Numbers
name_cn: 无理数与超越数
name_en: Irrational and Transcendental Numbers
kind: concept
kind_label: 数学概念
branch: number-theory
branch_name: 数论
summary: 研究不能写成分数或不能满足任何整系数多项式方程的数。
summary_cn: 研究不能写成分数或不能满足任何整系数多项式方程的数。
summary_en: Irrational and Transcendental Numbers is presented as a central concept associated with Number Theory. The knowledge
  card records its mathematical role, motivating questions, representative structure, and links to neighboring topics.
intuition: ''
objects:
- Ben Green
- transcendental
- alge
- braic
- configuration
- two-dimensional 伊辛模型 zero potential
- 相转变
- six-exponentials 定理
- diagonal
- four-exponentials 猜想
key_ideas: []
questions:
- 整数解是否存在？
- 素数如何分布？
section: III.41
book_page: 222
book_page_end: 223
pdf_page: 245
pdf_page_end: 246
author: Ben Green
status: null
status_cn: null
status_en: null
level: 2
value: 3.2
color: '#facc15'
keywords:
- 无理数与超越数
- Irrational and Transcendental Numbers
- III.41
- 数论
- Number Theory
- Ben Green
- transcendental
- alge
- braic
- configuration
- two-dimensional 伊辛模型 zero potential
- 相转变
- six-exponentials 定理
- diagonal
- four-exponentials 猜想
source_synopsis_en: Irrational and Transcendental Numbers is presented as a central concept associated with Number Theory.
  The knowledge card records its mathematical role, motivating questions, representative structure, and links to neighboring
  topics.
outline: []
parent: null
parent_article: null
content_status: deep-source-theory-card
translation_quality: curated
source_kind: null
source_sha256: 0353eb48e6ef958b47a98012c50252d448631c2b1c008014324a5778ee173c7e
source_character_count: null
content_path: cn/number-theory/concept-irrational-transcendental.md
relations:
- target: branch-number-theory
  type: belongs_to
  label: 归属
  note: 无理数与超越数在本图中主要归入数论。
  directed: true
  weight: 0.55
  hidden: true
  layer: curated
- target: concept-countability
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“无理数与超越数”显式引用“可数集与不可数集（III.11）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 246
  count: 1
  evidence_en:
  - Jordan Normal Form algebraic numbers is countable [III.11], which means, roughly speaking, that they may be listed in
    order.
- target: result-liouville-roth
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“无理数与超越数”显式引用“刘维尔定理与 Roth 定理（V.22）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 245
  count: 1
  evidence_en:
  - (For more on these topics, see liouville’s theorem and roth’s theorem [V.22].) A completely different approach to the
    existence of
math_content_version: 0.5.0
source_catalog_id: concept-irrational-transcendental
definition_count: 3
theory_statement_count: 6
formula_count: 26
concept_marker_count: 10
expanded_reference_count: 2
formula_confidence:
  low: 7
  high: 13
  medium: 6
---

# 无理数与超越数

> English: **Irrational and Transcendental Numbers**

## 概览

研究不能写成分数或不能满足任何整系数多项式方程的数。

## 知识地图坐标

- 类型：**数学概念**
- 分支：**数论**
- 原书位置：**III.41**
- 书中页码：**222**
- PDF 页码：**245**
- 作者：**Ben Green**

## 核心问题

- 整数解是否存在？
- 素数如何分布？

## 直接联系

- **归属** → **数论**：无理数与超越数在本图中主要归入数论。
- **书内交叉引用** → **可数集与不可数集**：原书在“无理数与超越数”中显式指向“可数集与不可数集”（聚合 1 次）。
- **书内交叉引用** → **刘维尔定理与 Roth 定理**：原书在“无理数与超越数”中显式指向“刘维尔定理与 Roth 定理”（聚合 1 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# 无理数与超越数：完整数学理论卡

> English: **Irrational and Transcendental Numbers**

## 来源与覆盖

- **原书位置:** III.41
- **数学分支:** number-theory
- **定义陈述:** 3
- **理论陈述:** 6
- **公式:** 26
- **概念标记:** 10
- **显式引用:** 2

## 严谨定义与定义性陈述

### D1. Definition 1

- **英文术语:** Definition 1
- **证据位置:** PDF p.245-246; confidence `medium`

**中文结构化表述：** “”的严格含义由下列英文陈述给出。

**原文严谨表述：**

> Suppose √ 2 = a/b; since common factors can be canceled, that we may assume that a and b have no common factor; we have a 2 = 2 b 2, which means that a must be even; write a = 2 c; but then 4 c 2 = 2 b 2, which implies that 2 c 2 = b 2, and hence b must be even too; this, however, is contrary to our assumption that a and b were coprime.

### D2. braic

- **英文术语:** braic
- **证据位置:** PDF p.245-246; confidence `medium`

**中文结构化表述：** “braic”的严格含义由下列英文陈述给出。

**原文严谨表述：**

> Jordan Normal Form algebraic numbers is countable [III.11], which means, roughly speaking, that they may be listed in order.

### D3. transcendental

- **英文术语:** transcendental
- **证据位置:** PDF p.245-246; confidence `medium`

**中文结构化表述：** “transcendental”的严格含义由下列英文陈述给出。

**原文严谨表述：**

> For instance, it is by no means the case that all transcendental numbers are very well approximated by rationals; this merely provides a useful sufficient condition.


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. mathematical-expression · PDF p.245 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
(_{2}1 +
```

- **原始转写:** `2(1 +`
- **英文上下文:** √ sense, the most irrational number is τ =1 5), the golden ratio, because the best rational approximations
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F2. equation-or-identity · PDF p.245 · `high`

$$
2 = a/b
$$

- **原始转写:** `2 = a/b`
- **英文上下文:** 2 = a/b; since common factors can be canceled,
- **转写说明:** clean mathematical typography

### F3. equation-or-identity · PDF p.245 · `high`

$$
a^{2} = 2b^{2}
$$

- **原始转写:** `a2= 2b2`
- **英文上下文:** we have a2= 2b2, which means that a must be even;
- **转写说明:** clean mathematical typography

### F4. equation-or-identity · PDF p.245 · `high`

$$
c^{2} = 2b^{2}
$$

- **原始转写:** `c2= 2b2`
- **英文上下文:** write a = 2c; but then 4c2= 2b2, which implies that
- **转写说明:** clean mathematical typography

### F5. equation-or-identity · PDF p.245 · `high`

$$
a = 2c
$$

- **原始转写:** `a = 2c`
- **英文上下文:** write a = 2c; but then 4c2= 2b2, which implies that
- **转写说明:** clean mathematical typography

### F6. equation-or-identity · PDF p.245 · `high`

$$
2c^{2} = b^{2}
$$

- **原始转写:** `2c2= b2`
- **英文上下文:** 2c2= b2, and hence b must be even too; this, how-
- **转写说明:** clean mathematical typography

### F7. equation-or-identity · PDF p.245 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
x^{2} -2 =
```

- **原始转写:** `x2-2 =`
- **英文上下文:** scendental, since it solves x2-2 = 0, and neither is
- **转写说明:** expression appears truncated

### F8. inequality · PDF p.245 · `high`

$$
\kappa == 0^{n \ge}.1100010000000000000000010^{1}10^{- n !}...
$$

- **原始转写:** `κ == 0n⩾.1100010000000000000000010110-n!...`
- **英文上下文:** tal, of which \sum is a well-known example. This is not algebraic, because it can be approximated by rationals more accurately
- **转写说明:** clean mathematical typography

### F9. mathematical-expression · PDF p.245 · `high`

$$
2+ \cdot \cdot \cdot + 1
$$

- **原始转写:** `2+ · · · + 1`
- **英文上下文:** or not. For example, π + e and πeare not known to be irrational, and neither is Euler’s constant: 1 +1 n-log n
- **转写说明:** clean mathematical typography

### F10. mathematical-expression · PDF p.245 · `medium`

$$
\approx 0.577215....
$$

- **原始转写:** `≈0.577215....`
- **英文上下文:** 1 +1 n-log n γ = lim n→∞
- **转写说明:** fragment, residual prose, or long multi-line expression

### F11. mathematical-expression · PDF p.245 · `medium`

$$
n-\log n
$$

- **原始转写:** `n-log n`
- **英文上下文:** 2+ · · · + 1 1 +1 ≈0.577215.... γ = lim
- **转写说明:** fragment, residual prose, or long multi-line expression

### F12. limit · PDF p.245 · `high`

$$
\gamma = \lim_{n \to \infty}
$$

- **原始转写:** `γ = limn→∞`
- **英文上下文:** n-log n ≈0.577215.... It is known that ζ(3) = 1+2-3+3-3+· · · is irrational. Almost certainly, ζ(5), ζ(7), ζ(9),... are all irrational
- **转写说明:** clean mathematical typography

### F13. equation-or-identity · PDF p.245 · `low`

$$
\zeta (3) = 1+2^{- 3} +3^{- 3} +\cdot \cdot \cdot
$$

- **原始转写:** `ζ(3) = 1+2-3+3-3+· · ·`
- **英文上下文:** It is known that ζ(3) = 1+2-3+3-3+· · · is irrational.
- **转写说明:** expression appears truncated

### F14. mathematical-expression · PDF p.245 · `medium`

$$
\zeta (5), \zeta (7), \zeta (9),...
$$

- **原始转写:** `ζ(5), ζ(7), ζ(9),...`
- **英文上下文:** Almost certainly, ζ(5), ζ(7), ζ(9),... are all irrational
- **转写说明:** fragment, residual prose, or long multi-line expression

### F15. equation-or-identity · PDF p.245 · `high`

$$
j=0
$$

- **原始转写:** `j=0`
- **英文上下文:** e = j! were equal to p/q, then we would have ∞
- **转写说明:** clean mathematical typography

### F16. mathematical-expression · PDF p.245 · `low`

$$
\alpha -a
$$

- **原始转写:** `α -a`
- **英文上下文:** of degree n, then > C qn q
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F17. equation-or-identity · PDF p.245 · `high`

$$
p(q -1)! =_{j = 0}
$$

- **原始转写:** `p(q -1)! =j=0`
- **英文上下文:** q! j!. The left-hand side and the terms of the sum with j ⩽q are all integers. Therefore the quantity
- **转写说明:** clean mathematical typography

### F18. inequality · PDF p.245 · `high`

$$
\varepsilon > 0.
$$

- **原始转写:** `ε > 0.`
- **英文上下文:** n here can actually be replaced by 2 + ε for any ε > 0.
- **转写说明:** clean mathematical typography

### F19. mathematical-expression · PDF p.245 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
q + 1+
```

- **原始转写:** `q + 1+`
- **英文上下文:** q! j!= (q + 1)(q + 2)+ · · · j⩾q+1
- **转写说明:** expression appears truncated

### F20. mathematical-expression · PDF p.245 · `low`

$$
(q + 1)(q + 2)+ \cdot \cdot \cdot
$$

- **原始转写:** `(q + 1)(q + 2)+ · · ·`
- **英文上下文:** j!= q + 1+ j⩾q+1 is also an integer. But it is not hard to show that this
- **转写说明:** expression appears truncated

### F21. equation-or-identity · PDF p.245 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
j!=
```

- **原始转写:** `j!=`
- **英文上下文:** \sum q! q + 1+ (q + 1)(q + 2)+ · · ·
- **转写说明:** expression appears truncated

### F22. inequality · PDF p.245 · `high`

$$
j\ge q+1
$$

- **原始转写:** `j⩾q+1`
- **英文上下文:** q + 1+ (q + 1)(q + 2)+ · · · is also an integer. But it is not hard to show that this quantity lies strictly between 0 and 1, a contradiction.
- **转写说明:** clean mathematical typography

### F23. inequality · PDF p.246 · `high`

$$
|e -a/b| > C(\varepsilon )/b^{2 + \varepsilon}
$$

- **原始转写:** `|e -a/b| > C(ε)/b2+ε`
- **英文上下文:** uration to have clusters of points with the same sign. and π are known to be transcendental, and it is known However, as the temperature T increases, this clustering effect becomes smaller since the probabilities
- **转写说明:** clean mathematical typography

### F24. mathematical-expression · PDF p.246 · `medium`

$$
\zeta (2m)
$$

- **原始转写:** `ζ(2m)`
- **英文上下文:** all that well approximated by rationals. Since ζ(2m) is
- **转写说明:** fragment, residual prose, or long multi-line expression

### F25. mathematical-expression · PDF p.246 · `medium`

$$
\zeta (2), \zeta (4),...
$$

- **原始转写:** `ζ(2), ζ(4),...`
- **英文上下文:** numbers ζ(2), ζ(4),... are all transcendental.
- **转写说明:** fragment, residual prose, or long multi-line expression

### F26. mathematical-expression · PDF p.246 · `medium`

$$
\alpha \ne 0,
$$

- **原始转写:** `α ≠0,`
- **英文上下文:** is transcendental if α ≠0, 1 is algebraic, and if β is
- **转写说明:** fragment, residual prose, or long multi-line expression


## 定理、命题与理论陈述

### T1. 理论陈述 · PDF p.245-246 · `medium`

**中文导读：** 这是“无理数与超越数”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Suppose √ 2 = a/b; since common factors can be canceled, that we may assume that a and b have no common factor; we have a 2 = 2 b 2, which means that a must be even; write a = 2 c; but then 4 c 2 = 2 b 2, which implies that 2 c 2 = b 2, and hence b must be even too; this, however, is contrary to our assumption that a and b were coprime.

### T2. 理论陈述 · PDF p.245-246 · `medium`

**中文导读：** 这是“无理数与超越数”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Mathematical Concepts The principle used here, that a nonzero integer must have absolute value at least one, is surprisingly powerful in the theory of irrational and transcendental numbers.

### T3. 定理 · PDF p.245-246 · `high`

**中文导读：** 这是“无理数与超越数”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> (For more on these topics, see liouville’s theorem and roth’s theorem [V.22].) A completely different approach to the existence of transcendental numbers was discovered by cantor [VI.54] thirty years later.

### T4. 定理 · PDF p.245-246 · `high`

**中文导读：** 这是“无理数与超越数”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> An early one is the Gel’fond-Schneider theorem, which says that α β is transcendental if α ≠ 0, 1 is algebraic, and if β is √ √ 2 is tranalgebraic but not rational.

### T5. 定理 · PDF p.245-246 · `high`

**中文导读：** 这是“无理数与超越数”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> There is also the six-exponentials theorem, which states that if x 1, x 2 are two linearly independent complex numbers, and if y 1, y 2, y 3 are three linearly independent complex numbers, then at least one of the six numbers e x 1 y 1, e x 1 y 2, e x 1 y 3, e x 2 y 1, e x 2 y 2, e x 2 y 3 is transcendental.

### T6. 猜想 · PDF p.245-246 · `high`

**中文导读：** 这是“无理数与超越数”条目中的猜想。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Related to this is the (as yet unsolved) four-exponentials conjecture : if x 1 and x 2 are two linearly independent complex numbers, and if y 1 and y 2 are linearly independent, then at least one of the four exponentials e x 1 y 1, e x 1 y 2, e x 2 y 1, e x 2 y 2 is transcendental.


## 数学概念清单

- **Ben Green — Ben Green** · PDF p.245
- **transcendental — transcendental** · PDF p.245
- **alge — alge-** · PDF p.245
- **braic — braic** · PDF p.245
- **configuration — configuration** · PDF p.246
- **two-dimensional 伊辛模型 zero potential — two-dimensional Ising model with zero potential** · PDF p.246
- **相转变 — phase transition** · PDF p.246
- **six-exponentials 定理 — six-exponentials theorem** · PDF p.246
- **diagonal — diagonal** · PDF p.246
- **four-exponentials 猜想 — four-exponentials conjecture** · PDF p.246

## 展开的原书交叉引用

### R1. 可数集与不可数集 (III.11)

- **对应英文:** Countable and Uncountable Sets
- **图谱节点:** `concept-countability`
- **出现次数:** 1
- **证据 PDF 页:** 246
> 原文在 PDF 第 246 页显式引用“可数集与不可数集（III.11）”。

### R2. 刘维尔定理与 Roth 定理 (V.22)

- **对应英文:** Liouville’s Theorem and Roth’s Theorem
- **图谱节点:** `result-liouville-roth`
- **出现次数:** 1
- **证据 PDF 页:** 245
> 原文在 PDF 第 245 页显式引用“刘维尔定理与 Roth 定理（V.22）”。


## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
