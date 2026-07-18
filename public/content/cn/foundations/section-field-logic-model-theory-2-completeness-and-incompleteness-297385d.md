---
id: section-field-logic-model-theory-2-completeness-and-incompleteness-297385d
lang: cn
name: 完备性与不完备性
name_other: Completeness and Incompleteness
name_cn: 完备性与不完备性
name_en: Completeness and Incompleteness
kind: section
kind_label: 原文章节
branch: foundations
branch_name: 基础、逻辑与集合
summary: 本节围绕“完备性与不完备性”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“逻辑与模型论”以及基础、逻辑与集合知识体系中的位置。
summary_cn: 本节围绕“完备性与不完备性”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“逻辑与模型论”以及基础、逻辑与集合知识体系中的位置。
summary_en: Within “Logic and Model Theory,” this section develops the topic's definitions, questions, examples, and conceptual
  relationships for “Completeness and Incompleteness.” It is indexed as part of Foundations, Logic & Set Theory and connected
  to the source hierarchy and every explicit cross-reference detected in the book.
intuition: ''
objects:
- recursively enumerable
- decidable
- 自然数的理论
- halting 问题
- first-order Peano arith
- metic
- 紧致性定理
- 希尔伯特的 tenth 问题
- 理论
- rational
key_ideas: []
questions:
- 哪些命题能够被证明？
- 公理之间是否相容或独立？
- 无限对象应如何组织？
section: IV.23 §2
book_page: 637
book_page_end: 639
pdf_page: 660
pdf_page_end: 662
author: David Marker
status: null
status_cn: null
status_en: null
level: 3
value: 2.45
color: '#a78bfa'
keywords:
- 完备性与不完备性
- Completeness and Incompleteness
- IV.23 §2
- 逻辑与模型论
- Logic and Model Theory
- recursively enumerable
- decidable
- 自然数的理论
- halting 问题
- first-order Peano arith
- metic
- 紧致性定理
- 希尔伯特的 tenth 问题
- 理论
- rational
source_synopsis_en: ''
outline: []
parent: field-logic-model-theory
parent_article: field-logic-model-theory
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: 6c63056cf9569181cec3b6a658d5bd038575e8df024a47ca39bf8e9cf28b1576
source_character_count: 8670
content_path: cn/foundations/section-field-logic-model-theory-2-completeness-and-incompleteness-297385d.md
relations:
- target: field-logic-model-theory
  type: belongs_to
  label: 归属
  note: “完备性与不完备性”是“逻辑与模型论”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: field-geometric-group-theory
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“完备性与不完备性”显式引用“几何与组合群论（IV.10）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 662
  count: 1
  evidence_en:
  - examples of undecidability can be found in geometric and combinatorial group theory [IV.10].
- target: result-godel
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“完备性与不完备性”显式引用“哥德尔不完备定理（V.15）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 661
  count: 1
  evidence_en:
  - '[VI.92] proved in his famous incompleteness theorem [V.15], many important theories are undecidable. Here is a first
    version of his theorem, concerning the'
- target: result-halting
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“完备性与不完备性”显式引用“停机问题不可解（V.20）”，聚合 2 次。
  directed: true
  weight: 0.48
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 661
  - 662
  count: 2
  evidence_en:
  - of the proof can be found in the insolubility of the halting problem [V.20]), it follows that the theory of N is undecidable.
  - tenth problem is also discussed in the insolubility of the halting problem [V.20], and other interesting examples of undecidability
    can be found in geometric
- target: section-field-extremal-combinatorics-2-2-ramsey-theory-261d783
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“完备性与不完备性”显式引用“Ramsey Theory（IV.19 §2.2）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 662
  count: 1
  evidence_en:
  - hope, since there are undecidable statements related to ramsey’s theorem [IV.19 §2.2] in finite combinatorics. Undecidability
    also appears in number theory in
math_content_version: 0.5.0
source_catalog_id: section-field-logic-model-theory-2-completeness-and-incompleteness-297385d
definition_count: 13
theory_statement_count: 13
formula_count: 14
concept_marker_count: 10
expanded_reference_count: 4
formula_confidence:
  high: 11
  medium: 3
---

# 完备性与不完备性

> English: **Completeness and Incompleteness**

## 概览

本节围绕“完备性与不完备性”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“逻辑与模型论”以及基础、逻辑与集合知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**基础、逻辑与集合**
- 原书位置：**IV.23 §2**
- 书中页码：**637**
- PDF 页码：**660**
- 作者：**David Marker**
- 所属文章：**逻辑与模型论** / Logic and Model Theory

## 核心问题

- 哪些命题能够被证明？
- 公理之间是否相容或独立？
- 无限对象应如何组织？

## 直接联系

- **归属** → **逻辑与模型论**：“完备性与不完备性”是“逻辑与模型论”之下的原文章节节点。
- **书内交叉引用** → **几何与组合群论**：原书在“完备性与不完备性”中显式指向“几何与组合群论”（聚合 1 次）。
- **书内交叉引用** → **哥德尔不完备定理**：原书在“完备性与不完备性”中显式指向“哥德尔不完备定理”（聚合 1 次）。
- **书内交叉引用** → **停机问题不可解**：原书在“完备性与不完备性”中显式指向“停机问题不可解”（聚合 2 次）。
- **书内交叉引用** → **拉姆齐理论**：原书在“完备性与不完备性”中显式指向“拉姆齐理论”（聚合 1 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# Completeness and Incompleteness：完整数学理论卡

> English: **Completeness and Incompleteness**

## 来源与覆盖

- **原书位置:** IV.23 §2
- **数学分支:** foundations
- **定义陈述:** 13
- **理论陈述:** 13
- **公式:** 14
- **概念标记:** 10
- **显式引用:** 4

## 严谨定义与定义性陈述

### D1. Definition 1

- **英文术语:** Definition 1
- **证据位置:** PDF p.660-662; confidence `medium`

**中文结构化表述：** “”的严格含义由下列英文陈述给出。

**原文严谨表述：**

> One of the first tasks in mathematical logic is to say precisely what this means.

### D2. Definition 2

- **英文术语:** Definition 2
- **证据位置:** PDF p.660-662; confidence `medium`

**中文结构化表述：** “”的严格含义由下列英文陈述给出。

**原文严谨表述：**

> A proof of φ from T is a finite sequence of L -formulas ψ 1 , . . . , ψ m (which one can think of as the lines of the proof) with the following properties: (i) each ψ i is either a logical axiom, or a sentence of T , or a formula that follows from the previous formulas ψ 1 , . . . , ψ i - 1 by means of simple logical rules; (ii) ψ m = φ .

### D3. Definition 3

- **英文术语:** Definition 3
- **证据位置:** PDF p.660-662; confidence `medium`

**中文结构化表述：** “”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> This result is known as Gödel’s completeness theorem.

### D4. Definition 4

- **英文术语:** Definition 4
- **证据位置:** PDF p.660-662; confidence `medium`

**中文结构化表述：** 的充要条件为：T ⊢ φ 。

**原文严谨表述：**

> Then T 2 φ if and only if T ⊢ φ .

### D5. recursively enumerable

- **英文术语:** recursively enumerable
- **证据位置:** PDF p.660-662; confidence `medium`

**中文结构化表述：** “recursively enumerable”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> We say that { φ : T 2 φ } is recursively enumerable .

### D6. decidable

- **英文术语:** decidable
- **证据位置:** PDF p.660-662; confidence `medium`

**中文结构化表述：** “decidable”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> We say that an L -theory T is decidable if there is a computer program which, when given an L -sentence φ as input, will always halt and tell us, one way or another, whether T 2 φ .

### D7. 自然数的理论

- **英文术语:** theory of the natural numbers
- **证据位置:** PDF p.660-662; confidence `medium`

**中文结构化表述：** “自然数的理论”的严格含义由下列英文陈述给出。

**原文严谨表述：**

> Here is a first version of his theorem, concerning the theory of the natural numbers (or theory of N for short), which means the set of all sentences in the language L rng that are true of the structure ( N , + , · , 0 , 1 ) .

### D8. Definition 8

- **英文术语:** Definition 8
- **证据位置:** PDF p.660-662; confidence `medium`

**中文结构化表述：** 的充要条件为：it has a one-line proof (the line being φ itself)。

**原文严谨表述：**

> So a sentence φ is provable from T if and only if it has a one-line proof (the line being φ itself).

### D9. halting 问题

- **英文术语:** halting problem
- **证据位置:** PDF p.660-662; confidence `medium`

**中文结构化表述：** “halting 问题”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> The theory of N then determines whether a program P halts on input x , thus solving what is known as the halting problem .

### D10. Definition 10

- **英文术语:** Definition 10
- **证据位置:** PDF p.660-662; confidence `medium`

**中文结构化表述：** “”的严格含义由下列英文陈述给出。

**原文严谨表述：**

> Recall that the notation N 2 ψ means simply that ψ is true in N .

### D11. Definition 11

- **英文术语:** Definition 11
- **证据位置:** PDF p.660-662; confidence `medium`

**中文结构化表述：** “”的严格含义由下列英文陈述给出。

**原文严谨表述：**

> But this means that we can decide which by simply going through all possible proofs in PA until we find a proof of ψ or a proof of ¬ ψ .

### D12. Definition 12

- **英文术语:** Definition 12
- **证据位置:** PDF p.660-662; confidence `medium`

**中文结构化表述：** 的充要条件为：ψ is not provable from PA。

**原文严谨表述：**

> Gödel’s original example of a true but unprovable sentence was a self-referential sentence that effectively asserted “I am not provable from PA.” More precisely, he found a sentence ψ for which he was able to show that ψ is true in N if and only if ψ is not provable from PA.

### D13. recursively enumerable

- **英文术语:** recursively enumerable
- **证据位置:** PDF p.660-662; confidence `medium`

**中文结构化表述：** recursively enumerable 的充要条件为：p(m, Y 1 , . . . , Y n ) has an integer zero。

**原文严谨表述：**

> For any recursively enumerable S ⊆ N there is n > 0 and p(X, Y 1 , . . . , Y n ) ∈ Z [X, Y 1 , . . . , Y n ] such that m ∈ S if and only if p(m, Y 1 , . . . , Y n ) has an integer zero.


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。

### F1. mathematical-expression · PDF p.660 · `high`

$$
\psi _{1}, . . . , \psi _{i - 1}
$$

- **原始转写:** `ψ1, . . . , ψi-1`
- **英文上下文:** formulas ψ1, . . . , ψi-1 by means of simple logical
- **转写说明:** clean mathematical typography

### F2. mathematical-expression · PDF p.661 · `high`

$$
L(+, \cdot , 0, 1)
$$

- **原始转写:** `L(+, ·, 0, 1)`
- **英文上下文:** metic, or PA. This is a theory in the language L(+, ·, 0, 1)
- **转写说明:** clean mathematical typography

### F3. equation-or-identity · PDF p.661 · `high`

$$
\forall x\forall y x \cdot (y + 1) = x \cdot y + x,
$$

- **原始转写:** `∀x∀y x · (y + 1) = x · y + x,`
- **英文上下文:** that involves a few simple axioms about addition and multiplication, such as together with axioms for induction. Why do we need more than one axiom of induction?
- **转写说明:** clean mathematical typography

### F4. mathematical-expression · PDF p.661 · `medium`

$$
{\phi : T 2 \phi }
$$

- **原始转写:** `{φ : T 2 φ}`
- **英文上下文:** that {φ : T 2 φ} is recursively enumerable.
- **转写说明:** fragment, residual prose, or long multi-line expression

### F5. mathematical-expression · PDF p.661 · `high`

$$
\forall A (0 \in A ∧\forall x x \in A \to x + 1 \in A) \to \forall x x \in A,
$$

- **原始转写:** `∀A (0 ∈A ∧∀x x ∈A →x + 1 ∈A) →∀x x ∈A,`
- **英文上下文:** The reason is that the obvious statement that expresses the principle of mathematical induction, namely is not a first-order sentence, because the quantifier is applied to all subsets A of N. (It is also not a sentence in
- **转写说明:** clean mathematical typography

### F6. mathematical-expression · PDF p.661 · `high`

$$
[\phi (0) ∧\forall x (\phi (x) \to \phi (x + 1))] \to \forall x \phi (x).
$$

- **原始转写:** `[φ(0) ∧∀x (φ(x) →φ(x + 1))] →∀x φ(x).`
- **英文上下文:** has a separate axiom of induction for each formula φ. It is the assertion that In words, this says that if φ(0) is true and φ(x + 1) is true whenever φ(x) is true, then φ(x) is true for every
- **转写说明:** clean mathematical typography

### F7. mathematical-expression · PDF p.661 · `medium`

$$
\phi (0)
$$

- **原始转写:** `φ(0)`
- **英文上下文:** In words, this says that if φ(0) is true and φ(x + 1) is
- **转写说明:** fragment, residual prose, or long multi-line expression

### F8. mathematical-expression · PDF p.661 · `high`

$$
\phi (x + 1)
$$

- **原始转写:** `φ(x + 1)`
- **英文上下文:** In words, this says that if φ(0) is true and φ(x + 1) is
- **转写说明:** clean mathematical typography

### F9. mathematical-expression · PDF p.661 · `high`

$$
(\mathbb{N}, +, \cdot , 0, 1).
$$

- **原始转写:** `(N, +, ·, 0, 1).`
- **英文上下文:** Lrng that are true of the structure (N, +, ·, 0, 1).
- **转写说明:** clean mathematical typography

### F10. mathematical-expression · PDF p.662 · `high`

$$
p(X_{1}, . . . , X_{n})
$$

- **原始转写:** `p(X1, . . . , Xn)`
- **英文上下文:** p(X1, . . . , Xn) with integer coefficients has an integer
- **转写说明:** clean mathematical typography

### F11. inequality · PDF p.662 · `medium`

$$
that n > m 0 \in andS p(X, Y_{1}, . . . , Y_{n}) \in \mathbb{Z}[X, Y_{1}, . . . , Y_{n}] such
$$

- **原始转写:** `that n > m 0 ∈ andS p(X, Y1, . . . , Yn) ∈Z[X, Y1, . . . , Yn] such`
- **英文上下文:** Theorem. For any recursively enumerable S ⊆N there that is, for the set of all L-sentences that are true in M. gle formulas to collections of formulas, so if M is an zero.
- **转写说明:** fragment, residual prose, or long multi-line expression

### F12. mathematical-expression · PDF p.662 · `high`

$$
p(m, Y_{1}, . . . , Y_{n})
$$

- **原始转写:** `p(m, Y1, . . . , Yn)`
- **英文上下文:** Theorem. For any recursively enumerable S ⊆N there that is, for the set of all L-sentences that are true in M. gle formulas to collections of formulas, so if M is an zero.
- **转写说明:** clean mathematical typography

### F13. inequality · PDF p.662 · `high`

$$
a > 1, a > 1+1,
$$

- **原始转写:** `a > 1, a > 1+1,`
- **英文上下文:** an infinite element a (which means that a > 1, a > 1+1,
- **转写说明:** clean mathematical typography

### F14. inequality · PDF p.662 · `high`

$$
a > 1 + 1 + 1
$$

- **原始转写:** `a > 1 + 1 + 1`
- **英文上下文:** a > 1 + 1 + 1, etc.), such that M 2 Th(Rexp).
- **转写说明:** clean mathematical typography


## 定理、命题与理论陈述

### T1. 公式性陈述 · PDF p.660-662 · `medium`

**中文导读：** 这是“Completeness and Incompleteness”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Suppose also that φ is a formula of L .

### T2. 公理 · PDF p.660-662 · `high`

**中文导读：** 这是“Completeness and Incompleteness”条目中的公理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> A proof of φ from T is a finite sequence of L -formulas ψ 1 , . . . , ψ m (which one can think of as the lines of the proof) with the following properties: (i) each ψ i is either a logical axiom, or a sentence of T , or a formula that follows from the previous formulas ψ 1 , . . . , ψ i - 1 by means of simple logical rules; (ii) ψ m = φ .

### T3. 定理 · PDF p.660-662 · `high`

**中文导读：** 这是“Completeness and Incompleteness”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> This result is known as Gödel’s completeness theorem.

### T4. 公式性陈述 · PDF p.660-662 · `medium`

**中文导读：** 这是“Completeness and Incompleteness”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> (In the case of T grp this algorithm is particularly simple, but some theories might have infinitely many sentences.) We could write a computer program which, given a formula φ as its input, would systematically generate all possible proofs σ from T and check to see whether σ was a proof of φ .

### T5. 定理 · PDF p.660-662 · `high`

**中文导读：** 这是“Completeness and Incompleteness”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Such a program would have to be cleverer than the one that just checks all possible proofs σ , and unfortunately such a program does not have to exist: as gödel [VI.92] proved in his famous incompleteness theorem [V.15], many important theories are undecidable.

### T6. 定理 · PDF p.660-662 · `high`

**中文导读：** 这是“Completeness and Incompleteness”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Here is a first version of his theorem, concerning the theory of the natural numbers (or theory of N for short), which means the set of all sentences in the language L rng that are true of the structure ( N , + , · , 0 , 1 ) .

### T7. 定理 · PDF p.660-662 · `high`

**中文导读：** 这是“Completeness and Incompleteness”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Branches of Mathematics One approach to proving the incompleteness theorem is to associate a natural number with each computer program in such a way that statements about programs can be recast as statements about natural numbers.

### T8. 公理 · PDF p.660-662 · `high`

**中文导读：** 这是“Completeness and Incompleteness”条目中的公理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Why do we need more than one axiom of induction?

### T9. 理论陈述 · PDF p.660-662 · `medium`

**中文导读：** 这是“Completeness and Incompleteness”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> The reason is that the obvious statement that expresses the principle of mathematical induction, namely ∀ A ( 0 ∈ A ∧∀ x x ∈ A → x + 1 ∈ A) →∀ x x ∈ A, is not a first-order sentence, because the quantifier is applied to all subsets A of N .

### T10. 公理 · PDF p.660-662 · `high`

**中文导读：** 这是“Completeness and Incompleteness”条目中的公理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> (It is also not a sentence in L rng since it uses the symbol “ ∈ ”, but this is a less fundamental problem.) To get around this difficulty, one has a separate axiom of induction for each formula φ .

### T11. 定理 · PDF p.660-662 · `high`

**中文导读：** 这是“Completeness and Incompleteness”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Here is a second version of Gödel’s incompleteness theorem.

### T12. 定理 · PDF p.660-662 · `high`

**中文导读：** 这是“Completeness and Incompleteness”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Therefore, if the theorem is false, then PA must prove either ψ or ¬ ψ .

### T13. 定理 · PDF p.660-662 · `high`

**中文导读：** 这是“Completeness and Incompleteness”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> However, more recent work has shown that even this is a forlorn hope, since there are undecidable statements related to ramsey’s theorem [IV.19 §2.2] in finite combinatorics.


## 数学概念清单

- **recursively enumerable — recursively enumerable** · PDF p.661
- **decidable — decidable** · PDF p.661
- **自然数的理论 — theory of the natural numbers** · PDF p.661
- **halting 问题 — halting problem** · PDF p.661
- **first-order Peano arith — first-order Peano arith-** · PDF p.661
- **metic — metic** · PDF p.661
- **紧致性定理 — compactness theorem** · PDF p.662
- **希尔伯特的 tenth 问题 — Hilbert’s tenth problem** · PDF p.662
- **理论 — the theory of** · PDF p.662
- **rational — rational** · PDF p.662

## 展开的原书交叉引用

### R1. 停机问题不可解 (V.20)

- **对应英文:** The Insolubility of the Halting Problem
- **图谱节点:** `result-halting`
- **出现次数:** 2
- **证据 PDF 页:** 661, 662
> 原文在 PDF 第 661 页显式引用“停机问题不可解（V.20）”。
> 原文在 PDF 第 662 页显式引用“停机问题不可解（V.20）”。

### R2. 几何与组合群论 (IV.10)

- **对应英文:** Geometric and Combinatorial Group Theory
- **图谱节点:** `field-geometric-group-theory`
- **出现次数:** 1
- **证据 PDF 页:** 662
> 原文在 PDF 第 662 页显式引用“几何与组合群论（IV.10）”。

### R3. Ramsey Theory (IV.19 §2.2)

- **对应英文:** Ramsey Theory
- **图谱节点:** `section-field-extremal-combinatorics-2-2-ramsey-theory-261d783`
- **出现次数:** 1
- **证据 PDF 页:** 662
> 原文在 PDF 第 662 页显式引用“Ramsey Theory（IV.19 §2.2）”。

### R4. 哥德尔不完备定理 (V.15)

- **对应英文:** Gödel’s Theorem
- **图谱节点:** `result-godel`
- **出现次数:** 1
- **证据 PDF 页:** 661
> 原文在 PDF 第 661 页显式引用“哥德尔不完备定理（V.15）”。


## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
