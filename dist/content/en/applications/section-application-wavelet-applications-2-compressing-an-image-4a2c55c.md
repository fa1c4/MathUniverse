---
id: section-application-wavelet-applications-2-compressing-an-image-4a2c55c
lang: en
name: Compressing an Image
name_other: 图像压缩
name_cn: 图像压缩
name_en: Compressing an Image
kind: section
kind_label: Source section
branch: applications
branch_name: Applications & Interdisciplinary Mathematics
summary: Within “Wavelets and Applications,” this section develops the topic's definitions, questions, examples, and conceptual
  relationships for “Compressing an Image.” It is indexed as part of Applications & Interdisciplinary Mathematics and connected
  to the source hierarchy and every explicit cross-reference detected in the book.
summary_cn: 本节围绕“图像压缩”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“小波及其应用”以及跨学科应用知识体系中的位置。
summary_en: Within “Wavelets and Applications,” this section develops the topic's definitions, questions, examples, and conceptual
  relationships for “Compressing an Image.” It is indexed as part of Applications & Interdisciplinary Mathematics and connected
  to the source hierarchy and every explicit cross-reference detected in the book.
intuition: ''
objects:
- compressions
- pixels
- picture elements
- their
- extra
- this
- before
- last
- first
- whole
- step functions
- many
- wavelet decomposition
key_ideas: []
questions:
- How should a real system be modeled?
- What assumptions and errors does the model contain?
- How can mathematical structure produce actionable conclusions?
section: VII.3 §2
book_page: 848
book_page_end: 851
pdf_page: 871
pdf_page_end: 874
author: Ingrid Daubechies
status: null
status_cn: null
status_en: null
level: 3
value: 2.45
color: '#84cc16'
keywords:
- 图像压缩
- Compressing an Image
- VII.3 §2
- 小波及其应用
- Wavelets and Applications
- compressions
- pixels
- picture elements
- their
- extra
- this
- before
- last
- first
- whole
- step functions
- many
- wavelet decomposition
source_synopsis_en: ''
outline: []
parent: application-wavelet-applications
parent_article: application-wavelet-applications
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: 23410dd0724f0596dee04a2733255065dc539cb371a97581f7f69491bfa6eeaa
source_character_count: 11487
content_path: en/applications/section-application-wavelet-applications-2-compressing-an-image-4a2c55c.md
relations:
- target: application-wavelet-applications
  type: belongs_to
  label: belongs to
  note: Compressing an Image is a source-section node nested under Wavelets and Applications.
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
math_content_version: 0.5.0
source_catalog_id: section-application-wavelet-applications-2-compressing-an-image-4a2c55c
definition_count: 4
theory_statement_count: 0
formula_count: 26
concept_marker_count: 14
expanded_reference_count: 0
formula_confidence:
  low: 9
  medium: 3
  high: 14
---

# Compressing an Image

> 中文：**图像压缩**

## Overview

Within “Wavelets and Applications,” this section develops the topic's definitions, questions, examples, and conceptual relationships for “Compressing an Image.” It is indexed as part of Applications & Interdisciplinary Mathematics and connected to the source hierarchy and every explicit cross-reference detected in the book.

## Knowledge-map coordinates

- Type: **Source section**
- Branch: **Applications & Interdisciplinary Mathematics**
- Source location: **VII.3 §2**
- Printed page: **848**
- PDF page: **871**
- Author: **Ingrid Daubechies**
- Parent article: **Wavelets and Applications** / 小波及其应用

## Guiding questions

- How should a real system be modeled?
- What assumptions and errors does the model contain?
- How can mathematical structure produce actionable conclusions?

## Direct connections

- **belongs to** → **Wavelets and Applications**: Compressing an Image is a source-section node nested under Wavelets and Applications.

## Provenance and scope

This is an original structural synopsis based on the source hierarchy, page coordinates, and explicit cross-references. It is not a reproduction or paragraph-by-paragraph translation of the book.

<!-- MATH-CONTENT:START -->

# Compressing an Image: complete mathematical theory card

> 中文: **Compressing an Image**

## Source and coverage

- **Source location:** VII.3 §2
- **Branch:** applications
- **Definition statements:** 4
- **Theory statements:** 0
- **Formulae:** 26
- **Concept markers:** 14
- **Explicit references:** 0

## Rigorous definitions and definitional statements

### D1. pixels

- **Chinese term:** pixels
- **Evidence:** PDF p.871-874; confidence `medium`

Square B has more features, but it too contains (smaller) squares that consist of many similar pixels; again this can be used to describe this region with fewer than the 36 × 36 × 8 bits given by the naive estimate of assigning 8 bits to each pixel.

### D2. pixels

- **Chinese term:** pixels
- **Evidence:** PDF p.871-874; confidence `medium`

Together with the gray value of the whole square, this means we end up with exactly as many numbers as we had gray values for the original 2 J × 2 J pixels.

### D3. first

- **Chinese term:** first
- **Evidence:** PDF p.871-874; confidence `medium`

The data that are retained consist of • a very coarse approximation, and • additional layers giving detail at successively finer scales j, with j ranging from 0 (the coarsest level) to J - 1 (the first superpixel level).

### D4. pixels

- **Chinese term:** pixels
- **Evidence:** PDF p.871-874; confidence `medium`

Moreover, within each scale j the detail layer consists of many pieces, each of which has a definite localization (indicating to which of the super j -pixels it pertains), and all the pieces have “size” 2 j.


## Formulae and mathematical expressions

Formulae are transcribed from the PDF math fonts, script positions, and layout into Markdown LaTeX. Each item retains its Unicode source transcription, page, and confidence; `low` and `medium` items should be checked against the source page. Formula candidates that are incomplete or contain mixed prose are retained as plain-text source fragments instead of being sent to the math renderer.

### F1. equation-or-identity · PDF p.871 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
\times 384 =
```

- **Source transcription:** `×384 =`
- **Context:** each of the 256×384 = 98 304 pixels thus gives a total
- **Transcription note:** expression appears truncated

### F2. mathematical-expression · PDF p.872 · `medium`

$$
\times 36 \times
$$

- **Source transcription:** `× 36 ×`
- **Context:** than the 36 × 36 × 8 bits given by the naive estimate of
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F3. mathematical-expression · PDF p.873 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
+ [80 -16 +
```

- **Source transcription:** `+ [80 -16 +`
- **Context:** the top-right subsquare is given by 160 + [80 -16 +
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F4. equation-or-identity · PDF p.873 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
(-32)]/2 = 176.
```

- **Source transcription:** `(-32)]/2 = 176.`
- **Context:** four subsquares of a square. the top-right subsquare is given by 160 + [80 -16 + It is thus this process, rather than simply averaging over smaller and smaller squares as described above,
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F5. equation-or-identity · PDF p.873 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
\times 256 =
```

- **Source transcription:** `× 256 =`
- **Context:** 256 × 256 square requires adding 256 × 256 = 65 536
- **Transcription note:** expression appears truncated

### F6. equation-or-identity · PDF p.873 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
\times 128 =
```

- **Source transcription:** `×128 =`
- **Context:** requires adding the 256×128 = 32 768 grayscale num-
- **Transcription note:** expression appears truncated

### F7. mathematical-expression · PDF p.873 · `high`

$$
\times ^{J}2^{J}
$$

- **Source transcription:** `J×2J`
- **Context:** at the pixel level and builds up. If the image has 2J×2J
- **Transcription note:** clean mathematical typography

### F8. mathematical-expression · PDF p.873 · `high`

$$
\times ^{J - 1} 2^{J - 1}
$$

- **Source transcription:** `J-1× 2J-1`
- **Context:** of 2J-1× 2J-1“superpixels,” each of which is a small
- **Transcription note:** clean mathematical typography

### F9. equation-or-identity · PDF p.873 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
168 -152 =
```

- **Source transcription:** `168 -152 =`
- **Context:** 168 -152 = 16. Finally, we divide the four squares up
- **Transcription note:** expression appears truncated

### F10. mathematical-expression · PDF p.874 · `high`

$$
\times ^{J - 2} 2^{J - 2}
$$

- **Source transcription:** `J-2× 2J-2`
- **Context:** into 2J-2× 2J-2“super-superpixels,” each of which is
- **Transcription note:** clean mathematical typography

### F11. transform · PDF p.874 · `high`

$$
(2^{2 J} -1)/
$$

- **Source transcription:** `(22J-1)/`
- **Context:** transform, is only 8(22J-1)/3. For the 256×256 square
- **Transcription note:** clean mathematical typography

### F12. equation-or-identity · PDF p.874 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
f(x) =
```

- **Source transcription:** `f(x) =`
- **Context:** look at a function f such that f(x) = 0 except when x
- **Transcription note:** expression appears truncated

### F13. mathematical-expression · PDF p.874 · `medium`

$$
[0, 1].
$$

- **Source transcription:** `[0, 1].`
- **Context:** belongs to the interval [0, 1].
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F14. equation-or-identity · PDF p.874 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
(1 + 2^{2} + \cdot \cdot \cdot + 2^{2 (J - 1 )} ) = 2^{2 J} -
```

- **Source transcription:** `(1 + 22+ · · · + 22(J-1)) = 22J-`
- **Context:** Let us now consider successive approximations of f different positions. The total number of differences calby step functions: that is, functions that change value in only finitely many places. More precisely, for each posi-
- **Transcription note:** expression appears truncated

### F15. mathematical-expression · PDF p.874 · `medium`

$$
[0, 1]
$$

- **Source transcription:** `[0, 1]`
- **Context:** tive integer j, divide the interval [0, 1] up into 2jequal
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F16. mathematical-expression · PDF p.874 · `high`

$$
(k+1)2^{- j}
$$

- **Source transcription:** `(k+1)2-j`
- **Context:** intervals, denoting the interval from k2-jto (k+1)2-j
- **Transcription note:** clean mathematical typography

### F17. mathematical-expression · PDF p.874 · `high`

$$
k2^{- j}
$$

- **Source transcription:** `k2-j`
- **Context:** intervals, denoting the interval from k2-jto (k+1)2-j
- **Transcription note:** clean mathematical typography

### F18. mathematical-expression · PDF p.874 · `high`

$$
P_{j}(f )
$$

- **Source transcription:** `Pj(f)`
- **Context:** function Pj(f) by setting its value on Ij,k to be the aver-
- **Transcription note:** clean mathematical typography

### F19. mathematical-expression · PDF p.874 · `high`

$$
P_{3}(f )
$$

- **Source transcription:** `P3(f)`
- **Context:** ure 6, which shows the step function P3(f) for a func-
- **Transcription note:** clean mathematical typography

### F20. mathematical-expression · PDF p.874 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
f in L_{p}.)
```

- **Source transcription:** `f in Lp.)`
- **Context:** p < ∞and f belongs to the function space [III.29] ever a long stretch of Z zeros is encountered, it can be replaced by the statement “insert Z zeros now,” Each approximation Pj(f) of f can be computed eas-
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F21. mathematical-expression · PDF p.874 · `high`

$$
L_{p}, \text{then} P_{j}(f )
$$

- **Source transcription:** `Lp, then Pj(f)`
- **Context:** p < ∞and f belongs to the function space [III.29] ever a long stretch of Z zeros is encountered, it can be replaced by the statement “insert Z zeros now,” Each approximation Pj(f) of f can be computed eas-
- **Transcription note:** clean mathematical typography

### F22. mathematical-expression · PDF p.874 · `high`

$$
P_{j + 1} (f )
$$

- **Source transcription:** `Pj+1(f)`
- **Context:** ily from the approximation Pj+1(f) at the next-finer
- **Transcription note:** clean mathematical typography

### F23. mathematical-expression · PDF p.874 · `high`

$$
I_{j + 1, 2 k}
$$

- **Source transcription:** `Ij+1,2k`
- **Context:** the two intervals Ij+1,2k and Ij+1,2k+1 gives the value
- **Transcription note:** clean mathematical typography

### F24. mathematical-expression · PDF p.874 · `high`

$$
I_{j + 1, 2 k + 1}
$$

- **Source transcription:** `Ij+1,2k+1`
- **Context:** the two intervals Ij+1,2k and Ij+1,2k+1 gives the value
- **Transcription note:** clean mathematical typography

### F25. mathematical-expression · PDF p.874 · `high`

$$
I_{j + 1,l}
$$

- **Source transcription:** `Ij+1,l`
- **Context:** tion, with constant levels on the Ij+1,l, that takes on
- **Transcription note:** clean mathematical typography

### F26. mathematical-expression · PDF p.874 · `high`

$$
(I_{j + 1, 2 k}, I_{j + 1, 2 k + 1} ).
$$

- **Source transcription:** `(Ij+1,2k, Ij+1,2k+1).`
- **Context:** exactly opposite values on each pair (Ij+1,2k, Ij+1,2k+1).
- **Transcription note:** clean mathematical typography


## Theorems, propositions, and theory statements

No explicit theorem-like statement was detected in this source interval.

## Mathematical concept inventory

- **compressions — compressions** · PDF p.871
- **pixels — pixels** · PDF p.871
- **picture elements — picture elements** · PDF p.871
- **their — their** · PDF p.873
- **extra — extra** · PDF p.873
- **this — this** · PDF p.873
- **before — 之前** · PDF p.873
- **last — last** · PDF p.874
- **first — first** · PDF p.874
- **whole — whole** · PDF p.874
- **step functions — step 函数** · PDF p.874
- **many — 许多** · PDF p.874
- **wavelet decom- — wavelet decom** · PDF p.874
- **position — position** · PDF p.874

## Expanded source cross-references

No explicit bracketed cross-reference was detected in this source interval.

## Verification boundary

Definition sentences, theory statements, and concept markers come from the PDF text layer; formulae are transcribed from math-font and geometric information. Every item retains a PDF page and confidence flag. Complex matrices, fractions, radicals, scripts, and multiline expressions should still be checked against the source PDF.

<!-- MATH-CONTENT:END -->
