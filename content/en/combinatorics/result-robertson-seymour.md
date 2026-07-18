---
id: result-robertson-seymour
lang: en
name: Robertson–Seymour Theorem
name_other: Robertson–Seymour 定理
name_cn: Robertson–Seymour 定理
name_en: Robertson–Seymour Theorem
kind: theorem
kind_label: Theorem
branch: combinatorics
branch_name: Combinatorics
summary: This result entry situates Robertson–Seymour Theorem in its mathematical setting. It records whether the item is
  a theorem, conjecture, paradox, or problem, why it matters, and which concepts and fields it connects.
summary_cn: 有限图在图子式关系下构成良拟序，因此每个子式闭类由有限禁图刻画。
summary_en: This result entry situates Robertson–Seymour Theorem in its mathematical setting. It records whether the item
  is a theorem, conjecture, paradox, or problem, why it matters, and which concepts and fields it connects.
intuition: ''
objects:
- Bruce Reed
- complete bipartite
- graph
- vertices
- edges
- forbidden minors
- cycles
- complete graphs
- any
- minor
- contract
- Deleting
- path
- connected
- is
key_ideas: []
questions:
- How many objects are there?
- What is the largest structure satisfying the constraints?
- What does a typical random structure look like?
section: V.32
book_page: 725
book_page_end: 726
pdf_page: 748
pdf_page_end: 749
author: Bruce Reed
status: Proved
status_cn: 已证明
status_en: Proved
level: 3
value: 5.5
color: '#34d399'
keywords:
- Robertson–Seymour 定理
- Robertson–Seymour Theorem
- V.32
- 组合数学
- Combinatorics
- Bruce Reed
- complete bipartite
- graph
- vertices
- edges
- forbidden minors
- cycles
- complete graphs
- any
- minor
- contract
- Deleting
- path
- connected
- is
source_synopsis_en: This result entry situates Robertson–Seymour Theorem in its mathematical setting. It records whether the
  item is a theorem, conjecture, paradox, or problem, why it matters, and which concepts and fields it connects.
outline: []
parent: null
parent_article: null
content_status: deep-source-theory-card
translation_quality: curated
source_kind: null
source_sha256: 6419be2753e7066267d09fc6702832943f0af84b21481f172231322695fd65da
source_character_count: null
content_path: en/combinatorics/result-robertson-seymour.md
relations:
- target: branch-combinatorics
  type: belongs_to
  label: belongs to
  note: Robertson–Seymour Theorem belongs to Combinatorics.
  directed: true
  weight: 0.55
  hidden: true
  layer: curated
- target: field-extremal-combinatorics
  type: theorem_about
  label: is the subject of a theorem or problem
  note: Robertson–Seymour Theorem is the subject of a theorem or problem Extremal and Probabilistic Combinatorics.
  directed: true
  weight: 1.25
  hidden: false
  layer: curated
- target: concept-graphs
  type: theorem_about
  label: is the subject of a theorem or problem
  note: Robertson–Seymour Theorem is the subject of a theorem or problem Graphs.
  directed: true
  weight: 1.25
  hidden: false
  layer: curated
- target: concept-matroids
  type: theorem_about
  label: is the subject of a theorem or problem
  note: Robertson–Seymour Theorem is the subject of a theorem or problem Matroids.
  directed: true
  weight: 1.25
  hidden: false
  layer: curated
math_content_version: 0.5.0
source_catalog_id: result-robertson-seymour
definition_count: 9
theory_statement_count: 12
formula_count: 0
concept_marker_count: 15
expanded_reference_count: 0
formula_confidence: {}
---

# Robertson–Seymour Theorem

> 中文：**Robertson–Seymour 定理**

## Overview

This result entry situates Robertson–Seymour Theorem in its mathematical setting. It records whether the item is a theorem, conjecture, paradox, or problem, why it matters, and which concepts and fields it connects.

## Knowledge-map coordinates

- Type: **Theorem**
- Branch: **Combinatorics**
- Source location: **V.32**
- Printed page: **725**
- PDF page: **748**
- Author: **Bruce Reed**

## Guiding questions

- How many objects are there?
- What is the largest structure satisfying the constraints?
- What does a typical random structure look like?

## Direct connections

- **belongs to** → **Combinatorics**: Robertson–Seymour Theorem belongs to Combinatorics.
- **is the subject of a theorem or problem** → **Extremal and Probabilistic Combinatorics**: Robertson–Seymour Theorem is the subject of a theorem or problem Extremal and Probabilistic Combinatorics.
- **is the subject of a theorem or problem** → **Graphs**: Robertson–Seymour Theorem is the subject of a theorem or problem Graphs.
- **is the subject of a theorem or problem** → **Matroids**: Robertson–Seymour Theorem is the subject of a theorem or problem Matroids.

## Provenance and scope

This is an original structural synopsis based on the source hierarchy, page coordinates, and explicit cross-references. It is not a reproduction or paragraph-by-paragraph translation of the book.

<!-- MATH-CONTENT:START -->

# The Robertson-Seymour Theorem：complete mathematical theory card

> 中文: **Robertson-Seymour 定理**

## Source and coverage

- **Source location:** V.32
- **Branch:** combinatorics
- **Definition statements:** 9
- **Theory statements:** 12
- **Formulae:** 0
- **Concept markers:** 15
- **Explicit references:** 0

## Rigorous definitions and definitional statements

### D1. Bruce Reed

- **Chinese term:** Bruce Reed
- **Evidence:** PDF p.748-749; confidence `medium`

The Robertson-Seymour Theorem Bruce Reed A graph G is a mathematical structure that consists of a set V(G) of vertices and a set E(G) of edges , where each edge links a pair of vertices.

### D2. complete graphs

- **Chinese term:** complete graphs
- **Evidence:** PDF p.748-749; confidence `medium`

Another family is that of complete graphs : the complete graph of order k consists of k vertices, all pairs of which are joined.

### D3. vertices

- **Chinese term:** vertices
- **Evidence:** PDF p.748-749; confidence `medium`

Deleting an edge means what one would guess: for example, if you delete an edge from a 9-cycle you will get a path with nine vertices and eight edges.

### D4. connected

- **Chinese term:** connected
- **Evidence:** PDF p.748-749; confidence `high`

It is not hard to check that a graph H is a minor of G if and only if we can find a collection of disjoint subsets of G , one for each vertex of H , with the following properties: they should be connected , which means that any two vertices in one of the subsets are joined to each other by a path in that subset, and for any pair of vertices in H that are linked by an edge in H the two corresponding subsets of G should be linked by an edge.

### D5. graph

- **Chinese term:** 图
- **Evidence:** PDF p.748-749; confidence `medium`

For example, a graph has a 3-cycle (or triangle ) as a minor if and only if it contains a cycle.

### D6. complete bipartite

- **Chinese term:** complete bipartite
- **Evidence:** PDF p.748-749; confidence `high`

One form that this theorem takes is the following statement: a graph is planar if and only if it does not have either K 5 or K 3 , 3 as a minor, where K 5 denotes the complete graph of order 5, and K 3 , 3 denotes the complete bipartite graph that consists of two sets of three vertices, with every vertex in one set joined to every vertex in the other set.

### D7. graph

- **Chinese term:** 图
- **Evidence:** PDF p.748-749; confidence `medium`

In other words, for any minor-closed class G there exist graphs G 1 , . . . , G k such that a graph G belongs to the family G if and only if G does not have any G i as a minor.

### D8. graph

- **Chinese term:** 图
- **Evidence:** PDF p.748-749; confidence `medium`

There is also a pleasant form of the theorem (which is easily seen to be equivalent) that says that the class of all graphs is “wellquasi-ordered” by the minor relation: this means that given any sequence G 1 , G 2 , . . . of graphs there must exist one that is a minor of a later one.

### D9. graph

- **Chinese term:** 图
- **Evidence:** PDF p.748-749; confidence `medium`

This means that in a certain sense that can be made precise the graph is not too far from a graph that is embeddable into the surface.


## Formulae and mathematical expressions

No formula candidate was detected in this source interval.

## Theorems, propositions, and theory statements

### T1. Theorem · PDF p.748-749 · `high`

The Robertson-Seymour Theorem Bruce Reed A graph G is a mathematical structure that consists of a set V(G) of vertices and a set E(G) of edges , where each edge links a pair of vertices.

### T2. Theorem · PDF p.748-749 · `high`

Now, there is a theorem of Kuratowski that tells us which graphs are planar.

### T3. Theorem · PDF p.748-749 · `high`

One form that this theorem takes is the following statement: a graph is planar if and only if it does not have either K 5 or K 3 , 3 as a minor, where K 5 denotes the complete graph of order 5, and K 3 , 3 denotes the complete bipartite graph that consists of two sets of three vertices, with every vertex in one set joined to every vertex in the other set.

### T4. Theorem · PDF p.748-749 · `high`

Kuratowski’s theorem tells us which graphs can be embedded into the plane.

### T5. Theorem · PDF p.748-749 · `high`

A special case of the Robertson-Seymour theorem states that the answer to this question is yes for any surface.

### T6. Theorem · PDF p.748-749 · `high`

But the theorem itself is much more general.

### T7. Theory statement · PDF p.748-749 · `medium`

It states that for any minor-closed class of graphs, there is a finite set of forbidden minors.

### T8. Theorem · PDF p.748-749 · `high`

There is also a pleasant form of the theorem (which is easily seen to be equivalent) that says that the class of all graphs is “wellquasi-ordered” by the minor relation: this means that given any sequence G 1 , G 2 , . . . of graphs there must exist one that is a minor of a later one.

### T9. Theorem · PDF p.748-749 · `high`

It turns out that testing a graph for the presence of a given minor can be done reasonably fast, so that one amazing spin-offfrom the Robertson-Seymour theorem is that for any minor-closed class there is an efficient algorithm for checking whether or not a given graph belongs to the class.

### T10. Theorem · PDF p.748-749 · `high`

The actual proof of the Robertson-Seymour theorem is enormous: it was published in a sequence of twentytwo papers.

### T11. Theorem · PDF p.748-749 · `high`

We will consider the form of the theorem mentioned above involving a sequence of graphs.

### T12. Theorem · PDF p.748-749 · `high`

By some very deep arguments, they were able to show that the family of all such graphs (the graphs that can be built up from nearly embeddable graphs, for a given surface) has a finite number of forbidden minors, thereby proving the theorem.


## Mathematical concept inventory

- **Bruce Reed — Bruce Reed** · PDF p.748
- **complete bipartite — complete bipartite** · PDF p.748
- **graph — 图** · PDF p.748
- **vertices — vertices** · PDF p.748
- **edges — edges** · PDF p.748
- **forbidden minors — forbidden minors** · PDF p.748
- **cycles — cycles** · PDF p.748
- **complete graphs — complete graphs** · PDF p.748
- **any — any** · PDF p.748
- **minor — minor** · PDF p.748
- **contract — contract** · PDF p.748
- **Deleting — Deleting** · PDF p.748
- **path — path** · PDF p.748
- **connected — connected** · PDF p.748
- **is — 是** · PDF p.749

## Expanded source cross-references

No explicit bracketed cross-reference was detected in this source interval.

## Verification boundary

Definition sentences, theory statements, and concept markers come from the PDF text layer; formulae are transcribed from math-font and geometric information. Every item retains a PDF page and confidence flag. Complex matrices, fractions, radicals, scripts, and multiline expressions should still be checked against the source PDF.

<!-- MATH-CONTENT:END -->
