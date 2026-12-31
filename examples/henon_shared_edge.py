"""Two ways of sharing a sieve coordinate between consecutive levels.

At alpha=1/7, nu=1, take the first physical blocks of X=2**r and 2X
groups. Project onto the shared positive U frequency and a signed
Fourier mode of the spatial offset. Suppress each waveform coefficient
C_j(k epsilon) so the reported phase belongs to the transport alone.
Return complex coherence int S1 conj(S2)/(norm(S1)*norm(S2)) on [1,2].

windows() uses true harmonic speeds and averages the endpoint tables.
Only odd addresses in the left block and even addresses in the right
block use the shared prime p_r. templates() instead tests the product
periods p_(r-1)*p_r and p_r*p_(r+1) by stationary phase at large r.
The templates are not lattice sums. Neither experiment measures the
full variance. Python >=3.10, NumPy, assertions enabled.
"""
from math import comb, pi, sqrt

import numpy as np

if __package__:
    from .henon_chirp_lock import _energy
    from .henon_mobile_period import _hits, _physical, _slow, prime
else:
    from henon_chirp_lock import _energy
    from henon_mobile_period import _hits, _physical, _slow, prime


DEFAULT = (10, 12, 14, 16, 18)
LARGE = tuple(range(40, 81, 2))


def _e(turns):
    return np.exp((2j*pi)*turns)


def _series(power, k, b, R, size, refine):
    """Projected lattice series for one parity, on a closed height grid."""
    h, _, w, slope = _physical(power, refine)
    N = len(w)
    j = 2//k
    # k=1 reads odd n at level r. k=2 reads even n at level r+1.
    keep = slice(k % 2, None, 2)
    n = N+np.arange(N, dtype=np.int64)[keep]
    assert np.all(n % 2 == k % 2)
    u = n/N
    base = j*_slow(_hits(N), u)
    offsets = (base,) if k == 1 else (base, 2*_slow(_hits(N//2), u))
    waves = [w[keep]*_e(j*(n % b)/b+p)/k for p in offsets]

    # Round the carrier in k*z/2 to an integer. Interpolate only the
    # residual after summing equal frequencies and applying the FFT.
    speed = k*R*slope[keep]
    width = k*h
    assert speed[-1] > width
    freq = np.rint(speed/2).astype(np.int64)
    assert 0 < freq[-1] <= freq[0] < size//2 and np.all(np.diff(freq) <= 0)
    starts = np.r_[0, np.flatnonzero(np.diff(freq))+1]
    bins = freq[starts]
    offset = speed/2-freq
    modes = np.zeros((len(waves), size), complex)
    x = 2*np.arange(size+1)/size-1
    num, den = np.zeros((len(waves), size+1), complex), np.zeros(size+1)
    nodes = 48 if refine else 32
    for i in range(nodes):
        angle = pi*(i+.5)/nodes
        root = np.cos(angle)
        t = (3+root)/2
        y = speed*t
        z = np.sqrt((y-width)*(y+width))
        phase = 2*pi*(offset*t-width**2/(2*(y+z)))
        positive = np.sin(phase)-1j*np.cos(phase)
        for channel, wave in zip(modes, waves):
            channel[bins] = np.add.reduceat(wave*positive, starts)
            channel[-bins] = np.add.reduceat(wave*positive.conj(), starts)
        grid = np.fft.ifft(modes)
        factor = ((-1)**i*np.sin(angle))/(x-root)
        num[:, :size] += grid*factor[:size]
        num[:, size] += grid[:, 0]*factor[size]
        den += factor
    data = num*(size/2)/den
    if refine:
        # Sum over all addresses with an explicit parity indicator.
        idx = np.arange(N, dtype=np.int64)+N
        mask = (idx+k) % 2 == 0
        for aligned, series in enumerate(data):
            hits = _hits(N//2 if aligned else N)
            p = idx/N+(1+hits)*((idx-N)/N)**2/32
            wave = w*mask*_e(j*idx/b)*_e((2 if aligned else j)*p)/k
            for s in (0, 1, size//4, size//2, 3*size//4, size):
                z = np.sqrt((R*(1+s/size)*slope)**2-h*h)
                direct = np.sum(wave*np.sin(pi*k*z))
                np.testing.assert_allclose(series[s]/sqrt(N*b), direct/sqrt(N*b),
                                           atol=2.e-9, rtol=0)
    return data


def _rho(left, right):
    """Composite Boole integration of the complex cross term."""
    v = left*right.conj()
    weighted = (7*(v[0]+v[-1])+32*v[1::2].sum()
                +12*v[2::4].sum()+14*v[4:-1:4].sum())
    cross = 2*weighted/(45*(len(v)-1))
    return complex(cross/sqrt(_energy(left)*_energy(right)))


def windows(powers=DEFAULT, refine=False):
    """Odd/even readout. The two pairs (k,j) are (1,2) and (2,1)."""
    rows = {}
    for r in powers:
        assert 8 <= r <= 19
        X, b = 1 << r, prime(r)
        R = 4.4*X**2/b
        size = max(4096, 1 << int(np.ceil(np.log2(32*2.2*X/b)))) << int(refine)
        left, = _series(r, 1, b, R, size, refine)
        raw, aligned = _series(r+1, 2, b, R, size, refine)
        rows[r] = dict(b=b, size=size, raw=_rho(left, raw), aligned=_rho(left, aligned))
    return rows


def _shape(r):
    """First physical block at level r. Return width, relative taper length."""
    index = r+(r-1)//6
    assert index-index//7 == r and index-1-(index-1)//7 < r
    return 2 << (index//7), 2.**min(-1, 23*index//28-r)


def entrance(r):
    """Maximum Rt/v_n in each product-period block, attained at t=2, n=N."""
    a, b, X = prime(r-1), prime(r), 1 << r
    R = 4.4*X**2/(a*a*b)
    def maximum(level):
        h = _shape(level)[0]
        return 2*R/h*sum(1/(h*(1 << level)-1+i) for i in range(h))
    return maximum(r), maximum(r+1)


def _delta(t, R, k, h, delta):
    """Full width phase in turns from Section 12.207, equations (1)-(2)."""
    theta = .5*(k*h)**2/(delta*R*t)
    assert np.all((0 <= theta) & (theta <= .1))
    v = np.ones_like(theta)
    for _ in range(6):
        root = np.sqrt(1-theta*v*v)
        v -= (v*v*root-1)*root/(v*(2-3*theta*v*v))
    # Stable even when v rounds to 1 and the original P(theta)-2 to 0.
    diff = (v-1)**2/v-theta*v/(1+np.sqrt(1-theta*v*v))
    return np.sqrt(.5*R*delta*t)*diff


def _taper(u, span):
    s = np.clip(2*np.minimum(u-1, 2-u)/span-.5, 0., 1.)
    return sum(comb(13, i)*s**i*(1-s)**(13-i) for i in range(7, 14))


def templates(powers=LARGE, order=64):
    """Product-period leading term with the finite endpoint tapers retained.

    (k,j)=(a,2),(2c,1), winding numbers 2c,a. Only the common positive
    stationary branch is retained. Use the leading addresses and grid
    shifts from Section 12.257, with the exact stationary width phases.
    """
    grid, weights = np.polynomial.legendre.leggauss(order)
    rows = {}
    for r in powers:
        assert r >= 40 and r % 2 == 0
        a, b, c = (prime(r+i) for i in (-1, 0, 1))
        X = 1 << r
        R = 4.4*X**2/(a*a*b)
        delta = 2/b
        h, span = _shape(r)
        hh, span2 = _shape(r+1)
        knots = {1., 2.}
        for scale, width in ((1, span), (c/a, span2)):
            for d in (.25*width, .75*width):
                for u in (1+d, 2-d):
                    t = (u/scale)**2/1.1
                    if 1 < t < 2:
                        knots.add(t)
        starts = sorted(knots)
        energy = np.zeros(2)
        cross = np.zeros(2, dtype=complex)
        for lo, hi in zip(starts, starts[1:]):
            t = (lo+hi)/2+(hi-lo)*grid/2
            wt = weights*(hi-lo)/2*np.sqrt(t)
            u, v = np.sqrt(1.1*t), (c/a)*np.sqrt(1.1*t)
            wl, wr = _taper(u, span), _taper(v, span2)
            slow = 2*_slow(_hits(X), u)-_slow(_hits(2*X), v)
            # Under alignment P_right(v)=2*P_left(a*v/c), so slow=0.
            phase = (_delta(t, R, a, h, delta)-_delta(t, R, 2*c, hh, delta)
                     -1/(a*b)+1/(2*b*c))
            energy += [wt @ (wl*wl), wt @ (wr*wr)]
            product = wt*wl*wr*_e(phase)
            cross += [product @ _e(slow), product.sum()]
        raw, aligned = cross/sqrt(energy.prod())
        rows[r] = dict(a=a, b=b, c=c, h=h, hh=hh, raw=complex(raw), aligned=complex(aligned))
    return rows


def _check_width(r):
    """Independently use decimal bisection and the original P(theta)-2."""
    from decimal import Decimal as D, localcontext
    with localcontext() as ctx:
        ctx.prec = 65
        a, b, c = (prime(r+i) for i in (-1, 0, 1))
        R = D("4.4")*D(1 << (2*r))/(a*a*b)
        delta = D(2)/b
        worst = 0.
        for k, h in ((a, _shape(r)[0]), (2*c, _shape(r+1)[0])):
            for t in (D(1), D("1.375"), D(2)):
                theta = D((k*h)**2)/(2*R*delta*t)
                lo, hi = D(1), D("1.2")
                for _ in range(210):
                    v = (lo+hi)/2
                    if v*v*(1-theta*v*v).sqrt() < 1:
                        lo = v
                    else:
                        hi = v
                ref = (R*delta*t/2).sqrt()*(v+(1-theta*v*v).sqrt()/v-2)
                est = _delta(float(t), float(R), k, h, float(delta))
                worst = max(worst, abs(est/float(ref)-1))
        return worst


def check(data, stationary):
    fine = windows(data.keys(), refine=True)
    other = templates(stationary.keys(), order=128)
    def change(rows, refs):
        return max(abs(row[key]-refs[r][key])
                   for r, row in rows.items() for key in ("raw", "aligned"))
    lattice = change(data, fine)
    template = change(stationary, other)
    width = max(_check_width(r) for r in stationary)
    assert lattice < 1.e-6 and template < 1.e-11 and width < 1.e-12
    assert all(entrance(r)[1] < 1 for r in (14, 16, 18, 20))
    return lattice, template, width


if __name__ == "__main__":
    from argparse import ArgumentParser
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    if args.check and not __debug__:
        parser.error("run --check without -O")
    print("Product periods, r and maximum Rt/v_n for the two blocks")
    for r in (14, 16, 18, 20, 22):
        print(r, *entrance(r))
    data, stationary = windows(), templates()
    for tag, rows in (("Parity lattice", data), ("Product stationary template", stationary)):
        print(tag, "r, raw, |raw|, aligned, |aligned|")
        for r, row in rows.items():
            print(r, row["raw"], abs(row["raw"]), row["aligned"], abs(row["aligned"]))
    if args.check:
        print("Max absolute changes (lattice, template) and relative width error:",
              check(data, stationary))
