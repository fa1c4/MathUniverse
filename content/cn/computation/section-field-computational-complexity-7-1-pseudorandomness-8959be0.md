---
id: section-field-computational-complexity-7-1-pseudorandomness-8959be0
lang: cn
name: 伪随机性
name_other: Pseudorandomness
name_cn: 伪随机性
name_en: Pseudorandomness
kind: section
kind_label: 原文章节
branch: computation
branch_name: 计算、算法与数值
summary: 本节围绕“伪随机性”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“计算复杂性”以及计算、算法与数值知识体系中的位置。
summary_cn: 本节围绕“伪随机性”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“计算复杂性”以及计算、算法与数值知识体系中的位置。
summary_en: Within “Computational Complexity,” this section develops the topic's definitions, questions, examples, and conceptual
  relationships for “Pseudorandomness.” It is indexed as part of Computation, Algorithms & Numerics and connected to the source
  hierarchy and every explicit cross-reference detected in the book.
intuition: ''
objects:
- uniform
- computationally indistinguishable
- statistically close
- 'no'
- pseudorandom
- pseudorandom generator
- seed
- stretch measure
- Hardness与Randomness的比较
- 函数
- hardness
- pseudorandom 函数能够 be
- constructed given any pseudorandom generator
- derandomized
- pseudo
- 随机
- 所有
- pri
- vacy
- resilience
- protocols
- any
- Pseudorandom 函数
- every functionality 能够 be securely implemented
key_ideas: []
questions:
- 问题是否可计算？
- 算法需要多少时间和空间？
- 近似误差是否稳定？
section: IV.20 §7.1
book_page: 600
book_page_end: 601
pdf_page: 623
pdf_page_end: 624
author: Oded Goldreich and Avi Wigderson
status: null
status_cn: null
status_en: null
level: 4
value: 1.9200000000000002
color: '#8b5cf6'
keywords:
- 伪随机性
- Pseudorandomness
- IV.20 §7.1
- 计算复杂性
- Computational Complexity
- uniform
- computationally indistinguishable
- statistically close
- 'no'
- pseudorandom
- pseudorandom generator
- seed
- stretch measure
- Hardness与Randomness的比较
- 函数
- hardness
- pseudorandom 函数能够 be
- constructed given any pseudorandom generator
- derandomized
- pseudo
- 随机
- 所有
- pri
- vacy
- resilience
- protocols
- any
- Pseudorandom 函数
- every functionality 能够 be securely implemented
source_synopsis_en: ''
outline: []
parent: section-field-computational-complexity-7-the-bright-side-of-hardness-dfa54c5
parent_article: field-computational-complexity
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: 577649e183b8157d3dd45284700094daa1d59ecaab39dbf62958634a974c956e
source_character_count: 6935
content_path: cn/computation/section-field-computational-complexity-7-1-pseudorandomness-8959be0.md
relations:
- target: section-field-computational-complexity-7-the-bright-side-of-hardness-dfa54c5
  type: belongs_to
  label: 归属
  note: “伪随机性”是“困难性的积极一面”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
math_content_version: 0.5.0
source_catalog_id: section-field-computational-complexity-7-1-pseudorandomness-8959be0
definition_count: 6
theory_statement_count: 3
formula_count: 12
concept_marker_count: 24
expanded_reference_count: 0
formula_confidence:
  low: 4
  high: 8
---

# 伪随机性

> English: **Pseudorandomness**

## 概览

本节围绕“伪随机性”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“计算复杂性”以及计算、算法与数值知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**计算、算法与数值**
- 原书位置：**IV.20 §7.1**
- 书中页码：**600**
- PDF 页码：**623**
- 作者：**Oded Goldreich and Avi Wigderson**
- 所属文章：**计算复杂性** / Computational Complexity

## 核心问题

- 问题是否可计算？
- 算法需要多少时间和空间？
- 近似误差是否稳定？

## 直接联系

- **归属** → **困难性的积极一面**：“伪随机性”是“困难性的积极一面”之下的原文章节节点。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# Pseudorandomness：完整数学理论卡

> English: **Pseudorandomness**

## 来源与覆盖

- **原书位置:** IV.20 §7.1
- **数学分支:** computation
- **定义陈述:** 6
- **理论陈述:** 3
- **公式:** 12
- **概念标记:** 24
- **显式引用:** 0

## 严谨定义与定义性陈述

### D1. 随机

- **英文术语:** random
- **证据位置:** PDF p.623-624; confidence `medium`

**中文结构化表述：** “随机”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> When should we say that a mathematical or physical object behaves randomly?

### D2. pseudorandom

- **英文术语:** pseudorandom
- **证据位置:** PDF p.623-624; confidence `medium`

**中文结构化表述：** “pseudorandom”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> In that case, we say that P n is pseudorandom.

### D3. pseudorandom generator

- **英文术语:** pseudorandom generator
- **证据位置:** PDF p.623-624; confidence `high`

**中文结构化表述：** 当满足以下条件时，称该对象为“pseudorandom generator”： this distribution is pseudorandom, then φ is called a pseudorandom generator 。

**原文严谨表述：**

> If this distribution is pseudorandom, then φ is called a pseudorandom generator.

### D4. stretch measure

- **英文术语:** stretch measure
- **证据位置:** PDF p.623-624; confidence `high`

**中文结构化表述：** 当满足以下条件时，称该对象为“stretch measure”： the generator stretches m -bit long seeds into strings of length n = ℓ(m), then we call the function ℓ the stretch measure of the generator。

**原文严谨表述：**

> The random string x is called the seed, and if the generator stretches m -bit long seeds into strings of length n = ℓ(m), then we call the function ℓ the stretch measure of the generator.

### D5. pseudorandom generator

- **英文术语:** pseudorandom generator
- **证据位置:** PDF p.623-624; confidence `medium`

**中文结构化表述：** pseudorandom generator 的充要条件为：one-way functions exist。

**原文严谨表述：**

> Pseudorandom generators exist if and only if one-way functions exist.

### D6. 所有

- **英文术语:** all
- **证据位置:** PDF p.623-624; confidence `medium`

**中文结构化表述：** “所有”的严格含义由下列英文陈述给出。

**原文严谨表述：**

> But this means we can compute f (x) deterministically and efficiently by taking a majority vote!


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. probability · PDF p.623 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
f(x) =
```

- **原始转写:** `f(x) =`
- **英文上下文:** one of the probability that f(x) = 1 when x is chosen
- **转写说明:** expression appears truncated

### F2. probability · PDF p.623 · `high`

$$
P_{n}(x)
$$

- **原始转写:** `Pn(x)`
- **英文上下文:** with probability Pn(x), and the other of the probability
- **转写说明:** clean mathematical typography

### F3. equation-or-identity · PDF p.623 · `high`

$$
n = ℓ(m)
$$

- **原始转写:** `n = ℓ(m)`
- **英文上下文:** long seeds into strings of length n = ℓ(m), then we call
- **转写说明:** clean mathematical typography

### F4. mathematical-expression · PDF p.623 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
\to {_{n}0, 1}
```

- **原始转写:** `n →{0, 1}`
- **英文上下文:** function f : In →{0, 1} and consider two experiments:
- **转写说明:** clean mathematical typography

### F5. mathematical-expression · PDF p.623 · `high`

$$
p_{1}(E) \approx p_{2}(E)
$$

- **原始转写:** `p1(E) ≈p2(E)`
- **英文上下文:** they assign roughly the same probabilities: that is, if p1(E) ≈p2(E)
- **转写说明:** clean mathematical typography

### F6. mathematical-expression · PDF p.624 · `high`

$$
: I_{n} \to {0, 1}
$$

- **原始转写:** `: In →{0, 1}`
- **英文上下文:** that every functionality can be securely implemented. any c > 1. Cryptography
- **转写说明:** clean mathematical typography

### F7. equation-or-identity · PDF p.624 · `high`

$$
BPP = P
$$

- **原始转写:** `BPP = P`
- **英文上下文:** BPP = P? The theory has developed to give essen-
- **转写说明:** clean mathematical typography

### F8. inequality · PDF p.624 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
) > 2^{ϵn} ,
```

- **原始转写:** `) > 2ϵn,`
- **英文上下文:** Theorem. If, for some constant ϵ > 0, S(SAT) > 2ϵn,
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F9. inequality · PDF p.624 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
ϵ > 0, S(
```

- **原始转写:** `ϵ > 0, S(`
- **英文上下文:** Theorem. If, for some constant ϵ > 0, S(SAT) > 2ϵn,
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F10. equation-or-identity · PDF p.624 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
ℓ(m) =
```

- **原始转写:** `ℓ(m) =`
- **英文上下文:** 15. In other words, if you can achieve a stretch measure ℓ(m) =
- **转写说明:** expression appears truncated

### F11. equation-or-identity · PDF p.624 · `high`

$$
ℓ(m) = m^{c}
$$

- **原始转写:** `ℓ(m) = mc`
- **英文上下文:** m + 1, then you can also achieve a stretch measure of ℓ(m) = mcfor
- **转写说明:** clean mathematical typography

### F12. inequality · PDF p.624 · `high`

$$
c > 1.
$$

- **原始转写:** `c > 1.`
- **英文上下文:** m + 1, then you can also achieve a stretch measure of ℓ(m) = mcfor that every functionality can be securely implemented. : In →{0, 1} that is computationally Cryptography
- **转写说明:** clean mathematical typography


## 定理、命题与理论陈述

### T1. 定理 · PDF p.623-624 · `high`

**中文导读：** 这是“Pseudorandomness”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Computational Complexity Theorem.

### T2. 定理 · PDF p.623-624 · `high`

**中文导读：** 这是“Pseudorandomness”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> 15 This theorem converts computational difficulty, or hardness, into pseudorandomness, and vice versa.

### T3. 定理 · PDF p.623-624 · `high`

**中文导读：** 这是“Pseudorandomness”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> More generally, we have the following theorem.


## 数学概念清单

- **uniform — uniform** · PDF p.623
- **computationally indistinguishable — computationally indistinguishable** · PDF p.623
- **statistically close — statistically close** · PDF p.623
- **no — no** · PDF p.623
- **pseudorandom — pseudorandom** · PDF p.623
- **pseudorandom generator — pseudorandom generator** · PDF p.623
- **seed — seed** · PDF p.623
- **stretch measure — stretch measure** · PDF p.623
- **Hardness与Randomness的比较 — Hardness versus Randomness** · PDF p.623
- **函数 — functions** · PDF p.624
- **hardness — hardness** · PDF p.624
- **pseudorandom 函数能够 be — pseudorandom functions can be** · PDF p.624
- **constructed given any pseudorandom generator — constructed given any pseudorandom generator** · PDF p.624
- **derandomized — derandomized** · PDF p.624
- **pseudo — pseudo-** · PDF p.624
- **随机 — random** · PDF p.624
- **所有 — all** · PDF p.624
- **pri — pri-** · PDF p.624
- **vacy — vacy** · PDF p.624
- **resilience — resilience** · PDF p.624
- **protocols — protocols** · PDF p.624
- **any — any** · PDF p.624
- **Pseudorandom 函数 — Pseudorandom Functions** · PDF p.624
- **every functionality 能够 be securely implemented — every functionality can be securely implemented** · PDF p.624

## 展开的原书交叉引用

本条目没有检测到显式方括号交叉引用。

## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
