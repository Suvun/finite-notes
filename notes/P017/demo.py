"""Direct simulation. No theorem formulas or verifier imports."""
def sweep(values, width, step, keep_tail=False):
    count = 0
    for start in range(0, len(values), step):
        end = start + width
        values[start:end] = sorted(values[start:end])
        count += 1
        if not keep_tail and end >= len(values):
            break
    return count


def compare(n, width, step, show=False):
    a = list(range(n, 0, -1))
    b = a.copy()
    target = sorted(a)
    passes = short = full = 0
    while a != target:
        short += sweep(a, width, step)
        full += sweep(b, width, step, True)
        passes += 1
        if a != b or passes > n:
            raise ValueError((n, width, step, passes))
        if show:
            print(step, passes, ''.join(map(str, a)))
    return passes, short, full


if __name__ == '__main__':
    print('n=6 k=3: stride pass array')
    for s in (1, 2):
        compare(6, 3, s, True)
    print('n=1000 k=20: stride passes stop_at_end keep_tail')
    cases = {}
    for s in range(1, 20):
        cases[s] = compare(1000, 20, s)
        print(s, *cases[s])
    best = min(cases, key=lambda s: cases[s][1])
    print('fewest windows (stop_at_end): stride', best)
    print('10 -> 13 reduction (stop_at_end): %.1f%%' %
          (100 * (1 - cases[13][1] / cases[10][1])))
