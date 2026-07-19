---
id: section-field-enumerative-combinatorics-2-3-recursion-d16986a
lang: cn
name: 递归
name_other: Recursion
name_cn: 递归
name_en: Recursion
kind: section
kind_label: 原文章节
branch: combinatorics
branch_name: 组合数学
summary: 本节围绕“递归”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“枚举与代数组合”以及组合数学知识体系中的位置。
summary_cn: 本节围绕“递归”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“枚举与代数组合”以及组合数学知识体系中的位置。
summary_en: Within “Enumerative and Algebraic Combinatorics,” this section develops the topic's definitions, questions, examples,
  and conceptual relationships for “Recursion.” It is indexed as part of Combinatorics and connected to the source hierarchy
  and every explicit cross-reference detected in the book.
intuition: ''
objects:
- 非线性
- nonlocal
key_ideas: []
questions:
- 对象有多少个？
- 满足约束的最大结构是什么？
- 随机结构通常长什么样？
section: IV.18 §2.3
book_page: 552
book_page_end: 552
pdf_page: 575
pdf_page_end: 575
author: Doron Zeilberger
status: null
status_cn: null
status_en: null
level: 4
value: 1.9200000000000002
color: '#34d399'
keywords:
- 递归
- Recursion
- IV.18 §2.3
- 枚举与代数组合
- Enumerative and Algebraic Combinatorics
- 非线性
- nonlocal
source_synopsis_en: ''
outline: []
parent: section-field-enumerative-combinatorics-2-methods-b478496
parent_article: field-enumerative-combinatorics
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: 8d27475ad71e9a52201a0ff58627206dccaaeb3248909092a4736d9f81b3c583
source_character_count: 1572
content_path: cn/combinatorics/section-field-enumerative-combinatorics-2-3-recursion-d16986a.md
relations:
- target: section-field-enumerative-combinatorics-2-methods-b478496
  type: belongs_to
  label: 归属
  note: “递归”是“方法”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
math_content_version: 0.5.0
source_catalog_id: section-field-enumerative-combinatorics-2-3-recursion-d16986a
definition_count: 0
theory_statement_count: 0
formula_count: 12
concept_marker_count: 2
expanded_reference_count: 0
formula_confidence:
  high: 9
  medium: 2
  low: 1
---

# 递归

> English: **Recursion**

## 概览

本节围绕“递归”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“枚举与代数组合”以及组合数学知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**组合数学**
- 原书位置：**IV.18 §2.3**
- 书中页码：**552**
- PDF 页码：**575**
- 作者：**Doron Zeilberger**
- 所属文章：**枚举与代数组合** / Enumerative and Algebraic Combinatorics

## 核心问题

- 对象有多少个？
- 满足约束的最大结构是什么？
- 随机结构通常长什么样？

## 直接联系

- **归属** → **方法**：“递归”是“方法”之下的原文章节节点。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# Recursion：完整数学理论卡

> English: **Recursion**

## 来源与覆盖

- **原书位置:** IV.18 §2.3
- **数学分支:** combinatorics
- **定义陈述:** 0
- **理论陈述:** 0
- **公式:** 12
- **概念标记:** 2
- **显式引用:** 0

## 严谨定义与定义性陈述

本条目未检测到显式定义句；请结合下方理论陈述与公式阅读。

## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. mathematical-expression · PDF p.575 · `high`

$$
A_{n - 1}, A_{n - 2},..., A_{0}
$$

- **原始转写:** `An-1, An-2,..., A0`
- **英文上下文:** applied to the sets An-1, An-2,..., A0. Then an satisfies
- **转写说明:** clean mathematical typography

### F2. recurrence · PDF p.575 · `high`

$$
a_{n} = P(a_{n - 1}, a_{n - 2},..., a_{0}).
$$

- **原始转写:** `an = P(an-1, an-2,..., a0).`
- **英文上下文:** applied to the sets An-1, An-2,..., A0. Then an satisfies a recurrence relation of the form For example, let An be the set of example (iv). If a sequence in An starts with a 1, then the rest of the
- **转写说明:** clean mathematical typography

### F3. mathematical-expression · PDF p.575 · `high`

$$
A_{n - 1}
$$

- **原始转写:** `An-1`
- **英文上下文:** possible, we can decompose An into 1An-1 and 2An-2,
- **转写说明:** clean mathematical typography

### F4. mathematical-expression · PDF p.575 · `high`

$$
A_{n - 2},
$$

- **原始转写:** `An-2,`
- **英文上下文:** possible, we can decompose An into 1An-1 and 2An-2,
- **转写说明:** clean mathematical typography

### F5. definition · PDF p.575 · `high`

$$
A_{n - 2}
$$

- **原始转写:** `An-2`
- **英文上下文:** An-1, and 2An-2 is defined similarly. Since the sizes of
- **转写说明:** clean mathematical typography

### F6. mathematical-expression · PDF p.575 · `high`

$$
1A_{n - 1}
$$

- **原始转写:** `1An-1`
- **英文上下文:** 1An-1 and 2An-2 are clearly an-1 and an-2, it follows
- **转写说明:** clean mathematical typography

### F7. equation-or-identity · PDF p.575 · `high`

$$
a_{n} = a_{n - 1} + a_{n - 2}
$$

- **原始转写:** `an = an-1 + an-2`
- **英文上下文:** that an = an-1 + an-2, which yields answer (iii).
- **转写说明:** clean mathematical typography

### F8. mathematical-expression · PDF p.575 · `high`

$$
[L_{1}]L_{2}
$$

- **原始转写:** `[L1]L2`
- **英文上下文:** written recursively as [L1]L2, where L1 and L2 are
- **转写说明:** clean mathematical typography

### F9. equation-or-identity · PDF p.575 · `medium`

$$
L_{1} = [ ] [ ] \text{and} L_{2} = [ [ ] ] [ [ ] [ [ ] ] ] [ [ ] [ ] ] [ [ ] ] [ [ ] [ [ ] ] ]"\frac{n}{k}\frac{-}{=}\frac{1}{0}A_{k}\times A. If_{n -} L_{1 - 1 k} has k pairs, \text{then}
$$

- **原始转写:** `L1 = [] [] and L2 = [[]] [[] [[]]] [[] []] [[]] [[] [[]]]"nk=-01Ak×A. Ifn- L1-1k has k pairs, then`
- **英文上下文:** written recursively as [L1]L2, where L1 and L2 are smaller (possibly empty) legal bracketings. For examk=0akan-1-k. This is a nonlinear cardinalities, an =
- **转写说明:** fragment, residual prose, or long multi-line expression

### F10. mathematical-expression · PDF p.575 · `medium`

$$
n-1
$$

- **原始转写:** `n-1`
- **英文上下文:** written recursively as [L1]L2, where L1 and L2 are smaller (possibly empty) legal bracketings. For examk=0akan-1-k. This is a nonlinear cardinalities, an =
- **转写说明:** fragment, residual prose, or long multi-line expression

### F11. recurrence · PDF p.575 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
a_{n} =
```

- **原始转写:** `an =`
- **英文上下文:** n-1 k=0akan-1-k. This is a nonlinear (in fact, quadratic) and nonlocal recurrence, but it is nevertheless one that satisfies Wilf’s dictum.
- **转写说明:** expression appears truncated

### F12. equation-or-identity · PDF p.575 · `high`

$$
a_{k = 0 k}a_{n - 1 - k}
$$

- **原始转写:** `k=0akan-1-k`
- **英文上下文:** k=0akan-1-k. This is a nonlinear
- **转写说明:** clean mathematical typography


## 定理、命题与理论陈述

本条目未检测到显式定理性陈述。

## 数学概念清单

- **非线性 — nonlinear** · PDF p.575
- **nonlocal — nonlocal** · PDF p.575

## 展开的原书交叉引用

本条目没有检测到显式方括号交叉引用。

## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
