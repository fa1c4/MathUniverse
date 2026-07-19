---
id: section-field-algebraic-topology-4-homology-groups-and-the-cohomology-ring-66693a7
lang: cn
name: 同调群与上同调环
name_other: Homology Groups and the Cohomology Ring
name_cn: 同调群与上同调环
name_en: Homology Groups and the Cohomology Ring
kind: section
kind_label: 原文章节
branch: topology
branch_name: 拓扑
summary: 本节围绕“同调群与上同调环”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“代数拓扑”以及拓扑知识体系中的位置。
summary_cn: 本节围绕“同调群与上同调环”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“代数拓扑”以及拓扑知识体系中的位置。
summary_en: Within “Algebraic Topology,” this section develops the topic's definitions, questions, examples, and conceptual
  relationships for “Homology Groups and the Cohomology Ring.” It is indexed as part of Topology and connected to the source
  hierarchy and every explicit cross-reference detected in the book.
intuition: ''
objects:
- Abelian
- graded
- 交
- 上同调群
- '[f()]'
key_ideas: []
questions:
- 两个空间是否可连续变形为彼此？
- 怎样构造可计算的不变量？
- 局部结构如何拼成整体？
section: IV.6 §4
book_page: 389
book_page_end: 392
pdf_page: 412
pdf_page_end: 415
author: Burt Totaro
status: null
status_cn: null
status_en: null
level: 3
value: 2.45
color: '#2dd4bf'
keywords:
- 同调群与上同调环
- Homology Groups and the Cohomology Ring
- IV.6 §4
- 代数拓扑
- Algebraic Topology
- Abelian
- graded
- 交
- 上同调群
- '[f()]'
source_synopsis_en: ''
outline: []
parent: field-algebraic-topology
parent_article: field-algebraic-topology
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: e490ef3ad69c9108eeba565a337709f8e6d96a9c1bb718ab45737b425e40cdea
source_character_count: 13860
content_path: cn/topology/section-field-algebraic-topology-4-homology-groups-and-the-cohomology-ring-66693a7.md
relations:
- target: field-algebraic-topology
  type: belongs_to
  label: 归属
  note: “同调群与上同调环”是“代数拓扑”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: section-field-algebraic-geometry-6-bezout-s-theorem-and-intersection-theory-21d9148
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“同调群与上同调环”显式引用“Bézout’s Theorem and Intersection Theory（IV.4 §6）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 415
  count: 1
  evidence_en:
  - theorem on intersections of complex algebraic curves (see algebraic geometry [IV.4 §6]). An algebraic curve of degree
    d in CP 2 represents d times the class of a line
- target: concept-projective-space
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“同调群与上同调环”显式引用“射影空间（III.72）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 414
  count: 1
  evidence_en:
  - 'is not hard to show that the cohomology of the complex projective plane [III.72] CP 2 has a basis given by three basic
    submanifolds: a point, which belongs'
- target: section-concept-rings-ideals-modules-1-rings-f9476d9
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“同调群与上同调环”显式引用“Rings（III.81 §1）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 414
  count: 1
  evidence_en:
  - way that, taken together, the cohomology groups of X form a ring [III.81 §1]. (Of course, we could do this for the homology
    groups, but the cohomology groups form
math_content_version: 0.5.0
source_catalog_id: section-field-algebraic-topology-4-homology-groups-and-the-cohomology-ring-66693a7
definition_count: 5
theory_statement_count: 5
formula_count: 40
concept_marker_count: 5
expanded_reference_count: 3
formula_confidence:
  medium: 14
  high: 23
  low: 3
---

# 同调群与上同调环

> English: **Homology Groups and the Cohomology Ring**

## 概览

本节围绕“同调群与上同调环”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“代数拓扑”以及拓扑知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**拓扑**
- 原书位置：**IV.6 §4**
- 书中页码：**389**
- PDF 页码：**412**
- 作者：**Burt Totaro**
- 所属文章：**代数拓扑** / Algebraic Topology

## 核心问题

- 两个空间是否可连续变形为彼此？
- 怎样构造可计算的不变量？
- 局部结构如何拼成整体？

## 直接联系

- **归属** → **代数拓扑**：“同调群与上同调环”是“代数拓扑”之下的原文章节节点。
- **书内交叉引用** → **贝祖定理与交理论**：原书在“同调群与上同调环”中显式指向“贝祖定理与交理论”（聚合 1 次）。
- **书内交叉引用** → **射影空间**：原书在“同调群与上同调环”中显式指向“射影空间”（聚合 1 次）。
- **书内交叉引用** → **环**：原书在“同调群与上同调环”中显式指向“环”（聚合 1 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# Homology Groups and the Cohomology Ring：完整数学理论卡

> English: **Homology Groups and the Cohomology Ring**

## 来源与覆盖

- **原书位置:** IV.6 §4
- **数学分支:** topology
- **定义陈述:** 5
- **理论陈述:** 5
- **公式:** 40
- **概念标记:** 5
- **显式引用:** 3

## 严谨定义与定义性陈述

### D1. Definition 1

- **英文术语:** Definition 1
- **证据位置:** PDF p.412-415; confidence `medium`

**中文结构化表述：** “”的严格含义由下列英文陈述给出。

**原文严谨表述：**

> So the fact that the zeroth homology group of the torus is isomorphic to Z means that the torus is connected.

### D2. [f()]

- **英文术语:** [f(A)]
- **证据位置:** PDF p.412-415; confidence `high`

**中文结构化表述：** “[f()]”按英文陈述中的等式、集合或公理条件定义。

**原文严谨表述：**

> Another important property of homology groups is that they are “functorial” in the sense that a continuous map f from a space X to a space Y leads in a natural way to a homomorphism f ∗ from H i (X) to H i (Y) for each i : f ∗ ([A]) is defined to be [f(A)].

### D3. 上同调群

- **英文术语:** cohomology group
- **证据位置:** PDF p.412-415; confidence `medium`

**中文结构化表述：** “上同调群”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> Then we define the i th cohomology group H i (X) to be the homology group H n - i (X).

### D4. Definition 4

- **英文术语:** Definition 4
- **证据位置:** PDF p.412-415; confidence `medium`

**中文结构化表述：** “”的严格含义由下列英文陈述给出。

**原文严谨表述：**

> (This means that the dimension of S is n - i.) We write [S] for the corresponding cohomology class.

### D5. 交

- **英文术语:** intersection
- **证据位置:** PDF p.412-415; confidence `medium`

**中文结构化表述：** “交”的严格含义由下列英文陈述给出。

**原文严谨表述：**

> For complex submanifolds of a complex manifold, intersection numbers are always + 1, not - 1, and so this means that D and E meet in exactly de points.


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. mathematical-expression · PDF p.413 · `medium`

$$
\mathbb{Z}\mathbb{Z}//22 \mathbb{Z}\mathbb{Z}//22
$$

- **原始转写:** `ZZ//22ZZ//22`
- **英文上下文:** Z π4 Z/2 Z/4 × Z/3
- **转写说明:** fragment, residual prose, or long multi-line expression

### F2. mathematical-expression · PDF p.413 · `medium`

$$
\mathbb{Z}/2
$$

- **原始转写:** `Z/2`
- **英文上下文:** Z/2 Z/4 × Z/3
- **转写说明:** fragment, residual prose, or long multi-line expression

### F3. mathematical-expression · PDF p.413 · `medium`

$$
\mathbb{Z}/4 \times \mathbb{Z}/3 \mathbb{Z}/4 \times \mathbb{Z}/3
$$

- **原始转写:** `Z/4 × Z/3Z/4 × Z/3`
- **英文上下文:** Z/2 π6
- **转写说明:** fragment, residual prose, or long multi-line expression

### F4. mathematical-expression · PDF p.413 · `medium`

$$
\mathbb{Z}\mathbb{Z}//22 \mathbb{Z}/2
$$

- **原始转写:** `ZZ//22Z/2`
- **英文上下文:** S9 Z Z/8 × Z/3
- **转写说明:** fragment, residual prose, or long multi-line expression

### F5. mathematical-expression · PDF p.413 · `medium`

$$
\mathbb{Z}/2 \mathbb{Z}/2 \mathbb{Z} \times \mathbb{Z}/4 \times \mathbb{Z}/3
$$

- **原始转写:** `Z/2Z/2Z × Z/4 × Z/3`
- **英文上下文:** π6 π7 π8 Z/2
- **转写说明:** fragment, residual prose, or long multi-line expression

### F6. mathematical-expression · PDF p.413 · `medium`

$$
\mathbb{Z}/2 \mathbb{Z}/2 \mathbb{Z}/2 \times \mathbb{Z}/2
$$

- **原始转写:** `Z/2Z/2Z/2 × Z/2`
- **英文上下文:** Z × Z/4 × Z/3 π8 π9 Z/3
- **转写说明:** fragment, residual prose, or long multi-line expression

### F7. mathematical-expression · PDF p.413 · `medium`

$$
\mathbb{Z}/2 \mathbb{Z}/2
$$

- **原始转写:** `Z/2Z/2`
- **英文上下文:** Z Z/8 × Z/3 Z/2
- **转写说明:** fragment, residual prose, or long multi-line expression

### F8. mathematical-expression · PDF p.413 · `medium`

$$
\mathbb{Z}/8 \times \mathbb{Z}/3
$$

- **原始转写:** `Z/8 × Z/3`
- **英文上下文:** Z/2 Z
- **转写说明:** fragment, residual prose, or long multi-line expression

### F9. mathematical-expression · PDF p.413 · `medium`

$$
\mathbb{Z}/2 \mathbb{Z}/8 \times \mathbb{Z}/3
$$

- **原始转写:** `Z/2Z/8 × Z/3`
- **英文上下文:** Z/2 Z
- **转写说明:** fragment, residual prose, or long multi-line expression

### F10. mathematical-expression · PDF p.413 · `medium`

$$
\mathbb{Z}/3 \mathbb{Z}/3 \mathbb{Z}/2 \times \mathbb{Z}/2
$$

- **原始转写:** `Z/3Z/3Z/2 × Z/2`
- **英文上下文:** Z/2 × Z/2 π9 π10 Z/3 × Z/5
- **转写说明:** fragment, residual prose, or long multi-line expression

### F11. mathematical-expression · PDF p.413 · `medium`

$$
\mathbb{Z}/3 \times \mathbb{Z}/5 \mathbb{Z}/3 \times \mathbb{Z}/5 \mathbb{Z}/8 \times \mathbb{Z}/3 \times \mathbb{Z}/3
$$

- **原始转写:** `Z/3 × Z/5Z/3 × Z/5Z/8 × Z/3 × Z/3`
- **英文上下文:** Z/2 × Z/2 π10 A Figure 9 The circle A represents zero
- **转写说明:** fragment, residual prose, or long multi-line expression

### F12. definition · PDF p.413 · `medium`

$$
\mathbb{Z}/8 \times \mathbb{Z}/3 \mathbb{Z}/2 \mathbb{Z}/2
$$

- **原始转写:** `Z/8 × Z/3Z/2Z/2`
- **英文上下文:** Z Z/2 ogy class of [A ∪B]. (More generally, the definition of homology allows us to add up any collection of sub-
- **转写说明:** fragment, residual prose, or long multi-line expression

### F13. definition · PDF p.413 · `medium`

$$
[A \cup B]
$$

- **原始转写:** `[A ∪B]`
- **英文上下文:** ogy class of [A ∪B]. (More generally, the definition of
- **转写说明:** fragment, residual prose, or long multi-line expression

### F14. mathematical-expression · PDF p.413 · `high`

$$
H_{i}(S^{n} )
$$

- **原始转写:** `Hi(Sn)`
- **英文上下文:** ogy groups of a sphere, Hi(Sn), are isomorphic to the
- **转写说明:** clean mathematical typography

### F15. mathematical-expression · PDF p.413 · `high`

$$
H_{i}(S^{1}\times S^{1})
$$

- **原始转写:** `Hi(S1×S1)`
- **英文上下文:** Hi(S1×S1) are isomorphic to Z for i = 0, to Z2for i = 1,
- **转写说明:** clean mathematical typography

### F16. equation-or-identity · PDF p.413 · `high`

$$
i = 1,
$$

- **原始转写:** `i = 1,`
- **英文上下文:** Hi(S1×S1) are isomorphic to Z for i = 0, to Z2for i = 1,
- **转写说明:** clean mathematical typography

### F17. mathematical-expression · PDF p.413 · `high`

$$
(n + 1)
$$

- **原始转写:** `(n + 1)`
- **英文上下文:** a compact oriented (n + 1)-dimensional submanifold
- **转写说明:** clean mathematical typography

### F18. definition · PDF p.413 · `high`

$$
[\partial B] = 0 in H_{n}(X)
$$

- **原始转写:** `[∂B] = 0 in Hn(X)`
- **英文上下文:** of X with a boundary, then this boundary ∂B will be equivalent to zero (which is the same as saying that The group operation is easy to define: if A and B are two disjoint submanifolds of X, giving rise to homol-
- **转写说明:** clean mathematical typography

### F19. mathematical-expression · PDF p.413 · `high`

$$
[A] + [B]
$$

- **原始转写:** `[A] + [B]`
- **英文上下文:** ogy classes [A] and [B], then [A] + [B] is the homol-
- **转写说明:** clean mathematical typography

### F20. mathematical-expression · PDF p.414 · `high`

$$
\pi _{2}(S^{1} \times S^{1})
$$

- **原始转写:** `π2(S1× S1)`
- **英文上下文:** π2(S1× S1) is the trivial group: there are no interest-
- **转写说明:** clean mathematical typography

### F21. equation-or-identity · PDF p.414 · `high`

$$
Aand^{2}= B A_{2} \cdot = A B^{\\text{prime}} \cdot = B 0,_{\\text{prime}} A= 0. \cdot B = [point],
$$

- **原始转写:** `Aand2= B A2 ·= A B′ ·= B 0,′ A= 0. · B = [point],`
- **英文上下文:** B\int B
- **转写说明:** clean mathematical typography

### F22. mathematical-expression · PDF p.414 · `high`

$$
[A] \in H^{i}(X)
$$

- **原始转写:** `[A] ∈Hi(X)`
- **英文上下文:** a so-called graded ring. In particular, if [A] ∈Hi(X)
- **转写说明:** clean mathematical typography

### F23. mathematical-expression · PDF p.414 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
[B] \in H^{j}(X), then [A] \cdot [B] \in H^{i + j} (X).)
```

- **原始转写:** `[B] ∈Hj(X), then [A] · [B] ∈Hi+j(X).)`
- **英文上下文:** a so-called graded ring. In particular, if [A] ∈Hi(X) X to a space Y leads in a natural way to a homomorphism f∗from Hi(X) to Hi(Y) for each i: f∗([A]) is The multiplication of cohomology classes has a rich
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F24. definition · PDF p.414 · `high`

$$
f_{\ast} from H_{i}(X) to H_{i}(Y)
$$

- **原始转写:** `f∗from Hi(X) to Hi(Y)`
- **英文上下文:** X to a space Y leads in a natural way to a homomorand [B] ∈Hj(X), then [A] · [B] ∈Hi+j(X).) The multiplication of cohomology classes has a rich defined to be [f(A)]. In other words, f∗([A]) is the
- **转写说明:** clean mathematical typography

### F25. definition · PDF p.414 · `high`

$$
i: f_{\ast}([A])
$$

- **原始转写:** `i: f∗([A])`
- **英文上下文:** X to a space Y leads in a natural way to a homomorand [B] ∈Hj(X), then [A] · [B] ∈Hi+j(X).) The multiplication of cohomology classes has a rich defined to be [f(A)]. In other words, f∗([A]) is the
- **转写说明:** clean mathematical typography

### F26. definition · PDF p.414 · `high`

$$
f_{\ast}([A])
$$

- **原始转写:** `f∗([A])`
- **英文上下文:** defined to be [f(A)]. In other words, f∗([A]) is the
- **转写说明:** clean mathematical typography

### F27. definition · PDF p.414 · `high`

$$
H^{i}(X)
$$

- **原始转写:** `Hi(X)`
- **英文上下文:** define the ith cohomology group Hi(X) to be the
- **转写说明:** clean mathematical typography

### F28. mathematical-expression · PDF p.414 · `high`

$$
H_{n - i} (X)
$$

- **原始转写:** `Hn-i(X)`
- **英文上下文:** homology group Hn-i(X). Thus, one way to write down
- **转写说明:** clean mathematical typography

### F29. mathematical-expression · PDF p.414 · `high`

$$
H^{i + j} (X)
$$

- **原始转写:** `Hi+j(X)`
- **英文上下文:** S ∩T in Hi+j(X). (In addition, the submanifold S ∩T
- **转写说明:** clean mathematical typography

### F30. mathematical-expression · PDF p.414 · `high`

$$
H^{4}(CP^{2})
$$

- **原始转写:** `H4(CP2)`
- **英文上下文:** to H4(CP2) because it is a submanifold of codimen-
- **转写说明:** clean mathematical typography

### F31. equation-or-identity · PDF p.414 · `high`

$$
CP^{1} = S^{2}
$$

- **原始转写:** `CP1= S2`
- **英文上下文:** sion 4; a complex projective line CP1= S2, which
- **转写说明:** clean mathematical typography

### F32. mathematical-expression · PDF p.414 · `high`

$$
H^{2}(CP^{2})
$$

- **原始转写:** `H2(CP2)`
- **英文上下文:** belongs to H2(CP2); and the whole manifold CP2, which
- **转写说明:** clean mathematical typography

### F33. mathematical-expression · PDF p.414 · `high`

$$
H^{0}(CP^{2})
$$

- **原始转写:** `H0(CP2)`
- **英文上下文:** is in H0(CP2) and represents the identity element 1 of
- **转写说明:** clean mathematical typography

### F34. equation-or-identity · PDF p.414 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
[CP^{1}][CP^{1}] = [
```

- **原始转写:** `[CP1][CP1] = [`
- **英文上下文:** ring is described by saying that [CP1][CP1] = [point],
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F35. mathematical-expression · PDF p.415 · `medium`

$$
[D \cap E]
$$

- **原始转写:** `[D ∩E]`
- **英文上下文:** cohomology class [D ∩E] equals
- **转写说明:** fragment, residual prose, or long multi-line expression

### F36. equation-or-identity · PDF p.415 · `high`

$$
[D] \cdot [E] = (d[CP^{1}])(e[CP^{1}]) = de[point].
$$

- **原始转写:** `[D] · [E] = (d[CP1])(e[CP1]) = de[point].`
- **英文上下文:** and E of degrees d and e meet transversely, then the cohomology class [D ∩E] equals For complex submanifolds of a complex manifold, intersection numbers are always +1, not -1, and so this
- **转写说明:** clean mathematical typography

### F37. mathematical-expression · PDF p.415 · `high`

$$
f : S^{3} \to S^{2}
$$

- **原始转写:** `f : S3→S2`
- **英文上下文:** least when i > 0. The Hopf map f : S3→S2also
- **转写说明:** clean mathematical typography

### F38. mathematical-expression · PDF p.415 · `high`

$$
H^{2}(Y)
$$

- **原始转写:** `H2(Y)`
- **英文上下文:** ular, the product of any element of H2(Y) with itself is
- **转写说明:** clean mathematical typography

### F39. equation-or-identity · PDF p.415 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
[CP^{1}][CP^{1}] =
```

- **原始转写:** `[CP1][CP1] =`
- **英文上下文:** zero, unlike what happens in CP2where [CP1][CP1] =
- **转写说明:** expression appears truncated

### F40. mathematical-expression · PDF p.415 · `high`

$$
\pi _{3}(S^{2})
$$

- **原始转写:** `π3(S2)`
- **英文上下文:** [point]. Therefore f is nonzero in π3(S2). A more care-
- **转写说明:** clean mathematical typography


## 定理、命题与理论陈述

### T1. 理论陈述 · PDF p.412-415 · `medium`

**中文导读：** 这是“Homology Groups and the Cohomology Ring”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Algebraic Topology π 2 (S 1 × S 1) is the trivial group: there are no interesting maps from the 2-sphere to the 2-torus, but homology shows that there are interesting maps from other closed 2-manifolds to the 2-torus.

### T2. 理论陈述 · PDF p.412-415 · `medium`

**中文导读：** 这是“Homology Groups and the Cohomology Ring”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> By moving S slightly (which does not change its class in H i (X)) we can assume that S and T intersect transversely, which implies that the intersection of S and T is a smooth submanifold of codimension i + j in X.

### T3. 公式性陈述 · PDF p.412-415 · `medium`

**中文导读：** 这是“Homology Groups and the Cohomology Ring”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> For another example, it is not hard to show that the cohomology of the complex projective plane [III.72] CP 2 has a basis given by three basic submanifolds: a point, which belongs to H 4 (CP 2) because it is a submanifold of codimension 4; a complex projective line CP 1 = S 2, which belongs to H 2 (CP 2); and the whole manifold CP 2, which is in H 0 (CP 2) and represents the identity element 1 of the cohomology ring.

### T4. 定理 · PDF p.412-415 · `high`

**中文导读：** 这是“Homology Groups and the Cohomology Ring”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> First of all, it implies Bézout’s theorem on intersections of complex algebraic curves (see algebraic geometry [IV.4 §6]).

### T5. 理论陈述 · PDF p.412-415 · `medium`

**中文导读：** 这是“Homology Groups and the Cohomology Ring”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> A more careful version of this argument shows that π 3 (S 2) is isomorphic to the integers, and the Hopf map f : S 3 → S 2 is a generator of this group.


## 数学概念清单

- **Abelian — Abelian** · PDF p.413
- **graded — graded** · PDF p.414
- **交 — intersection** · PDF p.414
- **上同调群 — cohomology group** · PDF p.414
- **[f()] — [f(A)]** · PDF p.412

## 展开的原书交叉引用

### R1. 射影空间 (III.72)

- **对应英文:** Projective Space
- **图谱节点:** `concept-projective-space`
- **出现次数:** 1
- **证据 PDF 页:** 414
> 原文在 PDF 第 414 页显式引用“射影空间（III.72）”。

### R2. Rings (III.81 §1)

- **对应英文:** Rings
- **图谱节点:** `section-concept-rings-ideals-modules-1-rings-f9476d9`
- **出现次数:** 1
- **证据 PDF 页:** 414
> 原文在 PDF 第 414 页显式引用“Rings（III.81 §1）”。

### R3. Bézout’s Theorem and Intersection Theory (IV.4 §6)

- **对应英文:** Bézout’s Theorem and Intersection Theory
- **图谱节点:** `section-field-algebraic-geometry-6-bezout-s-theorem-and-intersection-theory-21d9148`
- **出现次数:** 1
- **证据 PDF 页:** 415
> 原文在 PDF 第 415 页显式引用“Bézout’s Theorem and Intersection Theory（IV.4 §6）”。


## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
