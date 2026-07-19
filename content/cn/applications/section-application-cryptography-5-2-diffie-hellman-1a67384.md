---
id: section-application-cryptography-5-2-diffie-hellman-1a67384
lang: cn
name: Diffie–Hellman
name_other: Diffie-Hellman
name_cn: Diffie–Hellman
name_en: Diffie-Hellman
kind: section
kind_label: 原文章节
branch: applications
branch_name: 跨学科应用
summary: 本节围绕“Diffie–Hellman”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“数学与密码学”以及跨学科应用知识体系中的位置。
summary_cn: 本节围绕“Diffie–Hellman”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“数学与密码学”以及跨学科应用知识体系中的位置。
summary_en: Within “Mathematics and Cryptography,” this section develops the topic's definitions, questions, examples, and
  conceptual relationships for “Diffie-Hellman.” It is indexed as part of Applications & Interdisciplinary Mathematics and
  connected to the source hierarchy and every explicit cross-reference detected in the book.
intuition: ''
objects:
- primitive element
- 离散 logarithm 问题
- Diffie-Hellman 问题
- Sophie Germain 素数
key_ideas: []
questions:
- 现实系统如何建模？
- 模型的假设和误差是什么？
- 数学结构如何产生可操作结论？
section: VII.7 §5.2
book_page: 891
book_page_end: 892
pdf_page: 914
pdf_page_end: 915
author: Clifford Cocks
status: null
status_cn: null
status_en: null
level: 4
value: 1.9200000000000002
color: '#84cc16'
keywords:
- Diffie–Hellman
- Diffie-Hellman
- VII.7 §5.2
- 数学与密码学
- Mathematics and Cryptography
- primitive element
- 离散 logarithm 问题
- Diffie-Hellman 问题
- Sophie Germain 素数
source_synopsis_en: ''
outline: []
parent: section-application-cryptography-5-public-key-cryptography-26fc6d1
parent_article: application-cryptography
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: 3e683046e9664a7ac11b8b91bda0837e273769156d56325b76f5f2177250da36
source_character_count: 2397
content_path: cn/applications/section-application-cryptography-5-2-diffie-hellman-1a67384.md
relations:
- target: section-application-cryptography-5-public-key-cryptography-26fc6d1
  type: belongs_to
  label: 归属
  note: “Diffie–Hellman”是“公钥密码学”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
math_content_version: 0.5.0
source_catalog_id: section-application-cryptography-5-2-diffie-hellman-1a67384
definition_count: 4
theory_statement_count: 1
formula_count: 5
concept_marker_count: 4
expanded_reference_count: 0
formula_confidence:
  high: 5
---

# Diffie–Hellman

> English: **Diffie-Hellman**

## 概览

本节围绕“Diffie–Hellman”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“数学与密码学”以及跨学科应用知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**跨学科应用**
- 原书位置：**VII.7 §5.2**
- 书中页码：**891**
- PDF 页码：**914**
- 作者：**Clifford Cocks**
- 所属文章：**数学与密码学** / Mathematics and Cryptography

## 核心问题

- 现实系统如何建模？
- 模型的假设和误差是什么？
- 数学结构如何产生可操作结论？

## 直接联系

- **归属** → **公钥密码学**：“Diffie–Hellman”是“公钥密码学”之下的原文章节节点。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# Diffie-Hellman：完整数学理论卡

> English: **Diffie-Hellman**

## 来源与覆盖

- **原书位置:** VII.7 §5.2
- **数学分支:** applications
- **定义陈述:** 4
- **理论陈述:** 1
- **公式:** 5
- **概念标记:** 4
- **显式引用:** 0

## 严谨定义与定义性陈述

### D1. primitive element

- **英文术语:** primitive element
- **证据位置:** PDF p.914-915; confidence `medium`

**中文结构化表述：** “primitive element”的严格含义由下列英文陈述给出。

**原文严谨表述：**

> To do this, they agree on a large prime number P and a primitive element g modulo P, which means a number g such that g P - 1 ≡ 1 mod P, but g m ̸≡ 1 mod P for any m < P - 1.

### D2. 离散 logarithm 问题

- **英文术语:** discrete logarithm problem
- **证据位置:** PDF p.914-915; confidence `high`

**中文结构化表述：** 原文将该对象命名为“离散 logarithm 问题”；严格条件见英文陈述。

**原文严谨表述：**

> One method is to solve what is called the discrete logarithm problem.

### D3. Diffie-Hellman 问题

- **英文术语:** Diffie-Hellman problem
- **证据位置:** PDF p.914-915; confidence `high`

**中文结构化表述：** 原文将该对象命名为“Diffie-Hellman 问题”；严格条件见英文陈述。

**原文严谨表述：**

> It is not known for certain whether there is a faster way for the adversary to calculate g ab mod P than computing discrete logarithms—this is called the Diffie-Hellman problem — but at present no better method is known.

### D4. Sophie Germain 素数

- **英文术语:** Sophie Germain primes
- **证据位置:** PDF p.914-915; confidence `medium`

**中文结构化表述：** “Sophie Germain 素数”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> For instance, if P is of the form 2 Q + 1, where Q is also a prime (such numbers are called Sophie Germain primes), then it can be shown that for any a, exactly one of a and - a has the property that its Q th power is congruent to - 1 mod P, and this one is a primitive element.


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. mathematical-expression · PDF p.915 · `high`

$$
g^{m} \not\equiv
$$

- **原始转写:** `gm̸≡`
- **英文上下文:** g such that gP-1≡1 mod P, but gm̸≡1 mod P for any
- **转写说明:** clean mathematical typography

### F2. mathematical-expression · PDF p.915 · `high`

$$
g^{P - 1} \equiv
$$

- **原始转写:** `gP-1≡`
- **英文上下文:** g such that gP-1≡1 mod P, but gm̸≡1 mod P for any
- **转写说明:** clean mathematical typography

### F3. inequality · PDF p.915 · `high`

$$
m < P -1.
$$

- **原始转写:** `m < P -1.`
- **英文上下文:** primitive element g modulo P, which means a number g such that gP-1≡1 mod P, but gm̸≡1 mod P for any Alice then creates her own private key a, a number randomly chosen between 1 and P -1, and calculates
- **转写说明:** clean mathematical typography

### F4. equation-or-identity · PDF p.915 · `high`

$$
g_{a} = g^{a}
$$

- **原始转写:** `ga = ga`
- **英文上下文:** ga = gamod P and sends this to Bob.
- **转写说明:** clean mathematical typography

### F5. equation-or-identity · PDF p.915 · `high`

$$
g_{b} = g^{b}
$$

- **原始转写:** `gb = gb`
- **英文上下文:** 1 and P -1 and calculates and sends gb = gbmod P
- **转写说明:** clean mathematical typography


## 定理、命题与理论陈述

### T1. 理论陈述 · PDF p.914-915 · `medium`

**中文导读：** 这是“Diffie-Hellman”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> For instance, if P is of the form 2 Q + 1, where Q is also a prime (such numbers are called Sophie Germain primes), then it can be shown that for any a, exactly one of a and - a has the property that its Q th power is congruent to - 1 mod P, and this one is a primitive element.


## 数学概念清单

- **primitive element — primitive element** · PDF p.915
- **离散 logarithm 问题 — discrete logarithm problem** · PDF p.915
- **Diffie-Hellman 问题 — Diffie-Hellman problem** · PDF p.915
- **Sophie Germain 素数 — Sophie Germain primes** · PDF p.915

## 展开的原书交叉引用

本条目没有检测到显式方括号交叉引用。

## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
