"""P001. Check the multiplicity claim for the Wang–Zhang map. MIT, Suvun."""
import argparse
import sys


def check(condition, *context):
    """Unlike assert, this is not disabled by python -O."""
    if not condition:
        print("COUNTEREXAMPLE / FAILURE:", *context)
        sys.exit(1)


# ---------------------------------------------------------------- partitions

def odd_partitions(n, largest=None):
    """All partitions of n into odd parts, as dicts."""
    if n == 0:
        yield {}
        return
    top = n if largest is None else min(n, largest)
    if top % 2 == 0:
        top -= 1
    for part in range(top, 0, -2):
        for mult in range(1, n // part + 1):
            for rest in odd_partitions(n - part * mult, part - 2):
                lam = {part: mult}
                lam.update(rest)
                yield lam


def from_changes(lam, changes):
    """Apply (part, +1/-1) changes and drop parts of multiplicity zero."""
    new = dict(lam)
    for part, d in changes:
        new[part] = new.get(part, 0) + d
    check(all(v >= 0 for v in new.values()), "negative multiplicity", lam)
    return {p: v for p, v in new.items() if v}


# ---------------------------------------------------------------- the map phi

def blocks_from_top(lam):
    """Group from the largest part: t is joined by t-2 whenever t-2 occurs.
    Return the list of largest parts of the blocks."""
    heads, absorbed = [], None
    for t in sorted(lam, reverse=True):
        if t == absorbed:
            absorbed = None
        else:
            heads.append(t)
            absorbed = t - 2
    return heads


def b_o(lam):
    """Block odd index: a block consisting of 1's only weighs 1, others 2."""
    return sum(1 if t == 1 else 2 for t in blocks_from_top(lam))


def tau(lam):
    """In every block turn one largest part t into t-2 (a part 1 disappears)."""
    changes = []
    for t in blocks_from_top(lam):
        changes.append((t, -1))
        if t > 1:
            changes.append((t - 2, +1))
    return from_changes(lam, changes)


def phi(lam):
    """pi_i = number of terms >= i in b_o(lam), b_o(tau(lam)), ..."""
    seq = []
    while lam:
        seq.append(b_o(lam))
        lam = tau(lam)
    return tuple(sum(1 for x in seq if x >= i)
                 for i in range(1, max(seq, default=0) + 1))


def word_of(pi):
    return tuple(a - b for a, b in zip(pi, pi[1:] + (0,)))


def lecture_hall_length(pi):
    """Definition: least L >= k such that pi, padded with zeros to length L,
    satisfies pi_1/L >= pi_2/(L-1) >= ... >= pi_L/1."""
    L = len(pi)
    while True:
        v = pi + (0,) * (L - len(pi))
        if all(v[i] * (L - i - 1) >= v[i + 1] * (L - i) for i in range(L - 1)):
            return L
        L += 1


def level(pi):
    """N = max_i (ceil(pi_i/m_i) + i - 1)."""
    return max(-(-p // m) + i for i, (p, m) in enumerate(zip(pi, word_of(pi))))


def r_of(pi):
    """r_pi from its definition: locate the lecture hall position j, then take
    the least positive residue of pi_j modulo m_j."""
    m, N = word_of(pi), level(pi)
    reach = [i for i in range(len(pi)) if -(-pi[i] // m[i]) + i == N]
    r = {i: pi[i] - (N - i - 1) * m[i] for i in reach}
    best = max(r.values())
    j = min(i for i in reach if r[i] == best)
    return pi[j] % m[j] or m[j]


def T(pi, j, M):
    """T_j(M) = pi_j - (M - j) m_j, with j starting from 1."""
    return pi[j - 1] - (M - j) * word_of(pi)[j - 1]


def R(pi, M):
    return max([0] + [T(pi, j, M) for j in range(1, len(pi) + 1)])


# ---------------------------------------------------------------------- checks

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("limit", type=int, nargs="?", default=40,
                        help="maximum total, inclusive (1 to 40)")
    n = parser.parse_args().limit
    if not 1 <= n <= 40:
        parser.error("limit must be in 1..40")
    for lam, target, length, residue in [
        ({5: 2, 1: 3}, (7, 4, 2), 3, 2),
        ({9: 3, 7: 1, 3: 2, 1: 4}, (19, 15, 8, 2), 5, 3),
    ]:
        pi = phi(lam)
        check(pi == target and lecture_hall_length(pi) == length
              and r_of(pi) == residue, "example", lam, pi)
        print(f"pi={pi}, N={length}, r={residue}")
    total = 0
    for weight in range(1, n + 1):
        for lam in odd_partitions(weight):
            pi = phi(lam)
            check(sum(pi) == weight and min(word_of(pi)) > 0, "image", lam, pi)
            N = lecture_hall_length(pi)
            check(N == level(pi) and max(lam) == 2*N-1, "length", lam, pi)
            check(lam[max(lam)] == r_of(pi) == R(pi, N), "residue", lam, pi)
            total += 1
    check(total > 0, "empty enumeration")
    print(f"weight 1..{n}: {total} nonempty odd partitions checked")
    check(phi({3: 1}) == (2, 1) and R((2, 1), 1) == 2, "control")
    print("control: (3) maps to (2, 1), R(1)=2 but there are no ones")


if __name__ == "__main__":
    main()
