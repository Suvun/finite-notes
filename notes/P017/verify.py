"""Finite checks for worst-case pass counts of overlapping window sorting."""
from fractions import Fraction as Q
from itertools import permutations
import random


def require(ok, message):
    if not ok:
        raise ValueError(message)


def split(k, s):
    return divmod(k-s, s)


def capacity(t, k, s):
    """N(t), directly from the definition with the maximum over u."""
    c, r = split(k, s)
    return k + (c+1)*s*t - max(u*(s-r) - s*(u*r//s) for u in range(t+1))


def predicted(n, k, s, bound=capacity):
    t = 0
    while bound(t, k, s) < n:
        t += 1
    return t + 1


def speed(k, s):
    c, r = split(k, s)
    return c*s + min(s, 2*r)


def passes(a, k, s):
    """Literal simulation on a list."""
    a, goal, count = list(a), sorted(a), 0
    while a != goal:
        for i in range(0, len(a), s):
            a[i:i+k] = sorted(a[i:i+k])
        count += 1
    return count


def bit_pass(x, windows):
    """One pass on a 0-1 word. Bit p is position p, so ones move to high bits."""
    for mask, ones_at_end in windows:
        x = (x & ~mask) | ones_at_end[bin(x & mask).count("1")]
    return x


def exhaustive_binary(n, k, s):
    """Largest pass count over all 2^n words, and over the words 1^a 0^b."""
    windows = []
    for i in range(0, n, s):
        e = min(i+k, n)
        table = [((1 << p)-1) << (e-p) for p in range(e-i+1)]
        windows.append((((1 << (e-i))-1) << i, table))
    depth = {((1 << p)-1) << (n-p): 0 for p in range(n+1)}
    for x in range(1 << n):
        path = []
        while x not in depth:
            path.append(x)
            x = bit_pass(x, windows)
        d = depth[x]
        for y in reversed(path):
            d += 1
            depth[y] = d
    return max(depth.values()), max(depth[(1 << a)-1] for a in range(n+1))


def recurrence_ok(word, k, s):
    """Equations (1), (2), (3) of the proof on a word padded with ones."""
    n = len(word)
    o = k-s
    c, r = split(k, s)

    def prefix(a, p):
        return a[:p].count(0)
    before = list(word)
    for round_number in range(3):
        after = before[:]
        for i in range(0, n, s):
            after[i:i+k] = sorted(after[i:i+k])
        for j in range(n//s + 2):
            z = prefix(after, j*s)
            if z != min(j*s, prefix(before, j*s+o)):
                return False
            nxt = prefix(after, (j+1)*s)
            if any(prefix(after, j*s+x) != min(nxt, z+x) for x in range(s+1)):
                return False
            if round_number and z != min(j*s, prefix(before, (j+c+1)*s),
                                         prefix(before, (j+c)*s)+r):
                return False
        before = after
    return True


if __name__ == "__main__":
    # The hand example.
    require(passes([6, 5, 4, 3, 2, 1], 3, 2) == 3, "hand example, stride 2")
    require(passes([6, 5, 4, 3, 2, 1], 3, 1) == 3, "hand example, stride 1")
    values = [capacity(t, 4, 3) for t in range(10)]
    require(values == [4, 5, 6, 9, 11, 12, 15, 17, 18, 21], "N for (4,3)")
    print("Hand example and N(t) for k=4, s=3: OK")

    # Theorems 1 and 2 on every 0-1 input, hence for all inputs of these sizes.
    results = {}
    for n in range(2, 14):
        for k in range(2, n+2):
            for s in range(1, k):
                worst, block = exhaustive_binary(n, k, s)
                require(worst == block == predicted(n, k, s), (n, k, s))
                results[n, k, s] = worst
    print(f"All 0-1 inputs, n<=13: {len(results)} triples")

    # The same directly on permutations, without the 0-1 reduction.
    count = 0
    for n in range(2, 8):
        for k in range(2, n+2):
            for s in range(1, k):
                worst = max(passes(p, k, s) for p in permutations(range(n)))
                require(worst == predicted(n, k, s), (n, k, s))
                require(worst == passes(range(n, 0, -1), k, s), (n, k, s))
                count += 1
    print(f"All permutations, n<=7: {count} triples")

    # Decreasing arrays at larger sizes; random inputs never exceed them.
    count = 0
    for k in range(2, 17):
        for s in range(1, k):
            for n in (*range(2, 50), 97, 100):
                require(passes(range(n, 0, -1), k, s) == predicted(n, k, s),
                        (n, k, s))
                count += 1
    rng = random.Random(2026)
    for _ in range(600):
        k = rng.randrange(2, 41)
        s = rng.randrange(1, k)
        n = rng.randrange(2, 201)
        a = [rng.randrange(n) for _ in range(n)]
        require(passes(a, k, s) <= predicted(n, k, s), "random input too slow")
        require(passes(range(n, 0, -1), k, s) == predicted(n, k, s), (n, k, s))
    print(f"Decreasing arrays: {count} triples, plus 600 random triples")

    # The recurrence that carries the proof.
    count = 0
    for n in range(2, 9):
        for k in range(2, n+2):
            for s in range(1, k):
                for x in range(1 << n):
                    word = [x >> p & 1 for p in range(n)]
                    require(recurrence_ok(word, k, s), (word, k, s))
                    count += 1
    print(f"One-pass recurrence: {count} (word,k,s) cases")

    # Theorem 3: both closed forms and the exact period increment sV.
    count = 0
    for k in range(2, 31):
        for s in range(1, k):
            c, r = split(k, s)
            o = k-s
            for t in range(1, 60):
                value = capacity(t, k, s)
                if 2*r >= s:
                    require(value == o+r+(c+1)*s*t, "first regime")
                else:
                    g = [u*(s-r)-s*(u*r//s) for u in (t-1, t)]
                    require(value == k+(c+1)*s*t-max(g), "second regime")
                count += 1
            require(capacity(1+s, k, s)-capacity(1, k, s) == s*speed(k, s),
                    "speed")
            if 2*r >= s:
                for n in range(k+1, k+200):
                    require(predicted(n, k, s) == 1 - (-(n-o-r)//((c+1)*s)),
                            "ceiling formula")
    print(f"Two regimes: {count} values of N(t)")

    # Corollaries 4 and 5 in exact integers.
    equal = []
    for k in range(2, 301):
        for s in range(1, k):
            v = speed(k, s)
            require(v >= k-s and (v == k-s) == (k % s == 0), "corollary 4")
            require(9*s*v <= 4*k*k, "corollary 5")
            require((9*s*v == 4*k*k) == (3*s == 2*k), "equality case")
            if 9*s*v == 4*k*k:
                equal.append(k)
    require(equal == list(range(3, 301, 3)), "multiples of three")
    print(f"Stride bound: k<=300, equality for {len(equal)} values of k")
    print("Constant k^2/(sV) for k=60: s=40 gives",
          Q(3600, 40*speed(60, 40)), "and s=30 gives",
          Q(3600, 30*speed(60, 30)))

    print("n=1000, k=20: stride, passes, windows, rough count n/(k-s)")
    simulated = {}
    for s in (10, 13, 15, 18, 19):
        t = passes(range(1000, 0, -1), 20, s)
        require(t == predicted(1000, 20, s), "table")
        per_pass = 1 - (-(1000-20)//s)
        simulated[s] = t*per_pass
        print(f"  {s} {t} {t*per_pass} {-(-1000//(20-s))}")

    # Wrong pass counts must be rejected by the exhaustive 0-1 data.
    def only_last(t, k, s):
        c, r = split(k, s)
        return k + (c+1)*s*t - (t*(s-r) - s*(t*r//s))

    def off_by_one(t, k, s):
        return capacity(t, k, s) + (t > 0)

    wrong = {
        "ceil(n/(k-s))": lambda n, k, s: -(-n//(k-s)),
        "u=t only": lambda n, k, s: predicted(n, k, s, only_last),
        "N(t)+1": lambda n, k, s: predicted(n, k, s, off_by_one),
    }
    for name, rule in wrong.items():
        bad = sum(rule(*key) != value for key, value in results.items())
        require(bad > 0, "control not rejected: " + name)
        print(f"Wrong rule {name}: rejected by {bad} of {len(results)} triples")
    # This one is rejected by the simulated window totals of the table.
    require(simulated[13] < simulated[10], "half window control")
    print("Wrong rule 'half window is best': rejected at n=1000, k=20,",
          f"{simulated[13]} < {simulated[10]}")
