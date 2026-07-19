---
id: concept-hamiltonians
lang: cn
name: 哈密顿量
name_other: Hamiltonians
name_cn: 哈密顿量
name_en: Hamiltonians
kind: concept
kind_label: 数学概念
branch: math-physics
branch_name: 数学物理
summary: 描述系统能量并生成经典或量子演化的函数或算子。
summary_cn: 描述系统能量并生成经典或量子演化的函数或算子。
summary_en: Hamiltonians is presented as a central concept associated with Mathematical Physics. The knowledge card records
  its mathematical role, motivating questions, representative structure, and links to neighboring topics.
intuition: ''
objects:
- Terence Tao
- microstate
- moment 映射
- observables
- pseudo-differential
- 算子
key_ideas: []
questions:
- 物理规律对应什么数学结构？
- 对称性带来哪些守恒量？
section: III.35
book_page: 215
book_page_end: 216
pdf_page: 238
pdf_page_end: 239
author: Terence Tao
status: null
status_cn: null
status_en: null
level: 2
value: 3.2
color: '#f97316'
keywords:
- 哈密顿量
- Hamiltonians
- III.35
- 数学物理
- Mathematical Physics
- Terence Tao
- microstate
- moment 映射
- observables
- pseudo-differential
- 算子
source_synopsis_en: Hamiltonians is presented as a central concept associated with Mathematical Physics. The knowledge card
  records its mathematical role, motivating questions, representative structure, and links to neighboring topics.
outline: []
parent: null
parent_article: null
content_status: deep-source-theory-card
translation_quality: curated
source_kind: null
source_sha256: 8eeee450e0eabdc9533d5fc78f44dbd289c182eedd8a0b2f0c0a99f4d7d408ba
source_character_count: null
content_path: cn/math-physics/concept-hamiltonians.md
relations:
- target: branch-math-physics
  type: belongs_to
  label: 归属
  note: 哈密顿量在本图中主要归入数学物理。
  directed: true
  weight: 0.55
  hidden: true
  layer: curated
- target: concept-symplectic-manifolds
  type: generates_flow
  label: 生成演化
  note: 哈密顿量在辛流形上生成哈密顿向量场与演化。
  directed: true
  weight: 1.0
  hidden: false
  layer: curated
- target: section-concept-symplectic-manifolds-2-1-hamilton-s-equations-fd21cab
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“哈密顿量”显式引用“Hamilton’s Equations（III.88 §2.1）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 239
  count: 1
  evidence_en:
  - mirror symmetry [IV.16 §§2.1.3, 2.2.1], and symplectic manifolds [III.88 §2.1].
- target: concept-linear-operators
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“哈密顿量”显式引用“线性算子及其性质（III.50）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 239
  count: 1
  evidence_en:
  - In (nonrelativistic) quantum mechanics, the Hamiltonian H becomes a linear operator [III.50] (which is often a formal
    combination of the position operators
- target: field-mirror-symmetry
  type: cross_reference
  label: 书内交叉引用
  note: 原书在“哈密顿量”中显式指向“镜像对称”（聚合 1 次）。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 239
  count: 1
- target: section-field-vertex-operator-algebras-2-1-physics-101-31da3df
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“哈密顿量”显式引用“Physics 101（IV.17 §2.1）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 239
  count: 1
  evidence_en:
  - Mathematical Concepts See also vertex operator algebras [IV.17 §2.1], mirror symmetry [IV.16 §§2.1.3, 2.2.1], and symplec-
- target: concept-schrodinger-equation
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“哈密顿量”显式引用“薛定谔方程（III.83）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 239
  count: 1
  evidence_en:
  - 'tion ψ of the system then evolves according to the schrödinger equation [III.83]: i ℏ d'
math_content_version: 0.5.0
source_catalog_id: concept-hamiltonians
definition_count: 0
theory_statement_count: 0
formula_count: 6
concept_marker_count: 6
expanded_reference_count: 4
formula_confidence:
  medium: 3
  high: 3
---

# 哈密顿量

> English: **Hamiltonians**

## 概览

描述系统能量并生成经典或量子演化的函数或算子。

## 知识地图坐标

- 类型：**数学概念**
- 分支：**数学物理**
- 原书位置：**III.35**
- 书中页码：**215**
- PDF 页码：**238**
- 作者：**Terence Tao**

## 核心问题

- 物理规律对应什么数学结构？
- 对称性带来哪些守恒量？

## 直接联系

- **归属** → **数学物理**：哈密顿量在本图中主要归入数学物理。
- **生成演化** → **辛流形**：哈密顿量在辛流形上生成哈密顿向量场与演化。
- **书内交叉引用** → **哈密顿方程**：原书在“哈密顿量”中显式指向“哈密顿方程”（聚合 1 次）。
- **书内交叉引用** → **线性算子及其性质**：原书在“哈密顿量”中显式指向“线性算子及其性质”（聚合 1 次）。
- **书内交叉引用** → **镜像对称**：原书在“哈密顿量”中显式指向“镜像对称”（聚合 1 次）。
- **书内交叉引用** → **物理学基础**：原书在“哈密顿量”中显式指向“物理学基础”（聚合 1 次）。
- **书内交叉引用** → **薛定谔方程**：原书在“哈密顿量”中显式指向“薛定谔方程”（聚合 1 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# 哈密顿量：完整数学理论卡

> English: **Hamiltonians**

## 来源与覆盖

- **原书位置:** III.35
- **数学分支:** math-physics
- **定义陈述:** 0
- **理论陈述:** 0
- **公式:** 6
- **概念标记:** 6
- **显式引用:** 4

## 严谨定义与定义性陈述

本条目未检测到显式定义句；请结合下方理论陈述与公式阅读。

## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. mathematical-expression · PDF p.239 · `medium`

$$
(q, p) \mapsto H(q, p)
$$

- **原始转写:** `(q, p) ↦H(q, p)`
- **英文上下文:** is a function (q, p) ↦H(q, p) of the positions q and
- **转写说明:** fragment, residual prose, or long multi-line expression

### F2. equation-or-identity · PDF p.239 · `high`

$$
t= \partial H
$$

- **原始转写:** `t= ∂H`
- **英文上下文:** momenta p of the system, which then evolve according to Hamilton’s equations: dp dt= -∂H
- **转写说明:** clean mathematical typography

### F3. equation-or-identity · PDF p.239 · `high`

$$
t= -\partial H
$$

- **原始转写:** `t= -∂H`
- **英文上下文:** dt= ∂H dp dq ∂p,
- **转写说明:** clean mathematical typography

### F4. mathematical-expression · PDF p.239 · `medium`

$$
\partial p,
$$

- **原始转写:** `∂p,`
- **英文上下文:** dt= -∂H dq ∂q. In (nonrelativistic) quantum mechanics, the Hamilto-
- **转写说明:** fragment, residual prose, or long multi-line expression

### F5. mathematical-expression · PDF p.239 · `medium`

$$
\partial q.
$$

- **原始转写:** `∂q.`
- **英文上下文:** dq ∂p, In (nonrelativistic) quantum mechanics, the Hamiltonian H becomes a linear operator [III.50] (which is
- **转写说明:** fragment, residual prose, or long multi-line expression

### F6. equation-or-identity · PDF p.239 · `high`

$$
t \psi = H\psi.
$$

- **原始转写:** `t ψ = Hψ.`
- **英文上下文:** schrödinger equation [III.83]: iℏd In statistical mechanics, the Hamiltonian H is a function of the microscopic state (or microstate) of a system,
- **转写说明:** clean mathematical typography


## 定理、命题与理论陈述

本条目未检测到显式定理性陈述。

## 数学概念清单

- **Terence Tao — Terence Tao** · PDF p.238
- **microstate — microstate** · PDF p.239
- **moment 映射 — moment maps** · PDF p.239
- **observables — observables** · PDF p.239
- **pseudo-differential — pseudo-differential** · PDF p.239
- **算子 — operators** · PDF p.239

## 展开的原书交叉引用

### R1. 线性算子及其性质 (III.50)

- **对应英文:** Linear Operators and Their Properties
- **图谱节点:** `concept-linear-operators`
- **出现次数:** 1
- **证据 PDF 页:** 239
> 原文在 PDF 第 239 页显式引用“线性算子及其性质（III.50）”。

### R2. 薛定谔方程 (III.83)

- **对应英文:** The Schrödinger Equation
- **图谱节点:** `concept-schrodinger-equation`
- **出现次数:** 1
- **证据 PDF 页:** 239
> 原文在 PDF 第 239 页显式引用“薛定谔方程（III.83）”。

### R3. Hamilton’s Equations (III.88 §2.1)

- **对应英文:** Hamilton’s Equations
- **图谱节点:** `section-concept-symplectic-manifolds-2-1-hamilton-s-equations-fd21cab`
- **出现次数:** 1
- **证据 PDF 页:** 239
> 原文在 PDF 第 239 页显式引用“Hamilton’s Equations（III.88 §2.1）”。

### R4. Physics 101 (IV.17 §2.1)

- **对应英文:** Physics 101
- **图谱节点:** `section-field-vertex-operator-algebras-2-1-physics-101-31da3df`
- **出现次数:** 1
- **证据 PDF 页:** 239
> 原文在 PDF 第 239 页显式引用“Physics 101（IV.17 §2.1）”。


## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
