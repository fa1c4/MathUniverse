---
id: result-inequalities
lang: cn
name: 不等式
name_other: Inequalities
name_cn: 不等式
name_en: Inequalities
kind: theorem
kind_label: 定理
branch: analysis
branch_name: 分析
summary: 通过上下界比较量，是分析、概率、几何和优化中的核心证明工具。
summary_cn: 通过上下界比较量，是分析、概率、几何和优化中的核心证明工具。
summary_en: This result entry situates Inequalities in its mathematical setting. It records whether the item is a theorem,
  conjecture, paradox, or problem, why it matters, and which concepts and fields it connects.
intuition: ''
objects:
- Jensen’s inequality
- convex
- weighted AM-GM inequality
- Cauchy-Schwarz inequality
- Hölder’s inequality
- con
- jugate index
- Minkowski’s inequality
- 是
- tri
- angle inequality
- Hausdorff-Young
- equality
- 几何 inequalities
- Brunn-Minkowski inequality
- isoperimetric inequality
- Khinchin’s
- inequality
- least
- Sobolev inequality
- compactly
- supported
key_ideas: []
questions:
- 极限是否存在？
- 误差能否被控制？
section: V.19
book_page: 703
book_page_end: 706
pdf_page: 726
pdf_page_end: 729
author: null
status: 理论主题
status_cn: 理论主题
status_en: Theoretical topic
level: 3
value: 5.5
color: '#fb7185'
keywords:
- 不等式
- Inequalities
- V.19
- 分析
- Analysis
- Jensen’s inequality
- convex
- weighted AM-GM inequality
- Cauchy-Schwarz inequality
- Hölder’s inequality
- con
- jugate index
- Minkowski’s inequality
- 是
- tri
- angle inequality
- Hausdorff-Young
- equality
- 几何 inequalities
- Brunn-Minkowski inequality
- isoperimetric inequality
- Khinchin’s
- inequality
- least
- Sobolev inequality
- compactly
- supported
source_synopsis_en: This result entry situates Inequalities in its mathematical setting. It records whether the item is a
  theorem, conjecture, paradox, or problem, why it matters, and which concepts and fields it connects.
outline: []
parent: null
parent_article: null
content_status: deep-source-theory-card
translation_quality: curated
source_kind: null
source_sha256: fe6a9120e29939e9ceac14b385d2f3c61550a5d9e32c9480593b7cea58e42516
source_character_count: null
content_path: cn/analysis/result-inequalities.md
relations:
- target: branch-analysis
  type: belongs_to
  label: 归属
  note: 不等式主要属于分析。
  directed: true
  weight: 0.55
  hidden: true
  layer: curated
- target: field-harmonic-analysis
  type: theorem_about
  label: 定理/问题涉及
  note: 该定理、猜想或问题直接涉及这一对象或分支。
  directed: true
  weight: 1.25
  hidden: false
  layer: curated
- target: concept-lagrange-multipliers
  type: theorem_about
  label: 定理/问题涉及
  note: 该定理、猜想或问题直接涉及这一对象或分支。
  directed: true
  weight: 1.25
  hidden: false
  layer: curated
- target: concept-probability-distributions
  type: theorem_about
  label: 定理/问题涉及
  note: 该定理、猜想或问题直接涉及这一对象或分支。
  directed: true
  weight: 1.25
  hidden: false
  layer: curated
- target: section-article-i-3-some-fundamental-mathematical-definitions-5-3-differentiation-fb9ce5a
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“不等式”显式引用“Differentiation（I.3 §5.3）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 729
  count: 1
  evidence_en:
  - f , as measured by some L p norm, in terms of the size of its gradient [I.3 §5.3] ∇ f , as measured by some other L p
    norm. The L p norm of a function f is defined here
- target: concept-exp-log
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“不等式”显式引用“指数函数与对数函数（III.25）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 727
  count: 1
  evidence_en:
  - The second derivative of the exponential function [III.25] is positive, from which it follows that the exponential function
    itself is convex. If a 1 , . . . , a n are posi-
- target: concept-fourier-transform
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“不等式”显式引用“傅里叶变换（III.27）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 728
  count: 1
  evidence_en:
  - equality , which relates norms of functions with norms of their fourier transforms [III.27]. Suppose that 1 ⩽ p ⩽ 2, and
    that f is a function from R to C with
- target: concept-hilbert-spaces
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“不等式”显式引用“希尔伯特空间（III.37）”，聚合 2 次。
  directed: true
  weight: 0.48
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 727
  - 728
  count: 2
  evidence_en:
  - that V is a real vector space with an inner product [III.37] ⟨· , ·⟩ on it. One of the properties of an inner product
    is that ⟨ v, v ⟩ ⩾ 0 for every v ∈ V , with
  - p = 2, we see that the entire theory of hilbert spaces [III.37] depends on the Cauchy-Schwarz inequality. Minkowski’s
    inequality is a particular case of the tri-
- target: concept-linear-operators
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“不等式”显式引用“线性算子及其性质（III.50）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 727
  count: 1
  evidence_en:
  - need an inequality to prove a theorem about continuous linear operators [III.50] between banach spaces [III.62], but the
    statement that some specific linear
- target: concept-measures
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“不等式”显式引用“测度（III.55）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 728
  count: 1
  evidence_en:
  - Here, vol (X) denotes the n -dimensional volume (or, more formally, the lebesgue measure [III.55]) of the set X . The
    Brunn-Minkowski inequality can be used
- target: concept-metric-spaces
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“不等式”显式引用“度量空间（III.56）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 728
  count: 1
  evidence_en:
  - angle inequality , which states that if x , y , and z are three points in a metric space [III.56], then d(x, z) ⩽ d(x,
    y) + d(y, z) , where d(a, b) denotes the distance
- target: concept-banach-spaces
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“不等式”显式引用“赋范空间与巴拿赫空间（III.62）”，聚合 2 次。
  directed: true
  weight: 0.48
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 727
  count: 2
  evidence_en:
  - ous linear operators [III.50] between banach spaces [III.62], but the statement that some specific linear operator between
    two specific Banach spaces is con-
  - very easy to check that ∥·∥ p is (as the notation suggests) a norm [III.62] on R n . This is an even more basic example
    of the phenomenon mentioned at the beginning of
- target: section-concept-probability-distributions-4-random-variables-mean-and-variance-b470cd0
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“不等式”显式引用“Random Variables, Mean, and Variance（III.71 §4）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 727
  count: 1
  evidence_en:
  - which can be interpreted as saying that if X is a random variable [III.71 §4] on a finite sample space, then ( E X) 2
    ⩽ E X 2 .
- target: section-field-harmonic-analysis-3-some-general-themes-in-harmonic-analysis-decompo-7bec84f
  type: cross_reference
  label: 书内交叉引用
  note: '原书从“不等式”显式引用“Some General Themes in Harmonic Analysis: Decomposition, Oscillation, and Geometry（IV.11 §3）”，聚合 1 次。'
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 728
  count: 1
  evidence_en:
  - Hausdorff-Young inequality can be found in harmonic analysis [IV.11 §3]. There is an important class of inequalities known
- target: section-field-high-dimensional-geometry-3-the-brunn-minkowski-inequality-8f40598
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“不等式”显式引用“The Brunn-Minkowski Inequality（IV.26 §3）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 728
  count: 1
  evidence_en:
  - high-dimensional geometry and its probabilistic analogues [IV.26 §3]. We finish this brief sample with one further in-
- target: section-concept-exp-log-4-the-logarithm-function-92e44f5
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“不等式”显式引用“The Logarithm Function（III.25 §4）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 727
  count: 1
  evidence_en:
  - the numbers x i = log (a i ) , then we find, using standard properties of exponentials and logarithms [III.25 §4], that
math_content_version: 0.5.0
source_catalog_id: result-inequalities
definition_count: 9
theory_statement_count: 3
formula_count: 68
concept_marker_count: 22
expanded_reference_count: 12
formula_confidence:
  high: 46
  low: 13
  medium: 9
---

# 不等式

> English: **Inequalities**

## 概览

通过上下界比较量，是分析、概率、几何和优化中的核心证明工具。

## 知识地图坐标

- 类型：**定理**
- 分支：**分析**
- 原书位置：**V.19**
- 书中页码：**703**
- PDF 页码：**726**

## 核心问题

- 极限是否存在？
- 误差能否被控制？

## 直接联系

- **归属** → **分析**：不等式主要属于分析。
- **定理/问题涉及** → **调和分析**：该定理、猜想或问题直接涉及这一对象或分支。
- **定理/问题涉及** → **优化与拉格朗日乘子**：该定理、猜想或问题直接涉及这一对象或分支。
- **定理/问题涉及** → **概率分布**：该定理、猜想或问题直接涉及这一对象或分支。
- **书内交叉引用** → **微分**：原书在“不等式”中显式指向“微分”（聚合 1 次）。
- **书内交叉引用** → **指数函数与对数函数**：原书在“不等式”中显式指向“指数函数与对数函数”（聚合 1 次）。
- **书内交叉引用** → **傅里叶变换**：原书在“不等式”中显式指向“傅里叶变换”（聚合 1 次）。
- **书内交叉引用** → **希尔伯特空间**：原书在“不等式”中显式指向“希尔伯特空间”（聚合 2 次）。
- **书内交叉引用** → **线性算子及其性质**：原书在“不等式”中显式指向“线性算子及其性质”（聚合 1 次）。
- **书内交叉引用** → **测度**：原书在“不等式”中显式指向“测度”（聚合 1 次）。
- **书内交叉引用** → **度量空间**：原书在“不等式”中显式指向“度量空间”（聚合 1 次）。
- **书内交叉引用** → **赋范空间与巴拿赫空间**：原书在“不等式”中显式指向“赋范空间与巴拿赫空间”（聚合 2 次）。
- **书内交叉引用** → **随机变量、均值与方差**：原书在“不等式”中显式指向“随机变量、均值与方差”（聚合 1 次）。
- **书内交叉引用** → **调和分析的一些一般主题：分解、振荡与几何**：原书在“不等式”中显式指向“调和分析的一些一般主题：分解、振荡与几何”（聚合 1 次）。
- **书内交叉引用** → **Brunn–Minkowski 不等式**：原书在“不等式”中显式指向“Brunn–Minkowski 不等式”（聚合 1 次）。
- **书内交叉引用** → **对数函数**：原书在“不等式”中显式指向“对数函数”（聚合 1 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# 不等式：完整数学理论卡

> English: **Inequalities**

## 来源与覆盖

- **原书位置:** V.19
- **数学分支:** analysis
- **定义陈述:** 9
- **理论陈述:** 3
- **公式:** 68
- **概念标记:** 22
- **显式引用:** 12

## 严谨定义与定义性陈述

### D1. least

- **英文术语:** least
- **证据位置:** PDF p.726-729; confidence `medium`

**中文结构化表述：** “least”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> That is, ber, from which it follows that 1 the arithmetic mean of x and y is at least as big as the geometric mean.

### D2. inequality

- **英文术语:** inequality
- **证据位置:** PDF p.726-729; confidence `high`

**中文结构化表述：** 原文将该对象命名为“inequality”；严格条件见英文陈述。

**原文严谨表述：**

> This conclusion is a very simple example of a mathematical inequality; its generalization to n numbers is called the AM-GM inequality.

### D3. convex

- **英文术语:** convex
- **证据位置:** PDF p.726-729; confidence `high`

**中文结构化表述：** 当满足以下条件时，称该对象为“convex”： f(λx + μy) ⩽ λf(x) + μf(y) whenever λ and μ are nonnegative real numbers with λ + μ = 1。

**原文严谨表述：**

> A function f : R → R is called convex if f(λx + μy) ⩽ λf(x) + μf(y) whenever λ and μ are nonnegative real numbers with λ + μ = 1.

### D4. weighted AM-GM inequality

- **英文术语:** weighted AM-GM inequality
- **证据位置:** PDF p.726-729; confidence `high`

**中文结构化表述：** 原文将该对象命名为“weighted AM-GM inequality”；严格条件见英文陈述。

**原文严谨表述：**

> This is called the weighted AM-GM inequality.

### D5. equality

- **英文术语:** equality
- **证据位置:** PDF p.726-729; confidence `medium`

**中文结构化表述：** equality 的充要条件为：v = 0。

**原文严谨表述：**

> One of the properties of an inner product is that ⟨ v, v ⟩ ⩾ 0 for every v ∈ V, with equality if and only if v = 0.

### D6. inequality

- **英文术语:** inequality
- **证据位置:** PDF p.726-729; confidence `medium`

**中文结构化表述：** inequality 的充要条件为：x and y are proportional。

**原文严谨表述：**

> Then both sides of the inequality scale up by a factor of λμ, so we can conclude that the inequality ⟨ x, y ⟩ ⩽ ∥ x ∥∥ y ∥ holds in general, with equality if and only if x and y are proportional.

### D7. jugate index

- **英文术语:** jugate index
- **证据位置:** PDF p.726-729; confidence `high`

**中文结构化表述：** “jugate index”按英文陈述中的等式、集合或公理条件定义。

**原文严谨表述：**

> Again it has several versions, but the one that corresponds to inequality (2) is n 1 /p n 1 /q n ∑ ∑ ∑ | a i | p | b i | q a i b i ⩽, i = 1 i = 1 i = 1 where p belongs to the interval [1, ∞] and q is the conjugate index of p, which is defined to be the number that satisfies the equation (1 /p) + (1 /q) = 1.

### D8. Minkowski’s inequality

- **英文术语:** Minkowski’s inequality
- **证据位置:** PDF p.726-729; confidence `medium`

**中文结构化表述：** “Minkowski’s inequality”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> If our space is R n and we define d(a, b) to be ∥ a - b ∥ p, then Minkowski’s inequality is easily seen to be equivalent to the triangle inequality for this notion of distance.

### D9. compactly

- **英文术语:** compactly
- **证据位置:** PDF p.726-729; confidence `medium`

**中文结构化表述：** “compactly”的严格含义由下列英文陈述给出。

**原文严谨表述：**

> Suppose also that f is compactly supported, which means that there exists an M such that f (x, y) = 0 if the distance from (x, y) to (0, 0) is greater than M.


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. inequality · PDF p.726 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
(x_{2}+y) \ge \sqrt{}xy
```

- **原始转写:** `2(x+y) ⩾√xy`
- **英文上下文:** cludes probability, and parts of combinatorics, number Inequalities
- **转写说明:** clean mathematical typography

### F2. mathematical-expression · PDF p.727 · `high`

$$
\langle v, v\rangle ^{1 / 2}
$$

- **原始转写:** `⟨v, v⟩1/2`
- **英文上下文:** ⟨v, v⟩1/2. If x and y are any two vectors in V with
- **转写说明:** clean mathematical typography

### F3. inequality · PDF p.727 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
∥⟨x, xx∥= ∥⟩+ ⟨yy, y∥= 1, then 0⟩-2⟨x, y \le ⟩=∥x 2 - -y2∥⟨^{2}x, y= ⟨⟩x -y, x -y⟩=
```

- **原始转写:** `∥⟨x, xx∥= ∥⟩+ ⟨yy, y∥= 1, then 0⟩-2⟨x, y ⩽⟩=∥x 2 - -y2∥⟨2x, y= ⟨⟩x -y, x -y⟩=`
- **英文上下文:** Theorems and Problems ⟨v, v⟩1/2. If x and y are any two vectors in V with ⟨x, y⟩⩽1 = ∥x∥∥y∥. Moreover, equality holds only if x = y. We can obtain a general pair of vectors by mul-
- **转写说明:** expression appears truncated

### F4. inequality · PDF p.727 · `high`

$$
\langle x, y\rangle \le 1 = ∥x∥∥y∥
$$

- **原始转写:** `⟨x, y⟩⩽1 = ∥x∥∥y∥`
- **英文上下文:** ⟨x, y⟩⩽1 = ∥x∥∥y∥. Moreover, equality holds only if
- **转写说明:** clean mathematical typography

### F5. inequality · PDF p.727 · `high`

$$
\langle x, y\rangle \le ∥x∥∥y∥
$$

- **原始转写:** `⟨x, y⟩⩽∥x∥∥y∥`
- **英文上下文:** the inequality ⟨x, y⟩⩽∥x∥∥y∥holds in general, with
- **转写说明:** clean mathematical typography

### F6. equation-or-identity · PDF p.727 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
⟨a, b⟩=
```

- **原始转写:** `⟨a, b⟩=`
- **英文上下文:** we take the space Rnwith the inner product ⟨a, b⟩=
- **转写说明:** expression appears truncated

### F7. inequality · PDF p.727 · `high`

$$
a_{i = 1 i}b_{i}
$$

- **原始转写:** `i=1aibi`
- **英文上下文:** i=1aibi, then we obtain the inequality
- **转写说明:** clean mathematical typography

### F8. definition · PDF p.727 · `high`

$$
f :\mathbb{R} \to \mathbb{R}
$$

- **原始转写:** `f : R →R`
- **英文上下文:** ful inequality. A function f : R →R is called convex
- **转写说明:** clean mathematical typography

### F9. inequality · PDF p.727 · `medium`

$$
1/2 n
$$

- **原始转写:** `1/2 n`
- **英文上下文:** i=1aibi, then we obtain the inequality n 1/2
- **转写说明:** fragment, residual prose, or long multi-line expression

### F10. definition · PDF p.727 · `high`

$$
f(\lambda x + \mu y) \le \lambda f(x) + \mu f(y) \text{\text{whenever}} \lambda \text{and} \mu
$$

- **原始转写:** `f(λx + μy) ⩽λf(x) + μf(y) whenever λ and μ`
- **英文上下文:** Jensen’s inequality is another fairly simple but useful inequality. A function f : R →R is called convex are nonnegative real numbers with λ + μ = 1. Geometrically, this says that all chords of the graph of the
- **转写说明:** clean mathematical typography

### F11. inequality · PDF p.727 · `high`

$$
a_{i = 1 i}b_{i} \le _{i = 1 i = 1}
$$

- **原始转写:** `i=1aibi ⩽i=1i=1`
- **英文上下文:** a2 b2 It is not hard to deduce a similar inequality for complex iby |ai|2 and
- **转写说明:** clean mathematical typography

### F12. equation-or-identity · PDF p.727 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
\lambda + \mu =
```

- **原始转写:** `λ + μ =`
- **英文上下文:** are nonnegative real numbers with λ + μ = 1. Geo-
- **转写说明:** expression appears truncated

### F13. inequality · PDF p.727 · `high`

$$
by_{i} |a_{i}|^{2}
$$

- **原始转写:** `iby |ai|2`
- **英文上下文:** i=1 It is not hard to deduce a similar inequality for complex scalars: one needs to replace a2 iand b2
- **转写说明:** clean mathematical typography

### F14. mathematical-expression · PDF p.727 · `high`

$$
|b_{i}|^{2}
$$

- **原始转写:** `|bi|2`
- **英文上下文:** |bi|2on the right-hand side. It is also not too hard to
- **转写说明:** clean mathematical typography

### F15. inequality · PDF p.727 · `high`

$$
f (\lambda _{1}x_{1} + \cdot \cdot \cdot + \lambda _{n}x_{n}) \le \lambda _{1}f(x_{1}) + \cdot \cdot \cdot + \lambda _{n}f(x_{n})
$$

- **原始转写:** `f (λ1x1 + · · · + λnxn) ⩽λ1f(x1) + · · · + λnf(xn)`
- **英文上下文:** tive argument can be used to show that this property implies the same property for n numbers: whenever all the λi are nonnegative and λ1 +· · ·+λn = 1. This is Jensen’s inequality.
- **转写说明:** clean mathematical typography

### F16. equation-or-identity · PDF p.727 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
\lambda _{1} +\cdot \cdot \cdot +\lambda _{n} =
```

- **原始转写:** `λ1 +· · ·+λn =`
- **英文上下文:** whenever all the λi are nonnegative and λ1 +· · ·+λn =
- **转写说明:** expression appears truncated

### F17. mathematical-expression · PDF p.727 · `medium`

$$
1/p n 1/q
$$

- **原始转写:** `1/p n1/q`
- **英文上下文:** is n \sum
- **转写说明:** fragment, residual prose, or long multi-line expression

### F18. mathematical-expression · PDF p.727 · `high`

$$
|a_{i}|^{p}
$$

- **原始转写:** `|ai|p`
- **英文上下文:** \sum |bi|q aibi ⩽
- **转写说明:** clean mathematical typography

### F19. mathematical-expression · PDF p.727 · `high`

$$
|b_{i}|^{q}
$$

- **原始转写:** `|bi|q`
- **英文上下文:** \sum |ai|p aibi ⩽,
- **转写说明:** clean mathematical typography

### F20. inequality · PDF p.727 · `high`

$$
a_{i = 1 i}b_{i} \le _{i = 1}
$$

- **原始转写:** `i=1aibi ⩽i=1`
- **英文上下文:** |ai|p |bi|q i=1 where p belongs to the interval [1, ∞] and q is the con-
- **转写说明:** clean mathematical typography

### F21. definition · PDF p.727 · `high`

$$
i=1
$$

- **原始转写:** `i=1`
- **英文上下文:** i=1 where p belongs to the interval [1, ∞] and q is the conjugate index of p, which is defined to be the number
- **转写说明:** clean mathematical typography

### F22. mathematical-expression · PDF p.727 · `high`

$$
(a_{i})
$$

- **原始转写:** `(ai)`
- **英文上下文:** the numbers xi = log(ai), then we find, using standard
- **转写说明:** clean mathematical typography

### F23. mathematical-expression · PDF p.727 · `high`

$$
[1, \infty ]
$$

- **原始转写:** `[1, ∞]`
- **英文上下文:** where p belongs to the interval [1, ∞] and q is the con-
- **转写说明:** clean mathematical typography

### F24. equation-or-identity · PDF p.727 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
(1/p)+(1/q) =
```

- **原始转写:** `(1/p)+(1/q) =`
- **英文上下文:** that satisfies the equation (1/p)+(1/q) = 1. (We inter-
- **转写说明:** expression appears truncated

### F25. definition · PDF p.727 · `high`

$$
\cdot \cdot \cdot _{1} a\frac{\lambda}{n}^{n} \le \lambda _{1}a_{1} + \cdot \cdot \cdot + \lambda _{n}a_{n}.
$$

- **原始转写:** `1· · · aλnn⩽λ1a1+ · · · + λnan.`
- **英文上下文:** properties of exponentials and logarithms [III.25 §4], that This is called the weighted AM-GM inequality. When all the λi are equal to 1/n it reduces to the usual AM-GM
- **转写说明:** clean mathematical typography

### F26. inequality · PDF p.727 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
|_{i = 1}a_{i}|^{p})^{1 /p}
```

- **原始转写:** `i=1|ai|p)1/p`
- **英文上下文:** i=1|ai|p)1/p, then this inequality can be rewritten in
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F27. inequality · PDF p.727 · `high`

$$
\langle a, b\rangle \le ∥a∥_{p}∥b∥_{q}.
$$

- **原始转写:** `⟨a, b⟩⩽∥a∥p∥b∥q.`
- **英文上下文:** i=1|ai|p)1/p, then this inequality can be rewritten in (It is a straightforward exercise to find, for each sequence a, another (nonzero) sequence b such that
- **转写说明:** clean mathematical typography

### F28. inequality · PDF p.727 · `high`

$$
(\lambda _{1}x_{1} + \cdot \cdot \cdot + \lambda _{n}x_{n})^{2} \le \lambda _{1}x^{2}
$$

- **原始转写:** `(λ1x1 + · · · + λnxn)2⩽λ1x2`
- **英文上下文:** known inequalities. For instance, if we apply it to the function x2, we obtain the inequality 1+ · · · + λnx2 n,
- **转写说明:** clean mathematical typography

### F29. inequality · PDF p.727 · `high`

$$
+ \cdot \cdot \cdot +_{1} \lambda _{n}x^{2}
$$

- **原始转写:** `1+ · · · + λnx2`
- **英文上下文:** function x2, we obtain the inequality (λ1x1 + · · · + λnxn)2⩽λ1x2 n, which can be interpreted as saying that if X is a ran-
- **转写说明:** clean mathematical typography

### F30. equation-or-identity · PDF p.727 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
∥b∥_{q} =
```

- **原始转写:** `∥b∥q =`
- **英文上下文:** that ∥b∥q = 1. Using this fact, it is easy to verify that
- **转写说明:** expression appears truncated

### F31. inequality · PDF p.727 · `high`

$$
a \mapsto ∥a∥_{p}
$$

- **原始转写:** `a ↦∥a∥p`
- **英文上下文:** the function a ↦∥a∥p satisfies Minkowski’s inequality:
- **转写说明:** clean mathematical typography

### F32. inequality · PDF p.727 · `high`

$$
(EX)^{2} \le EX^{2}.
$$

- **原始转写:** `(EX)2⩽EX2.`
- **英文上下文:** which can be interpreted as saying that if X is a random variable [III.71 §4] on a finite sample space, then The Cauchy-Schwarz inequality is perhaps the most important inequality in all of mathematics. Suppose
- **转写说明:** clean mathematical typography

### F33. inequality · PDF p.727 · `high`

$$
∥x + y∥_{p} \le ∥x∥_{p} + ∥y∥_{p}.
$$

- **原始转写:** `∥x + y∥p ⩽∥x∥p + ∥y∥p.`
- **英文上下文:** that ∥b∥q = 1. Using this fact, it is easy to verify that the function a ↦∥a∥p satisfies Minkowski’s inequality: This gives some idea of why Hölder’s inequality is so important. Once one has Minkowski’s inequality, it is
- **转写说明:** clean mathematical typography

### F34. mathematical-expression · PDF p.727 · `medium`

$$
\langle \cdot, \cdot \rangle
$$

- **原始转写:** `⟨·, ·⟩`
- **英文上下文:** [III.37] ⟨·, ·⟩on it. One of the properties of an inner
- **转写说明:** fragment, residual prose, or long multi-line expression

### F35. inequality · PDF p.727 · `high`

$$
\langle v, v\rangle \ge
$$

- **原始转写:** `⟨v, v⟩⩾`
- **英文上下文:** product is that ⟨v, v⟩⩾0 for every v ∈V, with
- **转写说明:** clean mathematical typography

### F36. inequality · PDF p.728 · `high`

$$
d(x, z) \le
$$

- **原始转写:** `d(x, z) ⩽`
- **英文上下文:** three points in a metric space [III.56], then d(x, z) ⩽
- **转写说明:** clean mathematical typography

### F37. inequality · PDF p.728 · `high`

$$
d(x, y) + d(y, z), \text{where} d(a, b)
$$

- **原始转写:** `d(x, y) + d(y, z), where d(a, b)`
- **英文上下文:** never exceed This situation is typical. Another famous inequality for which the best constant was discovered much later between a and b. When put like this, the triangle
- **转写说明:** clean mathematical typography

### F38. inequality · PDF p.728 · `high`

$$
1 \le p \le
$$

- **原始转写:** `1 ⩽p ⩽`
- **英文上下文:** 1 ⩽p ⩽2, and that f is a function from R to C with
- **转写说明:** clean mathematical typography

### F39. inequality · PDF p.728 · `high`

$$
∥a -b∥_{p}
$$

- **原始转写:** `∥a -b∥p`
- **英文上下文:** ∥a -b∥p, then Minkowski’s inequality is easily seen to
- **转写说明:** clean mathematical typography

### F40. mathematical-expression · PDF p.728 · `high`

$$
|f(x)|^{p} dx^{1 /p}
$$

- **原始转写:** `|f(x)|pdx1/p`
- **英文上下文:** 2. ∞ ∥f∥p = -∞
- **转写说明:** clean mathematical typography

### F41. equation-or-identity · PDF p.728 · `high`

$$
∥f∥_{p} =_{-\infty}
$$

- **原始转写:** `∥f∥p =-∞`
- **英文上下文:** 1/p |f(x)|pdx (vol(A + B))1/n⩾vol(A)1/n+ vol(B)1/n.
- **转写说明:** clean mathematical typography

### F42. inequality · PDF p.728 · `high`

$$
∥f^∥_{q} \le C_{p}∥f∥_{p}
$$

- **原始转写:** `∥f^∥q ⩽Cp∥f∥p`
- **英文上下文:** ∥f^∥q ⩽Cp∥f∥p for some constant Cp that depends
- **转写说明:** clean mathematical typography

### F43. mathematical-expression · PDF p.728 · `high`

$$
f (x)g(x)_{-\infty} dx
$$

- **原始转写:** `-∞f (x)g(x) dx`
- **英文上下文:** on p only (and not on f). Again, it was an open prob- ∞ (Cp. Some idea of why it might have been difficult can
- **转写说明:** clean mathematical typography

### F44. mathematical-expression · PDF p.728 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
|_{-\infty}f (x)|^{p})^{1 /p}
```

- **原始转写:** `-∞|f (x)|p)1/p`
- **英文上下文:** on p only (and not on f). Again, it was an open prob- ∞ (Cp. Some idea of why it might have been difficult can
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F45. inequality · PDF p.728 · `high`

$$
\langle f, g\rangle \le ∥f∥_{p}∥g∥_{q},
$$

- **原始转写:** `⟨f, g⟩⩽∥f∥p∥g∥q,`
- **英文上下文:** on p only (and not on f). Again, it was an open prob- ∞ (Cp. Some idea of why it might have been difficult can
- **转写说明:** clean mathematical typography

### F46. mathematical-expression · PDF p.728 · `high`

$$
-(x-\mu )^{2}/2\sigma 2
$$

- **原始转写:** `-(x-μ)2/2σ 2`
- **英文上下文:** form f(x) = e-(x-μ)2/2σ 2. A sketch of a proof of the
- **转写说明:** clean mathematical typography

### F47. equation-or-identity · PDF p.728 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
f(x) =
```

- **原始转写:** `f(x) =`
- **英文上下文:** form f(x) = e-(x-μ)2/2σ 2. A sketch of a proof of the
- **转写说明:** expression appears truncated

### F48. inequality · PDF p.728 · `high`

$$
f(EX) \le Ef(X).
$$

- **原始转写:** `f(EX) ⩽Ef(X).`
- **英文上下文:** states, in a continuous setting, that if f is convex and form f(x) = e-(x-μ)2/2σ 2. A sketch of a proof of the Hausdorff-Young inequality can be found in harmonic In all the inequalities we have so far mentioned, we
- **转写说明:** clean mathematical typography

### F49. inequality · PDF p.728 · `high`

$$
a = (a_{1}, a_{2},..., a_{n})
$$

- **原始转写:** `a = (a1, a2,..., an)`
- **英文上下文:** ing two quantities associated with a sequence of real is the Brunn-Minkowski inequality, which states the fol- A + B to be the set {x + y : x ∈A, y ∈B}. Then n
- **转写说明:** clean mathematical typography

### F50. inequality · PDF p.728 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
∥a∥_{2} = (_{i = 1} a^{2}
```

- **原始转写:** `∥a∥2 = (i=1a2`
- **英文上下文:** ing two quantities associated with a sequence of real is the Brunn-Minkowski inequality, which states the fol- A + B to be the set {x + y : x ∈A, y ∈B}. Then n
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F51. mathematical-expression · PDF p.728 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
)_{i}^{1 / 2}
```

- **原始转写:** `i)1/2`
- **英文上下文:** i)1/2. The second is the average of
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F52. mathematical-expression · PDF p.728 · `high`

$$
{x + y : x \in A, y \in B}
$$

- **原始转写:** `{x + y : x ∈A, y ∈B}`
- **英文上下文:** i)1/2. The second is the average of ∥a∥2 = (n i=1ϵiai| over all the 2n sequences (ϵ1, ϵ2,..., ϵn)
- **转写说明:** clean mathematical typography

### F53. mathematical-expression · PDF p.728 · `high`

$$
A + B
$$

- **原始转写:** `A + B`
- **英文上下文:** i)1/2. The second is the average of ∥a∥2 = (n i=1ϵiai| over all the 2n sequences (ϵ1, ϵ2,..., ϵn)
- **转写说明:** clean mathematical typography

### F54. equation-or-identity · PDF p.728 · `medium`

$$
ϵ_{i = 1 i}a_{i}| over all the 2^{n} sequences (ϵ_{1}, ϵ_{2},..., ϵ_{n})
$$

- **原始转写:** `i=1ϵiai| over all the 2n sequences (ϵ1, ϵ2,..., ϵn)`
- **英文上下文:** A + B to be the set {x + y : x ∈A, y ∈B}. Then n | such that each ϵi is 1 or -1. (In other words, for each
- **转写说明:** fragment, residual prose, or long multi-line expression

### F55. inequality · PDF p.728 · `medium`

$$
(vol(A + B))^{1 /n} \ge vol(A)^{1 /n} + vol(B)^{1 /n}.
$$

- **原始转写:** `(vol(A + B))1/n⩾vol(A)1/n+ vol(B)1/n.`
- **英文上下文:** ∥f∥p = -∞
- **转写说明:** fragment, residual prose, or long multi-line expression

### F56. equation-or-identity · PDF p.728 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
a_{1} = a_{2} =
```

- **原始转写:** `a1 = a2 =`
- **英文上下文:** let n = 2, and let a1 = a2 = 1. Then the first quan-
- **转写说明:** expression appears truncated

### F57. inequality · PDF p.728 · `high`

$$
EX^{2} \ge (EX)^{2},
$$

- **原始转写:** `EX2⩾(EX)2,`
- **英文上下文:** not hard to prove, using the inequality EX2⩾(EX)2,
- **转写说明:** clean mathematical typography

### F58. equation-or-identity · PDF p.729 · `medium`

$$
f (x, y) = 0 \text{if} the distance from (x, y) to (0, 0)
$$

- **原始转写:** `f (x, y) = 0 if the distance from (x, y) to (0, 0)`
- **英文上下文:** above the xy-plane. Suppose also that f is compactly supported, which means that there exists an M such greater than M. We would now like to bound the size of f, as measured by some Lp norm, in terms of the size of
- **转写说明:** fragment, residual prose, or long multi-line expression

### F59. definition · PDF p.729 · `medium`

$$
1/p
$$

- **原始转写:** `1/p`
- **英文上下文:** Lp norm. The Lp norm of a function f is defined here as R2 |f(x, y)|p dx dy.
- **转写说明:** fragment, residual prose, or long multi-line expression

### F60. mathematical-expression · PDF p.729 · `high`

$$
|_{\mathbb{R} 2}f(x, y)|^{p} dx dy
$$

- **原始转写:** `R2 |f(x, y)|p dx dy`
- **英文上下文:** as 1/p. ∥f∥p =
- **转写说明:** clean mathematical typography

### F61. equation-or-identity · PDF p.729 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
∥f∥_{p} =
```

- **原始转写:** `∥f∥p =`
- **英文上下文:** R2 |f(x, y)|p dx dy. In one dimension, it is clear that no such bound is possible. For instance, we could have a differen-
- **转写说明:** expression appears truncated

### F62. mathematical-expression · PDF p.729 · `medium`

$$
[-M, M]
$$

- **原始转写:** `[-M, M]`
- **英文上下文:** val [-M, M], 0 everywhere outside the wider interval
- **转写说明:** fragment, residual prose, or long multi-line expression

### F63. mathematical-expression · PDF p.729 · `high`

$$
[-(M + 1), M + 1]
$$

- **原始转写:** `[-(M + 1), M + 1]`
- **英文上下文:** [-(M + 1), M + 1], and gently decaying from 1 to 0 in
- **转写说明:** clean mathematical typography

### F64. equation-or-identity · PDF p.729 · `high`

$$
r = 2p/(2 -p)
$$

- **原始转写:** `r = 2p/(2 -p)`
- **英文上下文:** tells us that if 1 ⩽p < 2 and r = 2p/(2 -p), then
- **转写说明:** clean mathematical typography

### F65. inequality · PDF p.729 · `high`

$$
∥f ∥_{r} \le C_{p}∥\nabla f∥_{p}
$$

- **原始转写:** `∥f ∥r ⩽Cp∥∇f∥p`
- **英文上下文:** ∥f ∥r ⩽Cp∥∇f∥p. To see why this might be reason-
- **转写说明:** clean mathematical typography

### F66. mathematical-expression · PDF p.729 · `high`

$$
∥\nabla f∥_{1}
$$

- **原始转写:** `∥∇f∥1`
- **英文上下文:** so does ∥∇f∥1 (since it is roughly proportional to the
- **转写说明:** clean mathematical typography

### F67. inequality · PDF p.729 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
\le p < n
```

- **原始转写:** `⩽p < n`
- **英文上下文:** now the condition is that 1 ⩽p < n, and r is equal to
- **转写说明:** clean mathematical typography

### F68. mathematical-expression · PDF p.729 · `medium`

$$
np/(n -p).
$$

- **原始转写:** `np/(n -p).`
- **英文上下文:** version for each n: it is the same result, except that now the condition is that 1 ⩽p < n, and r is equal to V.20 The Insolubility of the
- **转写说明:** fragment, residual prose, or long multi-line expression


## 定理、命题与理论陈述

### T1. 定理 · PDF p.726-729 · `high`

**中文导读：** 这是“不等式”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> For instance, one may not always need an inequality to prove a theorem about continuous linear operators [III.50] between banach spaces [III.62], but the statement that some specific linear operator between two specific Banach spaces is continuous is an inequality, and often a very interesting one.

### T2. 理论陈述 · PDF p.726-729 · `medium`

**中文导读：** 这是“不等式”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Minkowski’s inequality is a particular case of the triangle inequality, which states that if x, y, and z are three points in a metric space [III.56], then d(x, z) ⩽ d(x, y) + d(y, z), where d(a, b) denotes the distance between a and b.

### T3. 理论陈述 · PDF p.726-729 · `medium`

**中文导读：** 这是“不等式”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Informally, this states that, of all sets with a given volume, the one with the smallest surface area is a sphere.


## 数学概念清单

- **Jensen’s inequality — Jensen’s inequality** · PDF p.727
- **convex — convex** · PDF p.727
- **weighted AM-GM inequality — weighted AM-GM inequality** · PDF p.727
- **Cauchy-Schwarz inequality — Cauchy-Schwarz inequality** · PDF p.727
- **Hölder’s inequality — Hölder’s inequality** · PDF p.727
- **con — con-** · PDF p.727
- **jugate index — jugate index** · PDF p.727
- **Minkowski’s inequality — Minkowski’s inequality** · PDF p.727
- **是 — is** · PDF p.728
- **tri — tri-** · PDF p.728
- **angle inequality — angle inequality** · PDF p.728
- **Hausdorff-Young — Hausdorff-Young in-** · PDF p.728
- **equality — equality** · PDF p.728
- **几何 inequalities — geometric inequalities** · PDF p.728
- **Brunn-Minkowski inequality — Brunn-Minkowski inequality** · PDF p.728
- **isoperimetric inequality — isoperimetric inequality** · PDF p.728
- **Khinchin’s — Khinchin’s** · PDF p.728
- **inequality — inequality** · PDF p.728
- **least — least** · PDF p.728
- **Sobolev inequality — Sobolev inequality** · PDF p.728
- **compactly — compactly** · PDF p.729
- **supported — supported** · PDF p.729

## 展开的原书交叉引用

### R1. 希尔伯特空间 (III.37)

- **对应英文:** Hilbert Spaces
- **图谱节点:** `concept-hilbert-spaces`
- **出现次数:** 2
- **证据 PDF 页:** 727, 728
> 原文在 PDF 第 727 页显式引用“希尔伯特空间（III.37）”。
> 原文在 PDF 第 728 页显式引用“希尔伯特空间（III.37）”。

### R2. 赋范空间与巴拿赫空间 (III.62)

- **对应英文:** Normed Spaces and Banach Spaces
- **图谱节点:** `concept-banach-spaces`
- **出现次数:** 2
- **证据 PDF 页:** 727
> 原文在 PDF 第 727 页显式引用“赋范空间与巴拿赫空间（III.62）”。

### R3. Differentiation (I.3 §5.3)

- **对应英文:** Differentiation
- **图谱节点:** `section-article-i-3-some-fundamental-mathematical-definitions-5-3-differentiation-fb9ce5a`
- **出现次数:** 1
- **证据 PDF 页:** 729
> 原文在 PDF 第 729 页显式引用“Differentiation（I.3 §5.3）”。

### R4. 指数函数与对数函数 (III.25)

- **对应英文:** The Exponential and Logarithmic Functions
- **图谱节点:** `concept-exp-log`
- **出现次数:** 1
- **证据 PDF 页:** 727
> 原文在 PDF 第 727 页显式引用“指数函数与对数函数（III.25）”。

### R5. The Logarithm Function (III.25 §4)

- **对应英文:** The Logarithm Function
- **图谱节点:** `section-concept-exp-log-4-the-logarithm-function-92e44f5`
- **出现次数:** 1
- **证据 PDF 页:** 727
> 原文在 PDF 第 727 页显式引用“The Logarithm Function（III.25 §4）”。

### R6. 傅里叶变换 (III.27)

- **对应英文:** The Fourier Transform
- **图谱节点:** `concept-fourier-transform`
- **出现次数:** 1
- **证据 PDF 页:** 728
> 原文在 PDF 第 728 页显式引用“傅里叶变换（III.27）”。

### R7. 线性算子及其性质 (III.50)

- **对应英文:** Linear Operators and Their Properties
- **图谱节点:** `concept-linear-operators`
- **出现次数:** 1
- **证据 PDF 页:** 727
> 原文在 PDF 第 727 页显式引用“线性算子及其性质（III.50）”。

### R8. 测度 (III.55)

- **对应英文:** Measures
- **图谱节点:** `concept-measures`
- **出现次数:** 1
- **证据 PDF 页:** 728
> 原文在 PDF 第 728 页显式引用“测度（III.55）”。

### R9. 度量空间 (III.56)

- **对应英文:** Metric Spaces
- **图谱节点:** `concept-metric-spaces`
- **出现次数:** 1
- **证据 PDF 页:** 728
> 原文在 PDF 第 728 页显式引用“度量空间（III.56）”。

### R10. Random Variables, Mean, and Variance (III.71 §4)

- **对应英文:** Random Variables, Mean, and Variance
- **图谱节点:** `section-concept-probability-distributions-4-random-variables-mean-and-variance-b470cd0`
- **出现次数:** 1
- **证据 PDF 页:** 727
> 原文在 PDF 第 727 页显式引用“Random Variables, Mean, and Variance（III.71 §4）”。

### R11. Some General Themes in Harmonic Analysis: Decomposition, Oscillation, and Geometry (IV.11 §3)

- **对应英文:** Some General Themes in Harmonic Analysis: Decomposition, Oscillation, and Geometry
- **图谱节点:** `section-field-harmonic-analysis-3-some-general-themes-in-harmonic-analysis-decompo-7bec84f`
- **出现次数:** 1
- **证据 PDF 页:** 728
> 原文在 PDF 第 728 页显式引用“Some General Themes in Harmonic Analysis: Decomposition, Oscillation, and Geometry（IV.11 §3）”。

### R12. The Brunn-Minkowski Inequality (IV.26 §3)

- **对应英文:** The Brunn-Minkowski Inequality
- **图谱节点:** `section-field-high-dimensional-geometry-3-the-brunn-minkowski-inequality-8f40598`
- **出现次数:** 1
- **证据 PDF 页:** 728
> 原文在 PDF 第 728 页显式引用“The Brunn-Minkowski Inequality（IV.26 §3）”。


## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
