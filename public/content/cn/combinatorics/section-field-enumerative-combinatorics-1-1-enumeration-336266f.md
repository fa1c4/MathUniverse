---
id: section-field-enumerative-combinatorics-1-1-enumeration-336266f
lang: cn
name: 枚举
name_other: Enumeration
name_cn: 枚举
name_en: Enumeration
kind: section
kind_label: 原文章节
branch: combinatorics
branch_name: 组合数学
summary: 本节围绕“枚举”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“枚举与代数组合”以及组合数学知识体系中的位置。
summary_cn: 本节围绕“枚举”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“枚举与代数组合”以及组合数学知识体系中的位置。
summary_en: Within “Enumerative and Algebraic Combinatorics,” this section develops the topic's definitions, questions, examples,
  and conceptual relationships for “Enumeration.” It is indexed as part of Combinatorics and connected to the source hierarchy
  and every explicit cross-reference detected in the book.
intuition: ''
objects:
- infinitely
- answer
- legal bracketing
- 三
- defined
- tree
- labeled
- simple
- connected
- polynomial-time 算法
- if
- then
- else
- else if
- 是 odd，then
- self-avoiding walk
key_ideas: []
questions:
- 对象有多少个？
- 满足约束的最大结构是什么？
- 随机结构通常长什么样？
section: IV.18 §1.1
book_page: 550
book_page_end: 551
pdf_page: 573
pdf_page_end: 574
author: Doron Zeilberger
status: null
status_cn: null
status_en: null
level: 4
value: 1.9200000000000002
color: '#34d399'
keywords:
- 枚举
- Enumeration
- IV.18 §1.1
- 枚举与代数组合
- Enumerative and Algebraic Combinatorics
- infinitely
- answer
- legal bracketing
- 三
- defined
- tree
- labeled
- simple
- connected
- polynomial-time 算法
- if
- then
- else
- else if
- 是 odd，then
- self-avoiding walk
source_synopsis_en: ''
outline: []
parent: section-field-enumerative-combinatorics-1-introduction-08f6b88
parent_article: field-enumerative-combinatorics
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: f4d15ab956aab1aa91966cb0f0b69a2527e89156d5bc38343a719e7811528412
source_character_count: 5171
content_path: cn/combinatorics/section-field-enumerative-combinatorics-1-1-enumeration-336266f.md
relations:
- target: section-field-enumerative-combinatorics-1-introduction-08f6b88
  type: belongs_to
  label: 归属
  note: “枚举”是“引言”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: field-computational-complexity
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“枚举”显式引用“计算复杂性（IV.20）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 574
  count: 1
  evidence_en:
  - 'came along: computer science. Here one is interested in the computational complexity [IV.20] of algorithms: that is,
    in the number of steps it takes to execute them.'
- target: concept-graphs
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“枚举”显式引用“图（III.34）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 574
  count: 1
  evidence_en:
  - n vertices, then a n = n n - 2 . (A tree is a connected graph [III.34] without cycles, and it is labeled if the vertices
    have distinct names.)
- target: concept-permutation-groups
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“枚举”显式引用“置换群（III.68）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 573
  count: 1
  evidence_en:
  - (ii) Rabbi Levi Ben Gerson. If A n is the set of permutations [III.68] on { 1 , . . . , n } , then a n = n !. (iii) Catalan.
    If A n is the set of legal bracketings with n
- target: field-critical-phenomena
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“枚举”显式引用“临界现象的概率模型（IV.25）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 574
  count: 1
  evidence_en:
  - by and large, weighted enumeration of lattice models (see phase transitions and universality [IV.25]). About fifty years
    ago, another important customer
math_content_version: 0.5.0
source_catalog_id: section-field-enumerative-combinatorics-1-1-enumeration-336266f
definition_count: 1
theory_statement_count: 3
formula_count: 28
concept_marker_count: 16
expanded_reference_count: 4
formula_confidence:
  high: 23
  medium: 3
  low: 2
---

# 枚举

> English: **Enumeration**

## 概览

本节围绕“枚举”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“枚举与代数组合”以及组合数学知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**组合数学**
- 原书位置：**IV.18 §1.1**
- 书中页码：**550**
- PDF 页码：**573**
- 作者：**Doron Zeilberger**
- 所属文章：**枚举与代数组合** / Enumerative and Algebraic Combinatorics

## 核心问题

- 对象有多少个？
- 满足约束的最大结构是什么？
- 随机结构通常长什么样？

## 直接联系

- **归属** → **引言**：“枚举”是“引言”之下的原文章节节点。
- **书内交叉引用** → **计算复杂性**：原书在“枚举”中显式指向“计算复杂性”（聚合 1 次）。
- **书内交叉引用** → **图**：原书在“枚举”中显式指向“图”（聚合 1 次）。
- **书内交叉引用** → **置换群**：原书在“枚举”中显式指向“置换群”（聚合 1 次）。
- **书内交叉引用** → **临界现象的概率模型**：原书在“枚举”中显式指向“临界现象的概率模型”（聚合 1 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# Enumeration：完整数学理论卡

> English: **Enumeration**

## 来源与覆盖

- **原书位置:** IV.18 §1.1
- **数学分支:** combinatorics
- **定义陈述:** 1
- **理论陈述:** 3
- **公式:** 28
- **概念标记:** 16
- **显式引用:** 4

## 严谨定义与定义性陈述

### D1. answer

- **英文术语:** answer
- **证据位置:** PDF p.573-574; confidence `medium`

**中文结构化表述：** “answer”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> To be precise, given an infinite sequence of sets {A n} ∞ n = 0, where each set A n consists of objects satisfying some combinatorial specifications that depend on the parameter n, answer the question: How many elements does A n have?


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. mathematical-expression · PDF p.573 · `high`

$$
{A_{n}}^{\infty}
$$

- **原始转写:** `{An}∞`
- **英文上下文:** the sets in an infinite family. To be precise, given an infinite sequence of sets n=0, where each set An consists of objects satisfying some combinatorial specifications that depend
- **转写说明:** clean mathematical typography

### F2. mathematical-expression · PDF p.573 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
|A_{n}|
```

- **原始转写:** `|An|`
- **英文上下文:** instead of |An|. That is, an will stand for the number
- **转写说明:** clean mathematical typography

### F3. mathematical-expression · PDF p.573 · `medium`

$$
{1,..., n},
$$

- **原始转写:** `{1,..., n},`
- **英文上下文:** (i) I Ching. If An is the set of all subsets of {1,..., n},
- **转写说明:** fragment, residual prose, or long multi-line expression

### F4. equation-or-identity · PDF p.573 · `high`

$$
a_{n} = 2^{n}.
$$

- **原始转写:** `an = 2n.`
- **英文上下文:** of elements of An. (i) I Ching. If An is the set of all subsets of {1,..., n}, (ii) Rabbi Levi Ben Gerson. If An is the set of permutations [III.68] on {1,..., n}, then an = n!.
- **转写说明:** clean mathematical typography

### F5. equation-or-identity · PDF p.573 · `high`

$$
{1,..., n}, \text{then} a_{n} = n
$$

- **原始转写:** `{1,..., n}, then an = n`
- **英文上下文:** then an = 2n. (ii) Rabbi Levi Ben Gerson. If An is the set of permu- (iii) Catalan. If An is the set of legal bracketings with n opening brackets and n closing brackets, then an =
- **转写说明:** clean mathematical typography

### F6. mathematical-expression · PDF p.573 · `high`

$$
(2n)!/(n + 1)!n
$$

- **原始转写:** `(2n)!/(n + 1)!n`
- **英文上下文:** (iii) Catalan. If An is the set of legal bracketings with n opening brackets and n closing brackets, then an = n opening brackets and n closing brackets such that at no point in the sequence has the number of closing
- **转写说明:** clean mathematical typography

### F7. mathematical-expression · PDF p.573 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
[ ][ ] and [ [ ] ].)
```

- **原始转写:** `[][] and [[]].)`
- **英文上下文:** brackets exceeded the number of opening brackets. For instance, when n = 2 the legal bracketings are (iv) leonardo of pisa [VI.6]. Let An be the set of finite sequences that consist only of 1s and 2s and
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F8. mathematical-expression · PDF p.573 · `high`

$$
n+1
$$

- **原始转写:** `n+1`
- **英文上下文:** √ n+1 1+
- **转写说明:** clean mathematical typography

### F9. equation-or-identity · PDF p.573 · `high`

$$
a_{n} =1
$$

- **原始转写:** `an =1`
- **英文上下文:** 1+ 1- √.
- **转写说明:** clean mathematical typography

### F10. recurrence · PDF p.573 · `high`

$$
a_{n} =_{k = 0}^{⌊ n/ 2 ⌋} n -k
$$

- **原始转写:** `an =⌊kn/=20⌋n -k`
- **英文上下文:** (iii) an = Fn+1, where Fn is the sequence defined by the recurrence Fn = Fn-1 + Fn-2, subject to the
- **转写说明:** clean mathematical typography

### F11. equation-or-identity · PDF p.573 · `high`

$$
|A| =_{a \in A}
$$

- **原始转写:** `|A| =a∈A`
- **英文上下文:** \sum 1. In words: the number of elements in A is the sum over all elements of A of the constant function 1.
- **转写说明:** clean mathematical typography

### F12. definition · PDF p.573 · `high`

$$
a_{n} = F_{n + 1}
$$

- **原始转写:** `an = Fn+1`
- **英文上下文:** (iii) an = Fn+1, where Fn is the sequence defined by
- **转写说明:** clean mathematical typography

### F13. recurrence · PDF p.573 · `high`

$$
F_{n} = F_{n - 1} + F_{n - 2}
$$

- **原始转写:** `Fn = Fn-1 + Fn-2`
- **英文上下文:** the recurrence Fn = Fn-1 + Fn-2, subject to the
- **转写说明:** clean mathematical typography

### F14. recurrence · PDF p.573 · `high`

$$
F_{0} = 0, F_{1} = 1.
$$

- **原始转写:** `F0 = 0, F1 = 1.`
- **英文上下文:** (iii) an = Fn+1, where Fn is the sequence defined by the recurrence Fn = Fn-1 + Fn-2, subject to the
- **转写说明:** clean mathematical typography

### F15. equation-or-identity · PDF p.574 · `high`

$$
a_{n} = n^{n - 2}
$$

- **原始转写:** `an = nn-2`
- **英文上下文:** n vertices, then an = nn-2. (A tree is a connected
- **转写说明:** clean mathematical typography

### F16. equation-or-identity · PDF p.574 · `high`

$$
a_{n} = 2^{n(n - 1 )/ 2}
$$

- **原始转写:** `an = 2n(n-1)/2`
- **英文上下文:** vertices, then an = 2n(n-1)/2. (A graph is simple if it
- **转写说明:** clean mathematical typography

### F17. equation-or-identity · PDF p.574 · `high`

$$
2_{k = 0}^{k(k - 1 )/ 2}
$$

- **原始转写:** `k=02k(k-1)/2`
- **英文上下文:** ∞ \sum The following tools are indispensable to the enumera- (viii) If An is the set of Latin squares of size n (n × n
- **转写说明:** clean mathematical typography

### F18. mathematical-expression · PDF p.574 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
n (n \times n
```

- **原始转写:** `n (n × n`
- **英文上下文:** (viii) If An is the set of Latin squares of size n (n × n
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F19. mathematical-expression · PDF p.574 · `medium`

$$
{1,..., n}
$$

- **原始转写:** `{1,..., n}`
- **英文上下文:** mutation of {1,..., n}), then not even a good approx-
- **转写说明:** fragment, residual prose, or long multi-line expression

### F20. equation-or-identity · PDF p.574 · `high`

$$
a_{n} = 2^{n}
$$

- **原始转写:** `an = 2n`
- **英文上下文:** inputs n and outputs an. For example, an = 2nis
- **转写说明:** clean mathematical typography

### F21. equation-or-identity · PDF p.574 · `high`

$$
else n = a_{n} 0 = \text{then} 2 \cdot a a\frac{n}{n}_{-} =_{1}, 1,
$$

- **原始转写:** `else n = an 0 = then 2 · a ann- =1, 1,`
- **英文上下文:** shorthand for the recursive algorithm equals the size of A raised to the power the size of B. {0, 1}, equals 2n. which takes O(n) steps. However, using the algorithm
- **转写说明:** clean mathematical typography

### F22. mathematical-expression · PDF p.574 · `medium`

$$
{1, 2,..., n}
$$

- **原始转写:** `{1, 2,..., n}`
- **英文上下文:** which can be viewed as functions from {1, 2,..., n} to
- **转写说明:** fragment, residual prose, or long multi-line expression

### F23. mathematical-expression · PDF p.574 · `high`

$$
{0, 1}, equals 2^{n}.
$$

- **原始转写:** `{0, 1}, equals 2n.`
- **英文上下文:** which can be viewed as functions from {1, 2,..., n} to else an = 2 · an-1, which takes O(n) steps. However, using the algorithm 2.2
- **转写说明:** clean mathematical typography

### F24. equation-or-identity · PDF p.574 · `high`

$$
n = 0 \text{then} a_{n} = 1,
$$

- **原始转写:** `n = 0 then an = 1,`
- **英文上下文:** which takes O(n) steps. However, using the algorithm 2.2 else if n is odd, then an = 2an-1, If
- **转写说明:** clean mathematical typography

### F25. equation-or-identity · PDF p.574 · `high`

$$
a_{n} = 2a_{n - 1},
$$

- **原始转写:** `an = 2an-1,`
- **英文上下文:** else if n is odd, then an = 2an-1,
- **转写说明:** clean mathematical typography

### F26. equation-or-identity · PDF p.574 · `high`

$$
a_{n} = a\frac{2}{n/}_{2}
$$

- **原始转写:** `an = a2n/2`
- **英文上下文:** else if n is odd, then an = 2an-1, If takes O(log n) steps, much faster than Wilf demands. and if bnk, the number of elements of Bnk, is “nice” (and
- **转写说明:** clean mathematical typography

### F27. mathematical-expression · PDF p.574 · `high`

$$
O(c^{n})
$$

- **原始转写:** `O(cn)`
- **英文上下文:** the best algorithm known is exponential, O(cn), and
- **转写说明:** clean mathematical typography

### F28. mathematical-expression · PDF p.574 · `high`

$$
x_{i - 1}
$$

- **原始转写:** `xi-1`
- **英文上下文:** is one of the four neighbors of xi-1 and no two of
- **转写说明:** clean mathematical typography


## 定理、命题与理论陈述

### T1. 定理 · PDF p.573-574 · `high`

**中文导读：** 这是“Enumeration”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> 1.1 Enumeration The fundamental theorem of enumeration, independently discovered by several anonymous cave dwellers, states that ∑ 1. | A | = a ∈ A In words: the number of elements in A is the sum over all elements of A of the constant function 1.

### T2. 公式性陈述 · PDF p.573-574 · `medium`

**中文导读：** 这是“Enumeration”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> While this formula is still useful after all these years, enumerating specific finite sets is no longer considered IV.

### T3. 公式性陈述 · PDF p.573-574 · `medium`

**中文导读：** 这是“Enumeration”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Wilf arrived at this definition after he refereed a paper proposing a “formula” for the answer to question (viii), and realized that its “computational complexity” exceeds that of the caveman’s formula of direct counting.


## 数学概念清单

- **infinitely — infinitely** · PDF p.573
- **answer — answer** · PDF p.573
- **legal bracketing — legal bracketing** · PDF p.573
- **三 — three** · PDF p.573
- **defined — defined** · PDF p.573
- **tree — tree** · PDF p.574
- **labeled — labeled** · PDF p.574
- **simple — simple** · PDF p.574
- **connected — connected** · PDF p.574
- **polynomial-time 算法 — polynomial-time algorithm** · PDF p.574
- **if — if** · PDF p.574
- **then — then** · PDF p.574
- **else — else** · PDF p.574
- **else if — else if** · PDF p.574
- **是 odd，then — is odd, then** · PDF p.574
- **self-avoiding walk — self-avoiding walk** · PDF p.574

## 展开的原书交叉引用

### R1. 图 (III.34)

- **对应英文:** Graphs
- **图谱节点:** `concept-graphs`
- **出现次数:** 1
- **证据 PDF 页:** 574
> 原文在 PDF 第 574 页显式引用“图（III.34）”。

### R2. 置换群 (III.68)

- **对应英文:** Permutation Groups
- **图谱节点:** `concept-permutation-groups`
- **出现次数:** 1
- **证据 PDF 页:** 573
> 原文在 PDF 第 573 页显式引用“置换群（III.68）”。

### R3. 计算复杂性 (IV.20)

- **对应英文:** Computational Complexity
- **图谱节点:** `field-computational-complexity`
- **出现次数:** 1
- **证据 PDF 页:** 574
> 原文在 PDF 第 574 页显式引用“计算复杂性（IV.20）”。

### R4. 临界现象的概率模型 (IV.25)

- **对应英文:** Probabilistic Models of Critical Phenomena
- **图谱节点:** `field-critical-phenomena`
- **出现次数:** 1
- **证据 PDF 页:** 574
> 原文在 PDF 第 574 页显式引用“临界现象的概率模型（IV.25）”。


## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
