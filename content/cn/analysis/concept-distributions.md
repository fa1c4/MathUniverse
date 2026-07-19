---
id: concept-distributions
lang: cn
name: 广义函数
name_other: Distributions
name_cn: 广义函数
name_en: Distributions
kind: concept
kind_label: 数学概念
branch: analysis
branch_name: 分析
summary: 把函数推广为作用在测试函数上的线性泛函，使冲击、弱导数和 PDE 解可以统一处理。
summary_cn: 把函数推广为作用在测试函数上的线性泛函，使冲击、弱导数和 PDE 解可以统一处理。
summary_en: Distributions is presented as a central concept associated with Analysis. The knowledge card records its mathematical
  role, motivating questions, representative structure, and links to neighboring topics.
intuition: ''
objects:
- Terence Tao
- domain
- range
- evaluation
- pushes forward
- pulls back
- measure
- 分布
- 广义函数
- generalized 函数
- 对偶性
- 线性 functional
- self-dual
- dual 空间
- 连续
- inner product
- Riesz 表示定理
- Dirac 分布
- extend
- weak limit
- converge weakly
- Riemann-Lebesgue
- lemma
- dual
- adjacent
- 基本解
- weak derivative
- generalized 解
- 经典
key_ideas: []
questions:
- 极限是否存在？
- 误差能否被控制？
section: III.18
book_page: 184
book_page_end: 187
pdf_page: 207
pdf_page_end: 210
author: Terence Tao
status: null
status_cn: null
status_en: null
level: 2
value: 3.2
color: '#fb7185'
keywords:
- 广义函数
- Distributions
- III.18
- 分析
- Analysis
- Terence Tao
- domain
- range
- evaluation
- pushes forward
- pulls back
- measure
- 分布
- generalized 函数
- 对偶性
- 线性 functional
- self-dual
- dual 空间
- 连续
- inner product
- Riesz 表示定理
- Dirac 分布
- extend
- weak limit
- converge weakly
- Riemann-Lebesgue
- lemma
- dual
- adjacent
- 基本解
- weak derivative
- generalized 解
- 经典
source_synopsis_en: Distributions is presented as a central concept associated with Analysis. The knowledge card records its
  mathematical role, motivating questions, representative structure, and links to neighboring topics.
outline: []
parent: null
parent_article: null
content_status: deep-source-theory-card
translation_quality: curated
source_kind: null
source_sha256: 6433f3aea8881caf0603532621e0f35ddeef2c3554f5574c6b78f8e3bd5c8af0
source_character_count: null
content_path: cn/analysis/concept-distributions.md
relations:
- target: branch-analysis
  type: belongs_to
  label: 归属
  note: 广义函数在本图中主要归入分析。
  directed: true
  weight: 0.55
  hidden: true
  layer: curated
- target: section-field-arithmetic-geometry-3-from-varieties-to-rings-to-schemes-b75024c
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“广义函数”显式引用“From Varieties to Rings to Schemes（IV.5 §3）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 207
  count: 1
  evidence_en:
  - are more complicated than points (e.g., other functions, bundles [IV.6 §5] and sections, schemes [IV.5 §3] and sheaves,
    etc.). Similarly, in analysis, a function need not
- target: concept-function-spaces
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“广义函数”显式引用“函数空间（III.29）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 208
  count: 1
  evidence_en:
  - operations one can perform on these functions is often sharply reduced (see function spaces [III.29]). Nevertheless, the
    various classes of functions can
- target: section-core-axiom-2-2-functions-2e3888a
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“广义函数”显式引用“Functions（I.2 §2.2）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 207
  count: 1
  evidence_en:
  - range (see the language and grammar of mathematics [I.2 §2.2]). Thus, the definition of functions is set-theoretic and
    the fundamental operation that one
- target: concept-measures
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“广义函数”显式引用“测度（III.55）”，聚合 2 次。
  directed: true
  weight: 0.48
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 208
  - 209
  count: 2
  evidence_en:
  - tions that differ on a set of measure zero have the same lebesgue integral [III.55], so integration does make sense.
  - The class C 0 [ - 1 , 1 ] ∗ of finite Borel measures. finite Borel measure [III.55] μ gives rise to a continuous linear
    functional on C 0 [ - 1 , 1 ] defined by f ↦⟨ μ, f ⟩=
- target: section-core-axiom-2-3-relations-a58f68b
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“广义函数”显式引用“Relations（I.2 §2.3）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 208
  count: 1
  evidence_en:
  - view, the object in question is really an equivalence class [I.2 §2.3] of functions.) Since a singleton { x } has measure
    zero, we can change the value of f(x) with-
- target: concept-topological-spaces
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“广义函数”显式引用“拓扑空间（III.90）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 208
  count: 1
  evidence_en:
  - often possible to approximate rough functions arbitrarily well (in an appropriate topology [III.90]) by smooth ones. Then,
    given an operation that is naturally defined
- target: section-field-algebraic-topology-5-vector-bundles-and-characteristic-classes-fb52129
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“广义函数”显式引用“Vector Bundles and Characteristic Classes（IV.6 §5）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 207
  count: 1
  evidence_en:
  - are more complicated than points (e.g., other functions, bundles [IV.6 §5] and sections, schemes [IV.5 §3] and sheaves,
    etc.). Similarly, in analysis, a function need not
math_content_version: 0.5.0
source_catalog_id: concept-distributions
definition_count: 2
theory_statement_count: 5
formula_count: 43
concept_marker_count: 29
expanded_reference_count: 7
formula_confidence:
  high: 35
  medium: 5
  low: 3
---

# 广义函数

> English: **Distributions**

## 概览

把函数推广为作用在测试函数上的线性泛函，使冲击、弱导数和 PDE 解可以统一处理。

## 知识地图坐标

- 类型：**数学概念**
- 分支：**分析**
- 原书位置：**III.18**
- 书中页码：**184**
- PDF 页码：**207**
- 作者：**Terence Tao**

## 核心问题

- 极限是否存在？
- 误差能否被控制？

## 直接联系

- **归属** → **分析**：广义函数在本图中主要归入分析。
- **书内交叉引用** → **从簇到环再到概形**：原书在“广义函数”中显式指向“从簇到环再到概形”（聚合 1 次）。
- **书内交叉引用** → **函数空间**：原书在“广义函数”中显式指向“函数空间”（聚合 1 次）。
- **书内交叉引用** → **函数**：原书在“广义函数”中显式指向“函数”（聚合 1 次）。
- **书内交叉引用** → **测度**：原书在“广义函数”中显式指向“测度”（聚合 2 次）。
- **书内交叉引用** → **关系**：原书在“广义函数”中显式指向“关系”（聚合 1 次）。
- **书内交叉引用** → **拓扑空间**：原书在“广义函数”中显式指向“拓扑空间”（聚合 1 次）。
- **书内交叉引用** → **向量丛与特征类**：原书在“广义函数”中显式指向“向量丛与特征类”（聚合 1 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# 广义函数：完整数学理论卡

> English: **Distributions**

## 来源与覆盖

- **原书位置:** III.18
- **数学分支:** analysis
- **定义陈述:** 2
- **理论陈述:** 5
- **公式:** 43
- **概念标记:** 29
- **显式引用:** 7

## 严谨定义与定义性陈述

### D1. Definition 1

- **英文术语:** Definition 1
- **证据位置:** PDF p.207-210; confidence `medium`

**中文结构化表述：** “”的严格含义由下列英文陈述给出。

**原文严谨表述：**

> The smooth classes of functions are very restrictive in their membership: this means that they have good properties, and there are many operations that one can perform on them (such as, for example, differentiation), but it also means that one cannot necessarily ensure that the functions one is working with belong to this category.

### D2. generalized 解

- **英文术语:** generalized solutions
- **证据位置:** PDF p.207-210; confidence `medium`

**中文结构化表述：** “generalized 解”的严格含义由下列英文陈述给出。

**原文严谨表述：**

> More generally, distribution theory (together with related concepts, such as that of a weak derivative) gives an important (though certainly not the only) means to define generalized solutions of both linear and nonlinear PDEs.


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. definition · PDF p.207 · `high`

$$
f : X \to Y
$$

- **原始转写:** `f : X →Y`
- **英文上下文:** A function is normally defined to be an object f : X →Y
- **转写说明:** clean mathematical typography

### F2. mathematical-expression · PDF p.207 · `medium`

$$
f(x) of Y.
$$

- **原始转写:** `f(x) of Y.`
- **英文上下文:** can perform on a function is evaluation: given an element x of X, one evaluates f at x to obtain the element However, there are some fields of mathematics where this may not be the best way of describing functions.
- **转写说明:** fragment, residual prose, or long multi-line expression

### F3. mathematical-expression · PDF p.208 · `high`

$$
[_{c}-1, 1]
$$

- **原始转写:** `c[-1, 1]`
- **英文上下文:** one of the Riesz representation theorems. a class to be useful. (For example, if an analytic func- These are the These
- **转写说明:** clean mathematical typography

### F4. definition · PDF p.208 · `medium`

$$
[-1, 1]
$$

- **原始转写:** `[-1, 1]`
- **英文上下文:** defined on the interval [-1, 1], that vanish on neighbor-
- **转写说明:** fragment, residual prose, or long multi-line expression

### F5. inequality · PDF p.208 · `high`

$$
f(x) = 0 \text{\text{whenever}} x > 1 -\delta \text{or} x < -1 + \delta
$$

- **原始转写:** `f(x) = 0 whenever x > 1 -δ or x < -1 + δ`
- **英文上下文:** hoods of 1 and -1. (That is, one can find δ > 0 such that like objects are related. In analysis, it is helpful to think of the various notions of a function as forming a specmore numerous than analytic functions and therefore
- **转写说明:** clean mathematical typography

### F6. mathematical-expression · PDF p.208 · `high`

$$
C^{0}[-1, 1]
$$

- **原始转写:** `C0[-1, 1]`
- **英文上下文:** The class C0[-1, 1] of continuous functions.
- **转写说明:** clean mathematical typography

### F7. mathematical-expression · PDF p.208 · `medium`

$$
x \mapsto f(x)
$$

- **原始转写:** `x ↦f(x)`
- **英文上下文:** tion, x ↦f(x), to make sense for every x ∈[-1, 1],
- **转写说明:** fragment, residual prose, or long multi-line expression

### F8. mathematical-expression · PDF p.208 · `high`

$$
x \in [-1, 1],
$$

- **原始转写:** `x ∈[-1, 1],`
- **英文上下文:** tion, x ↦f(x), to make sense for every x ∈[-1, 1],
- **转写说明:** clean mathematical typography

### F9. mathematical-expression · PDF p.208 · `high`

$$
L^{2}[-1, 1]
$$

- **原始转写:** `L2[-1, 1]`
- **英文上下文:** The class L2[-1, 1] of square-integrable functions.
- **转写说明:** clean mathematical typography

### F10. mathematical-expression · PDF p.208 · `high`

$$
f : [-1, 1] \to \mathbb{R}
$$

- **原始转写:** `f : [-1, 1] →R`
- **英文上下文:** These are measurable functions f : [-1, 1] →R for
- **转写说明:** clean mathematical typography

### F11. mathematical-expression · PDF p.208 · `high`

$$
|_{- 1}f(x)|^{2} dx
$$

- **原始转写:** `-1|f(x)|2 dx`
- **英文上下文:** These are the These -1f(x)g(x) dx. Therefore, given a function
- **转写说明:** clean mathematical typography

### F12. equation-or-identity · PDF p.208 · `high`

$$
f(x) \ne g(x)
$$

- **原始转写:** `f(x) ̸= g(x)`
- **英文上下文:** equal if the set of x such that f(x) ̸= g(x) has
- **转写说明:** clean mathematical typography

### F13. equation-or-identity · PDF p.208 · `high`

$$
\langle gf, g \in L\rangle =^{2}[-1, 1]
$$

- **原始转写:** `⟨gf, g ∈L⟩=2[-1, 1]`
- **英文上下文:** class can be paired together by the inner product linear functionals. These are tional on L2[-1, 1], which turns out to be continuous.
- **转写说明:** clean mathematical typography

### F14. mathematical-expression · PDF p.208 · `high`

$$
f(x)g(x)_{- 1}
$$

- **原始转写:** `-1f(x)g(x)`
- **英文上下文:** -1f(x)g(x) dx. Therefore, given a function
- **转写说明:** clean mathematical typography

### F15. mathematical-expression · PDF p.208 · `high`

$$
C^{\omega} [-1, 1]
$$

- **原始转写:** `Cω[-1, 1]`
- **英文上下文:** The class Cω[-1, 1] of analytic functions.
- **转写说明:** clean mathematical typography

### F16. mathematical-expression · PDF p.208 · `medium`

$$
f \mapsto \langle f, g\rangle
$$

- **原始转写:** `f ↦⟨f, g⟩`
- **英文上下文:** class can be paired together by the inner product linear functionals. These are tional on L2[-1, 1], which turns out to be continuous.
- **转写说明:** fragment, residual prose, or long multi-line expression

### F17. mathematical-expression · PDF p.208 · `high`

$$
g \in L^{2}[-1, 1]
$$

- **原始转写:** `g ∈L2[-1, 1]`
- **英文上下文:** L2[-1, 1], there is a unique function g ∈L2[-1, 1] such
- **转写说明:** clean mathematical typography

### F18. equation-or-identity · PDF p.208 · `high`

$$
\phi (f ) = \langle f, g\rangle
$$

- **原始转写:** `φ(f) = ⟨f, g⟩`
- **英文上下文:** that φ(f) = ⟨f, g⟩for every f. This is a special case of
- **转写说明:** clean mathematical typography

### F19. mathematical-expression · PDF p.209 · `high`

$$
C^{0}[-1, 1]^{\ast}
$$

- **原始转写:** `C0[-1, 1]∗`
- **英文上下文:** The class C0[-1, 1]∗of finite Borel measures.
- **转写说明:** clean mathematical typography

### F20. definition · PDF p.209 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
f \mapsto ⟨\mu , f⟩=
```

- **原始转写:** `f ↦⟨μ, f⟩=`
- **英文上下文:** linear functional on C0[-1, 1] defined by f ↦⟨μ, f⟩=
- **转写说明:** expression appears truncated

### F21. mathematical-expression · PDF p.209 · `high`

$$
f (x)_{- 1}
$$

- **原始转写:** `-1f (x)`
- **英文上下文:** -1f (x) dμ. Another of the Riesz representation theo-
- **转写说明:** clean mathematical typography

### F22. equation-or-identity · PDF p.209 · `high`

$$
\langle f^{\\text{prime}}, g\rangle = f^{\\text{prime}}(x)g(x) dx
$$

- **原始转写:** `⟨f′, g⟩=f′(x)g(x) dx`
- **英文上下文:** integration by parts (recalling that test functions vanish at -1 and 1). We have -1 f(x)g′(x) dx = -⟨f, g′⟩.
- **转写说明:** clean mathematical typography

### F23. equation-or-identity · PDF p.209 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
= - f(x)g^{′}(x) dx = -⟨f, g^{′}⟩.
```

- **原始转写:** `= -f(x)g′(x) dx = -⟨f, g′⟩.`
- **英文上下文:** f′(x)g(x) dx -1 Note that if g is a test function, then so is g′. We can
- **转写说明:** clean mathematical typography

### F24. definition · PDF p.209 · `high`

$$
C^{0}[-1, 1].
$$

- **原始转写:** `C0[-1, 1].`
- **英文上下文:** C0[-1, 1] arises in this way, so one could in principle define a finite Borel measure to be a continuous linear Just as measures can be viewed as continuous linear functionals
- **转写说明:** clean mathematical typography

### F25. definition · PDF p.209 · `high`

$$
C\frac{\infty}{c}[-1, 1]^{\ast}
$$

- **原始转写:** `Cc∞[-1, 1]∗`
- **英文上下文:** C0[-1, 1] arises in this way, so one could in principle define a finite Borel measure to be a continuous linear Just as measures can be viewed as continuous linear functionals
- **转写说明:** clean mathematical typography

### F26. equation-or-identity · PDF p.209 · `high`

$$
\langle \mu ^{\\text{prime}}, g\rangle = -\langle \mu, g^{\\text{prime}}\rangle
$$

- **原始转写:** `⟨μ′, g⟩= -⟨μ, g′⟩`
- **英文上下文:** tions by defining ⟨μ′, g⟩= -⟨μ, g′⟩. This is the justifi-
- **转写说明:** clean mathematical typography

### F27. probability · PDF p.209 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
, g_{0}⟩= -⟨\delta _{0}, g^{′}⟩= -g^{′}(0).
```

- **原始转写:** `0, g⟩= -⟨δ0, g′⟩= -g′(0).`
- **英文上下文:** cation for the differentiation of the Dirac distribution: ⟨δ′ More formally, what we have done here is to compute the adjoint of the differentiation operation (as
- **转写说明:** clean mathematical typography

### F28. mathematical-expression · PDF p.209 · `high`

$$
g \in C^{\infty}
$$

- **原始转写:** `g ∈C∞`
- **英文上下文:** with any test function g ∈C∞
- **转写说明:** clean mathematical typography

### F29. mathematical-expression · PDF p.209 · `medium`

$$
g(0)
$$

- **原始转写:** `g(0)`
- **英文上下文:** any test function g, returns the evaluation g(0) of g at
- **转写说明:** fragment, residual prose, or long multi-line expression

### F30. equation-or-identity · PDF p.209 · `high`

$$
\langle \delta _{0}, g\rangle = g(0)
$$

- **原始转写:** `⟨δ0, g⟩= g(0)`
- **英文上下文:** zero: ⟨δ0, g⟩= g(0). Similarly, we have the derivative
- **转写说明:** clean mathematical typography

### F31. mathematical-expression · PDF p.209 · `high`

$$
g^{\\text{prime}}(0)
$$

- **原始转写:** `g′(0)`
- **英文上下文:** any test function g, returns the derivative g′(0) of g at
- **转写说明:** clean mathematical typography

### F32. mathematical-expression · PDF p.209 · `high`

$$
\langle -\delta ^{\\text{prime}}
$$

- **原始转写:** `⟨-δ′`
- **英文上下文:** 0, which, when paired with any test function g, returns the derivative g′(0) of g at 0, g⟩= g′(0). (The reason for the minus sign will be given later.) Since test functions have so many
- **转写说明:** clean mathematical typography

### F33. equation-or-identity · PDF p.209 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
, g_{0}⟩= g^{′}(0)
```

- **原始转写:** `0, g⟩= g′(0)`
- **英文上下文:** 0, g⟩= g′(0). (The reason for the minus sign
- **转写说明:** clean mathematical typography

### F34. transform · PDF p.209 · `high`

$$
\delta _{n \in \mathbb{Z} 0}(x -n)
$$

- **原始转写:** `n∈Zδ0(x -n)`
- **英文上下文:** n∈Zδ0(x -n) is its own Fourier transform (this
- **转写说明:** clean mathematical typography

### F35. mathematical-expression · PDF p.209 · `high`

$$
C^{\omega} [-1, 1]^{\ast}
$$

- **原始转写:** `Cω[-1, 1]∗`
- **英文上下文:** The class Cω[-1, 1]∗of hyperfunctions.
- **转写说明:** clean mathematical typography

### F36. mathematical-expression · PDF p.209 · `high`

$$
g \in C^{\omega} [-1, 1]
$$

- **原始转写:** `g ∈Cω[-1, 1]`
- **英文上下文:** g ∈Cω[-1, 1] rather than against test functions g ∈
- **转写说明:** clean mathematical typography

### F37. mathematical-expression · PDF p.209 · `high`

$$
C^{\infty} [-1, 1]
$$

- **原始转写:** `C∞[-1, 1]`
- **英文上下文:** C∞[-1, 1]. However, as the class of analytic functions
- **转写说明:** clean mathematical typography

### F38. probability · PDF p.209 · `high`

$$
f^{\\text{prime}} = g
$$

- **原始转写:** `f′= g`
- **英文上下文:** f′= g in the sense of distributions, then f′= g will
- **转写说明:** clean mathematical typography

### F39. probability · PDF p.209 · `high`

$$
\langle f_{n}, g\rangle \to \langle \mu, g\rangle
$$

- **原始转写:** `⟨fn, g⟩→⟨μ, g⟩`
- **英文上下文:** converge weakly to a distribution μ if ⟨fn, g⟩→⟨μ, g⟩
- **转写说明:** clean mathematical typography

### F40. equation-or-identity · PDF p.210 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
\varphi _{- 1} =
```

- **原始转写:** `-1ϕ =`
- **英文上下文:** -1ϕ = 1, then the test func-
- **转写说明:** expression appears truncated

### F41. equation-or-identity · PDF p.210 · `high`

$$
f_{n}(x) = n\varphi (nx)
$$

- **原始转写:** `fn(x) = nϕ(nx)`
- **英文上下文:** tions fn(x) = nϕ(nx) can be shown to converge
- **转写说明:** clean mathematical typography

### F42. probability · PDF p.210 · `high`

$$
(x)_{n} = n^{2}\varphi ^{\\text{prime}}(nx)
$$

- **原始转写:** `n(x) = n2ϕ′(nx)`
- **英文上下文:** tions fn(x) = nϕ(nx) can be shown to converge weakly to the Dirac delta distribution δ0, while the functions f′ Suppose you take a cube, draw points at the centers of
- **转写说明:** clean mathematical typography

### F43. equation-or-identity · PDF p.210 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
g_{n}(x) =
```

- **原始转写:** `gn(x) =`
- **英文上下文:** the functions gn(x) = cos(nx)ϕ(x) converge weakly
- **转写说明:** expression appears truncated


## 定理、命题与理论陈述

### T1. 定理 · PDF p.207-210 · `medium`

**中文导读：** 这是“广义函数”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Another of the Riesz representation theorems says that every continuous linear functional on C 0 [- 1, 1] arises in this way, so one could in principle define a finite Borel measure to be a continuous linear functional on C 0 [- 1, 1].

### T2. 公式性陈述 · PDF p.207-210 · `medium`

**中文导读：** 这是“广义函数”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> We can therefore generalize this formula to arbitrary distributions by defining ⟨ μ ′, g ⟩= -⟨ μ, g ′ ⟩.

### T3. 公式性陈述 · PDF p.207-210 · `medium`

**中文导读：** 这是“广义函数”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> For instance, the Fourier transform of the Dirac delta δ 0 is the constant function 1, and vice versa (this is essentially the Fourier inversion formula), while the distribution n ∈ Z δ 0 (x - n) is its own Fourier transform (this is essentially the Poisson summation formula).

### T4. 引理 · PDF p.207-210 · `medium`

**中文导读：** 这是“广义函数”条目中的引理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> On the other hand, the functions g n (x) = cos (nx)ϕ(x) converge weakly to zero (this is a variant of the Riemann-Lebesgue lemma).

### T5. 定理 · PDF p.207-210 · `high`

**中文导读：** 这是“广义函数”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> One advantage of working with distributions instead of smoother functions is that one often has some compactness in the space of distributions under weak limits (e.g., by the Banach-Alaoglu theorem).


## 数学概念清单

- **Terence Tao — Terence Tao** · PDF p.207
- **domain — domain** · PDF p.207
- **range — range** · PDF p.207
- **evaluation — evaluation** · PDF p.207
- **pushes forward — pushes forward** · PDF p.207
- **pulls back — pulls back** · PDF p.207
- **measure — measure** · PDF p.208
- **分布 — distribution** · PDF p.208
- **广义函数 — Distributions** · PDF p.208
- **generalized 函数 — generalized functions** · PDF p.208
- **对偶性 — duality** · PDF p.208
- **线性 functional — linear functional** · PDF p.208
- **self-dual — self-dual** · PDF p.208
- **dual 空间 — dual space** · PDF p.208
- **连续 — continuous** · PDF p.208
- **inner product — inner product** · PDF p.208
- **Riesz 表示定理 — Riesz representation theorems** · PDF p.208
- **Dirac 分布 — Dirac distribution** · PDF p.209
- **extend — extend** · PDF p.209
- **weak limit — weak limit** · PDF p.209
- **converge weakly — converge weakly** · PDF p.209
- **Riemann-Lebesgue — Riemann-Lebesgue** · PDF p.210
- **lemma — lemma** · PDF p.210
- **dual — dual** · PDF p.210
- **adjacent — adjacent** · PDF p.210
- **基本解 — fundamental solution** · PDF p.210
- **weak derivative — weak derivative** · PDF p.210
- **generalized 解 — generalized solutions** · PDF p.210
- **经典 — classical** · PDF p.210

## 展开的原书交叉引用

### R1. 测度 (III.55)

- **对应英文:** Measures
- **图谱节点:** `concept-measures`
- **出现次数:** 2
- **证据 PDF 页:** 208, 209
> 原文在 PDF 第 208 页显式引用“测度（III.55）”。
> 原文在 PDF 第 209 页显式引用“测度（III.55）”。

### R2. Functions (I.2 §2.2)

- **对应英文:** Functions
- **图谱节点:** `section-core-axiom-2-2-functions-2e3888a`
- **出现次数:** 1
- **证据 PDF 页:** 207
> 原文在 PDF 第 207 页显式引用“Functions（I.2 §2.2）”。

### R3. Relations (I.2 §2.3)

- **对应英文:** Relations
- **图谱节点:** `section-core-axiom-2-3-relations-a58f68b`
- **出现次数:** 1
- **证据 PDF 页:** 208
> 原文在 PDF 第 208 页显式引用“Relations（I.2 §2.3）”。

### R4. 函数空间 (III.29)

- **对应英文:** Function Spaces
- **图谱节点:** `concept-function-spaces`
- **出现次数:** 1
- **证据 PDF 页:** 208
> 原文在 PDF 第 208 页显式引用“函数空间（III.29）”。

### R5. 拓扑空间 (III.90)

- **对应英文:** Topological Spaces
- **图谱节点:** `concept-topological-spaces`
- **出现次数:** 1
- **证据 PDF 页:** 208
> 原文在 PDF 第 208 页显式引用“拓扑空间（III.90）”。

### R6. From Varieties to Rings to Schemes (IV.5 §3)

- **对应英文:** From Varieties to Rings to Schemes
- **图谱节点:** `section-field-arithmetic-geometry-3-from-varieties-to-rings-to-schemes-b75024c`
- **出现次数:** 1
- **证据 PDF 页:** 207
> 原文在 PDF 第 207 页显式引用“From Varieties to Rings to Schemes（IV.5 §3）”。

### R7. Vector Bundles and Characteristic Classes (IV.6 §5)

- **对应英文:** Vector Bundles and Characteristic Classes
- **图谱节点:** `section-field-algebraic-topology-5-vector-bundles-and-characteristic-classes-fb52129`
- **出现次数:** 1
- **证据 PDF 页:** 207
> 原文在 PDF 第 207 页显式引用“Vector Bundles and Characteristic Classes（IV.6 §5）”。


## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
