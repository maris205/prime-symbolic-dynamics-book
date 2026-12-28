"""Uniform gain for the adjacent-scale return. Pure integer/rational arithmetic.

One grid spans [1,16] multiplicatively. Each endpoint sum is enclosed by
outward rounding; the continuity bound then covers all intermediate heights.
No sampling, NumPy or floating-point decisions are used in the proof.
"""
from fractions import Fraction as F
from math import isqrt

UNIT = 10**18
K, J, GRID = 512, 65536, 256


def power(a, b):
    """Floor of UNIT*(a/b)**(3/2) for positive integers a,b."""
    return isqrt(UNIT**2*a**3//b**3)


def table(n, sign=True, scale=1):
    lo, hi = [0], [0]
    for j in range(1, n+1):
        value = power(scale, j)
        pos = not sign or j % 2 == 1
        lo.append(lo[-1]+(value if pos else -value-1))
        hi.append(hi[-1]+(value+1 if pos else -value))
    return lo, hi


def make_prefix(n):
    """Bounds for 3/2 times the signed integral over j <= z*t, z=a/b."""
    low1, high1 = table(n)
    low2, high2 = table(n, scale=2)

    def prefix(a, b):
        left, right = min(n, a//b), min(n, 2*a//b)
        lo, hi = low2[right]-high1[left], high2[right]-low1[left]
        sign = (right % 2)-(left % 2)
        if sign:
            val = power(b, a)
            lo -= sign*val+(sign > 0)
            hi -= sign*val-(sign < 0)
        return lo, hi

    return prefix


def band(a, b, n, prefix):
    """Sum prefix(z) - prefix(z/4) over all z = 16**l * a/b."""
    while a >= 4*n*b:
        b *= 16
    while a < 4*n*b:
        a *= 16
    b *= 16
    lo, hi = 0, 0
    while 2*a >= b:
        x, y = prefix(a, b)
        u, v = prefix(a, 4*b)
        lo += x-v
        hi += y-u
        b *= 16
    return lo, hi


def at_grid(a, b, kmax, n, prefix):
    total_lo, total_hi = 0, 0
    for k in range(1, kmax+1):
        lo, hi = band(k*a, b, n, prefix)
        mult = power(1, k)
        total_lo += lo*(mult+(lo < 0))
        total_hi += hi*(mult+(hi > 0))
    return F(2*total_lo, 3*UNIT**2), F(2*total_hi, 3*UNIT**2)


def direct(a, b, kmax, n):
    """Independent check by clipping t for every (k,j) on a small grid."""
    lo = hi = 0
    for k in range(1, kmax+1):
        for j in range(1, n+1):
            y = F(a*k, b*j)
            while y >= 16:
                y /= 16
            while y < 1:
                y *= 16
            for x in (y, y/16):
                l, r = max(1, 1/x), min(2, 4/x)
                if l >= r:
                    continue
                l, r = F(l)/(k*j), F(r)/(k*j)
                val = power(r.numerator, r.denominator)-power(l.numerator, l.denominator)
                if j % 2 == 0:
                    val = -val
                lo += val-1
                hi += val+1
    return F(2*lo, 3*UNIT), F(2*hi, 3*UNIT)


def check():
    small = make_prefix(17)
    for a in range(4, 65):
        x, y = at_grid(a, 4, 13, 17, small)
        u, v = direct(a, 4, 13, 17)
        assert max(x, u) <= min(y, v)
    # Integral test for sum j^(-3/2), cutting at 16.
    _, upper = table(16, sign=False)
    Z = F(8, 3)
    assert F(upper[-1], UNIT)+F(1, 2) < Z
    prefix = make_prefix(J)
    minimum, arg, width = F(100), None, F(0)
    for exponent in range(4):
        for h in range(GRID):
            a, b = (GRID+h) << exponent, GRID
            lo, hi = at_grid(a, b, K, J, prefix)
            if lo < minimum:
                minimum, arg = lo, F(a, b)
            width = max(width, hi-lo)
    # Only the even-j tail can reduce the gain. The j>J tail here
    # is bounded by all integers. sqrt(2*K)=32, sqrt(J)=256.
    assert isqrt(2*K)**2 == 2*K and isqrt(J)**2 == J
    assert 8*36 < 17**2  # sqrt(8) < 17/6
    tail = F(11, 9)*Z*(F(1, isqrt(2*K))+F(2, isqrt(J)))
    between = 3*Z**2/(2*GRID)
    lower = minimum-tail-between
    assert lower > F(1, 4)
    assert F(1, 4) / (F(17, 6)*F(11, 9)*Z**2) > F(1, 100)
    print(f"grid={4*GRID}, min at {arg}, min >= {float(minimum):.9f} (rounded)")
    print(f"max arithmetic enclosure width {float(width):.3g}")
    print(f"tail <= {float(tail):.9f}, between <= {float(between):.9f} (rounded)")
    print(f"certified lower bound {lower} (about {float(lower):.9f})")
    print("G > 1/4, hence leading variance gain > 1 percent")


if __name__ == "__main__":
    check()
