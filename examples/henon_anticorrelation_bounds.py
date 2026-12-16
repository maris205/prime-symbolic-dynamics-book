"""Rational checks for §12.76, Lemma 12.221. Python 3.10+, stdlib only."""
from fractions import Fraction as F
from functools import lru_cache
from math import factorial


# Use Machin's formula and alternating arctangent series.
def atan_bounds(n):
    a = sum(F((-1)**i, (2*i+1)*n**(2*i+1)) for i in range(12))
    return a, a + F(1, 25*n**25)


p_lo, p_hi = F("3.14159"), F("3.14160")
l5, u5 = atan_bounds(5)
l239, u239 = atan_bounds(239)
assert p_lo < 16*l5-4*u239 < 16*u5-4*l239 < p_hi


@lru_cache(None)
def approx_cos(x):
    """Approximate cos(pi*x) by a rational, after reducing modulo 2."""
    y = p_hi * ((x+1) % 2 - 1)
    return sum((-1)**i*y**(2*i)/factorial(2*i) for i in range(10))


def term(h, period):
    total = 0
    for n in range(period):
        k = sum(((n-(q-1)//2) % q)*(period//m)
                for q, m in ((3, 3), (5, 15), (7, 105)))
        total += approx_cos(F(h*(2*k+1), 2*period))*approx_cos(F(1-4*n, 6*h))
    return total / period


def check():
    eps = p_hi-p_lo + p_hi**20/factorial(20)
    prod_err = 2*eps + eps**2
    assert eps < F("0.000011") and prod_err < F("0.000023")
    subtotal = 0
    for h, period, lo, hi in [(5, 15, 163, 165), (7, 105, -9, -8), (35, 105, 226, 227)]:
        t = term(h, period)
        assert F(lo, 10000) < t-prod_err < t+prod_err < F(hi, 10000)
        subtotal += abs(t) + prod_err
        print(f"h={h:2}  Taylor mean={float(t):+.12f}  product error < 0.000023")
    assert subtotal < F(".041")

    s3 = F("1.732")
    q = 10001
    assert s3**2 < 3 and 3*58**2 > q > 100**2
    high = 5*p_hi**2/(12*s3) * F(4, 105)/(1-F(2, 11))
    speed = (p_hi/3)*(F(".00019")*58 + 2/(100*s3)
                      + F(".44")*p_hi/2 * F(32, 255255)/(1-F(2, 19)))
    assert high < F(".111") and speed < F(".024")
    upper = -3/(4*p_hi) + (p_hi/3)*(F(".111")+F(".041")) + F(".024")
    assert upper < F("-.05")
    print(f"(10) <= {float(high):.9f}, (11) <= {float(speed):.9f}")
    print(f"real-part sum <= {float(upper):.9f} < -0.05")


if __name__ == "__main__":
    check()
