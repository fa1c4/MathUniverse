---
id: section-field-computational-complexity-1-2-what-does-an-algorithm-compute-402d1ed
lang: cn
name: 算法计算什么？
name_other: What Does an Algorithm Compute?
name_cn: 算法计算什么？
name_en: What Does an Algorithm Compute?
kind: section
kind_label: 原文章节
branch: computation
branch_name: 计算、算法与数值
summary: 本节围绕“算法计算什么？”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“计算复杂性”以及计算、算法与数值知识体系中的位置。
summary_cn: 本节围绕“算法计算什么？”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“计算复杂性”以及计算、算法与数值知识体系中的位置。
summary_en: Within “Computational Complexity,” this section focuses on computation, algorithms, efficiency, or constructive
  procedures for “What Does an Algorithm Compute?.” It is indexed as part of Computation, Algorithms & Numerics and connected
  to the source hierarchy and every explicit cross-reference detected in the book.
intuition: ''
objects:
- encode
- 有限
- computes
- computable
- instance
- solves 问题
key_ideas: []
questions:
- 问题是否可计算？
- 算法需要多少时间和空间？
- 近似误差是否稳定？
section: IV.20 §1.2
book_page: 577
book_page_end: 578
pdf_page: 600
pdf_page_end: 601
author: Oded Goldreich and Avi Wigderson
status: null
status_cn: null
status_en: null
level: 4
value: 1.9200000000000002
color: '#8b5cf6'
keywords:
- 算法计算什么？
- What Does an Algorithm Compute?
- IV.20 §1.2
- 计算复杂性
- Computational Complexity
- encode
- 有限
- computes
- computable
- instance
- solves 问题
source_synopsis_en: ''
outline: []
parent: section-field-computational-complexity-1-algorithms-and-computation-d53e029
parent_article: field-computational-complexity
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: 0cb6831f532a97017276a4f155ddf708fdf35d49db84d682a3f7ce2c03372e37
source_character_count: 5621
content_path: cn/computation/section-field-computational-complexity-1-2-what-does-an-algorithm-compute-402d1ed.md
relations:
- target: section-field-computational-complexity-1-algorithms-and-computation-d53e029
  type: belongs_to
  label: 归属
  note: “算法计算什么？”是“算法与计算”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: result-halting
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“算法计算什么？”显式引用“停机问题不可解（V.20）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 600
  count: 1
  evidence_en:
  - details, see the insolubility of the halting problem [V.20].) However, complexity theory deals only with computable functions,
    and studies which of these can
- target: section-core-axiom-2-3-relations-a58f68b
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“算法计算什么？”显式引用“Relations（I.2 §2.3）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 600
  count: 1
  evidence_en:
  - 'this solution might not be unique. We can model this by means of a binary relation [I.2 §2.3] R on the set I : for a
    pair (x, y) of strings in I , we say that y is a valid solu-'
math_content_version: 0.5.0
source_catalog_id: section-field-computational-complexity-1-2-what-does-an-algorithm-compute-402d1ed
definition_count: 11
theory_statement_count: 0
formula_count: 6
concept_marker_count: 6
expanded_reference_count: 2
formula_confidence:
  high: 5
  medium: 1
---

# 算法计算什么？

> English: **What Does an Algorithm Compute?**

## 概览

本节围绕“算法计算什么？”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“计算复杂性”以及计算、算法与数值知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**计算、算法与数值**
- 原书位置：**IV.20 §1.2**
- 书中页码：**577**
- PDF 页码：**600**
- 作者：**Oded Goldreich and Avi Wigderson**
- 所属文章：**计算复杂性** / Computational Complexity

## 核心问题

- 问题是否可计算？
- 算法需要多少时间和空间？
- 近似误差是否稳定？

## 直接联系

- **归属** → **算法与计算**：“算法计算什么？”是“算法与计算”之下的原文章节节点。
- **书内交叉引用** → **停机问题不可解**：原书在“算法计算什么？”中显式指向“停机问题不可解”（聚合 1 次）。
- **书内交叉引用** → **关系**：原书在“算法计算什么？”中显式指向“关系”（聚合 1 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# What Does an Algorithm Compute?：完整数学理论卡

> English: **What Does an Algorithm Compute?**

## 来源与覆盖

- **原书位置:** IV.20 §1.2
- **数学分支:** computation
- **定义陈述:** 11
- **理论陈述:** 0
- **公式:** 6
- **概念标记:** 6
- **显式引用:** 2

## 严谨定义与定义性陈述

### D1. 有限

- **英文术语:** finite
- **证据位置:** PDF p.600-601; confidence `medium`

**中文结构化表述：** “有限”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> To be precise, we consider the set of all finite sequences of 0s and 1s, and we call this set I.

### D2. computes

- **英文术语:** computes
- **证据位置:** PDF p.600-601; confidence `medium`

**中文结构化表述：** “computes”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> If M is the Turing machine and f M is the corresponding function, then we say that M computes f M.

### D3. computable

- **英文术语:** computable
- **证据位置:** PDF p.600-601; confidence `medium`

**中文结构化表述：** “computable”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> We say that f is computable if this is possible: that is, if there exists a Turing machine M such that the corresponding function f M is equal to f.

### D4. instance

- **英文术语:** instance
- **证据位置:** PDF p.600-601; confidence `high`

**中文结构化表述：** “instance”的严格含义由下列英文陈述给出。

**原文严谨表述：**

> We can model this by means of a binary relation [I.2 §2.3] R on the set I : for a pair (x, y) of strings in I, we say that y is a valid solution of problem instance x if xRy.

### D5. Definition 5

- **英文术语:** Definition 5
- **证据位置:** PDF p.600-601; confidence `high`

**中文结构化表述：** 的充要条件为：N is a composite number and K is a nontrivial factor of N 。

**原文严谨表述：**

> (This notation means that x is related to y in the way specified by R; another common notation for the same thing is (x, y) ∈ R.) For example, we might let x and y be binary expansions of positive integers N and K, respectively, and say that xRy if and only if N is a composite number and K is a nontrivial factor of N.

### D6. computes

- **英文术语:** computes
- **证据位置:** PDF p.600-601; confidence `medium`

**中文结构化表述：** “computes”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> Informally, this search problem would be, “Find a nontrivial factor of N.” If M is an algorithm that computes a certain function f M : I → I, then we say that M solves the search problem R if f M (x) is a valid solution of x for every problem instance x that has a solution.

### D7. Definition 7

- **英文术语:** Definition 7
- **证据位置:** PDF p.600-601; confidence `medium`

**中文结构化表述：** “”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> Notice that here and in the paragraph before last we are using the word “problem” in a slightly unusual way, to mean a general class of questions rather than just one.

### D8. Definition 8

- **英文术语:** Definition 8
- **证据位置:** PDF p.600-601; confidence `medium`

**中文结构化表述：** “”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> The idea is that a subset S of I consists of all the strings where the answer is yes.

### D9. Definition 9

- **英文术语:** Definition 9
- **证据位置:** PDF p.600-601; confidence `medium`

**中文结构化表述：** “”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> So if the problem is to determine primality, then S would consist of all binary expansions of prime numbers, at least if we chose the obvious encoding of the problem.

### D10. Definition 10

- **英文术语:** Definition 10
- **证据位置:** PDF p.600-601; confidence `medium`

**中文结构化表述：** “”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> When do we say that a machine M solves the decision problem S?

### D11. solves 问题

- **英文术语:** solves the problem
- **证据位置:** PDF p.600-601; confidence `medium`

**中文结构化表述：** “solves 问题”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> That is, we say that M solves the problem S if the associated function f M is a function from I to the set {0, 1} such that f M (x) = 1 whenever x ∈ S and f M (x) = 0 otherwise.


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. mathematical-expression · PDF p.600 · `high`

$$
x, f_{M} (x)
$$

- **原始转写:** `x, fM(x)`
- **英文上下文:** binary expansion x, fM(x) is the binary expansion of a
- **转写说明:** clean mathematical typography

### F2. mathematical-expression · PDF p.600 · `medium`

$$
{0, 1}
$$

- **原始转写:** `{0, 1}`
- **英文上下文:** to give a name to the set of {0, 1}-sequences. To be
- **转写说明:** fragment, residual prose, or long multi-line expression

### F3. equation-or-identity · PDF p.600 · `high`

$$
|x| = 7.
$$

- **原始转写:** `|x| = 7.`
- **英文上下文:** for instance, if x is the string 0100101, then |x| = 7.
- **转写说明:** clean mathematical typography

### F4. mathematical-expression · PDF p.600 · `high`

$$
f_{M} :\mathbb{N} \to \mathbb{N}
$$

- **原始转写:** `fM : N →N`
- **英文上下文:** graph as computing a function fM : N →N, and solving
- **转写说明:** clean mathematical typography

### F5. mathematical-expression · PDF p.600 · `high`

$$
f_{M} (N)
$$

- **原始转写:** `fM(N)`
- **英文上下文:** fM(N) is a nontrivial factor of N. We stress that the
- **转写说明:** clean mathematical typography

### F6. equation-or-identity · PDF p.601 · `high`

$$
f_{M} (x) = 1 \text{\text{whenever}} x \in S \text{and} f_{M} (x) = 0
$$

- **原始转写:** `fM(x) = 1 whenever x ∈S and fM(x) = 0`
- **英文上下文:** That is, we say that M solves the problem S if the associated function fM is a function from I to the set {0, 1} otherwise. Most of this article will be focused on decision prob-
- **转写说明:** clean mathematical typography


## 定理、命题与理论陈述

本条目未检测到显式定理性陈述。

## 数学概念清单

- **encode — encode** · PDF p.600
- **有限 — finite** · PDF p.600
- **computes — computes** · PDF p.600
- **computable — computable** · PDF p.600
- **instance — instance** · PDF p.601
- **solves 问题 — solves the problem** · PDF p.601

## 展开的原书交叉引用

### R1. Relations (I.2 §2.3)

- **对应英文:** Relations
- **图谱节点:** `section-core-axiom-2-3-relations-a58f68b`
- **出现次数:** 1
- **证据 PDF 页:** 600
> 原文在 PDF 第 600 页显式引用“Relations（I.2 §2.3）”。

### R2. 停机问题不可解 (V.20)

- **对应英文:** The Insolubility of the Halting Problem
- **图谱节点:** `result-halting`
- **出现次数:** 1
- **证据 PDF 页:** 600
> 原文在 PDF 第 600 页显式引用“停机问题不可解（V.20）”。


## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
