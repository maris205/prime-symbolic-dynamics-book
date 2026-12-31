"""Equal-rate vs. quadratic-rate shear in the first spatial sidebands.

One physical block at a time, alpha=1/4, nu=1, V=1/2, R=2 X^(3/2).
The squared norm here is the integral over 1 <= t <= 2 of
 |sum_i w_i exp(i beta sin(2 pi s_i)) sin(pi z_i(t))|^2 / X^(3/2).
Taking s_i = sqrt(X) Phi(1+i/X) changes the spatial rate. Neither this
quantity nor its ratio to the fixed-rate value is the full variance.

Run with Python >=3.10, NumPy, and assertions enabled.
"""
from math import pi, sqrt

import numpy as np

if __package__:
    from .henon_shear_windows import DEFAULT, _bessel, _block, _saddle
else:
    from henon_shear_windows import DEFAULT, _bessel, _block, _saddle


def _phi(u, lam):
    return u+.5*lam*(u-1)**2


def limit_ratio(lam):
    """Asymptotic energy ratio on [1,2], with beta held fixed and nonzero."""
    assert 0 <= lam <= .25
    lo, hi = 1., sqrt(2.)
    for _ in range(54):
        u = .5*(lo+hi)
        if u**2*(1+lam*(u-1)) < 2:
            lo = u
        else:
            hi = u
    return ((.5*(lo+hi))**3-1)/(2**1.5-1)


def _grid(a, size, nodes, beta, lam):
    """Evaluate fixed and chirped weights on the same midpoint grid.

    Each channel is a sum of real-weighted sines. Bin the coefficients
    at integer carrier frequencies and interpolate only the slowly
    varying phase correction at Chebyshev nodes.
    """
    X = len(a.slope)
    u = 1+np.arange(X)/X
    angle = 2*pi*sqrt(X)*np.stack([u, _phi(u, lam)])
    twist = beta*np.sin(angle)
    weights = a.weight*np.concatenate([np.cos(twist), np.sin(twist)])
    freq = np.rint(a.slope/2).astype(np.int64)
    assert 0 < freq[-1] <= freq[0] < size//2 and np.all(np.diff(freq) <= 0)
    starts = np.r_[0, np.flatnonzero(np.diff(freq))+1]
    bins = freq[starts]
    offset = a.slope/2-freq
    shift = freq/(2*size)
    x = (2*np.arange(size)+1.)/size-1
    modes = np.zeros((4, size//2+1), dtype=np.complex128)
    num, den = np.zeros((4, size)), np.zeros(size)
    for j in range(nodes):
        angle = pi*(j+.5)/nodes
        root = np.cos(angle)
        t = (3+root)/2
        y = a.slope*t
        z = np.sqrt((y-a.h)*(y+a.h))
        phase = 2*pi*(shift+offset*t-.5*a.h**2/(y+z))
        s, c = np.sin(phase), -np.cos(phase)
        for channel, w in zip(modes, weights):
            channel.real[bins] = np.add.reduceat(w*s, starts)
            channel.imag[bins] = np.add.reduceat(w*c, starts)
        factor = ((-1)**j*np.sin(angle))/(x-root)
        den += factor
        num += factor*np.fft.irfft(modes, n=size, axis=1)
    return (size/2)*(num[:2]+1j*num[2:])/den/X**.75


def _stationary(a, t, lam):
    """Positive sideband contribution, with finite width and end taper."""
    X = len(a.slope)
    kappa = .5-1.5/a.h
    theta = a.h**2/(4*X*t)
    assert 0 <= lam <= .25 and theta.max() <= .25
    # In u = sqrt(t)*v the root solves v^2 sqrt(D) Phi' = 1.
    # It is bracketed by 3/4 and 5/4 on this parameter range.
    v = np.ones_like(t)
    root_t = np.sqrt(t)
    for _ in range(8):
        D = 1-theta*v**2
        slope = 1+lam*(root_t*v-kappa/X-1)
        err = v**2*np.sqrt(D)*slope-1
        derivative = v*(3*D-1)*slope/np.sqrt(D)+v**2*np.sqrt(D)*lam*root_t
        v -= err/derivative
        assert v.min() >= .75 and v.max() <= 1.25
    u = root_t*v
    D = 1-theta*v**2
    pos = u-kappa/X
    assert np.max(abs(v**2*np.sqrt(D)*(1+lam*(pos-1))-1)) < 3.e-15
    # F(u)=t sqrt(D)/u + Phi(u-kappa/X); the two phase shifts are
    # +1/8 for the positive Hessian and -1/4 for the positive sine term.
    phase = sqrt(X)*(t*np.sqrt(D)/u+_phi(pos, lam))-.125
    curvature = t*(3*D-1)/(u**3*D**1.5)+lam
    assert curvature.min() > 0
    i = X*(pos-1)
    # Clipping also sets the amplitude to zero outside the physical block.
    s = np.clip(2*np.minimum(i+.5, X-.5-i)/a.L-.5, 0, 1)
    w = s**4*(35+s*(-84+s*(70-20*s)))
    return w*np.exp(2j*pi*phase)/(2*np.sqrt(curvature))


def _measure(a, size, nodes, beta, lam, verify=False):
    X = len(a.slope)
    t = 1+(np.arange(size)+.5)/size
    fixed, chirp = _grid(a, size, nodes, beta, lam)
    if verify:
        # Direct unbinned sums, writing s_i in powers of i rather than u.
        i = np.arange(X, dtype=float)
        twists = [np.exp(1j*beta*np.sin(2*pi*(X+i+.5*rate*i**2/X)/sqrt(X)))
                  for rate in (0., lam)]
        for j in (0, 1, size//4, size//2, 3*size//4, size-1):
            z = np.sqrt((a.slope*t[j])**2-a.h**2)
            w = a.weight*np.sin(pi*z)/X**.75
            np.testing.assert_allclose([fixed[j], chirp[j]],
                                       [(w*p).sum() for p in twists],
                                       atol=1.e-9, rtol=0)
        old_phase, old_amp = _saddle(a, t)
        np.testing.assert_allclose(_stationary(a, t, 0.),
                                   old_amp*np.exp(2j*pi*old_phase),
                                   rtol=0, atol=2.e-11)
    T = _stationary(a, t, lam)
    j1 = _bessel(1, beta)
    template = j1*(T-T.conj())

    def energy(s):
        return float(np.mean(abs(s)**2))

    base, observed, predicted = map(energy, (fixed, chirp, template))
    fit = abs(np.mean(chirp*template.conj()))**2/(observed*predicted)
    assert 0 <= fit <= 1+1.e-12
    return dict(fixed=base, chirp=observed, predicted=predicted, fit=fit,
                residual=energy(chirp-template)/observed, ratio=observed/base)


def windows(powers=DEFAULT, nodes=48):
    """Return rows keyed by b, X=2^(3b+1).

    fixed and chirp are measured energies. predicted is the finite-X
    chirped energy from the first two spatial sidebands. fit is the
    squared projection share and residual the relative squared error.
    ratio=chirp/fixed. limit and limit_ratio freeze each row's parameters
    before taking the infinite-size limit.
    """
    assert nodes >= 8 and nodes % 2 == 0
    rows = {}
    for b in powers:
        a = _block(b)
        X = len(a.slope)
        hits = sum((2*X+7) % p == 0 for p in (3, 5))
        beta, lam = (2+hits+.25)/10, (1+hits)/16
        ratio = limit_ratio(lam)
        limit = _bessel(1, beta)**2*(2**1.5-1)*ratio/6
        size = max(65536, 1 << (X.bit_length()//2+7))
        rows[b] = dict(X=X, R=2*X**1.5, h=a.h, L=a.L, samples=size, nodes=nodes,
                       hits=hits, beta=beta, lam=lam, limit_ratio=ratio, limit=limit,
                       **_measure(a, size, nodes, beta, lam))
    return rows


def check(rows):
    """Refine all observables and check selected speeds and raw sums."""
    from fractions import Fraction

    change = 0.
    assert abs(limit_ratio(0.)-1) < 1.e-14
    for b, row in rows.items():
        a = _block(b)
        X = row["X"]
        for i in (0, X//2, X-1):
            first = (X+i)*a.h-1
            exact = sum(Fraction(1, n) for n in range(first, first+a.h))
            assert abs(a.slope[i]/(row["R"]*float(exact))-1) < 2.e-15
        fine = _measure(a, 2*row["samples"], row["nodes"]+16,
                        row["beta"], row["lam"], verify=True)
        change = max(change, *(abs(v-row[k]) for k, v in fine.items()))
    assert change < 1.e-7
    return change


if __name__ == "__main__":
    from argparse import ArgumentParser

    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--powers", type=int, nargs="+", default=DEFAULT)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    rows = windows(args.powers)
    keys = "beta lam fixed chirp predicted fit residual ratio limit_ratio limit".split()
    print("b X", *keys, flush=True)
    for b, r in rows.items():
        print(b, r["X"], *(f"{r[k]:.10g}" for k in keys), flush=True)
    if args.check:
        err = check(rows)
        print(f"Checks passed. Largest change on grid refinement: {err:.3g}")
