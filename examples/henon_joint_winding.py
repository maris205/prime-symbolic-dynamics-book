"""Joint windings and a common shift in the parity return.

Use alpha=1/7, nu=1, r=6s+2, X=2**r, R=2*X**2. At delta=1,2,4
retain only ordinary terms j=b*n, k*n=2*delta. Both signs of the
public angle and all parity columns are included. Compare three
approximations to the stationary amplitudes of Section 12.267.

    width   keep Delta, set the spatial exponential equal to one
    zero    keep its zero Fourier coefficient, set Delta equal to zero
    energy  keep Delta and the folded Fourier coefficients

Each energy is int sqrt(t) E|A_delta|^2 dt / int sqrt(t) dt, before
the common prefactor and delta**(-3/2). This is a projected stationary
calculation, not a finite lattice sum or the complete variance.

Python >=3.10, NumPy, assertions enabled.
"""
from math import factorial, pi

import numpy as np

if __package__:
    from .henon_dual_cycle import shear
    from .henon_mobile_period import _hits, _slow, prime
    from .henon_shared_edge import _delta, _shape
else:
    from henon_dual_cycle import shear
    from henon_mobile_period import _hits, _slow, prime
    from henon_shared_edge import _delta, _shape


DEFAULT = tuple(range(8, 117, 6))
ORDERS = {1: (1, 2), 2: (1, 2, 4), 4: (1, 2, 4, 8)}
MODELS = ("width", "zero", "energy")


def _schedule(level):
    left = level-level % 2
    a = _hits(1 << left)
    q = (2-level % 2)*(1+a)
    # The common shift e(omega*(eta-lam*V**2)) drops from each square.
    lam, eta, tau = 1+a, a/7, a/11
    return a, q, lam, eta, tau


def _amplitudes(level, V):
    hits = _hits(1 << level)
    a = (6+hits+2*V**2)/20
    b = (4+hits+V**2)/20
    return a, b, pi*(1+hits)/3


def _spatial(level, k, V, degree):
    """Return Laurent coefficients of exp(i*k*epsilon*F)-1.

    Do not subtract two numbers near one. The n=0 Taylor term never
    enters this array. On the default levels k*epsilon*|F| < 0.00035.
    """
    a, b, phi = _amplitudes(level, V)
    y = k/(4*prime(level)**3)
    assert y*.85 < .00035
    plus = y*b*np.exp(1j*phi)/2
    factors = (-plus.conj(), -y*a/2, y*a/2, plus)
    origin = 2*degree
    term = np.zeros((4*degree+1, len(V)), dtype=complex)
    result = np.zeros_like(term)
    term[origin] = 1
    for n in range(1, degree+1):
        nxt = np.zeros_like(term)
        lo, hi = origin-2*(n-1), origin+2*(n-1)+1
        for shift, f in zip((-2, -1, 1, 2), factors):
            nxt[lo+shift:hi+shift] += term[lo:hi]*f
        term = nxt/n
        result += term
    return result


def _aliases(coeff, b, offset, sigma):
    """j=b*n gives spatial indices v divisible by b, an odd prime."""
    origin = len(coeff)//2
    val = np.zeros((len(offset), coeff.shape[1]), complex)
    for v in range(b, origin+1, b):
        phase = np.exp(2j*pi*v*offset[:, None])
        val += phase*coeff[origin+v]+phase.conj()*coeff[origin-v]
    return val if sigma == 1 else val.conj()


def _verify_dft(coeff, b, rho, n, offset, level, k, V):
    """Check the parity sign and folding against an explicit 2b sum."""
    origin = len(coeff)//2
    hits = _hits(1 << level)
    v = V[::max(1, len(V)//4)]
    y = k/(4*prime(level)**3)
    s = 2*np.arange(b)+rho
    pos = slice(None, None, max(1, len(V)//4))
    for phase in offset[::max(1, len(offset)//3)]:
        # e(-j*s/(2b)) = (-1)**(n*s) is evaluated exactly.
        direct = np.exp(1j*y*shear(hits, v[:, None], s/b+phase))
        direct = (direct*(-1)**(n*s)).mean(axis=1)
        fold = 1+coeff[origin]+_aliases(coeff, b, np.array([phase]), 1)[0]
        np.testing.assert_allclose(direct, (-1)**(n*rho)*fold[pos], rtol=0, atol=1.e-15)


def _column_pair(level, k, n, u, coeff, verify, V):
    """Separate the exact constant before computing the small residual."""
    a, q, lam, eta, tau = _schedule(level)
    omega = k*q
    main = (-1j)**(n % 4)*(1+(-1)**(k+n))/4
    alias = np.zeros((len(u), len(V)), complex)
    for rho in (0, 1):
        b = prime(level-a-1+rho)
        Q = _slow(_hits(1 << level), u) if rho else 2*_slow(_hits(1 << (level-1)), u)
        alias += (-1)**(rho*(k+n))*_aliases(coeff, b, Q+tau, 1)
        if verify:
            _verify_dft(coeff, b, rho, n, Q+tau, level, k, V)
    # The two signs differ only by conjugation before the common
    # grid phase and the width phase have been put back.
    positive = (1+(-1)**(k+n))*coeff[len(coeff)//2]/4
    zero = np.stack([positive, positive.conj()])[:, None, :]
    folded = zero+np.stack([alias, alias.conj()])/4
    return omega, (lam, eta), main, (-1j)**(n % 4)*zero, (-1j)**(n % 4)*folded


def _row(r, t, V, wt, wv, degree, verify):
    assert r >= 8 and r % 6 == 2
    R = 2.*(1 << (2*r))
    row = {name: {} for name in MODELS}
    row["prime"] = p = prime(r)
    cache = {}
    for delta, orders in ORDERS.items():
        groups = {}
        for k in orders:
            n = 2*delta//k
            assert k*n == 2*delta
            rel = int(np.floor(np.log2(k/np.sqrt(delta))))
            level = r+rel
            u = k*np.sqrt(t/delta)/2.**rel
            assert level % 6 != 0 and np.all((1 <= u) & (u < 2))
            if (level, k) not in cache:
                cache[level, k] = _spatial(level, k, V, degree)
            omega, shift, main, zero, folded = _column_pair(
                level, k, n, u, cache[level, k], verify, V)
            if omega not in groups:
                groups[omega] = dict(shift=shift, main=0j, width=0j, zero=0j, energy=0j)
            g = groups[omega]
            assert g["shift"] == shift
            phase = _delta(t, R, k, _shape(level)[0], delta)
            change = np.expm1(2j*pi*phase)[None, :, None]
            # The sum of main terms is computed exactly in quarter turns.
            g["main"] += main
            g["width"] += main*change
            g["zero"] += zero
            g["energy"] += main*change+(1+change)*folded
        assert sum(abs(g["main"])**2 for g in groups.values()) == (.25 if delta == 2 else 0)
        for model in MODELS:
            total = 0.
            for g in groups.values():
                pair = np.broadcast_to(g["main"]+g[model], (2, len(t), len(V)))
                total += np.sum(abs(pair)**2*wt[None, :, None]*wv[None, None, :])
            row[model][delta] = float(total)
    a, b, _ = _amplitudes(r, V)
    c, d, _ = _amplitudes(r+1, V)
    for key, ratio in (("coefficient", (p/prime(r+1))**6), ("limit", 1.)):
        row[key] = float(wv @ ((4*ratio*(c*c+d*d)-(a*a+b*b))**2)/512)
    return row


def windows(powers=DEFAULT, refine=False):
    """Return data keyed by the central even level r."""
    # High spatial aliases oscillate rapidly even when their energies
    # are tiny. Resolve their time dependence before comparing E_1.
    grid, wt = np.polynomial.legendre.leggauss(256 if refine else 128)
    v, wv = np.polynomial.legendre.leggauss(24 if refine else 12)
    t = (grid+3)/2
    wt = (wt/2)*np.sqrt(t)/((2/3)*(2**1.5-1))
    return {r: _row(r, t, (v+1)/2, wt, wv/2, 24 if refine else 16, refine)
            for r in powers}


def check(rows):
    fine = windows(rows.keys(), refine=True)
    errors = [abs(row[m][d]-fine[r][m][d])
              for r, row in rows.items() for m in MODELS for d in ORDERS]
    relative = [abs(row["energy"][d]/fine[r]["energy"][d]-1)
                for r, row in rows.items() for d in ORDERS if fine[r]["energy"][d]]
    scaled = max(abs(row["zero"][4]*row["prime"]**12/row["coefficient"]-1)
                 for row in rows.values())
    assert max(errors) < 1.e-12 and max(relative) < 1.e-8 and scaled < 1.e-6
    assert all(row["energy"][1] < 1.e-50 and row["energy"][2] > .49 for row in rows.values())
    print("Taylor amplitude remainder bound, degree 16:", .00035**17/factorial(17))
    print("Largest absolute energy change:", max(errors))
    print("Largest relative change for nonzero folded energies:", max(relative))
    print("Max relative error in the zero-mode coefficient:", scaled)


if __name__ == "__main__":
    from argparse import ArgumentParser
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    if args.check and not __debug__:
        parser.error("run --check without -O")
    data = windows()
    print("r p E1 E2 E4 E4_width p^12*E4 p^12*E4_zero coefficient limit")
    for r, row in data.items():
        p, energy = row["prime"], row["energy"]
        print(r, p, *(energy[d] for d in ORDERS), row["width"][4], p**12*energy[4],
              p**12*row["zero"][4], row["coefficient"], row["limit"])
    if args.check:
        check(data)
