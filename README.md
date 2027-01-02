# Finite Notes

[中文](README.zh-CN.md) · [How to report a counterexample](CONTRIBUTING.md)

Short notes by Suvun on algorithms, discrete mathematics and optimization. Each note includes a concrete example, an argument you can inspect, and a check you can run offline.

## 08 · What does a 50% larger AdaBoost step cost?

Four rules each miss a different one of four examples. Always choose a rule with the least weighted error. Scaling the usual step by 1.5 lowers the limiting minimum normalized margin from **1/2 to 1/3**, even as exponential loss vanishes. The exact limit is specific to this family.

[Try P020](notes/P020/README.md) · [Proof draft](notes/P020/proof.md) · [Expected output](notes/P020/expected.txt)

Run `python3 -I -B notes/P020/check.py` from the repository root. Expect a final `PASS`.

## 07 · Where did the two fives go?

The Wang–Zhang map turns 5 + 5 + 1 + 1 + 1 into 7 + 4 + 2. The first gap gives a positive residue of 1. Two other positions give **2**, the number of fives in the original partition.

[Try P001](notes/P001/README.md) · [Proof draft](notes/P001/proof.md) · [Expected output](notes/P001/expected.txt)

Run `python3 -I -B notes/P001/check.py` from the repository root. Expect a final `PASS`.

## 06 · Is descending order still a worst case?

Sort 4, 2, 3, 1 by comparing each adjacent pair of positions once per sweep. Either direction of bubble sort needs **three** sweeps. Comparing the two ends before the middle takes **two**. Fix any order and repeat it. Descending input always takes the maximum number of sweeps, possibly tied with other inputs.

[Try P016](notes/P016/README.md) · [Proof](notes/P016/proof.md) · [Expected output](notes/P016/expected.txt)

Run `python3 -I -B notes/P016/check.py` from the repository root. Expect a final `PASS`.

## 05 · When can a locally stable step cycle?

For one-dimensional unregularized logistic regression with no intercept, take full gradient steps of size γ divided by the curvature at the optimum, 0 < γ < 2. With both signs and no zeros, an absolute feature ratio of **5** guarantees convergence from every start. At **6** a sample can cycle.

[Try P004](notes/P004/README.md) · [Proof](notes/P004/proof.md) · [Expected output](notes/P004/expected.txt)

Run `python3 -I -B notes/P004/check.py` from the repository root. Expect a final `PASS`.

## 04 · Where does the extra half come from?

Choose integers from 2 to 437 simultaneously. The first player scores one point for a shared factor greater than one. The best guaranteed expected score is **2/153**. Three products, 323, 391 and 437, explain the half in its reciprocal.

[Work through P022](notes/P022/README.md) · [Proof](notes/P022/proof.md) · [Expected output](notes/P022/expected.txt)

Run `python3 -I -B notes/P022/check.py` from the repository root. Expect a final `PASS`.

## 03 · Swap the columns. How far can rank correlation move?

Order six pairs by X and read the Y ranks as 1, 6, 2, 5, 3, 4. Swapping the columns takes Chatterjee’s coefficient from −2/7 to 8/35. **18/35** is the largest possible gap for six pairs without ties.

[Work through P021](notes/P021/README.md) · [Proof](notes/P021/proof.md) · [Expected output](notes/P021/expected.txt)

Run `python3 -I -B notes/P021/check.py` from the repository root. Expect a final `PASS`.

## 02 · Three edges per vertex, eight hops across

With 260 vertices and 390 edges, a circular ladder has diameter 66. A different wiring brings that down to eight. Explore three bipartite graphs and check every distance offline.

![G001 vertices grouped by distance from vertex 0](notes/graphs/layers.png)

[Walkthrough](notes/graphs/guide.md) · [Edge lists and checks](notes/graphs/README.md) · [Download and open offline](notes/graphs/explore.html)

## 01 · How far should a sorting window slide?

Sort 1,000 descending keys by repeatedly sorting windows of 20 from left to right. Stop each pass at the first window that reaches the end. A half-window stride takes **9,801** window sorts. Moving 13 positions takes **5,929**. Moving 14 takes **5,964**.

![Window sorts by stride from 8 to 16. The fewest calls occur at stride 13.](notes/P017/strides.svg)

[Read P017](notes/P017/README.md) · [Proof](notes/P017/proof.md) · [All 19 strides](notes/P017/demo.txt)

This counts exact window sorts. The example does not measure the cost or accuracy of an AI ranking system.

## Reproduce the example

With Python 3.9+ and no dependencies, run from the repository root.

~~~sh
python3 -I -B notes/graphs/check.py
python3 -I -B notes/P017/demo.py
python3 -I -B notes/P017/check.py
~~~

The first command validates all three graphs and the interactive data. The second command shows a six-key trace and the full stride table. The third checks file digests and compares the simulation and finite tests with their expected outputs. The final line should read `PASS`.

AI tools contributed to the proofs, code and writing. There is no claim of priority or independent human peer review. [Citation](CITATION.cff) · [Licensing](LICENSE.md)
