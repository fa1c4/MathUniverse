---
id: section-application-economics-7-insurance-e380ae4
lang: cn
name: 保险
name_other: Insurance
name_cn: 保险
name_en: Insurance
kind: section
kind_label: 原文章节
branch: applications
branch_name: 跨学科应用
summary: 本节围绕“保险”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“数学与经济推理”以及跨学科应用知识体系中的位置。
summary_cn: 本节围绕“保险”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“数学与经济推理”以及跨学科应用知识体系中的位置。
summary_en: Within “Mathematics and Economic Reasoning,” this section develops the topic's definitions, questions, examples,
  and conceptual relationships for “Insurance.” It is indexed as part of Applications & Interdisciplinary Mathematics and
  connected to the source hierarchy and every explicit cross-reference detected in the book.
intuition: ''
objects:
- stage game
- grim
- total
- tef
- enset
- 随机变量 [III.71 §4] ˜ X
key_ideas: []
questions:
- 现实系统如何建模？
- 模型的假设和误差是什么？
- 数学结构如何产生可操作结论？
section: VII.8 §7
book_page: 903
book_page_end: 906
pdf_page: 926
pdf_page_end: 929
author: Partha Dasgupta
status: null
status_cn: null
status_en: null
level: 3
value: 2.45
color: '#84cc16'
keywords:
- 保险
- Insurance
- VII.8 §7
- 数学与经济推理
- Mathematics and Economic Reasoning
- stage game
- grim
- total
- tef
- enset
- 随机变量 [III.71 §4] ˜ X
source_synopsis_en: ''
outline: []
parent: application-economics
parent_article: application-economics
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: 2af9e01e565a081b12fd1fbac95bded28aa0d555dfc4da56d8be50be94ed97c3
source_character_count: 13857
content_path: cn/applications/section-application-economics-7-insurance-e380ae4.md
relations:
- target: application-economics
  type: belongs_to
  label: 归属
  note: “保险”是“数学与经济推理”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: section-concept-probability-distributions-4-random-variables-mean-and-variance-b470cd0
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“保险”显式引用“Random Variables, Mean, and Variance（III.71 §4）”，聚合 2 次。
  directed: true
  weight: 0.48
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 926
  - 929
  count: 2
  evidence_en:
  - to reduce that risk. (Formally, a random variable [III.71 §4] ˜ X is said to be riskier than a random vari-
  - households and enough independence of their risk, the law of large numbers [III.71 §4] practically guarantees that equal
    sharing among those households will
math_content_version: 0.5.0
source_catalog_id: section-application-economics-7-insurance-e380ae4
definition_count: 7
theory_statement_count: 2
formula_count: 22
concept_marker_count: 6
expanded_reference_count: 1
formula_confidence:
  low: 10
  high: 12
---

# 保险

> English: **Insurance**

## 概览

本节围绕“保险”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“数学与经济推理”以及跨学科应用知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**跨学科应用**
- 原书位置：**VII.8 §7**
- 书中页码：**903**
- PDF 页码：**926**
- 作者：**Partha Dasgupta**
- 所属文章：**数学与经济推理** / Mathematics and Economic Reasoning

## 核心问题

- 现实系统如何建模？
- 模型的假设和误差是什么？
- 数学结构如何产生可操作结论？

## 直接联系

- **归属** → **数学与经济推理**：“保险”是“数学与经济推理”之下的原文章节节点。
- **书内交叉引用** → **随机变量、均值与方差**：原书在“保险”中显式指向“随机变量、均值与方差”（聚合 2 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# Insurance：完整数学理论卡

> English: **Insurance**

## 来源与覆盖

- **原书位置:** VII.8 §7
- **数学分支:** applications
- **定义陈述:** 7
- **理论陈述:** 2
- **公式:** 22
- **概念标记:** 6
- **显式引用:** 1

## 严谨定义与定义性陈述

### D1. 随机变量 [III.71 §4] ˜ X

- **英文术语:** random variable [III.71 §4] ˜ X
- **证据位置:** PDF p.926-929; confidence `high`

**中文结构化表述：** 当满足以下条件时，称该对象为“随机变量 [III.71 §4] ˜ X”： there is a random variable Z ˜ with zero mean such that ˜ X has the same distribution as Y ˜ + Z ˜ 。

**原文严谨表述：**

> (Formally, a random variable [III.71 §4] ˜ X is said to be riskier than a random variable Y ˜ if there is a random variable Z ˜ with zero mean such that ˜ X has the same distribution as Y ˜ + Z ˜.

### D2. Definition 2

- **英文术语:** Definition 2
- **证据位置:** PDF p.926-929; confidence `medium`

**中文结构化表述：** “”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> In this case, ˜ X and Y ˜ have the same mean but ˜ X is more “spread out.”) As long as it does not cost too much, riskaverse households will want to reduce risk by purchasing insurance: in fact, avoiding risk would seem to be a universal urge.

### D3. Definition 3

- **英文术语:** Definition 3
- **证据位置:** PDF p.926-929; confidence `medium`

**中文结构化表述：** “”的严格含义由下列英文陈述给出。

**原文严谨表述：**

> This means that h will prefer a sure level of consumption to a risky one with mean equal to that sure level.

### D4. Definition 4

- **英文术语:** Definition 4
- **证据位置:** PDF p.926-929; confidence `medium`

**中文结构化表述：** “”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> We will make use of this measure when discussing intertemporal choices.) To see how households could gain by pooling their risks, let us write ˜ X h = μ + ˜ ε h, where ˜ ε h is a random variable with mean zero, variance σ 2, and finite support.

### D5. Definition 5

- **英文术语:** Definition 5
- **证据位置:** PDF p.926-929; confidence `medium`

**中文结构化表述：** “”的严格含义由下列英文陈述给出。

**原文严谨表述：**

> To see why, notice first that the luckiest households will renege because their outputs are above the average; but this means that the next luckiest set of households will renege because their outputs are above the reduced average; and so on, down to the unluckiest households.

### D6. Definition 6

- **英文术语:** Definition 6
- **证据位置:** PDF p.926-929; confidence `medium`

**中文结构化表述：** “”的严格含义由下列英文陈述给出。

**原文严谨表述：**

> Therefore, h ’s own best option in all following periods will be to defect also, which means that subsequent to a single deviation by h, the outcome can be predicted to be pure self-sufficiency.

### D7. Definition 7

- **英文术语:** Definition 7
- **证据位置:** PDF p.926-929; confidence `medium`

**中文结构化表述：** “”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> For example, political instability (in the extreme, civil war) can mean that households are increasingly concerned that they will be forced to disperse from their village.


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. mathematical-expression · PDF p.926 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
X_{h}))
```

- **原始转写:** `Xh))`
- **英文上下文:** X is more Xh, with expected value μ, which is assumed to be
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F2. inequality · PDF p.927 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
W(\mu ) > E(W(
```

- **原始转写:** `W(μ) > E(W(`
- **英文上下文:** strict concavity of W implies that W(μ) > E(W(˜
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F3. definition · PDF p.927 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
X_{h})). So ¯\mu
```

- **原始转写:** `Xh)). So ¯μ`
- **英文上下文:** with mean equal to that sure level. In short, h is risk averse. Define a number ¯μ by W(μ)¯ = E(W(˜ is the level of production that achieves the expected well-being. This will be less than μ, and so μ -μ¯ is a
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F4. definition · PDF p.927 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
= E(W(
```

- **原始转写:** `= E(W(`
- **英文上下文:** averse. Define a number ¯μ by W(μ)¯ = E(W(˜
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F5. mathematical-expression · PDF p.927 · `high`

$$
-XW^{\\text{prime} \\text{prime} } (X)/W^{\\text{prime}}(X)
$$

- **原始转写:** `-XW′′(X)/W′(X)`
- **英文上下文:** ciated with ˜ Xh. (A useful measure of curvature turns measure when discussing intertemporal choices.) To see how households could gain by pooling their risks,
- **转写说明:** clean mathematical typography

### F6. mathematical-expression · PDF p.927 · `high`

$$
(1 + \delta )^{t}
$$

- **原始转写:** `(1 + δ)t`
- **英文上下文:** its well-being at time t by a factor (1 + δ)t: that is,
- **转写说明:** clean mathematical typography

### F7. equation-or-identity · PDF p.927 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
X_{h} = \mu +
```

- **原始转写:** `Xh = μ +`
- **英文上下文:** Xh = μ + ˜εh, where ˜εh is a random vari-
- **转写说明:** expression appears truncated

### F8. mathematical-expression · PDF p.927 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
\varepsilon _{h ′} )/H
```

- **原始转写:** `εh′)/H`
- **英文上下文:** ˜εh′)/H, and if there is no agreement, then it
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F9. mathematical-expression · PDF p.927 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
\mu + (
```

- **原始转写:** `μ + (`
- **英文上下文:** participating in the agreement, then Y˜h(t) will be ˜εh′)/H, and if there is no agreement, then it for each t ⩾0, the expected well-being of h at time t and divided it by (1 + δ)t. Then we added these
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F10. mathematical-expression · PDF p.927 · `high`

$$
\mu + ˜\varepsilon _{h}
$$

- **原始转写:** `μ + ˜εh`
- **英文上下文:** participating in the agreement, then Y˜h(t) will be ˜εh′)/H, and if there is no agreement, then it for each t ⩾0, the expected well-being of h at time t and divided it by (1 + δ)t. Then we added these
- **转写说明:** clean mathematical typography

### F11. integral · PDF p.927 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
\int\frac{\infty}{0}E(W(Y˜_{h}(t)))/(1 + \delta )^{t} t
```

- **原始转写:** `∞0E(W(Y˜h(t)))/(1 + δ)t t`
- **英文上下文:** participating in the agreement, then Y˜h(t) will be ˜εh′)/H, and if there is no agreement, then it for each t ⩾0, the expected well-being of h at time t and divided it by (1 + δ)t. Then we added these
- **转写说明:** clean mathematical typography

### F12. inequality · PDF p.927 · `high`

$$
X_{h \\text{prime} } /H)) > E(W(
$$

- **原始转写:** `Xh′/H)) > E(W(`
- **英文上下文:** XH, which is an improvement on self-sufficiency ˜ because E(W(Xh)). The problem is
- **转写说明:** clean mathematical typography

### F13. mathematical-expression · PDF p.927 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
E(W(
```

- **原始转写:** `E(W(`
- **英文上下文:** ˜ Xh′/H)) > E(W(˜ Xh)). The problem is that, without an enforcement mechanism, the agree-
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F14. mathematical-expression · PDF p.928 · `high`

$$
B + (H -1)A
$$

- **原始转写:** `B + (H -1)A`
- **英文上下文:** markets that pool the risks of hundreds of thousands H δ < L W(B) -W
- **转写说明:** clean mathematical typography

### F15. inequality · PDF p.928 · `high`

$$
\delta < L W(B) -W
$$

- **原始转写:** `δ < LW(B) -W`
- **英文上下文:** H B + (H -1)A. (1)
- **转写说明:** clean mathematical typography

### F16. inequality · PDF p.928 · `high`

$$
\delta > L W(B) -W
$$

- **原始转写:** `δ > LW(B) -W`
- **英文上下文:** H B + (H -1)A. (2)
- **转写说明:** clean mathematical typography

### F17. mathematical-expression · PDF p.928 · `high`

$$
(B + (H -1)A)/H
$$

- **原始转写:** `(B + (H -1)A)/H`
- **英文上下文:** in this eventuality is (B + (H -1)A)/H, the one-period
- **转写说明:** clean mathematical typography

### F18. mathematical-expression · PDF p.928 · `high`

$$
W(B) -W B + (H -1)A
$$

- **原始转写:** `W(B) -WB + (H -1)A`
- **英文上下文:** gain that household h would enjoy from defecting is But from (1) and (2) we know that if δ increases suffi- H offers an explanation for why, in recent decades, coop-
- **转写说明:** clean mathematical typography

### F19. mathematical-expression · PDF p.928 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
be E(W( X_{h ′} /H)) -E(W(˜
```

- **原始转写:** `be E(W(Xh′/H)) -E(W(˜`
- **英文上下文:** ˜ when people have reasons to value the future benefits Xh)). In order to simplify
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F20. mathematical-expression · PDF p.928 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
X_{h ′} /H)) -E(W(X˜_{h}))
```

- **原始转写:** `Xh′/H)) -E(W(X˜h))`
- **英文上下文:** Xh′/H)) -E(W(˜ be E(W(In the above analysis, we allowed for the possibility as L. Household h can then calculate that the expected
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F21. mathematical-expression · PDF p.928 · `high`

$$
(_{1}1 + \delta )^{- t}
$$

- **原始转写:** `1(1 + δ)-t`
- **英文上下文:** 1(1 + δ)-t, which equals L/δ. If this future loss
- **转写说明:** clean mathematical typography

### F22. inequality · PDF p.928 · `high`

$$
\delta > W(B) -W
$$

- **原始转写:** `δ > W(B) -W`
- **英文上下文:** contrast, have access to an elaborate set of insurance L markets that pool the risks of hundreds of thousands H
- **转写说明:** clean mathematical typography


## 定理、命题与理论陈述

### T1. 理论陈述 · PDF p.926-929 · `medium`

**中文导读：** 这是“Insurance”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> However, the strict concavity of W implies that W(μ) > E (W(˜ put this in words: h ’s well-being at the average level of production is greater than the expectation of h ’s wellbeing if the production is random.

### T2. 理论陈述 · PDF p.926-929 · `high`

**中文导读：** 这是“Insurance”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> With enough households and enough independence of their risk, the law of large numbers [III.71 §4] practically guarantees that equal sharing among those households will provide each one with the average μ.


## 数学概念清单

- **stage game — stage game** · PDF p.927
- **grim — grim** · PDF p.927
- **total — total** · PDF p.928
- **tef — tef** · PDF p.929
- **enset — enset** · PDF p.929
- **随机变量 [III.71 §4] ˜ X — random variable [III.71 §4] ˜ X** · PDF p.926

## 展开的原书交叉引用

### R1. Random Variables, Mean, and Variance (III.71 §4)

- **对应英文:** Random Variables, Mean, and Variance
- **图谱节点:** `section-concept-probability-distributions-4-random-variables-mean-and-variance-b470cd0`
- **出现次数:** 2
- **证据 PDF 页:** 926, 929
> 原文在 PDF 第 926 页显式引用“Random Variables, Mean, and Variance（III.71 §4）”。
> 原文在 PDF 第 929 页显式引用“Random Variables, Mean, and Variance（III.71 §4）”。


## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
