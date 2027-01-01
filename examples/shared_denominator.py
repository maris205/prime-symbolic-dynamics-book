"""Ideal ternary translations at one repeated denominator.

The coherent sum includes the original copy. Its multiplier is not divided
by the number of words. Only the Fejer diagnostic divides by M^2. All grid
endpoints and projection identities use integers or exact fractions.
No finite-height spectral variance is computed here.
"""
from argparse import ArgumentParser
from collections import Counter
from decimal import Decimal, localcontext
from fractions import Fraction as Q
from itertools import product
from math import ceil, gcd, isqrt, prod

import numpy as np


C = 10_000_019
G = 2**61-1
X = Q(1, 1024)
L = 8
M = 3**L
U = 3*(round(1/(Q(201, 200)*X)/3-Q(1, 2))+Q(1, 2))
TAU = U/(3*C)
J0 = ceil(Q(101, 100)*C*X)


def coefficients(depth):
    """Multiplicity of each digit sum, in ascending order."""
    row = [1]
    for _ in range(depth):
        new = [0]*(len(row)+2)
        for i, a in enumerate(row):
            for j in range(3):
                new[i+j] += a
        row = new
    return row


def envelope(ratio):
    """One step at x = ratio*X for the two small-x bands."""
    h = float(U*X)*np.asarray(ratio)
    return abs(4*np.sin(np.pi*(1+h)/3)*np.sin(np.pi*(1-h)/3))


def multiplier(j, depth):
    """Stable |F_j|; keep 1-u*j/C exact until conversion to radians."""
    denominator = U.denominator*C
    n = (U.numerator*np.asarray(j, dtype=np.int64)) % (3*denominator)
    a = np.sin(np.pi*((denominator-n)/(3*denominator)))
    b = np.sin(np.pi*((denominator+n)/(3*denominator)))
    return abs(4*a*b)**depth


def band(divisor):
    lo = X/divisor
    hi = Q(101, 100)*lo
    j = np.arange(ceil(C*lo), int(C*hi)+1, dtype=np.int64)
    return j, multiplier(j, 1)


def fejer(J, counts):
    """Normalised Fejer sum via the 2*L+1 shift classes, including repeats."""
    J = np.asarray(J, dtype=float)
    a = np.asarray(counts, dtype=float)
    r = np.arange(1, len(a))
    t = float(TAU)*r
    weights = np.correlate(a, a, mode="full")[len(a):]
    kernel = (np.sinc(J[..., None]*t)/np.sinc(t))**2
    return (a@a + 2*np.sum(kernel*weights, axis=-1))/a.sum()**2


def nested_primes():
    """First M-1 primes above C. They specify distinct prefix products P."""
    top = C+200_000
    block = bytearray(b"\x01")*(top-C)
    for p in range(2, isqrt(top)+1):
        first = (-C-1) % p
        block[first::p] = bytes(len(range(first, len(block), p)))
    primes = [C+1+i for i, ok in enumerate(block) if ok][:M-1]
    assert len(primes) == M-1
    return primes


def check_lifts():
    """Assign one depth per word; check numerator, angle and height identities."""
    assert all(C % p for p in range(2, isqrt(C)+1))
    primes = nested_primes()
    prefix = 1
    q = C*prod(primes)
    k = int(G*X/C)+1
    j = ceil(C*X)
    angular = k*q
    winding, order, period = q, k, G
    for i, p in enumerate(primes, 1):
        winding, rem = divmod(winding, p)
        assert rem == 0 and gcd(p, G*C) == 1
        order *= p
        period *= p
        prefix *= p
        assert period == prefix*G and order == prefix*k
        assert order*j*G == k*j*period
        if i <= 3 or i % 256 == 0 or i == M-1:
            assert order*winding == angular
    assert winding == C
    # All roots here have a common spatial location. Test the normalised
    # mean at multiples and nonmultiples independently of the large depths.
    phi = Q(1, 7)
    for p in (1, 2, 3, 7, 13, 31):
        n = np.arange(1, 4*p+1)
        numer = np.arange(p)*phi.denominator+phi.numerator
        denom = p*phi.denominator
        phase = ((n[:, None]*numer) % denom)/denom
        observed = np.exp(2j*np.pi*phase).mean(axis=1)
        expected = np.where(n % p == 0, np.exp(2j*np.pi*(n//p)*float(phi)), 0.)
        np.testing.assert_allclose(observed, expected, atol=2.e-15, rtol=0)


def decimal_polynomial(j, counts):
    """Independent 72-digit evaluation of the symmetric digit-sum polynomial."""
    with localcontext() as ctx:
        ctx.prec = 72
        pi = Decimal("3.141592653589793238462643383279502884197169399375105820974944592307816406")
        arg = (int(j)*TAU) % 1
        x = 2*pi*arg.numerator/arg.denominator
        term = cosine = Decimal(1)
        for k in range(1, 90):
            term *= -x*x/((2*k)*(2*k-1))
            cosine += term
        # After removing the central unit phase, equal coefficients at
        # +/-h contribute 2*a_h*cos(h*x). Do not use a ternary power here.
        centre = len(counts)//2
        value = Decimal(counts[centre])
        prev, cur = Decimal(1), cosine
        for a in counts[centre+1:]:
            value += 2*a*cur
            prev, cur = cur, 2*cosine*cur-prev
        return float(abs(value))


def compute():
    target, t = band(1)
    lower, a = band(8)
    levels = np.arange(L+1)
    counts = coefficients(L)
    return dict(target=target, lower=lower, t=t, a=a, levels=levels,
                maximum=t.max()**levels, minimum=a.min()**levels,
                counts=counts, floor=sum(v*v for v in counts)/M**2)


def check(data):
    check_lifts()
    assert C*TAU == Q(679, 2) and U == Q(2037, 2)
    assert U*X < 1 < U*X*Q(101, 100)
    for depth in data["levels"].tolist():
        counts = coefficients(depth)
        words = Counter(map(sum, product(range(3), repeat=depth)))
        assert counts == [words[i] for i in range(2*depth+1)]
        assert sum(counts) == 3**depth and sum(counts[::2])-sum(counts[1::2]) == 1
    counts = data["counts"]
    j = np.r_[data["target"], data["lower"], C]
    exact = np.array([decimal_polynomial(n, counts) for n in j])
    rel = max(abs(multiplier(j, L)/exact-1))
    assert rel < 1.e-13
    assert data["t"].max() <= max(envelope([1, 1.01])) < .02
    assert data["a"].min() >= envelope(1.01/8) > 2.93
    assert data["floor"] >= 1/M
    for J in (1, 64, 1024, J0, 32768, 131072):
        positive = np.arange(1, J, dtype=np.int64)
        direct = (1+2*np.sum((1-positive/J)*(multiplier(positive, L)/M)**2))/J
        assert abs(direct-fejer(J, counts)) < 1.e-13
        assert direct >= data["floor"]-1.e-14
    print("Checks passed. Max relative error vs 72-digit polynomial:", rel)


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    if args.check and not __debug__:
        parser.error("run --check without -O")
    data = compute()
    print("C, X, u, tau, depth, copies:", C, X, U, TAU, L, M)
    print("continuous target upper, lower-band minimum:",
          max(envelope([1, 1.01])), envelope(1.01/8))
    for label in ("target", "lower"):
        band_j = data[label]
        print(label, "j_min, j_max, count:", band_j[0], band_j[-1], len(band_j))
    print("depth, max on target, min on lower band, centre")
    for depth in data["levels"]:
        print(depth, data["maximum"][depth], data["minimum"][depth], 1)
    print("digit counts:", data["counts"])
    print("Fejer J, value, repeated-shift floor, universal floor:",
          J0, fejer(J0, data["counts"]), data["floor"], 1/M)
    if args.check:
        check(data)
