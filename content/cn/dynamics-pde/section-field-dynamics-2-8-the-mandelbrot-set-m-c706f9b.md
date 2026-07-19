---
id: section-field-dynamics-2-8-the-mandelbrot-set-m-c706f9b
lang: cn
name: 曼德博集合 M
name_other: The Mandelbrot Set M
name_cn: 曼德博集合 M
name_en: The Mandelbrot Set M
kind: section
kind_label: 原文章节
branch: dynamics-pde
branch_name: 微分方程与动力系统
summary: 本节围绕“曼德博集合 M”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“动力系统”以及微分方程与动力系统知识体系中的位置。
summary_cn: 本节围绕“曼德博集合 M”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“动力系统”以及微分方程与动力系统知识体系中的位置。
summary_en: Within “Dynamics,” this section develops the topic's definitions, questions, examples, and conceptual relationships
  for “The Mandelbrot Set M.” It is indexed as part of Differential Equations & Dynamics and connected to the source hierarchy
  and every explicit cross-reference detected in the book.
intuition: ''
objects:
- potential
- equipotential
- argument的external ray
- 稳定性
- equivalent
- Hyperbolic Components
- multiplier 映射
- cardioid
- hyperbolic component
- center
- 根
- 非
- 结构稳定性
- 猜想
- hyperbolic rational 函数
key_ideas: []
questions:
- 解是否存在且唯一？
- 长期行为是否稳定？
- 奇性或混沌何时出现？
section: IV.14 §2.8
book_page: 505
book_page_end: 508
pdf_page: 528
pdf_page_end: 531
author: Bodil Branner
status: null
status_cn: null
status_en: null
level: 4
value: 1.9200000000000002
color: '#fb923c'
keywords:
- 曼德博集合 M
- The Mandelbrot Set M
- IV.14 §2.8
- 动力系统
- Dynamics
- potential
- equipotential
- argument的external ray
- 稳定性
- equivalent
- Hyperbolic Components
- multiplier 映射
- cardioid
- hyperbolic component
- center
- 根
- 非
- 结构稳定性
- 猜想
- hyperbolic rational 函数
source_synopsis_en: ''
outline: []
parent: section-field-dynamics-2-holomorphic-dynamics-0289c56
parent_article: field-dynamics
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: bacb717ca0ed513f61d8bea0832f038e19202b51535751a9814ac40278adb6b1
source_character_count: 12768
content_path: cn/dynamics-pde/section-field-dynamics-2-8-the-mandelbrot-set-m-c706f9b.md
relations:
- target: section-field-dynamics-2-holomorphic-dynamics-0289c56
  type: belongs_to
  label: 归属
  note: “曼德博集合 M”是“全纯动力系统”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: concept-dimension
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“曼德博集合 M”显式引用“维数（III.17）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 531
  count: 1
  evidence_en:
  - (Mitsuhiro Shishikura has proved that the hausdorff dimension [III.17] of ∂M is the maximum possible in the plane, namely
    2.)
math_content_version: 0.5.0
source_catalog_id: section-field-dynamics-2-8-the-mandelbrot-set-m-c706f9b
definition_count: 10
theory_statement_count: 6
formula_count: 27
concept_marker_count: 15
expanded_reference_count: 1
formula_confidence:
  low: 3
  high: 24
---

# 曼德博集合 M

> English: **The Mandelbrot Set M**

## 概览

本节围绕“曼德博集合 M”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“动力系统”以及微分方程与动力系统知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**微分方程与动力系统**
- 原书位置：**IV.14 §2.8**
- 书中页码：**505**
- PDF 页码：**528**
- 作者：**Bodil Branner**
- 所属文章：**动力系统** / Dynamics

## 核心问题

- 解是否存在且唯一？
- 长期行为是否稳定？
- 奇性或混沌何时出现？

## 直接联系

- **归属** → **全纯动力系统**：“曼德博集合 M”是“全纯动力系统”之下的原文章节节点。
- **书内交叉引用** → **维数**：原书在“曼德博集合 M”中显式指向“维数”（聚合 1 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# The Mandelbrot Set M：完整数学理论卡

> English: **The Mandelbrot Set M**

## 来源与覆盖

- **原书位置:** IV.14 §2.8
- **数学分支:** dynamics-pde
- **定义陈述:** 10
- **理论陈述:** 6
- **公式:** 27
- **概念标记:** 15
- **显式引用:** 1

## 严谨定义与定义性陈述

### D1. Definition 1

- **英文术语:** Definition 1
- **证据位置:** PDF p.528-531; confidence `medium`

**中文结构化表述：** “”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> This consists of “unstable” c -values: that is, values of c for which there are other values arbitrarily nearby that give rise to qualitatively different dynamical behavior.

### D2. Definition 2

- **英文术语:** Definition 2
- **证据位置:** PDF p.528-531; confidence `medium`

**中文结构化表述：** “”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> This dichotomy motivates the following definition: the Mandelbrot set M consists of the c -values for which J c is connected.

### D3. Definition 3

- **英文术语:** Definition 3
- **证据位置:** PDF p.528-531; confidence `medium`

**中文结构化表述：** “”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> More precisely, the complement of ∂M consists of an infinite collection of connected components, of which one, the outside of the set, stretches offto infinity, while all the others are bounded.

### D4. 非

- **英文术语:** not
- **证据位置:** PDF p.528-531; confidence `high`

**中文结构化表述：** “非”采用英文陈述中给出的记号。

**原文严谨表述：**

> In particular, they defined a sort of Böttcher map, denoted by Φ M, for the Mandelbrot set, which is a map from the complement of the Mandelbrot set to the complement of the closed unit disk.

### D5. 非

- **英文术语:** not
- **证据位置:** PDF p.528-531; confidence `medium`

**中文结构化表述：** “非”采用英文陈述中给出的记号。

**原文严谨表述：**

> The latter is denoted by R M (θ) and it is asymptotic to the radial line of argument θ.

### D6. equivalent

- **英文术语:** equivalent
- **证据位置:** PDF p.528-531; confidence `medium`

**中文结构化表述：** “equivalent”的严格含义由下列英文陈述给出。

**原文严谨表述：**

> To be precise, they are J - equivalent, which means that there is a continuous change of variables that converts the dynamics on one Julia set to the dynamics on the other.

### D7. multiplier 映射

- **英文术语:** multiplier map
- **证据位置:** PDF p.528-531; confidence `high`

**中文结构化表述：** 原文将该对象命名为“multiplier 映射”；严格条件见英文陈述。

**原文严谨表述：**

> The unit disk {λ : | λ | < 1} corresponds to the central component H 0, and the function that takes a parameter c in H 0 to the corresponding parameter λ in the unit disk is called the multiplier map, and is denoted by ρ H 0.

### D8. hyperbolic component

- **英文术语:** hyperbolic component
- **证据位置:** PDF p.528-531; confidence `medium`

**中文结构化表述：** “hyperbolic component”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> We call a component H of the Mandelbrot set a hyperbolic component if, for every parameter c in H, the polynomial Q c has an attracting periodic orbit.

### D9. center

- **英文术语:** center
- **证据位置:** PDF p.528-531; confidence `medium`

**中文结构化表述：** “center”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> The points ρ - 1 H (0) and ρ - 1 H (1) are called the center and the root of H.

### D10. Definition 10

- **英文术语:** Definition 10
- **证据位置:** PDF p.528-531; confidence `medium`

**中文结构化表述：** “”的严格含义由下列英文陈述给出。

**原文严谨表述：**

> Here, “hyperbolic” means that the dynamics is expanding on the Julia set.


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. equation-or-identity · PDF p.528 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
M = {c \in \mathbb{C} | Q^{k}
```

- **原始转写:** `M = {c ∈C | Qk`
- **英文上下文:** natural and useful parametrization of the Julia set JP. The Mandelbrot Set M c(0) ↛∞as k →∞}.
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F2. mathematical-expression · PDF p.528 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
(_{c}0) ↛\infty as k \to \infty }.
```

- **原始转写:** `c(0) ↛∞as k →∞}.`
- **英文上下文:** The Mandelbrot Set M M = {c ∈C | Qk
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F3. mathematical-expression · PDF p.529 · `high`

$$
\varphi _{c}(c)
$$

- **原始转写:** `ϕc(c)`
- **英文上下文:** c let ΦM(c) equal ϕc(c), where ϕc is the Böttcher map
- **转写说明:** clean mathematical typography

### F4. mathematical-expression · PDF p.529 · `high`

$$
\Phi _{M} (c)
$$

- **原始转写:** `ΦM(c)`
- **英文上下文:** c let ΦM(c) equal ϕc(c), where ϕc is the Böttcher map
- **转写说明:** clean mathematical typography

### F5. definition · PDF p.529 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
G(c) = g_{c}(c) = \log |\Phi _{M} (c)|.
```

- **原始转写:** `G(c) = gc(c) = log |ΦM(c)|.`
- **英文上下文:** just as we did with the Böttcher map. For instance, we can define a potential G on the complement of the An equipotential is then a level set of ΦM (that is, a set of the form {c ∈C : |ΦM(c)| = r} for some
- **转写说明:** clean mathematical typography

### F6. equation-or-identity · PDF p.529 · `high`

$$
{c \in \mathbb{C} : |\Phi _{M} (c)| = r}
$$

- **原始转写:** `{c ∈C : |ΦM(c)| = r}`
- **英文上下文:** Mandelbrot set by setting G(c) = gc(c) = log |ΦM(c)|. An equipotential is then a level set of ΦM (that is, a r > 1) and the external ray of argument θ is the set {c ∈C : arg(ΦM(c)) = 2πθ} (that is, the inverse image
- **转写说明:** clean mathematical typography

### F7. equation-or-identity · PDF p.529 · `high`

$$
{c \in \mathbb{C} : arg(\Phi _{M} (c)) = 2\pi \theta }
$$

- **原始转写:** `{c ∈C : arg(ΦM(c)) = 2πθ}`
- **英文上下文:** set of the form {c ∈C : |ΦM(c)| = r} for some r > 1) and the external ray of argument θ is the set of a radial line R0(θ)). The latter is denoted by RM(θ) and it is asymptotic to the radial line of argument θ. The
- **转写说明:** clean mathematical typography

### F8. mathematical-expression · PDF p.529 · `high`

$$
R_{0}(\theta )
$$

- **原始转写:** `R0(θ)`
- **英文上下文:** of a radial line R0(θ)). The latter is denoted by RM(θ)
- **转写说明:** clean mathematical typography

### F9. mathematical-expression · PDF p.529 · `high`

$$
R_{M} (\theta )
$$

- **原始转写:** `RM(θ)`
- **英文上下文:** of a radial line R0(θ)). The latter is denoted by RM(θ)
- **转写说明:** clean mathematical typography

### F10. equation-or-identity · PDF p.530 · `high`

$$
F_{\lambda}(z) = \lambda z + z^{2}
$$

- **原始转写:** `Fλ(z) = λz + z2`
- **英文上下文:** can change the polynomial Fλ(z) = λz + z2into the
- **转写说明:** clean mathematical typography

### F11. mathematical-expression · PDF p.530 · `high`

$$
\lambda _{2} -^{1}
$$

- **原始转写:** `2λ -1`
- **英文上下文:** polynomial Qc, where the parameters λ and c are related by the equation c =1 4λ2. The parameter at the root point of a hyperbolic component of period k.
- **转写说明:** clean mathematical typography

### F12. inequality · PDF p.530 · `high`

$$
|\lambda | <
$$

- **原始转写:** `|λ| <`
- **英文上下文:** plier λ; we denote the fixed point by αc. For |λ| < 1 the
- **转写说明:** clean mathematical typography

### F13. inequality · PDF p.530 · `high`

$$
{\lambda : |\lambda | < 1}
$$

- **原始转写:** `{λ : |λ| < 1}`
- **英文上下文:** The unit disk {λ : |λ| < 1} corresponds to the central
- **转写说明:** clean mathematical typography

### F14. mathematical-expression · PDF p.530 · `high`

$$
(_{c}0)
$$

- **原始转写:** `c(0)`
- **英文上下文:** components that are not hyperbolic? The following c(0) that are not roots in Qℓ Structural Stability cat z0is 0. It fol-
- **转写说明:** clean mathematical typography

### F15. mathematical-expression · PDF p.530 · `high`

$$
\rho _{H 0} (c)
$$

- **原始转写:** `ρH0(c)`
- **英文上下文:** by ρH0. Thus, ρH0(c) is the multiplier of the fixed
- **转写说明:** clean mathematical typography

### F16. inequality · PDF p.530 · `high`

$$
ℓ< k.
$$

- **原始转写:** `ℓ< k.`
- **英文上下文:** expressed with denominator 2ℓ-1 for some ℓ< k.
- **转写说明:** clean mathematical typography

### F17. mathematical-expression · PDF p.530 · `high`

$$
R_{M} (\theta _{-})
$$

- **原始转写:** `RM(θ-)`
- **英文上下文:** For any component H with center c0 let RM(θ-) and
- **转写说明:** clean mathematical typography

### F18. mathematical-expression · PDF p.530 · `high`

$$
R_{M} (\theta _{+})
$$

- **原始转写:** `RM(θ+)`
- **英文上下文:** RM(θ+) be the pair of rays landing at the root point.
- **转写说明:** clean mathematical typography

### F19. equation-or-identity · PDF p.530 · `high`

$$
\rho \frac{-}{H}\frac{1}{0}(\lambda ) =\frac{1}{2}\lambda -^{1}
$$

- **原始转写:** `ρH-10(λ) = 12λ -1`
- **英文上下文:** RM(θ+) be the pair of rays landing at the root point. disk. As we have just seen, the inverse map is given by 4λ2. This map extends continuously to Then, in the dynamical plane of Qc0, the pair of rays
- **转写说明:** clean mathematical typography

### F20. mathematical-expression · PDF p.530 · `high`

$$
R_{c 0} (\theta _{+})
$$

- **原始转写:** `Rc0(θ+)`
- **英文上下文:** Rc0(θ-) and Rc0(θ+) are adjacent to the Fatou com-
- **转写说明:** clean mathematical typography

### F21. mathematical-expression · PDF p.530 · `high`

$$
R_{c 0} (\theta _{-})
$$

- **原始转写:** `Rc0(θ-)`
- **英文上下文:** Rc0(θ-) and Rc0(θ+) are adjacent to the Fatou com-
- **转写说明:** clean mathematical typography

### F22. mathematical-expression · PDF p.530 · `high`

$$
\lambda \mapsto \frac{1}{2}\lambda -^{1}
$$

- **原始转写:** `λ ↦12λ-1`
- **英文上下文:** λ of modulus 1. The image of the unit circle under the 4λ2 is a cardioid. This explains the heart- 2.8.3 like shape of the largest part of the Mandelbrot set,
- **转写说明:** clean mathematical typography

### F23. equation-or-identity · PDF p.530 · `high`

$$
(z_{c 0}) = z_{0}
$$

- **原始转写:** `c(z0) = z0`
- **英文上下文:** c(z0) = z0, and the derivative of Qk
- **转写说明:** clean mathematical typography

### F24. equation-or-identity · PDF p.530 · `high`

$$
c =^{1}
$$

- **原始转写:** `c =1`
- **英文上下文:** Qk c(z0) = z0, and the derivative of Qk 4). The central component H0 is characterized as lows from the chain rule that there is at least one zi
- **转写说明:** clean mathematical typography

### F25. mathematical-expression · PDF p.530 · `high`

$$
\rho \frac{-}{H}^{1}(0) \text{and} \rho ^{- 1}
$$

- **原始转写:** `ρH-1(0) and ρ-1`
- **英文上下文:** extends continuously to the boundary ∂H of H. The above discussion raises an obvious question: we H(1) are called the center have a good understanding of the hyperbolic com-
- **转写说明:** clean mathematical typography

### F26. mathematical-expression · PDF p.530 · `high`

$$
(_{H}1)
$$

- **原始转写:** `H(1)`
- **英文上下文:** H(1) are called the center
- **转写说明:** clean mathematical typography

### F27. equation-or-identity · PDF p.531 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
c = 0).
```

- **原始转写:** `c = 0).`
- **英文上下文:** the geometry is fractal (except for c = 0).
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters


## 定理、命题与理论陈述

### T1. 猜想 · PDF p.528-531 · `high`

**中文导读：** 这是“The Mandelbrot Set M”条目中的猜想。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> The following conjecture expresses a widely held belief, but it is as yet unproved.

### T2. 猜想 · PDF p.528-531 · `high`

**中文导读：** 这是“The Mandelbrot Set M”条目中的猜想。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> The hyperbolicity conjecture can be stated in greater generality for rational functions, where it says that every rational function can be approximated arbitrarily closely by a hyperbolic rational function.

### T3. 猜想 · PDF p.528-531 · `high`

**中文导读：** 这是“The Mandelbrot Set M”条目中的猜想。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> The main conjecture about the Mandelbrot set is, however, the following.

### T4. 猜想 · PDF p.528-531 · `high`

**中文导读：** 这是“The Mandelbrot Set M”条目中的猜想。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> The local connectivity conjecture.

### T5. 猜想 · PDF p.528-531 · `high`

**中文导读：** 这是“The Mandelbrot Set M”条目中的猜想。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> This conjecture, often referred to as MLC, is important for many reasons.

### T6. 猜想 · PDF p.528-531 · `high`

**中文导读：** 这是“The Mandelbrot Set M”条目中的猜想。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> To begin with, it is known that it implies the hyperbolicity conjecture.


## 数学概念清单

- **potential — potential** · PDF p.529
- **equipotential — equipotential** · PDF p.529
- **argument的external ray — external ray of argument** · PDF p.529
- **稳定性 — -Stability** · PDF p.529
- **equivalent — equivalent** · PDF p.529
- **Hyperbolic Components — Hyperbolic Components** · PDF p.529
- **multiplier 映射 — multiplier map** · PDF p.530
- **cardioid — cardioid** · PDF p.530
- **hyperbolic component — hyperbolic component** · PDF p.530
- **center — center** · PDF p.530
- **根 — root** · PDF p.530
- **非 — not** · PDF p.530
- **结构稳定性 — Structural Stability** · PDF p.530
- **猜想 — Conjectures** · PDF p.530
- **hyperbolic rational 函数 — hyperbolic rational function** · PDF p.531

## 展开的原书交叉引用

### R1. 维数 (III.17)

- **对应英文:** Dimension
- **图谱节点:** `concept-dimension`
- **出现次数:** 1
- **证据 PDF 页:** 531
> 原文在 PDF 第 531 页显式引用“维数（III.17）”。


## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
