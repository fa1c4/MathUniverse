---
id: section-concept-expanders-3-expanders-and-eigenvalues-93b326e
lang: cn
name: 扩展图与特征值
name_other: Expanders and Eigenvalues
name_cn: 扩展图与特征值
name_en: Expanders and Eigenvalues
kind: section
kind_label: 原文章节
branch: combinatorics
branch_name: 组合数学
summary: 本节围绕“扩展图与特征值”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“扩展图”以及组合数学知识体系中的位置。
summary_cn: 本节围绕“扩展图与特征值”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“扩展图”以及组合数学知识体系中的位置。
summary_en: Within “Expanders,” this section develops the topic's definitions, questions, examples, and conceptual relationships
  for “Expanders and Eigenvalues.” It is indexed as part of Combinatorics and connected to the source hierarchy and every
  explicit cross-reference detected in the book.
intuition: ''
objects:
- adjacency matrix
- spectral 间隙
- 显式
key_ideas: []
questions:
- 对象有多少个？
- 满足约束的最大结构是什么？
- 随机结构通常长什么样？
section: III.24 §3
book_page: 198
book_page_end: 198
pdf_page: 221
pdf_page_end: 221
author: Avi Wigderson
status: null
status_cn: null
status_en: null
level: 3
value: 2.45
color: '#34d399'
keywords:
- 扩展图与特征值
- Expanders and Eigenvalues
- III.24 §3
- 扩展图
- Expanders
- adjacency matrix
- spectral 间隙
- 显式
source_synopsis_en: ''
outline: []
parent: concept-expanders
parent_article: concept-expanders
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: 7e70e4866146cea379f4344c6f5a5d744e8dfe115128e2f9bfe2882fd5abe3a2
source_character_count: 4006
content_path: cn/combinatorics/section-concept-expanders-3-expanders-and-eigenvalues-93b326e.md
relations:
- target: concept-expanders
  type: belongs_to
  label: 归属
  note: “扩展图与特征值”是“扩展图”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: section-article-i-3-some-fundamental-mathematical-definitions-4-3-eigenvalues-and-eigenvectors-49008f3
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“扩展图与特征值”显式引用“Eigenvalues and Eigenvectors（I.3 §4.3）”，聚合 2 次。
  directed: true
  weight: 0.48
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 221
  count: 2
  evidence_en:
  - and symmetric, and therefore has n real eigenvalues [I.3 §4.3] λ 1 , λ 2 , . . . , λ n , which we name in such a way that
    λ 1 ⩾ λ 2 ⩾ · · · ⩾ λ n . Moreover, eigenvectors
  - that λ 1 ⩾ λ 2 ⩾ · · · ⩾ λ n . Moreover, eigenvectors [I.3 §4.3] with distinct eigenvalues are orthogonal. It turns out
    that these eigenvalues encode a great deal
- target: section-field-computational-complexity-3-the-p-versus-np-question-013dc38
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“扩展图与特征值”显式引用“The P versus NP Question（IV.20 §3）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 221
  count: 1
  evidence_en:
  - an exponentially long task. And, indeed, this problem turns out to be co-np complete [IV.20 §§3, 4]. However, we shall
    now describe a closely related property
math_content_version: 0.5.0
source_catalog_id: section-concept-expanders-3-expanders-and-eigenvalues-93b326e
definition_count: 3
theory_statement_count: 4
formula_count: 12
concept_marker_count: 3
expanded_reference_count: 2
formula_confidence:
  medium: 6
  high: 6
---

# 扩展图与特征值

> English: **Expanders and Eigenvalues**

## 概览

本节围绕“扩展图与特征值”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“扩展图”以及组合数学知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**组合数学**
- 原书位置：**III.24 §3**
- 书中页码：**198**
- PDF 页码：**221**
- 作者：**Avi Wigderson**
- 所属文章：**扩展图** / Expanders

## 核心问题

- 对象有多少个？
- 满足约束的最大结构是什么？
- 随机结构通常长什么样？

## 直接联系

- **归属** → **扩展图**：“扩展图与特征值”是“扩展图”之下的原文章节节点。
- **书内交叉引用** → **特征值与特征向量**：原书在“扩展图与特征值”中显式指向“特征值与特征向量”（聚合 2 次）。
- **书内交叉引用** → **P 与 NP 问题**：原书在“扩展图与特征值”中显式指向“P 与 NP 问题”（聚合 1 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# Expanders and Eigenvalues：完整数学理论卡

> English: **Expanders and Eigenvalues**

## 来源与覆盖

- **原书位置:** III.24 §3
- **数学分支:** combinatorics
- **定义陈述:** 3
- **理论陈述:** 4
- **公式:** 12
- **概念标记:** 3
- **显式引用:** 2

## 严谨定义与定义性陈述

### D1. adjacency matrix

- **英文术语:** adjacency matrix
- **证据位置:** PDF p.221; confidence `high`

**中文结构化表述：** “adjacency matrix”按英文陈述中的等式、集合或公理条件定义。

**原文严谨表述：**

> Given a graph G with n vertices, its adjacency matrix A is the n × n matrix where A uv is defined to be 1 if u is joined to v and 0 otherwise.

### D2. spectral 间隙

- **英文术语:** spectral gaps
- **证据位置:** PDF p.221; confidence `medium`

**中文结构化表述：** spectral 间隙 的充要条件为：there is some constant a > 0 such that the spectral gaps d - λ 2 are at least a for every graph in the family。

**原文严谨表述：**

> From this it follows that an infinite family of d -regular graphs is a family of expanders if and only if there is some constant a > 0 such that the spectral gaps d - λ 2 are at least a for every graph in the family.

### D3. Definition 3

- **英文术语:** Definition 3
- **证据位置:** PDF p.221; confidence `medium`

**中文结构化表述：** “”采用英文陈述中给出的记号。

**原文严谨表述：**

> Another important parameter of a d -regular graph G is the largest absolute value of any eigenvalue apart from λ 1; this parameter is denoted by λ(G).


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. mathematical-expression · PDF p.221 · `medium`

$$
d|A| |B|/n
$$

- **原始转写:** `d|A| |B|/n`
- **英文上下文:** of edges from A to B to be about d|A| |B|/n. It can be
- **转写说明:** fragment, residual prose, or long multi-line expression

### F2. mathematical-expression · PDF p.221 · `medium`

$$
G, E(A, B)
$$

- **原始转写:** `G, E(A, B)`
- **英文上下文:** graph G, E(A, B) will differ from this expected amount
- **转写说明:** fragment, residual prose, or long multi-line expression

### F3. mathematical-expression · PDF p.221 · `medium`

$$
\lambda (G)
$$

- **原始转写:** `λ(G)`
- **英文上下文:** graph G, E(A, B) will differ from this expected amount \int |A| |B|. Therefore, if λ(G) is a small fraction of d, then between any two reasonably large
- **转写说明:** fragment, residual prose, or long multi-line expression

### F4. mathematical-expression · PDF p.221 · `medium`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
|A| |B|
```

- **原始转写:** `|A| |B|`
- **英文上下文:** \int by at most λ(G) fraction of d, then between any two reasonably large sets A and B we get roughly the number of edges that
- **转写说明:** fragment, residual prose, or long multi-line expression

### F5. mathematical-expression · PDF p.221 · `medium`

$$
d -1 -g(n)
$$

- **原始转写:** `d -1 -g(n)`
- **英文上下文:** √ always at least 2 g that tends to zero as n increases. Friedman proved that almost all d-regular graphs G with n vertices have
- **转写说明:** fragment, residual prose, or long multi-line expression

### F6. inequality · PDF p.221 · `high`

$$
\lambda _{1} \ge \lambda _{2} \ge \cdot \cdot \cdot \ge \lambda _{n}
$$

- **原始转写:** `λ1 ⩾λ2 ⩾· · · ⩾λn`
- **英文上下文:** that λ1 ⩾λ2 ⩾· · · ⩾λn. Moreover, eigenvectors
- **转写说明:** clean mathematical typography

### F7. inequality · PDF p.221 · `high`

$$
\lambda (G) \le 2 d -1 + h(n), \text{where} h(n)
$$

- **原始转写:** `λ(G) ⩽2d -1 + h(n), where h(n)`
- **英文上下文:** that almost all d-regular graphs G with n vertices have √ a typical d-regular graph comes very close to matching the best possible bound for λ(G). The proof was
- **转写说明:** clean mathematical typography

### F8. mathematical-expression · PDF p.221 · `medium`

$$
d -1.
$$

- **原始转写:** `d -1.`
- **英文上下文:** structed, for each d such that d -1 is a prime power, a √ family of d-regular graphs G with λ(G) = 2 Applications of Expanders
- **转写说明:** fragment, residual prose, or long multi-line expression

### F9. equation-or-identity · PDF p.221 · `high`

$$
\lambda (G) = 2
$$

- **原始转写:** `λ(G) = 2`
- **英文上下文:** family of d-regular graphs G with λ(G) = 2
- **转写说明:** clean mathematical typography

### F10. mathematical-expression · PDF p.221 · `high`

$$
(d_{2} -\lambda _{2})
$$

- **原始转写:** `2(d -λ2)`
- **英文上下文:** More precisely, it can be shown that c lies between \int 2d(d -λ2). From this it follows that an infinite family of d-regular graphs is a family of
- **转写说明:** clean mathematical typography

### F11. mathematical-expression · PDF p.221 · `high`

$$
2d(d -\lambda _{2})
$$

- **原始转写:** `2d(d -λ2)`
- **英文上下文:** 2d(d -λ2). From this it follows that
- **转写说明:** clean mathematical typography

### F12. mathematical-expression · PDF p.221 · `high`

$$
d -\lambda _{2}
$$

- **原始转写:** `d -λ2`
- **英文上下文:** such that the spectral gaps d -λ2 are at least a for
- **转写说明:** clean mathematical typography


## 定理、命题与理论陈述

### T1. 理论陈述 · PDF p.221 · `medium`

**中文导读：** 这是“Expanders and Eigenvalues”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> More precisely, it can be shown that c lies between ∫ 2 (d - λ 2) and 2 d(d - λ 2).

### T2. 理论陈述 · PDF p.221 · `medium`

**中文导读：** 这是“Expanders and Eigenvalues”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> If G were random, a small calculation shows that we would expect the number E(A, B) of edges from A to B to be about d | A | | B | /n.

### T3. 理论陈述 · PDF p.221 · `medium`

**中文导读：** 这是“Expanders and Eigenvalues”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> It can be shown that, for any two disjoint sets in any d -regular graph G, E(A, B) will differ from this expected amount ∫ by at most λ(G) | A | | B |.

### T4. 理论陈述 · PDF p.221 · `medium`

**中文导读：** 这是“Expanders and Eigenvalues”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> This shows that graphs for which λ(G) is small “behave like random graphs.” It is natural to ask how small λ(G) can be in d - regular graphs.


## 数学概念清单

- **adjacency matrix — adjacency matrix** · PDF p.221
- **spectral 间隙 — spectral gaps** · PDF p.221
- **显式 — explicit** · PDF p.221

## 展开的原书交叉引用

### R1. Eigenvalues and Eigenvectors (I.3 §4.3)

- **对应英文:** Eigenvalues and Eigenvectors
- **图谱节点:** `section-article-i-3-some-fundamental-mathematical-definitions-4-3-eigenvalues-and-eigenvectors-49008f3`
- **出现次数:** 2
- **证据 PDF 页:** 221
> 原文在 PDF 第 221 页显式引用“Eigenvalues and Eigenvectors（I.3 §4.3）”。

### R2. The P versus NP Question (IV.20 §3)

- **对应英文:** The P versus NP Question
- **图谱节点:** `section-field-computational-complexity-3-the-p-versus-np-question-013dc38`
- **出现次数:** 1
- **证据 PDF 页:** 221
> 原文在 PDF 第 221 页显式引用“The P versus NP Question（IV.20 §3）”。


## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
