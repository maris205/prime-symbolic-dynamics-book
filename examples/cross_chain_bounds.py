"""Finite identities used in sections 12.307–12.309. Python 3.10+, NumPy."""
from math import gcd, lcm
import numpy as np


def fourier(a):
    return np.fft.fft(a)/len(a)


def fejer_test(rng, M, T):
    """Deliberately sparse winding with arbitrary phases on its columns."""
    J = (4*M+T-1)//T
    assert 2*J <= M
    count = M//(4*T)
    ids = rng.choice(M, count, replace=False)
    phase = rng.random(count)
    mu = count/M
    k = np.arange(1-T, T)
    j = np.arange(1-J, J)
    weights = (1-abs(k[:, None])/T)*(1-abs(j[None, :])/J)
    C = (np.exp(2j*np.pi*np.outer(k, phase)) @
         np.exp(-2j*np.pi*np.outer(ids/M, j)))/M
    mass = weights*abs(C)**2
    off = mass[np.ix_(k != 0, j != 0)].sum()
    assert mass.sum() >= T*J/M*mu - 1.e-14
    assert off >= (4-1-.25)*mu - 1.e-14

    def kernel(y, size):
        a = np.arange(size)
        return abs(np.exp(2j*np.pi*y[..., None]*a).sum(axis=-1))**2/size
    real = kernel(np.subtract.outer(phase, phase), T)
    real *= kernel(np.subtract.outer(ids, ids)/M, J)
    return abs(real.sum()/M**2-mass.sum())


def smooth(t):
    u = (t-.8)/.05
    out = np.zeros_like(t, dtype=float)
    valid = abs(u) < 1.
    out[valid] = np.exp(1.-1./(1.-u[valid]**2))
    return out


def overlap_test(rng, M, R, k, A, P=6):
    """Direct band sum vs. two extended periods and translated kernels."""
    L = lcm(M, R)
    assert gcd(P, M*R) == 1
    a = .5*np.exp(2j*np.pi*rng.random(M))
    g = .5*np.exp(2j*np.pi*rng.random(R))
    g[rng.random(R) < .75] = 0
    i = np.arange(M*A)
    use = (np.gcd(i, P) == 1) & ((i*R) % (k*M) == 0)
    i = i[use]
    j = i*R//(k*M)
    shift = .5*(1-1/k)
    direct = np.sum(smooth(i/(M*A))*np.exp(2j*np.pi*i/M*shift)
                    *fourier(a)[i % M].conj()*fourier(g)[j % R])

    # l/L is the band. A multiple of kL may wrap, so use addition at
    # repeated indices in the physical convolution.
    l = np.arange(L*A)
    l = l[smooth(l/(L*A)) > 0]
    n = k*L
    ma = fourier(np.tile(a, L//M))[l % L]
    mg = fourier(np.tile(g, n//R))[l % n]
    coeff = fourier((np.gcd(np.arange(P), P) == 1).astype(float))
    freq = addr = 0j
    seq = np.zeros(n, dtype=complex)
    seq[::k] = np.tile(a, L//M).conj()/L
    # The convolution index is v-kn, whereas the kernel uses kn-v.
    for h in range(P):
        xi = shift + h*M/P
        W = smooth(l/(L*A))*np.exp(2j*np.pi*l*xi/L)
        freq += coeff[h]*np.sum(W*ma.conj()*mg)
        bins = np.zeros(n, dtype=complex)
        np.add.at(bins, l % n, W)
        conv = np.fft.ifft(np.fft.fft(seq)*np.fft.fft(np.fft.fft(bins)))
        addr += coeff[h]*np.mean(np.tile(g, n//R)*conv)
    return max(abs(freq-direct), abs(addr-direct)), abs(direct)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O to keep the checks enabled.")
    rng = np.random.default_rng(12586)
    errors = [fejer_test(rng, M, T) for M in (385, 1001, 5005)
              for T in (32, 48, 64)]
    rows = [overlap_test(rng, M, R, k, A)
            for M, R in [(35, 77), (77, 35), (35, 55)]
            for k in (5, 7, 11, 13, 37, 71) for A in (12, 29)]
    maximum = max(error for error, _ in rows)
    live = sum(value > 1.e-12 for _, value in rows)
    assert max(errors) < 1.e-13 and maximum < 1.e-12 and live >= 12
    print("Fejer cases, max error:", len(errors), max(errors))
    print("Kernel cases, nonzero, max error:", len(rows), live, maximum)
