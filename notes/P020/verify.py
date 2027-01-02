"""Check the statements of proof.md on small cases, straight from the definition.

Weights are updated sample by sample; the queue structure used in the proof is
tested, never assumed. Rational arithmetic where possible, else 50-digit decimals.
"""
from decimal import Decimal as Dec, getcontext
from fractions import Fraction as Q
from math import prod
import random

getcontext().prec = 50
LN2 = Dec(2).ln()
TINY = Dec(10) ** -35
CAP = Dec(10) ** 12


def require(test, message):
    if not test:
        raise ValueError(message)


def dec(q):
    return Dec(q.numerator) / Dec(q.denominator)


def logsum(xs):
    top = max(xs)
    return top + sum((x - top).exp() for x in xs).ln()


def boost(errors, nu, weights, rounds, choose):
    """Yield (theta_T, A_T, chosen set, log-weights before the round)."""
    m, nu = len(weights), dec(nu)
    logw = [dec(w).ln() for w in weights]
    score, total = [Dec(0)] * m, Dec(0)
    for _ in range(rounds):
        options = []
        for bad in errors:
            miss = logsum([logw[i] for i in bad])
            hit = logsum([logw[i] for i in range(m) if i not in bad])
            if hit - miss > TINY:                       # 0 < error < 1/2
                options.append((hit - miss, bad))       # (ln R, error set)
        if not options:
            return
        log_ratio, bad = choose(options)
        alpha = nu * log_ratio / 2
        before = tuple(logw)
        total += alpha
        for i in range(m):
            step = -alpha if i in bad else alpha
            score[i] += step
            logw[i] -= step
        yield min(score) / total, total, bad, before
        if total > CAP:
            return


def best(options):
    return max(options, key=lambda o: o[0])


def identity():
    """F * exp((2/nu-1) alpha) = (R + R^(2-nu))/(R+1), exactly.

    With nu = p/q and R = s^(2q), every power involved is a power of s.
    """
    count = 0
    for q in range(1, 6):
        for p in range(1, 4 * q + 1):
            for s in (Q(11, 10), Q(3, 2), Q(2), Q(7, 3), Q(5)):
                R = s ** (2 * q)
                e = 1 / (1 + R)
                F = (1 - e) * s ** -p + e * s ** p
                G = (R + s ** (4 * q - 2 * p)) / (R + 1)
                require(F * s ** (2 * q - p) == G, "identity")
                require(p >= 2 * q or G > 1, "G > 1 for nu < 2")
                require(p < q or Q(1, 2) < G < 2, "1/2 < G < 2 for nu >= 1")
                require(p < 2 * q or F >= 1, "F >= 1 for nu >= 2")
                count += 1
    return count


def random_data(rng):
    grid = [Q(1, 5), Q(3, 4), Q(1), Q(11, 10), Q(4, 3), Q(3, 2), Q(7, 4),
            Q(19, 10), Q(2), Q(5, 2), Q(4)]
    pairs = capped = two_sided = lowered = 0
    for trial in range(330):
        nu = grid[trial % len(grid)]
        m = rng.randint(2, 7)
        errors = [frozenset(rng.sample(range(m), rng.randint(1, m - 1)))
                  for _ in range(rng.randint(2, 10))]
        weights = [Q(rng.randint(1, 9)) for _ in range(m)]
        smallest = dec(min(weights) / sum(weights))
        choose = best if trial % 2 else rng.choice
        cap = 2 / dec(nu) - 1
        for T, (theta, A, _, _) in enumerate(
                boost(errors, nu, weights, 12, choose), 1):
            pairs += 1
            if nu < 2:
                require(theta < cap, "cap")
                capped += 1
                lowered += theta >= cap - Dec("0.01")
            else:
                require(theta <= TINY, "nonpositive margin")
            if nu >= 1:
                width = (T * LN2 - smallest.ln()) / A
                require(abs(theta - cap) <= width, "two-sided bound")
                two_sided += 1
    require(lowered > 0, "negative control: smaller cap")
    return pairs, capped, two_sided, lowered


def doubled_step(rng):
    """nu = 2 in exact rationals: mean loss is 1 and theta <= 0."""
    count = 0
    for _ in range(150):
        m = rng.randint(3, 6)
        w = [Q(1)] * m
        up, down = [Q(1)] * m, [Q(1)] * m      # exp(score) = up/down
        for _ in range(7):
            options = []
            for size in range(1, m):
                bad = rng.sample(range(m), size)
                miss = sum(w[i] for i in bad)
                if 2 * miss < sum(w):
                    options.append((bad, (sum(w) - miss) / miss))
            if not options:
                break
            bad, R = rng.choice(options)       # alpha = ln R
            for i in range(m):
                if i in bad:
                    down[i] *= R
                    w[i] *= R
                else:
                    up[i] *= R
                    w[i] /= R
            require(sum(d / u for u, d in zip(up, down)) == m, "loss is 1")
            require(any(u <= d for u, d in zip(up, down)), "theta <= 0")
            count += 1
    return count


def family(m, nu, weights, rounds):
    singles = [frozenset([j]) for j in range(m)]
    return list(boost(singles, nu, weights, rounds, best))


def structure(m, nu, run):
    """For nu >= 1: queue order, gap recurrence and critical potential."""
    n, v, xs, shift, offset = m - 1, dec(nu), [], Dec(0), None
    # Undo the common factor so that unchosen log-weights stay fixed.
    previous_total = Dec(0)
    for _, total, bad, before in run[:40]:
        if before[min(bad)] + previous_total > 10 ** 9:
            break
        xs.append(before[min(bad)] + previous_total)
        previous_total = total
    chosen = [min(r[2]) for r in run[:len(xs)]]
    require(all(chosen[t] == chosen[t - m] for t in range(m, len(xs))), "queue")
    d = [b - a for a, b in zip(xs, xs[1:])]
    require(all(g >= -TINY for g in d), "gaps")
    checks = 0
    for t in range(len(d) - n):
        eps = logsum([xs[t + i] for i in range(1, m)]) - xs[t + n]
        near = d[t + n - 1] < 80              # else eps is lost in rounding
        require((eps > 0 or not near) and eps <= Dec(n).ln() + TINY, "eps")
        rhs = (v - 1) * sum(d[t:t + n]) + v * eps
        require(abs(d[t + n] - rhs) < Dec(10) ** -25, "gap recurrence")
        if nu == Q(m, m - 1):
            P = [sum((i + 1) * d[u + i] for i in range(n)) for u in (t, t + 1)]
            require(abs(P[1] - P[0] - m * eps) < Dec(10) ** -25, "potential")
        checks += 1
    return checks


def limits(rng):
    worst = {"below": Dec(0), "critical": Dec(0), "above": Dec(0)}
    runs = recurrences = refuted = 0
    for m in (3, 4, 6):
        critical = Q(m, m - 1)
        for nu in (Q(1, 2), Q(1), critical - Q(1, 10), critical,
                   critical + Q(1, 5), Q(9, 5), Q(2), Q(3)):
            starts = ([Q(1)] * m, [Q(rng.randint(1, 50)) for _ in range(m)])
            for weights in starts:
                run = family(m, nu, weights, 200)
                theta = run[-1][0]
                target = min(1 - Dec(2) / m, 2 / dec(nu) - 1)
                kind = ("critical" if nu == critical else
                        "below" if nu < critical else "above")
                gap = abs(theta - target)
                worst[kind] = max(worst[kind], gap)
                refuted += kind == "above" and abs(theta - 1 + Dec(2) / m) > .01
                if nu >= 1:
                    recurrences += structure(m, nu, run)
                runs += 1
    require(worst["below"] < Dec("0.02"), "limit below critical")
    require(worst["critical"] < Dec("0.01"), "limit at critical")
    require(worst["above"] < Dec("1e-6"), "limit above critical")
    require(refuted > 0, "negative control: limit 1-2/m")
    return runs, recurrences, worst, refuted


if __name__ == "__main__":
    import sys
    if len(sys.argv) != 1:
        sys.exit("Usage: python3 verify.py")
    rng = random.Random(1)
    print(f"One-round identity and bounds, exact: {identity()} cases")
    pairs, capped, two, lowered = random_data(rng)
    print(f"Random data: {pairs} (data, T) pairs, cap checked {capped}, "
          f"two-sided bound checked {two}, violations 0")
    print(f"nu = 2, exact: loss 1 and margin <= 0 in {doubled_step(rng)} rounds")
    for nu in (Q(1), Q(3, 2)):
        run = family(4, nu, [Q(1)] * 4, 32)
        row = [f"T={T}: {run[min(T, len(run)) - 1][0]:.4f}"
               for T in (1, 2, 3, 4, 8, 16, 32)]
        print(f"m = 4, nu = {nu}: " + ", ".join(row))
    runs, rec, worst, refuted = limits(rng)
    print(f"Limit formula: {runs} runs, largest deviation "
          + ", ".join(f"{k} {v:.1e}" for k, v in worst.items()))
    print(f"Queue order and gap recurrence: {rec} steps")
    print(f"Wrong claim 'cap 2/nu - 1 - 0.01' refuted by {lowered} pairs")
    print(f"Wrong claim 'limit is always 1 - 2/m' refuted by {refuted} runs")
