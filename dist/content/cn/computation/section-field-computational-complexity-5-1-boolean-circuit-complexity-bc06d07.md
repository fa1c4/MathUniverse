---
id: section-field-computational-complexity-5-1-boolean-circuit-complexity-bc06d07
lang: cn
name: 布尔电路复杂性
name_other: Boolean Circuit Complexity
name_cn: 布尔电路复杂性
name_en: Boolean Circuit Complexity
kind: section
kind_label: 原文章节
branch: computation
branch_name: 计算、算法与数值
summary: 本节围绕“布尔电路复杂性”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“计算复杂性”以及计算、算法与数值知识体系中的位置。
summary_cn: 本节围绕“布尔电路复杂性”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“计算复杂性”以及计算、算法与数值知识体系中的位置。
summary_en: Within “Computational Complexity,” this section develops the topic's definitions, questions, examples, and conceptual
  relationships for “Boolean Circuit Complexity.” It is indexed as part of Computation, Algorithms & Numerics and connected
  to the source hierarchy and every explicit cross-reference detected in the book.
intuition: ''
objects:
- bits
- 与gate
- 或 gate
- 非
- gate
- any
- complete basis
- uniformity
- 线性
- nonuniform
- 有限
- 基本 Results与问题
- 多数 Boolean 函数 require exponential-size
- circuits
- 显式
- nontrivial
- 二次
- Monotone Circuits
- clique
- destroy
- monotone
- 是
- super-polynomial
- mono
- tone circuit
- 近似方法
- depth
- parallel time
- every
- 与
key_ideas: []
questions:
- 问题是否可计算？
- 算法需要多少时间和空间？
- 近似误差是否稳定？
section: IV.20 §5.1
book_page: 584
book_page_end: 589
pdf_page: 607
pdf_page_end: 612
author: Oded Goldreich and Avi Wigderson
status: null
status_cn: null
status_en: null
level: 4
value: 1.9200000000000002
color: '#8b5cf6'
keywords:
- 布尔电路复杂性
- Boolean Circuit Complexity
- IV.20 §5.1
- 计算复杂性
- Computational Complexity
- bits
- 与gate
- 或 gate
- 非
- gate
- any
- complete basis
- uniformity
- 线性
- nonuniform
- 有限
- 基本 Results与问题
- 多数 Boolean 函数 require exponential-size
- circuits
- 显式
- nontrivial
- 二次
- Monotone Circuits
- clique
- destroy
- monotone
- 是
- super-polynomial
- mono
- tone circuit
- 近似方法
- depth
- parallel time
- every
- 与
- unbounded
- Bounded-Depth Circuits
- fan-in
- 随机 restriction 方法
- 公式大小
- tree
- mem
- ory
- 通信复杂性方法
- 存在是 no natural 证明该
- 伪随机性
- monotone 通信复杂性
- communi
- cation 复杂性
- 为什么要研究是 It so Difficult Prove Lower 界？
- 一般
- nat
- ural 证明
source_synopsis_en: ''
outline: []
parent: section-field-computational-complexity-5-lower-bounds-94141b4
parent_article: field-computational-complexity
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: db7baf4a9ec62419521103506e08378c1fa8f7e538d2a23ec8f281b8f16de1ad
source_character_count: 23775
content_path: cn/computation/section-field-computational-complexity-5-1-boolean-circuit-complexity-bc06d07.md
relations:
- target: section-field-computational-complexity-5-lower-bounds-94141b4
  type: belongs_to
  label: 归属
  note: “布尔电路复杂性”是“下界”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: concept-fft
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“布尔电路复杂性”显式引用“快速傅里叶变换（III.26）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 609
  count: 1
  evidence_en:
  - ber of steps is proportional to n 2 . This can be greatly improved (via fast fourier transforms [III.26]) to an algorithm
    that yields S ( MULT ) < n( log n) 2 . Since
- target: concept-peano-axioms
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“布尔电路复杂性”显式引用“皮亚诺公理（III.67）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 612
  count: 1
  evidence_en:
  - general circuit lower bounds are “independent” of a certain natural fragment of peano arithmetic [III.67]. This gives
    a hint that the P versus NP question may
- target: result-pnt-rh
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“布尔电路复杂性”显式引用“素数定理与黎曼猜想（V.26）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 612
  count: 1
  evidence_en:
  - 'ematical problem, such as the riemann hypothesis [V.26], for example, and the typical answer would be rather vague: that
    it seems that the current tools and'
- target: section-field-set-theory-3-1-the-axioms-of-zfc-6009b14
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“布尔电路复杂性”显式引用“The Axioms of ZFC（IV.22 §3.1）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 612
  count: 1
  evidence_en:
  - be independent of all of Peano arithmetic, or even of the axioms of zfc [IV.22 §3.1], although few believe the latter
    to be the case.
math_content_version: 0.5.0
source_catalog_id: section-field-computational-complexity-5-1-boolean-circuit-complexity-bc06d07
definition_count: 17
theory_statement_count: 17
formula_count: 28
concept_marker_count: 48
expanded_reference_count: 4
formula_confidence:
  high: 21
  medium: 3
  low: 4
---

# 布尔电路复杂性

> English: **Boolean Circuit Complexity**

## 概览

本节围绕“布尔电路复杂性”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“计算复杂性”以及计算、算法与数值知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**计算、算法与数值**
- 原书位置：**IV.20 §5.1**
- 书中页码：**584**
- PDF 页码：**607**
- 作者：**Oded Goldreich and Avi Wigderson**
- 所属文章：**计算复杂性** / Computational Complexity

## 核心问题

- 问题是否可计算？
- 算法需要多少时间和空间？
- 近似误差是否稳定？

## 直接联系

- **归属** → **下界**：“布尔电路复杂性”是“下界”之下的原文章节节点。
- **书内交叉引用** → **快速傅里叶变换**：原书在“布尔电路复杂性”中显式指向“快速傅里叶变换”（聚合 1 次）。
- **书内交叉引用** → **皮亚诺公理**：原书在“布尔电路复杂性”中显式指向“皮亚诺公理”（聚合 1 次）。
- **书内交叉引用** → **素数定理与黎曼猜想**：原书在“布尔电路复杂性”中显式指向“素数定理与黎曼猜想”（聚合 1 次）。
- **书内交叉引用** → **ZFC 公理**：原书在“布尔电路复杂性”中显式指向“ZFC 公理”（聚合 1 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# Boolean Circuit Complexity：完整数学理论卡

> English: **Boolean Circuit Complexity**

## 来源与覆盖

- **原书位置:** IV.20 §5.1
- **数学分支:** computation
- **定义陈述:** 17
- **理论陈述:** 17
- **公式:** 28
- **概念标记:** 48
- **显式引用:** 4

## 严谨定义与定义性陈述

### D1. 与gate

- **英文术语:** AND gate
- **证据位置:** PDF p.607-612; confidence `medium`

**中文结构化表述：** “与gate”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> We call a vertex v an AND gate if the following rule applies: the value at v is 1 if all its predecessors have value 1 and is otherwise 0.

### D2. 或 gate

- **英文术语:** OR gate
- **证据位置:** PDF p.607-612; confidence `medium`

**中文结构化表述：** 或 gate 的充要条件为：at least one of its predecessors has value 1。

**原文严谨表述：**

> At an OR gate we have a similar rule: the value at v is 1 if and only if at least one of its predecessors has value 1.

### D3. gate

- **英文术语:** gate
- **证据位置:** PDF p.607-612; confidence `medium`

**中文结构化表述：** gate 的充要条件为：u takes the value 0。

**原文严谨表述：**

> Finally, v is a NOT gate if it has exactly one predecessor u, and v takes the value 1 if and only if u takes the value 0.

### D4. complete basis

- **英文术语:** complete basis
- **证据位置:** PDF p.607-612; confidence `medium`

**中文结构化表述：** “complete basis”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> Thus, we say that AND, OR, and NOT gates, or more briefly “ ∧ ”, “ ∨ ”, and “ ¬ ”, form a complete basis.

### D5. every

- **英文术语:** every
- **证据位置:** PDF p.607-612; confidence `medium`

**中文结构化表述：** “every”的严格含义由下列英文陈述给出。

**原文严谨表述：**

> It may be easy to show that every Boolean function f can be computed by means of a circuit, but as soon as one asks how large the circuit needs to be, one comes up against fascinating and very difficult questions.

### D6. 与

- **英文术语:** and
- **证据位置:** PDF p.607-612; confidence `medium`

**中文结构化表述：** 与 的充要条件为：the formula corresponding to x is satisfiable。

**原文严谨表述：**

> This can be coded as a function f from I to {0, 1}, with f (x) taking the value 1 if and only if the formula corresponding to x is satisfiable.

### D7. circuits

- **英文术语:** circuits
- **证据位置:** PDF p.607-612; confidence `medium`

**中文结构化表述：** “circuits”的严格含义由下列英文陈述给出。

**原文严谨表述：**

> However, by no means all families of circuits are uniform.

### D8. nonuniform

- **英文术语:** nonuniform
- **证据位置:** PDF p.607-612; confidence `medium`

**中文结构化表述：** “nonuniform”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> Such families are called nonuniform.

### D9. 非

- **英文术语:** NOT
- **证据位置:** PDF p.607-612; confidence `medium`

**中文结构化表述：** “非”的严格含义由下列英文陈述给出。

**原文严谨表述：**

> We do not quite know that, but we do know that if it is false then “the polynomial-time hierarchy collapses.” Roughly speaking, this means that a whole system of complexity classes, which appear to be distinct, would in fact all be the same, which would be very unexpected.

### D10. 显式

- **英文术语:** explicit
- **证据位置:** PDF p.607-612; confidence `medium`

**中文结构化表述：** “显式”的严格含义由下列英文陈述给出。

**原文严谨表述：**

> That is, we cannot prove such hardness for any explicit function f, where “explicit” means that we place some algorithmic restriction on f, such as belonging to NP or EXP.

### D11. clique

- **英文术语:** clique
- **证据位置:** PDF p.607-612; confidence `high`

**中文结构化表述：** “clique”按英文陈述中的等式、集合或公理条件定义。

**原文严谨表述：**

> If G is a graph with n vertices, then a clique in G is defined to be a set of vertices such that any two are joined by an edge.

### D12. monotone

- **英文术语:** monotone
- **证据位置:** PDF p.607-612; confidence `medium`

**中文结构化表述：** “monotone”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> Boolean functions with this property are called monotone.

### D13. tone circuit

- **英文术语:** tone circuit
- **证据位置:** PDF p.607-612; confidence `high`

**中文结构化表述：** 原文将该对象命名为“tone circuit”；严格条件见英文陈述。

**原文严谨表述：**

> A circuit that uses just “ ∧ ” and “ ∨ ” is called a monotone circuit.

### D14. 与

- **英文术语:** and
- **证据位置:** PDF p.607-612; confidence `medium`

**中文结构化表述：** 与 的充要条件为：the binary string has an odd number of 1s, and let MAJ (x) (for “majority”) equal 1 if and only if there are more 1s than 0s in x 。

**原文严谨表述：**

> For example, let PAR (x) (for “parity”) equal 1 if and only if the binary string has an odd number of 1s, and let MAJ (x) (for “majority”) equal 1 if and only if there are more 1s than 0s in x.

### D15. 非

- **英文术语:** NOT
- **证据位置:** PDF p.607-612; confidence `medium`

**中文结构化表述：** “非”的严格含义由下列英文陈述给出。

**原文严谨表述：**

> Intuitively, this means that the computation is not allowed to reuse a previously computed partial result (unless it recomputes it).

### D16. monotone 通信复杂性

- **英文术语:** monotone communication complexity
- **证据位置:** PDF p.607-612; confidence `high`

**中文结构化表述：** 原文将该对象命名为“monotone 通信复杂性”；严格条件见英文陈述。

**原文严谨表述：**

> The smallest number of bits needed (in the worst case) is called the monotone communication complexity of the problem.

### D17. monotone 通信复杂性

- **英文术语:** monotone communication complexity
- **证据位置:** PDF p.607-612; confidence `medium`

**中文结构化表述：** monotone 通信复杂性 的充要条件为：the monotone communication complexity of f is at least c ′ m for a positive constant c ′ 。

**原文严谨表述：**

> It can be shown that the monotone formula size of f is at least exp (cm) for a positive constant c if and only if the monotone communication complexity of f is at least c ′ m for a positive constant c ′.


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. equation-or-identity · PDF p.608 · `high`

$$
{0, 1}-string x = (x_{1},..., x_{n})
$$

- **原始转写:** `{0, 1}-string x = (x1,..., xn)`
- **英文上下文:** it a function f from In to Im as follows. Given a different from the time taken by the Turing machine. This provides us with a potential method of proving take the value xi. Then use the gates of the circuit to
- **转写说明:** clean mathematical typography

### F2. mathematical-expression · PDF p.608 · `high`

$$
S(f_{n})
$$

- **原始转写:** `S(fn)`
- **英文上下文:** can prove that S(fn) grows very rapidly with n, then
- **转写说明:** clean mathematical typography

### F3. equation-or-identity · PDF p.608 · `high`

$$
y_{1},..., y_{m}, \text{then} f(x_{1},..., x_{n}) = (y_{1},..., y_{m} ).
$$

- **原始转写:** `y1,..., ym, then f(x1,..., xn) = (y1,..., ym).`
- **英文上下文:** find the values at the outputs v1,..., vm. If these are can prove that S(fn) grows very rapidly with n, then we have proved that the Turing complexity of f is very It is not hard to prove that any function from In to
- **转写说明:** clean mathematical typography

### F4. mathematical-expression · PDF p.608 · `medium`

$$
P \ne NP.
$$

- **原始转写:** `P ≠NP.`
- **英文上下文:** large. If f is a problem in NP, then this proves that Im can be computed in this way. Thus, we say that AND, OR, and NOT gates, or more briefly “∧”, “∨”, and “¬”, The circuit model of computation is finite rather than
- **转写说明:** fragment, residual prose, or long multi-line expression

### F5. mathematical-expression · PDF p.608 · `medium`

$$
{0, 1}
$$

- **原始转写:** `{0, 1}`
- **英文上下文:** to {0, 1}, with f (x) taking the value 1 if and only if the
- **转写说明:** fragment, residual prose, or long multi-line expression

### F6. mathematical-expression · PDF p.608 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
\to {_{n}0, 1}
```

- **原始转写:** `n →{0, 1}`
- **英文上下文:** then we obtain a function fn : In →{0, 1}, and we can
- **转写说明:** clean mathematical typography

### F7. mathematical-expression · PDF p.608 · `high`

$$
S(f_{n}).
$$

- **原始转写:** `S(fn).`
- **英文上下文:** then we obtain a function fn : In →{0, 1}, and we can that NP-complete sets do not have polynomial-size circuits. Why do we believe this conjecture? It would be If we do this for every n, then we obtain an esti-
- **转写说明:** clean mathematical typography

### F8. equation-or-identity · PDF p.608 · `high`

$$
P = NP.
$$

- **原始转写:** `P = NP.`
- **英文上下文:** nice to be able to say that its falsehood implied that mate for the growth rate of S(fn) as n tends to infinity. Writing f for the infinite sequence of functions We do not quite know that, but we do know that if it
- **转写说明:** clean mathematical typography

### F9. definition · PDF p.608 · `high`

$$
(f_{1}, f_{2},... )
$$

- **原始转写:** `(f1, f2,...)`
- **英文上下文:** (f1, f2,...), let us define S(f) to be the function that
- **转写说明:** clean mathematical typography

### F10. definition · PDF p.608 · `high`

$$
n to S(f_{n}).
$$

- **原始转写:** `n to S(fn).`
- **英文上下文:** (f1, f2,...), let us define S(f) to be the function that is false then “the polynomial-time hierarchy collapses.” Roughly speaking, this means that a whole system of This is an important definition because of the fol-
- **转写说明:** clean mathematical typography

### F11. inequality · PDF p.609 · `high`

$$
) < n(
$$

- **原始转写:** `) < n(`
- **英文上下文:** an algorithm that yields S(MULT) < n(log n)2. Since
- **转写说明:** clean mathematical typography

### F12. inequality · PDF p.609 · `high`

$$
m > 2^{n/ 2} /n
$$

- **原始转写:** `m > 2n/2/n`
- **英文上下文:** tions unless m > 2n/2/n. Furthermore, the proportion
- **转写说明:** clean mathematical typography

### F13. inequality · PDF p.609 · `high`

$$
S(f) \ge n
$$

- **原始转写:** `S(f) ⩾n`
- **英文上下文:** inputs), we trivially must have S(f) ⩾n, just to read
- **转写说明:** clean mathematical typography

### F14. equation-or-identity · PDF p.611 · `high`

$$
x = (x_{1}, x_{2})
$$

- **原始转写:** `x = (x1, x2)`
- **英文上下文:** x = (x1, x2) is a Boolean string of length 2, then PAR(x)
- **转写说明:** clean mathematical typography

### F15. mathematical-expression · PDF p.611 · `high`

$$
(\neg x_{1} \land x_{2}) \lor (x_{1} \land \neg x_{2}).
$$

- **原始转写:** `(¬x1 ∧x2) ∨(x1 ∧¬x2).`
- **英文上下文:** replace the arithmetic operations above. For example, if x = (x1, x2) is a Boolean string of length 2, then PAR(x) Any formula can be represented by a circuit, but this circuit has the additional property that its underlying
- **转写说明:** clean mathematical typography

### F16. mathematical-expression · PDF p.611 · `high`

$$
(x_{1},..., x_{2 n} )
$$

- **原始转写:** `(x1,..., x2n)`
- **英文上下文:** is, by using the fact that PAR(x1,..., x2n) is equal to
- **转写说明:** clean mathematical typography

### F17. mathematical-expression · PDF p.611 · `high`

$$
(PAR(x_{1},..., x_{n}), PAR(x_{n + 1},..., x_{2 n} ))
$$

- **原始转写:** `(PAR(x1,..., xn), PAR(xn+1,..., x2n))`
- **英文上下文:** By recursively using the above formula for PAR, that is, by using the fact that PAR(x1,..., x2n) is equal to formula for the parity of n variables that has size n2. Given the fact that PAR has a simple circuit of linear
- **转写说明:** clean mathematical typography

### F18. mathematical-expression · PDF p.611 · `high`

$$
at^{2} + bt + c
$$

- **原始转写:** `at2+ bt + c`
- **英文上下文:** a quadratic polynomial at2+ bt + c with b2> 4ac,
- **转写说明:** clean mathematical typography

### F19. inequality · PDF p.611 · `high`

$$
b^{2} > 4ac,
$$

- **原始转写:** `b2> 4ac,`
- **英文上下文:** a quadratic polynomial at2+ bt + c with b2> 4ac,
- **转写说明:** clean mathematical typography

### F20. mathematical-expression · PDF p.611 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
b^{2} -4ac)/2a
```

- **原始转写:** `b2-4ac)/2a`
- **英文上下文:** b2-4ac)/2a. This is an arithmetic formula. In
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F21. mathematical-expression · PDF p.611 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
(-b +
```

- **原始转写:** `(-b +`
- **英文上下文:** √ b2-4ac)/2a. This is an arithmetic formula. In Boolean formulas the logical operations “¬”, “∧”, “∨” IV.
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F22. mathematical-expression · PDF p.612 · `medium`

$$
P \ne NP
$$

- **原始转写:** `P ≠NP`
- **英文上下文:** The connection between natural proofs that P ≠NP
- **转写说明:** fragment, residual prose, or long multi-line expression

### F23. equation-or-identity · PDF p.612 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
f (y) =
```

- **原始转写:** `f (y) =`
- **英文上下文:** f (x) = 0 and f (y) = 1. If f is not monotone, then one
- **转写说明:** expression appears truncated

### F24. equation-or-identity · PDF p.612 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
f (x) =
```

- **原始转写:** `f (x) =`
- **英文上下文:** f (x) = 0 and f (y) = 1. If f is not monotone, then one
- **转写说明:** expression appears truncated

### F25. mathematical-expression · PDF p.612 · `high`

$$
p : F^{n} \to F^{m}
$$

- **原始转写:** `p : Fn→Fm`
- **英文上下文:** p : Fn→Fm, and every homogeneous polynomial func-
- **转写说明:** clean mathematical typography

### F26. mathematical-expression · PDF p.612 · `high`

$$
x^{2} -y^{2}
$$

- **原始转写:** `x2-y2`
- **英文上下文:** mial x2-y2, which as written requires two multiplica-
- **转写说明:** clean mathematical typography

### F27. mathematical-expression · PDF p.612 · `high`

$$
(x + y)(x -y)
$$

- **原始转写:** `(x + y)(x -y)`
- **英文上下文:** (x + y)(x -y) which requires instead one multipli-
- **转写说明:** clean mathematical typography

### F28. mathematical-expression · PDF p.612 · `high`

$$
S_{F}(p)
$$

- **原始转写:** `SF(p)`
- **英文上下文:** We denote by SF(p) the smallest possible size of a
- **转写说明:** clean mathematical typography


## 定理、命题与理论陈述

### T1. 公式性陈述 · PDF p.607-612 · `medium`

**中文导读：** 这是“Boolean Circuit Complexity”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> This can be coded as a function f from I to {0, 1}, with f (x) taking the value 1 if and only if the formula corresponding to x is satisfiable.

### T2. 理论陈述 · PDF p.607-612 · `medium`

**中文导读：** 这是“Boolean Circuit Complexity”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> If f is a problem in NP, then this proves that P ≠ NP.

### T3. 猜想 · PDF p.607-612 · `high`

**中文导读：** 这是“Boolean Circuit Complexity”条目中的猜想。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Therefore, we have another big conjecture of theoretical computer science: that NP-complete sets do not have polynomial-size circuits.

### T4. 猜想 · PDF p.607-612 · `high`

**中文导读：** 这是“Boolean Circuit Complexity”条目中的猜想。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Why do we believe this conjecture?

### T5. 定理 · PDF p.607-612 · `high`

**中文导读：** 这是“Boolean Circuit Complexity”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> But then, in 1985, a new technique called the approximation method was invented to prove the remarkable theorem that CLIQUE has super-polynomial monotone complexity.

### T6. 猜想 · PDF p.607-612 · `high`

**中文导读：** 这是“Boolean Circuit Complexity”条目中的猜想。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> CLIQUE is a well-known NP-complete problem, so the above theorem provides us with an explicit monotone function, conjectured not to be in P, that cannot be computed by small monotone circuits.

### T7. 公式性陈述 · PDF p.607-612 · `medium`

**中文导读：** 这是“Boolean Circuit Complexity”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> 5.1.4 Formula Size Formulas are perhaps the most standard way in which mathematicians express functions.

### T8. 公式性陈述 · PDF p.607-612 · `medium`

**中文导读：** 这是“Boolean Circuit Complexity”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> For example, given a quadratic polynomial at 2 + bt + c with b 2 > 4 ac, the larger of its two roots is represented in terms of its (input) coefficients a, b, and c by the formula √ b 2 - 4 ac)/ 2 a.

### T9. 公式性陈述 · PDF p.607-612 · `medium`

**中文导读：** 这是“Boolean Circuit Complexity”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> This is an arithmetic formula.

### T10. 公式性陈述 · PDF p.607-612 · `medium`

**中文导读：** 这是“Boolean Circuit Complexity”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> For example, if x = (x 1, x 2) is a Boolean string of length 2, then PAR (x) is given by the formula (¬ x 1 ∧ x 2) ∨ (x 1 ∧¬ x 2).

### T11. 公式性陈述 · PDF p.607-612 · `medium`

**中文导读：** 这是“Boolean Circuit Complexity”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Any formula can be represented by a circuit, but this circuit has the additional property that its underlying DAG is a tree.

### T12. 公式性陈述 · PDF p.607-612 · `medium`

**中文导读：** 这是“Boolean Circuit Complexity”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> By recursively using the above formula for PAR, that is, by using the fact that PAR (x 1,..., x 2 n) is equal to PAR (PAR (x 1,..., x n), PAR (x n + 1,..., x 2 n)), we obtain a formula for the parity of n variables that has size n 2.

### T13. 公式性陈述 · PDF p.607-612 · `medium`

**中文导读：** 这是“Boolean Circuit Complexity”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Can we give super-polynomial lower bounds on formula size?

### T14. 公式性陈述 · PDF p.607-612 · `medium`

**中文导读：** 这是“Boolean Circuit Complexity”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> It can be shown that the monotone formula size of f is at least exp (cm) for a positive constant c if and only if the monotone communication complexity of f is at least c ′ m for a positive constant c ′.

### T15. 公式性陈述 · PDF p.607-612 · `medium`

**中文导读：** 这是“Boolean Circuit Complexity”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> The corresponding statement also holds for general formula size and general communication complexity.

### T16. 定理 · PDF p.607-612 · `high`

**中文导读：** 这是“Boolean Circuit Complexity”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Remarkably, for circuit complexity this vague feeling has been made into a precise theorem.

### T17. 理论陈述 · PDF p.607-612 · `medium`

**中文导读：** 这是“Boolean Circuit Complexity”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> One interpretation of this result is that it shows that general circuit lower bounds are “independent” of a certain natural fragment of peano arithmetic [III.67].


## 数学概念清单

- **bits — bits** · PDF p.607
- **与gate — AND gate** · PDF p.607
- **或 gate — OR gate** · PDF p.607
- **非 — NOT** · PDF p.607
- **gate — gate** · PDF p.607
- **any — any** · PDF p.608
- **complete basis — complete basis** · PDF p.608
- **uniformity — uniformity** · PDF p.608
- **线性 — linear** · PDF p.608
- **nonuniform — nonuniform** · PDF p.608
- **有限 — finite** · PDF p.609
- **基本 Results与问题 — Basic Results and Questions** · PDF p.609
- **多数 Boolean 函数 require exponential-size — most Boolean functions require exponential-size** · PDF p.609
- **circuits — circuits** · PDF p.609
- **显式 — explicit** · PDF p.609
- **nontrivial — nontrivial** · PDF p.609
- **二次 — quadratic** · PDF p.609
- **Monotone Circuits — Monotone Circuits** · PDF p.609
- **clique — clique** · PDF p.609
- **destroy — destroy** · PDF p.609
- **monotone — monotone** · PDF p.610
- **是 — is** · PDF p.610
- **super-polynomial — super-polynomial** · PDF p.610
- **mono — mono-** · PDF p.610
- **tone circuit — tone circuit** · PDF p.610
- **近似方法 — approximation method** · PDF p.610
- **depth — depth** · PDF p.610
- **parallel time — parallel time** · PDF p.610
- **every — every** · PDF p.610
- **与 — and** · PDF p.610
- **unbounded — unbounded** · PDF p.610
- **Bounded-Depth Circuits — Bounded-Depth Circuits** · PDF p.610
- **fan-in — fan-in** · PDF p.611
- **随机 restriction 方法 — random restriction method** · PDF p.611
- **公式大小 — Formula Size** · PDF p.611
- **tree — tree** · PDF p.611
- **mem — mem-** · PDF p.611
- **ory — ory** · PDF p.611
- **通信复杂性方法 — communication complexity method** · PDF p.611
- **存在是 no natural 证明该 — there is no natural proof that** · PDF p.612
- **伪随机性 — pseudorandomness** · PDF p.612
- **monotone 通信复杂性 — monotone communication complexity** · PDF p.612
- **communi — communi-** · PDF p.612
- **cation 复杂性 — cation complexity** · PDF p.612
- **为什么要研究是 It so Difficult Prove Lower 界？ — Why Is It so Difficult to Prove Lower Bounds?** · PDF p.612
- **一般 — general** · PDF p.612
- **nat — nat-** · PDF p.612
- **ural 证明 — ural proofs** · PDF p.612

## 展开的原书交叉引用

### R1. 快速傅里叶变换 (III.26)

- **对应英文:** The Fast Fourier Transform
- **图谱节点:** `concept-fft`
- **出现次数:** 1
- **证据 PDF 页:** 609
> 原文在 PDF 第 609 页显式引用“快速傅里叶变换（III.26）”。

### R2. 皮亚诺公理 (III.67)

- **对应英文:** The Peano Axioms
- **图谱节点:** `concept-peano-axioms`
- **出现次数:** 1
- **证据 PDF 页:** 612
> 原文在 PDF 第 612 页显式引用“皮亚诺公理（III.67）”。

### R3. The Axioms of ZFC (IV.22 §3.1)

- **对应英文:** The Axioms of ZFC
- **图谱节点:** `section-field-set-theory-3-1-the-axioms-of-zfc-6009b14`
- **出现次数:** 1
- **证据 PDF 页:** 612
> 原文在 PDF 第 612 页显式引用“The Axioms of ZFC（IV.22 §3.1）”。

### R4. 素数定理与黎曼猜想 (V.26)

- **对应英文:** The Prime Number Theorem and the Riemann Hypothesis
- **图谱节点:** `result-pnt-rh`
- **出现次数:** 1
- **证据 PDF 页:** 612
> 原文在 PDF 第 612 页显式引用“素数定理与黎曼猜想（V.26）”。


## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
