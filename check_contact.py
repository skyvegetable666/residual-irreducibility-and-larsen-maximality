"""Finite-dimensional checks for contact-rank.md. No SAC object is simulated."""

from itertools import permutations
from random import Random


def rank_mod(rows, p):
    """Exact sparse elimination over F_p. A row is a dictionary column -> value."""
    pivots = {}
    for row in rows:
        row = {i: x % p for i, x in row.items() if x % p}
        while row:
            i = min(row)
            if i not in pivots:
                inv = pow(row[i], -1, p)
                pivots[i] = {j: x * inv % p for j, x in row.items()}
                break
            scalar = row[i]
            for j, x in pivots[i].items():
                y = (row.get(j, 0) - scalar * x) % p
                if y:
                    row[j] = y
                else:
                    row.pop(j, None)
    return len(pivots)


def table(group):
    # Trace of the augmentation representation on three letters.
    # The fixed points of g^{-1}h are precisely the matches of g and h.
    return [[sum(a == b for a, b in zip(g, h)) - 1 for g in group]
            for h in group]


def check_tables():
    s3 = list(permutations(range(3)))
    c3 = [s3[0], (1, 2, 0), (2, 0, 1)]
    for group, expected in [(s3, [4, 2, 4, 4]), (c3, [2, 1, 2, 2])]:
        ranks = [rank_mod(map(lambda a: dict(enumerate(a)), table(group)), p)
                 for p in (2, 3, 5, 7)]
        assert ranks == expected, ranks
        print("trace table, group size", len(group), "ranks mod 2,3,5,7:", ranks)


def check_block(seed, r, p, codim, drop, scalar):
    """Compute (5) directly with V in k^N and contact quotients given by coordinates.

    The source and sink restrictions are partitions of the coordinates. Their
    joint cokernels have dimension at most codim. Each contact drops at most
    'drop' coordinates. The coarse test uses a diagonal table of scalars,
    the fine test uses a different rank <= d factorization per coordinate.
    """
    rng = Random(seed)
    n = 24
    h = n - codim
    d = r - 1
    # Each column block is a separate copy of V, represented by h input variables.
    # The final codim coordinates are arbitrary linear combinations of these.
    v = [{i: 1} for i in range(h)] + [
        {i: rng.randrange(p) for i in range(h)} for _ in range(codim)
    ]
    sources = [[rng.randrange(4) for _ in range(n)] for _ in range(r)]
    sinks = [[rng.randrange(4) for _ in range(n)] for _ in range(r)]
    left = [[[rng.randrange(p) for _ in range(d)] for _ in range(4)] for _ in range(r)]
    right = [[[rng.randrange(p) for _ in range(d)] for _ in range(4)] for _ in range(r)]

    def weight(j, i, t):
        if scalar:
            return int(i == j)
        return sum(a*b for a, b in zip(left[j][sinks[j][t]], right[i][sources[i][t]])) % p

    def block(j, i):
        return r + j*r + i

    def rows():
        for j in range(r):
            for i in range(r):
                omitted = set(rng.sample(range(n), drop))
                for t, coordinate in enumerate(v):
                    if t in omitted:
                        continue
                    w = weight(j, i, t)
                    row = {h * block(j, i) + k: x for k, x in coordinate.items()}
                    row.update({h * i + k: -w * x for k, x in coordinate.items()})
                    yield row
            for t in range(h):
                yield {h * block(j, i) + t: 1 for i in range(r)}

    nullity = (r+r*r)*h - rank_mod(rows(), p)
    if scalar:
        # The auxiliary table is the identity. Its determinant has valuation 0.
        assert nullity <= r*r*drop
        if not drop:
            assert nullity == 0
    else:
        lower = (r-d)*h - (d*r+r*r)*codim
        assert lower > 0 and nullity >= lower, (seed, r, p, codim, drop, lower, nullity)
    return nullity


def check_prime_powers():
    # Smith factors of a 2x2 auxiliary table over Z/q^k for small q^k,
    # including an off-diagonal row operation.
    for q, k, a, b in ((2, 5, 0, 1), (3, 3, 1, 1), (2, 6, 1, 2)):
        m = q**k
        ker = sum((q**a*x + q**b*y) % m == 0 and q**b*y % m == 0
                  for x in range(m) for y in range(m))
        assert ker == q**(a+b)
    print("prime-power kernel sizes agree with Smith form")


if __name__ == "__main__":
    check_tables()
    check_prime_powers()
    results = [
        check_block(seed, r, p, codim, drop, scalar)
        for seed in range(4) for r in (2, 3) for p in (2, 3, 5)
        for codim in (0, 1) for drop in (0, 1) for scalar in (False, True)
    ]
    print(len(results), "block-kernel tests passed")
