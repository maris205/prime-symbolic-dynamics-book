"""Mixed-network tests. Coefficients of the asymptotic main term, not finite-height variances."""
from fractions import Fraction
from functools import lru_cache
from math import gcd, lcm, log, pi
import numpy as np

from mixed_selberg import _sieve, general_weights, general_loss, loss

LIMITS = (6, 10, 20, 40, 80, 160, 320, 640)


def refit(D):
    """Project away the sixth coordinate of the first harmonic, over all C <= D."""
    mu, phi = _sieve(D)
    v = [6 * mu[e // 6] if not e % 6 else 0 for e in range(D + 1)]
    def dot(x, y):
        return sum(Fraction(x[e]*y[e], phi[e]) for e in range(1, D + 1))
    G, J, H = dot(mu, mu), dot(mu, v), dot(v, v)
    g = G - J*J/H
    x = [Fraction(0)] + [(mu[e] - v[e]*J/H) / (phi[e]*g) for e in range(1, D+1)]
    w = {c: c*sum(mu[k]*x[k*c] for k in range(1, D//c+1)) for c in range(1, D+1)}
    assert w[1] == 1 and not w[6] and max(map(abs, w.values())) <= D
    assert loss(w) == 1/g
    assert general_weights(D, 1)[6] == J/G
    # The reduced gradient must vanish at every free coordinate.
    if D <= 80:
        assert all(sum(w[e]/lcm(e, c) for e in w) == 0 for c in w if c not in (1, 6))
    return 1/g, w


@lru_cache(None)
def sweep(D):
    """Compute every harmonic using c_e(n)=mu(e/g)*phi(e)/phi(e/g), g=gcd(e,n)."""
    fit, _ = refit(D)
    mu, phi = (np.array(a) for a in _sieve(D))
    e = np.arange(1, D+1)
    x = e[None, :] // np.gcd(e[:, None], e[None, :])
    ram = mu[x] * (phi[e] // phi[x])
    g = (ram.astype(float)**2 / phi[e]).sum(axis=1)
    for n in (range(1, D+1) if D <= 40 else (1, 2, 3, 6, D)):
        assert abs(1/g[n-1] - float(general_loss(D, n))) < 1.e-13
    mass = e.astype(float)**-3
    plain = mass.sum()
    mix = (mass/g).sum()
    sixth = general_weights(D, 1)[6]
    deleted = mix + float(sixth*sixth/6)
    restored = mix - 1/g[0] + float(fit)
    assert mix <= restored + 1.e-14 and restored <= deleted + 1.e-14
    return plain, mix, deleted, restored


def check_peak(K, F, D):
    """Sum a complete weighted period, including the centre, in two ways."""
    assert K > D and 0 < F <= K and all(gcd(K, c) == 1 for c in range(1, D+1))
    s = np.arange(-(K//2), (K+1)//2)
    beta2 = (np.sinc(s * (F / K)) / np.sinc(s / K))**2
    assert abs(beta2.sum() - K/F) < 1.e-9
    worst = 0.
    for n in range(1, D+1):
        w = general_weights(D, n)
        m = n*K + s
        full = sum(float(w[c])*(m % c == 0) for c in w)
        assert abs(full[K//2]-1) < 1.e-14
        value = np.dot(full*full, beta2) - 1
        # Independently group by lcm. Remove the centre after inclusion.
        by_pair = sum(float(w[c]*w[d])*beta2[m % lcm(c, d) == 0].sum()
                      for c in w for d in w) - 1
        assert abs(value-by_pair) < 1.e-9
        predicted = (K/F)*float(general_loss(D, n))
        worst = max(worst, abs(value+1 - predicted)/predicted)
    return worst


def check_shifted_comb():
    """Compare shifted geometric sums with Fourier moments of the atomic measure."""
    K, D = 1009, 10
    s = np.arange(-80, 81)
    direct = np.zeros(s.size, dtype=complex)
    moments = np.zeros_like(direct)
    for c, weight in general_weights(D, 1).items():
        f, t = 2*c + 1, ((-1)**c * 103*c) % K
        phase = (t + np.arange(f)) / K
        osc = np.exp(2j*pi*s[:, None]*phase)
        direct += float(weight)*((K+s) % c == 0)*osc.mean(axis=1)
        for a in range(c):
            atoms = (a/c + phase) % 1
            mass = float(weight)*np.exp(2j*pi*((a*K) % c)/c)/(c*f)
            moments += mass*np.exp(2j*pi*s[:, None]*atoms).sum(axis=1)
    error = np.max(abs(direct-moments))
    assert error < 1.e-10 and abs(moments[80]-1) < 1.e-12
    return error


def check_series():
    """Energy of a taper on a path with complex, internally merged amplitudes."""
    rng = np.random.default_rng(139)
    for length in (1, 2, 5, 17):
        for _ in range(50):
            a, b = (rng.normal(size=(length, 8)) + 1j*rng.normal(size=(length, 8))
                    for _ in range(2))
            s = np.clip((a * (a+b).conj()).real / abs(a+b)**2, 0, 1)
            c = (abs((1-s)*a - s*b)**2).sum(axis=1)
            opt = 1 / (1/c).sum()
            g = np.r_[1., 1 - np.cumsum(opt/c)]
            assert abs(g[-1]) < 1.e-12
            t = s*g[:-1, None] + (1-s)*g[1:, None]
            err = (g[:-1, None]-t)*a + (g[1:, None]-t)*b
            assert abs((abs(err)**2).sum() - opt) < 1.e-11
            assert opt <= c.sum()/length**2 + 1.e-12


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Checks require assertions enabled.")
    print("D      only-1       mix          delete-6     refit        mix*log(D)")
    for D in LIMITS:
        row = sweep(D)
        print(f"{D:3d}", *(f"{val:12.8f}" for val in (*row, row[1]*log(D))))
    print("Relative refit penalty in the limit", 90/(11*pi**4))
    print("Max period error before centre removal", check_peak(100_003, 13, 10))
    print("Max shifted Fourier moment error", check_shifted_comb())
    check_series()
    print("200 complex paths checked")
