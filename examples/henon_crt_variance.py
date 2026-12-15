"""Variance of the *free* odd count, epsilon=c=1, z=997.

Integrate over independent continuous lifts, not a Monte Carlo sample.
Each pair contributes a step function of its carry amplitude. Only rows
with a possible threshold crossing need to be inspected. Python 3.10+, NumPy.
"""
from math import pi, sqrt

import numpy as np

from henon_crt_coupling import CUTOFF, series

HEIGHTS = (10_000, 40_000, 160_000, 640_000, 2_560_000, 10_240_000)


def rows(x):
    """Superset of odd d where X/r_k can hit a speed interval."""
    root = sqrt(x)
    early = np.arange(1, int(root)+1, 2, dtype=np.int64)
    k = np.arange(1, int(2*root)+2, 2)
    # d>sqrt(x), s>=d-1/4>sqrt(x)/2 for x>=1.
    centre = np.floor(x/np.hypot(k, 1/pi)).astype(np.int64)
    candidates = np.concatenate([early, centre, centre-1, centre+1])
    return np.unique(candidates[(candidates > 0) & (candidates % 2 == 1)])


def odd_count(z):
    return np.floor((1+np.sqrt(np.maximum(0., z*z-1/pi**2)))/2).astype(np.int64)


def pair_variance(x, d, beta):
    """The variance includes both signs of each odd Fourier frequency."""
    e = d+1
    slope = x/(d*e)
    limit = 2*beta/(1+sqrt(1+4*beta))

    def crossings(start, sign):
        end = start + sign*slope*limit
        lo, hi = sorted((start, end))
        k = np.arange(max(1, int(lo)-2), int(hi)+3)
        k = k[k % 2 == 1]
        v = (np.hypot(k, 1/pi)-start)/(sign*slope)
        return v[(v > 0) & (v < limit)]

    up = crossings(x/d, 1.)
    down = crossings(x/e, -1.)
    if not (up.size or down.size):
        return 0.
    cuts = np.concatenate((up, down))
    jumps = np.concatenate((np.ones(up.size), -np.ones(down.size)))
    order = np.argsort(cuts)
    v = np.r_[0., cuts[order], limit]
    probabilities = np.diff(v*(1+v)/beta)
    path = np.r_[0., 2*np.cumsum(jumps[order])]
    # Check the jump sizes by counting both branches at cell midpoints.
    mid = (v[1:]+v[:-1])/2
    counts = 2*(odd_count(x/d+slope*mid)+odd_count(x/e-slope*mid))
    mask = probabilities > 1e-10
    assert np.ptp((counts-path)[mask]) == 0
    assert probabilities.min() >= 0 and abs(probabilities.sum()-1) < 1e-12
    mean = np.sum(probabilities*path)
    return np.sum(probabilities*(path-mean)**2)


def variance(t, z=CUTOFF, full=False):
    x = t/(2*pi)
    assert x >= 1.
    ds = np.arange(1, int(x)+3, 2) if full else rows(x)
    s = series(ds, z)
    values = np.array([pair_variance(x, int(d), b)
                       for d, b in zip(ds, s/(4*(1+s)))])
    return values.sum(), np.count_nonzero(values)


if __name__ == '__main__':
    print('height   active rows  std.dev.     std.dev./T^.25')
    for t in HEIGHTS:
        var, active = variance(t)
        if t <= 40_000:
            total, count = variance(t, full=True)
            assert active == count and np.isclose(var, total, rtol=1e-12)
        print(f'{t:8d}   {active:7d}   {sqrt(var):11.6f}   {sqrt(var)/t**.25:.8f}')
