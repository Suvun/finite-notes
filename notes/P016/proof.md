# Sorting by repeated adjacent comparisons in a fixed order

**Suvun · P016 · Proof draft · v0.1.0**

Section 1 treats sweeps that use every adjacent comparator once in an arbitrary fixed order. Section 2 treats odd-even transposition sort, where the same argument gives an exact round count. Section 3 states the evidence and prior work.

## 1. Sweeps in an arbitrary fixed order

### 1.1 Model and statements

Let $n\ge2$ and let $w=(w_1,\ldots,w_n)$ be a permutation of $1,\ldots,n$. For $1\le q\le n-1$ the comparator $s_q$ exchanges the entries in positions $q,q+1$ if the left one is larger. An *order* $o$ is any ordering of the $n-1$ comparators. One *sweep* executes each comparator once, in the order $o$. Let $S(w,o)$ be the least number of sweeps after which $w$ is sorted. It is $0$ for sorted $w$, and a final confirming sweep is not counted. The *forward bubble* is the order $s_1,s_2,\ldots,s_{n-1}$ and the *backward bubble* is its reverse.

Define the potential $\varphi=\varphi_o$ on $1,\ldots,n-1$ by $\varphi(1)=0$ and

```math
\varphi(q+1)=\varphi(q)+\begin{cases}+1&\text{if }s_q\text{ precedes }s_{q+1}\text{ in }o,\\-1&\text{otherwise.}\end{cases}
```

For a permutation $w$ let $\mathcal P(w)$ be the set of pairs $(p,k)$ with $1\le p\le n$, $1\le k<n$, $w_p\le k$ and $j<p$, where $j=j_w(p,k)=\#\{i\le p:w_i\le k\}$. Since $w_p\le k$, we have $j\ge1$ and hence $p\ge2$, so $\varphi(p-1)$ is defined. The set $\mathcal P(w)$ is empty exactly when $w$ is sorted.

**Theorem 1 (exact sweep count).** For every $n\ge2$, every order $o$ and every unsorted permutation $w$,

```math
S(w,o)=\frac12\max_{(p,k)\in\mathcal P(w)}\bigl[p+k+1-2j_w(p,k)+\varphi(p-1)-\varphi(k)\bigr].
```

**Theorem 2 (one of the two bubbles is worst on every input).** For every $n\ge2$, every permutation $w$ and every order $o$, $S(w,o)$ is at most the larger of the forward and backward bubble counts on $w$.

**Theorem 3 (best order for a set of inputs).** Let $X$ be a nonempty finite set of permutations of $1,\ldots,n$, and let $T\ge0$ be an integer. Some order $o$ satisfies $\max_{w\in X}S(w,o)\le T$ if and only if the following system in unknowns $\varphi(1),\ldots,\varphi(n-1)$ has no negative cycle, that is, has a real solution:

```math
\varphi(p-1)-\varphi(k)\le 2T+2j_w(p,k)-p-k-1\quad(w\in X,\ (p,k)\in\mathcal P(w)),
```

```math
|\varphi(q+1)-\varphi(q)|\le1\quad(1\le q\le n-2).
```

An order minimizing $\max_{w\in X}S(w,o)$ can therefore be found in time polynomial in $n$ and $|X|$. For a single unsorted $w$ the minimum equals

```math
\max\left\lceil\frac{\sum_{i=1}^m\bigl(p_i+k_i+1-2j_w(p_i,k_i)-|p_i-1-k_{i+1}|\bigr)}{2m}\right\rceil,
```

where the maximum is over all $m\ge1$ and all cyclic sequences $(p_1,k_1),\ldots,(p_m,k_m)$ in $\mathcal P(w)$, with $k_{m+1}=k_1$.

**Example.** Take $w=(4,2,3,1)$. The pairs $(4,1)$ and $(2,3)$ both have $j=1$. They contribute $\frac12[4+\varphi(3)-\varphi(1)]$ and $\frac12[4+\varphi(1)-\varphi(3)]$, which sum to $4$. So no order needs fewer than $2$ sweeps. The order $s_1,s_3,s_2$ has $\varphi=(0,1,0)$ and does need $2$:

```math
4231\to2431\to2413\to2143\quad|\quad2143\to1243\to1234\to1234.
```

Each bubble has $\varphi(3)-\varphi(1)=\pm2$ and needs $3$.

**Repeated keys.** Relabel the entries by the order of (key, original position). Entries with equal keys are never exchanged, so the relabelled array makes the same exchanges, and Theorem 1 applies to it.

### 1.2 Proof of Theorem 1

**Reduction to zeros and ones.** For $1\le k<n$ let $w^{(k)}$ be the word with $0$ where $w_i\le k$ and $1$ elsewhere. Compare-exchange commutes with monotone maps, so running the comparators on $w$ and then thresholding agrees with running them on $w^{(k)}$. An array is sorted if and only if all its threshold words are sorted, and a sorted array stays sorted. Hence $S(w,o)=\max_k S(w^{(k)},o)$.

**Events.** Fix $k$ and let the zeros of $w^{(k)}$ be at $p_1<\cdots<p_k$. Zeros never move right and never pass each other. The $j$-th zero ends at position $j$. For $j\le q\le p_j-1$ let the event $(j,q)$ be the move of the $j$-th zero from $q+1$ to $q$. It is made by $s_q$. Each event occurs exactly once, since an unsorted word changes in every sweep.

We claim that $(j,q)$ occurs at the first execution of $s_q$ after both of the following have occurred, whenever they exist as events: $(j,q+1)$ and $(j-1,q-1)$.

- The $j$-th zero must be at $q+1$. If $q=p_j-1$ it is there initially. Otherwise $(j,q+1)$ exists and must have occurred.
- The $(j-1)$-st zero, if $j\ge2$, must be to the left of $q$. If $p_{j-1}<q$ this holds initially, and $(j-1,q-1)$ is not an event. If $p_{j-1}\ge q$, then $(j-1,q-1)$ is an event because $q-1\ge j-1$, and it must have occurred.

These conditions are necessary. Once they hold, position $q$ does not contain a zero, because the $(j-1)$-st is further left and the $(j+1)$-st is to the right of $q+1$. It contains a one, so the next execution of $s_q$ performs the event.

**Costs.** Let $(j',q')$ be one of these two predecessors of $(j,q)$, so $|q-q'|=1$. If the predecessor occurs in sweep $t$, the next execution of $s_q$ is in sweep $t$ when $s_{q'}$ precedes $s_q$ in $o$, and in sweep $t+1$ otherwise. In all four cases the added cost, $0$ or $1$, equals

```math
\tfrac12\bigl(1+\varphi(q')-\varphi(q)\bigr).
```

For instance, if $q'=q-1$ and $s_{q-1}$ precedes $s_q$, then $\varphi(q')-\varphi(q)=-1$ and the cost is $0$. If $q'=q+1$ and $s_{q+1}$ precedes $s_q$, then $\varphi(q+1)=\varphi(q)-1$ and the cost is again $0$. In the two remaining cases the difference is $+1$ and the cost is $1$. An event with no predecessor occurs in sweep $1$. So the sweep in which an event occurs is $1$ plus the largest total cost of a predecessor path ending at it.

**Paths depend only on their endpoints.** Suppose $p_j>j$. Then $p_{j'}>j'$ for all $j'\ge j$, since $p_{j'+1}\ge p_{j'}+1$. So the path

```math
(j,p_j-1)\to(j,p_j-2)\to\cdots\to(j,j)\to(j+1,j+1)\to\cdots\to(k,k)
```

consists of events. It has $p_j-1-j$ left moves and $k-j$ changes of zero, so $p_j+k-2j-1$ steps. Every path between the same two events has the same number of steps, because a left move lowers $q$ by one while a change of zero raises both $j$ and $q$ by one. The potential differences telescope, so every path from $(j,p_j-1)$ to $(k,k)$ costs

```math
\tfrac12\bigl[p_j+k-2j-1+\varphi(p_j-1)-\varphi(k)\bigr].
```

If $w^{(k)}$ is unsorted, some $p_j>j$. Every event $(j,q)$ has a path to $(k,k)$, namely left moves followed by changes of zero, and costs are nonnegative. So $(k,k)$ occurs in the last sweep used. Any path ending at $(k,k)$ can be extended backwards to an event without predecessors without lowering its cost. Such an event has the form $(j,p_j-1)$. Conversely, an event $(j,p_j-1)$ may itself have a predecessor, but it still starts a legitimate path and cannot make the maximum too large. Therefore

```math
S(w^{(k)},o)=\frac12\max_{j:\,p_j>j}\bigl[p_j+k+1-2j+\varphi(p_j-1)-\varphi(k)\bigr].
```

With $p=p_j$, the index $j$ is exactly $j_w(p,k)$. Maximizing over $k$ proves the theorem. $\square$

### A worst input for every fixed order

Fix the order and a threshold $k$. For the $j$-th zero, at least $k-j$ positions must follow it, so $p_j\le n-k+j$. In Theorem 1, increasing $p_j$ by one adds either zero or two to the numerator because the potential changes by one in absolute value. Thus each eligible term is bounded above by its value at $p_j=n-k+j$. A descending permutation attains all these bounds simultaneously for every threshold. Its sweep count is therefore maximal, possibly with ties. With order $1,3,2$, both $4321$ and $4231$ take two sweeps.

### 1.3 Proof of Theorem 2

If $w$ is sorted, both sides are $0$. Otherwise note that $\varphi$ changes by $\pm1$ at each step, so $\varphi(p-1)-\varphi(k)\le|p-1-k|$ for every order. The forward bubble has $\varphi(q)=q-1$ and attains equality when $p-1\ge k$. The backward bubble has $\varphi(q)=-(q-1)$ and attains equality when $p-1\le k$. So each term of Theorem 1 for $o$ is at most the same term for one of the two bubbles. $\square$

For the forward bubble the formula becomes $\max(p-j)$. This is the familiar count: the largest number of greater entries to the left of any entry. In particular it is at most $n-1$, and so is the backward count by symmetry. The choice of order can matter by a factor of $n-1$. For $w=(2,3,\ldots,n,1)$ the forward bubble needs $n-1$ sweeps and the backward bubble needs $1$.

### 1.4 Proof of Theorem 3

If an order $o$ achieves $T$, then $\varphi_o$ solves the system by Theorem 1.

Conversely, suppose the system has a real solution, so its constraint graph has no negative cycle. A constraint $\varphi(v)-\varphi(u)\le c$ is an arc $u\to v$ of integer weight $c$. Start with integers $d(q)\equiv q-1\pmod 2$ and repeatedly replace $d(v)$ by $d(u)+c$ whenever this is smaller. With no negative cycle this stops, at a solution of the system. The arcs $k\to p-1$ have weight congruent to $(p-1)-k$ modulo $2$. The arcs between neighbours have weight $1$. So the congruence $d(q)\equiv q-1$ is preserved. At the end neighbouring values differ by an odd number of absolute value at most $1$, that is, by exactly $\pm1$.

Subtracting $d(1)$ gives a $\pm1$ path starting at $0$. It prescribes, for each $q$, which of $s_q,s_{q+1}$ comes first. These are orientations of the edges of a path graph, so they are acyclic and have a linear extension $o$. Then $\varphi_o=d-d(1)$, and Theorem 1 gives $S(w,o)\le T$ for all $w\in X$.

**Running time.** The target $T=n-1$ is always feasible, because the forward bubble achieves it. Building the constraints takes $O(|X|n^2)$ time. After keeping only the smallest right side for each ordered pair $(k,p-1)$, there are $O(n^2)$ arcs on $n-1$ vertices. Each target then costs $O(n^3)$ by Bellman-Ford, and a binary search over $0,\ldots,n-1$ finds the least feasible one.

**Cycle formula.** Let $w$ be unsorted. The neighbour arcs alone give no negative cycle, so only cycles using arcs from $\mathcal P(w)$ matter. After the arc $k_i\to p_i-1$, the cheapest way to reach $k_{i+1}$ along neighbour arcs costs $|p_i-1-k_{i+1}|$. Hence $T$ is feasible if and only if, for all cyclic sequences,

```math
\sum_{i=1}^m\bigl(2T+2j_w(p_i,k_i)-p_i-k_i-1+|p_i-1-k_{i+1}|\bigr)\ge0.
```

Solving for $T$ gives the formula. The value is at least $0$, and in fact at least $1$, because $T=0$ is infeasible for unsorted $w$. $\square$

## 2. Odd-even transposition sort

### 2.1 Model and statements

Let $n\ge1$. Round $r=1,2,3,\ldots$ executes all $s_q$ with $q\equiv r\pmod2$ and $1\le q\le n-1$. So round $1$ compares positions $(1,2),(3,4),\ldots$ and round $2$ compares $(2,3),(4,5),\ldots$. Let $R(w)$ be the least number of rounds after which $w$ is sorted, with $R(w)=0$ for sorted $w$. Write $[p\text{ odd}]$ for $1$ if $p$ is odd and $0$ otherwise.

**Theorem 4 (exact round count).** For every unsorted permutation $w$ of $1,\ldots,n$,

```math
R(w)=\max_{(p,k)\in\mathcal P(w)}\bigl[p+k-2j_w(p,k)+[p\text{ odd}]\bigr].
```

**Theorem 5 (inputs that need all $n$ rounds).** Let $n\ge1$ and let $w$ be a permutation of $1,\ldots,n$. Then $R(w)\le n$. Equality holds if and only if there is an even $m$ with $0<m<n$ such that the first $m$ positions of $w$ contain exactly the $m$ largest values.

**Corollary 6 (count).** The number of permutations of $1,\ldots,n$ needing exactly $n$ rounds is $n!-N(n)$, where for $n\ge1$

```math
N(n)=n!-\sum_{\substack{0<m<n\\m\text{ even}}}N(m)\,(n-m)!.
```

For $n=1,\ldots,12$ the counts are $0,0,2,4,32,88,992,3184,53408,184480,4569536,16298944$. All of them were also confirmed by enumerating every permutation. The accompanying program enumerates only $n\le8$ and obtains the rest from the recurrence.

**Example.** For $n=3$ only $m=2$ is possible. The two inputs are $231$ and $321$. For instance $231\to231\to213\to123$ uses three rounds, the first of which changes nothing.

**Proposition 7 (an order and its reverse).** Let $n\ge2$, let $o$ be any order and $\bar o$ its reverse. For every permutation $w$, $S(w,o)+S(w,\bar o)\ge R(w)$.

### 2.2 Proofs

**Theorem 4.** The reduction to threshold words in Section 1.2 applies to any sequence of comparators. Fix $k$ and define the events $(j,q)$ as there, for an unsorted word $w^{(k)}$.

*Every event occurs exactly once.* The reason given for sweeps has to be replaced, because a single round may leave an unsorted word unchanged. An unsorted word has a one at some position $q$ and a zero at $q+1$. Of any two consecutive rounds, one executes $s_q$. If the first round changes nothing, it did not execute $s_q$, so the second round executes $s_q$ on the same word and changes it. So any two consecutive rounds change an unsorted word. Each change moves some zero one place left and zeros never move right, so the word is sorted after finitely many rounds. The $j$-th zero has then moved from $p_j$ to $j$ one place at a time, passing through each of its events once.

*When events occur.* The argument for the predecessors in Section 1.2 looks only at the positions of the zeros when $s_q$ is executed. So $(j,q)$ again occurs at the first execution of $s_q$ after its existing predecessors $(j,q+1)$ and $(j-1,q-1)$. These use $s_{q\pm1}$, whose rounds have the opposite parity to those of $s_q$. If the last predecessor occurs in round $r$, then $(j,q)$ occurs in round $r+1$. So every step of a predecessor path that determines the time costs exactly $1$. An event without predecessors occurs in the first round that executes $s_q$, which is round $1$ if $q$ is odd and round $2$ if $q$ is even. For $q=p_j-1$ this is round $1+[p_j\text{ odd}]$.

*The last event.* As in Section 1.2, every event has a path to $(k,k)$, so $(k,k)$ occurs last. Going back from $(k,k)$, each time to a latest predecessor, leads to an event without predecessors. Such an event has the form $(j,p_j-1)$ with $p_j>j$. Every path from it to $(k,k)$ has $p_j+k-2j-1$ steps, so $(k,k)$ occurs in round

```math
1+[p_j\text{ odd}]+p_j+k-2j-1=p_j+k-2j+[p_j\text{ odd}]
```

for this $j$. For every other $j$ with $p_j>j$ the same expression is a lower bound for the round of $(k,k)$. Indeed $(j,p_j-1)$, with or without a predecessor, cannot occur before round $1+[p_j\text{ odd}]$, and each step of a path to $(k,k)$ adds at least $1$. Hence the word $w^{(k)}$ is sorted after exactly the maximum of these numbers over $p_j>j$. Maximizing over $k$ finishes the proof. $\square$

**Theorem 5.** Sorted $w$ has $R(w)=0<n$, and it satisfies no such condition: its first $m$ values are the smallest. Let $w$ be unsorted and take $(p,k)\in\mathcal P(w)$. Among the first $p$ entries, $p-j$ exceed $k$. Only $n-k$ values exceed $k$, so $p+k-j\le n$ and

```math
p+k-2j+[p\text{ odd}]\le n-j+1\le n.
```

Hence $R(w)\le n$. Equality needs $j=1$, $p-1=n-k$ and $p$ odd. Put $m=p-1=n-k$. Then $m$ is even and $0<m<n$. The only entry among the first $p$ with value at most $k$ is $w_p$ itself. So the first $m$ positions contain exactly the $n-k=m$ values greater than $k$.

Conversely, given such an $m$, put $k=n-m$ and $p=m+1$. Then $w_p\le k$, $j=1<p$ and $p$ is odd. The term equals $(m+1)+(n-m)-2+1=n$. $\square$

**Corollary 6.** Let $N(n)$ be the number of permutations with no even $m$ as in Theorem 5. Classify the others by the smallest such $m$. The first $m$ entries are an arrangement of the $m$ largest values. For even $m'<m$, the first $m'$ entries are the $m'$ largest overall if and only if they are the $m'$ largest within this block. So there are $N(m)$ choices for the block and $(n-m)!$ for the rest. $\square$

**Proposition 7.** The claim is trivial for sorted $w$. Otherwise reversing the order changes the sign of $\varphi$. Choose $(p,k)$ attaining the maximum in Theorem 4. Applying Theorem 1 to $o$ and $\bar o$ with this same pair and adding gives

```math
S(w,o)+S(w,\bar o)\ge p+k+1-2j\ge p+k-2j+[p\text{ odd}]=R(w).\qquad\square
```

## 3. Evidence and prior work

[Run the checks](README.md) for the exact finite ranges. The event argument in Section 2.2 explicitly allows an idle first round. The two models count different units of work. Neither formula estimates elapsed time on hardware.

For a broader algebraic perspective, see Colin Defant, [Permutons from Demazure Products](https://arxiv.org/abs/2505.15630), Theorem 1.4 on scaling limits. Here we count complete sweeps for a specified finite input. For related work on Coxeter groups, see Barkley, Defant, Hodges, Kravitz and Lee, [Bender–Knuth Billiards in Coxeter Groups](https://arxiv.org/abs/2401.17360).

He, Valentin, Yin and Yu study [routing on cycles](https://arxiv.org/abs/1404.1851). Their Lemma 9 gives a necessary condition for an extreme routing time on a cycle. Section 2 here uses a path and fixes which edges act in the first round.

AI contributed to the arguments, implementation and writing. This is a proof draft without independent human peer review or a claim of priority. [Corrections](../../CONTRIBUTING.md) · [License](../../LICENSE.md)
