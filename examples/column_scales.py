"""Conditional response of column-dependent shifts at six scales.

The two copies in pair h use one common random translation for class c,
followed by opposite deterministic offsets. H is the real old/new cross
moment divided by the old squared modulus, with no factor of two. Neither
H nor the optional one-column second moment is a full spectral variance.
"""
from argparse import ArgumentParser
import numpy as np


S = 64
N = S.bit_length()-1
X = 1/(64*S)
A = 131072
T = A//(64*S)
R = 4**2
MODES = ("consecutive", "dyadic")
MAX_K = (2**N+1)*T


def routing():
    """Return the class of each old phase interval and its scale in pair h."""
    ell = np.arange(15)
    probes = 2*(2**R+ell)+7
    classes = (probes % 3 == 0).astype(int)+(probes % 5 == 0)
    table = 1+(np.arange(N)[:, None]+classes) % N
    return classes, table


def centres(mode):
    d = np.arange(1, N+1)
    if mode == "consecutive":
        return (d+1)*T
    if mode == "dyadic":
        return 2**d*T
    raise ValueError("unknown arrangement")


def triangular(k):
    return np.maximum(0., 1-abs(k)/T)


def coefficients(k, mode):
    """Fourier moments of the N densities. The first axis indexes d."""
    k = np.asarray(k)
    centre = centres(mode).reshape((N,)+(1,)*k.ndim)
    return triangular(k)-.5*(triangular(k-centre)+triangular(k+centre))


def response(k, mode):
    return 2*np.cos(np.pi*np.asarray(k)/(2*A))*coefficients(k, mode).sum(axis=0)


def single_column(k, mode):
    """Conditional mean and mean square including the unit old column.

    For this separate diagnostic the beta in distinct pairs are independent.
    Within a pair both copies use the same beta.
    """
    c = 2*np.cos(np.pi*k/(2*A))
    b = coefficients(k, mode)
    mean = 1+c*b.sum()
    return mean, mean**2+c**2*(1-b**2).sum()


def direct_moments(mode, length):
    """Trapezoidal integration via a DFT. Bandwidth rules out aliasing."""
    assert length > int(centres(mode)[-1])+T-1+MAX_K
    grid = np.arange(length)
    phase = (np.arange(T)[:, None]*grid % length)/length
    waves = np.exp(2j*np.pi*phase)
    phi = abs(waves.sum(axis=0))**2/T
    phase = (centres(mode)[:, None]*grid % length)/length
    density = phi*(1-np.cos(2*np.pi*phase))
    assert density.min() >= -1.e-15
    np.testing.assert_allclose(density.mean(axis=1), 1., rtol=0, atol=2.e-14)
    return np.fft.ifft(density, axis=1)[:, :MAX_K+1]


def direct_cross(mode, moments):
    """Test the formula on a complex old table with all 15 intervals used."""
    k = np.arange(MAX_K+1)
    ell = np.arange(15)[:, None]
    phase = (ell+(ell+1)/17)/15
    assert np.array_equal(np.floor(15*phase), ell)
    # Spatial mode 1 on 31 cells with the usual half-cell phase.
    columns = np.exp(2j*np.pi*(k*phase-(ell+.5)/31))/15
    old = columns.sum(axis=0)
    assert np.min(abs(old)) > .002
    added = np.zeros_like(old)
    classes, table = routing()
    plus = np.exp(2j*np.pi*k/(4*A))
    for h in range(N):
        for c in range(3):
            keep = classes == c
            d = table[h, keep]
            assert np.all(d == d[0])
            z = columns[keep].sum(axis=0)*moments[d[0]-1]
            added += z*plus+z*plus.conj()
    target = response(k, mode)
    cross = added*old.conj()/abs(old)**2
    np.testing.assert_allclose(added, target*old, rtol=0, atol=1.e-13)
    return float(np.max(abs(cross-target)))


def compute():
    k = np.arange(MAX_K+1)
    classes, table = routing()
    return dict(classes=classes, table=table, k=k,
                **{mode: response(k, mode) for mode in MODES})


def check(data):
    assert R == 16 and T == 32 and N == 6 and A*X == T
    assert np.bincount(data["classes"]).tolist() == [8, 6, 1]
    expected = np.broadcast_to(np.arange(1, N+1)[:, None], (N, 15))
    np.testing.assert_array_equal(np.sort(data["table"], axis=0), expected)
    k = data["k"]
    for mode in MODES:
        moment = direct_moments(mode, 8192)
        refined = direct_moments(mode, 16384)
        moment_err = float(np.max(abs(moment-coefficients(k, mode))))
        grid_err = float(np.max(abs(moment-refined)))
        cross_err = direct_cross(mode, moment)
        assert max(moment_err, grid_err) < 5.e-14 and cross_err < 1.e-12
        print(mode, "DFT, grid, old/new cross errors:", moment_err, grid_err, cross_err)
        assert abs(data[mode][T//2]-N*np.cos(np.pi*T/(4*A))) < 1.e-14
        for j in centres(mode):
            # An independent second-moment check uses the DFT first moments
            # and the squared modulus of the two copies with shared beta.
            c = np.exp(2j*np.pi*j/(4*A))
            pair = (c+c.conjugate())*moment[:, j]
            m1, m2 = single_column(j, mode)
            tested = abs(1+sum(pair))**2 + N*abs(c+c.conjugate())**2-sum(abs(pair)**2)
            assert abs(m1-(1+sum(pair))) < 1.e-13 and abs(m2-tested) < 1.e-12
    kept = (k >= 2*T) & (k <= (N+1)*T)
    np.testing.assert_allclose(data["consecutive"][kept],
                               -np.cos(np.pi*k[kept]/(2*A)), rtol=0, atol=1.e-14)
    for j in centres("dyadic"):
        kept = abs(k-j) <= .1*T
        np.testing.assert_allclose(data["dyadic"][kept],
                                   -np.cos(np.pi*k[kept]/(2*A))*triangular(k[kept]-j),
                                   rtol=0, atol=1.e-14)
        assert np.all(data["dyadic"][kept] < -.9)
    assert data["dyadic"][3*T] == 0 and data["consecutive"][3*T] < -.99
    print("Checks passed.")


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    if args.check and not __debug__:
        parser.error("run --check without -O")
    data = compute()
    print("S N X a T r:", S, N, X, A, T, R)
    print("classes:", data["classes"])
    print("d by pair and phase bin:\n", data["table"])
    print("k, k/T, consecutive H, dyadic H")
    for j in (T//2, T, 2*T, 3*T, 4*T, 7*T, 8*T, 16*T, 32*T, 64*T):
        print(j, j/T, *(data[mode][j] for mode in MODES))
    near = np.concatenate([j+np.arange(-(T//10), T//10+1) for j in centres("dyadic")])
    print("dyadic near-centre k count, H min and max:", len(near),
          data["dyadic"][near].min(), data["dyadic"][near].max())
    print("unit column at k=2T, mean and mean square:", *single_column(2*T, MODES[0]))
    if args.check:
        check(data)
