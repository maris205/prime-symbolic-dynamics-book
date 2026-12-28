"""Interior shear at R=2 X^(3/2), using the actual harmonic-mean speeds.

For n=X+i, let S=sum_i w_i exp(2 pi i n/sqrt(X)) sin(pi z_i).
'energy' reports the height mean of |S|^2/X^(3/2), 'plain' removes
the shear, 'sine' uses exp(i beta sin(2 pi n/sqrt(X))) at V=1/2.
Only one block's first angular harmonic is used. Multiplication by
2/pi^2 converts these energies into normalized angular variances.

Run with Python >=3.10, NumPy, and assertions enabled.
"""
from dataclasses import replace
from math import factorial, pi, sqrt

import numpy as np

if __package__:
    from .henon_joint_windows import block
else:
    from henon_joint_windows import block


DEFAULT = (1, 2, 3, 4, 5, 6)


def _block(b):
    # Rescale Rh/v_i from R=4X^2 to R=2X^(3/2). No speed approximation.
    a = block(b, 1)
    return replace(a, slope=a.slope/(2*sqrt(len(a.slope))))


def _beta(X):
    hit = sum((2*X+7) % p == 0 for p in (3, 5))
    return (2+hit+.5**2)/10


def check_map():
    """Test the variable kick, split-strip inverse and conditional angle grid."""
    a_star = 51/50
    size = 257
    y = (np.arange(size)+.375)/size
    for b in DEFAULT:
        X = 1 << (3*b+1)
        hits = sum((2*X+7) % p == 0 for p in (3, 5))
        lam = (2+hits)/4
        for v in (.12, .5, .93):
            beta = (2+hits+.25+lam*(v*v-.25))/10
            assert .2 <= beta <= .5
            if v == .5:
                assert abs(beta-_beta(X)) < 1.e-14
            U = (1-a_star*v*v-y) % 1
            for i, q, m in ((1, 14, -3), (X//3, 7, 2), (X-1, 31, 1)):
                theta, eta = .093, .173
                wave = np.sin(2*pi*(X+i)/sqrt(X))
                s = wave/(20*pi)
                a = a_star+(m-lam*s)/q
                shift = eta+(2+hits+(1-lam)/4)*s+theta
                strip = q*((1-a*v*v-y) % 1)
                x, v_next = (strip+shift) % 1, (v+np.floor(strip))/q
                expected = (q*U-m*v*v+eta+theta+beta*wave/(2*pi)) % 1
                assert np.max(abs((x-expected+.5) % 1-.5)) < 1.e-12
                row = np.floor(q*v_next)
                v_back = q*v_next-row
                first = ((x-shift) % 1+row)/q
                y_back = (1-a*v_back**2-first) % 1
                np.testing.assert_allclose(v_back, v, rtol=0, atol=1.e-12)
                np.testing.assert_allclose(y_back, y, rtol=0, atol=1.e-12)
                grid = np.sort(x)
                gaps = np.diff(np.r_[grid, grid[0]+1])
                np.testing.assert_allclose(gaps, 1/size, rtol=0, atol=1.e-12)


def _bessel(r, beta):
    """J_r(beta), beta in [0,.5], by its rapidly converging power series."""
    assert r >= 0 and 0 <= beta <= .5
    term = (beta/2)**r/factorial(r)
    total = term
    for m in range(1, 13):
        term *= -(beta/2)**2/(m*(m+r))
        total += term
    return total


def _grid(a, size, nodes, beta):
    """Midpoint grids for S0, S, the sine shear, and its second sideband.

    This is the multichannel version of henon_joint_windows._grid.
    The nearest-integer frequencies are monotone, so each channel can
    sum all coefficients in a given frequency bin using reduceat.
    """
    X = len(a.slope)
    phase = (2*pi/sqrt(X))*np.arange(X, 2*X)
    twist = beta*np.sin(phase)
    # Only the real part of S2 is needed since J_{-2}=J_2.
    weights = np.stack([a.weight, a.weight*np.cos(phase), a.weight*np.sin(phase),
                        a.weight*np.cos(twist), a.weight*np.sin(twist),
                        a.weight*np.cos(2*phase)])
    freq = np.rint(a.slope/2).astype(np.int64)
    assert 0 < freq[-1] <= freq[0] < size//2 and np.all(np.diff(freq) <= 0)
    starts = np.r_[0, np.flatnonzero(np.diff(freq))+1]
    bins = freq[starts]
    modes = np.zeros((len(weights), size//2+1), dtype=np.complex128)
    offset, shift = a.slope/2-freq, freq/(2*size)
    x = (2*np.arange(size)+1.)/size-1
    num, denom = np.zeros((len(weights), size)), np.zeros(size)
    for r in range(nodes):
        angle = pi*(r+.5)/nodes
        root = np.cos(angle)
        t = (3+root)/2
        y = a.slope*t
        z = np.sqrt((y-a.h)*(y+a.h))
        # z/2 = freq*t + offset*t - h^2/(2*(y+z)).
        phase = (2*pi)*(shift+offset*t-.5*a.h**2/(y+z))
        s, c = np.sin(phase), -np.cos(phase)
        for channel, w in zip(modes, weights):
            channel.real[bins] = np.add.reduceat(w*s, starts)
            channel.imag[bins] = np.add.reduceat(w*c, starts)
        factor = ((-1)**r*np.sin(angle))/(x-root)
        denom += factor
        num += factor*np.fft.irfft(modes, n=size, axis=1)
    return (size/2)*num/denom


def _saddle(a, t):
    """Return the threshold-corrected phase in cycles and finite-X amplitude."""
    X = len(a.slope)
    theta = a.h**2/(4*X*t)
    assert theta.max() <= .25
    v = np.ones_like(t)
    for _ in range(8):
        D = 1-theta*v**2
        v -= (v*v*np.sqrt(D)-1)*np.sqrt(D)/(v*(3*D-1))
    D = 1-theta*v**2
    assert np.max(np.abs(v*v*np.sqrt(D)-1)) < 2.e-15 and D.min() > 1/3
    u = np.sqrt(t)*v
    kappa = .5-1.5/a.h
    # The positive exponential in sin contributes -1/4 cycle and the
    # positive Hessian contributes +1/8. The shear uses n, not n+kappa.
    phase = np.sqrt(X*t)*(v+np.sqrt(D)/v)-.125-kappa/sqrt(X)
    curvature = (3*D-1)/(u*D)
    i = X*(u-1)-kappa
    s = np.clip(2*np.minimum(i+.5, X-.5-i)/a.L-.5, 0, 1)
    weight = s**4*(35+s*(-84+s*(70-20*s)))
    return phase, weight/(2*np.sqrt(curvature))


def _measure(a, size, nodes, verify=False):
    X = len(a.slope)
    t = 1+(np.arange(size)+.5)/size
    beta = _beta(X)
    j0, j1, j2 = [_bessel(r, beta) for r in range(3)]
    plain, re, im, sr, si, second = _grid(a, size, nodes, beta)
    S = re+1j*im
    sine = sr+1j*si
    if verify:
        twist = np.exp((2j*pi/sqrt(X))*np.arange(X, 2*X))
        sin_twist = np.exp(1j*beta*twist.imag)
        circle = 2*pi*np.arange(1024)/1024
        coeff = np.fft.fft(np.exp(1j*beta*np.sin(circle)))/1024
        np.testing.assert_allclose(coeff[[0, 1, -1, 2, -2]], [j0, j1, -j1, j2, j2],
                                   rtol=0, atol=2.e-15)
        for idx in (0, 1, size//4, size//2, 3*size//4, size-1):
            z = np.sqrt((a.slope*t[idx])**2-a.h**2)
            terms = a.weight*np.sin(pi*z)
            np.testing.assert_allclose([plain[idx], S[idx], sine[idx], second[idx]],
                                       [terms.sum(), (terms*twist).sum(),
                                        (terms*sin_twist).sum(), (terms*(twist**2).real).sum()],
                                       rtol=0, atol=1.e-9*X**.75)
    S /= X**.75
    sine /= X**.75
    plain = plain/X**.75
    energy = np.mean(abs(S)**2)
    phase, amp = _saddle(a, t)
    demod = S*np.exp((-2j*pi)*phase)
    raw = S*np.exp((-4j*pi)*np.sqrt(X*t))
    # Pair the positive and negative spatial modes, retaining the r=2
    # term explicitly to check the endpoint near t=2 at finite X.
    T = amp*np.exp((2j*pi)*phase)
    template = j1*(T-T.conj())
    sine_energy = np.mean(abs(sine)**2)
    higher = sine-j0*plain-j1*(S-S.conj())
    second_pair = 2*j2*second/X**.75

    def share(signal, template):
        return (abs(np.mean(signal*template.conj()))**2
                /(np.mean(abs(signal)**2)*np.mean(abs(template)**2)))

    return dict(energy=energy, plain=np.mean(plain**2),
                raw=share(raw, t**.25), matched=share(demod, t**.25),
                amplitude=np.mean(demod), predicted=np.mean(amp**2),
                residual=np.mean(abs(demod-amp)**2)/energy,
                fitted=share(demod, amp), beta=beta, sine=sine_energy,
                sine_pred=np.mean(abs(template)**2), sine_fit=share(sine, template),
                sine_ratio=sine_energy/(2*j1**2*energy),
                higher=np.mean(abs(higher)**2)/sine_energy,
                second=np.mean(second_pair**2)/sine_energy,
                beyond2=np.mean(abs(higher-second_pair)**2)/sine_energy)


def windows(powers=DEFAULT, nodes=48):
    """Dict indexed by b with X=2^(3b+1), h=2^(b+1), alpha=1/4, nu=1.

    raw and matched are the projection energy shares on t^(1/4) times
    the carrier, before and after threshold correction. amplitude is the
    mean of S/X^(3/4) demodulated with the corrected phase. predicted,
    residual and fitted are the squared norm of the finite-X template,
    relative squared error and projection share on that template.

    sine_pred and sine_fit use J_1(beta)*(T-conj(T)) for the sine shear.
    sine_ratio compares its measured energy with 2*J_1(beta)^2*energy.
    higher, second and beyond2 report the squared norms of spatial
    modes |r|>=2, |r|=2 and |r|>=3, relative to the measured sine
    energy. The terms in this decomposition need not be orthogonal.
    """
    assert nodes >= 8 and nodes % 2 == 0
    records = {}
    for b in powers:
        a = _block(b)
        X = len(a.slope)
        # The sine-shear cross term oscillates twice as fast as the saddle.
        size = max(65536, 1 << (X.bit_length()//2+7))
        records[b] = dict(X=X, R=2*X**1.5, h=a.h, L=a.L, samples=size, nodes=nodes,
                          **_measure(a, size, nodes))
    return records


def limit():
    """Stationary-phase prediction. The omitted phase grows like X^(1/6)."""
    energy = (2**1.5-1)/12
    return dict(energy=energy, plain=0., raw=0., matched=1.,
                amplitude=2*(2**1.25-1)/(5*sqrt(2)),
                predicted=energy, residual=0., fitted=1., sine_fit=1., sine_ratio=1.,
                higher=0., second=0., beyond2=0.)


def check(rows):
    """Compare selected speeds and direct sums, then refine all diagnostics."""
    from fractions import Fraction

    check_map()
    change = 0.
    for b, row in rows.items():
        a = _block(b)
        X = row["X"]
        for i in (0, X//2, X-1):
            first = (X+i)*a.h-1
            exact = sum(Fraction(1, n) for n in range(first, first+a.h))
            assert abs(a.slope[i]/(row["R"]*float(exact))-1) < 2.e-15
        fine = _measure(a, 2*row["samples"], row["nodes"]+16, verify=True)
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
    if args.check:
        print(f"Checks passed. Largest change on grid refinement: {check(rows):.3g}")
    print("b X energy plain raw matched predicted residual fitted amplitude")
    for b, r in [*rows.items(), ("limit", limit())]:
        print(b, r.get("X", "-"), *(f"{r[k]:.9g}" for k in
              ("energy", "plain", "raw", "matched", "predicted",
               "residual", "fitted", "amplitude")))
    print("b beta sine sine_pred sine_fit sine_ratio higher second beyond2")
    for b, r in rows.items():
        print(b, *(f"{r[k]:.9g}" for k in
              ("beta", "sine", "sine_pred", "sine_fit", "sine_ratio",
               "higher", "second", "beyond2")))
