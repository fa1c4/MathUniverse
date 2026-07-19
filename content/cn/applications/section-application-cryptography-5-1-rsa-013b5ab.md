---
id: section-application-cryptography-5-1-rsa-013b5ab
lang: cn
name: RSA
name_other: RSA
name_cn: RSA
name_en: RSA
kind: section
kind_label: 原文章节
branch: applications
branch_name: 跨学科应用
summary: 本节围绕“RSA”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“数学与密码学”以及跨学科应用知识体系中的位置。
summary_cn: 本节围绕“RSA”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“数学与密码学”以及跨学科应用知识体系中的位置。
summary_en: Within “Mathematics and Cryptography,” this section develops the topic's definitions, questions, examples, and
  conceptual relationships for “RSA.” It is indexed as part of Applications & Interdisciplinary Mathematics and connected
  to the source hierarchy and every explicit cross-reference detected in the book.
intuition: ''
objects:
- 加密
- exponent
- public
- parameters
- Implementation Details
key_ideas: []
questions:
- 现实系统如何建模？
- 模型的假设和误差是什么？
- 数学结构如何产生可操作结论？
section: VII.7 §5.1
book_page: 891
book_page_end: 891
pdf_page: 914
pdf_page_end: 914
author: Clifford Cocks
status: null
status_cn: null
status_en: null
level: 4
value: 1.9200000000000002
color: '#84cc16'
keywords:
- RSA
- VII.7 §5.1
- 数学与密码学
- Mathematics and Cryptography
- 加密
- exponent
- public
- parameters
- Implementation Details
source_synopsis_en: ''
outline: []
parent: section-application-cryptography-5-public-key-cryptography-26fc6d1
parent_article: application-cryptography
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: f3bf546d051e6a327420225019025fec9cd92b2b4a0a4b77f35aed6a1e0862d7
source_character_count: 3766
content_path: cn/applications/section-application-cryptography-5-1-rsa-013b5ab.md
relations:
- target: section-application-cryptography-5-public-key-cryptography-26fc6d1
  type: belongs_to
  label: 归属
  note: “RSA”是“公钥密码学”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: section-field-computational-number-theory-2-distinguishing-prime-numbers-from-composite-numb-82596da
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“RSA”显式引用“Distinguishing Prime Numbers from Composite Numbers（IV.3 §2）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 914
  count: 1
  evidence_en:
  - easy by the method of “repeated squaring.” This is discussed in computational number theory [IV.3 §2].) While it has not
    been proved that the only way for
- target: concept-euclidean-algorithm
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“RSA”显式引用“欧几里得算法与连分数（III.22）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 914
  count: 1
  evidence_en:
  - To do this efficiently, Alice can use euclid’s algorithm [III.22]. Notice, however, that this would not be possible if
    she did not know the values of P and Q . In
- target: section-field-computational-number-theory-3-factoring-composite-numbers-44cf453
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“RSA”显式引用“Factoring Composite Numbers（IV.3 §3）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 914
  count: 1
  evidence_en:
  - algorithm was found. See computational number theory [IV.3 §3] for discussions of some of them. 5.1.1
- target: concept-modular-arithmetic
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“RSA”显式引用“模算术（III.58）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 914
  count: 1
  evidence_en:
  - is that it equals φ(N) , the number of integers less than N and coprime to N . euler’s theorem [III.58] states that x
    φ(N) ≡ 1 mod N whenever x is coprime
math_content_version: 0.5.0
source_catalog_id: section-application-cryptography-5-1-rsa-013b5ab
definition_count: 2
theory_statement_count: 2
formula_count: 4
concept_marker_count: 5
expanded_reference_count: 4
formula_confidence:
  high: 1
  medium: 3
---

# RSA

> English: **RSA**

## 概览

本节围绕“RSA”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“数学与密码学”以及跨学科应用知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**跨学科应用**
- 原书位置：**VII.7 §5.1**
- 书中页码：**891**
- PDF 页码：**914**
- 作者：**Clifford Cocks**
- 所属文章：**数学与密码学** / Mathematics and Cryptography

## 核心问题

- 现实系统如何建模？
- 模型的假设和误差是什么？
- 数学结构如何产生可操作结论？

## 直接联系

- **归属** → **公钥密码学**：“RSA”是“公钥密码学”之下的原文章节节点。
- **书内交叉引用** → **区分素数与合数**：原书在“RSA”中显式指向“区分素数与合数”（聚合 1 次）。
- **书内交叉引用** → **欧几里得算法与连分数**：原书在“RSA”中显式指向“欧几里得算法与连分数”（聚合 1 次）。
- **书内交叉引用** → **合数分解**：原书在“RSA”中显式指向“合数分解”（聚合 1 次）。
- **书内交叉引用** → **模算术**：原书在“RSA”中显式指向“模算术”（聚合 1 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# RSA：完整数学理论卡

> English: **RSA**

## 来源与覆盖

- **原书位置:** VII.7 §5.1
- **数学分支:** applications
- **定义陈述:** 2
- **理论陈述:** 2
- **公式:** 4
- **概念标记:** 5
- **显式引用:** 4

## 严谨定义与定义性陈述

### D1. parameters

- **英文术语:** parameters
- **证据位置:** PDF p.914; confidence `medium`

**中文结构化表述：** “parameters”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> The values N and e are called the public parameters because it does not matter if an adversary knows what they are.

### D2. Definition 2

- **英文术语:** Definition 2
- **证据位置:** PDF p.914; confidence `high`

**中文结构化表述：** “”按英文陈述中的等式、集合或公理条件定义。

**原文严谨表述：**

> Next, he computes H(x), which is defined to be x e mod N, that is, the remainder when x e is divided by N.


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. equation-or-identity · PDF p.914 · `high`

$$
N = PQ
$$

- **原始转写:** `N = PQ`
- **英文上下文:** calculates the integer N = PQ and sends it to Bob,
- **转写说明:** clean mathematical typography

### F2. mathematical-expression · PDF p.914 · `medium`

$$
(Q -1)
$$

- **原始转写:** `(Q -1)`
- **英文上下文:** either (P -1) or (Q -1). This assumption was needed
- **转写说明:** fragment, residual prose, or long multi-line expression

### F3. mathematical-expression · PDF p.914 · `medium`

$$
(P -1)
$$

- **原始转写:** `(P -1)`
- **英文上下文:** either (P -1) or (Q -1). This assumption was needed
- **转写说明:** fragment, residual prose, or long multi-line expression

### F4. mathematical-expression · PDF p.914 · `medium`

$$
de \equiv 1 \operatorname{mod} (P -1)(Q -1).
$$

- **原始转写:** `de ≡1mod (P -1)(Q -1).`
- **英文上下文:** the number d that satisfies the equation xemod N. (These two values of e are also well-suited to calculation by repeated squaring.) To do this efficiently, Alice can use euclid’s algo-
- **转写说明:** fragment, residual prose, or long multi-line expression


## 定理、命题与理论陈述

### T1. 定理 · PDF p.914 · `high`

**中文导读：** 这是“RSA”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Indeed, the significance of the number (P - 1)(Q - 1) is that it equals φ(N), the number of integers less than N and coprime to N. euler’s theorem [III.58] states that x φ(N) ≡ 1 mod N whenever x is coprime to N.

### T2. 定理 · PDF p.914 · `high`

**中文导读：** 这是“RSA”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> This assumption was needed when we applied Euler’s theorem, and if it does not hold then the encryption function is not invertible.


## 数学概念清单

- **加密 — encryption** · PDF p.914
- **exponent — exponent** · PDF p.914
- **public — public** · PDF p.914
- **parameters — parameters** · PDF p.914
- **Implementation Details — Implementation Details** · PDF p.914

## 展开的原书交叉引用

### R1. 欧几里得算法与连分数 (III.22)

- **对应英文:** The Euclidean Algorithm and Continued Fractions
- **图谱节点:** `concept-euclidean-algorithm`
- **出现次数:** 1
- **证据 PDF 页:** 914
> 原文在 PDF 第 914 页显式引用“欧几里得算法与连分数（III.22）”。

### R2. 模算术 (III.58)

- **对应英文:** Modular Arithmetic
- **图谱节点:** `concept-modular-arithmetic`
- **出现次数:** 1
- **证据 PDF 页:** 914
> 原文在 PDF 第 914 页显式引用“模算术（III.58）”。

### R3. Distinguishing Prime Numbers from Composite Numbers (IV.3 §2)

- **对应英文:** Distinguishing Prime Numbers from Composite Numbers
- **图谱节点:** `section-field-computational-number-theory-2-distinguishing-prime-numbers-from-composite-numb-82596da`
- **出现次数:** 1
- **证据 PDF 页:** 914
> 原文在 PDF 第 914 页显式引用“Distinguishing Prime Numbers from Composite Numbers（IV.3 §2）”。

### R4. Factoring Composite Numbers (IV.3 §3)

- **对应英文:** Factoring Composite Numbers
- **图谱节点:** `section-field-computational-number-theory-3-factoring-composite-numbers-44cf453`
- **出现次数:** 1
- **证据 PDF 页:** 914
> 原文在 PDF 第 914 页显式引用“Factoring Composite Numbers（IV.3 §3）”。


## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
