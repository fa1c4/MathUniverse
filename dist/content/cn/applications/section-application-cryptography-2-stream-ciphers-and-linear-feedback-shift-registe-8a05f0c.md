---
id: section-application-cryptography-2-stream-ciphers-and-linear-feedback-shift-registe-8a05f0c
lang: cn
name: 流密码与线性反馈移位寄存器
name_other: Stream Ciphers and Linear Feedback Shift Registers
name_cn: 流密码与线性反馈移位寄存器
name_en: Stream Ciphers and Linear Feedback Shift Registers
kind: section
kind_label: 原文章节
branch: applications
branch_name: 跨学科应用
summary: 本节围绕“流密码与线性反馈移位寄存器”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“数学与密码学”以及跨学科应用知识体系中的位置。
summary_cn: 本节围绕“流密码与线性反馈移位寄存器”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“数学与密码学”以及跨学科应用知识体系中的位置。
summary_en: Within “Mathematics and Cryptography,” this section develops the topic's definitions, questions, examples, and
  conceptual relationships for “Stream Ciphers and Linear Feedback Shift Registers.” It is indexed as part of Applications
  & Interdisciplinary Mathematics and connected to the source hierarchy and every explicit cross-reference detected in the
  book.
intuition: ''
objects:
- 线性 feedback 移位 register
- feedback positions
- irreducible
- primitive
- electronic codebook
- 密码 block chaining
- output feedback
key_ideas: []
questions:
- 现实系统如何建模？
- 模型的假设和误差是什么？
- 数学结构如何产生可操作结论？
section: VII.7 §2
book_page: 887
book_page_end: 889
pdf_page: 910
pdf_page_end: 912
author: Clifford Cocks
status: null
status_cn: null
status_en: null
level: 3
value: 2.45
color: '#84cc16'
keywords:
- 流密码与线性反馈移位寄存器
- Stream Ciphers and Linear Feedback Shift Registers
- VII.7 §2
- 数学与密码学
- Mathematics and Cryptography
- 线性 feedback 移位 register
- feedback positions
- irreducible
- primitive
- electronic codebook
- 密码 block chaining
- output feedback
source_synopsis_en: ''
outline: []
parent: application-cryptography
parent_article: application-cryptography
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: cd18dc6df53e05b53046867aa85981af50746e869e20f85016bc88ba36a7122f
source_character_count: 4844
content_path: cn/applications/section-application-cryptography-2-stream-ciphers-and-linear-feedback-shift-registe-8a05f0c.md
relations:
- target: application-cryptography
  type: belongs_to
  label: 归属
  note: “流密码与线性反馈移位寄存器”是“数学与密码学”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: section-article-i-3-some-fundamental-mathematical-definitions-2-2-fields-ac3af6f
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“流密码与线性反馈移位寄存器”显式引用“Fields（I.3 §2.2）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 911
  count: 1
  evidence_en:
  - P(x) = 1 + x a 1 + x a 2 + · · · + x a r over the field [I.3 §2.2] F 2 of two elements. As we have just seen in the case
    a r = 4, the maximum possible
math_content_version: 0.5.0
source_catalog_id: section-application-cryptography-2-stream-ciphers-and-linear-feedback-shift-registe-8a05f0c
definition_count: 3
theory_statement_count: 3
formula_count: 15
concept_marker_count: 7
expanded_reference_count: 1
formula_confidence:
  high: 10
  low: 4
  medium: 1
---

# 流密码与线性反馈移位寄存器

> English: **Stream Ciphers and Linear Feedback Shift Registers**

## 概览

本节围绕“流密码与线性反馈移位寄存器”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“数学与密码学”以及跨学科应用知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**跨学科应用**
- 原书位置：**VII.7 §2**
- 书中页码：**887**
- PDF 页码：**910**
- 作者：**Clifford Cocks**
- 所属文章：**数学与密码学** / Mathematics and Cryptography

## 核心问题

- 现实系统如何建模？
- 模型的假设和误差是什么？
- 数学结构如何产生可操作结论？

## 直接联系

- **归属** → **数学与密码学**：“流密码与线性反馈移位寄存器”是“数学与密码学”之下的原文章节节点。
- **书内交叉引用** → **域**：原书在“流密码与线性反馈移位寄存器”中显式指向“域”（聚合 1 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# Stream Ciphers and Linear Feedback Shift Registers：完整数学理论卡

> English: **Stream Ciphers and Linear Feedback Shift Registers**

## 来源与覆盖

- **原书位置:** VII.7 §2
- **数学分支:** applications
- **定义陈述:** 3
- **理论陈述:** 3
- **公式:** 15
- **概念标记:** 7
- **显式引用:** 1

## 严谨定义与定义性陈述

### D1. Definition 1

- **英文术语:** Definition 1
- **证据位置:** PDF p.910-912; confidence `medium`

**中文结构化表述：** “”的严格含义由下列英文陈述给出。

**原文严谨表述：**

> The first step is to generate a random-looking sequence of 0s and 1s in a deterministic way, and this is done by means of a recurrence formula, of which a simple example is x t = x t - 3 + x t - 4.

### D2. feedback positions

- **英文术语:** feedback positions
- **证据位置:** PDF p.910-912; confidence `medium`

**中文结构化表述：** “feedback positions”的严格含义由下列英文陈述给出。

**原文严谨表述：**

> More generally, one specifies some positive integers a 1, a 2,..., a r, called feedback positions —the numbers 3 and 4 in the above example—and defines a sequence by means of the recurrence formula x t = x t - a 1 + x t - a 2 + · · · + x t - a r, where again the addition is mod 2.

### D3. Definition 3

- **英文术语:** Definition 3
- **证据位置:** PDF p.910-912; confidence `medium`

**中文结构化表述：** “”的严格含义由下列英文陈述给出。

**原文严谨表述：**

> To see what this means, let us take the polynomial x 3 + x + 1 and calculate the remainder when, for the first few positive integers m, we divide x m by x 3 + x + 1 (with all coefficients in F 2).


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. mathematical-expression · PDF p.911 · `high`

$$
(1 + x + x^{3})(1 + x + x^{2})
$$

- **原始转写:** `(1 + x + x3)(1 + x + x2)`
- **英文上下文:** irreducible, because (1 + x + x3)(1 + x + x2) expands
- **转写说明:** clean mathematical typography

### F2. mathematical-expression · PDF p.911 · `high`

$$
1 + x + x + x^{2} + x^{2} + x^{3} + x^{3} + x^{4} + x^{5},
$$

- **原始转写:** `1 + x + x + x2+ x2+ x3+ x3+ x4+ x5,`
- **英文上下文:** irreducible, because (1 + x + x3)(1 + x + x2) expands out to which equals 1 + x4+ x5since 1 + 1 = 0 in the field F2. Irreducibility is a necessary condition for the se-
- **转写说明:** clean mathematical typography

### F3. mathematical-expression · PDF p.911 · `high`

$$
+ x^{4} + x^{5}
$$

- **原始转写:** `+ x4+ x5`
- **英文上下文:** which equals 1 + x4+ x5since 1 + 1 = 0 in the field F2.
- **转写说明:** clean mathematical typography

### F4. mathematical-expression · PDF p.911 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
x^{3} + x +
```

- **原始转写:** `x3+ x +`
- **英文上下文:** us take the polynomial x3+ x + 1 and calculate the
- **转写说明:** expression appears truncated

### F5. mathematical-expression · PDF p.911 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
\mathbb{F}_{2}).
```

- **原始转写:** `F2).`
- **英文上下文:** we divide xmby x3+ x + 1 (with all coefficients in F2).
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F6. mathematical-expression · PDF p.911 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
x^{2}, x + 1, x^{2} + x, x^{2} + x + 1, x^{2} +
```

- **原始转写:** `x2, x + 1, x2+ x, x2+ x + 1, x2+`
- **英文上下文:** x2, x + 1, x2+ x, x2+ x + 1, x2+ 1, 1. For instance,
- **转写说明:** expression appears truncated

### F7. equation-or-identity · PDF p.911 · `high`

$$
x^{6} = (x^{3} + x + 1)(x^{3} + x + 1) + x^{2} + 1,
$$

- **原始转写:** `x6= (x3+ x + 1)(x3+ x + 1) + x2+ 1,`
- **英文上下文:** When m goes from 1 to 7 we obtain the polynomials x, x2, x + 1, x2+ x, x2+ x + 1, x2+ 1, 1. For instance, so the remainder on dividing x6by x3+x +1 is x2+1. Now the first time that we obtained the polynomial 1
- **转写说明:** clean mathematical typography

### F8. recurrence · PDF p.911 · `high`

$$
x_{t} = x_{t - 3} + x_{t - 4}.
$$

- **原始转写:** `xt = xt-3 + xt-4.`
- **英文上下文:** by means of a recurrence formula, of which a simple example is Here, addition is mod 2, so xt will be 1 if an odd number of the terms xt-3, xt-4 is 1, and it will be 0 other-
- **转写说明:** clean mathematical typography

### F9. mathematical-expression · PDF p.911 · `high`

$$
x^{2}+1.
$$

- **原始转写:** `x2+1.`
- **英文上下文:** so the remainder on dividing x6by x3+x +1 is x2+1.
- **转写说明:** clean mathematical typography

### F10. equation-or-identity · PDF p.911 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
= 2^{3} -
```

- **原始转写:** `= 23-`
- **英文上下文:** was when m = 7, and 7 = 23-1. This shows that
- **转写说明:** expression appears truncated

### F11. mathematical-expression · PDF p.911 · `high`

$$
x_{t - 3}, x_{t - 4}
$$

- **原始转写:** `xt-3, xt-4`
- **英文上下文:** ber of the terms xt-3, xt-4 is 1, and it will be 0 other-
- **转写说明:** clean mathematical typography

### F12. equation-or-identity · PDF p.911 · `high`

$$
m = 2^{d} -1.
$$

- **原始转写:** `m = 2d-1.`
- **英文上下文:** polynomial p(x) of degree d is primitive if the first time you obtain a remainder of 1 when you divide xm There are computationally efficient tests for determining whether a polynomial is irreducible and wheth-
- **转写说明:** clean mathematical typography

### F13. mathematical-expression · PDF p.911 · `medium`

$$
p(x)
$$

- **原始转写:** `p(x)`
- **英文上下文:** polynomial p(x) of degree d is primitive if the first time you obtain a remainder of 1 when you divide xm There are computationally efficient tests for determining whether a polynomial is irreducible and wheth-
- **转写说明:** fragment, residual prose, or long multi-line expression

### F14. recurrence · PDF p.911 · `high`

$$
x_{t} = x_{t - a 1} + x_{t - a 2} + \cdot \cdot \cdot + x_{t - a r},
$$

- **原始转写:** `xt = xt-a1 + xt-a2 + · · · + xt-ar,`
- **英文上下文:** 3 and 4 in the above example—and defines a sequence by means of the recurrence formula where again the addition is mod 2. A sequence produced in this way usually looks fairly
- **转写说明:** clean mathematical typography

### F15. equation-or-identity · PDF p.911 · `high`

$$
P(x) = 1 + x^{a 1} + x^{a 2} + \cdot \cdot \cdot + x^{a r}
$$

- **原始转写:** `P(x) = 1 + xa1+ xa2+ · · · + xar`
- **英文上下文:** In general, the length of the sequence depends on properties of the polynomial over the field [I.3 §2.2] F2 of two elements. As we have just seen in the case ar = 4, the maximum possible
- **转写说明:** clean mathematical typography


## 定理、命题与理论陈述

### T1. 公式性陈述 · PDF p.910-912 · `medium`

**中文导读：** 这是“Stream Ciphers and Linear Feedback Shift Registers”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> The first step is to generate a random-looking sequence of 0s and 1s in a deterministic way, and this is done by means of a recurrence formula, of which a simple example is x t = x t - 3 + x t - 4.

### T2. 公式性陈述 · PDF p.910-912 · `medium`

**中文导读：** 这是“Stream Ciphers and Linear Feedback Shift Registers”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> More generally, one specifies some positive integers a 1, a 2,..., a r, called feedback positions —the numbers 3 and 4 in the above example—and defines a sequence by means of the recurrence formula x t = x t - a 1 + x t - a 2 + · · · + x t - a r, where again the addition is mod 2.

### T3. 理论陈述 · PDF p.910-912 · `medium`

**中文导读：** 这是“Stream Ciphers and Linear Feedback Shift Registers”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> This shows that the polynomial x 3 + x + 1 is primitive.


## 数学概念清单

- **线性 feedback 移位 register — linear feedback shift register** · PDF p.911
- **feedback positions — feedback positions** · PDF p.911
- **irreducible — irreducible** · PDF p.911
- **primitive — primitive** · PDF p.911
- **electronic codebook — electronic codebook** · PDF p.912
- **密码 block chaining — cipher block chaining** · PDF p.912
- **output feedback — output feedback** · PDF p.912

## 展开的原书交叉引用

### R1. Fields (I.3 §2.2)

- **对应英文:** Fields
- **图谱节点:** `section-article-i-3-some-fundamental-mathematical-definitions-2-2-fields-ac3af6f`
- **出现次数:** 1
- **证据 PDF 页:** 911
> 原文在 PDF 第 911 页显式引用“Fields（I.3 §2.2）”。


## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
