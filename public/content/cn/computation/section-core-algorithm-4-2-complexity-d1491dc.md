---
id: section-core-algorithm-4-2-complexity-d1491dc
lang: cn
name: 复杂性
name_other: Complexity
name_cn: 复杂性
name_en: Complexity
kind: section
kind_label: 原文章节
branch: computation
branch_name: 计算、算法与数值
summary: 本节围绕“复杂性”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“算法的发展”以及计算、算法与数值知识体系中的位置。
summary_cn: 本节围绕“复杂性”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“算法的发展”以及计算、算法与数值知识体系中的位置。
summary_en: Within “Algorithms,” this section develops the topic's definitions, questions, examples, and conceptual relationships
  for “Complexity.” It is indexed as part of Computation, Algorithms & Numerics and connected to the source hierarchy and
  every explicit cross-reference detected in the book.
intuition: ''
objects:
- 复杂性
- time 复杂性
- 空间复杂性
- 复杂性理论
- 欧几里得的算法的复杂性
- randomness
- 量子算法
- pseudorandom
key_ideas: []
questions:
- 问题是否可计算？
- 算法需要多少时间和空间？
- 近似误差是否稳定？
section: II.4 §4.2
book_page: 114
book_page_end: 115
pdf_page: 137
pdf_page_end: 138
author: Jean-Luc Chabert
status: null
status_cn: null
status_en: null
level: 4
value: 1.9200000000000002
color: '#8b5cf6'
keywords:
- 复杂性
- Complexity
- II.4 §4.2
- 算法的发展
- Algorithms
- time 复杂性
- 空间复杂性
- 复杂性理论
- 欧几里得的算法的复杂性
- randomness
- 量子算法
- pseudorandom
source_synopsis_en: ''
outline: []
parent: section-core-algorithm-4-properties-of-algorithms-0ed51aa
parent_article: history-algorithms
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: 5d7a30037705779b5c9a0fad4809426c3a0d4c6509d7eed24dc0a2616e8d5828
source_character_count: 4239
content_path: cn/computation/section-core-algorithm-4-2-complexity-d1491dc.md
relations:
- target: section-core-algorithm-4-properties-of-algorithms-0ed51aa
  type: belongs_to
  label: 归属
  note: “复杂性”是“算法的性质”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: field-computational-complexity
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“复杂性”显式引用“计算复杂性（IV.20）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 137
  count: 1
  evidence_en:
  - out various tasks. It is discussed in detail in computational complexity [IV.20]—here we shall give a hint of it by examining
    the complexity of one algorithm.
math_content_version: 0.5.0
source_catalog_id: section-core-algorithm-4-2-complexity-d1491dc
definition_count: 0
theory_statement_count: 1
formula_count: 15
concept_marker_count: 8
expanded_reference_count: 1
formula_confidence:
  high: 9
  low: 6
---

# 复杂性

> English: **Complexity**

## 概览

本节围绕“复杂性”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“算法的发展”以及计算、算法与数值知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**计算、算法与数值**
- 原书位置：**II.4 §4.2**
- 书中页码：**114**
- PDF 页码：**137**
- 作者：**Jean-Luc Chabert**
- 所属文章：**算法的发展** / Algorithms

## 核心问题

- 问题是否可计算？
- 算法需要多少时间和空间？
- 近似误差是否稳定？

## 直接联系

- **归属** → **算法的性质**：“复杂性”是“算法的性质”之下的原文章节节点。
- **书内交叉引用** → **计算复杂性**：原书在“复杂性”中显式指向“计算复杂性”（聚合 1 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# Complexity：完整数学理论卡

> English: **Complexity**

## 来源与覆盖

- **原书位置:** II.4 §4.2
- **数学分支:** computation
- **定义陈述:** 0
- **理论陈述:** 1
- **公式:** 15
- **概念标记:** 8
- **显式引用:** 1

## 严谨定义与定义性陈述

本条目未检测到显式定义句；请结合下方理论陈述与公式阅读。

## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. inequality · PDF p.137 · `high`

$$
< b \le a
$$

- **原始转写:** `< b ⩽a`
- **英文上下文:** is that if 0 < b ⩽a, then the remainder in the divi-
- **转写说明:** clean mathematical typography

### F2. inequality · PDF p.137 · `high`

$$
b \ge a/
$$

- **原始转写:** `b ⩾a/`
- **英文上下文:** if b ⩾a/2 then the remainder is a -b, which is at
- **转写说明:** clean mathematical typography

### F3. inequality · PDF p.137 · `high`

$$
b \le a/
$$

- **原始转写:** `b ⩽a/`
- **英文上下文:** most a/2, whereas if b ⩽a/2 then we know that the
- **转写说明:** clean mathematical typography

### F4. equation-or-identity · PDF p.138 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
= 5 \times 38 -9 \times
```

- **原始转写:** `= 5 × 38 -9 ×`
- **英文上下文:** Rearranging this, we find that 1 = 5 × 38 -9 × 21, and
- **转写说明:** expression appears truncated

### F5. equation-or-identity · PDF p.138 · `high`

$$
ua + vb = d
$$

- **原始转写:** `ua + vb = d`
- **英文上下文:** such that ua + vb = d. However, a closer look at it
- **转写说明:** clean mathematical typography

### F6. equation-or-identity · PDF p.138 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
f (n) =
```

- **原始转写:** `f (n) =`
- **英文上下文:** between 1030and 1031have f (n) = 0. There does not
- **转写说明:** expression appears truncated

### F7. equation-or-identity · PDF p.138 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
a = 38, b =
```

- **原始转写:** `a = 38, b =`
- **英文上下文:** set a = 38, b = 21, and find integers u and v such that
- **转写说明:** expression appears truncated

### F8. equation-or-identity · PDF p.138 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
38u + 21v =
```

- **原始转写:** `38u + 21v =`
- **英文上下文:** 38u + 21v = 1. We begin by writing down the first step
- **转写说明:** expression appears truncated

### F9. equation-or-identity · PDF p.138 · `high`

$$
38 = 1 \times 21 + 17.
$$

- **原始转写:** `38 = 1 × 21 + 17.`
- **英文上下文:** as there are so many numbers between 1030and 1031. However, if one chooses a random sample of 10 000 numbers between 1030and 1031and does the calcula- This tells us that 17 = 38 -21. Now we write down the
- **转写说明:** clean mathematical typography

### F10. equation-or-identity · PDF p.138 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
= 38 -
```

- **原始转写:** `= 38 -`
- **英文上下文:** This tells us that 17 = 38 -21. Now we write down the
- **转写说明:** expression appears truncated

### F11. equation-or-identity · PDF p.138 · `high`

$$
21 = 1 \times 17 + 4.
$$

- **原始转写:** `21 = 1 × 17 + 4.`
- **英文上下文:** second step: the proportion of those numbers with f (n) = 0 will be roughly the same as the proportion of all numbers in We know how to write 17 in terms of 38 and 21, so let
- **转写说明:** clean mathematical typography

### F12. probability · PDF p.138 · `high`

$$
21 = 1 \times (38 -21) + 4.
$$

- **原始转写:** `21 = 1 × (38 -21) + 4.`
- **英文上下文:** absolute certainty but instead are satisfied with a very small error probability, then you can achieve your goal with much more modest computational resources. Rearranging this, we discover that 4 = 2×21-38. Now
- **转写说明:** clean mathematical typography

### F13. equation-or-identity · PDF p.138 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
= 2\times 21-
```

- **原始转写:** `= 2×21-`
- **英文上下文:** Rearranging this, we discover that 4 = 2×21-38. Now
- **转写说明:** expression appears truncated

### F14. equation-or-identity · PDF p.138 · `high`

$$
17 = 4 \times 4 + 1.
$$

- **原始转写:** `17 = 4 × 4 + 1.`
- **英文上下文:** we write down the third step of Euclid’s algorithm: 5.1.1 How, though, does one use a deterministic computer to We know how to write 17 and 4 in terms of 38 and 21,
- **转写说明:** clean mathematical typography

### F15. equation-or-identity · PDF p.138 · `high`

$$
38 -21 = 4 \times (2 \times 21 -38) + 1.
$$

- **原始转写:** `38 -21 = 4 × (2 × 21 -38) + 1.`
- **英文上下文:** so let us substitute again: 1031? The answer is that one does not in fact need to: it is almost always good enough to make a pseudorandom Modern Aspects of Algorithms
- **转写说明:** clean mathematical typography


## 定理、命题与理论陈述

### T1. 理论陈述 · PDF p.137-138 · `medium`

**中文导读：** 这是“Complexity”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> This implies that the number of divisions needed is never more than log φ a + 1, where φ is the golden ratio.


## 数学概念清单

- **复杂性 — complexity** · PDF p.137
- **time 复杂性 — time complexity** · PDF p.137
- **空间复杂性 — space complexity** · PDF p.137
- **复杂性理论 — Complexity theory** · PDF p.137
- **欧几里得的算法的复杂性 — The Complexity of Euclid’s Algorithm** · PDF p.137
- **randomness — randomness** · PDF p.138
- **量子算法 — quantum algorithm** · PDF p.138
- **pseudorandom — pseudorandom** · PDF p.138

## 展开的原书交叉引用

### R1. 计算复杂性 (IV.20)

- **对应英文:** Computational Complexity
- **图谱节点:** `field-computational-complexity`
- **出现次数:** 1
- **证据 PDF 页:** 137
> 原文在 PDF 第 137 页显式引用“计算复杂性（IV.20）”。


## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
