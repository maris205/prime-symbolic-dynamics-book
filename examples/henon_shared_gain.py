"""Limiting cross term for the two shared-prime modes, nu=1.

H(T) gives the positive magnitude of the extra variance reduction in
the specified normalization. This is a quadrature for the limiting
integral, not a full finite-height simulation or a rigorous enclosure.

Python >=3.10, NumPy. Run with --check to refine all numerical grids.
"""
from math import pi, sqrt

import numpy as np

if __package__:
    from .henon_dual_cycle import shear
else:
    from henon_dual_cycle import shear


C = .5
HITS = (1, 0, 2, 0)
PHASES = np.linspace(0., 4., 97)


def ordinary(terms=64):
    """Ordinary contribution with zeta(3/2) via Euler's eta transform."""
    coeff = np.arange(1, terms+1, dtype=float)**(-1.5)
    eta = 0.
    for n in range(terms):
        eta += coeff[0]*2.**(-n-1)
        coeff = coeff[:-1]-coeff[1:]
    zeta = eta/(1-2**(-.5))
    return sqrt(C)/pi**2*(2/3)*(2**1.5-1)*2**(-3.5)*(1-2**(-.5))*zeta**2


def _pairs(x, nv, angles, direct):
    """J_r(x), rows indexed by r modulo four. Both factors use the same V."""
    v, w = np.polynomial.legendre.leggauss(nv)
    theta = np.arange(angles)/angles
    values = np.empty((4, len(x)))
    fields = [shear(h, (v[:, None]+1)/2, theta) for h in range(3)]
    for start in range(0, len(x), 128):
        s = slice(start, start+128)
        def mode(h, k, scale):
            phase = scale*x[s, None, None]*fields[h]
            if direct:
                return np.exp(1j*(phase-2*pi*k*theta)).mean(axis=-1)
            return np.fft.fft(np.exp(1j*phase), axis=-1)[..., k]/angles
        left = [mode(h, 2, .25) for h in range(3)]
        right = [mode(h, 1, .5) for h in range(3)]
        for r, h in enumerate(HITS):
            mixed = left[h]*right[HITS[(r+1) % 4]].conj()
            phase = np.exp(-1j*pi*(1+h)/3)
            values[r, s] = ((phase*mixed).real*(w/2)).sum(axis=1)
    return values


def gains(phases=PHASES, *, order=16, nv=12, angles=32, direct=False):
    """Compute H for a NumPy array of phases, with exact t integration."""
    phases = np.asarray(phases, dtype=float)
    T = phases.reshape(-1) % 4
    g, wg = np.polynomial.legendre.leggauss(order)
    # At t=1 or t=2 a level changes only for x=2**(integer-2*T).
    # The support has log2 width <1, so at most one such knot is inside.
    split = np.exp2(np.ceil(np.log2(.75)+2*T)-2*T)
    knots = np.sort(np.stack([np.full_like(T, .75), np.ones_like(T),
                              np.minimum(split, 1.25), np.full_like(T, 1.25)]), axis=0)
    lo, hi = knots[:-1, :, None], knots[1:, :, None]
    x = (lo+hi)/2+(hi-lo)*g/2
    pairs = _pairs(x.ravel(), nv, angles, direct).reshape((4,)+x.shape)
    phase = T[:, None]+.5*np.log2(C*x/2)
    if direct:
        # Alternative order of summation: intersect each level with [1,2].
        total = np.zeros_like(x)
        for r in range(-3, 5):
            enter = np.exp2(2*(r-T[:, None]))*2/(C*x)
            width = np.clip(4*enter, 1., 2.)**1.5-np.clip(enter, 1., 2.)**1.5
            total += width*pairs[r % 4]
    else:
        r = np.floor(phase).astype(int)
        mid = np.minimum(np.exp2(2*(r+1-phase)), 2.)**1.5
        first = np.take_along_axis(pairs, (r % 4)[None], axis=0)[0]
        second = np.take_along_axis(pairs, ((r+1) % 4)[None], axis=0)[0]
        total = (mid-1)*first+(2**1.5-mid)*second
    weights = (hi-lo)*wg/2*x**(-1.5)*(1-4*abs(x-1))
    scale = sqrt(C)/(16*2**1.5*pi**2)
    return (scale*(2/3)*(weights*total).sum(axis=(0, 2))).reshape(phases.shape)


def check(values):
    fine = gains(PHASES, order=32, nv=24, angles=64, direct=True)
    change = float(np.max(abs(values-fine)))
    assert change < 1.e-15 and np.all(fine > 0)
    assert abs(ordinary(48)-ordinary()) < 1.e-14
    print("Max absolute change on refinement:", change)


if __name__ == "__main__":
    from argparse import ArgumentParser
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    if args.check and not __debug__:
        parser.error("run --check without -O")
    values = gains()
    print("Ordinary contribution:", ordinary())
    for i in range(0, len(values), 24):
        print("T, H(T)", PHASES[i], values[i])
    for name, i in (("min", values.argmin()), ("max", values.argmax())):
        print("Grid", name, "T, H(T)", PHASES[i], values[i])
    if args.check:
        check(values)
