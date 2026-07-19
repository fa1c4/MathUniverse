---
id: section-field-analytic-number-theory-5-primes-in-short-intervals-d726963
lang: cn
name: 短区间中的素数
name_other: Primes in Short Intervals
name_cn: 短区间中的素数
name_en: Primes in Short Intervals
kind: section
kind_label: 原文章节
branch: number-theory
branch_name: 数论
summary: 本节围绕“短区间中的素数”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“解析数论”以及数论知识体系中的位置。
summary_cn: 本节围绕“短区间中的素数”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“解析数论”以及数论知识体系中的位置。
summary_en: Within “Analytic Number Theory,” this section develops the topic's definitions, questions, examples, and conceptual
  relationships for “Primes in Short Intervals.” It is indexed as part of Number Theory and connected to the source hierarchy
  and every explicit cross-reference detected in the book.
intuition: ''
objects:
- seems
- larger
- Chinese remainder 定理
key_ideas: []
questions:
- 整数解是否存在？
- 素数如何分布？
- 局部信息能否决定整体解？
section: IV.2 §5
book_page: 341
book_page_end: 342
pdf_page: 364
pdf_page_end: 365
author: Andrew Granville
status: null
status_cn: null
status_en: null
level: 3
value: 2.45
color: '#facc15'
keywords:
- 短区间中的素数
- Primes in Short Intervals
- IV.2 §5
- 解析数论
- Analytic Number Theory
- seems
- larger
- Chinese remainder 定理
source_synopsis_en: ''
outline: []
parent: field-analytic-number-theory
parent_article: field-analytic-number-theory
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: 9605d6078a9e930c0339e428c4cdd3be7cd4c49451af00506f3e03260b910548
source_character_count: 6230
content_path: cn/number-theory/section-field-analytic-number-theory-5-primes-in-short-intervals-d726963.md
relations:
- target: field-analytic-number-theory
  type: belongs_to
  label: 归属
  note: “短区间中的素数”是“解析数论”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
math_content_version: 0.5.0
source_catalog_id: section-field-analytic-number-theory-5-primes-in-short-intervals-d726963
definition_count: 2
theory_statement_count: 6
formula_count: 17
concept_marker_count: 3
expanded_reference_count: 0
formula_confidence:
  high: 11
  low: 6
---

# 短区间中的素数

> English: **Primes in Short Intervals**

## 概览

本节围绕“短区间中的素数”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“解析数论”以及数论知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**数论**
- 原书位置：**IV.2 §5**
- 书中页码：**341**
- PDF 页码：**364**
- 作者：**Andrew Granville**
- 所属文章：**解析数论** / Analytic Number Theory

## 核心问题

- 整数解是否存在？
- 素数如何分布？
- 局部信息能否决定整体解？

## 直接联系

- **归属** → **解析数论**：“短区间中的素数”是“解析数论”之下的原文章节节点。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# Primes in Short Intervals：完整数学理论卡

> English: **Primes in Short Intervals**

## 来源与覆盖

- **原书位置:** IV.2 §5
- **数学分支:** number-theory
- **定义陈述:** 2
- **理论陈述:** 6
- **公式:** 17
- **概念标记:** 3
- **显式引用:** 0

## 严谨定义与定义性陈述

### D1. Definition 1

- **英文术语:** Definition 1
- **证据位置:** PDF p.364-365; confidence `medium`

**中文结构化表述：** “”的严格含义由下列英文陈述给出。

**原文严谨表述：**

> Once again, “almost all” means with density tending to 1, rather than “all,” and it is feasible that there are infinitely many counterexamples, though at that time it seemed highly unlikely.

### D2. Definition 2

- **英文术语:** Definition 2
- **证据位置:** PDF p.364-365; confidence `medium`

**中文结构化表述：** “”的严格含义由下列英文陈述给出。

**原文严谨表述：**

> Now let X be the product of all the primes up to z (which means, by the prime number theorem, that log X is about z), and let x be the integer between X and 2 X such that x ≡- a p (mod p) for every p ⩽ z.


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. mathematical-expression · PDF p.364 · `high`

$$
\pi (x + y) -\pi (x) ∼
$$

- **原始转写:** `π(x + y) -π(x) ∼`
- **英文上下文:** y (14) log x 2log x, then
- **转写说明:** clean mathematical typography

### F2. mathematical-expression · PDF p.364 · `high`

$$
x+y
$$

- **原始转写:** `x+y`
- **英文上下文:** (x + y)ρ-xρ tρ-1dt
- **转写说明:** clean mathematical typography

### F3. mathematical-expression · PDF p.364 · `high`

$$
(x + y)^{\rho} -x^{\rho}
$$

- **原始转写:** `(x + y)ρ-xρ`
- **英文上下文:** x+y tρ-1dt ρ
- **转写说明:** clean mathematical typography

### F4. inequality · PDF p.364 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
\le y(x^{x + y} +t y)^{Re}t_{Re (\rho )}^{\rho (\rho ) - 1 -} d^{1}td_{-}t_{1}.
```

- **原始转写:** `⩽y(x x+y +t y)Retρ(ρ)-Re1-(ρ)d1td-t1.`
- **英文上下文:** x+y (x + y)ρ-xρ 2, it has been shown that (14) holds for y
- **转写说明:** clean mathematical typography

### F5. mathematical-expression · PDF p.365 · `high`

$$
p_{n + 1} -p_{n} p^{n + 1} -p^{n}
$$

- **原始转写:** `pn+1 -pnpn+1 -pn`
- **英文上下文:** Branches of Mathematics Table 2 The largest known gaps between primes. log2pn 0.6264
- **转写说明:** clean mathematical typography

### F6. inequality · PDF p.365 · `low`

$$
p_{1} = 2 < p_{2} = 3 < \cdot \cdot \cdot
$$

- **原始转写:** `p1 = 2 < p2 = 3 < · · ·`
- **英文上下文:** Let p1 = 2 < p2 = 3 < · · · be the sequence
- **转写说明:** expression appears truncated

### F7. mathematical-expression · PDF p.365 · `high`

$$
p_{n + 1} -p_{n}
$$

- **原始转写:** `pn+1 -pn`
- **英文上下文:** gaps pn+1 -pn between consecutive primes. Since
- **转写说明:** clean mathematical typography

### F8. inequality · PDF p.365 · `high`

$$
p_{n + 1} -p_{n} > \lambda
$$

- **原始转写:** `pn+1 -pn > λ`
- **英文上下文:** λ times the average, that is pn+1 -pn > λ log pn, is
- **转写说明:** clean mathematical typography

### F9. mathematical-expression · PDF p.365 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
[x, x + \lambda
```

- **原始转写:** `[x, x + λ`
- **英文上下文:** intervals [x, x + λ log x] containing exactly k primes
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F10. mathematical-expression · PDF p.365 · `high`

$$
\lambda ^{- \lambda k}/k
$$

- **原始转写:** `-λλk/k`
- **英文上下文:** is approximately e-λλk/k!, a suggestion which, as we
- **转写说明:** clean mathematical typography

### F11. probability · PDF p.365 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
(p_{n \to \infty n + 1} -p_{n})/(\log p_{n})^{2} =
```

- **原始转写:** `n→∞(pn+1 -pn)/(log pn)2=`
- **英文上下文:** shall see, is supported by other considerations. By looking at the tail of this distribution, Cramér conjecthe evidence we have seems to support this (see table 2). The Gauss-Cramér model does have a big drawback:
- **转写说明:** expression appears truncated

### F12. mathematical-expression · PDF p.365 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
n \equiv a_{p} (
```

- **原始转写:** `n ≡ap (`
- **英文上下文:** least one of the congruences n ≡ap (mod p). Now let
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F13. mathematical-expression · PDF p.365 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
x \equiv -a_{p} (
```

- **原始转写:** `x ≡-ap (`
- **英文上下文:** x ≡-ap (mod p) for every p ⩽z. (This integer exists,
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F14. mathematical-expression · PDF p.365 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
m -x \equiv a_{p} (
```

- **原始转写:** `m -x ≡ap (`
- **英文上下文:** integer less than y, so m -x ≡ap (mod p) for some
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F15. mathematical-expression · PDF p.365 · `high`

$$
p_{n})(
$$

- **原始转写:** `pn)(`
- **英文上下文:** which pn+1 -pn is about (log pn)(log log pn), which is
- **转写说明:** clean mathematical typography

### F16. mathematical-expression · PDF p.365 · `high`

$$
(p_{n \to \infty n + 1} -p_{n})/(\log p_{n})^{2}
$$

- **原始转写:** `n→∞(pn+1 -pn)/(log pn)2`
- **英文上下文:** fact, if one corrects the model to account for divisibility by small primes, one is led to conjecture that 8. Finding large gaps between primes is equivalent to
- **转写说明:** clean mathematical typography

### F17. inequality · PDF p.365 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
\le j \le n
```

- **原始转写:** `⩽j ⩽n`
- **英文上下文:** that n! + j is composite for 2 ⩽j ⩽n, as it is divisi-
- **转写说明:** clean mathematical typography


## 定理、命题与理论陈述

### T1. 定理 · PDF p.364-365 · `high`

**中文导读：** 这是“Primes in Short Intervals”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> If we attempt to prove (14) using the same methods we used in the proof of the prime number theorem, we find ourselves bounding differences between ρ th powers as follows: = x + y (x + y) ρ - x ρ t ρ - 1 d t ρ x x + y t Re (ρ) - 1 d t ⩽ x ⩽ y(x + y) Re (ρ) - 1.

### T2. 猜想 · PDF p.364-365 · `high`

**中文导读：** 这是“Primes in Short Intervals”条目中的猜想。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Since there are these glaring errors in the simpler model, Cramér’s conjecture for the largest gaps between consecutive primes must be treated with a degree of suspicion.

### T3. 猜想 · PDF p.364-365 · `high`

**中文导读：** 这是“Primes in Short Intervals”条目中的猜想。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> And in fact, if one corrects the model to account for divisibility by small primes, one is led to conjecture that lim sup n →∞ (p n + 1 - p n)/(log p n) 2 is greater than 9 Finding large gaps between primes is equivalent to finding long sequences of composite numbers.

### T4. 定理 · PDF p.364-365 · `high`

**中文导读：** 这是“Primes in Short Intervals”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Now let X be the product of all the primes up to z (which means, by the prime number theorem, that log X is about z), and let x be the integer between X and 2 X such that x ≡- a p (mod p) for every p ⩽ z.

### T5. 定理 · PDF p.364-365 · `high`

**中文导读：** 这是“Primes in Short Intervals”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> (This integer exists, by the Chinese remainder theorem.) If m is an integer between x + 1 and x + y, then m - x is a positive integer less than y, so m - x ≡ a p (mod p) for some prime p ⩽ z.

### T6. 猜想 · PDF p.364-365 · `high`

**中文导读：** 这是“Primes in Short Intervals”条目中的猜想。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Using this basic idea, it can be shown that there are infinitely many primes p n for which p n + 1 - p n is about (log p n)(log log p n), which is significantly larger than the average but nowhere close to Cramér’s conjecture.


## 数学概念清单

- **seems — seems** · PDF p.365
- **larger — larger** · PDF p.365
- **Chinese remainder 定理 — Chinese remainder theorem** · PDF p.365

## 展开的原书交叉引用

本条目没有检测到显式方括号交叉引用。

## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
