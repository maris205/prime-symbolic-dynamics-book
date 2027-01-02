"""Finite Fourier check for two orientations of a dyadic packet.

Integrate the continuous column probabilities, retaining the slope h/a.
The prime labels separate the finite lines. They do not specify a physical
sieve schedule. Amplitudes omit the cosine factor 1/2 on each angular side.
"""
from argparse import ArgumentParser
from math import isqrt
import numpy as np

PACKETS = (1, 2, 4)
LABELS = tuple(n for n in range(257, 602) if all(n % j for j in range(2, isqrt(n)+1)))
P, THETA, M, GRID = .5, 2/13, 5, 16384
ORDERS = np.arange(1, 10)
SIGNS = np.array([-1, 1])


def wave(t):
    return np.exp(2j*np.pi*t)


def labels(size):
    return LABELS[8*(size-1):8*(2*size-1)]


def envelope(m):
    """Fourier coefficients of the normalized square, in increasing order."""
    v = 1-np.abs(np.arange(1-m, m))/m
    return np.convolve(v, v)/np.dot(v, v)


def integrate(a, size, m):
    """Grid quadrature for all angular coefficients at once."""
    eta = np.arange(GRID)/GRID
    fejer = abs(sum(wave(j*eta) for j in range(m)))**2/m
    tilt = sum((-1)**n*np.cos(2*np.pi*n*a*eta) for n in range(size, 2*size))
    density = fejer**2/np.mean(fejer**2)*(1-tilt/size)
    return np.fft.ifft(density), density.min()


def direct(a, coeff, sign, k, j):
    """Average over the actual half-grid and both orientations."""
    x = (np.arange(a)+.5)/a
    phase = (THETA+SIGNS[:, None]*x)/a
    e = wave(sign*k[:, None, None]*phase-j[:, None, None]*x)
    return P*coeff[sign*k]*e.mean(axis=(1, 2))


def formula(a, size, m, sign, n, h):
    k = n*a+h
    z = sign*SIGNS[:, None]*(k/a)-n
    # Only z=0 needs a removable extension in the ranges used below.
    spatial = np.sum(wave(z/2)*np.sinc(z)/np.sinc(z/a), axis=0)
    d = envelope(m)[h+2*m-2]
    return -(-1.)**n*P/(4*size)*d*wave(sign*k*THETA/a)*spatial


def cost(m):
    """First packet on the positive side, excluding the common center."""
    h = np.arange(2-2*m, 2*m-1)
    h = h[h != 0]
    n = np.ones_like(h)
    exact = sum(np.sum((1+h/a)**(-1.5)*abs(formula(a, 1, m, 1, n, h))**2)
                for a in labels(1))
    ideal = (np.sum(envelope(m)**2)-1)/len(labels(1))
    return exact, ideal


def compute():
    center = (-1.)**ORDERS*wave(SIGNS[:, None]*THETA*ORDERS)
    stages = [center.copy()]
    lines = []
    errors = []
    minima = []
    for size in PACKETS:
        n, h = np.meshgrid(np.arange(size, 2*size), np.arange(2-2*M, 2*M-1))
        n, h = n.ravel(), h.ravel()
        for a in labels(size):
            coeff, low = integrate(a, size, M)
            minima.append(low)
            errors.append(abs(coeff[0]-1))
            for row, sign in enumerate(SIGNS):
                center[row] += direct(a, coeff, sign, ORDERS*a, ORDERS)
                z = direct(a, coeff, sign, n*a+h, n)
                errors.extend(abs(z-formula(a, size, M, sign, n, h)))
                if size == 1 and sign == 1:
                    lines.extend(zip(h[h != 0]/a, z[h != 0]))
        stages.append(center.copy())
    x, height = zip(*sorted(lines))
    return dict(stages=np.array(stages), offset=np.array(x), amp=np.array(height),
                error=max(errors), minimum=min(minima), probes=len(errors)-len(minima))


def check_lifts():
    """Compare full root expansion with physical half-grid frequencies."""
    from math import gcd
    K = M = 105
    # Odd products, two targets, a repeated label, and an even quotient.
    rows = [(1, M), (1, M), (3, M), (5, 3*M), (7, M),
            (15, 3*M), (35, 5*M), (35, M), (105, 3*M), (10, M)]
    offsets = np.arange(-6, 7)
    center = 3*K
    worst = 0.
    probes = 0
    for row, (a, period) in enumerate(rows):
        s = np.arange(period)
        phi = ((s**2 + 7*row*s + 2*row) % 113) / 113
        # A fixed mask selects physical columns. Keep the physical weights.
        keep = (s+row) % 4 != 0
        for j in (3*M-2, 3*M, 3*M+2):
            if a % 2 == 0:
                assert j*period % (a*M) != 0
                continue
            A, B = K//a, a*M//gcd(a*M, period)
            eta = (phi[keep, None]+np.arange(A))/A
            x = (s[keep, None]+.5)/(a*M)+np.arange(B)/B
            space = wave(-j*x).mean(axis=1)
            lifted, direct = [], []
            for v in offsets:
                means = wave((center+v)*eta).mean(axis=1)
                lifted.append(np.dot(means, space)/period)
                k, rem_k = divmod(a*(center+v), K)
                jp, rem_j = divmod(j*period, a*M)
                term = wave(k*phi-jp*(s+.5)/period)
                direct.append(0 if rem_k or rem_j else term[keep].sum()/period)
            worst = max(worst, max(abs(np.array(lifted)-direct)))
            probes += len(offsets)
            # h = 1 - g for a bounded trigonometric mask g.
            h = (1-np.cos(2*np.pi*3*eta))/2
            weighted = (h*wave(center*eta)).mean(axis=1)
            lhs = .5*direct[6]-.25*(direct[3]+direct[9])
            worst = max(worst, abs(lhs-np.dot(weighted, space)/period))

    # One odd representative per spatial residue. Vary both target phases.
    s = np.arange(M)
    phase = np.array([(s**2 % 113)/113, ((s+3)**2 % 109)/109])
    active = np.array([s % 3 != 0, s % 5 != 0])
    total = np.zeros(M)
    for n in (2, 4):
        t = (active*wave(n*phase)).sum(axis=0)
        j = np.arange(1, 2*M, 2)
        z = wave(-j[:, None]*(s+.5)/M) @ t / M
        total += abs(z)**2
        worst = max(worst, abs(np.sum(abs(z)**2)-np.mean(abs(t)**2)))
    assert total.sum() >= 7/8*active.sum()/M-1e-12
    assert probes == 351 and worst < 2e-11
    print("lift probes, max lift/window/Parseval error:", probes, worst)


def check(data):
    check_lifts()
    assert len(LABELS) == 56 and 9*max(LABELS)+7*max(LABELS)+2*M < GRID
    assert 4*24 < min(LABELS) and len(set(data["offset"])) == 128
    assert data["minimum"] >= -1.e-11 and data["error"] < 1.e-11
    for i, z in enumerate(data["stages"]):
        expected = data["stages"][0]*(ORDERS >= 2**i)
        np.testing.assert_allclose(z, expected, atol=1.e-11, rtol=0)
    energy = np.sum((1+data["offset"])**(-1.5)*abs(data["amp"])**2)
    np.testing.assert_allclose(energy, cost(M)[0], atol=1.e-11, rtol=0)
    print("Checks passed.")


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    if args.check and not __debug__:
        parser.error("run --check without -O")
    data = compute()
    print("layers, grid, signed packet probes:", len(LABELS), GRID, data["probes"])
    print("minimum density and max quadrature/identity error:", data["minimum"], data["error"])
    print("stages: weighted energy per side over n=1,...,9")
    for i, z in enumerate(data["stages"]):
        print(i, np.sum(abs(z)**2/ORDERS**3, axis=1))
    print("max residual, n=1,...,7:", abs(data["stages"][-1, :, :7]).max())
    print("first packet, off-center positive lines:", len(data["offset"]))
    print("m, exact weighted cost, envelope approximation")
    for width in [1, 2, M, 8, 16, 24]:
        print(width, *cost(width))
    if args.check:
        check(data)
