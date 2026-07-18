---
id: result-robertson-seymour
lang: cn
name: Robertson–Seymour 定理
name_other: Robertson–Seymour Theorem
name_cn: Robertson–Seymour 定理
name_en: Robertson–Seymour Theorem
kind: theorem
kind_label: 定理
branch: combinatorics
branch_name: 组合数学
summary: 有限图在图子式关系下构成良拟序，因此每个子式闭类由有限禁图刻画。
summary_cn: 有限图在图子式关系下构成良拟序，因此每个子式闭类由有限禁图刻画。
summary_en: This result entry situates Robertson–Seymour Theorem in its mathematical setting. It records whether the item
  is a theorem, conjecture, paradox, or problem, why it matters, and which concepts and fields it connects.
intuition: ''
objects:
- Bruce Reed
- complete bipartite
- 图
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
- 是
key_ideas: []
questions:
- 对象有多少个？
- 满足约束的最大结构是什么？
section: V.32
book_page: 725
book_page_end: 726
pdf_page: 748
pdf_page_end: 749
author: Bruce Reed
status: 已证明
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
- 图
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
- 是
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
content_path: cn/combinatorics/result-robertson-seymour.md
relations:
- target: branch-combinatorics
  type: belongs_to
  label: 归属
  note: Robertson–Seymour 定理主要属于组合数学。
  directed: true
  weight: 0.55
  hidden: true
  layer: curated
- target: field-extremal-combinatorics
  type: theorem_about
  label: 定理/问题涉及
  note: 该定理、猜想或问题直接涉及这一对象或分支。
  directed: true
  weight: 1.25
  hidden: false
  layer: curated
- target: concept-graphs
  type: theorem_about
  label: 定理/问题涉及
  note: 该定理、猜想或问题直接涉及这一对象或分支。
  directed: true
  weight: 1.25
  hidden: false
  layer: curated
- target: concept-matroids
  type: theorem_about
  label: 定理/问题涉及
  note: 该定理、猜想或问题直接涉及这一对象或分支。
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

# Robertson–Seymour 定理

> English: **Robertson–Seymour Theorem**

## 概览

有限图在图子式关系下构成良拟序，因此每个子式闭类由有限禁图刻画。

## 知识地图坐标

- 类型：**定理**
- 分支：**组合数学**
- 原书位置：**V.32**
- 书中页码：**725**
- PDF 页码：**748**
- 作者：**Bruce Reed**

## 核心问题

- 对象有多少个？
- 满足约束的最大结构是什么？

## 直接联系

- **归属** → **组合数学**：Robertson–Seymour 定理主要属于组合数学。
- **定理/问题涉及** → **极值与概率组合**：该定理、猜想或问题直接涉及这一对象或分支。
- **定理/问题涉及** → **图**：该定理、猜想或问题直接涉及这一对象或分支。
- **定理/问题涉及** → **拟阵**：该定理、猜想或问题直接涉及这一对象或分支。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# Robertson-Seymour 定理：完整数学理论卡

> English: **The Robertson-Seymour Theorem**

## 来源与覆盖

- **原书位置:** V.32
- **数学分支:** combinatorics
- **定义陈述:** 9
- **理论陈述:** 12
- **公式:** 0
- **概念标记:** 15
- **显式引用:** 0

## 严谨定义与定义性陈述

### D1. Bruce Reed

- **英文术语:** Bruce Reed
- **证据位置:** PDF p.748-749; confidence `medium`

**中文结构化表述：** “Bruce Reed”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> The Robertson-Seymour Theorem Bruce Reed A graph G is a mathematical structure that consists of a set V(G) of vertices and a set E(G) of edges , where each edge links a pair of vertices.

### D2. complete graphs

- **英文术语:** complete graphs
- **证据位置:** PDF p.748-749; confidence `medium`

**中文结构化表述：** “complete graphs”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> Another family is that of complete graphs : the complete graph of order k consists of k vertices, all pairs of which are joined.

### D3. vertices

- **英文术语:** vertices
- **证据位置:** PDF p.748-749; confidence `medium`

**中文结构化表述：** “vertices”的严格含义由下列英文陈述给出。

**原文严谨表述：**

> Deleting an edge means what one would guess: for example, if you delete an edge from a 9-cycle you will get a path with nine vertices and eight edges.

### D4. connected

- **英文术语:** connected
- **证据位置:** PDF p.748-749; confidence `high`

**中文结构化表述：** connected 的充要条件为：we can find a collection of disjoint subsets of G , one for each vertex of H , with the following properties: they should be connected , which means that any two vertices in one of the subsets are joined to each other by a path in that subset, and for any pair of vertices in H that are linked by an edge in H the two corresponding subsets of G should be linked by an edge。

**原文严谨表述：**

> It is not hard to check that a graph H is a minor of G if and only if we can find a collection of disjoint subsets of G , one for each vertex of H , with the following properties: they should be connected , which means that any two vertices in one of the subsets are joined to each other by a path in that subset, and for any pair of vertices in H that are linked by an edge in H the two corresponding subsets of G should be linked by an edge.

### D5. 图

- **英文术语:** graph
- **证据位置:** PDF p.748-749; confidence `medium`

**中文结构化表述：** 图 的充要条件为：it contains a cycle。

**原文严谨表述：**

> For example, a graph has a 3-cycle (or triangle ) as a minor if and only if it contains a cycle.

### D6. complete bipartite

- **英文术语:** complete bipartite
- **证据位置:** PDF p.748-749; confidence `high`

**中文结构化表述：** complete bipartite 的充要条件为：it does not have either K 5 or K 3 , 3 as a minor, where K 5 denotes the complete graph of order 5, and K 3 , 3 denotes the complete bipartite graph that consists of two sets of three vertices, with every vertex in one set joined to every vertex in the other set。

**原文严谨表述：**

> One form that this theorem takes is the following statement: a graph is planar if and only if it does not have either K 5 or K 3 , 3 as a minor, where K 5 denotes the complete graph of order 5, and K 3 , 3 denotes the complete bipartite graph that consists of two sets of three vertices, with every vertex in one set joined to every vertex in the other set.

### D7. 图

- **英文术语:** graph
- **证据位置:** PDF p.748-749; confidence `medium`

**中文结构化表述：** 图 的充要条件为：G does not have any G i as a minor。

**原文严谨表述：**

> In other words, for any minor-closed class G there exist graphs G 1 , . . . , G k such that a graph G belongs to the family G if and only if G does not have any G i as a minor.

### D8. 图

- **英文术语:** graph
- **证据位置:** PDF p.748-749; confidence `medium`

**中文结构化表述：** “图”的严格含义由下列英文陈述给出。

**原文严谨表述：**

> There is also a pleasant form of the theorem (which is easily seen to be equivalent) that says that the class of all graphs is “wellquasi-ordered” by the minor relation: this means that given any sequence G 1 , G 2 , . . . of graphs there must exist one that is a minor of a later one.

### D9. 图

- **英文术语:** graph
- **证据位置:** PDF p.748-749; confidence `medium`

**中文结构化表述：** “图”的严格含义由下列英文陈述给出。

**原文严谨表述：**

> This means that in a certain sense that can be made precise the graph is not too far from a graph that is embeddable into the surface.


## 完整公式与数学表达式

本条目未检测到可稳定转写的公式。

## 定理、命题与理论陈述

### T1. 定理 · PDF p.748-749 · `high`

**中文导读：** 这是“Robertson-Seymour 定理”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> The Robertson-Seymour Theorem Bruce Reed A graph G is a mathematical structure that consists of a set V(G) of vertices and a set E(G) of edges , where each edge links a pair of vertices.

### T2. 定理 · PDF p.748-749 · `high`

**中文导读：** 这是“Robertson-Seymour 定理”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Now, there is a theorem of Kuratowski that tells us which graphs are planar.

### T3. 定理 · PDF p.748-749 · `high`

**中文导读：** 这是“Robertson-Seymour 定理”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> One form that this theorem takes is the following statement: a graph is planar if and only if it does not have either K 5 or K 3 , 3 as a minor, where K 5 denotes the complete graph of order 5, and K 3 , 3 denotes the complete bipartite graph that consists of two sets of three vertices, with every vertex in one set joined to every vertex in the other set.

### T4. 定理 · PDF p.748-749 · `high`

**中文导读：** 这是“Robertson-Seymour 定理”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Kuratowski’s theorem tells us which graphs can be embedded into the plane.

### T5. 定理 · PDF p.748-749 · `high`

**中文导读：** 这是“Robertson-Seymour 定理”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> A special case of the Robertson-Seymour theorem states that the answer to this question is yes for any surface.

### T6. 定理 · PDF p.748-749 · `high`

**中文导读：** 这是“Robertson-Seymour 定理”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> But the theorem itself is much more general.

### T7. 理论陈述 · PDF p.748-749 · `medium`

**中文导读：** 这是“Robertson-Seymour 定理”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> It states that for any minor-closed class of graphs, there is a finite set of forbidden minors.

### T8. 定理 · PDF p.748-749 · `high`

**中文导读：** 这是“Robertson-Seymour 定理”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> There is also a pleasant form of the theorem (which is easily seen to be equivalent) that says that the class of all graphs is “wellquasi-ordered” by the minor relation: this means that given any sequence G 1 , G 2 , . . . of graphs there must exist one that is a minor of a later one.

### T9. 定理 · PDF p.748-749 · `high`

**中文导读：** 这是“Robertson-Seymour 定理”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> It turns out that testing a graph for the presence of a given minor can be done reasonably fast, so that one amazing spin-offfrom the Robertson-Seymour theorem is that for any minor-closed class there is an efficient algorithm for checking whether or not a given graph belongs to the class.

### T10. 定理 · PDF p.748-749 · `high`

**中文导读：** 这是“Robertson-Seymour 定理”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> The actual proof of the Robertson-Seymour theorem is enormous: it was published in a sequence of twentytwo papers.

### T11. 定理 · PDF p.748-749 · `high`

**中文导读：** 这是“Robertson-Seymour 定理”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> We will consider the form of the theorem mentioned above involving a sequence of graphs.

### T12. 定理 · PDF p.748-749 · `high`

**中文导读：** 这是“Robertson-Seymour 定理”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> By some very deep arguments, they were able to show that the family of all such graphs (the graphs that can be built up from nearly embeddable graphs, for a given surface) has a finite number of forbidden minors, thereby proving the theorem.


## 数学概念清单

- **Bruce Reed — Bruce Reed** · PDF p.748
- **complete bipartite — complete bipartite** · PDF p.748
- **图 — graph** · PDF p.748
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
- **是 — is** · PDF p.749

## 展开的原书交叉引用

本条目没有检测到显式方括号交叉引用。

## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
