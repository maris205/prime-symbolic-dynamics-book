"""Finite identity checks for sections 12.315–12.321. Python 3.10+, NumPy."""
from math import gcd, pi
import numpy as np


def fourier(a):
    return np.fft.fft(a, axis=-1)/a.shape[-1]


def scale_checks(phi, winding, T):
    """Compare spatial arrays with angular expansions, before asymptotics."""
    M = len(phi)
    n = T//2
    centre = (np.arange(T)+.5)/T
    dist = (phi[None, :]-centre[:, None]+.5) % 1 - .5
    norm = T*n*(2*n*n+1)/3
    w = (n*np.sinc(n*dist)/np.sinc(dist))**4/norm
    assert np.max(abs(w.sum(axis=0)-1)) < 2.e-13
    labels = np.floor(T*phi).astype(int)
    assert np.min(w[labels, np.arange(M)]) > .43
    # Fourier coefficients of |1+...+e((n-1)y)|^4 via two triangular sums.
    tri = n-abs(np.arange(1-n, n))
    gamma = np.convolve(tri, tri)/norm
    angular = np.arange(2-T, T-1)
    coef = np.exp(-2j*pi*centre[:, None]*angular)*gamma
    err = 0.
    F = 0.
    for q in np.unique(winding):
        mask = winding == q
        a = w*mask
        mu = np.bincount(labels[mask], minlength=T)/M
        F += (mu/np.sqrt(1+T*mu)).sum()
        soft = a.mean(axis=1)
        G = a-mask/T
        # k=0 must be removed separately for each winding.
        coeff = coef.copy()
        coeff[:, angular == 0] = 0
        C = fourier(mask*np.exp(2j*pi*angular[:, None]*phi))
        actual = fourier(G)
        err = max(err, np.max(abs(actual-coeff @ C)))
        bound = (2/T)*(abs(C[angular != 0])**2).sum(axis=0)
        assert np.all((abs(actual)**2).sum(axis=0) <= bound+1.e-12)
        for length in (1, 4, 11, M+3):
            # A direct cyclic sum and the Fourier variance, including wrapping.
            window = np.arange(length)
            offsets = np.arange(M)
            centred = G-G.mean(axis=1, keepdims=True)
            sums = np.zeros_like(centred)
            for step in window:
                sums += np.roll(centred, -step, axis=1)
            kernel = np.exp(2j*pi*window[:, None]*offsets/M).mean(axis=0)
            kernel[0] = 0.
            err = max(err, np.max(abs((sums/length).var(axis=1)
                                      -(abs(actual*kernel)**2).sum(axis=1))))
        for cutoff in (1., 2.5, 4.):
            dense = T*soft > cutoff
            dense_w = w[dense].sum(axis=0)
            for k in (2*T+1, 4*T, 7*T):
                base = mask*np.exp(2j*pi*k*phi)
                d = fourier(base*dense_w)
                s = fourier(base*(1-dense_w))
                shifted = fourier(mask*np.exp(2j*pi*(k+angular[:, None])*phi))
                err = max(err, np.max(abs(d-coef[dense].sum(axis=0) @ shifted)),
                          np.max(abs(d+s-fourier(base))))
                rhs = dense.mean()*(abs(shifted)**2).sum(axis=0)
                assert np.all(abs(d)**2 <= rhs+1.e-12)
                assert np.sum(abs(s)**2) <= soft[~dense].sum()+1.e-12
    return F, err


def grid_checks():
    longest = 0
    count = 0
    for M in (35, 77, 385, 1001):
        for k in range(2, 129):
            g = gcd(k, M)
            a = k//g
            for s in (0, 2, M-1):
                residues = (s+M*np.arange(k)) % k
                assert np.array_equal(np.sort(residues),
                                      np.repeat(s % g+g*np.arange(a), g))
                for A in (2., 10., 35.5):
                    y = (residues/k-.137+.5) % 1 - .5
                    ratio = (A/(1+A*abs(y))**2).mean()/(1+A/a)
                    longest = max(longest, ratio)
            count += 1
    return count, longest


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Checks require assertions enabled.")
    rng = np.random.default_rng(12595)
    errors = []
    for M in (35, 77, 143):
        col = np.arange(M)
        for phi in (rng.random(M), np.round(8*rng.random(M)) % 8/8,
                    np.where(col % 5 == 0, col/M, 0.)):
            winding = np.where(col % 11 == 0, 7, 1+col % 2)
            prev = 1.
            for T in (2, 4, 8, 16, 32, 64):
                F, error = scale_checks(phi, winding, T)
                assert F <= prev+2.e-14
                prev = F
                errors.append(error)
    checks, peak = grid_checks()
    assert max(errors) < 1.e-11 and peak < 3
    print("Table-scale cases and max Fourier/variance error:", len(errors), max(errors))
    print("Grid pairs and largest observed normalized mean:", checks, peak)
