# Sorting 1,000 keys with windows of 20

P017 · Suvun · v0.1.0 · [中文](README.zh-CN.md) · [Proof](proof.md)

Start with 1,000 distinct keys in reverse order. Sort a window of 20 exactly, move right by a fixed stride and repeat. Truncate the first window that reaches the end if necessary, then start a new pass from the left until sorted. **Stride 13 uses the fewest window sorts among all 19 possible strides for this input.**

| Stride | Passes | Windows per pass | Total |
|---:|---:|---:|---:|
| 10 | 99 | 99 | 9,801 |
| 13 | 77 | 77 | 5,929 |
| 14 | 84 | 71 | 5,964 |
| 19 | 495 | 53 | 26,235 |

Stride 13 saves 3,872 calls (39.5%) over stride 10. At 14, each pass is cheaper but seven extra passes cost 35 additional calls overall. Continuing past the first window that reaches the end only sorts an already sorted suffix. Counting these redundant calls gives 9,900 and 5,929 calls at strides 10 and 13 respectively.

Try six keys with width 3 and stride 2. Starting from 654321, the successive pass results are 452316, 241356 and 123456. Each pass sorts positions 1–3, 3–5 and 5–6.

The [proof](proof.md) derives an exact pass count and shows that descending input attains the worst case. For fixed widths divisible by three, a stride of two thirds of the width minimizes the leading term in the number of calls as the array grows. Width 20 is a finite example checked separately. The results assume exact sorting. They do not predict model quality, costs or latency. See Section 8 for related work and boundary conventions.

## Reproduce offline

Run from this directory with Python 3.9 or later. Only the standard library is needed.

~~~sh
python3 -I -B demo.py
python3 -I -B check.py
~~~

Compare [all strides](demo.txt) or use the second command to check the manifest and run both the simulation and [finite checks](verify.py) against their expected outputs. A successful run ends in PASS.

AI tools contributed to the derivation, writing and checks. No external peer review, formal verification or priority is claimed. Finite checks cannot establish the general theorem. For discrepancies, record the input, stride, endpoint convention and first differing pass.
