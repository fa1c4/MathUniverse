---
id: section-field-dynamics-2-5-julia-sets-of-polynomials-d78ec94
lang: cn
name: 多项式的 Julia 集
name_other: Julia Sets of Polynomials
name_cn: 多项式的 Julia 集
name_en: Julia Sets of Polynomials
kind: section
kind_label: 原文章节
branch: dynamics-pde
branch_name: 微分方程与动力系统
summary: 本节围绕“多项式的 Julia 集”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“动力系统”以及微分方程与动力系统知识体系中的位置。
summary_cn: 本节围绕“多项式的 Julia 集”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“动力系统”以及微分方程与动力系统知识体系中的位置。
summary_en: Within “Dynamics,” this section develops the topic's definitions, questions, examples, and conceptual relationships
  for “Julia Sets of Polynomials.” It is indexed as part of Differential Equations & Dynamics and connected to the source
  hierarchy and every explicit cross-reference detected in the book.
intuition: ''
objects:
- attracting basin
- filled Julia 集合
- Julia 集合
- Siegel disk
- Fatou 集合
- Fatou
- component
- 正态族
key_ideas: []
questions:
- 解是否存在且唯一？
- 长期行为是否稳定？
- 奇性或混沌何时出现？
section: IV.14 §2.5
book_page: 501
book_page_end: 501
pdf_page: 524
pdf_page_end: 524
author: Bodil Branner
status: null
status_cn: null
status_en: null
level: 4
value: 1.9200000000000002
color: '#fb923c'
keywords:
- 多项式的 Julia 集
- Julia Sets of Polynomials
- IV.14 §2.5
- 动力系统
- Dynamics
- attracting basin
- filled Julia 集合
- Julia 集合
- Siegel disk
- Fatou 集合
- Fatou
- component
- 正态族
source_synopsis_en: ''
outline: []
parent: section-field-dynamics-2-holomorphic-dynamics-0289c56
parent_article: field-dynamics
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: 77d6d50e6bd5fd05c84ded60a4c8a01f2131ca07038e7f48acd7cdfb41a02df4
source_character_count: 3258
content_path: cn/dynamics-pde/section-field-dynamics-2-5-julia-sets-of-polynomials-d78ec94.md
relations:
- target: section-field-dynamics-2-holomorphic-dynamics-0289c56
  type: belongs_to
  label: 归属
  note: “多项式的 Julia 集”是“全纯动力系统”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: concept-compactness
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“多项式的 Julia 集”显式引用“紧致性与紧化（III.9）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 524
  count: 1
  evidence_en:
  - filled Julia set is a closed, bounded set (i.e., a compact set [III.9]). The attracting basin of ∞ is always connected.
    For this reason the boundary of K P is equal
math_content_version: 0.5.0
source_catalog_id: section-field-dynamics-2-5-julia-sets-of-polynomials-d78ec94
definition_count: 4
theory_statement_count: 2
formula_count: 16
concept_marker_count: 8
expanded_reference_count: 1
formula_confidence:
  high: 12
  low: 3
  medium: 1
---

# 多项式的 Julia 集

> English: **Julia Sets of Polynomials**

## 概览

本节围绕“多项式的 Julia 集”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“动力系统”以及微分方程与动力系统知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**微分方程与动力系统**
- 原书位置：**IV.14 §2.5**
- 书中页码：**501**
- PDF 页码：**524**
- 作者：**Bodil Branner**
- 所属文章：**动力系统** / Dynamics

## 核心问题

- 解是否存在且唯一？
- 长期行为是否稳定？
- 奇性或混沌何时出现？

## 直接联系

- **归属** → **全纯动力系统**：“多项式的 Julia 集”是“全纯动力系统”之下的原文章节节点。
- **书内交叉引用** → **紧致性与紧化**：原书在“多项式的 Julia 集”中显式指向“紧致性与紧化”（聚合 1 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# Julia Sets of Polynomials：完整数学理论卡

> English: **Julia Sets of Polynomials**

## 来源与覆盖

- **原书位置:** IV.14 §2.5
- **数学分支:** dynamics-pde
- **定义陈述:** 4
- **理论陈述:** 2
- **公式:** 16
- **概念标记:** 8
- **显式引用:** 1

## 严谨定义与定义性陈述

### D1. attracting basin

- **英文术语:** attracting basin
- **证据位置:** PDF p.524; confidence `high`

**中文结构化表述：** “attracting basin”采用英文陈述中给出的记号。

**原文严谨表述：**

> The attracting basin of ∞, denoted by A P (∞), consists of all initial points z such that P k (z) →∞ as k →∞.

### D2. filled Julia 集合

- **英文术语:** filled Julia set
- **证据位置:** PDF p.524; confidence `high`

**中文结构化表述：** 原文将该对象命名为“filled Julia 集合”；严格条件见英文陈述。

**原文严谨表述：**

> (Here, P k (z) stands for the result of applying P to z k times.) The complement of A P (∞) is called the filled Julia set, and is denoted by K P.

### D3. Julia 集合

- **英文术语:** Julia set
- **证据位置:** PDF p.524; confidence `high`

**中文结构化表述：** 原文将该对象命名为“Julia 集合”；严格条件见英文陈述。

**原文严谨表述：**

> The common boundary is called the Julia set of P and is denoted by J P.

### D4. Julia 集合

- **英文术语:** Julia set
- **证据位置:** PDF p.524; confidence `high`

**中文结构化表述：** 原文将该对象命名为“Julia 集合”；严格条件见英文陈述。

**原文严谨表述：**

> The complement of the Julia set is called the Fatou set and any connected component of it is called a Fatou component.


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. mathematical-expression · PDF p.524 · `high`

$$
az + b
$$

- **原始转写:** `az + b`
- **英文上下文:** functions of the form az + b with a ≠0. The dynamical
- **转写说明:** clean mathematical typography

### F2. mathematical-expression · PDF p.524 · `high`

$$
Q_{1 / 4}
$$

- **原始转写:** `Q1/4`
- **英文上下文:** The Julia set of Q1/4. Every point inside the
- **转写说明:** clean mathematical typography

### F3. mathematical-expression · PDF p.524 · `high`

$$
A_{P}(\infty )
$$

- **原始转写:** `AP(∞)`
- **英文上下文:** denoted by AP(∞), consists of all initial points z such
- **转写说明:** clean mathematical typography

### F4. mathematical-expression · PDF p.524 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
P^{k}(z) \to \infty as k \to \infty . (Here, P^{k}(z)
```

- **原始转写:** `Pk(z) →∞as k →∞. (Here, Pk(z)`
- **英文上下文:** denoted by AP(∞), consists of all initial points z such repeated applications of Q1/4) to the rationally indifferent fixed point1 result of applying P to z k times.) The complement of
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F5. mathematical-expression · PDF p.524 · `high`

$$
J_{1 / 4}.
$$

- **原始转写:** `J1/4.`
- **英文上下文:** 2with multiplier ρ = 1, which belongs to J1/4.
- **转写说明:** clean mathematical typography

### F6. definition · PDF p.524 · `high`

$$
z, P(z), P^{2}(z), P^{3}(z),...
$$

- **原始转写:** `z, P(z), P2(z), P3(z),...`
- **英文上下文:** AP(∞) is called the filled Julia set, and is denoted by KP. It can be defined as the set of all points z such that the hard to show that sequences of this kind either tend to ∞or are bounded.)
- **转写说明:** clean mathematical typography

### F7. mathematical-expression · PDF p.524 · `high`

$$
K_{P}, A_{P}(\infty )
$$

- **原始转写:** `KP, AP(∞)`
- **英文上下文:** three sets KP, AP(∞), and JP are completely invariant,
- **转写说明:** clean mathematical typography

### F8. equation-or-identity · PDF p.524 · `high`

$$
P(K_{P}) = K_{P} = P^{- 1} (K_{P})
$$

- **原始转写:** `P(KP) = KP = P-1(KP)`
- **英文上下文:** called the Julia set of P and is denoted by JP. The three sets KP, AP(∞), and JP are completely invariant, by any iterate Pk, then the filled Julia set, the attracting basin of ∞, and the Julia set of Pkare the same sets as
- **转写说明:** clean mathematical typography

### F9. mathematical-expression · PDF p.524 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
5-1)/2
```

- **原始转写:** `5-1)/2`
- **英文上下文:** 5-1)/2. The corresponding c-value is equal to
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F10. equation-or-identity · PDF p.524 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
\rho _{2} =\rho - e_{1}^{2 \pi i (}
```

- **原始转写:** `ρ2 =ρ - e12πi(`
- **英文上下文:** around an irrationally indifferent fixed point of multiplier those of P. filled Julia set is the closed unit disk, {z : |z| ⩽1}; the ing the fixed point, the action of Qc can, after a suitable
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F11. inequality · PDF p.524 · `high`

$$
{z : |z| \le 1}
$$

- **原始转写:** `{z : |z| ⩽1}`
- **英文上下文:** filled Julia set is the closed unit disk, {z : |z| ⩽1}; the
- **转写说明:** clean mathematical typography

### F12. inequality · PDF p.524 · `high`

$$
{z : |z| > 1};
$$

- **原始转写:** `{z : |z| > 1};`
- **英文上下文:** attracting basin of ∞is its complement, {z : |z| > 1};
- **转写说明:** clean mathematical typography

### F13. mathematical-expression · PDF p.524 · `medium`

$$
w \mapsto \rho w
$$

- **原始转写:** `w ↦ρw`
- **英文上下文:** change of variables, be expressed as w ↦ρw. The fixed
- **转写说明:** fragment, residual prose, or long multi-line expression

### F14. equation-or-identity · PDF p.524 · `high`

$$
{z : |z| = 1}.
$$

- **原始转写:** `{z : |z| = 1}.`
- **英文上下文:** and the Julia set is the unit circle, {z : |z| = 1}.
- **转写说明:** clean mathematical typography

### F15. equation-or-identity · PDF p.524 · `high`

$$
K_{Q c} = K_{c}, A_{Q c} (\infty ) = A_{c}(\infty ), \text{and} J_{Q c} = J_{c}
$$

- **原始转写:** `KQc = Kc, AQc (∞) = Ac(∞), and JQc = Jc`
- **英文上下文:** of quadratic polynomials Qc. For simplicity we set normal families. Julia sets Jc are symmetric around 0, owing to the sym- • The Julia set is the set of points for which the
- **转写说明:** clean mathematical typography

### F16. equation-or-identity · PDF p.524 · `high`

$$
Q_{c}(-z) = Q_{c}(z)
$$

- **原始转写:** `Qc(-z) = Qc(z)`
- **英文上下文:** metry in the formula: Qc(-z) = Qc(z), which implies
- **转写说明:** clean mathematical typography


## 定理、命题与理论陈述

### T1. 理论陈述 · PDF p.524 · `medium`

**中文导读：** 这是“Julia Sets of Polynomials”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> It can be shown that the only invertible holomorphic maps from C to C are polynomials of degree 1, that is, functions of the form az + b with a ≠ 0.

### T2. 公式性陈述 · PDF p.524 · `medium`

**中文导读：** 这是“Julia Sets of Polynomials”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Note that all Julia sets J c are symmetric around 0, owing to the symmetry in the formula: Q c (- z) = Q c (z), which implies that if a point z belongs to J c, then so does - z.


## 数学概念清单

- **attracting basin — attracting basin** · PDF p.524
- **filled Julia 集合 — filled Julia set** · PDF p.524
- **Julia 集合 — Julia set** · PDF p.524
- **Siegel disk — Siegel disk** · PDF p.524
- **Fatou 集合 — Fatou set** · PDF p.524
- **Fatou — Fatou** · PDF p.524
- **component — component** · PDF p.524
- **正态族 — normal families** · PDF p.524

## 展开的原书交叉引用

### R1. 紧致性与紧化 (III.9)

- **对应英文:** Compactness and Compactification
- **图谱节点:** `concept-compactness`
- **出现次数:** 1
- **证据 PDF 页:** 524
> 原文在 PDF 第 524 页显式引用“紧致性与紧化（III.9）”。


## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
