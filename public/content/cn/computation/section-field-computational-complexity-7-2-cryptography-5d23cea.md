---
id: section-field-computational-complexity-7-2-cryptography-5d23cea
lang: cn
name: 密码学
name_other: Cryptography
name_cn: 密码学
name_en: Cryptography
kind: section
kind_label: 原文章节
branch: computation
branch_name: 计算、算法与数值
summary: 本节围绕“密码学”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“计算复杂性”以及计算、算法与数值知识体系中的位置。
summary_cn: 本节围绕“密码学”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“计算复杂性”以及计算、算法与数值知识体系中的位置。
summary_en: Within “Computational Complexity,” this section develops the topic's definitions, questions, examples, and conceptual
  relationships for “Cryptography.” It is indexed as part of Computation, Algorithms & Numerics and connected to the source
  hierarchy and every explicit cross-reference detected in the book.
intuition: ''
objects:
- millionaires’
- 问题
- secret
- pseudorandom
- use
- cannot feasibly be used
- 公钥加密概形
- public key
- every such multiparty com
- putation 能够 be performed without yielding anything
- beyond designated outputs
- Bob
- his proper 行为 without的能够 convince 其他
- revealing anything 关于 his secrets
key_ideas: []
questions:
- 问题是否可计算？
- 算法需要多少时间和空间？
- 近似误差是否稳定？
section: IV.20 §7.2
book_page: 601
book_page_end: 602
pdf_page: 624
pdf_page_end: 625
author: Oded Goldreich and Avi Wigderson
status: null
status_cn: null
status_en: null
level: 4
value: 1.9200000000000002
color: '#8b5cf6'
keywords:
- 密码学
- Cryptography
- IV.20 §7.2
- 计算复杂性
- Computational Complexity
- millionaires’
- 问题
- secret
- pseudorandom
- use
- cannot feasibly be used
- 公钥加密概形
- public key
- every such multiparty com
- putation 能够 be performed without yielding anything
- beyond designated outputs
- Bob
- his proper 行为 without的能够 convince 其他
- revealing anything 关于 his secrets
source_synopsis_en: ''
outline: []
parent: section-field-computational-complexity-7-the-bright-side-of-hardness-dfa54c5
parent_article: field-computational-complexity
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: eab24911915dbc86477cf157fbc3d2d46ad137fd2573244f4524c1ec5ce49601
source_character_count: 6023
content_path: cn/computation/section-field-computational-complexity-7-2-cryptography-5d23cea.md
relations:
- target: section-field-computational-complexity-7-the-bright-side-of-hardness-dfa54c5
  type: belongs_to
  label: 归属
  note: “密码学”是“困难性的积极一面”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: application-cryptography
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“密码学”显式引用“数学与密码学（VII.7）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 625
  count: 1
  evidence_en:
  - which are described in detail in mathematics and cryptography [VII.7] and in Goldreich (2004, chapter 5). In the RSA scheme,
    if a user, say Alice, wants
math_content_version: 0.5.0
source_catalog_id: section-field-computational-complexity-7-2-cryptography-5d23cea
definition_count: 1
theory_statement_count: 1
formula_count: 0
concept_marker_count: 14
expanded_reference_count: 1
formula_confidence: {}
---

# 密码学

> English: **Cryptography**

## 概览

本节围绕“密码学”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“计算复杂性”以及计算、算法与数值知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**计算、算法与数值**
- 原书位置：**IV.20 §7.2**
- 书中页码：**601**
- PDF 页码：**624**
- 作者：**Oded Goldreich and Avi Wigderson**
- 所属文章：**计算复杂性** / Computational Complexity

## 核心问题

- 问题是否可计算？
- 算法需要多少时间和空间？
- 近似误差是否稳定？

## 直接联系

- **归属** → **困难性的积极一面**：“密码学”是“困难性的积极一面”之下的原文章节节点。
- **书内交叉引用** → **数学与密码学**：原书在“密码学”中显式指向“数学与密码学”（聚合 1 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# Cryptography：完整数学理论卡

> English: **Cryptography**

## 来源与覆盖

- **原书位置:** IV.20 §7.2
- **数学分支:** computation
- **定义陈述:** 1
- **理论陈述:** 1
- **公式:** 0
- **概念标记:** 14
- **显式引用:** 1

## 严谨定义与定义性陈述

### D1. secret

- **英文术语:** secret
- **证据位置:** PDF p.624-625; confidence `medium`

**中文结构化表述：** “secret”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> If you have an n -bit string, then when should we say that it is completely secret?


## 完整公式与数学表达式

本条目未检测到可稳定转写的公式。

## 定理、命题与理论陈述

### T1. 定理 · PDF p.624-625 · `high`

**中文导读：** 这是“Cryptography”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> This is a (mathematically boring) theorem and the standard proof is obvious (i.e., revealing all his secrets).


## 数学概念清单

- **millionaires’ — millionaires’** · PDF p.625
- **问题 — problem** · PDF p.625
- **secret — secret** · PDF p.625
- **pseudorandom — pseudorandom** · PDF p.625
- **use — use** · PDF p.625
- **cannot feasibly be used — cannot feasibly be used** · PDF p.625
- **公钥加密概形 — public-key encryption schemes** · PDF p.625
- **public key — public key** · PDF p.625
- **every such multiparty com — every such multiparty com-** · PDF p.625
- **putation 能够 be performed without yielding anything — putation can be performed without yielding anything** · PDF p.625
- **beyond designated outputs — beyond the designated outputs** · PDF p.625
- **Bob — Bob** · PDF p.625
- **his proper 行为 without的能够 convince 其他 — can convince the others of his proper behavior without** · PDF p.625
- **revealing anything 关于 his secrets — revealing anything about his secrets** · PDF p.625

## 展开的原书交叉引用

### R1. 数学与密码学 (VII.7)

- **对应英文:** Mathematics and Cryptography
- **图谱节点:** `application-cryptography`
- **出现次数:** 1
- **证据 PDF 页:** 625
> 原文在 PDF 第 625 页显式引用“数学与密码学（VII.7）”。


## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
