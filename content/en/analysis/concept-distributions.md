---
id: concept-distributions
lang: en
name: Distributions
name_other: 广义函数
name_cn: 广义函数
name_en: Distributions
kind: concept
kind_label: Mathematical concept
branch: analysis
branch_name: Analysis
summary: Distributions is presented as a central concept associated with Analysis. The knowledge card records its mathematical
  role, motivating questions, representative structure, and links to neighboring topics.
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
- distribution
- Distributions
- generalized functions
- duality
- linear functional
- self-dual
- dual space
- continuous
- inner product
- Riesz representation theorems
- Dirac distribution
- extend
- weak limit
- converge weakly
- Riemann-Lebesgue
- lemma
- dual
- adjacent
- fundamental solution
- weak derivative
- generalized solutions
- classical
key_ideas: []
questions:
- Does a limit exist?
- Can error be controlled?
- What does the spectrum of a function or operator reveal?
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
- distribution
- generalized functions
- duality
- linear functional
- self-dual
- dual space
- continuous
- inner product
- Riesz representation theorems
- Dirac distribution
- extend
- weak limit
- converge weakly
- Riemann-Lebesgue
- lemma
- dual
- adjacent
- fundamental solution
- weak derivative
- generalized solutions
- classical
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
content_path: en/analysis/concept-distributions.md
relations:
- target: branch-analysis
  type: belongs_to
  label: belongs to
  note: Distributions belongs to Analysis.
  directed: true
  weight: 0.55
  hidden: true
  layer: curated
- target: section-field-arithmetic-geometry-3-from-varieties-to-rings-to-schemes-b75024c
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Distributions to From Varieties to Rings to Schemes (IV.5 §3); 1 occurrence(s) are
    aggregated.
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
  label: book cross-reference
  note: The source explicitly points from Distributions to Function Spaces (III.29); 1 occurrence(s) are aggregated.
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
  label: book cross-reference
  note: The source explicitly points from Distributions to Functions (I.2 §2.2); 1 occurrence(s) are aggregated.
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
  label: book cross-reference
  note: The source explicitly points from Distributions to Measures (III.55); 2 occurrence(s) are aggregated.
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
  label: book cross-reference
  note: The source explicitly points from Distributions to Relations (I.2 §2.3); 1 occurrence(s) are aggregated.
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
  label: book cross-reference
  note: The source explicitly points from Distributions to Topological Spaces (III.90); 1 occurrence(s) are aggregated.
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
  label: book cross-reference
  note: The source explicitly points from Distributions to Vector Bundles and Characteristic Classes (IV.6 §5); 1 occurrence(s)
    are aggregated.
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

# Distributions

> 中文：**广义函数**

## Overview

Distributions is presented as a central concept associated with Analysis. The knowledge card records its mathematical role, motivating questions, representative structure, and links to neighboring topics.

## Knowledge-map coordinates

- Type: **Mathematical concept**
- Branch: **Analysis**
- Source location: **III.18**
- Printed page: **184**
- PDF page: **207**
- Author: **Terence Tao**

## Guiding questions

- Does a limit exist?
- Can error be controlled?
- What does the spectrum of a function or operator reveal?

## Direct connections

- **belongs to** → **Analysis**: Distributions belongs to Analysis.
- **book cross-reference** → **From Varieties to Rings to Schemes**: The source explicitly points from Distributions to From Varieties to Rings to Schemes (1 aggregated occurrence).
- **book cross-reference** → **Function Spaces**: The source explicitly points from Distributions to Function Spaces (1 aggregated occurrence).
- **book cross-reference** → **Functions**: The source explicitly points from Distributions to Functions (1 aggregated occurrence).
- **book cross-reference** → **Measures**: The source explicitly points from Distributions to Measures (2 aggregated occurrences).
- **book cross-reference** → **Relations**: The source explicitly points from Distributions to Relations (1 aggregated occurrence).
- **book cross-reference** → **Topological Spaces**: The source explicitly points from Distributions to Topological Spaces (1 aggregated occurrence).
- **book cross-reference** → **Vector Bundles and Characteristic Classes**: The source explicitly points from Distributions to Vector Bundles and Characteristic Classes (1 aggregated occurrence).

## Provenance and scope

This is an original structural synopsis based on the source hierarchy, page coordinates, and explicit cross-references. It is not a reproduction or paragraph-by-paragraph translation of the book.

<!-- MATH-CONTENT:START -->

# Distributions: complete mathematical theory card

> 中文: **广义函数**

## Source and coverage

- **Source location:** III.18
- **Branch:** analysis
- **Definition statements:** 2
- **Theory statements:** 5
- **Formulae:** 43
- **Concept markers:** 29
- **Explicit references:** 7

## Rigorous definitions and definitional statements

### D1. Definition 1

- **Chinese term:** Definition 1
- **Evidence:** PDF p.207-210; confidence `medium`

The smooth classes of functions are very restrictive in their membership: this means that they have good properties, and there are many operations that one can perform on them (such as, for example, differentiation), but it also means that one cannot necessarily ensure that the functions one is working with belong to this category.

### D2. generalized solutions

- **Chinese term:** generalized 解
- **Evidence:** PDF p.207-210; confidence `medium`

More generally, distribution theory (together with related concepts, such as that of a weak derivative) gives an important (though certainly not the only) means to define generalized solutions of both linear and nonlinear PDEs.


## Formulae and mathematical expressions

Formulae are transcribed from the PDF math fonts, script positions, and layout into Markdown LaTeX. Each item retains its Unicode source transcription, page, and confidence; `low` and `medium` items should be checked against the source page. Formula candidates that are incomplete or contain mixed prose are retained as plain-text source fragments instead of being sent to the math renderer.

### F1. definition · PDF p.207 · `high`

$$
f : X \to Y
$$

- **Source transcription:** `f : X →Y`
- **Context:** A function is normally defined to be an object f : X →Y
- **Transcription note:** clean mathematical typography

### F2. mathematical-expression · PDF p.207 · `medium`

$$
f(x) of Y.
$$

- **Source transcription:** `f(x) of Y.`
- **Context:** can perform on a function is evaluation: given an element x of X, one evaluates f at x to obtain the element However, there are some fields of mathematics where this may not be the best way of describing functions.
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F3. mathematical-expression · PDF p.208 · `high`

$$
[_{c}-1, 1]
$$

- **Source transcription:** `c[-1, 1]`
- **Context:** one of the Riesz representation theorems. a class to be useful. (For example, if an analytic func- These are the These
- **Transcription note:** clean mathematical typography

### F4. definition · PDF p.208 · `medium`

$$
[-1, 1]
$$

- **Source transcription:** `[-1, 1]`
- **Context:** defined on the interval [-1, 1], that vanish on neighbor-
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F5. inequality · PDF p.208 · `high`

$$
f(x) = 0 \text{\text{whenever}} x > 1 -\delta \text{or} x < -1 + \delta
$$

- **Source transcription:** `f(x) = 0 whenever x > 1 -δ or x < -1 + δ`
- **Context:** hoods of 1 and -1. (That is, one can find δ > 0 such that like objects are related. In analysis, it is helpful to think of the various notions of a function as forming a specmore numerous than analytic functions and therefore
- **Transcription note:** clean mathematical typography

### F6. mathematical-expression · PDF p.208 · `high`

$$
C^{0}[-1, 1]
$$

- **Source transcription:** `C0[-1, 1]`
- **Context:** The class C0[-1, 1] of continuous functions.
- **Transcription note:** clean mathematical typography

### F7. mathematical-expression · PDF p.208 · `medium`

$$
x \mapsto f(x)
$$

- **Source transcription:** `x ↦f(x)`
- **Context:** tion, x ↦f(x), to make sense for every x ∈[-1, 1],
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F8. mathematical-expression · PDF p.208 · `high`

$$
x \in [-1, 1],
$$

- **Source transcription:** `x ∈[-1, 1],`
- **Context:** tion, x ↦f(x), to make sense for every x ∈[-1, 1],
- **Transcription note:** clean mathematical typography

### F9. mathematical-expression · PDF p.208 · `high`

$$
L^{2}[-1, 1]
$$

- **Source transcription:** `L2[-1, 1]`
- **Context:** The class L2[-1, 1] of square-integrable functions.
- **Transcription note:** clean mathematical typography

### F10. mathematical-expression · PDF p.208 · `high`

$$
f : [-1, 1] \to \mathbb{R}
$$

- **Source transcription:** `f : [-1, 1] →R`
- **Context:** These are measurable functions f : [-1, 1] →R for
- **Transcription note:** clean mathematical typography

### F11. mathematical-expression · PDF p.208 · `high`

$$
|_{- 1}f(x)|^{2} dx
$$

- **Source transcription:** `-1|f(x)|2 dx`
- **Context:** These are the These -1f(x)g(x) dx. Therefore, given a function
- **Transcription note:** clean mathematical typography

### F12. equation-or-identity · PDF p.208 · `high`

$$
f(x) \ne g(x)
$$

- **Source transcription:** `f(x) ̸= g(x)`
- **Context:** equal if the set of x such that f(x) ̸= g(x) has
- **Transcription note:** clean mathematical typography

### F13. equation-or-identity · PDF p.208 · `high`

$$
\langle gf, g \in L\rangle =^{2}[-1, 1]
$$

- **Source transcription:** `⟨gf, g ∈L⟩=2[-1, 1]`
- **Context:** class can be paired together by the inner product linear functionals. These are tional on L2[-1, 1], which turns out to be continuous.
- **Transcription note:** clean mathematical typography

### F14. mathematical-expression · PDF p.208 · `high`

$$
f(x)g(x)_{- 1}
$$

- **Source transcription:** `-1f(x)g(x)`
- **Context:** -1f(x)g(x) dx. Therefore, given a function
- **Transcription note:** clean mathematical typography

### F15. mathematical-expression · PDF p.208 · `high`

$$
C^{\omega} [-1, 1]
$$

- **Source transcription:** `Cω[-1, 1]`
- **Context:** The class Cω[-1, 1] of analytic functions.
- **Transcription note:** clean mathematical typography

### F16. mathematical-expression · PDF p.208 · `medium`

$$
f \mapsto \langle f, g\rangle
$$

- **Source transcription:** `f ↦⟨f, g⟩`
- **Context:** class can be paired together by the inner product linear functionals. These are tional on L2[-1, 1], which turns out to be continuous.
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F17. mathematical-expression · PDF p.208 · `high`

$$
g \in L^{2}[-1, 1]
$$

- **Source transcription:** `g ∈L2[-1, 1]`
- **Context:** L2[-1, 1], there is a unique function g ∈L2[-1, 1] such
- **Transcription note:** clean mathematical typography

### F18. equation-or-identity · PDF p.208 · `high`

$$
\phi (f ) = \langle f, g\rangle
$$

- **Source transcription:** `φ(f) = ⟨f, g⟩`
- **Context:** that φ(f) = ⟨f, g⟩for every f. This is a special case of
- **Transcription note:** clean mathematical typography

### F19. mathematical-expression · PDF p.209 · `high`

$$
C^{0}[-1, 1]^{\ast}
$$

- **Source transcription:** `C0[-1, 1]∗`
- **Context:** The class C0[-1, 1]∗of finite Borel measures.
- **Transcription note:** clean mathematical typography

### F20. definition · PDF p.209 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
f \mapsto ⟨\mu , f⟩=
```

- **Source transcription:** `f ↦⟨μ, f⟩=`
- **Context:** linear functional on C0[-1, 1] defined by f ↦⟨μ, f⟩=
- **Transcription note:** expression appears truncated

### F21. mathematical-expression · PDF p.209 · `high`

$$
f (x)_{- 1}
$$

- **Source transcription:** `-1f (x)`
- **Context:** -1f (x) dμ. Another of the Riesz representation theo-
- **Transcription note:** clean mathematical typography

### F22. equation-or-identity · PDF p.209 · `high`

$$
\langle f^{\\text{prime}}, g\rangle = f^{\\text{prime}}(x)g(x) dx
$$

- **Source transcription:** `⟨f′, g⟩=f′(x)g(x) dx`
- **Context:** integration by parts (recalling that test functions vanish at -1 and 1). We have -1 f(x)g′(x) dx = -⟨f, g′⟩.
- **Transcription note:** clean mathematical typography

### F23. equation-or-identity · PDF p.209 · `high`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
= - f(x)g^{′}(x) dx = -⟨f, g^{′}⟩.
```

- **Source transcription:** `= -f(x)g′(x) dx = -⟨f, g′⟩.`
- **Context:** f′(x)g(x) dx -1 Note that if g is a test function, then so is g′. We can
- **Transcription note:** clean mathematical typography

### F24. definition · PDF p.209 · `high`

$$
C^{0}[-1, 1].
$$

- **Source transcription:** `C0[-1, 1].`
- **Context:** C0[-1, 1] arises in this way, so one could in principle define a finite Borel measure to be a continuous linear Just as measures can be viewed as continuous linear functionals
- **Transcription note:** clean mathematical typography

### F25. definition · PDF p.209 · `high`

$$
C\frac{\infty}{c}[-1, 1]^{\ast}
$$

- **Source transcription:** `Cc∞[-1, 1]∗`
- **Context:** C0[-1, 1] arises in this way, so one could in principle define a finite Borel measure to be a continuous linear Just as measures can be viewed as continuous linear functionals
- **Transcription note:** clean mathematical typography

### F26. equation-or-identity · PDF p.209 · `high`

$$
\langle \mu ^{\\text{prime}}, g\rangle = -\langle \mu, g^{\\text{prime}}\rangle
$$

- **Source transcription:** `⟨μ′, g⟩= -⟨μ, g′⟩`
- **Context:** tions by defining ⟨μ′, g⟩= -⟨μ, g′⟩. This is the justifi-
- **Transcription note:** clean mathematical typography

### F27. probability · PDF p.209 · `high`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
, g_{0}⟩= -⟨\delta _{0}, g^{′}⟩= -g^{′}(0).
```

- **Source transcription:** `0, g⟩= -⟨δ0, g′⟩= -g′(0).`
- **Context:** cation for the differentiation of the Dirac distribution: ⟨δ′ More formally, what we have done here is to compute the adjoint of the differentiation operation (as
- **Transcription note:** clean mathematical typography

### F28. mathematical-expression · PDF p.209 · `high`

$$
g \in C^{\infty}
$$

- **Source transcription:** `g ∈C∞`
- **Context:** with any test function g ∈C∞
- **Transcription note:** clean mathematical typography

### F29. mathematical-expression · PDF p.209 · `medium`

$$
g(0)
$$

- **Source transcription:** `g(0)`
- **Context:** any test function g, returns the evaluation g(0) of g at
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F30. equation-or-identity · PDF p.209 · `high`

$$
\langle \delta _{0}, g\rangle = g(0)
$$

- **Source transcription:** `⟨δ0, g⟩= g(0)`
- **Context:** zero: ⟨δ0, g⟩= g(0). Similarly, we have the derivative
- **Transcription note:** clean mathematical typography

### F31. mathematical-expression · PDF p.209 · `high`

$$
g^{\\text{prime}}(0)
$$

- **Source transcription:** `g′(0)`
- **Context:** any test function g, returns the derivative g′(0) of g at
- **Transcription note:** clean mathematical typography

### F32. mathematical-expression · PDF p.209 · `high`

$$
\langle -\delta ^{\\text{prime}}
$$

- **Source transcription:** `⟨-δ′`
- **Context:** 0, which, when paired with any test function g, returns the derivative g′(0) of g at 0, g⟩= g′(0). (The reason for the minus sign will be given later.) Since test functions have so many
- **Transcription note:** clean mathematical typography

### F33. equation-or-identity · PDF p.209 · `high`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
, g_{0}⟩= g^{′}(0)
```

- **Source transcription:** `0, g⟩= g′(0)`
- **Context:** 0, g⟩= g′(0). (The reason for the minus sign
- **Transcription note:** clean mathematical typography

### F34. transform · PDF p.209 · `high`

$$
\delta _{n \in \mathbb{Z} 0}(x -n)
$$

- **Source transcription:** `n∈Zδ0(x -n)`
- **Context:** n∈Zδ0(x -n) is its own Fourier transform (this
- **Transcription note:** clean mathematical typography

### F35. mathematical-expression · PDF p.209 · `high`

$$
C^{\omega} [-1, 1]^{\ast}
$$

- **Source transcription:** `Cω[-1, 1]∗`
- **Context:** The class Cω[-1, 1]∗of hyperfunctions.
- **Transcription note:** clean mathematical typography

### F36. mathematical-expression · PDF p.209 · `high`

$$
g \in C^{\omega} [-1, 1]
$$

- **Source transcription:** `g ∈Cω[-1, 1]`
- **Context:** g ∈Cω[-1, 1] rather than against test functions g ∈
- **Transcription note:** clean mathematical typography

### F37. mathematical-expression · PDF p.209 · `high`

$$
C^{\infty} [-1, 1]
$$

- **Source transcription:** `C∞[-1, 1]`
- **Context:** C∞[-1, 1]. However, as the class of analytic functions
- **Transcription note:** clean mathematical typography

### F38. probability · PDF p.209 · `high`

$$
f^{\\text{prime}} = g
$$

- **Source transcription:** `f′= g`
- **Context:** f′= g in the sense of distributions, then f′= g will
- **Transcription note:** clean mathematical typography

### F39. probability · PDF p.209 · `high`

$$
\langle f_{n}, g\rangle \to \langle \mu, g\rangle
$$

- **Source transcription:** `⟨fn, g⟩→⟨μ, g⟩`
- **Context:** converge weakly to a distribution μ if ⟨fn, g⟩→⟨μ, g⟩
- **Transcription note:** clean mathematical typography

### F40. equation-or-identity · PDF p.210 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
\varphi _{- 1} =
```

- **Source transcription:** `-1ϕ =`
- **Context:** -1ϕ = 1, then the test func-
- **Transcription note:** expression appears truncated

### F41. equation-or-identity · PDF p.210 · `high`

$$
f_{n}(x) = n\varphi (nx)
$$

- **Source transcription:** `fn(x) = nϕ(nx)`
- **Context:** tions fn(x) = nϕ(nx) can be shown to converge
- **Transcription note:** clean mathematical typography

### F42. probability · PDF p.210 · `high`

$$
(x)_{n} = n^{2}\varphi ^{\\text{prime}}(nx)
$$

- **Source transcription:** `n(x) = n2ϕ′(nx)`
- **Context:** tions fn(x) = nϕ(nx) can be shown to converge weakly to the Dirac delta distribution δ0, while the functions f′ Suppose you take a cube, draw points at the centers of
- **Transcription note:** clean mathematical typography

### F43. equation-or-identity · PDF p.210 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
g_{n}(x) =
```

- **Source transcription:** `gn(x) =`
- **Context:** the functions gn(x) = cos(nx)ϕ(x) converge weakly
- **Transcription note:** expression appears truncated


## Theorems, propositions, and theory statements

### T1. Theorem · PDF p.207-210 · `medium`

Another of the Riesz representation theorems says that every continuous linear functional on C 0 [- 1, 1] arises in this way, so one could in principle define a finite Borel measure to be a continuous linear functional on C 0 [- 1, 1].

### T2. Formula / identity · PDF p.207-210 · `medium`

We can therefore generalize this formula to arbitrary distributions by defining ⟨ μ ′, g ⟩= -⟨ μ, g ′ ⟩.

### T3. Formula / identity · PDF p.207-210 · `medium`

For instance, the Fourier transform of the Dirac delta δ 0 is the constant function 1, and vice versa (this is essentially the Fourier inversion formula), while the distribution n ∈ Z δ 0 (x - n) is its own Fourier transform (this is essentially the Poisson summation formula).

### T4. Lemma · PDF p.207-210 · `medium`

On the other hand, the functions g n (x) = cos (nx)ϕ(x) converge weakly to zero (this is a variant of the Riemann-Lebesgue lemma).

### T5. Theorem · PDF p.207-210 · `high`

One advantage of working with distributions instead of smoother functions is that one often has some compactness in the space of distributions under weak limits (e.g., by the Banach-Alaoglu theorem).


## Mathematical concept inventory

- **Terence Tao — Terence Tao** · PDF p.207
- **domain — domain** · PDF p.207
- **range — range** · PDF p.207
- **evaluation — evaluation** · PDF p.207
- **pushes forward — pushes forward** · PDF p.207
- **pulls back — pulls back** · PDF p.207
- **measure — measure** · PDF p.208
- **distribution — 分布** · PDF p.208
- **Distributions — 广义函数** · PDF p.208
- **generalized functions — generalized 函数** · PDF p.208
- **duality — 对偶性** · PDF p.208
- **linear functional — 线性 functional** · PDF p.208
- **self-dual — self-dual** · PDF p.208
- **dual space — dual 空间** · PDF p.208
- **continuous — 连续** · PDF p.208
- **inner product — inner product** · PDF p.208
- **Riesz representation theorems — Riesz 表示定理** · PDF p.208
- **Dirac distribution — Dirac 分布** · PDF p.209
- **extend — extend** · PDF p.209
- **weak limit — weak limit** · PDF p.209
- **converge weakly — converge weakly** · PDF p.209
- **Riemann-Lebesgue — Riemann-Lebesgue** · PDF p.210
- **lemma — lemma** · PDF p.210
- **dual — dual** · PDF p.210
- **adjacent — adjacent** · PDF p.210
- **fundamental solution — 基本解** · PDF p.210
- **weak derivative — weak derivative** · PDF p.210
- **generalized solutions — generalized 解** · PDF p.210
- **classical — 经典** · PDF p.210

## Expanded source cross-references

### R1. Measures (III.55)

- **Chinese title:** 测度
- **Graph node:** `concept-measures`
- **Occurrences:** 2
- **Evidence PDF pages:** 208, 209
> tions that differ on a set of measure zero have the same lebesgue integral [III.55], so integration does make sense.
> The class C 0 [- 1, 1] ∗ of finite Borel measures. finite Borel measure [III.55] μ gives rise to a continuous linear functional on C 0 [- 1, 1] defined by f ↦⟨ μ, f ⟩=

### R2. Functions (I.2 §2.2)

- **Chinese title:** Functions
- **Graph node:** `section-core-axiom-2-2-functions-2e3888a`
- **Occurrences:** 1
- **Evidence PDF pages:** 207
> range (see the language and grammar of mathematics [I.2 §2.2]). Thus, the definition of functions is set-theoretic and the fundamental operation that one

### R3. Relations (I.2 §2.3)

- **Chinese title:** Relations
- **Graph node:** `section-core-axiom-2-3-relations-a58f68b`
- **Occurrences:** 1
- **Evidence PDF pages:** 208
> view, the object in question is really an equivalence class [I.2 §2.3] of functions.) Since a singleton {x} has measure zero, we can change the value of f(x) with-

### R4. Function Spaces (III.29)

- **Chinese title:** 函数空间
- **Graph node:** `concept-function-spaces`
- **Occurrences:** 1
- **Evidence PDF pages:** 208
> operations one can perform on these functions is often sharply reduced (see function spaces [III.29]). Nevertheless, the various classes of functions can

### R5. Topological Spaces (III.90)

- **Chinese title:** 拓扑空间
- **Graph node:** `concept-topological-spaces`
- **Occurrences:** 1
- **Evidence PDF pages:** 208
> often possible to approximate rough functions arbitrarily well (in an appropriate topology [III.90]) by smooth ones. Then, given an operation that is naturally defined

### R6. From Varieties to Rings to Schemes (IV.5 §3)

- **Chinese title:** From Varieties to Rings to Schemes
- **Graph node:** `section-field-arithmetic-geometry-3-from-varieties-to-rings-to-schemes-b75024c`
- **Occurrences:** 1
- **Evidence PDF pages:** 207
> are more complicated than points (e.g., other functions, bundles [IV.6 §5] and sections, schemes [IV.5 §3] and sheaves, etc.). Similarly, in analysis, a function need not

### R7. Vector Bundles and Characteristic Classes (IV.6 §5)

- **Chinese title:** Vector Bundles and Characteristic Classes
- **Graph node:** `section-field-algebraic-topology-5-vector-bundles-and-characteristic-classes-fb52129`
- **Occurrences:** 1
- **Evidence PDF pages:** 207
> are more complicated than points (e.g., other functions, bundles [IV.6 §5] and sections, schemes [IV.5 §3] and sheaves, etc.). Similarly, in analysis, a function need not


## Verification boundary

Definition sentences, theory statements, and concept markers come from the PDF text layer; formulae are transcribed from math-font and geometric information. Every item retains a PDF page and confidence flag. Complex matrices, fractions, radicals, scripts, and multiline expressions should still be checked against the source PDF.

<!-- MATH-CONTENT:END -->
