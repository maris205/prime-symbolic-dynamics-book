"""Sections 10.8 and 11.7. Critical drift and adjacent spectral sums.

The working calendar is a Decimal approximation to c-K*t^(-1/gamma).
The sign calculation below encloses the trajectories for that rounded
calendar. Neither parameter evaluation nor the floating Gram recursion
is a proof of the infinite limits. Python 3.10+, NumPy, Matplotlib.
"""

from decimal import Decimal, localcontext
from math import log
from pathlib import Path
import runpy

import numpy as np

from critical_entropy import C, LAMBDA

BITS = 184
ONE = 1 << BITS
START = 8
WIDTH = 48


def parameters(n):
    """Rounded parameters on t=7,...,8+2n-1, in units 2^-184."""
    with localcontext() as ctx:
        ctx.prec = 65
        profile = runpy.run_path(str(Path(__file__).resolve().parents[1] /
                                     "figures" / "entropy-profile.py"))
        b = C - 1
        d = profile["psi"](Decimal(0), 40)
        kappa = d / (1 + b*b/(1 + 2*C*b))
        alpha = LAMBDA.ln() / Decimal(2).ln()
        # Evaluate t^(-alpha) by a convergent Taylor
        # series on short blocks. The constant term is reset every 128 steps.
        t = START - 1
        result = []
        coefficients = [Decimal(1)]
        for j in range(1, 24):
            coefficients.append(-coefficients[-1] * (alpha + j - 1) / j)
        while len(result) < 2*n + 1:
            factor = kappa * Decimal(t)**(-alpha)
            block = max(1, min(128, t // 512, 2*n + 1 - len(result)))
            for i in range(block):
                x = Decimal(i) / t
                y = coefficients[-1]
                for a in reversed(coefficients[:-1]):
                    y = a + x*y
                result.append(int((C - factor*y)*ONE))
            t += block
    assert 2 * result[0] >= 3 * ONE and all(a <= b for a, b in zip(result, result[1:]))
    return result


def coefficients(params, n, width):
    """Store -S[i,j] by column j and lag j-i, with k nearest diagonals."""
    band = np.zeros((n, width), dtype=np.int8)
    for i in range(n):
        lo = hi = ONE - params[2*i]
        product = 1
        for r in range(1, min(n-i-1, width)+1):
            assert lo > 0 or hi < 0, "Endpoint sign unresolved"
            if hi < 0:
                product = -product
                lo, hi = -hi, -lo
            band[i+r, r-1] = -product
            k = 2*(i+r)
            u = params[k-1]
            lo, hi = ONE + ((-u*hi*hi) >> (2*BITS)), ONE - ((u*lo*lo) >> (2*BITS))
            assert lo > 0
            v = params[k]
            lo, hi = ONE + ((-v*hi*hi) >> (2*BITS)), ONE - ((v*lo*lo) >> (2*BITS))
    return band


def gram_curve(band, width):
    """Use the last width columns in reverse chronological order."""
    gram = np.zeros((width, width))
    updated = np.empty_like(gram)
    weights = np.exp2(-np.arange(1, width+1, dtype=float))
    squares = np.empty(len(band))
    for j in range(len(band)):
        v = band[j, :width] * weights
        dots = gram @ v
        squares[j] = 1 + v @ dots
        updated[0, 0] = squares[j]
        updated[0, 1:] = updated[1:, 0] = dots[:-1]
        updated[1:, 1:] = gram[:-1, :-1]
        gram, updated = updated, gram
    sizes = np.arange(1, len(band)+1)
    return 4*np.cumsum(squares)/sizes**2, 4*squares/sizes


def dense_test(band, width, moment, adjacent, n=128):
    s = np.eye(n)
    for k in range(1, min(n, width+1)):
        idx = np.arange(n-k)
        s[idx, idx+k] = -band[k:n, k-1] * 2.0**(-k)
    values = np.linalg.svd(s, compute_uv=False)
    old = np.linalg.svd(s[:-1, :-1], compute_uv=False)
    mass = (values**-2).sum()
    np.testing.assert_allclose(moment[n-1], 4*mass/n**2, rtol=1e-11)
    np.testing.assert_allclose(adjacent[n-1], 4*(mass-(old**-2).sum())/n, rtol=1e-10)


def exponent(adjacent, start):
    n = np.arange(start, 2*start)
    return 0.5*(np.sum(1/(n*adjacent[n-1]))/log(2)-1)


def sparse_exponent(moment, sizes):
    """Equation (14) on actual integer sections, including both endpoints."""
    n = np.asarray(sizes, dtype=np.int64)
    assert 1 <= n[0] and 2*n[0] == n[-1] <= len(moment)
    assert np.all(np.diff(n) > 0)
    increments = np.diff(n.astype(float)**2 * moment[n-1])
    assert np.all(increments > 0)
    return 0.5*(np.sum(np.diff(n)**2/increments)/log(2)-1)


def compare_meshes(moment, adjacent, start):
    assert start >= 1 and start & (start-1) == 0
    previous = -0.5
    for j in range(start.bit_length()):
        m = 2**j
        sizes = np.arange(start, 2*start+1, start//m)
        value = sparse_exponent(moment, sizes)
        assert value >= previous - 1.e-12
        if m <= 256 or m == start:
            print(f"{m+1} sections: {value:.10f}")
        previous = value
    # The finest partition sums from start+1 to 2*start, inclusive.
    n = np.arange(start+1, 2*start+1)
    direct = 0.5*(np.sum(1/(n*adjacent[n-1]))/log(2)-1)
    np.testing.assert_allclose(previous, direct, rtol=1e-11)


def evaluate(level=18, width=WIDTH):
    n = 2**level
    params = parameters(n)
    band = coefficients(params, n, width)
    moment, adjacent = gram_curve(band, width)
    dense_test(band, width, moment, adjacent)
    short = gram_curve(band, width-8)
    print("Maximum changes when dropping eight diagonals:",
          *(float(np.max(np.abs(a-b))) for a, b in zip((moment, adjacent), short)))
    for k in range(8, level):
        j = 2**k
        print(k, j, f"J={moment[j-1]:.10f}  g={adjacent[j-1]:.10f}",
              f"zeta={exponent(adjacent, j):.10f}")
    compare_meshes(moment, adjacent, n//2)
    return moment, adjacent


if __name__ == "__main__":
    evaluate()
