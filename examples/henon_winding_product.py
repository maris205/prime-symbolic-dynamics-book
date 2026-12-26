"""Checks for Sections 12.184-12.189. Python >=3.10, NumPy.

The finite wheels illustrate exact identities, not the enormous stage sizes
in the asymptotic theorem. No spectral zeros or fitted return parameters.
"""
from cmath import exp, pi
from fractions import Fraction as F
from itertools import product
from math import gcd, isqrt, prod

import numpy as np


def henon_baker(x, y, a, q, theta):
    u = (1-a*x*x-y) % 1
    strip = int(q*u)
    return (q*u+theta) % 1, (x+strip)/q


def inverse(s, t, a, q, theta):
    v = (q*t) % 1
    u = ((s-theta) % 1+int(q*t))/q
    return v, (1-a*v*v-u) % 1


def check_maps():
    # Include cuts and denominators not commensurate with the strips.
    count = 0
    for q, den in product((1, 2, 3, 5, 15, 77), (9, 10, 15)):
        a0 = F(51, 50)
        par = (a0+F(1, q), q, F(2, 7))
        for i, j in product(range(den), repeat=2):
            v, y = F(i, den), F(j, den)
            z = henon_baker(v, y, *par)
            assert inverse(*z, *par) == (v, y)
            assert henon_baker(*inverse(v, y, *par), *par) == (v, y)
            assert z[0] == (q*((1-a0*v*v-y) % 1)-v*v+par[2]) % 1
            count += 1
    return count


def phase(d, primes, tags, modulus):
    return pow(d, -1, modulus)*sum(tags[p] for p in primes if d % p == 0) % modulus


def char(label, modulus):
    return exp(2j*pi*(label % modulus)/modulus)


def check_aliases():
    """Compare exact angle selection, height matching and modular readout.

    Enumerate all possible hit sets, including a residual label still
    divisible by a hit prime. Compute the same complex coefficient by
    summing on the selected harmonics and by multiplying local factors.
    """
    count = 0
    for J in (2, 3, 4, 5):
        primes = (29, 31, 37, 41, 43)
        P = prod(primes)
        tags = {p: i % (J-1)+1 for i, p in enumerate(primes)}
        divisors = [prod(p for p, take in zip(primes, bits) if take)
                    for bits in product((0, 1), repeat=len(primes))]
        for d in divisors:
            for b in (1, d):
                t = d*b
                assert gcd(t, P) == d
                for order in range(1, J+1):
                    target = order*(P//d)
                    direct = 0j
                    for d2 in divisors:
                        if target % (P//d2):
                            continue
                        k = target//(P//d2)
                        assert k*d == order*d2 and d2 % d == 0
                        f = d2//d
                        assert k == order*f and gcd(P, f*t) == d2
                        for b2 in (1, d, 2*b+1):
                            assert (k*t == order*d2*b2) == (b == b2)
                        diff = k*phase(d2, primes, tags, J)-order*phase(d, primes, tags, J)
                        expected = order*pow(d, -1, J)*sum(tags[p] for p in primes if f % p == 0)
                        assert (diff-expected) % J == 0
                        direct += char(diff, J)/k
                        count += 1
                    factors = prod(1+char(order*pow(d, -1, J)*tags[p], J)/p
                                   for p in primes if d % p)/order
                    assert abs(factors-direct) < 5e-15
    return count


def finite_product(stop=10**6):
    """J=3, no hits; report |product|/order without the height sine.

    For orders 1,2 both nonzero residues give squared modulus 1-1/p+1/p^2.
    The third order gives 1+1/p. Neither formula needs the full primorial.
    """
    assert stop >= 11
    prime = np.ones(stop+1, dtype=bool)
    for p in range(2, isqrt(stop)+1):
        if prime[p]:
            prime[p*p::p] = False
    ps = np.flatnonzero(prime[11:])+11
    u = 1./ps
    base = np.exp(.5*np.cumsum(np.log1p(u*(u-1))))
    third = np.exp(np.cumsum(np.log1p(u)))/3
    return ps, np.column_stack((base, base/2, third))


if __name__ == "__main__":
    print("Rational points (both inverses and angle):", check_maps())
    print("Exact matched harmonic incidences:", check_aliases())
    p, values = finite_product()
    print("limit prime_count amplitudes_1_2_3")
    for limit in (100, 1000, 10000, 100000, 1000000):
        n = p.searchsorted(limit, side="right")
        print(limit, n, *(f"{x:.8f}" for x in values[n-1]))
