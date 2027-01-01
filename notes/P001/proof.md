[P001](README.md) · [中文推导](README.zh-CN.md)

# Multiplicity of the largest part and the lecture hall residue

Suvun · P001 v0.1.0 · AI-assisted proof draft

The map, length and position below are from Andrew Y. Z. Wang and Lei Zhang, [Euler's partition theorem and lecture hall partition theorem](https://arxiv.org/abs/2607.16690v1), sections 2, 4 and 8.3. We give an induction for the multiplicity assertion in Conjecture 8.2 of that version. The largest-part correspondence is already in their work.

## The map

Start with a nonempty partition into odd parts. In each round take all copies of the largest remaining size $t$ and all copies of $t-2$ as one block. Continue downwards until all parts are assigned. In each block simultaneously lower one copy of its largest size by two, deleting a one instead if the block consists of ones. Regroup each round until empty.

Record the total weight lost each round. Let $\pi_i$ count rounds losing at least $i$ and let $m_i=\pi_i-\pi_{i+1}$ count rounds losing exactly $i$. Use indices starting at one and zero padding beyond the positive entries. For $(5,5,1,1,1)$ the drops are $(3,3,2,2,1,1,1)$, giving $\pi=(7,4,2)$.

## What to compute

Write $k$ for the largest drop. The layer argument below shows that every drop from 1 to $k$ occurs. Let $N$ be the least $L\ge k$ such that the ratios $\pi_i/(L-i+1)$ for $1\le i\le L$ are nonincreasing. Cross multiplication gives $\pi_i\le (L-i+1)m_i$ at each positive part, with the last condition simply requiring $L\ge k$. Hence

```math
N=\max_{1\le i\le k}\left(\left\lceil\frac{\pi_i}{m_i}\right\rceil+i-1\right),\qquad
T_i(M)=\pi_i-(M-i)m_i,\qquad R(M)=\max(0,\max_i T_i(M)).
```

At $M=N$ exactly the maximizing indices in the length formula have positive scores. These scores lie in $[1,m_i]$ and are the least positive residues of $\pi_i$ modulo $m_i$. Among them the lecture hall position takes the largest score, breaking ties by smallest index (see Remark 4.6 and the preceding definition). Thus its positive residue is $R(N)$.

**Claim.** If the largest odd part is $2H-1$ with multiplicity $r$, then $N=H$ and $R(N)=r$. It suffices to show $R(H)=r$ and $R(H+1)=0$, since $R(L+1)=0$ exactly when $L\ge N$ for positive integers $L$.

## Remove a layer

For $H=1$ there are $r$ ones, so $\pi=(r)$ and both assertions follow. For $H\ge2$ delete all ones and subtract two from every remaining part. This lowers $H$ by one and preserves $r$. Use primes for the resulting partition and its statistics.

Align the rounds of the two processes, padding the shorter sequence of drops with zeros. Removing a layer commutes with a round. Indeed, blocks headed by sizes at least three correspond after shifting, with a three becoming a one in the original process precisely when the corresponding one is deleted in the smaller process. Only the stock of original ones needs tracking.

* An odd primed drop means a block of ones in the smaller process. Its original block starts at three, absorbs all existing ones and creates one more. The original drop exceeds the primed drop by one.
* At an even primed drop, including zero, a stocked one is deleted if available. This adds one to the drop. Otherwise both drops agree.

By induction the primed drops stay level or decrease by one until zero. During an even plateau the extra unit can disappear only once. At a transition from even to odd the new original drop equals the preceding primed drop. From odd to even a fresh one ensures the original drop falls by one. This also proves the no-gap property for the original drops, and $k\le k'+1\le H$.

## Transfer the maximum

Fix an even $b$ from 2 through $H$. Put $c=m'_{b-1}$ and let $e$ count rounds where both drops equal $b$. The two rules give

```math
m_b=c+e,\qquad \pi'_{b-1}=\pi_b,\qquad m'_b=e+m_{b+1}.
```

In fact a primed drop at least $b-1$ is equivalent to an original drop at least $b$. Two consequences of the stock rule will be useful.

1. If $e>0$, the stock is empty at the end of the primed $b$ plateau. Only $c$ new ones are created before the next even plateau, so $m_{b-1}\le c$. Also $b\le H-1$.
2. If $c>m_{b-1}$, some of those new ones remain even after the primed $b-2$ plateau. Thus the count corresponding to $e$ for the pair indexed by $b-2$ is zero. This case is impossible for $b=2$ because the final zero plateau exhausts the stock.

Take $M=H$ or $H+1$, put $d=M-b$, and suppress arguments $M$ for original scores and $M-1$ for primed scores. Substitution gives

```math
T_{b-1}=\pi_b-dm_{b-1},\quad T_b=\pi_b-dm_b,\quad
T'_{b-1}=\pi_b-dc,\quad T'_b=T_{b+1}-(d-2)e.
```

**Upper bound.** If $e=0$, the primed pair equals $T_b,T_{b+1}$. Otherwise the first stock consequence gives $d\ge1$ and $T'_{b-1}\le T_{b-1}$. For $d\ge2$ we have $T'_b\le T_{b+1}$. For $d=1$ we have $T'_b=\pi_b-c\le T_{b-1}$. This covers all positive primed indices since $k'\le H-1$.

**Lower bound.** Always $T_b\le T'_{b-1}$. When $c\le m_{b-1}$ also $T_{b-1}\le T'_{b-1}$. Otherwise the second stock consequence applied in the preceding pair gives $T_{b-1}=T'_{b-2}$. If $H$ is odd the unpaired $T_H$ is zero for $M=H+1$. For $M=H$ the pair indexed by $H-1$ gives $T'_{H-1}=T_H+e$.

Thus $R(M)=R'(M-1)$ for both required arguments. Induction proves the claim. The argument applies only to the specified map and makes no assertion that a smaller length recovers a lower part's multiplicity.

[Corrections](../../CONTRIBUTING.md) · [CC BY 4.0](../../LICENSE.md) · AI assisted with derivation and writing. No priority or external peer review is claimed.
