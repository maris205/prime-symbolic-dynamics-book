"""Sections 6.14–6.15. Critical parameters and entropy at the band merger.

For G_u = f_u^2, f_u(x) = 1-u*x^2, bracket v_m by the first hit
G_u^m(u-1) = 0 after a strictly positive prefix. All sign decisions use
integers. Decimal values of logarithms are for display, not root tests.
"""

from decimal import Decimal, localcontext
from functools import lru_cache
from typing import NamedTuple


TICK = 10**54
UNIT = 10**90
SCALE = UNIT // TICK
LOW = 147 * TICK // 100
HIGH = 1544 * TICK // 1000


def left_tick(above, low, high):
    """Return adjacent ticks bracketing the change from False to True."""
    assert not above(low) and above(high)
    while low + 1 < high:
        mid = (low + high) // 2
        if above(mid):
            high = mid
        else:
            low = mid
    return low


def cubic(t):
    return ((t - 2*TICK)*t + 2*TICK**2)*t - 2*TICK**3


C_TICK = left_tick(lambda t: cubic(t) > 0, LOW, HIGH)
assert cubic(C_TICK) < 0 < cubic(C_TICK + 1)
with localcontext() as ctx:
    ctx.prec = 72
    C = Decimal(2*C_TICK + 1) / (2*TICK)
    LAMBDA = (2*C*(C-1))**2


def image(lo, hi, u, v):
    """f_[u,v]([lo,hi]), outward rounded in UNIT, with nonnegative input."""
    assert 0 <= lo <= hi and 0 < u <= v
    return UNIT + (-v*hi*hi // UNIT**2), UNIT - u*lo*lo // UNIT**2


def survives(t, m):
    """Are all m images of a = u-1 strictly positive at u = t/TICK?"""
    u = t * SCALE
    lo = hi = u - UNIT
    for _ in range(m):
        lo, hi = image(lo, hi, u, u)
        lo, hi = image(lo, hi, u, u)
        if hi < 0:
            return False
        assert 0 < lo
    return True


def threshold_tick(m):
    tick = left_tick(lambda t: survives(t, m), LOW, C_TICK)
    # On the entire bracket the earlier images are positive. The derivative
    # estimate below applies up to and including the final crossing.
    u, v = tick*SCALE, (tick+1)*SCALE
    lo, hi = u-UNIT, v-UNIT
    for _ in range(m):
        assert 330*UNIT <= 1000*lo <= 1000*hi <= 544*UNIT
        lo, hi = image(lo, hi, u, v)
        lo, hi = image(lo, hi, u, v)
    assert lo < 0 < hi
    assert not survives(tick, m) and survives(tick+1, m)
    return tick


def derivative_check():
    """If x' >= 1 then dG_u(x(u))/du > 1 on the indicated rectangle."""
    # For u in [1.47,1.544], x in [0,.33] implies G_u(x)<0.
    # For .33 <= x <= .544 bound G_x below and use
    # partial_u G = (1-u*x^2)*(3*u*x^2-1) >= 3*1.47*.33^2-1.
    u, v = LOW*SCALE, HIGH*SCALE
    x, y = 33*UNIT//100, 544*UNIT//1000
    lo, hi = image(0, x, u, v)
    assert image(lo, hi, u, v)[1] < 0
    first = image(x, y, u, v)[0]
    assert 4*u*u*x*first + 3*u*x*x*UNIT > 2*UNIT**4


def beta_tick(m):
    # On (1,2), sum_{k=1}^m x^{-k} < 1 iff (2-x)*x^m < 1.
    # The sum is strictly decreasing, so the nontrivial root is unique.
    def above(t):
        p = (2*TICK-t) * t**m - TICK**(m+1)
        assert p != 0
        return p < 0

    return left_tick(above, 3*TICK//2, 2*TICK)


class Row(NamedTuple):
    m: int
    lo: Decimal
    hi: Decimal
    v: Decimal
    delta: Decimal
    ratio: Decimal
    scaled: Decimal
    beta: Decimal
    entropy: Decimal
    deficit: Decimal
    scaled_deficit: Decimal


@lru_cache(maxsize=1)
def rows():
    """m = 2,...,40. The ratio uses one more bracket at m = 41."""
    derivative_check()
    ticks = {m: threshold_tick(m) for m in range(2, 42)}
    results = []
    with localcontext() as ctx:
        ctx.prec = 72
        for m in range(2, 41):
            t, nxt = ticks[m], ticks[m+1]
            assert t + 1 < nxt < C_TICK - 1
            lo, hi = Decimal(t)/TICK, Decimal(t+1)/TICK
            v = (lo+hi)/2
            delta = C-v
            ratio = Decimal(C_TICK-t) / (C_TICK-nxt)
            beta = Decimal(2*beta_tick(m) + 1)/(2*TICK)
            entropy = beta.ln()
            deficit = (2/beta).ln()
            results.append(Row(m, lo, hi, v, delta, ratio, delta*LAMBDA**m,
                               beta, entropy, deficit, deficit*2**(m+1)))
    return results


def main():
    print("c =", C, "\nLambda =", LAMBDA)
    print("v_m and beta_m brackets have width 1e-54.")
    print("m  lower tick of v_m    delta_m  delta_m/delta_(m+1)  "
          "Lambda^m delta_m  beta_m  log(beta_m)  2^(m+1) log(2/beta_m)")
    for r in rows():
        print(f"{r.m:2d}  {r.lo:.54f}  {r.delta:.12E}  {r.ratio:.12f}  "
              f"{r.scaled:.12f}  {r.beta:.14f}  {r.entropy:.14f}  "
              f"{r.scaled_deficit:.12f}")


if __name__ == "__main__":
    main()
