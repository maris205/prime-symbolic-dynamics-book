"""Free odd spectrum at the fixed integer origin, epsilon=c=1.

All hits, including multiple deletions, are retained. Positive frequencies
carry multiplicity two. Only the constant common to all triple products
is approximated by a prime cutoff, with a tail estimate in common_factor().
Run with Python 3.10+, NumPy and assertions enabled. Tested through P=225.
"""
from dataclasses import dataclass
from fractions import Fraction
from functools import lru_cache
from math import isqrt, log, pi, prod

import numpy as np

from henon_crt_coupling import odd_primes, series
from henon_crt_variance import odd_count, rows


CUTOFF = 2**22
CENTRES = (15, 45, 75, 135, 225)


@lru_cache(maxsize=1)
def table(limit):
    """Odd primes, all-miss probabilities, and trial divisors."""
    primes = odd_primes(limit)
    return (primes, np.cumprod(1-2/primes),
            primes[primes <= isqrt(limit)].tolist())


def factors(n, trial):
    """Distinct odd prime factors of a positive integer."""
    while n % 2 == 0:
        n //= 2
    for q in trial:
        if q*q > n:
            break
        if n % q == 0:
            yield q
            while n % q == 0:
                n //= q
    if n > 1:
        yield n


@lru_cache(maxsize=4)
def common_factor(z):
    """Product for q>=5 with three distinct residues.

    With x=1/q and D=(1-x)^3 (1-x^2)^3 the residual factor (1-3x)/D
    lies between 1-20x^3 and 1. The tail product for q>z is thus in
    [1-10/z^2,1]. The removed product over q>=5 is (9/pi^2)^3.
    """
    assert z >= 5
    x = 1/odd_primes(z)[1:]
    loss = x**3*(8-6*x-6*x**2+8*x**3-3*x**5+x**6)/((1-x)**3*(1-x*x)**3)
    assert np.all((loss > 0) & (loss < 20*x**3))
    return (9/pi**2)**3*np.exp(np.log1p(-loss).sum())


_SCALE = 10**30


def constant_bounds(z=2**17):
    """Return rational lower/upper bounds on pi and the common triple factor."""
    assert isinstance(z, int) and z >= 5

    def atan(x):
        # Even number of alternating terms for arctan(1/x).
        a = sum(Fraction((-1)**j, (2*j+1)*x**(2*j+1)) for j in range(24))
        return a, a+Fraction(1, 49*x**49)

    a, b = atan(5)
    c, d = atan(239)
    lo, hi = 16*a-4*d, 16*b-4*c
    pi_lo = Fraction(int(_SCALE*lo), _SCALE)
    pi_hi = Fraction(int(_SCALE*hi)+1, _SCALE)

    # Each multiplier is at most one. Every floor loses at most 1/_SCALE.
    f = _SCALE
    qs = odd_primes(z)[1:]
    for q in map(int, qs):
        f = f*q**8*(q-3)//((q-1)**6*(q+1)**3)
    c_lo = (9/pi_hi**2)**3*Fraction(f, _SCALE)*(1-Fraction(10, z*z))
    c_hi = (9/pi_lo**2)**3*Fraction(f+len(qs), _SCALE)
    return pi_lo, pi_hi, c_lo, c_hi


def refill_bounds(z=2**17):
    """Rational enclosure of omega-T at P=45, d=1, second branch, k=42313."""
    def root(x):
        a = isqrt(x.numerator*_SCALE**2//x.denominator)
        return Fraction(a, _SCALE), Fraction(a+1, _SCALE)

    def v_bounds(c):
        # Exactly the two hits 3 and 5. Only the second triple survives mod 3.
        beta = 9*c/(32+36*c)
        a, b = root(1+4*beta*Fraction(11, 15))
        return (a-1)/2, (b-1)/2

    pi_lo, pi_hi, c_lo, c_hi = constant_bounds(z)
    v_lo, v_hi = v_bounds(c_lo)[0], v_bounds(c_hi)[1]
    assert 0 < v_lo <= v_hi < 1
    x, k = 45**3, 42313
    lo = 4*root(1+(pi_lo*k)**2)[0]/(1-v_lo)-2*pi_hi*x
    hi = 4*root(1+(pi_hi*k)**2)[1]/(1-v_hi)-2*pi_lo*x
    return lo, hi


def amplitudes(d, z=CUTOFF):
    """Return U, beta, v for a nonempty vector of positive odd d=2n-1."""
    d = np.asarray(d)
    assert d.ndim == 1 and d.size and np.issubdtype(d.dtype, np.integer)
    assert np.all((d > 0) & (d % 2 == 1))
    primes, miss, trial = table(2*int(d.max())+3)
    u = np.zeros(len(d))
    beta = np.empty_like(u)
    common = 9/8*common_factor(z)

    def correction(qs):
        return prod((q-2)/(q-3) for q in qs if q > 3)

    for i, a in enumerate(d.tolist()):
        first = tuple(factors(2*a+1, trial))
        second = tuple(factors(2*a+3, trial))
        # At a hit q the left endpoint moves by the all-miss length
        # through q, times 2/(r-2) for each earlier hit r.
        hits = sorted(first+second)
        ratio = 1.
        for q, index in zip(hits, np.searchsorted(primes, hits)):
            u[i] += miss[index]*ratio
            ratio *= 2/(q-2)
        # The sets of primes dividing a, a+1 and 2a+1 are disjoint.
        both = tuple(factors(a, trial))+tuple(factors(a+1, trial))
        total = common*correction(both)*((3 in both)+correction(first))
        beta[i] = total/(4*(1+total))
    assert np.all((u > 0) & (u < 1) & (beta > 1/16) & (beta < 1/4))
    h = beta*u
    return u, beta, 2*h/(1+np.sqrt(1+4*h))


@lru_cache(maxsize=1)
def linear_term():
    # Rationalized Delta(1). The omitted tail is bounded by 1/(2*pi^2*K^2)
    # after summing all odd k <= K.
    k = np.arange(1., 200_000., 2)
    r = np.hypot(k, 1/pi)
    delta = -2*np.sum(1/(k*r*(k+r)))/pi**2
    return 2*np.euler_gamma+log(2)+delta-1


def uncoupled_count(x):
    """Hyperbola split at l=floor(sqrt(x)) for the original speeds l."""
    root = isqrt(x)
    l = np.arange(1, root+1)
    k = np.arange(1, 2*odd_count(x/(root+1)), 2)
    extra = np.floor(x/np.hypot(k, 1/pi)).astype(np.int64)-root
    return 2*int(odd_count(x/l).sum()+extra.sum())


@dataclass(frozen=True)
class Label:
    d: int
    branch: int
    k: int
    offset: float
    old: bool


@dataclass(frozen=True)
class Result:
    p: int
    count: int
    uncoupled: int
    main: float
    near: tuple[Label, ...]

    @property
    def error(self):
        return self.count-self.main

    @property
    def hits(self):
        return tuple(a for a in self.near if abs(a.offset) <= 1/self.p)


def scan(p, z=CUTOFF, full=False):
    """Count to 2*pi*p^3 and find all labels within one angular frequency unit.

    For a late row d>sqrt(X), entering [-1,1] about the centre requires
    d-1 < X/r_k < d+2, k<2*sqrt(X). This follows from the speed bounds
    [d-1/4,d] and [d+1,d+1+2/3], widened by 1/(2*pi*r_k).
    The same candidates cover all changes in the cumulative count.
    """
    p = int(p)
    assert p >= 3 and p % 2 == 1
    x = p**3
    d = np.arange(1, x+3, 2) if full else rows(x)
    e = d+1
    _, _, v = amplitudes(d, z)
    old = uncoupled_count(x)
    count = old
    near = []
    direct = 0
    for branch, base, signed in ((1, d, v), (2, e, -v)):
        speed = d*e/((e if branch == 1 else d)+signed)
        amounts = odd_count(x/speed)
        direct += 2*int(amounts.sum())
        count += 2*int((amounts-odd_count(x/base)).sum())
        # The harmonic spacing exceeds two. Check the two neighbours of X.
        for k in (2*amounts-1, 2*amounts+1):
            offset = 2*pi*(speed*np.hypot(k, 1/pi)-x)
            for i in np.flatnonzero((k > 0) & (abs(offset) <= 1)):
                label = branch == 1 and p % d[i] == 0 and d[i]*k[i] == x
                near.append(Label(int(d[i]), branch, int(k[i]), float(offset[i]),
                                  bool(label)))
    if full:
        assert direct == count
    return Result(p, count, old, x*(log(x)+linear_term()),
                  tuple(sorted(near, key=lambda a: a.offset)))


def check():
    d = np.arange(1, 128, 2)
    u, beta, _ = amplitudes(d)
    for a, value in zip(d.tolist(), u):
        low, length = Fraction(), Fraction(1)
        for q in odd_primes(2*a+3).tolist():
            if (2*a+1)*(2*a+3) % q == 0:
                low += length*(q-2)/q
                length *= Fraction(2, q)
            else:
                length *= Fraction(q-2, q)
        assert abs(float(low)-value) < 2e-15
    # Here 997 exceeds every prime dividing d(d+1)(2d+1). Compare the two
    # direct triple products, replacing only the common three-class factor.
    q = odd_primes(997)[1:]
    raw = np.prod((1-3/q)/(1-1/q)**3)
    ref = series(d, 997)*common_factor(CUTOFF)/raw
    assert np.allclose(beta, ref/(4*(1+ref)), rtol=0, atol=3e-15)
    lo, hi = refill_bounds()
    assert Fraction(14977, 10**6) < lo <= hi < Fraction(14992, 10**6) < Fraction(1, 45)
    print(f"Rational bounds for P=45, d=1, branch 2, k=42313: "
          f"{int(10**6*lo)/10**6:.6f} < offset < {(1+int(10**6*hi))/10**6:.6f}")
    print("P     N_old       N       N-main    labels in +/-1/P     closest in +/-1")
    for p in CENTRES:
        r = scan(p)
        if p <= 45:
            assert r == scan(p, full=True)
        alt = scan(p, CUTOFF//4)
        assert (alt.count, [(a.d, a.branch, a.k) for a in alt.hits]) == (
            r.count, [(a.d, a.branch, a.k) for a in r.hits])
        if p == 45:
            assert [(a.d, a.branch, a.k) for a in r.hits] == [(1, 2, 42313)]
            assert lo < r.hits[0].offset < hi
        nearest = min(r.near, key=lambda a: abs(a.offset), default=None)
        print(f"{p:3} {r.uncoupled:10} {r.count:10} {r.error:+10.4f}",
              r.hits, nearest)


if __name__ == "__main__":
    check()
