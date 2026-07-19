---
id: concept-expanders
lang: en
name: Expanders
name_other: 扩展图
name_cn: 扩展图
name_en: Expanders
kind: concept
kind_label: Mathematical concept
branch: combinatorics
branch_name: Combinatorics
summary: Expanders is presented as a central concept associated with Combinatorics. The knowledge card records its mathematical
  role, motivating questions, representative structure, and links to neighboring topics.
summary_cn: 度数稀疏却具有强连通与谱扩张性质的图，在算法、编码和群论中非常重要。
summary_en: Expanders is presented as a central concept associated with Combinatorics. The knowledge card records its mathematical
  role, motivating questions, representative structure, and links to neighboring topics.
intuition: ''
objects:
- Avi Wigderson
- -expander
- regular of degree
- family of expanders
- not
- expected
- logarithm
- strongly
- explicit
- discrete cube
- adjacency matrix
- spectral gaps
- random walk
- transition matrix
- powers
- exponentiation
- exponent
- nothing
- the inverse of 0
key_ideas: []
questions:
- How many objects are there?
- What is the largest structure satisfying the constraints?
- What does a typical random structure look like?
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
- -expander
- regular of degree
- family of expanders
- not
- expected
- logarithm
- strongly
- explicit
- discrete cube
- adjacency matrix
- spectral gaps
- random walk
- transition matrix
- powers
- exponentiation
- exponent
- nothing
- the inverse of 0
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
content_path: en/combinatorics/concept-expanders.md
relations:
- target: branch-combinatorics
  type: belongs_to
  label: belongs to
  note: Expanders belongs to Combinatorics.
  directed: true
  weight: 0.55
  hidden: true
  layer: curated
- target: field-extremal-combinatorics
  type: constructed_by
  label: can be constructed from
  note: Expanders can be constructed from Extremal and Probabilistic Combinatorics.
  directed: true
  weight: 1.0
  hidden: false
  layer: curated
- target: field-computational-complexity
  type: used_by
  label: is used by
  note: Expanders is used by Computational Complexity.
  directed: true
  weight: 1.0
  hidden: false
  layer: curated
- target: section-field-computational-complexity-2-efficiency-and-complexity-6dcd541
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Expanders to Efficiency and Complexity (IV.20 §2); 1 occurrence(s) are aggregated.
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
  label: book cross-reference
  note: The source explicitly points from Expanders to Eigenvalues and Eigenvectors (I.3 §4.3); 2 occurrence(s) are aggregated.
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
  label: book cross-reference
  note: The source explicitly points from Expanders to Graphs (III.34); 1 occurrence(s) are aggregated.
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
  label: book cross-reference
  note: The source explicitly points from Expanders to Harmonic Analysis (IV.11); 1 occurrence(s) are aggregated.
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
  label: book cross-reference
  note: The source explicitly points from Expanders to K -Theory (IV.15 §4.4); 1 occurrence(s) are aggregated.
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
  label: book cross-reference
  note: The source explicitly points from Expanders to Probabilistic Combinatorics (IV.19 §3); 1 occurrence(s) are aggregated.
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
  label: book cross-reference
  note: The source explicitly points from Expanders to Probability Distributions (III.71); 1 occurrence(s) are aggregated.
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
  label: book cross-reference
  note: The source explicitly points from Expanders to Reliable Transmission of Information (VII.6); 1 occurrence(s) are aggregated.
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
  label: book cross-reference
  note: The source explicitly points from Expanders to Representation Theory (IV.9); 1 occurrence(s) are aggregated.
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
  label: book cross-reference
  note: The source explicitly points from Expanders to The P versus NP Question (IV.20 §3); 1 occurrence(s) are aggregated.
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

# Expanders

> 中文：**扩展图**

## Overview

Expanders is presented as a central concept associated with Combinatorics. The knowledge card records its mathematical role, motivating questions, representative structure, and links to neighboring topics.

## Knowledge-map coordinates

- Type: **Mathematical concept**
- Branch: **Combinatorics**
- Source location: **III.24**
- Printed page: **196**
- PDF page: **219**
- Author: **Avi Wigderson**

## Guiding questions

- How many objects are there?
- What is the largest structure satisfying the constraints?
- What does a typical random structure look like?

## Source article outline

- **1 The Basic Definition** (PDF p.219)
- **2 The Existence of Expanders** (PDF p.220)
- **3 Expanders and Eigenvalues** (PDF p.221)
- **4 Applications of Expanders** (PDF p.221)

## Direct connections

- **belongs to** → **Combinatorics**: Expanders belongs to Combinatorics.
- **can be constructed from** → **Extremal and Probabilistic Combinatorics**: Expanders can be constructed from Extremal and Probabilistic Combinatorics.
- **is used by** → **Computational Complexity**: Expanders is used by Computational Complexity.
- **book cross-reference** → **Efficiency and Complexity**: The source explicitly points from Expanders to Efficiency and Complexity (1 aggregated occurrence).
- **book cross-reference** → **Eigenvalues and Eigenvectors**: The source explicitly points from Expanders to Eigenvalues and Eigenvectors (2 aggregated occurrences).
- **book cross-reference** → **Graphs**: The source explicitly points from Expanders to Graphs (1 aggregated occurrence).
- **book cross-reference** → **Harmonic Analysis**: The source explicitly points from Expanders to Harmonic Analysis (1 aggregated occurrence).
- **book cross-reference** → **K -Theory**: The source explicitly points from Expanders to K -Theory (1 aggregated occurrence).
- **book cross-reference** → **Probabilistic Combinatorics**: The source explicitly points from Expanders to Probabilistic Combinatorics (1 aggregated occurrence).
- **book cross-reference** → **Probability Distributions**: The source explicitly points from Expanders to Probability Distributions (1 aggregated occurrence).
- **book cross-reference** → **Reliable Transmission of Information**: The source explicitly points from Expanders to Reliable Transmission of Information (1 aggregated occurrence).
- **book cross-reference** → **Representation Theory**: The source explicitly points from Expanders to Representation Theory (1 aggregated occurrence).
- **book cross-reference** → **The P versus NP Question**: The source explicitly points from Expanders to The P versus NP Question (1 aggregated occurrence).

## Provenance and scope

This is an original structural synopsis based on the source hierarchy, page coordinates, and explicit cross-references. It is not a reproduction or paragraph-by-paragraph translation of the book.

<!-- MATH-CONTENT:START -->

# Expanders: complete mathematical theory card

> 中文: **扩展图**

## Source and coverage

- **Source location:** III.24
- **Branch:** combinatorics
- **Definition statements:** 11
- **Theory statements:** 8
- **Formulae:** 39
- **Concept markers:** 21
- **Explicit references:** 10

## Rigorous definitions and definitional statements

### D1. -expander

- **Chinese term:** expander
- **Evidence:** PDF p.219-222; confidence `medium`

More precisely, we say that a graph with n vertices is a c -expander if for every m ⩽ 1 2 n and every set S of m vertices there are at least cm edges between S and the complement of S.

### D2. regular of degree

- **Chinese term:** degree的regular
- **Evidence:** PDF p.219-222; confidence `medium`

We shall concentrate on the important special case where G is regular of degree d for some fixed constant d that is independent of the number n of vertices: this means that every vertex is joined to exactly d others.

### D3. family of expanders

- **Chinese term:** 扩展图的family
- **Evidence:** PDF p.219-222; confidence `medium`

As this comment suggests, we are usually interested not in single graphs but in infinite families of graphs: we say that an infinite family of d -regular graphs is a family of expanders if there is a constant c > 0 such that each graph in the family is a c -expander.

### D4. strongly

- **Chinese term:** strongly
- **Evidence:** PDF p.219-222; confidence `medium`

Graphs that can be efficiently described in this way (so that listing the neighbors of a vertex takes a time that is polynomial in the logarithm of the number of vertices) are called strongly explicit.

### D5. the inverse of 0

- **Chinese term:** 0的inverse
- **Evidence:** PDF p.219-222; confidence `medium`

This time the vertex set is Z p, and a vertex x is connected to x + 1, x - 1, and x - 1 (where this is the inverse of x mod p, and we define the inverse of 0 to be 0).

### D6. adjacency matrix

- **Chinese term:** adjacency matrix
- **Evidence:** PDF p.219-222; confidence `high`

Given a graph G with n vertices, its adjacency matrix A is the n × n matrix where A uv is defined to be 1 if u is joined to v and 0 otherwise.

### D7. family of expanders

- **Chinese term:** 扩展图的family
- **Evidence:** PDF p.219-222; confidence `medium`

From this it follows that an infinite family of d -regular graphs is a family of expanders if and only if there is some constant a > 0 such that the spectral gaps d - λ 2 are at least a for every graph in the family.

### D8. not

- **Chinese term:** 非
- **Evidence:** PDF p.219-222; confidence `medium`

Another important parameter of a d -regular graph G is the largest absolute value of any eigenvalue apart from λ 1; this parameter is denoted by λ(G).

### D9. not

- **Chinese term:** 非
- **Evidence:** PDF p.219-222; confidence `medium`

The fact that expanders are highly connected means that such a network is highly “fault tolerant,” in the sense that one cannot cut off part of the network without destroying a large number of individual communication lines.

### D10. nothing

- **Chinese term:** nothing
- **Evidence:** PDF p.219-222; confidence `medium`

However, it can be shown that nothing is lost in accuracy: again, the probability that the estimate differs from the true mean by more than ϵ is at most e - ϵ 2 k.

### D11. Definition 11

- **Chinese term:** Definition 11
- **Evidence:** PDF p.219-222; confidence `medium`

(See reliable transmission of information [VII.6] for a description of what this means.)


## Formulae and mathematical expressions

Formulae are transcribed from the PDF math fonts, script positions, and layout into Markdown LaTeX. Each item retains its Unicode source transcription, page, and confidence; `low` and `medium` items should be checked against the source page. Formula candidates that are incomplete or contain mixed prose are retained as plain-text source fragments instead of being sent to the math renderer.

### F1. inequality · PDF p.219 · `high`

$$
m \le ^{1}
$$

- **Source transcription:** `m ⩽1`
- **Context:** many edges to its complement. More precisely, we say that a graph with n vertices is a c-expander if for every 2n and every set S of m vertices there are at least cm edges between S and the complement of S.
- **Transcription note:** clean mathematical typography

### F2. inequality · PDF p.220 · `high`

$$
d \ge 3,
$$

- **Source transcription:** `d ⩾3,`
- **Context:** Pinkser, who proved that if n is large and d ⩾3,
- **Transcription note:** clean mathematical typography

### F3. mathematical-expression · PDF p.220 · `medium`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
S is d|S|(n -|S|)/n
```

- **Source transcription:** `S is d|S|(n -|S|)/n`
- **Context:** dom, then the expected number of edges leaving a set a vertex takes a time that is polynomial in the loga- 2d)|S|. Stanrithm of the number of vertices) are called strongly
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F4. mathematical-expression · PDF p.220 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
d)_{2}|S|
```

- **Source transcription:** `2d)|S|`
- **Context:** a vertex takes a time that is polynomial in the loga- S is d|S|(n -|S|)/n, which is at least (1 rithm of the number of vertices) are called strongly dard “tail estimates” are then used to prove that, for
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F5. probability · PDF p.220 · `medium`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
c|S|
```

- **Source transcription:** `c|S|`
- **Context:** So with high probability all sets S have at least c|S|
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F6. mathematical-expression · PDF p.220 · `high`

$$
\mathbb{Z}_{m} \times \mathbb{Z}_{m}
$$

- **Source transcription:** `Zm × Zm`
- **Context:** for every integer m. The vertex set is Zm × Zm, where
- **Transcription note:** clean mathematical typography

### F7. mathematical-expression · PDF p.220 · `high`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
(x, y -x), (x, y) (x +y are +1 (x, y) +, (x y, y) -y, (x +1 -, y)y, y), (x, y, (x, y +x + + x)1),,
```

- **Source transcription:** `(x, y -x), (x, y) (x +y are +1 (x, y) +, (x y, y) -y, (x +1 -, y)y, y), (x, y, (x, y +x + + x)1),,`
- **Context:** Zm is the set of all integers mod m. The neighbors of them to be handled.) description of any expander: it merely proves that (x, y -x + 1) (all operations are mod m). Margulis’s
- **Transcription note:** clean mathematical typography

### F8. mathematical-expression · PDF p.220 · `high`

$$
(x, y -x + 1)
$$

- **Source transcription:** `(x, y -x + 1)`
- **Context:** (x, y -x + 1) (all operations are mod m). Margulis’s
- **Transcription note:** clean mathematical typography

### F9. mathematical-expression · PDF p.220 · `high`

$$
x + 1, x -1,
$$

- **Source transcription:** `x + 1, x -1,`
- **Context:** set is Zp, and a vertex x is connected to x + 1, x -1,
- **Transcription note:** clean mathematical typography

### F10. mathematical-expression · PDF p.221 · `medium`

$$
d|A| |B|/n
$$

- **Source transcription:** `d|A| |B|/n`
- **Context:** of edges from A to B to be about d|A| |B|/n. It can be
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F11. mathematical-expression · PDF p.221 · `medium`

$$
G, E(A, B)
$$

- **Source transcription:** `G, E(A, B)`
- **Context:** graph G, E(A, B) will differ from this expected amount
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F12. mathematical-expression · PDF p.221 · `medium`

$$
\lambda (G)
$$

- **Source transcription:** `λ(G)`
- **Context:** graph G, E(A, B) will differ from this expected amount \int |A| |B|. Therefore, if λ(G) is a small fraction of d, then between any two reasonably large
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F13. mathematical-expression · PDF p.221 · `medium`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
|A| |B|
```

- **Source transcription:** `|A| |B|`
- **Context:** \int by at most λ(G) fraction of d, then between any two reasonably large sets A and B we get roughly the number of edges that
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F14. mathematical-expression · PDF p.221 · `medium`

$$
d -1 -g(n)
$$

- **Source transcription:** `d -1 -g(n)`
- **Context:** √ always at least 2 g that tends to zero as n increases. Friedman proved that almost all d-regular graphs G with n vertices have
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F15. inequality · PDF p.221 · `high`

$$
\lambda _{1} \ge \lambda _{2} \ge \cdot \cdot \cdot \ge \lambda _{n}
$$

- **Source transcription:** `λ1 ⩾λ2 ⩾· · · ⩾λn`
- **Context:** that λ1 ⩾λ2 ⩾· · · ⩾λn. Moreover, eigenvectors
- **Transcription note:** clean mathematical typography

### F16. inequality · PDF p.221 · `high`

$$
\lambda (G) \le 2 d -1 + h(n), \text{where} h(n)
$$

- **Source transcription:** `λ(G) ⩽2d -1 + h(n), where h(n)`
- **Context:** that almost all d-regular graphs G with n vertices have √ a typical d-regular graph comes very close to matching the best possible bound for λ(G). The proof was
- **Transcription note:** clean mathematical typography

### F17. mathematical-expression · PDF p.221 · `medium`

$$
d -1.
$$

- **Source transcription:** `d -1.`
- **Context:** structed, for each d such that d -1 is a prime power, a √ family of d-regular graphs G with λ(G) = 2 Applications of Expanders
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F18. equation-or-identity · PDF p.221 · `high`

$$
\lambda (G) = 2
$$

- **Source transcription:** `λ(G) = 2`
- **Context:** family of d-regular graphs G with λ(G) = 2
- **Transcription note:** clean mathematical typography

### F19. mathematical-expression · PDF p.221 · `high`

$$
(d_{2} -\lambda _{2})
$$

- **Source transcription:** `2(d -λ2)`
- **Context:** More precisely, it can be shown that c lies between \int 2d(d -λ2). From this it follows that an infinite family of d-regular graphs is a family of
- **Transcription note:** clean mathematical typography

### F20. mathematical-expression · PDF p.221 · `high`

$$
2d(d -\lambda _{2})
$$

- **Source transcription:** `2d(d -λ2)`
- **Context:** 2d(d -λ2). From this it follows that
- **Transcription note:** clean mathematical typography

### F21. mathematical-expression · PDF p.221 · `high`

$$
d -\lambda _{2}
$$

- **Source transcription:** `d -λ2`
- **Context:** such that the spectral gaps d -λ2 are at least a for
- **Transcription note:** clean mathematical typography

### F22. mathematical-expression · PDF p.221 · `high`

$$
v_{i - 1}
$$

- **Source transcription:** `vi-1`
- **Context:** sen neighbor of vi-1. Random walks on graphs can be
- **Transcription note:** clean mathematical typography

### F23. probability · PDF p.221 · `high`

$$
v_{m} = v
$$

- **Source transcription:** `vm = v`
- **Context:** be before the probability that vm = v is approximately
- **Transcription note:** clean mathematical typography

### F24. probability · PDF p.221 · `high`

$$
v_{k} = v
$$

- **Source transcription:** `vk = v`
- **Context:** If we let pk(v) be the probability that vk = v, then
- **Transcription note:** clean mathematical typography

### F25. probability · PDF p.221 · `high`

$$
p_{k}(v)
$$

- **Source transcription:** `pk(v)`
- **Context:** If we let pk(v) be the probability that vk = v, then
- **Transcription note:** clean mathematical typography

### F26. equation-or-identity · PDF p.221 · `high`

$$
p_{k + 1} = d^{- 1} Ap_{k}
$$

- **Source transcription:** `pk+1 = d-1Apk`
- **Context:** it is not hard to show that pk+1 = d-1Apk. In other
- **Transcription note:** clean mathematical typography

### F27. mathematical-expression · PDF p.222 · `high`

$$
d^{- 1} \lambda _{i}
$$

- **Source transcription:** `d-1λi`
- **Context:** ui is an eigenvector of T with eigenvalue d-1λi. If T
- **Transcription note:** clean mathematical typography

### F28. probability · PDF p.222 · `high`

$$
(d^{- 1} \lambda _{i})^{k}
$$

- **Source transcription:** `(d-1λi)k`
- **Context:** is applied k times, then the new distribution will be what this means.) rapidly to zero, except that it equals 1 when i = 1. III.25
- **Transcription note:** clean mathematical typography

### F29. probability · PDF p.222 · `high`

$$
(d_{i}^{- 1} \lambda _{i})^{k}u_{i}. \text{if} \lambda (G)
$$

- **Source transcription:** `i(d-1λi)kui. If λ(G)`
- **Context:** is applied k times, then the new distribution will be what this means.) rapidly to zero, except that it equals 1 when i = 1. III.25
- **Transcription note:** clean mathematical typography

### F30. equation-or-identity · PDF p.222 · `high`

$$
i = 1.
$$

- **Source transcription:** `i = 1.`
- **Context:** rapidly to zero, except that it equals 1 when i = 1.
- **Transcription note:** clean mathematical typography

### F31. mathematical-expression · PDF p.222 · `medium`

$$
[0, 1]
$$

- **Source transcription:** `[0, 1]`
- **Context:** set, f is a function from V to the interval [0, 1], and
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F32. mathematical-expression · PDF p.222 · `medium`

$$
\times 2\times 2\times 2\times 2\times 2\times
$$

- **Source transcription:** `×2×2×2×2×2×`
- **Context:** equal to 2×2×2×2×2×2×2. Since repeated multipli-
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F33. integral · PDF p.222 · `high`

$$
k^{-}1 \int^{k}
$$

- **Source transcription:** `k-1 k`
- **Context:** v1, v2,..., vk of points in V and calculate the average cations of this kind occur throughout mathematics, it i=1f (vi). If k is large and the viare chosen indeis useful to have a less cumbersome notation for them,
- **Transcription note:** clean mathematical typography

### F34. equation-or-identity · PDF p.222 · `high`

$$
f (v_{i = 1 i})
$$

- **Source transcription:** `i=1f (vi)`
- **Context:** i=1f (vi). If k is large and the viare chosen inde-
- **Transcription note:** clean mathematical typography

### F35. probability · PDF p.222 · `high`

$$
.^{- ϵ 2 k}
$$

- **Source transcription:** `-ϵ2k.`
- **Context:** average: the probability that they differ by more than ϵ More generally, if a is any real number and m is any positive integer, then amstands for a × a × · · · × a, This idea is very simple, but actually implementing
- **Transcription note:** clean mathematical typography

### F36. mathematical-expression · PDF p.222 · `medium`

$$
a \times a \times \cdot \cdot \cdot \times a,
$$

- **Source transcription:** `a × a × · · · × a,`
- **Context:** positive integer, then amstands for a × a × · · · × a,
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F37. mathematical-expression · PDF p.222 · `medium`

$$
(|V|)
$$

- **Source transcription:** `(|V|)`
- **Context:** above procedure needed about log(|V|) bits of ran-
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F38. mathematical-expression · PDF p.222 · `high`

$$
(|V|) + k
$$

- **Source transcription:** `(|V|) + k`
- **Context:** making log(|V|) + k log(d) bits in all. Since V is very
- **Transcription note:** clean mathematical typography

### F39. mathematical-expression · PDF p.222 · `high`

$$
-ϵ^{2}k
$$

- **Source transcription:** `-ϵ2k`
- **Context:** more than ϵ is at most e-ϵ2k. Thus, there are no costs
- **Transcription note:** clean mathematical typography


## Theorems, propositions, and theory statements

### T1. Theory statement · PDF p.219-222 · `medium`

However, Bollobás has defined an equivalent model for random regular graphs that allows them to be handled.) Note that this proof does not give us an explicit description of any expander: it merely proves that they exist in abundance.

### T2. Theorem · PDF p.219-222 · `high`

The proof that these graphs are expanders depends on a deep result in number theory, called the Selberg 3 / 16 theorem.

### T3. Theory statement · PDF p.219-222 · `medium`

More precisely, it can be shown that c lies between ∫ 2 (d - λ 2) and 2 d(d - λ 2).

### T4. Theory statement · PDF p.219-222 · `medium`

If G were random, a small calculation shows that we would expect the number E(A, B) of edges from A to B to be about d | A | | B | /n.

### T5. Theory statement · PDF p.219-222 · `medium`

It can be shown that, for any two disjoint sets in any d -regular graph G, E(A, B) will differ from this expected amount ∫ by at most λ(G) | A | | B |.

### T6. Theory statement · PDF p.219-222 · `medium`

This shows that graphs for which λ(G) is small “behave like random graphs.” It is natural to ask how small λ(G) can be in d - regular graphs.

### T7. Theory statement · PDF p.219-222 · `medium`

However, it can be shown that nothing is lost in accuracy: again, the probability that the estimate differs from the true mean by more than ϵ is at most e - ϵ 2 k.

### T8. Conjecture · PDF p.219-222 · `high`

For instance, they were used by Gromov to give counterexamples to certain variants of the famous baum-connes conjecture [IV.15 §4.4].


## Mathematical concept inventory

- **Avi Wigderson — Avi Wigderson** · PDF p.219
- **-expander — expander** · PDF p.219
- **regular of degree — degree的regular** · PDF p.219
- **family of expanders — 扩展图的family** · PDF p.219
- **not — 非** · PDF p.220
- **expected — expected** · PDF p.220
- **loga- — loga** · PDF p.220
- **rithm — rithm** · PDF p.220
- **strongly — strongly** · PDF p.220
- **explicit — 显式** · PDF p.220
- **discrete cube — 离散 cube** · PDF p.220
- **adjacency matrix — adjacency matrix** · PDF p.221
- **spectral gaps — spectral 间隙** · PDF p.221
- **random walk — 随机 walk** · PDF p.221
- **transition matrix — 转变 matrix** · PDF p.221
- **powers — powers** · PDF p.222
- **exponentiation — 幂运算** · PDF p.222
- **expo- — expo** · PDF p.222
- **nent — nent** · PDF p.222
- **nothing — nothing** · PDF p.222
- **the inverse of 0 — 0的inverse** · PDF p.219

## Expanded source cross-references

### R1. Eigenvalues and Eigenvectors (I.3 §4.3)

- **Chinese title:** Eigenvalues and Eigenvectors
- **Graph node:** `section-article-i-3-some-fundamental-mathematical-definitions-4-3-eigenvalues-and-eigenvectors-49008f3`
- **Occurrences:** 2
- **Evidence PDF pages:** 221
> and symmetric, and therefore has n real eigenvalues [I.3 §4.3] λ 1, λ 2,..., λ n, which we name in such a way that λ 1 ⩾ λ 2 ⩾ · · · ⩾ λ n. Moreover, eigenvectors
> that λ 1 ⩾ λ 2 ⩾ · · · ⩾ λ n. Moreover, eigenvectors [I.3 §4.3] with distinct eigenvalues are orthogonal. It turns out that these eigenvalues encode a great deal

### R2. Graphs (III.34)

- **Chinese title:** 图
- **Graph node:** `concept-graphs`
- **Occurrences:** 1
- **Evidence PDF pages:** 219
> The Basic Definition An expander is a special sort of graph [III.34] that has remarkable properties and many applications. Roughly

### R3. Probability Distributions (III.71)

- **Chinese title:** 概率分布
- **Graph node:** `concept-probability-distributions`
- **Occurrences:** 1
- **Evidence PDF pages:** 222
> Suppose that this is the case, and let p be any probability distribution [III.71] on the vertices of G. Then we can write p as a linear combination

### R4. Harmonic Analysis (IV.11)

- **Chinese title:** 调和分析
- **Graph node:** `field-harmonic-analysis`
- **Occurrences:** 1
- **Evidence PDF pages:** 220
> later derived such a bound using harmonic analysis [IV.11]. Note that this family of graphs is strongly explicit.

### R5. K -Theory (IV.15 §4.4)

- **Chinese title:** K -Theory
- **Graph node:** `section-field-operator-algebras-4-4-k-theory-2b5f379`
- **Occurrences:** 1
- **Evidence PDF pages:** 222
> certain variants of the famous baum-connes conjecture [IV.15 §4.4]. And certain bipartite graphs called “lossless expanders” have been used to produce linear

### R6. Probabilistic Combinatorics (IV.19 §3)

- **Chinese title:** Probabilistic Combinatorics
- **Graph node:** `section-field-extremal-combinatorics-3-probabilistic-combinatorics-234d8d1`
- **Occurrences:** 1
- **Evidence PDF pages:** 220
> This proof was an early example of the probabilistic method [IV.19 §3] in combinatorics. It is not hard to see that if a d -regular graph is chosen uniformly at ran-

### R7. Efficiency and Complexity (IV.20 §2)

- **Chinese title:** Efficiency and Complexity
- **Graph node:** `section-field-computational-complexity-2-efficiency-and-complexity-6dcd541`
- **Occurrences:** 1
- **Evidence PDF pages:** 220
> that is polynomial in n. (See computational complexity [IV.20 §2] for a discussion of polynomial-time algorithms.) Descriptions of this kind are sometimes called

### R8. The P versus NP Question (IV.20 §3)

- **Chinese title:** The P versus NP Question
- **Graph node:** `section-field-computational-complexity-3-the-p-versus-np-question-013dc38`
- **Occurrences:** 1
- **Evidence PDF pages:** 221
> an exponentially long task. And, indeed, this problem turns out to be co-np complete [IV.20 §§3, 4]. However, we shall now describe a closely related property

### R9. Representation Theory (IV.9)

- **Chinese title:** 表示论
- **Graph node:** `field-representation-theory`
- **Occurrences:** 1
- **Evidence PDF pages:** 220
> proof that G m is an expander was based on representation theory [IV.9] and did not provide any specific bound on the expansion constant c. Gabber and Galil

### R10. Reliable Transmission of Information (VII.6)

- **Chinese title:** 可靠信息传输
- **Graph node:** `application-information-transmission`
- **Occurrences:** 1
- **Evidence PDF pages:** 222
> codes with efficient decodings. (See reliable transmission of information [VII.6] for a description of what this means.)


## Verification boundary

Definition sentences, theory statements, and concept markers come from the PDF text layer; formulae are transcribed from math-font and geometric information. Every item retains a PDF page and confidence flag. Complex matrices, fractions, radicals, scripts, and multiline expressions should still be checked against the source PDF.

<!-- MATH-CONTENT:END -->
