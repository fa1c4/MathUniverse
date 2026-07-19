---
id: section-concept-expanders-4-applications-of-expanders-a8dbd1e
lang: cn
name: 扩展图的应用
name_other: Applications of Expanders
name_cn: 扩展图的应用
name_en: Applications of Expanders
kind: section
kind_label: 原文章节
branch: combinatorics
branch_name: 组合数学
summary: 本节围绕“扩展图的应用”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“扩展图”以及组合数学知识体系中的位置。
summary_cn: 本节围绕“扩展图的应用”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“扩展图”以及组合数学知识体系中的位置。
summary_en: Within “Expanders,” this section develops applications and explains how the underlying ideas are used for “Applications
  of Expanders.” It is indexed as part of Combinatorics and connected to the source hierarchy and every explicit cross-reference
  detected in the book.
intuition: ''
objects:
- 随机 walk
- 转变 matrix
- powers
- 幂运算
- expo
- nent
- nothing
key_ideas: []
questions:
- 对象有多少个？
- 满足约束的最大结构是什么？
- 随机结构通常长什么样？
section: III.24 §4
book_page: 198
book_page_end: 199
pdf_page: 221
pdf_page_end: 222
author: Avi Wigderson
status: null
status_cn: null
status_en: null
level: 3
value: 2.45
color: '#34d399'
keywords:
- 扩展图的应用
- Applications of Expanders
- III.24 §4
- 扩展图
- Expanders
- 随机 walk
- 转变 matrix
- powers
- 幂运算
- expo
- nent
- nothing
source_synopsis_en: ''
outline: []
parent: concept-expanders
parent_article: concept-expanders
content_status: deep-source-theory-card
translation_quality: curated
source_kind: application
source_sha256: 1d3948890f4f66bd88e4eef84fa34635ccfdf73ef5c25f5899a13c5700b7e162
source_character_count: 4214
content_path: cn/combinatorics/section-concept-expanders-4-applications-of-expanders-a8dbd1e.md
relations:
- target: concept-expanders
  type: belongs_to
  label: 归属
  note: “扩展图的应用”是“扩展图”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: section-field-operator-algebras-4-4-k-theory-2b5f379
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“扩展图的应用”显式引用“K -Theory（IV.15 §4.4）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 222
  count: 1
  evidence_en:
  - certain variants of the famous baum-connes conjecture [IV.15 §4.4]. And certain bipartite graphs called “lossless expanders”
    have been used to produce linear
- target: concept-probability-distributions
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“扩展图的应用”显式引用“概率分布（III.71）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 222
  count: 1
  evidence_en:
  - Suppose that this is the case, and let p be any probability distribution [III.71] on the vertices of G . Then we can write
    p as a linear combination
- target: application-information-transmission
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“扩展图的应用”显式引用“可靠信息传输（VII.6）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 222
  count: 1
  evidence_en:
  - codes with efficient decodings. (See reliable transmission of information [VII.6] for a description of what this means.)
math_content_version: 0.5.0
source_catalog_id: section-concept-expanders-4-applications-of-expanders-a8dbd1e
definition_count: 3
theory_statement_count: 2
formula_count: 18
concept_marker_count: 7
expanded_reference_count: 3
formula_confidence:
  high: 14
  medium: 4
---

# 扩展图的应用

> English: **Applications of Expanders**

## 概览

本节围绕“扩展图的应用”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“扩展图”以及组合数学知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**组合数学**
- 原书位置：**III.24 §4**
- 书中页码：**198**
- PDF 页码：**221**
- 作者：**Avi Wigderson**
- 所属文章：**扩展图** / Expanders

## 核心问题

- 对象有多少个？
- 满足约束的最大结构是什么？
- 随机结构通常长什么样？

## 直接联系

- **归属** → **扩展图**：“扩展图的应用”是“扩展图”之下的原文章节节点。
- **书内交叉引用** → **K-理论**：原书在“扩展图的应用”中显式指向“K-理论”（聚合 1 次）。
- **书内交叉引用** → **概率分布**：原书在“扩展图的应用”中显式指向“概率分布”（聚合 1 次）。
- **书内交叉引用** → **可靠信息传输**：原书在“扩展图的应用”中显式指向“可靠信息传输”（聚合 1 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# Applications of Expanders：完整数学理论卡

> English: **Applications of Expanders**

## 来源与覆盖

- **原书位置:** III.24 §4
- **数学分支:** combinatorics
- **定义陈述:** 3
- **理论陈述:** 2
- **公式:** 18
- **概念标记:** 7
- **显式引用:** 3

## 严谨定义与定义性陈述

### D1. Definition 1

- **英文术语:** Definition 1
- **证据位置:** PDF p.221-222; confidence `medium`

**中文结构化表述：** “”的严格含义由下列英文陈述给出。

**原文严谨表述：**

> The fact that expanders are highly connected means that such a network is highly “fault tolerant,” in the sense that one cannot cut off part of the network without destroying a large number of individual communication lines.

### D2. nothing

- **英文术语:** nothing
- **证据位置:** PDF p.221-222; confidence `medium`

**中文结构化表述：** “nothing”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> However, it can be shown that nothing is lost in accuracy: again, the probability that the estimate differs from the true mean by more than ϵ is at most e - ϵ 2 k.

### D3. Definition 3

- **英文术语:** Definition 3
- **证据位置:** PDF p.221-222; confidence `medium`

**中文结构化表述：** “”的严格含义由下列英文陈述给出。

**原文严谨表述：**

> (See reliable transmission of information [VII.6] for a description of what this means.)


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. mathematical-expression · PDF p.221 · `high`

$$
v_{i - 1}
$$

- **原始转写:** `vi-1`
- **英文上下文:** sen neighbor of vi-1. Random walks on graphs can be
- **转写说明:** clean mathematical typography

### F2. probability · PDF p.221 · `high`

$$
v_{m} = v
$$

- **原始转写:** `vm = v`
- **英文上下文:** be before the probability that vm = v is approximately
- **转写说明:** clean mathematical typography

### F3. probability · PDF p.221 · `high`

$$
v_{k} = v
$$

- **原始转写:** `vk = v`
- **英文上下文:** If we let pk(v) be the probability that vk = v, then
- **转写说明:** clean mathematical typography

### F4. probability · PDF p.221 · `high`

$$
p_{k}(v)
$$

- **原始转写:** `pk(v)`
- **英文上下文:** If we let pk(v) be the probability that vk = v, then
- **转写说明:** clean mathematical typography

### F5. equation-or-identity · PDF p.221 · `high`

$$
p_{k + 1} = d^{- 1} Ap_{k}
$$

- **原始转写:** `pk+1 = d-1Apk`
- **英文上下文:** it is not hard to show that pk+1 = d-1Apk. In other
- **转写说明:** clean mathematical typography

### F6. mathematical-expression · PDF p.222 · `high`

$$
d^{- 1} \lambda _{i}
$$

- **原始转写:** `d-1λi`
- **英文上下文:** ui is an eigenvector of T with eigenvalue d-1λi. If T
- **转写说明:** clean mathematical typography

### F7. probability · PDF p.222 · `high`

$$
(d^{- 1} \lambda _{i})^{k}
$$

- **原始转写:** `(d-1λi)k`
- **英文上下文:** is applied k times, then the new distribution will be what this means.) rapidly to zero, except that it equals 1 when i = 1. III.25
- **转写说明:** clean mathematical typography

### F8. probability · PDF p.222 · `high`

$$
(d_{i}^{- 1} \lambda _{i})^{k}u_{i}. \text{if} \lambda (G)
$$

- **原始转写:** `i(d-1λi)kui. If λ(G)`
- **英文上下文:** is applied k times, then the new distribution will be what this means.) rapidly to zero, except that it equals 1 when i = 1. III.25
- **转写说明:** clean mathematical typography

### F9. equation-or-identity · PDF p.222 · `high`

$$
i = 1.
$$

- **原始转写:** `i = 1.`
- **英文上下文:** rapidly to zero, except that it equals 1 when i = 1.
- **转写说明:** clean mathematical typography

### F10. mathematical-expression · PDF p.222 · `medium`

$$
[0, 1]
$$

- **原始转写:** `[0, 1]`
- **英文上下文:** set, f is a function from V to the interval [0, 1], and
- **转写说明:** fragment, residual prose, or long multi-line expression

### F11. mathematical-expression · PDF p.222 · `medium`

$$
\times 2\times 2\times 2\times 2\times 2\times
$$

- **原始转写:** `×2×2×2×2×2×`
- **英文上下文:** equal to 2×2×2×2×2×2×2. Since repeated multipli-
- **转写说明:** fragment, residual prose, or long multi-line expression

### F12. integral · PDF p.222 · `high`

$$
k^{-}1 \int^{k}
$$

- **原始转写:** `k-1 k`
- **英文上下文:** v1, v2,..., vk of points in V and calculate the average cations of this kind occur throughout mathematics, it i=1f (vi). If k is large and the viare chosen indeis useful to have a less cumbersome notation for them,
- **转写说明:** clean mathematical typography

### F13. equation-or-identity · PDF p.222 · `high`

$$
f (v_{i = 1 i})
$$

- **原始转写:** `i=1f (vi)`
- **英文上下文:** i=1f (vi). If k is large and the viare chosen inde-
- **转写说明:** clean mathematical typography

### F14. probability · PDF p.222 · `high`

$$
.^{- ϵ 2 k}
$$

- **原始转写:** `-ϵ2k.`
- **英文上下文:** average: the probability that they differ by more than ϵ More generally, if a is any real number and m is any positive integer, then amstands for a × a × · · · × a, This idea is very simple, but actually implementing
- **转写说明:** clean mathematical typography

### F15. mathematical-expression · PDF p.222 · `medium`

$$
a \times a \times \cdot \cdot \cdot \times a,
$$

- **原始转写:** `a × a × · · · × a,`
- **英文上下文:** positive integer, then amstands for a × a × · · · × a,
- **转写说明:** fragment, residual prose, or long multi-line expression

### F16. mathematical-expression · PDF p.222 · `medium`

$$
(|V|)
$$

- **原始转写:** `(|V|)`
- **英文上下文:** above procedure needed about log(|V|) bits of ran-
- **转写说明:** fragment, residual prose, or long multi-line expression

### F17. mathematical-expression · PDF p.222 · `high`

$$
(|V|) + k
$$

- **原始转写:** `(|V|) + k`
- **英文上下文:** making log(|V|) + k log(d) bits in all. Since V is very
- **转写说明:** clean mathematical typography

### F18. mathematical-expression · PDF p.222 · `high`

$$
-ϵ^{2}k
$$

- **原始转写:** `-ϵ2k`
- **英文上下文:** more than ϵ is at most e-ϵ2k. Thus, there are no costs
- **转写说明:** clean mathematical typography


## 定理、命题与理论陈述

### T1. 理论陈述 · PDF p.221-222 · `medium`

**中文导读：** 这是“Applications of Expanders”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> However, it can be shown that nothing is lost in accuracy: again, the probability that the estimate differs from the true mean by more than ϵ is at most e - ϵ 2 k.

### T2. 猜想 · PDF p.221-222 · `high`

**中文导读：** 这是“Applications of Expanders”条目中的猜想。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> For instance, they were used by Gromov to give counterexamples to certain variants of the famous baum-connes conjecture [IV.15 §4.4].


## 数学概念清单

- **随机 walk — random walk** · PDF p.221
- **转变 matrix — transition matrix** · PDF p.221
- **powers — powers** · PDF p.222
- **幂运算 — exponentiation** · PDF p.222
- **expo — expo-** · PDF p.222
- **nent — nent** · PDF p.222
- **nothing — nothing** · PDF p.222

## 展开的原书交叉引用

### R1. 概率分布 (III.71)

- **对应英文:** Probability Distributions
- **图谱节点:** `concept-probability-distributions`
- **出现次数:** 1
- **证据 PDF 页:** 222
> 原文在 PDF 第 222 页显式引用“概率分布（III.71）”。

### R2. K -Theory (IV.15 §4.4)

- **对应英文:** K -Theory
- **图谱节点:** `section-field-operator-algebras-4-4-k-theory-2b5f379`
- **出现次数:** 1
- **证据 PDF 页:** 222
> 原文在 PDF 第 222 页显式引用“K -Theory（IV.15 §4.4）”。

### R3. 可靠信息传输 (VII.6)

- **对应英文:** Reliable Transmission of Information
- **图谱节点:** `application-information-transmission`
- **出现次数:** 1
- **证据 PDF 页:** 222
> 原文在 PDF 第 222 页显式引用“可靠信息传输（VII.6）”。


## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
