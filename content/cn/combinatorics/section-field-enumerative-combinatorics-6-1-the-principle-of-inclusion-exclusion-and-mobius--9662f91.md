---
id: section-field-enumerative-combinatorics-6-1-the-principle-of-inclusion-exclusion-and-mobius--9662f91
lang: cn
name: 容斥原理与 Möbius 反演
name_other: The Principle of Inclusion-Exclusion and Möbius Inversion
name_cn: 容斥原理与 Möbius 反演
name_en: The Principle of Inclusion-Exclusion and Möbius Inversion
kind: section
kind_label: 原文章节
branch: combinatorics
branch_name: 组合数学
summary: 本节围绕“容斥原理与 Möbius 反演”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“枚举与代数组合”以及组合数学知识体系中的位置。
summary_cn: 本节围绕“容斥原理与 Möbius 反演”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“枚举与代数组合”以及组合数学知识体系中的位置。
summary_en: Within “Enumerative and Algebraic Combinatorics,” this section develops the topic's definitions, questions, examples,
  and conceptual relationships for “The Principle of Inclusion-Exclusion and Möbius Inversion.” It is indexed as part of Combinatorics
  and connected to the source hierarchy and every explicit cross-reference detected in the book.
intuition: ''
objects:
- derangements
- answer
- Möbius inversion
- Frobenius
- reciprocity
key_ideas: []
questions:
- 对象有多少个？
- 满足约束的最大结构是什么？
- 随机结构通常长什么样？
section: IV.18 §6.1
book_page: 560
book_page_end: 561
pdf_page: 583
pdf_page_end: 584
author: Doron Zeilberger
status: null
status_cn: null
status_en: null
level: 4
value: 1.9200000000000002
color: '#34d399'
keywords:
- 容斥原理与 Möbius 反演
- The Principle of Inclusion-Exclusion and Möbius Inversion
- IV.18 §6.1
- 枚举与代数组合
- Enumerative and Algebraic Combinatorics
- derangements
- answer
- Möbius inversion
- Frobenius
- reciprocity
source_synopsis_en: ''
outline: []
parent: section-field-enumerative-combinatorics-6-polya-redfield-enumeration-294ec21
parent_article: field-enumerative-combinatorics
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: 05490f27955ee1a2b473ba7b8e8a594f0bb820e6ed68eb127d45158bbd00c51a
source_character_count: 1683
content_path: cn/combinatorics/section-field-enumerative-combinatorics-6-1-the-principle-of-inclusion-exclusion-and-mobius--9662f91.md
relations:
- target: section-field-enumerative-combinatorics-6-polya-redfield-enumeration-294ec21
  type: belongs_to
  label: 归属
  note: “容斥原理与 Möbius 反演”是“Pólya–Redfield 枚举”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
math_content_version: 0.5.0
source_catalog_id: section-field-enumerative-combinatorics-6-1-the-principle-of-inclusion-exclusion-and-mobius--9662f91
definition_count: 0
theory_statement_count: 2
formula_count: 12
concept_marker_count: 5
expanded_reference_count: 0
formula_confidence:
  high: 6
  medium: 2
  low: 4
---

# 容斥原理与 Möbius 反演

> English: **The Principle of Inclusion-Exclusion and Möbius Inversion**

## 概览

本节围绕“容斥原理与 Möbius 反演”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“枚举与代数组合”以及组合数学知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**组合数学**
- 原书位置：**IV.18 §6.1**
- 书中页码：**560**
- PDF 页码：**583**
- 作者：**Doron Zeilberger**
- 所属文章：**枚举与代数组合** / Enumerative and Algebraic Combinatorics

## 核心问题

- 对象有多少个？
- 满足约束的最大结构是什么？
- 随机结构通常长什么样？

## 直接联系

- **归属** → **Pólya–Redfield 枚举**：“容斥原理与 Möbius 反演”是“Pólya–Redfield 枚举”之下的原文章节节点。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# The Principle of Inclusion-Exclusion and Möbius Inversion：完整数学理论卡

> English: **The Principle of Inclusion-Exclusion and Möbius Inversion**

## 来源与覆盖

- **原书位置:** IV.18 §6.1
- **数学分支:** combinatorics
- **定义陈述:** 0
- **理论陈述:** 2
- **公式:** 12
- **概念标记:** 5
- **显式引用:** 0

## 严谨定义与定义性陈述

本条目未检测到显式定义句；请结合下方理论陈述与公式阅读。

## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. mathematical-expression · PDF p.583 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
(-1)^{| S |} |A_{S}|.
```

- **原始转写:** `(-1)|S||AS|.`
- **英文上下文:** Then the number of good people (without sins) is \sum S For example, if the set A is the set of all permutations
- **转写说明:** clean mathematical typography

### F2. mathematical-expression · PDF p.583 · `medium`

$$
\pi of {1,..., n}
$$

- **原始转写:** `π of {1,..., n}`
- **英文上下文:** S For example, if the set A is the set of all permutations then |AS| = (n -|S|)!, and we get that the number of derangements (permutations without fixed points) is
- **转写说明:** fragment, residual prose, or long multi-line expression

### F3. equation-or-identity · PDF p.583 · `high`

$$
\pi [i] = i,
$$

- **原始转写:** `π[i] = i,`
- **英文上下文:** S For example, if the set A is the set of all permutations then |AS| = (n -|S|)!, and we get that the number of derangements (permutations without fixed points) is
- **转写说明:** clean mathematical typography

### F4. equation-or-identity · PDF p.583 · `high`

$$
|A_{S}| = (n -|S|)
$$

- **原始转写:** `|AS| = (n -|S|)`
- **英文上下文:** then |AS| = (n -|S|)!, and we get that the number of
- **转写说明:** clean mathematical typography

### F5. mathematical-expression · PDF p.583 · `high`

$$
(-1)^{k} 1
$$

- **原始转写:** `(-1)k 1`
- **英文上下文:** \sum n (-1)k
- **转写说明:** clean mathematical typography

### F6. equation-or-identity · PDF p.583 · `high`

$$
(_{k = 0}-1)^{k} (n -k)! = n!
$$

- **原始转写:** `k=0(-1)k(n -k)! = n!`
- **英文上下文:** (-1)k 1 n k=0
- **转写说明:** clean mathematical typography

### F7. equation-or-identity · PDF p.583 · `high`

$$
k=0
$$

- **原始转写:** `k=0`
- **英文上下文:** k k=0
- **转写说明:** clean mathematical typography

### F8. mathematical-expression · PDF p.584 · `medium`

$$
{1, 2,..., n}
$$

- **原始转写:** `{1, 2,..., n}`
- **英文上下文:** set of entries is {1, 2,..., n}. For example, there are two
- **转写说明:** fragment, residual prose, or long multi-line expression

### F9. equation-or-identity · PDF p.584 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
n = 4: f_{4} = 1, f_{31} = 3, f_{22} =
```

- **原始转写:** `n = 4: f4 = 1, f31 = 3, f22 =`
- **英文上下文:** shape λ. For example, for n = 4: f4 = 1, f31 = 3, f22 =
- **转写说明:** expression appears truncated

### F10. equation-or-identity · PDF p.584 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
2, f_{211} =
```

- **原始转写:** `2, f211 =`
- **英文上下文:** 2, f211 = 3, and f1111 = 1. The sum of the squares of
- **转写说明:** expression appears truncated

### F11. equation-or-identity · PDF p.584 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
f_{1111} =
```

- **原始转写:** `f1111 =`
- **英文上下文:** 2, f211 = 3, and f1111 = 1. The sum of the squares of
- **转写说明:** expression appears truncated

### F12. equation-or-identity · PDF p.584 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
+^{2} 3^{2} + 2^{2} + 3^{2} + 1^{2} = 24 =
```

- **原始转写:** `2+ 32+ 22+ 32+ 12= 24 =`
- **英文上下文:** these numbers is 12+ 32+ 22+ 32+ 12= 24 = 4!.
- **转写说明:** expression appears truncated


## 定理、命题与理论陈述

### T1. 理论陈述 · PDF p.583-584 · `medium`

**中文导读：** 这是“The Principle of Inclusion-Exclusion and Möbius Inversion”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Möbius Inversion Another pillar of enumeration is the principle of inclusion-exclusion (nicknamed PIE).

### T2. 公式性陈述 · PDF p.583-584 · `medium`

**中文导读：** 这是“The Principle of Inclusion-Exclusion and Möbius Inversion”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Möbius’s original inversion formula is recovered when the partially ordered set is N and the partial order is divisibility.


## 数学概念清单

- **derangements — derangements** · PDF p.583
- **answer — answer** · PDF p.584
- **Möbius inversion — Möbius inversion** · PDF p.584
- **Frobenius — Frobenius** · PDF p.584
- **reciprocity — reciprocity** · PDF p.584

## 展开的原书交叉引用

本条目没有检测到显式方括号交叉引用。

## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
