---
id: concept-expanders
lang: cn
name: 扩展图
name_other: Expanders
name_cn: 扩展图
name_en: Expanders
kind: concept
kind_label: 数学概念
branch: combinatorics
branch_name: 组合数学
summary: 度数稀疏却具有强连通与谱扩张性质的图，在算法、编码和群论中非常重要。
summary_cn: 度数稀疏却具有强连通与谱扩张性质的图，在算法、编码和群论中非常重要。
summary_en: Expanders is presented as a central concept associated with Combinatorics. The knowledge card records its mathematical
  role, motivating questions, representative structure, and links to neighboring topics.
intuition: ''
objects:
- Avi Wigderson
- expander
- degree的regular
- 扩展图的family
- 非
- expected
- loga
- rithm
- strongly
- 显式
- 离散 cube
- adjacency matrix
- spectral 间隙
- 随机 walk
- 转变 matrix
- powers
- 幂运算
- expo
- nent
- nothing
- 0的inverse
key_ideas: []
questions:
- 对象有多少个？
- 满足约束的最大结构是什么？
section: III.24
book_page: 196
book_page_end: 199
pdf_page: 219
pdf_page_end: 222
author: Avi Wigderson
status: null
status_cn: null
status_en: null
level: 2
value: 3.2
color: '#34d399'
keywords:
- 扩展图
- Expanders
- III.24
- 组合数学
- Combinatorics
- Avi Wigderson
- expander
- degree的regular
- 扩展图的family
- 非
- expected
- loga
- rithm
- strongly
- 显式
- 离散 cube
- adjacency matrix
- spectral 间隙
- 随机 walk
- 转变 matrix
- powers
- 幂运算
- expo
- nent
- nothing
- 0的inverse
source_synopsis_en: Expanders is presented as a central concept associated with Combinatorics. The knowledge card records
  its mathematical role, motivating questions, representative structure, and links to neighboring topics.
outline:
- number: '1'
  title_en: The Basic Definition
  title_cn: 基本定义
  pdf_page: 219
  book_page: 196
- number: '2'
  title_en: The Existence of Expanders
  title_cn: 扩展图的存在性
  pdf_page: 220
  book_page: 197
- number: '3'
  title_en: Expanders and Eigenvalues
  title_cn: 扩展图与特征值
  pdf_page: 221
  book_page: 198
- number: '4'
  title_en: Applications of Expanders
  title_cn: 扩展图的应用
  pdf_page: 221
  book_page: 198
parent: null
parent_article: null
content_status: deep-source-theory-card
translation_quality: curated
source_kind: null
source_sha256: 94cf6408064f0842dd74f324accd938987272f8a0812eb2dcbeada8e682b1c68
source_character_count: null
content_path: cn/combinatorics/concept-expanders.md
relations:
- target: branch-combinatorics
  type: belongs_to
  label: 归属
  note: 扩展图在本图中主要归入组合数学。
  directed: true
  weight: 0.55
  hidden: true
  layer: curated
- target: field-extremal-combinatorics
  type: constructed_by
  label: 可由其构造
  note: 概率方法是构造和证明扩展图存在性的主要手段之一。
  directed: true
  weight: 1.0
  hidden: false
  layer: curated
- target: field-computational-complexity
  type: used_by
  label: 被使用
  note: 扩展图用于去随机化、复杂性与近似算法。
  directed: true
  weight: 1.0
  hidden: false
  layer: curated
- target: section-field-computational-complexity-2-efficiency-and-complexity-6dcd541
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“扩展图”显式引用“Efficiency and Complexity（IV.20 §2）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 220
  count: 1
  evidence_en:
  - that is polynomial in n . (See computational complexity [IV.20 §2] for a discussion of polynomial-time algorithms.) Descriptions
    of this kind are sometimes called
- target: section-article-i-3-some-fundamental-mathematical-definitions-4-3-eigenvalues-and-eigenvectors-49008f3
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“扩展图”显式引用“Eigenvalues and Eigenvectors（I.3 §4.3）”，聚合 2 次。
  directed: true
  weight: 0.48
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 221
  count: 2
  evidence_en:
  - and symmetric, and therefore has n real eigenvalues [I.3 §4.3] λ 1 , λ 2 , . . . , λ n , which we name in such a way that
    λ 1 ⩾ λ 2 ⩾ · · · ⩾ λ n . Moreover, eigenvectors
  - that λ 1 ⩾ λ 2 ⩾ · · · ⩾ λ n . Moreover, eigenvectors [I.3 §4.3] with distinct eigenvalues are orthogonal. It turns out
    that these eigenvalues encode a great deal
- target: concept-graphs
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“扩展图”显式引用“图（III.34）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 219
  count: 1
  evidence_en:
  - The Basic Definition An expander is a special sort of graph [III.34] that has remarkable properties and many applications.
    Roughly
- target: field-harmonic-analysis
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“扩展图”显式引用“调和分析（IV.11）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 220
  count: 1
  evidence_en:
  - later derived such a bound using harmonic analysis [IV.11]. Note that this family of graphs is strongly explicit.
- target: section-field-operator-algebras-4-4-k-theory-2b5f379
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“扩展图”显式引用“K -Theory（IV.15 §4.4）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 222
  count: 1
  evidence_en:
  - certain variants of the famous baum-connes conjecture [IV.15 §4.4]. And certain bipartite graphs called “lossless expanders”
    have been used to produce linear
- target: section-field-extremal-combinatorics-3-probabilistic-combinatorics-234d8d1
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“扩展图”显式引用“Probabilistic Combinatorics（IV.19 §3）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 220
  count: 1
  evidence_en:
  - This proof was an early example of the probabilistic method [IV.19 §3] in combinatorics. It is not hard to see that if
    a d -regular graph is chosen uniformly at ran-
- target: concept-probability-distributions
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“扩展图”显式引用“概率分布（III.71）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 222
  count: 1
  evidence_en:
  - Suppose that this is the case, and let p be any probability distribution [III.71] on the vertices of G . Then we can write
    p as a linear combination
- target: application-information-transmission
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“扩展图”显式引用“可靠信息传输（VII.6）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 222
  count: 1
  evidence_en:
  - codes with efficient decodings. (See reliable transmission of information [VII.6] for a description of what this means.)
- target: field-representation-theory
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“扩展图”显式引用“表示论（IV.9）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 220
  count: 1
  evidence_en:
  - proof that G m is an expander was based on representation theory [IV.9] and did not provide any specific bound on the
    expansion constant c . Gabber and Galil
- target: section-field-computational-complexity-3-the-p-versus-np-question-013dc38
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“扩展图”显式引用“The P versus NP Question（IV.20 §3）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 221
  count: 1
  evidence_en:
  - an exponentially long task. And, indeed, this problem turns out to be co-np complete [IV.20 §§3, 4]. However, we shall
    now describe a closely related property
math_content_version: 0.5.0
source_catalog_id: concept-expanders
definition_count: 11
theory_statement_count: 8
formula_count: 39
concept_marker_count: 21
expanded_reference_count: 10
formula_confidence:
  high: 26
  medium: 12
  low: 1
---

# 扩展图

> English: **Expanders**

## 概览

度数稀疏却具有强连通与谱扩张性质的图，在算法、编码和群论中非常重要。

## 知识地图坐标

- 类型：**数学概念**
- 分支：**组合数学**
- 原书位置：**III.24**
- 书中页码：**196**
- PDF 页码：**219**
- 作者：**Avi Wigderson**

## 核心问题

- 对象有多少个？
- 满足约束的最大结构是什么？

## 原文章节结构

- **1 基本定义** （PDF p.219）
- **2 扩展图的存在性** （PDF p.220）
- **3 扩展图与特征值** （PDF p.221）
- **4 扩展图的应用** （PDF p.221）

## 直接联系

- **归属** → **组合数学**：扩展图在本图中主要归入组合数学。
- **可由其构造** → **极值与概率组合**：概率方法是构造和证明扩展图存在性的主要手段之一。
- **被使用** → **计算复杂性**：扩展图用于去随机化、复杂性与近似算法。
- **书内交叉引用** → **效率与复杂性**：原书在“扩展图”中显式指向“效率与复杂性”（聚合 1 次）。
- **书内交叉引用** → **特征值与特征向量**：原书在“扩展图”中显式指向“特征值与特征向量”（聚合 2 次）。
- **书内交叉引用** → **图**：原书在“扩展图”中显式指向“图”（聚合 1 次）。
- **书内交叉引用** → **调和分析**：原书在“扩展图”中显式指向“调和分析”（聚合 1 次）。
- **书内交叉引用** → **K-理论**：原书在“扩展图”中显式指向“K-理论”（聚合 1 次）。
- **书内交叉引用** → **概率组合学**：原书在“扩展图”中显式指向“概率组合学”（聚合 1 次）。
- **书内交叉引用** → **概率分布**：原书在“扩展图”中显式指向“概率分布”（聚合 1 次）。
- **书内交叉引用** → **可靠信息传输**：原书在“扩展图”中显式指向“可靠信息传输”（聚合 1 次）。
- **书内交叉引用** → **表示论**：原书在“扩展图”中显式指向“表示论”（聚合 1 次）。
- **书内交叉引用** → **P 与 NP 问题**：原书在“扩展图”中显式指向“P 与 NP 问题”（聚合 1 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# 扩展图：完整数学理论卡

> English: **Expanders**

## 来源与覆盖

- **原书位置:** III.24
- **数学分支:** combinatorics
- **定义陈述:** 11
- **理论陈述:** 8
- **公式:** 39
- **概念标记:** 21
- **显式引用:** 10

## 严谨定义与定义性陈述

### D1. expander

- **英文术语:** -expander
- **证据位置:** PDF p.219-222; confidence `medium`

**中文结构化表述：** “expander”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> More precisely, we say that a graph with n vertices is a c -expander if for every m ⩽ 1 2 n and every set S of m vertices there are at least cm edges between S and the complement of S.

### D2. degree的regular

- **英文术语:** regular of degree
- **证据位置:** PDF p.219-222; confidence `medium`

**中文结构化表述：** “degree的regular”的严格含义由下列英文陈述给出。

**原文严谨表述：**

> We shall concentrate on the important special case where G is regular of degree d for some fixed constant d that is independent of the number n of vertices: this means that every vertex is joined to exactly d others.

### D3. 扩展图的family

- **英文术语:** family of expanders
- **证据位置:** PDF p.219-222; confidence `medium`

**中文结构化表述：** “扩展图的family”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> As this comment suggests, we are usually interested not in single graphs but in infinite families of graphs: we say that an infinite family of d -regular graphs is a family of expanders if there is a constant c > 0 such that each graph in the family is a c -expander.

### D4. strongly

- **英文术语:** strongly
- **证据位置:** PDF p.219-222; confidence `medium`

**中文结构化表述：** “strongly”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> Graphs that can be efficiently described in this way (so that listing the neighbors of a vertex takes a time that is polynomial in the logarithm of the number of vertices) are called strongly explicit.

### D5. 0的inverse

- **英文术语:** the inverse of 0
- **证据位置:** PDF p.219-222; confidence `medium`

**中文结构化表述：** “0的inverse”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> This time the vertex set is Z p, and a vertex x is connected to x + 1, x - 1, and x - 1 (where this is the inverse of x mod p, and we define the inverse of 0 to be 0).

### D6. adjacency matrix

- **英文术语:** adjacency matrix
- **证据位置:** PDF p.219-222; confidence `high`

**中文结构化表述：** “adjacency matrix”按英文陈述中的等式、集合或公理条件定义。

**原文严谨表述：**

> Given a graph G with n vertices, its adjacency matrix A is the n × n matrix where A uv is defined to be 1 if u is joined to v and 0 otherwise.

### D7. 扩展图的family

- **英文术语:** family of expanders
- **证据位置:** PDF p.219-222; confidence `medium`

**中文结构化表述：** 扩展图的family 的充要条件为：there is some constant a > 0 such that the spectral gaps d - λ 2 are at least a for every graph in the family。

**原文严谨表述：**

> From this it follows that an infinite family of d -regular graphs is a family of expanders if and only if there is some constant a > 0 such that the spectral gaps d - λ 2 are at least a for every graph in the family.

### D8. 非

- **英文术语:** not
- **证据位置:** PDF p.219-222; confidence `medium`

**中文结构化表述：** “非”采用英文陈述中给出的记号。

**原文严谨表述：**

> Another important parameter of a d -regular graph G is the largest absolute value of any eigenvalue apart from λ 1; this parameter is denoted by λ(G).

### D9. 非

- **英文术语:** not
- **证据位置:** PDF p.219-222; confidence `medium`

**中文结构化表述：** “非”的严格含义由下列英文陈述给出。

**原文严谨表述：**

> The fact that expanders are highly connected means that such a network is highly “fault tolerant,” in the sense that one cannot cut off part of the network without destroying a large number of individual communication lines.

### D10. nothing

- **英文术语:** nothing
- **证据位置:** PDF p.219-222; confidence `medium`

**中文结构化表述：** “nothing”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> However, it can be shown that nothing is lost in accuracy: again, the probability that the estimate differs from the true mean by more than ϵ is at most e - ϵ 2 k.

### D11. Definition 11

- **英文术语:** Definition 11
- **证据位置:** PDF p.219-222; confidence `medium`

**中文结构化表述：** “”的严格含义由下列英文陈述给出。

**原文严谨表述：**

> (See reliable transmission of information [VII.6] for a description of what this means.)


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. inequality · PDF p.219 · `high`

$$
m \le ^{1}
$$

- **原始转写:** `m ⩽1`
- **英文上下文:** many edges to its complement. More precisely, we say that a graph with n vertices is a c-expander if for every 2n and every set S of m vertices there are at least cm edges between S and the complement of S.
- **转写说明:** clean mathematical typography

### F2. inequality · PDF p.220 · `high`

$$
d \ge 3,
$$

- **原始转写:** `d ⩾3,`
- **英文上下文:** Pinkser, who proved that if n is large and d ⩾3,
- **转写说明:** clean mathematical typography

### F3. mathematical-expression · PDF p.220 · `medium`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
S is d|S|(n -|S|)/n
```

- **原始转写:** `S is d|S|(n -|S|)/n`
- **英文上下文:** dom, then the expected number of edges leaving a set a vertex takes a time that is polynomial in the loga- 2d)|S|. Stanrithm of the number of vertices) are called strongly
- **转写说明:** fragment, residual prose, or long multi-line expression

### F4. mathematical-expression · PDF p.220 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
d)_{2}|S|
```

- **原始转写:** `2d)|S|`
- **英文上下文:** a vertex takes a time that is polynomial in the loga- S is d|S|(n -|S|)/n, which is at least (1 rithm of the number of vertices) are called strongly dard “tail estimates” are then used to prove that, for
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F5. probability · PDF p.220 · `medium`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
c|S|
```

- **原始转写:** `c|S|`
- **英文上下文:** So with high probability all sets S have at least c|S|
- **转写说明:** fragment, residual prose, or long multi-line expression

### F6. mathematical-expression · PDF p.220 · `high`

$$
\mathbb{Z}_{m} \times \mathbb{Z}_{m}
$$

- **原始转写:** `Zm × Zm`
- **英文上下文:** for every integer m. The vertex set is Zm × Zm, where
- **转写说明:** clean mathematical typography

### F7. mathematical-expression · PDF p.220 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
(x, y -x), (x, y) (x +y are +1 (x, y) +, (x y, y) -y, (x +1 -, y)y, y), (x, y, (x, y +x + + x)1),,
```

- **原始转写:** `(x, y -x), (x, y) (x +y are +1 (x, y) +, (x y, y) -y, (x +1 -, y)y, y), (x, y, (x, y +x + + x)1),,`
- **英文上下文:** Zm is the set of all integers mod m. The neighbors of them to be handled.) description of any expander: it merely proves that (x, y -x + 1) (all operations are mod m). Margulis’s
- **转写说明:** clean mathematical typography

### F8. mathematical-expression · PDF p.220 · `high`

$$
(x, y -x + 1)
$$

- **原始转写:** `(x, y -x + 1)`
- **英文上下文:** (x, y -x + 1) (all operations are mod m). Margulis’s
- **转写说明:** clean mathematical typography

### F9. mathematical-expression · PDF p.220 · `high`

$$
x + 1, x -1,
$$

- **原始转写:** `x + 1, x -1,`
- **英文上下文:** set is Zp, and a vertex x is connected to x + 1, x -1,
- **转写说明:** clean mathematical typography

### F10. mathematical-expression · PDF p.221 · `medium`

$$
d|A| |B|/n
$$

- **原始转写:** `d|A| |B|/n`
- **英文上下文:** of edges from A to B to be about d|A| |B|/n. It can be
- **转写说明:** fragment, residual prose, or long multi-line expression

### F11. mathematical-expression · PDF p.221 · `medium`

$$
G, E(A, B)
$$

- **原始转写:** `G, E(A, B)`
- **英文上下文:** graph G, E(A, B) will differ from this expected amount
- **转写说明:** fragment, residual prose, or long multi-line expression

### F12. mathematical-expression · PDF p.221 · `medium`

$$
\lambda (G)
$$

- **原始转写:** `λ(G)`
- **英文上下文:** graph G, E(A, B) will differ from this expected amount \int |A| |B|. Therefore, if λ(G) is a small fraction of d, then between any two reasonably large
- **转写说明:** fragment, residual prose, or long multi-line expression

### F13. mathematical-expression · PDF p.221 · `medium`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
|A| |B|
```

- **原始转写:** `|A| |B|`
- **英文上下文:** \int by at most λ(G) fraction of d, then between any two reasonably large sets A and B we get roughly the number of edges that
- **转写说明:** fragment, residual prose, or long multi-line expression

### F14. mathematical-expression · PDF p.221 · `medium`

$$
d -1 -g(n)
$$

- **原始转写:** `d -1 -g(n)`
- **英文上下文:** √ always at least 2 g that tends to zero as n increases. Friedman proved that almost all d-regular graphs G with n vertices have
- **转写说明:** fragment, residual prose, or long multi-line expression

### F15. inequality · PDF p.221 · `high`

$$
\lambda _{1} \ge \lambda _{2} \ge \cdot \cdot \cdot \ge \lambda _{n}
$$

- **原始转写:** `λ1 ⩾λ2 ⩾· · · ⩾λn`
- **英文上下文:** that λ1 ⩾λ2 ⩾· · · ⩾λn. Moreover, eigenvectors
- **转写说明:** clean mathematical typography

### F16. inequality · PDF p.221 · `high`

$$
\lambda (G) \le 2 d -1 + h(n), \text{where} h(n)
$$

- **原始转写:** `λ(G) ⩽2d -1 + h(n), where h(n)`
- **英文上下文:** that almost all d-regular graphs G with n vertices have √ a typical d-regular graph comes very close to matching the best possible bound for λ(G). The proof was
- **转写说明:** clean mathematical typography

### F17. mathematical-expression · PDF p.221 · `medium`

$$
d -1.
$$

- **原始转写:** `d -1.`
- **英文上下文:** structed, for each d such that d -1 is a prime power, a √ family of d-regular graphs G with λ(G) = 2 Applications of Expanders
- **转写说明:** fragment, residual prose, or long multi-line expression

### F18. equation-or-identity · PDF p.221 · `high`

$$
\lambda (G) = 2
$$

- **原始转写:** `λ(G) = 2`
- **英文上下文:** family of d-regular graphs G with λ(G) = 2
- **转写说明:** clean mathematical typography

### F19. mathematical-expression · PDF p.221 · `high`

$$
(d_{2} -\lambda _{2})
$$

- **原始转写:** `2(d -λ2)`
- **英文上下文:** More precisely, it can be shown that c lies between \int 2d(d -λ2). From this it follows that an infinite family of d-regular graphs is a family of
- **转写说明:** clean mathematical typography

### F20. mathematical-expression · PDF p.221 · `high`

$$
2d(d -\lambda _{2})
$$

- **原始转写:** `2d(d -λ2)`
- **英文上下文:** 2d(d -λ2). From this it follows that
- **转写说明:** clean mathematical typography

### F21. mathematical-expression · PDF p.221 · `high`

$$
d -\lambda _{2}
$$

- **原始转写:** `d -λ2`
- **英文上下文:** such that the spectral gaps d -λ2 are at least a for
- **转写说明:** clean mathematical typography

### F22. mathematical-expression · PDF p.221 · `high`

$$
v_{i - 1}
$$

- **原始转写:** `vi-1`
- **英文上下文:** sen neighbor of vi-1. Random walks on graphs can be
- **转写说明:** clean mathematical typography

### F23. probability · PDF p.221 · `high`

$$
v_{m} = v
$$

- **原始转写:** `vm = v`
- **英文上下文:** be before the probability that vm = v is approximately
- **转写说明:** clean mathematical typography

### F24. probability · PDF p.221 · `high`

$$
v_{k} = v
$$

- **原始转写:** `vk = v`
- **英文上下文:** If we let pk(v) be the probability that vk = v, then
- **转写说明:** clean mathematical typography

### F25. probability · PDF p.221 · `high`

$$
p_{k}(v)
$$

- **原始转写:** `pk(v)`
- **英文上下文:** If we let pk(v) be the probability that vk = v, then
- **转写说明:** clean mathematical typography

### F26. equation-or-identity · PDF p.221 · `high`

$$
p_{k + 1} = d^{- 1} Ap_{k}
$$

- **原始转写:** `pk+1 = d-1Apk`
- **英文上下文:** it is not hard to show that pk+1 = d-1Apk. In other
- **转写说明:** clean mathematical typography

### F27. mathematical-expression · PDF p.222 · `high`

$$
d^{- 1} \lambda _{i}
$$

- **原始转写:** `d-1λi`
- **英文上下文:** ui is an eigenvector of T with eigenvalue d-1λi. If T
- **转写说明:** clean mathematical typography

### F28. probability · PDF p.222 · `high`

$$
(d^{- 1} \lambda _{i})^{k}
$$

- **原始转写:** `(d-1λi)k`
- **英文上下文:** is applied k times, then the new distribution will be what this means.) rapidly to zero, except that it equals 1 when i = 1. III.25
- **转写说明:** clean mathematical typography

### F29. probability · PDF p.222 · `high`

$$
(d_{i}^{- 1} \lambda _{i})^{k}u_{i}. \text{if} \lambda (G)
$$

- **原始转写:** `i(d-1λi)kui. If λ(G)`
- **英文上下文:** is applied k times, then the new distribution will be what this means.) rapidly to zero, except that it equals 1 when i = 1. III.25
- **转写说明:** clean mathematical typography

### F30. equation-or-identity · PDF p.222 · `high`

$$
i = 1.
$$

- **原始转写:** `i = 1.`
- **英文上下文:** rapidly to zero, except that it equals 1 when i = 1.
- **转写说明:** clean mathematical typography

### F31. mathematical-expression · PDF p.222 · `medium`

$$
[0, 1]
$$

- **原始转写:** `[0, 1]`
- **英文上下文:** set, f is a function from V to the interval [0, 1], and
- **转写说明:** fragment, residual prose, or long multi-line expression

### F32. mathematical-expression · PDF p.222 · `medium`

$$
\times 2\times 2\times 2\times 2\times 2\times
$$

- **原始转写:** `×2×2×2×2×2×`
- **英文上下文:** equal to 2×2×2×2×2×2×2. Since repeated multipli-
- **转写说明:** fragment, residual prose, or long multi-line expression

### F33. integral · PDF p.222 · `high`

$$
k^{-}1 \int^{k}
$$

- **原始转写:** `k-1 k`
- **英文上下文:** v1, v2,..., vk of points in V and calculate the average cations of this kind occur throughout mathematics, it i=1f (vi). If k is large and the viare chosen indeis useful to have a less cumbersome notation for them,
- **转写说明:** clean mathematical typography

### F34. equation-or-identity · PDF p.222 · `high`

$$
f (v_{i = 1 i})
$$

- **原始转写:** `i=1f (vi)`
- **英文上下文:** i=1f (vi). If k is large and the viare chosen inde-
- **转写说明:** clean mathematical typography

### F35. probability · PDF p.222 · `high`

$$
.^{- ϵ 2 k}
$$

- **原始转写:** `-ϵ2k.`
- **英文上下文:** average: the probability that they differ by more than ϵ More generally, if a is any real number and m is any positive integer, then amstands for a × a × · · · × a, This idea is very simple, but actually implementing
- **转写说明:** clean mathematical typography

### F36. mathematical-expression · PDF p.222 · `medium`

$$
a \times a \times \cdot \cdot \cdot \times a,
$$

- **原始转写:** `a × a × · · · × a,`
- **英文上下文:** positive integer, then amstands for a × a × · · · × a,
- **转写说明:** fragment, residual prose, or long multi-line expression

### F37. mathematical-expression · PDF p.222 · `medium`

$$
(|V|)
$$

- **原始转写:** `(|V|)`
- **英文上下文:** above procedure needed about log(|V|) bits of ran-
- **转写说明:** fragment, residual prose, or long multi-line expression

### F38. mathematical-expression · PDF p.222 · `high`

$$
(|V|) + k
$$

- **原始转写:** `(|V|) + k`
- **英文上下文:** making log(|V|) + k log(d) bits in all. Since V is very
- **转写说明:** clean mathematical typography

### F39. mathematical-expression · PDF p.222 · `high`

$$
-ϵ^{2}k
$$

- **原始转写:** `-ϵ2k`
- **英文上下文:** more than ϵ is at most e-ϵ2k. Thus, there are no costs
- **转写说明:** clean mathematical typography


## 定理、命题与理论陈述

### T1. 理论陈述 · PDF p.219-222 · `medium`

**中文导读：** 这是“扩展图”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> However, Bollobás has defined an equivalent model for random regular graphs that allows them to be handled.) Note that this proof does not give us an explicit description of any expander: it merely proves that they exist in abundance.

### T2. 定理 · PDF p.219-222 · `high`

**中文导读：** 这是“扩展图”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> The proof that these graphs are expanders depends on a deep result in number theory, called the Selberg 3 / 16 theorem.

### T3. 理论陈述 · PDF p.219-222 · `medium`

**中文导读：** 这是“扩展图”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> More precisely, it can be shown that c lies between ∫ 2 (d - λ 2) and 2 d(d - λ 2).

### T4. 理论陈述 · PDF p.219-222 · `medium`

**中文导读：** 这是“扩展图”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> If G were random, a small calculation shows that we would expect the number E(A, B) of edges from A to B to be about d | A | | B | /n.

### T5. 理论陈述 · PDF p.219-222 · `medium`

**中文导读：** 这是“扩展图”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> It can be shown that, for any two disjoint sets in any d -regular graph G, E(A, B) will differ from this expected amount ∫ by at most λ(G) | A | | B |.

### T6. 理论陈述 · PDF p.219-222 · `medium`

**中文导读：** 这是“扩展图”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> This shows that graphs for which λ(G) is small “behave like random graphs.” It is natural to ask how small λ(G) can be in d - regular graphs.

### T7. 理论陈述 · PDF p.219-222 · `medium`

**中文导读：** 这是“扩展图”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> However, it can be shown that nothing is lost in accuracy: again, the probability that the estimate differs from the true mean by more than ϵ is at most e - ϵ 2 k.

### T8. 猜想 · PDF p.219-222 · `high`

**中文导读：** 这是“扩展图”条目中的猜想。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> For instance, they were used by Gromov to give counterexamples to certain variants of the famous baum-connes conjecture [IV.15 §4.4].


## 数学概念清单

- **Avi Wigderson — Avi Wigderson** · PDF p.219
- **expander — -expander** · PDF p.219
- **degree的regular — regular of degree** · PDF p.219
- **扩展图的family — family of expanders** · PDF p.219
- **非 — not** · PDF p.220
- **expected — expected** · PDF p.220
- **loga — loga-** · PDF p.220
- **rithm — rithm** · PDF p.220
- **strongly — strongly** · PDF p.220
- **显式 — explicit** · PDF p.220
- **离散 cube — discrete cube** · PDF p.220
- **adjacency matrix — adjacency matrix** · PDF p.221
- **spectral 间隙 — spectral gaps** · PDF p.221
- **随机 walk — random walk** · PDF p.221
- **转变 matrix — transition matrix** · PDF p.221
- **powers — powers** · PDF p.222
- **幂运算 — exponentiation** · PDF p.222
- **expo — expo-** · PDF p.222
- **nent — nent** · PDF p.222
- **nothing — nothing** · PDF p.222
- **0的inverse — the inverse of 0** · PDF p.219

## 展开的原书交叉引用

### R1. Eigenvalues and Eigenvectors (I.3 §4.3)

- **对应英文:** Eigenvalues and Eigenvectors
- **图谱节点:** `section-article-i-3-some-fundamental-mathematical-definitions-4-3-eigenvalues-and-eigenvectors-49008f3`
- **出现次数:** 2
- **证据 PDF 页:** 221
> 原文在 PDF 第 221 页显式引用“Eigenvalues and Eigenvectors（I.3 §4.3）”。

### R2. 图 (III.34)

- **对应英文:** Graphs
- **图谱节点:** `concept-graphs`
- **出现次数:** 1
- **证据 PDF 页:** 219
> 原文在 PDF 第 219 页显式引用“图（III.34）”。

### R3. 概率分布 (III.71)

- **对应英文:** Probability Distributions
- **图谱节点:** `concept-probability-distributions`
- **出现次数:** 1
- **证据 PDF 页:** 222
> 原文在 PDF 第 222 页显式引用“概率分布（III.71）”。

### R4. 调和分析 (IV.11)

- **对应英文:** Harmonic Analysis
- **图谱节点:** `field-harmonic-analysis`
- **出现次数:** 1
- **证据 PDF 页:** 220
> 原文在 PDF 第 220 页显式引用“调和分析（IV.11）”。

### R5. K -Theory (IV.15 §4.4)

- **对应英文:** K -Theory
- **图谱节点:** `section-field-operator-algebras-4-4-k-theory-2b5f379`
- **出现次数:** 1
- **证据 PDF 页:** 222
> 原文在 PDF 第 222 页显式引用“K -Theory（IV.15 §4.4）”。

### R6. Probabilistic Combinatorics (IV.19 §3)

- **对应英文:** Probabilistic Combinatorics
- **图谱节点:** `section-field-extremal-combinatorics-3-probabilistic-combinatorics-234d8d1`
- **出现次数:** 1
- **证据 PDF 页:** 220
> 原文在 PDF 第 220 页显式引用“Probabilistic Combinatorics（IV.19 §3）”。

### R7. Efficiency and Complexity (IV.20 §2)

- **对应英文:** Efficiency and Complexity
- **图谱节点:** `section-field-computational-complexity-2-efficiency-and-complexity-6dcd541`
- **出现次数:** 1
- **证据 PDF 页:** 220
> 原文在 PDF 第 220 页显式引用“Efficiency and Complexity（IV.20 §2）”。

### R8. The P versus NP Question (IV.20 §3)

- **对应英文:** The P versus NP Question
- **图谱节点:** `section-field-computational-complexity-3-the-p-versus-np-question-013dc38`
- **出现次数:** 1
- **证据 PDF 页:** 221
> 原文在 PDF 第 221 页显式引用“The P versus NP Question（IV.20 §3）”。

### R9. 表示论 (IV.9)

- **对应英文:** Representation Theory
- **图谱节点:** `field-representation-theory`
- **出现次数:** 1
- **证据 PDF 页:** 220
> 原文在 PDF 第 220 页显式引用“表示论（IV.9）”。

### R10. 可靠信息传输 (VII.6)

- **对应英文:** Reliable Transmission of Information
- **图谱节点:** `application-information-transmission`
- **出现次数:** 1
- **证据 PDF 页:** 222
> 原文在 PDF 第 222 页显式引用“可靠信息传输（VII.6）”。


## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
