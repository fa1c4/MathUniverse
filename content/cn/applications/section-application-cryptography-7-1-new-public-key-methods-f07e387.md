---
id: section-application-cryptography-7-1-new-public-key-methods-f07e387
lang: cn
name: 新型公钥方法
name_other: New Public-Key Methods
name_cn: 新型公钥方法
name_en: New Public-Key Methods
kind: section
kind_label: 原文章节
branch: applications
branch_name: 跨学科应用
summary: 本节围绕“新型公钥方法”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“数学与密码学”以及跨学科应用知识体系中的位置。
summary_cn: 本节围绕“新型公钥方法”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“数学与密码学”以及跨学科应用知识体系中的位置。
summary_en: Within “Mathematics and Cryptography,” this section develops the topic's definitions, questions, examples, and
  conceptual relationships for “New Public-Key Methods.” It is indexed as part of Applications & Interdisciplinary Mathematics
  and connected to the source hierarchy and every explicit cross-reference detected in the book.
intuition: ''
objects:
- pairings
- bilinear
key_ideas: []
questions:
- 现实系统如何建模？
- 模型的假设和误差是什么？
- 数学结构如何产生可操作结论？
section: VII.7 §7.1
book_page: 894
book_page_end: 894
pdf_page: 917
pdf_page_end: 917
author: Clifford Cocks
status: null
status_cn: null
status_en: null
level: 4
value: 1.9200000000000002
color: '#84cc16'
keywords:
- 新型公钥方法
- New Public-Key Methods
- VII.7 §7.1
- 数学与密码学
- Mathematics and Cryptography
- pairings
- bilinear
source_synopsis_en: ''
outline: []
parent: section-application-cryptography-7-some-current-research-topics-e02fac0
parent_article: application-cryptography
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: 53f7084a9e09c7a65191c61b707c8b3c4d2241f564feb1dca78e21e772cd64ae
source_character_count: 1735
content_path: cn/applications/section-application-cryptography-7-1-new-public-key-methods-f07e387.md
relations:
- target: section-application-cryptography-7-some-current-research-topics-e02fac0
  type: belongs_to
  label: 归属
  note: “新型公钥方法”是“当前的一些研究主题”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
math_content_version: 0.5.0
source_catalog_id: section-application-cryptography-7-1-new-public-key-methods-f07e387
definition_count: 0
theory_statement_count: 4
formula_count: 2
concept_marker_count: 2
expanded_reference_count: 0
formula_confidence:
  high: 2
---

# 新型公钥方法

> English: **New Public-Key Methods**

## 概览

本节围绕“新型公钥方法”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“数学与密码学”以及跨学科应用知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**跨学科应用**
- 原书位置：**VII.7 §7.1**
- 书中页码：**894**
- PDF 页码：**917**
- 作者：**Clifford Cocks**
- 所属文章：**数学与密码学** / Mathematics and Cryptography

## 核心问题

- 现实系统如何建模？
- 模型的假设和误差是什么？
- 数学结构如何产生可操作结论？

## 直接联系

- **归属** → **当前的一些研究主题**：“新型公钥方法”是“当前的一些研究主题”之下的原文章节节点。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# New Public-Key Methods：完整数学理论卡

> English: **New Public-Key Methods**

## 来源与覆盖

- **原书位置:** VII.7 §7.1
- **数学分支:** applications
- **定义陈述:** 0
- **理论陈述:** 4
- **公式:** 2
- **概念标记:** 2
- **显式引用:** 0

## 严谨定义与定义性陈述

本条目未检测到显式定义句；请结合下方理论陈述与公式阅读。

## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. equation-or-identity · PDF p.917 · `high`

$$
w(xA, B) = w(A, xB)
$$

- **原始转写:** `w(xA, B) = w(A, xB)`
- **英文上下文:** Alice and Bob are now able to communicate without any initial key exchange, using the common key unlike other public-key systems this can be done without any need to share public keys.
- **转写说明:** clean mathematical typography

### F2. definition · PDF p.917 · `high`

$$
w(A, C)w(B, C) \text{and} w(A, B + C) = w(A, B)w(A, C),
$$

- **原始转写:** `w(A, C)w(B, C) and w(A, B + C) = w(A, B)w(A, C),`
- **英文上下文:** curve is defined or an extension field. A pairing w is bilinear, in the sense that w(A+B, C) = where addition is the group operation defined on points of the curve and multiplication takes place in the field.
- **转写说明:** clean mathematical typography


## 定理、命题与理论陈述

### T1. 公式性陈述 · PDF p.917 · `medium`

**中文导读：** 这是“New Public-Key Methods”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> One way that such a map can be used is to create an “identity-based cryptosystem.” Here, a user’s identity serves as his or her public key, which eliminates the need for directories or other public-key infrastructure in order to store and propagate public keys.

### T2. 公式性陈述 · PDF p.917 · `medium`

**中文导读：** 这是“New Public-Key Methods”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Suppose that the hash function maps Alice’s identity to the point A on the curve.

### T3. 公式性陈述 · PDF p.917 · `medium`

**中文导读：** 这是“New Public-Key Methods”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> The authority calculates Alice’s private key xA and issues it to her when she registers, after making appropriate checks on her identity.

### T4. 公式性陈述 · PDF p.917 · `medium`

**中文导读：** 这是“New Public-Key Methods”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> The Influence of Mathematics where B is the point on the curve corresponding to his identity.


## 数学概念清单

- **pairings — pairings** · PDF p.917
- **bilinear — bilinear** · PDF p.917

## 展开的原书交叉引用

本条目没有检测到显式方括号交叉引用。

## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
