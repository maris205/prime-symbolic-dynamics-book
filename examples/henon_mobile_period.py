"""Moving prime periods in the two-harmonic return, nu=1, alpha=1/7.

At X=2**r, M=p_r, R=2*A*X**2/M, measure one positive U frequency in
the first physical blocks of X and 2X groups. Their angular orders are
1 and 2, windings 2 and 1, and V**2=1/2. For a column of N groups at
period m and angular order k, the signal is

    sum w_n exp(i*k*F_n) sin(pi*k*z_n) / sqrt(N*m).

Endpoint tables are averaged. The scalar angular factor is omitted;
the relative complex correlation is independent of either normalization.
For the second column, compare m=p_(r+1) with a control m=p_r.
Neither the energy nor the correlation measures the full spectrum.

Python >=3.10, NumPy, assertions enabled.
"""
from math import ceil, comb, isqrt, pi, sqrt

import numpy as np

if __package__:
    from .henon_chirp_lock import _energy
    from .henon_dual_cycle import shear
    from .henon_repeat_lock import _block
else:
    from henon_chirp_lock import _energy
    from henon_dual_cycle import shear
    from henon_repeat_lock import _block


DEFAULT = (10, 12, 14, 16, 18)
V = sqrt(.5)


def prime(r):
    """One-based prime index; only small indices are needed here."""
    assert r >= 1
    primes = []
    n = 2
    while len(primes) < r:
        if all(n % p for p in primes if p <= isqrt(n)):
            primes.append(n)
        n += 1
    return primes[-1]


def _physical(power, verify):
    index = power+(power-1)//6
    assert index-index//7 == power and index-1-(index-1)//7 < power
    span = min(-1, 23*index//28-power)
    return _block(6, index, verify, span)


def _hits(N):
    return sum((2*N+7) % p == 0 for p in (3, 5))


def _slow(hits, u):
    return u+(1+hits)*(u-1)**2/32


def _template(hits, span, k, m, A, verify):
    """Poisson mass with the finite taper, A=k*R*m/(2*N**2)."""
    grid, quad = np.polynomial.legendre.leggauss(96 if verify else 48)
    knots = sorted({1+span*x for x in (.25, .75)} | {2-span*x for x in (.25, .75)})
    mass = 0.
    residues = np.arange(m)/m
    for j in range(1, ceil(2*A)):
        lo, hi = max(1., sqrt(A/j)), min(2., sqrt(2*A/j))
        if hi <= lo:
            continue
        parts = [lo]+[u for u in knots if lo < u < hi]+[hi]
        for left, right in zip(parts, parts[1:]):
            u = (left+right)/2+(right-left)*grid/2
            s = np.clip(2*np.minimum(u-1, 2-u)/span-.5, 0., 1.)
            w = sum(comb(13, i)*s**i*(1-s)**(13-i) for i in range(7, 14))
            turns = _slow(hits, u)[:, None]+residues
            angle = k*shear(hits, V, turns)
            dft = np.fft.fft(np.exp(1j*angle), axis=-1)/m
            if verify:
                for sign in (-1, 1):
                    ref = np.exp(1j*(angle-2*pi*sign*j*residues)).mean(axis=-1)
                    np.testing.assert_allclose(dft[:, sign*j % m], ref, rtol=0, atol=4.e-15)
            # Both height signs have stationary mass at t=j*u**2/A.
            pair = abs(dft[:, j % m])**2+abs(dft[:, -j % m])**2
            mass += (right-left)/(8*A)*(quad @ ((u*w)**2*pair))
    return float(mass)


def _waves(block, R, k, periods, size, verify):
    """Use a common carrier FFT for all periods at this angular order."""
    h, _, weight, slope = block
    N = len(weight)
    hits = _hits(N)
    n = N+np.arange(N, dtype=np.int64)  # The direct check squares n-N.
    u = n/N
    p = _slow(hits, u)
    signals = []
    for m in periods:
        angle = k*shear(hits, V, p+n % m/m)
        signals.append(weight*np.exp(1j*angle)/sqrt(N*m))
    speed = k*R*slope
    width = k*h
    assert speed[-1] > width
    carrier = np.rint(speed/2).astype(np.int64)
    assert 0 < carrier[-1] <= carrier[0] < size//2 and np.all(np.diff(carrier) <= 0)
    starts = np.r_[0, np.flatnonzero(np.diff(carrier))+1]
    bins = carrier[starts]
    offset = speed/2-carrier
    modes = np.zeros((len(periods), size), complex)
    x = 2*np.arange(size+1)/size-1
    num = np.zeros((len(periods), size+1), complex)
    den = np.zeros(size+1)
    # Interpolate the low-frequency residual, keeping the integer
    # carriers exact at every time sample, including the right endpoint.
    nodes = 32+16*int(verify)
    for i in range(nodes):
        angle = pi*(i+.5)/nodes
        root = np.cos(angle)
        t = (3+root)/2
        y = speed*t
        z = np.sqrt((y-width)*(y+width))
        phase = 2*pi*(offset*t-width**2/(2*(y+z)))
        residual = np.sin(phase)-1j*np.cos(phase)
        for channel, wave in zip(modes, signals):
            channel[bins] = np.add.reduceat(wave*residual, starts)
            channel[-bins] = np.add.reduceat(wave*residual.conj(), starts)
        values = np.fft.ifft(modes)
        factor = ((-1)**i*np.sin(angle))/(x-root)
        num[:, :size] += factor[:size]*values
        num[:, size] += factor[size]*values[:, 0]
        den += factor
    data = (size/2)*num/den
    if verify:
        # Rebuild the spatial phase from the two sines, and sum all
        # groups directly at six heights without carrier interpolation.
        for m, series in zip(periods, data):
            theta = 2*pi*((n % m)/m+n/N+(1+hits)*(n-N)**2/(32*N**2))
            raw = (7+hits)*np.sin(theta)+(4.5+hits)*np.sin(2*theta+pi*(1+hits)/3)
            wave = weight*np.exp(1j*k*raw/20)/sqrt(N*m)
            for i in (0, 1, size//4, size//2, 3*size//4, size):
                z = np.sqrt((R*(1+i/size)*slope)**2-h*h)
                direct = np.sum(wave*np.sin(pi*k*z))
                np.testing.assert_allclose(series[i], direct, rtol=0, atol=2.e-9)
    return data


def _coherence(a, b):
    """Absolute normalized inner product, composite Boole integration."""
    vals = a*b.conj()
    total = (7*(vals[0]+vals[-1])+32*vals[1::2].sum()
             +12*vals[2::4].sum()+14*vals[4:-1:4].sum())
    cross = 2*total/(45*(len(vals)-1))
    return float(abs(cross)/sqrt(_energy(a)*_energy(b)))


def _row(r, A, refine=False):
    assert 8 <= r <= 20 and 1.4 <= A <= 2
    X = 1 << r
    M, next_M = prime(r), prime(r+1)
    R = 2*A*X*X/M
    size = max(4096, 1 << ceil(np.log2(32*A*X/M))) << int(refine)
    first, second = (_physical(power, refine) for power in (r, r+1))
    assert len(first[2]) == X and len(second[2]) == 2*X
    a, = _waves(first, R, 1, (M,), size, refine)
    b, c = _waves(second, R, 2, (next_M, M), size, refine)
    mass = _energy(a)
    template = _template(_hits(X), first[1]/X, 1, M, A, refine)
    return dict(X=X, M=M, next_M=next_M, A=A, hits=_hits(X), h=first[0],
                end=first[1], size=size, mass=mass, template=template,
                relative=mass/template-1, coherence=_coherence(a, b),
                control=_coherence(a, c))


def windows(powers=DEFAULT, A=2.):
    """Rows keyed by r=log2 X. The control changes only the second period."""
    return {r: _row(r, A) for r in powers}


def check(rows):
    assert [prime(i) for i in range(1, 7)] == [2, 3, 5, 7, 11, 13]
    errors = dict.fromkeys(("mass", "template", "coherence", "control"), 0.)
    for r, row in rows.items():
        fine = _row(r, row["A"], refine=True)
        assert 0 <= fine["coherence"] <= 1 and 0 <= fine["control"] <= 1
        for key in errors:
            errors[key] = max(errors[key], abs(row[key]-fine[key]))
    assert errors["mass"] < 1.e-7 and errors["template"] < 1.e-12
    assert errors["coherence"] < 1.e-6 and errors["control"] < 1.e-6
    return errors


if __name__ == "__main__":
    from argparse import ArgumentParser
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--powers", type=int, nargs="+", default=DEFAULT)
    parser.add_argument("--height", type=float, default=2., help="A in [1.4, 2]")
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    if args.check and not __debug__:
        parser.error("run --check without -O")
    rows = windows(args.powers, args.height)
    print("r", *next(iter(rows.values())))
    for r, row in rows.items():
        print(r, *row.values(), flush=True)
    if args.check:
        print("Max changes on refinement:", check(rows))
