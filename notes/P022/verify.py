"""Exact checks for the common-factor game. Values are certified by a pair of
explicit rational strategies, tested against the gcd payoff itself. The row
strategy comes from a bipartite matching and does not use the formula."""
from bisect import bisect_right
from fractions import Fraction as F
from math import gcd, isqrt

LIMIT = 20000


def sieve(limit):
    flag = bytearray([1])*(limit+1)
    flag[0:2] = b"\0\0"
    for i in range(2, isqrt(limit)+1):
        if flag[i]:
            flag[i*i::i] = bytes(len(range(i*i, limit+1, i)))
    return [i for i in range(limit+1) if flag[i]]


P = sieve(LIMIT+100)


def require(test, message):
    if not test:
        raise ValueError(message)


def pi(x):
    return bisect_right(P, x)


def terms(n, restricted):
    """The pairs (T_i, p_{k+i}), optionally only those with p^3 <= n^2.
    Indices i > k are skipped: there T_i <= k+1-i <= 0."""
    k = pi(isqrt(n))
    for i in range(1, min(k, pi(n)-k)+1):
        q = P[k+i-1]
        if restricted and q**3 > n*n:
            break
        yield k+1-i-pi(n//q), q


def in_gap(n):
    """Is p_k^2 <= n < p_k p_{k+1}? (Here p_k is the last prime <= sqrt n.)"""
    k = pi(isqrt(n))
    return k > 0 and n < P[k-1]*P[k]


def valid_n(n):
    require(type(n) is int and 2 <= n <= LIMIT, "expected an integer in 2..20000")


def D(n, restricted=False):
    valid_n(n)
    if n < 4:
        return 0
    return max([0, 2*in_gap(n)]+[t for t, _ in terms(n, restricted)])


def tau(n):
    valid_n(n)
    return pi(n)-pi(isqrt(n))+F(D(n), 2)


def row_cover(n):
    """Fractional cover of the primes: matching in the double cover of the
    graph on primes with p ~ q when p != q and pq <= n."""
    primes = P[:pi(n)]
    match = {}                       # right copy -> left copy

    def augment(p, seen):
        for q in primes:
            if p*q > n:
                return False
            if q != p and q not in seen:
                seen.add(q)
                if q not in match or augment(match[q], seen):
                    match[q] = p
                    return True
        return False

    dead = set()                     # copies reached by a failed search
    for p in reversed(primes):
        seen = set(dead)
        if not augment(p, seen):
            dead = seen
    twice = {}
    for q, p in match.items():       # each matched pair gives weight 1/2 to pq
        twice[p*q] = twice.get(p*q, 0)+1
    left = set(match.values())
    for p in primes:                 # each unmatched copy gives 1/2 to p
        free = (p not in match)+(p not in left)
        if free:
            twice[p] = twice.get(p, 0)+free
    return twice


def column_weights(n):
    """Twice the weights used in the lower bound of the note."""
    primes, d = P[:pi(n)], D(n)
    if d == 0:
        return {p: 2 for p in primes if p*p > n}
    if d == 2 and in_gap(n):
        return {p: 2 for p in primes if p >= P[pi(isqrt(n))-1]}
    q = next(q for t, q in terms(n, True) if t == d)
    return {p: 2 if p >= q else 1 for p in primes if p*q > n}


def feasible(n, weights):
    """No m <= n collects more than 1 (that is, 2 halves)."""
    load = [0]*(n+1)
    for p, w in weights.items():
        for m in range(p, n+1, p):
            load[m] += w
    return max(load) <= 2


def certified(n, full):
    """Exact 1/value. With full=True test every pure reply using gcd."""
    valid_n(n)
    y, w = row_cover(n), column_weights(n)
    require(sum(y.values()) == sum(w.values()), "totals differ")
    require(all(m <= n for m in y), "move out of range")
    if full:
        for j in range(2, n+1):
            require(sum(c for m, c in y.items() if gcd(m, j) > 1) >= 2, "row")
            require(sum(c for p, c in w.items() if gcd(p, j) > 1) <= 2, "col")
    else:
        for p in P[:pi(n)]:
            require(sum(y.get(m, 0) for m in range(p, n+1, p)) >= 2, "cover")
        require(feasible(n, w), "weights")
    return F(sum(y.values()), 2)


def first_failure(claim, start, stop):
    return next((n for n in range(start, stop+1) if not claim(n)), None)


def local_primes(low, high):
    small = sieve(isqrt(high))
    flag = bytearray([1])*(high-low+1)
    for p in small:
        first = max(p*p, (low+p-1)//p*p)
        flag[first-low::p] = bytes(len(range(first, high+1, p)))
    return [low+i for i, f in enumerate(flag) if f]


if __name__ == "__main__":
    for n in range(2, 251):
        require(certified(n, True) == tau(n), "small n")
    print("Game value from the gcd payoff, all n in 2..250: OK")
    for n in range(251, 2501):
        require(certified(n, False) == tau(n), "medium n")
    print("Exact cover/weight pairs, all n in 251..2500: OK")
    for n in (437, 2209, 11880, 11881):
        value = certified(n, n < 3000)
        base = pi(n)-pi(isqrt(n))
        require(value == tau(n), "selected n")
        print(f"n={n}: pi(n)-pi(sqrt n)={base}, 1/v={value}, correction={value-base}")

    bad = first_failure(lambda n: D(n) == D(n, True), 4, LIMIT)
    require(bad is None, "cube restriction")
    require((4*F(125506, 100000)/F(3, 2))**6 < 1406, "threshold")
    print(f"Cube restriction leaves D unchanged, 4 <= n <= {LIMIT}: OK")
    print("Explicit-estimate threshold is below 1406: OK")

    values = [D(n) for n in range(2, 8001)]
    print("D on 2..8000:", {d: values.count(d) for d in sorted(set(values))})
    fail = first_failure(lambda n: D(n) == 2*in_gap(n), 2, LIMIT)
    over = first_failure(lambda n: D(n) <= 2, 2, LIMIT)
    require((fail, over) == (437, 11881), "first failures")
    print(f"0/1 form first fails at {fail}; correction first exceeds 1 at {over}")

    # n = p^2: T_i = 1 + #primes in (n/q, p] - #primes in (p, q], q = p_{k+i}.
    p = 19444561
    near = local_primes(p-200000, p+200000)
    at = near.index(p)
    best, arg = max((1+at+1-bisect_right(near, p*p//q)-i, -q)
                    for i, q in enumerate(near[at+1:], 1)
                    if p*p//q >= near[0])
    q = -arg
    require(best == 205 and q**3 <= p**4, "large example")
    print(f"n={p}^2: q={q} gives D >= {best}, correction >= {F(best, 2)}")

    # Controls: false statements must be rejected.
    require(certified(2209, False) != pi(2209)-pi(47)+F(1, 2), "control 1")
    require(first_failure(lambda n: D(n) == 2*in_gap(n), 2, 11880), "control 2")
    broken = column_weights(437)
    broken[min(broken)] = 2
    require(not feasible(437, broken), "control 3")
    print("Rejected: correction 1/2 at 2209; 0/1 form up to 11880; "
          "an overweight column strategy at 437")
