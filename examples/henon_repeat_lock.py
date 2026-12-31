"""Harmonic tests around a repeated dyadic group count.

Use alpha=1/(d+1) and its j-th repeat X=2**(j*d). At central order m,
R=2 X**1.5/m, so the main sideband remains inside the t-window [1,2].
In the four blocks L=1,1,2,4 with L*X groups, use angular order k=L*m,
Phi_L=P/sqrt(L), beta_L=.45/L (the slice V**2=1/2), nu=1.
Ratios compare joint energy to the sum of separate energies *of the
same terms*. They do not measure the full counting variance.
Use --template for a separate large-X approximation, never a lattice sum.
In either mode --matched sets all four relative taper lengths to the
smallest of their original values, with no change to physical speeds.

Python >=3.10, NumPy, assertions enabled.
"""
from math import comb, pi, sqrt

import numpy as np

if __package__:
    from .henon_chirp_lock import _energy
else:
    from henon_chirp_lock import _energy


DEFAULT = ((12, 1), (16, 1), (18, 1), (7, 2))
TEMPLATE_CASES = ((18, 1), (6, 4), (6, 8), (6, 12), (6, 16))
RATIOS = ("inside", "first", "second", "fourth")


def _span_exponents(d, j, matched):
    """log2(end/n) for each block, computed with integer floors."""
    spans = [min(-1, (4*d-1)*b//(4*d+4)-(b-b//(d+1)))
             for b in range(j*(d+1)-1, j*(d+1)+3)]
    return [min(spans)]*4 if matched else spans


def _block(d, b, verify, span):
    """Exact integer block indices and widths; no level approximation."""
    level = b-b//(d+1)
    n = 1 << level
    h = 2 << (b-level)
    assert n*h == 2 << b
    # Section 12.201: least taper order is d for alpha=1/(d+1).
    end = 1 << (level+span)
    assert 0 < end <= 1 << min(level-1, (4*d-1)*b//(4*d+4))
    s = np.clip((2*np.arange(end)+1)/end-.5, 0., 1.)
    tail = np.zeros(end)
    for a in range(d+1, 2*d+2):
        tail += comb(2*d+1, a)*s**a*(1-s)**(2*d+1-a)
    weight = np.ones(n)
    weight[:end], weight[-end:] = tail, tail[::-1]
    start = h*(n+np.arange(n, dtype=float))-1
    slope = np.zeros(n)
    for a in range(h):
        slope += 1/(start+a)
    if verify:
        from fractions import Fraction as F
        assert np.all((weight >= 0) & (weight <= 1+2.e-14))
        assert 1-F(1, d+1)-F(3*d, 4*(d+1)) < F(1, 4)
        assert 1-F(1, d+1)-F(3*(d-1), 4*(d+1)) >= F(1, 4)
        # Integrate the polynomial directly, independently of the binomial tail.
        def primitive(t):
            return sum((-1)**a*comb(d, a)*t**(d+a+1)/(d+a+1)
                       for a in range(d+1))
        for i in (0, end//3, end//2, n//2, n-1-end//3, n-1):
            den = h*(n+i)-1
            exact = sum(F(1, den+a) for a in range(h))
            assert abs(slope[i]/float(exact)-1) < 3.e-15
            t = min(F(1), max(F(0), F(min(2*i+1, 2*(n-i)-1), end)-F(1, 2)))
            assert abs(weight[i]-float(primitive(t)/primitive(F(1)))) < 2.e-14
    return h, end, weight, slope


def _signal(X, m, lam, block, size, extra, verify):
    h, end, weight, slope = block
    n = len(weight)
    assert m*n % X == 0
    k = m*n//X
    R = 2*X**1.5/m
    cut = slice(end//4, n-end//4)
    u = 1+np.arange(n)[cut]/n
    spatial = 2*pi*sqrt(X)*(u+.5*lam*(u-1)**2)
    twist = .45*m*np.sin(spatial)
    weights = (weight[cut]/k)*np.array([np.cos(twist), np.sin(twist)])
    speed = (k*R)*slope[cut]
    width = k*h
    if speed[-1] <= width:
        raise ValueError("use a larger repeat to keep all active groups open")
    # Round to integer carrier cycles; interpolate the correction with
    # Chebyshev nodes, increasing their number near the entrance.
    freq = np.rint(speed/2).astype(np.int64)
    assert 0 < freq[-1] <= freq[0] < size//2 and np.all(np.diff(freq) <= 0)
    starts = np.r_[0, np.flatnonzero(np.diff(freq))+1]
    bins = freq[starts]
    modes = np.zeros((2, size//2+1), complex)
    offset = speed/2-freq
    x = 2*np.arange(size+1)/size-1
    num, den = np.zeros((2, size+1)), np.zeros(size+1)
    nodes = 32+2*int(width**2/sqrt(X))+extra
    for a in range(nodes):
        angle = pi*(a+.5)/nodes
        root = np.cos(angle)
        t = (3+root)/2
        y = speed*t
        z = np.sqrt((y-width)*(y+width))
        correction = 2*pi*(offset*t-width**2/(2*(y+z)))
        sn, cs = np.sin(correction), -np.cos(correction)
        for channel, w in zip(modes, weights):
            channel.real[bins] = np.add.reduceat(w*sn, starts)
            channel.imag[bins] = np.add.reduceat(w*cs, starts)
        grid = np.fft.irfft(modes, n=size)
        factor = ((-1)**a*np.sin(angle))/(x-root)
        num[:, :size] += factor[:size]*grid
        num[:, size] += factor[size]*grid[:, 0]
        den += factor
    signal = (size/(2*X**.75))*(num[0]+1j*num[1])/den
    if verify:
        # Direct original sums, including the untrimmed end weights.
        i = np.arange(n, dtype=float)
        spatial0 = 2*pi*sqrt(X)/n*(n+i+.5*lam*i*i/n)
        beta = .45*X/n
        wave = weight*np.exp(1j*k*beta*np.sin(spatial0))/(k*X**.75)
        for a in (0, 1, size//4, size//2, 3*size//4, size):
            z = np.sqrt(np.maximum(0, (slope*R*(1+a/size))**2-h*h))
            direct = np.sum(wave*np.sin(pi*k*z))
            np.testing.assert_allclose(signal[a], direct, rtol=0, atol=2.e-9)
    return signal


def _row(d, j, refine=False, matched=False):
    assert d >= 5 and j >= 1
    r = d*j
    X = 1 << r
    lam = (1+sum((2*X+7) % p == 0 for p in (3, 5)))/16
    size = max(4096, 1 << ((r+1)//2+5)) << int(refine)
    row = dict(X=X, lam=lam, size=size, matched=matched)
    data, widths, ends = {}, [], []
    spans = _span_exponents(d, j, matched)
    for b, n, span in zip(range(j*(d+1)-1, j*(d+1)+3), (X, X, 2*X, 4*X), spans):
        block = _block(d, b, refine, span)
        h, end, weight, _ = block
        assert len(weight) == n
        widths.append(h)
        ends.append(end)
        for m in (1, 2, 4):
            wave = _signal(X, m, lam, block, size, 16 if refine else 0, refine)
            data.setdefault(m, []).append(wave)
    assert widths == [1 << j, 2 << j, 2 << j, 2 << j]
    if matched:
        assert ends == [ends[0]*L for L in (1, 1, 2, 4)]
    row.update(widths=tuple(widths), ends=tuple(ends))

    def record(key, *terms):
        row[key+"_joint"] = _energy(sum(terms))
        row[key+"_base"] = sum(_energy(term) for term in terms)
        row[key] = row[key+"_joint"]/row[key+"_base"]

    record("inside", data[1][0], -data[1][1])
    # 0, 1/2, +1/4, -1/4 measured at central order one.
    for m, key in zip((1, 2, 4), RATIOS[1:]):
        a, b, c, e = data[m]
        record(key, a, (-1)**m*b, 1j**m*c, (-1j)**m*e)
    return row


def windows(cases=DEFAULT, matched=False):
    """The keys (d,j) represent alpha=1/(d+1) and the j-th repeat."""
    return {(d, j): _row(d, j, matched=matched) for d, j in cases}


def check(rows):
    change = 0.
    for (d, j), row in rows.items():
        fine = _row(d, j, refine=True, matched=row["matched"])
        for key in RATIOS:
            for suffix in ("", "_joint", "_base"):
                change = max(change, abs(fine[key+suffix]-row[key+suffix]))
    assert change < 1.e-7
    return change


def template(d, j, order=64, matched=False):
    """A stationary-phase approximation, not a finite lattice sum.

    For L=1,1,2,4, let k=m*L. In sqrt(X) units the positive height
    phase plus spatial frequency r has leading term t/u+r*P(u).
    Thus t=r*u**2*P'(u); on 1<t<2 only r=1 has an interior saddle.
    Let u_star be the root at t=2, and set t=u**2*P'(u). With the
    chosen relative taper length e_B and actual group width h_B, use

      w_B(u) = S_d(2*(u-1)/e_B-1/2),
      z_B(u) = w_B(u)*exp(-2*pi*i*(k*h_B)**2*u/(8*sqrt(X)*t)).

    For the two- or four-term vector c=(1,-1,i,-i)**m, the ratio is

      integral u**2 ( |sum c_B z_B|**2 + |sum c_B conj(z_B)|**2 ) du
      / (2 integral u**2 sum w_B**2 du),    1 <= u <= u_star.

    Both height signs matter for complex c. The first width correction
    in the saddle phase is retained; shifts of the saddle position and
    amplitude and higher phase corrections are not included.
    """
    assert d >= 5 and j >= 1
    r = d*j
    X = 1 << r
    lam = (1+sum((2*X+7) % p == 0 for p in (3, 5)))/16
    spans = np.exp2(_span_exponents(d, j, matched))
    lo, hi = 1., sqrt(2.)
    for _ in range(54):
        u = (lo+hi)/2
        if u**2*(1+lam*(u-1)) > 2:
            hi = u
        else:
            lo = u
    assert 1 < lo < 1.5 and abs(lo**2*(1+lam*(lo-1))-2) < 3.e-15
    # The right taper lies beyond u_star. Split at all left taper knots.
    knots = sorted(set([1., lo]+[1+e*f for e in spans for f in (.25, .75)
                                  if 1+e*f < lo]))
    y, v = np.polynomial.legendre.leggauss(order)
    segments = list(zip(knots, knots[1:]))
    u = np.concatenate([a+(b-a)*(1+y)/2 for a, b in segments])
    q = u**2*np.concatenate([(b-a)*v/2 for a, b in segments])
    t = u**2*(1+lam*(u-1))
    assert abs(sum(q)-(lo**3-1)/3) < 2.e-14
    s = np.clip(2*(u-1)/spans[:, None]-.5, 0., 1.)
    w = sum(comb(2*d+1, a)*s**a*(1-s)**(2*d+1-a)
            for a in range(d+1, 2*d+2))
    # L*h_B = 2**j times (1, 2, 4, 8).
    width = (1 << j)*np.array([1., 2., 4., 8.])[:, None]
    result = {}
    for key, m in zip(RATIOS, (1, 1, 2, 4)):
        n = 2 if key == "inside" else 4
        delta = -(m*width[:n])**2*u/(8*sqrt(X)*t)
        c = np.array([1, -1, 1j, -1j])[:n]**m
        # For equal weights and a zero coefficient sum, subtract one
        # before adding the waves, to resolve very small phase shifts.
        phase = np.expm1 if matched and c.sum() == 0 else np.exp
        z = w[:n]*phase(2j*pi*delta)
        top = q@(abs(c@z)**2+abs(c@z.conj())**2)
        bottom = 2*(q@(w[:n]**2).sum(axis=0))
        result[key] = float(top/bottom)
        assert 0 <= result[key] <= n+1.e-13
    return result


def _templates(cases, verify, matched=False):
    print("Stationary template only: d j log2(X)", *RATIOS)
    change = 0.
    for d, j in cases:
        row = template(d, j, matched=matched)
        print(d, j, d*j, *(f"{row[key]:.10g}" for key in RATIOS))
        if verify:
            fine = template(d, j, order=128, matched=matched)
            change = max(change, *(abs(row[key]-fine[key]) for key in RATIOS))
    if verify:
        assert change < 1.e-10
        print(f"Template quadrature check passed. Largest change: {change:.3g}")


if __name__ == "__main__":
    from argparse import ArgumentParser
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--case", nargs=2, type=int, action="append",
                        metavar=("D", "J"), help="alpha=1/(D+1), J-th repeat")
    parser.add_argument("--template", action="store_true",
                        help="stationary approximation instead of lattice sums")
    parser.add_argument("--matched", action="store_true",
                        help="use the narrowest relative taper in all four blocks")
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    if args.matched:
        print("Matched relative end lengths")
    if args.template:
        _templates(args.case or TEMPLATE_CASES, args.check, args.matched)
        raise SystemExit
    rows = windows(args.case or DEFAULT, matched=args.matched)
    print("d j X widths ends lam size", *RATIOS)
    for (d, j), row in rows.items():
        print(d, j, row["X"], row["widths"], row["ends"], row["lam"], row["size"],
              *(f"{row[key]:.10g}" for key in RATIOS), flush=True)
        for suffix in ("_base", "_joint"):
            print(suffix, *(f"{row[key+suffix]:.10g}" for key in RATIOS), flush=True)
    if args.check:
        err = check(rows)
        print(f"Checks passed. Largest change on refinement: {err:.3g}")
