---
id: section-field-extremal-combinatorics-2-1-extremal-graph-theory-0aa8b7f
lang: cn
name: 极值图论
name_other: Extremal Graph Theory
name_cn: 极值图论
name_en: Extremal Graph Theory
kind: section
kind_label: 原文章节
branch: combinatorics
branch_name: 组合数学
summary: 本节围绕“极值图论”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“极值与概率组合”以及组合数学知识体系中的位置。
summary_cn: 本节围绕“极值图论”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“极值与概率组合”以及组合数学知识体系中的位置。
summary_en: Within “Extremal and Probabilistic Combinatorics,” this section develops the topic's definitions, questions, examples,
  and conceptual relationships for “Extremal Graph Theory.” It is indexed as part of Combinatorics and connected to the source
  hierarchy and every explicit cross-reference detected in the book.
intuition: ''
objects:
- vertices
- edges
- vertex 集合
- edge 集合
- adjacent
- degree
- path
- cycle
- connected
- complete 图
- subgraph
- clique
- clique 数
- independent 集合
- 'no'
- independence
- 数
- extremal
- 图
- 图 Coloring
- planar
- proper
- schedule
- valid
- chromatic 数
- colorable
- chromatic index
- bipartite
- greedily
- Excluded Subgraphs
key_ideas: []
questions:
- 对象有多少个？
- 满足约束的最大结构是什么？
- 随机结构通常长什么样？
section: IV.19 §2.1
book_page: 564
book_page_end: 567
pdf_page: 587
pdf_page_end: 590
author: Noga Alon and Michael Krivelevich
status: null
status_cn: null
status_en: null
level: 4
value: 1.9200000000000002
color: '#34d399'
keywords:
- 极值图论
- Extremal Graph Theory
- IV.19 §2.1
- 极值与概率组合
- Extremal and Probabilistic Combinatorics
- vertices
- edges
- vertex 集合
- edge 集合
- adjacent
- degree
- path
- cycle
- connected
- complete 图
- subgraph
- clique
- clique 数
- independent 集合
- 'no'
- independence
- 数
- extremal
- 图
- 图 Coloring
- planar
- proper
- schedule
- valid
- chromatic 数
- colorable
- chromatic index
- bipartite
- greedily
- Excluded Subgraphs
- complete
- partite
- TuráN 图
- asymptotically
- Matchings与Cycles
- matching
- perfect
- necessary
- distinct representatives
- pigeonhole prin
- ciple
- monochromatic
- trees
- Ramsey’s 定理
- Hamilton cycle
- Hamiltonian
source_synopsis_en: ''
outline: []
parent: section-field-extremal-combinatorics-2-extremal-combinatorics-642f5b2
parent_article: field-extremal-combinatorics
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: 72cd9b093e698a0afd9cf2ac6ee80d7e5f1f79949a4c2d4c3e750f8c607f97ab
source_character_count: 18118
content_path: cn/combinatorics/section-field-extremal-combinatorics-2-1-extremal-graph-theory-0aa8b7f.md
relations:
- target: section-field-extremal-combinatorics-2-extremal-combinatorics-642f5b2
  type: belongs_to
  label: 归属
  note: “极值图论”是“极值组合学”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: field-computational-complexity
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“极值图论”显式引用“计算复杂性（IV.20）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 588
  count: 1
  evidence_en:
  - a notion discussed in computational complexity [IV.20]. Coloring is one of the most fundamental notions of
- target: concept-graphs
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“极值图论”显式引用“图（III.34）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 587
  count: 1
  evidence_en:
  - A graph [III.34] is one of the very basic combinatorial structures. It consists of a set of points, called vertices ,
- target: section-application-algorithm-design-2-two-representative-problems-7ca641a
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“极值图论”显式引用“Two Representative Problems（VII.5 §2）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 590
  count: 1
  evidence_en:
  - 'related to the well-known traveling salesman problem [VII.5 §2]: you are given a graph with positive weights assigned
    to the edges, and you must find a'
math_content_version: 0.5.0
source_catalog_id: section-field-extremal-combinatorics-2-1-extremal-graph-theory-0aa8b7f
definition_count: 21
theory_statement_count: 17
formula_count: 35
concept_marker_count: 46
expanded_reference_count: 3
formula_confidence:
  medium: 7
  high: 23
  low: 5
---

# 极值图论

> English: **Extremal Graph Theory**

## 概览

本节围绕“极值图论”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“极值与概率组合”以及组合数学知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**组合数学**
- 原书位置：**IV.19 §2.1**
- 书中页码：**564**
- PDF 页码：**587**
- 作者：**Noga Alon and Michael Krivelevich**
- 所属文章：**极值与概率组合** / Extremal and Probabilistic Combinatorics

## 核心问题

- 对象有多少个？
- 满足约束的最大结构是什么？
- 随机结构通常长什么样？

## 直接联系

- **归属** → **极值组合学**：“极值图论”是“极值组合学”之下的原文章节节点。
- **书内交叉引用** → **计算复杂性**：原书在“极值图论”中显式指向“计算复杂性”（聚合 1 次）。
- **书内交叉引用** → **图**：原书在“极值图论”中显式指向“图”（聚合 1 次）。
- **书内交叉引用** → **两个代表性问题**：原书在“极值图论”中显式指向“两个代表性问题”（聚合 1 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# Extremal Graph Theory：完整数学理论卡

> English: **Extremal Graph Theory**

## 来源与覆盖

- **原书位置:** IV.19 §2.1
- **数学分支:** combinatorics
- **定义陈述:** 21
- **理论陈述:** 17
- **公式:** 35
- **概念标记:** 46
- **显式引用:** 3

## 严谨定义与定义性陈述

### D1. vertices

- **英文术语:** vertices
- **证据位置:** PDF p.587-590; confidence `medium`

**中文结构化表述：** “vertices”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> It consists of a set of points, called vertices, some of which are linked by edges.

### D2. vertex 集合

- **英文术语:** vertex set
- **证据位置:** PDF p.587-590; confidence `medium`

**中文结构化表述：** “vertex 集合”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> More precisely, it consists of a set V, called the vertex set, and a set E, called the edge set; the elements of E (the edges) are sets of the form {u, v}, where u and v are distinct elements of V.

### D3. adjacent

- **英文术语:** adjacent
- **证据位置:** PDF p.587-590; confidence `medium`

**中文结构化表述：** “adjacent”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> If {u, v} is an edge, we say that u and v are adjacent.

### D4. vertices

- **英文术语:** vertices
- **证据位置:** PDF p.587-590; confidence `high`

**中文结构化表述：** 当满足以下条件时，称该对象为“vertices”： v 0 = v k (but all vertices v i for i < k are distinct), this is called a cycle of length k, and is usually denoted by C k 。

**原文严谨表述：**

> If v 0 = v k (but all vertices v i for i < k are distinct), this is called a cycle of length k, and is usually denoted by C k.

### D5. clique 数

- **英文术语:** clique number
- **证据位置:** PDF p.587-590; confidence `high`

**中文结构化表述：** 原文将该对象命名为“clique 数”；严格条件见英文陈述。

**原文严谨表述：**

> The maximum size of a clique in G is called the clique number of G.

### D6. connected

- **英文术语:** connected
- **证据位置:** PDF p.587-590; confidence `medium`

**中文结构化表述：** connected 的充要条件为：the corresponding countries share a common border。

**原文严谨表述：**

> The vertices of G correspond to the countries on the map, and two vertices are connected by an edge in G if and only if the corresponding countries share a common border.

### D7. 图

- **英文术语:** graphs
- **证据位置:** PDF p.587-590; confidence `medium`

**中文结构化表述：** “图”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> It is not hard to show that one can draw such a graph in such a way that no two edges cross each other: such graphs are called planar.

### D8. proper

- **英文术语:** proper
- **证据位置:** PDF p.587-590; confidence `high`

**中文结构化表述：** 原文将该对象命名为“proper”；严格条件见英文陈述。

**原文严谨表述：**

> For example, one can assign to each vertex a positive integer instead.) Such a coloring is called proper.

### D9. vertices

- **英文术语:** vertices
- **证据位置:** PDF p.587-590; confidence `medium`

**中文结构化表述：** vertices 的充要条件为：the corresponding committees share a member。

**原文严谨表述：**

> The vertices of G represent the committees, with two vertices adjacent if and only if the corresponding committees share a member.

### D10. chromatic 数

- **英文术语:** chromatic number
- **证据位置:** PDF p.587-590; confidence `high`

**中文结构化表述：** 原文将该对象命名为“chromatic 数”；严格条件见英文陈述。

**原文严谨表述：**

> The question then becomes, “What is the minimal value of k for which a valid schedule exists?” The answer is called the chromatic number of the graph G, denoted χ(G) : it is the smallest number of colors in any proper coloring of G.

### D11. vertices

- **英文术语:** vertices
- **证据位置:** PDF p.587-590; confidence `medium`

**中文结构化表述：** vertices 的充要条件为：for each color the set of vertices of that color is independent。

**原文严谨表述：**

> Notice that a coloring of a graph G is proper if and only if for each color the set of vertices of that color is independent.

### D12. independent 集合

- **英文术语:** independent set
- **证据位置:** PDF p.587-590; confidence `high`

**中文结构化表述：** 当满足以下条件时，称该对象为“independent 集合”： it admits a k -coloring, or, equivalently, if it can be partitioned into k independent sets。

**原文严谨表述：**

> A graph is called k - colorable if it admits a k -coloring, or, equivalently, if it can be partitioned into k independent sets.

### D13. colorable

- **英文术语:** colorable
- **证据位置:** PDF p.587-590; confidence `medium`

**中文结构化表述：** colorable 的充要条件为：it does not contain a cycle of odd length。

**原文严谨表述：**

> It is not hard to prove that G is 2-colorable if and only if it does not contain a cycle of odd length.

### D14. independent 集合

- **英文术语:** independent set
- **证据位置:** PDF p.587-590; confidence `medium`

**中文结构化表述：** “independent 集合”采用英文陈述中给出的记号。

**原文严谨表述：**

> First, as every color class in a proper coloring of a graph G forms an independent set, it cannot be bigger than the independence number of G, which is denoted by α(G).

### D15. proper

- **英文术语:** proper
- **证据位置:** PDF p.587-590; confidence `high`

**中文结构化表述：** “proper”按英文陈述中的等式、集合或公理条件定义。

**原文严谨表述：**

> In this case a proper coloring is defined to be one where no two edges that meet at a vertex are given the same color.

### D16. chromatic index

- **英文术语:** chromatic index
- **证据位置:** PDF p.587-590; confidence `medium`

**中文结构化表述：** “chromatic index”采用英文陈述中给出的记号。

**原文严谨表述：**

> The chromatic index of G, denoted by χ ′ (G), is the minimum k for which G admits a proper edge-coloring with k colors.

### D17. TuráN 图

- **英文术语:** Turán graph
- **证据位置:** PDF p.587-590; confidence `high`

**中文结构化表述：** 当满足以下条件时，称该对象为“TuráN 图”： n = 10 and r = 4, then we would partition into three sets of sizes 3, 3, and 4.) The graph that satisfies this condition is called the Turán graph T r - 1 (n) and the number of edges it contains is denoted by t r - 1 (n) 。

**原文严谨表述：**

> (For example, if n = 10 and r = 4, then we would partition into three sets of sizes 3, 3, and 4.) The graph that satisfies this condition is called the Turán graph T r - 1 (n) and the number of edges it contains is denoted by t r - 1 (n).

### D18. matching

- **英文术语:** matching
- **证据位置:** PDF p.587-590; confidence `high`

**中文结构化表述：** 当满足以下条件时，称该对象为“matching”： every vertex belongs to one of the edges in M 。

**原文严谨表述：**

> A matching M in G is called perfect if every vertex belongs to one of the edges in M.

### D19. vertex 集合

- **英文术语:** vertex set
- **证据位置:** PDF p.587-590; confidence `medium`

**中文结构化表述：** vertex 集合 的充要条件为：x ∈ S i 。

**原文严谨表述：**

> It is not hard to show that this assertion is equivalent to Hall’s theorem: let S be the union of the S i and define a bipartite graph with vertex sets {1, 2,..., n} and S, joining i to x if and only if x ∈ S i.

### D20. 图

- **英文术语:** graphs
- **证据位置:** PDF p.587-590; confidence `medium`

**中文结构化表述：** “图”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> Indeed, such graphs are called trees.

### D21. Hamilton cycle

- **英文术语:** Hamilton cycle
- **证据位置:** PDF p.587-590; confidence `high`

**中文结构化表述：** 原文将该对象命名为“Hamilton cycle”；严格条件见英文陈述。

**原文严谨表述：**

> A graph containing a Hamilton cycle is called Hamiltonian.


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. mathematical-expression · PDF p.587 · `medium`

$$
{u, v}
$$

- **原始转写:** `{u, v}`
- **英文上下文:** are sets of the form {u, v}, where u and v are distinct
- **转写说明:** fragment, residual prose, or long multi-line expression

### F2. definition · PDF p.587 · `high`

$$
u = v_{0}, v_{1},..., v_{k} = v, \text{where} v_{i} \text{and} v_{i + 1}
$$

- **原始转写:** `u = v0, v1,..., vk = v, where vi and vi+1`
- **英文上下文:** with graphs that have emerged as important. A path of length k from u to v in G is a sequence of distinct adjacent for all i < k. If v0 = vk (but all vertices vi for i < k are distinct), this is called a cycle of length k, and
- **转写说明:** clean mathematical typography

### F3. equation-or-identity · PDF p.587 · `high`

$$
v_{0} = v_{k}
$$

- **原始转写:** `v0 = vk`
- **英文上下文:** adjacent for all i < k. If v0 = vk (but all vertices vi for
- **转写说明:** clean mathematical typography

### F4. mathematical-expression · PDF p.587 · `medium`

$$
{1, 2,..., k}
$$

- **原始转写:** `{1, 2,..., k}`
- **英文上下文:** from V to the set {1, 2,..., k}. Let us call a schedule
- **转写说明:** fragment, residual prose, or long multi-line expression

### F5. mathematical-expression · PDF p.588 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
C_{2 n + 1} on 2n +
```

- **原始转写:** `C2n+1 on 2n +`
- **英文上下文:** Extremal and Probabilistic Combinatorics and, as shown by Brooks in 1941, those are the only tices, then easy parity arguments show that at least cases: if G is a graph of maximum degree Δ, then
- **转写说明:** expression appears truncated

### F6. equation-or-identity · PDF p.588 · `high`

$$
\chi (K_{n}) = n. \text{if} G
$$

- **原始转写:** `χ(Kn) = n. If G`
- **英文上下文:** Extremal and Probabilistic Combinatorics and, as shown by Brooks in 1941, those are the only tices, then easy parity arguments show that at least cases: if G is a graph of maximum degree Δ, then
- **转写说明:** clean mathematical typography

### F7. inequality · PDF p.588 · `high`

$$
\chi (G) \le \Delta
$$

- **原始转写:** `χ(G) ⩽Δ`
- **英文上下文:** χ(G) ⩽Δ unless G contains a clique KΔ+1, or Δ = 2
- **转写说明:** clean mathematical typography

### F8. mathematical-expression · PDF p.588 · `high`

$$
K_{\Delta + 1}
$$

- **原始转写:** `KΔ+1`
- **英文上下文:** χ(G) ⩽Δ unless G contains a clique KΔ+1, or Δ = 2
- **转写说明:** clean mathematical typography

### F9. equation-or-identity · PDF p.588 · `high`

$$
\chi (C_{2 n + 1} ) = 3.
$$

- **原始转写:** `χ(C2n+1) = 3.`
- **英文上下文:** 1 and 2, and then color the last vertex by color 3. Thus, It is also possible to color the edges of a graph, rather than the vertices. In this case a proper coloring It is not hard to prove that G is 2-colorable if and only
- **转写说明:** clean mathematical typography

### F10. mathematical-expression · PDF p.588 · `high`

$$
\chi ^{\\text{prime}}(G)
$$

- **原始转写:** `χ′(G)`
- **英文上下文:** of G, denoted by χ′(G), is the minimum k for which G
- **转写说明:** clean mathematical typography

### F11. equation-or-identity · PDF p.588 · `high`

$$
\chi ^{\\text{prime}}(G) = 2n-1.
$$

- **原始转写:** `χ′(G) = 2n-1.`
- **英文上下文:** ple, if G is the complete graph K2n, then χ′(G) = 2n-1.
- **转写说明:** clean mathematical typography

### F12. equation-or-identity · PDF p.588 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
\chi ^{′}(K_{2 n - 1} ) = 2n -
```

- **原始转写:** `χ′(K2n-1) = 2n -`
- **英文上下文:** χ′(K2n-1) = 2n -1. Since in any proper edge-coloring
- **转写说明:** expression appears truncated

### F13. inequality · PDF p.588 · `high`

$$
\chi ^{\\text{prime}}(G) \ge \Delta (G)
$$

- **原始转写:** `χ′(G) ⩾Δ(G)`
- **英文上下文:** Remarkably, this trivial lower bound of χ′(G) ⩾Δ(G)
- **转写说明:** clean mathematical typography

### F14. mathematical-expression · PDF p.588 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
\Delta (G)+
```

- **原始转写:** `Δ(G)+`
- **英文上下文:** Δ(G)+1. Thus, the chromatic index of G is much easier
- **转写说明:** expression appears truncated

### F15. mathematical-expression · PDF p.588 · `medium`

$$
|V(G)|/\alpha (G)
$$

- **原始转写:** `|V(G)|/α(G)`
- **英文上下文:** |V(G)|/α(G) colors are necessary. Secondly, if G con-
- **转写说明:** fragment, residual prose, or long multi-line expression

### F16. inequality · PDF p.588 · `high`

$$
\chi (G) \ge k
$$

- **原始转写:** `χ(G) ⩾k`
- **英文上下文:** that clique alone, and thus χ(G) ⩾k. This implies that
- **转写说明:** clean mathematical typography

### F17. inequality · PDF p.588 · `high`

$$
\chi (G) \ge \omega (G), \text{where} \omega (G)
$$

- **原始转写:** `χ(G) ⩾ω(G), where ω(G)`
- **英文上下文:** that clique alone, and thus χ(G) ⩾k. This implies that If a graph G has n vertices and contains no triangle (that is, three vertices all joined to each other) then What about upper bounds on the chromatic number?
- **转写说明:** clean mathematical typography

### F18. mathematical-expression · PDF p.588 · `high`

$$
(n + 1)/2
$$

- **原始转写:** `(n + 1)/2`
- **英文上下文:** now A and B must have nearly equal sizes (n + 1)/2
- **转写说明:** clean mathematical typography

### F19. mathematical-expression · PDF p.588 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
(n -1)/2.)
```

- **原始转写:** `(n -1)/2.)`
- **英文上下文:** now A and B must have nearly equal sizes (n + 1)/2 rithm, a color given to a vertex v is at most one more than the number of the neighbors of v preceding it in Let us look at a more general problem, where the role
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F20. definition · PDF p.588 · `high`

$$
\Delta (G) + 1 colors. Therefore \chi (G) \le \Delta (G) + 1.
$$

- **原始转写:** `Δ(G) + 1 colors. Therefore χ(G) ⩽Δ(G) + 1.`
- **英文上下文:** maximum degree of G, then the greedy algorithm uses when n ⩾m let us define ex(n, H) to be the maximum possible number of edges in a graph with n vertices This bound is tight for complete graphs and odd cycles,
- **转写说明:** clean mathematical typography

### F21. mathematical-expression · PDF p.589 · `medium`

$$
(r -1)
$$

- **原始转写:** `(r -1)`
- **英文上下文:** than r. (Why not? Because a proper (r -1)-coloring of
- **转写说明:** fragment, residual prose, or long multi-line expression

### F22. mathematical-expression · PDF p.589 · `medium`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
(r -1)-
```

- **原始转写:** `(r -1)-`
- **英文上下文:** a complete (r -1)-partite graph. A routine calculation
- **转写说明:** fragment, residual prose, or long multi-line expression

### F23. equation-or-identity · PDF p.589 · `high`

$$
r = 4,
$$

- **原始转写:** `r = 4,`
- **英文上下文:** equal as possible. (For example, if n = 10 and r = 4,
- **转写说明:** clean mathematical typography

### F24. mathematical-expression · PDF p.589 · `high`

$$
T_{r - 1} (n)
$$

- **原始转写:** `Tr-1(n)`
- **英文上下文:** Turán graph Tr-1(n) and the number of edges it con-
- **转写说明:** clean mathematical typography

### F25. inequality · PDF p.589 · `high`

$$
(n, H) \ge t_{r - 1} (n)
$$

- **原始转写:** `(n, H) ⩾tr-1(n)`
- **英文上下文:** ex(n, H) ⩾tr-1(n), which can be shown to be at least
- **转写说明:** clean mathematical typography

### F26. mathematical-expression · PDF p.589 · `medium`

$$
(1 -1/(r -1))
$$

- **原始转写:** `(1 -1/(r -1))`
- **英文上下文:** n. Turán’s contribution to this area was to give an exact solution, in 1941, for the most important case,
- **转写说明:** fragment, residual prose, or long multi-line expression

### F27. mathematical-expression · PDF p.589 · `high`

$$
(n, K_{r} )
$$

- **原始转写:** `(n, Kr)`
- **英文上下文:** proved that ex(n, Kr) is not just at least tr-1(n), but
- **转写说明:** clean mathematical typography

### F28. definition · PDF p.589 · `medium`

$$
{1, 2,..., n}
$$

- **原始转写:** `{1, 2,..., n}`
- **英文上下文:** define a bipartite graph with vertex sets {1, 2,..., n}
- **转写说明:** fragment, residual prose, or long multi-line expression

### F29. mathematical-expression · PDF p.589 · `high`

$$
x \in S_{i}
$$

- **原始转写:** `x ∈Si`
- **英文上下文:** and S, joining i to x if and only if x ∈Si. Then a match-
- **转写说明:** clean mathematical typography

### F30. mathematical-expression · PDF p.590 · `high`

$$
(g_{i}H, Hg_{j})
$$

- **原始转写:** `(giH, Hgj)`
- **英文上下文:** fect matching M. Choosing for each edge (giH, Hgj)
- **转写说明:** clean mathematical typography

### F31. equation-or-identity · PDF p.590 · `high`

$$
C_{3} = K_{3}
$$

- **原始转写:** `C3 = K3`
- **英文上下文:** n2/4 edges contains a triangle C3 = K3. One can also
- **转写说明:** clean mathematical typography

### F32. inequality · PDF p.590 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
G = (V, E) with |E| >^{1}
```

- **原始转写:** `G = (V, E) with |E| >1`
- **英文上下文:** n2/4 edges contains a triangle C3 = K3. One can also a complete graph, and the monochromatic subset he 2k(|V| -1) obtained consisted of all the edges of some complete
- **转写说明:** clean mathematical typography

### F33. mathematical-expression · PDF p.590 · `high`

$$
k(_{2}|V| -1)
$$

- **原始转写:** `2k(|V| -1)`
- **英文上下文:** a complete graph, and the monochromatic subset he prove that a graph G = (V, E) with |E| >1 obtained consisted of all the edges of some complete has a cycle of length longer than k (and this is in fact a
- **转写说明:** clean mathematical typography

### F34. inequality · PDF p.590 · `high`

$$
R(4, 4) \le 20
$$

- **原始转写:** `R(4, 4) ⩽20`
- **英文上下文:** lai, mentioned in the introduction, is that R(4, 4) ⩽20
- **转写说明:** clean mathematical typography

### F35. equation-or-identity · PDF p.590 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
R(4, 4) =
```

- **原始转写:** `R(4, 4) =`
- **英文上下文:** (in fact, R(4, 4) = 18). Actually, Ramsey’s theorem was
- **转写说明:** expression appears truncated


## 定理、命题与理论陈述

### T1. 定理 · PDF p.587-590 · `high`

**中文导读：** 这是“Extremal Graph Theory”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> In this language, the four-color theorem states that every planar graph can be properly colored with four colors.

### T2. 理论陈述 · PDF p.587-590 · `medium`

**中文导读：** 这是“Extremal Graph Theory”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> The easy characterization ends here, and no simple criterion equivalent to k -colorability is available for k ⩾ 3.

### T3. 理论陈述 · PDF p.587-590 · `medium`

**中文导读：** 这是“Extremal Graph Theory”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> This implies that χ(G) ⩾ ω(G), where ω(G) is the clique number of G.

### T4. 定理 · PDF p.587-590 · `high`

**中文导读：** 这是“Extremal Graph Theory”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> A fundamental theorem of Vizing from 1964 states that χ ′ (G) is always equal either to the maximum degree Δ (G) or to Δ (G) + 1.

### T5. 定理 · PDF p.587-590 · `high`

**中文导读：** 这是“Extremal Graph Theory”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> (A similar theorem holds when n is odd, but now A and B must have nearly equal sizes (n + 1)/ 2 and (n - 1)/ 2.) Let us look at a more general problem, where the role of the triangle is played by an arbitrary graph.

### T6. 理论陈述 · PDF p.587-590 · `medium`

**中文导读：** 这是“Extremal Graph Theory”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> A routine calculation shows that in order to maximize the number of edges, one should partition into sets that have sizes as nearly equal as possible.

### T7. 定理 · PDF p.587-590 · `high`

**中文导读：** 这是“Extremal Graph Theory”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Later, Erd˝os, Stone, and Simonovits extended Turán’s theorem by proving that the above simple lower bound for ex (n, H) is asymptotically tight for any fixed H with chromatic number at least 3.

### T8. 定理 · PDF p.587-590 · `high`

**中文导读：** 这是“Extremal Graph Theory”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> One of the best-known theorems in graph theory is Hall’s theorem, which provides a necessary and sufficient condition for the existence of a perfect matching in a bipartite graph.

### T9. 定理 · PDF p.587-590 · `high`

**中文导读：** 这是“Extremal Graph Theory”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Hall’s theorem, proved in 1935, asserts that, remarkably, this obvious necessary condition is also sufficient.

### T10. 理论陈述 · PDF p.587-590 · `medium`

**中文导读：** 这是“Extremal Graph Theory”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> More generally, if A is smaller than B, then the same condition guarantees that one can find a matching that includes every vertex in A (but leaves some vertices in B unmatched).

### T11. 定理 · PDF p.587-590 · `high`

**中文导读：** 这是“Extremal Graph Theory”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> There is a useful reformulation of Hall’s theorem in terms of set systems.

### T12. 定理 · PDF p.587-590 · `high`

**中文导读：** 这是“Extremal Graph Theory”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> It is not hard to show that this assertion is equivalent to Hall’s theorem: let S be the union of the S i and define a bipartite graph with vertex sets {1, 2,..., n} and S, joining i to x if and only if x ∈ S i.

### T13. 定理 · PDF p.587-590 · `high`

**中文导读：** 这是“Extremal Graph Theory”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Hall’s theorem can be applied to solve the problem of finding a system of representatives for the right and IV.19.

### T14. 理论陈述 · PDF p.587-590 · `medium`

**中文导读：** 这是“Extremal Graph Theory”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> There is also a necessary and sufficient condition for the existence of a perfect matching in a general (not-necessarily-bipartite) graph G.

### T15. 定理 · PDF p.587-590 · `high`

**中文导读：** 这是“Extremal Graph Theory”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> This is a theorem of Tutte, which we shall not state here.

### T16. 理论陈述 · PDF p.587-590 · `medium`

**中文导读：** 这是“Extremal Graph Theory”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> An easy exercise shows that any tree with n vertices has exactly n - 1 edges.

### T17. 定理 · PDF p.587-590 · `high`

**中文导读：** 这是“Extremal Graph Theory”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> For example, the theorem of Mantel mentioned earlier implies that a graph G with n vertices and more than n 2 / 4 edges contains a triangle C 3 = K 3.


## 数学概念清单

- **vertices — vertices** · PDF p.587
- **edges — edges** · PDF p.587
- **vertex 集合 — vertex set** · PDF p.587
- **edge 集合 — edge set** · PDF p.587
- **adjacent — adjacent** · PDF p.587
- **degree — degree** · PDF p.587
- **path — path** · PDF p.587
- **cycle — cycle** · PDF p.587
- **connected — connected** · PDF p.587
- **complete 图 — complete graph** · PDF p.587
- **subgraph — subgraph** · PDF p.587
- **clique — clique** · PDF p.587
- **clique 数 — clique number** · PDF p.587
- **independent 集合 — independent set** · PDF p.587
- **no — no** · PDF p.587
- **independence — independence** · PDF p.587
- **数 — number** · PDF p.587
- **extremal — extremal** · PDF p.587
- **图 — graphs** · PDF p.587
- **图 Coloring — Graph Coloring** · PDF p.587
- **planar — planar** · PDF p.587
- **proper — proper** · PDF p.587
- **schedule — schedule** · PDF p.587
- **valid — valid** · PDF p.587
- **chromatic 数 — chromatic number** · PDF p.587
- **colorable — colorable** · PDF p.587
- **chromatic index — chromatic index** · PDF p.588
- **bipartite — bipartite** · PDF p.588
- **greedily — greedily** · PDF p.588
- **Excluded Subgraphs — Excluded Subgraphs** · PDF p.588
- **complete — complete** · PDF p.589
- **partite — partite** · PDF p.589
- **TuráN 图 — Turán graph** · PDF p.589
- **asymptotically — asymptotically** · PDF p.589
- **Matchings与Cycles — Matchings and Cycles** · PDF p.589
- **matching — matching** · PDF p.589
- **perfect — perfect** · PDF p.589
- **necessary — necessary** · PDF p.589
- **distinct representatives — distinct representatives** · PDF p.589
- **pigeonhole prin — pigeonhole prin-** · PDF p.590
- **ciple — ciple** · PDF p.590
- **monochromatic — monochromatic** · PDF p.590
- **trees — trees** · PDF p.590
- **Ramsey’s 定理 — Ramsey’s theorem** · PDF p.590
- **Hamilton cycle — Hamilton cycle** · PDF p.590
- **Hamiltonian — Hamiltonian** · PDF p.590

## 展开的原书交叉引用

### R1. 图 (III.34)

- **对应英文:** Graphs
- **图谱节点:** `concept-graphs`
- **出现次数:** 1
- **证据 PDF 页:** 587
> 原文在 PDF 第 587 页显式引用“图（III.34）”。

### R2. 计算复杂性 (IV.20)

- **对应英文:** Computational Complexity
- **图谱节点:** `field-computational-complexity`
- **出现次数:** 1
- **证据 PDF 页:** 588
> 原文在 PDF 第 588 页显式引用“计算复杂性（IV.20）”。

### R3. Two Representative Problems (VII.5 §2)

- **对应英文:** Two Representative Problems
- **图谱节点:** `section-application-algorithm-design-2-two-representative-problems-7ca641a`
- **出现次数:** 1
- **证据 PDF 页:** 590
> 原文在 PDF 第 590 页显式引用“Two Representative Problems（VII.5 §2）”。


## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
