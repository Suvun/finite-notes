# The value of the common-factor game

**Suvun · P022 · Proof draft · v0.1.0**

Updated 28 December 2026. [Overview](README.md) · [中文](README.zh-CN.md)

**The game.** Fix an integer $n\ge2$. Two players simultaneously choose integers $i,j\in\{2,\ldots,n\}$. The row player, who chooses $i$, receives 1 if $\gcd(i,j)>1$ and 0 otherwise. The column player pays this amount. Mixed strategies are allowed, and $v(n)$ denotes the value of this zero-sum game.

**Notation.** Let $\pi(x)$ count the primes at most $x$, and let $p_1<p_2<\cdots$ be all primes. Put

```math
k=\pi(\sqrt n),\qquad L(n)=\pi(n)-\pi(\sqrt n).
```

For $n\ge4$ we have $k\ge1$. For every $i\ge1$ with $p_{k+i}\le n$ let

```math
T_i(n)=k+1-i-\pi\!\left(\left\lfloor \frac{n}{p_{k+i}}\right\rfloor\right).
```

Let $B(n)=2$ if $n<p_kp_{k+1}$ and $B(n)=0$ otherwise. Define

```math
D(n)=\max\Bigl(0,\ B(n),\ \max_{i\ge1,\ p_{k+i}\le n}T_i(n)\Bigr)\quad(n\ge4),\qquad D(2)=D(3)=0.
```

**Theorem.** For every integer $n\ge2$,

```math
v(n)=\frac{1}{\pi(n)-\pi(\sqrt n)+D(n)/2}.
```

Sections 2 and 3 bound $1/v(n)$ from below and above. The lower bound is first obtained with a restriction on $i$, and Section 4 removes it. Section 4 uses two published estimates for $\pi(x)$. The scope note at the end states how far each part has been checked.

## 1. Reduction to a linear program

Suppose the row player uses probabilities $x_m$ for $2\le m\le n$. Against a reply $j$ the expected payoff is the sum of $x_m$ over all $m$ sharing a prime with $j$. If a prime $p$ divides $j$, the reply $p$ gives at most this payoff. The column player therefore loses nothing by using primes only, and

```math
v(n)=\max_x\ \min_{p\le n}\ \sum_{p\mid m\le n}x_m.
```

The uniform strategy shows $v(n)>0$. Dividing $x$ by the guaranteed payoff gives $v(n)=1/\tau^*(n)$, where

```math
\tau^*(n)=\min\Bigl\{\sum_{m=2}^n y_m:\ y\ge0,\ \sum_{p\mid m\le n}y_m\ge1\ \text{for every prime }p\le n\Bigr\}.
```

By linear programming duality,

```math
\tau^*(n)=\max\Bigl\{\sum_{p\le n}w_p:\ w\ge0,\ \sum_{p\mid m}w_p\le1\ \text{for every }2\le m\le n\Bigr\}.
```

The dual form is the one used below.

In graph terms, join distinct $i,j\in\{2,\ldots,n\}$ when $\gcd(i,j)>1$. The same reduction shows that $\tau^*(n)$ is the fractional domination number of this non-coprime graph.

For $n=2,3$ the vector $w_p=1$ is feasible and $y_p=1$ on primes is a cover, so $\tau^*(n)=\pi(n)=L(n)$. Assume $n\ge4$ from now on.

## 2. Lower bound for $\tau^*$

We give feasible dual weights for each entry of the maximum. The entry $T_i$ is treated here only when $p_{k+i}^3\le n^2$.

**Entry 0.** Give weight 1 to each prime above $\sqrt n$. Two distinct such primes have product above $n$, so no $m\le n$ is divisible by both. The total is $L(n)$.

**Entry $B(n)=2$.** Suppose $n<p_kp_{k+1}$. Give weight 1 to each prime at least $p_k$. The product of two distinct ones is at least $p_kp_{k+1}>n$. The total is $L(n)+1$.

**Entry $T_i$.** Let $q=p_{k+i}$ with $q^3\le n^2$, and let $a=\pi(\lfloor n/q\rfloor)$. Since $q>\sqrt n$, we have $n/q<q$. Assign

- weight 1 to every prime $p$ with $q\le p\le n$,
- weight 1/2 to every prime $p$ with $n/q<p<q$,
- weight 0 to every prime $p\le n/q$.

Let $m\le n$. Three kinds of overload must be excluded.

- Two distinct primes of weight 1 have product strictly greater than $q^2>n$.
- A prime of weight 1 and a prime of weight 1/2 have product above $q\cdot n/q=n$.
- Three distinct primes of weight 1/2 have product above $(n/q)^3\ge n$, because $q^3\le n^2$.

Hence the prime divisors of $m$ carry total weight at most 1. The sum of all weights is

```math
\bigl(\pi(n)-(k+i)+1\bigr)+\frac{(k+i)-1-a}{2}=L(n)+\frac{k+1-i-a}{2}=L(n)+\frac{T_i(n)}2 .
```

Write $D'(n)$ for the maximum in the definition of $D(n)$ taken only over $i$ with $p_{k+i}^3\le n^2$. We have shown $\tau^*(n)\ge L(n)+D'(n)/2$.

## 3. Upper bound for $\tau^*$

**Relaxation.** Keep only the constraints with $m$ a prime or a product of two distinct primes. These say

```math
0\le w_p\le1,\qquad w_p+w_q\le1\ \text{ for distinct primes }p,q\text{ with }pq\le n.
```

Dropping constraints cannot decrease the maximum. It suffices to bound $\sum w_p$ in the relaxed problem by $L(n)+D(n)/2$.

**Half-integrality.** The relaxed problem is a fractional independent set problem and has an optimal solution with all $w_p\in\{0,1/2,1\}$. This is the standard Nemhauser–Trotter fact. To see it, take an optimal vertex $w$ of the feasible polytope. Let $U$ be the primes with $1/2<w_p<1$ and $V$ those with $0<w_p<1/2$. For small $\varepsilon>0$, add $\varepsilon$ on $U$ and subtract $\varepsilon$ on $V$, or do the reverse. If $w_p+w_q=1$ and one of $p,q$ lies in $U$, the other lies in $V$, and conversely, so the sum is unchanged. All other constraints involving $U\cup V$ are strict. Both changes are feasible and $w$ is their midpoint. A vertex has no such representation unless $U\cup V=\varnothing$.

Fix such a half-integral optimum, and let $S$ be the set of primes with $w_p=1$. For $p\in S$, every other prime at most $n/p$ has weight 0.

**Case 1: $S\ne\varnothing$ and $q=\min S>\sqrt n$.** Write $q=p_{k+i}$ with $i\ge1$. Now $n/q<q$. Primes at most $n/q$ have weight 0. Primes strictly between $n/q$ and $q$ are not in $S$, so their weight is at most 1/2. The remaining primes have weight at most 1. The computation in Section 2 gives

```math
\sum_{p\le n}w_p\le L(n)+\frac{T_i(n)}2\le L(n)+\frac{D(n)}2 .
```

**Case 2: $S\ne\varnothing$ and $q=\min S\le\sqrt n$.** Here $q\le\sqrt n\le n/q$. Every prime at most $n/q$ other than $q$ has weight 0. Therefore

```math
\sum_{p\le n}w_p\le1+\pi(n)-\pi(n/q),\qquad \pi(n/q)\ge k .
```

If $\pi(n/q)\ge k+1$, the total is at most $L(n)$. If $\pi(n/q)=k$, the total is at most $L(n)+1$. In that case $n/q<p_{k+1}$, and $q\le p_k$ gives $n<p_kp_{k+1}$. Thus $B(n)=2$ and $D(n)\ge2$, so the total is at most $L(n)+D(n)/2$.

**Case 3: $S=\varnothing$.** The total is at most $\pi(n)/2$. Let $q$ be the largest prime at most $n$. Bertrand's postulate gives $q>n/2\ge\sqrt n$, so $q=p_{k+i}$ with $i=\pi(n)-k\ge1$. Also $n/q<2$, so $\pi(\lfloor n/q\rfloor)=0$. For this $i$,

```math
L(n)+\frac{T_i(n)}2=\pi(n)-k+\frac{2k+1-\pi(n)}2=\frac{\pi(n)+1}2>\frac{\pi(n)}2 .
```

In all cases $\tau^*(n)\le L(n)+D(n)/2$. No restriction on $i$ was used.

## 4. The restriction on $i$ does not matter

It remains to show $D'(n)=D(n)$ for all $n\ge4$. Suppose first that

```math
\pi(n^{2/3})\ge2\pi(\sqrt n)=2k. \tag{1}
```

If $p_{k+i}>n^{2/3}$, then $k+i\ge\pi(n^{2/3})+1\ge2k+1$. Hence $i\ge k+1$ and $T_i(n)\le k+1-i\le0$. The omitted entries are not positive and $D'(n)=D(n)$.

**Large $n$.** We use two bounds from Rosser and Schoenfeld, [Approximate formulas for some functions of prime numbers](https://denisevellachemla.eu/Rosser-Schoenfeld-1962.pdf#page=6) (1962), p. 69, Corollary 1, equations (3.5) and (3.6).

```math
\pi(x)>\frac{x}{\ln x}\quad(x\ge17),\qquad \pi(x)<1.25506\,\frac{x}{\ln x}\quad(x>1).
```

For $n^{2/3}\ge17$ they give

```math
\pi(n^{2/3})>\frac{1.5\,n^{2/3}}{\ln n},\qquad 2\pi(\sqrt n)<\frac{5.02024\,n^{1/2}}{\ln n}.
```

So (1) holds when $n^{1/6}\ge5.02024/1.5$. Since $(5.02024/1.5)^6<1406$, this covers every $n\ge1406$. For such $n$ we also have $n^{2/3}>17$.

**Small $n$.** For $4\le n<1406$ the equality $D'(n)=D(n)$ is a finite integer computation. The accompanying program performs it for $4\le n\le20000$.

Together with Sections 1 to 3 this gives $\tau^*(n)=L(n)+D(n)/2$, which is the theorem. $\square$

## 5. Examples and the size of the correction

Call $\tau^*(n)-L(n)=D(n)/2$ the correction. The following values are finite computations.

**By hand, $n=5$ and $n=6$.** For $n=5$ the primes are 2, 3, 5, and no number up to 5 has two distinct prime factors. Both players do best by choosing uniformly among 2, 3, 5, so $v(5)=1/3$. Here $k=1$, $L=2$ and $5<2\cdot3$, so $D=2$. For $n=6$ the row player chooses 6 or 5 with probability 1/2 each, and each reply shares a factor with at least one of them. The column player chooses 3 or 5 with probability 1/2 each, and no number up to 6 is divisible by both. So $v(6)=1/2$. Here $L=2$ and $D=0$.

**A tempting simpler formula.** For $n=2,3$ the correction is zero. For $4\le n\le436$ the correction is 1 when $p_k^2\le n<p_kp_{k+1}$ and 0 otherwise. This fails first at $n=437=19\cdot23$, where the simple form gives 0. The entry with $p_{10}=29$ is $T_2=8+1-2-\pi(15)=1$, and the correction is 1/2. Thus

```math
\frac1{v(437)}=76+\frac12=\frac{153}2 .
```

**Other values.** At $n=2209=47^2$ the correction is 1 and $1/v=315$. The correction first exceeds 1 at $n=11881=109^2$, where it equals 2 and $1/v=1396$. For $2\le n\le8000$, the values $D=0,1,2$ occur 2839, 1320 and 3840 times.

**A large correction.** Let $p=19444561$, $n=p^2$ and $q=19590359$. For a prime $q=p_{k+i}>p$ the entry can be computed locally:

```math
T_i(n)=1+\#\{\text{primes in }(n/q,\,p]\}-\#\{\text{primes in }(p,\,q]\}.
```

This gives 205. Since $q^3\le n^2$, Section 2 already shows that the correction is at least 102.5.

We do not prove that the correction is unbounded. The evidence for that is numerical only.

## 6. Relation to earlier work

[Non-Coprime Graph of Integers](https://ijmttjournal.org/archive/ijmtt-v66i2p513) (IJMTT 66(2), 2020, DOI 10.14445/22315373/IJMTT-V66I2P513) discusses ordinary domination. Randy Davila's [preprint](https://arxiv.org/abs/2608.04040) studies the Havel–Hakimi residue on the same vertex set with the common-divisor adjacency rule. Here the cover may use fractional weights. Neither reference is needed for the game calculation.

## 7. How to verify

The program `verify.py` certifies values without assuming Sections 3 and 4. It builds a row strategy from a bipartite matching and a column strategy from the weights in Section 2. It then checks in exact arithmetic that they guarantee the same number. For $2\le n\le250$ and for $n=437$ and $2209$ both strategies are tested against every reply using $\gcd$ directly. For $251\le n\le2500$ and for $n=11880$ and $11881$ the constraints of Section 1 are tested.

**Corrections.** The first failure of the binary rule is 437. The earlier value 11881 marks the first correction greater than one. At 2209 the correction is one, not one half.

**Scope.** AI tools contributed to the derivation, text and checks. This draft has no independent human peer review or formal verification and makes no priority claim. The finite checks do not prove the general formula. [Report a counterexample](../../CONTRIBUTING.md) · [License](../../LICENSE.md)
