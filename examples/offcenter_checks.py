"""Check reduced ratios, common grids, lifts and rough numerators in sections 12.354–362."""
from fractions import Fraction
from math import gcd, lcm, ceil, isqrt, pi
from itertools import combinations_with_replacement
import cmath


def hit(K, t, n, T, C, M):
    """Test angular and spatial indices at t/K by rational division."""
    k = Fraction(T*n*t, C*K)
    j = Fraction(n*M*C, T)
    return k.denominator == j.denominator == 1


def rough(K, width, Q):
    primes = [n for n in range(2, Q) if all(n % j for j in range(2, isqrt(n)+1))]
    return [ell for ell in range(1, width+1) if all((K+ell) % p for p in primes)]


def support(T, C, D):
    a = Fraction(T, C)
    return {Fraction(k, 1)/a for k in range(1, ceil(D*a))
            if any(abs(Fraction(k, 1)/a - n) < Fraction(1, 64)
                   for n in range(1, D))}


def grids():
    ratios = [(t, c) for t in (1, 5, 11, 35, 55, 77, 385)
              for c in (1, 2, 4, 5, 7, 8, 11, 13, 19, 23) if gcd(t, c) == 1]
    D = 5
    waves = {(t, c): support(t, c, D) for t, c in ratios}
    tested = 0
    for (t, c), (u, v) in combinations_with_replacement(ratios, 2):
        common = waves[t, c] & waves[u, v]
        g, m = gcd(t, u), lcm(c, v)
        assert common == support(g, m, D)
        assert m < D*g or not common
        tested += 1
    return tested


def addresses():
    tested = passed = 0
    for K in (11, 35, 77):
        for ell in range(-9, 10):
            t = K + ell
            if gcd(t, K) != 1:
                continue
            for T in sorted({1, 5, 11, 35, 77, K, 3*K, 13*K}):
                for C in range(1, 35):
                    if gcd(T, C) != 1:
                        continue
                    for M in sorted({K, 3*K, 13*K, 385, 3*13*K}):
                        observed = hit(K, t, 1, T, C, M)
                        predicted = T % K == M % T == t % C == 0
                        assert observed == predicted
                        tested += 1
                        passed += observed
    return tested, passed


def roots():
    K, p, C, D = 101, 103, 7, 4
    H = p*K
    hits, tested, zeros, worst = [], 0, 0, 0.
    for ell in range(-40, 41):
        for n in range(1, D+1):
            observed = hit(K, K+ell, n, H, C, H)
            assert observed == ((K+ell) % C == 0)
            if n == 1 and ell > 0 and observed:
                hits.append(ell)
    assert all(t-s >= C for s, t in zip(hits, hits[1:]))
    assert len(hits) <= 1 + 39//C and not hit(K, K, 1, H, C, H)
    for j in range(-3*p, 3*p+1):
        v = Fraction(j*C, H)
        exact = (K*v/C).denominator == 1
        response = sum(cmath.exp(2j*pi*float((K*v*s) % 1))
                       for s in range(p))/p
        worst = max(worst, abs(response-int(exact)))
        tested += 1
        zeros += not exact
    assert worst < 1.e-12
    return hits, tested, zeros, worst


def sieve():
    count = 0
    for K in (101, 10007, 101*103*107*109*113, 2**127-1):
        for Q in (7, 13, 31, 53):
            offsets = rough(K, 4096, Q)
            for ell in offsets:
                assert all((K+ell) % C for C in range(2, Q))
            count += len(offsets)
    return count


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Checks require assertions enabled.")
    print("frequency equations (tested, matched)", addresses())
    print("grid intersections", grids())
    print("offsets, lifts, zeros, maximum error", roots())
    print("rough offsets", sieve())
    print("K=101 Q=13 W=40", rough(101, 40, 13))
