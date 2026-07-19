---
id: concept-quantum-computation
lang: en
name: Quantum Computation
name_other: 量子计算
name_cn: 量子计算
name_en: Quantum Computation
kind: concept
kind_label: Mathematical concept
branch: computation
branch_name: Computation, Algorithms & Numerics
summary: Quantum Computation is presented as a central concept associated with Computation, Algorithms & Numerics. The knowledge
  card records its mathematical role, motivating questions, representative structure, and links to neighboring topics.
summary_cn: 利用叠加、纠缠和量子测量设计计算模型与算法。
summary_en: Quantum Computation is presented as a central concept associated with Computation, Algorithms & Numerics. The
  knowledge card records its mathematical role, motivating questions, representative structure, and links to neighboring topics.
intuition: ''
objects:
- probabilistic computation
- probability amplitudes
- quantum
- knowledge
- really is
- cancelation
key_ideas: []
questions:
- Is the problem computable?
- How much time and memory does an algorithm require?
- Is the approximation error stable?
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
- probabilistic computation
- probability amplitudes
- quantum
- knowledge
- really is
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
content_path: en/computation/concept-quantum-computation.md
relations:
- target: branch-computation
  type: belongs_to
  label: belongs to
  note: Quantum Computation belongs to Computation, Algorithms & Numerics.
  directed: true
  weight: 0.55
  hidden: true
  layer: curated
- target: field-computational-complexity
  type: extends
  label: extends
  note: Quantum Computation extends Computational Complexity.
  directed: true
  weight: 1.0
  hidden: false
  layer: curated
- target: field-computational-complexity
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Quantum Computation to Computational Complexity (IV.20); 1 occurrence(s) are aggregated.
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
  label: book cross-reference
  note: The source explicitly points from Quantum Computation to Factoring Composite Numbers (IV.3 §3); 1 occurrence(s) are
    aggregated.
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
  label: book cross-reference
  note: The source explicitly points from Quantum Computation to The Fast Fourier Transform (III.26); 1 occurrence(s) are
    aggregated.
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
  label: book cross-reference
  note: The source explicitly points from Quantum Computation to Hilbert Spaces (III.37); 1 occurrence(s) are aggregated.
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
  label: book cross-reference
  note: The source explicitly points from Quantum Computation to Normed Spaces and Banach Spaces (III.62); 1 occurrence(s)
    are aggregated.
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
  label: book cross-reference
  note: The source explicitly points from Quantum Computation to Probability Distributions (III.71); 1 occurrence(s) are aggregated.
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
  label: book cross-reference
  note: The source explicitly points from Quantum Computation to Pseudorandomness (IV.20 §7.1); 1 occurrence(s) are aggregated.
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
  label: book cross-reference
  note: The source explicitly points from Quantum Computation to Public-Key Cryptography (VII.7 §5); 1 occurrence(s) are aggregated.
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
  label: book cross-reference
  note: The source explicitly points from Quantum Computation to Reducibility and NP-Completeness (IV.20 §4); 1 occurrence(s)
    are aggregated.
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
  label: book cross-reference
  note: The source explicitly points from Quantum Computation to Unitary and Orthogonal Maps (III.50 §3.1); 1 occurrence(s)
    are aggregated.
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

# Quantum Computation

> 中文：**量子计算**

## Overview

Quantum Computation is presented as a central concept associated with Computation, Algorithms & Numerics. The knowledge card records its mathematical role, motivating questions, representative structure, and links to neighboring topics.

## Knowledge-map coordinates

- Type: **Mathematical concept**
- Branch: **Computation, Algorithms & Numerics**
- Source location: **III.74**
- Printed page: **269**
- PDF page: **292**

## Guiding questions

- Is the problem computable?
- How much time and memory does an algorithm require?
- Is the approximation error stable?

## Direct connections

- **belongs to** → **Computation, Algorithms & Numerics**: Quantum Computation belongs to Computation, Algorithms & Numerics.
- **extends** → **Computational Complexity**: Quantum Computation extends Computational Complexity.
- **book cross-reference** → **Computational Complexity**: The source explicitly points from Quantum Computation to Computational Complexity (1 aggregated occurrence).
- **book cross-reference** → **Factoring Composite Numbers**: The source explicitly points from Quantum Computation to Factoring Composite Numbers (1 aggregated occurrence).
- **book cross-reference** → **Fast Fourier Transform**: The source explicitly points from Quantum Computation to Fast Fourier Transform (1 aggregated occurrence).
- **book cross-reference** → **Hilbert Spaces**: The source explicitly points from Quantum Computation to Hilbert Spaces (1 aggregated occurrence).
- **book cross-reference** → **Normed Spaces and Banach Spaces**: The source explicitly points from Quantum Computation to Normed Spaces and Banach Spaces (1 aggregated occurrence).
- **book cross-reference** → **Probability Distributions**: The source explicitly points from Quantum Computation to Probability Distributions (1 aggregated occurrence).
- **book cross-reference** → **Pseudorandomness**: The source explicitly points from Quantum Computation to Pseudorandomness (1 aggregated occurrence).
- **book cross-reference** → **Public-Key Cryptography**: The source explicitly points from Quantum Computation to Public-Key Cryptography (1 aggregated occurrence).
- **book cross-reference** → **Reducibility and NP-Completeness**: The source explicitly points from Quantum Computation to Reducibility and NP-Completeness (1 aggregated occurrence).
- **book cross-reference** → **Unitary and Orthogonal Maps**: The source explicitly points from Quantum Computation to Unitary and Orthogonal Maps (1 aggregated occurrence).

## Provenance and scope

This is an original structural synopsis based on the source hierarchy, page coordinates, and explicit cross-references. It is not a reproduction or paragraph-by-paragraph translation of the book.

<!-- MATH-CONTENT:START -->

# Quantum Computation: complete mathematical theory card

> 中文: **量子计算**

## Source and coverage

- **Source location:** III.74
- **Branch:** computation
- **Definition statements:** 10
- **Theory statements:** 2
- **Formulae:** 21
- **Concept markers:** 9
- **Explicit references:** 10

## Rigorous definitions and definitional statements

### D1. ability amplitudes

- **Chinese term:** ability amplitudes
- **Evidence:** PDF p.292-295; confidence `medium`

The coefficients in this linear combination are called probability amplitudes : the modulus squared of the coefficient associated with a state tells you the probability of finding that the particle is in that state if you do a measurement.

### D2. putation

- **Chinese term:** putation
- **Evidence:** PDF p.292-295; confidence `high`

Fortunately, however, one can understand quantum computation without solving the measurement problem, as it is called: indeed, one can get away with not understanding quantum mechanics at all.

### D3. Definition 3

- **Chinese term:** Definition 3
- **Evidence:** PDF p.292-295; confidence `medium`

The “state space” of a probabilistic computer consists of all possible probability distributions on Q n, or equivalently all possible functions p : Q n → [0, 1] σ ∈ Q n p σ = 1.

### D4. tum

- **Chinese term:** tum
- **Evidence:** PDF p.292-295; confidence `high`

The state space of a quansuch that tum computer also consists of functions defined on Q n, but there are two differences.

### D5. Definition 5

- **Chinese term:** Definition 5
- **Evidence:** PDF p.292-295; confidence `medium`

We shall explain what this means later.

### D6. putation

- **Chinese term:** putation
- **Evidence:** PDF p.292-295; confidence `medium`

Thus, an elementary operation of quantum computation consists in acting on the state space by means of a very special sort of unitary map.

### D7. Definition 7

- **Chinese term:** Definition 7
- **Evidence:** PDF p.292-295; confidence `medium`

But what does this mean, when the state is not a basis state but rather a superposition of such states?

### D8. ability amplitudes

- **Chinese term:** ability amplitudes
- **Evidence:** PDF p.292-295; confidence `medium`

This is why the numbers λ σ are called probability amplitudes.

### D9. putation

- **Chinese term:** putation
- **Evidence:** PDF p.292-295; confidence `medium`

1 One might think so, since the state space is so much bigger than it is for a classical computation (it is 2 n dimensional rather than merely n dimensional), and the reassembly process means that we can potentially afford to visit remote parts of the state space, where all coefficients might be of very similar (and small) magnitudes, and come back again to a state where a useful 1.

### D10. Definition 10

- **Chinese term:** Definition 10
- **Evidence:** PDF p.292-295; confidence `medium`

However, the very vastness of this space means that most states are completely inaccessible unless one is prepared to use a vast number of basic operations.


## Formulae and mathematical expressions

Formulae are transcribed from the PDF math fonts, script positions, and layout into Markdown LaTeX. Each item retains its Unicode source transcription, page, and confidence; `low` and `medium` items should be checked against the source page. Formula candidates that are incomplete or contain mixed prose are retained as plain-text source fragments instead of being sent to the math renderer.

### F1. equation-or-identity · PDF p.293 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
|\psi ⟩= (1/
```

- **Source transcription:** `|ψ⟩= (1/`
- **Context:** 2)|01101⟩+ (i/ 2)|11001⟩. To get from one state to another, we again apply “local” operations, but adapted to the new, Hilbert
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F2. mathematical-expression · PDF p.293 · `high`

$$
2)|01101\rangle + (i/
$$

- **Source transcription:** `2)|01101⟩+ (i/`
- **Context:** √ 2)|11001⟩. in is |ψ⟩= (1/
- **Transcription note:** clean mathematical typography

### F3. mathematical-expression · PDF p.293 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
2)|11001⟩.
```

- **Source transcription:** `2)|11001⟩.`
- **Context:** √ 2)|01101⟩+ (i/ in is |ψ⟩= (1/ To get from one state to another, we again apply
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F4. equation-or-identity · PDF p.293 · `high`

$$
\tau = (\sigma _{1}, \sigma _{2}, \sigma _{3}),
$$

- **Source transcription:** `τ = (σ1, σ2, σ3),`
- **Context:** are eight possibilities for the triple τ = (σ1, σ2, σ3),
- **Transcription note:** clean mathematical typography

### F5. mathematical-expression · PDF p.293 · `high`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
\mu : Q_{3} \to
```

- **Source transcription:** `μ : Q3 →`
- **Context:** smaller state space: the space of all functions μ : Q3 →
- **Transcription note:** clean mathematical typography

### F6. equation-or-identity · PDF p.293 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
|_{\tau \in Q 3}\mu _{\tau}|^{2} =
```

- **Source transcription:** `τ∈Q3|μτ|2 =`
- **Context:** which we could think of as the basis states in a much smaller state space: the space of all functions μ : Q3 → C such that that take unit vectors to unit vectors in a complex
- **Transcription note:** expression appears truncated

### F7. mathematical-expression · PDF p.293 · `medium`

$$
|000\rangle
$$

- **Source transcription:** `|000⟩`
- **Context:** ble operation on these three bits would send |000⟩to
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F8. mathematical-expression · PDF p.293 · `high`

$$
|111\rangle to (i|000\rangle + |111\rangle )/
$$

- **Source transcription:** `|111⟩to (i|000⟩+ |111⟩)/`
- **Context:** √ (|000⟩+ i|111⟩)/ 2, leaving all other three-bit sequences as they are. If
- **Transcription note:** clean mathematical typography

### F9. mathematical-expression · PDF p.293 · `high`

$$
(|000\rangle + i|111\rangle )/
$$

- **Source transcription:** `(|000⟩+ i|111⟩)/`
- **Context:** √ 2 and |111⟩to (i|000⟩+ |111⟩)/ 2,
- **Transcription note:** clean mathematical typography

### F10. mathematical-expression · PDF p.293 · `medium`

$$
|01000\rangle
$$

- **Source transcription:** `|01000⟩`
- **Context:** our initial basis state is |01000⟩, then the first, sec-
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F11. mathematical-expression · PDF p.293 · `high`

$$
(|01000\rangle + i|11110\rangle )/
$$

- **Source transcription:** `(|01000⟩+ i|11110⟩)/`
- **Context:** resulting state at the end of the operation would be √ 2. Now that we have explained what a basic operation
- **Transcription note:** clean mathematical typography

### F12. mathematical-expression · PDF p.293 · `high`

$$
p : Q_{n} \to [0, 1]
$$

- **Source transcription:** `p : Qn →[0, 1]`
- **Context:** or equivalently all possible functions p : Qn →[0, 1]
- **Transcription note:** clean mathematical typography

### F13. equation-or-identity · PDF p.293 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
p_{\sigma \in Q n \sigma} =
```

- **Source transcription:** `σ∈Qnpσ=`
- **Context:** σ∈Qnpσ= 1. The state space of a quan-
- **Transcription note:** expression appears truncated

### F14. mathematical-expression · PDF p.293 · `high`

$$
\lambda : Q_{n} \to \mathbb{C}
$$

- **Source transcription:** `λ : Qn →C`
- **Context:** complex as well as real values. Second, if λ : Qn →C
- **Transcription note:** clean mathematical typography

### F15. matrix · PDF p.293 · `high`

$$
\times ^{k} 2^{k}
$$

- **Source transcription:** `k× 2k`
- **Context:** copies of the 2k× 2kunitary matrix used to manipu-
- **Transcription note:** clean mathematical typography

### F16. equation-or-identity · PDF p.293 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
|_{\sigma \in Q n}\lambda |^{2} =
```

- **Source transcription:** `σ∈Qn|λ|2 =`
- **Context:** σ∈Qn|λ|2 = 1. In other words, λ is a unit vec-
- **Transcription note:** expression appears truncated

### F17. mathematical-expression · PDF p.293 · `high`

$$
ℓ_{2}(Q_{n},\mathbb{C})
$$

- **Source transcription:** `ℓ2(Qn, C)`
- **Context:** tor in the hilbert space [III.37] ℓ2(Qn, C) rather than
- **Transcription note:** clean mathematical typography

### F18. probability · PDF p.293 · `high`

$$
ℓ_{1}(Q_{n},\mathbb{R})
$$

- **Source transcription:** `ℓ1(Qn, R)`
- **Context:** ℓ1(Qn, R). The scalars λσ are the probability ampli-
- **Transcription note:** clean mathematical typography

### F19. probability · PDF p.293 · `high`

$$
\lambda _{\sigma \in Q n \sigma} |\sigma \rangle
$$

- **Source transcription:** `σ∈Qnλσ|σ⟩`
- **Context:** σ∈Qnλσ|σ⟩, then the probability that
- **Transcription note:** clean mathematical typography

### F20. equation-or-identity · PDF p.293 · `high`

$$
n = 5,
$$

- **Source transcription:** `n = 5,`
- **Context:** Dirac’s notation is again used. For instance, if n = 5,
- **Transcription note:** clean mathematical typography

### F21. mathematical-expression · PDF p.294 · `high`

$$
|\lambda _{\sigma} |^{2}
$$

- **Source transcription:** `|λσ |2`
- **Context:** we observe 1 is the sum of all |λσ |2such that the kth
- **Transcription note:** clean mathematical typography


## Theorems, propositions, and theory statements

### T1. Theory statement · PDF p.292-295 · `medium`

(Similarly, and for similar reasons, one could in principle do significant work in theoretical computer science without having the slightest idea what a transistor is or how it works.) To understand quantum computation it is helpful to look at two other models of computation.

### T2. Theory statement · PDF p.292-295 · `medium`

This probability distribution will depend on the initial string, and therefore it can in principle give us useful information about that string.


## Mathematical concept inventory

- **probabilistic com- — 概率 com** · PDF p.292
- **putation — putation** · PDF p.292
- **prob- — prob** · PDF p.292
- **ability amplitudes — ability amplitudes** · PDF p.292
- **quan- — quan** · PDF p.293
- **tum — tum** · PDF p.293
- **knowledge — knowledge** · PDF p.294
- **really is — really 是** · PDF p.294
- **cancelation — cancelation** · PDF p.294

## Expanded source cross-references

### R1. The Fast Fourier Transform (III.26)

- **Chinese title:** 快速傅里叶变换
- **Graph node:** `concept-fft`
- **Occurrences:** 1
- **Evidence PDF pages:** 294
> Shor’s use of a quantum computer to calculate fast fourier transforms [III.26] extremely rapidly. The fast Fourier transform has a symmetry that allows the

### R2. Hilbert Spaces (III.37)

- **Chinese title:** 希尔伯特空间
- **Graph node:** `concept-hilbert-spaces`
- **Occurrences:** 1
- **Evidence PDF pages:** 293
> that tor in the hilbert space [III.37] ℓ 2 (Q n, C) rather than a nonnegative unit vector in the banach space [III.62]

### R3. Unitary and Orthogonal Maps (III.50 §3.1)

- **Chinese title:** Unitary and Orthogonal Maps
- **Graph node:** `section-concept-linear-operators-3-1-unitary-and-orthogonal-maps-aa387a3`
- **Occurrences:** 1
- **Evidence PDF pages:** 293
> that take unit vectors to unit vectors in a complex Hilbert space are the unitary maps [III.50 §3.1], and these are indeed what are used.

### R4. Normed Spaces and Banach Spaces (III.62)

- **Chinese title:** 赋范空间与巴拿赫空间
- **Graph node:** `concept-banach-spaces`
- **Occurrences:** 1
- **Evidence PDF pages:** 293
> tor in the hilbert space [III.37] ℓ 2 (Q n, C) rather than a nonnegative unit vector in the banach space [III.62] ℓ 1 (Q n, R). The scalars λ σ are the probability ampli-

### R5. Probability Distributions (III.71)

- **Chinese title:** 概率分布
- **Graph node:** `concept-probability-distributions`
- **Occurrences:** 1
- **Evidence PDF pages:** 293
> think of the state of the computer as a probability distribution [III.71] on Q n. This probability distribution will depend on the initial string, and therefore it can in

### R6. Computational Complexity (IV.20)

- **Chinese title:** 计算复杂性
- **Graph node:** `field-computational-complexity`
- **Occurrences:** 1
- **Evidence PDF pages:** 292
> to you, then you are strongly advised to read the first few sections of computational complexity [IV.20] before continuing with this article.

### R7. Reducibility and NP-Completeness (IV.20 §4)

- **Chinese title:** Reducibility and NP-Completeness
- **Graph node:** `section-field-computational-complexity-4-reducibility-and-np-completeness-74c409b`
- **Occurrences:** 1
- **Evidence PDF pages:** 295
> [IV.20 §4] problems? The majority opinion is that they cannot, and indeed the statement that they cannot is

### R8. Pseudorandomness (IV.20 §7.1)

- **Chinese title:** Pseudorandomness
- **Graph node:** `section-field-computational-complexity-7-1-pseudorandomness-8959be0`
- **Occurrences:** 1
- **Evidence PDF pages:** 292
> sons for believing that all algorithms that use randomness can in fact be “derandomized.” See [IV.20 §7.1] for details.)

### R9. Factoring Composite Numbers (IV.3 §3)

- **Chinese title:** Factoring Composite Numbers
- **Graph node:** `section-field-computational-number-theory-3-factoring-composite-numbers-44cf453`
- **Occurrences:** 1
- **Evidence PDF pages:** 294
> raphy [VII.7 §5] and computational number theory [IV.3 §3] for further discussion of these problems.) Can a machine be built that would actually be able

### R10. Public-Key Cryptography (VII.7 §5)

- **Chinese title:** Public-Key Cryptography
- **Graph node:** `section-application-cryptography-5-public-key-cryptography-26fc6d1`
- **Occurrences:** 1
- **Evidence PDF pages:** 294
> computer security. (See mathematics and cryptography [VII.7 §5] and computational number theory [IV.3 §3] for further discussion of these problems.)


## Verification boundary

Definition sentences, theory statements, and concept markers come from the PDF text layer; formulae are transcribed from math-font and geometric information. Every item retains a PDF page and confidence flag. Complex matrices, fractions, radicals, scripts, and multiline expressions should still be checked against the source PDF.

<!-- MATH-CONTENT:END -->
