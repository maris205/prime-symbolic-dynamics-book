"""Finite arithmetic and Fourier checks for sections 12.385-391. Standard library only."""
from cmath import exp
from collections import defaultdict
from fractions import Fraction as F
from math import gcd, lcm, pi

EDGES = [(1, 2), (2, 6), (3, 6), (1, 3)]
NODES = [1, 2, 6, 3]
TAGS = [11, 13, 17, 19]
GRIDS = [35*p for p in TAGS]


def solve(a, v):
    """Gauss-Jordan over rational numbers, with a single right-hand side."""
    mat = [row[:] + [b] for row, b in zip(a, v)]
    for i in range(len(v)):
        u = next(t for t in range(i, len(v)) if mat[t][i])
        mat[i], mat[u] = mat[u], mat[i]
        mat[i] = [x/mat[i][i] for x in mat[i]]
        for t in range(len(v)):
            if t != i:
                mat[t] = [x-mat[t][i]*y for x, y in zip(mat[t], mat[i])]
    return [row[-1] for row in mat]


def fit(n, unrestricted):
    """Solve from the intersection Gram matrix, independently of the edge formula."""
    cols = [(i, c) for i, edge in enumerate(EDGES) for c in edge
            if unrestricted or n % c == 0]
    gram = [[F(i == j, lcm(c, d)) for j, d in cols] for i, c in cols]
    center = [F(n % c == 0) for i, c in cols]
    alpha = solve(gram, center)
    q = 1/sum(x*y for x, y in zip(alpha, center))
    weights = defaultdict(F, zip(cols, (x*q for x in alpha)))
    assert sum(x*y*q for x, y in zip(alpha, center)) == 1
    assert max(map(abs, weights.values())) <= 1
    check = F()
    for i, edge in enumerate(EDGES):
        for t in range(1, edge[1]+1):
            total = sum(weights[i, c] for c in edge if t % c == 0)
            check += F(total**2, edge[1])
    assert q == check
    return weights, q


def beta(x, size):
    return sum(exp(2j*pi*float((x*v) % 1)) for v in range(size))/size


def replica(x, g, d, size):
    # Explicit average over all integer phase positions, with no divisibility test.
    return sum(exp(2j*pi*float((x*(g*u+v)) % 1))
               for u in range(d) for v in range(size))/(size*d)


def check_grid():
    # A finite analogue without private factors, testing frequencies only.
    periods = {c: lcm(*(g for edge, g in zip(EDGES, GRIDS) if c in edge))
               for c in NODES}
    for (c, e), g in zip(EDGES, GRIDS):
        assert gcd(periods[c], periods[e]) == g
    assert gcd(periods[1], periods[6]) == gcd(periods[2], periods[3]) == 35
    direct, collapsed = defaultdict(complex), defaultdict(complex)
    worst, terms, zeros, overlaps = 0., 0, 0, 0
    for n in range(1, 7):
        weights, _ = fit(n, True)
        for i, ((c, e), g) in enumerate(zip(EDGES, GRIDS)):
            size = g//37
            for u in range(-((g-1)//64), (g-1)//64+1):
                y = n + F(u, g)
                group = [weights[i, node] for node in (c, e)
                         if (n*g + u) % node == 0]
                if u and len(group) == 2 and all(group) and sum(group) == 0:
                    overlaps += 1
                collapsed[y] += float(sum(group))*beta(y, size)
            for node in (c, e):
                h = periods[node]
                for s in range(-((h-1)//64), (h-1)//64+1):
                    if (n*h+s) % node:
                        continue
                    terms += 1
                    y = n + F(s, h)
                    v = replica(y, g, h//g, size)
                    if s % (h//g):
                        zeros += 1
                        assert abs(v) < 1.e-12
                    direct[y] += float(weights[i, node])*v
        assert abs(direct[n]-1) < 1.e-12
    for y in set(direct) | set(collapsed):
        worst = max(worst, abs(direct[y]-collapsed[y]))
    assert worst < 1.e-12 and overlaps > 0
    print("physical hits", terms, "replica zeros", zeros,
          "opposing nonzero-offset pairs", overlaps, "max error", worst)


def check_scales():
    for b in (4, 6, 10):
        # Small index bands. Exact identities do not require the asymptotic range.
        indices = range(b**2, b**3 + 1)
        t = sum(F(1, j) for j in indices)
        for m in (F(1), F(1, 2), F(1, 5)):
            a = [m/(j*t) for j in indices]
            w = [t/(m*j*b*b) for j in indices]
            assert sum(a) == m
            scale = sum(x*x/y for x, y in zip(a, w))
            assert scale == m**3/(t/b)**2
            uniform = m/len(indices)
            assert sum(uniform**3*(j*b)**2 for j in indices) > scale
    print("9 allocation identities and strict comparisons checked")


def check_filters():

    primes = (2, 3, 5, 7)
    count = 0
    worst = 0.
    for f in (35, 2**20 * 3**4 * 5**2 * 11, 7**12 * 13):
        for n in range(1, 13):
            N = f*n
            law = {F(0): 1.}
            for p in primes:
                unit = N
                while unit % p == 0:
                    unit //= p
                modulus = p*(N//unit)
                j = ((p//2)*pow(unit, -1, p)) % p
                shift = F(j, modulus)
                zeta = exp(-2j*pi*float((N*shift) % 1))
                nxt = defaultdict(complex)
                for t, w in law.items():
                    for step, v in ((0, -zeta), (shift, 1.)):
                        nxt[(t+step) % 1] += w*v/(1-zeta)
                law = nxt
            assert len(law) <= 16 and sum(map(abs, law.values())) < 2
            assert abs(sum(law.values())-1) < 1.e-13
            for den in (2, 3, 4, 5, 6, 7, 8, 9, 25, 49, 125, 2**21, 3**32):
                if n % den == 0:
                    continue
                # Remove all common factors from the numerator of f/q.
                top = f
                while gcd(top, den) != 1:
                    top //= gcd(top, den)
                q = (f//top)*den
                for k in (1, 2, 11, 113):
                    multiplier = sum(w*exp(2j*pi*float(((k*q-N)*t) % 1))
                                     for t, w in law.items())
                    worst = max(worst, abs(multiplier))
                    count += 1
    assert worst < 1.e-12
    print("eliminated modes", count, "max filter error", worst)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Checks require assertions enabled.")
    plain, mixed = [sum(fit(n, flag)[1]/n**3 for n in range(1, 7))
                    for flag in (False, True)]
    assert plain == F(13820741, 25704000) and mixed == F(27416483, 87516000)
    print("constrained", plain, "mixed", mixed, "gain", float(1-mixed/plain))
    check_grid()
    check_scales()
    check_filters()
