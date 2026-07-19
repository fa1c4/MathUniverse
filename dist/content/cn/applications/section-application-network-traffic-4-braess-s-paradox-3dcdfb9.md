---
id: section-application-network-traffic-4-braess-s-paradox-3dcdfb9
lang: cn
name: Braess 悖论
name_other: Braess’s Paradox
name_cn: Braess 悖论
name_en: Braess’s Paradox
kind: section
kind_label: 原文章节
branch: applications
branch_name: 跨学科应用
summary: 本节围绕“Braess 悖论”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“网络流量数学”以及跨学科应用知识体系中的位置。
summary_cn: 本节围绕“Braess 悖论”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“网络流量数学”以及跨学科应用知识体系中的位置。
summary_en: Within “The Mathematics of Traffic in Networks,” this section develops the topic's definitions, questions, examples,
  and conceptual relationships for “Braess’s Paradox.” It is indexed as part of Applications & Interdisciplinary Mathematics
  and connected to the source hierarchy and every explicit cross-reference detected in the book.
intuition: ''
objects:
- generalized cost
key_ideas: []
questions:
- 现实系统如何建模？
- 模型的假设和误差是什么？
- 数学结构如何产生可操作结论？
section: VII.4 §4
book_page: 866
book_page_end: 868
pdf_page: 889
pdf_page_end: 891
author: Frank Kelly
status: null
status_cn: null
status_en: null
level: 3
value: 2.45
color: '#84cc16'
keywords:
- Braess 悖论
- Braess’s Paradox
- VII.4 §4
- 网络流量数学
- The Mathematics of Traffic in Networks
- generalized cost
source_synopsis_en: ''
outline: []
parent: application-network-traffic
parent_article: application-network-traffic
content_status: deep-source-theory-card
translation_quality: curated
source_kind: paradox
source_sha256: 6010597b261d0d604d4f587199a25834c38f006c16e02d7e53c16543f198d7c7
source_character_count: 5168
content_path: cn/applications/section-application-network-traffic-4-braess-s-paradox-3dcdfb9.md
relations:
- target: application-network-traffic
  type: belongs_to
  label: 归属
  note: “Braess 悖论”是“网络流量数学”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
math_content_version: 0.5.0
source_catalog_id: section-application-network-traffic-4-braess-s-paradox-3dcdfb9
definition_count: 0
theory_statement_count: 0
formula_count: 19
concept_marker_count: 1
expanded_reference_count: 0
formula_confidence:
  high: 13
  low: 5
  medium: 1
---

# Braess 悖论

> English: **Braess’s Paradox**

## 概览

本节围绕“Braess 悖论”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“网络流量数学”以及跨学科应用知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**跨学科应用**
- 原书位置：**VII.4 §4**
- 书中页码：**866**
- PDF 页码：**889**
- 作者：**Frank Kelly**
- 所属文章：**网络流量数学** / Mathematics of Traffic in Networks

## 核心问题

- 现实系统如何建模？
- 模型的假设和误差是什么？
- 数学结构如何产生可操作结论？

## 直接联系

- **归属** → **网络流量数学**：“Braess 悖论”是“网络流量数学”之下的原文章节节点。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# Braess’s Paradox：完整数学理论卡

> English: **Braess’s Paradox**

## 来源与覆盖

- **原书位置:** VII.4 §4
- **数学分支:** applications
- **定义陈述:** 0
- **理论陈述:** 0
- **公式:** 19
- **概念标记:** 1
- **显式引用:** 0

## 严谨定义与定义性陈述

本条目未检测到显式定义句；请结合下方理论陈述与公式阅读。

## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. mathematical-expression · PDF p.889 · `high`

$$
D_{j}(y)
$$

- **原始转写:** `Dj(y)`
- **英文上下文:** E. The total flow is 6, and the link delays Dj(y) are given
- **转写说明:** clean mathematical typography

### F2. equation-or-identity · PDF p.889 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
(10\times 3)+(3+50) =
```

- **原始转写:** `(10×3)+(3+50) =`
- **英文上下文:** same delay, namely (10×3)+(3+50) = 83 units of time.
- **转写说明:** expression appears truncated

### F3. equation-or-identity · PDF p.889 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
(10\times 4)+(2+50) =
```

- **原始转写:** `(10×4)+(2+50) =`
- **英文上下文:** each incur the same delay, namely (10×4)+(2+50) =
- **转写说明:** expression appears truncated

### F4. equation-or-identity · PDF p.889 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
(10 \times 4) + (2 + 10) + (10 \times 4) =
```

- **原始转写:** `(10 × 4) + (2 + 10) + (10 × 4) =`
- **英文上下文:** (10 × 4) + (2 + 10) + (10 × 4) = 92. Thus in figure 3(b)
- **转写说明:** expression appears truncated

### F5. mathematical-expression · PDF p.890 · `medium`

$$
L(x, y; \lambda, \mu )
$$

- **原始转写:** `L(x, y; λ, μ)`
- **英文上下文:** by another flow pattern. If all drivers could be encouraged to depart from their own self-interested choices, it is quite possible that all might benefit. And in the above example, if all drivers in the second network
- **转写说明:** fragment, residual prose, or long multi-line expression

### F6. mathematical-expression · PDF p.890 · `high`

$$
y_{j \in J j}D_{j}(y_{j}) + \lambda \cdot (f -Hx) -\mu \cdot (y -Ax).
$$

- **原始转写:** `j∈JyjDj(yj) + λ · (f -Hx) -μ · (y -Ax).`
- **英文上下文:** S \sum ∂L
- **转写说明:** clean mathematical typography

### F7. equation-or-identity · PDF p.890 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
\partial x\partial L_{r} = -\lambda _{s(r)} +
```

- **原始转写:** `∂x∂Lr= -λs(r) +`
- **英文上下文:** j∈J \sum ∂L
- **转写说明:** expression appears truncated

### F8. mathematical-expression · PDF p.890 · `high`

$$
j\in J
$$

- **原始转写:** `j∈J`
- **英文上下文:** μjAjr, ∂xr ∂L = Dj(yj) + yjD′
- **转写说明:** clean mathematical typography

### F9. mathematical-expression · PDF p.890 · `high`

$$
D_{j}(y_{j})
$$

- **原始转写:** `Dj(yj)`
- **英文上下文:** the flow yj and the delay Dj(yj) is the delay incurred
- **转写说明:** clean mathematical typography

### F10. equation-or-identity · PDF p.890 · `high`

$$
\partial L = D_{j}(y_{j}) + y_{j}D^{\\text{prime}}
$$

- **原始转写:** `∂L= Dj(yj) + yjD′`
- **英文上下文:** ∂xr j∈J j(yj) -μj. ∂yj
- **转写说明:** clean mathematical typography

### F11. mathematical-expression · PDF p.890 · `high`

$$
(y_{j j}) -\mu _{j}.
$$

- **原始转写:** `j(yj) -μj.`
- **英文上下文:** ∂L = Dj(yj) + yjD′ ∂yj μj = Dj(yj) + yjD′
- **转写说明:** clean mathematical typography

### F12. mathematical-expression · PDF p.890 · `high`

$$
\partial y_{j}
$$

- **原始转写:** `∂yj`
- **英文上下文:** = Dj(yj) + yjD′ j(yj) -μj. μj = Dj(yj) + yjD′ j(yj)
- **转写说明:** clean mathematical typography

### F13. equation-or-identity · PDF p.890 · `high`

$$
\mu _{j} = D_{j}(y_{j}) + y_{j}D^{\\text{prime}}
$$

- **原始转写:** `μj = Dj(yj) + yjD′`
- **英文上下文:** j(yj) -μj. ∂yj j(yj) \sum
- **转写说明:** clean mathematical typography

### F14. mathematical-expression · PDF p.890 · `high`

$$
(y_{j j})
$$

- **原始转写:** `j(yj)`
- **英文上下文:** ∂yj μj = Dj(yj) + yjD′ \sum λs(r) =
- **转写说明:** clean mathematical typography

### F15. inequality · PDF p.890 · `high`

$$
Hxx^{j \in} \ge ^{J} =y0^{j}, y, f, AxD^{j}(y^{j}) = y.
$$

- **原始转写:** `Hxxj∈ ⩾J =y0j, y, f, AxDj(yj) = y.`
- **英文上下文:** \sum Minimize Note that the problem is of the same form as the earlier optimization problem, but the function to be min-
- **转写说明:** clean mathematical typography

### F16. inequality · PDF p.890 · `high`

$$
if_{j \in J}^{j \in J} x x_{r}^{r} > = 0 0.
$$

- **原始转写:** `jj∈∈JJif x xrr > = 0 0.`
- **英文上下文:** λs(r) = μjAjr Tj(yj) = yjD′ j(yj).
- **转写说明:** clean mathematical typography

### F17. equation-or-identity · PDF p.890 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
\lambda _{s(r)} =
```

- **原始转写:** `λs(r) =`
- **英文上下文:** j(yj) \sum μjAjr if xr > 0
- **转写说明:** expression appears truncated

### F18. equation-or-identity · PDF p.890 · `high`

$$
T_{j}(y_{j}) = y_{j}D\frac{\\text{prime} }{j}(y_{j}).
$$

- **原始转写:** `Tj(yj) = yjDj′(yj).`
- **英文上下文:** ⩽ j∈J
- **转写说明:** clean mathematical typography

### F19. mathematical-expression · PDF p.891 · `high`

$$
(\partial /\partial y_{j})(y_{j}D(y_{j}))
$$

- **原始转写:** `(∂/∂yj)(yjD(yj))`
- **英文上下文:** will produce a flow pattern that minimizes total delay in the network. Notice that the generalized cost μj is total delay at link j as the flow yj is increased. So the assumption now is that, in a certain sense, drivers try
- **转写说明:** clean mathematical typography


## 定理、命题与理论陈述

本条目未检测到显式定理性陈述。

## 数学概念清单

- **generalized cost — generalized cost** · PDF p.891

## 展开的原书交叉引用

本条目没有检测到显式方括号交叉引用。

## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
