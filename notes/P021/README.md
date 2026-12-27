[All notes](../../README.md) · [中文](README.zh-CN.md)

# Finite-sample constraints between the two directions of Chatterjee's rank correlation

P021 · Suvun · v0.1.0 · Proof draft

[Proof](proof.md) · [Verifier](verify.py)

**Question.** Chatterjee's rank correlation ξ_n has a direction. How far y is determined by x and how far x is determined by y can give two different numbers. How far apart can they be on the same data? When one is very low, how high can the other be?

**Definition.** The data have no ties and n ≥ 2. Sort by x and write down the ranks of y in that order. This gives a permutation σ. Let D(σ) be the sum of the absolute differences between neighbouring ranks. Then ξ_n(X→Y) = 1 − 3D(σ)/(n²−1). Exchanging x and y replaces σ by its inverse σ⁻¹.

**Results.** For every n ≥ 2 and every σ:

1. 2D(σ) − D(σ⁻¹) ≤ n² − 3n + 3. Exactly 2(n−1) permutations attain equality, and the proof lists them all.
2. The maximum of D(σ) − D(σ⁻¹) is (n−2)(n−3)/2. In terms of ξ_n, the largest gap between the two directions is 3(n−2)(n−3)/(2(n²−1)). For even n ≥ 4, exactly four permutations maximize D(σ) − D(σ⁻¹).
3. For every integer d from n(n−1)/2 to ⌊n²/2⌋−1, the minimum of D(σ⁻¹) given D(σ) = d is exactly 2d − (n²−3n+3). The proof also gives a formula for the maximum of λD(σ) − D(σ⁻¹) when λ ≥ 1.

**Open.** For odd n ≥ 5, the number of permutations attaining the maximum in item 2 is not proved. Exact computation gives four for every odd n from 5 to 13.

## An example by hand

Take n = 6, let x run from 1 to 6, and let y be 1, 6, 2, 5, 3, 4.

| Direction | Rank sequence | Sum of neighbouring differences | ξ_6 |
| --- | --- | ---: | ---: |
| X→Y | 1, 6, 2, 5, 3, 4 | 5+4+3+2+1 = 15 | 1 − 45/35 = −2/7 |
| Y→X | 1, 3, 5, 6, 4, 2 | 2+2+1+2+2 = 9 | 1 − 27/35 = 8/35 |

The two directions differ by 18/35, which is the maximum for n = 6. Also 2×15 − 9 = 21 = 36 − 18 + 3, so item 1 holds with equality.

The worst-case gap tends to 3/2. A different sample can be chosen at each size. This says little about typical random samples. We constrain some joint values and leave the general feasibility question open here.

## Reproduce in this directory

Run `python3 -I -B check.py` with Python 3.9+ and its standard library. The script checks file hashes, runs the verifier and compares its output to [expected.txt](expected.txt). Look for `gap=18/35` and a final `PASS`. The `xi(x, y)` function in `verify.py` expects two equal-length columns of finite integers or floats without ties.

The checks enumerate n=2 through 9, compute both maxima and counts by subset DP for n=10 through 13 and test constructions up to n=120. Finite tests cannot establish a theorem for every n. Counts for the weighted difference and the signed gap refer to separate objectives. For n ≥ 4, count both signs for the absolute gap.

AI assisted with derivation, writing and verification. No formal verification, independent human peer review or priority claim. [Report a counterexample](../../CONTRIBUTING.md) with the permutation, sign and first failing step. [Citation](CITATION.cff) · [MIT for code, CC BY 4.0 for original text and outputs](../../LICENSE.md)

## Related work

See equation (1.1) in the first paper for the definition, Theorem 8 and p. 11:11 in the second for one-direction extrema and joint feasibility, and Section 3 in the third for a related construction comparing different coefficients.

- Chatterjee, [A new coefficient of correlation](https://arxiv.org/pdf/1909.10140)
- Bulteau, Giraudo & Vialette, [Disorders and Permutations](https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.CPM.2021.11)
- Zhang, [On relationships between Chatterjee’s and Spearman’s correlation coefficients](https://arxiv.org/pdf/2302.10131)
