---
id: section-field-computational-complexity-4-reducibility-and-np-completeness-74c409b
lang: en
name: Reducibility and NP-Completeness
name_other: 归约性与 NP 完全性
name_cn: 归约性与 NP 完全性
name_en: Reducibility and NP-Completeness
kind: section
kind_label: Source section
branch: computation
branch_name: Computation, Algorithms & Numerics
summary: Within “Computational Complexity,” this section develops the topic's definitions, questions, examples, and conceptual
  relationships for “Reducibility and NP-Completeness.” It is indexed as part of Computation, Algorithms & Numerics and connected
  to the source hierarchy and every explicit cross-reference detected in the book.
summary_cn: 本节围绕“归约性与 NP 完全性”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“计算复杂性”以及计算、算法与数值知识体系中的位置。
summary_en: Within “Computational Complexity,” this section develops the topic's definitions, questions, examples, and conceptual
  relationships for “Reducibility and NP-Completeness.” It is indexed as part of Computation, Algorithms & Numerics and connected
  to the source hierarchy and every explicit cross-reference detected in the book.
intuition: ''
objects:
- polynomialtime reducibility
- propositions
- satisfying assignment
- satisfiable
- given a propositional formula, is it satisfiable?
- clauses
- literals
- conjunction
- disjunction
- given a propositional formula that consists of a
- conjunction of clauses that contain at most three literals
- each, is the formula satisfiable?
- cannot
- given a planar map (such as one
- might find in an atlas), can its regions be colored with
- three colors
- and
- such that no two
- adjacent countries have the same color?
- NP-complete
- all other
- given a sequence of integers
- and another integer
- does there exist a set
- such that
- polynomial-time
- reducible
- given a finite
key_ideas: []
questions:
- Is the problem computable?
- How much time and memory does an algorithm require?
- Is the approximation error stable?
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
- polynomialtime reducibility
- propositions
- satisfying assignment
- satisfiable
- given a propositional formula, is it satisfiable?
- clauses
- literals
- conjunction
- disjunction
- given a propositional formula that consists of a
- conjunction of clauses that contain at most three literals
- each, is the formula satisfiable?
- cannot
- given a planar map (such as one
- might find in an atlas), can its regions be colored with
- three colors
- and
- such that no two
- adjacent countries have the same color?
- NP-complete
- all other
- given a sequence of integers
- and another integer
- does there exist a set
- such that
- polynomial-time
- reducible
- given a finite
- does there exist a
- '? That is'
- can one find a cycle of edges that visits each vertex of
- the graph exactly once?
- given
- does
- have a
- prime factor
- given two graphs
- with
- vertices, is there a function
- from the vertex set of
- to the vertex set of
- is an edge of
- when, and only when
- evidence
- PCP
- theorem
source_synopsis_en: ''
outline: []
parent: field-computational-complexity
parent_article: field-computational-complexity
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: debe959b418333f5382a58397930fed342cb714881e7fb2883b46051e4876fd4
source_character_count: 8970
content_path: en/computation/section-field-computational-complexity-4-reducibility-and-np-completeness-74c409b.md
relations:
- target: field-computational-complexity
  type: belongs_to
  label: belongs to
  note: Reducibility and NP-Completeness is a source-section node nested under Computational Complexity.
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: result-four-color
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Reducibility and NP-Completeness to The Four-Color Theorem (V.12); 1 occurrence(s)
    are aggregated.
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
  label: book cross-reference
  note: The source explicitly points from Reducibility and NP-Completeness to Graphs (III.34); 1 occurrence(s) are aggregated.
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

# Reducibility and NP-Completeness

> 中文：**归约性与 NP 完全性**

## Overview

Within “Computational Complexity,” this section develops the topic's definitions, questions, examples, and conceptual relationships for “Reducibility and NP-Completeness.” It is indexed as part of Computation, Algorithms & Numerics and connected to the source hierarchy and every explicit cross-reference detected in the book.

## Knowledge-map coordinates

- Type: **Source section**
- Branch: **Computation, Algorithms & Numerics**
- Source location: **IV.20 §4**
- Printed page: **582**
- PDF page: **605**
- Author: **Oded Goldreich and Avi Wigderson**
- Parent article: **Computational Complexity** / 计算复杂性

## Guiding questions

- Is the problem computable?
- How much time and memory does an algorithm require?
- Is the approximation error stable?

## Direct connections

- **belongs to** → **Computational Complexity**: Reducibility and NP-Completeness is a source-section node nested under Computational Complexity.
- **book cross-reference** → **Four-Color Theorem**: The source explicitly points from Reducibility and NP-Completeness to Four-Color Theorem (1 aggregated occurrence).
- **book cross-reference** → **Graphs**: The source explicitly points from Reducibility and NP-Completeness to Graphs (1 aggregated occurrence).

## Provenance and scope

This is an original structural synopsis based on the source hierarchy, page coordinates, and explicit cross-references. It is not a reproduction or paragraph-by-paragraph translation of the book.

<!-- MATH-CONTENT:START -->

# Reducibility and NP-Completeness: complete mathematical theory card

> 中文: **Reducibility and NP-Completeness**

## Source and coverage

- **Source location:** IV.20 §4
- **Branch:** computation
- **Definition statements:** 7
- **Theory statements:** 11
- **Formulae:** 6
- **Concept markers:** 48
- **Explicit references:** 2

## Rigorous definitions and definitional statements

### D1. and

- **Chinese term:** 与
- **Evidence:** PDF p.605-607; confidence `medium`

The symbols “ ∨ ” and “ ∧ ” stand for OR and AND, respectively, and ¯ p (read as “NOTp ”) is the proposition that is true if and only if p is false.

### D2. Definition 2

- **Chinese term:** Definition 2
- **Evidence:** PDF p.605-607; confidence `medium`

Similarly, one can check that all the other subformulas are true, which means that the entire formula is true.

### D3. satisfying assignment

- **Chinese term:** satisfying assignment
- **Evidence:** PDF p.605-607; confidence `medium`

We call our choice of truth values for p, q, and r a satisfying assignment for the formula, and we say that the formula is satisfiable.

### D4. propositions

- **Chinese term:** propositions
- **Evidence:** PDF p.605-607; confidence `medium`

In their turn, these subformulas were disjunctions of propositions or their negations, which are called literals.

### D5. conjunction of clauses that contain at most three literals

- **Chinese term:** clauses 该 contain 在多数三 literals的conjunction
- **Evidence:** PDF p.605-607; confidence `medium`

(The conjunction of some formulas φ 1,..., φ k is the formula φ 1 ∧· · · ∧ φ k and their disjunction is φ 1 ∨· · · ∨ φ k.) 3SAT : given a propositional formula that consists of a conjunction of clauses that contain at most three literals each, is the formula satisfiable?

### D6. conjunction

- **Chinese term:** conjunction
- **Evidence:** PDF p.605-607; confidence `medium`

Alternatively, we can allow multiple colors and finish by picking one of the assigned colors for each region.) It is not hard to see that the conjunction of all these clauses is satisfiable if and only if there is a 3-coloring of the map.

### D7. polynomial-time

- **Chinese term:** polynomial-time
- **Evidence:** PDF p.605-607; confidence `high`

We say that S is polynomial-time reducible to T if there exists a polynomial-time computable function h : I → I such that x ∈ S if and only if h(x) ∈ T.


## Formulae and mathematical expressions

Formulae are transcribed from the PDF math fonts, script positions, and layout into Markdown LaTeX. Each item retains its Unicode source transcription, page, and confidence; `low` and `medium` items should be checked against the source page. Formula candidates that are incomplete or contain mixed prose are retained as plain-text source fragments instead of being sent to the math renderer.

### F1. mathematical-expression · PDF p.605 · `medium`

$$
(p \lor q \lor r)¯ \land ( ¯p \lor q) \land (p \lor q¯ \lor r) \land ( ¯p \lor r).
$$

- **Source transcription:** `(p ∨q ∨r)¯ ∧(¯p ∨q) ∧(p ∨q¯ ∨r) ∧(¯p ∨r).`
- **Context:** First, here is a famous problem in NP, called SAT. Consider the logical formula Here, p, q, and r are propositions, each of which can be true or false. The symbols “∨” and “∧” stand for OR
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F2. mathematical-expression · PDF p.605 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
their disjunction is \phi _{1} ∨\cdot \cdot \cdot ∨\phi _{k}.) \phi ^{1} ∧\cdot \cdot \cdot ∧\phi ^{k} and
```

- **Source transcription:** `their disjunction is φ1 ∨· · · ∨φk.) φ1 ∧· · · ∧φk and`
- **Context:** mulas were disjunctions of propositions or their negations, which are called literals. (The conjunction of some 3SAT: given a propositional formula that consists of a conjunction of clauses that contain at most three literals
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F3. definition · PDF p.606 · `high`

$$
a_{i \in J i}= b
$$

- **Source transcription:** `i∈Jai= b`
- **Context:** and another integer b, does there exist a set J such that Definition (polynomial-time reducibility). Let S and T be subsets of I. We say that S is polynomial-time reducible to T if there exists a polynomial-time com-
- **Transcription note:** clean mathematical typography

### F4. mathematical-expression · PDF p.606 · `high`

$$
h(x) \in T.
$$

- **Source transcription:** `h(x) ∈T.`
- **Context:** putable function h : I →I such that x ∈S if and only [III.34] G, does there exist a Hamilton cycle? That is, can one find a cycle of edges that visits each vertex of If S is polynomial-time reducible to T, then the fol-
- **Transcription note:** clean mathematical typography

### F5. mathematical-expression · PDF p.606 · `high`

$$
h(x) \in T
$$

- **Source transcription:** `h(x) ∈T`
- **Context:** decide whether h(x) ∈T. Therefore, if membership of
- **Transcription note:** clean mathematical typography

### F6. inequality · PDF p.607 · `high`

$$
a \le y \le b
$$

- **Source transcription:** `a ⩽y ⩽b`
- **Context:** prime factor y such that a ⩽y ⩽b?
- **Transcription note:** clean mathematical typography


## Theorems, propositions, and theory statements

### T1. Formula / identity · PDF p.605-607 · `medium`

Consider the logical formula (p ∨ q ∨ r) ¯ ∧ (¯ p ∨ q) ∧ (p ∨ q ¯ ∨ r) ∧ (¯ p ∨ r). ¯ Here, p, q, and r are propositions, each of which can be true or false.

### T2. Theory statement · PDF p.605-607 · `medium`

The symbols “ ∨ ” and “ ∧ ” stand for OR and AND, respectively, and ¯ p (read as “NOTp ”) is the proposition that is true if and only if p is false.

### T3. Formula / identity · PDF p.605-607 · `medium`

Similarly, one can check that all the other subformulas are true, which means that the entire formula is true.

### T4. Formula / identity · PDF p.605-607 · `medium`

We call our choice of truth values for p, q, and r a satisfying assignment for the formula, and we say that the formula is satisfiable.

### T5. Formula / identity · PDF p.605-607 · `medium`

SAT : given a propositional formula, is it satisfiable?

### T6. Formula / identity · PDF p.605-607 · `medium`

In the example above, the formula was a conjunction of subformulas, called clauses.

### T7. Formula / identity · PDF p.605-607 · `medium`

(The conjunction of some formulas φ 1,..., φ k is the formula φ 1 ∧· · · ∧ φ k and their disjunction is φ 1 ∨· · · ∨ φ k.) 3SAT : given a propositional formula that consists of a conjunction of clauses that contain at most three literals each, is the formula satisfiable?

### T8. Formula / identity · PDF p.605-607 · `medium`

Notice that SAT and 3SAT are in NP, since it is an easy matter to check whether a given truth assignment to the variables is a satisfying assignment for the formula.

### T9. Formula / identity · PDF p.605-607 · `medium`

We shall need 3 n propositions, which we shall call R 1,..., R n, B 1,..., B n, and G 1,..., G n, and we would like to define a logical formula in such a way that a satisfying assignment of the formula will correspond to a 3-coloring of the graph.

### T10. Theorem · PDF p.605-607 · `high`

Recall that the celebrated four-color theorem [V.12] asserts that this can always be done with four colors. this is that if membership of S cannot be decided in polynomial time, then neither can membership of T.

### T11. Theorem · PDF p.605-607 · `high`

Famous examples include the existence of “zero-knowledge proofs,” established first for 3-coloring (see section 6.3.2), and the so-called PCP theorem, established first for 3SAT (see section 6.3.3).


## Mathematical concept inventory

- **polynomial- — 多项式** · PDF p.605
- **time reducibility — time reducibility** · PDF p.605
- **propositions — propositions** · PDF p.605
- **satisfying assignment — satisfying assignment** · PDF p.605
- **satisfi- — satisfi** · PDF p.605
- **able — able** · PDF p.605
- **given a propositional formula, is it satisfiable? — given propositional 公式，是 it satisfiable?** · PDF p.605
- **clauses — clauses** · PDF p.605
- **literals — literals** · PDF p.605
- **conjunction — conjunction** · PDF p.605
- **disjunction — disjunction** · PDF p.605
- **given a propositional formula that consists of a — a的given propositional 公式该 consists** · PDF p.605
- **conjunction of clauses that contain at most three literals — clauses 该 contain 在多数三 literals的conjunction** · PDF p.605
- **each, is the formula satisfiable? — each，是公式 satisfiable?** · PDF p.605
- **cannot — cannot** · PDF p.606
- **given a planar map (such as one — given planar 映射 (such 作为一** · PDF p.606
- **might find in an atlas), can its regions be colored with — atlas)，能够 regions be colored中的might find** · PDF p.606
- **three colors — 三个colors** · PDF p.606
- **and — 与** · PDF p.606
- **such that no two — such 该 no 二** · PDF p.606
- **adjacent countries have the same color? — adjacent countries 具有相同 color?** · PDF p.606
- **NP-complete — NP-complete** · PDF p.606
- **all other — 所有其他** · PDF p.606
- **given a sequence of integers — 整数的given sequence** · PDF p.606
- **and another integer — 与another 整数** · PDF p.606
- **does there exist a set — 会存在 exist 集合** · PDF p.606
- **such that — such 该** · PDF p.606
- **polynomial-time — polynomial-time** · PDF p.606
- **reducible — reducible** · PDF p.606
- **given a finite — given 有限** · PDF p.606
- **does there exist a — 会存在 exist** · PDF p.606
- **? That is —? 该是** · PDF p.606
- **can one find a cycle of edges that visits each vertex of — edges 该 visits each vertex的能够一 find cycle** · PDF p.606
- **the graph exactly once? — 图 exactly once?** · PDF p.606
- **given — given** · PDF p.607
- **does — 会** · PDF p.607
- **have a — 具有** · PDF p.607
- **prime factor — prime factor** · PDF p.607
- **given two graphs — given 二 graphs** · PDF p.607
- **with — with** · PDF p.607
- **vertices, is there a function — vertices，是存在函数** · PDF p.607
- **from the vertex set of — 从vertex 集合** · PDF p.607
- **to the vertex set of — vertex 集合** · PDF p.607
- **is an edge of — 是 edge** · PDF p.607
- **when, and only when — when与only when** · PDF p.607
- **evidence — 证据** · PDF p.607
- **PCP — PCP** · PDF p.607
- **theorem — 定理** · PDF p.607

## Expanded source cross-references

### R1. Graphs (III.34)

- **Chinese title:** 图
- **Graph node:** `concept-graphs`
- **Occurrences:** 1
- **Evidence PDF pages:** 606
> Traveling salesman problem : given a finite graph [III.34] G, does there exist a Hamilton cycle? That is, can one find a cycle of edges that visits each vertex of

### R2. The Four-Color Theorem (V.12)

- **Chinese title:** 四色定理
- **Graph node:** `result-four-color`
- **Occurrences:** 1
- **Evidence PDF pages:** 606
> ship of S. An equivalent, and important, way of saying 3. Recall that the celebrated four-color theorem [V.12] asserts that this can always be done with four colors.


## Verification boundary

Definition sentences, theory statements, and concept markers come from the PDF text layer; formulae are transcribed from math-font and geometric information. Every item retains a PDF page and confidence flag. Complex matrices, fractions, radicals, scripts, and multiline expressions should still be checked against the source PDF.

<!-- MATH-CONTENT:END -->
