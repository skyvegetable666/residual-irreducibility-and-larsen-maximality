# Residual irreducibility and Larsen’s maximality conjecture

**A conditional argument via synthetic arithmetic cohomology (SAC) · Awaiting independent review**

## A log-squared window for residual irreducibility

**Proposed conjecture and conditional argument, 29 December 2026.** Fix an absolutely irreducible $q$-adic reference representation with rational Frobenius traces of polynomial height. Can a reducible mod $\ell$ representation of the same dimension match almost all its first traces in a single interval $[Y,2Y]$, with $Y$ as small as $C(\log\ell)^2$? The conjecture predicts a positive proportion of discrepancies, under fixed bounds on ramification and residue degree. The competing residual representation may vary with the interval.

[Conjecture, proof outline and prior work](trace-separation.md) · [中文条件性证明](contact-transfer.md) · [整像代数与变动底域](integral-rank.md)

The local algebra argument proves that equality of the two trace ranks at a single prime forces actual semisimplicity on every stable lattice of a semisimple characteristic-zero representation. The arithmetic argument for cofinite equality remains conditional.

## Earlier argument for compatible systems

[中文主文](contact-rank.md) · [早期的例外素数估计](square-root-bound.md) · [Contact checks](check_contact.py) · [Spectral checks](check_spectra.py)

Can a compatible system lose an absolutely irreducible constituent upon reduction at infinitely many primes, even if those primes have density zero? The [main note](contact-rank.md) proposes a way to detect a rank drop at a single coefficient prime.

## The proposed comparison

Let $T_\ell$ be a semisimple system of fixed dimension over a number field $F$, with integer Frobenius power traces independent of $\ell$ and satisfying the growth and ramification hypotheses in Sections 1 and 8. For $g,h$ in the absolute Galois group of $F$, put

$$
M_\ell(h,g)=\mathrm{tr}\ T_\ell(g^{-1}h).
$$

The proposed conclusion is that for every sufficiently large prime $\ell$,

$$
\mathrm{rank}_{\mathbb F_\ell}\overline M_\ell
=\mathrm{rank}_{\mathbb Q_\ell}M_\ell
=\max_q\mathrm{rank}_{\mathbb Q_q}M_q .
$$

The argument compares two bounds on the kernel of one integral map. A fixed auxiliary prime supplies a nonzero minor. The residual representation supplies a factorization of its trace table. If the rank drops, the proposed lower bound for the normalized kernel length is at least $H-o(H)$, while the upper bound is at most $H/4+o(H)$, where $H=(\log\ell)^3$.

## Scope and assumptions

The argument assumes the scalar frames, energy estimates and uniform reduction bounds specified in Section 2, including their analytic inputs. The cited versions of [SAC I](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Synthetic-arithmetic-cohomology-I-Construction-and-Riemann-Roch-December-25-2026/build/main.tex) and [SAC II](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Synthetic-arithmetic-cohomology-II-Comparison-to-Galois-cohomology-December-25-2026/build/main.tex) are pinned to one commit.

| Proposed application | Scope and additional input |
| --- | --- |
| Residual absolute irreducibility, Section 9 | Regular algebraic polarizable cuspidal representations of arbitrary rank over totally real or CM fields. The argument assumes [characteristic-zero irreducibility from OpenAI VII](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/The-Birch-and-Swinnerton-Dyer-conjecture-for-abelian-varieties-over-number-fields-December-25-2026/build/main.tex#L6902-L6993) and treats every coefficient place above sufficiently large primes, including restriction to $F(\zeta_\ell)$. |
| Larsen’s maximality conjecture, Section 11 | Étale cohomology of smooth proper varieties over finitely generated fields of characteristic zero. The target is hyperspecial maximality of the inverse image in the simply connected cover, in the sense of [Hui–Larsen, Conjecture 1.1 and Theorem 1.2](https://arxiv.org/pdf/1707.07366#page=4). |

## Where to check the argument

1. **Sections 4.2–5.** Does the family of integral maps at the fixed Galois level satisfy the hypotheses of the uniform reduction bound with a single polynomial?
2. **Section 6.2, equation (8).** Does refinement at the growing residual level detect the entire original contact image?
3. **Section 7.** Do the lifting conditions cost only $o(H)$ in total, uniformly in the coefficient prime?

The [earlier note](square-root-bound.md) gives a separate conditional square-root estimate for the number of exceptional primes. Such an estimate alone allows an infinite exceptional set.

## 中文说明

这份**条件性候选证明**尝试用同一个整系数映射比较两个核长界，逐个排除充分大的例外素数。主文第 2 节列出所用的 SAC 假设，第 7 节给出秩比较，第 9 和第 11 节分别讨论剩余绝对不可约性与 Larsen 极大性。第 12 节列出了需要重点复核的步骤和原文链接。

推导尚未独立复核或形式化。本文不主张无条件解决或首次证明这两个猜想。

## Reproduce the finite checks

Run all three scripts with Python 3.8 or later. They use only the standard library.

~~~sh
python3 check_contact.py
python3 check_spectra.py
python3 check_transfer.py
~~~

The scripts test small trace tables, prime-power kernels, 192 finite-dimensional block matrices, 4096 row-deletion patterns, finite groups, separation of prime powers and several reflection-group identities. They do not construct SAC sections or verify the arithmetic arguments. The mathematical drafts and scripts were developed with AI assistance.
