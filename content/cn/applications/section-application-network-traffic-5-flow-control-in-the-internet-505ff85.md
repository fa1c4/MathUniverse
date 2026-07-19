---
id: section-application-network-traffic-5-flow-control-in-the-internet-505ff85
lang: cn
name: 互联网中的流量控制
name_other: Flow Control in the Internet
name_cn: 互联网中的流量控制
name_en: Flow Control in the Internet
kind: section
kind_label: 原文章节
branch: applications
branch_name: 跨学科应用
summary: 本节围绕“互联网中的流量控制”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“网络流量数学”以及跨学科应用知识体系中的位置。
summary_cn: 本节围绕“互联网中的流量控制”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“网络流量数学”以及跨学科应用知识体系中的位置。
summary_en: Within “The Mathematics of Traffic in Networks,” this section develops the topic's definitions, questions, examples,
  and conceptual relationships for “Flow Control in the Internet.” It is indexed as part of Applications & Interdisciplinary
  Mathematics and connected to the source hierarchy and every explicit cross-reference detected in the book.
intuition: ''
objects:
- transmission 控制 protocol
- sequence 数
- sliding window
- congestion window
- round-trip time
- slack 变量
- utility
- 函数
- concave
key_ideas: []
questions:
- 现实系统如何建模？
- 模型的假设和误差是什么？
- 数学结构如何产生可操作结论？
section: VII.4 §5
book_page: 868
book_page_end: 870
pdf_page: 891
pdf_page_end: 893
author: Frank Kelly
status: null
status_cn: null
status_en: null
level: 3
value: 2.45
color: '#84cc16'
keywords:
- 互联网中的流量控制
- Flow Control in the Internet
- VII.4 §5
- 网络流量数学
- The Mathematics of Traffic in Networks
- transmission 控制 protocol
- sequence 数
- sliding window
- congestion window
- round-trip time
- slack 变量
- utility
- 函数
- concave
source_synopsis_en: ''
outline: []
parent: application-network-traffic
parent_article: application-network-traffic
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: 81d159bbfba5573b7d858b3b3aca0866ae9a63df17fa55a9a3669bab4c41999c
source_character_count: 12058
content_path: cn/applications/section-application-network-traffic-5-flow-control-in-the-internet-505ff85.md
relations:
- target: application-network-traffic
  type: belongs_to
  label: 归属
  note: “互联网中的流量控制”是“网络流量数学”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
math_content_version: 0.5.0
source_catalog_id: section-application-network-traffic-5-flow-control-in-the-internet-505ff85
definition_count: 4
theory_statement_count: 1
formula_count: 31
concept_marker_count: 9
expanded_reference_count: 0
formula_confidence:
  high: 26
  medium: 2
  low: 3
---

# 互联网中的流量控制

> English: **Flow Control in the Internet**

## 概览

本节围绕“互联网中的流量控制”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“网络流量数学”以及跨学科应用知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**跨学科应用**
- 原书位置：**VII.4 §5**
- 书中页码：**868**
- PDF 页码：**891**
- 作者：**Frank Kelly**
- 所属文章：**网络流量数学** / Mathematics of Traffic in Networks

## 核心问题

- 现实系统如何建模？
- 模型的假设和误差是什么？
- 数学结构如何产生可操作结论？

## 直接联系

- **归属** → **网络流量数学**：“互联网中的流量控制”是“网络流量数学”之下的原文章节节点。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# Flow Control in the Internet：完整数学理论卡

> English: **Flow Control in the Internet**

## 来源与覆盖

- **原书位置:** VII.4 §5
- **数学分支:** applications
- **定义陈述:** 4
- **理论陈述:** 1
- **公式:** 31
- **概念标记:** 9
- **显式引用:** 0

## 严谨定义与定义性陈述

### D1. sliding window

- **英文术语:** sliding window
- **证据位置:** PDF p.891-893; confidence `high`

**中文结构化表述：** 原文将该对象命名为“sliding window”；严格条件见英文陈述。

**原文严谨表述：**

> The source keeps a copy of each packet sent until it has been positively acknowledged; these copies form what is called a sliding window, and allow packets lost in transfer to be sent again by the source.

### D2. Definition 2

- **英文术语:** Definition 2
- **证据位置:** PDF p.891-893; confidence `medium`

**中文结构化表述：** “”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> Suppose that a network consists of a set of nodes connected by directed links, like the network illustrated in figure 1.

### D3. sliding window

- **英文术语:** sliding window
- **证据位置:** PDF p.891-893; confidence `medium`

**中文结构化表述：** “sliding window”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> Now at any given time the sliding window consists of those packets that have been sent but not acknowledged.

### D4. sliding window

- **英文术语:** sliding window
- **证据位置:** PDF p.891-893; confidence `medium`

**中文结构化表述：** “sliding window”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> Therefore, if a packet has just been acknowledged and its round-trip has taken time T r, the sliding window consists of all packets sent out in the last T r time units.


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. definition · PDF p.892 · `high`

$$
y = Ax
$$

- **原始转写:** `y = Ax`
- **英文上下文:** As we did then, let us define a vector y = Ax, so that
- **转写说明:** clean mathematical typography

### F2. definition · PDF p.892 · `high`

$$
(^{- 1}1 -p) -^{1}
$$

- **原始转写:** `-1(1 -p) -1`
- **英文上下文:** As we did then, let us define a vector y = Ax, so that yj is the total flow through link j, obtained by summing 2cwnd p. xr over each route r that passes through link j. Let pj
- **转写说明:** clean mathematical typography

### F3. mathematical-expression · PDF p.892 · `medium`

$$
2(1 -p)
$$

- **原始转写:** `2(1 -p)`
- **英文上下文:** capacity Cj of link j, then pj will be zero; there will be no dropped packets at link j if the link is not full. And.
- **转写说明:** fragment, residual prose, or long multi-line expression

### F4. equation-or-identity · PDF p.892 · `high`

$$
y_{j} = C_{j}
$$

- **原始转写:** `yj = Cj`
- **英文上下文:** if pj > 0 then yj = Cj; if packets are dropped then the
- **转写说明:** clean mathematical typography

### F5. equation-or-identity · PDF p.892 · `high`

$$
p_{r} =_{j \in J}
$$

- **原始转写:** `pr =j∈J`
- **英文上下文:** \sum pjAjr. j∈J(1-pj)Ajr,
- **转写说明:** clean mathematical typography

### F6. matrix · PDF p.892 · `high`

$$
A = (A_{jr}, j \in J, r \in R)
$$

- **原始转写:** `A = (Ajr, j ∈J, r ∈R)`
- **英文上下文:** work illustrated in figure 1. As earlier, let J be the set of directed links, let R be the set of routes, and let (The exact formula would be (1-pr) = matrix. When a request reaches a computer in this net-
- **转写说明:** clean mathematical typography

### F7. mathematical-expression · PDF p.892 · `high`

$$
(_{j \in J}1-p_{j})^{A jr},
$$

- **原始转写:** `j∈J(1-pj)Ajr,`
- **英文上下文:** pr = j∈J 2(1 -pr)
- **转写说明:** clean mathematical typography

### F8. equation-or-identity · PDF p.892 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
(1-p_{r} ) =
```

- **原始转写:** `(1-pr) =`
- **英文上下文:** (The exact formula would be (1-pr) =
- **转写说明:** expression appears truncated

### F9. mathematical-expression · PDF p.892 · `high`

$$
/T_{r r}
$$

- **原始转写:** `r /Tr`
- **英文上下文:** Since xr = cwndr /Tr, our earlier calculation of cwnd
- **转写说明:** clean mathematical typography

### F10. equation-or-identity · PDF p.892 · `high`

$$
x_{r} = 1 2(1 -p_{r} )
$$

- **原始转写:** `xr =12(1 -pr)`
- **英文上下文:** j∈J(1-pj)Ajr,. Tr
- **转写说明:** clean mathematical typography

### F11. equation-or-identity · PDF p.892 · `high`

$$
x = (x_{r}, r \in R)
$$

- **原始转写:** `x = (xr, r ∈R)`
- **英文上下文:** Is it possible to choose the rates x = (xr, r ∈R) and
- **转写说明:** clean mathematical typography

### F12. equation-or-identity · PDF p.892 · `high`

$$
p = (p_{j}, j \in J)
$$

- **原始转写:** `p = (pj, j ∈J)`
- **英文上下文:** the drop probabilities p = (pj, j ∈J) in a consistent
- **转写说明:** clean mathematical typography

### F13. definition · PDF p.892 · `high`

$$
/T_{r r}.
$$

- **原始转写:** `r /Tr.`
- **英文上下文:** it.4Finally, define a variable xr to be cwndr /Tr.
- **转写说明:** clean mathematical typography

### F14. inequality · PDF p.892 · `high`

$$
xAx^{r \in} \ge ^{R} \le 0,C.
$$

- **原始转写:** `xAxr∈ ⩾R ⩽0,C.`
- **英文上下文:** Maximize Tr subject to
- **转写说明:** clean mathematical typography

### F15. inequality · PDF p.892 · `high`

$$
Ax \le C
$$

- **原始转写:** `Ax ⩽C`
- **英文上下文:** might expect: in particular, the inequality Ax ⩽C sim-
- **转写说明:** clean mathematical typography

### F16. equation-or-identity · PDF p.893 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
(x) =
```

- **原始转写:** `(x) =`
- **英文上下文:** x 1 + u2 du. From this form, we see that its derivative with respect to x is 1/(1 + x2).
- **转写说明:** expression appears truncated

### F17. definition · PDF p.893 · `high`

$$
1 + u^{2} du.
$$

- **原始转写:** `1 + u2 du.`
- **英文上下文:** function tan, and can also be defined as x arctan(x) = From this form, we see that its derivative with respect
- **转写说明:** clean mathematical typography

### F18. mathematical-expression · PDF p.893 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
x is 1/(1 + x^{2}).
```

- **原始转写:** `x is 1/(1 + x2).`
- **英文上下文:** arctan(x) = From this form, we see that its derivative with respect Let us sketch the relationship between the optimization problem and the equilibrium rates and drop
- **转写说明:** clean mathematical typography

### F19. definition · PDF p.893 · `medium`

$$
L(x, z; \mu )
$$

- **原始转写:** `L(x, z; μ)`
- **英文上下文:** mization problem and the equilibrium rates and drop probabilities. Define the function √ xr Tr
- **转写说明:** fragment, residual prose, or long multi-line expression

### F20. mathematical-expression · PDF p.893 · `high`

$$
+ \mu \cdot (C -Ax -z),
$$

- **原始转写:** `+ μ · (C -Ax -z),`
- **英文上下文:** \sum √ arctan =
- **转写说明:** clean mathematical typography

### F21. mathematical-expression · PDF p.893 · `high`

$$
r\in R
$$

- **原始转写:** `r∈R`
- **英文上下文:** = Tr where μ = (μj, j ∈J) is a vector of Lagrange multipliers, and z = C -Ax is a vector of slack variables,
- **转写说明:** clean mathematical typography

### F22. equation-or-identity · PDF p.893 · `high`

$$
\mu = (\mu _{j}, j \in J)
$$

- **原始转写:** `μ = (μj, j ∈J)`
- **英文上下文:** where μ = (μj, j ∈J) is a vector of Lagrange multi-
- **转写说明:** clean mathematical typography

### F23. equation-or-identity · PDF p.893 · `high`

$$
z = C -Ax
$$

- **原始转写:** `z = C -Ax`
- **英文上下文:** pliers, and z = C -Ax is a vector of slack variables,
- **转写说明:** clean mathematical typography

### F24. equation-or-identity · PDF p.893 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
= (1 +_{r}^{1} )^{- 1} -
```

- **原始转写:** `= (1 +1r)-1 -`
- **英文上下文:** ∂L 2x2 rT 2
- **转写说明:** expression appears truncated

### F25. equation-or-identity · PDF p.893 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
= -\mu _{j}.
```

- **原始转写:** `= -μj.`
- **英文上下文:** μjAjr and ∂xr ∂zj
- **转写说明:** clean mathematical typography

### F26. mathematical-expression · PDF p.893 · `high`

$$
\partial z_{j}
$$

- **原始转写:** `∂zj`
- **英文上下文:** = -μj. ∂xr j∈J We look for a maximum of L over x, z ⩾0; it turns out
- **转写说明:** clean mathematical typography

### F27. mathematical-expression · PDF p.893 · `high`

$$
\partial x_{r}
$$

- **原始转写:** `∂xr`
- **英文上下文:** and = -μj. ∂zj j∈J
- **转写说明:** clean mathematical typography

### F28. mathematical-expression · PDF p.893 · `high`

$$
j\in J
$$

- **原始转写:** `j∈J`
- **英文上下文:** ∂xr ∂zj We look for a maximum of L over x, z ⩾0; it turns out that this maximum is, under the identification μj = pj,
- **转写说明:** clean mathematical typography

### F29. inequality · PDF p.893 · `high`

$$
x, z \ge
$$

- **原始转写:** `x, z ⩾`
- **英文上下文:** We look for a maximum of L over x, z ⩾0; it turns out
- **转写说明:** clean mathematical typography

### F30. equation-or-identity · PDF p.893 · `high`

$$
\mu _{j} = p_{j},
$$

- **原始转写:** `μj = pj,`
- **英文上下文:** that this maximum is, under the identification μj = pj,
- **转写说明:** clean mathematical typography

### F31. mathematical-expression · PDF p.893 · `high`

$$
(x_{r}, r \in R), (p_{j}, j \in J)
$$

- **原始转写:** `(xr, r ∈R), (pj, j ∈J)`
- **英文上下文:** We look for a maximum of L over x, z ⩾0; it turns out that this maximum is, under the identification μj = pj, rates and drop probabilities that we were looking for. For example, setting to zero the partial derivative with
- **转写说明:** clean mathematical typography


## 定理、命题与理论陈述

### T1. 公式性陈述 · PDF p.891-893 · `medium`

**中文导读：** 这是“Flow Control in the Internet”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> If we assume that the proportions of packets dropped at links are small, then the probability that a packet is lost on route r is approximately ∑ p j A jr. p r = j ∈ J j ∈ J (1 - p j) A jr, (The exact formula would be (1 - p r) = but when the p j are small we can ignore their products.) Since x r = cwnd r /T r, our earlier calculation of cwnd now gives us that 2 (1 - p r) x r = 1.


## 数学概念清单

- **transmission 控制 protocol — transmission control protocol** · PDF p.891
- **sequence 数 — sequence numbers** · PDF p.891
- **sliding window — sliding window** · PDF p.891
- **congestion window — congestion window** · PDF p.891
- **round-trip time — round-trip time** · PDF p.892
- **slack 变量 — slack variables** · PDF p.893
- **utility — utility** · PDF p.893
- **函数 — function** · PDF p.893
- **concave — concave** · PDF p.893

## 展开的原书交叉引用

本条目没有检测到显式方括号交叉引用。

## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
