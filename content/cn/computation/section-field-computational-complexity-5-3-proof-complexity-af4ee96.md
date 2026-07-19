---
id: section-field-computational-complexity-5-3-proof-complexity-af4ee96
lang: cn
name: 证明复杂性
name_other: Proof Complexity
name_cn: 证明复杂性
name_en: Proof Complexity
kind: section
kind_label: 原文章节
branch: computation
branch_name: 计算、算法与数值
summary: 本节围绕“证明复杂性”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“计算复杂性”以及计算、算法与数值知识体系中的位置。
summary_cn: 本节围绕“证明复杂性”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“计算复杂性”以及计算、算法与数值知识体系中的位置。
summary_en: Within “Computational Complexity,” this section organizes the proof strategy, supporting ideas, and mathematical
  dependencies for “Proof Complexity.” It is indexed as part of Computation, Algorithms & Numerics and connected to the source
  hierarchy and every explicit cross-reference detected in the book.
intuition: ''
objects:
- propositional 公式
- tautology
- every
- first
- propositional
- 证明系统
- 证明
- alleged 定理与的total length
- alleged 定理的length
- refutation
- 是
- fails
- 存在性
- deduction
- rules
- Frege 系统
- cut rule
- 逻辑证明系统
- resolution
- automated theo
- rem provers
- resolution rule
- 代数证明系统
- conjunctive 正态 form
- poly
- nomial calculus
- 几何证明系统
- combinato
- rial 优化
key_ideas: []
questions:
- 问题是否可计算？
- 算法需要多少时间和空间？
- 近似误差是否稳定？
section: IV.20 §5.3
book_page: 591
book_page_end: 595
pdf_page: 614
pdf_page_end: 618
author: Oded Goldreich and Avi Wigderson
status: null
status_cn: null
status_en: null
level: 4
value: 1.9200000000000002
color: '#8b5cf6'
keywords:
- 证明复杂性
- Proof Complexity
- IV.20 §5.3
- 计算复杂性
- Computational Complexity
- propositional 公式
- tautology
- every
- first
- propositional
- 证明系统
- 证明
- alleged 定理与的total length
- alleged 定理的length
- refutation
- 是
- fails
- 存在性
- deduction
- rules
- Frege 系统
- cut rule
- 逻辑证明系统
- resolution
- automated theo
- rem provers
- resolution rule
- 代数证明系统
- conjunctive 正态 form
- poly
- nomial calculus
- 几何证明系统
- combinato
- rial 优化
source_synopsis_en: ''
outline: []
parent: section-field-computational-complexity-5-lower-bounds-94141b4
parent_article: field-computational-complexity
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: 4988f7a68ae1310c5279e40ce99b67e1c768a61554c0d358387c350c93736057
source_character_count: 16582
content_path: cn/computation/section-field-computational-complexity-5-3-proof-complexity-af4ee96.md
relations:
- target: section-field-computational-complexity-5-lower-bounds-94141b4
  type: belongs_to
  label: 归属
  note: “证明复杂性”是“下界”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: section-core-axiom-2-2-functions-2e3888a
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“证明复杂性”显式引用“Functions（I.2 §2.2）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 615
  count: 1
  evidence_en:
  - '[I.2 §2.2] f from a finite set X to a smaller finite set Y . Let us reformulate this theorem and then discuss'
- target: result-godel
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“证明复杂性”显式引用“哥德尔不完备定理（V.15）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 615
  count: 1
  evidence_en:
  - '[VI.92] famously proved in his incompleteness theorem [V.15]. However, we are considering just propositional formulas
    with finite proofs, and for these there'
- target: result-nullstellensatz
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“证明复杂性”显式引用“希尔伯特零点定理（V.17）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 617
  count: 1
  evidence_en:
  - A famous theorem known as hilbert’s nullstellensatz [V.17] tells us that the answer is yes. It states that if f 1 , f
    2 , . . . , f n are polynomials (with any number of
math_content_version: 0.5.0
source_catalog_id: section-field-computational-complexity-5-3-proof-complexity-af4ee96
definition_count: 11
theory_statement_count: 26
formula_count: 24
concept_marker_count: 29
expanded_reference_count: 3
formula_confidence:
  low: 8
  high: 14
  medium: 2
---

# 证明复杂性

> English: **Proof Complexity**

## 概览

本节围绕“证明复杂性”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“计算复杂性”以及计算、算法与数值知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**计算、算法与数值**
- 原书位置：**IV.20 §5.3**
- 书中页码：**591**
- PDF 页码：**614**
- 作者：**Oded Goldreich and Avi Wigderson**
- 所属文章：**计算复杂性** / Computational Complexity

## 核心问题

- 问题是否可计算？
- 算法需要多少时间和空间？
- 近似误差是否稳定？

## 直接联系

- **归属** → **下界**：“证明复杂性”是“下界”之下的原文章节节点。
- **书内交叉引用** → **函数**：原书在“证明复杂性”中显式指向“函数”（聚合 1 次）。
- **书内交叉引用** → **哥德尔不完备定理**：原书在“证明复杂性”中显式指向“哥德尔不完备定理”（聚合 1 次）。
- **书内交叉引用** → **希尔伯特零点定理**：原书在“证明复杂性”中显式指向“希尔伯特零点定理”（聚合 1 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# Proof Complexity：完整数学理论卡

> English: **Proof Complexity**

## 来源与覆盖

- **原书位置:** IV.20 §5.3
- **数学分支:** computation
- **定义陈述:** 11
- **理论陈述:** 26
- **公式:** 24
- **概念标记:** 29
- **显式引用:** 3

## 严谨定义与定义性陈述

### D1. Definition 1

- **英文术语:** Definition 1
- **证据位置:** PDF p.614-618; confidence `medium`

**中文结构化表述：** “”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> This can be used to describe a hypothetical mapping if we interpret x ij = 1 to mean that the i th pigeon is placed in the j th hole.

### D2. propositional

- **英文术语:** propositional
- **证据位置:** PDF p.614-618; confidence `medium`

**中文结构化表述：** propositional 的充要条件为：there exists a (“ proof ”) π such that M(π, T) = 1。

**原文严谨表述：**

> A (propositional) proof system is a polynomial-time Turing machine M with the property that T is a tautology if and only if there exists a (“ proof ”) π such that M(π, T) = 1.

### D3. Definition 3

- **英文术语:** Definition 3
- **证据位置:** PDF p.614-618; confidence `medium`

**中文结构化表述：** 的充要条件为：π is a list of all binary strings of length n, and for each such string σ we have T(σ) = 1。

**原文严谨表述：**

> A bit more formally, for any formula T in n variables, M TT (π, T) = 1 if and only if π is a list of all binary strings of length n, and for each such string σ we have T(σ) = 1.

### D4. tautology

- **英文术语:** tautology
- **证据位置:** PDF p.614-618; confidence `medium`

**中文结构化表述：** “tautology”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> That is, if T is a tautology, we define its complexity L M (T) to be the length of the shortest string π such that M(π, T) = 1.

### D5. propositional 公式

- **英文术语:** propositional formula
- **证据位置:** PDF p.614-618; confidence `medium`

**中文结构化表述：** propositional 公式 的充要条件为：its negation is not a tautology)。

**原文严谨表述：**

> It follows quite easily from the NP-completeness of SAT, the problem of satisfying propositional formulas (and the fact that a formula is satisfiable if and only if its negation is not a tautology).

### D6. 证明系统

- **英文术语:** proof system
- **证据位置:** PDF p.614-618; confidence `medium`

**中文结构化表述：** 证明系统 的充要条件为：NP = co NP 。

**原文严谨表述：**

> There exists a proof system M such that L M is polynomial if and only if NP = co NP.

### D7. 证明

- **英文术语:** proof
- **证据位置:** PDF p.614-618; confidence `high`

**中文结构化表述：** “证明”的严格含义由下列英文陈述给出。

**原文严谨表述：**

> Each line of the proof consists of a mathematical statement, or formula, which follows from earlier statements by means of one of these rules.

### D8. deduction

- **英文术语:** deduction
- **证据位置:** PDF p.614-618; confidence `medium`

**中文结构化表述：** “deduction”的严格含义由下列英文陈述给出。

**原文严谨表述：**

> However, the deduction rules considered below are even simpler, and more importantly they are natural. is the statement that follows from its predecessors by means of the specified rule.

### D9. Frege 系统

- **英文术语:** Frege system
- **证据位置:** PDF p.614-618; confidence `medium`

**中文结构化表述：** “Frege 系统”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> The major open n problem in proof complexity is to find any tautology (as usual we mean a family of tautologies) that has no polynomial-size proof in the Frege system.

### D10. resolution

- **英文术语:** resolution
- **证据位置:** PDF p.614-618; confidence `high`

**中文结构化表述：** 原文将该对象命名为“resolution”；严格条件见英文陈述。

**原文严谨表述：**

> The most widely studied system is called resolution.

### D11. 证明系统

- **英文术语:** proof system
- **证据位置:** PDF p.614-618; confidence `high`

**中文结构化表述：** 原文将该对象命名为“证明系统”；严格条件见英文陈述。

**原文严谨表述：**

> The most basic proof system is called Cutting Planes (CP).


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. equation-or-identity · PDF p.615 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
x_{ij} =
```

- **原始转写:** `xij =`
- **英文上下文:** pret xij = 1 to mean that the ith pigeon is placed
- **转写说明:** expression appears truncated

### F2. mathematical-expression · PDF p.615 · `high`

$$
i \ne i^{\\text{prime}}
$$

- **原始转写:** `i ≠i′`
- **英文上下文:** xij = 0 for every j, or we can find i ≠i′and j such that
- **转写说明:** clean mathematical typography

### F3. equation-or-identity · PDF p.615 · `high`

$$
x_{ij} = x_{i \\text{prime} j} = 1.^{5}
$$

- **原始转写:** `xij = xi′j = 1.5`
- **英文上下文:** xij = xi′j = 1.5These conditions are easily expressible
- **转写说明:** clean mathematical typography

### F4. mathematical-expression · PDF p.615 · `high`

$$
to_{n} PHP^{m - 1}
$$

- **原始转写:** `nto PHPm-1`
- **英文上下文:** each other in a number of ways. • The standard proof uses symmetry and induction. It reduces PHPm n-1by saying that once the
- **转写说明:** clean mathematical typography

### F5. equation-or-identity · PDF p.615 · `high`

$$
M(\pi, T) = 1.^{7}
$$

- **原始转写:** `M(π, T) = 1.7`
- **英文上下文:** nomial-time Turing machine M with the property that T is a tautology if and only if there exists a (“proof ”) π As a simple example, consider the following “truthtable” proof system MTT, which corresponds to the
- **转写说明:** clean mathematical typography

### F6. equation-or-identity · PDF p.615 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
(\pi , T) =
```

- **原始转写:** `(π, T) =`
- **英文上下文:** MTT(π, T) = 1 if and only if π is a list of all binary
- **转写说明:** expression appears truncated

### F7. equation-or-identity · PDF p.615 · `high`

$$
T(\sigma ) = 1.
$$

- **原始转写:** `T(σ) = 1.`
- **英文上下文:** MTT(π, T) = 1 if and only if π is a list of all binary strings of length n, and for each such string σ we have 6. Here, efficiency of the verification procedure refers to its running time measured in terms of the total length of the alleged theorem and
- **转写说明:** clean mathematical typography

### F8. mathematical-expression · PDF p.616 · `high`

$$
L_{M} (T)
$$

- **原始转写:** `LM(T)`
- **英文上下文:** LM(T) to be the length of the shortest string π such
- **转写说明:** clean mathematical typography

### F9. equation-or-identity · PDF p.616 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
M(\pi , T) =
```

- **原始转写:** `M(π, T) =`
- **英文上下文:** that M(π, T) = 1. We then measure the efficiency of the
- **转写说明:** expression appears truncated

### F10. mathematical-expression · PDF p.616 · `high`

$$
L_{M} (n)
$$

- **原始转写:** `LM(n)`
- **英文上下文:** proof system itself (i.e., M) by defining LM(n) to be the
- **转写说明:** clean mathematical typography

### F11. mathematical-expression · PDF p.616 · `high`

$$
L_{\Pi} (T)
$$

- **原始转写:** `LΠ(T)`
- **英文上下文:** So we turn to studying the proof length LΠ(T) of tau-
- **转写说明:** clean mathematical typography

### F12. mathematical-expression · PDF p.616 · `medium`

$$
(A \lor C), (B \lor \neg C)
$$

- **原始转写:** `(A ∨C), (B ∨¬C)`
- **英文上下文:** from the two formulas (A ∨C), (B ∨¬C) we can derive
- **转写说明:** fragment, residual prose, or long multi-line expression

### F13. mathematical-expression · PDF p.617 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
L_{Frege} (PHP^{n + 1}
```

- **原始转写:** `LFrege(PHPn+1`
- **英文上下文:** ciple can be carried out efficiently in the Frege system (but this is not a trivial fact), which tells us that) is polynomial in n. The major open n
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F14. mathematical-expression · PDF p.617 · `high`

$$
g_{i i}f_{i}\equiv
$$

- **原始转写:** `igifi≡`
- **英文上下文:** variables) that have no common root, then there exist polynomials g1,..., gn such that cient are such proofs? Can we always have proofs (i.e., gis) of length polynomial in the description of the fis?
- **转写说明:** clean mathematical typography

### F15. definition · PDF p.617 · `medium`

$$
(A \lor x), (B \lor \neg x)
$$

- **原始转写:** `(A ∨x), (B ∨¬x)`
- **英文上下文:** tations are simply clauses (disjunctions), so the cut rule defined earlier simplifies to the resolution rule: from where A, B are clauses and x is a variable. A major result of proof complexity is that proving the
- **转写说明:** fragment, residual prose, or long multi-line expression

### F16. equation-or-identity · PDF p.617 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
) = 2^{\Omega (n)}
```

- **原始转写:** `) = 2Ω(n)`
- **英文上下文:** pigeonhole principle is hard in the resolution system. Theorem. Lresolution(PHPn+1 n The proof of this result is related in an interest-
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F17. inequality · PDF p.617 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
)_{n} \ge
```

- **原始转写:** `n) ⩾`
- **英文上下文:** we have the following theorem. Theorem. For every n and every m > n, LPC(PHPm 2n/2, over every field. 5.3.3
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F18. inequality · PDF p.617 · `high`

$$
m > n, L
$$

- **原始转写:** `m > n, L`
- **英文上下文:** Theorem. For every n and every m > n, LPC(PHPm
- **转写说明:** clean mathematical typography

### F19. mathematical-expression · PDF p.617 · `high`

$$
2^{n/ 2}
$$

- **原始转写:** `2n/2`
- **英文上下文:** 2n/2, over every field.
- **转写说明:** clean mathematical typography

### F20. equation-or-identity · PDF p.617 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
{f_{1} = xy +
```

- **原始转写:** `{f1 = xy +`
- **英文上下文:** How would you prove that the system {f1 = xy +
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F21. equation-or-identity · PDF p.617 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
1, f_{2} = 2yz -1, f_{3} = xz + 1, f_{4} = x + y + z -1}
```

- **原始转写:** `1, f2 = 2yz -1, f3 = xz + 1, f4 = x + y + z -1}`
- **英文上下文:** polynomials without a common root.10 How would you prove that the system {f1 = xy + has no common root (over any field)? A quick way is to observe that zf1 -xf2 + yf3 -f4 ≡1. Clearly, a com-
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F22. mathematical-expression · PDF p.617 · `high`

$$
{0, 1}^{n}.
$$

- **原始转写:** `{0, 1}n.`
- **英文上下文:** in Rnand their relationship to the Boolean cube {0, 1}n.
- **转写说明:** clean mathematical typography

### F23. mathematical-expression · PDF p.617 · `high`

$$
zf_{1} -xf_{2} + yf_{3} -f_{4} \equiv
$$

- **原始转写:** `zf1 -xf2 + yf3 -f4 ≡`
- **英文上下文:** observe that zf1 -xf2 + yf3 -f4 ≡1. Clearly, a com-
- **转写说明:** clean mathematical typography

### F24. mathematical-expression · PDF p.617 · `high`

$$
-_{i}x_{i}
$$

- **原始转写:** `i-xi`
- **英文上下文:** i-xi, which ensure Boolean values.
- **转写说明:** clean mathematical typography


## 定理、命题与理论陈述

### T1. 定理 · PDF p.614-618 · `high`

**中文导读：** 这是“Proof Complexity”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> We warn the reader in advance that the theorem we are about to discuss may seem too trivial to give us any insight into the nature of proofs: however, it turns out to be highly relevant.

### T2. 定理 · PDF p.614-618 · `high`

**中文导读：** 这是“Proof Complexity”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> The theorem in question is the well-known pigeonhole principle, which states that if you have more pigeons than holes then at least two pigeons will have to share a hole.

### T3. 定理 · PDF p.614-618 · `high`

**中文导读：** 这是“Proof Complexity”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Let us reformulate this theorem and then discuss the complexity of proving it.

### T4. 理论陈述 · PDF p.614-618 · `medium`

**中文导读：** 这是“Proof Complexity”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> The pigeonhole principle states that either some pigeon is not mapped anywhere or two pigeons are mapped to the same hole.

### T5. 公式性陈述 · PDF p.614-618 · `medium`

**中文导读：** 这是“Proof Complexity”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> 5 These conditions are easily expressible as a propositional formula in the variables x ij (that is, an expression built out of the x ij using “ ∧ ”, “ ∨ ”, and “ ¬ ”), and the pigeonhole principle is the statement that this formula is a tautology : that is, it is satisfied by every assignment of true or false values (or equivalently 1 or 0) to the variables.

### T6. 公式性陈述 · PDF p.614-618 · `medium`

**中文导读：** 这是“Proof Complexity”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Our proof system must be strong enough to capture this symmetry (which amounts to a renaming of the variables), and it must also allow us to use induction. • At the other extreme, one can obtain a trivial proof, which requires only “mechanical reasoning,” by simply presenting an evaluation of the formula for every possible input.

### T7. 公式性陈述 · PDF p.614-618 · `medium`

**中文导读：** 这是“Proof Complexity”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> As there are mn variables, the proof length is 2 mn, which is exponential in the size of the formula describing the assertion PHP m n. • A more sophisticated (“mechanical”) proof uses counting.

### T8. 理论陈述 · PDF p.614-618 · `medium`

**中文导读：** 这是“Proof Complexity”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Note that we have not ruled out the possibility that some pigeon is mapped to more than one hole—we could do so, but the principle remains valid even if we do not.

### T9. 公式性陈述 · PDF p.614-618 · `medium`

**中文导读：** 这是“Proof Complexity”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Branches of Mathematics exists an assignment of truth values to the variables that falsifies the formula.

### T10. 定理 · PDF p.614-618 · `high`

**中文导读：** 这是“Proof Complexity”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> 6 Actually, even the first two requirements are too much to expect from strong proof systems, as gödel [VI.92] famously proved in his incompleteness theorem [V.15].

### T11. 定理 · PDF p.614-618 · `high`

**中文导读：** 这是“Proof Complexity”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Basically, this machine will declare a formula T to be a theorem if evaluating T on each possible input makes T true.

### T12. 公式性陈述 · PDF p.614-618 · `medium`

**中文导读：** 这是“Proof Complexity”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> A bit more formally, for any formula T in n variables, M TT (π, T) = 1 if and only if π is a list of all binary strings of length n, and for each such string σ we have T(σ) = 1.

### T13. 定理 · PDF p.614-618 · `high`

**中文导读：** 这是“Proof Complexity”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Here, efficiency of the verification procedure refers to its running time measured in terms of the total length of the alleged theorem and proof.

### T14. 定理 · PDF p.614-618 · `high`

**中文导读：** 这是“Proof Complexity”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> In contrast, in sections 3.2 and 6.3, we consider the running time as a function of the length of the alleged theorem (or, alternatively, allow only proofs of a priori bounded length).

### T15. 定理 · PDF p.614-618 · `high`

**中文导读：** 这是“Proof Complexity”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> In agreement with standard formalisms (see below), the proof is seen as coming before the theorem.

### T16. 公式性陈述 · PDF p.614-618 · `medium`

**中文导读：** 这是“Proof Complexity”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> The point, of course, is that for typical interesting formulas such as the pigeonhole principle, whose size depends polynomially on the number of variables, the input length is extremely long, since the proof π has length exponential in the length of the formula.

### T17. 定理 · PDF p.614-618 · `high`

**中文导读：** 这是“Proof Complexity”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> The following theorem provides a basic connection between this question and computational complexity, and in particular with the major question of section 3.4.

### T18. 公式性陈述 · PDF p.614-618 · `medium`

**中文导读：** 这是“Proof Complexity”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> It follows quite easily from the NP-completeness of SAT, the problem of satisfying propositional formulas (and the fact that a formula is satisfiable if and only if its negation is not a tautology).

### T19. 公式性陈述 · PDF p.614-618 · `medium`

**中文导读：** 这是“Proof Complexity”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Each line of the proof consists of a mathematical statement, or formula, which follows from earlier statements by means of one of these rules.

### T20. 理论陈述 · PDF p.614-618 · `medium`

**中文导读：** 这是“Proof Complexity”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> The counting-based proof of the pigeonhole principle can be carried out efficiently in the Frege system (but this is not a trivial fact), which tells us that L Frege (PHP n + 1) is polynomial in n.

### T21. 定理 · PDF p.614-618 · `high`

**中文导读：** 这是“Proof Complexity”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Its importance stems from its use by most propositional (as well as first-order) automated theorem provers.

### T22. 理论陈述 · PDF p.614-618 · `medium`

**中文导读：** 这是“Proof Complexity”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> A major result of proof complexity is that proving the pigeonhole principle is hard in the resolution system.

### T23. 公式性陈述 · PDF p.614-618 · `medium`

**中文导读：** 这是“Proof Complexity”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> First, one puts such a formula into conjunctive normal form, or CNF: that is, one expresses it as the conjunction of a collection of clauses.

### T24. 定理 · PDF p.614-618 · `high`

**中文导读：** 这是“Proof Complexity”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Branches of Mathematics A famous theorem known as hilbert’s nullstellensatz [V.17] tells us that the answer is yes.

### T25. 理论陈述 · PDF p.614-618 · `medium`

**中文导读：** 这是“Proof Complexity”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> It states that if f 1, f 2,..., f n are polynomials (with any number of variables) that have no common root, then there exist polynomials g 1,..., g n such that i g i f i ≡ 1.

### T26. 定理 · PDF p.614-618 · `high`

**中文导读：** 这是“Proof Complexity”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> For example, encoding the pigeonhole principle as a contradicting set of constant degree polynomials, we have the following theorem.


## 数学概念清单

- **propositional 公式 — propositional formula** · PDF p.615
- **tautology — tautology** · PDF p.615
- **every — every** · PDF p.615
- **first — first** · PDF p.615
- **propositional — propositional** · PDF p.615
- **证明系统 — proof system** · PDF p.615
- **证明 — proof** · PDF p.615
- **alleged 定理与的total length — total length of the alleged theorem and** · PDF p.615
- **alleged 定理的length — length of the alleged theorem** · PDF p.615
- **refutation — refutation** · PDF p.616
- **是 — are** · PDF p.616
- **fails — fails** · PDF p.616
- **存在性 — existence** · PDF p.616
- **deduction — deduction** · PDF p.616
- **rules — rules** · PDF p.616
- **Frege 系统 — Frege system** · PDF p.616
- **cut rule — cut rule** · PDF p.616
- **逻辑证明系统 — Logical Proof Systems** · PDF p.616
- **resolution — resolution** · PDF p.617
- **automated theo — automated theo-** · PDF p.617
- **rem provers — rem provers** · PDF p.617
- **resolution rule — resolution rule** · PDF p.617
- **代数证明系统 — Algebraic Proof Systems** · PDF p.617
- **conjunctive 正态 form — conjunctive normal form** · PDF p.617
- **poly — poly-** · PDF p.617
- **nomial calculus — nomial calculus** · PDF p.617
- **几何证明系统 — Geometric Proof Systems** · PDF p.617
- **combinato — combinato-** · PDF p.617
- **rial 优化 — rial optimization** · PDF p.617

## 展开的原书交叉引用

### R1. Functions (I.2 §2.2)

- **对应英文:** Functions
- **图谱节点:** `section-core-axiom-2-2-functions-2e3888a`
- **出现次数:** 1
- **证据 PDF 页:** 615
> 原文在 PDF 第 615 页显式引用“Functions（I.2 §2.2）”。

### R2. 哥德尔不完备定理 (V.15)

- **对应英文:** Gödel’s Theorem
- **图谱节点:** `result-godel`
- **出现次数:** 1
- **证据 PDF 页:** 615
> 原文在 PDF 第 615 页显式引用“哥德尔不完备定理（V.15）”。

### R3. 希尔伯特零点定理 (V.17)

- **对应英文:** Hilbert’s Nullstellensatz
- **图谱节点:** `result-nullstellensatz`
- **出现次数:** 1
- **证据 PDF 页:** 617
> 原文在 PDF 第 617 页显式引用“希尔伯特零点定理（V.17）”。


## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
