---
id: section-field-computational-complexity-4-reducibility-and-np-completeness-74c409b
lang: cn
name: 归约性与 NP 完全性
name_other: Reducibility and NP-Completeness
name_cn: 归约性与 NP 完全性
name_en: Reducibility and NP-Completeness
kind: section
kind_label: 原文章节
branch: computation
branch_name: 计算、算法与数值
summary: 本节围绕“归约性与 NP 完全性”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“计算复杂性”以及计算、算法与数值知识体系中的位置。
summary_cn: 本节围绕“归约性与 NP 完全性”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“计算复杂性”以及计算、算法与数值知识体系中的位置。
summary_en: Within “Computational Complexity,” this section develops the topic's definitions, questions, examples, and conceptual
  relationships for “Reducibility and NP-Completeness.” It is indexed as part of Computation, Algorithms & Numerics and connected
  to the source hierarchy and every explicit cross-reference detected in the book.
intuition: ''
objects:
- 多项式
- time reducibility
- propositions
- satisfying assignment
- satisfi
- able
- given propositional 公式，是 it satisfiable?
- clauses
- literals
- conjunction
- disjunction
- a的given propositional 公式该 consists
- clauses 该 contain 在多数三 literals的conjunction
- each，是公式 satisfiable?
- cannot
- given planar 映射 (such 作为一
- atlas)，能够 regions be colored中的might find
- 三个colors
- 与
- such 该 no 二
- adjacent countries 具有相同 color?
- NP-complete
- 所有其他
- 整数的given sequence
- 与another 整数
- 会存在 exist 集合
- such 该
- polynomial-time
- reducible
- given 有限
key_ideas: []
questions:
- 问题是否可计算？
- 算法需要多少时间和空间？
- 近似误差是否稳定？
section: IV.20 §4
book_page: 582
book_page_end: 584
pdf_page: 605
pdf_page_end: 607
author: Oded Goldreich and Avi Wigderson
status: null
status_cn: null
status_en: null
level: 3
value: 2.45
color: '#8b5cf6'
keywords:
- 归约性与 NP 完全性
- Reducibility and NP-Completeness
- IV.20 §4
- 计算复杂性
- Computational Complexity
- 多项式
- time reducibility
- propositions
- satisfying assignment
- satisfi
- able
- given propositional 公式，是 it satisfiable?
- clauses
- literals
- conjunction
- disjunction
- a的given propositional 公式该 consists
- clauses 该 contain 在多数三 literals的conjunction
- each，是公式 satisfiable?
- cannot
- given planar 映射 (such 作为一
- atlas)，能够 regions be colored中的might find
- 三个colors
- 与
- such 该 no 二
- adjacent countries 具有相同 color?
- NP-complete
- 所有其他
- 整数的given sequence
- 与another 整数
- 会存在 exist 集合
- such 该
- polynomial-time
- reducible
- given 有限
- 会存在 exist
- '? 该是'
- edges 该 visits each vertex的能够一 find cycle
- 图 exactly once?
- given
- 会
- 具有
- prime factor
- given 二 graphs
- with
- vertices，是存在函数
- 从vertex 集合
- vertex 集合
- 是 edge
- when与only when
- 证据
- PCP
- 定理
source_synopsis_en: ''
outline: []
parent: field-computational-complexity
parent_article: field-computational-complexity
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: debe959b418333f5382a58397930fed342cb714881e7fb2883b46051e4876fd4
source_character_count: 8970
content_path: cn/computation/section-field-computational-complexity-4-reducibility-and-np-completeness-74c409b.md
relations:
- target: field-computational-complexity
  type: belongs_to
  label: 归属
  note: “归约性与 NP 完全性”是“计算复杂性”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: result-four-color
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“归约性与 NP 完全性”显式引用“四色定理（V.12）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 606
  count: 1
  evidence_en:
  - ship of S . An equivalent, and important, way of saying 3. Recall that the celebrated four-color theorem [V.12] asserts
    that this can always be done with four colors.
- target: concept-graphs
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“归约性与 NP 完全性”显式引用“图（III.34）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 606
  count: 1
  evidence_en:
  - 'Traveling salesman problem : given a finite graph [III.34] G , does there exist a Hamilton cycle ? That is, can one find
    a cycle of edges that visits each vertex of'
math_content_version: 0.5.0
source_catalog_id: section-field-computational-complexity-4-reducibility-and-np-completeness-74c409b
definition_count: 7
theory_statement_count: 11
formula_count: 6
concept_marker_count: 48
expanded_reference_count: 2
formula_confidence:
  medium: 1
  low: 1
  high: 4
---

# 归约性与 NP 完全性

> English: **Reducibility and NP-Completeness**

## 概览

本节围绕“归约性与 NP 完全性”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“计算复杂性”以及计算、算法与数值知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**计算、算法与数值**
- 原书位置：**IV.20 §4**
- 书中页码：**582**
- PDF 页码：**605**
- 作者：**Oded Goldreich and Avi Wigderson**
- 所属文章：**计算复杂性** / Computational Complexity

## 核心问题

- 问题是否可计算？
- 算法需要多少时间和空间？
- 近似误差是否稳定？

## 直接联系

- **归属** → **计算复杂性**：“归约性与 NP 完全性”是“计算复杂性”之下的原文章节节点。
- **书内交叉引用** → **四色定理**：原书在“归约性与 NP 完全性”中显式指向“四色定理”（聚合 1 次）。
- **书内交叉引用** → **图**：原书在“归约性与 NP 完全性”中显式指向“图”（聚合 1 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# Reducibility and NP-Completeness：完整数学理论卡

> English: **Reducibility and NP-Completeness**

## 来源与覆盖

- **原书位置:** IV.20 §4
- **数学分支:** computation
- **定义陈述:** 7
- **理论陈述:** 11
- **公式:** 6
- **概念标记:** 48
- **显式引用:** 2

## 严谨定义与定义性陈述

### D1. 与

- **英文术语:** and
- **证据位置:** PDF p.605-607; confidence `medium`

**中文结构化表述：** 与 的充要条件为：p is false。

**原文严谨表述：**

> The symbols “ ∨ ” and “ ∧ ” stand for OR and AND, respectively, and ¯ p (read as “NOTp ”) is the proposition that is true if and only if p is false.

### D2. Definition 2

- **英文术语:** Definition 2
- **证据位置:** PDF p.605-607; confidence `medium`

**中文结构化表述：** “”的严格含义由下列英文陈述给出。

**原文严谨表述：**

> Similarly, one can check that all the other subformulas are true, which means that the entire formula is true.

### D3. satisfying assignment

- **英文术语:** satisfying assignment
- **证据位置:** PDF p.605-607; confidence `medium`

**中文结构化表述：** “satisfying assignment”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> We call our choice of truth values for p, q, and r a satisfying assignment for the formula, and we say that the formula is satisfiable.

### D4. propositions

- **英文术语:** propositions
- **证据位置:** PDF p.605-607; confidence `medium`

**中文结构化表述：** “propositions”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> In their turn, these subformulas were disjunctions of propositions or their negations, which are called literals.

### D5. clauses 该 contain 在多数三 literals的conjunction

- **英文术语:** conjunction of clauses that contain at most three literals
- **证据位置:** PDF p.605-607; confidence `medium`

**中文结构化表述：** “clauses 该 contain 在多数三 literals的conjunction”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> (The conjunction of some formulas φ 1,..., φ k is the formula φ 1 ∧· · · ∧ φ k and their disjunction is φ 1 ∨· · · ∨ φ k.) 3SAT : given a propositional formula that consists of a conjunction of clauses that contain at most three literals each, is the formula satisfiable?

### D6. conjunction

- **英文术语:** conjunction
- **证据位置:** PDF p.605-607; confidence `medium`

**中文结构化表述：** conjunction 的充要条件为：there is a 3-coloring of the map。

**原文严谨表述：**

> Alternatively, we can allow multiple colors and finish by picking one of the assigned colors for each region.) It is not hard to see that the conjunction of all these clauses is satisfiable if and only if there is a 3-coloring of the map.

### D7. polynomial-time

- **英文术语:** polynomial-time
- **证据位置:** PDF p.605-607; confidence `high`

**中文结构化表述：** polynomial-time 的充要条件为：h(x) ∈ T 。

**原文严谨表述：**

> We say that S is polynomial-time reducible to T if there exists a polynomial-time computable function h : I → I such that x ∈ S if and only if h(x) ∈ T.


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. mathematical-expression · PDF p.605 · `medium`

$$
(p \lor q \lor r)¯ \land ( ¯p \lor q) \land (p \lor q¯ \lor r) \land ( ¯p \lor r).
$$

- **原始转写:** `(p ∨q ∨r)¯ ∧(¯p ∨q) ∧(p ∨q¯ ∨r) ∧(¯p ∨r).`
- **英文上下文:** First, here is a famous problem in NP, called SAT. Consider the logical formula Here, p, q, and r are propositions, each of which can be true or false. The symbols “∨” and “∧” stand for OR
- **转写说明:** fragment, residual prose, or long multi-line expression

### F2. mathematical-expression · PDF p.605 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
their disjunction is \phi _{1} ∨\cdot \cdot \cdot ∨\phi _{k}.) \phi ^{1} ∧\cdot \cdot \cdot ∧\phi ^{k} and
```

- **原始转写:** `their disjunction is φ1 ∨· · · ∨φk.) φ1 ∧· · · ∧φk and`
- **英文上下文:** mulas were disjunctions of propositions or their negations, which are called literals. (The conjunction of some 3SAT: given a propositional formula that consists of a conjunction of clauses that contain at most three literals
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F3. definition · PDF p.606 · `high`

$$
a_{i \in J i}= b
$$

- **原始转写:** `i∈Jai= b`
- **英文上下文:** and another integer b, does there exist a set J such that Definition (polynomial-time reducibility). Let S and T be subsets of I. We say that S is polynomial-time reducible to T if there exists a polynomial-time com-
- **转写说明:** clean mathematical typography

### F4. mathematical-expression · PDF p.606 · `high`

$$
h(x) \in T.
$$

- **原始转写:** `h(x) ∈T.`
- **英文上下文:** putable function h : I →I such that x ∈S if and only [III.34] G, does there exist a Hamilton cycle? That is, can one find a cycle of edges that visits each vertex of If S is polynomial-time reducible to T, then the fol-
- **转写说明:** clean mathematical typography

### F5. mathematical-expression · PDF p.606 · `high`

$$
h(x) \in T
$$

- **原始转写:** `h(x) ∈T`
- **英文上下文:** decide whether h(x) ∈T. Therefore, if membership of
- **转写说明:** clean mathematical typography

### F6. inequality · PDF p.607 · `high`

$$
a \le y \le b
$$

- **原始转写:** `a ⩽y ⩽b`
- **英文上下文:** prime factor y such that a ⩽y ⩽b?
- **转写说明:** clean mathematical typography


## 定理、命题与理论陈述

### T1. 公式性陈述 · PDF p.605-607 · `medium`

**中文导读：** 这是“Reducibility and NP-Completeness”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Consider the logical formula (p ∨ q ∨ r) ¯ ∧ (¯ p ∨ q) ∧ (p ∨ q ¯ ∨ r) ∧ (¯ p ∨ r). ¯ Here, p, q, and r are propositions, each of which can be true or false.

### T2. 理论陈述 · PDF p.605-607 · `medium`

**中文导读：** 这是“Reducibility and NP-Completeness”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> The symbols “ ∨ ” and “ ∧ ” stand for OR and AND, respectively, and ¯ p (read as “NOTp ”) is the proposition that is true if and only if p is false.

### T3. 公式性陈述 · PDF p.605-607 · `medium`

**中文导读：** 这是“Reducibility and NP-Completeness”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Similarly, one can check that all the other subformulas are true, which means that the entire formula is true.

### T4. 公式性陈述 · PDF p.605-607 · `medium`

**中文导读：** 这是“Reducibility and NP-Completeness”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> We call our choice of truth values for p, q, and r a satisfying assignment for the formula, and we say that the formula is satisfiable.

### T5. 公式性陈述 · PDF p.605-607 · `medium`

**中文导读：** 这是“Reducibility and NP-Completeness”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> SAT : given a propositional formula, is it satisfiable?

### T6. 公式性陈述 · PDF p.605-607 · `medium`

**中文导读：** 这是“Reducibility and NP-Completeness”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> In the example above, the formula was a conjunction of subformulas, called clauses.

### T7. 公式性陈述 · PDF p.605-607 · `medium`

**中文导读：** 这是“Reducibility and NP-Completeness”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> (The conjunction of some formulas φ 1,..., φ k is the formula φ 1 ∧· · · ∧ φ k and their disjunction is φ 1 ∨· · · ∨ φ k.) 3SAT : given a propositional formula that consists of a conjunction of clauses that contain at most three literals each, is the formula satisfiable?

### T8. 公式性陈述 · PDF p.605-607 · `medium`

**中文导读：** 这是“Reducibility and NP-Completeness”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Notice that SAT and 3SAT are in NP, since it is an easy matter to check whether a given truth assignment to the variables is a satisfying assignment for the formula.

### T9. 公式性陈述 · PDF p.605-607 · `medium`

**中文导读：** 这是“Reducibility and NP-Completeness”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> We shall need 3 n propositions, which we shall call R 1,..., R n, B 1,..., B n, and G 1,..., G n, and we would like to define a logical formula in such a way that a satisfying assignment of the formula will correspond to a 3-coloring of the graph.

### T10. 定理 · PDF p.605-607 · `high`

**中文导读：** 这是“Reducibility and NP-Completeness”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Recall that the celebrated four-color theorem [V.12] asserts that this can always be done with four colors. this is that if membership of S cannot be decided in polynomial time, then neither can membership of T.

### T11. 定理 · PDF p.605-607 · `high`

**中文导读：** 这是“Reducibility and NP-Completeness”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Famous examples include the existence of “zero-knowledge proofs,” established first for 3-coloring (see section 6.3.2), and the so-called PCP theorem, established first for 3SAT (see section 6.3.3).


## 数学概念清单

- **多项式 — polynomial-** · PDF p.605
- **time reducibility — time reducibility** · PDF p.605
- **propositions — propositions** · PDF p.605
- **satisfying assignment — satisfying assignment** · PDF p.605
- **satisfi — satisfi-** · PDF p.605
- **able — able** · PDF p.605
- **given propositional 公式，是 it satisfiable? — given a propositional formula, is it satisfiable?** · PDF p.605
- **clauses — clauses** · PDF p.605
- **literals — literals** · PDF p.605
- **conjunction — conjunction** · PDF p.605
- **disjunction — disjunction** · PDF p.605
- **a的given propositional 公式该 consists — given a propositional formula that consists of a** · PDF p.605
- **clauses 该 contain 在多数三 literals的conjunction — conjunction of clauses that contain at most three literals** · PDF p.605
- **each，是公式 satisfiable? — each, is the formula satisfiable?** · PDF p.605
- **cannot — cannot** · PDF p.606
- **given planar 映射 (such 作为一 — given a planar map (such as one** · PDF p.606
- **atlas)，能够 regions be colored中的might find — might find in an atlas), can its regions be colored with** · PDF p.606
- **三个colors — three colors** · PDF p.606
- **与 — and** · PDF p.606
- **such 该 no 二 — such that no two** · PDF p.606
- **adjacent countries 具有相同 color? — adjacent countries have the same color?** · PDF p.606
- **NP-complete — NP-complete** · PDF p.606
- **所有其他 — all other** · PDF p.606
- **整数的given sequence — given a sequence of integers** · PDF p.606
- **与another 整数 — and another integer** · PDF p.606
- **会存在 exist 集合 — does there exist a set** · PDF p.606
- **such 该 — such that** · PDF p.606
- **polynomial-time — polynomial-time** · PDF p.606
- **reducible — reducible** · PDF p.606
- **given 有限 — given a finite** · PDF p.606
- **会存在 exist — does there exist a** · PDF p.606
- **? 该是 —? That is** · PDF p.606
- **edges 该 visits each vertex的能够一 find cycle — can one find a cycle of edges that visits each vertex of** · PDF p.606
- **图 exactly once? — the graph exactly once?** · PDF p.606
- **given — given** · PDF p.607
- **会 — does** · PDF p.607
- **具有 — have a** · PDF p.607
- **prime factor — prime factor** · PDF p.607
- **given 二 graphs — given two graphs** · PDF p.607
- **with — with** · PDF p.607
- **vertices，是存在函数 — vertices, is there a function** · PDF p.607
- **从vertex 集合 — from the vertex set of** · PDF p.607
- **vertex 集合 — to the vertex set of** · PDF p.607
- **是 edge — is an edge of** · PDF p.607
- **when与only when — when, and only when** · PDF p.607
- **证据 — evidence** · PDF p.607
- **PCP — PCP** · PDF p.607
- **定理 — theorem** · PDF p.607

## 展开的原书交叉引用

### R1. 图 (III.34)

- **对应英文:** Graphs
- **图谱节点:** `concept-graphs`
- **出现次数:** 1
- **证据 PDF 页:** 606
> 原文在 PDF 第 606 页显式引用“图（III.34）”。

### R2. 四色定理 (V.12)

- **对应英文:** The Four-Color Theorem
- **图谱节点:** `result-four-color`
- **出现次数:** 1
- **证据 PDF 页:** 606
> 原文在 PDF 第 606 页显式引用“四色定理（V.12）”。


## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
