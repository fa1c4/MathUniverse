---
id: section-field-analytic-number-theory-7-very-small-gaps-between-primes-d0396a2
lang: cn
name: 非常小的素数间隙
name_other: Very Small Gaps between Primes
name_cn: 非常小的素数间隙
name_en: Very Small Gaps between Primes
kind: section
kind_label: 原文章节
branch: number-theory
branch_name: 数论
summary: 本节围绕“非常小的素数间隙”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“解析数论”以及数论知识体系中的位置。
summary_cn: 本节围绕“非常小的素数间隙”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“解析数论”以及数论知识体系中的位置。
summary_en: Within “Analytic Number Theory,” this section develops the topic's definitions, questions, examples, and conceptual
  relationships for “Very Small Gaps between Primes.” It is indexed as part of Number Theory and connected to the source hierarchy
  and every explicit cross-reference detected in the book.
intuition: ''
objects:
- twin 素数
- asymptotic twin prime 猜想
- 在多数二
- admissi
- ble 集合
key_ideas: []
questions:
- 整数解是否存在？
- 素数如何分布？
- 局部信息能否决定整体解？
section: IV.2 §7
book_page: 343
book_page_end: 344
pdf_page: 366
pdf_page_end: 367
author: Andrew Granville
status: null
status_cn: null
status_en: null
level: 3
value: 2.45
color: '#facc15'
keywords:
- 非常小的素数间隙
- Very Small Gaps between Primes
- IV.2 §7
- 解析数论
- Analytic Number Theory
- twin 素数
- asymptotic twin prime 猜想
- 在多数二
- admissi
- ble 集合
source_synopsis_en: ''
outline: []
parent: field-analytic-number-theory
parent_article: field-analytic-number-theory
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: 9006eb3ddb0a7e983419ca81fe4fad2b209ab0d679ef954923ecb8ea49ae6ebd
source_character_count: 6200
content_path: cn/number-theory/section-field-analytic-number-theory-7-very-small-gaps-between-primes-d0396a2.md
relations:
- target: field-analytic-number-theory
  type: belongs_to
  label: 归属
  note: “非常小的素数间隙”是“解析数论”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
math_content_version: 0.5.0
source_catalog_id: section-field-analytic-number-theory-7-very-small-gaps-between-primes-d0396a2
definition_count: 1
theory_statement_count: 7
formula_count: 20
concept_marker_count: 5
expanded_reference_count: 0
formula_confidence:
  high: 14
  medium: 1
  low: 5
---

# 非常小的素数间隙

> English: **Very Small Gaps between Primes**

## 概览

本节围绕“非常小的素数间隙”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“解析数论”以及数论知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**数论**
- 原书位置：**IV.2 §7**
- 书中页码：**343**
- PDF 页码：**366**
- 作者：**Andrew Granville**
- 所属文章：**解析数论** / Analytic Number Theory

## 核心问题

- 整数解是否存在？
- 素数如何分布？
- 局部信息能否决定整体解？

## 直接联系

- **归属** → **解析数论**：“非常小的素数间隙”是“解析数论”之下的原文章节节点。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# Very Small Gaps between Primes：完整数学理论卡

> English: **Very Small Gaps between Primes**

## 来源与覆盖

- **原书位置:** IV.2 §7
- **数学分支:** number-theory
- **定义陈述:** 1
- **理论陈述:** 7
- **公式:** 20
- **概念标记:** 5
- **显式引用:** 0

## 严谨定义与定义性陈述

### D1. asymptotic twin prime 猜想

- **英文术语:** asymptotic twin prime conjecture
- **证据位置:** PDF p.366-367; confidence `medium`

**中文结构化表述：** “asymptotic twin prime 猜想”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> Adjusting our formula for each prime p we end up with the prediction # {q ⩽ x : q and q + 2 both prime} (1 - 2 /p) x (log x) 2. ∼ 2 (1 - 1 /p) 2 p an odd prime This is known as the asymptotic twin prime conjecture.


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. mathematical-expression · PDF p.366 · `high`

$$
)_{3}^{2} (\text{and} (1 -1/p)^{2}
$$

- **原始转写:** `3)2 (and (1 -1/p)2`
- **英文上下文:** 2. 4) = 2. Similarly, the proportion of random pairs (1 -2/p)
- **转写说明:** clean mathematical typography

### F2. mathematical-expression · PDF p.366 · `medium`

$$
(1 -2/p)
$$

- **原始转写:** `(1 -2/p)`
- **英文上下文:** 3(and (1 -2/p), respectively). Adjusting our formula
- **转写说明:** fragment, residual prose, or long multi-line expression

### F3. inequality · PDF p.366 · `high`

$$
{q \le x : q \text{and} q + 2 both \text{prime}}
$$

- **原始转写:** `{q ⩽x : q and q + 2 both prime}`
- **英文上下文:** two, like 3 and 5, 5 and 7,..., the so-called twin primes, though no one has yet proved that there are infinitely many. In fact, for every even integer 2k there seem to be many pairs of primes that differ by 2k, but again no
- **转写说明:** clean mathematical typography

### F4. mathematical-expression · PDF p.366 · `high`

$$
((11 - -12/p)/p)^{2}(\log x)^{2}.
$$

- **原始转写:** `((11 - -12/p)/p)2(log x)2.`
- **英文上下文:** 3)2 (and (1 -1/p)2, respec- p an odd prime 2(1/(log t)2) dt, and then we expect that the dif-
- **转写说明:** clean mathematical typography

### F5. mathematical-expression · PDF p.366 · `high`

$$
\times 10^{14}
$$

- **原始转写:** `× 1014`
- **英文上下文:** even integer up to 4 × 1014. The most famous result on
- **转写说明:** clean mathematical typography

### F6. mathematical-expression · PDF p.366 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
t)^{2})
```

- **原始转写:** `t)2)`
- **英文上下文:** 2(1/(log t)2) dt, and then we expect that the dif-
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F7. mathematical-expression · PDF p.366 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
(_{2}1/(
```

- **原始转写:** `2(1/(`
- **英文上下文:** 2(1/(log t)2) dt, and then we expect that the dif-
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F8. mathematical-expression · PDF p.366 · `high`

$$
f_{1}(t), f_{2}(t),..., f_{k}(t) \in \mathbb{Z}[t]
$$

- **原始转写:** `f1(t), f2(t),..., fk(t) ∈Z[t]`
- **英文上下文:** the number of primes in any polynomial-type patterns. integer greater than 1 can be written as the sum of at most three primes, which would imply what we now call polynomials of degree greater than or equal to 1 with
- **转写说明:** clean mathematical typography

### F9. mathematical-expression · PDF p.367 · `high`

$$
f_{1}(n)f_{2}(n) \cdot \cdot \cdot f_{k}(n)
$$

- **原始转写:** `f1(n)f2(n) · · · fk(n)`
- **英文上下文:** always divides at least one of the polynomial values, so they can be simultaneously prime just finitely often
- **转写说明:** clean mathematical typography

### F10. equation-or-identity · PDF p.367 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
\omega (p) = 2 for all odd primes f_{1}(t) = t, f_{2}(t) = t p +.) If 2 with \omega (p) \omega ( =2) p = then 1 and p
```

- **原始转写:** `ω(p) = 2 for all odd primes f1(t) = t, f2(t) = t p +.) If 2 with ω(p) ω(=2) p = then 1 and p`
- **英文上下文:** always divides at least one of the polynomial values, so they can be simultaneously prime just finitely often
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F11. equation-or-identity · PDF p.367 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
f_{1}(t) = t, f_{2}(t) = t +
```

- **原始转写:** `f1(t) = t, f2(t) = t +`
- **英文上下文:** (an example of this is when f1(t) = t, f2(t) = t + 1, in
- **转写说明:** expression appears truncated

### F12. equation-or-identity · PDF p.367 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
\omega (2) =
```

- **原始转写:** `ω(2) =`
- **英文上下文:** which case ω(2) = 2). Otherwise we have an admissi-
- **转写说明:** expression appears truncated

### F13. mathematical-expression · PDF p.367 · `high`

$$
f_{1}(n), f_{2}(n),..., f_{k}(n)
$$

- **原始转写:** `f1(n), f2(n),..., fk(n)`
- **英文上下文:** ble set of polynomials for which we predict that the number of integers n less than x for which all of p prime x
- **转写说明:** clean mathematical typography

### F14. mathematical-expression · PDF p.367 · `high`

$$
(1( -1 -\omega (p)/p)1/p)^{k}
$$

- **原始转写:** `(1(-1 -ω(p)/p)1/p)k`
- **英文上下文:** ble set of polynomials for which we predict that the number of integers n less than x for which all of p prime x
- **转写说明:** clean mathematical typography

### F15. mathematical-expression · PDF p.367 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
|f_{1}(x)| \log |f_{2}(x)| \cdot \cdot \cdot \log |f_{k}(x)|
```

- **原始转写:** `|f1(x)| log |f2(x)| · · · log |fk(x)|`
- **英文上下文:** (15) × once x is sufficiently large. One can use a similar heuristic to make predictions in Goldbach’s conjecture, that
- **转写说明:** clean mathematical typography

### F16. equation-or-identity · PDF p.367 · `high`

$$
p + q = 2N
$$

- **原始转写:** `p + q = 2N`
- **英文上下文:** p + q = 2N. Again, these predictions are very well
- **转写说明:** clean mathematical typography

### F17. mathematical-expression · PDF p.367 · `high`

$$
qt+a
$$

- **原始转写:** `qt+a`
- **英文上下文:** nomials qt+a (in other words, for primes in arithmetic
- **转写说明:** clean mathematical typography

### F18. mathematical-expression · PDF p.367 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
at^{2} + btu + cu^{2} \in
```

- **原始转写:** `at2+ btu + cu2∈`
- **英文上下文:** progressions) and for admissible at2+ btu + cu2∈
- **转写说明:** clean mathematical typography

### F19. mathematical-expression · PDF p.367 · `high`

$$
t^{2} + u^{4}
$$

- **原始转写:** `t2+ u4`
- **英文上下文:** for the polynomial t2+ u4, and then Heath-Brown did
- **转写说明:** clean mathematical typography

### F20. mathematical-expression · PDF p.367 · `high`

$$
a, a+d, a+2d,..., a+(k-1)d
$$

- **原始转写:** `a, a+d, a+2d,..., a+(k-1)d`
- **英文上下文:** which states that for every k there are infinitely many k-term arithmetic progressions of primes: that is, pairs are all prime. Green and Tao are currently hard at work attempting to show that the number of k-term arith-
- **转写说明:** clean mathematical typography


## 定理、命题与理论陈述

### T1. 猜想 · PDF p.366-367 · `high`

**中文导读：** 这是“Very Small Gaps between Primes”条目中的猜想。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> In a similar vein is Goldbach’s conjecture from the 1760s: is it true that every even integer greater than 2 is the sum of two primes?

### T2. 猜想 · PDF p.366-367 · `high`

**中文导读：** 这是“Very Small Gaps between Primes”条目中的猜想。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> He asked Euler, in a letter in the 1760s, whether every integer greater than 1 can be written as the sum of at most three primes, which would imply what we now call the “Goldbach conjecture.” In the 1920s Vinogradov showed that every sufficiently large odd integer can be written as the sum of three primes (and thus every sufficiently large even integer can be written as the sum of four primes).

### T3. 猜想 · PDF p.366-367 · `high`

**中文导读：** 这是“Very Small Gaps between Primes”条目中的猜想。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Adjusting our formula for each prime p we end up with the prediction # {q ⩽ x : q and q + 2 both prime} (1 - 2 /p) x (log x) 2. ∼ 2 (1 - 1 /p) 2 p an odd prime This is known as the asymptotic twin prime conjecture.

### T4. 猜想 · PDF p.366-367 · `high`

**中文导读：** 这是“Very Small Gaps between Primes”条目中的猜想。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> One can use a similar heuristic to make predictions in Goldbach’s conjecture, that is, for the number of pairs of primes p, q for which p + q = 2 N.

### T5. 猜想 · PDF p.366-367 · `high`

**中文导读：** 这是“Very Small Gaps between Primes”条目中的猜想。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> There are just a few cases of conjecture (15) that have been proved.

### T6. 定理 · PDF p.366-367 · `high`

**中文导读：** 这是“Very Small Gaps between Primes”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Modifications of the proof of the prime number theorem give such a result for admissible polynomials qt + a (in other words, for primes in arithmetic progressions) and for admissible at 2 + btu + cu 2 ∈ Z [t, u] (as well as some other polynomials in two variables of degree two).

### T7. 理论陈述 · PDF p.366-367 · `medium`

**中文导读：** 这是“Very Small Gaps between Primes”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Another truly extraordinary breakthrough occurred recently with a result of Green and Tao, proved in 2004, which states that for every k there are infinitely many k -term arithmetic progressions of primes: that is, pairs of integers a, d such that a, a + d, a + 2 d,..., a + (k - 1)d are all prime.


## 数学概念清单

- **twin 素数 — twin primes** · PDF p.366
- **asymptotic twin prime 猜想 — asymptotic twin prime conjecture** · PDF p.366
- **在多数二 — at most two** · PDF p.366
- **admissi — admissi-** · PDF p.367
- **ble 集合 — ble set** · PDF p.367

## 展开的原书交叉引用

本条目没有检测到显式方括号交叉引用。

## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
