"""Two true harmonic-speed blocks, k=1 and k=2, alpha=1/4, nu=1.

S_A and S_B include the factors 1 and 1/2. Values reported are integrals
of S_A^2, S_B^2 and S_A*S_B over 1<=t<=2. To get angular covariances of
the corresponding centered counts, multiply these entries by 2/pi^2.
These are only two selected harmonics, not the full counting variance.

The grid uses midpoint quadrature with endpoint corrections. A real FFT
and Chebyshev interpolation of a slowly varying residual evaluate the sums
on every grid point. Checks compare to direct evaluations and finer grids.
Run with Python >=3.10, NumPy and assertions enabled.
"""
from dataclasses import dataclass
from math import pi, sqrt

import numpy as np

DEFAULT = (1, 2, 3, 4, 5)


@dataclass(frozen=True)
class Block:
    m: int
    k: int
    h: int
    L: int
    slope: np.ndarray
    weight: np.ndarray


def block(b, k):
    """One of the adjacent blocks. k=1 gives X groups, k=2 gives 2X."""
    assert b >= 1 and k in (1, 2)
    m = 4*b+k
    X = 1 << (3*b+1)
    h = 2 << b
    R = 4*X**2
    n = k*X
    B = h*n
    assert B == 2 << m
    L = 1 << min(n.bit_length()-2, 11*m//16)
    d = np.minimum(np.arange(n)+.5, n-.5-np.arange(n))
    s = np.clip(2*d/L-.5, 0, 1)
    w = s**4*(35+s*(-84+s*(70-20*s)))

    # z_i(t) = sqrt((slope_i*t)^2-h^2), with slope_i=Rh/v_i.
    # Each v_i is the actual harmonic mean starting at B-1+i*h.
    slope = np.empty(n)
    step = max(1, (1 << 18)//h)
    for j in range(0, n, step):
        labels = np.arange(B-1+j*h, B-1+min(n, j+step)*h, dtype=float)
        slope[j:j+step] = R*(1/labels).reshape(-1, h).sum(axis=1)
    return Block(m, k, h, L, slope, w/k)


def direct(a, t):
    """Direct height evaluation for verification or selected plot points."""
    y = a.slope*t
    z = np.sqrt((y-a.h)*(y+a.h))
    return float(np.sum(a.weight*np.sin(pi*a.k*z)))


def _grid(a, size, nodes):
    """S(1+(j+1/2)/size) for all j via interpolated real FFTs.

    Let l = round(k*slope/2). In cycles the residual phase is exactly
    (k*slope/2-l)*t - (k/2)*h^2/(slope*t+z). The first coefficient is
    at most 1/2 in magnitude. Only this residual is interpolated in t.
    """
    carrier = a.slope*(a.k/2)
    freq = np.rint(carrier).astype(np.int64)
    assert freq.min() > 0 and freq.max() < size//2
    remainder = carrier-freq
    shifted = freq/(2*size)
    # Barycentric interpolation at the Chebyshev roots, using x=2t-3.
    x = (2*np.arange(size)+1.)/size-1
    numerator = np.zeros(size)
    denominator = np.zeros(size)
    modes = np.zeros(size//2+1, dtype=np.complex128)
    end = int(freq.max())+1
    for r in range(nodes):
        angle = pi*(r+.5)/nodes
        root = np.cos(angle)
        t = (3+root)/2
        y = a.slope*t
        z = np.sqrt((y-a.h)*(y+a.h))
        phase = shifted+remainder*t-a.k*a.h**2/(2*(y+z))
        coeff = a.weight*np.exp((2j*pi)*phase)
        # The mode -i*c contributes 2*Im(c*exp(2*pi*i*l*j/size))/size.
        modes.real[:end] = np.bincount(freq, coeff.imag, minlength=end)
        modes.imag[:end] = np.bincount(freq, -coeff.real, minlength=end)
        factor = ((-1)**r*np.sin(angle))/(x-root)
        denominator += factor
        numerator += factor*np.fft.irfft(modes, n=size)
    return (size/2)*numerator/denominator


def _endpoint(a, t, size):
    """Taylor coefficients through degree three for S(t+u/size)."""
    y = a.slope*t
    z = np.sqrt((y-a.h)*(y+a.h))
    step = a.slope/size
    z1 = step*y/z
    z2 = -.5*(a.h*step/z)**2/z
    z3 = -z2*z1/z
    p1, p2, p3 = pi*a.k*z1, pi*a.k*z2, pi*a.k*z3
    s = a.weight*np.sin(pi*a.k*z)
    c = a.weight*np.cos(pi*a.k*z)
    return np.array([s.sum(), np.sum(c*p1), np.sum(c*p2-.5*s*p1**2),
                     np.sum(c*(p3-p1**3/6)-s*p1*p2)])


def _moments(a, b, size, nodes, verify=False):
    sa, sb = _grid(a, size, nodes), _grid(b, size, nodes)
    # Independently sum the square at every height; do not deduce it from
    # the cross term. The fourth entry checks the polarization identity.
    values = np.array([(sa**2).mean(), (sb**2).mean(), (sa*sb).mean(),
                       ((sa+sb)**2).mean()])
    for t, sign in ((1, -1), (2, 1)):
        u, v = _endpoint(a, t, size), _endpoint(b, t, size)
        for j, (l, r) in enumerate(((u, u), (v, v), (u, v), (u+v, u+v))):
            c = np.convolve(l, r)
            # Invert midpoint Euler-Maclaurin through the third derivative.
            values[j] += sign*(c[1]/24-7*c[3]/960)/size
    if verify:
        idx = np.array([0, 7, size//3, size//2, size-1])
        for table, result in ((a, sa), (b, sb)):
            ref = [direct(table, 1+(j+.5)/size) for j in idx]
            np.testing.assert_allclose(result[idx], ref, rtol=0,
                                       atol=5.e-9*sqrt(len(a.slope)))

    # Probe the common d=2 dual phase Phi=4*sqrt(t). This extra diagnostic
    # is a normalized linear projection, not the total variance fraction.
    X = len(a.slope)
    t = 1+(np.arange(size)+.5)/size
    probe = np.exp((-8j*pi*X)*np.sqrt(t))
    pa, pb = np.mean(sa*probe), np.mean(sb*probe)
    return values, float(abs(pa+pb)/(abs(pa)+abs(pb)))


def _report(values):
    va, vb, cov, joint = map(float, values)
    ind = va+vb
    assert min(va, vb) > 0 and abs(cov) <= sqrt(va*vb)*(1+1.e-12)
    assert abs(joint-ind-2*cov) < 1.e-10*ind
    return dict(var_a=va, var_b=vb, cov=cov, joint=joint, ind=ind,
                corr=cov/sqrt(va*vb), ratio=joint/ind)


def windows(powers=DEFAULT, oversample=8, nodes=24):
    """Return dict[b] with var_a, var_b, cov, joint, ind, corr and ratio.

    All quadratic quantities are unnormalized. Divide by X to compare
    different b to the stationary-phase prediction in limit(). 'probe2' is
    the d=2 projected amplitude divided by the sum of the two moduli.
    """
    assert oversample >= 5 and nodes >= 8 and nodes % 2 == 0
    out = {}
    for b in powers:
        a, other = block(b, 1), block(b, 2)
        X = len(a.slope)
        size = max(16384, oversample*X)
        values, probe = _moments(a, other, size, nodes)
        out[b] = dict(X=X, R=4*X*X, h=a.h, L=(a.L, other.L), samples=size,
                      probe2=probe, **_report(values))
    return out


def limit():
    """Predicted limits for the moments divided by X, and for the ratios.

    The first block has stationary points u=sqrt(2t/d) in (1,2).
    Its mean-square density for d=1,2,3 is u/(4d). The second block
    has only d=2 (dual index 1); its response has the opposite sign.
    """
    d1, d2, d3 = (sqrt(2/d)*(2**1.5-max(1., d/2)**1.5)/(6*d)
                  for d in (1, 2, 3))
    return _report((d1+d2+d3, d2, -d2, d1+d3))



def check(rows):
    """Direct checks at selected heights and independent grid refinement."""
    from fractions import Fraction

    largest = 0.
    for b, row in rows.items():
        a, other = block(b, 1), block(b, 2)
        X = row["X"]
        for table in (a, other):
            for i in (0, len(table.slope)//2, len(table.slope)-1):
                start = (2 << table.m)-1+i*table.h
                ref = row["R"]*sum(Fraction(1, p)
                                   for p in range(start, start+table.h))
                assert abs(table.slope[i]/float(ref)-1) < 2.e-15
        fine, _ = _moments(a, other, row["samples"]*2, 32, verify=True)
        coarse = [row[k] for k in ("var_a", "var_b", "cov", "joint")]
        largest = max(largest, float(np.max(np.abs(fine-coarse)))/X)
    assert largest < 1.e-6
    return largest


if __name__ == "__main__":
    from argparse import ArgumentParser

    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--powers", type=int, nargs="+", default=DEFAULT)
    parser.add_argument("--oversample", type=int, default=8)
    parser.add_argument("--nodes", type=int, default=24)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    rows = windows(args.powers, args.oversample, args.nodes)
    if args.check:
        err = check(rows)
        print(f"Checks passed. Max change in a moment/X on refinement: {err:.3g}")
    print("b X samples var_a/X var_b/X cov/X joint/X corr ratio probe2")
    for b, row in rows.items():
        print(b, row["X"], row["samples"],
              *(f"{row[k]/row['X']:.8f}" for k in ("var_a", "var_b", "cov", "joint")),
              *(f"{row[k]:.8f}" for k in ("corr", "ratio", "probe2")))
    predicted = limit()
    print("Limit (stationary phase)",
          *(f"{predicted[k]:.8f}" for k in ("var_a", "var_b", "cov", "joint",
                                            "corr", "ratio")), "0")
