---
id: section-field-enumerative-combinatorics-6-polya-redfield-enumeration-294ec21
lang: cn
name: Pólya–Redfield 枚举
name_other: Pólya-Redfield Enumeration
name_cn: Pólya–Redfield 枚举
name_en: Pólya-Redfield Enumeration
kind: section
kind_label: 原文章节
branch: combinatorics
branch_name: 组合数学
summary: 本节围绕“Pólya–Redfield 枚举”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“枚举与代数组合”以及组合数学知识体系中的位置。
summary_cn: 本节围绕“Pólya–Redfield 枚举”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“枚举与代数组合”以及组合数学知识体系中的位置。
summary_en: Within “Enumerative and Algebraic Combinatorics,” this section develops the topic's definitions, questions, examples,
  and conceptual relationships for “Pólya-Redfield Enumeration.” It is indexed as part of Combinatorics and connected to the
  source hierarchy and every explicit cross-reference detected in the book.
intuition: ''
objects:
- labeled
- stabilizer
- Burnside’s lemma
- 函数
- underlying 集合
- colors
- last
- cycle-index
- 多项式
- orbits
key_ideas: []
questions:
- 对象有多少个？
- 满足约束的最大结构是什么？
- 随机结构通常长什么样？
section: IV.18 §6
book_page: 559
book_page_end: 560
pdf_page: 582
pdf_page_end: 583
author: Doron Zeilberger
status: null
status_cn: null
status_en: null
level: 3
value: 2.45
color: '#34d399'
keywords:
- Pólya–Redfield 枚举
- Pólya-Redfield Enumeration
- IV.18 §6
- 枚举与代数组合
- Enumerative and Algebraic Combinatorics
- labeled
- stabilizer
- Burnside’s lemma
- 函数
- underlying 集合
- colors
- last
- cycle-index
- 多项式
- orbits
source_synopsis_en: ''
outline: []
parent: field-enumerative-combinatorics
parent_article: field-enumerative-combinatorics
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: 8226111c30896d050b24e184eaeb31dd78a6df960930374adc7c5ebb614f0b64
source_character_count: 6662
content_path: cn/combinatorics/section-field-enumerative-combinatorics-6-polya-redfield-enumeration-294ec21.md
relations:
- target: field-enumerative-combinatorics
  type: belongs_to
  label: 归属
  note: “Pólya–Redfield 枚举”是“枚举与代数组合”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: section-application-chemistry-2-3-chemical-topology-84d8da5
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“Pólya–Redfield 枚举”显式引用“Chemical Topology（VII.1 §2.3）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 582
  count: 1
  evidence_en:
  - mers was Pólya’s initial motivation (see mathematics and chemistry [VII.1 §2.3]). The main idea is to view unlabeled objects
    as equiv-
- target: section-article-i-3-some-fundamental-mathematical-definitions-2-1-groups-0aca589
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“Pólya–Redfield 枚举”显式引用“Groups（I.3 §2.1）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 582
  count: 1
  evidence_en:
  - alence? The answer is that there is always a symmetry group [I.3 §2.1] involved, and it leads to a natural equivalence
    relation. Let the symmetry group be G , and
- target: concept-modular-arithmetic
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“Pólya–Redfield 枚举”显式引用“模算术（III.58）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 583
  count: 1
  evidence_en:
  - 'ger, we get as a bonus a combinatorial proof of fermat’s little theorem [III.58]: that a p - a is always a multiple of
    p . Perhaps one day there will be an equally'
math_content_version: 0.5.0
source_catalog_id: section-field-enumerative-combinatorics-6-polya-redfield-enumeration-294ec21
definition_count: 4
theory_statement_count: 8
formula_count: 24
concept_marker_count: 10
expanded_reference_count: 3
formula_confidence:
  high: 16
  medium: 4
  low: 4
---

# Pólya–Redfield 枚举

> English: **Pólya-Redfield Enumeration**

## 概览

本节围绕“Pólya–Redfield 枚举”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“枚举与代数组合”以及组合数学知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**组合数学**
- 原书位置：**IV.18 §6**
- 书中页码：**559**
- PDF 页码：**582**
- 作者：**Doron Zeilberger**
- 所属文章：**枚举与代数组合** / Enumerative and Algebraic Combinatorics

## 核心问题

- 对象有多少个？
- 满足约束的最大结构是什么？
- 随机结构通常长什么样？

## 直接联系

- **归属** → **枚举与代数组合**：“Pólya–Redfield 枚举”是“枚举与代数组合”之下的原文章节节点。
- **书内交叉引用** → **化学拓扑**：原书在“Pólya–Redfield 枚举”中显式指向“化学拓扑”（聚合 1 次）。
- **书内交叉引用** → **群**：原书在“Pólya–Redfield 枚举”中显式指向“群”（聚合 1 次）。
- **书内交叉引用** → **模算术**：原书在“Pólya–Redfield 枚举”中显式指向“模算术”（聚合 1 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# Pólya-Redfield Enumeration：完整数学理论卡

> English: **Pólya-Redfield Enumeration**

## 来源与覆盖

- **原书位置:** IV.18 §6
- **数学分支:** combinatorics
- **定义陈述:** 4
- **理论陈述:** 8
- **公式:** 24
- **概念标记:** 10
- **显式引用:** 3

## 严谨定义与定义性陈述

### D1. Definition 1

- **英文术语:** Definition 1
- **证据位置:** PDF p.582-583; confidence `medium`

**中文结构化表述：** “”的严格含义由下列英文陈述给出。

**原文严谨表述：**

> This means that there is some symmetry g in the group G that transforms a to b.

### D2. orbits

- **英文术语:** orbits
- **证据位置:** PDF p.582-583; confidence `medium`

**中文结构化表述：** “orbits”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> This is easily seen to be an equivalence relation and the equivalence classes are the sets Orbit (a) = {g(a) | g ∈ G}, a ∈ A, which are known as orbits.

### D3. Definition 3

- **英文术语:** Definition 3
- **证据位置:** PDF p.582-583; confidence `medium`

**中文结构化表述：** “”的严格含义由下列英文陈述给出。

**原文严谨表述：**

> But then f(u) = f(gu) = f(g 2 u) = · · ·, which means that, given any cycle of g, f must assign the same color to all members of that cycle.

### D4. colors

- **英文术语:** colors
- **证据位置:** PDF p.582-583; confidence `medium`

**中文结构化表述：** “colors”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> How many necklaces (without a clasp) are there that consist of p beads (where p is a prime) and that use a different colors?


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. mathematical-expression · PDF p.582 · `high`

$$
a \in A,
$$

- **原始转写:** `a ∈A,`
- **英文上下文:** counting chemical isomers, since, for example, all the Orbit(a) = {g(a) | g ∈G}, \sum |Orbit(a)|.
- **转写说明:** clean mathematical typography

### F2. equation-or-identity · PDF p.582 · `high`

$$
(a) = {g(a) | g \in G},
$$

- **原始转写:** `(a) = {g(a) | g ∈G},`
- **英文上下文:** dence between the orbit of a and the cosets of Fix(a) counting chemical isomers, since, for example, all the a ∈A, \sum
- **转写说明:** clean mathematical typography

### F3. mathematical-expression · PDF p.582 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
|_{a \in A}Orbit(a)|.
```

- **原始转写:** `a∈A|Orbit(a)|.`
- **英文上下文:** a ∈A, \sum Fix(a) = {g ∈G | g(a) = a}.
- **转写说明:** clean mathematical typography

### F4. mathematical-expression · PDF p.582 · `medium`

$$
n(n-1)/2
$$

- **原始转写:** `n(n-1)/2`
- **英文上下文:** (example (vi)) is trivially 2n(n-1)/2, but how many un-
- **转写说明:** fragment, residual prose, or long multi-line expression

### F5. equation-or-identity · PDF p.582 · `high`

$$
(a) = {g \in G | g(a) = a}.
$$

- **原始转写:** `(a) = {g ∈G | g(a) = a}.`
- **英文上下文:** |Orbit(a)|. a∈A
- **转写说明:** clean mathematical typography

### F6. equation-or-identity · PDF p.582 · `high`

$$
b = ga
$$

- **原始转写:** `b = ga`
- **英文上下文:** each element b = ga in the orbit of a, we can asso-
- **转写说明:** clean mathematical typography

### F7. mathematical-expression · PDF p.583 · `medium`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
(a)|/|G|
```

- **原始转写:** `(a)|/|G|`
- **英文上下文:** is |G/ Fix(a)|. We can therefore substitute |Fix(a)|/|G|
- **转写说明:** fragment, residual prose, or long multi-line expression

### F8. mathematical-expression · PDF p.583 · `medium`

$$
{0,..., p -1}
$$

- **原始转写:** `{0,..., p -1}`
- **英文上下文:** The underlying set is {0,..., p -1}, and the symme-
- **转写说明:** fragment, residual prose, or long multi-line expression

### F9. mathematical-expression · PDF p.583 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
|G|_{a \in A} |Fix(a)|.
```

- **原始转写:** `|G|a∈A|Fix(a)|.`
- **英文上下文:** that the number of orbits is \sum Let us use the notation χ(statement) to stand for 1 if the statement is true and 0 if it is false. Then
- **转写说明:** clean mathematical typography

### F10. equation-or-identity · PDF p.583 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
|Fix(a)| =
```

- **原始转写:** `|Fix(a)| =`
- **英文上下文:** \sum χ(g(a) = a) |G|
- **转写说明:** expression appears truncated

### F11. equation-or-identity · PDF p.583 · `high`

$$
\chi (g(a) = a)
$$

- **原始转写:** `χ(g(a) = a)`
- **英文上下文:** \sum |Fix(a)| = |G|
- **转写说明:** clean mathematical typography

### F12. mathematical-expression · PDF p.583 · `medium`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
|G|
```

- **原始转写:** `|G|`
- **英文上下文:** |Fix(a)| = χ(g(a) = a) |G| a∈A
- **转写说明:** fragment, residual prose, or long multi-line expression

### F13. mathematical-expression · PDF p.583 · `high`

$$
a\in A
$$

- **原始转写:** `a∈A`
- **英文上下文:** |G| a∈A g∈G
- **转写说明:** clean mathematical typography

### F14. equation-or-identity · PDF p.583 · `high`

$$
||GG||_{g g \in \in G G a}^{a \in A g} fix_{\in A}^{\in G}(g),\chi (g(a) = a)
$$

- **原始转写:** `||GG||agg∈∈∈AGGgafix∈∈GA(g),χ(g(a) = a)`
- **英文上下文:** |G| a∈A where fix(g) is the number of fixed points of g (when g is viewed as a permutation of A). We have just proved
- **转写说明:** clean mathematical typography

### F15. equation-or-identity · PDF p.583 · `high`

$$
p ((p -1) \cdot a + 1 \cdot a^{p}) = a + a^{p} -a
$$

- **原始转写:** `p ((p -1) · a + 1 · ap) = a + ap -a`
- **英文上下文:** (all of length 1). It follows that the number of necklaces is. p
- **转写说明:** clean mathematical typography

### F16. mathematical-expression · PDF p.583 · `high`

$$
a^{p} -a
$$

- **原始转写:** `ap-a`
- **英文上下文:** mat’s little theorem [III.58]: that ap-a is always a
- **转写说明:** clean mathematical typography

### F17. mathematical-expression · PDF p.583 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
+ \cdot \cdot \cdot +_{1} x\frac{2}{c})^{\alpha 2} \cdot \cdot \cdot
```

- **原始转写:** `1+ · · · + xc2)α2 · · ·`
- **英文上下文:** by weighted counting, and c#cycles(g)is replaced by (x1 + · · · + xc)α1· (x2 (assuming that g has α1 1-cycles, α2 2-cycles, etc.). The resulting expression is the celebrated cycle-index
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F18. mathematical-expression · PDF p.583 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
(x_{1} + \cdot \cdot \cdot + x_{c})^{\alpha 1} \cdot (x^{2}
```

- **原始转写:** `(x1 + · · · + xc)α1· (x2`
- **英文上下文:** are of each color, one simply replaces straight counting by weighted counting, and c#cycles(g)is replaced by c)α2 · · · 1+ · · · + x2
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F19. mathematical-expression · PDF p.583 · `high`

$$
f : U \to C
$$

- **原始转写:** `f : U →C`
- **英文上下文:** of the set of functions f : U →C. Given a function f
- **转写说明:** clean mathematical typography

### F20. transform · PDF p.583 · `high`

$$
gf by g(f)(u) = f (g(u)).
$$

- **原始转写:** `gf by g(f)(u) = f (g(u)).`
- **英文上下文:** try of U gives rise in a natural way to a transformation of the set of functions f : U →C. Given a function f (If we think of f as a coloring, then gf is the new coloring that assigns to u the color that f assigned to g(u).)
- **转写说明:** clean mathematical typography

### F21. equation-or-identity · PDF p.583 · `high`

$$
f(u) = f(gu)
$$

- **原始转写:** `f(u) = f(gu)`
- **英文上下文:** oring f that equals gf : that is, f(u) = f(gu) for every
- **转写说明:** clean mathematical typography

### F22. equation-or-identity · PDF p.583 · `low`

$$
f(u) = f(gu) = f(g^{2}u) = \cdot \cdot \cdot
$$

- **原始转写:** `f(u) = f(gu) = f(g2u) = · · ·`
- **英文上下文:** in the set of C-colorings of U. Such a fixed point is a coloring f that equals gf : that is, f(u) = f(gu) for every means that, given any cycle of g, f must assign the same color to all members of that cycle. It follows that
- **转写说明:** expression appears truncated

### F23. equation-or-identity · PDF p.583 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
c = |C|
```

- **原始转写:** `c = |C|`
- **英文上下文:** c = |C| is the number of colors.
- **转写说明:** clean mathematical typography

### F24. mathematical-expression · PDF p.583 · `high`

$$
|G|_{g \in G} c^{\#cycles (g)},
$$

- **原始转写:** `|G|g∈Gc#cycles(g),`
- **英文上下文:** lence) is \sum since an equivalence class of colorings is simply an orbit of one of the colorings in that class.
- **转写说明:** clean mathematical typography


## 定理、命题与理论陈述

### T1. 公式性陈述 · PDF p.582-583 · `medium`

**中文导读：** 这是“Pólya-Redfield Enumeration”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> We can therefore substitute | Fix (a) | / | G | for 1 / | Orbit (a) | in the previous formula, which implies that the number of orbits is ∑ | Fix (a) |. | G | a ∈ A Let us use the notation χ(statement) to stand for 1 if the statement is true and 0 if it is false.

### T2. 引理 · PDF p.582-583 · `medium`

**中文导读：** 这是“Pólya-Redfield Enumeration”条目中的引理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> We have just proved what used to be called Burnside’s lemma, but it goes back to cauchy [VI.29] and frobenius [VI.58].

### T3. 理论陈述 · PDF p.582-583 · `medium`

**中文导读：** 这是“Pólya-Redfield Enumeration”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> It states that the total number of orbits equals the average number of fixed points of g, over all transformations g in G.

### T4. 引理 · PDF p.582-583 · `medium`

**中文导读：** 这是“Pólya-Redfield Enumeration”条目中的引理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Applying Burnside’s lemma, we may deduce that the number of different colorings of U (up to G -equivalence) is ∑ c #cycles (g), | G | g ∈ G since an equivalence class of colorings is simply an orbit of one of the colorings in that class.

### T5. 公式性陈述 · PDF p.582-583 · `medium`

**中文导读：** 这是“Pólya-Redfield Enumeration”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Since p is a prime, there are p - 1 elements of Z p with one cycle (of length p), and one element (the identity permutation) with p cycles (all of length 1).

### T6. 定理 · PDF p.582-583 · `high`

**中文导读：** 这是“Pólya-Redfield Enumeration”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> It follows that the number of necklaces is p ((p - 1) · a + 1 · a p) = a + a p - a. p In particular, since this number is necessarily an integer, we get as a bonus a combinatorial proof of fermat’s little theorem [III.58]: that a p - a is always a multiple of p.

### T7. 定理 · PDF p.582-583 · `high`

**中文导读：** 这是“Pólya-Redfield Enumeration”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Perhaps one day there will be an equally nice combinatorial proof of Fermat’s last theorem.

### T8. 理论陈述 · PDF p.582-583 · `medium`

**中文导读：** 这是“Pólya-Redfield Enumeration”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> 6.1 The Principle of Inclusion-Exclusion and


## 数学概念清单

- **labeled — labeled** · PDF p.582
- **stabilizer — stabilizer** · PDF p.582
- **Burnside’s lemma — Burnside’s lemma** · PDF p.583
- **函数 — functions** · PDF p.583
- **underlying 集合 — underlying set** · PDF p.583
- **colors — colors** · PDF p.583
- **last — last** · PDF p.583
- **cycle-index — cycle-index** · PDF p.583
- **多项式 — polynomial** · PDF p.583
- **orbits — orbits** · PDF p.582

## 展开的原书交叉引用

### R1. Groups (I.3 §2.1)

- **对应英文:** Groups
- **图谱节点:** `section-article-i-3-some-fundamental-mathematical-definitions-2-1-groups-0aca589`
- **出现次数:** 1
- **证据 PDF 页:** 582
> 原文在 PDF 第 582 页显式引用“Groups（I.3 §2.1）”。

### R2. 模算术 (III.58)

- **对应英文:** Modular Arithmetic
- **图谱节点:** `concept-modular-arithmetic`
- **出现次数:** 1
- **证据 PDF 页:** 583
> 原文在 PDF 第 583 页显式引用“模算术（III.58）”。

### R3. Chemical Topology (VII.1 §2.3)

- **对应英文:** Chemical Topology
- **图谱节点:** `section-application-chemistry-2-3-chemical-topology-84d8da5`
- **出现次数:** 1
- **证据 PDF 页:** 582
> 原文在 PDF 第 582 页显式引用“Chemical Topology（VII.1 §2.3）”。


## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
