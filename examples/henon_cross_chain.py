"""Frozen spatial overlaps for two chains using one common translation.

At each level the rare label is a centred interval of odd length m in
Z/bZ. The complementary label uses the rest. The phase includes the half
grid. 'ind' gives every level its own shift, 'par' shares only at even
distances and 'all' shares across the segment. Repeats have fresh shifts.

The means are divided by C_* zeta(3/2). For fixed D we take the spatial
limit b -> infinity before letting D grow. These are spectral sums with
zero width corrections, not finite-height lattice counts.
"""
from math import isqrt, pi

import numpy as np

if __package__:
    from .henon_memory_overlap import Z, _eta, _hurwitz
else:
    from henon_memory_overlap import Z, _eta, _hurwitz


DEFAULT = (5*7, 7*11, 11*13, 5*7*11, 7*11*13, 47*53, 5*7*11*13,
           7*11*13*17, 211*223, 5*7*11*13*17, 401*409, 7*11*13*17*19,
           787*797)
P = 1/6
RATIO = 2**(-1.5)
ALT = (1-2**(-.5))*Z


def size(b):
    """Odd integer nearest b^(1/4). An odd b excludes midpoint ties."""
    if b < 3 or b % 2 == 0:
        raise ValueError("b must be odd and >= 3")
    return 2*(isqrt(isqrt(b))//2)+1


def low_modes(b):
    """Return b^(3/2) times the single and paired squared amplitudes."""
    m = size(b)
    t = pi/b
    s1 = np.sin(m*t)/(b*np.sin(t))
    # s2/s1 = cos(m*t)/cos(t). Avoid subtracting nearly equal numbers.
    diff = -2*s1*np.sin((m+1)*t/2)*np.sin((m-1)*t/2)/np.cos(t)
    return b**1.5*s1**2, b**1.5*diff**2


def frozen(b, h_max=3, verify=False):
    """One row for h=0,...,h_max, with b|j and b not dividing j separate."""
    m = size(b)
    j = np.arange(1, b+1, dtype=np.int64)
    x = j/b
    # The centred real sinc is b-periodic for odd m. Evaluate it near zero.
    u = (j-np.where(j > b//2, b, 0))/b
    sinc = (m/b)*np.sinc(m*u)/np.sinc(u)
    # Every positive j is a representative in [1,b] plus n*b. Combining
    # the centre and the half-grid gives (-1)^j at positive distances.
    # Since b is odd, the translates alternate as well.
    alt = np.where(j % 2, -1., 1.)*_eta(x)
    diag = np.empty_like(x)
    for i in range(0, b, 8192):
        diag[i:i+8192] = _hurwitz(x[i:i+8192])
    if verify:
        mask = abs(np.arange(b)-b//2) <= m//2
        assert mask.sum() == m
        dft = np.fft.fft(np.stack([mask, ~mask]))/b
        np.testing.assert_allclose(np.sum(abs(dft)**2), 1., atol=2.e-14, rtol=0)
        pair = np.exp(-1j*pi*x[:2])*dft[0, 1:3]
        np.testing.assert_allclose(low_modes(b), b**1.5*np.abs([pair[0], pair.sum()])**2,
                                   rtol=1.e-8, atol=1.e-21)
    dc = np.empty(h_max+1)
    other = np.empty_like(dc)
    for h in range(h_max+1):
        freq = pow(2, h, b)*j % b
        overlap = 2*sinc*sinc[freq-1]
        overlap[-1] = (m/b)**2+(1-m/b)**2
        weight = alt if h else diag
        terms = overlap*weight
        dc[h], other[h] = terms[-1], terms[:-1].sum()
        if verify:
            # Use the original (non-centred) complex DFT and the half-grid.
            mixed = (dft[:, freq]*dft[:, j % b].conj()).sum(axis=0)
            numerator = ((pow(2, h, 2*b)-1)*j) % (2*b)
            phase = np.exp(-1j*pi*numerator/b)
            sign = np.where(j % 2, -1., 1.) if h else 1.
            np.testing.assert_allclose(phase*mixed, sign*overlap,
                                       atol=3.e-14, rtol=0)
            via_fft = np.sum((phase*mixed).real*sign*weight)
            assert abs(via_fft-terms.sum()) < 2.e-11
    return dict(m=m, low=low_modes(b), dc=dc, other=other, total=dc+other)


def windows(moduli=DEFAULT, h_max=3, verify=False):
    return {b: frozen(b, h_max, verify) for b in moduli}


def means(D=None, row=None):
    """Return ind, par and all. Omit row for b=infinity, D for D=infinity."""
    if D is None:
        if row is not None:
            raise ValueError("take the spatial limit before the infinite segment")
        even = -3*ALT*RATIO**2/(1-RATIO**2)
        full = -3*ALT*RATIO/(1-RATIO)
    else:
        if D < 1 or (row is not None and D > len(row["total"])):
            raise ValueError("need a positive D and all distances up to D-1")
        h = np.arange(1, D)
        cross = -3*ALT if row is None else row["total"][1:D]
        terms = (1-h/D)*RATIO**h*cross
        even, full = terms[1::2].sum(), terms.sum()
    diag = (1+P)/2*(3*Z if row is None else row["total"][0])
    return np.array([diag, diag+even, diag+full])


def gains(D=None):
    """Percent reduction with a common shift relative to par, then ind."""
    ind, par, common = means(D)
    return 100*(1-common/np.array([par, ind]))


def check(rows):
    # Independent grouping of positive and negative translates by parity.
    x = np.arange(1, 386)/385
    regrouped = RATIO*(_hurwitz(x/2)-_hurwitz((x+1)/2))
    np.testing.assert_allclose(_eta(x), regrouped, rtol=2.e-14, atol=2.e-14)
    assert abs(_hurwitz(np.array(1.))-Z) < 1.e-14
    for b, row in rows.items():
        m = size(b)
        expected = np.full(len(row["dc"]), -ALT)
        expected[0] = Z
        np.testing.assert_allclose(row["dc"], expected*((m/b)**2+(1-m/b)**2),
                                   rtol=2.e-14, atol=2.e-14)
    # Verify pair counts without collapsing pairs at equal distance.
    D = 13
    row = frozen(385, D-1, verify=True)
    ind = (1+P)*row["total"][0]/2
    direct = np.full(3, ind)
    for i in range(D):
        for j in range(i+1, D):
            h = j-i
            direct[1+h % 2:] += RATIO**h*row["total"][h]/D
    np.testing.assert_allclose(means(D, row), direct, atol=2.e-14, rtol=0)
    # At large b the stable difference still resolves the leading term.
    b = 10001**4
    single, residual = low_modes(b)
    assert abs(single-1) < 1.e-13
    assert abs(b**3*residual/(pi**4/4)-1) < 3.e-8
    np.testing.assert_allclose(gains(), [21.85569748, 27.46090637], atol=5.e-9, rtol=0)
    print("Checks passed: complex FFT, translates, pair counts, low modes and limits.")


if __name__ == "__main__":
    from argparse import ArgumentParser
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    if args.check and not __debug__:
        parser.error("run --check without -O")
    rows = windows(verify=args.check)
    print("b m single paired dc0 other0 dc1 other1 S0 S1 S2 S3")
    for b, row in rows.items():
        values = [*row["low"], row["dc"][0], row["other"][0],
                  row["dc"][1], row["other"][1], *row["total"]]
        print(b, row["m"], *(f"{v:.10g}" for v in values))
    print("limit  -  1  0", Z, 2*Z, -ALT, -2*ALT, 3*Z, *([-3*ALT]*3))
    print("D ind par all reduction_vs_par_percent reduction_vs_ind_percent")
    for D in (1, 2, 4, 8, 16, 32, 64, 128, None):
        print(D or "limit", *(f"{v:.10f}" for v in (*means(D), *gains(D))))
    if args.check:
        check(rows)
