"""Checks of the statements in proof.md. Standard library only, fixed seed."""
from itertools import permutations
from math import factorial
import random


def require(ok, message):
    if not ok:
        raise ValueError(message)


def is_sorted(a):
    return all(x <= y for x, y in zip(a, a[1:]))


def compare(a, q):
    # Comparator s_q acts on the 1-based positions q and q+1.
    if a[q-1] > a[q]:
        a[q-1], a[q] = a[q], a[q-1]


def sweeps(w, order):
    order = tuple(order)
    require(len(w) >= 2 and all(type(q) is int for q in order)
            and sorted(order) == list(range(1, len(w))), "invalid sweep order")
    a, t = list(w), 0
    while not is_sorted(a):
        require(t < len(a)-1, "keys must be totally ordered")
        for q in order:
            compare(a, q)
        t += 1
    return t


def rounds(w):
    a, r = list(w), 0
    while not is_sorted(a):
        r += 1
        for q in range(2 - r % 2, len(a), 2):
            compare(a, q)
    return r


def potential(order):
    # phi[1..n-1], phi[1] = 0; index 0 is unused.
    place = {q: i for i, q in enumerate(order)}
    phi = [None, 0]
    for q in range(1, len(order)):
        phi.append(phi[q] + (1 if place[q] < place[q+1] else -1))
    return phi


def triples(w):
    # All (p, k, j) with w_p <= k < n, j = #{i <= p: w_i <= k} and j < p.
    n = len(w)
    for k in range(1, n):
        j = 0
        for p in range(1, n+1):
            if w[p-1] <= k:
                j += 1
                if j < p:
                    yield p, k, j


def formula(w, phi, sign=1):
    twice = [p+k+1-2*j + sign*(phi[p-1]-phi[k]) for p, k, j in triples(w)]
    require(all(v % 2 == 0 for v in twice), "parity")
    return max(twice, default=0) // 2


def round_formula(w, correction=True):
    return max((p+k-2*j + (p % 2 if correction else 0)
                for p, k, j in triples(w)), default=0)


def order_from(phi):
    # A linear extension: repeatedly take a comparator with no pending
    # neighbour that must come first.
    n, left, out = len(phi), set(range(1, len(phi))), []
    while left:
        for q in sorted(left):
            low = q-1 in left and phi[q] > phi[q-1]
            high = q+1 in left and phi[q+1] < phi[q]
            if not low and not high:
                break
        left.remove(q)
        out.append(q)
    require(len(out) == n-1, "linear extension")
    return tuple(out)


def solve(inputs):
    # Smallest feasible T, and an order read off from the relaxed potentials.
    n = len(inputs[0])
    for target in range(n):
        arcs = [(q, q+1, 1) for q in range(1, n-1)]
        arcs += [(q+1, q, 1) for q in range(1, n-1)]
        arcs += [(k, p-1, 2*target+2*j-p-k-1)
                 for w in inputs for p, k, j in triples(w)]
        d = [None] + [(q-1) % 2 for q in range(1, n)]
        for _ in range(n+1):
            changed = False
            for u, v, c in arcs:
                if d[u]+c < d[v]:
                    d[v], changed = d[u]+c, True
            if not changed:
                require(all(abs(x-y) == 1 for x, y in zip(d[1:], d[2:])), "unit steps")
                return target, order_from(d)
    raise ValueError("no feasible target below n")


def cycle_value(w):
    # Best cycle bound, by max-plus powers over 1..n-1 constraint arcs.
    n, low = len(w), -10**9
    a = [[low]*n for _ in range(n)]
    for p, k, j in triples(w):
        for v in range(1, n):
            a[k][v] = max(a[k][v], p+k+1-2*j-abs(p-1-v))
    best, power = 0, a
    for m in range(1, n):
        top = max(power[v][v] for v in range(1, n))
        if top > low//2:
            best = max(best, -((-top) // (2*m)))
        power = [[max(power[u][x]+a[x][v] for x in range(1, n)) if u and v else low
                  for v in range(n)] for u in range(n)]
    return best


def even_prefix(w, step=2):
    n = len(w)
    return any(min(w[:m]) == n-m+1 for m in range(step, n, step))


def section_one(rng):
    pairs = wrong_sign = wrong_forward = optimum = sets = 0
    for n in range(2, 7):
        forward = tuple(range(1, n))
        perms = list(permutations(range(1, n+1)))
        orders = list(permutations(forward))
        table = {}
        for o in orders:
            phi = potential(o)
            row = table[o] = {}
            for w in perms:
                s = row[w] = sweeps(w, o)
                pairs += 1
                require(s == formula(w, phi), "Theorem 1")
                wrong_sign += s != formula(w, phi, -1)
            require(row[perms[-1]] == max(row.values()), "descending input")
        for w in perms:
            fwd, bwd = table[forward][w], table[forward[::-1]][w]
            values = [table[o][w] for o in orders]
            require(max(values) == max(fwd, bwd), "Theorem 2")
            wrong_forward += max(values) > fwd
            target, o = solve([w])
            require(target == min(values) == table[o][w], "Theorem 3, one input")
            require(target == cycle_value(w), "cycle formula")
            optimum += 1
            r = rounds(w)
            require(is_sorted(w) or all(table[o][w]+table[o[::-1]][w] >= r
                                        for o in orders), "Proposition 7")
        for _ in range(100):
            group = rng.sample(perms, min(len(perms), rng.randint(2, 5)))
            target, o = solve(group)
            best = min(max(table[x][w] for w in group) for x in orders)
            require(target == best == max(table[o][w] for w in group), "Theorem 3, sets")
            sets += 1
    print(f"Sweep formula and two-bubble bound, n=2..6: {pairs} order-input pairs: OK")
    print("Descending input attains the maximum for all 153 orders, n=2..6: OK")
    print(f"Best order against all orders, n=2..6: {optimum} single inputs, {sets} sets: OK")
    count = 0
    for n in (8, 13, 21, 34):
        for i in range(100):
            o = rng.sample(range(1, n), n-1)
            w = rng.sample(range(1, n+1), n)
            if i % 2:  # repeated keys, relabelled stably
                w = [rng.randint(1, n//3) for _ in range(n)]
            rank = sorted(range(n), key=lambda x: (w[x], x))
            label = [rank.index(x)+1 for x in range(n)]
            s = sweeps(w, o)
            require(s == formula(label, potential(o)), "Theorem 1, random")
            require(s <= max(sweeps(w, range(1, n)), sweeps(w, range(n-1, 0, -1))),
                    "Theorem 2, random")
            count += 1
    print(f"Random inputs up to n=34, half with repeated keys: {count}: OK")
    return wrong_sign, wrong_forward


def section_two():
    none = [1]
    for n in range(1, 13):
        none.append(factorial(n) - sum(none[m]*factorial(n-m) for m in range(2, n, 2)))
    full = [factorial(n)-none[n] for n in range(13)]
    wrong_round = wrong_prefix = 0
    for n in range(1, 9):
        count = 0
        for w in permutations(range(1, n+1)):
            r = rounds(w)
            require(r == round_formula(w), "Theorem 4")
            require((r == n) == even_prefix(w), "Theorem 5")
            count += r == n
            wrong_round += r != round_formula(w, False)
            wrong_prefix += (r == n) != even_prefix(w, 1)
        require(count == full[n], "Corollary 6")
    print("Odd-even rounds, full-length criterion and count, all n=1..8: OK")
    print("Full-length counts n=1..12 (recurrence):", *full[1:])
    return wrong_round, wrong_prefix


if __name__ == "__main__":
    w = (4, 2, 3, 1)
    require((sweeps(w, (1, 2, 3)), sweeps(w, (3, 2, 1)), sweeps(w, (1, 3, 2)))
            == (3, 3, 2) and solve([w])[0] == 2, "worked example")
    print("4231: forward 3, backward 3, order 1,3,2 takes 2, optimum 2")
    rng = random.Random(1225)
    first = section_one(rng)
    second = section_two()
    require(all(first+second), "a false statement went undetected")
    print("False variants rejected, counterexamples found:")
    print("  potential with opposite sign:", first[0])
    print("  forward bubble alone is always worst:", first[1])
    print("  round formula without parity term:", second[0])
    print("  full-length criterion with odd m allowed:", second[1])
