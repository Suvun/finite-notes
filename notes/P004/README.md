[All notes](../../README.md) · [中文](README.zh-CN.md)

# A sharp amplitude threshold for logistic descent

Suvun · P004 · v0.1.0 · Proof draft

[Proof](proof.md) · [Verifier](verify.py) · [Check](check.py) · [Expected output](expected.txt)

**Question.** When does local stability guarantee convergence from every real starting point? We study unregularized, one-dimensional logistic regression. There is one weight, no separate intercept and a full gradient at every step. The signed features are nonzero, both signs occur, and the step is γ divided by the curvature at the minimizer, with 0 < γ < 2.

**Claim.** For every sample with largest-to-smallest absolute feature ratio at most ν, this guarantee holds exactly up to a threshold ν★, including equality. Above ν★ some samples have a nonconstant two-cycle. [Theorem 4 of the earlier paper](https://arxiv.org/pdf/2507.11228v2#page=13) gives 4 as a sufficient constant. The draft derives a minimizing equation and certifies

**5.0252659047 < ν★ < 5.0252659048.**

## One step by hand

Use −1 and 1 once each. The mean gradient is tanh(w/2)/2, the minimizer is 0 and the curvature there is 1/4. With γ = 1 the actual step size is 4. At ln 3 the gradient is 1/4, so the next iterate is ln 3 − 1 ≈ 0.098612. In practice the optimal curvature may be unknown. Above the threshold individual runs can still converge.

## How to check

Section 1 turns nonconvergence into a two-cycle test. Section 2 fixes a weighted mean before reducing the curvature inequality to two magnitudes. Section 3 converts a strict violation to integer sample counts. Section 4 bounds the numerical threshold by rational arithmetic, using 155 intervals and two analytic tails.

The checker also encloses six examples on signed features −1, 1 and s. For s = 6 their multiplicities are 332929, 629316 and 37756. At γ = 1.98431 the second iterate minus the identity has opposite signs at two points strictly below the minimizer. The six witnesses certify failure at specific steps. They do not determine the smallest failing step or a unique extremal distribution.

Run in this directory with Python 3.9+ and the standard library.

```sh
python3 -I -B check.py
```

<details>
<summary>Expected output</summary>

```text
Lower certificate: both tails and 155 subintervals
5.0252659047 < threshold < 5.0252659048
ratio 6: cycle at gamma=1.98431
ratio 7: cycle at gamma=1.94983
ratio 8: cycle at gamma=1.90914
ratio 10: cycle at gamma=1.82810
ratio 16: cycle at gamma=1.64542
ratio 32: cycle at gamma=1.42151
PASS
```

</details>

## Scope and disclosure

AI tools assisted with derivation, writing and verification. Finite tests do not establish the general theorem. Independent human review and priority are unconfirmed.

[CITATION.cff](CITATION.cff) · [Report a correction](../../CONTRIBUTING.md) with P004, version, signed features, counts, γ, starting point and first discrepancy. [License](../../LICENSE.md) covers MIT code and CC BY 4.0 original text, figures and outputs.
