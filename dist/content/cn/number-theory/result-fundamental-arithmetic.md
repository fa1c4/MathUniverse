---
id: result-fundamental-arithmetic
lang: cn
name: 算术基本定理
name_other: Fundamental Theorem of Arithmetic
name_cn: 算术基本定理
name_en: Fundamental Theorem of Arithmetic
kind: theorem
kind_label: 定理
branch: number-theory
branch_name: 数论
summary: 每个大于 1 的整数都能且只能以一种方式分解为素数乘积，忽略顺序。
summary_cn: 每个大于 1 的整数都能且只能以一种方式分解为素数乘积，忽略顺序。
summary_en: This result entry situates Fundamental Theorem of Arithmetic in its mathematical setting. It records whether the
  item is a theorem, conjecture, paradox, or problem, why it matters, and which concepts and fields it connects.
intuition: ''
objects:
- 非
- See
key_ideas: []
questions:
- 整数解是否存在？
- 素数如何分布？
section: V.14
book_page: 699
book_page_end: 700
pdf_page: 722
pdf_page_end: 723
author: null
status: 已证明
status_cn: 已证明
status_en: Proved
level: 3
value: 5.5
color: '#facc15'
keywords:
- 算术基本定理
- Fundamental Theorem of Arithmetic
- V.14
- 数论
- Number Theory
- 非
- See
source_synopsis_en: This result entry situates Fundamental Theorem of Arithmetic in its mathematical setting. It records whether
  the item is a theorem, conjecture, paradox, or problem, why it matters, and which concepts and fields it connects.
outline: []
parent: null
parent_article: null
content_status: deep-source-theory-card
translation_quality: curated
source_kind: null
source_sha256: 5b32eda98e333089008461682fde9a9b188a97952916b5d8f692182e916f9892
source_character_count: null
content_path: cn/number-theory/result-fundamental-arithmetic.md
relations:
- target: branch-number-theory
  type: belongs_to
  label: 归属
  note: 算术基本定理主要属于数论。
  directed: true
  weight: 0.55
  hidden: true
  layer: curated
- target: concept-euclidean-algorithm
  type: theorem_about
  label: 定理/问题涉及
  note: 该定理、猜想或问题直接涉及这一对象或分支。
  directed: true
  weight: 1.25
  hidden: false
  layer: curated
- target: core-integers
  type: theorem_about
  label: 定理/问题涉及
  note: 该定理、猜想或问题直接涉及这一对象或分支。
  directed: true
  weight: 1.25
  hidden: false
  layer: curated
- target: concept-modular-arithmetic
  type: theorem_about
  label: 定理/问题涉及
  note: 该定理、猜想或问题直接涉及这一对象或分支。
  directed: true
  weight: 1.25
  hidden: false
  layer: curated
- target: core-prime
  type: theorem_about
  label: 定理/问题涉及
  note: 该定理、猜想或问题直接涉及这一对象或分支。
  directed: true
  weight: 1.25
  hidden: false
  layer: curated
- target: concept-euclidean-algorithm
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“算术基本定理”显式引用“欧几里得算法与连分数（III.22）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 723
  count: 1
  evidence_en:
  - one can write n = qm + r with 0 ⩽ r < | m | . This fact underlies euclid’s algorithm [III.22], which plays an important
    role in the most commonly given proof of
- target: result-quadratic-reciprocity
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“算术基本定理”显式引用“从二次互反律到类域论（V.28）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 723
  count: 1
  evidence_en:
  - See from quadratic reciprocity to class field theory [V.28] V.15
- target: section-article-i-3-some-fundamental-mathematical-definitions-5-5-integration-9b3e904
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“算术基本定理”显式引用“Integration（I.3 §5.5）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 723
  count: 1
  evidence_en:
  - See some fundamental mathematical definitions [I.3 §5.5] Gauss’s Law of Quadratic Reciprocity
- target: section-field-algebraic-numbers-4-rings-and-fields-7a264d5
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“算术基本定理”显式引用“Rings and Fields（IV.1 §4）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 723
  count: 1
  evidence_en:
  - different prime factorizations. For a further discussion of this point see algebraic numbers [IV.1 §§4-8]. What this example
    shows is that any proof of the fun-
math_content_version: 0.5.0
source_catalog_id: result-fundamental-arithmetic
definition_count: 2
theory_statement_count: 6
formula_count: 15
concept_marker_count: 2
expanded_reference_count: 4
formula_confidence:
  low: 11
  high: 4
---

# 算术基本定理

> English: **Fundamental Theorem of Arithmetic**

## 概览

每个大于 1 的整数都能且只能以一种方式分解为素数乘积，忽略顺序。

## 知识地图坐标

- 类型：**定理**
- 分支：**数论**
- 原书位置：**V.14**
- 书中页码：**699**
- PDF 页码：**722**

## 核心问题

- 整数解是否存在？
- 素数如何分布？

## 直接联系

- **归属** → **数论**：算术基本定理主要属于数论。
- **定理/问题涉及** → **欧几里得算法与连分数**：该定理、猜想或问题直接涉及这一对象或分支。
- **定理/问题涉及** → **整数**：该定理、猜想或问题直接涉及这一对象或分支。
- **定理/问题涉及** → **模算术**：该定理、猜想或问题直接涉及这一对象或分支。
- **定理/问题涉及** → **素数**：该定理、猜想或问题直接涉及这一对象或分支。
- **书内交叉引用** → **欧几里得算法与连分数**：原书在“算术基本定理”中显式指向“欧几里得算法与连分数”（聚合 1 次）。
- **书内交叉引用** → **从二次互反律到类域论**：原书在“算术基本定理”中显式指向“从二次互反律到类域论”（聚合 1 次）。
- **书内交叉引用** → **积分**：原书在“算术基本定理”中显式指向“积分”（聚合 1 次）。
- **书内交叉引用** → **环与域**：原书在“算术基本定理”中显式指向“环与域”（聚合 1 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# 算术基本定理：完整数学理论卡

> English: **The Fundamental Theorem of Arithmetic**

## 来源与覆盖

- **原书位置:** V.14
- **数学分支:** number-theory
- **定义陈述:** 2
- **理论陈述:** 6
- **公式:** 15
- **概念标记:** 2
- **显式引用:** 4

## 严谨定义与定义性陈述

### D1. Definition 1

- **英文术语:** Definition 1
- **证据位置:** PDF p.722-723; confidence `medium`

**中文结构化表述：** “”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> These prime numbers are known as the prime factors of the original number and the product itself is the prime factorization.

### D2. Definition 2

- **英文术语:** Definition 2
- **证据位置:** PDF p.722-723; confidence `medium`

**中文结构化表述：** “”的严格含义由下列英文陈述给出。

**原文严谨表述：**

> In practice, what this means is that we generate a sequence of numbers, where each number in the sequence is the previous one divided by its smallest prime factor.


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. mathematical-expression · PDF p.723 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
-5)
```

- **原始转写:** `-5)`
- **英文上下文:** √ that the important property that Z(is an appropriate analogue of the following basic principle for integers: that if m and n are integers, then
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F2. inequality · PDF p.723 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
\le r < |m|
```

- **原始转写:** `⩽r < |m|`
- **英文上下文:** one can write n = qm + r with 0 ⩽r < |m|. This fact
- **转写说明:** clean mathematical typography

### F3. equation-or-identity · PDF p.723 · `high`

$$
n = qm + r
$$

- **原始转写:** `n = qm + r`
- **英文上下文:** one can write n = qm + r with 0 ⩽r < |m|. This fact
- **转写说明:** clean mathematical typography

### F4. equation-or-identity · PDF p.723 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
= 2 \times 2 \times 2 \times 3 \times 7.
```

- **原始转写:** `= 2 × 2 × 2 × 3 × 7.`
- **英文上下文:** we have shown that 168 = 2 × 2 × 2 × 3 × 7.
- **转写说明:** clean mathematical typography

### F5. mathematical-expression · PDF p.723 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
a + b \mathbb{Z}(
```

- **原始转写:** `a + b Z(`
- **英文上下文:** have more than one prime factorization. This structure, √ -5, where a and b are integers. Such numbers can be added and multiplied just like ordinary integers.
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F6. mathematical-expression · PDF p.723 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
(1 + 3 -5) + (6 -7
```

- **原始转写:** `(1 + 3-5) + (6 -7`
- **英文上下文:** √ -5) = 7 -4 -5
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F7. equation-or-identity · PDF p.723 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
-5) = 7 -4
```

- **原始转写:** `-5) = 7 -4`
- **英文上下文:** (1 + 3 -5) + (6 -7 -5 and
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F8. mathematical-expression · PDF p.723 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
(1 + 3
```

- **原始转写:** `(1 + 3`
- **英文上下文:** -5)(6 -7 -5) √
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F9. mathematical-expression · PDF p.723 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
-5)(6 -7 -5)
```

- **原始转写:** `-5)(6 -7-5)`
- **英文上下文:** √ (1 + 3
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F10. mathematical-expression · PDF p.723 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
-5)^{2}
```

- **原始转写:** `-5)2`
- **英文上下文:** √ -5 + 18 -5 -21(
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F11. equation-or-identity · PDF p.723 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
=== 6 111 6 - + 11 +7 11-5- +5 21. \times 5
```

- **原始转写:** `=== 6 111 6 - + 11 +7 11-5- +5 21. × 5`
- **英文上下文:** -5 + 18 -5 -21(In this structure, we can regard a number x = a + √
- **转写说明:** clean mathematical typography

### F12. mathematical-expression · PDF p.723 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
-5 + 18 -5 -21(
```

- **原始转写:** `-5 + 18-5 -21(`
- **英文上下文:** √ -5)2 = 6 -7
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F13. equation-or-identity · PDF p.723 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
x = a +
```

- **原始转写:** `x = a +`
- **英文上下文:** In this structure, we can regard a number x = a +
- **转写说明:** expression appears truncated

### F14. mathematical-expression · PDF p.723 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
either as 2 \times 3 or as (-1 +5 and 1-
```

- **原始转写:** `either as 2 × 3 or as (-1 +5 and 1-`
- **英文上下文:** √ other primes are 1+ -5)(1 - -5), so 6 has two
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F15. mathematical-expression · PDF p.723 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
-5)(1 - -5)
```

- **原始转写:** `-5)(1 --5)`
- **英文上下文:** √ either as 2 × 3 or as (1 + different prime factorizations. For a further discussion of this point see algebraic numbers [IV.1 §§4-8].
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters


## 定理、命题与理论陈述

### T1. 定理 · PDF p.722-723 · `high`

**中文导读：** 这是“算术基本定理”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Arithmetic The fundamental theorem of arithmetic is the assertion that every positive integer can be expressed in exactly one way as a product of prime numbers.

### T2. 理论陈述 · PDF p.722-723 · `medium`

**中文导读：** 这是“算术基本定理”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> This last number shows that the word “product” should be interpreted so as to include the case where there is only one prime involved.

### T3. 定理 · PDF p.722-723 · `high`

**中文导读：** 这是“算术基本定理”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> It is possible to show in a rather precise way that the fundamental theorem of arithmetic is not obvious, by looking at an algebraic structure where the notion of prime factorization makes sense but numbers can have more than one prime factorization.

### T4. 定理 · PDF p.722-723 · `high`

**中文导读：** 这是“算术基本定理”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> What this example shows is that any proof of the fundamental theorem of arithmetic must use some feature √ of Z, the set of integers, that is lacking in Z (- 5).

### T5. 理论陈述 · PDF p.722-723 · `medium`

**中文导读：** 这是“算术基本定理”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> It turns out √ that the important property that Z (- 5) does not have is an appropriate analogue of the following basic principle for integers: that if m and n are integers, then one can write n = qm + r with 0 ⩽ r < | m |.

### T6. 定理 · PDF p.722-723 · `high`

**中文导读：** 这是“算术基本定理”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> The Fundamental Theorem of Calculus See some fundamental mathematical definitions [I.3 §5.5] Gauss’s Law of Quadratic Reciprocity See from quadratic reciprocity to class field theory [V.28] V.15 Gödel’s Theorem


## 数学概念清单

- **非 — not** · PDF p.723
- **See — See** · PDF p.723

## 展开的原书交叉引用

### R1. Integration (I.3 §5.5)

- **对应英文:** Integration
- **图谱节点:** `section-article-i-3-some-fundamental-mathematical-definitions-5-5-integration-9b3e904`
- **出现次数:** 1
- **证据 PDF 页:** 723
> 原文在 PDF 第 723 页显式引用“Integration（I.3 §5.5）”。

### R2. 欧几里得算法与连分数 (III.22)

- **对应英文:** The Euclidean Algorithm and Continued Fractions
- **图谱节点:** `concept-euclidean-algorithm`
- **出现次数:** 1
- **证据 PDF 页:** 723
> 原文在 PDF 第 723 页显式引用“欧几里得算法与连分数（III.22）”。

### R3. Rings and Fields (IV.1 §4)

- **对应英文:** Rings and Fields
- **图谱节点:** `section-field-algebraic-numbers-4-rings-and-fields-7a264d5`
- **出现次数:** 1
- **证据 PDF 页:** 723
> 原文在 PDF 第 723 页显式引用“Rings and Fields（IV.1 §4）”。

### R4. 从二次互反律到类域论 (V.28)

- **对应英文:** From Quadratic Reciprocity to Class Field Theory
- **图谱节点:** `result-quadratic-reciprocity`
- **出现次数:** 1
- **证据 PDF 页:** 723
> 原文在 PDF 第 723 页显式引用“从二次互反律到类域论（V.28）”。


## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
