[All notes](../../README.md) · [中文](README.zh-CN.md)

# The value of the common-factor game

Suvun · P022 · v0.1.0 · Proof draft

[Markdown](proof.md) · [Verifier](verify.py)

**Question.** Two players simultaneously choose integers from 2 to n. The first player scores 1 if the two numbers have a common factor above 1, and 0 otherwise. The first player wants a high score and the second a low one. Both may randomize. What average score can the first player guarantee? This number is the value of the game, written v(n).

**Result.** For every n ≥ 2,

```math
v(n)=\frac{1}{\pi(n)-\pi(\sqrt n)+D(n)/2}
```

Here π(x) counts the primes up to x. D(n) is a nonnegative integer that can be computed directly from a table of primes. Let k = π(√n) and let p₁<p₂<… be all primes. For n ≥ 4, D(n) is the largest of the following entries. For n = 2, 3 it is 0.

- 0.
- 2, counted only when n < pₖ·pₖ₊₁.
- k+1−i−π(⌊n/pₖ₊ᵢ⌋), for every positive integer i with pₖ₊ᵢ ≤ n.

The main part of the formula comes from a simple fact. Two distinct primes above √n have product above n, so one choice by the first player can serve at most one of them. D(n)/2 is the correction to this count.

## Examples by hand

**n = 5.** The primes are 2, 3 and 5, and no number up to 5 has two distinct prime factors. Both players choose uniformly among 2, 3 and 5, and the value is 1/3. In the formula π(5)−π(√5) = 2, and 5 < 2×3 gives D = 2, so the value is 1/(2+1).

**n = 6.** The new number 6 contains both 2 and 3. The first player chooses 6 or 5 with probability one half each, and every reply shares a factor with at least one of them. The second player chooses 3 or 5 with probability one half each, and no choice by the first player contains both. The value is 1/2. In the formula D = 0, which gives 1/2.

**n = 437.** Give 323, 391 and 437 half a unit each. This covers 17, 19 and 23 once each. Give the 75 primes starting at 29 one unit each, replacing the first six by their products with 13, 11, 7, 5, 3 and 2 respectively. All primes are now covered. For the opponent give half a unit each to 17, 19 and 23 and one each to primes from 29 through 437. Two whole units, a whole plus a half, or three halves would each require a product above 437. Divide each strategy by its total of 76.5 to get probabilities. The value is 2/153.

## Size of the correction

For n = 2 and 3 the correction is zero. For 4 ≤ n ≤ 436 the correction is only 0 or 1, and it is 1 exactly when pₖ² ≤ n < pₖ·pₖ₊₁. This simple rule stops working at 437.

| n | π(n)−π(√n) | Correction D(n)/2 | 1/v(n) | Remark |
| --- | ---: | ---: | ---: | --- |
| 437 = 19×23 | 76 | 1/2 | 153/2 | First failure of the simple rule |
| 2209 = 47² | 314 | 1 | 315 | |
| 11881 = 109² | 1394 | 2 | 1396 | Correction first exceeds 1 |

At n = 19444561² the correction is at least 102.5. Whether it grows without bound is supported only by numerical evidence and is not proved.

## Corrections and checks

An earlier draft placed the first failure at 11881. It occurs at **437**. The correction first exceeds one at 11881. At 2209 its corrected value is **1** instead of 1/2.

[Section 4](proof.md) uses [Rosser and Schoenfeld (1962), p. 69](https://denisevellachemla.eu/Rosser-Schoenfeld-1962.pdf#page=6), equations (3.5) and (3.6). Section 6 distinguishes ordinary and fractional domination. AI tools assisted with derivation, writing and checks. No independent human peer review, formal verification or claim of priority. Finite checks cover only the stated cases.

The verifier constructs the row strategy by matching. It tests every pure reply by gcd for 2 through 250, 437 and 2209. It checks prime constraints for 251 through 2500, 11880 and 11881, and rejects three false claims.

Run here with Python 3.9+ and the standard library. The check verifies file digests, compares [expected output](expected.txt) and ends in `PASS`.

~~~sh
python3 -I -B check.py
~~~

[Report errors](../../CONTRIBUTING.md) with n, moves and expected output. [Cite](CITATION.cff) · [License](../../LICENSE.md) (MIT for code, CC BY 4.0 for original text, figures and output).
