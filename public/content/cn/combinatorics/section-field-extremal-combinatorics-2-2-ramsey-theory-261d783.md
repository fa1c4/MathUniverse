---
id: section-field-extremal-combinatorics-2-2-ramsey-theory-261d783
lang: cn
name: 拉姆齐理论
name_other: Ramsey Theory
name_cn: 拉姆齐理论
name_en: Ramsey Theory
kind: section
kind_label: 原文章节
branch: combinatorics
branch_name: 组合数学
summary: 本节围绕“拉姆齐理论”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“极值与概率组合”以及组合数学知识体系中的位置。
summary_cn: 本节围绕“拉姆齐理论”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“极值与概率组合”以及组合数学知识体系中的位置。
summary_en: Within “Extremal and Probabilistic Combinatorics,” this section develops the topic's definitions, questions, examples,
  and conceptual relationships for “Ramsey Theory.” It is indexed as part of Combinatorics and connected to the source hierarchy
  and every explicit cross-reference detected in the book.
intuition: ''
objects:
- subset
key_ideas: []
questions:
- 对象有多少个？
- 满足约束的最大结构是什么？
- 随机结构通常长什么样？
section: IV.19 §2.2
book_page: 567
book_page_end: 568
pdf_page: 590
pdf_page_end: 591
author: Noga Alon and Michael Krivelevich
status: null
status_cn: null
status_en: null
level: 4
value: 1.9200000000000002
color: '#34d399'
keywords:
- 拉姆齐理论
- Ramsey Theory
- IV.19 §2.2
- 极值与概率组合
- Extremal and Probabilistic Combinatorics
- subset
source_synopsis_en: ''
outline: []
parent: section-field-extremal-combinatorics-2-extremal-combinatorics-642f5b2
parent_article: field-extremal-combinatorics
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: 81cf80de8d2bd641fafc7732ca0c7ad245f5f0db47d8dfb08bcd18357b740cf4
source_character_count: 6828
content_path: cn/combinatorics/section-field-extremal-combinatorics-2-2-ramsey-theory-261d783.md
relations:
- target: section-field-extremal-combinatorics-2-extremal-combinatorics-642f5b2
  type: belongs_to
  label: 归属
  note: “拉姆齐理论”是“极值组合学”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: section-article-i-3-some-fundamental-mathematical-definitions-2-2-fields-ac3af6f
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“拉姆齐理论”显式引用“Fields（I.3 §2.2）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 591
  count: 1
  evidence_en:
  - in the integers modulo p . To prove this result, assume that p ⩾ S(k) and consider the field [I.3 §2.2] Z p of integers
    mod p . The nonzero elements of Z p form a
- target: section-article-i-3-some-fundamental-mathematical-definitions-2-1-groups-0aca589
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“拉姆齐理论”显式引用“Groups（I.3 §2.1）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 591
  count: 1
  evidence_en:
  - 'integers mod p . The nonzero elements of Z p form a group [I.3 §2.1] under multiplication. Let H be the subgroup of this
    group consisting of all k th powers: that is,'
math_content_version: 0.5.0
source_catalog_id: section-field-extremal-combinatorics-2-2-ramsey-theory-261d783
definition_count: 3
theory_statement_count: 10
formula_count: 21
concept_marker_count: 1
expanded_reference_count: 2
formula_confidence:
  medium: 4
  high: 16
  low: 1
---

# 拉姆齐理论

> English: **Ramsey Theory**

## 概览

本节围绕“拉姆齐理论”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“极值与概率组合”以及组合数学知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**组合数学**
- 原书位置：**IV.19 §2.2**
- 书中页码：**567**
- PDF 页码：**590**
- 作者：**Noga Alon and Michael Krivelevich**
- 所属文章：**极值与概率组合** / Extremal and Probabilistic Combinatorics

## 核心问题

- 对象有多少个？
- 满足约束的最大结构是什么？
- 随机结构通常长什么样？

## 直接联系

- **归属** → **极值组合学**：“拉姆齐理论”是“极值组合学”之下的原文章节节点。
- **书内交叉引用** → **域**：原书在“拉姆齐理论”中显式指向“域”（聚合 1 次）。
- **书内交叉引用** → **群**：原书在“拉姆齐理论”中显式指向“群”（聚合 1 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# Ramsey Theory：完整数学理论卡

> English: **Ramsey Theory**

## 来源与覆盖

- **原书位置:** IV.19 §2.2
- **数学分支:** combinatorics
- **定义陈述:** 3
- **理论陈述:** 10
- **公式:** 21
- **概念标记:** 1
- **显式引用:** 2

## 严谨定义与定义性陈述

### D1. subset

- **英文术语:** subset
- **证据位置:** PDF p.590-591; confidence `high`

**中文结构化表述：** 原文将该对象命名为“subset”；严格条件见英文陈述。

**原文严谨表述：**

> Such a subset is called monochromatic.

### D2. Definition 2

- **英文术语:** Definition 2
- **证据位置:** PDF p.590-591; confidence `medium`

**中文结构化表述：** “”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> Ramsey theory consists of problems and theorems of this general kind.

### D3. Definition 3

- **英文术语:** Definition 3
- **证据位置:** PDF p.590-591; confidence `medium`

**中文结构化表述：** “”采用英文陈述中给出的记号。

**原文严谨表述：**

> The minimum W for which this is true is denoted by W(k, r).


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. mathematical-expression · PDF p.590 · `medium`

$$
R(5, 5)
$$

- **原始转写:** `R(5, 5)`
- **英文上下文:** 2.2 Ramsey Theory The second cornerstone of Ramsey theory was laid Ramsey theory is a systematic study of the following
- **转写说明:** fragment, residual prose, or long multi-line expression

### F2. mathematical-expression · PDF p.591 · `medium`

$$
S(r)
$$

- **原始转写:** `S(r)`
- **英文上下文:** that for any positive integer r there exists an inte- ⩽ one of the colors contains a solution of the equation x + y = z. The proof can be derived rather easily from
- **转写说明:** fragment, residual prose, or long multi-line expression

### F3. mathematical-expression · PDF p.591 · `medium`

$$
r-coloring of {1,..., S(r)}
$$

- **原始转写:** `r-coloring of {1,..., S(r)}`
- **英文上下文:** that for any positive integer r there exists an inte- ⩽ one of the colors contains a solution of the equation x + y = z. The proof can be derived rather easily from
- **转写说明:** fragment, residual prose, or long multi-line expression

### F4. mathematical-expression · PDF p.591 · `high`

$$
R(k -1, l)+R(k, l-1)
$$

- **原始转写:** `R(k -1, l)+R(k, l-1)`
- **英文上下文:** results. In particular, they proved the recursion R(k, l) ary conditions R(2, l) = l, R(k, 2) = k, the recursion
- **转写说明:** clean mathematical typography

### F5. equation-or-identity · PDF p.591 · `high`

$$
R(2, l) = l, R(k, 2) = k
$$

- **原始转写:** `R(2, l) = l, R(k, 2) = k`
- **英文上下文:** ary conditions R(2, l) = l, R(k, 2) = k, the recursion
- **转写说明:** clean mathematical typography

### F6. mathematical-expression · PDF p.591 · `high`

$$
kk+-l-12
$$

- **原始转写:** `kk+-l-12`
- **英文上下文:** the so-called diagonal case k = l we obtain R(k, k) < 4k. Remarkably, no improvement in the exponent of the
- **转写说明:** clean mathematical typography

### F7. equation-or-identity · PDF p.591 · `high`

$$
x + y = z
$$

- **原始转写:** `x + y = z`
- **英文上下文:** x + y = z. The proof can be derived rather easily from
- **转写说明:** clean mathematical typography

### F8. inequality · PDF p.591 · `high`

$$
R(k, l) \le
$$

- **原始转写:** `R(k, l) ⩽`
- **英文上下文:** leads to the estimate R(k, l) ⩽
- **转写说明:** clean mathematical typography

### F9. inequality · PDF p.591 · `high`

$$
R(k, k) < 4^{k}.
$$

- **原始转写:** `R(k, k) < 4k.`
- **英文上下文:** the so-called diagonal case k = l we obtain R(k, k) < 4k.
- **转写说明:** clean mathematical typography

### F10. equation-or-identity · PDF p.591 · `high`

$$
a^{k} + b^{k} = c^{k}
$$

- **原始转写:** `ak+ bk= ck`
- **英文上下文:** p, the equation ak+ bk= ckhas a nontrivial solution
- **转写说明:** clean mathematical typography

### F11. inequality · PDF p.591 · `high`

$$
R(k, k) \ge 2^{k/ 2}
$$

- **原始转写:** `R(k, k) ⩾2k/2`
- **英文上下文:** cuss in section 3.2, is roughly R(k, k) ⩾2k/2, so there
- **转写说明:** clean mathematical typography

### F12. inequality · PDF p.591 · `high`

$$
p \ge S(k)
$$

- **原始转写:** `p ⩾S(k)`
- **英文上下文:** that p ⩾S(k) and consider the field [I.3 §2.2] Zp of
- **转写说明:** clean mathematical typography

### F13. equation-or-identity · PDF p.591 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
H = {x^{k} : x \in \mathbb{Z}^{\ast}
```

- **原始转写:** `H = {xk: x ∈Z∗`
- **英文上下文:** group [I.3 §2.1] under multiplication. Let H be the subgroup of this group consisting of all kth powers: that is, p}. It is not hard to show that the index r of H is the highest common factor of k and p -1, and
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F14. mathematical-expression · PDF p.591 · `high`

$$
x, y, z \in {1,..., p -1}
$$

- **原始转写:** `x, y, z ∈{1,..., p -1}`
- **英文上下文:** Schur’s theorem there exist x, y, z ∈{1,..., p -1} that
- **转写说明:** clean mathematical typography

### F15. equation-or-identity · PDF p.591 · `high`

$$
d \in \mathbb{Z}^{\ast} x = da^{k}, y = db^{k}, z = dc^{k}, \text{and}
$$

- **原始转写:** `d ∈Z∗ x = dak, y = dbk, z = dck, and`
- **英文上下文:** all have the same color—that is, they all belong to the same coset of H. In other words, there exists a residue dak+ dbk= dckmodulo p. The desired result follows if we multiply both sides by d-1.
- **转写说明:** clean mathematical typography

### F16. equation-or-identity · PDF p.591 · `high`

$$
da^{k} + db^{k} = dc^{k}
$$

- **原始转写:** `dak+ dbk= dck`
- **英文上下文:** dak+ dbk= dckmodulo p. The desired result follows
- **转写说明:** clean mathematical typography

### F17. mathematical-expression · PDF p.591 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
n-gon is 2^{n - 2} + 1.
```

- **原始转写:** `n-gon is 2n-2+ 1.`
- **英文上下文:** the general Ramsey theorem. It is conjectured that the smallest value of N that will do in order to ensure a The classic Erd˝os-Szekeres paper also contains the following Ramsey-type result: any sequence of n2+ 1
- **转写说明:** clean mathematical typography

### F18. mathematical-expression · PDF p.591 · `high`

$$
d^{- 1}.
$$

- **原始转写:** `d-1.`
- **英文上下文:** if we multiply both sides by d-1.
- **转写说明:** clean mathematical typography

### F19. mathematical-expression · PDF p.591 · `high`

$$
n^{2} + 1
$$

- **原始转写:** `n2+ 1`
- **英文上下文:** following Ramsey-type result: any sequence of n2+ 1
- **转写说明:** clean mathematical typography

### F20. mathematical-expression · PDF p.591 · `high`

$$
n+1.
$$

- **原始转写:** `n+1.`
- **英文上下文:** decreasing) subsequence of length n+1.
- **转写说明:** clean mathematical typography

### F21. mathematical-expression · PDF p.591 · `medium`

$$
{1, 2,..., W}
$$

- **原始转写:** `{1, 2,..., W}`
- **英文上下文:** coloring of the set of integers {1, 2,..., W} using r col-
- **转写说明:** fragment, residual prose, or long multi-line expression


## 定理、命题与理论陈述

### T1. 理论陈述 · PDF p.590-591 · `medium`

**中文导读：** 这是“Ramsey Theory”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> (One should, however, bear in mind that some natural statements of this kind are false for nonobvious reasons.) A very simple statement, which can be regarded as a basic prototype for what follows, is the pigeonhole principle.

### T2. 理论陈述 · PDF p.590-591 · `medium`

**中文导读：** 这是“Ramsey Theory”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> This states that if a set X of n objects is colored with s colors, then there must be a subset of X of size at least n/s that uses just one color.

### T3. 定理 · PDF p.590-591 · `high`

**中文导读：** 这是“Ramsey Theory”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Although several Ramsey-type theorems had appeared before, Ramsey theory is traditionally regarded as having started with Ramsey’s theorem, proved in 1930.

### T4. 定理 · PDF p.590-591 · `high`

**中文导读：** 这是“Ramsey Theory”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> A precise statement of his theorem is as follows.

### T5. 定理 · PDF p.590-591 · `high`

**中文导读：** 这是“Ramsey Theory”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Actually, Ramsey’s theorem was more general, in that he allowed any number of colors, and the objects colored could be r -tuples of elements rather than just pairs, as one has when coloring graphs.

### T6. 定理 · PDF p.590-591 · `high`

**中文导读：** 这是“Ramsey Theory”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> (It is instructive to prove that if n = 4 then N can be taken to be 5.) There are several proofs of this theorem, some using the general Ramsey theorem.

### T7. 定理 · PDF p.590-591 · `high`

**中文导读：** 这是“Ramsey Theory”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> In 1927 van der Waerden proved what became known as van der Waerden’s theorem: for all positive integers k and r there exists an integer W such that for every coloring of the set of integers {1, 2,..., W} using r colors, one of the colors contains an arithmetic progression of length k.

### T8. 定理 · PDF p.590-591 · `high`

**中文导读：** 这是“Ramsey Theory”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> A new proof of his theorem was found by Shelah in 1987, and yet another proof was given by Gowers in 2000, while he was studying the (much deeper) “density version” of the theorem, which will be described in section 2.4.

### T9. 定理 · PDF p.590-591 · `high`

**中文导读：** 这是“Ramsey Theory”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> The proof can be derived rather easily from the general Ramsey theorem.

### T10. 定理 · PDF p.590-591 · `high`

**中文导读：** 这是“Ramsey Theory”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> By Schur’s theorem there exist x, y, z ∈{1,..., p - 1} that all have the same color—that is, they all belong to the same coset of H.


## 数学概念清单

- **subset — subset** · PDF p.590

## 展开的原书交叉引用

### R1. Groups (I.3 §2.1)

- **对应英文:** Groups
- **图谱节点:** `section-article-i-3-some-fundamental-mathematical-definitions-2-1-groups-0aca589`
- **出现次数:** 1
- **证据 PDF 页:** 591
> 原文在 PDF 第 591 页显式引用“Groups（I.3 §2.1）”。

### R2. Fields (I.3 §2.2)

- **对应英文:** Fields
- **图谱节点:** `section-article-i-3-some-fundamental-mathematical-definitions-2-2-fields-ac3af6f`
- **出现次数:** 1
- **证据 PDF 页:** 591
> 原文在 PDF 第 591 页显式引用“Fields（I.3 §2.2）”。


## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
