# Sorting with overlapping sliding windows: exact worst-case pass counts

**P017 · Suvun · v0.1.0**

## 1. Model and statements

Let $k>s\ge1$ be integers and let $a[0..n-1]$ be an array of $n\ge2$ comparable keys, repetitions allowed. One **pass** handles the start positions $i=0,s,2s,\ldots$ with $i<n$ in this order and sorts $a[i..\min(i+k,n)-1]$ in place into nondecreasing order. Passes are repeated until the array is sorted. Let $T(n;k,s)$ be the largest number of passes needed by an input of length $n$. The case $k=2$, $s=1$ is bubble sort. A window sort is assumed to be exact.

Write the overlap as

```math
k-s=o=cs+r,\qquad c\ge0,\quad 0\le r<s,
```

and define for integers $u,t\ge0$

```math
G(u)=u(s-r)-s\lfloor ur/s\rfloor,\qquad N(t)=k+(c+1)st-\max_{0\le u\le t}G(u).
```

**Theorem 1 (exact count).** For every $t\ge0$ and $n\ge2$, all inputs of length $n$ are sorted after $t+1$ passes if and only if $n\le N(t)$. Hence $T(n;k,s)=1+\min\{t\ge0:N(t)\ge n\}$.

**Theorem 2 (worst input).** For every $(n,k,s)$ as above, the strictly decreasing array needs exactly $T(n;k,s)$ passes.

**Theorem 3 (two regimes).** If $2r\ge s$, then $N(0)=k$ and $N(t)=o+r+(c+1)st$ for $t\ge1$. Consequently, for $n>k$,

```math
T(n;k,s)=1+\left\lceil\frac{n-o-r}{(c+1)s}\right\rceil .
```

If $2r<s$, the maximum in $N(t)$ for $t\ge1$ is attained at $u=t$ or $u=t-1$. In both regimes, for fixed $k,s$ and $n\to\infty$,

```math
T(n;k,s)=\frac nV+O(1),\qquad V=cs+\min(s,2r).
```

**Corollary 4.** $V\ge o$, with equality if and only if $s$ divides $k$.

**Corollary 5 (stride with the fewest windows).** Fix $k,s$ and let $n\to\infty$. The worst-case number of passes times the number of windows per pass is asymptotic to $n^2/(sV)$. For all $1\le s<k$,

```math
sV\le\frac{4k^2}{9},
```

with equality if and only if $3$ divides $k$ and $s=2k/3$. The optimal leading term is then $\frac94(n/k)^2$. For even $k$, the half-window stride $s=k/2$ gives $4(n/k)^2$, which is $7/9$ more.

**Example.** For $(k,s)=(4,3)$ the values $N(0),N(1),\ldots$ begin $4,5,6,9,11,12,15,17,18,21$.

## 2. Reduction to one family of 0-1 inputs

Append infinitely many keys $+\infty$. Windows never change them, and a truncated window acts as a full one, so we may treat the array as infinite to the right.

Fix a threshold and replace each key by 0 if it is at most the threshold and by 1 otherwise. Sorting a window commutes with this replacement. An array is sorted if and only if all its threshold images are sorted, and a pass leaves a sorted array unchanged. So the number of passes for an array is the maximum over its threshold images.

For a 0-1 array let $Z(p)$ be the number of zeros among its first $p$ positions. Sorting the window $[l,l+k)$ replaces

```math
Z(l+x)\quad\text{by}\quad\min(Z(l+k),\,Z(l)+x)\qquad(0\le x\le k)
```

and changes no other value. This map is monotone in $Z$ for the pointwise order. Fix the number $b$ of zeros and put $a=n-b$, the number of ones at real positions. Every input has $Z(p)\ge\min(b,\max(0,p-a))$, and the input $1^a0^b$ attains this for every $p$. The sorted array has $Z(p)=\min(p,b)$, the largest possible function. By monotonicity, if $1^a0^b$ is sorted after some number of passes, so is every input with $b$ zeros.

The inputs $1^a0^b$, $0\le b\le n$, are exactly the threshold images of the strictly decreasing array. This proves Theorem 2, and it remains to analyze $1^a0^b$.

## 3. The recurrence for one pass

Put $z_j=Z(js)$ for $j\ge0$, and let window $j$ start at $js$. Denote values after the pass by a prime.

**Which windows matter.** Window $i$ can change $Z$ only strictly inside $(is,is+k)$. Since $k>s$, the last window that can change $Z(js)$ is window $j-1$, for $j\ge1$. It reads $Z$ at its right end $(j-1)s+k=js+o$. All earlier windows end at or before $js+o-s$, so this value is still the one from the start of the pass. It also reads its left end $Z((j-1)s)$, which is already final. Therefore

```math
z'_0=0,\qquad z'_j=\min(Z(js+o),\,z'_{j-1}+s)\quad(j\ge1).
```

Unrolling gives the minimum of $js$ and of $Z(is+o)+(j-i)s$ over $1\le i\le j$. Because $Z(p+s)\le Z(p)+s$, the term $i=j$ is the smallest of the latter. Thus, for every starting state,

```math
z'_j=\min(js,\,Z(js+o)).\tag{1}
```

**Blocks are sorted after a pass.** For $0<x<s$ the last window changing $Z(js+x)$ is window $j$. It sets this value to $\min(Z(js+k),z'_j+x)$, while $z'_{j+1}=\min(Z(js+k),z'_j+s)$. Hence

```math
Z'(js+x)=\min(z'_{j+1},\,z'_j+x)\qquad(0\le x\le s).\tag{2}
```

If a pass starts from a state satisfying (2), then $js+o=(j+c)s+r$ gives $Z(js+o)=\min(z_{j+c+1},z_{j+c}+r)$, and (1) becomes

```math
z'_j=\min(js,\;z_{j+c+1},\;z_{j+c}+r).\tag{3}
```

## 4. Iteration

Let $z^1$ be the state after the first pass. After $t$ further passes,

```math
z_j=\min\Bigl(js,\;\min_{0\le u\le t}\bigl[z^1_{j+(c+1)t-u}+ur\bigr]\Bigr).\tag{4}
```

This follows from (3) by induction. Each pass either advances the index by $c+1$ at no cost, or by $c$ at cost $r$, and $u$ counts the second choice. An upper bound $is$ met on the way has $i\ge j$ and a nonnegative added cost, so it is at least $js$ and can be dropped.

For the input $1^a0^b$, (1) gives $z^1_m=\min(ms,b,\max(0,ms+o-a))$. If $a<o$ this is $\min(ms,b)$, and by (2) the array is already sorted. If $a\ge o$ then

```math
z^1_m=\min(b,\max(0,ms+o-a)).\tag{5}
```

## 5. Proof of Theorem 1

By (2), a state after at least one pass is sorted if and only if $z_j=\min(js,b)$ for all $j$. By (4) and (5), some input is unsorted after $t+1$ passes if and only if there are $j\ge1$, $0\le u\le t$ and $o\le a\le n$ such that, with $m=j+(c+1)t-u$ and $b=n-a$,

```math
\max(0,ms+o-a)+ur<\min(js,n-a).\tag{6}
```

The outer minimum with $b$ in (5) may be omitted, since the choice $b$ would violate $z^1_m+ur<b$.

Fix $j,u$ and consider $f(a)=\min(js,n-a)-\max(0,ms+o-a)$. For $a\le ms+o$ it equals $\min(js+a,n)-ms-o$, which is nondecreasing. For $a\ge ms+o$ it equals $\min(js,n-a)$, which is nonincreasing. So $a=ms+o\ge o$ is the best choice if it is at most $n$. If $ms+o>n$, every admissible $a\le n$ has $f(a)\le n-ms-o<0$, and (6) fails. In all cases (6) is solvable in $a$ if and only if

```math
ur<js\quad\text{and}\quad ur<n-o-ms.\tag{7}
```

The first condition means $j\ge\lfloor ur/s\rfloor+1$. Since $m$ grows with $j$, the second is easiest for the smallest such $j$. Substituting $j=\lfloor ur/s\rfloor+1$ and $o+s=k$ turns it into

```math
n>k+(c+1)st-\bigl[u(s-r)-s\lfloor ur/s\rfloor\bigr]=k+(c+1)st-G(u).
```

An unsorted input therefore exists if and only if this holds for some $0\le u\le t$, that is, if and only if $n>N(t)$. Section 6 shows that $N(t)\to\infty$, so the minimum defining $T$ exists. $\square$

## 6. Proof of Theorem 3

Note $G(0)=0$ and $G(1)=s-r>0$.

**Case $2r\ge s$.** Put $q=s-r$, so $0<q\le s/2$. Since $G(u)=uq-s(u-\lceil uq/s\rceil)$, the claim $G(u)\le G(1)=q$ is equivalent to

```math
(u-1)q\le s\,(u-\lceil uq/s\rceil).
```

For $u\ge1$ we have $\lceil uq/s\rceil\le\lceil u/2\rceil$, so the right side is at least $s\lfloor u/2\rfloor\ge s(u-1)/2\ge(u-1)q$. Hence the maximum of $G$ over $0\le u\le t$ is $s-r$ for every $t\ge1$, and $N(t)=k-(s-r)+(c+1)st=o+r+(c+1)st$. If $n>k$, then $n>o+r$, and solving $N(t)\ge n$ gives the formula. Here $V=(c+1)s=cs+\min(s,2r)$.

**Case $2r<s$.** Passing from $u$ to $u+1$, $G$ increases by $s-r$, or decreases by $r$ when $\lfloor ur/s\rfloor$ increases by one. Two consecutive increases of the floor are impossible because $2r/s<1$. Hence $G(u+2)\ge G(u)+(s-r)-r>G(u)$, so the maximum over $0\le u\le t$ is attained at $t$ or $t-1$. Moreover $G(t)=t(s-2r)+(tr\bmod s)$, so

```math
N(t)=t\bigl((c+1)s-(s-2r)\bigr)+O(1)=t(cs+2r)+O(1).
```

Here $cs+2r=V$. It is positive, since $r=0$ forces $c\ge1$. In both cases $N(t)=Vt+O(1)$, which gives $T=n/V+O(1)$. $\square$

## 7. Proof of the corollaries

**Corollary 4.** We have $V-o=\min(s,2r)-r=\min(s-r,r)\ge0$. As $r<s$, this is zero exactly when $r=0$, that is, when $s$ divides $o$, equivalently $k=o+s$.

**Corollary 5.** A pass has $n/s+O(1)$ windows, so the total is $\sim n^2/(sV)$. This is unaffected if windows starting after the first one that reaches the end of the array are skipped. They act on a sorted suffix and do nothing.

If $2r\ge s$, then $k=(c+1)s+r\ge(c+\frac32)s$ and

```math
sV=(c+1)s^2\le B(c):=\frac{4(c+1)k^2}{(2c+3)^2}.
```

The function $B$ is strictly decreasing in $c\ge0$ and $B(0)=4k^2/9$. Equality with $4k^2/9$ requires $c=0$ and $2r=s$, that is $k=3s/2$.

If $2r<s$, then $s>2k/(2c+3)$. Using $r=k-(c+1)s$,

```math
sV=s(cs+2r)=s\bigl(2k-(c+2)s\bigr).
```

This is strictly decreasing in $s$ for $s\ge k/(c+2)$, and $2k/(2c+3)>k/(c+2)$. Its value at $2k/(2c+3)$ is $B(c)$, so $sV<B(c)\le4k^2/9$. For $s=k/2$ we have $c=1$, $r=0$, $sV=k^2/4$. $\square$

## 8. Counting windows and comparing models

For the finite counts in the [example](README.md), stop a pass at the first window that reaches the right endpoint. The number of calls in a pass is then $1+\lceil\max(0,n-k)/s\rceil$. Subsequent windows in Section 1 only sort a suffix of that already sorted window. Keeping them would give $\lceil n/s\rceil$ calls per pass, with the same array after each pass and the same leading term in Corollary 5. We count calls, with no charge for testing sortedness.

[RankLLM, page 6](https://arxiv.org/pdf/2505.19284#page=6) discusses a sweep in the opposite direction and estimates the pass count as $n/(k-s)$ in our notation. For our exact, truncated-window model, Corollary 4 gives this leading term when $s$ divides $k$. Otherwise the estimate is asymptotically larger. [Access Paths for Efficient Ordering with Large Language Models, Section 3.3](https://arxiv.org/pdf/2509.00303#page=4) discusses top-K retrieval. Taking all keys in its half-window example gives the same leading term as the corresponding case here.

Neither a noisy ranker nor a final window shifted back to full width is modeled here. The results do not predict runtime, token costs or retrieval quality. For a finite array the best stride can differ from the asymptotic choice.

AI tools developed the arguments, wrote the text and ran finite checks. There is no confirmed external peer review or formal verification. Priority is not claimed.
