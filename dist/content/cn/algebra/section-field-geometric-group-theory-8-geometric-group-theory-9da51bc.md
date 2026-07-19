---
id: section-field-geometric-group-theory-8-geometric-group-theory-9da51bc
lang: cn
name: 几何群论
name_other: Geometric Group Theory
name_cn: 几何群论
name_en: Geometric Group Theory
kind: section
kind_label: 原文章节
branch: algebra
branch_name: 代数
summary: 本节围绕“几何群论”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“几何与组合群论”以及代数知识体系中的位置。
summary_cn: 本节围绕“几何群论”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“几何与组合群论”以及代数知识体系中的位置。
summary_en: Within “Geometric and Combinatorial Group Theory,” this section develops the topic's definitions, questions, examples,
  and conceptual relationships for “Geometric Group Theory.” It is indexed as part of Algebra and connected to the source
  hierarchy and every explicit cross-reference detected in the book.
intuition: ''
objects:
- quasi-isometry
- 图 distance
- Milnor-Švarc lemma
- length 空间
- classify 有限生成地生成群 up
- Gromov’s 多项式
- growth 定理
- commutator
- step nilpotent
- nilpotent
key_ideas: []
questions:
- 对象具有怎样的结构？
- 怎样分类对称性？
- 不同结构何时同构？
section: IV.10 §8
book_page: 443
book_page_end: 445
pdf_page: 466
pdf_page_end: 468
author: Martin R. Bridson
status: null
status_cn: null
status_en: null
level: 3
value: 2.45
color: '#f472b6'
keywords:
- 几何群论
- Geometric Group Theory
- IV.10 §8
- 几何与组合群论
- Geometric and Combinatorial Group Theory
- quasi-isometry
- 图 distance
- Milnor-Švarc lemma
- length 空间
- classify 有限生成地生成群 up
- Gromov’s 多项式
- growth 定理
- commutator
- step nilpotent
- nilpotent
source_synopsis_en: ''
outline: []
parent: field-geometric-group-theory
parent_article: field-geometric-group-theory
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: 0968925e7353d938f234f04e7e0f4a3046311846e95486719a926c7f4527d574
source_character_count: 10254
content_path: cn/algebra/section-field-geometric-group-theory-8-geometric-group-theory-9da51bc.md
relations:
- target: field-geometric-group-theory
  type: belongs_to
  label: 归属
  note: “几何群论”是“几何与组合群论”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
math_content_version: 0.5.0
source_catalog_id: section-field-geometric-group-theory-8-geometric-group-theory-9da51bc
definition_count: 4
theory_statement_count: 7
formula_count: 21
concept_marker_count: 10
expanded_reference_count: 0
formula_confidence:
  medium: 1
  high: 17
  low: 3
---

# 几何群论

> English: **Geometric Group Theory**

## 概览

本节围绕“几何群论”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“几何与组合群论”以及代数知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**代数**
- 原书位置：**IV.10 §8**
- 书中页码：**443**
- PDF 页码：**466**
- 作者：**Martin R. Bridson**
- 所属文章：**几何与组合群论** / Geometric and Combinatorial Group Theory

## 核心问题

- 对象具有怎样的结构？
- 怎样分类对称性？
- 不同结构何时同构？

## 直接联系

- **归属** → **几何与组合群论**：“几何群论”是“几何与组合群论”之下的原文章节节点。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# Geometric Group Theory：完整数学理论卡

> English: **Geometric Group Theory**

## 来源与覆盖

- **原书位置:** IV.10 §8
- **数学分支:** algebra
- **定义陈述:** 4
- **理论陈述:** 7
- **公式:** 21
- **概念标记:** 10
- **显式引用:** 0

## 严谨定义与定义性陈述

### D1. Definition 1

- **英文术语:** Definition 1
- **证据位置:** PDF p.466-468; confidence `medium`

**中文结构化表述：** “”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> The action of Z 2 on R 2 consists of isometries on a space with a fine geometric structure, and the quotient (the torus) is compact.

### D2. Definition 2

- **英文术语:** Definition 2
- **证据位置:** PDF p.466-468; confidence `high`

**中文结构化表述：** “”按英文陈述中的等式、集合或公理条件定义。

**原文严谨表述：**

> In the second strand, one regards finitely generated groups as geometric objects in their own right equipped with word metrics, which are defined as follows.

### D3. Definition 3

- **英文术语:** Definition 3
- **证据位置:** PDF p.466-468; confidence `medium`

**中文结构化表述：** “”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> At the other extreme, if Γ is a free group with two generators a and b, say, then f(r) is exponentially large, since all sequences of length r that consist of a s and b s (and not their inverses) give different elements of Γ.

### D4. nilpotent

- **英文术语:** nilpotent
- **证据位置:** PDF p.466-468; confidence `medium`

**中文结构化表述：** nilpotent 的充要条件为：it has a nilpotent subgroup of finite index。

**原文严谨表述：**

> Gromov’s theorem states that a group has polynomial growth if and only if it has a nilpotent subgroup of finite index.


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. mathematical-expression · PDF p.466 · `medium`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
P \equiv ⟨a, b |
```

- **原始转写:** `P ≡⟨a, b |`
- **英文上下文:** by thinking again about the presentation P ≡⟨a, b |
- **转写说明:** fragment, residual prose, or long multi-line expression

### F2. mathematical-expression · PDF p.466 · `high`

$$
aba^{- 1} b^{- 1} \rangle
$$

- **原始转写:** `aba-1b-1⟩`
- **英文上下文:** aba-1b-1⟩of Z. The complex K(P), as we saw earlier,
- **转写说明:** clean mathematical typography

### F3. mathematical-expression · PDF p.466 · `high`

$$
\phi : X \to Y
$$

- **原始转写:** `φ : X →Y`
- **英文上下文:** quasi-isometry from X to Y is a function φ : X →Y
- **转写说明:** clean mathematical typography

### F4. mathematical-expression · PDF p.466 · `high`

$$
(m, n) \in \mathbb{Z}^{2}
$$

- **原始转写:** `(m, n) ∈Z2`
- **英文上下文:** Z2(where the point (m, n) ∈Z2acts as the translation
- **转写说明:** clean mathematical typography

### F5. inequality · PDF p.466 · `high`

$$
cd(x, x^{\\text{prime}}) -ϵ \le
$$

- **原始转写:** `cd(x, x′) -ϵ ⩽`
- **英文上下文:** Z2(where the point (m, n) ∈Z2acts as the translation with the following two properties. First, there are pos- (x, y) ↦(x + m, y + n)): in fact, R2, with an approprid(φ(x), φ(x′)) ⩽Cd(x, x′) + ϵ: this says that φ dis-
- **转写说明:** clean mathematical typography

### F6. mathematical-expression · PDF p.466 · `high`

$$
(x, y) \mapsto (x + m, y + n)
$$

- **原始转写:** `(x, y) ↦(x + m, y + n)`
- **英文上下文:** with the following two properties. First, there are positive constants c, C, and ϵ such that cd(x, x′) -ϵ ⩽ d(φ(x), φ(x′)) ⩽Cd(x, x′) + ϵ: this says that φ disate square tiling, is the universal cover of the torus. If
- **转写说明:** clean mathematical typography

### F7. inequality · PDF p.466 · `high`

$$
d(\phi (x), \phi (x^{\\text{prime}})) \le Cd(x, x^{\\text{prime}}) + ϵ
$$

- **原始转写:** `d(φ(x), φ(x′)) ⩽Cd(x, x′) + ϵ`
- **英文上下文:** itive constants c, C, and ϵ such that cd(x, x′) -ϵ ⩽ (x, y) ↦(x + m, y + n)): in fact, R2, with an appropriate square tiling, is the universal cover of the torus. If torts sufficiently large distances by at most a constant
- **转写说明:** clean mathematical typography

### F8. inequality · PDF p.466 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
d(\phi (x), y) \le C^{′}:
```

- **原始转写:** `d(φ(x), y) ⩽C′:`
- **英文上下文:** factor. Second, there is a constant C′such that for every it forms a copy of Z2, and one can thereby see the large-scale geometry of Z2laid out for us. We can make this says that φ is a “quasi-surjection” in the sense that
- **转写说明:** clean mathematical typography

### F9. mathematical-expression · PDF p.466 · `high`

$$
x \in X
$$

- **原始转写:** `x ∈X`
- **英文上下文:** factor. Second, there is a constant C′such that for every it forms a copy of Z2, and one can thereby see the large-scale geometry of Z2laid out for us. We can make this says that φ is a “quasi-surjection” in the sense that
- **转写说明:** clean mathematical typography

### F10. mathematical-expression · PDF p.466 · `high`

$$
y \in Y
$$

- **原始转写:** `y ∈Y`
- **英文上下文:** factor. Second, there is a constant C′such that for every it forms a copy of Z2, and one can thereby see the large-scale geometry of Z2laid out for us. We can make this says that φ is a “quasi-surjection” in the sense that
- **转写说明:** clean mathematical typography

### F11. definition · PDF p.466 · `high`

$$
\phi :\mathbb{R}^{2} \to \mathbb{Z}^{2}
$$

- **原始转写:** `φ : R2→Z2`
- **英文上下文:** defined earlier. In this case the map φ : R2→Z2
- **转写说明:** clean mathematical typography

### F12. definition · PDF p.466 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
(x, y) to (⌊x⌋, ⌊y⌋) (where ⌊x⌋
```

- **原始转写:** `(x, y) to (⌊x⌋, ⌊y⌋) (where ⌊x⌋`
- **英文上下文:** defined earlier. In this case the map φ : R2→Z2 involves the two main (intertwined) strands of geometric group theory. In the first and more classical strand, largest integer less than or equal to x) is easily seen to
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F13. mathematical-expression · PDF p.466 · `high`

$$
(x^{\\text{prime}}, y^{\\text{prime}})
$$

- **原始转写:** `(x′, y′)`
- **英文上下文:** two points (x, y) and (x′, y′) is at least 10, say, then
- **转写说明:** clean mathematical typography

### F14. mathematical-expression · PDF p.466 · `high`

$$
(⌊x⌋, ⌊y⌋) \text{and} (⌊x^{\\text{prime}}⌋, ⌊y^{\\text{prime}}⌋)
$$

- **原始转写:** `(⌊x⌋, ⌊y⌋) and (⌊x′⌋, ⌊y′⌋)`
- **英文上下文:** the space and the group (as with the action of Z2on the two points (x, y) and (x′, y′) is at least 10, say, then plane in our example, or the action of the fundamental will certainly lie between
- **转写说明:** clean mathematical typography

### F15. mathematical-expression · PDF p.467 · `high`

$$
(2r + 1)^{d}
$$

- **原始转写:** `(2r + 1)d`
- **英文上下文:** not hard to see that f(r) is at most (2r + 1)d(since
- **转写说明:** clean mathematical typography

### F16. mathematical-expression · PDF p.467 · `high`

$$
ghg^{- 1} h^{- 1}
$$

- **原始转写:** `ghg-1h-1`
- **英文上下文:** ghg-1h-1, where g belongs to G and h belongs to H. If
- **转写说明:** clean mathematical typography

### F17. mathematical-expression · PDF p.467 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
\alpha (0).)
```

- **原始转写:** `α(0).)`
- **英文上下文:** element α of ΓΔ to the point of Z2nearest α(0).)
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F18. mathematical-expression · PDF p.467 · `high`

$$
[G, G_{1}]
$$

- **原始转写:** `[G, G1]`
- **英文上下文:** that [G, G1] is trivial. In that case, one says that G is a
- **转写说明:** clean mathematical typography

### F19. equation-or-identity · PDF p.467 · `high`

$$
G_{0} = G \text{and} G_{i + 1} = [G, G_{i}]
$$

- **原始转写:** `G0 = G and Gi+1 = [G, Gi]`
- **英文上下文:** two-step nilpotent group. In general, a k-step nilpotent group G is one where, if you form a sequence by setting tually reach the trivial group, and the first time you do so is at Gk. A nilpotent group is a group that is k-step
- **转写说明:** clean mathematical typography

### F20. equation-or-identity · PDF p.468 · `high`

$$
Γ = \langle a, b | b^{2}a, baba\rangle.
$$

- **原始转写:** `Γ = ⟨a, b | b2a, baba⟩.`
- **英文上下文:** IV.10. Geometric and Combinatorial Group Theory must identify nontrivial invariants of quasi-isometry In this group aba2b represents the identity. How do we
- **转写说明:** clean mathematical typography

### F21. equation-or-identity · PDF p.468 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
aba^{2}b =
```

- **原始转写:** `aba2b =`
- **英文上下文:** Cayley graph. Since aba2b = 1 in the group Γ, we
- **转写说明:** expression appears truncated


## 定理、命题与理论陈述

### T1. 引理 · PDF p.466-468 · `medium`

**中文导读：** 这是“Geometric Group Theory”条目中的引理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> A fundamental fact, discovered independently by many people and often called the Milnor-Švarc lemma, provides a crucial link between the two main strands of geometric group theory.

### T2. 引理 · PDF p.466-468 · `medium`

**中文导读：** 这是“Geometric Group Theory”条目中的引理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> The Milnor-Švarc lemma states that if a group Γ acts “properly discontinuously” as a set of isometries of a length space X, and if the quotient is compact, then Γ is finitely generated and quasi-isometric to X (for any choice of word metric).

### T3. 定理 · PDF p.466-468 · `high`

**中文导读：** 这是“Geometric Group Theory”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> At the heart of this result is Gromov’s polynomialgrowth theorem, a landmark theorem published in IV.

### T4. 定理 · PDF p.466-468 · `high`

**中文导读：** 这是“Geometric Group Theory”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> This theorem concerns the number of points within a distance r of the identity in a finitely generated group Γ.

### T5. 公式性陈述 · PDF p.466-468 · `medium`

**中文导读：** 这是“Geometric Group Theory”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> If G is Abelian, then [G, H] contains just the identity.

### T6. 公式性陈述 · PDF p.466-468 · `medium`

**中文导读：** 这是“Geometric Group Theory”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> If G is not Abelian, then [G, G] forms a group G 1 that contains other elements besides the identity, but it may be that [G, G 1] is trivial.

### T7. 定理 · PDF p.466-468 · `high`

**中文导读：** 这是“Geometric Group Theory”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Gromov’s theorem states that a group has polynomial growth if and only if it has a nilpotent subgroup of finite index.


## 数学概念清单

- **quasi-isometry — quasi-isometry** · PDF p.466
- **图 distance — graph distance** · PDF p.466
- **Milnor-Švarc lemma — Milnor-Švarc lemma** · PDF p.467
- **length 空间 — length space** · PDF p.467
- **classify 有限生成地生成群 up — classify finitely generated groups up to** · PDF p.467
- **Gromov’s 多项式 — Gromov’s polynomial-** · PDF p.467
- **growth 定理 — growth theorem** · PDF p.467
- **commutator — commutator** · PDF p.467
- **step nilpotent — -step nilpotent** · PDF p.467
- **nilpotent — nilpotent** · PDF p.467

## 展开的原书交叉引用

本条目没有检测到显式方括号交叉引用。

## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
