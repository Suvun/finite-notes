[All notes](../../README.md) · [中文](README.zh-CN.md)

# Margins of AdaBoost with scaled steps

Suvun · Finite Notes 08 · P020 · v0.1.0 · Proof draft

[Proof draft](proof.md) · [Verifier](verify.py)

Labels and predictions are binary (±1). Start with strictly positive weights and fix a positive multiplier ν.

**Question.** In each round AdaBoost picks a weak rule, computes the step ½·ln((1−e)/e) from its weighted error rate e, and raises the weights of the misclassified examples. What happens to the final margin if every step is multiplied by the same factor ν? The value ν=1 is the standard algorithm, ν < 1 is the usual shrinkage, and ν>1 inflates the step.

The margin here is the normalized minimum margin θ. For each example, take the total step of the rules that vote correctly minus the total step of those that vote wrongly, and divide by the total step. Then take the smallest value over all examples. A larger θ means that the hardest example is classified more securely. Write ρ\* for the largest margin the data allow.

**Result 1, for all data.** Suppose the chosen rule always has error rate strictly between 0 and 1/2. If 0 < ν < 2, then after any number of rounds

θ < 2/ν − 1.

If ν=2 then θ≤0. For ν>2 the loss cannot decrease, so θ≤0 as well. So when ρ\*>0 and ν>2/(1+ρ\*), no choice of rules reaches or approaches ρ\*. For ν≤1 the value 2/ν−1 is at least 1 and the bound is no constraint. Its real content is in 1 < ν < 2.

**Result 2, exact for one family of data.** Take m ≥ 3 examples and m rules, where rule j misclassifies only example j. Choose a rule of least error in each round and start from any positive weights. For every ν>0 the limit of θ is exactly

min(1 − 2/m, 2/ν − 1).

Here 1−2/m is the maximum margin of the data. The two terms agree at ν = m/(m−1), the critical value. Up to that value the limit is the maximum margin. Above it the steps grow exponentially, and the limit depends only on ν and not on m. If ν is also below 2, the exponential training loss tends to zero doubly exponentially while the margin stays below its maximum.

## An example to work by hand

Take m=4, all four initial weights equal to 1, and ν=3/2. The maximum margin is 1/2, the bound 2/ν−1 is 1/3, and the critical value is 4/3.

Each round selects a smallest weight. Let R be the sum of the other weights divided by it. Multiply only this weight by R to the power 3/2 and leave the others alone. This differs from the algorithm by a common factor, which does not affect the ratios.

| Round | Four weights (selected one first) | R | Selected weight becomes |
| ---: | --- | ---: | ---: |
| 1 | 1, 1, 1, 1 | 3 | 5.20 |
| 2 | 1, 1, 1, 5.20 | 7.20 | 19.30 |
| 3 | 1, 1, 5.20, 19.30 | 25.50 | 128.8 |
| 4 | 1, 5.20, 19.30, 128.8 | 153.3 | 1898 |

The steps are proportional to ln R. Over the four rounds ln R is about 1.10, 1.97, 3.24 and 5.03, with sum 11.34, and each example is misclassified exactly once. The minimum margin belongs to the example selected in round 4, so θ = 1 − 2×5.03/11.34 ≈ 0.113. Continuing:

| Rounds | 4 | 8 | 16 | 32 | Limit |
| --- | ---: | ---: | ---: | ---: | ---: |
| ν=1 | 0.2678 | 0.3949 | 0.4505 | 0.4759 | 1/2 |
| ν=3/2 | 0.1127 | 0.2752 | 0.3249 | 0.3331 | 1/3 |

## Check from the repository root

Use Python 3.9+ with the standard library.

~~~sh
python3 -I -B notes/P020/check.py
~~~

Expect `PASS` after the file digests and [reference output](expected.txt) match. The one-step identity and doubled-step loss use exact fractions. Other tests use 50-digit decimals. Each of the 48 family runs lasts at most 200 rounds and stops early if total step exceeds 10¹². Finite checks cannot establish a limit or predict test performance.

The [proof draft](proof.md) credits Wyner on scaled steps and constant loss, Rudin et al. on cycles with standard steps, and Telgarsky on shrinkage. AI contributed to the arguments, prose and checks. No human peer review, formal verification or claim of priority.

[Report a discrepancy](../../CONTRIBUTING.md) with P020, version, error sets, initial weights, multiplier and first differing round or proof step. [Citation](CITATION.cff) · [License](../../LICENSE.md) · MIT for code, CC BY 4.0 for original text, figures and example outputs.
