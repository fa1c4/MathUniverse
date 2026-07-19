---
id: section-field-computational-complexity-6-3-probabilistic-proof-systems-b39dc21
lang: cn
name: 概率证明系统
name_other: Probabilistic Proof Systems
name_cn: 概率证明系统
name_en: Probabilistic Proof Systems
kind: section
kind_label: 原文章节
branch: computation
branch_name: 计算、算法与数值
summary: 本节围绕“概率证明系统”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“计算复杂性”以及计算、算法与数值知识体系中的位置。
summary_cn: 本节围绕“概率证明系统”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“计算复杂性”以及计算、算法与数值知识体系中的位置。
summary_en: Within “Computational Complexity,” this section organizes the proof strategy, supporting ideas, and mathematical
  dependencies for “Probabilistic Proof Systems.” It is indexed as part of Computation, Algorithms & Numerics and connected
  to the source hierarchy and every explicit cross-reference detected in the book.
intuition: ''
objects:
- randomized
- 概率证明系统
- anything
- Interactive 证明系统
- non
- 所有
- 随机
- ness
- interaction
- 空间
- memory
- exponential
- 是
- teaches
- interactive 证明系统
- but 会
- 映射的非 allow you look 在 rest
- every
- NP-proof 该的nonexistence
- 是
- Zero-Knowledge 证明系统
- any
- zero
- knowledge 证明系统
- Probabilistically Checkable 证明
- PCP 系统
- constant
- approx
- imately
- exactly once
key_ideas: []
questions:
- 问题是否可计算？
- 算法需要多少时间和空间？
- 近似误差是否稳定？
section: IV.20 §6.3
book_page: 596
book_page_end: 599
pdf_page: 619
pdf_page_end: 622
author: Oded Goldreich and Avi Wigderson
status: null
status_cn: null
status_en: null
level: 4
value: 1.9200000000000002
color: '#8b5cf6'
keywords:
- 概率证明系统
- Probabilistic Proof Systems
- IV.20 §6.3
- 计算复杂性
- Computational Complexity
- randomized
- anything
- Interactive 证明系统
- non
- 所有
- 随机
- ness
- interaction
- 空间
- memory
- exponential
- 是
- teaches
- interactive 证明系统
- but 会
- 映射的非 allow you look 在 rest
- every
- NP-proof 该的nonexistence
- Zero-Knowledge 证明系统
- any
- zero
- knowledge 证明系统
- Probabilistically Checkable 证明
- PCP 系统
- constant
- approx
- imately
- exactly once
source_synopsis_en: ''
outline: []
parent: section-field-computational-complexity-6-randomized-computation-e94e90f
parent_article: field-computational-complexity
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: 2a273431c876eae1f9b6fa3f4b820f254b51787b8c224cdce48484a38240f284
source_character_count: 14127
content_path: cn/computation/section-field-computational-complexity-6-3-probabilistic-proof-systems-b39dc21.md
relations:
- target: section-field-computational-complexity-6-randomized-computation-e94e90f
  type: belongs_to
  label: 归属
  note: “概率证明系统”是“随机化计算”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: application-information-transmission
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“概率证明系统”显式引用“可靠信息传输（VII.6）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 621
  count: 1
  evidence_en:
  - take will manifest itself in many different places. (This may remind you of error-correcting codes [VII.6]. There is indeed
    an important analogy here, and cross-
math_content_version: 0.5.0
source_catalog_id: section-field-computational-complexity-6-3-probabilistic-proof-systems-b39dc21
definition_count: 3
theory_statement_count: 8
formula_count: 7
concept_marker_count: 30
expanded_reference_count: 1
formula_confidence:
  low: 2
  high: 4
  medium: 1
---

# 概率证明系统

> English: **Probabilistic Proof Systems**

## 概览

本节围绕“概率证明系统”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“计算复杂性”以及计算、算法与数值知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**计算、算法与数值**
- 原书位置：**IV.20 §6.3**
- 书中页码：**596**
- PDF 页码：**619**
- 作者：**Oded Goldreich and Avi Wigderson**
- 所属文章：**计算复杂性** / Computational Complexity

## 核心问题

- 问题是否可计算？
- 算法需要多少时间和空间？
- 近似误差是否稳定？

## 直接联系

- **归属** → **随机化计算**：“概率证明系统”是“随机化计算”之下的原文章节节点。
- **书内交叉引用** → **可靠信息传输**：原书在“概率证明系统”中显式指向“可靠信息传输”（聚合 1 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# Probabilistic Proof Systems：完整数学理论卡

> English: **Probabilistic Proof Systems**

## 来源与覆盖

- **原书位置:** IV.20 §6.3
- **数学分支:** computation
- **定义陈述:** 3
- **理论陈述:** 8
- **公式:** 7
- **概念标记:** 30
- **显式引用:** 1

## 严谨定义与定义性陈述

### D1. 是

- **英文术语:** are
- **证据位置:** PDF p.619-622; confidence `medium`

**中文结构化表述：** 是 的充要条件为：there exists a string y of length polynomial in x with M(x, y) = 1。

**原文严谨表述：**

> Branches of Mathematics in NP are those with the following property: there is a polynomial-time algorithm M such that x belongs to S if and only if there exists a string y of length polynomial in x with M(x, y) = 1.

### D2. PCP 系统

- **英文术语:** PCP system
- **证据位置:** PDF p.619-622; confidence `high`

**中文结构化表述：** 原文将该对象命名为“PCP 系统”；严格条件见英文陈述。

**原文严谨表述：**

> There is indeed an important analogy here, and crossfertilization between the two areas has been very significant.) Such a robust proof system is called a PCP, which stands for “probabilistically checkable proof.” Loosely speaking, a PCP system for a set S consists of a probabilistic polynomial-time verifier who has access to individual bits in a string that represents the (alleged) proof.

### D3. PCP 系统

- **英文术语:** PCP system
- **证据位置:** PDF p.619-622; confidence `high`

**中文结构化表述：** “PCP 系统”按英文陈述中的等式、集合或公理条件定义。

**原文严谨表述：**

> Here we take advantage of the fact that PCP systems are defined to be error free when x ∈ S and the fact that the verifier in the PCP theorem uses only a logarithmic number of coin tosses, so one can efficiently check all possible outcomes.


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. equation-or-identity · PDF p.619 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
M(x, y) =
```

- **原始转写:** `M(x, y) =`
- **英文上下文:** nomial in x with M(x, y) = 1. In other words, we can
- **转写说明:** expression appears truncated

### F2. equation-or-identity · PDF p.620 · `high`

$$
IP = PSPACE.
$$

- **原始转写:** `IP = PSPACE.`
- **英文上下文:** have interactive proofs. prover can determine which and thereby get the right answer. But if G and H are isomorphic, then the prover has no way of knowing which graph has been permuted,
- **转写说明:** clean mathematical typography

### F3. probability · PDF p.620 · `high`

$$
-2^{- k}
$$

- **原始转写:** `-2-k`
- **英文上下文:** isomorphic, then with probability 1-2-kthe prover will
- **转写说明:** clean mathematical typography

### F4. mathematical-expression · PDF p.620 · `high`

$$
x \notin S
$$

- **原始转写:** `x ̸∈S`
- **英文上下文:** that can be used to demonstrate that x ̸∈S. It works
- **转写说明:** clean mathematical typography

### F5. mathematical-expression · PDF p.621 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
P \ne NP).
```

- **原始转写:** `P ≠NP).`
- **英文上下文:** plexity theory: it allows us to prove that several natural approximation problems are hard (assuming that For example, suppose we are given n linear equations over the two-element field F2. If we choose random val-
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F6. mathematical-expression · PDF p.621 · `medium`

$$
P \ne NP
$$

- **原始转写:** `P ≠NP`
- **英文上下文:** turns out that if P ≠NP then there is no polynomial-
- **转写说明:** fragment, residual prose, or long multi-line expression

### F7. probability · PDF p.622 · `high`

$$
((1 -p)p)^{- 1}
$$

- **原始转写:** `((1 -p)p)-1`
- **英文上下文:** fect coin toss by tossing the biased coin an expected proof that x ∈S, which is presented as a string y, there is a certain probability that the verifier accepts A more challenging setting arises if you are given n
- **转写说明:** clean mathematical typography


## 定理、命题与理论陈述

### T1. 定理 · PDF p.619-622 · `medium`

**中文导读：** 这是“Probabilistic Proof Systems”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> The first shows that we can use it to prove many more theorems, the second that we can do so without revealing anything in our proof, and the third that alleged proofs can be written in such a way that verifiers need only look at a tiny handful of bits in order to decide whether they are correct.

### T2. 公式性陈述 · PDF p.619-622 · `medium`

**中文导读：** 这是“Probabilistic Proof Systems”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Similarly, a “zero-knowledge proof” that a certain formula is satisfiable should not reveal a satisfying assignment, or even any partial information (such as the truth value of one of the variables), or irrelevant information that is hard to compute (such as how to factorize an integer that happens to be encoded by the formula).

### T3. 定理 · PDF p.619-622 · `high`

**中文导读：** 这是“Probabilistic Proof Systems”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Obviously, if the verifier can determine the answer with no help, then the theorem has a trivial zero-knowledge proof, in which the prover does nothing at all.

### T4. 定理 · PDF p.619-622 · `high`

**中文导读：** 这是“Probabilistic Proof Systems”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> More generally, we have the following theorem.

### T5. 定理 · PDF p.619-622 · `high`

**中文导读：** 这是“Probabilistic Proof Systems”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> This theorem has a dramatic effect on the design of cryptographic protocols (see section 7.2).

### T6. 定理 · PDF p.619-622 · `high`

**中文导读：** 这是“Probabilistic Proof Systems”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> 13 On top of its direct conceptual appeal, the PCP theorem (and its variants) has a major application to complexity theory: it allows us to prove that several natural approximation problems are hard (assuming that P ≠ NP).

### T7. 定理 · PDF p.619-622 · `high`

**中文导读：** 这是“Probabilistic Proof Systems”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Here we take advantage of the fact that PCP systems are defined to be error free when x ∈ S and the fact that the verifier in the PCP theorem uses only a logarithmic number of coin tosses, so one can efficiently check all possible outcomes.

### T8. 定理 · PDF p.619-622 · `high`

**中文导读：** 这是“Probabilistic Proof Systems”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Hence, if S is an NP-complete decision problem, the PCP theorem implies that this optimization problem is NP-hard (that is, at least as hard as any problem in NP).


## 数学概念清单

- **randomized — randomized** · PDF p.619
- **概率证明系统 — probabilistic proof system** · PDF p.619
- **anything — anything** · PDF p.619
- **Interactive 证明系统 — Interactive Proof Systems** · PDF p.619
- **non — non** · PDF p.619
- **所有 — all** · PDF p.619
- **随机 — random-** · PDF p.619
- **ness — ness** · PDF p.619
- **interaction — interaction** · PDF p.619
- **空间 — space** · PDF p.620
- **memory — memory** · PDF p.620
- **exponential — exponential** · PDF p.620
- **是 — are** · PDF p.620
- **teaches — teaches** · PDF p.620
- **interactive 证明系统 — interactive proof system** · PDF p.620
- **but 会 — but does** · PDF p.620
- **映射的非 allow you look 在 rest — not allow you to look at the rest of the map** · PDF p.620
- **every — every** · PDF p.620
- **NP-proof 该的nonexistence — nonexistence of an NP-proof that** · PDF p.620
- **是 — is in** · PDF p.620
- **Zero-Knowledge 证明系统 — Zero-Knowledge Proof Systems** · PDF p.620
- **any — any** · PDF p.621
- **zero — zero-** · PDF p.621
- **knowledge 证明系统 — knowledge proof system** · PDF p.621
- **Probabilistically Checkable 证明 — Probabilistically Checkable Proofs** · PDF p.621
- **PCP 系统 — PCP system** · PDF p.621
- **constant — constant** · PDF p.621
- **approx — approx-** · PDF p.622
- **imately — imately** · PDF p.622
- **exactly once — exactly once** · PDF p.622

## 展开的原书交叉引用

### R1. 可靠信息传输 (VII.6)

- **对应英文:** Reliable Transmission of Information
- **图谱节点:** `application-information-transmission`
- **出现次数:** 1
- **证据 PDF 页:** 621
> 原文在 PDF 第 621 页显式引用“可靠信息传输（VII.6）”。


## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
