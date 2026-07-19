---
id: section-application-finance-2-1-black-and-scholes-785d92c
lang: cn
name: Black 与 Scholes
name_other: Black and Scholes
name_cn: Black 与 Scholes
name_en: Black and Scholes
kind: section
kind_label: 原文章节
branch: applications
branch_name: 跨学科应用
summary: 本节围绕“Black 与 Scholes”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“货币与金融数学”以及跨学科应用知识体系中的位置。
summary_cn: 本节围绕“Black 与 Scholes”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“货币与金融数学”以及跨学科应用知识体系中的位置。
summary_en: Within “The Mathematics of Money,” this section develops the topic's definitions, questions, examples, and conceptual
  relationships for “Black and Scholes.” It is indexed as part of Applications & Interdisciplinary Mathematics and connected
  to the source hierarchy and every explicit cross-reference detected in the book.
intuition: ''
objects:
- dynamic
- arbitrage
- portfolio
- logarithm
- drift
- volatility
- riskless profit
- Black-Scholes
- 方程
key_ideas: []
questions:
- 现实系统如何建模？
- 模型的假设和误差是什么？
- 数学结构如何产生可操作结论？
section: VII.9 §2.1
book_page: 910
book_page_end: 912
pdf_page: 933
pdf_page_end: 935
author: Mark Joshi
status: null
status_cn: null
status_en: null
level: 4
value: 1.9200000000000002
color: '#84cc16'
keywords:
- Black 与 Scholes
- Black and Scholes
- VII.9 §2.1
- 货币与金融数学
- The Mathematics of Money
- dynamic
- arbitrage
- portfolio
- logarithm
- drift
- volatility
- riskless profit
- Black-Scholes
- 方程
source_synopsis_en: ''
outline: []
parent: section-application-finance-2-derivatives-pricing-1553829
parent_article: application-finance
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: 6f667b8707f9a15a9c49d88048e7e91bbde97c1b241e10b40af885bf5979fae4
source_character_count: 6040
content_path: cn/applications/section-application-finance-2-1-black-and-scholes-785d92c.md
relations:
- target: section-application-finance-2-derivatives-pricing-1553829
  type: belongs_to
  label: 归属
  note: “Black 与 Scholes”是“衍生品定价”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: section-article-i-3-some-fundamental-mathematical-definitions-5-4-partial-differential-equations-ae45c9a
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“Black 与 Scholes”显式引用“偏微分方程（I.3 §5.4）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 935
  count: 1
  evidence_en:
  - ables, setting τ = T - t and X = log S , then the BS equation becomes the heat equation [I.3 §5.4] with an extra first-order
    term which can easily be removed. This
- target: field-stochastic-processes
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“Black 与 Scholes”显式引用“随机过程（IV.24）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 933
  count: 1
  evidence_en:
  - laid down by Bachelier (1900) in his thesis; his mathematical study of brownian motion [IV.24] preceded (1)
math_content_version: 0.5.0
source_catalog_id: section-application-finance-2-1-black-and-scholes-785d92c
definition_count: 5
theory_statement_count: 6
formula_count: 17
concept_marker_count: 9
expanded_reference_count: 2
formula_confidence:
  high: 16
  low: 1
---

# Black 与 Scholes

> English: **Black and Scholes**

## 概览

本节围绕“Black 与 Scholes”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“货币与金融数学”以及跨学科应用知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**跨学科应用**
- 原书位置：**VII.9 §2.1**
- 书中页码：**910**
- PDF 页码：**933**
- 作者：**Mark Joshi**
- 所属文章：**货币与金融数学** / Mathematics of Money

## 核心问题

- 现实系统如何建模？
- 模型的假设和误差是什么？
- 数学结构如何产生可操作结论？

## 直接联系

- **归属** → **衍生品定价**：“Black 与 Scholes”是“衍生品定价”之下的原文章节节点。
- **书内交叉引用** → **偏微分方程**：原书在“Black 与 Scholes”中显式指向“偏微分方程”（聚合 1 次）。
- **书内交叉引用** → **随机过程**：原书在“Black 与 Scholes”中显式指向“随机过程”（聚合 1 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# Black and Scholes：完整数学理论卡

> English: **Black and Scholes**

## 来源与覆盖

- **原书位置:** VII.9 §2.1
- **数学分支:** applications
- **定义陈述:** 5
- **理论陈述:** 6
- **公式:** 17
- **概念标记:** 9
- **显式引用:** 2

## 严谨定义与定义性陈述

### D1. logarithm

- **英文术语:** logarithm
- **证据位置:** PDF p.933-935; confidence `medium`

**中文结构化表述：** “logarithm”的严格含义由下列英文陈述给出。

**原文严谨表述：**

> It is natural to model them by means of a Brownian motion with an extra “drift term.” This is what Black and Scholes did, except that it was the logarithm of the share price S = S t that was assumed to follow a Brownian motion W t with a drift.

### D2. drift

- **英文术语:** drift
- **证据位置:** PDF p.933-935; confidence `high`

**中文结构化表述：** 原文将该对象命名为“drift”；严格条件见英文陈述。

**原文严谨表述：**

> (3) Notice that the expectation of log S is log S 0 + μt, so it changes at a rate μ, which is called the drift.

### D3. volatility

- **英文术语:** volatility
- **证据位置:** PDF p.933-935; confidence `medium`

**中文结构化表述：** “volatility”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> The term σ is known as the volatility.

### D4. Definition 4

- **英文术语:** Definition 4
- **证据位置:** PDF p.933-935; confidence `medium`

**中文结构化表述：** “”的严格含义由下列英文陈述给出。

**原文严谨表述：**

> This means that the expected behavior of the share’s future mean price does not affect the price of the call option; our beliefs about the probability that the option will be used do not affect its price.

### D5. Definition 5

- **英文术语:** Definition 5
- **证据位置:** PDF p.933-935; confidence `medium`

**中文结构化表述：** “”的严格含义由下列英文陈述给出。

**原文严谨表述：**

> This means that the value of an option behaves in a similar way to time-reversed heat: it diffuses and spreads out the farther back one gets from the option’s expiry and the more uncertainty there is about the value of the share at time T.


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. equation-or-identity · PDF p.934 · `high`

$$
(S, t, r, \sigma, T) = S\Phi (d_{1}) -Ke^{- r(T - t)} \Phi (d_{2}),
$$

- **原始转写:** `(S, t, r, σ, T) = SΦ(d1) -Ke-r(T-t)Φ(d2),`
- **英文上下文:** 100 108 116 124 132 140 Share price (4) d1 =log(S/K) + (r + σ 2/2)(T -t)
- **转写说明:** clean mathematical typography

### F2. equation-or-identity · PDF p.934 · `high`

$$
d_{1} =\log(S/K) + (r +T - \sigma 2t/2)(T -t)
$$

- **原始转写:** `d1 =log(S/K) + (r +T - σ 2t/2)(T -t)`
- **英文上下文:** BS(S, t, r, σ, T) = SΦ(d1) -Ke-r(T-t)Φ(d2), (4) d2 =log(S/K) + (r -σ 2/2)(T -t) √
- **转写说明:** clean mathematical typography

### F3. equation-or-identity · PDF p.934 · `high`

$$
d_{2} =\log(S/K) + (r -T -\sigma 2t/2)(T -t)
$$

- **原始转写:** `d2 =log(S/K) + (r -T -σ 2t/2)(T -t)`
- **英文上下文:** σ T -t
- **转写说明:** clean mathematical typography

### F4. equation-or-identity · PDF p.934 · `high`

$$
S = S_{t}
$$

- **原始转写:** `S = St`
- **英文上下文:** share price S = St that was assumed to follow a Brown-
- **转写说明:** clean mathematical typography

### F5. mathematical-expression · PDF p.934 · `high`

$$
-\infty, \Phi (x)
$$

- **原始转写:** `-∞, Φ(x)`
- **英文上下文:** to ∞, Φ(x) tends to 1, and as x tends to -∞, Φ(x) tends
- **转写说明:** clean mathematical typography

### F6. mathematical-expression · PDF p.934 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
\infty , \Phi (x)
```

- **原始转写:** `∞, Φ(x)`
- **英文上下文:** to ∞, Φ(x) tends to 1, and as x tends to -∞, Φ(x) tends
- **转写说明:** clean mathematical typography

### F7. inequality · PDF p.934 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
\infty if S_{T} > K
```

- **原始转写:** `∞if ST > K`
- **英文上下文:** to 0. If we let t tend to T, we find that d1 and d2 tend tively rather than additively. (For example, we measure inflation in terms of percentage increases.) They also if ST < K. It follows that the price C(S, t) converges to
- **转写说明:** clean mathematical typography

### F8. inequality · PDF p.934 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
(S_{T} /K) > 0) and to -\infty
```

- **原始转写:** `(ST /K) > 0) and to -∞`
- **英文上下文:** to 0. If we let t tend to T, we find that d1 and d2 tend tively rather than additively. (For example, we measure inflation in terms of percentage increases.) They also if ST < K. It follows that the price C(S, t) converges to
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F9. inequality · PDF p.934 · `high`

$$
S_{T} < K
$$

- **原始转写:** `ST < K`
- **英文上下文:** if ST < K. It follows that the price C(S, t) converges to
- **转写说明:** clean mathematical typography

### F10. mathematical-expression · PDF p.934 · `high`

$$
(S_{T} -K, 0)
$$

- **原始转写:** `(ST -K, 0)`
- **英文上下文:** max(ST -K, 0), which is the value of a call option at
- **转写说明:** clean mathematical typography

### F11. equation-or-identity · PDF p.934 · `high`

$$
B S_{t} = = \log B_{0}e S_{rt 0}. + \mu t + \sigma W_{t},
$$

- **原始转写:** `B St = = log B0e Srt0. + μt + σWt,`
- **英文上下文:** figure 1. There are a number of interesting aspects to this (3) and most important result is that the price is unique.
- **转写说明:** clean mathematical typography

### F12. mathematical-expression · PDF p.934 · `high`

$$
S_{0} + \mu t
$$

- **原始转写:** `S0 + μt`
- **英文上下文:** Notice that the expectation of log S is log S0 + μt, so it
- **转写说明:** clean mathematical typography

### F13. mathematical-expression · PDF p.935 · `high`

$$
\sigma _{2} 2S^{2} \partial ^{2}C
$$

- **原始转写:** `2σ 2S2 ∂2C`
- **英文上下文:** ential equation (PDE) now known as the Black-Scholes equation, or BS equation for short: ∂t+ rS ∂C ∂C
- **转写说明:** clean mathematical typography

### F14. mathematical-expression · PDF p.935 · `high`

$$
\partial t+ rS \partial C
$$

- **原始转写:** `∂t+ rS ∂C`
- **英文上下文:** equation, or BS equation for short: 2σ 2S2 ∂2C ∂C ∂S+ 1
- **转写说明:** clean mathematical typography

### F15. mathematical-expression · PDF p.935 · `high`

$$
\partial C \partial S+ 1
$$

- **原始转写:** `∂C∂S+ 1`
- **英文上下文:** 2σ 2S2 ∂2C ∂t+ rS ∂C ∂S2 = rC. This part of the proof did not rely on the derivative
- **转写说明:** clean mathematical typography

### F16. equation-or-identity · PDF p.935 · `high`

$$
\partial S_{2} = rC.
$$

- **原始转写:** `∂S2 = rC.`
- **英文上下文:** ∂C ∂S+ 1 This part of the proof did not rely on the derivative being a call option: there is in fact a large class of
- **转写说明:** clean mathematical typography

### F17. equation-or-identity · PDF p.935 · `high`

$$
\tau = T -t
$$

- **原始转写:** `τ = T -t`
- **英文上下文:** ables, setting τ = T -t and X = log S, then the BS equa-
- **转写说明:** clean mathematical typography


## 定理、命题与理论陈述

### T1. 理论陈述 · PDF p.933-935 · `medium`

**中文导读：** 这是“Black and Scholes”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> They showed that, under certain reasonable assumptions, it was possible to use the principle of no arbitrage to guarantee a unique price for a call option.

### T2. 理论陈述 · PDF p.933-935 · `medium`

**中文导读：** 这是“Black and Scholes”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> The result of Black and Scholes was deduced by extending the principle of no arbitrage to encompass the idea that an arbitrage could result not just from static VII.9.

### T3. 理论陈述 · PDF p.933-935 · `medium`

**中文导读：** 这是“Black and Scholes”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> It is this principle of no dynamic arbitrage that underpins derivatives pricing.

### T4. 公式性陈述 · PDF p.933-935 · `medium`

**中文导读：** 这是“Black and Scholes”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> In order to properly formulate the principle, we have to use the language of probability theory.

### T5. 公式性陈述 · PDF p.933-935 · `medium`

**中文导读：** 这是“Black and Scholes”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> There are a number of interesting aspects to this result that go far beyond the formula itself.

### T6. 公式性陈述 · PDF p.933-935 · `medium`

**中文导读：** 这是“Black and Scholes”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> A second fact, which may seem rather paradoxical, is that μ, the drift, does not appear anywhere in the Black- Scholes formula.


## 数学概念清单

- **dynamic — dynamic** · PDF p.934
- **arbitrage — arbitrage** · PDF p.934
- **portfolio — portfolio** · PDF p.934
- **logarithm — logarithm** · PDF p.934
- **drift — drift** · PDF p.934
- **volatility — volatility** · PDF p.934
- **riskless profit — riskless profit** · PDF p.934
- **Black-Scholes — Black-Scholes** · PDF p.935
- **方程 — equation** · PDF p.935

## 展开的原书交叉引用

### R1. 偏微分方程 (I.3 §5.4)

- **对应英文:** Partial Differential Equations
- **图谱节点:** `section-article-i-3-some-fundamental-mathematical-definitions-5-4-partial-differential-equations-ae45c9a`
- **出现次数:** 1
- **证据 PDF 页:** 935
> 原文在 PDF 第 935 页显式引用“偏微分方程（I.3 §5.4）”。

### R2. 随机过程 (IV.24)

- **对应英文:** Stochastic Processes
- **图谱节点:** `field-stochastic-processes`
- **出现次数:** 1
- **证据 PDF 页:** 933
> 原文在 PDF 第 933 页显式引用“随机过程（IV.24）”。


## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
