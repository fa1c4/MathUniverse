---
id: section-application-statistics-3-admissibility-and-stein-s-paradox-61a6864
lang: cn
name: 可容许性与 Stein 悖论
name_other: Admissibility and Stein’s Paradox
name_cn: 可容许性与 Stein 悖论
name_en: Admissibility and Stein’s Paradox
kind: section
kind_label: 原文章节
branch: applications
branch_name: 跨学科应用
summary: 本节围绕“可容许性与 Stein 悖论”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“数理统计”以及跨学科应用知识体系中的位置。
summary_cn: 本节围绕“可容许性与 Stein 悖论”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“数理统计”以及跨学科应用知识体系中的位置。
summary_en: Within “Mathematical Statistics,” this section develops the topic's definitions, questions, examples, and conceptual
  relationships for “Admissibility and Stein’s Paradox.” It is indexed as part of Applications & Interdisciplinary Mathematics
  and connected to the source hierarchy and every explicit cross-reference detected in the book.
intuition: ''
objects:
- inadmissible
- 二
- in
- James-Stein estimator
key_ideas: []
questions:
- 现实系统如何建模？
- 模型的假设和误差是什么？
- 数学结构如何产生可操作结论？
section: VII.10 §3
book_page: 918
book_page_end: 920
pdf_page: 941
pdf_page_end: 943
author: Persi Diaconis
status: null
status_cn: null
status_en: null
level: 3
value: 2.45
color: '#84cc16'
keywords:
- 可容许性与 Stein 悖论
- Admissibility and Stein’s Paradox
- VII.10 §3
- 数理统计
- Mathematical Statistics
- inadmissible
- 二
- in
- James-Stein estimator
source_synopsis_en: ''
outline: []
parent: application-statistics
parent_article: application-statistics
content_status: deep-source-theory-card
translation_quality: curated
source_kind: paradox
source_sha256: 9836de5a209a64a1fb186c0bbbc1bc212935d933543dce8e65062de079d20aaf
source_character_count: 7169
content_path: cn/applications/section-application-statistics-3-admissibility-and-stein-s-paradox-61a6864.md
relations:
- target: application-statistics
  type: belongs_to
  label: 归属
  note: “可容许性与 Stein 悖论”是“数理统计”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
math_content_version: 0.5.0
source_catalog_id: section-application-statistics-3-admissibility-and-stein-s-paradox-61a6864
definition_count: 7
theory_statement_count: 2
formula_count: 35
concept_marker_count: 4
expanded_reference_count: 0
formula_confidence:
  high: 24
  low: 6
  medium: 5
---

# 可容许性与 Stein 悖论

> English: **Admissibility and Stein’s Paradox**

## 概览

本节围绕“可容许性与 Stein 悖论”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“数理统计”以及跨学科应用知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**跨学科应用**
- 原书位置：**VII.10 §3**
- 书中页码：**918**
- PDF 页码：**941**
- 作者：**Persi Diaconis**
- 所属文章：**数理统计** / Mathematical Statistics

## 核心问题

- 现实系统如何建模？
- 模型的假设和误差是什么？
- 数学结构如何产生可操作结论？

## 直接联系

- **归属** → **数理统计**：“可容许性与 Stein 悖论”是“数理统计”之下的原文章节节点。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# Admissibility and Stein’s Paradox：完整数学理论卡

> English: **Admissibility and Stein’s Paradox**

## 来源与覆盖

- **原书位置:** VII.10 §3
- **数学分支:** applications
- **定义陈述:** 7
- **理论陈述:** 2
- **公式:** 35
- **概念标记:** 4
- **显式引用:** 0

## 严谨定义与定义性陈述

### D1. inadmissible

- **英文术语:** inadmissible
- **证据位置:** PDF p.941-943; confidence `high`

**中文结构化表述：** 当满足以下条件时，称该对象为“inadmissible”： there is a better estimator θ ∗, in the sense that R(θ, θ ∗) < R(θ, θ) ˆ for all θ。

**原文严谨表述：**

> An estimator θ ˆ is called inadmissible if there is a better estimator θ ∗, in the sense that R(θ, θ ∗) < R(θ, θ) ˆ for all θ.

### D2. Definition 2

- **英文术语:** Definition 2
- **证据位置:** PDF p.941-943; confidence `medium`

**中文结构化表述：** “”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> The usual estimator is the mean: that is, if x = (x 1,..., x n), then one takes θ(x) ˆ to be (x 1 + · · · + x n)/n.

### D3. in

- **英文术语:** in
- **证据位置:** PDF p.941-943; confidence `high`

**中文结构化表述：** “in”按英文陈述中的等式、集合或公理条件定义。

**原文严谨表述：**

> It has been known for a long time that if the loss function L(θ, θ(x)) ˆ is defined to be (θ - θ(x)) ˆ 2, then the mean is an admissible estimator.

### D4. in

- **英文术语:** in
- **证据位置:** PDF p.941-943; confidence `medium`

**中文结构化表述：** “in”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> Again, the mean of the X i and the mean of the Y i make up an admissible estimator for (θ 1, θ 2).

### D5. James-Stein estimator

- **英文术语:** James-Stein estimator
- **证据位置:** PDF p.941-943; confidence `high`

**中文结构化表述：** “James-Stein estimator”按英文陈述中的等式、集合或公理条件定义。

**原文严谨表述：**

> For example, if p is the number of parameters (and p ⩾ 3), then the James-Stein estimator is defined to be 1 - p - 2 θ. ˆ θ ˆ JS = ∥ θ ˆ ∥ + Here we are using the notation X + to denote the maximum of X and 0; θ stands for the vector (θ 1,..., θ p) of all the averages and ∥ θ ˆ ∥ is notation for (θ 2 1 + · · · + θ 2 p) 1 / 2.

### D6. in

- **英文术语:** in
- **证据位置:** PDF p.941-943; confidence `high`

**中文结构化表述：** 原文将该对象命名为“in”；严格条件见英文陈述。

**原文严谨表述：**

> The proof itself has had many ramifications: it gave rise to what is called “Stein’s method” in probability theory—this is a method for proving things like the central limit theorem for complex dependent problems.

### D7. 二

- **英文术语:** two
- **证据位置:** PDF p.941-943; confidence `medium`

**中文结构化表述：** “二”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> Two popular ones are called empirical Bayes estimates (now widely used in genomics) and hierarchical modeling (now widely used in the assessment of education).


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. mathematical-expression · PDF p.941 · `high`

$$
P_{\theta}(x)
$$

- **原始转写:** `Pθ(x)`
- **英文上下文:** We now have the basic ingredients: a family Pθ(x) and
- **转写说明:** clean mathematical typography

### F2. definition · PDF p.941 · `high`

$$
R(\theta, \theta ^{\ast}) < R(\theta,\theta )
$$

- **原始转写:** `R(θ, θ∗) < R(θ,θ)`
- **英文上下文:** a loss function L. An estimator θ^ is called inadmissible if there is a better estimator θ∗, in the sense that for all θ. In other words, the expected loss with θ∗is less than
- **转写说明:** clean mathematical typography

### F3. equation-or-identity · PDF p.941 · `high`

$$
X_{i} = \theta + ϵ_{i},
$$

- **原始转写:** `Xi = θ + ϵi,`
- **英文上下文:** Here is that story. Consider the basic measurement model 1 ⩽i ⩽n. Here Xi is the ith measurement, θ is the quantity to
- **转写说明:** clean mathematical typography

### F4. inequality · PDF p.941 · `high`

$$
1 \le i \le n.
$$

- **原始转写:** `1 ⩽i ⩽n.`
- **英文上下文:** Consider the basic measurement model Xi = θ + ϵi, Here Xi is the ith measurement, θ is the quantity to be estimated, and ϵi is measurement error. The classi-
- **转写说明:** clean mathematical typography

### F5. mathematical-expression · PDF p.941 · `high`

$$
/^{- x 2 / 2}
$$

- **原始转写:** `-x2/2/`
- **英文上下文:** are distributed according to the bell-shaped, or Gauss- √ 2π, -∞< x < ∞. In terms of the language we introduced earlier, the measurement
- **转写说明:** clean mathematical typography

### F6. inequality · PDF p.941 · `high`

$$
2\pi, -\infty < x < \infty
$$

- **原始转写:** `2π, -∞< x < ∞`
- **英文上下文:** √ ian, curve e-x2/2/ the language we introduced earlier, the measurement space X is Rn, the parameter space Θ is R, and the
- **转写说明:** clean mathematical typography

### F7. probability · PDF p.941 · `high`

$$
x = (x_{1}, x_{2},..., x_{n})
$$

- **原始转写:** `x = (x1, x2,..., xn)`
- **英文上下文:** observation x = (x1, x2,..., xn) has probability den-
- **转写说明:** clean mathematical typography

### F8. equation-or-identity · PDF p.941 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
P_{\theta}(x) = \exp[-^{1}
```

- **原始转写:** `Pθ(x) = exp[-1`
- **英文上下文:** √ n 1(xi-θ)2]/(2π)n. The usual
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F9. mathematical-expression · PDF p.941 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
2\pi )^{n}
```

- **原始转写:** `2π)n`
- **英文上下文:** sity Pθ(x) = exp[-1 1(xi-θ)2]/(estimator is the mean: that is, if x = (x1,..., xn), then one takes θ(x)^ to be (x1 + · · · + xn)/n. It has
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F10. mathematical-expression · PDF p.941 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
(x_{1 i}-\theta )^{2}]/(
```

- **原始转写:** `1(xi-θ)2]/(`
- **英文上下文:** n sity Pθ(x) = exp[-1 2π)n. The usual estimator is the mean: that is, if x = (x1,..., xn),
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F11. equation-or-identity · PDF p.941 · `high`

$$
x = (x_{1},..., x_{n}),
$$

- **原始转写:** `x = (x1,..., xn),`
- **英文上下文:** estimator is the mean: that is, if x = (x1,..., xn),
- **转写说明:** clean mathematical typography

### F12. definition · PDF p.941 · `medium`

$$
\theta (x)
$$

- **原始转写:** `θ(x)`
- **英文上下文:** 2π)n. The usual estimator is the mean: that is, if x = (x1,..., xn), been known for a long time that if the loss function L(θ,θ(x))^ is defined to be (θ -θ(x))^2, then the mean
- **转写说明:** fragment, residual prose, or long multi-line expression

### F13. definition · PDF p.941 · `high`

$$
(x_{1} + \cdot \cdot \cdot + x_{n})/n
$$

- **原始转写:** `(x1 + · · · + xn)/n`
- **英文上下文:** 2π)n. The usual estimator is the mean: that is, if x = (x1,..., xn), been known for a long time that if the loss function L(θ,θ(x))^ is defined to be (θ -θ(x))^2, then the mean
- **转写说明:** clean mathematical typography

### F14. mathematical-expression · PDF p.941 · `high`

$$
(\theta -\theta (x))^{2}
$$

- **原始转写:** `(θ -θ(x))^2`
- **英文上下文:** then one takes θ(x)^ to be (x1 + · · · + xn)/n. It has been known for a long time that if the loss function is an admissible estimator. It has many other optimal properties as well (for example, it is the best linear un-
- **转写说明:** clean mathematical typography

### F15. definition · PDF p.941 · `medium`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
L(\theta ,\theta (x))^
```

- **原始转写:** `L(θ,θ(x))^`
- **英文上下文:** L(θ,θ(x))^ is defined to be (θ -θ(x))^2, then the mean
- **转写说明:** fragment, residual prose, or long multi-line expression

### F16. mathematical-expression · PDF p.941 · `medium`

$$
L(\theta,\theta (x))
$$

- **原始转写:** `L(θ,θ(x))`
- **英文上下文:** then one takes θ(x)^ to be (x1 + · · · + xn)/n. It has been known for a long time that if the loss function is an admissible estimator. It has many other optimal properties as well (for example, it is the best linear un-
- **转写说明:** fragment, residual prose, or long multi-line expression

### F17. equation-or-identity · PDF p.942 · `high`

$$
X_{1},..., X_{n} \text{and} Y_{1},..., Y_{m}, with X_{i} = \theta _{1} + ϵ_{i}
$$

- **原始转写:** `X1,..., Xn and Y1,..., Ym, with Xi = θ1 + ϵi`
- **英文上下文:** ters, θ1 and θ2, say. This time we have two sets of obseras the initial guess. In the example of table 1, there are eighteen parameters, and the initial guess θ0 was the and Yj
- **转写说明:** clean mathematical typography

### F18. equation-or-identity · PDF p.942 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
= \theta _{2} + \eta _{j}
```

- **原始转写:** `= θ2 + ηj`
- **英文上下文:** = θ2 + ηj. The errors ϵi and ηj are inde-
- **转写说明:** clean mathematical typography

### F19. mathematical-expression · PDF p.942 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
L((\theta _{1}\theta _{2}), (\theta ^_{1}(x)\theta ^_{2}(y)))
```

- **原始转写:** `L((θ1θ2), (θ^1(x)θ^2(y)))`
- **英文上下文:** pendent and normally distributed, as above. The loss to the average 0.265. The number 0.212 that was used for this choice of θ0, ∥θ -θ0∥is the standard deviation squared errors from the two parts. Again, the mean of
- **转写说明:** clean mathematical typography

### F20. mathematical-expression · PDF p.942 · `high`

$$
-16/∥\theta -\theta _{0}∥
$$

- **原始转写:** `-16/∥θ -θ0∥`
- **英文上下文:** for the shrinking is equal to 1-16/∥θ -θ0∥. (Note that
- **转写说明:** clean mathematical typography

### F21. mathematical-expression · PDF p.942 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
(\theta _{1} -\theta ^_{1}(x))^{2} + (\theta _{2} -\theta ^_{2}(y))^{2}
```

- **原始转写:** `(θ1 -θ^1(x))2+ (θ2 -θ^2(y))2`
- **英文上下文:** pendent and normally distributed, as above. The loss to the average 0.265. The number 0.212 that was used for this choice of θ0, ∥θ -θ0∥is the standard deviation squared errors from the two parts. Again, the mean of
- **转写说明:** clean mathematical typography

### F22. mathematical-expression · PDF p.942 · `high`

$$
\theta _{0}, ∥\theta -\theta _{0}∥
$$

- **原始转写:** `θ0, ∥θ -θ0∥`
- **英文上下文:** for this choice of θ0, ∥θ -θ0∥is the standard deviation
- **转写说明:** clean mathematical typography

### F23. mathematical-expression · PDF p.942 · `high`

$$
(\theta _{1}, \theta _{2}).
$$

- **原始转写:** `(θ1, θ2).`
- **英文上下文:** the Xi and the mean of the Yi make up an admissible The mathematics used to prove inadmissibility is an elegant blend of harmonic function theory and tricky Consider the same setup with three parameters, θ1,
- **转写说明:** clean mathematical typography

### F24. definition · PDF p.942 · `high`

$$
\theta _{2}, \theta _{3}. Again, X_{i} = \theta _{1} + ϵ_{i}, Y_{j} = \theta _{2} + \eta _{j}, Z_{k} = \theta _{3} + \delta _{k}
$$

- **原始转写:** `θ2, θ3. Again, Xi = θ1 + ϵi, Yj = θ2 + ηj, Zk = θ3 + δk`
- **英文上下文:** Consider the same setup with three parameters, θ1, calculus. The proof itself has had many ramifications: it gave rise to what is called “Stein’s method” in probare independent and all the error terms are normally
- **转写说明:** clean mathematical typography

### F25. probability · PDF p.942 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
\theta \theta ^\theta ^_{2 3}^{1}(y)(x)(z) = = = (x (y (z_{1 1}^{1} + \cdot \cdot \cdot + + \cdot \cdot \cdot + + \cdot \cdot \cdot + z x y_{l m}^{n})/l)/n,)/m,
```

- **原始转写:** `θθ^^θ^213(y)(x)(z) = = = (x (y (z111 + · · · + + · · · + + · · · + z x ylnm)/l)/n,)/m,`
- **英文上下文:** lems. The mathematics is “robust,” since it is applicable to nonnormal error distributions, a variety of different The result has had enormous practical application. It is routinely used in problems where many param-
- **转写说明:** clean mathematical typography

### F26. definition · PDF p.942 · `medium`

$$
1 -p -2 \theta.
$$

- **原始转写:** `1 -p -2θ.`
- **英文上下文:** is defined to be ent products at once, and the simultaneous estimate of θ^JS = census undercounts for each of the fifty states in the
- **转写说明:** fragment, residual prose, or long multi-line expression

### F27. equation-or-identity · PDF p.942 · `high`

$$
\theta ^{JS} = ∥\theta ^∥
$$

- **原始转写:** `θ^JS =∥θ^∥`
- **英文上下文:** 1 -p -2 θ.^ + United States. The apparent robustness of the method
- **转写说明:** clean mathematical typography

### F28. mathematical-expression · PDF p.942 · `high`

$$
(\theta _{1},..., \theta _{p})
$$

- **原始转写:** `(θ1,..., θp)`
- **英文上下文:** imum of X and 0; θ stands for the vector (θ1,..., θp)
- **转写说明:** clean mathematical typography

### F29. mathematical-expression · PDF p.942 · `medium`

$$
∥\theta ^∥
$$

- **原始转写:** `∥θ^∥`
- **英文上下文:** of all the averages and ∥θ^∥is notation for (θ2
- **转写说明:** fragment, residual prose, or long multi-line expression

### F30. mathematical-expression · PDF p.942 · `high`

$$
+ \cdot \cdot \cdot +_{1}
$$

- **原始转写:** `1+ · · · +`
- **英文上下文:** James-Stein estimator was derived for the bell-shaped of all the averages and ∥θ^∥is notation for (θ2 curve, it seems to work well, without special assump- θ2
- **转写说明:** clean mathematical typography

### F31. inequality · PDF p.942 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
)_{p}^{1 / 2} .
```

- **原始转写:** `p)1/2.`
- **英文上下文:** curve, it seems to work well, without special assump- θ2 tions, in problems where its assumptions hold only The James-Stein estimator satisfies the inequality
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F32. mathematical-expression · PDF p.942 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
R(\theta ,\theta ^
```

- **原始转写:** `R(θ,θ^`
- **英文上下文:** R(θ,θ^JS) < R(θ,θ)^ for all θ, and therefore the usual
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F33. inequality · PDF p.942 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
) < R(\theta ,\theta )^
```

- **原始转写:** `) < R(θ,θ)^`
- **英文上下文:** R(θ,θ^JS) < R(θ,θ)^ for all θ, and therefore the usual
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F34. mathematical-expression · PDF p.942 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
∥\theta ^∥^{2}
```

- **原始转写:** `∥θ^∥2`
- **英文上下文:** The amount of shrinkage is small if ∥θ^∥2is large and
- **转写说明:** clean mathematical typography

### F35. mathematical-expression · PDF p.942 · `high`

$$
x \mapsto x_{+}
$$

- **原始转写:** `x ↦x+`
- **英文上下文:** involves the nondifferentiable function x ↦x+.) While
- **转写说明:** clean mathematical typography


## 定理、命题与理论陈述

### T1. 定理 · PDF p.941-943 · `high`

**中文导读：** 这是“Admissibility and Stein’s Paradox”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> The proof itself has had many ramifications: it gave rise to what is called “Stein’s method” in probability theory—this is a method for proving things like the central limit theorem for complex dependent problems.

### T2. 理论陈述 · PDF p.941-943 · `medium`

**中文导读：** 这是“Admissibility and Stein’s Paradox”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> (It can be shown that any admissible estimator in a normal measurement problem is an analytic function of the observations.


## 数学概念清单

- **inadmissible — inadmissible** · PDF p.941
- **二 — two** · PDF p.942
- **in — in** · PDF p.942
- **James-Stein estimator — James-Stein estimator** · PDF p.942

## 展开的原书交叉引用

本条目没有检测到显式方括号交叉引用。

## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
