"""§§12.104–106. Enclose the two variance gains by rational arithmetic.

The only irrational primitive is sqrt(n), enclosed by integer square root.
All printed endpoints are rounded outwards. No floating-point comparisons.
"""
from dataclasses import dataclass
from fractions import Fraction as F
from functools import cache
from math import comb, isqrt, prod


@dataclass(frozen=True)
class Interval:
    lo: F
    hi: F

    def __post_init__(self):
        assert self.lo <= self.hi

    def __add__(self, other):
        other = interval(other)
        return Interval(self.lo + other.lo, self.hi + other.hi)

    __radd__ = __add__

    def __neg__(self):
        return Interval(-self.hi, -self.lo)

    def __sub__(self, other):
        return self + (-other)

    def __rsub__(self, other):
        return -self + other

    def __mul__(self, other):
        other = interval(other)
        p = [x*y for x in (self.lo, self.hi) for y in (other.lo, other.hi)]
        return Interval(min(p), max(p))

    __rmul__ = __mul__

    def __truediv__(self, other):
        other = interval(other)
        assert other.lo > 0 or other.hi < 0
        return self * Interval(1/other.hi, 1/other.lo)

    def mid(self):
        return (self.lo + self.hi)/2

    def bounds(self, scale=10**12):
        return self.lo*scale//1, -((-self.hi)*scale//1)


def interval(x):
    return x if isinstance(x, Interval) else Interval(F(x), F(x))


@cache
def root(n):
    unit = 10**36
    v = isqrt(n*unit**2)
    return Interval(F(v, unit), F(v + int(v*v != n*unit**2), unit))


@cache
def J(p, j):
    """Integral C(y) (j+y)^(-p/2), using the fourth difference."""
    assert p in (1, 3) and j >= 1
    def power(n):
        # (n/2)^(4-p/2)
        return F(n, 2)**((7-p)//2) * root(2*n)/2
    top = sum((-1)**i * comb(4, i) * power(2*j-2+i) for i in range(5))
    result = top / prod(F(2*i-p, 2) for i in range(1, 5))
    assert result.lo > 0
    return result


R2 = root(2)
K0 = 16*(5*R2-6)/225
A0 = 64*(17*R2-12)/11025
FACTORS = {3: R2/(8*K0), 1: 2*R2/A0}
# Previous zero-shear same-direction pair, gains in fractions.
P = ((2*R2-1)*(1-R2/2)*J(3, 1)/(15*K0),
     -J(1, 1)*(1-R2/4)*8*(4*R2-1)/(105*A0))


def gain(g, k):
    """Alternating signs. Use only in the collision-free regimes."""
    assert g >= 2 and not (g & (g-1))
    assert k >= 2 or (k == 1 and g in (2, 4))
    return tuple(FACTORS[p] * sum((-1)**(r+1) * F(g-r, g) * J(p, r)*J(p, r*k)
                                  for r in range(1, g)) for p in (3, 1))


def envelope():
    return tuple(FACTORS[p] * sum((-1)**(r+1)*J(p, r)*J(p, 2*r)
                                  for r in range(1, 4)) for p in (3, 1))


C = gain(4, 1)
ALPHA = (C[1]-C[0])/(P[0]-P[1]+C[1]-C[0])


def mix(alpha):
    return tuple(alpha*x+(1-alpha)*y for x, y in zip(P, C))


def report():
    print("Fractions (not percent), endpoints in units of 10^(-12)")
    for name, values in [
        ("independent K, A", (K0, A0)), ("zero shift +", P),
        ("pair k=1", gain(2, 1)), ("pair k=2", gain(2, 2)),
        ("pair k=3", gain(2, 3)), ("pair k=4", gain(2, 4)),
        ("chain k=2 upper", envelope()), ("chain g=4 k=1", C),
        ("chain g=4 K, A", (K0*(1-C[0]), A0*(1-C[1]))),
        ("mix alpha", (ALPHA,)), ("mix optimum", mix(ALPHA)),
        ("period 4/15", mix(F(4, 15)))]:
        print(name, *(v.bounds() for v in values))
        assert all(v.hi-v.lo < F(1, 10**25) for v in values)
    assert P[1].hi < 0 < C[0].lo < C[0].hi < P[0].lo < P[0].hi < C[1].lo
    assert 0 < ALPHA.lo <= ALPHA.hi < 1
    for bound, pair, four in zip(envelope(), gain(2, 1), C):
        assert max(bound.hi, pair.hi) < four.lo
    assert envelope()[0].hi < F(386, 100000)
    assert envelope()[1].hi < F(9803, 100000)
    difference = mix(ALPHA)[0]-mix(ALPHA)[1]
    assert difference.lo <= 0 <= difference.hi


if __name__ == "__main__":
    report()
