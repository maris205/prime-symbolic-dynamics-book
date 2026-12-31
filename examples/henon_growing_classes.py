"""Energy in the first spatial period for the angular order k=1.

For b=p_r and 1<=j<=b, use the normalized DFT over s=0,...,b-1
of cos(2*pi*(q_s*U+eta_s)). Integrate its squared modulus over U.
E weights these coefficients by (b/j)**1.5. The low part ends at
floor(sqrt(b)). This is a one-period projection, not the full variance.

Compare distinct windings, nested primorial labels in address order,
and the exact expectation after uniformly permuting the same labels.
The sieve uses eta_s=d_s/7, q_s=p_(d_s+1), with d_s the largest i
such that the first i primes all divide s+1.

Python >=3.10, NumPy, assertions enabled.
"""
from itertools import permutations
from math import isqrt, pi, sqrt

import numpy as np


DEFAULT = (10, 20, 50, 100, 200, 500, 1000, 2000, 5000, 10000)
KEYS = ("distinct", "sieve", "shuffle")


def _primes(n):
    """First n primes by an elementary sieve, no prime table required."""
    bound = max(32, 8*n)
    while True:
        mask = np.ones(bound+1, bool)
        mask[:2] = False
        for p in range(2, isqrt(bound)+1):
            if mask[p]:
                mask[p*p::p] = False
        primes = np.flatnonzero(mask)
        if len(primes) >= n:
            return primes[:n]
        bound *= 2


def _labels(b, primes):
    product = 1
    labels = np.zeros(b, dtype=np.int64)
    products = [product]
    for p in primes:
        product *= int(p)
        products.append(product)
        if product > b:
            break
        labels[product-1::product] += 1
    assert products[-1] > b
    return labels, products


def _spectrum(labels):
    """Orthogonality of the positive integer windings removes all cross terms."""
    b = len(labels)
    masses = np.zeros(b)
    for d in range(labels.max()+1):
        c = np.fft.rfft(labels == d)/b
        # Real masks have even power spectra. Here b is odd.
        power = abs(c)**2
        masses += np.r_[power[1:], power[:0:-1], power[0]]/2
    return masses


def _shuffled(counts):
    b = int(sum(counts))
    dc = float(np.sum((counts/b)**2))/2
    # Nonzero frequencies have equal expected mass by exchangeability.
    return np.r_[np.full(b-1, (.5-dc)/(b-1)), dc]


def _row(r, primes, verify=False):
    b = int(primes[r-1])
    assert b >= 3
    labels, products = _labels(b, primes)
    counts = np.bincount(labels)
    masses = (np.full(b, .5/b), _spectrum(labels), _shuffled(counts))
    cut = isqrt(b)
    weight = (b/np.arange(1, b+1, dtype=float))**1.5
    data = dict(r=r, count=len(counts), cut=cut)
    for key, energy in zip(KEYS, masses):
        data[key] = float(np.sum(weight*energy))
        data["low_"+key] = float(np.sum(weight[:cut]*energy[:cut]))
    if verify:
        for energy in masses:
            assert abs(energy.sum()-.5) < 2.e-14
        assert np.all(counts == [b//a-b//c for a, c in zip(products, products[1:])])
        assert abs(data["distinct"]-sqrt(b)/2*np.sum(np.arange(1, b+1)**(-1.5))) < 1.e-11
        _verify_low(labels, products, weight[:cut], masses[1][:cut])
    return b, data


def windows(indices=DEFAULT, verify=False):
    """Return rows keyed by b, with r the one-based index of that prime."""
    indices = tuple(indices)
    assert min(indices) >= 2
    primes = _primes(max(16, max(indices)))
    return dict(_row(r, primes, verify) for r in indices)


def _verify_low(labels, products, weight, spectrum):
    """Check the first modes by geometric sums and a discrete derivative bound."""
    b = len(labels)
    j = np.arange(1, len(weight)+1, dtype=np.int64)

    def multiples(P):
        if P > b:
            return np.zeros(len(j), complex)
        count = b//P
        # Addresses s=P*l-1, 1<=l<=count. Reduce all turns before expm1.
        def diff(k):
            residue = (k*j+b//2) % b-b//2
            return np.expm1((-2j*pi/b)*residue)
        return np.exp((-2j*pi/b)*((P-1)*j % b))*diff(P*count)/diff(P)/b

    exact = np.zeros(len(j))
    for d, (a, c) in enumerate(zip(products, products[1:])):
        power = .5*abs(multiples(a)-multiples(c))**2
        exact += power
        indicator = labels == d
        n = np.arange(b+1, dtype=np.int64)
        prefix = (n//a-n//c)-n*(indicator.sum()/b)
        assert abs(prefix[-1]) < 1.e-9 and abs(prefix).max() <= 2.
        # For j != b the mask is a first difference of the centered prefix.
        cap = 2*pi**2*sqrt(len(j)/b)*np.var(prefix[:-1])
        assert np.sum(weight*power) <= cap+1.e-12
    np.testing.assert_allclose(weight*exact, weight*spectrum, rtol=2.e-9, atol=1.e-13)


def _verify_small():
    """Evaluate U and every spatial character explicitly on a small grid."""
    worst = 0.
    primes = _primes(16)
    for b in (5, 7, 11, 29):
        labels, _ = _labels(b, primes)
        chars = np.exp((-2j*pi/b)*np.outer(np.arange(1, b+1), np.arange(b)))/b
        for q, eta, target in (
            (np.arange(1, b+1), np.zeros(b), np.full(b, .5/b)),
            (primes[labels], labels/7, _spectrum(labels)),
            (primes[labels], labels/7+b/11, _spectrum(labels)),
        ):
            # The squared modulus has U degree at most 2*max(q).
            nodes = 2*int(max(q))+1
            values = np.cos(2*pi*(np.outer(np.arange(nodes)/nodes, q)+eta))
            result = np.mean(abs(values @ chars.T)**2, axis=0)
            worst = max(worst, float(max(abs(result-target))))
        if b <= 7:
            # Keep label multiplicities. Repeated permutations have equal weights.
            perms = np.array(list(permutations(labels)))
            result = sum(np.mean(abs((perms == d) @ chars.T)**2, axis=0)/2
                         for d in range(labels.max()+1))
            worst = max(worst, float(max(abs(result-_shuffled(np.bincount(labels))))))
    assert worst < 1.e-12
    return worst


def _harmonic(n):
    """H_n at exponent 3/2; use Euler-Maclaurin beyond the direct sum."""
    stop = min(n, 4096)
    value = float(np.sum(np.arange(1, stop+1)**(-1.5)))
    if stop < n:
        def primitive(x):
            return -2/sqrt(x)+.5*x**(-1.5)-.125*x**(-2.5)+(7/384)*x**(-4.5)
        value += primitive(n)-primitive(stop)
    return value


def limit(terms=24):
    """Truncated atomic spectrum of the masks at fixed primorial depth."""
    total, prev = 0., 1
    for p in _primes(terms):
        p = int(p)
        A = p*prev
        total += (_harmonic(A)+(p*p-2*p)*p**(-1.5)*_harmonic(prev))/(2*sqrt(A))
        prev = A
    return total


if __name__ == "__main__":
    from argparse import ArgumentParser
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    if args.check and not __debug__:
        parser.error("run --check without -O")
    rows = windows(verify=args.check)
    print("b", *next(iter(rows.values())))
    for b, row in rows.items():
        print(b, *row.values())
    print("Atomic series, 24 terms:", limit())
    if args.check:
        print("Max absolute change in the U and permutation checks:", _verify_small())
        assert abs(limit(32)-limit()) < 1.e-12
        print("Verified masks, Parseval, low-frequency sums and prefix bounds.")
