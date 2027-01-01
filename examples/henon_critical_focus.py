"""Concentration of the original k^(-3/2) low spatial energy at k=K.

All q equal 1. On s=bt of a period bP, use phase a*t/P+eta_t/K ;
all other entries have zero phase. a*K = 1 mod P. The independent
eta_t have density 1+cos(2 pi y) on [-1/2,1/2]. Entries in the main
table are expectations, not samples or finite-height counting results.

Only NumPy and Python 3.10+ are required. The angular cutoff error is
bounded in exact arithmetic; floating point and Euler-Maclaurin errors
are checked separately. The full period bP is never built for large rows.
"""
from math import gcd, isqrt, prod, sqrt
import numpy as np

if __package__:
    from .henon_memory_overlap import Z, _hurwitz
else:
    from henon_memory_overlap import Z, _hurwitz


def chi(t):
    """Characteristic function in turns, with the integer values made exact."""
    t = np.abs(np.asarray(t, dtype=float))
    return np.where(t == 1., .5, np.where(t == 0., 1.,
                    np.where(t == np.floor(t), 0.,
                             np.sinc(t)/(1.-np.where(t == 1., 0., t)**2))))


def periods(max_prime=2100000):
    """Pick seven consecutive odd primes close to prescribed cube scales."""
    table = np.ones(max_prime+1, dtype=bool)
    table[:2] = False
    for i in range(2, isqrt(max_prime)+1):
        if table[i]:
            table[i*i::i] = False
    primes = np.flatnonzero(table)
    for target in (35, 91, 179, 373, 511, 997, 1727, 4095, 7999, 13823,
                   32767, 64000, 110592, 262144, 512000, 1000000, 2097152):
        r = int(np.searchsorted(primes, target, side="right"))
        seven = list(map(int, primes[r-7:r]))
        if r < 8 or target > max_prime:
            continue
        b, P = prod(seven[:5]), prod(seven[5:])
        K = int(P/b**(1/3)+.5)
        assert 2 <= K < seven[5] and (2*K-1)**3*b <= 8*P**3 < (2*K+1)**3*b
        yield seven[-1], b, P, K


def harmonic(n):
    return Z-float(_hurwitz(np.array(float(n+1))))


def alias(b, P, ell):
    """Sum of (bP/|j|)^(3/2)/(4*b^2) over j != 0 equal to ell mod P."""
    t = np.asarray(ell, dtype=float)/P
    t = np.minimum(t, 1.-t)
    zero = t == 0
    x = np.where(zero, .5, t)
    n = (b-1)//2
    value = (_hurwitz(x)-_hurwitz(n+1+x)+_hurwitz(1.-x)-_hurwitz(n+1-x))
    return np.where(zero, 2*harmonic(n), value)/(4*sqrt(b))


def expectation(b, P, K, k):
    """E_{B,k} after averaging the phase table, for an array of positive orders."""
    assert b > 1 and P > 1 and b % 2 and P % 2 and gcd(K, P) == 1
    k = np.asarray(k, dtype=np.int64)
    a = pow(K, -1, P)
    if a*int(k.max()) > np.iinfo(np.int64).max:
        ell = np.array([int(v)*a % P for v in k], dtype=np.int64)
    else:
        ell = a*k % P
    c = chi(k/K)
    L0 = harmonic((b-1)//2)/(2*sqrt(b))
    noise = .5*sqrt(P/b)*harmonic((b*P-1)//2)
    L = alias(b, P, ell)
    return L0+noise + (L-noise)*c**2 - 2*L0*c*(ell == 0)


def row(b, P, K, factor=128):
    """Sum the constant tail exactly and truncate only the chi-dependent part."""
    assert factor >= 2
    J = factor*K
    k = np.arange(1, J+1)
    v = expectation(b, P, K, k)
    w = v*k.astype(float)**(-1.5)
    L0 = harmonic((b-1)//2)/(2*sqrt(b))
    noise = .5*sqrt(P/b)*harmonic((b*P-1)//2)
    Lmax = Z*P**1.5/(2*sqrt(b))
    # |chi(k/K)| <= (K/k)^3 for k>J. Integral test for the two tails.
    err = (2*L0*K**3*J**(-3.5)/3.5+(Lmax+noise)*K**6*J**(-6.5)/6.5)
    total = w.sum() + (L0+noise)*float(_hurwitz(np.array(J+1.)))
    # At K, l=1 is the sole coherent bin; its incoherent part is 3/(4P).
    axis = (P/K)**1.5/(4*sqrt(b))*(.25+.75/P)
    # D_{K,1} also receives the incoherent contribution of the negative bin.
    joint = axis + (P/K)**1.5/(4*sqrt(b))*.75/P
    return dict(b=b, P=P, K=K, J=J, total=total, target=w[K-1], joint=joint,
                share=joint/total, error=err, delta=K/(b*P),
                mean=v[:K].sum()/K**1.5, weights=w)


def windows():
    return {p: row(b, P, K) for p, b, P, K in periods()}


def check_fft(b, P, K, rng):
    """Compare finite deterministic full FFT, compressed FFT and expectation."""
    m = b*P
    a = pow(K, -1, P)
    t = np.arange(P)
    j = np.arange(1, m)
    weight = (m/np.minimum(j, m-j))**1.5/4
    proposed = []
    while len(proposed) < P:
        y = rng.random(3*P)-.5
        proposed.extend(y[2*rng.random(y.size) <= 1+np.cos(2*np.pi*y)])
    eta = np.array(proposed[:P])
    orders = np.arange(1, 3*K+2)
    folded = alias(b, P, np.arange(P))
    expected = expectation(b, P, K, orders)
    errors = []
    for k, target in zip(orders, expected):
        omega = np.exp(2j*np.pi*((a*k*t) % P)/P)
        z = omega*np.exp(2j*np.pi*k*eta/K)
        u = np.ones(m, dtype=complex)
        u[::b] = z
        direct = weight @ abs(np.fft.fft(u)[1:]/m)**2
        short = np.fft.fft(z-1)/P
        compressed = folded @ abs(short)**2
        c = chi(k/K)
        u[::b] = omega*c
        # The independent, centred error contributes equal power in every bin.
        analytic = weight @ (abs(np.fft.fft(u)[1:]/m)**2+P*(1-c*c)/m**2)
        errors.extend((abs(direct-compressed), abs(analytic-target)))
    return max(errors)


def check(rows):
    rng = np.random.default_rng(12591)
    tests = [(11, 35, 3), (35, 143, 7), (77, 221, 9)]
    fft_error = max(check_fft(*args, rng) for args in tests)
    assert fft_error < 1.e-11
    x, w = np.polynomial.legendre.leggauss(96)
    t = np.arange(57)/8
    integral = np.cos(np.pi*np.outer(t, x)) @ ((1+np.cos(np.pi*x))*w/2)
    np.testing.assert_allclose(chi(t), integral, atol=1.e-14, rtol=0)
    max_change = 0.
    for r in rows.values():
        assert 0 < r["joint"] <= r["target"] <= r["total"]
        fine = row(r["b"], r["P"], r["K"], factor=256)
        diff = abs(r["total"]-fine["total"])
        assert diff <= r["error"]+fine["error"]+1.e-14
        max_change = max(max_change, diff)
    print("Full/short FFT and expectation max absolute error:", fft_error)
    print("Max angular truncation bound:", max(r["error"] for r in rows.values()))
    print("Max change on doubling the cutoff:", max_change)


if __name__ == "__main__":
    from argparse import ArgumentParser
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    if args.check and not __debug__:
        parser.error("run --check without -O")
    data = windows()
    print("p K total k=K (K,1) share_percent B_block(K) delta K^-1")
    for p, r in data.items():
        print(p, r["K"], *(f"{v:.10g}" for v in (r["total"], r["target"],
              r["joint"], 100*r["share"], r["mean"], r["delta"], 1/r["K"])))
    if args.check:
        check(data)
