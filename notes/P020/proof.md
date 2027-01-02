# Margins of AdaBoost with scaled steps

**Suvun · P020 · Proof draft · v0.1.0**

## 1. Setting and statements

There are $m$ examples with labels $y_i\in\{-1,1\}$ and finitely many weak rules $h$ with values in $\{-1,1\}$. The error set of a rule is the set of examples it misclassifies. Start from a probability vector $D=(D_1,\ldots,D_m)$ with all $D_i>0$. In round $t$ a rule $h_t$ is chosen whose weighted error $e_t$ satisfies $0<e_t<1/2$. Put

```math
R_t=\frac{1-e_t}{e_t}>1,\qquad \alpha_t=\frac{\nu}{2}\ln R_t>0,\qquad \nu>0.
```

Weights of misclassified examples are multiplied by $e^{\alpha_t}$, the others by $e^{-\alpha_t}$, and the weights are renormalized. The value $\nu=1$ is AdaBoost. Smaller values shrink the step and larger ones inflate it. Write

```math
A_T=\sum_{t\le T}\alpha_t,\qquad
\theta_T=\min_i\frac{1}{A_T}\sum_{t\le T}\alpha_t y_i h_t(x_i),\qquad
\rho^*=\max_{\lambda}\min_i\sum_h\lambda_h y_i h(x_i),
```

where $\lambda$ ranges over probability vectors on the rules. Thus $\theta_T\le\rho^*$.

**Theorem 1.** Let the data, the positive initial weights, and the choice of rules be arbitrary, subject only to $0<e_t<1/2$ in every round played.

1. If $0<\nu<2$ then $\theta_T<2/\nu-1$ for every $T\ge1$. If $\nu=2$ then $\theta_T\le0$ for every $T\ge1$.
2. If $\nu\ge1$ then for every $T\ge1$

```math
\left|\theta_T-\left(\frac2\nu-1\right)\right|\le\frac{T\ln2+\ln(1/\min_iD_i)}{A_T}.
```

For uniform initial weights the last logarithm is $\ln m$. By part 2, if $\nu\ge1$ and $A_T/T\to\infty$, then $\theta_T\to2/\nu-1$ whatever the data and the choices were.

**Corollary.** If $\rho^*>0$ and $\nu>2/(1+\rho^*)$, there is a constant $c<\rho^*$ depending only on $\nu$ with $\theta_T\le c$ for every $T$ and every choice of rules.

**Theorem 2.** Let $m\ge3$ and let there be exactly $m$ rules, the $j$-th misclassifying only example $j$. Start from arbitrary positive weights and always choose a rule of least weighted error, breaking ties arbitrarily. Then $\rho^*=1-2/m$ and for every $\nu>0$

```math
\lim_{T\to\infty}\theta_T=\min\left(1-\frac2m,\ \frac2\nu-1\right).
```

The two terms agree at $\nu_c=m/(m-1)=2/(1+\rho^*)$. Moreover:

- for $\nu<\nu_c$ the steps $\alpha_t$ are bounded and $\theta_T=1-2/m-O(1/T)$;
- for $\nu=\nu_c$ the limit is still $1-2/m$, but $A_T/T\to\infty$;
- for $\nu>\nu_c$ the limit is smaller than $\rho^*$ and does not depend on $m$. The steps grow like a constant times $\rho^t$, where $\rho>1$ is the unique positive root of $\rho^{m-1}=(\nu-1)(1+\rho+\cdots+\rho^{m-2})$.

**Related work.** [Wyner (2003)](https://proceedings.mlr.press/r4/wyner03a/wyner03a.pdf), p. 3 of the PDF, considers scaled log-odds in Beta-Boosting. The displayed step 3 uses a reciprocal factor while the discussion below uses a direct factor. We use the explicit step above throughout. At $\nu=2$ the two conventions coincide at $\beta=1$ (square-boosting). Wyner describes constant exponential loss for this case with a uniform start. Equations (1)–(3) below give the weighted version directly. [Rudin, Daubechies and Schapire (2004)](https://www.jmlr.org/papers/volume5/rudin04a/rudin04a.pdf), §5, Theorem 2, analyze the matrix in Theorem 2 for standard AdaBoost and obtain maximum margin conditional on convergence to one of their stable cycles. [Telgarsky (2013)](https://arxiv.org/pdf/1303.4172) studies shrinkage and margin lower bounds for $0<\nu\le1$. See also Schapire and Freund, *Boosting: Foundations and Algorithms*, Exercise 5.1, for the standard-step setting.

For $\nu\le1$ part 1 of Theorem 1 says little, since then $2/\nu-1\ge1$. Its content lies in $1<\nu<2$.

## 2. Proof of Theorem 1

Let $F_t=(1-e_t)e^{-\alpha_t}+e_te^{\alpha_t}$ be the factor by which round $t$ changes the total weight before renormalization. Substituting $e_t=1/(1+R_t)$ and $e^{\alpha_t}=R_t^{\nu/2}$, and using $e^{(2/\nu-1)\alpha_t}=R_t^{1-\nu/2}$, we get

```math
F_t\,e^{(2/\nu-1)\alpha_t}=\frac{R_t+R_t^{2-\nu}}{R_t+1}=:G_t. \tag{1}
```

Let $L_T=\sum_iD_i\exp\left(-\sum_{t\le T}\alpha_ty_ih_t(x_i)\right)$ be the weighted exponential loss. Then $L_T=\prod_{t\le T}F_t$, so

```math
-\ln L_T=\left(\frac2\nu-1\right)A_T-\sum_{t\le T}\ln G_t. \tag{2}
```

The largest exponential in $L_T$ is $e^{-A_T\theta_T}$ and the $D_i$ sum to one. Therefore

```math
\min_iD_i\;e^{-A_T\theta_T}\le L_T\le e^{-A_T\theta_T}. \tag{3}
```

*Part 1.* If $\nu<2$ then $R_t^{2-\nu}>1$ and $G_t>1$. By (2), $L_T>e^{-(2/\nu-1)A_T}$. The right side of (3) gives $\theta_T<2/\nu-1$. If $\nu=2$ then $G_t=1$ and $L_T=1$, so $\theta_T\le0$.

*Part 2.* If $\nu\ge1$ then $R_t^{2-\nu}\le R_t$, hence $G_t\le2R_t/(R_t+1)<2$. Also $G_t>R_t/(R_t+1)>1/2$. So $|\ln G_t|<\ln2$. Taking logarithms in (3) gives

```math
-\ln L_T-\ln(1/\min_iD_i)\le A_T\theta_T\le-\ln L_T.
```

Insert (2) and divide by $A_T$.

*Corollary.* The hypothesis is equivalent to $2/\nu-1<\rho^*$. For $\nu\le2$ take $c=2/\nu-1$ and use part 1. Let $\nu>2$. For fixed $e_t$ the factor $F_t$ is a convex function of $\nu$, being a positive combination of exponentials of linear functions of $\nu$. It equals one at $\nu=0$ and at $\nu=2$, so $F_t\ge1$ for $\nu>2$. Hence $L_T\ge1$ and $\theta_T\le0$ by (3). Take $c=0$. ∎

## 3. Theorem 2: reduction to a sequence of gaps

For weights $\lambda$ on the rules, example $i$ has margin $1-2\lambda_i$. Its minimum over $i$ is largest for $\lambda_i=1/m$, so $\rho^*=1-2/m$.

Only ratios of weights matter. Rescale each round so that unselected weights do not change. Let $w$ be the selected weight and $S$ the total. The rule of least error selects a smallest weight. Its error is at most $1/m<1/2$, so $R=(S-w)/w\ge m-1$ and the process never stops. The selected weight changes by the factor $e^{2\alpha}=R^\nu$, that is,

```math
w\longmapsto w^{1-\nu}(S-w)^\nu. \tag{4}
```

Let $A_j$ be the sum of $\alpha_t$ over the rounds $t\le T$ that select example $j$. Exactly one example is selected per round, so $\sum_jA_j=A_T$ and

```math
\theta_T=1-2\max_j\frac{A_j}{A_T}\le1-\frac2m. \tag{5}
```

In the present scaling the log-weight of example $j$ has increased by exactly $2A_j$. Thus, if $\Delta_T$ is the range of the log-weights after $T$ rounds and $\Delta_0$ the initial range,

```math
|A_j-A_k|\le\tfrac12(\Delta_T+\Delta_0),\qquad
0\le1-\frac2m-\theta_T\le\frac{\Delta_T+\Delta_0}{A_T}. \tag{6}
```

The second bound follows from (5) and $\max_jA_j\le A_T/m+(\Delta_T+\Delta_0)/2$. Since $R_t\ge m-1$,

```math
A_T\ge\frac{\nu\ln(m-1)}2\,T, \tag{7}
```

with a positive coefficient because $m\ge3$.

**The queue for $\nu\ge1$.** The new weight in (4) equals $w R^\nu\ge wR=S-w$, a sum of at least two positive weights that include every other weight. It is strictly larger than each of them. So the selected example always moves to the top of the order and the examples are selected cyclically. Ties can occur only among initial weights, and any way of breaking them gives such a cycle.

Let $x_1\le\cdots\le x_m$ be the initial log-weights in order of selection and let $x_{t+m}$ be the log-weight created in round $t$. Just before round $t$ the log-weights are $x_t\le\cdots\le x_{t+m-1}$, and $x_t$ is selected. Put $n=m-1\ge2$, $d_t=x_{t+1}-x_t\ge0$ and

```math
\varepsilon_t=\ln\sum_{i=1}^{n}e^{x_{t+i}}-x_{t+n},\qquad 0<\varepsilon_t\le\ln(m-1). \tag{8}
```

By (4), $x_{t+m}=(1-\nu)x_t+\nu(x_{t+n}+\varepsilon_t)$. Subtracting $x_{t+n}$ gives

```math
d_{t+n}=(\nu-1)\sum_{i=0}^{n-1}d_{t+i}+\nu\varepsilon_t. \tag{9}
```

The sum of the coefficients is $\kappa=(\nu-1)(m-1)$, and $\kappa<1$, $\kappa=1$, $\kappa>1$ mean $\nu<\nu_c$, $\nu=\nu_c$, $\nu>\nu_c$. Finally

```math
\ln R_t=x_{t+n}+\varepsilon_t-x_t=\sum_{i=0}^{n-1}d_{t+i}+\varepsilon_t. \tag{10}
```

## 4. Below the critical value

**Case $1\le\nu<\nu_c$.** Here $0\le\kappa<1$. By (9), a new gap is at most $\kappa$ times the maximum of the previous $n$ gaps plus $\nu\ln(m-1)$. So the gaps are bounded by the larger of the initial maximum and $\nu\ln(m-1)/(1-\kappa)$. The range $\Delta_T$, a sum of $n$ gaps, is bounded. By (10) so are the steps. Now (6) and (7) give $\theta_T=1-2/m-O(1/T)$.

**Case $0<\nu<1$.** The queue order may fail. Let $a$ and $b$ be the smallest and largest log-weight at some time, $\Delta=b-a$, and $\tau=(1-\nu)a+\nu b$. Log-weights never decrease, because $R_t>1$. By (4), a selected log-weight $x$ becomes $(1-\nu)x+\nu\ln(S-w)$. The unselected weights include a largest one, so $\ln(S-w)$ is at least the current maximum, which is at least $b$. Since $x\ge a$, the new value is at least $\tau$.

At most $m-1$ log-weights are below $\tau$, since $b\ge\tau$. While one is below $\tau$, the selected one is, and it moves to $\tau$ or above for good. After $m-1$ rounds the minimum is therefore at least $\tau$. In one round the maximum grows by at most $\nu\ln(m-1)$, because $S-w$ is at most $m-1$ times the largest weight and $x$ is at most the maximum. With $K=(m-1)\nu\ln(m-1)$, the range $\Delta'$ after $m-1$ rounds satisfies

```math
\Delta'\le b+K-\tau=(1-\nu)\Delta+K.
```

Hence the range is bounded at multiples of $m-1$. In between it exceeds the last such value by at most $K$, as the minimum does not decrease. So $\Delta_T$ is bounded, and $\ln R_t\le\Delta_{t-1}+\ln(m-1)$ bounds the steps. Conclude by (6) and (7) as before. Here $2/\nu-1>1$, so the minimum in Theorem 2 is $1-2/m$.

## 5. At the critical value

Now $\nu-1=1/n$ and $\nu n=m$. Define $P_t=\sum_{i=0}^{n-1}(i+1)d_{t+i}$. Passing from $t$ to $t+1$ and using (9),

```math
P_{t+1}-P_t=n\,d_{t+n}-\sum_{i=0}^{n-1}d_{t+i}=\nu n\,\varepsilon_t=m\,\varepsilon_t. \tag{11}
```

So $P_t$ is increasing, with increments at most $m\ln(m-1)$.

*Upper bound.* For $1\le i\le n-1$ we have $x_{t+n}-x_{t+i}\ge d_{t+n-1}$. By (8),

```math
\varepsilon_t=\ln\left(1+\sum_{i=1}^{n-1}e^{x_{t+i}-x_{t+n}}\right)\le(m-2)e^{-d_{t+n-1}}. \tag{12}
```

By (9), $d_{s+n}\ge\frac1n\sum_{i<n}d_{s+i}\ge P_s/n^2$. Taking $s=t-1$ and then $P_{t-1}\ge P_t-m\ln(m-1)$, we find constants $c,C>0$ depending only on $m$ with

```math
P_{t+1}\le P_t+Ce^{-cP_t}\qquad(t\ge2).
```

Put $u_t=e^{cP_t}\ge1$. Then $u_{t+1}\le u_t\exp(cC/u_t)\le u_t+cCe^{cC}$, since $e^y\le1+ye^{y}$ for $y\ge0$ and $y=cC/u_t\le cC$. Hence $u_t=O(t)$ and $P_t=O(\ln t)$.

*Limit.* The range $\Delta_T$ is a sum of $n$ consecutive gaps and is at most $P_{T+1}=O(\ln T)$. By (6) and (7), $\theta_T\to1-2/m$, which equals $2/\nu_c-1$.

*Steps are unbounded.* If $P_t$ were bounded, the gaps would be bounded, $\varepsilon_t$ would have a positive lower bound by (8), and (11) would force $P_t\to\infty$, a contradiction. So $P_t\to\infty$. Then $d_{t+n}\ge P_t/n^2\to\infty$, and $\alpha_t\to\infty$ by (10). Hence $A_T/T\to\infty$.

## 6. Above the critical value

Let $\kappa>1$. Dividing the root equation by $\rho^{m-1}$ gives $1=(\nu-1)(\rho^{-1}+\cdots+\rho^{-n})$. The right side decreases strictly from infinity to zero on $\rho>0$ and equals $\kappa>1$ at $\rho=1$. So there is exactly one positive root and it exceeds one.

Write (9) as $v_{t+1}=Mv_t+\nu\varepsilon_t\mathbf e$, where $v_t=(d_t,\ldots,d_{t+n-1})$, $M$ is the companion matrix and $\mathbf e$ the last unit vector. The recurrence coefficients all equal $\nu-1>0$, so the nonnegative matrix $M$ is primitive. Its Perron eigenvalue is $\rho$. With positive right and left eigenvectors $r,\ell$ normalized by $\ell^{\mathsf T}r=1$, we have $\rho^{-k}M^k\to r\ell^{\mathsf T}$. Iterating,

```math
\rho^{-t}v_{t+1}=\rho^{-t}M^tv_1+\nu\sum_{s=1}^{t}\rho^{-s}\varepsilon_s\,\rho^{-(t-s)}M^{t-s}\mathbf e.
```

The $\varepsilon_s$ are bounded and $\sum_s\rho^{-s}$ converges, so by dominated convergence the right side tends to $r$ times

```math
\ell^{\mathsf T}v_1+\nu\,\ell^{\mathsf T}\mathbf e\sum_{s\ge1}\rho^{-s}\varepsilon_s>0.
```

Positivity holds since $v_1\ge0$, $\ell>0$ and $\varepsilon_s>0$. Thus $d_t\rho^{-t}$ has a positive limit. By (10) the same is true of $\alpha_t\rho^{-t}$, and $A_T\rho^{-T}$ has a positive limit as well. In particular $A_T/T\to\infty$. Since $\nu>\nu_c>1$, Theorem 1, part 2 gives $\theta_T\to2/\nu-1$. This is less than $2/\nu_c-1=1-2/m$. ∎

**Cross-check.** The limit can also be read from the growth rate. The example selected last holds asymptotically the share $f=(\rho^m-\rho^{m-1})/(\rho^m-1)$ of $A_T$, by summing the geometric series over rounds spaced $m$ apart. Multiplying the root equation by $\rho-1$ gives $\rho^m-\rho^{m-1}=(\nu-1)(\rho^{m-1}-1)$ and hence $\rho^m-1=\nu(\rho^{m-1}-1)$. So $f=(\nu-1)/\nu$ and $1-2f=2/\nu-1$.

**Loss and margin.** Let $\nu_c<\nu<2$ in Theorem 2. By (2) and $|\ln G_t|<\ln2$, $-\ln L_T=(2/\nu-1)A_T-O(T)$ grows like $\rho^T$. The exponential loss tends to zero doubly exponentially while the margin stays below the maximum.

**Scope.** Theorem 1 gives only an upper bound for general data. The equality in Theorem 2 is proved for its family alone. All derivations and checks were made by AI. Nothing here has been formalized or reviewed by a human referee. Not finding a precedent does not establish priority.
