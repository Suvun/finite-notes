"""Exact finite checks of the two-direction bounds, directly from the definitions."""
from array import array
from fractions import Fraction as Q
from itertools import permutations
from random import Random


def require(ok, message):
    if not ok:
        raise ValueError(message)


def length(seq):
    return sum(abs(a-b) for a, b in zip(seq, seq[1:]))


def inverse(seq):
    out = [0]*len(seq)
    for i, v in enumerate(seq, 1):
        out[v-1] = i
    return tuple(out)


def family(n, reflected=True):
    # Orders p = inverse of sigma, as listed in Theorem 1.
    m, found = n//2, set()
    for t in range(1, m+1):
        start = [*range(2*t-1, 0, -2)]
        if n % 2 == 0:
            found.add((*start, *range(2*t+1, n, 2), *range(n, 1, -2)))
        else:
            found.add((*start, *range(2*t+1, n-1, 2), n, *range(n-1, 1, -2)))
    for j in range(m):
        if n % 2 == 0:
            found.add((*range(n-1, 0, -2), *range(2, 2*j+1, 2), *range(n, 2*j+1, -2)))
        else:
            found.add((*range(n-1, 1, -2), 1, *range(3, 2*j+2, 2), *range(n, 2*j+2, -2)))
    if reflected:
        found |= {tuple(n+1-v for v in p) for p in found}
    return found


def bound_a(n):
    return n*n - 3*n + 3


def bound_b(n):
    return (n-2)*(n-3)//2


def weighted(n, lam):
    if lam <= 2:
        return lam*Q(n*(n-1), 2) - (2*n-3)
    return lam*(n*n//2 - 1) - (3*n - 5 - n % 2)


def steps_of_proof(p):
    # Loss identity and the lower bounds of Sections 2, 3, 4 and 6.
    n, m = len(p), len(p)//2
    t1, t2 = p.index(1)+1, p.index(n)+1
    if t1 > t2:
        return None

    def pairs(points):
        s = set(points)
        return sum(v+1 in s for v in s)

    def end(t):
        return m+1-t if t <= m else t-1-m

    step = [abs(a-b) for a, b in zip(p, p[1:])]     # step[c-1] is c -> c+1
    a_sum = sum(pairs(p[:c]) for c in range(1, m+1))
    a_sum += sum(pairs(p[c:]) for c in range(m+1, n))
    loss = end(t1) + end(t2) + 2*a_sum
    require(length(inverse(p)) == n*n//2 - loss, "loss identity")
    kappa = sum(step[c-1] == 1 for c in range(1, n) if c < m or c >= m+2)
    delta = int(m+2 <= n and step[m] == 1)
    outside = int(delta and not t1 <= m+1 < t2)
    require(a_sum >= kappa, "unit steps")
    if n % 2 == 0:
        require(pairs(p[:m]) == pairs(p[m:])+1-(t1 <= m)-(t2 <= m), "middle cut")
    case, extra = ("M", 1) if t1 <= m < t2 else \
        ("L", 4*(m+1-t2)) if t2 <= m else ("H", 4*(t1-m-1))
    v = 2*loss + sum(step)
    require(v >= 3*n-4+extra+4*a_sum-kappa-outside, "case bound")
    require(v >= 3*n-3-n % 2, "first target")
    require(sum(step) >= 2*n-3-kappa-delta, "walk length")
    require(v+sum(step) >= 5*n-6-n % 2, "second target")
    return case


def exhaustive(n):
    table, equal, proof = {}, set(), 0
    for p in permutations(range(1, n+1)):
        pair = length(inverse(p)), length(p)
        table[pair] = table.get(pair, 0) + 1
        if 2*pair[0]-pair[1] == bound_a(n):
            equal.add(p)
        if n <= 7:
            proof += steps_of_proof(p) is not None
    require(max(2*a-b for a, b in table) == bound_a(n), "Theorem 1")
    require(equal == family(n) and len(equal) == 2*(n-1), "equality set")
    require(max(a-b for a, b in table) == bound_b(n), "Theorem 2")
    count = sum(c for (a, b), c in table.items() if a-b == bound_b(n))
    require(count == {2: 2, 3: 6}.get(n, 4), "number of maximizers")
    for k in range(20, 121):
        lam = Q(k, 20)
        require(max(lam*a-b for a, b in table) == weighted(n, lam), "Corollary 3")
    for d in range(n*(n-1)//2, n*n//2):
        require(min(b for a, b in table if a == d) == 2*d-bound_a(n), "frontier")
    return table, count, proof


def subset_dp(n, weight):
    """Maximum of weight*D(sigma)-D(inverse) and its count, over visited sets."""
    full, low = 1 << n, -10**6
    best, ways = array("i", [low])*(full*n), array("i", [0])*(full*n)
    for v in range(n):
        best[(1 << v)*n+v], ways[(1 << v)*n+v] = 0, 1
    for s in range(1, full-1):
        cut = bin((s ^ (s >> 1)) & (full//2-1)).count("1")
        for u in range(n):
            w = ways[s*n+u]
            if not w:
                continue
            base = best[s*n+u] + weight*cut
            for v in range(n):
                if not s >> v & 1:
                    at, x = (s | 1 << v)*n+v, base-abs(u-v)
                    if x > best[at]:
                        best[at], ways[at] = x, w
                    elif x == best[at]:
                        ways[at] += w
    last = [(best[(full-1)*n+v], ways[(full-1)*n+v]) for v in range(n)]
    top = max(x for x, _ in last)
    return top, sum(w for x, w in last if x == top)


def xi(x, y):
    n = len(x)
    require(n >= 2 and len(y) == n, "two equal-length columns of size >= 2 required")
    for col in (x, y):
        require(all(type(z) is int or (type(z) is float and float("-inf") < z < float("inf"))
                    for z in col), "finite integers or floats required")
        require(len(set(col)) == n, "ties are outside the formula")
    order = sorted(range(n), key=x.__getitem__)
    rank = [sum(z <= y[i] for z in y) for i in order]
    return 1 - Q(3*length(rank), n*n-1)


def rejects(test):
    require(not test, "a false statement was accepted")


if __name__ == "__main__":
    tables, checked = {}, 0
    for n in range(2, 10):
        tables[n], count, proof = exhaustive(n)
        checked += proof
        print(f"n={n}: max 2D-D'={bound_a(n)} (attained {2*(n-1)}), "
              f"max D-D'={bound_b(n)} (attained {count})")
    print("Weighted maxima for 101 weights in [1,6] and the frontier, n=2..9: OK")
    print(f"Loss identity and proof inequalities, n=2..7, {checked} orders: OK")

    for n in range(10, 14):
        a, b = subset_dp(n, 2), subset_dp(n, 1)
        require(a == (bound_a(n), 2*(n-1)) and b == (bound_b(n), 4), "subset DP")
        print(f"n={n}: subset DP gives {a} and {b}")

    for n in range(2, 121):
        members = family(n)
        require(len(members) == 2*(n-1), "family size")
        values = set()
        for p in members:
            require(sorted(p) == list(range(1, n+1)), "not a permutation")
            d = length(inverse(p))
            require(2*d-length(p) == bound_a(n), "family value")
            values.add(d)
        require(values == set(range(n*(n-1)//2, n*n//2)), "values of D")
    print("Equality families, n=2..120: OK")

    x, y = (1, 2, 3, 4, 5, 6), (1, 6, 2, 5, 3, 4)
    require((xi(x, y), xi(y, x)) == (Q(-2, 7), Q(8, 35)), "example")
    print(f"Example n=6: xi(X->Y)={xi(x, y)}, xi(Y->X)={xi(y, x)}, gap={xi(y, x)-xi(x, y)}")
    rng = Random(20261225)
    for _ in range(2000):
        n = rng.randint(2, 30)
        x, y = rng.sample(range(-999, 999), n), rng.sample(range(-999, 999), n)
        f, g, size = xi(x, y), xi(y, x), n*n-1
        require(abs(f-g) <= Q(3*(n-2)*(n-3), 2*size), "xi gap")
        for one, two in ((f, g), (g, f)):
            require(two-2*one <= Q((n-2)*(2*n-5), size), "xi slope bound")
    print("Data-level inequalities, 2000 random samples: OK")

    for n in range(4, 10):
        pairs = tables[n]
        rejects(all(2*a-b <= bound_a(n)-1 for a, b in pairs))
        rejects(all(a-b <= bound_b(n)-1 for a, b in pairs))
        # The slope-two line does not persist below D = n(n-1)/2.
        d = n*(n-1)//2 - 1
        rejects(min(b for a, b in pairs if a == d) == 2*d-bound_a(n))
        # The first weighted formula fails just above weight two.
        lam = Q(21, 10)
        rejects(max(lam*a-b for a, b in pairs) == lam*Q(n*(n-1), 2)-(2*n-3))
        rejects(len(family(n, reflected=False)) == 2*(n-1))
    print("Five false variants rejected for each n=4..9: OK")
