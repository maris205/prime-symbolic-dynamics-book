"""Log-periodic variance profile for prime-period sampling.

nu=1, alpha=1/7. The first physical block of each level uses winding
one; the second block of a repeated level uses winding two. The profile
is an integral in the rescaled angular order x, not a lattice sum.
profile(phases) accepts log2 scale coordinates T, not physical heights.

Python >=3.10, NumPy. Use --check to refine the quadrature and also
extend the truncation in x and j. The two changes are reported separately.
"""
from math import log, pi, sqrt

import numpy as np

if __package__:
    from .henon_dual_cycle import shear
else:
    from henon_dual_cycle import shear


C = .5
HITS = np.array([1, 0, 2, 0])
PHASES = np.linspace(0., 12., 97)


def _weights(u, jmax, angles, nv):
    """Both Fourier signs at each V node; order x=2**u is continuous."""
    assert 2*jmax < angles
    x = np.exp2(u)
    v, quad = np.polynomial.legendre.leggauss(nv)
    z = np.arange(angles)/angles
    out = np.empty((3, jmax, len(u)))
    batch = max(1, 262144//(angles*nv))
    for hits in range(3):
        f = shear(hits, (v[:, None]+1)/2, z)
        for start in range(0, len(u), batch):
            s = slice(start, start+batch)
            phase = x[s, None, None]*f
            fft = np.fft.fft(np.exp(1j*phase), axis=-1)/angles
            pair = abs(fft[..., 1:jmax+1])**2+abs(fft[..., -1:-jmax-1:-1])**2
            out[hits, :, s] = np.einsum("v,ivj->ji", quad/2, pair)
    return out


def _primitive(f, low, steps):
    """Integrate the degree-four interpolant on each four-step panel."""
    assert (f.shape[-1]-1) % 4 == 0
    samples = np.lib.stride_tricks.sliding_window_view(f, 5, axis=-1)[..., ::4, :]
    # Turn five samples into power coefficients on the unit interval.
    vand = np.vander(np.arange(5)/4, increasing=True)
    poly = (samples @ np.linalg.inv(vand).T)*(4/steps)/np.arange(1, 6)
    # At a complete panel this is Boole's rule.
    acc = np.cumsum(poly.sum(axis=-1), axis=-1)
    base = np.concatenate([np.zeros_like(acc[..., :1]), acc[..., :-1]], axis=-1)

    def integral(index, u):
        q = np.clip((u-low)*(steps/4), 0., base.shape[-1])
        panel = np.minimum(q.astype(int), base.shape[-1]-1)
        frac = q-panel
        i = (*index, panel)
        value = 0.
        for coeff in np.moveaxis(poly[i], -1, 0)[::-1]:
            value = (value+coeff)*frac
        return base[i]+value
    return integral


def _evaluate(phases, low, high, steps, w):
    """Split the t integral exactly where the selected dyadic level changes."""
    jmax = w.shape[1]
    u = low+np.arange(w.shape[-1])/steps
    a = _primitive(w*np.exp2(-u/2), low, steps)
    b = _primitive(w*np.exp2(-2*u), low, steps)
    j = np.arange(1, jmax+1)[None, :, None]
    T = np.asarray(phases, dtype=float)
    z = T.reshape(-1, 1, 1) % 12 - .5*np.log2(j/C)
    r = np.floor(z).astype(int)+np.arange(low//2-1, high//2+3)
    q = 2*(r-z)
    idx = (HITS[r % 4], j-1)
    # At level r the t interval is [2**(q-u), 2**(q+2-u)] intersect [1,2].
    # After integrating sqrt(t), the u ranges are a rising edge [q-1,q],
    # a full interval [q,q+1], and a falling edge [q+1,q+2].
    left, middle, right, end = (q+i for i in (-1, 0, 1, 2))
    area = (2**1.5*(a(idx, right)-a(idx, left))
            -(a(idx, end)-a(idx, middle))
            -np.exp2(1.5*q)*(b(idx, middle)-b(idx, left))
            +np.exp2(1.5*(q+2))*(b(idx, end)-b(idx, right)))
    mult = 1+(r % 6 == 0)
    out = (mult*area*j**(-1.5)).sum(axis=(1, 2))
    return (out*(2/3)*log(2)*sqrt(C)/(4*pi**2)).reshape(T.shape)


def profile(phases=PHASES, *, low=-10, high=7, steps=128, jmax=64, angles=512, nv=16):
    """Approximate G(T) on [2**low, 2**high], retaining 1 <= j <= jmax."""
    assert low < high and steps > 0 and steps % 4 == 0
    u = low+np.arange(steps*(high-low)+1)/steps
    w = _weights(u, jmax, angles, nv)
    return _evaluate(phases, low, high, steps, w)


def _direct(T, u, weights):
    """Independent check: select the two t levels first, then trapezoids in u."""
    j = np.arange(1, weights.shape[1]+1)[:, None]
    x = np.exp2(u)
    a = T+.5*np.log2(C*x/j)
    r = np.floor(a).astype(int)
    cut = np.minimum(2., np.exp2(2*(r+1-a)))

    def value(level):
        # Compute the probe count directly on a positive periodic representative.
        probe = 2*(1 << (level % 12 + 12))+7
        hits = (probe % 3 == 0).astype(int)+(probe % 5 == 0)
        return (1+(level % 6 == 0))*weights[hits, j-1, np.arange(len(u))]

    y = ((cut**1.5-1)*value(r)+(2**1.5-cut**1.5)*value(r+1))
    g = (y*j**(-1.5)).sum(axis=0)/np.sqrt(x)
    integral = (g[0]/2+g[1:-1].sum()+g[-1]/2)*(u[1]-u[0])
    return integral*(2/3)*log(2)*sqrt(C)/(4*pi**2)


def check(values):
    """Refine x, V and the FFT. At fixed fine resolution extend both cutoffs."""
    low, high, steps = -12, 8, 256
    u = low+np.arange(steps*(high-low)+1)/steps
    w = _weights(u, 128, 1024, 32)
    inner = w[..., (-10-low)*steps:(7-low)*steps+1]
    fine = _evaluate(PHASES, -10, 7, steps, inner[:, :64])
    more = _evaluate(PHASES, -10, 7, steps, inner)
    wide = _evaluate(PHASES, low, high, steps, w)
    nodes = np.arange(-10*steps, 7*steps+1)/steps
    direct = max(abs(_direct(PHASES[i], nodes, inner[:, :64])-fine[i])
                 for i in (0, 24, 48, 49, 72, 73, 96))
    assert np.all(values > 0) and np.all(fine > 0)
    assert np.all(more >= fine-1.e-12) and np.all(wide >= more-1.e-12)
    assert np.max(abs(fine-values)) < 1.e-6
    assert direct < 1.e-6
    print("Max direct t-split / trapezoid difference at seven phases:", direct)
    print("Max absolute change on refinement:", np.max(abs(fine-values)))
    print("Max addition for j=65..128 on original x interval:", np.max(more-fine))
    print("Max addition for x outside original interval:", np.max(wide-more))
    _report("Extended interval [2^-12,2^8], j<=128", wide)


def _report(label, values):
    print(label)
    for i in (0, 24, 48, 72, 96):
        print("T, G(T)", PHASES[i], values[i])
    for name, i in (("min", values.argmin()), ("max", values.argmax())):
        print("Grid", name, "T, G(T)", PHASES[i], values[i])


if __name__ == "__main__":
    from argparse import ArgumentParser
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    if args.check and not __debug__:
        parser.error("run --check without -O")
    values = profile()
    _report("Original interval [2^-10,2^7], j<=64", values)
    if args.check:
        check(values)
