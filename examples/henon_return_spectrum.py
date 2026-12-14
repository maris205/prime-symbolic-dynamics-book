"""Odd first chaos, tau=1, with two return rules. Run with Python 3.10+
and NumPy, without -O. The correlations are Galerkin approximations with
the first eight distance weights from henon_pair_scaling.py. The free counts
use integer arithmetic with upper and lower rational bounds for pi^2.
"""

from fractions import Fraction
from math import exp, expm1, isqrt, log, pi, sqrt

import numpy as np

from henon_pair_scaling import K, SIGMA


B = exp(np.euler_gamma)
LIMIT = -expm1(-B)/B
EPS = (1e-2, 1e-3, 1e-4, 1e-5, 1e-6)
WEIGHTS = SIGMA*K**2 / np.sum(SIGMA*K**2)


def modes(eps, d, n):
    """Even n: antiperiodic. Odd n: periodic. Return energies and masses."""
    assert eps > 0 and d >= 1 and n > 0
    k = pi*np.arange(1-n, n, 2)
    diff = k[None, :] - k[:, None]
    x = np.full((n, n), .5, dtype=complex)
    np.divide(-1j, diff, where=diff != 0, out=x)
    free = eps*(2*d)**2*(1+k*k)
    h = np.diag(free) + B*x
    assert np.allclose(h, h.conj().T)
    energies, vectors = np.linalg.eigh(h)
    shift = energies - np.sort(free)
    assert shift.min() > -1e-8 and shift.max() < B + 1e-8
    c = -2j/k if n % 2 == 0 else (k == 0).astype(complex)
    masses = abs(vectors.conj().T @ c)**2
    assert abs(masses.sum()-np.vdot(c, c).real) < 1e-12
    return energies, masses


def measure(eps, n):
    """Discrete measure normalized by the original eight-distance variance."""
    blocks = [modes(eps, d, n) for d in range(1, len(WEIGHTS)+1)]
    energies = np.concatenate([e for e, _ in blocks])
    masses = np.concatenate([w*m for w, (_, m) in zip(WEIGHTS, blocks)])
    order = energies.argsort()
    return energies[order], masses[order]


def corr(eps, n, t=1.0):
    energies, masses = measure(eps, n)
    return masses @ np.exp(-t*energies)


def seam(t=1.0, b=B, order=64, flip=True):
    """L_b(t). Substitute u=t*v^2 before Gauss-Legendre quadrature."""
    x, weights = np.polynomial.legendre.leggauss(order)
    v2 = ((1+x)/2)**2
    remainder = t**1.5 * (weights @ (v2*(np.exp(-b*t*(1-v2))-np.exp(-b*t*v2))))
    extra = -4*expm1(-b*t)/(b*sqrt(pi*t)) if flip else 0.
    return extra + 2*b/sqrt(pi)*remainder


def prediction(t=1.0, flip=True):
    """Eight-distance prediction for the coefficient of sqrt(epsilon)."""
    return 2*seam(t, flip=flip)*(WEIGHTS @ np.arange(1, len(WEIGHTS)+1))


def delta(c=1., cut=1000001):
    # Rationalized summand. Absolute tail at most c/(2*pi^2*(cut-1)^2).
    k = np.arange(1., cut, 2.)
    r = np.sqrt(k*k+c/pi**2)
    return -2*c/pi**2 * np.sum(1/(k*r*(k+r)))


def matched_constant():
    lo, hi = 1., 256.
    for _ in range(40):
        c = (lo+hi)/2
        if 2*np.euler_gamma+log(2)+delta(c, 100001) > 0:
            lo = c
        else:
            hi = c
    assert abs(2*np.euler_gamma+log(2)+delta(c)) < 1e-8
    return c


def check_coupling():
    """Cell compression of C_p on the even sector for p=1/4."""
    for n in (4, 16, 64):
        p = 1/4
        C = np.zeros((n, n))
        C[np.arange(n), np.arange(n)//4] = p
        D = np.eye(n)-(C+C.T)/2
        eig = np.linalg.eigvalsh(D)
        assert abs(np.linalg.norm(C, 2)-sqrt(p)) < 1e-12
        assert eig.min() >= 1-sqrt(p)-1e-12 and eig.max() <= 1+sqrt(p)+1e-12
        assert abs(D.sum()/n-(1-p)) < 1e-12


DELTA = delta()
SECOND = 2*np.euler_gamma-1-log(pi)+DELTA
# P/Q < pi^2 < (P+1)/Q
P, Q = 986960440108935861883, 10**20


def check_pi2():
    """Enclose Machin's formula by alternating arctan sums."""
    def atan(q, n):
        return sum(Fraction((-1)**j, (2*j+1)*q**(2*j+1)) for j in range(n))

    lo = 16*atan(5, 20)-4*atan(239, 21)
    hi = 16*atan(5, 21)-4*atan(239, 20)
    assert P < lo**2*Q < hi**2*Q < P+1


def free_count(energy, direct=False):
    """Both signs of odd k, (2d)^2 (1+pi^2 k^2) <= integer energy."""
    def with_pi2(p):
        def kmax(d):
            w = (2*d)**2
            return isqrt(max(0, (energy-w)*Q//(w*p)))

        def dmax(k):
            return isqrt(energy*Q//(4*(Q+p*k*k)))

        cut = 0 if direct else isqrt(isqrt(energy))
        rows = sum((kmax(d)+1)//2 for d in range(1, cut+1))
        cols = sum(dmax(k)-cut for k in range(1, kmax(cut+1)+1, 2))
        return 2*(rows+cols)

    assert isinstance(energy, int) and energy >= 0
    lo = with_pi2(P+1)
    assert lo == with_pi2(P)
    return lo


def count(T):
    """Frequency threshold T is an integer."""
    return free_count(T*T)


def check():
    check_pi2()
    check_coupling()
    print(f'matched c={matched_constant():.6f}')
    print(f'b={B:.10f} limit={LIMIT:.10f} delta={DELTA:.11f} second={SECOND:.11f}')
    assert abs(seam()-seam(order=32)) < 1e-12
    print(f'L_B(1)={seam():.11f} prediction={prediction():.11f}')
    print('eps       C128          C256          C512          gap to limit    gap/sqrt(eps)')
    for eps in EPS:
        coarse, medium, fine = (corr(eps, n) for n in (128, 256, 512))
        gap = LIMIT-fine
        print(f'{eps:.0e}  {coarse:.10f}  {medium:.10f}  {fine:.10f}'
              f'  {gap:.10f}  {gap/sqrt(eps):.7f}')
    print(f'periodic prediction={prediction(flip=False):.11f}')
    for eps in EPS:
        value = corr(eps, 511)
        print(f'{eps:.0e}  {value:.10f}  {(LIMIT-value)/sqrt(eps):.7f}')
    print('energy  free(E-2)  perturbed(n=64)  free(E)')
    for energy in (360, 361, 10000):
        assert (pi*64)**2*4 > energy
        observed = sum(np.count_nonzero(modes(1., d, 64)[0] <= energy)
                       for d in range(1, isqrt(energy)//6+1))
        low, high = free_count(energy-2), free_count(energy)
        assert low <= observed <= high
        print(f'{energy:6d}  {low:9d}  {observed:15d}  {high:7d}')
    print('T            N(T)        2*pi*N/T-log T    residual/sqrt(T)')
    for T in (10**3, 10**4, 10**5, 10**6, 10**8, 10**10):
        exact = count(T)
        if T <= 10**6:
            assert exact == free_count(T*T, direct=True)
        residual = exact - T/(2*pi)*(log(T)+SECOND)
        print(f'{T:11d}  {exact:11d}  {2*pi*exact/T-log(T):17.9f}  {residual/sqrt(T):16.9f}')


if __name__ == '__main__':
    check()
