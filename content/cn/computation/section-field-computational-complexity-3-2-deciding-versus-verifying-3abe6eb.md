---
id: section-field-computational-complexity-3-2-deciding-versus-verifying-3abe6eb
lang: cn
name: 判定与验证
name_other: Deciding versus Verifying
name_cn: 判定与验证
name_en: Deciding versus Verifying
kind: section
kind_label: 原文章节
branch: computation
branch_name: 计算、算法与数值
summary: 本节围绕“判定与验证”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“计算复杂性”以及计算、算法与数值知识体系中的位置。
summary_cn: 本节围绕“判定与验证”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“计算复杂性”以及计算、算法与数值知识体系中的位置。
summary_en: Within “Computational Complexity,” this section develops the topic's definitions, questions, examples, and conceptual
  relationships for “Deciding versus Verifying.” It is indexed as part of Computation, Algorithms & Numerics and connected
  to the source hierarchy and every explicit cross-reference detected in the book.
intuition: ''
objects:
- decision
- short 证明
- mere fact
- 证明
- wit
- ness
- verification procedure
- every
key_ideas: []
questions:
- 问题是否可计算？
- 算法需要多少时间和空间？
- 近似误差是否稳定？
section: IV.20 §3.2
book_page: 580
book_page_end: 581
pdf_page: 603
pdf_page_end: 604
author: Oded Goldreich and Avi Wigderson
status: null
status_cn: null
status_en: null
level: 4
value: 1.9200000000000002
color: '#8b5cf6'
keywords:
- 判定与验证
- Deciding versus Verifying
- IV.20 §3.2
- 计算复杂性
- Computational Complexity
- decision
- short 证明
- mere fact
- 证明
- wit
- ness
- verification procedure
- every
source_synopsis_en: ''
outline: []
parent: section-field-computational-complexity-3-the-p-versus-np-question-013dc38
parent_article: field-computational-complexity
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: eb7597437c1fc277156dd5b3d8469bbabcf9a042357a6af8ec20ce2f41eb8598
source_character_count: 2399
content_path: cn/computation/section-field-computational-complexity-3-2-deciding-versus-verifying-3abe6eb.md
relations:
- target: section-field-computational-complexity-3-the-p-versus-np-question-013dc38
  type: belongs_to
  label: 归属
  note: “判定与验证”是“P 与 NP 问题”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: section-field-computational-number-theory-2-distinguishing-prime-numbers-from-composite-numb-82596da
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“判定与验证”显式引用“Distinguishing Prime Numbers from Composite Numbers（IV.3 §2）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 604
  count: 1
  evidence_en:
  - (Further details can be found in computational number theory [IV.3 §2].) However, we would like to know whether for every
    problem in NP one can do much
math_content_version: 0.5.0
source_catalog_id: section-field-computational-complexity-3-2-deciding-versus-verifying-3abe6eb
definition_count: 4
theory_statement_count: 0
formula_count: 5
concept_marker_count: 8
expanded_reference_count: 1
formula_confidence:
  low: 2
  high: 2
  medium: 1
---

# 判定与验证

> English: **Deciding versus Verifying**

## 概览

本节围绕“判定与验证”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“计算复杂性”以及计算、算法与数值知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**计算、算法与数值**
- 原书位置：**IV.20 §3.2**
- 书中页码：**580**
- PDF 页码：**603**
- 作者：**Oded Goldreich and Avi Wigderson**
- 所属文章：**计算复杂性** / Computational Complexity

## 核心问题

- 问题是否可计算？
- 算法需要多少时间和空间？
- 近似误差是否稳定？

## 直接联系

- **归属** → **P 与 NP 问题**：“判定与验证”是“P 与 NP 问题”之下的原文章节节点。
- **书内交叉引用** → **区分素数与合数**：原书在“判定与验证”中显式指向“区分素数与合数”（聚合 1 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# Deciding versus Verifying：完整数学理论卡

> English: **Deciding versus Verifying**

## 来源与覆盖

- **原书位置:** IV.20 §3.2
- **数学分支:** computation
- **定义陈述:** 4
- **理论陈述:** 0
- **公式:** 5
- **概念标记:** 8
- **显式引用:** 1

## 严谨定义与定义性陈述

### D1. 证明

- **英文术语:** proof
- **证据位置:** PDF p.603-604; confidence `medium`

**中文结构化表述：** “证明”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> Such a proof consists of a factor of N, and is easy to check that this proof is correct.

### D2. Definition 2

- **英文术语:** Definition 2
- **证据位置:** PDF p.603-604; confidence `medium`

**中文结构化表述：** 的充要条件为：there is some y such that (x, y) belongs to R 。

**原文严谨表述：**

> (ii) x belongs to S if and only if there is some y such that (x, y) belongs to R.

### D3. 证明

- **英文术语:** proof
- **证据位置:** PDF p.603-604; confidence `high`

**中文结构化表述：** 当满足以下条件时，称该对象为“证明”： such a y exists, it is called a proof (or witness) of the fact that x belongs to S 。

**原文严谨表述：**

> When such a y exists, it is called a proof (or witness) of the fact that x belongs to S.

### D4. verification procedure

- **英文术语:** verification procedure
- **证据位置:** PDF p.603-604; confidence `high`

**中文结构化表述：** 原文将该对象命名为“verification procedure”；严格条件见英文陈述。

**原文严谨表述：**

> The polynomialtime algorithm for determining whether a pair (x, y) belongs to R is called a verification procedure for determining whether x belongs to S.


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. equation-or-identity · PDF p.603 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
M(N, K) =
```

- **原始转写:** `M(N, K) =`
- **英文上下文:** wise. If N is prime, then M(N, K) = 0 for every K, while
- **转写说明:** expression appears truncated

### F2. definition · PDF p.604 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
NP^{1}).
```

- **原始转写:** `NP1).`
- **英文上下文:** Definition (the complexity class NP1). A decision
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F3. inequality · PDF p.604 · `high`

$$
|y| \le
$$

- **原始转写:** `|y| ⩽`
- **英文上下文:** (i) There is a polynomial function p such that |y| ⩽
- **转写说明:** clean mathematical typography

### F4. mathematical-expression · PDF p.604 · `high`

$$
p(|x|) \text{\text{whenever}} (x, y) \in R.
$$

- **原始转写:** `p(|x|) whenever (x, y) ∈R.`
- **英文上下文:** (i) There is a polynomial function p such that |y| ⩽ tion problem. In general, any such relation R gives rise to a search problem, “Given a string x, find a string y (ii) x belongs to S if and only if there is some y such
- **转写说明:** clean mathematical typography

### F5. mathematical-expression · PDF p.604 · `medium`

$$
(x, y)
$$

- **原始转写:** `(x, y)`
- **英文上下文:** (ii) x belongs to S if and only if there is some y such such that (x, y) belongs to R (if such a y exists).” Now the P versus NP problem asks the following: “Are all (iii) The problem of determining whether a pair (x, y)
- **转写说明:** fragment, residual prose, or long multi-line expression


## 定理、命题与理论陈述

本条目未检测到显式定理性陈述。

## 数学概念清单

- **decision — decision** · PDF p.603
- **short 证明 — short proof** · PDF p.603
- **mere fact — mere fact** · PDF p.604
- **证明 — proof** · PDF p.604
- **wit — wit-** · PDF p.604
- **ness — ness** · PDF p.604
- **verification procedure — verification procedure** · PDF p.604
- **every — every** · PDF p.604

## 展开的原书交叉引用

### R1. Distinguishing Prime Numbers from Composite Numbers (IV.3 §2)

- **对应英文:** Distinguishing Prime Numbers from Composite Numbers
- **图谱节点:** `section-field-computational-number-theory-2-distinguishing-prime-numbers-from-composite-numb-82596da`
- **出现次数:** 1
- **证据 PDF 页:** 604
> 原文在 PDF 第 604 页显式引用“Distinguishing Prime Numbers from Composite Numbers（IV.3 §2）”。


## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
