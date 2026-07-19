---
id: section-field-computational-complexity-6-1-randomized-algorithms-7525c3d
lang: cn
name: 随机算法
name_other: Randomized Algorithms
name_cn: 随机算法
name_en: Randomized Algorithms
kind: section
kind_label: 原文章节
branch: computation
branch_name: 计算、算法与数值
summary: 本节围绕“随机算法”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“计算复杂性”以及计算、算法与数值知识体系中的位置。
summary_cn: 本节围绕“随机算法”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“计算复杂性”以及计算、算法与数值知识体系中的位置。
summary_en: Within “Computational Complexity,” this section focuses on computation, algorithms, efficiency, or constructive
  procedures for “Randomized Algorithms.” It is indexed as part of Computation, Algorithms & Numerics and connected to the
  source hierarchy and every explicit cross-reference detected in the book.
intuition: ''
objects:
- 如何许多
- whatever input
- bounded error，概率多项式 time
key_ideas: []
questions:
- 问题是否可计算？
- 算法需要多少时间和空间？
- 近似误差是否稳定？
section: IV.20 §6.1
book_page: 595
book_page_end: 595
pdf_page: 618
pdf_page_end: 618
author: Oded Goldreich and Avi Wigderson
status: null
status_cn: null
status_en: null
level: 4
value: 1.9200000000000002
color: '#8b5cf6'
keywords:
- 随机算法
- Randomized Algorithms
- IV.20 §6.1
- 计算复杂性
- Computational Complexity
- 如何许多
- whatever input
- bounded error，概率多项式 time
source_synopsis_en: ''
outline: []
parent: section-field-computational-complexity-6-randomized-computation-e94e90f
parent_article: field-computational-complexity
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: b8c304b0bc4260523961a6fc188973fe4a339298acffd2a3fb4ca1f90b22e215
source_character_count: 3440
content_path: cn/computation/section-field-computational-complexity-6-1-randomized-algorithms-7525c3d.md
relations:
- target: section-field-computational-complexity-6-randomized-computation-e94e90f
  type: belongs_to
  label: 归属
  note: “随机算法”是“随机化计算”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: section-field-computational-number-theory-2-distinguishing-prime-numbers-from-composite-numb-82596da
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“随机算法”显式引用“Distinguishing Prime Numbers from Composite Numbers（IV.3 §2）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 618
  count: 1
  evidence_en:
  - ues of k . Details of how the test works can be found in computational number theory [IV.3 §2]. It is not hard to give
    a rigorous definition of a ran-
- target: section-concept-probability-distributions-4-random-variables-mean-and-variance-b470cd0
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“随机算法”显式引用“Random Variables, Mean, and Variance（III.71 §4）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 618
  count: 1
  evidence_en:
  - then M(x) is not a fixed output string, but rather a random variable [III.71 §4]. If, for example, the output is a single
    bit, then we shall make statements such as,
math_content_version: 0.5.0
source_catalog_id: section-field-computational-complexity-6-1-randomized-algorithms-7525c3d
definition_count: 0
theory_statement_count: 0
formula_count: 8
concept_marker_count: 3
expanded_reference_count: 2
formula_confidence:
  high: 5
  low: 2
  medium: 1
---

# 随机算法

> English: **Randomized Algorithms**

## 概览

本节围绕“随机算法”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“计算复杂性”以及计算、算法与数值知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**计算、算法与数值**
- 原书位置：**IV.20 §6.1**
- 书中页码：**595**
- PDF 页码：**618**
- 作者：**Oded Goldreich and Avi Wigderson**
- 所属文章：**计算复杂性** / Computational Complexity

## 核心问题

- 问题是否可计算？
- 算法需要多少时间和空间？
- 近似误差是否稳定？

## 直接联系

- **归属** → **随机化计算**：“随机算法”是“随机化计算”之下的原文章节节点。
- **书内交叉引用** → **区分素数与合数**：原书在“随机算法”中显式指向“区分素数与合数”（聚合 1 次）。
- **书内交叉引用** → **随机变量、均值与方差**：原书在“随机算法”中显式指向“随机变量、均值与方差”（聚合 1 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# Randomized Algorithms：完整数学理论卡

> English: **Randomized Algorithms**

## 来源与覆盖

- **原书位置:** IV.20 §6.1
- **数学分支:** computation
- **定义陈述:** 0
- **理论陈述:** 0
- **公式:** 8
- **概念标记:** 3
- **显式引用:** 2

## 严谨定义与定义性陈述

本条目未检测到显式定义句；请结合下方理论陈述与公式阅读。

## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. equation-or-identity · PDF p.618 · `high`

$$
P = NP
$$

- **原始转写:** `P = NP`
- **英文上下文:** but it is known that if P = NP then P = BPP as
- **转写说明:** clean mathematical typography

### F2. equation-or-identity · PDF p.618 · `high`

$$
P = BPP
$$

- **原始转写:** `P = BPP`
- **英文上下文:** but it is known that if P = NP then P = BPP as
- **转写说明:** clean mathematical typography

### F3. mathematical-expression · PDF p.618 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
)_{4}^{k},
```

- **原始转写:** `4)k,`
- **英文上下文:** As we mentioned earlier, a deterministic polynomialto detect it for any of the k numbers is at most (1 time algorithm was recently discovered for primality which is very small indeed for even modestly large val-
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F4. equation-or-identity · PDF p.618 · `high`

$$
P = BPP.
$$

- **原始转写:** `P = BPP.`
- **英文上下文:** opposite, namely that P = BPP.
- **转写说明:** clean mathematical typography

### F5. probability · PDF p.618 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
M(x) =
```

- **原始转写:** `M(x) =`
- **英文上下文:** “The probability that M(x) = 1 is p.” The actual value
- **转写说明:** expression appears truncated

### F6. matrix · PDF p.618 · `medium`

$$
{0, 1}
$$

- **原始转写:** `{0, 1}`
- **英文上下文:** permanent of a {0, 1} matrix), computing the volume
- **转写说明:** fragment, residual prose, or long multi-line expression

### F7. definition · PDF p.618 · `high`

$$
[M(x) \ne f(x)] \le ^{1}
$$

- **原始转写:** `[M(x) ≠f(x)] ⩽1`
- **英文上下文:** there exists a probabilistic polynomial-time machine M of a polytope (defined by linear inequalities) in high 3for every x ∈I. dimension (see [I.4 §9] for more about this problem),
- **转写说明:** clean mathematical typography

### F8. definition · PDF p.618 · `high`

$$
x \in I.
$$

- **原始转写:** `x ∈I.`
- **英文上下文:** of a polytope (defined by linear inequalities) in high such that Pr[M(x) ≠f(x)] ⩽1 dimension (see [I.4 §9] for more about this problem), computing various parameters of physical systems, etc.
- **转写说明:** clean mathematical typography


## 定理、命题与理论陈述

本条目未检测到显式定理性陈述。

## 数学概念清单

- **如何许多 — how many** · PDF p.618
- **whatever input — whatever the input** · PDF p.618
- **bounded error，概率多项式 time — bounded error, probabilistic polynomial time** · PDF p.618

## 展开的原书交叉引用

### R1. Random Variables, Mean, and Variance (III.71 §4)

- **对应英文:** Random Variables, Mean, and Variance
- **图谱节点:** `section-concept-probability-distributions-4-random-variables-mean-and-variance-b470cd0`
- **出现次数:** 1
- **证据 PDF 页:** 618
> 原文在 PDF 第 618 页显式引用“Random Variables, Mean, and Variance（III.71 §4）”。

### R2. Distinguishing Prime Numbers from Composite Numbers (IV.3 §2)

- **对应英文:** Distinguishing Prime Numbers from Composite Numbers
- **图谱节点:** `section-field-computational-number-theory-2-distinguishing-prime-numbers-from-composite-numb-82596da`
- **出现次数:** 1
- **证据 PDF 页:** 618
> 原文在 PDF 第 618 页显式引用“Distinguishing Prime Numbers from Composite Numbers（IV.3 §2）”。


## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
