# A log-squared window for residual irreducibility

**Conjecture and proposed conditional proof, 29 December 2026**

Can one rule out every reducible residual representation by looking at the first Frobenius traces in just one interval? The comparison below allows the competing representation to change with the prime and with the interval. No characteristic-zero lift for the competitor is assumed.

[Detailed argument in Chinese](contact-transfer.md) · [Integral image algebras and varying subgroups](integral-rank.md) · [Finite checks](check_transfer.py)

## Conjecture

Let $F$ be a number field, let $S$ be a finite set of rational primes, and write $\Gamma_F$ for the absolute Galois group. Fix a prime $q$ and a continuous representation

$$
 T:\Gamma_F\longrightarrow\mathrm{GL}_n(\mathbb Z_q)
$$

unramified away from $S$ and $q$. Assume that $T$ is absolutely irreducible over $\mathbb Q_q$. At unramified degree-one places outside this set suppose the arithmetic Frobenius traces $a_v$ are rational, with numerator and positive denominator bounded by $(Nv)^A$ for some fixed $A$.

Fix $B>2$ and a positive integer $f$. There should be positive constants $C,\delta$ such that the following holds for every sufficiently large prime $\ell$, every real $Y$ with

$$
 C(\log\ell)^2\le Y\le(\log\ell)^B,
$$

and every continuous $n$-dimensional representation $\sigma$ over a finite field of characteristic $\ell$ and degree at most $f$ over $\mathbb F_\ell$, unramified away from $S$ and $\ell$.

**If $\sigma$ is reducible over an algebraic closure, at least $\delta Y/\log Y$ degree-one places with norm in $[Y,2Y]$ satisfy**

$$
 \mathrm{Tr}(\sigma(\mathrm{Frob}_v))\ne a_v\bmod\ell.
$$

The height bound makes the denominators units at $\ell$ for these places once $\ell$ is sufficiently large.

**Stronger version.** Suppose $T$ stays absolutely irreducible on every open subgroup. The same discrepancy lower bound should hold as soon as $\sigma$ becomes reducible over the compositum of all finite Galois extensions of $F$ whose groups have no nonabelian finite simple composition factor of Lie type in characteristic $\ell$. This includes the compositum of the maximal solvable extension and all finite Galois extensions of degree prime to $\ell$.

There is no assertion of isomorphism in case of agreement, and no explicit value for the constants. A nonnormal extension of degree prime to $\ell$ may have normal closure of degree divisible by $\ell$.

## Proposed argument

The [rank transfer theorem](contact-transfer.md) is conditional on the scalar frames, change of coefficients, energy and uniform reduction estimates in the pinned versions of [SAC I](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Synthetic-arithmetic-cohomology-I-Construction-and-Riemann-Roch-December-25-2026/build/main.tex) and [SAC II](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Synthetic-arithmetic-cohomology-II-Comparison-to-Galois-cohomology-December-25-2026/build/main.tex), including their analytic inputs. It has not been independently checked.

1. Choose a nonzero maximal minor of the table of translates of the trace of $T$. Work at a fixed finite Galois level detecting its determinant modulo a fixed power of $q$. Put the two families of conditions a time $\log X$ apart, where $X$ is comparable to $Y$. Use a rectangle of widths $1$ and $H=\sqrt X$.
2. The cost of discarding a rational prime $p$ is at most a constant times $H\log(p)/X$. To prove this, add a cyclotomic coordinate of prime conductor greater than $2Y$ in a single coefficient realization. It distinguishes all prime powers in the interval. After splitting the labels, a component contributing at $p$ cannot contribute at any other prime. The total intersection formula now bounds the discarded image. This use of a varying level never enters the integral matrix estimate.
3. Keep only first powers with matching traces. The discarded higher powers cost a vanishing fraction of $H$. A sufficiently small exceptional proportion also costs less than a fixed fraction of $H$. Reduction of one integral map between the two coefficient tests bounds its kernel from above. The map is built entirely at the original fixed level.
4. In the residual realization only, refine the labels using the kernel field of $\sigma$. A rank drop by one forces kernel length at least $H-O(1+\log\ell)$. The error comes from the logarithm of the root discriminant of the refined level. This explains the lower scale $C(\log\ell)^2$. A sufficiently large $C$ gives a contradiction.
5. To handle varying extensions, first show that reducibility on a subgroup of bounded index forces a whole coset with zero trace. The reference trace is uniformly nonzero modulo a fixed power of $q$ somewhere on each such coset. The intersection formula detects a positive proportion of discrepancies. A final application of [Larsen–Pink, Theorem 0.2](https://people.math.ethz.ch/~pinkri/ftp/LP5.pdf#page=2) reduces the large-extension assertion to this bounded-index test.

## Consequences for systems

For a semisimple rational system of fixed dimension, agreement of polynomial-height first traces on a fixed set of natural density one would already give cofinite equality of the trace-table ranks. The [local algebra theorem](integral-rank.md) then gives actual semisimplicity for every stable lattice and saturation of the integral image algebra. At each fixed tensor degree one obtains base change of equivariant Hom for arbitrary coefficients, uniformly over all subgroups of bounded index. The order of quantifiers matters. One fixes the two bounds before discarding finitely many primes.

The integral argument assumes characteristic-zero semisimplicity. It cannot turn a theorem for the semisimplification of a geometric representation into a theorem about the original nonsplit lattice.

## Comparison with prior work

The searches on 29 December 2026 covered GitHub repositories and TeX sources, the Hexagon catalogue, and arXiv titles and full text. Search terms included residual irreducibility, residual semisimplicity, maximal solvable extensions, Frobenius traces, effective comparison, and polylogarithmic prime bounds. This is a dated comparison with the results located, with no claim of priority.

| Reference | Relevant scope |
|---|---|
| [Patrikis, Snowden and Wiles, Theorem 1.2](https://arxiv.org/pdf/1605.03936#page=2) | Preservation of distinct irreducible constituents on a density-one set of primes in compatible systems. |
| [Goel, Proposition 1.3](https://hexagonmath.org/pdf/2612.04553v1#page=8) and [odd orthogonal systems](https://hexagonmath.org/2612.04559v2) | Prior results on restriction to large composita. The use of the maximal solvable extension together with Galois extensions of degree prime to $\ell$ is already present there. |
| [Goel, integral Mumford–Tate preprint](https://hexagonmath.org/pdf/2612.09259v1#page=1) | Claims residual semisimplicity and bounded-degree residual equations for geometric systems after a fixed extension. |
| [Barez, automorphic irreducibility](https://hexagonmath.org/pdf/2612.09242v1#page=1) | Relates characteristic-zero endomorphisms to a Rankin–Selberg pole for automorphic representations. |
| [Earlier version in this repository](https://github.com/skyvegetable666/residual-irreducibility-and-larsen-maximality/blob/9390775aebda466743b52cb20a241249ea4ed262/contact-rank.md) | Uses common integral traces of every Frobenius power. The fixed auxiliary minor and comparison of kernel lengths originate in that argument. |

The specific additional assertion here is the quantitative separation of arbitrary residual competitors in **each** eligible interval using only first traces, allowing a positive proportion of mismatches. The papers above do not state that assertion in the results compared. The recent preprints and the proposed proof here require independent review. The drafts and finite checks were developed with AI assistance.
