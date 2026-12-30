# Is descending order still a worst case?

Suvun · Finite Notes 06 · P016 v0.1.0 · Proof draft · [English](README.md) · [中文](README.zh-CN.md) · [All notes](../../README.md)

Yes. Fix an order of the adjacent comparisons and repeat it. For every permutation of the same length, the descending permutation needs at least as many sweeps. It can share first place.

## Try four keys

Number positions from 1. Comparator q swaps positions q and q+1 if the larger key is on the left. One sweep uses each comparator exactly once. Count completed sweeps until sorted, with zero for an already sorted input and no extra confirmation sweep.

| Order | Start | After each sweep | Sweeps |
| --- | --- | --- | ---: |
| 1, 2, 3 | 4231 | 2314 → 2134 → 1234 | 3 |
| 3, 2, 1 | 4231 | 1423 → 1243 → 1234 | 3 |
| 1, 3, 2 | 4231 | 2143 → 1234 | 2 |
| 1, 3, 2 | 4321 | 3142 → 1234 | 2 |

Getting 4 all the way right in one sweep requires order 1, 2, 3. Getting 1 all the way left requires its reverse. Two sweeps are therefore optimal for 4231.

## What stays fixed?

- **Fix the input.** The slower of the two bubble directions attains the maximum over all orders. On 2341 the forward sweep takes three passes and the backward sweep takes one. On 4123 the roles reverse.
- **Fix the order.** Replace the k smallest keys by zeros and all others by ones. The j-th zero starts no farther right than position n−k+j. In the exact formula, moving that starting point one place right adds zero or one sweep to its term. Descending order places all zeros at their rightmost possible positions for every k.

The [proof](proof.md) derives the formula and shows how to choose a single order to minimize the largest count on a set of inputs. Equal keys can be ranked by original position if ties never swap. Section 2 counts alternating odd and even **rounds** separately. For example, 231 → 231 → 213 → 123 takes three rounds, including the idle first round. These counts do not predict wall-clock time.

## Check the result

From the repository root, using Python 3.9+ and its standard library, run

~~~sh
python3 -I -B notes/P016/check.py
~~~

Expect the first line below and a final `PASS`.

~~~text
4231: forward 3, backward 3, order 1,3,2 takes 2, optimum 2
~~~

The [program](verify.py) checks all 89,438 order–input pairs for lengths 2 through 6, including all 153 orders on descending input. It samples 500 groups and 400 additional cases, 200 with ties. It checks alternating rounds exhaustively through length 8 and uses a recurrence for counts through 12. [Full output](expected.txt)

AI contributed to the proofs, writing and tests. Finite checks supplement the argument. No claim of priority, formal verification or independent human peer review. [Report](../../CONTRIBUTING.md) the input, order and first differing sweep in an issue. [Citation](CITATION.cff) · [MIT for code and CC BY 4.0 for original text and outputs](../../LICENSE.md)
