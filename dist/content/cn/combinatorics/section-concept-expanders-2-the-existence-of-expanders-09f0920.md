---
id: section-concept-expanders-2-the-existence-of-expanders-09f0920
lang: cn
name: 扩展图的存在性
name_other: The Existence of Expanders
name_cn: 扩展图的存在性
name_en: The Existence of Expanders
kind: section
kind_label: 原文章节
branch: combinatorics
branch_name: 组合数学
summary: 本节围绕“扩展图的存在性”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“扩展图”以及组合数学知识体系中的位置。
summary_cn: 本节围绕“扩展图的存在性”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“扩展图”以及组合数学知识体系中的位置。
summary_en: Within “Expanders,” this section develops the topic's definitions, questions, examples, and conceptual relationships
  for “The Existence of Expanders.” It is indexed as part of Combinatorics and connected to the source hierarchy and every
  explicit cross-reference detected in the book.
intuition: ''
objects:
- 非
- expected
- loga
- rithm
- strongly
- 显式
- 离散 cube
- 0的inverse
key_ideas: []
questions:
- 对象有多少个？
- 满足约束的最大结构是什么？
- 随机结构通常长什么样？
section: III.24 §2
book_page: 197
book_page_end: 198
pdf_page: 220
pdf_page_end: 221
author: Avi Wigderson
status: null
status_cn: null
status_en: null
level: 3
value: 2.45
color: '#34d399'
keywords:
- 扩展图的存在性
- The Existence of Expanders
- III.24 §2
- 扩展图
- Expanders
- 非
- expected
- loga
- rithm
- strongly
- 显式
- 离散 cube
- 0的inverse
source_synopsis_en: ''
outline: []
parent: concept-expanders
parent_article: concept-expanders
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: f154a4b13022f37a32b24dfca944fc9ad2e6526afd5077395673aa3f5ad13478
source_character_count: 5125
content_path: cn/combinatorics/section-concept-expanders-2-the-existence-of-expanders-09f0920.md
relations:
- target: concept-expanders
  type: belongs_to
  label: 归属
  note: “扩展图的存在性”是“扩展图”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: section-field-computational-complexity-2-efficiency-and-complexity-6dcd541
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“扩展图的存在性”显式引用“Efficiency and Complexity（IV.20 §2）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 220
  count: 1
  evidence_en:
  - that is polynomial in n . (See computational complexity [IV.20 §2] for a discussion of polynomial-time algorithms.) Descriptions
    of this kind are sometimes called
- target: field-harmonic-analysis
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“扩展图的存在性”显式引用“调和分析（IV.11）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 220
  count: 1
  evidence_en:
  - later derived such a bound using harmonic analysis [IV.11]. Note that this family of graphs is strongly explicit.
- target: section-field-extremal-combinatorics-3-probabilistic-combinatorics-234d8d1
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“扩展图的存在性”显式引用“Probabilistic Combinatorics（IV.19 §3）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 220
  count: 1
  evidence_en:
  - This proof was an early example of the probabilistic method [IV.19 §3] in combinatorics. It is not hard to see that if
    a d -regular graph is chosen uniformly at ran-
- target: field-representation-theory
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“扩展图的存在性”显式引用“表示论（IV.9）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 220
  count: 1
  evidence_en:
  - proof that G m is an expander was based on representation theory [IV.9] and did not provide any specific bound on the
    expansion constant c . Gabber and Galil
math_content_version: 0.5.0
source_catalog_id: section-concept-expanders-2-the-existence-of-expanders-09f0920
definition_count: 2
theory_statement_count: 2
formula_count: 8
concept_marker_count: 8
expanded_reference_count: 4
formula_confidence:
  high: 5
  medium: 2
  low: 1
---

# 扩展图的存在性

> English: **The Existence of Expanders**

## 概览

本节围绕“扩展图的存在性”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“扩展图”以及组合数学知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**组合数学**
- 原书位置：**III.24 §2**
- 书中页码：**197**
- PDF 页码：**220**
- 作者：**Avi Wigderson**
- 所属文章：**扩展图** / Expanders

## 核心问题

- 对象有多少个？
- 满足约束的最大结构是什么？
- 随机结构通常长什么样？

## 直接联系

- **归属** → **扩展图**：“扩展图的存在性”是“扩展图”之下的原文章节节点。
- **书内交叉引用** → **效率与复杂性**：原书在“扩展图的存在性”中显式指向“效率与复杂性”（聚合 1 次）。
- **书内交叉引用** → **调和分析**：原书在“扩展图的存在性”中显式指向“调和分析”（聚合 1 次）。
- **书内交叉引用** → **概率组合学**：原书在“扩展图的存在性”中显式指向“概率组合学”（聚合 1 次）。
- **书内交叉引用** → **表示论**：原书在“扩展图的存在性”中显式指向“表示论”（聚合 1 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# The Existence of Expanders：完整数学理论卡

> English: **The Existence of Expanders**

## 来源与覆盖

- **原书位置:** III.24 §2
- **数学分支:** combinatorics
- **定义陈述:** 2
- **理论陈述:** 2
- **公式:** 8
- **概念标记:** 8
- **显式引用:** 4

## 严谨定义与定义性陈述

### D1. strongly

- **英文术语:** strongly
- **证据位置:** PDF p.220-221; confidence `medium`

**中文结构化表述：** “strongly”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> Graphs that can be efficiently described in this way (so that listing the neighbors of a vertex takes a time that is polynomial in the logarithm of the number of vertices) are called strongly explicit.

### D2. 0的inverse

- **英文术语:** the inverse of 0
- **证据位置:** PDF p.220-221; confidence `medium`

**中文结构化表述：** “0的inverse”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> This time the vertex set is Z p, and a vertex x is connected to x + 1, x - 1, and x - 1 (where this is the inverse of x mod p, and we define the inverse of 0 to be 0).


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. inequality · PDF p.220 · `high`

$$
d \ge 3,
$$

- **原始转写:** `d ⩾3,`
- **英文上下文:** Pinkser, who proved that if n is large and d ⩾3,
- **转写说明:** clean mathematical typography

### F2. mathematical-expression · PDF p.220 · `medium`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
S is d|S|(n -|S|)/n
```

- **原始转写:** `S is d|S|(n -|S|)/n`
- **英文上下文:** dom, then the expected number of edges leaving a set a vertex takes a time that is polynomial in the loga- 2d)|S|. Stanrithm of the number of vertices) are called strongly
- **转写说明:** fragment, residual prose, or long multi-line expression

### F3. mathematical-expression · PDF p.220 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
d)_{2}|S|
```

- **原始转写:** `2d)|S|`
- **英文上下文:** a vertex takes a time that is polynomial in the loga- S is d|S|(n -|S|)/n, which is at least (1 rithm of the number of vertices) are called strongly dard “tail estimates” are then used to prove that, for
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F4. probability · PDF p.220 · `medium`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
c|S|
```

- **原始转写:** `c|S|`
- **英文上下文:** So with high probability all sets S have at least c|S|
- **转写说明:** fragment, residual prose, or long multi-line expression

### F5. mathematical-expression · PDF p.220 · `high`

$$
\mathbb{Z}_{m} \times \mathbb{Z}_{m}
$$

- **原始转写:** `Zm × Zm`
- **英文上下文:** for every integer m. The vertex set is Zm × Zm, where
- **转写说明:** clean mathematical typography

### F6. mathematical-expression · PDF p.220 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
(x, y -x), (x, y) (x +y are +1 (x, y) +, (x y, y) -y, (x +1 -, y)y, y), (x, y, (x, y +x + + x)1),,
```

- **原始转写:** `(x, y -x), (x, y) (x +y are +1 (x, y) +, (x y, y) -y, (x +1 -, y)y, y), (x, y, (x, y +x + + x)1),,`
- **英文上下文:** Zm is the set of all integers mod m. The neighbors of them to be handled.) description of any expander: it merely proves that (x, y -x + 1) (all operations are mod m). Margulis’s
- **转写说明:** clean mathematical typography

### F7. mathematical-expression · PDF p.220 · `high`

$$
(x, y -x + 1)
$$

- **原始转写:** `(x, y -x + 1)`
- **英文上下文:** (x, y -x + 1) (all operations are mod m). Margulis’s
- **转写说明:** clean mathematical typography

### F8. mathematical-expression · PDF p.220 · `high`

$$
x + 1, x -1,
$$

- **原始转写:** `x + 1, x -1,`
- **英文上下文:** set is Zp, and a vertex x is connected to x + 1, x -1,
- **转写说明:** clean mathematical typography


## 定理、命题与理论陈述

### T1. 理论陈述 · PDF p.220-221 · `medium`

**中文导读：** 这是“The Existence of Expanders”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> However, Bollobás has defined an equivalent model for random regular graphs that allows them to be handled.) Note that this proof does not give us an explicit description of any expander: it merely proves that they exist in abundance.

### T2. 定理 · PDF p.220-221 · `high`

**中文导读：** 这是“The Existence of Expanders”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> The proof that these graphs are expanders depends on a deep result in number theory, called the Selberg 3 / 16 theorem.


## 数学概念清单

- **非 — not** · PDF p.220
- **expected — expected** · PDF p.220
- **loga — loga-** · PDF p.220
- **rithm — rithm** · PDF p.220
- **strongly — strongly** · PDF p.220
- **显式 — explicit** · PDF p.220
- **离散 cube — discrete cube** · PDF p.220
- **0的inverse — the inverse of 0** · PDF p.220

## 展开的原书交叉引用

### R1. 调和分析 (IV.11)

- **对应英文:** Harmonic Analysis
- **图谱节点:** `field-harmonic-analysis`
- **出现次数:** 1
- **证据 PDF 页:** 220
> 原文在 PDF 第 220 页显式引用“调和分析（IV.11）”。

### R2. Probabilistic Combinatorics (IV.19 §3)

- **对应英文:** Probabilistic Combinatorics
- **图谱节点:** `section-field-extremal-combinatorics-3-probabilistic-combinatorics-234d8d1`
- **出现次数:** 1
- **证据 PDF 页:** 220
> 原文在 PDF 第 220 页显式引用“Probabilistic Combinatorics（IV.19 §3）”。

### R3. Efficiency and Complexity (IV.20 §2)

- **对应英文:** Efficiency and Complexity
- **图谱节点:** `section-field-computational-complexity-2-efficiency-and-complexity-6dcd541`
- **出现次数:** 1
- **证据 PDF 页:** 220
> 原文在 PDF 第 220 页显式引用“Efficiency and Complexity（IV.20 §2）”。

### R4. 表示论 (IV.9)

- **对应英文:** Representation Theory
- **图谱节点:** `field-representation-theory`
- **出现次数:** 1
- **证据 PDF 页:** 220
> 原文在 PDF 第 220 页显式引用“表示论（IV.9）”。


## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
