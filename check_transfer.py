"""Exact finite checks for the transfer notes. No arithmetic SAC objects are used."""

from itertools import combinations, product
from math import isqrt
from check_contact import rank_mod


def trace(x):
    return x[0] + x[3]


def mul(x, y, p):
    a, b, c, d = x
    e, f, g, h = y
    return tuple(t % p for t in (a*e+b*g, a*f+b*h, c*e+d*g, c*f+d*h))


def rank(rows, p):
    return rank_mod((dict(enumerate(r)) for r in rows), p)


def algebra_cases():
    # Span rank = actual image algebra dimension, Gram rank = trace table rank.
    for p in (3, 5, 7):
        for kind in ("split", "unipotent", "full"):
            if kind == "split":
                group = [(a, 0, 0, b) for a in range(1, p) for b in range(1, p)]
            elif kind == "unipotent":
                group = [(1, x, 0, 1) for x in range(p)]
            else:
                group = [(a, b, c, d) for a, b, c, d in product(range(p), repeat=4)
                         if (a*d-b*c) % p == 1]
            basis = []
            for x in group:
                if rank(basis + [x], p) > len(basis):
                    basis.append(x)
            gram = [[trace(mul(x, y, p)) for x in basis] for y in basis]
            expected = {"split": (2, 2), "unipotent": (2, 1), "full": (4, 4)}
            assert (len(basis), rank(gram, p)) == expected[kind]
    print("9 image algebra and trace tests passed")


def all_subgroups(group, p):
    identity = (1, 0, 0, 1)
    pending = [frozenset([identity])]
    found = set(pending)
    while pending:
        h = pending.pop()
        yield h
        for g in group - h:
            generators = list(h) + [g]
            new = set(h)
            todo = list(h)
            while todo:
                x = todo.pop()
                for y in generators:
                    z = mul(x, y, p)
                    if z not in new:
                        new.add(z)
                        todo.append(z)
            k = frozenset(new)
            if k not in found:
                found.add(k)
                pending.append(k)


def verify_cosets():
    # The rotation subgroup of D_8 gives a nonisotypic restriction.
    # Its central subgroup gives an isotypic restriction of multiplicity two.
    p = 11
    group = frozenset(x for a, b in product((1, p-1), repeat=2)
                      for x in ((a, 0, 0, b), (0, a, b, 0)))
    assert rank(group, p) == 4
    seen = []
    for h in all_subgroups(group, p):
        if rank(h, p) == 4:
            continue
        if any({mul(g, x, p) for x in h} != {mul(x, g, p) for x in h} for g in group):
            continue
        assert any(all(trace(mul(g, x, p)) % p == 0 for x in h) for g in group)
        seen.append(rank(h, p))
    assert set(seen) == {1, 2}
    print(len(seen), "normal subgroups with reducible restriction passed both coset cases")


def primes(n):
    return [i for i in range(2, n+1) if all(i % j for j in range(2, isqrt(i)+1))]


def verify_separation():
    # A new cyclotomic coordinate distinguishes all prime powers in a window.
    ps = primes(5000)
    count = 0
    for y in range(10, 2001, 7):
        s = next(t for t in ps if t > 2*y)
        labels = {}
        for p in ps:
            if p > 2*y:
                break
            a = p
            while a <= 2*y:
                if y <= a and 3*a < 5*y:
                    assert a % s not in labels
                    labels[a % s] = p
                a *= p
        count += len(labels)
    print(count, "prime powers passed cyclotomic separation")


def verify_erasure():
    # Coordinate model of (6): removing rows can cost at most their total length.
    p, width = 7, 3
    coeffs = ((1, 2), (3, 4))
    rows = []
    xdim = 2 * width
    for j, i, t in product(range(2), range(2), range(width)):
        rows.append({i*width+t: -coeffs[j][i], xdim+(2*j+i)*width+t: 1})
    sums = [{xdim+(2*j+i)*width+t: 1 for i in range(2)}
            for j in range(2) for t in range(width)]
    tested = 0
    for size in range(len(rows)+1):
        for keep in combinations(range(len(rows)), size):
            ker = 6*width - rank_mod(sums + [rows[i] for i in keep], p)
            assert 0 <= ker <= len(rows)-size
            tested += 1
    print(tested, "coordinate deletion tests passed")


if __name__ == "__main__":
    algebra_cases()
    verify_cosets()
    verify_separation()
    verify_erasure()
