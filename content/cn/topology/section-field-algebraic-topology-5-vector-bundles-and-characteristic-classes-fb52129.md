---
id: section-field-algebraic-topology-5-vector-bundles-and-characteristic-classes-fb52129
lang: cn
name: 向量丛与特征类
name_other: Vector Bundles and Characteristic Classes
name_cn: 向量丛与特征类
name_en: Vector Bundles and Characteristic Classes
kind: section
kind_label: 原文章节
branch: topology
branch_name: 拓扑
summary: 本节围绕“向量丛与特征类”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“代数拓扑”以及拓扑知识体系中的位置。
summary_cn: 本节围绕“向量丛与特征类”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“代数拓扑”以及拓扑知识体系中的位置。
summary_en: Within “Algebraic Topology,” this section develops the topic's definitions, questions, examples, and conceptual
  relationships for “Vector Bundles and Characteristic Classes.” It is indexed as part of Topology and connected to the source
  hierarchy and every explicit cross-reference detected in the book.
intuition: ''
objects:
- fiber
- over
- fiber bundle
- base 空间
- total 空间
- vector
- bundle
- rank
- 直线 bundle
- nontrivial
- Euler characteristic
- tangent
- section
- vector 域
- characteristic
- classes
- 欧拉
- class
- 复
- Chern classes
- Pontrya
- gin classes
key_ideas: []
questions:
- 两个空间是否可连续变形为彼此？
- 怎样构造可计算的不变量？
- 局部结构如何拼成整体？
section: IV.6 §5
book_page: 392
book_page_end: 394
pdf_page: 415
pdf_page_end: 417
author: Burt Totaro
status: null
status_cn: null
status_en: null
level: 3
value: 2.45
color: '#2dd4bf'
keywords:
- 向量丛与特征类
- Vector Bundles and Characteristic Classes
- IV.6 §5
- 代数拓扑
- Algebraic Topology
- fiber
- over
- fiber bundle
- base 空间
- total 空间
- vector
- bundle
- rank
- 直线 bundle
- nontrivial
- Euler characteristic
- tangent
- section
- vector 域
- characteristic
- classes
- 欧拉
- class
- 复
- Chern classes
- Pontrya
- gin classes
source_synopsis_en: ''
outline: []
parent: field-algebraic-topology
parent_article: field-algebraic-topology
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: 8d15cb4b4c65fea3c09d9a871284ad027b1480b5b8ce933ecb820eff53fdc20a
source_character_count: 7693
content_path: cn/topology/section-field-algebraic-topology-5-vector-bundles-and-characteristic-classes-fb52129.md
relations:
- target: field-algebraic-topology
  type: belongs_to
  label: 归属
  note: “向量丛与特征类”是“代数拓扑”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: section-field-differential-topology-2-5-dimension-4-f80495a
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“向量丛与特征类”显式引用“Dimension 4（IV.7 §2.5）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 417
  count: 1
  evidence_en:
  - fails badly in dimension 4, as Donaldson discovered in the 1980s (see differential topology [IV.7 §2.5]). K -Theory and
    Generalized
math_content_version: 0.5.0
source_catalog_id: section-field-algebraic-topology-5-vector-bundles-and-characteristic-classes-fb52129
definition_count: 9
theory_statement_count: 5
formula_count: 21
concept_marker_count: 22
expanded_reference_count: 1
formula_confidence:
  high: 15
  low: 1
  medium: 5
---

# 向量丛与特征类

> English: **Vector Bundles and Characteristic Classes**

## 概览

本节围绕“向量丛与特征类”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“代数拓扑”以及拓扑知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**拓扑**
- 原书位置：**IV.6 §5**
- 书中页码：**392**
- PDF 页码：**415**
- 作者：**Burt Totaro**
- 所属文章：**代数拓扑** / Algebraic Topology

## 核心问题

- 两个空间是否可连续变形为彼此？
- 怎样构造可计算的不变量？
- 局部结构如何拼成整体？

## 直接联系

- **归属** → **代数拓扑**：“向量丛与特征类”是“代数拓扑”之下的原文章节节点。
- **书内交叉引用** → **四维**：原书在“向量丛与特征类”中显式指向“四维”（聚合 1 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# Vector Bundles and Characteristic Classes：完整数学理论卡

> English: **Vector Bundles and Characteristic Classes**

## 来源与覆盖

- **原书位置:** IV.6 §5
- **数学分支:** topology
- **定义陈述:** 9
- **理论陈述:** 5
- **公式:** 21
- **概念标记:** 22
- **显式引用:** 1

## 严谨定义与定义性陈述

### D1. fiber bundle

- **英文术语:** fiber bundle
- **证据位置:** PDF p.415-417; confidence `medium`

**中文结构化表述：** “fiber bundle”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> We say that p is a fiber bundle, with fiber F, if every fiber of p is homeomorphic to the same space F.

### D2. total 空间

- **英文术语:** total space
- **证据位置:** PDF p.415-417; confidence `medium`

**中文结构化表述：** “total 空间”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> We call B the base space and E the total space.

### D3. vector

- **英文术语:** vector
- **证据位置:** PDF p.415-417; confidence `high`

**中文结构化表述：** 原文将该对象命名为“vector”；严格条件见英文陈述。

**原文严谨表述：**

> This dimension is called the rank of the vector bundle.

### D4. 直线 bundle

- **英文术语:** line bundle
- **证据位置:** PDF p.415-417; confidence `medium`

**中文结构化表述：** “直线 bundle”的严格含义由下列英文陈述给出。

**原文严谨表述：**

> A line bundle means a vector bundle of rank 1; for example, we can view the Möbius strip (not including its boundary) as a line bundle over the circle S 1.

### D5. fiber bundle

- **英文术语:** fiber bundle
- **证据位置:** PDF p.415-417; confidence `medium`

**中文结构化表述：** “fiber bundle”的严格含义由下列英文陈述给出。

**原文严谨表述：**

> For any fiber bundle, a section means a continuous map from the base space B to the total space E that maps each point x in B to some point in the fiber over x.

### D6. vector 域

- **英文术语:** vector field
- **证据位置:** PDF p.415-417; confidence `high`

**中文结构化表述：** 原文将该对象命名为“vector 域”；严格条件见英文陈述。

**原文严谨表述：**

> A section of the tangent bundle of a manifold is called a vector field.

### D7. vector 域

- **英文术语:** vector field
- **证据位置:** PDF p.415-417; confidence `medium`

**中文结构化表述：** vector 域 的充要条件为：we can find n vector fields that are linearly independent at every point of M 。

**原文严谨表述：**

> The tangent bundle of an n -manifold M is trivial if and only if we can find n vector fields that are linearly independent at every point of M.

### D8. Euler characteristic

- **英文术语:** Euler characteristic
- **证据位置:** PDF p.415-417; confidence `high`

**中文结构化表述：** 原文将该对象命名为“Euler characteristic”；严格条件见英文陈述。

**原文严谨表述：**

> Since the dimension of TM is precisely double that of M, the discussion of intersection numbers in section 1 gives a well-defined integer M 2 = M · M, the self-intersection number of M inside TM; this is called the Euler characteristic χ(M).

### D9. Chern classes

- **英文术语:** Chern classes
- **证据位置:** PDF p.415-417; confidence `high`

**中文结构化表述：** “Chern classes”按英文陈述中的等式、集合或公理条件定义。

**原文严谨表述：**

> The Pontryagin classes of a real vector bundle are defined to be the Chern classes of the associated complex vector bundle.


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. mathematical-expression · PDF p.415 · `high`

$$
p : E \to B
$$

- **原始转写:** `p : E →B`
- **英文上下文:** in B, and p : E →B is a continuous map, then the fiber
- **转写说明:** clean mathematical typography

### F2. mathematical-expression · PDF p.416 · `high`

$$
S^{1} \times \mathbb{R}
$$

- **原始转写:** `S1× R`
- **英文上下文:** trivial line bundle S1× R. (There are many ways of con-
- **转写说明:** clean mathematical typography

### F3. equation-or-identity · PDF p.416 · `high`

$$
M^{2} = M \cdot M
$$

- **原始转写:** `M2= M · M`
- **英文上下文:** M2= M · M, the self-intersection number of M inside
- **转写说明:** clean mathematical typography

### F4. inequality · PDF p.416 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
\le x \le 1}
```

- **原始转写:** `⩽x ⩽1}`
- **英文上下文:** structing it: one is to take the strip {(x, y) : 0 ⩽x ⩽1}
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F5. mathematical-expression · PDF p.416 · `medium`

$$
(0, y)
$$

- **原始转写:** `(0, y)`
- **英文上下文:** and identify each point (0, y) with the point (1, -y).
- **转写说明:** fragment, residual prose, or long multi-line expression

### F6. mathematical-expression · PDF p.416 · `medium`

$$
(1, -y).
$$

- **原始转写:** `(1, -y).`
- **英文上下文:** and identify each point (0, y) with the point (1, -y).
- **转写说明:** fragment, residual prose, or long multi-line expression

### F7. mathematical-expression · PDF p.416 · `medium`

$$
(1, 0)
$$

- **原始转写:** `(1, 0)`
- **英文上下文:** (x, 0), which is a circle since (0, 0) and (1, 0) have been
- **转写说明:** fragment, residual prose, or long multi-line expression

### F8. mathematical-expression · PDF p.416 · `medium`

$$
(x, 0)
$$

- **原始转写:** `(x, 0)`
- **英文上下文:** (x, 0), which is a circle since (0, 0) and (1, 0) have been
- **转写说明:** fragment, residual prose, or long multi-line expression

### F9. mathematical-expression · PDF p.416 · `medium`

$$
(0, 0)
$$

- **原始转写:** `(0, 0)`
- **英文上下文:** (x, 0), which is a circle since (0, 0) and (1, 0) have been
- **转写说明:** fragment, residual prose, or long multi-line expression

### F10. mathematical-expression · PDF p.416 · `high`

$$
TM \to M
$$

- **原始转写:** `TM →M`
- **英文上下文:** bundle TM →M is a vector bundle of rank n. We can
- **转写说明:** clean mathematical typography

### F11. mathematical-expression · PDF p.416 · `high`

$$
M \times \mathbb{R}^{N}
$$

- **原始转写:** `M × RN`
- **英文上下文:** TM is the subspace of M × RNof pairs (x, v) such that
- **转写说明:** clean mathematical typography

### F12. definition · PDF p.416 · `high`

$$
H^{n} (X)
$$

- **原始转写:** `Hn(X)`
- **英文上下文:** define a cohomology class χ(E) in Hn(X), the Euler
- **转写说明:** clean mathematical typography

### F13. mathematical-expression · PDF p.416 · `high`

$$
S^{1} \times S^{1}
$$

- **原始转写:** `S1× S1`
- **英文上下文:** like the circle S1and the torus S1× S1, do have trivial
- **转写说明:** clean mathematical typography

### F14. equation-or-identity · PDF p.416 · `high`

$$
H^{n} (X) =\mathbb{Z}
$$

- **原始转写:** `Hn(X) = Z`
- **英文上下文:** class of the tangent bundle in Hn(X) = Z is the Euler
- **转写说明:** clean mathematical typography

### F15. mathematical-expression · PDF p.417 · `high`

$$
c_{1}(E),..., c_{n}(E)
$$

- **原始转写:** `c1(E),..., cn(E)`
- **英文上下文:** the Chern classes of E are a sequence c1(E),..., cn(E)
- **转写说明:** clean mathematical typography

### F16. mathematical-expression · PDF p.417 · `high`

$$
c_{i}(E)
$$

- **原始转写:** `ci(E)`
- **英文上下文:** of cohomology classes on X, with ci(E) belonging to
- **转写说明:** clean mathematical typography

### F17. mathematical-expression · PDF p.417 · `high`

$$
H^{2 i} (X)
$$

- **原始转写:** `H2i(X)`
- **英文上下文:** H2i(X), which all vanish if the bundle is trivial. The
- **转写说明:** clean mathematical typography

### F18. mathematical-expression · PDF p.417 · `high`

$$
c_{n}(E)
$$

- **原始转写:** `cn(E)`
- **英文上下文:** top Chern class, cn(E), is simply the Euler class of E:
- **转写说明:** clean mathematical typography

### F19. inequality · PDF p.417 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
\le j \le n,
```

- **原始转写:** `⩽j ⩽n,`
- **英文上下文:** classes have a similar interpretation. For any 1 ⩽j ⩽n,
- **转写说明:** clean mathematical typography

### F20. mathematical-expression · PDF p.417 · `high`

$$
(n + 1 -j)
$$

- **原始转写:** `(n + 1 -j)`
- **英文上下文:** have codimension 2(n + 1 -j) (assuming, for example,
- **转写说明:** clean mathematical typography

### F21. mathematical-expression · PDF p.417 · `high`

$$
c_{n + 1 - j} (E)
$$

- **原始转写:** `cn+1-j(E)`
- **英文上下文:** that X is a manifold). The Chern class cn+1-j(E) is pre-
- **转写说明:** clean mathematical typography


## 定理、命题与理论陈述

### T1. 定理 · PDF p.415-417 · `high`

**中文导读：** 这是“Vector Bundles and Characteristic Classes”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Figure 13 The hairy ball theorem.

### T2. 定理 · PDF p.415-417 · `high`

**中文导读：** 这是“Vector Bundles and Characteristic Classes”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> This is a famous theorem of topology known as the “hairy ball theorem”: it is impossible to comb the hair on a coconut (see figure 13).

### T3. 定理 · PDF p.415-417 · `high`

**中文导读：** 这是“Vector Bundles and Characteristic Classes”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> One of the inspirations for the theory of characteristic classes was the Gauss-Bonnet theorem, generalized to all dimensions in the 1940s.

### T4. 定理 · PDF p.415-417 · `high`

**中文导读：** 这是“Vector Bundles and Characteristic Classes”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> The theorem expresses the Euler characteristic of a closed manifold with a Riemannian metric as the integral over the manifold of a certain curvature function.

### T5. 定理 · PDF p.415-417 · `high`

**中文导读：** 这是“Vector Bundles and Characteristic Classes”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> A triumph of differential topology is Sullivan’s 1977 theorem that there are only finitely many smooth closed simply connected manifolds of dimension at least 5 with any given homotopy type and given Pontryagin classes of the tangent bundle.


## 数学概念清单

- **fiber — fiber** · PDF p.415
- **over — over** · PDF p.415
- **fiber bundle — fiber bundle** · PDF p.415
- **base 空间 — base space** · PDF p.415
- **total 空间 — total space** · PDF p.415
- **vector — vector** · PDF p.415
- **bundle — bundle** · PDF p.415
- **rank — rank** · PDF p.416
- **直线 bundle — line bundle** · PDF p.416
- **nontrivial — nontrivial** · PDF p.416
- **Euler characteristic — Euler characteristic** · PDF p.416
- **tangent — tangent** · PDF p.416
- **section — section** · PDF p.416
- **vector 域 — vector field** · PDF p.416
- **characteristic — characteristic** · PDF p.416
- **classes — classes** · PDF p.416
- **欧拉 — Euler** · PDF p.416
- **class — class** · PDF p.416
- **复 — complex** · PDF p.417
- **Chern classes — Chern classes** · PDF p.417
- **Pontrya — Pontrya-** · PDF p.417
- **gin classes — gin classes** · PDF p.417

## 展开的原书交叉引用

### R1. Dimension 4 (IV.7 §2.5)

- **对应英文:** Dimension 4
- **图谱节点:** `section-field-differential-topology-2-5-dimension-4-f80495a`
- **出现次数:** 1
- **证据 PDF 页:** 417
> 原文在 PDF 第 417 页显式引用“Dimension 4（IV.7 §2.5）”。


## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
