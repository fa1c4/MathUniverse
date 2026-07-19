---
id: section-field-analytic-number-theory-11-the-circle-method-6557595
lang: en
name: The Circle Method
name_other: 圆法
name_cn: 圆法
name_en: The Circle Method
kind: section
kind_label: Source section
branch: number-theory
branch_name: Number Theory
summary: Within “Analytic Number Theory,” this section develops the topic's definitions, questions, examples, and conceptual
  relationships for “The Circle Method.” It is indexed as part of Number Theory and connected to the source hierarchy and
  every explicit cross-reference detected in the book.
summary_cn: 本节围绕“圆法”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“解析数论”以及数论知识体系中的位置。
summary_en: Within “Analytic Number Theory,” this section develops the topic's definitions, questions, examples, and conceptual
  relationships for “The Circle Method.” It is indexed as part of Number Theory and connected to the source hierarchy and
  every explicit cross-reference detected in the book.
intuition: ''
objects:
- circle method
- major arcs
- minor arcs
- elliptic curve
- discriminant
- exponential
- sums
key_ideas: []
questions:
- Do integer solutions exist?
- How are primes distributed?
- Can local information determine a global solution?
section: IV.2 §11
book_page: 346
book_page_end: 347
pdf_page: 369
pdf_page_end: 370
author: Andrew Granville
status: null
status_cn: null
status_en: null
level: 3
value: 2.45
color: '#facc15'
keywords:
- 圆法
- The Circle Method
- IV.2 §11
- 解析数论
- Analytic Number Theory
- circle method
- major arcs
- minor arcs
- elliptic curve
- discriminant
- exponential
- sums
source_synopsis_en: ''
outline: []
parent: field-analytic-number-theory
parent_article: field-analytic-number-theory
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: 55a00914184f95097e27e36fdf30d69529a6cd3a9fd1a4c8b28e87bbaa8be068
source_character_count: 3962
content_path: en/number-theory/section-field-analytic-number-theory-11-the-circle-method-6557595.md
relations:
- target: field-analytic-number-theory
  type: belongs_to
  label: belongs to
  note: The Circle Method is a source-section node nested under Analytic Number Theory.
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: result-weil
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from The Circle Method to The Weil Conjectures (V.35); 1 occurrence(s) are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 370
  count: 1
  evidence_en:
  - has about p k - 1 summands, each of absolute value 1. (See the weil conjectures [V.35].) (3) We discussed earlier the
    fact that the values of ζ(s)
math_content_version: 0.5.0
source_catalog_id: section-field-analytic-number-theory-11-the-circle-method-6557595
definition_count: 2
theory_statement_count: 3
formula_count: 51
concept_marker_count: 7
expanded_reference_count: 1
formula_confidence:
  high: 39
  low: 5
  medium: 7
---

# The Circle Method

> 中文：**圆法**

## Overview

Within “Analytic Number Theory,” this section develops the topic's definitions, questions, examples, and conceptual relationships for “The Circle Method.” It is indexed as part of Number Theory and connected to the source hierarchy and every explicit cross-reference detected in the book.

## Knowledge-map coordinates

- Type: **Source section**
- Branch: **Number Theory**
- Source location: **IV.2 §11**
- Printed page: **346**
- PDF page: **369**
- Author: **Andrew Granville**
- Parent article: **Analytic Number Theory** / 解析数论

## Guiding questions

- Do integer solutions exist?
- How are primes distributed?
- Can local information determine a global solution?

## Direct connections

- **belongs to** → **Analytic Number Theory**: The Circle Method is a source-section node nested under Analytic Number Theory.
- **book cross-reference** → **Weil Conjectures**: The source explicitly points from The Circle Method to Weil Conjectures (1 aggregated occurrence).

## Provenance and scope

This is an original structural synopsis based on the source hierarchy, page coordinates, and explicit cross-references. It is not a reproduction or paragraph-by-paragraph translation of the book.

<!-- MATH-CONTENT:START -->

# The Circle Method: complete mathematical theory card

> 中文: **The Circle Method**

## Source and coverage

- **Source location:** IV.2 §11
- **Branch:** number-theory
- **Definition statements:** 2
- **Theory statements:** 3
- **Formulae:** 51
- **Concept markers:** 7
- **Explicit references:** 1

## Rigorous definitions and definitional statements

### D1. major arcs

- **Chinese term:** major arcs
- **Evidence:** PDF p.369-370; confidence `medium`

For in this case, ℓ ∑ ∑ e 2i πaℓ/m P = m p ⩽ n, (a,m) = 1 p ≡ a (mod m) ∑ φ(m) = μ(m) π(n) e 2i πaℓ/m π(n) φ(m). ≈ (a,m) = 1 If t is sufficiently close to ℓ/m, then P(t) ≈ P(ℓ/m); such values of t are called the major arcs and we believe that the integral over the major arcs gives, in total, a very good approximation to r(n); indeed, we get something very close to the quantity one predicts from something like (15).

### D2. exponential

- **Chinese term:** exponential
- **Evidence:** PDF p.369-370; confidence `medium`

Sums like P(j/m) in the paragraph above or more n ⩽ N e 2i πn k /m are called exponential simple sums like sums.


## Formulae and mathematical expressions

Formulae are transcribed from the PDF math fonts, script positions, and layout into Markdown LaTeX. Each item retains its Unicode source transcription, page, and confidence; `low` and `medium` items should be checked against the source page. Formula candidates that are incomplete or contain mixed prose are retained as plain-text source fragments instead of being sent to the math renderer.

### F1. equation-or-identity · PDF p.369 · `high`

$$
n = 0,
$$

- **Source transcription:** `n = 0,`
- **Context:** ⎧ ⎨ e2iπntdt = ⎩
- **Transcription note:** clean mathematical typography

### F2. equation-or-identity · PDF p.369 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
d^{2i \pi nt}t =
```

- **Source transcription:** `2iπntdt =`
- **Context:** ⎨ if n = 0, ⎩ otherwise.
- **Transcription note:** expression appears truncated

### F3. equation-or-identity · PDF p.369 · `high`

$$
p+q = n
$$

- **Source transcription:** `p+q = n`
- **Context:** solutions to the equation p+q = n with p and q prime,
- **Transcription note:** clean mathematical typography

### F4. mathematical-expression · PDF p.369 · `high`

$$
d^{\pi (p + q - n)t}t
$$

- **Source transcription:** `π(p+q-n)tdt`
- **Context:** we can express it as an integral as follows: \sum r(n) = p,q⩽n
- **Transcription note:** clean mathematical typography

### F5. inequality · PDF p.369 · `high`

$$
r(n) =_{p,q \le n}
$$

- **Source transcription:** `r(n) =p,q⩽n`
- **Context:** \sum e2iπ(p+q-n)tdt both prime
- **Transcription note:** clean mathematical typography

### F6. inequality · PDF p.369 · `high`

$$
-2i\pi nt p \text{prime}, p\le n
$$

- **Source transcription:** `-2iπntp prime, p⩽n`
- **Context:** both prime \sum The first equality holds because the integrand is 0 when p + q ̸= n and 1 otherwise, and the second is easy to
- **Transcription note:** clean mathematical typography

### F7. equation-or-identity · PDF p.369 · `high`

$$
p + q \ne n
$$

- **Source transcription:** `p + q ̸= n`
- **Context:** p + q ̸= n and 1 otherwise, and the second is easy to
- **Transcription note:** clean mathematical typography

### F8. inequality · PDF p.369 · `high`

$$
e_{p \le n}^{2i \pi pt} when t
$$

- **Source transcription:** `p⩽ne2iπpt when t`
- **Context:** is not the case. For instance, the prime number theorem for arithmetic progressions allows us to estimate small. For in this case, ℓ
- **Transcription note:** clean mathematical typography

### F9. equation-or-identity · PDF p.369 · `high`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
P(t) = ℓ/m with m
```

- **Source transcription:** `P(t) = ℓ/m with m`
- **Context:** is not the case. For instance, the prime number theorem for arithmetic progressions allows us to estimate small. For in this case, ℓ
- **Transcription note:** clean mathematical typography

### F10. inequality · PDF p.369 · `high`

$$
\pi aℓ/m p\le n,
$$

- **Source transcription:** `πaℓ/mp⩽n,`
- **Context:** \sum (a,m)=1 p≡a
- **Transcription note:** clean mathematical typography

### F11. equation-or-identity · PDF p.369 · `high`

$$
(a,m)=1
$$

- **Source transcription:** `(a,m)=1`
- **Context:** m p⩽n, p≡a (mod m)
- **Transcription note:** clean mathematical typography

### F12. equation-or-identity · PDF p.369 · `high`

$$
\phi (m)^{p \equiv a ( \operatorname{mod}}= \mu (m) \pi (n)^{m)}
$$

- **Source transcription:** `φ(m)p≡a(mod= μ(m) π(n) m)`
- **Context:** p⩽n, (a,m)=1 e2iπaℓ/m π(n) φ(m).
- **Transcription note:** clean mathematical typography

### F13. mathematical-expression · PDF p.369 · `high`

$$
\pi (n)_{\pi aℓ/m}
$$

- **Source transcription:** `πaℓ/m π(n)`
- **Context:** \sum φ(m)= μ(m) π(n) φ(m). ≈
- **Transcription note:** clean mathematical typography

### F14. mathematical-expression · PDF p.369 · `medium`

$$
\phi (m).
$$

- **Source transcription:** `φ(m).`
- **Context:** φ(m)= μ(m) π(n) e2iπaℓ/m π(n) ≈ (a,m)=1
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F15. equation-or-identity · PDF p.369 · `high`

$$
\text{if} t^{(a,m) = 1}
$$

- **Source transcription:** `If t(a,m)=1`
- **Context:** φ(m). ≈ such values of t are called the major arcs and we believe that the integral over the major arcs gives, in total,
- **Transcription note:** clean mathematical typography

### F16. mathematical-expression · PDF p.369 · `medium`

$$
ℓ/m, \text{then} P(t) \approx P(ℓ/m);
$$

- **Source transcription:** `ℓ/m, then P(t) ≈P(ℓ/m);`
- **Context:** φ(m). ≈ such values of t are called the major arcs and we believe that the integral over the major arcs gives, in total,
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F17. mathematical-expression · PDF p.370 · `high`

$$
(\alpha s + \beta )/(\gamma s + \delta )
$$

- **Source transcription:** `(αs + β)/(γs + δ)`
- **Context:** function at s is related to the value of the function at ⎧ ⎨ m-1
- **Transcription note:** clean mathematical typography

### F18. mathematical-expression · PDF p.370 · `medium`

$$
m-1
$$

- **Source transcription:** `m-1`
- **Context:** (αs + β)/(γs + δ), for some integers α, β, γ, δ satisfy- ⎨ \sum if n ≡0
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F19. mathematical-expression · PDF p.370 · `medium`

$$
n \equiv 0 (\operatorname{mod} m),
$$

- **Source transcription:** `n ≡0(mod m),`
- **Context:** m-1 \sum e2iπjn/mdt = ing αδ-βγ = 1. Sometimes an exponential sum can be
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F20. equation-or-identity · PDF p.370 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
d_{j = 0}^{\pi jn/m}t =
```

- **Source transcription:** `j=0πjn/mdt =`
- **Context:** if n ≡0 (mod m), related to the value of a modular function, and subse- (which holds for any given integer m ⩾1), we have that
- **Transcription note:** expression appears truncated

### F21. equation-or-identity · PDF p.370 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
\alpha \delta -\beta \gamma =
```

- **Source transcription:** `αδ-βγ =`
- **Context:** ing αδ-βγ = 1. Sometimes an exponential sum can be
- **Transcription note:** expression appears truncated

### F22. mathematical-expression · PDF p.370 · `high`

$$
e^{m - 1 2i \pi j(p + q - n)/m}
$$

- **Source transcription:** `m-1e2iπj(p+q-n)/m`
- **Context:** quently to the value of that modular function at another point, using the symmetry of the function. r(n) = m
- **Transcription note:** clean mathematical typography

### F23. inequality · PDF p.370 · `high`

$$
r(n) =_{p,q \le n j = 0}
$$

- **Source transcription:** `r(n) =p,q⩽nj=0`
- **Context:** \sum e2iπj(p+q-n)/m both prime There are many types of L-functions beyond Dirichlet L-
- **Transcription note:** clean mathematical typography

### F24. equation-or-identity · PDF p.370 · `high`

$$
e_{j = 0}^{m - 1 - 2i \pi jn/m} P(j/m)^{2}
$$

- **Source transcription:** `mj=-01e-2iπjn/mP(j/m)2`
- **Context:** both prime There are many types of L-functions beyond Dirichlet L- (see L-functions [III.47]). The type that has received provided m > n. A similar analysis can be used here
- **Transcription note:** clean mathematical typography

### F25. equation-or-identity · PDF p.370 · `high`

$$
y^{2} = x^{3} + ax + b
$$

- **Source transcription:** `y2= x3+ ax + b`
- **Context:** an equation of the form y2= x3+ ax + b, where the
- **Transcription note:** clean mathematical typography

### F26. mathematical-expression · PDF p.370 · `high`

$$
4a^{3} + 27b^{2}
$$

- **Source transcription:** `4a3+ 27b2`
- **Context:** discriminant 4a3+ 27b2is nonzero. The associated L-
- **Transcription note:** clean mathematical typography

### F27. inequality · PDF p.370 · `high`

$$
e_{n \le N}^{2i \pi n k /m}
$$

- **Source transcription:** `n⩽Ne2iπnk/m`
- **Context:** discriminant 4a3+ 27b2is nonzero. The associated L- Sums like P(j/m) in the paragraph above or more simple sums like function L(E, s) is most easily described in terms of its
- **Transcription note:** clean mathematical typography

### F28. inequality · PDF p.370 · `high`

$$
e_{n \le N}^{2i \pi n/m}
$$

- **Source transcription:** `n⩽Ne2iπn/m`
- **Context:** lations one does in analytic number theory. There are several techniques for investigating them. (1) It is easy to calculate the sum Here ap is an integer which, for primes p not dividing
- **Transcription note:** clean mathematical typography

### F29. definition · PDF p.370 · `high`

$$
y^{2} \equiv x^{3}+ax +b
$$

- **Source transcription:** `y2≡x3+ax +b`
- **Context:** 4a3+27b2, is defined to be p minus the number of solunomials one can often reduce to this case; for example, by writing n1 -n2 = h we have (mod p). It can be shown that each |ap| is less than
- **Transcription note:** clean mathematical typography

### F30. definition · PDF p.370 · `medium`

$$
(x, y) (\operatorname{mod} p)
$$

- **Source transcription:** `(x, y) (mod p)`
- **Context:** 4a3+27b2, is defined to be p minus the number of solunomials one can often reduce to this case; for example, by writing n1 -n2 = h we have (mod p). It can be shown that each |ap| is less than
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F31. equation-or-identity · PDF p.370 · `high`

$$
n_{1} -n_{2} = h
$$

- **Source transcription:** `n1 -n2 = h`
- **Context:** nomials one can often reduce to this case; for example, tions (x, y) (mod p) to the equation y2≡x3+ax +b when Re(s) >3 n⩽N
- **Transcription note:** clean mathematical typography

### F32. mathematical-expression · PDF p.370 · `high`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
|a_{p}|
```

- **Source transcription:** `|ap|`
- **Context:** (mod p). It can be shown that each |ap| is less than
- **Transcription note:** clean mathematical typography

### F33. mathematical-expression · PDF p.370 · `high`

$$
\pi n^{2}/m
$$

- **Source transcription:** `πn2/m`
- **Context:** nomials one can often reduce to this case; for example, tions (x, y) (mod p) to the equation y2≡x3+ax +b when Re(s) >3 n⩽N
- **Transcription note:** clean mathematical typography

### F34. inequality · PDF p.370 · `high`

$$
(s) >^{3}
$$

- **Source transcription:** `(s) >3`
- **Context:** \sum e2iπn2/m n⩽N
- **Transcription note:** clean mathematical typography

### F35. inequality · PDF p.370 · `high`

$$
n\le N
$$

- **Source transcription:** `n⩽N`
- **Context:** e2iπn2/m when Re(s) >3 \sum these values of s. Can we now extend it to the whole of
- **Transcription note:** clean mathematical typography

### F36. mathematical-expression · PDF p.370 · `medium`

$$
\pi (n\frac{2}{1}-n\frac{2}{2})/m
$$

- **Source transcription:** `π(n21-n22)/m`
- **Context:** \sum these values of s. Can we now extend it to the whole of = the complex plane, as we did for ζ(s)? This is a very
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F37. inequality · PDF p.370 · `high`

$$
e^{n 1,n 2 \le N 2i \pi h 2 /m}
$$

- **Source transcription:** `n1,n2⩽eN2iπh2/m`
- **Context:** = the complex plane, as we did for ζ(s)? This is a very e4iπhn2/m,
- **Transcription note:** clean mathematical typography

### F38. mathematical-expression · PDF p.370 · `high`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
,^{\pi hn 2 /m}
```

- **Source transcription:** `πhn2/m,`
- **Context:** deep problem—the answer is yes; in fact, it is the celee2iπh2/m = brated theorem of Andrew Wiles that implied fermat’s
- **Transcription note:** clean mathematical typography

### F39. inequality · PDF p.370 · `high`

$$
|h|\le N
$$

- **Source transcription:** `|h|⩽N`
- **Context:** = brated theorem of Andrew Wiles that implied fermat’s max{0,-h}<n2 last theorem [V.10].
- **Transcription note:** clean mathematical typography

### F40. inequality · PDF p.370 · `high`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
\le {\min0,-{hN,N}<n-^{2}h}
```

- **Source transcription:** `⩽{min0,-{hN,N}<n-2h}`
- **Context:** brated theorem of Andrew Wiles that implied fermat’s |h|⩽N Another interesting question is to understand the and the inner sum is now a geometric progression.
- **Transcription note:** clean mathematical typography

### F41. probability · PDF p.370 · `high`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
a_{p}/2\sqrt{}p
```

- **Source transcription:** `ap/2√p`
- **Context:** distribution of values of ap/2√p as we range over
- **Transcription note:** clean mathematical typography

### F42. mathematical-expression · PDF p.370 · `medium`

$$
[-1, 1]
$$

- **Source transcription:** `[-1, 1]`
- **Context:** primes p. These all lie in the interval [-1, 1]. One might
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F43. equation-or-identity · PDF p.370 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
a_{p} = \alpha _{p} +
```

- **Source transcription:** `ap = αp +`
- **Context:** algebraic numbers [IV.1] one can write ap = αp + ¯αp,
- **Transcription note:** expression appears truncated

### F44. definition · PDF p.370 · `high`

$$
e_{a 1 a 2 \cdot \cdot \cdot a k \equiv b ( \operatorname{mod} p)}^{2i \pi (a 1 + a 2 +\cdot \cdot \cdot + a k )/p}
$$

- **Source transcription:** `a1a2···ak≡b (mod p)e2iπ(a1+a2+···+ak)/p`
- **Context:** lytic number theory. For example, the “Kloosterman algebraic numbers [IV.1] one can write ap = αp + ¯αp, sum” where |αp| = √p, and αp is called the Weil number. If
- **Transcription note:** clean mathematical typography

### F45. definition · PDF p.370 · `high`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
|\alpha _{p}| = \sqrt{}p
```

- **Source transcription:** `|αp| = √p`
- **Context:** where |αp| = √p, and αp is called the Weil number. If
- **Transcription note:** clean mathematical typography

### F46. equation-or-identity · PDF p.370 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
(b, p) =
```

- **Source transcription:** `(b, p) =`
- **Context:** ai run over the integers mod p and (b, p) = 1, appears
- **Transcription note:** expression appears truncated

### F47. definition · PDF p.370 · `high`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
\alpha = \sqrt{}pe^{\pm i \theta p} , then a_{p} = 2\sqrt{}p \cos(\theta _{p})
```

- **Source transcription:** `α = √pe±iθp, then ap = 2√p cos(θp)`
- **Context:** where |αp| = √p, and αp is called the Weil number. If ai run over the integers mod p and (b, p) = 1, appears naturally in many questions; Deligne showed that it angle θp ∈[0, π]. We can then think of θp as belong-
- **Transcription note:** clean mathematical typography

### F48. mathematical-expression · PDF p.370 · `high`

$$
\theta _{p} \in [0, \pi ]
$$

- **Source transcription:** `θp ∈[0, π]`
- **Context:** angle θp ∈[0, π]. We can then think of θp as belong-
- **Transcription note:** clean mathematical typography

### F49. mathematical-expression · PDF p.370 · `high`

$$
kp^{(k - 1 )/ 2}
$$

- **Source transcription:** `kp(k-1)/2`
- **Context:** has absolute value less than or equal to kp(k-1)/2, an
- **Transcription note:** clean mathematical typography

### F50. mathematical-expression · PDF p.370 · `high`

$$
p^{k - 1}
$$

- **Source transcription:** `pk-1`
- **Context:** has about pk-1summands, each of absolute value 1.
- **Transcription note:** clean mathematical typography

### F51. equation-or-identity · PDF p.370 · `high`

$$
(s) =^{1}
$$

- **Source transcription:** `(s) =1`
- **Context:** satisfy a symmetry about the line Re(s) =1
- **Transcription note:** clean mathematical typography


## Theorems, propositions, and theory statements

### T1. Theorem · PDF p.369-370 · `high`

For instance, the prime number theorem for arithmetic progressions allows us to estimate p ⩽ n e 2i πpt when t is a rational ℓ/m with m P(t) = small.

### T2. Conjecture · PDF p.369-370 · `high`

Thus to prove the Goldbach conjecture we need to show that the contribution to the integral from the other values of t (that is, from the minor arcs) is small.

### T3. Formula / identity · PDF p.369-370 · `medium`

Also useful is the “discrete analogue” of the above: using the identity ⎧ ⎨ m - 1 ∑ if n ≡ 0 (mod m), e 2i πjn/m d t = ⎩ m otherwise j = 0 (which holds for any given integer m ⩾ 1), we have that m - 1 ∑ ∑ e 2i πj(p + q - n)/m r(n) = m p,q ⩽ n j = 0 both prime m - 1 ∑ e - 2i πjn/m P(j/m) 2 = j = 0 provided m > n.


## Mathematical concept inventory

- **circle method — 圆方法** · PDF p.369
- **major arcs — major arcs** · PDF p.369
- **minor arcs — minor arcs** · PDF p.369
- **elliptic curve — 椭圆曲线** · PDF p.370
- **discriminant — discriminant** · PDF p.370
- **exponential — exponential** · PDF p.370
- **sums — sums** · PDF p.370

## Expanded source cross-references

### R1. The Weil Conjectures (V.35)

- **Chinese title:** Weil 猜想
- **Graph node:** `result-weil`
- **Occurrences:** 1
- **Evidence PDF pages:** 370
> has about p k - 1 summands, each of absolute value 1. (See the weil conjectures [V.35].) (3) We discussed earlier the fact that the values of ζ(s)


## Verification boundary

Definition sentences, theory statements, and concept markers come from the PDF text layer; formulae are transcribed from math-font and geometric information. Every item retains a PDF page and confidence flag. Complex matrices, fractions, radicals, scripts, and multiline expressions should still be checked against the source PDF.

<!-- MATH-CONTENT:END -->
