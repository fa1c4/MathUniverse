---
id: section-application-wavelet-applications-3-wavelet-transforms-of-functions-26cc185
lang: en
name: Wavelet Transforms of Functions
name_other: 函数的小波变换
name_cn: 函数的小波变换
name_en: Wavelet Transforms of Functions
kind: section
kind_label: Source section
branch: applications
branch_name: Applications & Interdisciplinary Mathematics
summary: Within “Wavelets and Applications,” this section develops the topic's definitions, questions, examples, and conceptual
  relationships for “Wavelet Transforms of Functions.” It is indexed as part of Applications & Interdisciplinary Mathematics
  and connected to the source hierarchy and every explicit cross-reference detected in the book.
summary_cn: 本节围绕“函数的小波变换”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“小波及其应用”以及跨学科应用知识体系中的位置。
summary_en: Within “Wavelets and Applications,” this section develops the topic's definitions, questions, examples, and conceptual
  relationships for “Wavelet Transforms of Functions.” It is indexed as part of Applications & Interdisciplinary Mathematics
  and connected to the source hierarchy and every explicit cross-reference detected in the book.
intuition: ''
objects:
- single
- Haar wavelet
- orthogonal
- wavelet coefficients
- approximation schemes
- of order
- first-order
- second-order
- orthonormal basis
- basis
- orthonormality
- have
- vanishing
- moments
- all
- biorthogonal
- multiwavelets
- interval wavelets
- irregularly spaced
- Mexican hat
- wavelets
- redundant
- Continuous wavelet families
- wavelet frames
- 2 j/ 2 ψ( 2 j x - k
key_ideas: []
questions:
- How should a real system be modeled?
- What assumptions and errors does the model contain?
- How can mathematical structure produce actionable conclusions?
section: VII.3 §3
book_page: 851
book_page_end: 855
pdf_page: 874
pdf_page_end: 878
author: Ingrid Daubechies
status: null
status_cn: null
status_en: null
level: 3
value: 2.45
color: '#84cc16'
keywords:
- 函数的小波变换
- Wavelet Transforms of Functions
- VII.3 §3
- 小波及其应用
- Wavelets and Applications
- single
- Haar wavelet
- orthogonal
- wavelet coefficients
- approximation schemes
- of order
- first-order
- second-order
- orthonormal basis
- basis
- orthonormality
- have
- vanishing
- moments
- all
- biorthogonal
- multiwavelets
- interval wavelets
- irregularly spaced
- Mexican hat
- wavelets
- redundant
- Continuous wavelet families
- wavelet frames
- 2 j/ 2 ψ( 2 j x - k
source_synopsis_en: ''
outline: []
parent: application-wavelet-applications
parent_article: application-wavelet-applications
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: 4986cd6ae577dc40da43adfbaaa9123aa2461ad6736f51a2a0265d9374421e14
source_character_count: 18164
content_path: en/applications/section-application-wavelet-applications-3-wavelet-transforms-of-functions-26cc185.md
relations:
- target: application-wavelet-applications
  type: belongs_to
  label: belongs to
  note: Wavelet Transforms of Functions is a source-section node nested under Wavelets and Applications.
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: concept-function-spaces
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Wavelet Transforms of Functions to Function Spaces (III.29); 1 occurrence(s) are
    aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 874
  count: 1
  evidence_en:
  - closer to f . (In more precise mathematical terms, if p < ∞ and f belongs to the function space [III.29] L p , then P
    j (f ) converges to f in L p .)
math_content_version: 0.5.0
source_catalog_id: section-application-wavelet-applications-3-wavelet-transforms-of-functions-26cc185
definition_count: 9
theory_statement_count: 2
formula_count: 65
concept_marker_count: 26
expanded_reference_count: 1
formula_confidence:
  high: 44
  medium: 7
  low: 14
---

# Wavelet Transforms of Functions

> 中文：**函数的小波变换**

## Overview

Within “Wavelets and Applications,” this section develops the topic's definitions, questions, examples, and conceptual relationships for “Wavelet Transforms of Functions.” It is indexed as part of Applications & Interdisciplinary Mathematics and connected to the source hierarchy and every explicit cross-reference detected in the book.

## Knowledge-map coordinates

- Type: **Source section**
- Branch: **Applications & Interdisciplinary Mathematics**
- Source location: **VII.3 §3**
- Printed page: **851**
- PDF page: **874**
- Author: **Ingrid Daubechies**
- Parent article: **Wavelets and Applications** / 小波及其应用

## Guiding questions

- How should a real system be modeled?
- What assumptions and errors does the model contain?
- How can mathematical structure produce actionable conclusions?

## Direct connections

- **belongs to** → **Wavelets and Applications**: Wavelet Transforms of Functions is a source-section node nested under Wavelets and Applications.
- **book cross-reference** → **Function Spaces**: The source explicitly points from Wavelet Transforms of Functions to Function Spaces (1 aggregated occurrence).

## Provenance and scope

This is an original structural synopsis based on the source hierarchy, page coordinates, and explicit cross-references. It is not a reproduction or paragraph-by-paragraph translation of the book.

<!-- MATH-CONTENT:START -->

# Wavelet Transforms of Functions: complete mathematical theory card

> 中文: **Wavelet Transforms of Functions**

## Source and coverage

- **Source location:** VII.3 §3
- **Branch:** applications
- **Definition statements:** 9
- **Theory statements:** 2
- **Formulae:** 65
- **Concept markers:** 26
- **Explicit references:** 1

## Rigorous definitions and definitional statements

### D1. all

- **Chinese term:** 所有
- **Evidence:** PDF p.874-878; confidence `medium`

The difference P j + 1 (f) - P j (f) of the two approximation functions, over all of [0, 1], consists of a juxtaposition of such up-and-down (or down-and-up) step functions, and can therefore be written as a sum of translates of the same up-and-down function, with appropriate coefficients: 2 j - 1 ∑ a j,k U j (x - 2 - j k), P j + 1 (f)(x) - P j (f)(x) = k = 0 where ⎧ ⎪⎪⎪⎨ for x between 0 and 2 - (j + 1), for x between 2 - (j + 1) and 2 × 2 - (j + 1), U j (x) = - 1 ⎪⎪⎪⎩ for all other x.

### D2. have

- **Chinese term:** 具有
- **Evidence:** PDF p.874-878; confidence `medium`

The Influence of Mathematics layer of detail consists of a sum of simple “difference contributions” that all have width proportional to the scale.

### D3. orthogonal

- **Chinese term:** orthogonal
- **Evidence:** PDF p.874-878; confidence `medium`

The functions H(2 j x - k) constitute an orthogonal set of functions, meaning H(2 j x - k)H(2 j ′ x - k ′) d x is that the inner product zero except when j = j ′ and k = k ′; if we define H j,k (x) = 2 j/ 2 H(2 j x - k), then we also have that [H j,k (x)] 2 d x = 1.

### D4. of order

- **Chinese term:** order
- **Evidence:** PDF p.874-878; confidence `medium`

An approximation scheme is said to be of order L for a class of functions F if ∥ f - A N f ∥ 2 ⩽ CN - L for all functions f in F, where C typically depends on f but must be independent of N.

### D5. Definition 5

- **Chinese term:** Definition 5
- **Evidence:** PDF p.874-878; confidence `medium`

In the Haar case, applied to functions f that differ from zero only between 0 and 1, the building blocks consist of the function ϕ that takes the value 1 on [0, 1] and 0 outside, together with the families {H j,k; k = 0,..., 2 j - 1} for j = 0, 1, 2,....

### D6. Haar wavelet

- **Chinese term:** Haar wavelet
- **Evidence:** PDF p.874-878; confidence `medium`

This means or ∥ f - A Haar N that approximation by Haar wavelets is a first-order approximation scheme.

### D7. 2 j/ 2 ψ(2 j x - k

- **Chinese term:** 2 j/ 2 ψ(2 j x - K
- **Evidence:** PDF p.874-878; confidence `high`

As in the case of H, ψ j,k (x) is defined to be 2 j/ 2 ψ(2 j x - k).

### D8. orthonormality

- **Chinese term:** orthonormality
- **Evidence:** PDF p.874-878; confidence `medium`

The basis part means that every function can be written as a (possibly infinite) linear combination of the ψ j,k; the orthonormality means that the ψ j,k are orthogonal to each other, except if they are equal, in which case their inner product is 1.

### D9. biorthogonal

- **Chinese term:** biorthogonal
- **Evidence:** PDF p.874-878; confidence `medium`

Such wavelet bases are called biorthogonal.


## Formulae and mathematical expressions

Formulae are transcribed from the PDF math fonts, script positions, and layout into Markdown LaTeX. Each item retains its Unicode source transcription, page, and confidence; `low` and `medium` items should be checked against the source page. Formula candidates that are incomplete or contain mixed prose are retained as plain-text source fragments instead of being sent to the math renderer.

### F1. mathematical-expression · PDF p.875 · `high`

$$
H(2^{j}x -k)
$$

- **Source transcription:** `H(2jx -k)`
- **Context:** not in a wavelet context). The functions H(2jx -k)
- **Transcription note:** clean mathematical typography

### F2. definition · PDF p.875 · `high`

$$
H(2^{j}x -k)H(2^{j \\text{prime} } x -k^{\\text{prime}}) dx
$$

- **Source transcription:** `H(2jx -k)H(2j′x -k′) dx`
- **Context:** not in a wavelet context). The functions H(2jx -k) constitute an orthogonal set of functions, meaning that the inner product zero except when j = j′and k = k′; if we define
- **Transcription note:** clean mathematical typography

### F3. definition · PDF p.875 · `high`

$$
k = k^{\\text{prime}}
$$

- **Source transcription:** `k = k′`
- **Context:** zero except when j = j′and k = k′; if we define
- **Transcription note:** clean mathematical typography

### F4. definition · PDF p.875 · `high`

$$
j = j^{\\text{prime}}
$$

- **Source transcription:** `j = j′`
- **Context:** zero except when j = j′and k = k′; if we define
- **Transcription note:** clean mathematical typography

### F5. mathematical-expression · PDF p.875 · `high`

$$
P_{3}(f )
$$

- **Source transcription:** `P3(f)`
- **Context:** mation P3(f), which is constant on every interval between
- **Transcription note:** clean mathematical typography

### F6. definition · PDF p.875 · `high`

$$
H_{j,k} (x) = 2^{j/ 2} H(2^{j}x -k)
$$

- **Source transcription:** `Hj,k(x) = 2j/2H(2jx -k)`
- **Context:** that the inner product zero except when j = j′and k = k′; if we define [Hj,k(x)]2dx = 1. A consequence of this is that the wavelet coefficients wj,k(f) that appear when we write
- **Transcription note:** clean mathematical typography

### F7. mathematical-expression · PDF p.875 · `high`

$$
(l + 1)/
$$

- **Source transcription:** `(l + 1)/`
- **Context:** l/8 and (l + 1)/8, with l = 0, 1,..., 7, and exactly equal to
- **Transcription note:** clean mathematical typography

### F8. equation-or-identity · PDF p.875 · `high`

$$
l = 0, 1,...,
$$

- **Source transcription:** `l = 0, 1,...,`
- **Context:** l/8 and (l + 1)/8, with l = 0, 1,..., 7, and exactly equal to
- **Transcription note:** clean mathematical typography

### F9. mathematical-expression · PDF p.875 · `high`

$$
[H_{j,k} (x)]^{2}
$$

- **Source transcription:** `[Hj,k(x)]2`
- **Context:** [Hj,k(x)]2dx = 1. A consequence of this is that the
- **Transcription note:** clean mathematical typography

### F10. mathematical-expression · PDF p.875 · `high`

$$
w_{j,k} (f )
$$

- **Source transcription:** `wj,k(f)`
- **Context:** wavelet coefficients wj,k(f) that appear when we write
- **Transcription note:** clean mathematical typography

### F11. mathematical-expression · PDF p.875 · `high`

$$
P_{j + 1} (f )(x) -P_{j}(f )(x)
$$

- **Source transcription:** `Pj+1(f)(x) -Pj(f)(x)`
- **Context:** [Hj,k(x)]2dx = 1. A consequence of this is that the wavelet coefficients wj,k(f) that appear when we write f as a linear combination by the formula wj,k(f) =
- **Transcription note:** clean mathematical typography

### F12. mathematical-expression · PDF p.875 · `high`

$$
P_{j + 1} (f) -P_{j}(f)
$$

- **Source transcription:** `Pj+1(f) -Pj(f)`
- **Context:** The difference Pj+1(f) -Pj(f) of the two approxima-
- **Transcription note:** clean mathematical typography

### F13. mathematical-expression · PDF p.875 · `high`

$$
w_{k j,k} (f )H_{j,k} (x)
$$

- **Source transcription:** `kwj,k(f)Hj,k(x)`
- **Context:** [Hj,k(x)]2dx = 1. A consequence of this is that the wavelet coefficients wj,k(f) that appear when we write f as a linear combination by the formula wj,k(f) =
- **Transcription note:** clean mathematical typography

### F14. mathematical-expression · PDF p.875 · `medium`

$$
[0, 1]
$$

- **Source transcription:** `[0, 1]`
- **Context:** tion functions, over all of [0, 1], consists of a juxta-
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F15. mathematical-expression · PDF p.875 · `high`

$$
f(x)H_{j,k} (x) dx.
$$

- **Source transcription:** `f(x)Hj,k(x) dx.`
- **Context:** f as a linear combination by the formula wj,k(f) = Haar wavelets are a good tool for exposition, but for most applications, including image compression, they
- **Transcription note:** clean mathematical typography

### F16. equation-or-identity · PDF p.875 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
w_{j,k} (f ) =
```

- **Source transcription:** `wj,k(f) =`
- **Context:** kwj,k(f)Hj,k(x) are given f as a linear combination f(x)Hj,k(x) dx. Haar wavelets are a good tool for exposition, but for
- **Transcription note:** expression appears truncated

### F17. mathematical-expression · PDF p.875 · `high`

$$
a_{j,k}^{2 j - 1} U_{j}(x -2^{- j} k),
$$

- **Source transcription:** `2j-1aj,kUj(x -2-jk),`
- **Context:** translates of the same up-and-down function, with appropriate coefficients: Pj+1(f)(x) -Pj(f)(x) = k=0
- **Transcription note:** clean mathematical typography

### F18. equation-or-identity · PDF p.875 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
P_{j + 1} (f)(x) -P_{j}(f)(x) =
```

- **Source transcription:** `Pj+1(f)(x) -Pj(f)(x) =`
- **Context:** \sum aj,kUj(x -2-jk), k=0 where
- **Transcription note:** expression appears truncated

### F19. equation-or-identity · PDF p.875 · `high`

$$
k=0
$$

- **Source transcription:** `k=0`
- **Context:** aj,kUj(x -2-jk), Pj+1(f)(x) -Pj(f)(x) = where ⎧
- **Transcription note:** clean mathematical typography

### F20. mathematical-expression · PDF p.875 · `high`

$$
P_{j}(f )
$$

- **Source transcription:** `Pj(f)`
- **Context:** (i.e., as the j in Pj(f) increases), the difference between
- **Transcription note:** clean mathematical typography

### F21. mathematical-expression · PDF p.875 · `medium`

$$
\text{for} x x between 2 between 0 \text{and} 2^{- (j + 1 ) -}\text{and} 2^{(j + 1 )} \times, 2^{- (j + 1 )},
$$

- **Source transcription:** `for x x between 2 between 0 and 2-(j+1)-and 2(j+1) ×, 2-(j+1),`
- **Context:** ⎧ ⎪⎪⎪⎨ Uj(x) = -1
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F22. equation-or-identity · PDF p.875 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
U_{j}(x) =
```

- **Source transcription:** `Uj(x) =`
- **Context:** for x between 0 and 2-(j+1), for x between 2-(j+1)and 2 × 2-(j+1), -1 ⎪⎪⎪⎩
- **Transcription note:** expression appears truncated

### F23. equation-or-identity · PDF p.875 · `high`

$$
U_{j}(x) = H(2^{j}x)
$$

- **Source transcription:** `Uj(x) = H(2jx)`
- **Context:** 2and 1; indeed, Uj(x) = H(2jx). It follows
- **Transcription note:** clean mathematical typography

### F24. mathematical-expression · PDF p.875 · `high`

$$
P_{J}(f)(x)-P_{0}(f )(x)
$$

- **Source transcription:** `PJ(f)(x)-P0(f)(x)`
- **Context:** combination of the functions H(2jx -k), with k ranging from 0 to 2j-1; adding many such differences, for combination of the collection of functions H(2jx -k), with j ranging from 0 to J -1 and k ranging from 0 to
- **Transcription note:** clean mathematical typography

### F25. mathematical-expression · PDF p.875 · `high`

$$
H(2^{j}x -k),
$$

- **Source transcription:** `H(2jx -k),`
- **Context:** combination of the collection of functions H(2jx -k),
- **Transcription note:** clean mathematical typography

### F26. mathematical-expression · PDF p.875 · `high`

$$
f -P_{0}(f )
$$

- **Source transcription:** `f -P0(f)`
- **Context:** and closer to f; one finds that f -P0(f) (i.e., the dif-
- **Transcription note:** clean mathematical typography

### F27. equation-or-identity · PDF p.875 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
∥f -A_{N} f ∥_{2} =
```

- **Source transcription:** `∥f -ANf ∥2 =`
- **Context:** Then one examines how the distance ∥f -ANf ∥2 =
- **Transcription note:** expression appears truncated

### F28. mathematical-expression · PDF p.875 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
|f(x) -A_{N} f(x)|^{2}dx]^{1 / 2}
```

- **Source transcription:** `|f(x) -ANf(x)|2dx]1/2`
- **Context:** by the L2-norm (though other norms can also be used). Then one examines how the distance ∥f -ANf ∥2 = [ity. An approximation scheme is said to be of order L
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F29. inequality · PDF p.875 · `high`

$$
∥f -A_{N} f∥_{2} \le CN^{- L}
$$

- **Source transcription:** `∥f -ANf∥2 ⩽CN-L`
- **Context:** for a class of functions F if ∥f -ANf∥2 ⩽CN-Lfor all
- **Transcription note:** clean mathematical typography

### F30. mathematical-expression · PDF p.876 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
[k2^{- 3} , (k + 1)2^{- 3} )
```

- **Source transcription:** `[k2-3, (k + 1)2-3)`
- **Context:** [k2-3, (k + 1)2-3). The best approximation of f by a piecewise-constant function is shown in (b); the best by a continuous
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F31. definition · PDF p.876 · `medium`

$$
∥f -P
$$

- **Source transcription:** `∥f -P`
- **Context:** defined on the interval [0, 1]. Typically ∥f -PHaar
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F32. mathematical-expression · PDF p.876 · `high`

$$
(f )∥_{2}
$$

- **Source transcription:** `(f)∥2`
- **Context:** x j (f), the
- **Transcription note:** clean mathematical typography

### F33. mathematical-expression · PDF p.876 · `high`

$$
C2^{- j}
$$

- **Source transcription:** `C2-j`
- **Context:** equals about C2-j; for an approximation scheme of
- **Transcription note:** clean mathematical typography

### F34. mathematical-expression · PDF p.876 · `high`

$$
C^{\\text{prime}}2^{- 2 j}.
$$

- **Source transcription:** `C′2-2j.`
- **Context:** order 2, that same difference would be about C′2-2j.
- **Transcription note:** clean mathematical typography

### F35. mathematical-expression · PDF p.876 · `medium`

$$
(f )
$$

- **Source transcription:** `(f)`
- **Context:** (f)∥2 j
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F36. inequality · PDF p.876 · `high`

$$
L -1 \text{and} N \ge N_{0}, \text{then} A_{N} p = p.
$$

- **Source transcription:** `L -1 and N ⩾N0, then ANp = p.`
- **Context:** some N0 such that if p is any polynomial of degree at to a higher-order approximation scheme like this, then the difference Pj+1(f)(x)-Pj(f)(x) would be so small In the Haar case, applied to functions f that differ
- **Transcription note:** clean mathematical typography

### F37. equation-or-identity · PDF p.876 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
{H_{j,k} ; k =
```

- **Source transcription:** `{Hj,k; k =`
- **Context:** and 0 outside, together with the families {Hj,k; k =
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F38. equation-or-identity · PDF p.876 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
0, . . . , 2^{j} -1} for j = 0, 1, 2, . . .
```

- **Source transcription:** `0,..., 2j-1} for j = 0, 1, 2,...`
- **Context:** and 0 outside, together with the families {Hj,k; k = points where the function was not as smooth, and so only in those places would a contribution be needed PHaar
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F39. equation-or-identity · PDF p.876 · `high`

$$
+ 2^{0} + 2^{1} + \cdot \cdot \cdot + 2^{j - 1} = 2^{j}
$$

- **Source transcription:** `+ 20+ 21+ · · · + 2j-1= 2j`
- **Context:** first 1 + 20+ 21+ · · · + 2j-1= 2jbuilding blocks ϕ,
- **Transcription note:** clean mathematical typography

### F40. mathematical-expression · PDF p.876 · `high`

$$
H_{0, 0}, H_{1, 0}, H_{1, 1}, H_{2, 0},..., H_{j - 1, 2 j - 1 - 1}
$$

- **Source transcription:** `H0,0, H1,0, H1,1, H2,0,..., Hj-1,2j-1-1`
- **Context:** first 1 + 20+ 21+ · · · + 2j-1= 2jbuilding blocks ϕ, This is a powerful motivation to develop a framework similar to that for Haar, but with fancier “genwavelets are orthogonal to each other, this is also the
- **Transcription note:** clean mathematical typography

### F41. equation-or-identity · PDF p.876 · `high`

$$
(f) = A^{Haar}
$$

- **Source transcription:** `(f) = AHaar`
- **Context:** successive Pj(f) associated with higher-order approxest to f, so that PHaar. Figure 7 shows (for j
- **Transcription note:** clean mathematical typography

### F42. equation-or-identity · PDF p.876 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
j = 3) both A^{Haar}
```

- **Source transcription:** `j = 3) both AHaar`
- **Context:** imation schemes. This can be done, and was done in an 2j f and APL 2j f, which is the best approx-
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F43. equation-or-identity · PDF p.876 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
k2^{- j} , k = 0, 1, . . . , 2^{j}-
```

- **Source transcription:** `k2-j, k = 0, 1,..., 2j-`
- **Context:** with breakpoints at k2-j, k = 0, 1,..., 2j-1. It turns out
- **Transcription note:** expression appears truncated

### F44. inequality · PDF p.876 · `high`

$$
f ∥_{2} \le CN^{- 1} \text{for} N = 2^{j}(f)∥^{2} \le C2^{- j},
$$

- **Source transcription:** `f ∥2 ⩽CN-1for N = 2j(f)∥2 ⩽C2-j,`
- **Context:** in appropriate linear combinations. The correspondif f is smooth, is of the form ∥f -PHaar or ∥f -AHaar (possibly infinite) linear combinations of wavelets ψj,k
- **Transcription note:** clean mathematical typography

### F45. mathematical-expression · PDF p.876 · `high`

$$
∥f -A^{Haar}
$$

- **Source transcription:** `∥f -AHaar`
- **Context:** j f ∥2 ⩽CN-1for N = 2j. This means (possibly infinite) linear combinations of wavelets ψj,k N
- **Transcription note:** clean mathematical typography

### F46. mathematical-expression · PDF p.876 · `high`

$$
H, \psi _{j,k} (x)
$$

- **Source transcription:** `H, ψj,k(x)`
- **Context:** derived from a wavelet ψ. As in the case of H, ψj,k(x)
- **Transcription note:** clean mathematical typography

### F47. definition · PDF p.876 · `high`

$$
\psi (^{j/ 2}2^{j}x -k)
$$

- **Source transcription:** `j/2ψ(2jx -k)`
- **Context:** is defined to be 2j/2ψ(2jx -k). Thus, the functions
- **Transcription note:** clean mathematical typography

### F48. inequality · PDF p.876 · `high`

$$
f_{N}∥_{2} \le CN^{- 2} \text{for} N = 2^{j}
$$

- **Source transcription:** `Nf∥2 ⩽CN-2 for N = 2j`
- **Context:** piecewise-linear functions is a second-order scheme: ψj,k are again normalized translates and dilates of a for smooth f, ∥f -APL single function; this is due to our using systematically
- **Transcription note:** clean mathematical typography

### F49. mathematical-expression · PDF p.876 · `medium`

$$
f, ∥f -A
$$

- **Source transcription:** `f, ∥f -A`
- **Context:** for smooth f, ∥f -APL
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F50. mathematical-expression · PDF p.877 · `high`

$$
L^{2}(\mathbb{R})
$$

- **Source transcription:** `L2(R)`
- **Context:** L2(R). The basis part means that every function can
- **Transcription note:** clean mathematical typography

### F51. mathematical-expression · PDF p.877 · `high`

$$
\psi _{j \\text{prime},k} (x)P_{j}(f )(x) dx
$$

- **Source transcription:** `ψj′,k(x)Pj(f)(x) dx`
- **Context:** all polynomials of degree less than L. If the functions ψj,k are orthogonal, then 0 whenever j′ >
- **Transcription note:** clean mathematical typography

### F52. equation-or-identity · PDF p.877 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
\psi _{j,k} (x) =
```

- **Source transcription:** `ψj,k(x) =`
- **Context:** Figure 8 Six different choices of ψ for which the ψj,k(x) =
- **Transcription note:** expression appears truncated

### F53. mathematical-expression · PDF p.877 · `high`

$$
2^{j/ 2} \psi (2^{j}x -k), j, k \in \mathbb{Z}
$$

- **Source transcription:** `2j/2ψ(2jx -k), j, k ∈Z`
- **Context:** 2j/2ψ(2jx -k), j, k ∈Z, constitute an orthonormal basis
- **Transcription note:** clean mathematical typography

### F54. mathematical-expression · PDF p.877 · `high`

$$
\psi ^{[ 2 n]}
$$

- **Source transcription:** `ψ[2n]`
- **Context:** ple of a family ψ[2n], of which the wavelets for n = 2,
- **Transcription note:** clean mathematical typography

### F55. equation-or-identity · PDF p.877 · `high`

$$
n = 2,
$$

- **Source transcription:** `n = 2,`
- **Context:** ple of a family ψ[2n], of which the wavelets for n = 2,
- **Transcription note:** clean mathematical typography

### F56. equation-or-identity · PDF p.877 · `medium`

$$
\psi _{j,k} (x)p(x) dx = 0 \text{for} sufficiently large j
$$

- **Source transcription:** `ψj,k(x)p(x) dx = 0 for sufficiently large j`
- **Context:** j. The ψj,k can thus be associated with an approximation scheme of order L only if for all polynomials p of degree less than L. By scal-
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F57. equation-or-identity · PDF p.877 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
x^{l}\psi (x) dx = 0 for l = 0, 1, . . . , L -
```

- **Source transcription:** `xlψ(x) dx = 0 for l = 0, 1,..., L -`
- **Context:** for all polynomials p of degree less than L. By scaling and translating, this reduces to the requirement requirement is met, ψ is said to have L vanishing moments.
- **Transcription note:** expression appears truncated

### F58. transform · PDF p.877 · `high`

$$
\psi ^{[ M ]}
$$

- **Source transcription:** `ψ[M]`
- **Context:** wavelets are not supported on an interval; however, the Fourier transform of the Meyer wavelet ψ[M]is supported vanish. The Battle-Lemarié wavelet ψ[BL]is twice differentiable, is piecewise polynomial of degree 3, and has
- **Transcription note:** clean mathematical typography

### F59. transform · PDF p.877 · `medium`

$$
[-8\pi /3, -2\pi /3] \cup [2\pi /3, 8\pi /3];
$$

- **Source transcription:** `[-8π/3, -2π/3] ∪[2π/3, 8π/3];`
- **Context:** wavelets are not supported on an interval; however, the Fourier transform of the Meyer wavelet ψ[M]is supported vanish. The Battle-Lemarié wavelet ψ[BL]is twice differentiable, is piecewise polynomial of degree 3, and has
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F60. mathematical-expression · PDF p.877 · `high`

$$
\psi ^{[ 12 ]}
$$

- **Source transcription:** `ψ[12]`
- **Context:** ular for ψ[4], ψ[6], and ψ[12]in figure 8, an algorithm
- **Transcription note:** clean mathematical typography

### F61. mathematical-expression · PDF p.877 · `high`

$$
\psi ^{[ 4 ]}, \psi ^{[ 6 ]}
$$

- **Source transcription:** `ψ[4], ψ[6]`
- **Context:** ular for ψ[4], ψ[6], and ψ[12]in figure 8, an algorithm
- **Transcription note:** clean mathematical typography

### F62. mathematical-expression · PDF p.877 · `high`

$$
P_{j + 1,k}
$$

- **Source transcription:** `Pj+1,k`
- **Context:** ing two numbers from Pj+1,k to obtain an average or
- **Transcription note:** clean mathematical typography

### F63. mathematical-expression · PDF p.877 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
\psi ^{[ 2 n]} .)
```

- **Source transcription:** `ψ[2n].)`
- **Context:** erally, 2n finer-level numbers are used for ψ[2n].)
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F64. equation-or-identity · PDF p.877 · `high`

$$
\psi _{-\infty j,k} (x)\psi _{j \\text{prime},k \\text{prime} } (x) dx = 0 unless j = j^{\\text{prime}} \text{and} k = k^{\\text{prime}}.
$$

- **Source transcription:** `-∞ψj,k(x)ψj′,k′(x) dx = 0 unless j = j′and k = k′.`
- **Context:** ψ, such that ∞ The approximation order of the scheme that approximates functions f by linear combinations of the ψj,k
- **Transcription note:** clean mathematical typography

### F65. mathematical-expression · PDF p.878 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
\psi ^{[ 4 ]} , \psi ^{[ 6 ]} , \psi ^{[ 12 ]} , \psi ^{[}
```

- **Source transcription:** `ψ[4], ψ[6], ψ[12], ψ[`
- **Context:** their power: the wavelets ψ[4], ψ[6], ψ[12], ψ[M], and
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters


## Theorems, propositions, and theory statements

### T1. Theory statement · PDF p.874-878 · `medium`

It follows that each difference P j + 1 (f)(x) - P j (f)(x) is a linear combination of the functions H(2 j x - k), with k ranging from 0 to 2 j - 1; adding many such differences, for successive j, shows that P J (f)(x) - P 0 (f)(x) is a linear combination of the collection of functions H(2 j x - k), with j ranging from 0 to J - 1 and k ranging from 0 to 2 j - 1.

### T2. Formula / identity · PDF p.874-878 · `medium`

A consequence of this is that the wavelet coefficients w j,k (f) that appear when we write the “ j th layer” P j + 1 (f)(x) - P j (f)(x) of the function k w j,k (f)H j,k (x) are given f as a linear combination by the formula w j,k (f) = f(x)H j,k (x) d x.


## Mathematical concept inventory

- **single — single** · PDF p.875
- **Haar wavelet — Haar wavelet** · PDF p.875
- **orthogonal — orthogonal** · PDF p.875
- **wavelet coefficients — wavelet coefficients** · PDF p.875
- **approximation schemes — 近似概形** · PDF p.875
- **of order — order** · PDF p.875
- **first-order — first-order** · PDF p.876
- **second-order — second-order** · PDF p.876
- **orthonormal basis — orthonormal basis** · PDF p.877
- **basis — basis** · PDF p.877
- **orthonormality — orthonormality** · PDF p.877
- **have — 具有** · PDF p.877
- **vanishing — vanishing** · PDF p.877
- **moments — moments** · PDF p.877
- **all — 所有** · PDF p.877
- **biorthogonal — biorthogonal** · PDF p.878
- **multiwavelets — multiwavelets** · PDF p.878
- **interval wavelets — interval 小波** · PDF p.878
- **irregularly spaced — irregularly spaced** · PDF p.878
- **Mexican hat — Mexican hat** · PDF p.878
- **wavelets — 小波** · PDF p.878
- **redundant — redundant** · PDF p.878
- **Con- — Con** · PDF p.878
- **tinuous wavelet families — tinuous wavelet 族** · PDF p.878
- **wavelet frames — wavelet frames** · PDF p.878
- **2 j/ 2 ψ(2 j x - k — 2 j/ 2 ψ(2 j x - K** · PDF p.874

## Expanded source cross-references

### R1. Function Spaces (III.29)

- **Chinese title:** 函数空间
- **Graph node:** `concept-function-spaces`
- **Occurrences:** 1
- **Evidence PDF pages:** 874
> closer to f. (In more precise mathematical terms, if p < ∞ and f belongs to the function space [III.29] L p, then P j (f) converges to f in L p.)


## Verification boundary

Definition sentences, theory statements, and concept markers come from the PDF text layer; formulae are transcribed from math-font and geometric information. Every item retains a PDF page and confidence flag. Complex matrices, fractions, radicals, scripts, and multiline expressions should still be checked against the source PDF.

<!-- MATH-CONTENT:END -->
