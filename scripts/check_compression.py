"""Exact finite checks of the compression lemma (Lemma 5.1) in paper/rota_rectangular.tex.

Run with Python 3.10 or later. Only the standard library is needed. The
fixtures exercise the formulas over small integer profiles. They cannot
establish the general theorem.
"""

from fractions import Fraction
from itertools import product


def check(rank, labels):
    """Use the uniform matroid of given rank on labels, allowing parallel copies."""
    size = len(labels)
    masks = range(1 << size)
    universe = (1 << size) - 1
    bits = tuple(1 << i for i in range(size))
    ranks = tuple(min(rank, len({labels[i] for i, bit in enumerate(bits) if mask & bit}))
                  for mask in masks)
    closure = tuple(sum(bit for bit in bits if ranks[mask | bit] == ranks[mask])
                    for mask in masks)
    maximum = 4

    def thresholds(values):
        # At integer profiles and scales, the strict threshold at b is b+1.
        return tuple(sum(bit for bit, value in zip(bits, values) if value >= t)
                     for t in range(maximum + 1)) + (0,)

    profiles = []
    for values in product(range(maximum + 1), repeat=size):
        sets = thresholds(values)
        if all(closure[v] == v for v in sets):
            profiles.append((values, sets))

    simultaneous = reused = checked = 0
    for (x, xs), (c, cs) in product(profiles, repeat=2):
        # Integrals over (u-1,u] have a constant integrand for each integer u.
        distance = sum(ranks[a] + ranks[b] - 2 * ranks[a & b]
                       for a, b in zip(xs[1:], cs[1:]))
        retained = {}
        for s in range(1, maximum + 1):
            checked += 1
            values = tuple(max(0, xi - s, min(ci, xi + s)) for xi, ci in zip(x, c))
            zs = tuple(closure[v] for v in thresholds(values))
            for b in range(1, maximum + 1):
                lower = xs[min(b + s, maximum + 1)]
                upper = xs[min(b + s + 1, maximum + 1)]
                extra = cs[b] & xs[max(0, b - s)]
                strict = cs[b + 1] & xs[max(0, b - s + 1)]
                assert closure[lower | extra] == zs[b]
                assert closure[upper | strict] == zs[b + 1]
                if zs[b] == zs[b + 1] or b == s or b in c:
                    continue
                if extra != strict:
                    simultaneous += int(lower != upper)
                    witness_set = extra & ~strict
                    t, sign = b - s, 1
                else:
                    witness_set = lower & ~closure[upper | extra]
                    t, sign = b + s, -1
                assert witness_set and t > 0
                bit = witness_set & -witness_set
                assert x[bit.bit_length() - 1] == t
                if t in retained and retained[t][0] < s:
                    reused += 1
                retained[t] = s, sign, bit  # s increases, so last is maximal.

        assert sum(s for s, _, _ in retained.values()) <= distance
        for u in range(1, maximum + 1):
            base = xs[u] & cs[u]
            added = {1: base, -1: base}
            for t in sorted(retained, reverse=True):
                s, sign, bit = retained[t]
                b = t + sign * s
                if min(t, b) < u <= max(t, b):
                    previous = added[sign]
                    assert ranks[previous | bit] == ranks[previous] + 1
                    added[sign] |= bit
            assert added[1] & (universe ^ cs[u]) == 0
            assert added[-1] & (universe ^ xs[u]) == 0
    return len(profiles), checked, simultaneous, reused


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O. This diagnostic uses Python assertions.")
    assert Fraction(1, 5) - (6 + Fraction(37, 35)) / 36 == Fraction(1, 252)
    cases = [(1, "aaa"), (2, "abc"), (2, "aabc"), (3, "abc"), (3, "abcd")]
    print("rank labels profiles triples paired_jumps larger_scale_reuses")
    totals = [0, 0, 0]
    for rank, labels in cases:
        sizes = check(rank, labels)
        print(rank, labels, *sizes)
        totals = [a + b for a, b in zip(totals, sizes[1:])]
    assert all(totals)
    print("Checked triples, paired jumps and larger-scale reuses:", *totals)
