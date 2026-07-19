---
id: section-application-information-transmission-2-2-encoding-and-decoding-607123c
lang: cn
name: 编码与解码
name_other: Encoding and Decoding
name_cn: 编码与解码
name_en: Encoding and Decoding
kind: section
kind_label: 原文章节
branch: applications
branch_name: 跨学科应用
summary: 本节围绕“编码与解码”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“可靠信息传输”以及跨学科应用知识体系中的位置。
summary_cn: 本节围绕“编码与解码”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“可靠信息传输”以及跨学科应用知识体系中的位置。
summary_en: Within “Reliable Transmission of Information,” this section develops the topic's definitions, questions, examples,
  and conceptual relationships for “Encoding and Decoding.” It is indexed as part of Applications & Interdisciplinary Mathematics
  and connected to the source hierarchy and every explicit cross-reference detected in the book.
intuition: ''
objects:
- 编码
- encod
- ing 函数
- 解码函数
key_ideas: []
questions:
- 现实系统如何建模？
- 模型的假设和误差是什么？
- 数学结构如何产生可操作结论？
section: VII.6 §2.2
book_page: 880
book_page_end: 880
pdf_page: 903
pdf_page_end: 903
author: Madhu Sudan
status: null
status_cn: null
status_en: null
level: 4
value: 1.9200000000000002
color: '#84cc16'
keywords:
- 编码与解码
- Encoding and Decoding
- VII.6 §2.2
- 可靠信息传输
- Reliable Transmission of Information
- 编码
- encod
- ing 函数
- 解码函数
source_synopsis_en: ''
outline: []
parent: section-application-information-transmission-2-model-9d83798
parent_article: application-information-transmission
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: e421a2a240573bf7cd3ba651f74da9f29bd400189197cb8c39d025c394211c17
source_character_count: 1794
content_path: cn/applications/section-application-information-transmission-2-2-encoding-and-decoding-607123c.md
relations:
- target: section-application-information-transmission-2-model-9d83798
  type: belongs_to
  label: 归属
  note: “编码与解码”是“模型”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
math_content_version: 0.5.0
source_catalog_id: section-application-information-transmission-2-2-encoding-and-decoding-607123c
definition_count: 2
theory_statement_count: 0
formula_count: 4
concept_marker_count: 4
expanded_reference_count: 0
formula_confidence:
  high: 4
---

# 编码与解码

> English: **Encoding and Decoding**

## 概览

本节围绕“编码与解码”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“可靠信息传输”以及跨学科应用知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**跨学科应用**
- 原书位置：**VII.6 §2.2**
- 书中页码：**880**
- PDF 页码：**903**
- 作者：**Madhu Sudan**
- 所属文章：**可靠信息传输** / Reliable Transmission of Information

## 核心问题

- 现实系统如何建模？
- 模型的假设和误差是什么？
- 数学结构如何产生可操作结论？

## 直接联系

- **归属** → **模型**：“编码与解码”是“模型”之下的原文章节节点。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# Encoding and Decoding：完整数学理论卡

> English: **Encoding and Decoding**

## 来源与覆盖

- **原书位置:** VII.6 §2.2
- **数学分支:** applications
- **定义陈述:** 2
- **理论陈述:** 0
- **公式:** 4
- **概念标记:** 4
- **显式引用:** 0

## 严谨定义与定义性陈述

### D1. 编码

- **英文术语:** encoding
- **证据位置:** PDF p.903; confidence `high`

**中文结构化表述：** 原文将该对象命名为“编码”；严格条件见英文陈述。

**原文严谨表述：**

> The process of modification that we choose is called the encoding of the message.

### D2. 编码

- **英文术语:** encoding
- **证据位置:** PDF p.903; confidence `medium`

**中文结构化表述：** “编码”的严格含义由下列英文陈述给出。

**原文严谨表述：**

> However, this is by no means the only way of doing it, so to discuss encoding we use the following general framework: if the sender has a message consisting of a sequence of k elements of Σ, then by some means or another it expands the message into a new sequence, now consisting of n elements of Σ, for some n > k.


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. mathematical-expression · PDF p.903 · `high`

$$
E : \Sigma ^{k} \to \Sigma ^{n}
$$

- **原始转写:** `E : Σk→Σn`
- **英文上下文:** ing function E : Σk→Σnto the message. (Σkstands for
- **转写说明:** clean mathematical typography

### F2. equation-or-identity · PDF p.903 · `high`

$$
m = (m_{1}, m_{2},..., m_{k})
$$

- **原始转写:** `m = (m1, m2,..., mk)`
- **英文上下文:** the set of sequences of length k with letters in Σ, and Σn for the set of sequences of length n.) Thus, to convey sender transmits over the channel not the k symbols of m but the n symbols of E(m).
- **转写说明:** clean mathematical typography

### F3. equation-or-identity · PDF p.903 · `high`

$$
r = (r_{1}, r_{2},..., r_{n})
$$

- **原始转写:** `r = (r1, r2,..., rn)`
- **英文上下文:** receiver receives a sequence r = (r1, r2,..., rn); its goal
- **转写说明:** clean mathematical typography

### F4. mathematical-expression · PDF p.903 · `high`

$$
D : \Sigma ^{n} \to \Sigma ^{k}
$$

- **原始转写:** `D : Σn→Σk`
- **英文上下文:** D : Σn→Σk, which tells it how sequences of length n
- **转写说明:** clean mathematical typography


## 定理、命题与理论陈述

本条目未检测到显式定理性陈述。

## 数学概念清单

- **编码 — encoding** · PDF p.903
- **encod — encod-** · PDF p.903
- **ing 函数 — ing function** · PDF p.903
- **解码函数 — decoding function** · PDF p.903

## 展开的原书交叉引用

本条目没有检测到显式方括号交叉引用。

## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
