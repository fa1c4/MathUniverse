---
id: section-field-analytic-number-theory-9-sieve-methods-ee7f7a6
lang: cn
name: 筛法
name_other: Sieve Methods
name_cn: 筛法
name_en: Sieve Methods
kind: section
kind_label: 原文章节
branch: number-theory
branch_name: 数论
summary: 本节围绕“筛法”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“解析数论”以及数论知识体系中的位置。
summary_cn: 本节围绕“筛法”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“解析数论”以及数论知识体系中的位置。
summary_en: Within “Analytic Number Theory,” this section develops the topic's definitions, questions, examples, and conceptual
  relationships for “Sieve Methods.” It is indexed as part of Number Theory and connected to the source hierarchy and every
  explicit cross-reference detected in the book.
intuition: ''
objects:
- 筛法
key_ideas: []
questions:
- 整数解是否存在？
- 素数如何分布？
- 局部信息能否决定整体解？
section: IV.2 §9
book_page: 345
book_page_end: 346
pdf_page: 368
pdf_page_end: 369
author: Andrew Granville
status: null
status_cn: null
status_en: null
level: 3
value: 2.45
color: '#facc15'
keywords:
- 筛法
- Sieve Methods
- IV.2 §9
- 解析数论
- Analytic Number Theory
source_synopsis_en: ''
outline: []
parent: field-analytic-number-theory
parent_article: field-analytic-number-theory
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: 563ea462e8c0f1da5447f62e8de0d8a4f82f46b2451e4f382f303560854bb136
source_character_count: 5611
content_path: cn/number-theory/section-field-analytic-number-theory-9-sieve-methods-ee7f7a6.md
relations:
- target: field-analytic-number-theory
  type: belongs_to
  label: 归属
  note: “筛法”是“解析数论”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
math_content_version: 0.5.0
source_catalog_id: section-field-analytic-number-theory-9-sieve-methods-ee7f7a6
definition_count: 0
theory_statement_count: 3
formula_count: 15
concept_marker_count: 1
expanded_reference_count: 0
formula_confidence:
  high: 8
  low: 4
  medium: 3
---

# 筛法

> English: **Sieve Methods**

## 概览

本节围绕“筛法”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“解析数论”以及数论知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**数论**
- 原书位置：**IV.2 §9**
- 书中页码：**345**
- PDF 页码：**368**
- 作者：**Andrew Granville**
- 所属文章：**解析数论** / Analytic Number Theory

## 核心问题

- 整数解是否存在？
- 素数如何分布？
- 局部信息能否决定整体解？

## 直接联系

- **归属** → **解析数论**：“筛法”是“解析数论”之下的原文章节节点。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# Sieve Methods：完整数学理论卡

> English: **Sieve Methods**

## 来源与覆盖

- **原书位置:** IV.2 §9
- **数学分支:** number-theory
- **定义陈述:** 0
- **理论陈述:** 3
- **公式:** 15
- **概念标记:** 1
- **显式引用:** 0

## 严谨定义与定义性陈述

本条目未检测到显式定义句；请结合下方理论陈述与公式阅读。

## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. mathematical-expression · PDF p.368 · `high`

$$
\mu (d),_{d | (m,n)}
$$

- **原始转写:** `d|(m,n)μ(d),`
- **英文上下文:** \sum χm(n) =
- **转写说明:** clean mathematical typography

### F2. equation-or-identity · PDF p.368 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
\chi _{m} (n) =
```

- **原始转写:** `χm(n) =`
- **英文上下文:** × 1 \sum μ(d), d|(m,n)
- **转写说明:** expression appears truncated

### F3. mathematical-expression · PDF p.368 · `medium`

$$
\mu (d),
$$

- **原始转写:** `μ(d),`
- **英文上下文:** \sum μ(d) ⩽χm(n) ⩽ d|(m,n)
- **转写说明:** fragment, residual prose, or long multi-line expression

### F4. inequality · PDF p.368 · `high`

$$
\mu (d) \le \chi _{m} (n) \le
$$

- **原始转写:** `μ(d) ⩽χm(n) ⩽`
- **英文上下文:** \sum μ(d), d|(m,n)
- **转写说明:** clean mathematical typography

### F5. mathematical-expression · PDF p.368 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
k-tuples of primes n + a_{1}, n + a_{2}, . . . , n + a_{k}).
```

- **原始转写:** `k-tuples of primes n + a1, n + a2,..., n + ak).`
- **英文上下文:** may be obtained from as one might wish to many natural questions (such as However, one can go back to sieve methods, which are modifications of the sieve of Eratosthenes, and at least
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F6. mathematical-expression · PDF p.368 · `medium`

$$
d|(m,n)
$$

- **原始转写:** `d|(m,n)`
- **英文上下文:** μ(d) ⩽χm(n) ⩽ μ(d), d|(m,n) ω(d)⩽2k+1
- **转写说明:** fragment, residual prose, or long multi-line expression

### F7. inequality · PDF p.368 · `high`

$$
\omega (d)\le 2k
$$

- **原始转写:** `ω(d)⩽2k`
- **英文上下文:** d|(m,n) ω(d)⩽2k+1
- **转写说明:** clean mathematical typography

### F8. inequality · PDF p.368 · `high`

$$
\omega (d)\le 2k+1
$$

- **原始转写:** `ω(d)⩽2k+1`
- **英文上下文:** d|(m,n) ω(d)⩽2k
- **转写说明:** clean mathematical typography

### F9. mathematical-expression · PDF p.368 · `high`

$$
n \in S.
$$

- **原始转写:** `n ∈S.`
- **英文上下文:** which holds for any k ⩾0, by summing over all n ∈S.
- **转写说明:** clean mathematical typography

### F10. inequality · PDF p.368 · `high`

$$
N < n \le 2N
$$

- **原始转写:** `N < n ⩽2N`
- **英文上下文:** n, n + 2 with N < n ⩽2N. One possibility would be
- **转写说明:** clean mathematical typography

### F11. mathematical-expression · PDF p.368 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
n, n +
```

- **原始转写:** `n, n +`
- **英文上下文:** n, n + 2 with N < n ⩽2N. One possibility would be
- **转写说明:** expression appears truncated

### F12. mathematical-expression · PDF p.368 · `high`

$$
(2N)^{1 / 2}
$$

- **原始转写:** `(2N)1/2`
- **英文上下文:** y to be (2N)1/2, then this method would exactly count
- **转写说明:** clean mathematical typography

### F13. mathematical-expression · PDF p.368 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
p, p +
```

- **原始转写:** `p, p +`
- **英文上下文:** twin primes p, p + 2; indeed, the sum of 1/p, over all
- **转写说明:** expression appears truncated

### F14. inequality · PDF p.369 · `high`

$$
\chi _{m} (n) \le _{d | n}
$$

- **原始转写:** `χm(n) ⩽d|n`
- **英文上下文:** the property that \sum Summing over the appropriate n one then finds the optimal solution by minimizing the resulting quad-
- **转写说明:** clean mathematical typography

### F15. mathematical-expression · PDF p.369 · `medium`

$$
2x/\phi (q) \log(x/q).
$$

- **原始转写:** `2x/φ(q) log(x/q).`
- **英文上下文:** • the number of primes less than x in an arithmetic progression mod q is never greater than Notice that in each case the log in the denominator is of the number of integers being considered (y and
- **转写说明:** fragment, residual prose, or long multi-line expression


## 定理、命题与理论陈述

### T1. 理论陈述 · PDF p.368-369 · `medium`

**中文导读：** 这是“Sieve Methods”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> (However, the bounds given by these methods become less accurate as the power gets closer to 1 2.) In the 1920s Brun showed how to make the principle of inclusion-exclusion into a useful tool in this type of question.

### T2. 理论陈述 · PDF p.368-369 · `medium`

**中文导读：** 这是“Sieve Methods”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> This principle is best exhibited when counting the number of integers n in a set S that are coprime to given integer m.

### T3. 定理 · PDF p.368-369 · `high`

**中文导读：** 这是“Sieve Methods”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Expanding this sum with the binomial theorem we may reexpress this identity as follows.


## 数学概念清单

- **筛法 — sieve methods** · PDF p.368

## 展开的原书交叉引用

本条目没有检测到显式方括号交叉引用。

## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
