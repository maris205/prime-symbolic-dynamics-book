"""Finite checks for sections 12.399, 12.401 and 12.408-410. Requires NumPy."""
from fractions import Fraction as F
from math import gcd, lcm, pi
from itertools import product
import numpy as np

TAU = 2j*pi


def round_weights(w, m, protected):
    """Preserve designated moments and bound the remaining spectral error."""
    n = len(w)
    assert n > m >= 4*(2*len(protected)+1)
    idx = np.arange(n)
    e = np.exp(TAU * np.outer(idx, idx)/n)
    constraints = np.vstack([np.ones(n), e[protected].real, e[protected].imag])
    tail = w.copy()
    tail[[0, *protected]] = 0
    g = ((e.conj().T*tail)@e).real
    x = np.full(n, 1/n)
    limit = 2/m

    def potential(v):
        return v@g@v - 2*sum(tail)*(v@v)

    while True:
        free = np.flatnonzero((x > 1.e-11) & (x < limit-1.e-11))
        if 2*len(free) <= m:
            break
        _, s, vh = np.linalg.svd(constraints[:, free], full_matrices=True)
        basis = vh[np.sum(s > 1.e-10):].T
        val, vec = np.linalg.eigh(basis.T@g[np.ix_(free, free)]@basis)
        assert val[0] <= 2*sum(tail) + 1.e-9
        u = np.zeros(n)
        u[free] = basis@vec[:, 0]

        def endpoint(d):
            pos, neg = d > 1.e-12, d < -1.e-12
            t = min(np.min((limit-x[pos])/d[pos]), np.min(-x[neg]/d[neg]))
            return x + t*d

        y = min(endpoint(u), endpoint(-u), key=potential)
        assert potential(y) <= potential(x) + 1.e-9
        x = y

    p = e@x
    assert min(x) >= -1.e-10 and max(x) <= limit + 1.e-10
    assert np.count_nonzero(x > 1.e-10) <= m
    assert abs(sum(x)-1) < 1.e-10 and max(abs(p[protected])) < 1.e-10
    assert w@(abs(p)**2) <= w[0] + 4*sum(tail)/m + 1.e-9


def rank_and_two_points(rng):
    for size in (8, 12, 20, 32):
        d = np.arange(1-size, size)
        w = (size-abs(d))/(size*(size-1.))
        w[d == 0] = 0.
        for m in range(1, size+1):
            p = np.exp(TAU*np.outer(d, np.arange(m)/m)).mean(axis=1)
            bound = (size-m)/(m*(size-1))
            residual = w@(abs(p)**2)
            assert residual >= bound - 1.e-12
            if size % m == 0:
                assert abs(residual-bound) < 1.e-12
    for _ in range(100):
        w = rng.random(31)
        w /= w.sum()
        z = np.exp(TAU*rng.random()*np.arange(1, 32))
        g = w@z
        u = (1-g.conjugate())/(2*(1-g.real))
        optimum = w@(abs(1+u*(z-1))**2)
        assert abs(optimum - (1-abs(g)**2)/(2*(1-g.real))) < 1.e-10
        assert abs(u + np.linalg.lstsq((np.sqrt(w)*(z-1))[:, None],
                                      np.sqrt(w), rcond=None)[0][0]) < 1.e-9


def check_relation():
    """Exact trapezoidal integration: the grid exceeds twice the degree."""
    count = 0
    for qs in ((4, 7), (7, 11, 21), (8, 12, 16), (11, 19, 29)):
        for ms in product((2, 3, 4), repeat=len(qs)):
            support = {sum(q*l for q, l in zip(qs, ls))
                       for ls in product(*(range(1-m, m) for m in ms))}
            n = next(n for n in range(1, 1+max(support)+2) if n not in support)
            grid = 2*(max(support)+max(max(qs), n))+1
            t = np.arange(grid)/grid
            mu = np.ones(grid)
            for q, m in zip(qs, ms):
                j = np.arange(1, m+1)
                mu *= abs(np.exp(TAU*q*np.outer(t, j))@np.sin(pi*j/(m+1)))**2
            mu /= sum(mu)
            assert abs(mu@np.exp(TAU*n*t)) < 1.e-10
            assert sum(mu[np.cos(2*pi*n*t) <= 0.50000001]) >= 1/3-1.e-10
            for q, m in zip(qs, ms):
                assert mu@(abs(1-np.exp(TAU*q*t))**2) <= pi**2/(m+1)**2 + 1.e-10
            count += 1
    return count


def check_crt():
    ts = [2*3*5*17, 2*7*17, 3*11*17, 13*17]
    cs = [19, 23, 29, 31]
    f = lcm(*ts)
    for n in range(1, 17):
        v = F(1, 2*n)
        bounds = []
        for i in reversed(range(len(ts))):
            a, c, b = ts[i], cs[i], lcm(*ts[i+1:])
            p = a//gcd(a, b)
            x = c*v/a
            j = (-round(p*x)*pow(c*b//gcd(a, b), -1, p)) % p
            v += j*b
            bounds.append((f*c//a, F(1, 2*p)))
        t = v/f
        assert (n*f*t) % 1 == F(1, 2)
        assert all(abs(q*t-round(q*t)) <= bound for q, bound in bounds)


def check_rounded_pair():
    """Read actual rounded columns at shared frequencies, not just the ideal masks."""
    g, c = 1009*1013, 193
    a = g/c
    amplitude = 1/np.sqrt(a)
    k = np.arange(int(a*.98), int(a*1.02)+1)
    y = k[abs(k/a-1) < 1/64]/a
    assert gcd(c, g) == 1 and len(y) > 0
    osc = np.exp(1j*pi*y)
    ideal = amplitude*(osc-1)/4
    readings = []
    for spatial, sign in ((c, 1), (1, -1)):
        # At integer-end harmonic c*k all replica phases have exponential one.
        x = np.exp(-TAU*spatial*(np.arange(g)+.5)/g)
        p0 = .5*amplitude*(1-sign*x.real)
        debt0 = debt1 = debt2 = 0.
        m0 = m1 = 0j
        for v, z in zip(p0, x):
            debt0 += v
            debt1 += amplitude-v
            debt2 += 1-amplitude
            if debt2 >= max(debt0, debt1):
                debt2 -= 1
            elif debt0 >= debt1:
                m0 += z
                debt0 -= 1
            else:
                m1 += z
                debt1 -= 1
        read = (m0+osc*m1)/g
        assert min(abs(read)) > .5*min(abs(ideal))
        assert max(abs(read-sign*ideal)) < 40*spatial/g
        readings.append(read)
    after = max(abs(readings[0]+readings[1]))
    assert after < .1*max(abs(ideal))
    print("Rounded pair:", len(y), "shared frequencies, peak before/after",
          float(max(abs(readings[0]))), float(after))


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions to run the checks.")
    rng = np.random.default_rng(691)
    for size in (37, 43, 53):
        for j in (1, 2, 3):
            w = rng.random(size)
            largest = list(1 + np.argsort(-w[1:])[:j])
            round_weights(w, 4*(2*j+1), largest)
    rank_and_two_points(rng)
    check_crt()
    check_rounded_pair()
    print("Passed: 9 constrained roundings, 72 rank bounds, 100 two-point fits,",
          check_relation(), "product kernels, 16 simultaneous shifts.")
