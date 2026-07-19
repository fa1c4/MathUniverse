---
id: section-field-computational-complexity-2-2-intrinsic-complexity-of-problems-4ef56a6
lang: cn
name: 问题的内在复杂性
name_other: Intrinsic Complexity of Problems
name_cn: 问题的内在复杂性
name_en: Intrinsic Complexity of Problems
kind: section
kind_label: 原文章节
branch: computation
branch_name: 计算、算法与数值
summary: 本节围绕“问题的内在复杂性”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“计算复杂性”以及计算、算法与数值知识体系中的位置。
summary_cn: 本节围绕“问题的内在复杂性”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“计算复杂性”以及计算、算法与数值知识体系中的位置。
summary_en: Within “Computational Complexity,” this section develops the topic's definitions, questions, examples, and conceptual
  relationships for “Intrinsic Complexity of Problems.” It is indexed as part of Computation, Algorithms & Numerics and connected
  to the source hierarchy and every explicit cross-reference detected in the book.
intuition: ''
objects:
- 计算复
- ity
- 复杂性理论
- intrinsic 复杂性
- intrinsically
- efficiently computable
- 复杂性在多数
- 所有
- the
- 是
- every possible
- solvable
- 多项式 time
- 复杂性
- class
- asymptotic 分析
key_ideas: []
questions:
- 问题是否可计算？
- 算法需要多少时间和空间？
- 近似误差是否稳定？
section: IV.20 §2.2
book_page: 578
book_page_end: 579
pdf_page: 601
pdf_page_end: 602
author: Oded Goldreich and Avi Wigderson
status: null
status_cn: null
status_en: null
level: 4
value: 1.9200000000000002
color: '#8b5cf6'
keywords:
- 问题的内在复杂性
- Intrinsic Complexity of Problems
- IV.20 §2.2
- 计算复杂性
- Computational Complexity
- 计算复
- ity
- 复杂性理论
- intrinsic 复杂性
- intrinsically
- efficiently computable
- 复杂性在多数
- 所有
- the
- 是
- every possible
- solvable
- 多项式 time
- 复杂性
- class
- asymptotic 分析
source_synopsis_en: ''
outline: []
parent: section-field-computational-complexity-2-efficiency-and-complexity-6dcd541
parent_article: field-computational-complexity
content_status: deep-source-theory-card
translation_quality: curated
source_kind: problem
source_sha256: d30432be08a58bf40755a79ff617e5a28de0aa78246e5cef115b26a801466f34
source_character_count: 2181
content_path: cn/computation/section-field-computational-complexity-2-2-intrinsic-complexity-of-problems-4ef56a6.md
relations:
- target: section-field-computational-complexity-2-efficiency-and-complexity-6dcd541
  type: belongs_to
  label: 归属
  note: “问题的内在复杂性”是“效率与复杂性”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
math_content_version: 0.5.0
source_catalog_id: section-field-computational-complexity-2-2-intrinsic-complexity-of-problems-4ef56a6
definition_count: 2
theory_statement_count: 0
formula_count: 8
concept_marker_count: 16
expanded_reference_count: 0
formula_confidence:
  high: 5
  low: 2
  medium: 1
---

# 问题的内在复杂性

> English: **Intrinsic Complexity of Problems**

## 概览

本节围绕“问题的内在复杂性”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“计算复杂性”以及计算、算法与数值知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**计算、算法与数值**
- 原书位置：**IV.20 §2.2**
- 书中页码：**578**
- PDF 页码：**601**
- 作者：**Oded Goldreich and Avi Wigderson**
- 所属文章：**计算复杂性** / Computational Complexity

## 核心问题

- 问题是否可计算？
- 算法需要多少时间和空间？
- 近似误差是否稳定？

## 直接联系

- **归属** → **效率与复杂性**：“问题的内在复杂性”是“效率与复杂性”之下的原文章节节点。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# Intrinsic Complexity of Problems：完整数学理论卡

> English: **Intrinsic Complexity of Problems**

## 来源与覆盖

- **原书位置:** IV.20 §2.2
- **数学分支:** computation
- **定义陈述:** 2
- **理论陈述:** 0
- **公式:** 8
- **概念标记:** 16
- **显式引用:** 0

## 严谨定义与定义性陈述

### D1. intrinsically

- **英文术语:** intrinsically
- **证据位置:** PDF p.601-602; confidence `medium`

**中文结构化表述：** “intrinsically”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> But does that mean that the task of primality testing is intrinsically hard?

### D2. 复杂性在多数

- **英文术语:** complexity at most
- **证据位置:** PDF p.601-602; confidence `medium`

**中文结构化表述：** “复杂性在多数”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> If T : N → N is some integer function, we say that the task has complexity at most T if there is an algorithm M that solves the task such that T M ⩽ T (i.e., T M (n) ⩽ T(n) for every n).


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. mathematical-expression · PDF p.602 · `high`

$$
T :\mathbb{N} \to \mathbb{N}
$$

- **原始转写:** `T : N →N`
- **英文上下文:** this is as follows. If T : N →N is some integer function,
- **转写说明:** clean mathematical typography

### F2. inequality · PDF p.602 · `high`

$$
T_{M} \le T
$$

- **原始转写:** `TM ⩽T`
- **英文上下文:** an algorithm M that solves the task such that TM ⩽T
- **转写说明:** clean mathematical typography

### F3. mathematical-expression · PDF p.602 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
n).
```

- **原始转写:** `n).`
- **英文上下文:** an algorithm M that solves the task such that TM ⩽T efficient algorithms. Understanding it is the major goal of computational complexity theory. Here is a formal If you want to show that a computational task is not
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F4. inequality · PDF p.602 · `high`

$$
T_{M} (n) \le T(n)
$$

- **原始转写:** `TM(n) ⩽T(n)`
- **英文上下文:** an algorithm M that solves the task such that TM ⩽T efficient algorithms. Understanding it is the major goal of computational complexity theory. Here is a formal If you want to show that a computational task is not
- **转写说明:** clean mathematical typography

### F5. mathematical-expression · PDF p.602 · `high`

$$
f_{M} (x)
$$

- **原始转写:** `fM(x)`
- **英文上下文:** then M(x) is the output of x. (Earlier we wrote fM(x)
- **转写说明:** clean mathematical typography

### F6. definition · PDF p.602 · `medium`

$$
M(x)
$$

- **原始转写:** `M(x)`
- **英文上下文:** for this function.) Since we are considering decision sically hard? Then you have to prove, for every possible low-complexity algorithm M, that M does not solve this Definition. A decision problem S ⊆I is solvable in
- **转写说明:** fragment, residual prose, or long multi-line expression

### F7. equation-or-identity · PDF p.602 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
M(x) =
```

- **原始转写:** `M(x) =`
- **英文上下文:** nating in polynomial time, such that M(x) = 1 if and
- **转写说明:** expression appears truncated

### F8. mathematical-expression · PDF p.602 · `high`

$$
x \in S.
$$

- **原始转写:** `x ∈S.`
- **英文上下文:** nating in polynomial time, such that M(x) = 1 if and weak. Notice a big difference between the two kinds of research: one can find algorithms without knowing how the concept of “algorithm” is formalized, but to ana-
- **转写说明:** clean mathematical typography


## 定理、命题与理论陈述

本条目未检测到显式定理性陈述。

## 数学概念清单

- **计算复 — computational complex-** · PDF p.601
- **ity — ity** · PDF p.601
- **复杂性理论 — complexity theory** · PDF p.601
- **intrinsic 复杂性 — intrinsic complexity** · PDF p.601
- **intrinsically — intrinsically** · PDF p.602
- **efficiently computable — efficiently computable** · PDF p.602
- **复杂性在多数 — complexity at most** · PDF p.602
- **所有 — all** · PDF p.602
- **the — the** · PDF p.602
- **是 — is** · PDF p.602
- **every possible — every possible** · PDF p.602
- **solvable — solvable in** · PDF p.602
- **多项式 time — polynomial time** · PDF p.602
- **复杂性 — complexity** · PDF p.602
- **class — class** · PDF p.602
- **asymptotic 分析 — asymptotic analysis** · PDF p.602

## 展开的原书交叉引用

本条目没有检测到显式方括号交叉引用。

## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
