---
id: section-field-harmonic-analysis-3-some-general-themes-in-harmonic-analysis-decompo-7bec84f
lang: cn
name: 调和分析的一些一般主题：分解、振荡与几何
name_other: 'Some General Themes in Harmonic Analysis: Decomposition, Oscillation, and Geometry'
name_cn: 调和分析的一些一般主题：分解、振荡与几何
name_en: 'Some General Themes in Harmonic Analysis: Decomposition, Oscillation, and Geometry'
kind: section
kind_label: 原文章节
branch: analysis
branch_name: 分析
summary: 本节围绕“调和分析的一些一般主题：分解、振荡与几何”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“调和分析”以及分析知识体系中的位置。
summary_cn: 本节围绕“调和分析的一些一般主题：分解、振荡与几何”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“调和分析”以及分析知识体系中的位置。
summary_en: 'Within “Harmonic Analysis,” this section develops the topic''s definitions, questions, examples, and conceptual
  relationships for “Some General Themes in Harmonic Analysis: Decomposition, Oscillation, and Geometry.” It is indexed as
  part of Analysis and connected to the source hierarchy and every explicit cross-reference detected in the book.'
intuition: ''
objects:
- Hausdorff-Young inequality
- dual exponent
- real interpolation
- oscilla
- tion
- stationary 相的原理
- orthogonal
- Vitali covering lemma
- Singular Integrals与Differentiability
- 函数的性质
- 调和分析上的Lectures
- functional 方程
- Hardy-Littlewood maximal inequality
- maximal 函数
- partial
- derivatives
- inte
- gral 方程
- 常微分方程
- Lebesgue 微分定理
- 调和分析
key_ideas: []
questions:
- 极限是否存在？
- 误差能否被控制？
- 函数或算子的谱揭示什么？
section: IV.11 §3
book_page: 453
book_page_end: 455
pdf_page: 476
pdf_page_end: 478
author: Terence Tao
status: null
status_cn: null
status_en: null
level: 3
value: 2.45
color: '#fb7185'
keywords:
- 调和分析的一些一般主题：分解、振荡与几何
- 'Some General Themes in Harmonic Analysis: Decomposition, Oscillation, and Geometry'
- IV.11 §3
- 调和分析
- Harmonic Analysis
- Hausdorff-Young inequality
- dual exponent
- real interpolation
- oscilla
- tion
- stationary 相的原理
- orthogonal
- Vitali covering lemma
- Singular Integrals与Differentiability
- 函数的性质
- 调和分析上的Lectures
- functional 方程
- Hardy-Littlewood maximal inequality
- maximal 函数
- partial
- derivatives
- inte
- gral 方程
- 常微分方程
- Lebesgue 微分定理
source_synopsis_en: ''
outline: []
parent: field-harmonic-analysis
parent_article: field-harmonic-analysis
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: 1896a5ec7bd5b562866dc31b00e0028b906dbad9a0c068af28904420348d24f3
source_character_count: 10586
content_path: cn/analysis/section-field-harmonic-analysis-3-some-general-themes-in-harmonic-analysis-decompo-7bec84f.md
relations:
- target: field-harmonic-analysis
  type: belongs_to
  label: 归属
  note: “调和分析的一些一般主题：分解、振荡与几何”是“调和分析”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: concept-hilbert-spaces
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“调和分析的一些一般主题：分解、振荡与几何”显式引用“希尔伯特空间（III.37）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 477
  count: 1
  evidence_en:
  - e i nx are all orthogonal to each other with respect to the inner product [III.37] 2 π
math_content_version: 0.5.0
source_catalog_id: section-field-harmonic-analysis-3-some-general-themes-in-harmonic-analysis-decompo-7bec84f
definition_count: 1
theory_statement_count: 12
formula_count: 43
concept_marker_count: 21
expanded_reference_count: 1
formula_confidence:
  high: 35
  low: 4
  medium: 4
---

# 调和分析的一些一般主题：分解、振荡与几何

> English: **Some General Themes in Harmonic Analysis: Decomposition, Oscillation, and Geometry**

## 概览

本节围绕“调和分析的一些一般主题：分解、振荡与几何”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“调和分析”以及分析知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**分析**
- 原书位置：**IV.11 §3**
- 书中页码：**453**
- PDF 页码：**476**
- 作者：**Terence Tao**
- 所属文章：**调和分析** / Harmonic Analysis

## 核心问题

- 极限是否存在？
- 误差能否被控制？
- 函数或算子的谱揭示什么？

## 直接联系

- **归属** → **调和分析**：“调和分析的一些一般主题：分解、振荡与几何”是“调和分析”之下的原文章节节点。
- **书内交叉引用** → **希尔伯特空间**：原书在“调和分析的一些一般主题：分解、振荡与几何”中显式指向“希尔伯特空间”（聚合 1 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# Some General Themes in Harmonic Analysis: Decomposition, Oscillation, and Geometry：完整数学理论卡

> English: **Some General Themes in Harmonic Analysis: Decomposition, Oscillation, and Geometry**

## 来源与覆盖

- **原书位置:** IV.11 §3
- **数学分支:** analysis
- **定义陈述:** 1
- **理论陈述:** 12
- **公式:** 43
- **概念标记:** 21
- **显式引用:** 1

## 严谨定义与定义性陈述

### D1. orthogonal

- **英文术语:** orthogonal
- **证据位置:** PDF p.476-478; confidence `medium`

**中文结构化表述：** “orthogonal”的严格含义由下列英文陈述给出。

**原文严谨表述：**

> For instance, there is a more general and robust concept of “almost orthogonality,” which roughly speaking means that the inner products of a collection of functions are small but not necessarily 0.


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. equation-or-identity · PDF p.476 · `high`

$$
f(\xi )^ = f(x)e^{- 2 \pi i x\xi} dx.
$$

- **原始转写:** `f(ξ)^ =f(x)e-2πixξdx.`
- **英文上下文:** to be true. Decomposition, Oscillation, and Geometry R R|f(x)| dx.
- **转写说明:** clean mathematical typography

### F2. mathematical-expression · PDF p.476 · `high`

$$
|_{\mathbb{R}}f(x)| dx.
$$

- **原始转写:** `R|f(x)| dx.`
- **英文上下文:** f(ξ)^ = R
- **转写说明:** clean mathematical typography

### F3. mathematical-expression · PDF p.477 · `high`

$$
f \in L^{2}
$$

- **原始转写:** `f ∈L2`
- **英文上下文:** equal to ∥f∥L2 if f ∈L2. Therefore, if f belongs to L2
- **转写说明:** clean mathematical typography

### F4. mathematical-expression · PDF p.477 · `high`

$$
f \in L^{p}
$$

- **原始转写:** `f ∈Lp`
- **英文上下文:** directly. However, let us take a function f ∈Lpand
- **转写说明:** clean mathematical typography

### F5. equation-or-identity · PDF p.477 · `high`

$$
f(x) = (1 + |x|)^{- 3 / 4}
$$

- **原始转写:** `f(x) = (1 + |x|)-3/4`
- **英文上下文:** the function f(x) = (1 + |x|)-3/4tends to zero more
- **转写说明:** clean mathematical typography

### F6. transform · PDF p.477 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
f (n)^ =
```

- **原始转写:** `f (n)^ =`
- **英文上下文:** Fourier coefficient π f(x)e-inx 2π
- **转写说明:** expression appears truncated

### F7. mathematical-expression · PDF p.477 · `high`

$$
f(x)_{- \pi}e^{- i nx}
$$

- **原始转写:** `-πf(x)e-inx`
- **英文上下文:** π f (n)^ = -πe-inx = 0 and the com-
- **转写说明:** clean mathematical typography

### F8. mathematical-expression · PDF p.477 · `high`

$$
(1 + |x|)^{- 9 / 8}
$$

- **原始转写:** `(1 + |x|)-9/8`
- **英文上下文:** function (1 + |x|)-9/8which decays quickly enough to
- **转写说明:** clean mathematical typography

### F9. mathematical-expression · PDF p.477 · `high`

$$
L^{3 / 2}
$$

- **原始转写:** `L3/2`
- **英文上下文:** have a finite integral, so f does belong to L3/2. Similar
- **转写说明:** clean mathematical typography

### F10. mathematical-expression · PDF p.477 · `high`

$$
|f|^{p}
$$

- **原始转写:** `|f|p`
- **英文上下文:** slowly enough for the integral of |f|pto be finite but
- **转写说明:** clean mathematical typography

### F11. mathematical-expression · PDF p.477 · `high`

$$
|f |^{2}
$$

- **原始转写:** `|f |2`
- **英文上下文:** not slowly enough for the integral of |f |2to be finite.
- **转写说明:** clean mathematical typography

### F12. definition · PDF p.477 · `high`

$$
f_{1}(x)
$$

- **原始转写:** `f1(x)`
- **英文上下文:** is, we can choose some threshold λ and define f1(x) to
- **转写说明:** clean mathematical typography

### F13. definition · PDF p.477 · `high`

$$
|f(x)| < \lambda
$$

- **原始转写:** `|f(x)| < λ`
- **英文上下文:** be f (x) when |f(x)| < λ and 0 otherwise, and define
- **转写说明:** clean mathematical typography

### F14. definition · PDF p.477 · `high`

$$
f(x) when |f(x)| \ge \lambda
$$

- **原始转写:** `f(x) when |f(x)| ⩾λ`
- **英文上下文:** is, we can choose some threshold λ and define f1(x) to be f (x) when |f(x)| < λ and 0 otherwise, and define Then f1 + f2 = f, and f1 and f2 are the “small part” and “large part” of f, respectively.
- **转写说明:** clean mathematical typography

### F15. definition · PDF p.477 · `high`

$$
f_{2}(x)
$$

- **原始转写:** `f2(x)`
- **英文上下文:** is, we can choose some threshold λ and define f1(x) to be f (x) when |f(x)| < λ and 0 otherwise, and define Then f1 + f2 = f, and f1 and f2 are the “small part” and “large part” of f, respectively.
- **转写说明:** clean mathematical typography

### F16. equation-or-identity · PDF p.477 · `high`

$$
f_{1} + f_{2} = f
$$

- **原始转写:** `f1 + f2 = f`
- **英文上下文:** Then f1 + f2 = f, and f1 and f2 are the “small part”
- **转写说明:** clean mathematical typography

### F17. inequality · PDF p.477 · `high`

$$
|f_{1}(x)| < \lambda
$$

- **原始转写:** `|f1(x)| < λ`
- **英文上下文:** Because |f1(x)| < λ for every x, we find that
- **转写说明:** clean mathematical typography

### F18. inequality · PDF p.477 · `high`

$$
Therefore,|f_{1}(x)| f_{1}^{2}= |f_{1}(x)|^{2 - p} |f_{1}(x)|^{p} < \lambda ^{2 - p} |f_{1}(x)|^{p}.
$$

- **原始转写:** `Therefore,|f1(x)| f21= |f1(x)|2-p|f1(x)|p< λ2-p|f1(x)|p.`
- **英文上下文:** and “large part” of f, respectively. Because |f1(x)| < λ for every x, we find that Similarly, because |f2(x)| ⩾λ whenever f2(x) ̸= 0, we have the inequality |f2(x)| ⩽|f2(x)|p/λp-1for every
- **转写说明:** clean mathematical typography

### F19. inequality · PDF p.477 · `high`

$$
L^{2} \text{and} ∥f_{1}∥_{L 2} \le \lambda ^{2 - p} ∥f_{1}∥_{L p}.
$$

- **原始转写:** `L2and ∥f1∥L2 ⩽λ2-p∥f1∥Lp.`
- **英文上下文:** and “large part” of f, respectively. Because |f1(x)| < λ for every x, we find that Similarly, because |f2(x)| ⩾λ whenever f2(x) ̸= 0, we have the inequality |f2(x)| ⩽|f2(x)|p/λp-1for every
- **转写说明:** clean mathematical typography

### F20. transform · PDF p.477 · `high`

$$
c_{n =- N n}e^{i nx}
$$

- **原始转写:** `n=-Ncneinx`
- **英文上下文:** rem in Fourier analysis implies, among other things, N that a trigonometric polynomial L2-norm of
- **转写说明:** clean mathematical typography

### F21. equation-or-identity · PDF p.477 · `low`

$$
f_{2}(x) \ne
$$

- **原始转写:** `f2(x) ̸=`
- **英文上下文:** Similarly, because |f2(x)| ⩾λ whenever f2(x) ̸= 0, we
- **转写说明:** expression appears truncated

### F22. inequality · PDF p.477 · `high`

$$
|f_{2}(x)| \ge \lambda
$$

- **原始转写:** `|f2(x)| ⩾λ`
- **英文上下文:** Similarly, because |f2(x)| ⩾λ whenever f2(x) ̸= 0, we
- **转写说明:** clean mathematical typography

### F23. inequality · PDF p.477 · `high`

$$
|f_{2}(x)| \le |f_{2}(x)|^{p}/\lambda ^{p - 1}
$$

- **原始转写:** `|f2(x)| ⩽|f2(x)|p/λp-1`
- **英文上下文:** Therefore, f1 belongs to L2and ∥f1∥L2 ⩽λ2-p∥f1∥Lp. Similarly, because |f2(x)| ⩾λ whenever f2(x) ̸= 0, we x, which tells us that f2 belongs to L1and that ∥f2∥L1 ⩽ ∥f2∥Lp/λp-1.
- **转写说明:** clean mathematical typography

### F24. mathematical-expression · PDF p.477 · `medium`

$$
2 1/2
$$

- **原始转写:** `21/2`
- **英文上下文:** 21/2
- **转写说明:** fragment, residual prose, or long multi-line expression

### F25. mathematical-expression · PDF p.477 · `high`

$$
|c_{n}|^{2}
$$

- **原始转写:** `|cn|2`
- **英文上下文:** \sum cneinx. =
- **转写说明:** clean mathematical typography

### F26. inequality · PDF p.477 · `high`

$$
∥f_{2}∥_{L 1} \le
$$

- **原始转写:** `∥f2∥L1 ⩽`
- **英文上下文:** x, which tells us that f2 belongs to L1and that ∥f2∥L1 ⩽
- **转写说明:** clean mathematical typography

### F27. inequality · PDF p.477 · `high`

$$
∥f_{2}∥_{L p} /\lambda ^{p - 1}.
$$

- **原始转写:** `∥f2∥Lp/λp-1.`
- **英文上下文:** have the inequality |f2(x)| ⩽|f2(x)|p/λp-1for every x, which tells us that f2 belongs to L1and that ∥f2∥L1 ⩽ From our knowledge about the L2-norm of f1 and the L1-norm of f2 we can obtain upper bounds for
- **转写说明:** clean mathematical typography

### F28. equation-or-identity · PDF p.477 · `high`

$$
n=-N
$$

- **原始转写:** `n=-N`
- **英文上下文:** = 2π n=-N This bound (which can also be proved by direct calcu-
- **转写说明:** clean mathematical typography

### F29. inequality · PDF p.477 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
|_{n =- N}c_{n}|
```

- **原始转写:** `n=-N|cn|`
- **英文上下文:** N lation) is smaller than the upper bound of that would be obtained if we simply applied the triangle inequality to the functions cneinx. This identity can
- **转写说明:** clean mathematical typography

### F30. mathematical-expression · PDF p.477 · `medium`

$$
p/(p -1).
$$

- **原始转写:** `p/(p -1).`
- **英文上下文:** dual exponent of p, which is the number p/(p -1).
- **转写说明:** fragment, residual prose, or long multi-line expression

### F31. mathematical-expression · PDF p.477 · `medium`

$$
f(x)g(x) dx.
$$

- **原始转写:** `f(x)g(x) dx.`
- **英文上下文:** inner product [III.37] 2π ⟨f, g⟩=
- **转写说明:** fragment, residual prose, or long multi-line expression

### F32. equation-or-identity · PDF p.477 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
⟨f, g⟩=
```

- **原始转写:** `⟨f, g⟩=`
- **英文上下文:** 2π f(x)g(x) dx. This concept of orthogonality has been generalized in
- **转写说明:** expression appears truncated

### F33. inequality · PDF p.477 · `high`

$$
∥f^∥_{L p} \\text{prime} \le C_{p}∥f∥_{L p}.
$$

- **原始转写:** `∥f^∥Lp′⩽Cp∥f∥Lp.`
- **英文上下文:** dual exponent of p, which is the number p/(p -1). Then there is a constant Cp such that, for every func- The particular decomposition method we have used to obtain this result is formally known as the method of
- **转写说明:** clean mathematical typography

### F34. mathematical-expression · PDF p.477 · `high`

$$
p^{1 / 2 p} /(p^{\\text{prime}})^{1 / 2 p \\text{prime} }
$$

- **原始转写:** `p1/2p/(p′)1/2p′`
- **英文上下文:** value of Cp, which turns out to be p1/2p/(p′)1/2p′, but
- **转写说明:** clean mathematical typography

### F35. inequality · PDF p.478 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
\ge _{j = 1}5^{- n} vol
```

- **原始转写:** `j=1⩾5-nvol`
- **英文上下文:**. ume 29. Providence, RI: American Mathematical Society. j=1 (The constant 5-ncan be improved, but this will not
- **转写说明:** clean mathematical typography

### F36. equation-or-identity · PDF p.478 · `high`

$$
j=1
$$

- **原始转写:** `j=1`
- **英文上下文:** Bj j=1 (The constant 5-ncan be improved, but this will not IV.12
- **转写说明:** clean mathematical typography

### F37. mathematical-expression · PDF p.478 · `high`

$$
f \in L^{1}(\mathbb{R}^{n})
$$

- **原始转写:** `f ∈L1(Rn)`
- **英文上下文:** briefly describe. Given any function f ∈L1(Rn), any
- **转写说明:** clean mathematical typography

### F38. mathematical-expression · PDF p.478 · `high`

$$
x \in \mathbb{R}^{n}
$$

- **原始转写:** `x ∈Rn`
- **英文上下文:** x ∈Rn, and any r > 0, we can calculate the average
- **转写说明:** clean mathematical typography

### F39. equation-or-identity · PDF p.478 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
x^{2} + y^{2} =
```

- **原始转写:** `x2+ y2=`
- **英文上下文:** tions (such as x2+ y2= 1, for example) are to num-
- **转写说明:** expression appears truncated

### F40. inequality · PDF p.478 · `high`

$$
F(x) > \lambda
$$

- **原始转写:** `F(x) > λ`
- **英文上下文:** of all x such that F(x) > λ. The Hardy-Littlewood max-
- **转写说明:** clean mathematical typography

### F41. inequality · PDF p.478 · `high`

$$
5^{n}∥f ∥_{L 1} /\lambda.^{2}
$$

- **原始转写:** `5n∥f ∥L1/λ.2`
- **英文上下文:** Other important kinds of functional equations are inteimal inequality asserts that the volume of Xλ is at most gral equations, which involve various integrals of the unknown functions, and ordinary differential equations
- **转写说明:** clean mathematical typography

### F42. definition · PDF p.478 · `medium`

$$
f(y) dy
$$

- **原始转写:** `f(y) dy`
- **英文上下文:** faces in trying to describe the subject of PDEs starts with its very definition. Is it a unified area of mathematics, devoted to the study of a clearly defined set vol(B(x, r))
- **转写说明:** fragment, residual prose, or long multi-line expression

### F43. definition · PDF p.478 · `high`

$$
(B(x, r))_{B(x,r)}
$$

- **原始转写:** `(B(x, r))B(x,r)`
- **英文上下文:** f(y) dy matics, devoted to the study of a clearly defined set of objects (in the way that algebraic geometry studies of f over the Euclidean balls about x tend to f (x)
- **转写说明:** clean mathematical typography


## 定理、命题与理论陈述

### T1. 公式性陈述 · PDF p.476-478 · `medium`

**中文导读：** 这是“Some General Themes in Harmonic Analysis: Decomposition, Oscillation, and Geometry”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> To give a simple example of the method of decomposition, let us consider the Fourier transform f(ξ) ˆ of a function f : R → C, defined (for suitably nice functions f) by the formula f(x) e - 2 π i xξ d x. f(ξ) ˆ = R What we can say about the size of f ˆ, as measured by suitable norms, if we are given information about the size of f, as measured by other norms?

### T2. 定理 · PDF p.476-478 · `high`

**中文导读：** 这是“Some General Themes in Harmonic Analysis: Decomposition, Oscillation, and Geometry”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Secondly, the Plancherel theorem, a very basic fact of Fourier analysis, tells us that ∥ f ˆ ∥ L 2 is equal to ∥ f ∥ L 2 if f ∈ L 2.

### T3. 理论陈述 · PDF p.476-478 · `medium`

**中文导读：** 这是“Some General Themes in Harmonic Analysis: Decomposition, Oscillation, and Geometry”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Generalizations of this phenomenon include the so-called principle of stationary phase, which among other things allows one to obtain precise control on the Airy function Ai (x) discussed earlier.

### T4. 理论陈述 · PDF p.476-478 · `medium`

**中文导读：** 这是“Some General Themes in Harmonic Analysis: Decomposition, Oscillation, and Geometry”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> It also yields the Heisenberg uncertainty principle, which relates the decay and smoothness of a function to the decay and smoothness of its Fourier transform.

### T5. 理论陈述 · PDF p.476-478 · `medium`

**中文导读：** 这是“Some General Themes in Harmonic Analysis: Decomposition, Oscillation, and Geometry”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> A somewhat different manifestation of oscillation lies in the principle that if one has a sequence of functions that oscillate in different ways, then their sum should be significantly smaller than the bound that follows from the triangle inequality.

### T6. 定理 · PDF p.476-478 · `high`

**中文导读：** 这是“Some General Themes in Harmonic Analysis: Decomposition, Oscillation, and Geometry”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> For instance, the Plancherel theorem in Fourier analysis implies, among other things, N n =- N c n e i nx has an that a trigonometric polynomial L 2 -norm of 2 π 2 1 / 2 1 / 2 N N ∑ ∑ c n e i nx | c n | 2. = 2 π n =- N n =- N This bound (which can also be proved by direct calcu- N lation) is smaller than the upper bound of n =- N | c n | that would be obtained if we simply applied the triangle inequality to the functions c n e i nx.

### T7. 定理 · PDF p.476-478 · `high`

**中文导读：** 这是“Some General Themes in Harmonic Analysis: Decomposition, Oscillation, and Geometry”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> This identity can be viewed as a special case of the Pythagorean theorem, together with the observation that the harmonics e i nx are all orthogonal to each other with respect to the inner product [III.37] 2 π f(x)g(x) d x. ⟨ f, g ⟩= 2 π This concept of orthogonality has been generalized in a number of ways.

### T8. 引理 · PDF p.476-478 · `medium`

**中文导读：** 这是“Some General Themes in Harmonic Analysis: Decomposition, Oscillation, and Geometry”条目中的引理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> For instance, one useful such statement is the Vitali covering lemma, which asserts that, given any collection B 1,..., B k of balls in Euclidean space R n, there will be a subcollection B i 1,..., B i m of balls that are disjoint, but that nevertheless contain a significant fraction of the volume covered by the original balls.

### T9. 引理 · PDF p.476-478 · `medium`

**中文导读：** 这是“Some General Themes in Harmonic Analysis: Decomposition, Oscillation, and Geometry”条目中的引理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> One consequence of the Vitali covering lemma is the Hardy-Littlewood maximal inequality, which we will briefly describe.

### T10. 理论陈述 · PDF p.476-478 · `medium`

**中文导读：** 这是“Some General Themes in Harmonic Analysis: Decomposition, Oscillation, and Geometry”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> The Hardy-Littlewood maximal inequality asserts that the volume of X λ is at most 5 n ∥ f ∥ L 1 /λ.

### T11. 引理 · PDF p.476-478 · `medium`

**中文导读：** 这是“Some General Themes in Harmonic Analysis: Decomposition, Oscillation, and Geometry”条目中的引理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> To this collection of balls one can then apply the Vitali covering lemma, and the result follows.

### T12. 定理 · PDF p.476-478 · `high`

**中文导读：** 这是“Some General Themes in Harmonic Analysis: Decomposition, Oscillation, and Geometry”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> The Hardy-Littlewood maximal inequality is a quantitative result, but it has as a qualitative consequence the Lebesgue differentiation theorem, which asserts the following.


## 数学概念清单

- **Hausdorff-Young inequality — Hausdorff-Young inequality** · PDF p.477
- **dual exponent — dual exponent** · PDF p.477
- **real interpolation — real interpolation** · PDF p.477
- **oscilla — oscilla-** · PDF p.477
- **tion — tion** · PDF p.477
- **stationary 相的原理 — principle of stationary phase** · PDF p.477
- **orthogonal — orthogonal** · PDF p.477
- **Vitali covering lemma — Vitali covering lemma** · PDF p.478
- **Singular Integrals与Differentiability — Singular Integrals and Differentiability** · PDF p.478
- **函数的性质 — Properties of Functions** · PDF p.478
- **调和分析上的Lectures — Lectures on Harmonic Analysis** · PDF p.478
- **functional 方程 — functional equations** · PDF p.478
- **Hardy-Littlewood maximal inequality — Hardy-Littlewood maximal inequality** · PDF p.478
- **maximal 函数 — maximal function** · PDF p.478
- **partial — partial** · PDF p.478
- **derivatives — derivatives** · PDF p.478
- **inte — inte-** · PDF p.478
- **gral 方程 — gral equations** · PDF p.478
- **常微分方程 — ordinary differential equations** · PDF p.478
- **Lebesgue 微分定理 — Lebesgue differentiation theorem** · PDF p.478
- **调和分析 — Harmonic Analysis** · PDF p.478

## 展开的原书交叉引用

### R1. 希尔伯特空间 (III.37)

- **对应英文:** Hilbert Spaces
- **图谱节点:** `concept-hilbert-spaces`
- **出现次数:** 1
- **证据 PDF 页:** 477
> 原文在 PDF 第 477 页显式引用“希尔伯特空间（III.37）”。


## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
