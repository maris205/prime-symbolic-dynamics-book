"""Log-periodic complete variance, alpha=1/(D+1), nu=1.

Group the two pieces of each depth spectrum by the same primorial.
The k and l log phases are iid. The repeated-block fraction is a
circular correlation with their difference and a depth mixture.
Only the limiting formula is evaluated, not a finite-height lattice.
"""
from math import log2, sqrt
import numpy as np
if __package__:
    from .henon_growing_classes import _primes
else:
    from henon_growing_classes import _primes


def weights(terms=16):
    """Return the combined positive weights, log phases, S and B."""
    primes = [int(p) for p in _primes(terms+1)]
    mass, shift = [], []
    Q, S, B = 1, 0., 0.
    for p, nxt in zip(primes, primes[1:]):
        S += ((1-1/p)/Q)**2
        B += (1+1/sqrt(p)-2/p)/sqrt(Q)
        Q *= p
        mass.append(2*(1-1/nxt)/sqrt(Q))
        shift.append(.5*(log2(Q)-1))  # c = 1/2
    return np.array(mass), np.array(shift), S, B


def gate(x, D):
    """Weighted t-measure of floor(x + .5 log2 t) = 0 modulo D."""
    x = np.remainder(x, D)
    # At most one edge in the window, because .5 log2 t ranges over [0,.5].
    def cumulative(u):
        return np.expm1(np.log(8)*np.clip(u, 0., .5))/(2**1.5-1)
    return cumulative(1-x) + 1-cumulative(D-x)


def histogram(shift, weight, D, grid):
    ids = np.rint(grid*shift).astype(np.int64) % (D*grid)
    return np.bincount(ids, weight, minlength=D*grid)/weight.sum()


def repeat(D=6, grid=16384, cutoff=1048576, terms=16):
    """Normalized excess of the independent coefficient over F0."""
    assert D >= 3
    w, s, _, _ = weights(terms)
    z = np.arange(D*grid)/grid
    n = np.arange(1, cutoff+1, dtype=float)
    scale = histogram(.5*np.log2(n), n**-1.5, D, grid)
    depth = histogram(s, w, D, grid)
    g = np.fft.rfft(gate(z, D))
    return np.fft.irfft(g * np.fft.rfft(depth).conj() * abs(np.fft.rfft(scale))**2, n=len(z))


def profile(D=6, grid=16384, cutoff=1048576):
    """Phase, reduction in percent, independent normalized factor."""
    excess = repeat(D, grid, cutoff)
    _, _, S, B = weights()
    z = np.arange(D*grid)/grid
    return z, 100*(sqrt(2)-1)*S/(4*B*(1+excess)), 1+excess


def verify():
    # Check FFT orientation by summing the same rounded shifts directly.
    D, grid, limit, depth = 6, 32, 23, 5
    test = repeat(D, grid, limit, depth)
    w, s, _, _ = weights(depth)
    n = np.arange(1, limit+1, dtype=float)
    a = np.rint(.5*np.log2(n)*grid)/grid
    v = n**-1.5
    v /= v.sum()
    z = np.arange(len(test))/grid
    diff = a[:, None]-a[None, :]
    direct = np.zeros_like(test)
    for phase, mass in zip(np.rint(s*grid)/grid, w/w.sum()):
        values = gate(z[:, None, None]+phase+diff, D)
        direct += mass*(values*(v[:, None]*v[None, :])).sum(axis=(1, 2))
    np.testing.assert_allclose(test, direct, rtol=0., atol=3.e-14)
    w, _, S, B = weights()
    assert abs(w.sum()-B) < 1.e-9
    assert .37972 < S < .37973 and 2.0867 < B < 2.0872
    _, _, s8, b8 = weights(8)
    assert .37972411 < s8 < .37972412 and 2.08670 < b8 < 2.08671
    x, y, ratio = profile()
    _, coarse, _ = profile(grid=8192, cutoff=262144)
    change = max(abs(y[::2]-coarse))
    assert change < .01 and abs(ratio.mean()-7/6) < 1.e-12
    assert y.max() < 1.89 and y.min() > 1.11
    print("FFT versus direct:", max(abs(test-direct)))
    print("Largest change on refinement (percentage points):", change)
    print("Mean independent factor:", ratio.mean())


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    z, gain, factor = profile()
    _, _, S, B = weights()
    print("S, B, reduction of cycle averages (%):", S, B, 100*(sqrt(2)-1)*S/(4*B)*6/7)
    for i in range(0, len(z), len(z)//6):
        print("Phase, reduction (%), F/F0:", z[i], gain[i], factor[i])
    for name, i in (("min", gain.argmin()), ("max", gain.argmax())):
        print("Grid", name, z[i], gain[i])
    if args.check:
        if not __debug__:
            parser.error("run --check without -O")
        verify()
