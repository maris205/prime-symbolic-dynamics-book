"""Finite expectations for the two output tables in sections 12.342–346.

The activity masks are evaluated at their actual half-column coordinates.
The phase table is integrated over its input law, not fit to the output.
"""
from math import pi
from functools import lru_cache
import numpy as np
from relay_grid_checks import beta, e


D = 4
SCALE = 16*D  # reciprocal of one ideal on-center response at a=1/4
FACTORS = (103, 101, 97, 89, 83)


def grid(seed=10007):
    periods, widths = [seed], [seed//16]
    for d in FACTORS:
        widths.append(periods[-1]*(d//16))
        periods.append(periods[-1]*d)
    return periods, widths


def integral(x):
    if x == round(x):
        return float(x == 0)
    return np.exp(1j*pi*x)*np.sinc(x)


def cosine(x, m):
    return (integral(x+m)+integral(x-m))/2


@lru_cache(None)
def space(K, start, l):
    """Exact geometric average on s=start (mod 4), divided by K."""
    count = (K+3-start)//4
    return count/K*e(l*(start+.5)/K)*beta(count, 4*l, K)


def column_law(K, start, sign, n, y):
    z = space(K, start, -n)*integral(y)
    for m in range(1, D+1):
        z += (sign/D*(-1)**(m+1)*cosine(y, m)
              *(space(K, start, m-n)+space(K, start, -m-n))/2)
    return z


def orders(periods, widths, origin, offset=1, n=1):
    """Per-node complex output, normalized by the ideal center amplitude."""
    den = periods[origin]
    num = n*offset
    y = n + num/den
    out = np.zeros(len(periods), complex)
    for t, (K, F) in enumerate(zip(periods, widths)):
        if K*num % den:
            continue
        out[t] = beta(F, num, den)*column_law(K, 1 if t else 3, 1, n, y)
        if t:
            old = periods[t-1]
            lifted = beta(widths[t-1], num, den)*beta(K//old, num*old, den)
            out[t] += lifted*column_law(K, 3, -1, n, y)
    return SCALE*out


def direct_check():
    """Direct spatial quadrature vs arithmetic progression sums, both signs."""
    err = 0.
    for K in (113, 10007):
        for start, sign in ((1, 1), (3, -1), (3, 1)):
            x = (np.arange(start, K, 4)+.5)/K
            for n in range(1, D+3):
                y = n*(1+3/K)
                avg = integral(y)+sum(sign/D*(-1)**(m+1)*cosine(y, m)
                                      * np.cos(2*pi*m*x) for m in range(1, D+1))
                err = max(err, abs(np.sum(e(-n*x)*avg)/K-column_law(K, start, sign, n, y)))
    assert err < 1.e-12
    return err


def sweep(seed=10007):
    periods, widths = grid(seed)
    step = np.array([orders(periods, widths, j) for j in range(6)])
    offsets = np.arange(1, 13)
    trace = np.array([[orders(periods, widths, j, int(t)).sum()
                       for t in offsets] for j in range(6)])
    center = np.array([orders(periods, widths, 0, 0, n).sum() for n in range(1, 9)])
    assert np.all(abs(np.diag(step)) > .94)
    assert np.max(abs(trace[:-1])) < .01 and abs(trace[-1, 0]) > .97
    return step, trace, center


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Checks require assertions enabled.")
    print("Spatial direct check:", direct_check())
    for p in (10007, 100003, 1000003):
        step, trace, center = sweep(p)
        print("Initial period, max old residual, last first-side amplitude, center error, high center:")
        print(p, abs(trace[:-1]).max(), abs(trace[-1, 0]),
              max(abs(center[:D]-(-1.)**np.arange(D))), max(abs(center[D:])))
    step, trace, center = sweep()
    print("Real components by row (source grid) and column (node):")
    print(np.round(step.real, 5))
    print("Center response:", np.round(center, 6))
