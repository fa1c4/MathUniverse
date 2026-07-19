---
id: section-application-chemistry-2-1-description-of-crystal-structure-6955ffa
lang: cn
name: 晶体结构的描述
name_other: Description of Crystal Structure
name_cn: 晶体结构的描述
name_en: Description of Crystal Structure
kind: section
kind_label: 原文章节
branch: applications
branch_name: 跨学科应用
summary: 本节围绕“晶体结构的描述”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“数学与化学”以及跨学科应用知识体系中的位置。
summary_cn: 本节围绕“晶体结构的描述”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“数学与化学”以及跨学科应用知识体系中的位置。
summary_en: Within “Mathematics and Chemistry,” this section develops the topic's definitions, questions, examples, and conceptual
  relationships for “Description of Crystal Structure.” It is indexed as part of Applications & Interdisciplinary Mathematics
  and connected to the source hierarchy and every explicit cross-reference detected in the book.
intuition: ''
objects:
- Crystal 结构
- 空间群
- Bravais 格
- crys
- tallographic 点群
- quasi
- crystals
- Pisot 数
- Salem 数
- hierarchy
- 信息
- metastable
- decagonal quasicrystals
- 相问题
- inverse 问题
- Voronoi diagram
- order
- Delaunay triangulation
key_ideas: []
questions:
- 现实系统如何建模？
- 模型的假设和误差是什么？
- 数学结构如何产生可操作结论？
section: VII.1 §2.1
book_page: 828
book_page_end: 830
pdf_page: 851
pdf_page_end: 853
author: Jacek Klinowski and Alan L. Mackay
status: null
status_cn: null
status_en: null
level: 4
value: 1.9200000000000002
color: '#84cc16'
keywords:
- 晶体结构的描述
- Description of Crystal Structure
- VII.1 §2.1
- 数学与化学
- Mathematics and Chemistry
- Crystal 结构
- 空间群
- Bravais 格
- crys
- tallographic 点群
- quasi
- crystals
- Pisot 数
- Salem 数
- hierarchy
- 信息
- metastable
- decagonal quasicrystals
- 相问题
- inverse 问题
- Voronoi diagram
- order
- Delaunay triangulation
source_synopsis_en: ''
outline: []
parent: section-application-chemistry-2-structure-64cb47c
parent_article: application-chemistry
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: 33b17d69dd6e96b721d4b495672c112a8408ff45075bb35dd5a35594fcdc889d
source_character_count: 9921
content_path: cn/applications/section-application-chemistry-2-1-description-of-crystal-structure-6955ffa.md
relations:
- target: section-application-chemistry-2-structure-64cb47c
  type: belongs_to
  label: 归属
  note: “晶体结构的描述”是“结构”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: section-field-algebraic-numbers-11-algebraic-numbers-and-algebraic-integers-48954fc
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“晶体结构的描述”显式引用“Algebraic Numbers and Algebraic Integers（IV.1 §11）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 851
  count: 1
  evidence_en:
  - i = 2 , . . . , m . A real quadratic algebraic integer [IV.1 §11] greater than 1 and of degree 2 or 3 is a Pisot number
    if its norm is equal to ± 1. The golden ratio is
- target: concept-fft
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“晶体结构的描述”显式引用“快速傅里叶变换（III.26）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 851
  count: 1
  evidence_en:
  - owing to the discovery of the fast fourier transform [III.26] by Cooley and Tukey in 1965—a universally applied algorithm
    and one of those most often
- target: concept-fourier-transform
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“晶体结构的描述”显式引用“傅里叶变换（III.27）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 851
  count: 1
  evidence_en:
  - the time required for the calculation of fourier transforms [III.27]. This difficulty is now a thing of the past, owing
    to the discovery of the fast fourier trans-
- target: section-concept-lie-theory-2-lie-algebras-520e309
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“晶体结构的描述”显式引用“Lie Algebras（III.48 §2）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 852
  count: 1
  evidence_en:
  - equalities. lie algebra [III.48 §2] arguments have also been used to describe quasicrystals. This has stimulated
- target: section-application-biology-5-the-geometry-and-topology-of-macromolecules-42f47a0
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“晶体结构的描述”显式引用“The Geometry and Topology of Macromolecules（VII.2 §5）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 852
  count: 1
  evidence_en:
  - atom sites, with each point contained in a region (see also mathematical biology [VII.2 §5]). The region surrounding a
    given site consists of all points that
math_content_version: 0.5.0
source_catalog_id: section-application-chemistry-2-1-description-of-crystal-structure-6955ffa
definition_count: 5
theory_statement_count: 1
formula_count: 2
concept_marker_count: 18
expanded_reference_count: 5
formula_confidence:
  high: 2
---

# 晶体结构的描述

> English: **Description of Crystal Structure**

## 概览

本节围绕“晶体结构的描述”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“数学与化学”以及跨学科应用知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**跨学科应用**
- 原书位置：**VII.1 §2.1**
- 书中页码：**828**
- PDF 页码：**851**
- 作者：**Jacek Klinowski and Alan L. Mackay**
- 所属文章：**数学与化学** / Mathematics and Chemistry

## 核心问题

- 现实系统如何建模？
- 模型的假设和误差是什么？
- 数学结构如何产生可操作结论？

## 直接联系

- **归属** → **结构**：“晶体结构的描述”是“结构”之下的原文章节节点。
- **书内交叉引用** → **代数数与代数整数**：原书在“晶体结构的描述”中显式指向“代数数与代数整数”（聚合 1 次）。
- **书内交叉引用** → **快速傅里叶变换**：原书在“晶体结构的描述”中显式指向“快速傅里叶变换”（聚合 1 次）。
- **书内交叉引用** → **傅里叶变换**：原书在“晶体结构的描述”中显式指向“傅里叶变换”（聚合 1 次）。
- **书内交叉引用** → **李代数**：原书在“晶体结构的描述”中显式指向“李代数”（聚合 1 次）。
- **书内交叉引用** → **大分子的几何与拓扑**：原书在“晶体结构的描述”中显式指向“大分子的几何与拓扑”（聚合 1 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# Description of Crystal Structure：完整数学理论卡

> English: **Description of Crystal Structure**

## 来源与覆盖

- **原书位置:** VII.1 §2.1
- **数学分支:** applications
- **定义陈述:** 5
- **理论陈述:** 1
- **公式:** 2
- **概念标记:** 18
- **显式引用:** 5

## 严谨定义与定义性陈述

### D1. decagonal quasicrystals

- **英文术语:** decagonal quasicrystals
- **证据位置:** PDF p.851-853; confidence `medium`

**中文结构化表述：** “decagonal quasicrystals”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> The Fourier transform of such a 3D structure with atoms placed in the rhombohedral cells explains the observed diffraction patterns of 3D quasicrystals, while Penrose’s 2D pattern corresponds to decagonal quasicrystals, which consist of stacked layers of the 2D pattern and which have been experimentally observed.

### D2. Definition 2

- **英文术语:** Definition 2
- **证据位置:** PDF p.851-853; confidence `medium`

**中文结构化表述：** “”的严格含义由下列英文陈述给出。

**原文严谨表述：**

> This means that each state is a local equilibrium, and to pass from one to another, one must supply and remove enough energy to take the device over the local energy watershed.

### D3. Voronoi diagram

- **英文术语:** Voronoi diagram
- **证据位置:** PDF p.851-853; confidence `medium`

**中文结构化表述：** “Voronoi diagram”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> A Voronoi diagram consists of points, representing atom sites, with each point contained in a region (see also mathematical biology [VII.2 §5]).

### D4. Definition 4

- **英文术语:** Definition 4
- **证据位置:** PDF p.851-853; confidence `medium`

**中文结构化表述：** “”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> The region surrounding a given site consists of all points that are closer to that site than to any of the other sites Figure 1 Voronoi dissection of 2D space.

### D5. Delaunay triangulation

- **英文术语:** Delaunay triangulation
- **证据位置:** PDF p.851-853; confidence `high`

**中文结构化表述：** 原文将该对象命名为“Delaunay triangulation”；严格条件见英文陈述。

**原文严谨表述：**

> The geometric dual of the Voronoi diagram, a system of triangles with the sites as vertices, is called the Delaunay triangulation.


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. inequality · PDF p.851 · `high`

$$
|\theta _{i}| < 1,
$$

- **原始转写:** `|θi| < 1,`
- **英文上下文:** that if θ2,..., θm are the other roots, then |θi| < 1,
- **转写说明:** clean mathematical typography

### F2. equation-or-identity · PDF p.851 · `high`

$$
i = 2,..., m
$$

- **原始转写:** `i = 2,..., m`
- **英文上下文:** i = 2,..., m. A real quadratic algebraic integer
- **转写说明:** clean mathematical typography


## 定理、命题与理论陈述

### T1. 理论陈述 · PDF p.851-853 · `medium`

**中文导读：** 这是“Description of Crystal Structure”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Information can be stored in a device which has two or more clearly identifiable states that are metastable.


## 数学概念清单

- **Crystal 结构 — Crystal structure** · PDF p.851
- **空间群 — space groups** · PDF p.851
- **Bravais 格 — Bravais lattices** · PDF p.851
- **crys — crys-** · PDF p.851
- **tallographic 点群 — tallographic point groups** · PDF p.851
- **quasi — quasi-** · PDF p.851
- **crystals — crystals** · PDF p.851
- **Pisot 数 — Pisot number** · PDF p.851
- **Salem 数 — Salem number** · PDF p.852
- **hierarchy — hierarchy** · PDF p.852
- **信息 — information** · PDF p.852
- **metastable — metastable** · PDF p.852
- **decagonal quasicrystals — decagonal quasicrystals** · PDF p.852
- **相问题 — phase problem** · PDF p.852
- **inverse 问题 — inverse problem** · PDF p.852
- **Voronoi diagram — Voronoi diagram** · PDF p.852
- **order — order** · PDF p.852
- **Delaunay triangulation — Delaunay triangulation** · PDF p.853

## 展开的原书交叉引用

### R1. 快速傅里叶变换 (III.26)

- **对应英文:** The Fast Fourier Transform
- **图谱节点:** `concept-fft`
- **出现次数:** 1
- **证据 PDF 页:** 851
> 原文在 PDF 第 851 页显式引用“快速傅里叶变换（III.26）”。

### R2. 傅里叶变换 (III.27)

- **对应英文:** The Fourier Transform
- **图谱节点:** `concept-fourier-transform`
- **出现次数:** 1
- **证据 PDF 页:** 851
> 原文在 PDF 第 851 页显式引用“傅里叶变换（III.27）”。

### R3. Lie Algebras (III.48 §2)

- **对应英文:** Lie Algebras
- **图谱节点:** `section-concept-lie-theory-2-lie-algebras-520e309`
- **出现次数:** 1
- **证据 PDF 页:** 852
> 原文在 PDF 第 852 页显式引用“Lie Algebras（III.48 §2）”。

### R4. Algebraic Numbers and Algebraic Integers (IV.1 §11)

- **对应英文:** Algebraic Numbers and Algebraic Integers
- **图谱节点:** `section-field-algebraic-numbers-11-algebraic-numbers-and-algebraic-integers-48954fc`
- **出现次数:** 1
- **证据 PDF 页:** 851
> 原文在 PDF 第 851 页显式引用“Algebraic Numbers and Algebraic Integers（IV.1 §11）”。

### R5. The Geometry and Topology of Macromolecules (VII.2 §5)

- **对应英文:** The Geometry and Topology of Macromolecules
- **图谱节点:** `section-application-biology-5-the-geometry-and-topology-of-macromolecules-42f47a0`
- **出现次数:** 1
- **证据 PDF 页:** 852
> 原文在 PDF 第 852 页显式引用“The Geometry and Topology of Macromolecules（VII.2 §5）”。


## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
