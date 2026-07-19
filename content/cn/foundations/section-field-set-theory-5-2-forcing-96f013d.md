---
id: section-field-set-theory-5-2-forcing-96f013d
lang: cn
name: 力迫法
name_other: Forcing
name_cn: 力迫法
name_en: Forcing
kind: section
kind_label: 原文章节
branch: foundations
branch_name: 基础、逻辑与集合
summary: 本节围绕“力迫法”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“集合论”以及基础、逻辑与集合知识体系中的位置。
summary_cn: 本节围绕“力迫法”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“集合论”以及基础、逻辑与集合知识体系中的位置。
summary_en: Within “Set Theory,” this section develops the topic's definitions, questions, examples, and conceptual relationships
  for “Forcing.” It is indexed as part of Foundations, Logic & Set Theory and connected to the source hierarchy and every
  explicit cross-reference detected in the book.
intuition: ''
objects:
- 力迫 extension
- 相等
- arbitrary
- avoidable
- generic
- Cohen
- Cohen-generic extension
- of
- cofinality
- definable
- regular
- 大
- cardinal 公理
- inaccessible
- proper 力迫
- 力迫公理
- cardinal 不变量
- class 力迫
- partition calculus
key_ideas: []
questions:
- 哪些命题能够被证明？
- 公理之间是否相容或独立？
- 无限对象应如何组织？
section: IV.22 §5.2
book_page: 624
book_page_end: 627
pdf_page: 647
pdf_page_end: 650
author: Joan Bagaria
status: null
status_cn: null
status_en: null
level: 4
value: 1.9200000000000002
color: '#a78bfa'
keywords:
- 力迫法
- Forcing
- IV.22 §5.2
- 集合论
- Set Theory
- 力迫 extension
- 相等
- arbitrary
- avoidable
- generic
- Cohen
- Cohen-generic extension
- of
- cofinality
- definable
- regular
- 大
- cardinal 公理
- inaccessible
- proper 力迫
- 力迫公理
- cardinal 不变量
- class 力迫
- partition calculus
source_synopsis_en: ''
outline: []
parent: section-field-set-theory-5-the-continuum-hypothesis-b3eca48
parent_article: field-set-theory
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: 8d9edb7ad96fcf3408cf4d8f1b9838378b8af9faa2030ddb6c773c333068bf60
source_character_count: 13954
content_path: cn/foundations/section-field-set-theory-5-2-forcing-96f013d.md
relations:
- target: section-field-set-theory-5-the-continuum-hypothesis-b3eca48
  type: belongs_to
  label: 归属
  note: “力迫法”是“连续统假设”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: concept-measures
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“力迫法”显式引用“测度（III.55）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 650
  count: 1
  evidence_en:
  - vay constructed a model of ZF in which every set of real numbers is lebesgue measurable [III.55], thereby showing that
    AC is necessary for the existence of non-
- target: section-field-extremal-combinatorics-2-2-ramsey-theory-261d783
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“力迫法”显式引用“Ramsey Theory（IV.19 §2.2）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 650
  count: 1
  evidence_en:
  - ias proved the consistency of the infinitary form of ramsey’s theorem [IV.19 §2.2]; Saharon Shelah proved the undecidability
    of the Whitehead problem in group
math_content_version: 0.5.0
source_catalog_id: section-field-set-theory-5-2-forcing-96f013d
definition_count: 4
theory_statement_count: 6
formula_count: 17
concept_marker_count: 19
expanded_reference_count: 2
formula_confidence:
  high: 15
  medium: 2
---

# 力迫法

> English: **Forcing**

## 概览

本节围绕“力迫法”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“集合论”以及基础、逻辑与集合知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**基础、逻辑与集合**
- 原书位置：**IV.22 §5.2**
- 书中页码：**624**
- PDF 页码：**647**
- 作者：**Joan Bagaria**
- 所属文章：**集合论** / Set Theory

## 核心问题

- 哪些命题能够被证明？
- 公理之间是否相容或独立？
- 无限对象应如何组织？

## 直接联系

- **归属** → **连续统假设**：“力迫法”是“连续统假设”之下的原文章节节点。
- **书内交叉引用** → **测度**：原书在“力迫法”中显式指向“测度”（聚合 1 次）。
- **书内交叉引用** → **拉姆齐理论**：原书在“力迫法”中显式指向“拉姆齐理论”（聚合 1 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# Forcing：完整数学理论卡

> English: **Forcing**

## 来源与覆盖

- **原书位置:** IV.22 §5.2
- **数学分支:** foundations
- **定义陈述:** 4
- **理论陈述:** 6
- **公式:** 17
- **概念标记:** 19
- **显式引用:** 2

## 严谨定义与定义性陈述

### D1. Definition 1

- **英文术语:** Definition 1
- **证据位置:** PDF p.647-650; confidence `medium`

**中文结构化表述：** 的充要条件为：g(n) ∈ A 。

**原文严谨表述：**

> Now choose a bijection g from N to N 2 and let c(n) = 1 if and only if g(n) ∈ A.

### D2. avoidable

- **英文术语:** avoidable
- **证据位置:** PDF p.647-650; confidence `high`

**中文结构化表述：** 当满足以下条件时，称该对象为“avoidable”： it avoids all avoidable properties that can be defined in M, that is, properties that can be defined by means of formulas that may mention sets in M 。

**原文严谨表述：**

> A real number c is called generic, or Cohen, over M if it avoids all avoidable properties that can be defined in M, that is, properties that can be defined by means of formulas that may mention sets in M.

### D3. Cohen-generic extension

- **英文术语:** Cohen-generic extension
- **证据位置:** PDF p.647-650; confidence `high`

**中文结构化表述：** 原文将该对象命名为“Cohen-generic extension”；严格条件见英文陈述。

**原文严谨表述：**

> The model M[c] is called a Cohen-generic extension of M.

### D4. Cohen

- **英文术语:** Cohen
- **证据位置:** PDF p.647-650; confidence `high`

**中文结构化表述：** Cohen 的充要条件为：there is an initial segment p of c that “forces” ϕ to be true。

**原文严谨表述：**

> These statements are by no means easy to prove, but very roughly what Cohen showed was that a formula ϕ is true in M[c] if and only if there is an initial segment p of c that “forces” ϕ to be true.


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. definition · PDF p.648 · `high`

$$
A \subset \mathbb{N}^{2}
$$

- **原始转写:** `A ⊂N2`
- **英文上下文:** a bijection from N to α and define a subset A ⊂N2to be
- **转写说明:** clean mathematical typography

### F2. definition · PDF p.648 · `high`

$$
{(m, n) \in \mathbb{N}^{2} : f(m) < f(n)}
$$

- **原始转写:** `{(m, n) ∈N2: f(m) < f(n)}`
- **英文上下文:** a bijection from N to α and define a subset A ⊂N2to be goes from a model M of ZFC to a forcing extension ing method is far more complex, both conceptually If g is sufficiently explicit (as it can easily be chosen to
- **转写说明:** clean mathematical typography

### F3. definition · PDF p.648 · `high`

$$
c(n) = 1 \text{\text{if} \text{and} only \text{if}} g(n) \in A.
$$

- **原始转写:** `c(n) = 1 if and only if g(n) ∈A.`
- **英文上下文:** a bijection from N to α and define a subset A ⊂N2to be goes from a model M of ZFC to a forcing extension ing method is far more complex, both conceptually If g is sufficiently explicit (as it can easily be chosen to
- **转写说明:** clean mathematical typography

### F4. mathematical-expression · PDF p.648 · `high`

$$
L_{\alpha}(c)
$$

- **原始转写:** `Lα(c)`
- **英文上下文:** contain Lα(c), i.e., all sets that can be constructed in
- **转写说明:** clean mathematical typography

### F5. equation-or-identity · PDF p.648 · `high`

$$
M[c] = L_{\gamma}
$$

- **原始转写:** `M[c] = Lγ`
- **英文上下文:** model of ZFC, then we may end up with M[c] = Lγ for
- **转写说明:** clean mathematical typography

### F6. mathematical-expression · PDF p.648 · `medium`

$$
[0, 1]
$$

- **原始转写:** `[0, 1]`
- **英文上下文:** r as just the binary representation of a real in [0, 1]. In
- **转写说明:** fragment, residual prose, or long multi-line expression

### F7. equation-or-identity · PDF p.648 · `high`

$$
M = L_{\alpha},
$$

- **原始转写:** `M = Lα,`
- **英文上下文:** out. The reason for this is that if, as before, M = Lα,
- **转写说明:** clean mathematical typography

### F8. equation-or-identity · PDF p.648 · `high`

$$
M[c] = L_{\alpha}(c)
$$

- **原始转写:** `M[c] = Lα(c)`
- **英文上下文:** and we want to ensure that M[c] = Lα(c) is still a
- **转写说明:** clean mathematical typography

### F9. mathematical-expression · PDF p.648 · `high`

$$
g(n) \in A.
$$

- **原始转写:** `g(n) ∈A.`
- **英文上下文:** 0 for some n such that g(n) ∈A.
- **转写说明:** clean mathematical typography

### F10. inequality · PDF p.649 · `high`

$$
\langle c_{\alpha} : \alpha < \aleph ^{M}
$$

- **原始转写:** `⟨cα : α < ℵM`
- **英文上下文:** by ordinals less than ℵM 2. A generic object will be a 2⟩of Cohen reals over M, all different, and so CH is false in the generic extension
- **转写说明:** clean mathematical typography

### F11. inequality · PDF p.649 · `high`

$$
M[\langle c_{\alpha} : \alpha < \aleph \frac{M}{2}\rangle ].
$$

- **原始转写:** `M[⟨cα : α < ℵM2⟩].`
- **英文上下文:** 2⟩of Cohen reals over M, all different, and so CH is false in the generic extension However, there is an important point that needs to be addressed. When we add the new real numbers to M,
- **转写说明:** clean mathematical typography

### F12. mathematical-expression · PDF p.649 · `high`

$$
L_{\alpha}(c).
$$

- **原始转写:** `Lα(c).`
- **英文上下文:** M were of the form Lα, then M[c] would just be Lα(c).
- **转写说明:** clean mathematical typography

### F13. mathematical-expression · PDF p.649 · `high`

$$
\langle c_{n} : n \in \mathbb{N}\rangle
$$

- **原始转写:** `⟨cn : n ∈N⟩`
- **英文上下文:** this by adding a countable collection ⟨cn : n ∈N⟩of
- **转写说明:** clean mathematical typography

### F14. mathematical-expression · PDF p.649 · `high`

$$
M[\langle c_{n} : n \in \mathbb{N}\rangle ]
$$

- **原始转写:** `M[⟨cn : n ∈N⟩]`
- **英文上下文:** M[⟨cn : n ∈N⟩] that contains all the ordinals and the
- **转写说明:** clean mathematical typography

### F15. mathematical-expression · PDF p.649 · `medium`

$$
M[c], c
$$

- **原始转写:** `M[c], c`
- **英文上下文:** ular, when we build L inside M[c], c does not belong to
- **转写说明:** fragment, residual prose, or long multi-line expression

### F16. equation-or-identity · PDF p.649 · `high`

$$
A = {c_{n} : n \in \mathbb{N}}
$$

- **原始转写:** `A = {cn : n ∈N}`
- **英文上下文:** unordered set A = {cn : n ∈N}. Thus, N is just L(A), as
- **转写说明:** clean mathematical typography

### F17. inequality · PDF p.650 · `high`

$$
\kappa > 2^{\aleph 0}
$$

- **原始转写:** `κ > 2ℵ0`
- **英文上下文:** κ > 2ℵ0, if each pair of elements of κ is painted either
- **转写说明:** clean mathematical typography


## 定理、命题与理论陈述

### T1. 定理 · PDF p.647-650 · `high`

**中文导读：** 这是“Forcing”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> However, by the Löwenheim-Skolem theorem, every model M of ZFC has a countable submodel N that satisfies exactly the same sentences of the language of set theory as M.

### T2. 公理 · PDF p.647-650 · `high`

**中文导读：** 这是“Forcing”条目中的公理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> The reason for this is that if, as before, M = L α, and we want to ensure that M[c] = L α (c) is still a model of ZFC, then we do not want c to have any special property that would interfere in the construction of M[c] and cause some ZFC axiom not to hold any more.

### T3. 公式性陈述 · PDF p.647-650 · `medium`

**中文导读：** 这是“Forcing”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> These statements are by no means easy to prove, but very roughly what Cohen showed was that a formula ϕ is true in M[c] if and only if there is an initial segment p of c that “forces” ϕ to be true.

### T4. 公式性陈述 · PDF p.647-650 · `medium`

**中文导读：** 这是“Forcing”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> But since the whole sequence of c n s is generic over L, no formula can distinguish one of the c n s from another unless they appear as parameters in the formula.

### T5. 猜想 · PDF p.647-650 · `high`

**中文导读：** 这是“Forcing”条目中的猜想。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> He also constructed a model of ZFC where every definable set of real numbers is Lebesgue measurable; therefore, nonmeasurable sets, although they can be proved to exist (see the example in section 6.1 below), cannot be explicitly given; Solovay and Stanley Tennenbaum developed the theory of iterated forcing and used it to prove the consistency of Suslin’s hypothesis (see section 10 below); Adrian Mathias proved the consistency of the infinitary form of ramsey’s theorem [IV.19 §2.2]; Saharon Shelah proved the undecidability of the Whitehead problem in group theory; and Richard Laver proved the consistency of the Borel conjecture; to cite just a few remarkable examples from the 1970s.

### T6. 理论陈述 · PDF p.647-650 · `medium`

**中文导读：** 这是“Forcing”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Another important development has been the use of class forcing by Anthony Dodd and Ronald Jensen for coding the universe into a single real number, which shows that, amazingly, one can always use forcing to turn any model M into a model of the form L(r) for some real number r.


## 数学概念清单

- **力迫 extension — forcing extension** · PDF p.648
- **相等 — equal** · PDF p.648
- **arbitrary — arbitrary** · PDF p.648
- **avoidable — avoidable** · PDF p.649
- **generic — generic** · PDF p.649
- **Cohen — Cohen** · PDF p.649
- **Cohen-generic extension — Cohen-generic extension** · PDF p.649
- **of — of** · PDF p.649
- **cofinality — cofinality** · PDF p.649
- **definable — definable** · PDF p.650
- **regular — regular** · PDF p.650
- **大 — large-** · PDF p.650
- **cardinal 公理 — cardinal axioms** · PDF p.650
- **inaccessible — inaccessible** · PDF p.650
- **proper 力迫 — proper forcing** · PDF p.650
- **力迫公理 — forcing axioms** · PDF p.650
- **cardinal 不变量 — cardinal invariants** · PDF p.650
- **class 力迫 — class forcing** · PDF p.650
- **partition calculus — partition calculus** · PDF p.650

## 展开的原书交叉引用

### R1. 测度 (III.55)

- **对应英文:** Measures
- **图谱节点:** `concept-measures`
- **出现次数:** 1
- **证据 PDF 页:** 650
> 原文在 PDF 第 650 页显式引用“测度（III.55）”。

### R2. Ramsey Theory (IV.19 §2.2)

- **对应英文:** Ramsey Theory
- **图谱节点:** `section-field-extremal-combinatorics-2-2-ramsey-theory-261d783`
- **出现次数:** 1
- **证据 PDF 页:** 650
> 原文在 PDF 第 650 页显式引用“Ramsey Theory（IV.19 §2.2）”。


## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
