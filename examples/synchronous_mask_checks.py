"""Finite checks of the synchronous alias mask and angular split. Python 3.10+, NumPy."""
from math import gcd, lcm, prod
import numpy as np


def e(x):
    return np.exp(2j*np.pi*x)


def fourier(x):
    return np.fft.fft(x, axis=-1)/x.shape[-1]


def alias_mask(M, k, n, W, J0, primes):
    """Compare the direct sum, signed Fejer translates and unsigned majorant."""
    d = gcd(k, M)
    assert d > 1 and k > 2*n*W
    a = (k//d)//gcd(k//d, n)
    y = .5-n*(np.arange(M)+.5)/k
    P = prod(primes)
    mu = {1: 1}
    for p in primes:
        mu.update({p*l: -sign for l, sign in mu.items()})
    J = np.arange(J0-W+1, J0+W)
    assert np.array_equal(J % a == 0, (n*M*J) % k == 0)
    weights = (1-abs(J-J0)/W)*(np.gcd(J, P) == 1)*(J % a == 0)
    direct = weights @ e(J[:, None]*y)
    signed, major = np.zeros(M, complex), np.zeros(M)
    for l, sign in mu.items():
        L = lcm(l, a)
        z = (y+np.arange(L)[:, None]/L+.5) % 1-.5
        fejer = W*(np.sinc(W*z)/np.sinc(z))**2
        signed += sign*(fejer*e(J0*z)).mean(axis=0)
        major += fejer.mean(axis=0)
    assert np.all(abs(direct) <= major+1.e-10)
    # No nonzero offset in the triangle wraps onto the spatial zero mode.
    spectrum = np.zeros(M, complex)
    for m in range(1-W, W):
        if m % a:
            continue
        assert n*M*m % k == 0 and 2*abs(n*M*m//k) < M
        count = sum(m % l == 0 for l in mu)
        spectrum[-n*M*m//k] = (1-abs(m)/W)*count*e(m*(.5-n/(2*k)))
    err = max(abs(major.mean()-len(mu)), max(abs(direct-signed)),
              max(abs(fourier(major)-spectrum)))
    return major, spectrum, err


def split_mask(phi, Q, T, D, major, spectrum):
    """Separate the angular mean before using the original nonzero-order weights."""
    M, r = len(phi), T//2
    center = (np.arange(T)+.5)/T
    dist = (phi-center[:, None]+.5) % 1-.5
    norm = T*r*(2*r*r+1)/3
    w = (r*np.sinc(r*dist)/np.sinc(dist))**4/norm
    mass = T*(Q*w).mean(axis=1)
    middle = (mass > 1) & (mass <= D)
    light = Q*(1-w[mass > D].sum(axis=0))
    base = Q*(1-w[mass > 1].sum(axis=0))
    split = base+Q*w[middle].sum(axis=0)
    tri = r-abs(np.arange(1-r, r))
    l = np.arange(2-T, T-1)
    coeff = np.convolve(tri, tri)/norm*e(-center[middle, None]*l).sum(axis=0)
    mean = middle.mean()
    assert abs(coeff[l == 0].item()-mean) < 1.e-13
    coeff, l = coeff[l != 0], l[l != 0]
    C = fourier(Q*e(l[:, None]*phi))
    remainder = fourier(light-base-mean*Q)
    err = max(max(abs(light-split)), max(abs(remainder-coeff @ C)))
    j = np.flatnonzero(spectrum)[1:]
    x = np.minimum(j, M-j)/M
    energy = np.sum(abs(C[:, j])**2*(abs(l[:, None])*x)**(-1.5), axis=0)
    bound = np.sqrt(mean*energy)*(T*x)**.75
    assert np.all(abs(remainder[j]) <= bound+1.e-11)
    rhs = (major.mean()*light.mean()+major.max()*(base.mean()+mean*Q.mean())
           +abs(spectrum[j]) @ bound)
    assert (light*major).mean() <= rhs+1.e-10
    return err, middle.any()


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Checks require assertions enabled.")
    rng = np.random.default_rng(12603)
    aliases, errors, active = [], [], 0
    for M, k, n, W in ((35, 35, 1, 12), (77, 55, 1, 14), (143, 66, 3, 10),
                       (221, 91, 2, 19), (221, 13, 1, 6)):
        s = np.arange(M)
        for primes in ((2, 3), (2, 3, 5)):
            B, spec, error = alias_mask(M, k, n, W, 4*W+1, primes)
            aliases.append(error)
            for phi in (rng.random(M), np.where(s % 3, .2, s/M)):
                for T in (8, 16, 32):
                    for D in (1., 3., 8.):
                        error, used = split_mask(phi, s % 5 != 0, T, D, B, spec)
                        errors.append(error)
                        active += int(used)
    assert active and max(aliases+errors) < 1.e-10
    print("Alias masks and max identity error:", len(aliases), max(aliases))
    print("Angular splits, nonempty middle, max error:", len(errors), active, max(errors))
