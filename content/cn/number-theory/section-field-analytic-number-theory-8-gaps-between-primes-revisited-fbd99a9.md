---
id: section-field-analytic-number-theory-8-gaps-between-primes-revisited-fbd99a9
lang: cn
name: 再论素数间隔
name_other: Gaps between Primes Revisited
name_cn: 再论素数间隔
name_en: Gaps between Primes Revisited
kind: section
kind_label: 原文章节
branch: number-theory
branch_name: 数论
summary: 本节围绕“再论素数间隔”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“解析数论”以及数论知识体系中的位置。
summary_cn: 本节围绕“再论素数间隔”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“解析数论”以及数论知识体系中的位置。
summary_en: Within “Analytic Number Theory,” this section develops the topic's definitions, questions, examples, and conceptual
  relationships for “Gaps between Primes Revisited.” It is indexed as part of Number Theory and connected to the source hierarchy
  and every explicit cross-reference detected in the book.
intuition: ''
objects:
- repel
- 所有方面
key_ideas: []
questions:
- 整数解是否存在？
- 素数如何分布？
- 局部信息能否决定整体解？
section: IV.2 §8
book_page: 344
book_page_end: 345
pdf_page: 367
pdf_page_end: 368
author: Andrew Granville
status: null
status_cn: null
status_en: null
level: 3
value: 2.45
color: '#facc15'
keywords:
- 再论素数间隔
- Gaps between Primes Revisited
- IV.2 §8
- 解析数论
- Analytic Number Theory
- repel
- 所有方面
source_synopsis_en: ''
outline: []
parent: field-analytic-number-theory
parent_article: field-analytic-number-theory
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: 14bb1e3a70c68db88c33354842ce72b2c22b0d58babf3822f6afe665aac1c1bd
source_character_count: 3519
content_path: cn/number-theory/section-field-analytic-number-theory-8-gaps-between-primes-revisited-fbd99a9.md
relations:
- target: field-analytic-number-theory
  type: belongs_to
  label: 归属
  note: “再论素数间隔”是“解析数论”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: section-article-i-3-some-fundamental-mathematical-definitions-4-3-eigenvalues-and-eigenvectors-49008f3
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“再论素数间隔”显式引用“Eigenvalues and Eigenvectors（I.3 §4.3）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 368
  count: 1
  evidence_en:
  - Analytic Number Theory [I.3 §4.3] of random hermitian matrices [III.50 §3]. There is now substantial computational and
    theoret-
- target: section-concept-linear-operators-3-properties-of-operators-defined-on-a-hilbert-spa-0053464
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“再论素数间隔”显式引用“Properties of Operators Defined on a Hilbert Space（III.50 §3）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 368
  count: 1
  evidence_en:
  - Analytic Number Theory [I.3 §4.3] of random hermitian matrices [III.50 §3]. There is now substantial computational and
    theoret-
math_content_version: 0.5.0
source_catalog_id: section-field-analytic-number-theory-8-gaps-between-primes-revisited-fbd99a9
definition_count: 2
theory_statement_count: 2
formula_count: 18
concept_marker_count: 2
expanded_reference_count: 2
formula_confidence:
  low: 6
  high: 11
  medium: 1
---

# 再论素数间隔

> English: **Gaps between Primes Revisited**

## 概览

本节围绕“再论素数间隔”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“解析数论”以及数论知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**数论**
- 原书位置：**IV.2 §8**
- 书中页码：**344**
- PDF 页码：**367**
- 作者：**Andrew Granville**
- 所属文章：**解析数论** / Analytic Number Theory

## 核心问题

- 整数解是否存在？
- 素数如何分布？
- 局部信息能否决定整体解？

## 直接联系

- **归属** → **解析数论**：“再论素数间隔”是“解析数论”之下的原文章节节点。
- **书内交叉引用** → **特征值与特征向量**：原书在“再论素数间隔”中显式指向“特征值与特征向量”（聚合 1 次）。
- **书内交叉引用** → **希尔伯特空间上算子的性质**：原书在“再论素数间隔”中显式指向“希尔伯特空间上算子的性质”（聚合 1 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# Gaps between Primes Revisited：完整数学理论卡

> English: **Gaps between Primes Revisited**

## 来源与覆盖

- **原书位置:** IV.2 §8
- **数学分支:** number-theory
- **定义陈述:** 2
- **理论陈述:** 2
- **公式:** 18
- **概念标记:** 2
- **显式引用:** 2

## 严谨定义与定义性陈述

### D1. Definition 1

- **英文术语:** Definition 1
- **证据位置:** PDF p.367-368; confidence `medium`

**中文结构化表述：** “”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> This has recently been extended to support the prediction that, as we vary x from X to 2 X, the number of primes in the interval [x, x + y] is normally distributed with x + y mean (1 / log t) d t and variance (1 - δ)y/ log x, x where δ is some constant strictly between 0 and 1 and we take y to be x δ.

### D2. repel

- **英文术语:** repel
- **证据位置:** PDF p.367-368; confidence `medium`

**中文结构化表述：** “repel”的严格含义由下列英文陈述给出。

**原文严谨表述：**

> This means that there are far fewer pairs of zeros of ζ(s) that are close together than one might expect, which we express informally by saying that the zeros of ζ(s) repel one another.


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. mathematical-expression · PDF p.367 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
[x, x+\lambda
```

- **原始转写:** `[x, x+λ`
- **英文上下文:** tion of intervals [x, x+λ log x] which contain exactly k
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F2. mathematical-expression · PDF p.367 · `high`

$$
\lambda ^{- \lambda k}/k
$$

- **原始转写:** `-λλk/k`
- **英文上下文:** primes is close to e-λλk/k! (as was also deduced, in sec-
- **转写说明:** clean mathematical typography

### F3. mathematical-expression · PDF p.367 · `high`

$$
[x, x + y]
$$

- **原始转写:** `[x, x + y]`
- **英文上下文:** in the interval [x, x + y] is normally distributed with
- **转写说明:** clean mathematical typography

### F4. mathematical-expression · PDF p.367 · `high`

$$
(^{x + y}1/ \log t) dt
$$

- **原始转写:** `x+y(1/ log t) dt`
- **英文上下文:** that, as we vary x from X to 2X, the number of primes in the interval [x, x + y] is normally distributed with x where δ is some constant strictly between 0 and 1 and
- **转写说明:** clean mathematical typography

### F5. mathematical-expression · PDF p.367 · `medium`

$$
(1 -\delta )y/ \log x,
$$

- **原始转写:** `(1 -δ)y/ log x,`
- **英文上下文:** that, as we vary x from X to 2X, the number of primes in the interval [x, x + y] is normally distributed with x where δ is some constant strictly between 0 and 1 and
- **转写说明:** fragment, residual prose, or long multi-line expression

### F6. inequality · PDF p.367 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
y >\sqrt{}x
```

- **原始转写:** `y >√x`
- **英文上下文:** When y >√x the Riemann zeta function supplies
- **转写说明:** clean mathematical typography

### F7. mathematical-expression · PDF p.367 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
[x, x + y)
```

- **原始转写:** `[x, x + y)`
- **英文上下文:** [x, x + y) via the explicit formula (7). Indeed, when we
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F8. inequality · PDF p.367 · `high`

$$
p_{x < p \le x + y} -y
$$

- **原始转写:** `x < p ⩽x+y p -y`
- **英文上下文:** 2X \sum using the explicit formula we obtain a sum of terms
- **转写说明:** clean mathematical typography

### F9. mathematical-expression · PDF p.367 · `high`

$$
(\gamma _{j}-\gamma _{k})
$$

- **原始转写:** `(γj-γk)`
- **英文上下文:** xi(γj-γk)dx. Here we are assuming the
- **转写说明:** clean mathematical typography

### F10. inequality · PDF p.367 · `low`

$$
< \gamma _{1} < \gamma _{2} < \cdot \cdot \cdot
$$

- **原始转写:** `< γ1 < γ2 < · · ·`
- **英文上下文:** 2± iγn with 0 < γ1 < γ2 < · · ·. This sum is domi-
- **转写说明:** expression appears truncated

### F11. mathematical-expression · PDF p.367 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
|\gamma _{j} -\gamma _{k}|
```

- **原始转写:** `|γj -γk|`
- **英文上下文:** for which |γj -γk| is small (in which case there is lit-
- **转写说明:** clean mathematical typography

### F12. equation-or-identity · PDF p.367 · `high`

$$
f_{j}(t) = t + a_{j}
$$

- **原始转写:** `fj(t) = t + aj`
- **英文上下文:** prediction (15) (with fj(t) = t + aj) that the propor-
- **转写说明:** clean mathematical typography

### F13. mathematical-expression · PDF p.368 · `high`

$$
+ r \times (-1)
$$

- **原始转写:** `+ r × (-1)`
- **英文上下文:** we have counted 1 + r × (-1) for the contribution of n
- **转写说明:** clean mathematical typography

### F14. mathematical-expression · PDF p.368 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
+ r \times (-1) +
```

- **原始转写:** `+ r × (-1) +`
- **英文上下文:** divide m. We have now counted 1 + r × (-1) +
- **转写说明:** expression appears truncated

### F15. mathematical-expression · PDF p.368 · `high`

$$
(1 -1)^{r}
$$

- **原始转写:** `(1 -1)r`
- **英文上下文:** For each n ∈S we end up counting (1 -1)rfor
- **转写说明:** clean mathematical typography

### F16. mathematical-expression · PDF p.368 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
|\zeta (^{1}
```

- **原始转写:** `|ζ(1`
- **英文上下文:** big does ζ(s) get on the \int of (m, n). Expanding this sum with the binomial the- 2+ it)| gets larger than
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F17. equation-or-identity · PDF p.368 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
\chi _{m} (n) = 1 if (n, m) =
```

- **原始转写:** `χm(n) = 1 if (n, m) =`
- **英文上下文:** orem we may reexpress this identity as follows. Let close to T, and that it gets no larger than log T. However, it is unclear, even if we do not insist on a rigorous proof, whether the true maximal order is nearer the
- **转写说明:** expression appears truncated

### F18. mathematical-expression · PDF p.368 · `high`

$$
(-1)^{\omega (m)}
$$

- **原始转写:** `(-1)ω(m)`
- **英文上下文:** divisible by the square of a prime and equals (-1)ω(m)
- **转写说明:** clean mathematical typography


## 定理、命题与理论陈述

### T1. 公式性陈述 · PDF p.367-368 · `medium`

**中文导读：** 这是“Gaps between Primes Revisited”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> When y > √ x the Riemann zeta function supplies information on the distribution of primes in intervals [x, x + y) via the explicit formula (7).

### T2. 公式性陈述 · PDF p.367-368 · `medium`

**中文导读：** 这是“Gaps between Primes Revisited”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Indeed, when we compute the “variance” 2 X (15) ∑ log p - y d x X X p prime, x < p ⩽ x + y using the explicit formula we obtain a sum of terms 2 X x i (γ j - γ k) d x.


## 数学概念清单

- **repel — repel** · PDF p.367
- **所有方面 — in all aspects** · PDF p.367

## 展开的原书交叉引用

### R1. Eigenvalues and Eigenvectors (I.3 §4.3)

- **对应英文:** Eigenvalues and Eigenvectors
- **图谱节点:** `section-article-i-3-some-fundamental-mathematical-definitions-4-3-eigenvalues-and-eigenvectors-49008f3`
- **出现次数:** 1
- **证据 PDF 页:** 368
> 原文在 PDF 第 368 页显式引用“Eigenvalues and Eigenvectors（I.3 §4.3）”。

### R2. Properties of Operators Defined on a Hilbert Space (III.50 §3)

- **对应英文:** Properties of Operators Defined on a Hilbert Space
- **图谱节点:** `section-concept-linear-operators-3-properties-of-operators-defined-on-a-hilbert-spa-0053464`
- **出现次数:** 1
- **证据 PDF 页:** 368
> 原文在 PDF 第 368 页显式引用“Properties of Operators Defined on a Hilbert Space（III.50 §3）”。


## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
