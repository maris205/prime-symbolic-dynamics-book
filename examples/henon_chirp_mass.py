"""Height mass of one positive wave for a constant, rising or folded rate.

nu=1, alpha=1/4, X=2**(3*b+1), R=2 X**1.5. The normalization is
Z=X**(-3/4) sum_n w_n exp(2 pi i (z_n/2+sqrt(X) Phi(n/X))).
The sharp intervals [0.8,5] and [1,2] count different fractions of
the limiting mass. These are not full angular counting variances.

Use Python >=3.10, NumPy, and assertions enabled.
"""
from math import pi, sqrt

import numpy as np

if __package__:
    from .henon_shear_windows import _block
else:
    from henon_shear_windows import _block


DEFAULT = (3, 4, 5)
NAMES = ("linear", "chirp", "fold")
LEFT, RIGHT = .8, 5.


def _phases(u):
    x = u-1
    return np.stack([u, u+3*x*x/32, u+3/32*(x-np.sin(12*pi*x)/(12*pi))])


def _heights(u):
    x = u-1
    return u**2*np.stack([np.ones_like(x), 1+3*x/16,
                          1+3/32*(1-np.cos(12*pi*x))])


def limit():
    """Mass of u^2 du pushed forward by t=u^2 Phi'(u) in the two windows."""
    # Even for the fold, t never reaches 2 before u=4/3. Use Phi'<=19/16
    # up to sqrt(32/19) and cos(12 pi (u-1))>=0 from there to 4/3.
    # On [4/3,sqrt(2)] t increases and above sqrt(2) it is at least 2.
    lo, hi = np.full(3, 4/3), np.full(3, sqrt(2.))
    for _ in range(54):
        mid = .5*(lo+hi)
        mask = np.diag(_heights(mid)) < 2
        lo, hi = np.where(mask, mid, lo), np.where(mask, hi, mid)
    assert np.max(abs(np.diag(_heights(hi))-2)) < 1.e-13
    return {key: dict(full=7/3, short=(u**3-1)/3, endpoint=u)
            for key, u in zip(NAMES, hi)}


def _grid(a, steps, nodes, verify):
    """Complex inverse FFT on a common grid with both endpoints included."""
    X = len(a.slope)
    # Each interval of length .1 contains steps equal subintervals.
    assert steps % 4 == 0 and nodes % 2 == 0
    M = 42*steps
    y = np.arange(M+1)/M
    t = LEFT+(RIGHT-LEFT)*y
    u = 1+np.arange(X)/X
    spatial = a.weight*np.exp(2j*pi*sqrt(X)*_phases(u))
    freq = .5*(RIGHT-LEFT)*a.slope
    bins = np.rint(freq).astype(np.int64)
    assert 0 < bins[-1] <= bins[0] < M//2 and np.all(np.diff(bins) <= 0)
    starts = np.r_[0, np.flatnonzero(np.diff(bins))+1]
    carrier = bins[starts]
    weights = spatial*np.exp(1j*pi*LEFT*a.slope)
    modes = np.zeros((len(NAMES), M), complex)
    num, den = np.zeros((len(NAMES), M+1), complex), np.zeros(M+1)
    for j in range(nodes):
        angle = pi*(j+.5)/nodes
        r = .5*(1+np.cos(angle))
        s = a.slope*(LEFT+(RIGHT-LEFT)*r)
        z = np.sqrt((s-a.h)*(s+a.h))
        # The fractional frequency and threshold correction vary slowly.
        residual = (freq-bins)*r-.5*a.h**2/(s+z)
        coeff = np.exp(2j*pi*residual)
        for channel, w in zip(modes, weights):
            channel[carrier] = np.add.reduceat(w*coeff, starts)
        grid = np.fft.ifft(modes)
        factor = ((-1)**j*np.sin(angle))/(y-r)
        den += factor
        num[:, :M] += factor[:M]*grid
        num[:, M] += factor[M]*grid[:, 0]
    waves = (M/X**.75)*num/den
    if verify:
        assert np.max(abs(t[[0, 2*steps, 12*steps, -1]]-[LEFT, 1, 2, RIGHT])) < 1.e-14
        for i in (0, 1, 2*steps, 7*steps, 12*steps, 21*steps, 39*steps, M):
            z = np.sqrt((a.slope*t[i])**2-a.h**2)
            direct = np.sum(spatial*np.exp(1j*pi*z), axis=1)/X**.75
            np.testing.assert_allclose(waves[:, i], direct, rtol=0, atol=2.e-9)
    return t, abs(waves)**2


def _integral(y, steps):
    # Composite Boole rule with step length 1/(10*steps).
    assert (len(y)-1) % 4 == 0
    total = 7*(y[0]+y[-1])+32*y[1::2].sum()+12*y[2::4].sum()+14*y[4:-1:4].sum()
    return total/(225*steps)


def _row(b, steps, nodes, verify=False, density=False):
    a = _block(b)
    X = len(a.slope)
    t, values = _grid(a, steps, nodes, verify)
    if density:
        return dict(t=t, **dict(zip(NAMES, values)))
    u = 1+np.arange(X)/X
    row = dict(X=X, R=2*X**1.5, steps=steps, nodes=nodes,
               target=np.mean((a.weight*u)**2))
    for key, y in zip(NAMES, values):
        row[key] = dict(full=_integral(y, steps),
                        short=_integral(y[2*steps:12*steps+1], steps))
    return row


def profiles(b=5, steps=512, nodes=96):
    """Squared moduli on the uniform t grid, for visualizing interference."""
    return _row(b, steps, nodes, density=True)


def windows(powers=DEFAULT, steps=512, nodes=96):
    """Rows by b with a taper reference and the full and short integrals."""
    return {b: _row(b, steps, nodes) for b in powers}


def check(rows):
    """Grid refinement, independent direct sums, and a pushforward check."""
    u = 1+(np.arange(1 << 18)+.5)/(1 << 18)
    ref = limit()
    for key, t in zip(NAMES, _heights(u)):
        assert t.min() >= 1 and t.max() < 5
        assert abs(np.mean(u**2*(t <= 2))-ref[key]["short"]) < 1.e-5
    error = 0.
    for b, row in rows.items():
        fine = _row(b, row["steps"]*2, row["nodes"]+32, verify=True)
        error = max(error, *(abs(fine[k][w]-row[k][w]) for k in NAMES
                              for w in ("full", "short")))
    assert error < 1.e-7
    return error


if __name__ == "__main__":
    from argparse import ArgumentParser

    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--powers", type=int, nargs="+", default=DEFAULT)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    rows = windows(args.powers)
    print("b X taper", *(f"{w}_{k}" for w in ("full", "short") for k in NAMES))
    for b, row in [*rows.items(), ("limit", limit())]:
        print(b, row.get("X", "-"), f"{row.get('target', 7/3):.10f}",
              *(f"{row[k][w]:.10f}" for w in ("full", "short") for k in NAMES))
    if args.check:
        err = check(rows)
        print(f"Checks passed. Largest change on refinement: {err:.3g}")
