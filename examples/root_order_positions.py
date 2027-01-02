"""Read the actual half-cell sums on twelve nested finite periods (§11.67)."""
from argparse import ArgumentParser
from itertools import accumulate
from operator import mul

import numpy as np

from root_order import TAPS, wave

# An old prime G followed by eleven smaller odd primes. C = 41 and d = 1.
SCALES = tuple(accumulate((1, 37, 31, 29, 23, 19, 17, 13, 11, 7, 5, 3), mul))
ROWS = (15, 30, 41)
PERIODS = (257, 4099, 65537)


def packet_average(g, h, u, j, check):
    """Average exp(-2πijx) for each packet, without allocating the GH columns."""
    n, period = g//2, g*h
    old = np.arange(n, dtype=np.int64)
    if h == 1:
        return wave(-j*(2*old+1.5)/g)
    start = (period*u + 15)//30
    turn, offset = divmod(start, g)
    # Increasing active ranks r use column 2r+1+floor(r/n).
    first = turn*n+offset//2+old*h
    col = 2*first+1+first//n
    left = np.minimum(h, n-first % n)
    whole, right = np.divmod(h-left, n)
    middle = (first//n+1)*g+1

    def progression(s, stride, length, half_cell=.5):
        """Geometric sum, normalized by H. The endpoints are half-cells."""
        step = j*stride/period
        center = s+half_cell+stride*(length-1)*.5
        return (length/h)*wave(-j*center/period)*np.sinc(step*length)/np.sinc(step)

    total = (progression(col, 2, left)
             + progression(middle, 2, n)*progression(0, g, whole, half_cell=0)*h
             + progression(middle+g*whole, 2, right))
    if check:
        assert np.all(left+n*whole+right == h)
        assert np.all(np.abs(total) < 1+1e-12)
        if g == PERIODS[0] and h <= SCALES[2]:
            # Scan actual columns from the nearest integer shift, including holes.
            s = (np.arange(period)+start) % period
            active = s[(s % g) % 2 == 1].reshape(n, h)
            scan = wave(-j*(active+.5)/period).mean(axis=1)
            np.testing.assert_allclose(total, scan, rtol=0, atol=2e-13)
    return total


def compare(g, j, check):
    x = (2*np.arange(g//2)+1.5)/g
    observed = sum(packet_average(g, h, u, j, check) for h, u in zip(SCALES, TAPS))
    expected = {15: 0, 30: 12, 41: 1}[j]
    gain = wave(j*x)*observed
    err = np.max(abs(gain-expected))
    if check:
        assert err <= 11*2*np.pi*j*4/g+1e-12
    return err


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    if args.check and not __debug__:
        parser.error("run --check without -O")
    if args.check:
        assert len(SCALES) == len(TAPS) == 12
        assert all(all(g % r for r in range(2, int(g**0.5)+1)) for g in PERIODS)
    print("largest packet:", SCALES[-1])
    print("G   max error at j =", *ROWS)
    for g in PERIODS:
        errors = [compare(g, j, args.check) for j in ROWS]
        print(g, *(f"{err:.9g}" for err in errors))
    if args.check:
        print("Checks passed.")
