---
id: section-application-cryptography-5-public-key-cryptography-26fc6d1
lang: cn
name: 公钥密码学
name_other: Public-Key Cryptography
name_cn: 公钥密码学
name_en: Public-Key Cryptography
kind: section
kind_label: 原文章节
branch: applications
branch_name: 跨学科应用
summary: 本节围绕“公钥密码学”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“数学与密码学”以及跨学科应用知识体系中的位置。
summary_cn: 本节围绕“公钥密码学”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“数学与密码学”以及跨学科应用知识体系中的位置。
summary_en: Within “Mathematics and Cryptography,” this section develops the topic's definitions, questions, examples, and
  conceptual relationships for “Public-Key Cryptography.” It is indexed as part of Applications & Interdisciplinary Mathematics
  and connected to the source hierarchy and every explicit cross-reference detected in the book.
intuition: ''
objects:
- it 是
- 两个entities communicate 信息的possible
- such way 该 they start no secret shared
- 信息；adversary 具有 access 所有 commu
- them；在 end entities 具有之间的nications
- shared secret knowledge 该 adversary 是 unable
- determine
- one-way 函数
- easy
key_ideas: []
questions:
- 现实系统如何建模？
- 模型的假设和误差是什么？
- 数学结构如何产生可操作结论？
section: VII.7 §5
book_page: 890
book_page_end: 891
pdf_page: 913
pdf_page_end: 914
author: Clifford Cocks
status: null
status_cn: null
status_en: null
level: 3
value: 2.45
color: '#84cc16'
keywords:
- 公钥密码学
- Public-Key Cryptography
- VII.7 §5
- 数学与密码学
- Mathematics and Cryptography
- it 是
- 两个entities communicate 信息的possible
- such way 该 they start no secret shared
- 信息；adversary 具有 access 所有 commu
- them；在 end entities 具有之间的nications
- shared secret knowledge 该 adversary 是 unable
- determine
- one-way 函数
- easy
source_synopsis_en: ''
outline: []
parent: application-cryptography
parent_article: application-cryptography
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: 5e95017f63a55492b7dd04662ae77cf9d01538d213be64c3ae56d2b801c3be10
source_character_count: 4292
content_path: cn/applications/section-application-cryptography-5-public-key-cryptography-26fc6d1.md
relations:
- target: application-cryptography
  type: belongs_to
  label: 归属
  note: “公钥密码学”是“数学与密码学”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: field-computational-complexity
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“公钥密码学”显式引用“计算复杂性（IV.20）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 914
  count: 1
  evidence_en:
  - ity is and a further discussion of one-way functions, see computational complexity [IV.20], especially section 7.)
math_content_version: 0.5.0
source_catalog_id: section-application-cryptography-5-public-key-cryptography-26fc6d1
definition_count: 0
theory_statement_count: 1
formula_count: 5
concept_marker_count: 9
expanded_reference_count: 1
formula_confidence:
  high: 4
  medium: 1
---

# 公钥密码学

> English: **Public-Key Cryptography**

## 概览

本节围绕“公钥密码学”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“数学与密码学”以及跨学科应用知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**跨学科应用**
- 原书位置：**VII.7 §5**
- 书中页码：**890**
- PDF 页码：**913**
- 作者：**Clifford Cocks**
- 所属文章：**数学与密码学** / Mathematics and Cryptography

## 核心问题

- 现实系统如何建模？
- 模型的假设和误差是什么？
- 数学结构如何产生可操作结论？

## 直接联系

- **归属** → **数学与密码学**：“公钥密码学”是“数学与密码学”之下的原文章节节点。
- **书内交叉引用** → **计算复杂性**：原书在“公钥密码学”中显式指向“计算复杂性”（聚合 1 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# Public-Key Cryptography：完整数学理论卡

> English: **Public-Key Cryptography**

## 来源与覆盖

- **原书位置:** VII.7 §5
- **数学分支:** applications
- **定义陈述:** 0
- **理论陈述:** 1
- **公式:** 5
- **概念标记:** 9
- **显式引用:** 1

## 严谨定义与定义性陈述

本条目未检测到显式定义句；请结合下方理论陈述与公式阅读。

## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. equation-or-identity · PDF p.913 · `high`

$$
y = H(x)
$$

- **原始转写:** `y = H(x)`
- **英文上下文:** told the value y = H(x) for some x ∈X, then it is
- **转写说明:** clean mathematical typography

### F2. mathematical-expression · PDF p.914 · `medium`

$$
(P -1)(Q-1)
$$

- **原始转写:** `(P -1)(Q-1)`
- **英文上下文:** x. Indeed, the significance of the number (P -1)(Q-1)
- **转写说明:** fragment, residual prose, or long multi-line expression

### F3. mathematical-expression · PDF p.914 · `high`

$$
x^{\phi (N)} \equiv
$$

- **原始转写:** `xφ(N)≡`
- **英文上下文:** states that xφ(N)≡1 mod N whenever x is coprime
- **转写说明:** clean mathematical typography

### F4. mathematical-expression · PDF p.914 · `high`

$$
x^{m\phi (N)} \equiv
$$

- **原始转写:** `xmφ(N)≡`
- **英文上下文:** to N. Therefore, xmφ(N)≡1 mod N as well, so if de
- **转写说明:** clean mathematical typography

### F5. mathematical-expression · PDF p.914 · `high`

$$
H(x)^{d} \equiv x^{de} \equiv x
$$

- **原始转写:** `H(x)d≡xde≡x`
- **英文上下文:** H(x)d≡xde≡x mod N. In other words, if you raise x
- **转写说明:** clean mathematical typography


## 定理、命题与理论陈述

### T1. 理论陈述 · PDF p.913-914 · `medium`

**中文导读：** 这是“Public-Key Cryptography”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> The following remarkable, counterintuitive proposition forms the basis of public-key cryptography: it is possible for two entities to communicate information in such a way that they start with no secret shared information; an adversary has access to all communications between them; at the end the entities have shared secret knowledge that the adversary is unable to determine.


## 数学概念清单

- **it 是 — it is** · PDF p.913
- **两个entities communicate 信息的possible — possible for two entities to communicate information** · PDF p.913
- **such way 该 they start no secret shared — in such a way that they start with no secret shared** · PDF p.913
- **信息；adversary 具有 access 所有 commu — information; an adversary has access to all commu-** · PDF p.913
- **them；在 end entities 具有之间的nications — nications between them; at the end the entities have** · PDF p.913
- **shared secret knowledge 该 adversary 是 unable — shared secret knowledge that the adversary is unable** · PDF p.913
- **determine — to determine** · PDF p.913
- **one-way 函数 — one-way function** · PDF p.913
- **easy — easy** · PDF p.913

## 展开的原书交叉引用

### R1. 计算复杂性 (IV.20)

- **对应英文:** Computational Complexity
- **图谱节点:** `field-computational-complexity`
- **出现次数:** 1
- **证据 PDF 页:** 914
> 原文在 PDF 第 914 页显式引用“计算复杂性（IV.20）”。


## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
