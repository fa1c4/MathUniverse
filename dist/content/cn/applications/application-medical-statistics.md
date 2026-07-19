---
id: application-medical-statistics
lang: cn
name: 医学统计
name_other: Mathematics and Medical Statistics
name_cn: 医学统计
name_en: Mathematics and Medical Statistics
kind: application
kind_label: 应用领域
branch: applications
branch_name: 跨学科应用
summary: 用试验设计、因果推断和概率模型评估治疗与风险。
summary_cn: 用试验设计、因果推断和概率模型评估治疗与风险。
summary_en: This application article explains how mathematical structures and methods enter Mathematics and Medical Statistics.
  It links abstract ideas to modeling, inference, computation, or practical decision making.
intuition: ''
objects:
- David J. Spiegelhalter
- 模型
- nonparametric
- full parametric 模型
- semi-parametric
- Bayesian
- estimating
- predicting
- testing hypothesis
- making decisions
- reliability 理论
- hazard
- survival 函数
- test statistic
- risk 集合
- likelihood
- maximum-likelihood estimate
- Cox regression 模型
- baseline hazard 函数
- Bayes’s 定理
- 之前
- 之后
- inverse-Gamma
- 分布
- 计数 Processes上的Statistical 模型 Based
- Royal Statistical Society的Journal
- American的Journal
- Statistical Association
- 使用与Under
- standing Medical 统计
key_ideas: []
questions:
- 现实系统如何建模？
- 模型的假设和误差是什么？
section: VII.11
book_page: 921
book_page_end: 928
pdf_page: 944
pdf_page_end: 951
author: David J. Spiegelhalter
status: null
status_cn: null
status_en: null
level: 3
value: 4.5
color: '#84cc16'
keywords:
- 医学统计
- Mathematics and Medical Statistics
- VII.11
- 跨学科应用
- Applications & Interdisciplinary Mathematics
- David J. Spiegelhalter
- 模型
- nonparametric
- full parametric 模型
- semi-parametric
- Bayesian
- estimating
- predicting
- testing hypothesis
- making decisions
- reliability 理论
- hazard
- survival 函数
- test statistic
- risk 集合
- likelihood
- maximum-likelihood estimate
- Cox regression 模型
- baseline hazard 函数
- Bayes’s 定理
- 之前
- 之后
- inverse-Gamma
- 分布
- 计数 Processes上的Statistical 模型 Based
- Royal Statistical Society的Journal
- American的Journal
- Statistical Association
- 使用与Under
- standing Medical 统计
source_synopsis_en: This application article explains how mathematical structures and methods enter Mathematics and Medical
  Statistics. It links abstract ideas to modeling, inference, computation, or practical decision making.
outline:
- number: '1'
  title_en: Introduction
  title_cn: 引言
  pdf_page: 944
  book_page: 921
- number: '2'
  title_en: A Historical Perspective
  title_cn: 历史视角
  pdf_page: 944
  book_page: 921
- number: '3'
  title_en: Models
  title_cn: 模型
  pdf_page: 945
  book_page: 922
- number: '4'
  title_en: The Nonparametric or “Model-Free” Approach
  title_cn: 非参数或“无模型”方法
  pdf_page: 945
  book_page: 922
- number: '5'
  title_en: Full Parametric Models
  title_cn: 完全参数模型
  pdf_page: 947
  book_page: 924
- number: '6'
  title_en: A Semi-Parametric Approach
  title_cn: 半参数方法
  pdf_page: 948
  book_page: 925
- number: '7'
  title_en: Bayesian Analysis
  title_cn: 贝叶斯分析
  pdf_page: 949
  book_page: 926
- number: '8'
  title_en: Discussion
  title_cn: 讨论
  pdf_page: 950
  book_page: 927
parent: null
parent_article: null
content_status: deep-source-theory-card
translation_quality: curated
source_kind: null
source_sha256: 2906baa773fe237bd25a683ddef0a5a2d00430eac61c47a341597f7ec5f10db8
source_character_count: null
content_path: cn/applications/application-medical-statistics.md
relations:
- target: concept-bayesian-analysis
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
- target: field-stochastic-processes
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
  note: 医学统计属于跨学科应用区域。
  directed: true
  weight: 0.7
  hidden: true
  layer: curated
- target: concept-fourier-transform
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“医学统计”显式引用“傅里叶变换（III.27）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 944
  count: 1
  evidence_en:
  - tial equations in pharmacokinetics and models for epidemics in populations; and fourier analysis [III.27] of biological
    signals. Here we are concerned with med-
- target: section-article-i-3-some-fundamental-mathematical-definitions-5-5-integration-9b3e904
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“医学统计”显式引用“Integration（I.3 §5.5）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 947
  count: 1
  evidence_en:
  - From this and the fundamental theorem of calculus [I.3 §5.5] it follows that p(t | θ) = - d S(t | θ)/ d t . The hazard
    function h(t | θ) d t is the risk of death in the
- target: concept-probability-distributions
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“医学统计”显式引用“概率分布（III.71）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 945
  count: 1
  evidence_en:
  - century. This group introduced the use of families of probability distributions [III.71] to describe populations, as well
    as concepts of correlation and regression
- target: section-concept-probability-distributions-4-random-variables-mean-and-variance-b470cd0
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“医学统计”显式引用“Random Variables, Mean, and Variance（III.71 §4）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 949
  count: 1
  evidence_en:
  - The Influence of Mathematics [III.71 §4] with probability distributions and therefore making probabilistic statements
    about them. For exam-
math_content_version: 0.5.0
source_catalog_id: application-medical-statistics
definition_count: 14
theory_statement_count: 8
formula_count: 27
concept_marker_count: 30
expanded_reference_count: 4
formula_confidence:
  medium: 7
  low: 4
  high: 16
---

# 医学统计

> English: **Mathematics and Medical Statistics**

## 概览

用试验设计、因果推断和概率模型评估治疗与风险。

## 知识地图坐标

- 类型：**应用领域**
- 分支：**跨学科应用**
- 原书位置：**VII.11**
- 书中页码：**921**
- PDF 页码：**944**
- 作者：**David J. Spiegelhalter**

## 核心问题

- 现实系统如何建模？
- 模型的假设和误差是什么？

## 原文章节结构

- **1 引言** （PDF p.944）
- **2 历史视角** （PDF p.944）
- **3 模型** （PDF p.945）
- **4 非参数或“无模型”方法** （PDF p.945）
- **5 完全参数模型** （PDF p.947）
- **6 半参数方法** （PDF p.948）
- **7 贝叶斯分析** （PDF p.949）
- **8 讨论** （PDF p.950）

## 直接联系

- **应用** → **贝叶斯分析**：该应用领域直接使用这一数学概念、方法或分支。
- **应用** → **概率分布**：该应用领域直接使用这一数学概念、方法或分支。
- **应用** → **随机过程**：该应用领域直接使用这一数学概念、方法或分支。
- **归属** → **跨学科应用**：医学统计属于跨学科应用区域。
- **书内交叉引用** → **傅里叶变换**：原书在“医学统计”中显式指向“傅里叶变换”（聚合 1 次）。
- **书内交叉引用** → **积分**：原书在“医学统计”中显式指向“积分”（聚合 1 次）。
- **书内交叉引用** → **概率分布**：原书在“医学统计”中显式指向“概率分布”（聚合 1 次）。
- **书内交叉引用** → **随机变量、均值与方差**：原书在“医学统计”中显式指向“随机变量、均值与方差”（聚合 1 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# 医学统计：完整数学理论卡

> English: **Mathematics and Medical Statistics**

## 来源与覆盖

- **原书位置:** VII.11
- **数学分支:** applications
- **定义陈述:** 14
- **理论陈述:** 8
- **公式:** 27
- **概念标记:** 30
- **显式引用:** 4

## 严谨定义与定义性陈述

### D1. Definition 1

- **英文术语:** Definition 1
- **证据位置:** PDF p.944-951; confidence `medium`

**中文结构化表述：** “”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> Here we are concerned with medical statistics, by which we mean collecting data about individuals and using it to draw conclusions about the development and treatment of disease.

### D2. 分布

- **英文术语:** distribution
- **证据位置:** PDF p.944-951; confidence `medium`

**中文结构化表述：** “分布”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> Models In this context, by a model we mean a mathematical description of a probability distribution for one or more currently uncertain quantities.

### D3. testing hypothesis

- **英文术语:** testing a hypothesis
- **证据位置:** PDF p.944-951; confidence `high`

**中文结构化表述：** “testing hypothesis”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> These may include • estimating unknown parameters, such as the mean reduction in blood pressure when giving a certain dose of a certain drug to a defined population; • predicting future quantities, such as the number of people with AIDS in a country in ten years’ time; • testing a hypothesis, such as whether a particular drug improves survival for a particular class of patents, or equivalently assessing the “null hypothesis” that it has no effect; • making decisions, such as whether to provide a particular treatment in a health care system.

### D4. risk 集合

- **英文术语:** risk set
- **证据位置:** PDF p.944-951; confidence `high`

**中文结构化表述：** 原文将该对象命名为“risk 集合”；严格条件见英文陈述。

**原文严谨表述：**

> (The tick marks on the curves show the censored survival times.) The set of patients alive just before time t is called the risk set and the hazard at t is estimated to be 1 /m.

### D5. survival 函数

- **英文术语:** survival function
- **证据位置:** PDF p.944-951; confidence `medium`

**中文结构化表述：** “survival 函数”采用英文陈述中给出的记号。

**原文严谨表述：**

> That is, we assume that the survival function belongs to some natural class of functions, each of which can be fully parametrized by a small number of parameters, collectively denoted by θ.

### D6. survival 函数

- **英文术语:** survival function
- **证据位置:** PDF p.944-951; confidence `medium`

**中文结构化表述：** “survival 函数”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> For example, suppose we assume an exponential survival function with mean survival time θ, so that the probability of surviving beyond time t is S(t | θ) = e - t/θ.

### D7. 模型

- **英文术语:** model
- **证据位置:** PDF p.944-951; confidence `medium`

**中文结构化表述：** “模型”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> For instance, were the mean postdiagnosis survival to be θ = 1000 days, an exponential model would imply a constant 1/1000 risk of dying each day, regardless of how long the patient had already survived after diagnosis.

### D8. likelihood

- **英文术语:** likelihood
- **证据位置:** PDF p.944-951; confidence `medium`

**中文结构化表述：** “likelihood”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> Mathematics and Medical Statistics (a) (b) Log-likelihood -1 Likelihood -2 -3 Mean survival Mean survival Figure 2 Likelihood and log-likelihood for mean survival time θ for lymphoma patients presenting with clinical symptoms. of failures.

### D9. hazard

- **英文术语:** hazard
- **证据位置:** PDF p.944-951; confidence `medium`

**中文结构化表述：** “hazard”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> More generally, we see that an increase of one unit in a factor x j will multiply the hazard by a factor e β j, for which reason this is known as the “proportional hazards” regression model.

### D10. likelihood

- **英文术语:** likelihood
- **证据位置:** PDF p.944-951; confidence `medium`

**中文结构化表述：** “likelihood”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> This is known as a “partial” likelihood since it ignores any possible information in the times between failures.

### D11. Bayesian

- **英文术语:** Bayesian
- **证据位置:** PDF p.944-951; confidence `medium`

**中文结构化表述：** “Bayesian”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> For example, in the Bayesian framework one could express one’s uncertainty about a survival curve by saying that one had assessed that the probability that the mean survival time was greater than three years was 0.

### D12. Definition 12

- **英文术语:** Definition 12
- **证据位置:** PDF p.944-951; confidence `medium`

**中文结构化表述：** “”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> As a simple example, suppose that previous studies of lymphoma had suggested that mean survival times of patients presenting with clinical symptoms probably lie between three and six years, with values of around four years being most plausible.

### D13. 分布

- **英文术语:** distribution
- **证据位置:** PDF p.944-951; confidence `medium`

**中文结构化表述：** “分布”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> By integrating the posterior distribution above three years, we find that the posterior probability that the mean survival is greater than three years is 0.90.

### D14. 分布

- **英文术语:** distribution
- **证据位置:** PDF p.944-951; confidence `medium`

**中文结构化表述：** “分布”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> Mathematics and Medical Statistics Likelihood Prior Posterior Mean survival Figure 4 Prior, likelihood, and posterior distributions for mean survival time θ for patients presenting with symptoms.


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. mathematical-expression · PDF p.946 · `medium`

$$
(m -1)/m
$$

- **原始转写:** `(m -1)/m`
- **英文上下文:** value of the curve is multiplied by (m -1)/m; and if a
- **转写说明:** fragment, residual prose, or long multi-line expression

### F2. equation-or-identity · PDF p.946 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
E = 11.9).
```

- **原始转写:** `E = 11.9).`
- **英文上下文:** ber one would have expected if H0 were true (E = 11.9).
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F3. probability · PDF p.947 · `high`

$$
h(t|\theta ) = p(t|\theta )/S(t|\theta ).
$$

- **原始转写:** `h(t|θ) = p(t|θ)/S(t|θ).`
- **英文上下文:** to time t. Using the laws of elementary probability we find that For example, suppose we assume an exponential survival function with mean survival time θ, so that the
- **转写说明:** clean mathematical typography

### F4. probability · PDF p.947 · `high`

$$
.^{- t/\theta}
$$

- **原始转写:** `-t/θ.`
- **英文上下文:** probability of surviving beyond time t is S(t|θ) = e-t/θ.
- **转写说明:** clean mathematical typography

### F5. probability · PDF p.947 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
S(t|\theta ) =
```

- **原始转写:** `S(t|θ) =`
- **英文上下文:** probability of surviving beyond time t is S(t|θ) = e-t/θ.
- **转写说明:** expression appears truncated

### F6. mathematical-expression · PDF p.947 · `high`

$$
/\theta ^{- t/\theta}
$$

- **原始转写:** `-t/θ/θ`
- **英文上下文:** The density is p(t|θ) = e-t/θ/θ. Therefore, the haz-
- **转写说明:** clean mathematical typography

### F7. equation-or-identity · PDF p.947 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
p(t|\theta ) =
```

- **原始转写:** `p(t|θ) =`
- **英文上下文:** The density is p(t|θ) = e-t/θ/θ. Therefore, the haz-
- **转写说明:** expression appears truncated

### F8. equation-or-identity · PDF p.947 · `high`

$$
h(t|\theta ) = 1/\theta
$$

- **原始转写:** `h(t|θ) = 1/θ`
- **英文上下文:** ard function is a constant h(t|θ) = 1/θ, so that 1/θ
- **转写说明:** clean mathematical typography

### F9. mathematical-expression · PDF p.947 · `medium`

$$
p(t|\theta )
$$

- **原始转写:** `p(t|θ)`
- **英文上下文:** tion p(t|θ) but considers it as a function of θ rather
- **转写说明:** fragment, residual prose, or long multi-line expression

### F10. mathematical-expression · PDF p.947 · `medium`

$$
S(t|\theta )
$$

- **原始转写:** `S(t|θ)`
- **英文上下文:** a censored time contributes S(t|θ). If, for example, we
- **转写说明:** fragment, residual prose, or long multi-line expression

### F11. mathematical-expression · PDF p.947 · `high`

$$
/\theta ^{- t/\theta},
$$

- **原始转写:** `-t/θ/θ,`
- **英文上下文:** an observed failure time contributes p(t|θ) = e-t/θ/θ,
- **转写说明:** clean mathematical typography

### F12. equation-or-identity · PDF p.947 · `high`

$$
L(\theta ) =_{i \in} \theta ^{- 1} e^{- t i /\theta}
$$

- **原始转写:** `L(θ) =i∈θ-1e-ti/θ`
- **英文上下文:** e-ti/θ= θ-nOe-T/θ. i∈Cens Here “Obs” and “Cens” indicate the sets of observed
- **转写说明:** clean mathematical typography

### F13. equation-or-identity · PDF p.947 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
=^{- t i /\theta} \theta ^{- n O} e^{- T/\theta} .
```

- **原始转写:** `-ti/θ= θ-nOe-T/θ.`
- **英文上下文:** θ-1e-ti/θ L(θ) =
- **转写说明:** clean mathematical typography

### F14. equation-or-identity · PDF p.947 · `high`

$$
LL(\theta ) = -T/\theta -n_{O} \log \theta.
$$

- **原始转写:** `LL(θ) = -T/θ -nO log θ.`
- **英文上下文:** 68.3 years: figure 2 shows both the likelihood and its logarithm We note that the vertical axis for the likelihood is unlabeled since only relative likelihood is important.
- **转写说明:** clean mathematical typography

### F15. equation-or-identity · PDF p.947 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
S(t|\theta ) = p(x|\theta ) dx = 1 -
```

- **原始转写:** `S(t|θ) =p(x|θ) dx = 1 -`
- **英文上下文:** ∞ t p(x|θ) dx.
- **转写说明:** expression appears truncated

### F16. mathematical-expression · PDF p.947 · `medium`

$$
p(x|\theta ) dx.
$$

- **原始转写:** `p(x|θ) dx.`
- **英文上下文:** S(t|θ) = p(x|θ) dx = 1 - t From this and the fundamental theorem of calcu-
- **转写说明:** fragment, residual prose, or long multi-line expression

### F17. equation-or-identity · PDF p.947 · `high`

$$
\theta ^ = T/n
$$

- **原始转写:** `θ^ = T/n`
- **英文上下文:** and equating to 0 reveals that θ^ = T/nObs = 3.4 years,
- **转写说明:** clean mathematical typography

### F18. equation-or-identity · PDF p.947 · `high`

$$
p(t|\theta ) = -dS(t|\theta )/dt
$$

- **原始转写:** `p(t|θ) = -dS(t|θ)/dt`
- **英文上下文:** t From this and the fundamental theorem of calcuhazard function h(t|θ) dt is the risk of death in the VII.
- **转写说明:** clean mathematical typography

### F19. mathematical-expression · PDF p.947 · `medium`

$$
h(t|\theta )
$$

- **原始转写:** `h(t|θ)`
- **英文上下文:** hazard function h(t|θ) dt is the risk of death in the
- **转写说明:** fragment, residual prose, or long multi-line expression

### F20. equation-or-identity · PDF p.948 · `high`

$$
h(t|\theta ) = h_{0}(t)e^{\beta \cdot x}.
$$

- **原始转写:** `h(t|θ) = h0(t)eβ·x.`
- **英文上下文:** curves for lymphoma patients. A Semi-Parametric Approach
- **转写说明:** clean mathematical typography

### F21. mathematical-expression · PDF p.948 · `high`

$$
h_{0}(t)
$$

- **原始转写:** `h0(t)`
- **英文上下文:** Here h0(t) is a baseline hazard function and β is typ-
- **转写说明:** clean mathematical typography

### F22. equation-or-identity · PDF p.948 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
=^{\beta \cdot x}
```

- **原始转写:** `β·x=`
- **英文上下文:** risk factor vector is x = 0, since then eβ·x= 1. More
- **转写说明:** clean mathematical typography

### F23. mathematical-expression · PDF p.949 · `high`

$$
h_{0}(t)
$$

- **原始转写:** `h0(t)`
- **英文上下文:** form for h0(t), but remarkably it turns out to be pos-
- **转写说明:** clean mathematical typography

### F24. mathematical-expression · PDF p.949 · `medium`

$$
p(t|\theta )
$$

- **原始转写:** `p(t|θ)`
- **英文上下文:** at the data) with a likelihood p(t|θ) (how likely you
- **转写说明:** fragment, residual prose, or long multi-line expression

### F25. probability · PDF p.949 · `medium`

$$
p(\theta |t)
$$

- **原始转写:** `p(θ|t)`
- **英文上下文:** tribution p(θ|t) (a distribution representing the rela-
- **转写说明:** fragment, residual prose, or long multi-line expression

### F26. equation-or-identity · PDF p.949 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
=^{1 . 2} 3.3,
```

- **原始转写:** `1.2= 3.3,`
- **英文上下文:** is 1.2: easier to interpret is its exponent e1.2= 3.3,
- **转写说明:** clean mathematical typography

### F27. probability · PDF p.949 · `high`

$$
p(\theta |t) = p(t|\theta )p(\theta )/p(t).
$$

- **原始转写:** `p(θ|t) = p(t|θ)p(θ)/p(t).`
- **英文上下文:** Bayes’s theorem is a basic result in probability theory. It states that, for two random quantities t and θ, In itself this is a very simple fact, but when θ represents parameters in a model, the use of this theorem rep-
- **转写说明:** clean mathematical typography


## 定理、命题与理论陈述

### T1. 公式性陈述 · PDF p.944-951 · `medium`

**中文导读：** 这是“医学统计”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> (For example, it is important that those who are about to die are not for some reason preferentially removed from the study.) We also need to provide error bounds on the curves: these can be based on a variance formula developed by Major Greenwood in 1926.

### T2. 定理 · PDF p.944-951 · `high`

**中文导读：** 这是“医学统计”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> That is, ∞ t S(t | θ) = p(x | θ) d x = 1 - p(x | θ) d x. t From this and the fundamental theorem of calculus [I.3 §5.5] it follows that p(t | θ) = - d S(t | θ)/ d t.

### T3. 定理 · PDF p.944-951 · `high`

**中文导读：** 这是“医学统计”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Bayesian Analysis Bayes’s theorem is a basic result in probability theory.

### T4. 理论陈述 · PDF p.944-951 · `medium`

**中文导读：** 这是“医学统计”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> It states that, for two random quantities t and θ, p(θ | t) = p(t | θ)p(θ)/p(t).

### T5. 定理 · PDF p.944-951 · `high`

**中文导读：** 这是“医学统计”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> In itself this is a very simple fact, but when θ represents parameters in a model, the use of this theorem represents a different philosophy of statistical modeling.

### T6. 定理 · PDF p.944-951 · `high`

**中文导读：** 这是“医学统计”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> The major step in using Bayes’s theorem for inference is in considering parameters as random variables VII.

### T7. 定理 · PDF p.944-951 · `high`

**中文导读：** 这是“医学统计”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> To make such an assessment, one can combine a “prior” distribution p(θ) (a distribution representing the relative plausibility of different values of θ before you look at the data) with a likelihood p(t | θ) (how likely you were to observe the data t with that value of θ) and then use Bayes’s theorem to provide a “posterior” distribution p(θ | t) (a distribution representing the relative plausibility of different values of θ after you look at the data).

### T8. 理论陈述 · PDF p.944-951 · `medium`

**中文导读：** 这是“医学统计”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Theory and general principle in statistics.


## 数学概念清单

- **David J. Spiegelhalter — David J. Spiegelhalter** · PDF p.944
- **模型 — model** · PDF p.945
- **nonparametric — nonparametric** · PDF p.945
- **full parametric 模型 — full parametric model** · PDF p.945
- **semi-parametric — semi-parametric** · PDF p.945
- **Bayesian — Bayesian** · PDF p.945
- **estimating — estimating** · PDF p.945
- **predicting — predicting** · PDF p.945
- **testing hypothesis — testing a hypothesis** · PDF p.945
- **making decisions — making decisions** · PDF p.945
- **reliability 理论 — reliability theory** · PDF p.946
- **hazard — hazard** · PDF p.946
- **survival 函数 — survival function** · PDF p.946
- **test statistic — test statistic** · PDF p.946
- **risk 集合 — risk set** · PDF p.946
- **likelihood — likelihood** · PDF p.947
- **maximum-likelihood estimate — maximum-likelihood estimate** · PDF p.947
- **Cox regression 模型 — Cox regression model** · PDF p.948
- **baseline hazard 函数 — baseline hazard function** · PDF p.948
- **Bayes’s 定理 — Bayes’s theorem** · PDF p.949
- **之前 — before** · PDF p.949
- **之后 — after** · PDF p.949
- **inverse-Gamma — inverse-Gamma** · PDF p.949
- **分布 — distribution** · PDF p.949
- **计数 Processes上的Statistical 模型 Based — Statistical Models Based on Counting Processes** · PDF p.950
- **Royal Statistical Society的Journal — Journal of the Royal Statistical Society** · PDF p.951
- **American的Journal — Journal of the American** · PDF p.951
- **Statistical Association — Statistical Association** · PDF p.951
- **使用与Under — Using and Under-** · PDF p.951
- **standing Medical 统计 — standing Medical Statistics** · PDF p.951

## 展开的原书交叉引用

### R1. Integration (I.3 §5.5)

- **对应英文:** Integration
- **图谱节点:** `section-article-i-3-some-fundamental-mathematical-definitions-5-5-integration-9b3e904`
- **出现次数:** 1
- **证据 PDF 页:** 947
> 原文在 PDF 第 947 页显式引用“Integration（I.3 §5.5）”。

### R2. 傅里叶变换 (III.27)

- **对应英文:** The Fourier Transform
- **图谱节点:** `concept-fourier-transform`
- **出现次数:** 1
- **证据 PDF 页:** 944
> 原文在 PDF 第 944 页显式引用“傅里叶变换（III.27）”。

### R3. 概率分布 (III.71)

- **对应英文:** Probability Distributions
- **图谱节点:** `concept-probability-distributions`
- **出现次数:** 1
- **证据 PDF 页:** 945
> 原文在 PDF 第 945 页显式引用“概率分布（III.71）”。

### R4. Random Variables, Mean, and Variance (III.71 §4)

- **对应英文:** Random Variables, Mean, and Variance
- **图谱节点:** `section-concept-probability-distributions-4-random-variables-mean-and-variance-b470cd0`
- **出现次数:** 1
- **证据 PDF 页:** 949
> 原文在 PDF 第 949 页显式引用“Random Variables, Mean, and Variance（III.71 §4）”。


## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
