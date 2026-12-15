"""Shared sieve holes in the free odd frequency count (epsilon=c=1).

Enumerate every CRT prefix up to each indicated prime. Conditional moments
are integrated over the marginal code intervals by floating-point arithmetic.
The independent continuation is a separate comparison model. Python 3.10+,
NumPy, run without -O to retain the checks.
"""
from dataclasses import dataclass
from functools import lru_cache
from math import pi, sqrt

import numpy as np

from henon_crt_coupling import CUTOFF, series
from henon_crt_variance import HEIGHTS, odd_count, pair_variance, rows


DEPTHS = (3, 5, 7, 11, 13)


@dataclass(frozen=True)
class Report:
    z: int
    P: float  # Variance of the sum of conditional means.
    D: float  # Sum of the variances of the conditional means.
    independent: float  # Variance with independent uniform inputs.

    @property
    def cross(self):
        return self.P-self.D

    @property
    def refilled(self):
        return self.independent+self.cross


@lru_cache(None)
def prefix(z):
    """For {0,1}, return the word at each CRT hole and the interval ends."""
    primes = DEPTHS[:DEPTHS.index(z)+1]
    wheel = int(np.prod(primes))
    holes = np.arange(wheel)
    words = np.zeros(wheel, dtype=np.int64)
    widths = np.array([1], dtype=np.int64)
    for q in primes:
        # Order words lexicographically, 0=miss (left), 1=hit (right).
        words = 2*words+(holes % q < 2)
        widths = np.column_stack(((q-2)*widths, 2*widths)).ravel()
    assert widths.sum() == wheel and np.array_equal(np.bincount(words), widths)
    return words, np.r_[0, widths.cumsum()]/wheel


def thresholds(x, d, beta):
    """Insert a cut in U whenever one of the two branches crosses an odd mode."""
    slope = x/(d*(d+1))
    vmax = 2*beta/(1+sqrt(1+4*beta))
    cuts = []
    for base, sign in ((x/d, 1), (x/(d+1), -1)):
        lo, hi = sorted((base, base+sign*slope*vmax))
        # Positive odd indices 2*j+1 with threshold r_k between lo and hi.
        k = 2*np.arange(odd_count(lo), odd_count(hi))+1
        v = (np.hypot(k, 1/pi)-base)/(sign*slope)
        v = v[(v > 0) & (v < vmax)]
        cuts.append(v*(1+v)/beta)
    return np.concatenate(cuts)


def integrate(x, d, beta, cuts, ends):
    """Mean and variance in each prefix interval. Remove a fixed count first."""
    u = np.sort(np.concatenate((cuts, ends)))
    width = np.diff(u)
    mid = (u[:-1]+u[1:])/2
    v = 2*beta*mid/(1+np.sqrt(1+4*beta*mid))
    offset = x/(d*(d+1))*v
    counts = 2*(odd_count(x/d+offset)+odd_count(x/(d+1)-offset))
    counts -= counts[0]
    group = np.searchsorted(ends[1:-1], mid)
    mass = np.diff(ends)
    assert np.allclose(np.bincount(group, width), mass, atol=1e-14, rtol=0)
    means = np.bincount(group, width*counts)/mass
    variances = np.bincount(group, width*(counts-means[group])**2)/mass
    return means, variances


def scan(t):
    """Reports in DEPTHS order, at a single frequency threshold t."""
    x = t/(2*pi)
    assert x >= 1
    ds = rows(x)
    triple = series(ds, CUTOFF)
    data = []
    baseline = 0.
    for d, beta in zip(ds.tolist(), triple/(4*(1+triple))):
        cuts = thresholds(x, d, beta)
        ref = pair_variance(x, d, beta)
        if cuts.size:
            unconditional, _ = integrate(x, d, beta, cuts, np.array([0., 1.]))
            baseline += unconditional[0]
            data.append((d, beta, cuts, ref))
        else:
            assert ref == 0
    independent = sum(row[-1] for row in data)
    reports = []
    for z in DEPTHS:
        words, ends = prefix(z)
        total = np.zeros(len(words))
        # Given the previous wheel, the new hole is uniform over z choices.
        # Keep the jump (hit mean minus miss mean) in the two affected classes.
        previous = words[:len(words)//z]//2
        jumps = np.zeros((z, len(previous)))
        diagonal = residual = increase = 0.
        for d, beta, cuts, ref in data:
            means, variances = integrate(x, d, beta, cuts, ends)
            # A hole H hits {d,d+1} iff H-d hits {0,1} at this layer.
            conditioned = np.roll(means[words], d)
            total += conditioned
            between, within = conditioned.var(), variances[words].mean()
            diagonal += between
            residual += within
            assert abs(between+within-ref) < 1e-9
            diff = np.roll((means[1::2]-means[::2])[previous], d)
            jumps[d % z] += diff
            jumps[(d+1) % z] += diff
            increase += (2/z)*(1-2/z)*np.mean(diff**2)
        out = Report(z, total.var(), diagonal, independent)
        assert abs(total.mean()-baseline) < 1e-9
        assert abs(out.P+residual-out.refilled) < 1e-8
        prev_p = reports[-1].P if reports else 0.
        prev_d = reports[-1].D if reports else 0.
        assert abs(out.P-prev_p-jumps.var(axis=0).mean()) < 1e-8
        assert abs(out.D-prev_d-increase) < 1e-8
        reports.append(out)
    return reports


def check():
    for q in DEPTHS:
        h = np.arange(q)
        hit = h < 2
        for shift in range(q):
            overlap = 2*(shift == 0)+(shift in (1, q-1))
            assert (hit & np.roll(hit, shift)).sum() == overlap
    print("height    z  independent        P           D         P-D     refilled")
    for t in HEIGHTS:
        for r in scan(t):
            print(f"{t:8d} {r.z:2d}  {r.independent:11.6f} {r.P:11.6f} "
                  f"{r.D:11.6f} {r.cross:11.6f} {r.refilled:11.6f}")


if __name__ == '__main__':
    check()
