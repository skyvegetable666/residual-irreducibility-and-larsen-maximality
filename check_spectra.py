"""Finite exact checks for sections 3.1 and 3.3. No imported CAS needed."""

from collections import Counter
from fractions import Fraction
from itertools import permutations, product
from math import factorial, prod


def cycle_data(p, signs):
    unused = set(range(len(p)))
    while unused:
        a = min(unused)
        length, parity = 0, 1
        while a in unused:
            unused.remove(a)
            length += 1
            parity *= signs[a]
            a = p[a]
        yield length, parity


def spectrum(p, signs):
    # Orders of eigenvalues, with multiplicity summed over primitive roots.
    out = Counter()
    for d, s in cycle_data(p, signs):
        for j in range(d):
            out[Fraction(2 * j + (s == -1), 2 * d).denominator] += 1
    return out


def signatures(n, determinant_of_signs=None):
    for p in permutations(range(n)):
        for signs in product([1, -1], repeat=n):
            if determinant_of_signs is None or prod(signs) == determinant_of_signs:
                yield spectrum(p, signs)


def statistic(rows):
    maximum = Counter()
    for row in rows:
        maximum |= row
    return sum(maximum.values())


def type_a(n, twist):
    for p in permutations(range(n)):
        a = spectrum(p, [twist] * n)
        # Remove the scalar line from the permutation representation.
        a[1 if twist == 1 else 2] -= 1
        yield a


def certificate(rows):
    rows = list(rows)
    dist = Counter(tuple(sorted((+row).items())) for row in rows)
    return {sig: Fraction(hits, len(rows)) for sig, hits in dist.items()}


def check_rank_two():
    # The standard weights of Sp4 and of the two SL2 blocks agree.
    # The same calculation for the two blocks twisted by interchange.
    families = [list(signatures(2))]
    for p in [(0, 1), (1, 0)]:
        families.append([spectrum(p, s) for s in product([1, -1], repeat=2)])
    stats = [statistic(t) for t in families]
    assert stats == [6, 4, 4]
    distributions = [certificate(t) for t in families]
    coords = sorted(set().union(*distributions))
    # Encode each probability vector uniquely, then interpolate the defect.
    base = 9
    xs = [sum(base**j * v.get(c, 0) for j, c in enumerate(coords))
          for v in distributions]
    assert len(set(xs)) == 3
    def test(x):
        return sum(prod(Fraction(x - other, node - other)
                        for other in xs if node != other) * int(s < 6)
                   for node, s in zip(xs, stats))
    assert [test(x) for x in xs] == [0, 1, 1]
    print("Sp4, SL2 x SL2, swapped SL2 x SL2:", stats, "interpolation OK")


def check():
    total = 0
    for n in range(2, 8):
        for twist in [1, -1]:
            assert statistic(type_a(n, twist)) == n - 1 + n * (n - 1) // 2
            total += factorial(n)
    for n in range(2, 7):
        assert statistic(signatures(n)) == n + n*n
        for sign in [1, -1]:
            assert statistic(signatures(n, sign)) == n + n * (n - 1)
        total += 2 * factorial(n) * 2**n
    # G2 in its rational reflection representation, using hexagon symmetries.
    g2 = [Counter({1: 2}), Counter({2: 2}), Counter({3: 2}), Counter({6: 2}),
          Counter({3: 2}), Counter({6: 2})] + [Counter({1: 1, 2: 1})] * 6
    assert statistic(g2) == 8
    assert statistic(row + Counter({2: 1}) for row in g2) == 9
    print("Classical cosets:", total, "elements. G2 and central twist OK.")
    check_rank_two()


if __name__ == "__main__":
    check()
