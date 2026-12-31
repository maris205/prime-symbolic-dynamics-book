"""Translate the whole spatial phase of a two-harmonic Hénon shear.

For alpha=1/(d+1), X=2**(d*j) at repeat j. Use three physical blocks
of X, X, 2X groups, angular orders k=1, 1, 2 and spatial shifts
0, 1/3, 2/3 of a turn. The base angle and shear amplitude are divided
by k, so the three signals have the same U frequency. They share the
narrowest relative taper of these three blocks. Use nu=1, V**2=1/2,
R=2*A*X**1.5. Energies omit the common angular factor 2/pi**2.
Only this triple of orders is measured, not the full count variance.
For 1 <= A < 3/2, --rates also prints asymptotic coefficients and
the exponent of the RMS in R on each fixed-d, fixed-hit subsequence.

Python >=3.10, NumPy, assertions enabled.
"""
from math import ceil, factorial, pi, sqrt

import numpy as np

if __package__:
    from .henon_chirp_lock import _energy
    from .henon_repeat_lock import _block, _span_exponents
else:
    from henon_chirp_lock import _energy
    from henon_repeat_lock import _block, _span_exponents


DEFAULT = ((12, 1), (16, 1), (18, 1))
HEIGHTS = (1., 1.4, 2.)


def parameters(hits):
    """Return a, b, relative phase in radians and P's curvature."""
    assert hits in (0, 1, 2)
    return (7+hits)/20, (4.5+hits)/20, pi*(1+hits)/3, (1+hits)/16


def coefficients(hits, k=1, size=1024):
    """C_r of exp(i*k*F(theta)) in the exp(i*r*theta) convention."""
    a, b, phi, _ = parameters(hits)
    theta = 2*pi*np.arange(size)/size
    f = a*np.sin(theta)+b*np.sin(2*theta+phi)
    return np.fft.fft(np.exp(1j*k*f))/size


def _bands(hits, A):
    """Positive active r, squared coefficient pair and position interval."""
    assert 1 <= A <= 2
    _, _, _, lam = parameters(hits)
    coeff = coefficients(hits)

    def position(value):
        if value <= 1:
            return 1.
        if value >= 4*(1+lam):
            return 2.
        lo, hi = 1., 2.
        for _ in range(54):
            u = (lo+hi)/2
            if u*u*(1+lam*(u-1)) < value:
                lo = u
            else:
                hi = u
        return (lo+hi)/2

    for r in range(1, ceil(2*A)):
        yield r, abs(coeff[r])**2+abs(coeff[-r])**2, position(A/r), position(2*A/r)


def asymptotic(hits, A):
    """Leading base, joint and ratio at the specified hit count and height."""
    base = joint = 0.
    for r, weight, left, right in _bands(hits, A):
        energy = .25*weight*(right**3-left**3)/(3*A)
        base += 3*energy
        if r % 3 == 0:
            joint += 9*energy
    assert base > 0
    return float(base), float(joint), float(joint/base)


def rate(hits, A):
    """Coefficients (base, joint/lambda^2, ratio/lambda^2), lambda=h^2/sqrt(X).

    At fixed d and hit count on V**2=1/2, lambda^2=X**(4/d-1).
    Thus the predicted RMS of these three orders in R has exponent
    1/6+4/(3*d), equal to 1/4 at d=16 and below it for d>16.
    """
    assert 1 <= A < 1.5
    lam = parameters(hits)[-1]
    base = asymptotic(hits, A)[0]
    joint = 0.
    for r, weight, left, right in _bands(hits, A):
        # Integral of 1/P'(u)^2 and |1+4 omega^r + 16 omega^(2r)|^2=189.
        moment = (right-left)/((1+lam*(left-1))*(1+lam*(right-1)))
        joint += 189*pi**2/(64*A)*weight*moment/r**2
    return base, float(joint), float(joint/base)


def _check_rate(hits, A):
    """Check rate() by height integration with small nonzero width shifts.

    This is a stationary approximation, separate from the raw lattice tests.
    The r and -r terms have conjugate width responses and equal moduli.
    """
    lam = parameters(hits)[-1]
    coeff = coefficients(hits)
    grid, quadrature = np.polynomial.legendre.leggauss(32)
    widths = np.array([1., 4., 16.])
    eps = 2.**-32
    base = joint = 0.
    for r in range(1, ceil(2*A)):
        t0 = max(1., r/A)
        t = t0+(2-t0)*(grid+1)/2
        u = np.sqrt(A*t/r)
        for _ in range(7):
            slope = 1+lam*(u-1)
            u -= (u*u*slope-A*t/r)/(2*u*slope+lam*u*u)
        slope = 1+lam*(u-1)
        density = u**2/(r*(2*u*slope+lam*u*u))
        q = quadrature*density*(2-t0)/8
        for sign in (1, -1):
            c = np.exp(2j*pi*sign*r*np.arange(3)/3)
            assert abs(c.sum()) < 2.e-15
            assert abs(abs(c@widths)**2-189) < 1.e-12
            shift = -sign*1j*pi*eps*widths[:, None]*u/(4*A*t)
            response = c@np.expm1(shift)/eps
            base += 3*abs(coeff[sign*r])**2*q.sum()
            joint += abs(coeff[sign*r])**2*(q@abs(response)**2)
    assert abs(base-rate(hits, A)[0]) < 1.e-13
    return abs(joint/rate(hits, A)[1]-1)


def _check_coefficients(hits):
    """Independent power-series convolution checks both signs of r."""
    a, b, phi, _ = parameters(hits)

    def bessel(n, z):
        j = abs(n)
        return (-1)**(j*(n < 0))*sum(
            (-1)**i*(z/2)**(2*i+j)/(factorial(i)*factorial(i+j))
            for i in range(16))

    c = coefficients(hits)
    for r in range(-6, 7):
        ref = sum(bessel(r-2*l, a)*bessel(l, b)*np.exp(1j*l*phi)
                  for l in range(-12, 13))
        assert abs(c[r]-ref) < 3.e-15


def _signal(X, hits, shift, A, block, size, refine):
    """Return shifted and unshifted waves on the closed t grid [1,2]."""
    h, end, weight, slope = block
    n = len(weight)
    k = n//X
    a, b, phi, lam = parameters(hits)
    R = 2*A*X**1.5
    cut = slice(end//4, n-end//4)
    u = 1+np.arange(n)[cut]/n
    s = sqrt(X)*(u+.5*lam*(u-1)**2)
    # A whole translation of the profile shifts the second argument twice.
    shifts = np.array([shift, 0.] if shift else [0.])
    theta = 2*pi*(s+shifts[:, None])
    twist = a*np.sin(theta)+b*np.sin(2*theta+phi)
    weights = (weight[cut]/k)*np.concatenate([np.cos(twist), np.sin(twist)])

    speed = (k*R)*slope[cut]
    width = k*h
    if speed[-1] <= width:
        raise ValueError("select a larger repeat so all weighted groups are active")
    freq = np.rint(speed/2).astype(np.int64)
    assert 0 < freq[-1] <= freq[0] < size//2 and np.all(np.diff(freq) <= 0)
    starts = np.r_[0, np.flatnonzero(np.diff(freq))+1]
    bins = freq[starts]
    modes = np.zeros((len(weights), size//2+1), complex)
    offset = speed/2-freq
    x = 2*np.arange(size+1)/size-1
    num = np.zeros((len(weights), size+1))
    den = np.zeros(size+1)
    nodes = 32+2*int(width**2/(A*sqrt(X)))+16*int(refine)
    for i in range(nodes):
        angle = pi*(i+.5)/nodes
        root = np.cos(angle)
        t = (3+root)/2
        y = speed*t
        z = np.sqrt((y-width)*(y+width))
        residual = 2*pi*(offset*t-width**2/(2*(y+z)))
        sn, cs = np.sin(residual), -np.cos(residual)
        for channel, w in zip(modes, weights):
            channel.real[bins] = np.add.reduceat(w*sn, starts)
            channel.imag[bins] = np.add.reduceat(w*cs, starts)
        grid = np.fft.irfft(modes, n=size)
        scale = ((-1)**i*np.sin(angle))/(x-root)
        num[:, :size] += scale[:size]*grid
        num[:, size] += scale[size]*grid[:, 0]
        den += scale
    re, im = np.split(num, 2)
    result = (size/(2*X**.75))*(re+1j*im)/den
    if refine:
        # Direct untrimmed sums, with independent phase and height evaluation.
        i = np.arange(n, dtype=float)
        theta = 2*pi*sqrt(X)/n*(n+i+.5*lam*i*i/n)
        for delta, signal in zip(shifts, result):
            z = np.exp(1j*theta)*np.exp(2j*pi*delta)
            raw = (a/k)*z.imag+(b/k)*(z*z*np.exp(1j*phi)).imag
            wave = weight*np.exp(1j*k*raw)/(k*X**.75)
            for index in (0, 1, size//4, size//2, 3*size//4, size):
                height = np.sqrt(np.maximum(0, (slope*R*(1+index/size))**2-h*h))
                direct = np.sum(wave*np.sin(pi*k*height))
                np.testing.assert_allclose(signal[index], direct, atol=2.e-9, rtol=0)
    return result[0], result[-1]


def _case(d, j, heights, refine=False):
    assert d >= 5 and j >= 1
    X = 1 << (d*j)
    hits = sum((2*X+7) % p == 0 for p in (3, 5))
    a, b, phi, lam = parameters(hits)
    span = min(_span_exponents(d, j, matched=False)[:3])
    size = max(4096, 1 << ((d*j+1)//2+5)) << int(refine)
    data = {A: [] for A in heights}
    for i, k in enumerate((1, 1, 2)):
        block = _block(d, j*(d+1)-1+i, refine, span)
        h, end, weight, _ = block
        assert len(weight) == k*X and end == k*X*2**span
        assert h == 2**(j+(i != 0))
        for A, waves in data.items():
            waves.append(_signal(X, hits, i/3, A, block, size, refine))

    def stats(terms):
        base = sum(_energy(w) for w in terms)
        joint = _energy(sum(terms))
        return base, joint, joint/base

    rows = {}
    for A, waves in data.items():
        base, joint, ratio = stats([w[0] for w in waves])
        cb, cj, control = stats([w[1] for w in waves])
        lb, lj, limit = asymptotic(hits, A)
        rows[d, j, A] = dict(X=X, R=2*A*X**1.5, hits=hits, a=a, b=b, phi=phi,
                             lam=lam, span=span, size=size,
                             base=base, joint=joint, ratio=ratio,
                             control_base=cb, control_joint=cj, control=control,
                             limit_base=lb, limit_joint=lj, limit=limit)
    return rows


def windows(cases=DEFAULT, heights=HEIGHTS):
    """Rows keyed by (d, j, A); control uses three unshifted spatial phases."""
    rows = {}
    for d, j in cases:
        rows.update(_case(d, j, heights))
    return rows


def check(rows):
    for hits in range(3):
        _check_coefficients(hits)
    change = 0.
    for d, j in sorted({key[:2] for key in rows}):
        heights = [a for u, v, a in rows if (u, v) == (d, j)]
        fine = _case(d, j, heights, refine=True)
        for key, row in fine.items():
            for name in ("base", "joint", "ratio", "control_base", "control_joint", "control"):
                change = max(change, abs(rows[key][name]-row[name]))
    assert change < 1.e-7
    return change


if __name__ == "__main__":
    from argparse import ArgumentParser
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--case", nargs=2, type=int, action="append", metavar=("D", "J"))
    parser.add_argument("--height", type=float, action="append", help="A between 1 and 2")
    parser.add_argument("--rates", action="store_true", help="show width-correction coefficients")
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    rows = windows(args.case or DEFAULT, args.height or HEIGHTS)
    keys = "base joint ratio control limit_base limit_joint limit".split()
    print("d j A X hits size", *keys)
    for (d, j, A), row in rows.items():
        print(d, j, A, row["X"], row["hits"], row["size"],
              *(f"{row[key]:.16g}" for key in keys), flush=True)
    if args.rates:
        print("d j A hits base_limit joint_coeff ratio_coeff finite_ratio/lambda^2 rms_exponent")
        for (d, j, A), row in rows.items():
            if 1 <= A < 1.5:
                scaled = row["ratio"]*2**((d-4)*j)
                values = (*rate(row["hits"], A), scaled, 1/6+4/(3*d))
                print(d, j, A, row["hits"], *(f"{v:.16g}" for v in values))
    if args.check:
        err = check(rows)
        print(f"Checks passed. Largest change on refinement: {err:.3g}")
        err = max(_check_rate(hits, A) for hits in range(3) for A in (1., 1.4))
        assert err < 1.e-8
        print(f"Width template at lambda=2^-32, largest relative rate error: {err:.3g}")
