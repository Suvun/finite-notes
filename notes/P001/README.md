[Collection](../../README.md) · [中文](README.zh-CN.md)

# Where did the two fives go?

Suvun · Finite Notes 07 · P001 v0.1.0 · Proof draft

Start with 5 + 5 + 1 + 1 + 1. The Wang–Zhang map turns this partition of 13 into 7 + 4 + 2. How can you recover the number of fives without undoing the map?

## Read the gaps

Append a zero to (7, 4, 2). The gaps are 3, 2, 2. The shortest lecture hall chain has length 3 since 7/3 ≥ 4/2 ≥ 2/1. At each position subtract its gap once for each place left in the chain.

| Position | Part | Gap | Calculation |
| --- | --- | --- | --- |
| 1 | 7 | 3 | 7 − 2 × 3 = 1 |
| 2 | 4 | 2 | 4 − 1 × 2 = 2 |
| 3 | 2 | 2 | 2 − 0 × 2 = 2 |

The maximum is **2**. Both winning positions divide evenly, so taking ordinary remainders would lose the answer. The lecture hall position is the earlier winner, position 2.

For any nonempty partition into odd parts, let N be the lecture hall length of its Wang–Zhang image. The largest original part is 2N − 1. Its multiplicity is the maximum computed as above, using N even when the image has fewer than N parts. For example, (19, 15, 8, 2) needs N = 5. The four scores are 3, −6, −4, 0, so the original largest part was 9 and occurred three times.

[Proof and forward map](proof.md) · [Wang and Zhang, Conjecture 8.2](https://arxiv.org/abs/2607.16690v1). This claim concerns their specific map. For (3) the image is (2, 1). Forcing the length down to one gives a score of two, although the input has no ones.

## Check it offline

Run from the repository root with Python 3.9+ and the standard library.

```sh
python3 -I -B notes/P001/check.py
```

The checker verifies the note's file digests and compares the [program](verify.py) with the [reference output](expected.txt). It ends in `PASS`. To try a smaller bound, run `python3 -I -B notes/P001/verify.py 15`. The optional integer bound is 1 through 40. The two examples and the control always run.

The default check covers all 8,696 nonempty odd partitions of total at most 40. The induction in the draft supplies the general argument. AI assisted with the argument, writing and tests. No priority or independent human peer review is claimed.

[Report a counterexample](../../CONTRIBUTING.md) with the input, successive weight drops and first discrepancy. [Citation](CITATION.cff) · [License](../../LICENSE.md) · MIT for code, CC BY 4.0 for original text and outputs.
