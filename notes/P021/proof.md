# Finite-sample constraints between the two directions of Chatterjee's rank correlation

**P021 · Suvun · Proof draft · v0.1.0**

## 1. Definitions and statements

Let $n\ge2$ and let $(x_i,y_i)$, $1\le i\le n$, be data without ties among the $x_i$ or among the $y_i$. Sort by $x$ and let $\sigma\in S_n$ list the ranks of the corresponding $y$ values. Exchanging the roles of $x$ and $y$ replaces $\sigma$ by $\sigma^{-1}$. Put

```math
D(\sigma)=\sum_{i=1}^{n-1}|\sigma(i+1)-\sigma(i)|,\qquad
\xi_n(X\to Y)=1-\frac{3D(\sigma)}{n^2-1},\qquad
\xi_n(Y\to X)=1-\frac{3D(\sigma^{-1})}{n^2-1}.
```

Throughout $m=\lfloor n/2\rfloor$ and $\varepsilon=n\bmod 2$. Permutations are written as sequences of values. The *reflection* of a sequence replaces each value $v$ by $n+1-v$.

**Theorem 1.** For every $n\ge2$ and every $\sigma\in S_n$,

```math
2D(\sigma)-D(\sigma^{-1})\le n^2-3n+3,
```

and exactly $2(n-1)$ permutations attain equality. Equivalently, $\xi_n(Y\to X)-2\,\xi_n(X\to Y)\le (n-2)(2n-5)/(n^2-1)$. The permutations attaining equality are those for which $p=\sigma^{-1}$ or its reflection is one of the following sequences.

For even $n$:

- (i) odd values from $2t-1$ down to $1$, then odd values from $2t+1$ up to $n-1$, then even values from $n$ down to $2$, where $1\le t\le m$.
- (ii) odd values from $n-1$ down to $1$, then even values $2,4,\ldots,2j$, then even values from $n$ down to $2j+2$, where $0\le j<m$.

For odd $n$:

- (i) odd values from $2t-1$ down to $1$, then odd values from $2t+1$ up to $n-2$, then $n$, then even values from $n-1$ down to $2$, where $1\le t\le m$.
- (ii) even values from $n-1$ down to $2$, then $1$, then odd values $3,5,\ldots,2j+1$, then odd values from $n$ down to $2j+3$, where $0\le j<m$.

Empty ranges are omitted. For even $n$ the two lists share exactly one sequence, $t=m$ and $j=0$.

**Theorem 2.** For every $n\ge2$,

```math
\max_{\sigma\in S_n}\bigl(D(\sigma)-D(\sigma^{-1})\bigr)=\binom{n-2}{2},\qquad
\max|\xi_n(X\to Y)-\xi_n(Y\to X)|=\frac{3(n-2)(n-3)}{2(n^2-1)}.
```

The second maximum is over all data without ties. The sequence $\sigma^{-1}=(1,3,5,\ldots,6,4,2)$, odd values increasing and then even values decreasing, attains the first. If $n\ge4$ is even, exactly four permutations attain it.

**Not proved.** For odd $n\ge5$ the number of maximizers in Theorem 2 is open here. See Section 7 for finite checks.

**Corollary 3.** Put $M=\lfloor n^2/2\rfloor-1$, the known maximum of $D$. For real $\lambda\ge1$,

```math
\max_{\sigma}\bigl(\lambda D(\sigma)-D(\sigma^{-1})\bigr)=
\begin{cases}
\lambda n(n-1)/2-(2n-3), & 1\le\lambda\le2,\\
\lambda M-(3n-5-\varepsilon), & \lambda\ge2.
\end{cases}
```

For every integer $d$ with $n(n-1)/2\le d\le M$,

```math
\min\{D(\sigma^{-1}):D(\sigma)=d\}=2d-(n^2-3n+3).
```

**Related work.** For the no-ties definition see Chatterjee, [A new coefficient of correlation](https://arxiv.org/pdf/1909.10140), (1.1). Bulteau, Giraudo and Vialette, [Disorders and Permutations](https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.CPM.2021.11), CPM 2021, study the additive x- and y-disorders. Theorem 8 gives the single-direction maximum $M$. Page 11:11 asks about the complexity of deciding whether two prescribed values can occur together. We give constraints on pairs and leave the general decision problem aside. Zhang, [On relationships between Chatterjee's and Spearman's correlation coefficients](https://arxiv.org/pdf/2302.10131), Section 3, Extremal case 1, uses a related arrangement to compare two different coefficients.

## 2. The loss identity

View $p=\sigma^{-1}$ as a walk visiting every vertex of the path graph $1-2-\cdots-n$ once. The vertex visited at time $c$ is $p_c$, and $D(p)=\sum_c|p_{c+1}-p_c|$ is the length of the walk. Let $S_c=\{p_1,\ldots,p_c\}$ and let $b(S)$ count the edges of the path graph between $S$ and its complement. The number $\sigma(v)$ is the time at which $v$ is visited, so $|\sigma(v+1)-\sigma(v)|$ counts the times $c$ at which exactly one of $v,v+1$ lies in $S_c$. Hence $D(\sigma)=\sum_{c=1}^{n-1}b(S_c)$.

Let $a(T)$ be the number of edges inside $T$ and let $e_c$ be the number of endpoints $1,n$ in $S_c$. Summing degrees over $S_c$, and over its complement $S_c^{\mathsf c}$, gives

```math
b(S_c)=2c-e_c-2a(S_c)=2(n-c)-(2-e_c)-2a(S_c^{\mathsf c}).
```

Let $t_1,t_2$ be the times at which $1$ and $n$ are visited. Use the first expression for $c\le m$ and the second for $c>m$. Since $\sum_{c=1}^{n-1}2\min(c,n-c)=\lfloor n^2/2\rfloor$,

```math
D(\sigma)=\lfloor n^2/2\rfloor-\mathrm{Loss},\qquad \mathrm{Loss}=g(t_1)+g(t_2)+2A,
```

where

```math
g(t)=\begin{cases}m+1-t,&t\le m,\\ t-1-m,&t>m,\end{cases}\qquad
A=\sum_{c=1}^{m}a(S_c)+\sum_{c=m+1}^{n-1}a(S_c^{\mathsf c})\ge0.
```

Indeed an endpoint visited at time $t\le m$ is counted by $e_c$ for $t\le c\le m$, and one visited at $t>m$ is counted by $2-e_c$ for $m<c<t$. Set $V=2\,\mathrm{Loss}+D(p)$. Then $2D(\sigma)-D(p)=2\lfloor n^2/2\rfloor-V$, so the inequality of Theorem 1 says

```math
V\ge3n-3\ (n\text{ even}),\qquad V\ge3n-4\ (n\text{ odd}).\tag{1}
```

Reflecting $p$ reverses $\sigma$ and changes neither $D(\sigma)$ nor $D(p)$. It exchanges $t_1$ and $t_2$. We assume $t_1<t_2$ from now on.

## 3. Unit steps

Step $c$ is the move from $p_c$ to $p_{c+1}$. A unit step has length one. Let $\kappa$ be the number of unit steps $c$ with $c\le m-1$ or $c\ge m+2$. Then

```math
A\ge\kappa.\tag{2}
```

A unit step $c\le m-1$ gives an edge inside $S_m$. A unit step $c\ge m+2$ gives an edge inside $S_{m+1}^{\mathsf c}$. Different steps give different edges, and each contribution occurs in the corresponding sum in $A$ whenever such a step exists.

Two steps are not covered. The middle step $m$ is bounded below only by one. Let $\delta=1$ if step $m+1$ exists and is a unit step, otherwise $\delta=0$. Let $\delta_{\mathrm{out}}=1$ if in addition this step is not among the steps $t_1,\ldots,t_2-1$, otherwise $\delta_{\mathrm{out}}=0$. For even $n$, comparing the two expressions for $b(S_m)$ gives

```math
a(S_m)=a(S_m^{\mathsf c})+1-e_m.\tag{3}
```

If $\delta=1$ then $a(S_m^{\mathsf c})\ge1$, because $p_{m+1},p_{m+2}$ are adjacent.

## 4. Proof of the inequality in Theorem 1

The steps from time $t_1$ to $t_2$ have total length at least $n-1$. Each of the other $n-1-(t_2-t_1)$ steps has length at least two, except that a unit step has length one and the middle step is only known to have length at least one. We split by the position of $m$.

**Case M: $t_1\le m<t_2$.** The middle step lies between $t_1$ and $t_2$, and $g(t_1)+g(t_2)=t_2-t_1$. By (2),

```math
V\ge2(t_2-t_1)+4A+(n-1)+2(n-1-t_2+t_1)-\kappa-\delta_{\mathrm{out}}
=3n-3+4A-\kappa-\delta_{\mathrm{out}}\ge3n-3+3A-\delta_{\mathrm{out}}.
```

This is at least $3n-4$, which suffices for odd $n$. For even $n$ and $\delta_{\mathrm{out}}=0$ it is at least $3n-3$. For even $n$ and $\delta_{\mathrm{out}}=1$, we have $e_m=1$, so (3) gives $a(S_m)=a(S_m^{\mathsf c})\ge1$ and $A\ge1$. Then $V\ge3n-1$.

**Case L: $t_2\le m$.** Now the middle step is outside, and $g(t_1)+g(t_2)=2m+2-t_1-t_2$. Hence

```math
V\ge3n-4+4(m+1-t_2)+4A-\kappa-\delta_{\mathrm{out}}\ge3n-1.
```

**Case H: $t_1>m$.** The middle step is again outside, and $g(t_1)+g(t_2)=t_1+t_2-2m-2$. Hence

```math
V\ge3n-4+4(t_1-m-1)+4A-\kappa-\delta_{\mathrm{out}}.
```

If $t_1\ge m+2$ this is at least $3n-1$. If $t_1=m+1$, step $m+1$ lies between $t_1$ and $t_2$, so $\delta_{\mathrm{out}}=0$ and $V\ge3n-4+3A\ge3n-4$. This suffices for odd $n$. For even $n$ we have $e_m=0$, so (3) gives $a(S_m)\ge1$, thus $A\ge1$ and $V\ge3n-1$ for either value of $t_1$.

This proves (1). $\square$

## 5. Equality in Theorem 1

We still assume $t_1<t_2$. Reflections, for which $n$ is visited before $1$, are added at the end. One fact is used repeatedly. If a walk visits each element of a set of integers of the same parity once by steps of length two, that set is a block of consecutive integers of that parity, and if the walk starts or ends at an extreme element of the block then it is monotone.

**Even $n$.** By Section 4 equality requires case M with $\delta_{\mathrm{out}}=0$ and $A=0$, hence $\kappa=0$. All bounds are then equalities. The walk is monotone from $t_1$ to $t_2$, and all other steps have length two. By (3), neither $S_m$ nor its complement contains an edge. The two sets alternate along the path graph, and $1\in S_m$, so $S_m$ consists of the odd values.

- Suppose $t_1<m$. The walk up to time $t_1$ ends at $1$ by steps of length two, so it is $2t_1-1,\ldots,3,1$. The monotone part then takes the remaining odd values in increasing order. It is at $n-1$ at time $m$ and must go directly to $n$. The remaining even values follow in steps of two, giving $n,n-2,\ldots,2$. This is (i) with $t=t_1<m$.
- Suppose $t_1=m$. The first $m$ values are $n-1,\ldots,3,1$. The monotone part visits some even values in increasing order and ends at $n$. The rest starts from $n$ in steps of two, so it is a block $n-2,\ldots,2j+2$. This is (ii), and $j=0$ is also (i) with $t=m$.

Conversely, for these sequences $A=0$, the walk is monotone between $t_1$ and $t_2$, and every other step has length two. So $V=3n-3$. The sequences in (i) are distinguished by $t_1=t$, those in (ii) have $t_1=m$ and are distinguished by $t_2=m+j+1$. There are $2m-1=n-1$ in total.

**Odd $n$.** Here $|S_m|=|S_{m+1}^{\mathsf c}|=m$. Case L is strict.

- In case M equality forces $A=0$ and $\delta_{\mathrm{out}}=1$. Step $m+1$ is outside, so $t_2\le m+1$ and therefore $t_2=m+1$, $p_{m+1}=n$, $p_{m+2}=n-1$. The walk is monotone from $t_1$ to $t_2$ and all steps outside, apart from step $m+1$, have length two. Neither $S_m$ nor $S_{m+1}^{\mathsf c}=\{1,\ldots,n-1\}\setminus S_m$ contains an edge. Both have $m$ elements, so they alternate on $1,\ldots,n-1$, and $1\in S_m$ makes $S_m$ the odd values up to $n-2$. As before the walk starts $2t_1-1,\ldots,1$, takes the other odd values in increasing order through $n$, then goes $n-1,n-3,\ldots,2$. This is (i), with $t=t_1$.
- In case H equality forces $t_1=m+1$, $A=0$ and a middle step of length one, so $p_m=2$. Neither $S_m$ nor $S_{m+1}^{\mathsf c}=\{2,\ldots,n\}\setminus S_m$ contains an edge, both have $m$ elements, and $2\in S_m$. Thus $S_m$ is the set of even values, visited as $n-1,\ldots,4,2$. After $1$ the walk increases through odd values to $n$, and the rest descends from $n$ in steps of two. This is (ii).

Conversely, these sequences have $A=0$ and make every bound an equality, so $V=3n-4$. List (i) has $t_1=t\le m$ and list (ii) has $t_1=m+1$, $t_2=m+j+2$. There are $2m=n-1$ in total.

In both parities the reflections have $t_1>t_2$ and are therefore new, which gives $2(n-1)$. $\square$

## 6. Proof of Theorem 2

All $n-1$ steps have length at least two except the counted unit steps and possibly the middle one, so $D(p)\ge2n-3-\kappa-\delta$. Add this to the bounds of Section 4 and write $Q=V+D(p)=2(\mathrm{Loss}+D(p))$, an even number. Since $D(\sigma)-D(p)=\lfloor n^2/2\rfloor-Q/2$, the upper bound $\binom{n-2}{2}$ is equivalent to

```math
Q\ge5n-6\ (n\text{ even}),\qquad Q\ge5n-7\ (n\text{ odd}).\tag{4}
```

**Case M.** Here $Q\ge5n-6+4A-2\kappa-\delta_{\mathrm{out}}-\delta\ge5n-6+2A-2$. If $A\ge1$ this proves (4). If $A=0$ then $\kappa=0$. For even $n$, $\delta=1$ would give $A\ge1$ by (3) with $e_m=1$, so $\delta=0$ and $Q\ge5n-6$. For odd $n$ we get $Q\ge5n-8$. The right side is odd and $Q$ is even, so $Q\ge5n-7$.

**Case L.** Here $Q\ge5n-7+4(m+1-t_2)+4A-2\kappa-\delta_{\mathrm{out}}-\delta\ge5n-5$.

**Case H.** Here $Q\ge5n-7+4(t_1-m-1)+4A-2\kappa-\delta_{\mathrm{out}}-\delta$. For even $n$, (3) with $e_m=0$ gives $A\ge2$ if $\delta=1$ and $A\ge1$ if $\delta=0$. In both situations $Q\ge5n-5$. For odd $n$, if $A\ge1$ then $Q\ge5n-7$. If $A=0$ and $t_1=m+1$, then $\kappa=\delta_{\mathrm{out}}=0$ and $Q\ge5n-8$, which parity raises to $5n-7$. If $t_1\ge m+2$, the extra four gives $Q\ge5n-5$.

This proves (4).

**Attainment.** The sequence $p=(1,3,5,\ldots,6,4,2)$ climbs from $1$ to $n$ and descends to $2$, so $D(p)=(n-1)+(n-2)=2n-3$. It is member (i), $t=1$, of Theorem 1. Hence $2D(\sigma)=n^2-3n+3+2n-3$, so $D(\sigma)=n(n-1)/2$ and $D(\sigma)-D(p)=\binom{n-2}{2}$. Multiplying by $3/(n^2-1)$, and exchanging the variables for the opposite sign, gives the statement about $\xi_n$.

**The count for even $n\ge4$.** Cases L and H are strict, and so is case M with $A\ge2$. In case M with $A=1$, equality requires $\kappa=\delta=\delta_{\mathrm{out}}=1$, the bound for $V$ to be exact, and $D(p)$ to equal $2n-3-\kappa-\delta$. The unit step counted by $\kappa$ must then also lie outside the steps $t_1,\ldots,t_2-1$, since otherwise the bound for $V$ improves by one. And $\delta_{\mathrm{out}}=1$ forces $t_2=m+1$.

- If this unit step is a step $c\le m-1$, its edge is counted in $a(S_{c+1}),\ldots,a(S_m)$. So $A=1$ gives $c=m-1$. Being outside, it satisfies $c+1\le t_1$, whence $t_1=m$. The middle step then goes from $1$ to $n$ and has length $n-1\ge3$, so $D(p)$ exceeds $2n-3-\kappa-\delta$, a contradiction.
- If it is a step $c\ge m+2$, then $a(S_{m+1}^{\mathsf c})\ge1$, and $S_m^{\mathsf c}$ contains two edges, one from this step and one from step $m+1$. By (3) with $e_m=1$, $a(S_m)\ge2$. So $A\ge3$, a contradiction.

Therefore $A=0$ and $\kappa=\delta=0$. Equality holds in Theorem 1 and in $D(p)\ge2n-3$. Then $3n-3=V=2(t_2-t_1)+2n-3$, so $t_2-t_1=m$. In list (i), $t_2=m+1$ and $t_1=t$, which gives $t=1$. In list (ii), $t_2-t_1=j+1$, which gives $j=m-1$. These two sequences are different for $m\ge2$ and both attain the maximum. With reflections there are exactly four. $\square$

## 7. Proof of Corollary 3 and the open count

For $1\le\lambda\le2$ write

```math
\lambda D(\sigma)-D(p)=(\lambda-1)(2D(\sigma)-D(p))+(2-\lambda)(D(\sigma)-D(p)).
```

The coefficients are nonnegative, and the tent sequence maximizes both terms. Its values $D(\sigma)=n(n-1)/2$ and $D(p)=2n-3$ give the first formula.

In list (i) of Theorem 1, $A=0$ and $\mathrm{Loss}=t_2-t_1=m+1-t$, so $D(\sigma)=\lfloor n^2/2\rfloor-(m+1-t)$. As $t$ runs from $1$ to $m$ this takes every integer from $n(n-1)/2$ to $M$. For these $d$ the inequality of Theorem 1 gives $D(\sigma^{-1})\ge2d-(n^2-3n+3)$, with equality for the corresponding member. This proves the last formula.

For $\lambda\ge2$ write $\lambda D(\sigma)-D(p)=(2D(\sigma)-D(p))+(\lambda-2)D(\sigma)$. The member $t=m$ maximizes both terms, with $D(\sigma)=M$ and $D(p)=2M-(n^2-3n+3)=3n-5-\varepsilon$. $\square$

**Open.** For odd $n\ge5$, the parity step in case M and the case $A\ge1$ leave possibilities that the argument above does not classify, so the number of maximizers in Theorem 2 is not proved. The verifier counts four for odd sizes 5, 7 and 9 by enumeration and 11 and 13 by subset dynamic programming.

## 8. Example and scope

For $n=6$ take $\sigma=(1,6,2,5,3,4)$, so $\sigma^{-1}=(1,3,5,6,4,2)$. Then $D(\sigma)=15$ and $D(\sigma^{-1})=9$. The two bounds are $2\cdot15-9=21$ and $15-9=6$, both equalities. The coefficients are $-2/7$ and $8/35$, with gap $18/35$.

These are deterministic extremal statements about data without ties. They do not describe typical random samples. For i.i.d. observations with continuous marginals, Theorem 1.1 of Chatterjee gives limits in $[0,1]$ for both directions, so the limiting gap is at most one.

**Disclosure.** AI assisted with the derivations, writing and verification. The calculations check finite cases. There is no formal proof in a proof assistant, independent human peer review or claim of priority.
