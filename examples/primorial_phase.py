"""Full odd primorial wheels for the phase recursion and scaled power spectrum.

Run with Python 3 and NumPy. The phase e_M(t) is sampled BEFORE cell t.
The integer checks cover every cell of the six transitions, including the
final block that wraps around to e_M(M) = e_M(0). The FFT and Cauchy
comparisons are numerical diagnostics, not a proof of weak convergence.
"""

from dataclasses import dataclass
from math import atan, exp, pi, prod

import numpy as np


PRIMES = (3, 5, 7, 11, 13, 17, 19)
BLOCK = 1 << 17


def wheel(primes):
    """Return e_M and the number H of survivors, by an independent sieve."""
    M = prod(primes)
    mask = np.ones(M, dtype=np.int8)
    for q in primes:
        mask[q // 2::q] = 0  # q divides 2*t+1 exactly at these cells
    H = int(mask.sum(dtype=np.int64))
    assert H == prod(q-1 for q in primes) and H % 2 == 0
    e = np.empty_like(mask)
    e[0] = 1
    # All factors and products are +/-1, so int8 multiplication is exact.
    np.cumprod(1 - 2*mask[:-1], dtype=np.int8, out=e[1:])
    assert e[-1] * (1 - 2*int(mask[-1])) == 1
    return e, H


def check_step(old, new, p):
    """Test e_{Mp}(t)=e_M(t)e_M(floor((t+(p-1)/2)/p)) with periodic indices."""
    M = len(old)
    assert len(new) == M*p
    for a in range(0, len(new), BLOCK):
        t = np.arange(a, min(a+BLOCK, len(new)), dtype=np.int64)
        expected = old[t % M] * old[((t + p//2) // p) % M]
        np.testing.assert_array_equal(new[a:a+len(t)], expected)


def correlation_sum(e, h):
    """Exact cyclic sum of e(t)e(t+h) via the number of unequal signs."""
    M = len(e)
    h %= M
    if not h:
        return M
    changes = np.count_nonzero(e[:-h] != e[h:]) + np.count_nonzero(e[-h:] != e[:h])
    return M - 2*int(changes)


def limit_cdf(x):
    """Distribution of |omega| for the limiting Cauchy law of scale 2."""
    return 2/pi * atan(x/2)


@dataclass
class Profile:
    M: int
    H: int
    correlations: np.ndarray  # unnormalized exact sums, lags 0,1,...
    cdf: np.ndarray           # cumulative weights of |k|=0,1,...,(M-1)/2
    ks: float                 # maximum CDF error including left limits
    error: float              # spectral versus direct correlation at h=1

    @property
    def rho(self):
        return self.H/self.M

    @property
    def spacing(self):
        return 2*pi/self.H

    def mass(self, x):
        if x < 0:
            return 0.0
        return self.cdf[min(int(x/self.spacing), len(self.cdf)-1)]


def profile(e, H, s_max=3.0):
    M = len(e)
    assert M % 2 == 1
    rho = H/M
    sums = np.array([correlation_sum(e, h) for h in range(int(s_max/rho)+1)])
    assert sums[0] == M and sums[1] == M-2*H
    weights = np.abs(np.fft.rfft(e) / M)**2
    # M is odd. Each positive k has a distinct negative partner. DC is single.
    weights[1:] *= 2
    assert abs(weights.sum()-1) < 2e-12
    assert abs(weights[0] - (int(e.sum(dtype=np.int64))/M)**2) < 2e-14
    check = 0.0
    for a in range(0, len(weights), BLOCK):
        w = weights[a:a+BLOCK]
        k = np.arange(a, a+len(w), dtype=np.float64)
        check += float(np.sum(w * np.cos((2*pi/M)*k)))
    error = abs(check - sums[1]/M)
    assert error < 2e-12
    cdf = np.cumsum(weights, out=weights)
    assert abs(cdf[-1]-1) < 2e-11
    # A continuous increasing CDF has its worst error at a jump or just before.
    ks = 0.0
    for a in range(0, len(cdf), BLOCK):
        right = cdf[a:a+BLOCK]
        k = np.arange(a, a+len(right), dtype=np.float64)
        target = (2/pi) * np.arctan((pi/H)*k)
        ks = max(ks, float(np.max(right - target)),
                 float(target[0] - (cdf[a-1] if a else 0.0)))
        if len(right) > 1:
            ks = max(ks, float(np.max(target[1:] - right[:-1])))
    return Profile(M, H, sums, cdf, ks, error)


def profiles():
    """Recompute each wheel once. No saved spectral data are required."""
    old = None
    for i, p in enumerate(PRIMES, start=1):
        e, H = wheel(PRIMES[:i])
        if old is not None:
            check_step(old, e, p)
        old = e
        yield profile(e, H)


def main():
    rows = list(profiles())
    print("    M        H       rho    C(1)   exp(-2rho)   F(2)     F(4)    KS     pi/rho")
    for r in rows:
        print(f"{r.M:7d} {r.H:8d} {r.rho:9.6f} {r.correlations[1]/r.M:9.6f} "
              f"{exp(-2*r.rho):9.6f} {r.mass(2):9.6f} {r.mass(4):9.6f} "
              f"{r.ks:8.6f} {pi/r.rho:9.6f}")
    print(f"Cauchy |omega|: F(2)={limit_cdf(2):.6f}, F(4)={limit_cdf(4):.6f}")
    print("integer recurrence cells checked:", sum(r.M for r in rows[1:]))
    print(f"max FFT vs direct lag-one error: {max(r.error for r in rows):.3g}")


if __name__ == "__main__":
    main()
