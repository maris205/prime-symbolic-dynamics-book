"""Deterministic rounding of an off-centre receiver, both angular signs.

Only the resonant orders k = n*k0 are read. Their integer phase terms
drop out. This experiment does not sum the energy of the other orders.
"""
from functools import lru_cache
from math import gcd, isqrt, pi
from typing import NamedTuple

import numpy as np


K, ELL, D = 101, 3, 4
C, F, L = (K + ELL) // 8, K // 32, 2 * D + 1
a = 1 / 4
A = 2 * a
N_MAX = 10
FACTORS = (103, 251, 503, 1009, 2003, 5003)


def e(t):
    return np.exp(2j * pi * t)


def tau(n):
    """C_n(n*lambda) times the F-term geometric mean."""
    y = n * (1 + ELL / K)

    def integral(t):
        return e(t / 2) * np.sinc(t)

    cosine = (integral(y - n) + integral(y + n)) / 2
    return cosine * e(y * np.arange(F)).mean()


def probabilities(x):
    """One row per column, responses 0 through L-1 followed by inactivity."""
    p = np.ones((len(x), L + 1))
    v = np.arange(L) / L
    for n in range(1, D + 1):
        modulation = (-1)**(n + 1) * np.cos(2 * pi * n * x) / D
        p[:, :L] -= modulation[:, None] * (tau(n) * e(-n * v)).real
    p[:, :L] *= A / L
    p[:, L] = 1 - A
    assert p.min() >= 0 and p.max() <= 1
    assert np.max(abs(p.sum(axis=1) - 1)) < 1.e-14
    return p


def round_table(p):
    """Largest cumulative deficit first. A tie selects the smallest index."""
    debt = np.zeros(L + 1)
    labels = np.empty(len(p), dtype=np.intp)
    for s, row in enumerate(p):
        debt += row
        label = debt.argmax()
        labels[s] = label
        debt[label] -= 1
    # Recompute discrepancies from the selected labels at every prefix.
    peaks = np.array([np.max(abs(np.cumsum((labels == v) - p[:, v])))
                      for v in range(L + 1)])
    assert np.all(peaks <= L)
    return labels, peaks


class Result(NamedTuple):
    d: int
    prefix: float
    unrounded: float
    first_four: float
    high: float


@lru_cache(None)
def check(d):
    H, k0 = K * d, 8 * d
    assert d > 1 and all(d % j for j in range(2, isqrt(d) + 1))
    assert gcd(d, K * C) == gcd(C, H) == 1
    assert H * (K + ELL) == k0 * K * C and N_MAX < C
    # No spatial alias for n or n +/- m with n <= N_MAX, m <= D.
    assert all((r * C) % H != 0 for r in range(1, N_MAX + D + 1))
    x = C * (np.arange(H) + .5) / H
    p = probabilities(x)
    labels, peaks = round_table(p)
    predicted = np.zeros((N_MAX, 2), complex)
    rounded = np.zeros_like(predicted)
    for n in range(1, N_MAX + 1):
        z = e(-n * x)
        means = np.einsum("s,sv->v", z, p[:, :L]) / H
        old = a * (-1)**(n + 1) * tau(n) / (2 * D) if n <= D else 0j
        for col, sign in enumerate((1, -1)):
            source = old if sign == 1 else np.conj(old)
            phases = np.append(e(sign * n * np.arange(L) / L), 0j)
            predicted[n - 1, col] = source + means @ phases[:L]
            rounded[n - 1, col] = source + np.mean(z * phases[labels])
        # Discrete partial summation on the L active labels.
        bound = peaks[:L].sum() * (1 + 2 * pi * n * C) / H
        assert np.max(abs(rounded[n - 1] - predicted[n - 1])) <= bound + 1.e-12
    assert np.max(abs(predicted)) < 1.e-12
    return Result(d, float(peaks.max()), float(abs(predicted).max()),
                  float(abs(rounded[:D]).max()), float(abs(rounded[D:]).max()))


def sweep():
    """Return d and the two maxima over signs and orders 1–4 or 5–10."""
    rows = [check(d) for d in FACTORS]
    ds = np.array([r.d for r in rows])
    err_first_four = np.array([r.first_four for r in rows])
    err_high = np.array([r.high for r in rows])
    return ds, err_first_four, err_high


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Checks require assertions enabled.")
    ds, err_first_four, err_high = sweep()
    print(f"K={K} ell={ELL} C={C} D={D} F={F} a={a} A={A} L={L}")
    print("    d        H     max prefix    unrounded     n=1..4       n=5..10")
    for d in ds:
        r = check(int(d))
        print(f"{r.d:5d} {K*r.d:8d}   {r.prefix:12.8f}   {r.unrounded:.4e}"
              f"   {r.first_four:.6e}   {r.high:.6e}")
