"""Dyadic atomic losses in the two-step quadratic family of Section 6.15.

At n=2^k put k pulses immediately before or after n, never on n.
An isolated pulse has 2-H(Q_i(b)) = log(2)/k.  Its required endpoint
signs follow from binary digits enclosed by integer arithmetic.  Each
prefix is also checked on a finite quadratic parameter witness.  Gram
recursion and singular values use float64.  These are finite comparisons,
not interval enclosures for floating results or a proof of convergence.

Python 3.10+, NumPy. Run from the book root.
"""

from decimal import Decimal, localcontext
from functools import lru_cache
from math import log

import numpy as np

from critical_entropy import C as C_DECIMAL
from critical_spectral_window import dense_test, gram_curve, sparse_exponent
from driven_language_phase import BITS, C, LOG2, ONE, step


WIDTH = 48
FIRST = 11
RADIUS = C[0]-ONE, C[1]-ONE


def products(v, length):
    """Signed products from y=f_c(f_v(b)); v is in units of 2^-BITS."""
    y = step(step(RADIUS, (v, v)), C)
    result, product = [], 1
    for _ in range(length):
        assert y[0] > 0 or y[1] < 0, "unresolved endpoint sign"
        product *= 1 if y[0] > 0 else -1
        result.append(product)
        y = step(step(y, C), C)
    return result


@lru_cache(maxsize=None)
def pulse_prefix(k, width):
    """Certify the needed signed products by two independent calculations."""
    assert k >= FIRST and 2 <= width <= WIDTH
    # At v=1.5 the first six products give a deficit >= 3/32.
    assert products(3*ONE//2, 6) == [1, 1, 1, 1, -1, -1]
    assert 32*LOG2[1] < 3*k*ONE
    # 2-H(y) = 2 sum_{j>=1} d_j 2^-j with d_j=(1-P_j)/2.
    # Both log(2) bounds are strictly inside the same binary cylinder.
    length = width-1
    scale = 2*k*ONE
    lo, hi = (z << length for z in LOG2)
    word = lo//scale
    assert word*scale < lo <= hi < (word+1)*scale
    target = [1-2*((word >> j) & 1) for j in reversed(range(length))]

    # Invert the specified sign prefix from a terminal zero, then
    # verify it by forward interval arithmetic. The witness matches
    # this prefix only; no claim about its infinite expansion is used.
    with localcontext() as ctx:
        ctx.prec = 100
        c = C_DECIMAL
        y = Decimal(0)
        for j in reversed(range(length)):
            sign = target[j] * (target[j-1] if j else 1)
            y = sign * ((1-((1-y)/c).sqrt())/c).sqrt()
        witness = int((1-((1-y)/c).sqrt())/(c-1)**2 * ONE)
    assert 3*ONE//2 < witness < C[0]
    assert products(witness, length) == target
    return tuple(target)


def sign_band(level, side, width=WIDTH):
    """Store -s_{i,r} at row i+r, column r-1, including the full-map gaps."""
    assert side in (-1, 1)
    size = 1 << level
    band = np.zeros((size, width), dtype=np.int8)
    for r in range(1, width+1):
        band[r:, r-1] = 1
    last = -width
    for k in range(FIRST, level+1):
        center = 1 << k
        spacing = WIDTH+k
        code = pulse_prefix(k, width)
        for t in sorted(center+side*r*spacing for r in range(1, k+1)):
            assert t-last >= width and t >= width
            last = t
            if t >= size:
                break
            # Up to time t the cumulative product is -1. Starting
            # at t+1, the next j symbols multiply it by P_j(y).
            # A retained row encounters at most one pulse.
            for j, product in enumerate(code, 1):
                col = t+1+j
                if col >= size:
                    break
                band[col, j:] = product
    return band


def packet_mass(band, n):
    """Sum D_i/2 on [3n/4,5n/4), with a per-row tail <= 2^-width."""
    a, b = 3*n//4, 5*n//4
    width = band.shape[1]
    assert b+width <= len(band)
    total = 0
    for r in range(1, width+1):
        count = np.count_nonzero(band[a+r:b+r, r-1] == -1)
        total += int(count) << (width-r)
    return total / (1 << width)


def sample(level, side):
    band = sign_band(level, side)
    # Include a pulse in the dense SVD comparison, not just the full map.
    origin = (1 << FIRST) + side*(WIDTH+FIRST) - 64
    block = band[origin:origin+128].copy()
    for r in range(1, WIDTH+1):
        block[:r, r-1] = 0
    assert (block == -1).any()
    dense_test(block, WIDTH, *gram_curve(block, WIDTH))
    moment, adjacent = gram_curve(band, WIDTH)
    short = gram_curve(band, WIDTH-8)
    print("Maximum changes for widths 48 and 40 (J, g):",
          *(float(np.max(np.abs(a-b))) for a, b in zip((moment, adjacent), short)))
    for k in range(14, level):
        n = 1 << k
        mass = packet_mass(band, n)
        assert abs(mass-log(2)/2) < n*2.**(-WIDTH)
        zeta = sparse_exponent(moment, np.arange(n, 2*n+1))
        print(f"{k:2d}  {mass:.10f}  {moment[n-1]:.10f}  "
              f"{adjacent[n-1]:.10f}  {zeta:.10f}")
    return moment, adjacent


def main(level=19):
    print("Target: mass=log(2)/2, F(1)=5/18, zeta=1/2")
    print(" k   packet mass   F_n(1)=J_n     g_n           zeta_n")
    print("Pulses AFTER n: left slope 2/3")
    _, left = sample(level, 1)
    print("Pulses BEFORE n: right slope 1/3")
    _, right = sample(level, -1)
    i = (1 << (level-1))-1
    print("Half log slope ratio at the last reported n:",
          0.5*log(left[i]/right[i]))


if __name__ == "__main__":
    main()
