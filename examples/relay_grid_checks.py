"""Finite Fourier and lifting identities for the recursive relay (Python 3.10+, NumPy).

The angular law is checked at integer harmonics. The separate grid test
evaluates its signed coefficients times the exact rational-offset envelopes.
It does not approximate the full variance or sample an infinite phase table.
"""
from math import gcd
import numpy as np


D, DEPTH = 4, 4
ORDERS = range(1, D+4)
OFFSETS = range(-3, 4)
# Add successively older primes. The first two are shared by all nodes.
PRIMES = (61, 59, 53, 47, 43, 41, 37, 31, 29, 23, 19, 17, 13, 11)


def e(x):
    return np.exp(2j*np.pi*x)


def law_checks():
    """Quadrature has no aliasing for the integer harmonics tested here."""
    x = (np.arange(97)+.5)/97
    eta = (np.arange(101)+.5)/101
    kernel = sum((-1)**(n+1)*np.cos(2*np.pi*n*x[:, None])*np.cos(2*np.pi*n*eta)
                 for n in range(1, D+1))/D
    coeff = {}
    error = 0.
    for sigma in (-1, 1):
        density = 1+sigma*kernel
        assert density.min() >= -1.e-14
        assert np.max(abs(density.mean(axis=1)-1)) < 1.e-14
        for n in ORDERS:
            expected = sigma*(-1)**(n+1)/(4*D) if n <= D else 0.
            for sign in (-1, 1):
                value = (density*e(sign*n*eta-n*x[:, None])).mean()
                error = max(error, abs(value-expected))
                coeff[sigma, n, sign] = value
    assert error < 1.e-13
    return coeff, error


def chains():
    """Three contiguous chains in one globally nested list of short periods."""
    K = PRIMES[0]*PRIMES[1]
    result = []
    for i, factor in enumerate(PRIMES[2:]):
        if i % DEPTH == 0:
            result.append([])
        previous = K
        K *= factor
        F = (K//10 if not result[-1] else previous*(factor//10))
        assert 0 < F < K and (not result[-1] or F % previous == 0)
        result[-1].append((K, F))
    assert K > 2**53 and len(result) == 3 and all(len(c) == DEPTH for c in result)
    return result


def residue(a, q):
    """Centered residue divided by q. All modular operations use Python ints."""
    r = a % q
    return (r-q if 2*r > q else r)/q


def beta(F, a, q):
    """Average of e(j*a/q) over 0 <= j < F, with stable geometric sums."""
    if a % q == 0:
        return 1.+0j
    return (np.expm1(2j*np.pi*residue(F*a, q)) /
            (F*np.expm1(2j*np.pi*residue(a, q))))


def lift(previous, F, d, a, q):
    """Average over j + previous*u, explicitly summing every lift u."""
    roots = [residue(a*previous*u, q) for u in range(d)]
    value = beta(F, a, q)*e(np.array(roots)).mean()
    # On small grids also sum every shifted point without using factorization.
    if F*d <= 50000:
        points = np.fromiter((residue(a*(j+previous*u), q)
                              for u in range(d) for j in range(F)), float)
        assert abs(value-e(points).mean()) < 1.e-13
    return value


def grid_checks(coeff):
    groups = chains()
    nodes = [node for group in groups for node in group]
    rays = hits = lifts = blocked = 0
    lift_error = telescope_error = endpoint_error = 0.
    for i, (source, _) in enumerate(nodes):
        for n in ORDERS:
            for offset in OFFSETS:
                for sign in (-1, 1):
                    # tau = n*(1 + offset/source). Only its signed fractional
                    # part enters the integer grid. Never round tau to a float.
                    a, q = sign*n*offset, source
                    denom = q//gcd(q, a)
                    assert denom == (1 if offset == 0 else source)
                    rays += 1
                    total = 0j
                    positive, negative = coeff[1, n, sign], coeff[-1, n, sign]
                    for group in groups:
                        partial = 0j
                        for step, (K, F) in enumerate(group):
                            if K % denom:
                                continue
                            hits += 1
                            partial += positive*beta(F, a, q)
                            if step:
                                previous, width = group[step-1]
                                lifted = lift(previous, width, K//previous, a, q)
                                expected = 0j
                                if previous % denom == 0:
                                    expected = beta(width, a, q)
                                else:
                                    blocked += 1
                                lift_error = max(lift_error, abs(lifted-expected))
                                lifts += 1
                                partial += negative*lifted
                        last, width = group[-1]
                        terminal = positive*beta(width, a, q) if last % denom == 0 else 0j
                        telescope_error = max(telescope_error, abs(partial-terminal))
                        total += partial

                    # Earlier chains miss. Later terminal widths contain source.
                    if offset == 0:
                        expected = len(groups)*positive
                    elif (i+1) % DEPTH == 0:
                        expected = positive*beta(nodes[i][1], a, q)
                        if n <= D:
                            assert abs(expected) > 1.e-6
                    else:
                        expected = 0j
                    endpoint_error = max(endpoint_error, abs(total-expected))
    assert blocked > 0 and max(lift_error, telescope_error, endpoint_error) < 1.e-12
    return (rays, hits, lifts, blocked), (lift_error, telescope_error, endpoint_error)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled.")
    coefficients, err = law_checks()
    counts, errors = grid_checks(coefficients)
    print("Phase coefficients and max error:", len(coefficients), err)
    print("Rays, hits, lifts, predecessor misses:", *counts)
    print("Max lift, chain and total endpoint errors:", *errors)
