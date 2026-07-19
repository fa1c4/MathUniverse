---
id: section-application-cryptography-6-digital-signatures-1abc90c
lang: cn
name: 数字签名
name_other: Digital Signatures
name_cn: 数字签名
name_en: Digital Signatures
kind: section
kind_label: 原文章节
branch: applications
branch_name: 跨学科应用
summary: 本节围绕“数字签名”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“数学与密码学”以及跨学科应用知识体系中的位置。
summary_cn: 本节围绕“数字签名”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“数学与密码学”以及跨学科应用知识体系中的位置。
summary_en: Within “Mathematics and Cryptography,” this section develops the topic's definitions, questions, examples, and
  conceptual relationships for “Digital Signatures.” It is indexed as part of Applications & Interdisciplinary Mathematics
  and connected to the source hierarchy and every explicit cross-reference detected in the book.
intuition: ''
objects:
- digital signature
- Digital Signature 标准
key_ideas: []
questions:
- 现实系统如何建模？
- 模型的假设和误差是什么？
- 数学结构如何产生可操作结论？
section: VII.7 §6
book_page: 893
book_page_end: 894
pdf_page: 916
pdf_page_end: 917
author: Clifford Cocks
status: null
status_cn: null
status_en: null
level: 3
value: 2.45
color: '#84cc16'
keywords:
- 数字签名
- Digital Signatures
- VII.7 §6
- 数学与密码学
- Mathematics and Cryptography
- digital signature
- Digital Signature 标准
source_synopsis_en: ''
outline: []
parent: application-cryptography
parent_article: application-cryptography
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: a8766f53973f63099557ad64340bcfea31344b3b81a704e4eed9399289ee8509
source_character_count: 3237
content_path: cn/applications/section-application-cryptography-6-digital-signatures-1abc90c.md
relations:
- target: application-cryptography
  type: belongs_to
  label: 归属
  note: “数字签名”是“数学与密码学”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
math_content_version: 0.5.0
source_catalog_id: section-application-cryptography-6-digital-signatures-1abc90c
definition_count: 2
theory_statement_count: 1
formula_count: 2
concept_marker_count: 2
expanded_reference_count: 0
formula_confidence:
  high: 2
---

# 数字签名

> English: **Digital Signatures**

## 概览

本节围绕“数字签名”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“数学与密码学”以及跨学科应用知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**跨学科应用**
- 原书位置：**VII.7 §6**
- 书中页码：**893**
- PDF 页码：**916**
- 作者：**Clifford Cocks**
- 所属文章：**数学与密码学** / Mathematics and Cryptography

## 核心问题

- 现实系统如何建模？
- 模型的假设和误差是什么？
- 数学结构如何产生可操作结论？

## 直接联系

- **归属** → **数学与密码学**：“数字签名”是“数学与密码学”之下的原文章节节点。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# Digital Signatures：完整数学理论卡

> English: **Digital Signatures**

## 来源与覆盖

- **原书位置:** VII.7 §6
- **数学分支:** applications
- **定义陈述:** 2
- **理论陈述:** 1
- **公式:** 2
- **概念标记:** 2
- **显式引用:** 0

## 严谨定义与定义性陈述

### D1. Definition 1

- **英文术语:** Definition 1
- **证据位置:** PDF p.916-917; confidence `medium`

**中文结构化表述：** “”的严格含义由下列英文陈述给出。

**原文严谨表述：**

> However, the hash function should ideally also be collision free, which means that, even though there are many pairs of messages that hash to the same value, it is not easy to find any.

### D2. Definition 2

- **英文术语:** Definition 2
- **证据位置:** PDF p.916-917; confidence `medium`

**中文结构化表述：** “”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> Such hash functions need to be carefully designed, but there are some recognized standard hash functions (two of which are called MD5 and SHA-1).


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. equation-or-identity · PDF p.916 · `high`

$$
Z = Y^{e}
$$

- **原始转写:** `Z = Ye`
- **英文上下文:** public. Next, compute Z = Yemod N, which can be
- **转写说明:** clean mathematical typography

### F2. mathematical-expression · PDF p.916 · `high`

$$
Y^{e} \equiv X
$$

- **原始转写:** `Ye≡X`
- **英文上下文:** erty that Ye≡X mod N. That is, you must know how
- **转写说明:** clean mathematical typography


## 定理、命题与理论陈述

### T1. 理论陈述 · PDF p.916-917 · `medium`

**中文导读：** 这是“Digital Signatures”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> In other words, it proves that the message was written by the attested author and that it has not been modified.


## 数学概念清单

- **digital signature — digital signature** · PDF p.916
- **Digital Signature 标准 — Digital Signature Standard** · PDF p.917

## 展开的原书交叉引用

本条目没有检测到显式方括号交叉引用。

## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
