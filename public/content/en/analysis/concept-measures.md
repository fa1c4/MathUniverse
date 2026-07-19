---
id: concept-measures
lang: en
name: Measures
name_other: 测度
name_cn: 测度
name_en: Measures
kind: concept
kind_label: Mathematical concept
branch: analysis
branch_name: Analysis
summary: Measures is presented as a central concept associated with Analysis. The knowledge card records its mathematical
  role, motivating questions, representative structure, and links to neighboring topics.
summary_cn: 把长度、面积、质量和概率统一为对集合的可加大小函数。
summary_en: Measures is presented as a central concept associated with Analysis. The knowledge card records its mathematical
  role, motivating questions, representative structure, and links to neighboring topics.
intuition: ''
objects:
- finite
- is
- Borel
- sets
- additive
- can
- countable
- measure
- measurable
- Lebesgue integral
- sigma-algebra
- countably
- Lebesgue measure on
key_ideas: []
questions:
- Does a limit exist?
- Can error be controlled?
- What does the spectrum of a function or operator reveal?
section: III.55
book_page: 246
book_page_end: 247
pdf_page: 269
pdf_page_end: 270
author: null
status: null
status_cn: null
status_en: null
level: 2
value: 3.2
color: '#fb7185'
keywords:
- 测度
- Measures
- III.55
- 分析
- Analysis
- finite
- is
- Borel
- sets
- additive
- can
- countable
- measure
- measurable
- Lebesgue integral
- sigma-algebra
- countably
- Lebesgue measure on
source_synopsis_en: Measures is presented as a central concept associated with Analysis. The knowledge card records its mathematical
  role, motivating questions, representative structure, and links to neighboring topics.
outline: []
parent: null
parent_article: null
content_status: deep-source-theory-card
translation_quality: curated
source_kind: null
source_sha256: f5ab7f56b05473a1d6b1d70e3558c939c535391cf33d91f2061b650b14cbcb44
source_character_count: null
content_path: en/analysis/concept-measures.md
relations:
- target: branch-analysis
  type: belongs_to
  label: belongs to
  note: Measures belongs to Analysis.
  directed: true
  weight: 0.55
  hidden: true
  layer: curated
- target: concept-probability-distributions
  type: foundation_of
  label: is a foundation of
  note: Measures is a foundation of Probability Distributions.
  directed: true
  weight: 1.0
  hidden: false
  layer: curated
- target: concept-probability-distributions
  type: prerequisite
  label: is a prerequisite for
  note: Measures is a prerequisite for Probability Distributions.
  directed: true
  weight: 0.95
  hidden: false
  layer: curated
- target: concept-countability
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Measures to Countable and Uncountable Sets (III.11); 1 occurrence(s) are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 269
  count: 1
  evidence_en:
  - rationals as q 1 , q 2 , . . . (see countable and uncountable sets [III.11]), and then put an interval of length 1 around
    q 1 , one of length 1
- target: concept-dimension
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Measures to Dimension (III.17); 1 occurrence(s) are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 270
  count: 1
  evidence_en:
  - sets of measure zero that are uncountable (an example is the cantor set [III.17]). It turns out that, even with this definition,
    there are
- target: section-field-set-theory-9-projective-sets-and-descriptive-set-theory-04c236e
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Measures to Projective Sets and Descriptive Set Theory (IV.22 §9); 1 occurrence(s)
    are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 270
  count: 1
  evidence_en:
  - 'sets are one of the basic notions of descriptive set theory [IV.22 §9]: in a certain technical sense they are “easily
    describable.”'
math_content_version: 0.5.0
source_catalog_id: concept-measures
definition_count: 1
theory_statement_count: 3
formula_count: 19
concept_marker_count: 13
expanded_reference_count: 3
formula_confidence:
  medium: 3
  high: 9
  low: 7
---

# Measures

> 中文：**测度**

## Overview

Measures is presented as a central concept associated with Analysis. The knowledge card records its mathematical role, motivating questions, representative structure, and links to neighboring topics.

## Knowledge-map coordinates

- Type: **Mathematical concept**
- Branch: **Analysis**
- Source location: **III.55**
- Printed page: **246**
- PDF page: **269**

## Guiding questions

- Does a limit exist?
- Can error be controlled?
- What does the spectrum of a function or operator reveal?

## Direct connections

- **belongs to** → **Analysis**: Measures belongs to Analysis.
- **is a foundation of** → **Probability Distributions**: Measures is a foundation of Probability Distributions.
- **is a prerequisite for** → **Probability Distributions**: Measures is a prerequisite for Probability Distributions.
- **book cross-reference** → **Countable and Uncountable Sets**: The source explicitly points from Measures to Countable and Uncountable Sets (1 aggregated occurrence).
- **book cross-reference** → **Dimension**: The source explicitly points from Measures to Dimension (1 aggregated occurrence).
- **book cross-reference** → **Projective Sets and Descriptive Set Theory**: The source explicitly points from Measures to Projective Sets and Descriptive Set Theory (1 aggregated occurrence).

## Provenance and scope

This is an original structural synopsis based on the source hierarchy, page coordinates, and explicit cross-references. It is not a reproduction or paragraph-by-paragraph translation of the book.

<!-- MATH-CONTENT:START -->

# Measures: complete mathematical theory card

> 中文: **测度**

## Source and coverage

- **Source location:** III.55
- **Branch:** analysis
- **Definition statements:** 1
- **Theory statements:** 3
- **Formulae:** 19
- **Concept markers:** 13
- **Explicit references:** 3

## Rigorous definitions and definitional statements

### D1. Lebesgue measure on

- **Chinese term:** Lebesgue measure
- **Evidence:** PDF p.269-270; confidence `high`

More generally, in many other settings, one wants to end up with a sigma-algebra, containing all the sets one is interested in, on which we can define a countably additive measure, or “length function.” The above example is called Lebesgue measure on [0, 1].


## Formulae and mathematical expressions

Formulae are transcribed from the PDF math fonts, script positions, and layout into Markdown LaTeX. Each item retains its Unicode source transcription, page, and confidence; `low` and `medium` items should be checked against the source page. Formula candidates that are incomplete or contain mixed prose are retained as plain-text source fragments instead of being sent to the math renderer.

### F1. mathematical-expression · PDF p.269 · `medium`

$$
[0, 1]
$$

- **Source transcription:** `[0, 1]`
- **Context:** that the intervals cannot cover [0, 1]? Another tempt-
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F2. equation-or-identity · PDF p.269 · `high`

$$
b_{n}-a_{n} = d_{n}
$$

- **Source transcription:** `bn-an = dn`
- **Context:** nth interval has length bn-an = dn, then just translate
- **Transcription note:** clean mathematical typography

### F3. mathematical-expression · PDF p.269 · `high`

$$
[0, d_{1}], [d_{1}, d_{1}+d_{2}],....
$$

- **Source transcription:** `[0, d1], [d1, d1+d2],....`
- **Context:** the intervals to be the intervals [0, d1], [d1, d1+d2],....
- **Transcription note:** clean mathematical typography

### F4. mathematical-expression · PDF p.269 · `medium`

$$
[0, 1] \cap \mathbb{Q}
$$

- **Source transcription:** `[0, 1] ∩Q`
- **Context:** val [0, 1] ∩Q. If our intervals have lengths1
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F5. mathematical-expression · PDF p.269 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
[0,^{1}
```

- **Source transcription:** `[0,1`
- **Context:** 2, then certainly the left-to-right intervals will cover only the inter- 2]∩Q, but it is possible for the original intervals to cover all of [0, 1]∩Q, since we can just enumerate the
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F6. mathematical-expression · PDF p.269 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
]_{2}\cap \mathbb{Q}
```

- **Source transcription:** `2]∩Q`
- **Context:** 2]∩Q, but it is possible for the original intervals
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F7. mathematical-expression · PDF p.269 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
, . . ._{4} }, or\mathbb{Q}
```

- **Source transcription:** `4,...}, or Q`
- **Context:** 2, 1 3, 1 A natural first attempt would be to use finite unions of intervals: one could take the length of a set A to be
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F8. mathematical-expression · PDF p.269 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
(b_{1} -a_{1}) +
```

- **Source transcription:** `(b1 -a1) +`
- **Context:** the length of A to be the infimum of (b1 -a1) +
- **Transcription note:** expression appears truncated

### F9. mathematical-expression · PDF p.269 · `high`

$$
\cdot \cdot \cdot +(b_{n} -a_{n})
$$

- **Source transcription:** `· · ·+(bn -an)`
- **Context:** · · ·+(bn -an), taken over all finite unions of intervals
- **Transcription note:** clean mathematical typography

### F10. definition · PDF p.269 · `high`

$$
[a_{1}, b_{1}] \cup \cdot \cdot \cdot \cup [a_{n}, b_{n}]
$$

- **Source transcription:** `[a1, b1] ∪· · · ∪[an, bn]`
- **Context:** the length of A to be the infimum of (b1 -a1) + · · ·+(bn -an), taken over all finite unions of intervals Unfortunately, this definition has some very undesirable properties. For example, the length of the set of all
- **Transcription note:** clean mathematical typography

### F11. mathematical-expression · PDF p.269 · `high`

$$
[a_{1}, b_{1}], [a_{2}, b_{2}],...
$$

- **Source transcription:** `[a1, b1], [a2, b2],...`
- **Context:** other words, given intervals [a1, b1], [a2, b2],..., with
- **Transcription note:** clean mathematical typography

### F12. mathematical-expression · PDF p.269 · `medium`

$$
[0, 1].
$$

- **Source transcription:** `[0, 1].`
- **Context:** as would the length of all irrational numbers in [0, 1].
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F13. inequality · PDF p.269 · `high`

$$
(b_{n} -a_{n}) <
$$

- **Source transcription:** `(bn -an) <`
- **Context:** (bn -an) < 1, is it possible that their union equals
- **Transcription note:** clean mathematical typography

### F14. mathematical-expression · PDF p.270 · `low`

$$
(b_{1}-a_{1})+(b_{2}-a_{2})+\cdot \cdot \cdot
$$

- **Source transcription:** `(b1-a1)+(b2-a2)+· · ·`
- **Context:** lows: the length (or measure, to give it its usual name) of transfinite hierarchy of Borel sets.) The sigma-algebra of all Borel sets is smaller than the sigma-algebra of over all unions of intervals [a1, b1]∪[a2, b2]∪· · · that
- **Transcription note:** expression appears truncated

### F15. mathematical-expression · PDF p.270 · `low`

$$
[a_{1}, b_{1}]\cup [a_{2}, b_{2}]\cup \cdot \cdot \cdot
$$

- **Source transcription:** `[a1, b1]∪[a2, b2]∪· · ·`
- **Context:** over all unions of intervals [a1, b1]∪[a2, b2]∪· · · that
- **Transcription note:** expression appears truncated

### F16. mathematical-expression · PDF p.270 · `high`

$$
[0, 1]^{2}
$$

- **Source transcription:** `[0, 1]2`
- **Context:** countably additive measure: we could work in [0, 1]2
- **Transcription note:** clean mathematical typography

### F17. definition · PDF p.270 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
[0, 1])
```

- **Source transcription:** `[0, 1])`
- **Context:** tion f (defined on [0, 1], say, and taking values in [0, 1])
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F18. inequality · PDF p.270 · `high`

$$
{(x, y) : y \le f(x)}
$$

- **Source transcription:** `{(x, y) : y ⩽f(x)}`
- **Context:** is, the measure of the set {(x, y) : y ⩽f(x)}. Many
- **Transcription note:** clean mathematical typography

### F19. mathematical-expression · PDF p.270 · `high`

$$
f_{n}(x)
$$

- **Source transcription:** `fn(x)`
- **Context:** and fn(x) converges to f(x) for every x, then f
- **Transcription note:** clean mathematical typography


## Theorems, propositions, and theory statements

### T1. Theory statement · PDF p.269-270 · `medium`

This observation shows that the answer to our problem must involve properties of the reals that are not shared by the rationals, which wrecks any kind of “it is obvious” argument.

### T2. Theory statement · PDF p.269-270 · `medium`

However, it can be shown that for all “reasonable” sets the measure is additive.

### T3. Theory statement · PDF p.269-270 · `medium`

This is a very useful fact, since it can be shown that every set that arises naturally in mathematics, or that has an explicit definition, is measurable: intervals, finite unions of intervals, countable unions of intervals, Cantor sets, things involving rationals or irrationals, and so on.


## Mathematical concept inventory

- **finite — 有限** · PDF p.269
- **is — 是** · PDF p.269
- **Borel — Borel** · PDF p.270
- **sets — 集合** · PDF p.270
- **additive — additive** · PDF p.270
- **can — 能够** · PDF p.270
- **countable — countable** · PDF p.270
- **measure — measure** · PDF p.270
- **measurable — measurable** · PDF p.270
- **Lebesgue integral — Lebesgue integral** · PDF p.270
- **sigma-algebra — sigma-algebra** · PDF p.270
- **countably — countably** · PDF p.270
- **Lebesgue measure on — Lebesgue measure** · PDF p.270

## Expanded source cross-references

### R1. Countable and Uncountable Sets (III.11)

- **Chinese title:** 可数集与不可数集
- **Graph node:** `concept-countability`
- **Occurrences:** 1
- **Evidence PDF pages:** 269
> rationals as q 1, q 2,... (see countable and uncountable sets [III.11]), and then put an interval of length 1 around q 1, one of length 1

### R2. Dimension (III.17)

- **Chinese title:** 维数
- **Graph node:** `concept-dimension`
- **Occurrences:** 1
- **Evidence PDF pages:** 270
> sets of measure zero that are uncountable (an example is the cantor set [III.17]). It turns out that, even with this definition, there are

### R3. Projective Sets and Descriptive Set Theory (IV.22 §9)

- **Chinese title:** Projective Sets and Descriptive Set Theory
- **Graph node:** `section-field-set-theory-9-projective-sets-and-descriptive-set-theory-04c236e`
- **Occurrences:** 1
- **Evidence PDF pages:** 270
> sets are one of the basic notions of descriptive set theory [IV.22 §9]: in a certain technical sense they are “easily describable.”


## Verification boundary

Definition sentences, theory statements, and concept markers come from the PDF text layer; formulae are transcribed from math-font and geometric information. Every item retains a PDF page and confidence flag. Complex matrices, fractions, radicals, scripts, and multiline expressions should still be checked against the source PDF.

<!-- MATH-CONTENT:END -->
