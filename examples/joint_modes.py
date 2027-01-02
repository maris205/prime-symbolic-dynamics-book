"""Two spatial modes on one nonintegral receiver, with the full class law.

The deterministic calculation uses exact trigonometric quadrature up to
roundoff. The independent-column experiment is a control, not the stratified
sampling scheme. All amplitudes omit the angular cosine factor 1/2.
"""
from argparse import ArgumentParser
from math import gcd
import numpy as np

G, C, D = 769, 11, 1
K = (G+D)//C
P, M, GRID = .5, 5, 1024
W = 2*M-2
TRIALS, BATCH, SEED = 8192, 128, 20261129
SIGNS = np.array([(1, 1), (1, -1), (-1, 1), (-1, -1)])
J = np.arange(1, 4*C+1)


def wave(t):
    return np.exp(2j*np.pi*t)


def squared_fejer(u):
    f = abs(sum(wave(i*u) for i in range(M)))**2/M
    return f**2/((2*M*M+1)/(3*M))


def table():
    """Conditional phase densities and unconditional class probabilities."""
    x = (np.arange(G)+.5)/G
    u = np.arange(GRID)/GRID
    a, b = np.cos(2*np.pi*C*x), np.cos(2*np.pi*3*C*x)
    f, g = squared_fejer(u), squared_fejer(3*u)
    t, q = np.cos(2*np.pi*K*u), np.cos(2*np.pi*3*K*u)
    s, r = SIGNS[:, 0, None], SIGNS[:, 1, None]
    weights = P/4*(1+s*a)*(1+r*b)
    density = (f*(1+s*t)+g*(1+r*q))/2
    return weights, density


def fourier(law):
    """Z[j,k] has phase exp(2πi(ku-jx)); negative indices wrap on both axes."""
    j = np.arange(G)
    j = np.where(j <= G//2, j, j-G)
    spatial = np.fft.fft(law, axis=0)/G
    return np.fft.ifft(spatial, axis=1)*wave(-j[:, None]/(2*G))


def prediction():
    """Compute the ideal array by convolving two triangular Fourier profiles."""
    triangle = 1-abs(np.arange(1-M, M))/M
    coeff = np.convolve(triangle, triangle)/np.dot(triangle, triangle)
    v = np.arange(-W, W+1)
    z = np.zeros((G, GRID))
    for h in (1, 3):
        z[0, h*v] += P/2*coeff
        for side in (-1, 1):
            for orient in (-1, 1):
                z[orient*h*C, side*h*(K+v)] = P/8*coeff
    return z


def control(weights, density, z):
    """One phase draw per active column, reused by both harmonics and all j."""
    rng = np.random.default_rng(SEED)
    class_cdf = np.cumsum(weights, axis=0)
    phase_cdf = np.cumsum(density/GRID, axis=1)
    phase_cdf[:, -1] = 1
    k = np.array([K, 3*K])
    phase = wave(-J/(2*G))
    mean = z[J[None, :], k[:, None]]
    sums = np.zeros(mean.shape)
    for _ in range(TRIALS//BATCH):
        choice = rng.random((BATCH, G))
        tag = (choice[None, :, :] >= class_cdf[:, None, :]).sum(axis=0)
        samples = np.zeros((BATCH, G), dtype=complex)
        for i in range(4):
            where = tag == i
            draw = rng.random(np.count_nonzero(where))
            u = np.searchsorted(phase_cdf[i], draw, side="right")/GRID
            samples[where] = wave(K*u)
        # The fifth outcome is inactivity and its amplitude remains zero.
        for row, h in enumerate((1, 3)):
            readout = np.fft.fft(samples**h, axis=1)[:, J]*phase/G
            sums[row] += np.sum(abs(readout-mean[row])**2, axis=0)
    return sums/TRIALS


def compute():
    weights, density = table()
    law = weights.T @ density
    z = fourier(law)
    ideal = prediction()
    # Conditional moments from the full law, before the spatial average.
    mu = law @ wave(np.arange(GRID)[:, None]*np.array([K, 3*K])/GRID)/GRID
    var = (law.mean(axis=1)[:, None]-abs(mu)**2).mean(axis=0)/G
    observed = control(weights, density, z)
    rows = np.arange(1, G//2+1)
    frac = rows[rows % C != 0]
    return dict(z=z, error=abs(z-ideal).max(), minimum=density.min(),
                mass_error=max(abs(weights.sum(axis=0)-P).max(),
                               abs(density.mean(axis=1)-1).max()),
                fraction_error=abs(z[frac]).max(), theoretical=var, observed=observed)


def check_addresses():
    """Exact selection tests for odd frequencies and paired address windows."""
    from fractions import Fraction
    from itertools import combinations
    K0, M0 = 105, 105
    q0 = K0*4
    probes = hits = 0
    for q in range(1, 257):
        ratio = Fraction(q0, q)
        T, C0 = ratio.numerator, ratio.denominator
        period = 315
        for v in range(-8, 9):
            k = ratio*Fraction(K0+2*v, K0)
            for j in (M0, 3*M0-2, 3*M0, 3*M0+2):
                jp = j*period/(ratio*M0)
                direct = k.denominator == jp.denominator == 1
                lifted = False
                if T % 2 and C0 % 2:
                    L = Fraction(K0, 1)/ratio
                    B = T*M0//gcd(T*M0, C0*period)
                    assert L.denominator == 1
                    lifted = (K0+2*v) % L.numerator == j % B == 0
                assert direct == lifted
                probes += 1
                hits += int(direct)
    assert probes == 17408 and 0 < hits < probes

    # After the parity test, compare addresses with a common power of two.
    primes = [65537, 65539, 65543, 65551]
    products = [1]
    for p in primes:
        assert all(p % j for j in range(2, int(p**.5)+1))
        products += [p*d for d in products]
    checks = 0
    for t, u in combinations(range(1, 5), 2):
        for h in (3*t, 3*t+1):
            for l in (3*u, 3*u+1):
                for d in products:
                    for s in products:
                        a, b = sorted([d*2**l, s*2**h])
                        assert 404*a < 201*b
                        checks += 1
    assert checks == 6144
    print("address probes, hits, separated window pairs:", probes, hits, checks)


def check(data):
    check_addresses()
    assert G % C and gcd(G, C) == 1 and C*K == G+D
    assert G > 8*C and K > 4*W and 2*3*(K+W) < GRID
    assert TRIALS % BATCH == 0 and J[-1] < G//2
    assert data["minimum"] >= -1e-12 and data["mass_error"] < 1e-12
    assert data["error"] < 1e-12 and data["fraction_error"] < 1e-12
    z = data["z"]
    for side in (-1, 1):
        modes = z[np.ix_([C, 3*C], [side*K, side*3*K])]
        np.testing.assert_allclose(modes, P/8*np.eye(2), rtol=0, atol=1e-12)
    np.testing.assert_allclose(data["theoretical"], (P-P**2/32)/G, rtol=1e-12, atol=0)
    np.testing.assert_allclose(data["observed"]/data["theoretical"][:, None],
                               1, rtol=.08, atol=0)
    print("Checks passed.")


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    if args.check and not __debug__:
        parser.error("run --check without -O")
    data = compute()
    print("G, C, d, K, p, m, grid:", G, C, D, K, P, M, GRID)
    print("probes, minimum density, max mass error:", G*GRID, data["minimum"], data["mass_error"])
    print("max Fourier error, max fractional amplitude:", data["error"], data["fraction_error"])
    print("rows C, 3C, C+1, 3C+1 and columns K, 3K (absolute values):")
    print(abs(data["z"][np.ix_([C, 3*C, C+1, 3*C+1], [K, 3*K])]))
    print("independent columns: trials, seed:", TRIALS, SEED)
    print("theoretical variance of each line:", data["theoretical"][0])
    print("sampled (C+1,K), (3C+1,3K):", data["observed"][0, C], data["observed"][1, 3*C])
    ratio = data["observed"]/data["theoretical"][:, None]
    print("max relative error for", ratio.size, "variances:", abs(ratio-1).max())
    if args.check:
        check(data)
