"""Finite first-harmonic check for Fig. 11.56.1, using only the standard library.

Every offset and every argument of the translation multiplier is reduced over
the rationals before evaluating a trigonometric function. These are ideal
frequency coefficients, not a simulation of the spectral counting process.
"""
from cmath import exp
from dataclasses import dataclass
from fractions import Fraction as F
from math import fsum, gcd, isqrt, pi, prod, sin, sqrt

H = 16
LAYERS = range(9, H + 1)
THETA = F(2, 5)
L = 2**H + THETA
RHO = F(1, 64)
PREFIX = (89, 97, 101, 103, 107, 3, 5, 7, 11, 13, 17, 19)
PRIVATE = (127, 131, 137, 139, 149, 151, 157, 163)


def prime(n):
    if n < 2 or n % 2 == 0:
        return n == 2
    return all(n % i for i in range(3, isqrt(n) + 1, 2))


def previous_prime(bound):
    n = bound.numerator // bound.denominator
    while not prime(n):
        n -= 1
    return n


def unit(x):
    return exp(2j*pi*float(x % 1))


def translate(y, length):
    """Centre-preserving combination of the identity and a translation."""
    phase = unit(-length)
    return (unit((y-1)*length) - phase) / (1 - phase)


@dataclass(frozen=True)
class Band:
    h: int
    g: int
    c: int
    count: int
    energy: float
    control: float
    filtered: float
    bound: float
    largest_multiplier: float
    worst_error: float
    merged: float
    profile: tuple


def band(h):
    g = prod(PREFIX[:h-4])*PRIVATE[h-9]
    d = 2**(H-h)
    c = previous_prime(g*d/L)
    a = F(g, c)
    assert 2**h < a < 2**(h+1) and gcd(g, c) == 1
    assert c > max(PREFIX + PRIVATE)
    assert translate(F(1), L) == 1
    lo, hi = a*(1-RHO), a*(1+RHO)
    first, stop = lo.numerator//lo.denominator + 1, -(-hi.numerator//hi.denominator)
    base, control, filtered, merged, errors, multipliers, profile = ([] for _ in range(7))
    for k in range(first, stop):
        y = F(k*c, g)
        assert 0 < abs(y-1) < RHO
        weight = float(1 - abs(y-1)/RHO)
        value = weight*(unit(y/2) - 1)/(4*sqrt(float(a)))
        # The other branch reads the integer angle k*c with opposite sign.
        anchor = k*c
        assert F(anchor, g) == y and anchor % c == 0
        opposite = weight*(1 - unit(F(anchor, 2*g)))/(4*sqrt(float(a)))
        merged.append(abs(value + opposite)**2)

        # Verify both the centred complex multiplier and the stable sine formula.
        delta = k*(c*L/g-d)
        assert ((y-1)*L - (delta-THETA)).denominator == 1
        mag = abs(sin(pi*float(delta))/sin(pi*float(THETA)))
        errors.append(abs(abs(translate(y, L)) - mag))
        multipliers.append(mag)
        mass = abs(value)**2
        base.append(mass)
        control.append(mass*abs(translate(y, F(1, 2)))**2)
        filtered.append(mass*mag**2)
        profile.append((float((y-1)/RHO), value.real, opposite.real))

    # No endpoint rounding: the right endpoint of the open interval is excluded.
    bound = pi*float((stop-1)*abs(c*L/g-d))/sin(pi*float(THETA))
    assert max(multipliers) <= bound*(1 + 1e-14)
    assert max(errors) < 1e-14 and fsum(merged) == 0
    return Band(h, g, c, stop-first, fsum(base), fsum(control), fsum(filtered),
                fsum(base)*bound**2, max(multipliers), max(errors),
                fsum(merged), tuple(profile))


def compute():
    assert len(set(PREFIX + PRIVATE)) == len(PREFIX + PRIVATE)
    assert all(prime(n) for n in PREFIX + PRIVATE)
    rows = [band(h) for h in LAYERS]
    assert len(set(row.c for row in rows)) == len(rows)
    for i, x in enumerate(rows):
        for y in rows[:i]:
            # The first positive grid intersection lies outside the window.
            assert F(x.c*y.c, gcd(x.g, y.g)) > 1 + RHO
    assert sum(r.count for r in rows) == 4080
    return rows


def main():
    if not __debug__:
        raise SystemExit("Enable assertions to run the checks.")
    rows = compute()
    print("h G C count energy control filtered bound max|multiplier|")
    for row in rows:
        print(row.h, row.g, row.c, row.count, row.energy, row.control,
              row.filtered, row.bound, row.largest_multiplier)
    print("distinct frequencies", sum(row.count for row in rows))
    for name in ("energy", "control", "filtered", "bound", "merged"):
        print(name, fsum(getattr(row, name) for row in rows))
    print("residual ratio", fsum(r.filtered for r in rows)/fsum(r.energy for r in rows))
    print("maximum error in the two multiplier formulas", max(r.worst_error for r in rows))


if __name__ == "__main__":
    main()
