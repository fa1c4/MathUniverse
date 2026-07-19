---
id: concept-quantum-computation
lang: cn
name: 量子计算
name_other: Quantum Computation
name_cn: 量子计算
name_en: Quantum Computation
kind: concept
kind_label: 数学概念
branch: computation
branch_name: 计算、算法与数值
summary: 利用叠加、纠缠和量子测量设计计算模型与算法。
summary_cn: 利用叠加、纠缠和量子测量设计计算模型与算法。
summary_en: Quantum Computation is presented as a central concept associated with Computation, Algorithms & Numerics. The
  knowledge card records its mathematical role, motivating questions, representative structure, and links to neighboring topics.
intuition: ''
objects:
- 概率 com
- putation
- prob
- ability amplitudes
- quan
- tum
- knowledge
- really 是
- cancelation
key_ideas: []
questions:
- 问题是否可计算？
- 算法需要多少时间和空间？
section: III.74
book_page: 269
book_page_end: 272
pdf_page: 292
pdf_page_end: 295
author: null
status: null
status_cn: null
status_en: null
level: 2
value: 3.2
color: '#8b5cf6'
keywords:
- 量子计算
- Quantum Computation
- III.74
- 计算、算法与数值
- Computation, Algorithms & Numerics
- 概率 com
- putation
- prob
- ability amplitudes
- quan
- tum
- knowledge
- really 是
- cancelation
source_synopsis_en: Quantum Computation is presented as a central concept associated with Computation, Algorithms & Numerics.
  The knowledge card records its mathematical role, motivating questions, representative structure, and links to neighboring
  topics.
outline: []
parent: null
parent_article: null
content_status: deep-source-theory-card
translation_quality: curated
source_kind: null
source_sha256: 4b2ac672bf094ea932dc0aa911850f3436b5fb0537823ecb4a29ee1e85e137d6
source_character_count: null
content_path: cn/computation/concept-quantum-computation.md
relations:
- target: branch-computation
  type: belongs_to
  label: 归属
  note: 量子计算在本图中主要归入计算、算法与数值。
  directed: true
  weight: 0.55
  hidden: true
  layer: curated
- target: field-computational-complexity
  type: extends
  label: 扩展
  note: 量子计算改变复杂性分析中的可用计算资源。
  directed: true
  weight: 1.0
  hidden: false
  layer: curated
- target: field-computational-complexity
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“量子计算”显式引用“计算复杂性（IV.20）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 292
  count: 1
  evidence_en:
  - to you, then you are strongly advised to read the first few sections of computational complexity [IV.20] before continuing
    with this article.
- target: section-field-computational-number-theory-3-factoring-composite-numbers-44cf453
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“量子计算”显式引用“Factoring Composite Numbers（IV.3 §3）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 294
  count: 1
  evidence_en:
  - raphy [VII.7 §5] and computational number theory [IV.3 §3] for further discussion of these problems.) Can a machine be
    built that would actually be able
- target: concept-fft
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“量子计算”显式引用“快速傅里叶变换（III.26）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 294
  count: 1
  evidence_en:
  - Shor’s use of a quantum computer to calculate fast fourier transforms [III.26] extremely rapidly. The fast Fourier transform
    has a symmetry that allows the
- target: concept-hilbert-spaces
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“量子计算”显式引用“希尔伯特空间（III.37）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 293
  count: 1
  evidence_en:
  - that tor in the hilbert space [III.37] ℓ 2 (Q n , C ) rather than a nonnegative unit vector in the banach space [III.62]
- target: concept-banach-spaces
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“量子计算”显式引用“赋范空间与巴拿赫空间（III.62）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 293
  count: 1
  evidence_en:
  - tor in the hilbert space [III.37] ℓ 2 (Q n , C ) rather than a nonnegative unit vector in the banach space [III.62] ℓ
    1 (Q n , R ) . The scalars λ σ are the probability ampli-
- target: concept-probability-distributions
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“量子计算”显式引用“概率分布（III.71）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 293
  count: 1
  evidence_en:
  - think of the state of the computer as a probability distribution [III.71] on Q n . This probability distribution will
    depend on the initial string, and therefore it can in
- target: section-field-computational-complexity-7-1-pseudorandomness-8959be0
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“量子计算”显式引用“Pseudorandomness（IV.20 §7.1）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 292
  count: 1
  evidence_en:
  - sons for believing that all algorithms that use randomness can in fact be “derandomized.” See [IV.20 §7.1] for details.)
- target: section-application-cryptography-5-public-key-cryptography-26fc6d1
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“量子计算”显式引用“Public-Key Cryptography（VII.7 §5）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 294
  count: 1
  evidence_en:
  - computer security. (See mathematics and cryptography [VII.7 §5] and computational number theory [IV.3 §3] for further
    discussion of these problems.)
- target: section-field-computational-complexity-4-reducibility-and-np-completeness-74c409b
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“量子计算”显式引用“Reducibility and NP-Completeness（IV.20 §4）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 295
  count: 1
  evidence_en:
  - '[IV.20 §4] problems? The majority opinion is that they cannot, and indeed the statement that they cannot is'
- target: section-concept-linear-operators-3-1-unitary-and-orthogonal-maps-aa387a3
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“量子计算”显式引用“Unitary and Orthogonal Maps（III.50 §3.1）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 293
  count: 1
  evidence_en:
  - that take unit vectors to unit vectors in a complex Hilbert space are the unitary maps [III.50 §3.1], and these are indeed
    what are used.
math_content_version: 0.5.0
source_catalog_id: concept-quantum-computation
definition_count: 10
theory_statement_count: 2
formula_count: 21
concept_marker_count: 9
expanded_reference_count: 10
formula_confidence:
  low: 5
  high: 14
  medium: 2
---

# 量子计算

> English: **Quantum Computation**

## 概览

利用叠加、纠缠和量子测量设计计算模型与算法。

## 知识地图坐标

- 类型：**数学概念**
- 分支：**计算、算法与数值**
- 原书位置：**III.74**
- 书中页码：**269**
- PDF 页码：**292**

## 核心问题

- 问题是否可计算？
- 算法需要多少时间和空间？

## 直接联系

- **归属** → **计算、算法与数值**：量子计算在本图中主要归入计算、算法与数值。
- **扩展** → **计算复杂性**：量子计算改变复杂性分析中的可用计算资源。
- **书内交叉引用** → **计算复杂性**：原书在“量子计算”中显式指向“计算复杂性”（聚合 1 次）。
- **书内交叉引用** → **合数分解**：原书在“量子计算”中显式指向“合数分解”（聚合 1 次）。
- **书内交叉引用** → **快速傅里叶变换**：原书在“量子计算”中显式指向“快速傅里叶变换”（聚合 1 次）。
- **书内交叉引用** → **希尔伯特空间**：原书在“量子计算”中显式指向“希尔伯特空间”（聚合 1 次）。
- **书内交叉引用** → **赋范空间与巴拿赫空间**：原书在“量子计算”中显式指向“赋范空间与巴拿赫空间”（聚合 1 次）。
- **书内交叉引用** → **概率分布**：原书在“量子计算”中显式指向“概率分布”（聚合 1 次）。
- **书内交叉引用** → **伪随机性**：原书在“量子计算”中显式指向“伪随机性”（聚合 1 次）。
- **书内交叉引用** → **公钥密码学**：原书在“量子计算”中显式指向“公钥密码学”（聚合 1 次）。
- **书内交叉引用** → **归约性与 NP 完全性**：原书在“量子计算”中显式指向“归约性与 NP 完全性”（聚合 1 次）。
- **书内交叉引用** → **酉映射与正交映射**：原书在“量子计算”中显式指向“酉映射与正交映射”（聚合 1 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# 量子计算：完整数学理论卡

> English: **Quantum Computation**

## 来源与覆盖

- **原书位置:** III.74
- **数学分支:** computation
- **定义陈述:** 10
- **理论陈述:** 2
- **公式:** 21
- **概念标记:** 9
- **显式引用:** 10

## 严谨定义与定义性陈述

### D1. ability amplitudes

- **英文术语:** ability amplitudes
- **证据位置:** PDF p.292-295; confidence `medium`

**中文结构化表述：** “ability amplitudes”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> The coefficients in this linear combination are called probability amplitudes : the modulus squared of the coefficient associated with a state tells you the probability of finding that the particle is in that state if you do a measurement.

### D2. putation

- **英文术语:** putation
- **证据位置:** PDF p.292-295; confidence `high`

**中文结构化表述：** 原文将该对象命名为“putation”；严格条件见英文陈述。

**原文严谨表述：**

> Fortunately, however, one can understand quantum computation without solving the measurement problem, as it is called: indeed, one can get away with not understanding quantum mechanics at all.

### D3. Definition 3

- **英文术语:** Definition 3
- **证据位置:** PDF p.292-295; confidence `medium`

**中文结构化表述：** “”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> The “state space” of a probabilistic computer consists of all possible probability distributions on Q n, or equivalently all possible functions p : Q n → [0, 1] σ ∈ Q n p σ = 1.

### D4. tum

- **英文术语:** tum
- **证据位置:** PDF p.292-295; confidence `high`

**中文结构化表述：** “tum”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> The state space of a quansuch that tum computer also consists of functions defined on Q n, but there are two differences.

### D5. Definition 5

- **英文术语:** Definition 5
- **证据位置:** PDF p.292-295; confidence `medium`

**中文结构化表述：** “”的严格含义由下列英文陈述给出。

**原文严谨表述：**

> We shall explain what this means later.

### D6. putation

- **英文术语:** putation
- **证据位置:** PDF p.292-295; confidence `medium`

**中文结构化表述：** “putation”的严格含义由下列英文陈述给出。

**原文严谨表述：**

> Thus, an elementary operation of quantum computation consists in acting on the state space by means of a very special sort of unitary map.

### D7. Definition 7

- **英文术语:** Definition 7
- **证据位置:** PDF p.292-295; confidence `medium`

**中文结构化表述：** “”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> But what does this mean, when the state is not a basis state but rather a superposition of such states?

### D8. ability amplitudes

- **英文术语:** ability amplitudes
- **证据位置:** PDF p.292-295; confidence `medium`

**中文结构化表述：** “ability amplitudes”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> This is why the numbers λ σ are called probability amplitudes.

### D9. putation

- **英文术语:** putation
- **证据位置:** PDF p.292-295; confidence `medium`

**中文结构化表述：** “putation”的严格含义由下列英文陈述给出。

**原文严谨表述：**

> 1 One might think so, since the state space is so much bigger than it is for a classical computation (it is 2 n dimensional rather than merely n dimensional), and the reassembly process means that we can potentially afford to visit remote parts of the state space, where all coefficients might be of very similar (and small) magnitudes, and come back again to a state where a useful 1.

### D10. Definition 10

- **英文术语:** Definition 10
- **证据位置:** PDF p.292-295; confidence `medium`

**中文结构化表述：** “”的严格含义由下列英文陈述给出。

**原文严谨表述：**

> However, the very vastness of this space means that most states are completely inaccessible unless one is prepared to use a vast number of basic operations.


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. equation-or-identity · PDF p.293 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
|\psi ⟩= (1/
```

- **原始转写:** `|ψ⟩= (1/`
- **英文上下文:** 2)|01101⟩+ (i/ 2)|11001⟩. To get from one state to another, we again apply “local” operations, but adapted to the new, Hilbert
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F2. mathematical-expression · PDF p.293 · `high`

$$
2)|01101\rangle + (i/
$$

- **原始转写:** `2)|01101⟩+ (i/`
- **英文上下文:** √ 2)|11001⟩. in is |ψ⟩= (1/
- **转写说明:** clean mathematical typography

### F3. mathematical-expression · PDF p.293 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
2)|11001⟩.
```

- **原始转写:** `2)|11001⟩.`
- **英文上下文:** √ 2)|01101⟩+ (i/ in is |ψ⟩= (1/ To get from one state to another, we again apply
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F4. equation-or-identity · PDF p.293 · `high`

$$
\tau = (\sigma _{1}, \sigma _{2}, \sigma _{3}),
$$

- **原始转写:** `τ = (σ1, σ2, σ3),`
- **英文上下文:** are eight possibilities for the triple τ = (σ1, σ2, σ3),
- **转写说明:** clean mathematical typography

### F5. mathematical-expression · PDF p.293 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
\mu : Q_{3} \to
```

- **原始转写:** `μ : Q3 →`
- **英文上下文:** smaller state space: the space of all functions μ : Q3 →
- **转写说明:** clean mathematical typography

### F6. equation-or-identity · PDF p.293 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
|_{\tau \in Q 3}\mu _{\tau}|^{2} =
```

- **原始转写:** `τ∈Q3|μτ|2 =`
- **英文上下文:** which we could think of as the basis states in a much smaller state space: the space of all functions μ : Q3 → C such that that take unit vectors to unit vectors in a complex
- **转写说明:** expression appears truncated

### F7. mathematical-expression · PDF p.293 · `medium`

$$
|000\rangle
$$

- **原始转写:** `|000⟩`
- **英文上下文:** ble operation on these three bits would send |000⟩to
- **转写说明:** fragment, residual prose, or long multi-line expression

### F8. mathematical-expression · PDF p.293 · `high`

$$
|111\rangle to (i|000\rangle + |111\rangle )/
$$

- **原始转写:** `|111⟩to (i|000⟩+ |111⟩)/`
- **英文上下文:** √ (|000⟩+ i|111⟩)/ 2, leaving all other three-bit sequences as they are. If
- **转写说明:** clean mathematical typography

### F9. mathematical-expression · PDF p.293 · `high`

$$
(|000\rangle + i|111\rangle )/
$$

- **原始转写:** `(|000⟩+ i|111⟩)/`
- **英文上下文:** √ 2 and |111⟩to (i|000⟩+ |111⟩)/ 2,
- **转写说明:** clean mathematical typography

### F10. mathematical-expression · PDF p.293 · `medium`

$$
|01000\rangle
$$

- **原始转写:** `|01000⟩`
- **英文上下文:** our initial basis state is |01000⟩, then the first, sec-
- **转写说明:** fragment, residual prose, or long multi-line expression

### F11. mathematical-expression · PDF p.293 · `high`

$$
(|01000\rangle + i|11110\rangle )/
$$

- **原始转写:** `(|01000⟩+ i|11110⟩)/`
- **英文上下文:** resulting state at the end of the operation would be √ 2. Now that we have explained what a basic operation
- **转写说明:** clean mathematical typography

### F12. mathematical-expression · PDF p.293 · `high`

$$
p : Q_{n} \to [0, 1]
$$

- **原始转写:** `p : Qn →[0, 1]`
- **英文上下文:** or equivalently all possible functions p : Qn →[0, 1]
- **转写说明:** clean mathematical typography

### F13. equation-or-identity · PDF p.293 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
p_{\sigma \in Q n \sigma} =
```

- **原始转写:** `σ∈Qnpσ=`
- **英文上下文:** σ∈Qnpσ= 1. The state space of a quan-
- **转写说明:** expression appears truncated

### F14. mathematical-expression · PDF p.293 · `high`

$$
\lambda : Q_{n} \to \mathbb{C}
$$

- **原始转写:** `λ : Qn →C`
- **英文上下文:** complex as well as real values. Second, if λ : Qn →C
- **转写说明:** clean mathematical typography

### F15. matrix · PDF p.293 · `high`

$$
\times ^{k} 2^{k}
$$

- **原始转写:** `k× 2k`
- **英文上下文:** copies of the 2k× 2kunitary matrix used to manipu-
- **转写说明:** clean mathematical typography

### F16. equation-or-identity · PDF p.293 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
|_{\sigma \in Q n}\lambda |^{2} =
```

- **原始转写:** `σ∈Qn|λ|2 =`
- **英文上下文:** σ∈Qn|λ|2 = 1. In other words, λ is a unit vec-
- **转写说明:** expression appears truncated

### F17. mathematical-expression · PDF p.293 · `high`

$$
ℓ_{2}(Q_{n},\mathbb{C})
$$

- **原始转写:** `ℓ2(Qn, C)`
- **英文上下文:** tor in the hilbert space [III.37] ℓ2(Qn, C) rather than
- **转写说明:** clean mathematical typography

### F18. probability · PDF p.293 · `high`

$$
ℓ_{1}(Q_{n},\mathbb{R})
$$

- **原始转写:** `ℓ1(Qn, R)`
- **英文上下文:** ℓ1(Qn, R). The scalars λσ are the probability ampli-
- **转写说明:** clean mathematical typography

### F19. probability · PDF p.293 · `high`

$$
\lambda _{\sigma \in Q n \sigma} |\sigma \rangle
$$

- **原始转写:** `σ∈Qnλσ|σ⟩`
- **英文上下文:** σ∈Qnλσ|σ⟩, then the probability that
- **转写说明:** clean mathematical typography

### F20. equation-or-identity · PDF p.293 · `high`

$$
n = 5,
$$

- **原始转写:** `n = 5,`
- **英文上下文:** Dirac’s notation is again used. For instance, if n = 5,
- **转写说明:** clean mathematical typography

### F21. mathematical-expression · PDF p.294 · `high`

$$
|\lambda _{\sigma} |^{2}
$$

- **原始转写:** `|λσ |2`
- **英文上下文:** we observe 1 is the sum of all |λσ |2such that the kth
- **转写说明:** clean mathematical typography


## 定理、命题与理论陈述

### T1. 理论陈述 · PDF p.292-295 · `medium`

**中文导读：** 这是“量子计算”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> (Similarly, and for similar reasons, one could in principle do significant work in theoretical computer science without having the slightest idea what a transistor is or how it works.) To understand quantum computation it is helpful to look at two other models of computation.

### T2. 理论陈述 · PDF p.292-295 · `medium`

**中文导读：** 这是“量子计算”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> This probability distribution will depend on the initial string, and therefore it can in principle give us useful information about that string.


## 数学概念清单

- **概率 com — probabilistic com-** · PDF p.292
- **putation — putation** · PDF p.292
- **prob — prob-** · PDF p.292
- **ability amplitudes — ability amplitudes** · PDF p.292
- **quan — quan-** · PDF p.293
- **tum — tum** · PDF p.293
- **knowledge — knowledge** · PDF p.294
- **really 是 — really is** · PDF p.294
- **cancelation — cancelation** · PDF p.294

## 展开的原书交叉引用

### R1. 快速傅里叶变换 (III.26)

- **对应英文:** The Fast Fourier Transform
- **图谱节点:** `concept-fft`
- **出现次数:** 1
- **证据 PDF 页:** 294
> 原文在 PDF 第 294 页显式引用“快速傅里叶变换（III.26）”。

### R2. 希尔伯特空间 (III.37)

- **对应英文:** Hilbert Spaces
- **图谱节点:** `concept-hilbert-spaces`
- **出现次数:** 1
- **证据 PDF 页:** 293
> 原文在 PDF 第 293 页显式引用“希尔伯特空间（III.37）”。

### R3. Unitary and Orthogonal Maps (III.50 §3.1)

- **对应英文:** Unitary and Orthogonal Maps
- **图谱节点:** `section-concept-linear-operators-3-1-unitary-and-orthogonal-maps-aa387a3`
- **出现次数:** 1
- **证据 PDF 页:** 293
> 原文在 PDF 第 293 页显式引用“Unitary and Orthogonal Maps（III.50 §3.1）”。

### R4. 赋范空间与巴拿赫空间 (III.62)

- **对应英文:** Normed Spaces and Banach Spaces
- **图谱节点:** `concept-banach-spaces`
- **出现次数:** 1
- **证据 PDF 页:** 293
> 原文在 PDF 第 293 页显式引用“赋范空间与巴拿赫空间（III.62）”。

### R5. 概率分布 (III.71)

- **对应英文:** Probability Distributions
- **图谱节点:** `concept-probability-distributions`
- **出现次数:** 1
- **证据 PDF 页:** 293
> 原文在 PDF 第 293 页显式引用“概率分布（III.71）”。

### R6. 计算复杂性 (IV.20)

- **对应英文:** Computational Complexity
- **图谱节点:** `field-computational-complexity`
- **出现次数:** 1
- **证据 PDF 页:** 292
> 原文在 PDF 第 292 页显式引用“计算复杂性（IV.20）”。

### R7. Reducibility and NP-Completeness (IV.20 §4)

- **对应英文:** Reducibility and NP-Completeness
- **图谱节点:** `section-field-computational-complexity-4-reducibility-and-np-completeness-74c409b`
- **出现次数:** 1
- **证据 PDF 页:** 295
> 原文在 PDF 第 295 页显式引用“Reducibility and NP-Completeness（IV.20 §4）”。

### R8. Pseudorandomness (IV.20 §7.1)

- **对应英文:** Pseudorandomness
- **图谱节点:** `section-field-computational-complexity-7-1-pseudorandomness-8959be0`
- **出现次数:** 1
- **证据 PDF 页:** 292
> 原文在 PDF 第 292 页显式引用“Pseudorandomness（IV.20 §7.1）”。

### R9. Factoring Composite Numbers (IV.3 §3)

- **对应英文:** Factoring Composite Numbers
- **图谱节点:** `section-field-computational-number-theory-3-factoring-composite-numbers-44cf453`
- **出现次数:** 1
- **证据 PDF 页:** 294
> 原文在 PDF 第 294 页显式引用“Factoring Composite Numbers（IV.3 §3）”。

### R10. Public-Key Cryptography (VII.7 §5)

- **对应英文:** Public-Key Cryptography
- **图谱节点:** `section-application-cryptography-5-public-key-cryptography-26fc6d1`
- **出现次数:** 1
- **证据 PDF 页:** 294
> 原文在 PDF 第 294 页显式引用“Public-Key Cryptography（VII.7 §5）”。


## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
