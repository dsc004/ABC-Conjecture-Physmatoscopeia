# ABC Conjecture | Physmatoscopeia™

[![ABC I DOI](https://img.shields.io/badge/ABC_I-10.5281%2Fzenodo.25334261-126685)](https://doi.org/10.5281/zenodo.25334261)
[![ABC II DOI](https://img.shields.io/badge/ABC_II-10.5281%2Fzenodo.25361115-126685)](https://doi.org/10.5281/zenodo.25361115)

**Dr. Dhaval S. Chaudhari** · [ORCID](https://orcid.org/0009-0009-3641-2537) · PHYSMATICS Research Programme

For coprime positive integers $a+b=c$, let $R$ be the product of the distinct primes dividing $abc$. Does one constant $K$ work for every triple in $c \le K R^{7/6}$?

**Both papers are preprints. This question remains unresolved here.** Independent mathematical review, counterexamples and collaboration are welcome.

| Read | What to check | Discuss |
|---|---|---|
| [ABC I · v1.0](ABC_Conjecture_1.0.pdf) | Exponent excess, finite scan, uniformity across prime supports | [Original review thread in SGM](https://github.com/dsc004/SGM-V2.0-Mathlib-Lean/issues/1) |
| [ABC II · v1.1](ABC_II_v1.1.pdf) | Frey curves, local Euler factors, conductor growth and base change | [Review propositions 2–5](https://github.com/dsc004/ABC-Conjecture-Physmatoscopeia/issues/1) |

## A question for reviewers

Section 5 of ABC II compares two triples with $n=3\cdot 2^k+1$ for $k\ge1$.

- $(1,n,n+1)$ and $(1,n^2-1,n^2)$ differ in prime support only by the addition of 3.
- Their ratio of conductor-normalised invariants grows without bound. This compares individual triples.
- What estimates are available for the **maxima** of $c/R^{7/6}$ over nested supports? A reference or a proof for a restricted family would help.

[Start a discussion](https://github.com/dsc004/ABC-Conjecture-Physmatoscopeia/discussions) for new ideas. For a correction, give the paper version, equation number, and a calculation or reference. Comments are public. Please distinguish computational evidence from proof.

## Reproduce the checks

Run from the repository root with Python 3.10 or later. No external Python packages are needed.

```sh
python3 checks/verify.py
```

The [integer arithmetic script](checks/verify.py) counts 1,368,094 primitive triples with $a\le b$ and $2\le c\le3000$. It finds 57 with $c>R$, 19 with $c^6>R^7$, and the maximum at $(1,2400,2401)$. It also checks 20 digit lifts, local traces, 100 growth examples and the ABC II benchmark. Finite samples cannot establish a uniform bound.

[Lean/ABC.lean](Lean/ABC.lean) contains four algebraic lemmas for equations (6)–(7), (24) and (37). Run `lean Lean/ABC.lean` with Lean 4.26.0. [Check the workflow results](https://github.com/dsc004/ABC-Conjecture-Physmatoscopeia/actions). The formalisation covers polynomial identities only. The conductor and ramification arguments still require mathematical review.

## Sources and credit

The PDFs retain their original bibliographies and AI assistance disclosures. ABC II credits OpenAI (ChatGPT) for AI assistance. Both papers are available under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Cite the version-specific DOI above.

[ABC II references on Zenodo](https://zenodo.org/records/25361115#additional-details) · [Original ABC I registration](https://github.com/dsc004/SGM-V2.0-Mathlib-Lean/commit/71290a7e082e002e6da8754b32e55655dc9c79a6) · [SGM repository](https://github.com/dsc004/SGM-V2.0-Mathlib-Lean)
