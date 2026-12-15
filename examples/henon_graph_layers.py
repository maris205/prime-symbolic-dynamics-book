"""Section 12.57: rational bounds for all prime layers at t=1/15.

Run under Python 3.10+ with assertions enabled. Enumerating small words
cross-checks the classification. The estimates include infinite tails.
"""
from fractions import Fraction as F
from itertools import combinations_with_replacement, product
from math import factorial, isqrt


def prime(n):
    return n >= 2 and all(n % r for r in range(2, isqrt(n)+1))


def check_words(limit=103):
    """Check which signed lengths add to zero before testing the hit residues."""
    primes = [p for p in range(3, limit+1, 2) if prime(p)]
    assert limit >= 13
    found = set()
    for r, s in combinations_with_replacement(primes, 2):
        if s < 7:
            continue
        n = sum(3*i+5*j+r*k+s*l == 0
                for i, j, k, l in product((-1, 1), repeat=4))
        if n:
            assert n == 2
            found.add((r, s))
    expected = {(3, 11), (5, 7), (5, 13)}
    expected.update((r, s) for r, s in combinations_with_replacement(primes, 2)
                    if r >= 7 and s-r in (2, 8))
    assert found == expected
    print(f"Signed four-step patterns with a third prime <= {limit}: {len(found)}")


def check_bounds():
    # Machin's formula and alternating series for atan(1/q).
    def atan(q):
        lo = sum(F((-1)**k, (2*k+1)*q**(2*k+1)) for k in range(4))
        return lo, lo+F(1, 9*q**9)

    l5, u5 = atan(5)
    l239, u239 = atan(239)
    assert F("3.14") < 16*l5-4*u239 < 16*u5-4*l239 < F(22, 7)
    # sin(2*pi/5)^2 = (5+sqrt(5))/8; sin(2*pi/3)^2 = 3/4.
    assert 0 < (8*F(".95")**2-5) and (8*F(".95")**2-5)**2 < 5
    assert F(3, 4) < F(".87")**2
    lead = 8*F("3.14")/(225*16)*(F(".95")/3-F(".87")/5)/225**2
    assert lead > F("1.96e-8")

    total = sum(F(1, q*q) for q in (3, 5, 7, 11, 13, 17))+F(1, 34)
    b, t = F(".22"), F(44, 105)
    assert total < b
    mixed = (F(24, 3**5*5**3*11**3)
             +F(24, 3**3*5**5)*(F(1, 7**3)+F(1, 13**3))
             +F(96, 3**3*5**3)*(F(1, 7**6)+F(1, 5*7**5)))
    quartic = mixed*t**4/factorial(4)
    assert quartic < F("2.8e-9")
    ratio = 2*t*b/5
    assert 0 < ratio < 1
    higher = (2*t)**6*b**4/(2*15*225*factorial(4)*(1-ratio))
    assert higher < F("5.3e-9")
    harmonics = 1+F(1, 3*6**3)
    residual = F("1.96e-8")-harmonics*(F("2.8e-9")+F("5.3e-9"))
    assert residual > F("1.1e-8")
    for label, value in (("Main lower bound", lead), ("Other quartic upper", quartic),
                         ("Order >= 6 upper", higher), ("Net lower bound", residual)):
        print(f"{label:21} {float(value):.10e}")
    print("All rational bounds passed.")


if __name__ == "__main__":
    check_words()
    check_bounds()
