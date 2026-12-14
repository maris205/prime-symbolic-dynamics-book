"""Finite suffix-flip generator in units of A/b, with tau=1.

The two equally likely finite configurations have synthetic integer weights.
Each conditional sign distribution is uniform. This is an exact matrix check
of the conditional identities, not a quadrature for the Poisson process.
Run with Python 3.10+ and the standard library, without -O.
"""

from collections import Counter
from fractions import Fraction as Q
from itertools import combinations


POSITIONS = tuple(Q(i, 8) for i in (1, 2, 4, 6, 7))
WEIGHTS = (1, -2, 1, -2, 2)
SIZES = (4, 5)


def mean(v):
    return sum(v, Q(0))/len(v)


def inner(v, w):
    return mean([a*b for a, b in zip(v, w, strict=True)])


def apply(matrix, vector):
    return [sum(a*b for a, b in zip(row, vector, strict=True)) for row in matrix]


def generator(x):
    """Integrate (I - U_r)/2 interval by interval in the sign basis."""
    assert 0 < x[0] and x[-1] < 1 and all(a < b for a, b in zip(x, x[1:]))
    size = 1 << len(x)
    matrix = [[Q(0)]*size for _ in range(size)]
    cuts = (Q(0), *x, Q(1))
    for lo, hi in zip(cuts, cuts[1:]):
        mask = sum(1 << i for i, pos in enumerate(x) if pos > (lo+hi)/2)
        for s in range(size):
            matrix[s][s] += (hi-lo)/2
            matrix[s][s ^ mask] -= (hi-lo)/2
    assert all(sum(row) == 0 for row in matrix)
    assert all(row[j] == matrix[j][i] and (i == j or row[j] <= 0)
               for i, row in enumerate(matrix) for j in range(size))
    return matrix


def walsh_basis(matrix, x):
    """Rates computed from alternating gaps, independently of the matrix."""
    size = len(matrix)
    modes = []
    for subset in range(size):
        pos = [p for i, p in enumerate(x) if subset & (1 << i)]
        rate = sum(((-1)**i*p for i, p in enumerate(reversed(pos))), Q(0))
        v = [(-1)**(subset & state).bit_count() for state in range(size)]
        assert apply(matrix, v) == [rate*a for a in v]
        assert 0 <= rate <= 1 and (rate == 0) == (subset == 0)
        assert inner(v, v) == 1 and all(inner(v, u) == 0 for _, u in modes)
        modes.append((rate, v))
    trace = sum(row[i] for i, row in enumerate(matrix))
    assert trace == sum(rate for rate, _ in modes) == size*x[-1]/2
    print(f"states={size}  trace={trace}  nullity=1  multiplicities:",
          show(Counter(rate for rate, _ in modes)))
    return modes


def measure(modes, f):
    """Keep the full mass of each repeated eigenvalue."""
    mu = Counter()
    for rate, v in modes:
        mu[rate] += inner(v, f)**2
    assert sum(mu.values()) == inner(f, f)
    return +mu


def poisson_solve(matrix, f):
    """Direct rational elimination on (A/b + projection onto constants) u = f."""
    assert mean(f) == 0
    n = len(f)
    rows = [[a+Q(1, n) for a in row]+[rhs]
            for row, rhs in zip(matrix, f, strict=True)]
    for k in range(n):
        # The rank-one correction makes the matrix positive definite.
        pivot = rows[k][k]
        assert pivot > 0
        rows[k] = [v/pivot for v in rows[k]]
        for i in range(n):
            if i != k and (factor := rows[i][k]):
                rows[i] = [a-factor*b for a, b in zip(rows[i], rows[k])]
    u = [row[-1] for row in rows]
    assert mean(u) == 0 and apply(matrix, u) == f
    return u


def show(measure):
    return " ".join(f"{rate}:{mass}" for rate, mass in sorted(measure.items()))


def check(n, center):
    x, w = POSITIONS[:n], WEIGHTS[:n]
    matrix = generator(x)
    modes = walsh_basis(matrix, x)
    f = [sum(-a if s & (1 << i) else a for i, a in enumerate(w))
         for s in range(len(matrix))]
    energy = sum(a*a for a in w)
    assert mean(f) == 0 and inner(f, f) == energy
    square = [a*a for a in f]
    g = [v-center for v in square]
    mu_f, mu_g = measure(modes, f), measure(modes, g)
    expected_f = {p: a*a for p, a in zip(x, w, strict=True)}
    expected_g = Counter({Q(0): (energy-center)**2})
    for i, j in combinations(range(n), 2):
        expected_g[x[j]-x[i]] += 4*w[i]**2*w[j]**2
    assert mu_f == expected_f and mu_g == +expected_g
    assert measure(modes, square)[0] == energy**2
    assert measure(modes, [v-energy for v in square])[0] == 0
    variance = 2*inner(f, poisson_solve(matrix, f))
    assert variance == 2*sum(mass/rate for rate, mass in mu_f.items())
    assert variance == 2*sum(a*a/p for p, a in zip(x, w, strict=True))
    print(f"J={energy}  zero(F^2)={energy**2}  zero(G)={mu_g[0]}"
          f"  conditional long-time variance={variance}")
    return mu_f, mu_g


def main():
    energies = [sum(a*a for a in WEIGHTS[:n]) for n in SIZES]
    center = mean(energies)
    measures = [check(n, center) for n in SIZES]
    mixed = []
    for name, laws in zip(("F", "G"), zip(*measures), strict=True):
        rates = set().union(*laws)
        mu = Counter({r: mean([law[r] for law in laws]) for r in rates})
        print(f"mixed {name} spectrum (rate:mass):", show(mu))
        mixed.append(mu)
    assert sum(mixed[0].values()) == center
    assert mixed[1][0] == mean([(v-center)**2 for v in energies])
    print(f"E[J]={center}  Var(J)={mixed[1][0]}  total G mass={sum(mixed[1].values())}")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O to enable all checks.")
    main()
