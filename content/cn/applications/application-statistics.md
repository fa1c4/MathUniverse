---
id: application-statistics
lang: cn
name: 数理统计
name_other: Mathematical Statistics
name_cn: 数理统计
name_en: Mathematical Statistics
kind: application
kind_label: 应用领域
branch: applications
branch_name: 跨学科应用
summary: 从随机样本进行估计、检验、预测和不确定性量化。
summary_cn: 从随机样本进行估计、检验、预测和不确定性量化。
summary_en: This application article explains how mathematical structures and methods enter Mathematical Statistics. It links
  abstract ideas to modeling, inference, computation, or practical decision making.
intuition: ''
objects:
- Persi Diaconis
- sample 含义
- trimmed
- 含义
- 概率分布
- always
- frustrated
- collection
- estimators
- loss 函数
- squared error
- risk 函数
- inadmissible
- 二
- in
- James-Stein estimator
- Bayesian 方法
- prior 概率分布
- posterior 分布
- Bayes estimator
- Markov chain
- Monte Carlo
- Gibbs samplers
- affine
- 群
- 不变量
- equivariant
- incompatible
- Statistical Decision 理论与Bayesian
- 分析
key_ideas: []
questions:
- 现实系统如何建模？
- 模型的假设和误差是什么？
section: VII.10
book_page: 916
book_page_end: 921
pdf_page: 939
pdf_page_end: 944
author: Persi Diaconis
status: null
status_cn: null
status_en: null
level: 3
value: 4.5
color: '#84cc16'
keywords:
- 数理统计
- Mathematical Statistics
- VII.10
- 跨学科应用
- Applications & Interdisciplinary Mathematics
- Persi Diaconis
- sample 含义
- trimmed
- 含义
- 概率分布
- always
- frustrated
- collection
- estimators
- loss 函数
- squared error
- risk 函数
- inadmissible
- 二
- in
- James-Stein estimator
- Bayesian 方法
- prior 概率分布
- posterior 分布
- Bayes estimator
- Markov chain
- Monte Carlo
- Gibbs samplers
- affine
- 群
- 不变量
- equivariant
- incompatible
- Statistical Decision 理论与Bayesian
- 分析
- 点 Esti的理论
- mation
- Testing Statistical
- 假设
- minimax
- 统计的理论
- epidemiology
- should
source_synopsis_en: This application article explains how mathematical structures and methods enter Mathematical Statistics.
  It links abstract ideas to modeling, inference, computation, or practical decision making.
outline:
- number: '1'
  title_en: Introduction
  title_cn: 引言
  pdf_page: 939
  book_page: 916
- number: '2'
  title_en: The Basic Problem of Statistics
  title_cn: 统计学的基本问题
  pdf_page: 941
  book_page: 918
- number: '3'
  title_en: Admissibility and Stein’s Paradox
  title_cn: 可容许性与 Stein 悖论
  pdf_page: 941
  book_page: 918
- number: '4'
  title_en: Bayesian Statistics
  title_cn: 贝叶斯统计
  pdf_page: 943
  book_page: 920
- number: '5'
  title_en: A Bit More Theory
  title_cn: 再多一点理论
  pdf_page: 943
  book_page: 920
- number: '6'
  title_en: Conclusion
  title_cn: 结论
  pdf_page: 944
  book_page: 921
parent: null
parent_article: null
content_status: deep-source-theory-card
translation_quality: curated
source_kind: null
source_sha256: 3f005fa5d7f62fabf9c9cc92c712965152217fbee749a535f5190e6c56c92558
source_character_count: null
content_path: cn/applications/application-statistics.md
relations:
- target: concept-bayesian-analysis
  type: application_of
  label: 应用
  note: 该应用领域直接使用这一数学概念、方法或分支。
  directed: true
  weight: 1.05
  hidden: false
  layer: curated
- target: concept-measures
  type: application_of
  label: 应用
  note: 该应用领域直接使用这一数学概念、方法或分支。
  directed: true
  weight: 1.05
  hidden: false
  layer: curated
- target: concept-probability-distributions
  type: application_of
  label: 应用
  note: 该应用领域直接使用这一数学概念、方法或分支。
  directed: true
  weight: 1.05
  hidden: false
  layer: curated
- target: branch-applications
  type: belongs_to
  label: 归属
  note: 数理统计属于跨学科应用区域。
  directed: true
  weight: 0.7
  hidden: true
  layer: curated
- target: concept-probability-distributions
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“数理统计”显式引用“概率分布（III.71）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 939
  count: 1
  evidence_en:
  - nonintuitive “shrinkage estimators” even when the data are drawn from a probability distribution [III.71] as natural as
    the bell-shaped curve (that is, are normally
- target: section-concept-probability-distributions-5-the-normal-distribution-and-the-central-limit-th-f28336a
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“数理统计”显式引用“The Normal Distribution and the Central Limit Theorem（III.71 §5）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 939
  count: 1
  evidence_en:
  - natural as the bell-shaped curve (that is, are normally distributed [III.71 §5]). To get an idea of why the mean may not
    always give
math_content_version: 0.5.0
source_catalog_id: application-statistics
definition_count: 23
theory_statement_count: 5
formula_count: 60
concept_marker_count: 38
expanded_reference_count: 2
formula_confidence:
  low: 8
  high: 42
  medium: 10
---

# 数理统计

> English: **Mathematical Statistics**

## 概览

从随机样本进行估计、检验、预测和不确定性量化。

## 知识地图坐标

- 类型：**应用领域**
- 分支：**跨学科应用**
- 原书位置：**VII.10**
- 书中页码：**916**
- PDF 页码：**939**
- 作者：**Persi Diaconis**

## 核心问题

- 现实系统如何建模？
- 模型的假设和误差是什么？

## 原文章节结构

- **1 引言** （PDF p.939）
- **2 统计学的基本问题** （PDF p.941）
- **3 可容许性与 Stein 悖论** （PDF p.941）
- **4 贝叶斯统计** （PDF p.943）
- **5 再多一点理论** （PDF p.943）
- **6 结论** （PDF p.944）

## 直接联系

- **应用** → **贝叶斯分析**：该应用领域直接使用这一数学概念、方法或分支。
- **应用** → **测度**：该应用领域直接使用这一数学概念、方法或分支。
- **应用** → **概率分布**：该应用领域直接使用这一数学概念、方法或分支。
- **归属** → **跨学科应用**：数理统计属于跨学科应用区域。
- **书内交叉引用** → **概率分布**：原书在“数理统计”中显式指向“概率分布”（聚合 1 次）。
- **书内交叉引用** → **正态分布与中心极限定理**：原书在“数理统计”中显式指向“正态分布与中心极限定理”（聚合 1 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# 数理统计：完整数学理论卡

> English: **Mathematical Statistics**

## 来源与覆盖

- **原书位置:** VII.10
- **数学分支:** applications
- **定义陈述:** 23
- **理论陈述:** 5
- **公式:** 60
- **概念标记:** 38
- **显式引用:** 2

## 严谨定义与定义性陈述

### D1. sample 含义

- **英文术语:** sample mean
- **证据位置:** PDF p.939-944; confidence `medium`

**中文结构化表述：** “sample 含义”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> An obvious way of doing this is to use the sample mean (x 1 + x 2 + · · · + x n)/n.

### D2. estimators

- **英文术语:** estimators
- **证据位置:** PDF p.939-944; confidence `medium`

**中文结构化表述：** “estimators”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> However, modern statisticians use many other estimators, such as the median or the trimmed mean (where you throw away the largest and smallest 10% of the measurements and take the average of what is left).

### D3. 概率分布

- **英文术语:** probability distribution
- **证据位置:** PDF p.939-944; confidence `medium`

**中文结构化表述：** “概率分布”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> One benefit of the undertaking is the discovery that the mean turns out to be inferior to nonintuitive “shrinkage estimators” even when the data are drawn from a probability distribution [III.71] as natural as the bell-shaped curve (that is, are normally distributed [III.71 §5]).

### D4. always

- **英文术语:** always
- **证据位置:** PDF p.939-944; confidence `medium`

**中文结构化表述：** “always”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> To get an idea of why the mean may not always give you the most useful estimate, consider the following situation.

### D5. 含义

- **英文术语:** mean
- **证据位置:** PDF p.939-944; confidence `medium`

**中文结构化表述：** “含义”的严格含义由下列英文陈述给出。

**原文严谨表述：**

> If you use the Mathematical Statistics means, then your guess for θ n will be the number of times the n th coin shows heads, divided by 5.

### D6. 概率分布

- **英文术语:** probability distribution
- **证据位置:** PDF p.939-944; confidence `high`

**中文结构化表述：** 原文将该对象命名为“概率分布”；严格条件见英文陈述。

**原文严谨表述：**

> This function P(x) is called a probability distribution.

### D7. 概率分布

- **英文术语:** probability distribution
- **证据位置:** PDF p.939-944; confidence `high`

**中文结构化表述：** “概率分布”按英文陈述中的等式、集合或公理条件定义。

**原文严谨表述：**

> You are given the probability distribution P(x) and a subset A ⊂X, and you must compute or approximate P(A), which is defined to be the sum of P(x) for x in A.

### D8. estimators

- **英文术语:** estimators
- **证据位置:** PDF p.939-944; confidence `medium`

**中文结构化表述：** “estimators”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> Such functions are called estimators.

### D9. estimators

- **英文术语:** estimators
- **证据位置:** PDF p.939-944; confidence `medium`

**中文结构化表述：** “estimators”的严格含义由下列英文陈述给出。

**原文严谨表述：**

> To evaluate and compare estimators, one more ingredient is needed: you have to know what it means to get the right answer.

### D10. inadmissible

- **英文术语:** inadmissible
- **证据位置:** PDF p.939-944; confidence `high`

**中文结构化表述：** 当满足以下条件时，称该对象为“inadmissible”： there is a better estimator θ ∗, in the sense that R(θ, θ ∗) < R(θ, θ) ˆ for all θ。

**原文严谨表述：**

> An estimator θ ˆ is called inadmissible if there is a better estimator θ ∗, in the sense that R(θ, θ ∗) < R(θ, θ) ˆ for all θ.

### D11. 含义

- **英文术语:** mean
- **证据位置:** PDF p.939-944; confidence `medium`

**中文结构化表述：** “含义”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> The usual estimator is the mean: that is, if x = (x 1,..., x n), then one takes θ(x) ˆ to be (x 1 + · · · + x n)/n.

### D12. loss 函数

- **英文术语:** loss function
- **证据位置:** PDF p.939-944; confidence `high`

**中文结构化表述：** “loss 函数”按英文陈述中的等式、集合或公理条件定义。

**原文严谨表述：**

> It has been known for a long time that if the loss function L(θ, θ(x)) ˆ is defined to be (θ - θ(x)) ˆ 2, then the mean is an admissible estimator.

### D13. 含义

- **英文术语:** mean
- **证据位置:** PDF p.939-944; confidence `medium`

**中文结构化表述：** “含义”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> Again, the mean of the X i and the mean of the Y i make up an admissible estimator for (θ 1, θ 2).

### D14. James-Stein estimator

- **英文术语:** James-Stein estimator
- **证据位置:** PDF p.939-944; confidence `high`

**中文结构化表述：** “James-Stein estimator”按英文陈述中的等式、集合或公理条件定义。

**原文严谨表述：**

> For example, if p is the number of parameters (and p ⩾ 3), then the James-Stein estimator is defined to be 1 - p - 2 θ. ˆ θ ˆ JS = ∥ θ ˆ ∥ + Here we are using the notation X + to denote the maximum of X and 0; θ stands for the vector (θ 1,..., θ p) of all the averages and ∥ θ ˆ ∥ is notation for (θ 2 1 + · · · + θ 2 p) 1 / 2.

### D15. in

- **英文术语:** in
- **证据位置:** PDF p.939-944; confidence `high`

**中文结构化表述：** 原文将该对象命名为“in”；严格条件见英文陈述。

**原文严谨表述：**

> The proof itself has had many ramifications: it gave rise to what is called “Stein’s method” in probability theory—this is a method for proving things like the central limit theorem for complex dependent problems.

### D16. 二

- **英文术语:** two
- **证据位置:** PDF p.939-944; confidence `medium`

**中文结构化表述：** “二”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> Two popular ones are called empirical Bayes estimates (now widely used in genomics) and hierarchical modeling (now widely used in the assessment of education).

### D17. prior 概率分布

- **英文术语:** prior probability distribution
- **证据位置:** PDF p.939-944; confidence `medium`

**中文结构化表述：** “prior 概率分布”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> This is known as a prior probability distribution π(θ), which gives different weights to different values of the parameter θ.

### D18. posterior 分布

- **英文术语:** posterior distribution
- **证据位置:** PDF p.939-944; confidence `medium`

**中文结构化表述：** “posterior 分布”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> The mean value of θ with respect to the posterior distribution π(θ | x) gives a Bayes estimator : θ ˆ Bayes (x) = θ π(θ | x).

### D19. affine

- **英文术语:** affine
- **证据位置:** PDF p.939-944; confidence `medium`

**中文结构化表述：** “affine”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> For example, linear changes of units correspond to the affine group, which consists of transformations of the form x ↦ ax + b.

### D20. 不变量

- **英文术语:** invariant
- **证据位置:** PDF p.939-944; confidence `medium`

**中文结构化表述：** 当满足以下条件时，称该对象为“不变量”： for each element g of G the transformed distribution P θ (xg) is equal to a distribution P θ ¯ (x) for some other θ ¯ in Θ 。

**原文严谨表述：**

> The family P θ (x) is said to be invariant under G if for each element g of G the transformed distribution P θ (xg) is equal to a distribution P θ ¯ (x) for some other θ ¯ in Θ.

### D21. equivariant

- **英文术语:** equivariant
- **证据位置:** PDF p.939-944; confidence `high`

**中文结构化表述：** 当满足以下条件时，称该对象为“equivariant”： θ(xg) ˆ = θ(x) ¯ˆ 。

**原文严谨表述：**

> An estimator θ ˆ is called equivariant if θ(xg) ˆ = θ(x) ¯ˆ.

### D22. minimax

- **英文术语:** minimax
- **证据位置:** PDF p.939-944; confidence `high`

**中文结构化表述：** 当满足以下条件时，称该对象为“minimax”： it minimizes the maximum risk over all θ 。

**原文严谨表述：**

> An estimator θ ˆ is called minimax if it minimizes the maximum risk over all θ.

### D23. minimax

- **英文术语:** minimax
- **证据位置:** PDF p.939-944; confidence `medium`

**中文结构化表述：** “minimax”的严格含义由下列英文陈述给出。

**原文严谨表述：**

> For example, the vector of means is a minimax estimator in normal location problems.


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. mathematical-expression · PDF p.939 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
(x_{1} + x_{2} +
```

- **原始转写:** `(x1 + x2 +`
- **英文上下文:** way of doing this is to use the sample mean (x1 + x2 +
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F2. mathematical-expression · PDF p.939 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
\cdot \cdot \cdot + x_{n})/n
```

- **原始转写:** `· · · + xn)/n`
- **英文上下文:** · · · + xn)/n. However, modern statisticians use many
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F3. mathematical-expression · PDF p.939 · `high`

$$
(\theta _{1},..., \theta _{100} )
$$

- **原始转写:** `(θ1,..., θ100)`
- **英文上下文:** mate be for the sequence (θ1,..., θ100)? If you use the
- **转写说明:** clean mathematical typography

### F4. mathematical-expression · PDF p.940 · `high`

$$
.265+0.212(y-0.265)
$$

- **原始转写:** `.265+0.212(y-0.265)`
- **英文上下文:** and replaces it by 0.265+0.212(y-0.265). The number
- **转写说明:** clean mathematical typography

### F5. equation-or-identity · PDF p.940 · `high`

$$
P(x) = 1/2^{100}
$$

- **原始转写:** `P(x) = 1/2100`
- **英文上下文:** P(x) = 1/2100for every sequence x. Finally, A might be
- **转写说明:** clean mathematical typography

### F6. mathematical-expression · PDF p.941 · `medium`

$$
|\theta -\theta (x)^ | \text{or} |\theta -\theta (x)^ |/\theta
$$

- **原始转写:** `|θ -θ(x)^| or |θ -θ(x)^|/θ`
- **英文上下文:** VII. The Influence of Mathematics ants are also used. The risk function R(θ,θ)^ measures the expected loss if θ is the true parameter and the
- **转写说明:** fragment, residual prose, or long multi-line expression

### F7. mathematical-expression · PDF p.941 · `medium`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
R(\theta ,\theta )^
```

- **原始转写:** `R(θ,θ)^`
- **英文上下文:** ants are also used. The risk function R(θ,θ)^ measures
- **转写说明:** fragment, residual prose, or long multi-line expression

### F8. equation-or-identity · PDF p.941 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
R(\theta,\theta )^ = L(\theta,\theta (x))P^_{\theta} (dx).
```

- **原始转写:** `R(θ,θ)^ =L(θ,θ(x))P^θ(dx).`
- **英文上下文:** the expected loss if θ is the true parameter and the estimator θ^ is used. That is, Here, the right-hand side is notation for the average value of L(θ,θ(x))^ if x is chosen randomly accord-
- **转写说明:** clean mathematical typography

### F9. mathematical-expression · PDF p.941 · `medium`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
L(\theta ,\theta (x))^
```

- **原始转写:** `L(θ,θ(x))^`
- **英文上下文:** value of L(θ,θ(x))^ if x is chosen randomly accord-
- **转写说明:** fragment, residual prose, or long multi-line expression

### F10. mathematical-expression · PDF p.941 · `high`

$$
P_{\theta}(x)
$$

- **原始转写:** `Pθ(x)`
- **英文上下文:** tions Pθ(x), indexed by some parameter θ. We see just
- **转写说明:** clean mathematical typography

### F11. mathematical-expression · PDF p.941 · `high`

$$
P_{\theta}(x)
$$

- **原始转写:** `Pθ(x)`
- **英文上下文:** We now have the basic ingredients: a family Pθ(x) and
- **转写说明:** clean mathematical typography

### F12. inequality · PDF p.941 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
\le \theta \le 1,
```

- **原始转写:** `⩽θ ⩽1,`
- **英文上下文:** in the sequence chosen independently. Here 0 ⩽θ ⩽1,
- **转写说明:** clean mathematical typography

### F13. definition · PDF p.941 · `high`

$$
R(\theta, \theta ^{\ast}) < R(\theta,\theta )
$$

- **原始转写:** `R(θ, θ∗) < R(θ,θ)`
- **英文上下文:** a loss function L. An estimator θ^ is called inadmissible if there is a better estimator θ∗, in the sense that for all θ. In other words, the expected loss with θ∗is less than
- **转写说明:** clean mathematical typography

### F14. mathematical-expression · PDF p.941 · `high`

$$
\theta ^{S}(1 -\theta )^{T}
$$

- **原始转写:** `θS(1 -θ)T`
- **英文上下文:** and Pθ(x) is easily seen to be θS(1 -θ)T, where S is
- **转写说明:** clean mathematical typography

### F15. equation-or-identity · PDF p.941 · `high`

$$
T = 100 -S
$$

- **原始转写:** `T = 100 -S`
- **英文上下文:** T = 100 -S is the number of times “-” appears. This
- **转写说明:** clean mathematical typography

### F16. equation-or-identity · PDF p.941 · `high`

$$
X_{i} = \theta + ϵ_{i},
$$

- **原始转写:** `Xi = θ + ϵi,`
- **英文上下文:** Here is that story. Consider the basic measurement model 1 ⩽i ⩽n. Here Xi is the ith measurement, θ is the quantity to
- **转写说明:** clean mathematical typography

### F17. inequality · PDF p.941 · `high`

$$
1 \le i \le n.
$$

- **原始转写:** `1 ⩽i ⩽n.`
- **英文上下文:** Consider the basic measurement model Xi = θ + ϵi, Here Xi is the ith measurement, θ is the quantity to be estimated, and ϵi is measurement error. The classi-
- **转写说明:** clean mathematical typography

### F18. mathematical-expression · PDF p.941 · `high`

$$
/^{- x 2 / 2}
$$

- **原始转写:** `-x2/2/`
- **英文上下文:** are distributed according to the bell-shaped, or Gauss- √ 2π, -∞< x < ∞. In terms of the language we introduced earlier, the measurement
- **转写说明:** clean mathematical typography

### F19. inequality · PDF p.941 · `high`

$$
2\pi, -\infty < x < \infty
$$

- **原始转写:** `2π, -∞< x < ∞`
- **英文上下文:** √ ian, curve e-x2/2/ the language we introduced earlier, the measurement space X is Rn, the parameter space Θ is R, and the
- **转写说明:** clean mathematical typography

### F20. probability · PDF p.941 · `high`

$$
x = (x_{1}, x_{2},..., x_{n})
$$

- **原始转写:** `x = (x1, x2,..., xn)`
- **英文上下文:** observation x = (x1, x2,..., xn) has probability den-
- **转写说明:** clean mathematical typography

### F21. equation-or-identity · PDF p.941 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
P_{\theta}(x) = \exp[-^{1}
```

- **原始转写:** `Pθ(x) = exp[-1`
- **英文上下文:** √ n 1(xi-θ)2]/(2π)n. The usual
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F22. mathematical-expression · PDF p.941 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
2\pi )^{n}
```

- **原始转写:** `2π)n`
- **英文上下文:** sity Pθ(x) = exp[-1 1(xi-θ)2]/(estimator is the mean: that is, if x = (x1,..., xn), then one takes θ(x)^ to be (x1 + · · · + xn)/n. It has
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F23. mathematical-expression · PDF p.941 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
(x_{1 i}-\theta )^{2}]/(
```

- **原始转写:** `1(xi-θ)2]/(`
- **英文上下文:** n sity Pθ(x) = exp[-1 2π)n. The usual estimator is the mean: that is, if x = (x1,..., xn),
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F24. equation-or-identity · PDF p.941 · `high`

$$
x = (x_{1},..., x_{n}),
$$

- **原始转写:** `x = (x1,..., xn),`
- **英文上下文:** estimator is the mean: that is, if x = (x1,..., xn),
- **转写说明:** clean mathematical typography

### F25. definition · PDF p.941 · `medium`

$$
\theta (x)
$$

- **原始转写:** `θ(x)`
- **英文上下文:** 2π)n. The usual estimator is the mean: that is, if x = (x1,..., xn), been known for a long time that if the loss function L(θ,θ(x))^ is defined to be (θ -θ(x))^2, then the mean
- **转写说明:** fragment, residual prose, or long multi-line expression

### F26. definition · PDF p.941 · `high`

$$
(x_{1} + \cdot \cdot \cdot + x_{n})/n
$$

- **原始转写:** `(x1 + · · · + xn)/n`
- **英文上下文:** 2π)n. The usual estimator is the mean: that is, if x = (x1,..., xn), been known for a long time that if the loss function L(θ,θ(x))^ is defined to be (θ -θ(x))^2, then the mean
- **转写说明:** clean mathematical typography

### F27. mathematical-expression · PDF p.941 · `high`

$$
(\theta -\theta (x))^{2}
$$

- **原始转写:** `(θ -θ(x))^2`
- **英文上下文:** then one takes θ(x)^ to be (x1 + · · · + xn)/n. It has been known for a long time that if the loss function is an admissible estimator. It has many other optimal properties as well (for example, it is the best linear un-
- **转写说明:** clean mathematical typography

### F28. definition · PDF p.941 · `medium`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
L(\theta ,\theta (x))^
```

- **原始转写:** `L(θ,θ(x))^`
- **英文上下文:** L(θ,θ(x))^ is defined to be (θ -θ(x))^2, then the mean
- **转写说明:** fragment, residual prose, or long multi-line expression

### F29. mathematical-expression · PDF p.941 · `medium`

$$
L(\theta,\theta (x))
$$

- **原始转写:** `L(θ,θ(x))`
- **英文上下文:** then one takes θ(x)^ to be (x1 + · · · + xn)/n. It has been known for a long time that if the loss function is an admissible estimator. It has many other optimal properties as well (for example, it is the best linear un-
- **转写说明:** fragment, residual prose, or long multi-line expression

### F30. mathematical-expression · PDF p.941 · `high`

$$
(\theta -\theta (x))^{2},
$$

- **原始转写:** `(θ -θ(x))^2,`
- **英文上下文:** widely used choice is the squared error (θ -θ(x))^2,
- **转写说明:** clean mathematical typography

### F31. equation-or-identity · PDF p.942 · `high`

$$
X_{1},..., X_{n} \text{and} Y_{1},..., Y_{m}, with X_{i} = \theta _{1} + ϵ_{i}
$$

- **原始转写:** `X1,..., Xn and Y1,..., Ym, with Xi = θ1 + ϵi`
- **英文上下文:** ters, θ1 and θ2, say. This time we have two sets of obseras the initial guess. In the example of table 1, there are eighteen parameters, and the initial guess θ0 was the and Yj
- **转写说明:** clean mathematical typography

### F32. equation-or-identity · PDF p.942 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
= \theta _{2} + \eta _{j}
```

- **原始转写:** `= θ2 + ηj`
- **英文上下文:** = θ2 + ηj. The errors ϵi and ηj are inde-
- **转写说明:** clean mathematical typography

### F33. mathematical-expression · PDF p.942 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
L((\theta _{1}\theta _{2}), (\theta ^_{1}(x)\theta ^_{2}(y)))
```

- **原始转写:** `L((θ1θ2), (θ^1(x)θ^2(y)))`
- **英文上下文:** pendent and normally distributed, as above. The loss to the average 0.265. The number 0.212 that was used for this choice of θ0, ∥θ -θ0∥is the standard deviation squared errors from the two parts. Again, the mean of
- **转写说明:** clean mathematical typography

### F34. mathematical-expression · PDF p.942 · `high`

$$
-16/∥\theta -\theta _{0}∥
$$

- **原始转写:** `-16/∥θ -θ0∥`
- **英文上下文:** for the shrinking is equal to 1-16/∥θ -θ0∥. (Note that
- **转写说明:** clean mathematical typography

### F35. mathematical-expression · PDF p.942 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
(\theta _{1} -\theta ^_{1}(x))^{2} + (\theta _{2} -\theta ^_{2}(y))^{2}
```

- **原始转写:** `(θ1 -θ^1(x))2+ (θ2 -θ^2(y))2`
- **英文上下文:** pendent and normally distributed, as above. The loss to the average 0.265. The number 0.212 that was used for this choice of θ0, ∥θ -θ0∥is the standard deviation squared errors from the two parts. Again, the mean of
- **转写说明:** clean mathematical typography

### F36. mathematical-expression · PDF p.942 · `high`

$$
\theta _{0}, ∥\theta -\theta _{0}∥
$$

- **原始转写:** `θ0, ∥θ -θ0∥`
- **英文上下文:** for this choice of θ0, ∥θ -θ0∥is the standard deviation
- **转写说明:** clean mathematical typography

### F37. mathematical-expression · PDF p.942 · `high`

$$
(\theta _{1}, \theta _{2}).
$$

- **原始转写:** `(θ1, θ2).`
- **英文上下文:** the Xi and the mean of the Yi make up an admissible The mathematics used to prove inadmissibility is an elegant blend of harmonic function theory and tricky Consider the same setup with three parameters, θ1,
- **转写说明:** clean mathematical typography

### F38. definition · PDF p.942 · `high`

$$
\theta _{2}, \theta _{3}. Again, X_{i} = \theta _{1} + ϵ_{i}, Y_{j} = \theta _{2} + \eta _{j}, Z_{k} = \theta _{3} + \delta _{k}
$$

- **原始转写:** `θ2, θ3. Again, Xi = θ1 + ϵi, Yj = θ2 + ηj, Zk = θ3 + δk`
- **英文上下文:** Consider the same setup with three parameters, θ1, calculus. The proof itself has had many ramifications: it gave rise to what is called “Stein’s method” in probare independent and all the error terms are normally
- **转写说明:** clean mathematical typography

### F39. probability · PDF p.942 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
\theta \theta ^\theta ^_{2 3}^{1}(y)(x)(z) = = = (x (y (z_{1 1}^{1} + \cdot \cdot \cdot + + \cdot \cdot \cdot + + \cdot \cdot \cdot + z x y_{l m}^{n})/l)/n,)/m,
```

- **原始转写:** `θθ^^θ^213(y)(x)(z) = = = (x (y (z111 + · · · + + · · · + + · · · + z x ylnm)/l)/n,)/m,`
- **英文上下文:** lems. The mathematics is “robust,” since it is applicable to nonnormal error distributions, a variety of different The result has had enormous practical application. It is routinely used in problems where many param-
- **转写说明:** clean mathematical typography

### F40. definition · PDF p.942 · `medium`

$$
1 -p -2 \theta.
$$

- **原始转写:** `1 -p -2θ.`
- **英文上下文:** is defined to be ent products at once, and the simultaneous estimate of θ^JS = census undercounts for each of the fifty states in the
- **转写说明:** fragment, residual prose, or long multi-line expression

### F41. equation-or-identity · PDF p.942 · `high`

$$
\theta ^{JS} = ∥\theta ^∥
$$

- **原始转写:** `θ^JS =∥θ^∥`
- **英文上下文:** 1 -p -2 θ.^ + United States. The apparent robustness of the method
- **转写说明:** clean mathematical typography

### F42. mathematical-expression · PDF p.942 · `high`

$$
(\theta _{1},..., \theta _{p})
$$

- **原始转写:** `(θ1,..., θp)`
- **英文上下文:** imum of X and 0; θ stands for the vector (θ1,..., θp)
- **转写说明:** clean mathematical typography

### F43. mathematical-expression · PDF p.942 · `medium`

$$
∥\theta ^∥
$$

- **原始转写:** `∥θ^∥`
- **英文上下文:** of all the averages and ∥θ^∥is notation for (θ2
- **转写说明:** fragment, residual prose, or long multi-line expression

### F44. mathematical-expression · PDF p.942 · `high`

$$
+ \cdot \cdot \cdot +_{1}
$$

- **原始转写:** `1+ · · · +`
- **英文上下文:** James-Stein estimator was derived for the bell-shaped of all the averages and ∥θ^∥is notation for (θ2 curve, it seems to work well, without special assump- θ2
- **转写说明:** clean mathematical typography

### F45. inequality · PDF p.942 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
)_{p}^{1 / 2} .
```

- **原始转写:** `p)1/2.`
- **英文上下文:** curve, it seems to work well, without special assump- θ2 tions, in problems where its assumptions hold only The James-Stein estimator satisfies the inequality
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F46. mathematical-expression · PDF p.942 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
R(\theta ,\theta ^
```

- **原始转写:** `R(θ,θ^`
- **英文上下文:** R(θ,θ^JS) < R(θ,θ)^ for all θ, and therefore the usual
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F47. inequality · PDF p.942 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
) < R(\theta ,\theta )^
```

- **原始转写:** `) < R(θ,θ)^`
- **英文上下文:** R(θ,θ^JS) < R(θ,θ)^ for all θ, and therefore the usual
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F48. mathematical-expression · PDF p.942 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
∥\theta ^∥^{2}
```

- **原始转写:** `∥θ^∥2`
- **英文上下文:** The amount of shrinkage is small if ∥θ^∥2is large and
- **转写说明:** clean mathematical typography

### F49. mathematical-expression · PDF p.942 · `high`

$$
x \mapsto x_{+}
$$

- **原始转写:** `x ↦x+`
- **英文上下文:** involves the nondifferentiable function x ↦x+.) While
- **转写说明:** clean mathematical typography

### F50. probability · PDF p.943 · `high`

$$
P_{\theta}(x)
$$

- **原始转写:** `Pθ(x)`
- **英文上下文:** a family of probability distributions Pθ(x), and a loss
- **转写说明:** clean mathematical typography

### F51. mathematical-expression · PDF p.943 · `medium`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
L(\theta ,\theta (x))^
```

- **原始转写:** `L(θ,θ(x))^`
- **英文上下文:** function L(θ,θ(x))^. It is natural to consider how the
- **转写说明:** fragment, residual prose, or long multi-line expression

### F52. mathematical-expression · PDF p.943 · `high`

$$
x \mapsto ax + b
$$

- **原始转写:** `x ↦ax + b`
- **英文上下文:** x ↦ax + b. The family Pθ(x) is said to be invariant
- **转写说明:** clean mathematical typography

### F53. mathematical-expression · PDF p.943 · `medium`

$$
\pi (\theta |x)
$$

- **原始转写:** `π(θ|x)`
- **英文上下文:** here denoted π(θ|x). Intuitively, if x is your observa-
- **转写说明:** fragment, residual prose, or long multi-line expression

### F54. probability · PDF p.943 · `high`

$$
P_{\theta}(xg)
$$

- **原始转写:** `Pθ(xg)`
- **英文上下文:** distribution Pθ(xg) is equal to a distribution Pθ¯(x) for
- **转写说明:** clean mathematical typography

### F55. probability · PDF p.943 · `high`

$$
-(x -\theta _{1})^{2}
$$

- **原始转写:** `-(x -θ1)2`
- **英文上下文:** distributions exp 2θ2
- **转写说明:** clean mathematical typography

### F56. inequality · PDF p.943 · `high`

$$
-\infty < \theta _{1} < \infty, 0 < \theta _{2} < \infty,
$$

- **原始转写:** `-∞< θ1 < ∞, 0 < θ2 < ∞,`
- **英文上下文:**, 2πθ2 is invariant under ax+b transformations: if you change
- **转写说明:** clean mathematical typography

### F57. probability · PDF p.943 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
\theta ^_{Bayes} (x) = \theta \pi (\theta |x).
```

- **原始转写:** `θ^Bayes(x) =θ π(θ|x).`
- **英文上下文:** of θ with respect to the posterior distribution π(θ|x) gives a Bayes estimator: For the squared-error loss function, all Bayes estimators are admissible, and, in the converse direction, any
- **转写说明:** clean mathematical typography

### F58. transform · PDF p.943 · `high`

$$
ax+b
$$

- **原始转写:** `ax+b`
- **英文上下文:** is invariant under ax+b transformations: if you change
- **转写说明:** clean mathematical typography

### F59. definition · PDF p.943 · `high`

$$
[-(x -\phi _{1})^{2}/2\phi \frac{2}{2}]/
$$

- **原始转写:** `[-(x -φ1)2/2φ22]/`
- **英文上下文:** can rewrite the resulting modified formula in the form 2for some new parameters φ1 and φ2. An estimator θ^ is called equivariant
- **转写说明:** clean mathematical typography

### F60. equation-or-identity · PDF p.943 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
\theta (xg)^ =\theta (x)¯^
```

- **原始转写:** `θ(xg)^ =θ(x)¯^`
- **英文上下文:** if θ(xg)^ =θ(x)¯^. This is a formal way of saying that
- **转写说明:** clean mathematical typography


## 定理、命题与理论陈述

### T1. 定理 · PDF p.939-944 · `high`

**中文导读：** 这是“数理统计”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> The proof itself has had many ramifications: it gave rise to what is called “Stein’s method” in probability theory—this is a method for proving things like the central limit theorem for complex dependent problems.

### T2. 理论陈述 · PDF p.939-944 · `medium`

**中文导读：** 这是“数理统计”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> (It can be shown that any admissible estimator in a normal measurement problem is an analytic function of the observations.

### T3. 定理 · PDF p.939-944 · `high`

**中文导读：** 这是“数理统计”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Once the prior distribution π(θ) has been specified, the observation x and Bayes’s theorem combine to give a posterior distribution for θ, here denoted π(θ | x).

### T4. 公式性陈述 · PDF p.939-944 · `medium`

**中文导读：** 这是“数理统计”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> For example, the family of normal distributions - (x - θ 1) 2 exp 2 θ 2, -∞ < θ 1 < ∞, 0 < θ 2 < ∞, 2 πθ 2 is invariant under ax + b transformations: if you change x to ax + b, then after some easy manipulations you can rewrite the resulting modified formula in the form exp [- (x - φ 1) 2 / 2 φ 2 2 πφ 2 2]/ 2 for some new parameters φ 1 and φ 2.

### T5. 定理 · PDF p.939-944 · `high`

**中文导读：** 这是“数理统计”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> A celebrated theorem of Hurt and Stein says “yes” if the group involved is nice (e.g., Abelian or compact or amenable).


## 数学概念清单

- **Persi Diaconis — Persi Diaconis** · PDF p.939
- **sample 含义 — sample mean** · PDF p.939
- **trimmed — trimmed** · PDF p.939
- **含义 — mean** · PDF p.939
- **概率分布 — probability distribution** · PDF p.940
- **always — always** · PDF p.940
- **frustrated — frustrated** · PDF p.941
- **collection — collection** · PDF p.941
- **estimators — estimators** · PDF p.941
- **loss 函数 — loss function** · PDF p.941
- **squared error — squared error** · PDF p.941
- **risk 函数 — risk function** · PDF p.941
- **inadmissible — inadmissible** · PDF p.941
- **二 — two** · PDF p.942
- **in — in** · PDF p.942
- **James-Stein estimator — James-Stein estimator** · PDF p.942
- **Bayesian 方法 — Bayesian approach** · PDF p.943
- **prior 概率分布 — prior probability distribution** · PDF p.943
- **posterior 分布 — posterior distribution** · PDF p.943
- **Bayes estimator — Bayes estimator** · PDF p.943
- **Markov chain — Markov chain** · PDF p.943
- **Monte Carlo — Monte Carlo** · PDF p.943
- **Gibbs samplers — Gibbs samplers** · PDF p.943
- **affine — affine** · PDF p.943
- **群 — group** · PDF p.943
- **不变量 — invariant** · PDF p.943
- **equivariant — equivariant** · PDF p.943
- **incompatible — incompatible** · PDF p.944
- **Statistical Decision 理论与Bayesian — Statistical Decision Theory and Bayesian** · PDF p.944
- **分析 — Analysis** · PDF p.944
- **点 Esti的理论 — Theory of Point Esti-** · PDF p.944
- **mation — mation** · PDF p.944
- **Testing Statistical — Testing Statistical** · PDF p.944
- **假设 — Hypotheses** · PDF p.944
- **minimax — minimax** · PDF p.944
- **统计的理论 — Theory of Statistics** · PDF p.944
- **epidemiology — epidemiology** · PDF p.944
- **should — should** · PDF p.944

## 展开的原书交叉引用

### R1. 概率分布 (III.71)

- **对应英文:** Probability Distributions
- **图谱节点:** `concept-probability-distributions`
- **出现次数:** 1
- **证据 PDF 页:** 939
> 原文在 PDF 第 939 页显式引用“概率分布（III.71）”。

### R2. The Normal Distribution and the Central Limit Theorem (III.71 §5)

- **对应英文:** The Normal Distribution and the Central Limit Theorem
- **图谱节点:** `section-concept-probability-distributions-5-the-normal-distribution-and-the-central-limit-th-f28336a`
- **出现次数:** 1
- **证据 PDF 页:** 939
> 原文在 PDF 第 939 页显式引用“The Normal Distribution and the Central Limit Theorem（III.71 §5）”。


## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
