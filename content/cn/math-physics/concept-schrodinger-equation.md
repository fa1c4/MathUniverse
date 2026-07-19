---
id: concept-schrodinger-equation
lang: cn
name: 薛定谔方程
name_other: Schrödinger Equation
name_cn: 薛定谔方程
name_en: Schrödinger Equation
kind: concept
kind_label: 数学概念
branch: math-physics
branch_name: 数学物理
summary: 描述量子态随时间演化或定态能级的线性偏微分方程。
summary_cn: 描述量子态随时间演化或定态能级的线性偏微分方程。
summary_en: Schrödinger Equation is presented as a central concept associated with Mathematical Physics. The knowledge card
  records its mathematical role, motivating questions, representative structure, and links to neighboring topics.
intuition: ''
objects:
- Terence Tao
- 相空间
- 能量
- Hamilton’s equa
- motion的tions
- Poisson’s 方程
- motion
- 经典 observable
- Poisson bracket
- conservation-of-energy law
- Planck’s constant
- wave 函数
- average position
- position 算子
- average momentum
- momentum 算子
- Planck’s
- law
- 量子 observable
- average 值
- time-dependent 薛定谔方程
- 经典 action
- correspondence 原理
- microlocal 分析
- semi-classical analy
- sis
- Laplacian
- Heisenberg 方程
- commutator
- Lie bracket
key_ideas: []
questions:
- 物理规律对应什么数学结构？
- 对称性带来哪些守恒量？
section: III.83
book_page: 285
book_page_end: 288
pdf_page: 308
pdf_page_end: 311
author: Terence Tao
status: null
status_cn: null
status_en: null
level: 2
value: 3.2
color: '#f97316'
keywords:
- 薛定谔方程
- Schrödinger Equation
- III.83
- 数学物理
- Mathematical Physics
- Terence Tao
- 相空间
- 能量
- Hamilton’s equa
- motion的tions
- Poisson’s 方程
- motion
- 经典 observable
- Poisson bracket
- conservation-of-energy law
- Planck’s constant
- wave 函数
- average position
- position 算子
- average momentum
- momentum 算子
- Planck’s
- law
- 量子 observable
- average 值
- time-dependent 薛定谔方程
- 经典 action
- correspondence 原理
- microlocal 分析
- semi-classical analy
- sis
- Laplacian
- Heisenberg 方程
- commutator
- Lie bracket
- 量子 chaos
- 量子 ergodicity
- 量子
- scattering 理论
- 能量 level
- eigen
- 值
- time-independent Schrödinger
- 方程
- spectral 理论
- scattering amplitude 函数
- superposition
- 线性 combination
- approximate
- scattering transform
- integrable
- 系统
source_synopsis_en: Schrödinger Equation is presented as a central concept associated with Mathematical Physics. The knowledge
  card records its mathematical role, motivating questions, representative structure, and links to neighboring topics.
outline: []
parent: null
parent_article: null
content_status: deep-source-theory-card
translation_quality: curated
source_kind: null
source_sha256: 07c72a1bd87a1fea2c8a5855f36cc7466b9ec291f69f9d585467da104a652ff4
source_character_count: null
content_path: cn/math-physics/concept-schrodinger-equation.md
relations:
- target: branch-math-physics
  type: belongs_to
  label: 归属
  note: 薛定谔方程在本图中主要归入数学物理。
  directed: true
  weight: 0.55
  hidden: true
  layer: curated
- target: concept-hamiltonians
  type: generated_by
  label: 由其生成
  note: 薛定谔演化由量子哈密顿算子生成。
  directed: true
  weight: 1.0
  hidden: false
  layer: curated
- target: section-article-i-3-some-fundamental-mathematical-definitions-5-3-differentiation-fb9ce5a
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“薛定谔方程”显式引用“Differentiation（I.3 §5.3）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 309
  count: 1
  evidence_en:
  - where we keep in mind that p and q are vectors, so that these derivatives are gradients [I.3 §5.3]. Hamilton’s equations
    of motion are valid for any classical system,
- target: section-field-general-relativity-1-1-einstein-1905-f34c6a2
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“薛定谔方程”显式引用“Einstein, 1905（IV.13 §1.1）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 311
  count: 1
  evidence_en:
  - couple this equation to other physical equations such as maxwell’s equations [IV.13 §1.1] of electromagnetism, or replace
    the domain R n by another space
- target: concept-fourier-transform
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“薛定谔方程”显式引用“傅里叶变换（III.27）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 311
  count: 1
  evidence_en:
  - be viewed as a nonlinear variant of the fourier transform [III.27]; it is connected to many areas of partial differential
    equations, such as the theory of integrable
- target: concept-hamiltonians
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“薛定谔方程”显式引用“哈密顿量（III.35）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 309
  count: 1
  evidence_en:
  - 'phase space . The energy of this state is described by the hamiltonian function [III.35] H : R n × R n → R on phase space,
    defined in this case by'
- target: section-concept-linear-operators-3-2-hermitian-and-self-adjoint-maps-9c21180
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“薛定谔方程”显式引用“Hermitian and Self-Adjoint Maps（III.50 §3.2）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 309
  count: 1
  evidence_en:
  - Note that the vector ⟨ p(t) ⟩ is real-valued because all the components of P are self-adjoint [III.50 §3.2]. More generally,
    given any quantum observable , by which
- target: concept-linear-operators
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“薛定谔方程”显式引用“线性算子及其性质（III.50）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 309
  count: 1
  evidence_en:
  - generally, given any quantum observable , by which we mean a self-adjoint operator [III.50] A acting on the space L 2
    ( R n ) of complex-valued square integrable
- target: field-partial-differential-equations
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“薛定谔方程”显式引用“偏微分方程（IV.12）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 309
  count: 1
  evidence_en:
  - equations studied in the field of partial differential equations [IV.12], and has applications to geometry, to spectral
    and scattering theory, and to integrable
math_content_version: 0.5.0
source_catalog_id: concept-schrodinger-equation
definition_count: 5
theory_statement_count: 9
formula_count: 60
concept_marker_count: 47
expanded_reference_count: 7
formula_confidence:
  high: 43
  medium: 12
  low: 5
---

# 薛定谔方程

> English: **Schrödinger Equation**

## 概览

描述量子态随时间演化或定态能级的线性偏微分方程。

## 知识地图坐标

- 类型：**数学概念**
- 分支：**数学物理**
- 原书位置：**III.83**
- 书中页码：**285**
- PDF 页码：**308**
- 作者：**Terence Tao**

## 核心问题

- 物理规律对应什么数学结构？
- 对称性带来哪些守恒量？

## 直接联系

- **归属** → **数学物理**：薛定谔方程在本图中主要归入数学物理。
- **由其生成** → **哈密顿量**：薛定谔演化由量子哈密顿算子生成。
- **书内交叉引用** → **微分**：原书在“薛定谔方程”中显式指向“微分”（聚合 1 次）。
- **书内交叉引用** → **爱因斯坦，1905**：原书在“薛定谔方程”中显式指向“爱因斯坦，1905”（聚合 1 次）。
- **书内交叉引用** → **傅里叶变换**：原书在“薛定谔方程”中显式指向“傅里叶变换”（聚合 1 次）。
- **书内交叉引用** → **哈密顿量**：原书在“薛定谔方程”中显式指向“哈密顿量”（聚合 1 次）。
- **书内交叉引用** → **厄米映射与自伴映射**：原书在“薛定谔方程”中显式指向“厄米映射与自伴映射”（聚合 1 次）。
- **书内交叉引用** → **线性算子及其性质**：原书在“薛定谔方程”中显式指向“线性算子及其性质”（聚合 1 次）。
- **书内交叉引用** → **偏微分方程**：原书在“薛定谔方程”中显式指向“偏微分方程”（聚合 1 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# 薛定谔方程：完整数学理论卡

> English: **The Schrödinger Equation**

## 来源与覆盖

- **原书位置:** III.83
- **数学分支:** math-physics
- **定义陈述:** 5
- **理论陈述:** 9
- **公式:** 60
- **概念标记:** 47
- **显式引用:** 7

## 严谨定义与定义性陈述

### D1. 相空间

- **英文术语:** phase space
- **证据位置:** PDF p.308-311; confidence `medium`

**中文结构化表述：** “相空间”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> (Eventually we shall observe the familiar law p(t) = mv(t), where v(t) = q ′ (t) is the velocity of the particle.) Thus, the state of this system at any given time t is described by the element (q(t), p(t)) of the space R n × R n, which is known as phase space.

### D2. 量子 observable

- **英文术语:** quantum observable
- **证据位置:** PDF p.308-311; confidence `medium`

**中文结构化表述：** “量子 observable”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> More generally, given any quantum observable, by which we mean a self-adjoint operator [III.50] A acting on the space L 2 (R n) of complex-valued square integrable (2) functions, we can define the average value ⟨ A(t) ⟩ of A 1.

### D3. 量子 ergodicity

- **英文术语:** quantum ergodicity
- **证据位置:** PDF p.308-311; confidence `medium`

**中文结构化表述：** “量子 ergodicity”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> For example, if the classical equations of motion have periodic solutions, then the Schrödinger equation often has nearly periodic solutions, whereas if the classical equations have very chaotic solutions, then the Schrödinger equation typically does as well (this phenomenon is known as quantum chaos or quantum ergodicity).

### D4. scattering amplitude 函数

- **英文术语:** scattering amplitude function
- **证据位置:** PDF p.308-311; confidence `medium`

**中文结构化表述：** “scattering amplitude 函数”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> If the potential function V decays sufficiently quickly at infinity, and k ∈ R n is a nonzero frequency vector, then, setting the energy level as E = ℏ 2 | k | 2 / 2 m, the timeindependent Schrödinger equation Hψ = Eψ admits solutions ψ(q) that behave asymptotically (as | q | →∞) as e i | k || q | q ψ(q) ≈ e i k · q + f | q |, k r (n - 1)/ 2 for some canonical function f : S n - 1 × R n → C, which is known as the scattering amplitude function.

### D5. scattering transform

- **英文术语:** scattering transform
- **证据位置:** PDF p.308-311; confidence `high`

**中文结构化表述：** “scattering transform”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> Such a localized function, exhibiting such “particle-like” behavior as having a reasonably well-defined position and velocity, is sometimes known as a “wave packet.” A typical solution of the Schrödinger equation does not behave like a wave packet, but can be decomposed as a superposition or linear combination of wave packets; such decompositions are a useful tool in analyzing general solutions of such equations. the potential V, and the map from V to f is known as the scattering transform.


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. equation-or-identity · PDF p.309 · `high`

$$
t A(q(t), p(t)) = {H, A}(q(t), p(t))
$$

- **原始转写:** `t A(q(t), p(t)) = {H, A}(q(t), p(t))`
- **英文上下文:** motion d (3) for any classical observable A : Rn× Rn→R, where
- **转写说明:** clean mathematical typography

### F2. mathematical-expression · PDF p.309 · `high`

$$
A :\mathbb{R}^{n} \times \mathbb{R}^{n} \to \mathbb{R}
$$

- **原始转写:** `A : Rn× Rn→R`
- **英文上下文:** for any classical observable A : Rn× Rn→R, where
- **转写说明:** clean mathematical typography

### F3. mathematical-expression · PDF p.309 · `medium`

$$
\partial A \partial H
$$

- **原始转写:** `∂A∂H`
- **英文上下文:** for any classical observable A : Rn× Rn→R, where ∂q-∂A {H, A} =∂H ∂p
- **转写说明:** fragment, residual prose, or long multi-line expression

### F4. mathematical-expression · PDF p.309 · `medium`

$$
\partial q-\partial A
$$

- **原始转写:** `∂q-∂A`
- **英文上下文:** (3) for any classical observable A : Rn× Rn→R, where ∂A ∂H
- **转写说明:** fragment, residual prose, or long multi-line expression

### F5. equation-or-identity · PDF p.309 · `high`

$$
{H, A} =\partial H\partial p \partial p\partial q
$$

- **原始转写:** `{H, A} =∂H∂p∂p∂q`
- **英文上下文:** ∂A ∂H is the Poisson bracket of H and A. Setting A = H, we have in particular the conservation-of-energy law:
- **转写说明:** clean mathematical typography

### F6. equation-or-identity · PDF p.309 · `high`

$$
H(q(t), p(t)) = E
$$

- **原始转写:** `H(q(t), p(t)) = E`
- **英文上下文:** is the Poisson bracket of H and A. Setting A = H, we have in particular the conservation-of-energy law: (4) for all t ∈R and some quantity E independent of t.
- **转写说明:** clean mathematical typography

### F7. mathematical-expression · PDF p.309 · `high`

$$
V :\mathbb{R}^{n} \to \mathbb{R}
$$

- **原始转写:** `V : Rn→R`
- **英文上下文:** V : Rn→R. To avoid technicalities we shall assume that
- **转写说明:** clean mathematical typography

### F8. equation-or-identity · PDF p.309 · `high`

$$
\langle \psi (t), \psi (t)\rangle = 1,
$$

- **原始转写:** `⟨ψ(t), ψ(t)⟩= 1,`
- **英文上下文:** to obey the normalization condition ⟨ψ(t), ψ(t)⟩= 1,
- **转写说明:** clean mathematical typography

### F9. mathematical-expression · PDF p.309 · `medium`

$$
\langle \cdot, \cdot \rangle
$$

- **原始转写:** `⟨·, ·⟩`
- **英文上下文:** where ⟨·, ·⟩denotes the inner product
- **转写说明:** fragment, residual prose, or long multi-line expression

### F10. mathematical-expression · PDF p.309 · `high`

$$
q(t) \in \mathbb{R}^{n}
$$

- **原始转写:** `q(t) ∈Rn`
- **英文上下文:** specific position q(t) ∈Rnand a specific momentum
- **转写说明:** clean mathematical typography

### F11. equation-or-identity · PDF p.309 · `high`

$$
\langle \phi, \psi \rangle =_{\mathbb{R} n} \phi (q)\psi (q) dq.
$$

- **原始转写:** `⟨φ, ψ⟩=Rn φ(q)ψ(q) dq.`
- **英文上下文:** to obey the normalization condition ⟨ψ(t), ψ(t)⟩= 1, where ⟨·, ·⟩denotes the inner product Unlike a classical particle, a wave function ψ(t) does not necessarily have a specific position q(t). However,
- **转写说明:** clean mathematical typography

### F12. mathematical-expression · PDF p.309 · `high`

$$
p(t) \in \mathbb{R}^{n}
$$

- **原始转写:** `p(t) ∈Rn`
- **英文上下文:** p(t) ∈Rnfor each time t. (Eventually we shall observe
- **转写说明:** clean mathematical typography

### F13. equation-or-identity · PDF p.309 · `high`

$$
p(t) = mv(t), \text{where} v(t) = q^{\\text{prime}}(t)
$$

- **原始转写:** `p(t) = mv(t), where v(t) = q′(t)`
- **英文上下文:** specific position q(t) ∈Rnand a specific momentum p(t) ∈Rnfor each time t. (Eventually we shall observe the velocity of the particle.) Thus, the state of this system at any given time t is described by the element
- **转写说明:** clean mathematical typography

### F14. definition · PDF p.309 · `medium`

$$
\langle q(t)\rangle
$$

- **原始转写:** `⟨q(t)⟩`
- **英文上下文:** it does have an average position ⟨q(t)⟩, defined as
- **转写说明:** fragment, residual prose, or long multi-line expression

### F15. mathematical-expression · PDF p.309 · `high`

$$
\mathbb{R}^{n} \times \mathbb{R}^{n}
$$

- **原始转写:** `Rn× Rn`
- **英文上下文:** the velocity of the particle.) Thus, the state of this system at any given time t is described by the element phase space. The energy of this state is described by the hamiltonian function [III.35] H : Rn× Rn→R
- **转写说明:** clean mathematical typography

### F16. mathematical-expression · PDF p.309 · `medium`

$$
(q(t), p(t))
$$

- **原始转写:** `(q(t), p(t))`
- **英文上下文:** the velocity of the particle.) Thus, the state of this system at any given time t is described by the element phase space. The energy of this state is described by the hamiltonian function [III.35] H : Rn× Rn→R
- **转写说明:** fragment, residual prose, or long multi-line expression

### F17. definition · PDF p.309 · `high`

$$
q_{\mathbb{R} n}|\psi (t, q)|^{2} dq.
$$

- **原始转写:** `Rn q|ψ(t, q)|2 dq.`
- **英文上下文:** not necessarily have a specific position q(t). However, it does have an average position ⟨q(t)⟩, defined as ⟨q(t)⟩= ⟨Qψ(t), ψ(t)⟩= Here, we have written ψ(t, q) for the value of ψ(t) at
- **转写说明:** clean mathematical typography

### F18. definition · PDF p.309 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
⟨q(t)⟩= ⟨Q\psi (t), \psi (t)⟩=
```

- **原始转写:** `⟨q(t)⟩= ⟨Qψ(t), ψ(t)⟩=`
- **英文上下文:** it does have an average position ⟨q(t)⟩, defined as Rn q|ψ(t, q)|2 dq. Here, we have written ψ(t, q) for the value of ψ(t) at the point q, and Q is the position operator, defined
- **转写说明:** expression appears truncated

### F19. mathematical-expression · PDF p.309 · `high`

$$
H :\mathbb{R}^{n} \times \mathbb{R}^{n} \to \mathbb{R}
$$

- **原始转写:** `H : Rn× Rn→R`
- **英文上下文:** the hamiltonian function [III.35] H : Rn× Rn→R
- **转写说明:** clean mathematical typography

### F20. definition · PDF p.309 · `high`

$$
(Q\psi )(t, q) = q\psi (t, q)
$$

- **原始转写:** `(Qψ)(t, q) = qψ(t, q)`
- **英文上下文:** Here, we have written ψ(t, q) for the value of ψ(t) at the point q, and Q is the position operator, defined that multiplies pointwise by q. Similarly, while ψ does not have a specific momentum p(t), it does have an
- **转写说明:** clean mathematical typography

### F21. definition · PDF p.309 · `high`

$$
H(q, p) = |2pm|^{2} + V(q)._{2}m|v|_{2}
$$

- **原始转写:** `H(q, p) = |2pm|2+ V(q).2m|v|2`
- **英文上下文:** the hamiltonian function [III.35] H : Rn× Rn→R on phase space, defined in this case by (Physically, the quantity |p|2/2m =1 kinetic energy, while V(q) represents potential energy.)
- **转写说明:** clean mathematical typography

### F22. definition · PDF p.309 · `medium`

$$
\langle p(t)\rangle
$$

- **原始转写:** `⟨p(t)⟩`
- **英文上下文:** average momentum ⟨p(t)⟩, defined as
- **转写说明:** fragment, residual prose, or long multi-line expression

### F23. definition · PDF p.309 · `high`

$$
\langle p(t)\rangle = \langle P\psi (t), \psi (t)\rangle =ℏ
$$

- **原始转写:** `⟨p(t)⟩= ⟨Pψ(t), ψ(t)⟩=ℏ`
- **英文上下文:** not have a specific momentum p(t), it does have an average momentum ⟨p(t)⟩, defined as Rn(∇qψ(t, q))ψ(t, q) dq, i
- **转写说明:** clean mathematical typography

### F24. definition · PDF p.309 · `high`

$$
(_{\mathbb{R} n}\nabla _{q}\psi (t, q))\psi (t, q) dq,
$$

- **原始转写:** `Rn(∇qψ(t, q))ψ(t, q) dq,`
- **英文上下文:** average momentum ⟨p(t)⟩, defined as ⟨p(t)⟩= ⟨Pψ(t), ψ(t)⟩=ℏ i where the momentum operator P is defined by Planck’s
- **转写说明:** clean mathematical typography

### F25. equation-or-identity · PDF p.309 · `high`

$$
q^{\\text{prime}}(t) =\partial H
$$

- **原始转写:** `q′(t) =∂H`
- **英文上下文:** The system then evolves according to Hamilton’s equations of motion: p′(t) = -∂H ∂p,
- **转写说明:** clean mathematical typography

### F26. equation-or-identity · PDF p.309 · `high`

$$
\partial p, p^{\\text{prime}}(t) = -\partial H
$$

- **原始转写:** `∂p,p′(t) = -∂H`
- **英文上下文:** tions of motion: q′(t) =∂H ∂q, where we keep in mind that p and q are vectors, so that
- **转写说明:** clean mathematical typography

### F27. mathematical-expression · PDF p.309 · `medium`

$$
\partial q,
$$

- **原始转写:** `∂q,`
- **英文上下文:** p′(t) = -∂H ∂p, where we keep in mind that p and q are vectors, so that these derivatives are gradients [I.3 §5.3]. Hamilton’s
- **转写说明:** fragment, residual prose, or long multi-line expression

### F28. equation-or-identity · PDF p.309 · `high`

$$
P\psi (t, q) =ℏi\nabla _{q}\psi (t, q).
$$

- **原始转写:** `Pψ(t, q) =ℏi∇qψ(t, q).`
- **英文上下文:** (1) law Note that the vector ⟨p(t)⟩is real-valued because all the components of P are self-adjoint [III.50 §3.2]. More
- **转写说明:** clean mathematical typography

### F29. mathematical-expression · PDF p.309 · `high`

$$
L^{2}(\mathbb{R}^{n})
$$

- **原始转写:** `L2(Rn)`
- **英文上下文:** the space L2(Rn) of complex-valued square integrable
- **转写说明:** clean mathematical typography

### F30. equation-or-identity · PDF p.309 · `high`

$$
q^{\\text{prime}}(t) =1
$$

- **原始转写:** `q′(t) =1`
- **英文上下文:** but in our specific case of a particle in a “potential well,” they become p′(t) = -∇V(q). m p(t),
- **转写说明:** clean mathematical typography

### F31. equation-or-identity · PDF p.309 · `high`

$$
m p(t), p^{\\text{prime}}(t) = -\nabla V(q).
$$

- **原始转写:** `m p(t),p′(t) = -∇V(q).`
- **英文上下文:** they become q′(t) =1 The first equation is asserting that p = mv, while the second equation is basically Newton’s second law of
- **转写说明:** clean mathematical typography

### F32. definition · PDF p.309 · `medium`

$$
\langle A(t)\rangle
$$

- **原始转写:** `⟨A(t)⟩`
- **英文上下文:** functions, we can define the average value ⟨A(t)⟩of A
- **转写说明:** fragment, residual prose, or long multi-line expression

### F33. equation-or-identity · PDF p.309 · `high`

$$
p = mv
$$

- **原始转写:** `p = mv`
- **英文上下文:** The first equation is asserting that p = mv, while the
- **转写说明:** clean mathematical typography

### F34. equation-or-identity · PDF p.310 · `high`

$$
\psi (t, q) = e^{( i / ℏ )L(t)} e^{( i / ℏ )p(t) \cdot (q - q(t))} \varphi (q -q(t)),
$$

- **原始转写:** `ψ(t, q) = e(i/ℏ)L(t)e(i/ℏ)p(t)·(q-q(t))ϕ(q -q(t)),`
- **英文上下文:** family of approximate solutions ψ(t) to Schrödinger’s general solutions of such equations. t p(s)2
- **转写说明:** clean mathematical typography

### F35. equation-or-identity · PDF p.310 · `high`

$$
\langle A(t)\rangle = \langle A\psi (t), \psi (t)\rangle.
$$

- **原始转写:** `⟨A(t)⟩= ⟨Aψ(t), ψ(t)⟩.`
- **英文上下文:** equation, for instance by the formula2 at time t by the formula where The analogue of Hamilton’s equations of motion (1) is
- **转写说明:** clean mathematical typography

### F36. mathematical-expression · PDF p.310 · `high`

$$
p(s)^{2} -V(q(s)) ds
$$

- **原始转写:** `p(s)2-V(q(s)) ds`
- **英文上下文:** ψ(t, q) = e(i/ℏ)L(t)e(i/ℏ)p(t)·(q-q(t))ϕ(q -q(t)), t L(t) = 2m
- **转写说明:** clean mathematical typography

### F37. equation-or-identity · PDF p.310 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
L(t) =
```

- **原始转写:** `L(t) =`
- **英文上下文:** p(s)2 -V(q(s)) ds 2m Rn |ϕ(q)|2 dq = 1.
- **转写说明:** expression appears truncated

### F38. equation-or-identity · PDF p.310 · `high`

$$
ℏ\partial \psi \partial t= H\psi,
$$

- **原始转写:** `ℏ∂ψ∂t= Hψ,`
- **英文上下文:** The analogue of Hamilton’s equations of motion (1) is now the time-dependent Schrödinger equation: (5) function that is normalized in the sense that
- **转写说明:** clean mathematical typography

### F39. equation-or-identity · PDF p.310 · `high`

$$
|_{\mathbb{R} n}\varphi (q)|^{2} dq = 1.
$$

- **原始转写:** `Rn |ϕ(q)|2 dq = 1.`
- **英文上下文:** L(t) = 2m ei|k||q| q
- **转写说明:** clean mathematical typography

### F40. equation-or-identity · PDF p.310 · `high`

$$
H = |2Pm|^{2} + V(Q).
$$

- **原始转写:** `H = |2Pm|2+ V(Q).`
- **英文上下文:** classical one. More precisely, One can verify that ψ solves (5) except for some errors that are small when ℏis small. In physics, this fact is an example of the correspondence principle, which
- **转写说明:** clean mathematical typography

### F41. equation-or-identity · PDF p.310 · `high`

$$
ℏ\partial \psi \partial t (t, q) == - H\psi (t, q)2ℏm^{2}\Delta _{q}\psi (t, q) + V(q)\psi (t, q),
$$

- **原始转写:** `ℏ∂ψ∂t (t, q) == - Hψ(t, q)2ℏm2Δqψ(t, q) + V(q)ψ(t, q),`
- **英文上下文:** In other words, we have asserts that classical mechanics can be used to approxtions ϕ). In mathematics (and more precisely in the where
- **转写说明:** clean mathematical typography

### F42. equation-or-identity · PDF p.310 · `high`

$$
\Delta _{q}\psi =_{j = 1} \partial \partial q^{2}\psi _{2}
$$

- **原始转写:** `Δqψ =j=1∂∂q2ψ2`
- **英文上下文:** n \sum ior of Hamilton’s equations of motion in order to is the Laplacian of ψ. The analogue of Poisson’s equa-
- **转写说明:** clean mathematical typography

### F43. mathematical-expression · PDF p.310 · `medium`

$$
ℏ[H(t), A(t)]
$$

- **原始转写:** `ℏ[H(t), A(t)]`
- **英文上下文:** then the Schrödinger equation often has nearly peridt⟨A(t)⟩= (6) odic solutions, whereas if the classical equations have
- **转写说明:** fragment, residual prose, or long multi-line expression

### F44. equation-or-identity · PDF p.310 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
t⟨A(t)⟩=
```

- **原始转写:** `t⟨A(t)⟩=`
- **英文上下文:** d then the Schrödinger equation often has nearly peri- ℏ[H(t), A(t)] (6)
- **转写说明:** expression appears truncated

### F45. equation-or-identity · PDF p.310 · `high`

$$
[A, B] = AB -BA
$$

- **原始转写:** `[A, B] = AB -BA`
- **英文上下文:** for any observable A, where [A, B] = AB -BA is the
- **转写说明:** clean mathematical typography

### F46. mathematical-expression · PDF p.310 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
/ℏ)[A, B]
```

- **原始转写:** `/ℏ)[A, B]`
- **英文上下文:** (i/ℏ)[A, B] is occasionally referred to as the quantum
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F47. equation-or-identity · PDF p.310 · `high`

$$
\psi (t, q) = e^{(E/ i ℏ )t} \psi (0, q)
$$

- **原始转写:** `ψ(t, q) = e(E/iℏ)tψ(0, q)`
- **英文上下文:** If the quantum state ψ oscillates in time accordfor illustration, namely that of scattering theory. If the potential function V decays sufficiently quickly at infinreal number E (known as the energy level or eigen-
- **转写说明:** clean mathematical typography

### F48. mathematical-expression · PDF p.310 · `high`

$$
k \in \mathbb{R}^{n}
$$

- **原始转写:** `k ∈Rn`
- **英文上下文:** ity, and k ∈Rnis a nonzero frequency vector, then,
- **转写说明:** clean mathematical typography

### F49. equation-or-identity · PDF p.310 · `high`

$$
E = ℏ^{2}|k|^{2}/2m
$$

- **原始转写:** `E = ℏ2|k|2/2m`
- **英文上下文:** setting the energy level as E = ℏ2|k|2/2m, the time-
- **转写说明:** clean mathematical typography

### F50. equation-or-identity · PDF p.310 · `high`

$$
H\psi = E\psi
$$

- **原始转写:** `Hψ = Eψ`
- **英文上下文:** independent Schrödinger equation Hψ = Eψ admits
- **转写说明:** clean mathematical typography

### F51. equation-or-identity · PDF p.310 · `high`

$$
H\psi (t) = E\psi (t)
$$

- **原始转写:** `Hψ(t) = Eψ(t)`
- **英文上下文:** equation: independent Schrödinger equation Hψ = Eψ admits for all times t (7)
- **转写说明:** clean mathematical typography

### F52. mathematical-expression · PDF p.310 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
|q| \to \infty )
```

- **原始转写:** `|q| →∞)`
- **英文上下文:** solutions ψ(q) that behave asymptotically (as |q| →∞)
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F53. mathematical-expression · PDF p.310 · `medium`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
|k||q|
```

- **原始转写:** `|k||q|`
- **英文上下文:** 2m Rn |ϕ(q)|2 dq = 1. q ψ(q) ≈eik·q+ f
- **转写说明:** fragment, residual prose, or long multi-line expression

### F54. mathematical-expression · PDF p.310 · `high`

$$
\psi (q) \approx e^{i k \cdot q} + f
$$

- **原始转写:** `ψ(q) ≈eik·q+ f`
- **英文上下文:** ei|k||q| q |q|, k r(n-1)/2
- **转写说明:** clean mathematical typography

### F55. mathematical-expression · PDF p.310 · `high`

$$
|q|, k r^{(n - 1 )/ 2}
$$

- **原始转写:** `|q|, kr(n-1)/2`
- **英文上下文:** q ψ(q) ≈eik·q+ f
- **转写说明:** clean mathematical typography

### F56. mathematical-expression · PDF p.310 · `high`

$$
f : S^{n - 1} \times \mathbb{R}^{n} \to \mathbb{C}
$$

- **原始转写:** `f : Sn-1×Rn→C`
- **英文上下文:** for some canonical function f : Sn-1×Rn→C, which is
- **转写说明:** clean mathematical typography

### F57. equation-or-identity · PDF p.310 · `high`

$$
t\langle q(t)\rangle = 1
$$

- **原始转写:** `t⟨q(t)⟩= 1`
- **英文上下文:** 2. Intuitively, this function ψ(t, q) is localized in position near q(t) d and localized in momentum near p(t), and is thus localized near
- **转写说明:** clean mathematical typography

### F58. mathematical-expression · PDF p.310 · `medium`

$$
m\langle p(t)\rangle,
$$

- **原始转写:** `m⟨p(t)⟩,`
- **英文上下文:** d and localized in momentum near p(t), and is thus localized near dt⟨p(t)⟩= -⟨∇qV(q)(t)⟩, (q(t), p(t)) in phase space. Such a localized function, exhibiting such
- **转写说明:** fragment, residual prose, or long multi-line expression

### F59. definition · PDF p.310 · `high`

$$
t\langle p(t)\rangle = -\langle \nabla _{q}V(q)(t)\rangle,
$$

- **原始转写:** `t⟨p(t)⟩= -⟨∇qV(q)(t)⟩,`
- **英文上下文:** and localized in momentum near p(t), and is thus localized near m⟨p(t)⟩, (q(t), p(t)) in phase space. Such a localized function, exhibiting such “particle-like” behavior as having a reasonably well-defined position
- **转写说明:** clean mathematical typography

### F60. mathematical-expression · PDF p.310 · `medium`

$$
t \mapsto (q(t), p(t))
$$

- **原始转写:** `t ↦(q(t), p(t))`
- **英文上下文:** classical solution t ↦(q(t), p(t)) to Hamilton’s equa-
- **转写说明:** fragment, residual prose, or long multi-line expression


## 定理、命题与理论陈述

### T1. 理论陈述 · PDF p.308-311 · `high`

**中文导读：** 这是“薛定谔方程”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> (Eventually we shall observe the familiar law p(t) = mv(t), where v(t) = q ′ (t) is the velocity of the particle.) Thus, the state of this system at any given time t is described by the element (q(t), p(t)) of the space R n × R n, which is known as phase space.

### T2. 理论陈述 · PDF p.308-311 · `high`

**中文导读：** 这是“薛定谔方程”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Hamilton’s equations of motion are valid for any classical system, but in our specific case of a particle in a “potential well,” they become q ′ (t) = 1 p ′ (t) = -∇ V(q). m p(t), The first equation is asserting that p = mv, while the second equation is basically Newton’s second law of motion.

### T3. 理论陈述 · PDF p.308-311 · `high`

**中文导读：** 这是“薛定谔方程”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Setting A = H, we have in particular the conservation-of-energy law : H(q(t), p(t)) = E (4) for all t ∈ R and some quantity E independent of t.

### T4. 理论陈述 · PDF p.308-311 · `high`

**中文导读：** 这是“薛定谔方程”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Similarly, while ψ does not have a specific momentum p(t), it does have an average momentum ⟨ p(t) ⟩, defined as ⟨ p(t) ⟩= ⟨ Pψ(t), ψ(t) ⟩= ℏ R n (∇ q ψ(t, q))ψ(t, q) d q, i where the momentum operator P is defined by Planck’s (1) law Pψ(t, q) = ℏ i ∇ q ψ(t, q).

### T5. 公式性陈述 · PDF p.308-311 · `medium`

**中文导读：** 这是“薛定谔方程”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> The Schrödinger Equation at time t by the formula ⟨ A(t) ⟩= ⟨ Aψ(t), ψ(t) ⟩.

### T6. 公式性陈述 · PDF p.308-311 · `medium`

**中文导读：** 这是“薛定谔方程”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> (The quantity (i / ℏ)[A, B] is occasionally referred to as the quantum Poisson bracket of A and B.) If the quantum state ψ oscillates in time according to the formula ψ(t, q) = e (E/ i ℏ)t ψ(0, q) for some real number E (known as the energy level or eigenvalue), then one has the time-independent Schrödinger equation : Hψ(t) = Eψ(t) for all times t (7) (compare this with (4)).

### T7. 公式性陈述 · PDF p.308-311 · `medium`

**中文导读：** 这是“薛定谔方程”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Also, given any classical solution t ↦ (q(t), p(t)) to Hamilton’s equation of motion, one can construct a corresponding family of approximate solutions ψ(t) to Schrödinger’s equation, for instance by the formula 2 ψ(t, q) = e (i / ℏ)L(t) e (i / ℏ)p(t) · (q - q(t)) ϕ(q - q(t)), where t p(s) 2 - V(q(s)) d s L(t) = 2 m is the classical action and ϕ is any slowly varying function that is normalized in the sense that R n | ϕ(q) | 2 d q = 1.

### T8. 理论陈述 · PDF p.308-311 · `medium`

**中文导读：** 这是“薛定谔方程”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> In physics, this fact is an example of the correspondence principle, which asserts that classical mechanics can be used to approximate quantum mechanics accurately if Planck’s constant is small and one is working at macroscopic scales (which is what allows us to use slowly varying functions ϕ).

### T9. 理论陈述 · PDF p.308-311 · `medium`

**中文导读：** 这是“薛定谔方程”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> In mathematics (and more precisely in the fields of microlocal analysis and semi-classical analysis), there are a number of formalizations of this principle that allow us to use knowledge about the behavior of Hamilton’s equations of motion in order to analyze the Schrödinger equation.


## 数学概念清单

- **Terence Tao — Terence Tao** · PDF p.308
- **相空间 — phase space** · PDF p.309
- **能量 — energy** · PDF p.309
- **Hamilton’s equa — Hamilton’s equa-** · PDF p.309
- **motion的tions — tions of motion** · PDF p.309
- **Poisson’s 方程 — Poisson’s equation of** · PDF p.309
- **motion — motion** · PDF p.309
- **经典 observable — classical observable** · PDF p.309
- **Poisson bracket — Poisson bracket** · PDF p.309
- **conservation-of-energy law — conservation-of-energy law** · PDF p.309
- **Planck’s constant — Planck’s constant** · PDF p.309
- **wave 函数 — wave function** · PDF p.309
- **average position — average position** · PDF p.309
- **position 算子 — position operator** · PDF p.309
- **average momentum — average momentum** · PDF p.309
- **momentum 算子 — momentum operator** · PDF p.309
- **Planck’s — Planck’s** · PDF p.309
- **law — law** · PDF p.309
- **量子 observable — quantum observable** · PDF p.309
- **average 值 — average value** · PDF p.309
- **time-dependent 薛定谔方程 — time-dependent Schrödinger equation** · PDF p.310
- **经典 action — classical action** · PDF p.310
- **correspondence 原理 — correspondence principle** · PDF p.310
- **microlocal 分析 — microlocal analysis** · PDF p.310
- **semi-classical analy — semi-classical analy-** · PDF p.310
- **sis — sis** · PDF p.310
- **Laplacian — Laplacian** · PDF p.310
- **Heisenberg 方程 — Heisenberg equation** · PDF p.310
- **commutator — commutator** · PDF p.310
- **Lie bracket — Lie bracket** · PDF p.310
- **量子 chaos — quantum chaos** · PDF p.310
- **量子 ergodicity — quantum ergodicity** · PDF p.310
- **量子 — quantum** · PDF p.310
- **scattering 理论 — scattering theory** · PDF p.310
- **能量 level — energy level** · PDF p.310
- **eigen — eigen-** · PDF p.310
- **值 — value** · PDF p.310
- **time-independent Schrödinger — time-independent Schrödinger** · PDF p.310
- **方程 — equation** · PDF p.310
- **spectral 理论 — spectral theory** · PDF p.310
- **scattering amplitude 函数 — scattering amplitude function** · PDF p.310
- **superposition — superposition** · PDF p.310
- **线性 combination — linear combination** · PDF p.310
- **approximate — approximate** · PDF p.310
- **scattering transform — scattering transform** · PDF p.311
- **integrable — integrable** · PDF p.311
- **系统 — systems** · PDF p.311

## 展开的原书交叉引用

### R1. Differentiation (I.3 §5.3)

- **对应英文:** Differentiation
- **图谱节点:** `section-article-i-3-some-fundamental-mathematical-definitions-5-3-differentiation-fb9ce5a`
- **出现次数:** 1
- **证据 PDF 页:** 309
> 原文在 PDF 第 309 页显式引用“Differentiation（I.3 §5.3）”。

### R2. 傅里叶变换 (III.27)

- **对应英文:** The Fourier Transform
- **图谱节点:** `concept-fourier-transform`
- **出现次数:** 1
- **证据 PDF 页:** 311
> 原文在 PDF 第 311 页显式引用“傅里叶变换（III.27）”。

### R3. 哈密顿量 (III.35)

- **对应英文:** Hamiltonians
- **图谱节点:** `concept-hamiltonians`
- **出现次数:** 1
- **证据 PDF 页:** 309
> 原文在 PDF 第 309 页显式引用“哈密顿量（III.35）”。

### R4. 线性算子及其性质 (III.50)

- **对应英文:** Linear Operators and Their Properties
- **图谱节点:** `concept-linear-operators`
- **出现次数:** 1
- **证据 PDF 页:** 309
> 原文在 PDF 第 309 页显式引用“线性算子及其性质（III.50）”。

### R5. Hermitian and Self-Adjoint Maps (III.50 §3.2)

- **对应英文:** Hermitian and Self-Adjoint Maps
- **图谱节点:** `section-concept-linear-operators-3-2-hermitian-and-self-adjoint-maps-9c21180`
- **出现次数:** 1
- **证据 PDF 页:** 309
> 原文在 PDF 第 309 页显式引用“Hermitian and Self-Adjoint Maps（III.50 §3.2）”。

### R6. 偏微分方程 (IV.12)

- **对应英文:** Partial Differential Equations
- **图谱节点:** `field-partial-differential-equations`
- **出现次数:** 1
- **证据 PDF 页:** 309
> 原文在 PDF 第 309 页显式引用“偏微分方程（IV.12）”。

### R7. Einstein, 1905 (IV.13 §1.1)

- **对应英文:** Einstein, 1905
- **图谱节点:** `section-field-general-relativity-1-1-einstein-1905-f34c6a2`
- **出现次数:** 1
- **证据 PDF 页:** 311
> 原文在 PDF 第 311 页显式引用“Einstein, 1905（IV.13 §1.1）”。


## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
