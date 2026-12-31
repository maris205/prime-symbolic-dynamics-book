"""Lock the first harmonic of X groups to the second of 2X groups.

alpha=1/12, nu=1, R=2 sqrt(2) X**1.5. The half-turn between the two
angular coefficients gives the difference S_A-S_B. The two local
energies here use X**(-3/4) for both amplitudes, before the common
factor 2/pi^2 for angular variances. No other harmonics are counted.

Python >=3.10, NumPy, assertions enabled.
"""
from math import comb, pi, sqrt

import numpy as np


DEFAULT = (4, 7, 10, 13, 16, 19)
ORDER = 11  # least n >= 3 with 1 - 1/12 - n/16 < 1/4


def _taper(length, L):
    """Integer beta CDF S_n, via the binomial tail (positive summands)."""
    i = np.arange(length//2, dtype=float)
    s = np.clip(2*(i+.5)/L-.5, 0., 1.)
    w = np.zeros_like(s)
    n = 2*ORDER+1
    for j in range(ORDER+1, n+1):
        w += comb(n, j)*s**j*(1-s)**(n-j)
    return np.r_[w, w[::-1]]


def _block(r, k, verify):
    """k=1 for A and k=2 for B. Use the earliest block at each level."""
    X = 1 << r
    R = 2*sqrt(2)*X**1.5
    level = r+k-1
    m = level+(level-1)//11
    assert m-m//12 == level and m-1-(m-1)//12 < level
    h = 2 << (m//12)
    length = k*X
    assert h*length == 2 << m
    L = 1 << min(level-1, 43*m//48)
    w = _taper(length, L)
    labels = np.arange(h*length-1, 2*h*length-1, dtype=float)
    slope = R*(1/labels).reshape(length, h).sum(axis=1)
    if verify:
        from fractions import Fraction as F
        assert np.all((w >= 0) & (w <= 1+1.e-14))
        for i in (0, L//3, L//2, length//2, length-1):
            start = h*(length+i)-1
            ref = R*float(sum(F(1, start+j) for j in range(h)))
            assert abs(slope[i]/ref-1) < 2.e-15
            d = min(2*i+1, 2*(length-i)-1)
            s = min(1, max(0, F(d, L)-F(1, 2)))
            # Independent integral of a^n (1-a)^n on [0,s].
            def primitive(x):
                return sum((-1)**j*comb(ORDER, j)*F(x)**(ORDER+j+1)/(ORDER+j+1)
                           for j in range(ORDER+1))
            assert abs(w[i]-float(primitive(s)/primitive(1))) < 1.e-14
    return h, L, w, slope


def _signal(r, k, lam, size, nodes, verify=False):
    X = 1 << r
    h, L, weight, slope = _block(r, k, verify)
    u = 1+np.arange(k*X)/(k*X)
    angle = 2*pi*sqrt(k*X)*(u+.5*lam*(u-1)**2)
    # B is identical in both experiments. k*beta is .45 on both sides.
    rates = np.array([sqrt(2), 1.] if k == 1 else [1.])
    beta = .45/k
    psi = k*beta*np.sin(rates[:, None]*angle)
    weights = (weight/k)*np.concatenate([np.cos(psi), np.sin(psi)])
    freq = np.rint(k*slope/2).astype(np.int64)
    assert 0 < freq[-1] <= freq[0] < size//2 and np.all(np.diff(freq) <= 0)
    assert slope[-1] > h
    starts = np.r_[0, np.flatnonzero(np.diff(freq))+1]
    bins = freq[starts]
    modes = np.zeros((len(weights), size//2+1), complex)
    offset = k*slope/2-freq
    x = 2*np.arange(size+1)/size-1
    num = np.zeros((len(weights), size+1))
    den = np.zeros(size+1)
    for j in range(nodes):
        angle = pi*(j+.5)/nodes
        root = np.cos(angle)
        t = (3+root)/2
        y = slope*t
        z = np.sqrt((y-h)*(y+h))
        # Separate nearest integer carrier and interpolate its residual.
        phase = 2*pi*(offset*t-k*h*h/(2*(y+z)))
        s, c = np.sin(phase), -np.cos(phase)
        for channel, w in zip(modes, weights):
            channel.real[bins] = np.add.reduceat(w*s, starts)
            channel.imag[bins] = np.add.reduceat(w*c, starts)
        factor = ((-1)**j*np.sin(angle))/(x-root)
        grid = np.fft.irfft(modes, n=size)
        num[:, :size] += factor[:size]*grid
        num[:, size] += factor[size]*grid[:, 0]
        den += factor
    re, im = np.split(num, 2)
    signal = (size/(2*X**.75))*(re+1j*im)/den
    if verify:
        # Independently evaluate the original complex sums at six heights.
        i = np.arange(k*X, dtype=float)
        s0 = (k*X+i+.5*lam*i*i/(k*X))/sqrt(k*X)
        phases = np.exp(1j*k*beta*np.sin(2*pi*rates[:, None]*s0))
        for j in (0, 1, size//4, size//2, 3*size//4, size):
            z = np.sqrt((slope*(1+j/size))**2-h*h)
            raw = (weight/(k*X**.75))*np.sin(k*pi*z)
            direct = np.sum(phases*raw, axis=1)
            np.testing.assert_allclose(signal[:, j], direct, rtol=0, atol=1.e-9)
    return signal, h, L


def _energy(s):
    """Composite Boole quadrature on [1,2]."""
    y = abs(s)**2
    assert (len(y)-1) % 4 == 0
    total = 7*(y[0]+y[-1])+32*y[1::2].sum()+12*y[2::4].sum()+14*y[4:-1:4].sum()
    return float(2*total/(45*(len(y)-1)))


def _row(r, size, nodes, verify=False):
    X = 1 << r
    hits = sum((2*X+7) % p == 0 for p in (3, 5))
    lam = (1+hits)/16
    (a, free), h1, L1 = _signal(r, 1, lam, size, nodes, verify)
    (b,), h2, L2 = _signal(r, 2, lam, size, nodes, verify)
    ea, eb, ef = map(_energy, (a, b, free))
    joint, free_joint = _energy(a-b), _energy(free-b)
    return dict(X=X, R=2*sqrt(2)*X**1.5, h=(h1, h2), L=(L1, L2),
                lam=lam, samples=size, nodes=nodes, a=ea, b=eb, free_a=ef,
                joint=joint, ratio=joint/(ea+eb), control=free_joint/(ef+eb))


def windows(powers=DEFAULT, nodes=32):
    """Keyed by r=log2(X). ratio uses Phi_A=sqrt(2) Phi_B, control Phi_A=Phi_B."""
    assert nodes >= 8 and nodes % 2 == 0
    return {r: _row(r, max(4096, 1 << ((r+1)//2+5)), nodes) for r in powers}


def check(rows):
    """Refine height and interpolation grids; also verify raw speeds and weights."""
    change = 0.
    for r, row in rows.items():
        fine = _row(r, row["samples"]*2, row["nodes"]+16, verify=True)
        for key in ("a", "b", "free_a", "joint", "ratio", "control"):
            change = max(change, abs(row[key]-fine[key]))
    assert change < 1.e-7
    return change


if __name__ == "__main__":
    from argparse import ArgumentParser

    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--powers", type=int, nargs="+", default=DEFAULT)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    rows = windows(args.powers)
    keys = "lam a b joint ratio free_a control".split()
    print("r X h L", *keys, flush=True)
    for r, row in rows.items():
        print(r, row["X"], row["h"], row["L"], *(f"{row[k]:.10g}" for k in keys), flush=True)
    if args.check:
        err = check(rows)
        print(f"Checks passed. Largest change on refinement: {err:.3g}")
