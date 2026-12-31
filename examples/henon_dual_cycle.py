"""Eight residue classes in the two-harmonic shear, nu=1.

Scan e^(ikF) on a translated eight-point grid at the full parameter
range of Section 12.242, equation (2), retaining both DFT signs.
The scan is a finite diagnostic. The rigorous bounds use half-turn
pairing in the text. The single-block comparison tests the unscaled
angular coefficient of order one, after averaging the end tables.
It measures no other angular order or block.

Python >=3.10, NumPy, assertions enabled.
"""
from math import comb, pi, sqrt

import numpy as np

if __package__:
    from .henon_chirp_lock import _energy
    from .henon_repeat_lock import _block
else:
    from henon_chirp_lock import _energy
    from henon_repeat_lock import _block


LABELS = ("s11", "s12", "s21", "s21_minus_s12")
POWERS = (8, 9, 10)


def shear(hits, V, turns):
    """Whole-profile translation in turns, output in radians."""
    theta = (2*pi)*np.asarray(turns)
    a = (6+hits+2*V**2)/20
    b = (4+hits+V**2)/20
    return a*np.sin(theta)+b*np.sin(2*theta+pi*(1+hits)/3)


def _dft(hits, V, offset, k):
    turns = np.asarray(offset)[..., None]+np.arange(8)/8
    phase = k*shear(hits, np.asarray(V)[..., None], turns)
    return np.fft.fft(np.exp(1j*phase), axis=-1)/8


def _pair(c, j):
    return np.sqrt((abs(c[..., j % 8])**2+abs(c[..., -j % 8])**2)/2)


def bands(hits, V, offset, verify=False):
    """Broadcast V against offset, returning three two-sign RMS values."""
    c1, c2 = (_dft(hits, V, offset, k) for k in (1, 2))
    values = (_pair(c1, 1), _pair(c1, 2), _pair(c2, 1))
    if verify:
        theta = 2*pi*(np.asarray(offset)[..., None]+np.arange(8)/8)
        v2 = np.asarray(V)[..., None]**2
        raw = ((6+hits+2*v2)*np.sin(theta)
               +(4+hits+v2)*np.sin(2*theta+(1+hits)*pi/3))/20
        for k, j, c, s in zip((1, 1, 2), (1, 2, 1), (c1, c1, c2), values):
            for sign in (-1, 1):
                ref = np.exp(1j*(k*raw-sign*j*pi*np.arange(8)/4)).mean(axis=-1)
                np.testing.assert_allclose(ref, c[..., sign*j], rtol=0, atol=3.e-15)
            # Actual cosine DFT at four angles integrating degree two exactly.
            mass = np.zeros_like(s)
            for phase in (0., pi/2, pi, 3*pi/2):
                coeff = np.fft.fft(np.cos(k*raw+phase), axis=-1)[..., j]/8
                mass += abs(coeff)**2/4
            np.testing.assert_allclose(mass, s*s/2, rtol=0, atol=4.e-16)
    return values


def scan(nv=64, nt=256, verify=False):
    """Full V interval including endpoints; translated phases in [0,1)."""
    V = np.linspace(0., 1., nv+1)[:, None]
    offset = np.arange(nt)/nt
    rows = {}
    for hits in range(3):
        s11, s12, s21 = bands(hits, V, offset, verify)
        rows[hits] = {key: (float(value.min()), float(value.max()))
                      for key, value in zip(LABELS, (s11, s12, s21, s21-s12))}
    return rows


def _template(hits, span, V, order):
    """Leading Poisson mass, retaining the finite relative taper length."""
    lam = (1+hits)/16
    grid, quadrature = np.polynomial.legendre.leggauss(order)
    knots = sorted({1+span*x for x in (.25, .75)} | {2-span*x for x in (.25, .75)})
    total = 0.
    # With c=1/2 the active time t=j*u^2/4 lies in [1,2].
    for j in range(1, 8):
        lo, hi = max(1., sqrt(4/j)), min(2., sqrt(8/j))
        pieces = [lo]+[v for v in knots if lo < v < hi]+[hi]
        for left, right in zip(pieces, pieces[1:]):
            u = (left+right)/2+(right-left)*grid/2
            s = np.clip(2*np.minimum(u-1, 2-u)/span-.5, 0., 1.)
            w = sum(comb(13, i)*s**i*(1-s)**(13-i) for i in range(7, 14))
            P = u+.5*lam*(u-1)**2
            c = _dft(hits, V, P, 1)
            # u^2/(4kc) * (|C_j|^2 + |C_-j|^2) = u^2 s_(1,j)^2.
            total += (right-left)/2*(quadrature@((u*w*_pair(c, j))**2))
    return float(total)


def block(power, V=sqrt(.5), refine=False):
    """k=1, X=2^power, R=X^2, alpha=1/7, first occurrence of X."""
    assert 7 <= power <= 12 and 0 <= V <= 1
    X = 1 << power
    hits = sum((2*X+7) % p == 0 for p in (3, 5))
    index = power+(power-1)//6
    assert index-index//7 == power and index-1-(index-1)//7 < power
    span = min(-1, 23*index//28-power)
    h, end, weight, slope = _block(6, index, refine, span)
    assert end % 8 == 0 and len(weight) == X
    n = np.arange(X)+X
    u = n/X
    P = u+(1+hits)*(u-1)**2/32
    angle = shear(hits, V, n % 8/8+P)
    signal = weight*np.exp(1j*angle)/sqrt(X)
    R = X*X
    steps = (16 if refine else 8)*X
    t = 1+np.arange(steps+1)/steps
    data = np.empty(len(t), dtype=complex)
    for lo in range(0, len(t), 64):
        sl = slice(lo, lo+64)
        y = t[sl, None]*(R*slope)
        assert np.min(y) > h
        z = np.sqrt((y-h)*(y+h))
        data[sl] = (np.sin(pi*z)*signal).sum(axis=1)
    value = _energy(data)
    prediction = _template(hits, end/X, V, 96 if refine else 48)
    return dict(X=X, hits=hits, h=h, end=end, mass=value,
                template=prediction, relative=value/prediction-1)


def check(rows, blocks):
    grid = scan(128, 512, verify=True)
    change = max(abs(a-b) for hits in rows for key in LABELS
                 for a, b in zip(rows[hits][key], grid[hits][key]))
    sep = min(r["s21"][0] for r in grid.values())-max(r["s12"][1] for r in grid.values())
    assert sep > .03
    assert change < 1.e-5
    refined = {p: block(p, refine=True) for p in blocks}
    mass_diff = max(abs(refined[p]["mass"]-r["mass"]) for p, r in blocks.items())
    pred_diff = max(abs(refined[p]["template"]-r["template"]) for p, r in blocks.items())
    assert mass_diff < 1.e-6 and pred_diff < 1.e-12
    return change, sep, mass_diff, pred_diff


if __name__ == "__main__":
    from argparse import ArgumentParser
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    parser.add_argument("--powers", nargs="+", type=int, default=POWERS)
    args = parser.parse_args()
    rows = scan()
    print("hits", *(f"{key} (min, max)" for key in LABELS))
    for hits, row in rows.items():
        print(hits, *(row[key] for key in LABELS))
    global_gap = min(r["s21"][0] for r in rows.values())-max(r["s12"][1] for r in rows.values())
    print("min(s21)-max(s12)", global_gap)
    print("X hits h end mass template relative")
    blocks = {p: block(p) for p in args.powers}
    for h in blocks.values():
        print(*h.values())
    if args.check:
        change, sep, md, pd = check(rows, blocks)
        print(f"Refined DFT scan: max change {change:.3g}, min(s21)-max(s12) {sep:.12g}")
        print(f"Max changes: discrete mass {md:.3g}, template quadrature {pd:.3g}")
