---
id: section-method-experimental-math-3-thinking-rationally-d699d42
lang: cn
name: 理性思考
name_other: Thinking Rationally
name_cn: 理性思考
name_en: Thinking Rationally
kind: section
kind_label: 原文章节
branch: foundations
branch_name: 基础、逻辑与集合
summary: 本节围绕“理性思考”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“实验数学”以及基础、逻辑与集合知识体系中的位置。
summary_cn: 本节围绕“理性思考”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“实验数学”以及基础、逻辑与集合知识体系中的位置。
summary_en: 'Within “Mathematics: An Experimental Science,” this section develops the topic''s definitions, questions, examples,
  and conceptual relationships for “Thinking Rationally.” It is indexed as part of Foundations, Logic & Set Theory and connected
  to the source hierarchy and every explicit cross-reference detected in the book.'
intuition: ''
objects:
- 量子
- 分拆
- consecutive
- 值
- seem always be relatively prime
- relatively prime
- Young 杨表
- Ferrers board
- every positive rational
- reduced form中的数 occurs once与only once与
- sequence的among members
key_ideas: []
questions:
- 哪些命题能够被证明？
- 公理之间是否相容或独立？
- 无限对象应如何组织？
section: VIII.5 §3
book_page: 994
book_page_end: 995
pdf_page: 1017
pdf_page_end: 1018
author: Herbert S. Wilf
status: null
status_cn: null
status_en: null
level: 3
value: 2.45
color: '#a78bfa'
keywords:
- 理性思考
- Thinking Rationally
- VIII.5 §3
- 实验数学
- 'Mathematics: An Experimental Science'
- 量子
- 分拆
- consecutive
- 值
- seem always be relatively prime
- relatively prime
- Young 杨表
- Ferrers board
- every positive rational
- reduced form中的数 occurs once与only once与
- sequence的among members
source_synopsis_en: ''
outline: []
parent: method-experimental-math
parent_article: method-experimental-math
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: ae5a02e5548c734f49324f5063daea35dce776038b00a0b319234b1abfa612a6
source_character_count: 4878
content_path: cn/foundations/section-method-experimental-math-3-thinking-rationally-d699d42.md
relations:
- target: method-experimental-math
  type: belongs_to
  label: 归属
  note: “理性思考”是“实验数学”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: section-field-enumerative-combinatorics-2-4-generatingfunctionology-7d754d8
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“理性思考”显式引用“Generatingfunctionology（IV.18 §2.4）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 1017
  count: 1
  evidence_en:
  - (Generating functions are discussed in algebraic and enumerative combinatorics [IV.18 §§2.4, 3], or see Wilf (1994).)
    This helps us to avoid much program-
math_content_version: 0.5.0
source_catalog_id: section-method-experimental-math-3-thinking-rationally-d699d42
definition_count: 0
theory_statement_count: 1
formula_count: 21
concept_marker_count: 11
expanded_reference_count: 1
formula_confidence:
  medium: 1
  high: 17
  low: 3
---

# 理性思考

> English: **Thinking Rationally**

## 概览

本节围绕“理性思考”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“实验数学”以及基础、逻辑与集合知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**基础、逻辑与集合**
- 原书位置：**VIII.5 §3**
- 书中页码：**994**
- PDF 页码：**1017**
- 作者：**Herbert S. Wilf**
- 所属文章：**实验数学** / Mathematics as an Experimental Science

## 核心问题

- 哪些命题能够被证明？
- 公理之间是否相容或独立？
- 无限对象应如何组织？

## 直接联系

- **归属** → **实验数学**：“理性思考”是“实验数学”之下的原文章节节点。
- **书内交叉引用** → **生成函数学**：原书在“理性思考”中显式指向“生成函数学”（聚合 1 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# Thinking Rationally：完整数学理论卡

> English: **Thinking Rationally**

## 来源与覆盖

- **原书位置:** VIII.5 §3
- **数学分支:** foundations
- **定义陈述:** 0
- **理论陈述:** 1
- **公式:** 21
- **概念标记:** 11
- **显式引用:** 1

## 严谨定义与定义性陈述

本条目未检测到显式定义句；请结合下方理论陈述与公式阅读。

## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. mathematical-expression · PDF p.1017 · `medium`

$$
{b(n)}
$$

- **原始转写:** `{b(n)}`
- **英文上下文:** try to learn more about the sequence {b(n)} in gen-
- **转写说明:** fragment, residual prose, or long multi-line expression

### F2. mathematical-expression · PDF p.1017 · `high`

$$
{b(n)}^{94}
$$

- **原始转写:** `{b(n)}94`
- **英文上下文:** eral. To do that we open up our telescope, and calculate the first ninety-five members of the sequence, 0, which are shown in table 1. The question is now, as it always is in the mathematics laboratory,
- **转写说明:** clean mathematical typography

### F3. equation-or-identity · PDF p.1017 · `high`

$$
b(n) = 1.
$$

- **原始转写:** `b(n) = 1.`
- **英文上下文:** is 1 less than a power of 2, it seems that b(n) = 1.
- **转写说明:** clean mathematical typography

### F4. equation-or-identity · PDF p.1017 · `high`

$$
n = 1000
$$

- **原始转写:** `n = 1000`
- **英文上下文:** ful for a quest like this as computations up to n = 1000
- **转写说明:** clean mathematical typography

### F5. equation-or-identity · PDF p.1017 · `high`

$$
n = 2^{a}
$$

- **原始转写:** `n = 2a`
- **英文上下文:** OK, did you notice that if n = 2athen b(n) appears
- **转写说明:** clean mathematical typography

### F6. mathematical-expression · PDF p.1017 · `high`

$$
-^{a + 1}
$$

- **原始转写:** `a+1-`
- **英文上下文:** of n between 2aand 2a+1-1, inclusive, the largest value
- **转写说明:** clean mathematical typography

### F7. mathematical-expression · PDF p.1017 · `high`

$$
a + 2b + 4c + 8d + 16e + 32f + \cdot \cdot \cdot,
$$

- **原始转写:** `a + 2b + 4c + 8d + 16e + 32f + · · ·,`
- **英文上下文:** Stan Wagon for the Problem of the Week archive). How many ways can 90 316 be written as where the coefficients can be any of 0, 1, or 2? In standard combinatorial terminology, the question
- **转写说明:** clean mathematical typography

### F8. mathematical-expression · PDF p.1017 · `high`

$$
F_{a + 2}
$$

- **原始转写:** `Fa+2`
- **英文上下文:** Fa+2. There are many intriguing things going on in this
- **转写说明:** clean mathematical typography

### F9. equation-or-identity · PDF p.1017 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
b(5) =
```

- **原始转写:** `b(5) =`
- **英文上下文:** subject to the same restrictions. Thus b(5) = 2 and the
- **转写说明:** expression appears truncated

### F10. equation-or-identity · PDF p.1017 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
= 2 + 2 + 1.
```

- **原始转写:** `= 2 + 2 + 1.`
- **英文上下文:** two relevant partitions are 5 = 4 + 1 and 5 = 2 + 2 + 1.
- **转写说明:** clean mathematical typography

### F11. recurrence · PDF p.1017 · `high`

$$
b(n =2n 0 +, 1 1, 2) =... b(n), with \text{and} b( b(0) =2n 1. + 2) = b(n) + b(n + 1), \text{for}
$$

- **原始转写:** `b(n =2n 0 +, 1 1, 2) =... b(n), with and b(b(0) =2n 1. + 2) = b(n) + b(n + 1), for`
- **英文上下文:** two relevant partitions are 5 = 4 + 1 and 5 = 2 + 2 + 1. Then it is easy to see that b(n) satisfies the recurrences It is now easy to calculate particular values of b(n). This can be done directly from the recurrence, which is
- **转写说明:** clean mathematical typography

### F12. mathematical-expression · PDF p.1017 · `high`

$$
b(n), b(n + 1)
$$

- **原始转写:** `b(n), b(n + 1)`
- **英文上下文:** easy. If m is the smallest n for which b(n), b(n + 1)
- **转写说明:** clean mathematical typography

### F13. mathematical-expression · PDF p.1017 · `high`

$$
{b(n)}^{\infty}
$$

- **原始转写:** `{b(n)}∞`
- **英文上下文:** can be shown quite easily that our sequence {b(n)}∞
- **转写说明:** clean mathematical typography

### F14. recurrence · PDF p.1017 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
m = 2k +
```

- **原始转写:** `m = 2k +`
- **英文上下文:** both of them. If m = 2k + 1 is odd, then the recurrence
- **转写说明:** expression appears truncated

### F15. equation-or-identity · PDF p.1017 · `high`

$$
b(n)x_{n = 0}^{n} = (1 + x^{2 j} + x^{2 \cdot 2 j} ).
$$

- **原始转写:** `n=0b(n)xn=(1 + x2j+ x2·2j).`
- **英文上下文:** \sum j=0 VIII.
- **转写说明:** clean mathematical typography

### F16. equation-or-identity · PDF p.1017 · `high`

$$
j=0
$$

- **原始转写:** `j=0`
- **英文上下文:** b(n)xn= n=0 VIII. Final Perspectives
- **转写说明:** clean mathematical typography

### F17. mathematical-expression · PDF p.1018 · `high`

$$
b(k + 1)
$$

- **原始转写:** `b(k + 1)`
- **英文上下文:** implies that p divides b(k) and b(k + 1), contradict-
- **转写说明:** clean mathematical typography

### F18. equation-or-identity · PDF p.1018 · `high`

$$
m = 2k
$$

- **原始转写:** `m = 2k`
- **英文上下文:** ing the minimality, whereas if m = 2k is even, the
- **转写说明:** clean mathematical typography

### F19. equation-or-identity · PDF p.1018 · `high`

$$
n = a_{1} +a_{2} +\cdot \cdot \cdot +a_{k}
$$

- **原始转写:** `n = a1 +a2 +· · ·+ak`
- **英文上下文:** n = a1 +a2 +· · ·+ak of that integer. We’ll use the inte-
- **转写说明:** clean mathematical typography

### F20. equation-or-identity · PDF p.1018 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
= 3+2+
```

- **原始转写:** `= 3+2+`
- **英文上下文:** ger n = 6 and the partition 6 = 3+2+1 as an example.
- **转写说明:** expression appears truncated

### F21. mathematical-expression · PDF p.1018 · `high`

$$
{b(n)/b(n+1)}^{\infty}
$$

- **原始转写:** `{b(n)/b(n+1)}∞`
- **英文上下文:** among the members of the sequence {b(n)/b(n+1)}∞
- **转写说明:** clean mathematical typography


## 定理、命题与理论陈述

### T1. 理论陈述 · PDF p.1017-1018 · `medium`

**中文导读：** 这是“Thinking Rationally”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Mathematics: An Experimental Science Table 1 The first ninety-five values of b(n). implies that p divides b(k) and b(k + 1), contradicting the minimality, whereas if m = 2 k is even, the recurrence again gives that result, finishing the proof.


## 数学概念清单

- **量子 — Quantum** · PDF p.1017
- **分拆 — partitions** · PDF p.1017
- **consecutive — consecutive** · PDF p.1017
- **值 — values of** · PDF p.1017
- **seem always be relatively prime — seem always to be relatively prime** · PDF p.1017
- **relatively prime — relatively prime** · PDF p.1017
- **Young 杨表 — Young tableaux** · PDF p.1018
- **Ferrers board — Ferrers board** · PDF p.1018
- **every positive rational — every positive rational** · PDF p.1018
- **reduced form中的数 occurs once与only once与 — number occurs once and only once, and in reduced form** · PDF p.1018
- **sequence的among members — among the members of the sequence** · PDF p.1018

## 展开的原书交叉引用

### R1. Generatingfunctionology (IV.18 §2.4)

- **对应英文:** Generatingfunctionology
- **图谱节点:** `section-field-enumerative-combinatorics-2-4-generatingfunctionology-7d754d8`
- **出现次数:** 1
- **证据 PDF 页:** 1017
> 原文在 PDF 第 1017 页显式引用“Generatingfunctionology（IV.18 §2.4）”。


## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
