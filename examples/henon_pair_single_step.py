"""One new sieve prime. Enumerate all origins in the larger wheel.

Python 3.10+, NumPy and the sibling Hénon examples. Both phases start at A
at their own absolute zero. They are never reset at the observation origin.
The discrete checks use integer counts. X and Xc use 48 rounds of the
cyclic floating-point iteration at u=1, with the adjacent-pair schedule.
"""

import numpy as np

from henon_pair_spectrum import ROUNDS, raw_defect, readings


DEPTHS = (7, 11, 13, 17)


def word_codes(mask, H):
    """Encode the forward H cells cyclically, first cell in the high bit."""
    code = np.zeros(len(mask), dtype=np.int32)
    for j in range(H):
        code = 2*code + np.roll(mask, -j)
    return code


def discrepancy(groups, relative, H):
    """Numerator of TV from an independent fair sign, denominator 2*M*p."""
    # Appending the old entrance sign to the word gives at most 2^(H+1) keys.
    bins = 1 << (H+1)
    plus = np.bincount(groups[relative == 1], minlength=bins)
    minus = np.bincount(groups[relative == -1], minlength=bins)
    assert plus.sum() + minus.sum() == len(relative)
    return int(np.abs(plus-minus).sum())


def window_values(r, a, H):
    """X is the half-log difference sum over H groups, with no division by H."""
    x = sum(np.roll(r, -j) for j in range(H))
    return x, x - (np.roll(a, -H)-a)


def check(z, p, old, new):
    rho, e, w, a, r = old
    _, ep, wp, ap, rp = new
    M, N = len(e), len(ep)
    H = round(rho**-2)
    assert N == M*p and 1 <= H < min(p, 30)
    origin = np.arange(N)
    entrance = np.tile(e, p)
    relative = entrance*ep
    # The last few quotients can equal M, so use periodic indexing.
    np.testing.assert_array_equal(relative, e[((origin+p//2)//p) % M])
    assert relative.sum() == p*e.sum()

    old_word = np.tile(word_codes(w != 0, H), p)
    new_word = word_codes(wp != 0, H)
    assert not (new_word & ~old_word).any()
    groups = 2*old_word + (entrance < 0)
    tv_num = discrepancy(groups, relative, H)
    assert abs(relative.sum()) <= tv_num <= N
    # Each old survivor has one deleted copy. Deletions are at least p cells
    # apart, hence the H affected starting positions per deletion are disjoint.
    changed = np.count_nonzero(old_word != new_word)
    assert changed == H*np.count_nonzero(w) and changed*p <= H*N
    print(f"{z:2d} -> {p:2d}   M*p={N:6d}  H={H}  "
          f"TV={tv_num}/{2*N}={tv_num/(2*N):.8f}  "
          f"mask change={changed}/{N}={changed/N:.8f}  H/p={H/p:.8f}")

    for name, x, y in zip(("X", "Xc"), window_values(r, a, H), window_values(rp, ap, H)):
        x = np.tile(x, p)
        mae = np.mean(np.abs(y-relative*x))
        corr = np.corrcoef(x, y)[0, 1]
        corr2 = np.corrcoef(x*x, y*y)[0, 1]
        assert np.isfinite((mae, corr, corr2)).all()
        print(f"  {name:2s}  mean|new-R old|={mae:.9f}  "
              f"corr={corr:+.9f}  corr(squares)={corr2:.9f}")


def main():
    f = raw_defect()
    lags = (np.arange(-ROUNDS+1, ROUNDS, 2)+1)//2
    h = .5*f[1::2]
    old = readings(DEPTHS[0], lags, h)
    for z, p in zip(DEPTHS, DEPTHS[1:]):
        new = readings(p, lags, h)
        check(z, p, old, new)
        old = new


if __name__ == "__main__":
    main()
