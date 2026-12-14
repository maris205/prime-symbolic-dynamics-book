"""Section 12.13: certify the sign of the per-step log multiplier gap at u=1.

No new-wheel orbit is computed. Only integer old-wheel data enter the local
calculation. All intervals use directed integer rounding, with scale D except
when stated otherwise. Requires Python 3.10+ and the sibling example scripts.
"""

from collections import Counter
from math import isqrt

from henon_sieve_local import cuts, phases, wheel, windows
from henon_twin_multiplier import display


D = 10**30
TERMS = 24


def coefficients(old, delta, k):
    """Collect signed multiplicities before any geometric calculation."""
    m = len(old)
    result = Counter()
    for s, (e, block) in enumerate(zip(phases(old), windows(old, k))):
        # The no-deletion coefficient telescopes, including when k > M.
        result[block] += e*(delta[s]+delta[(s+k) % m])//2
        for j, bit in enumerate(block):
            if bit:
                t = (s+j) % m
                change = delta[t]-delta[(t+1) % m]
                assert abs(change) == 2
                result[block[:j]+(0,)+block[j+1:]] += e*change//2
    return {block: count for block, count in result.items() if count}


def log_ratio(x):
    """Enclose D*log(x/(30D)) via z=(x-30D)/(x+30D), with |z| <= 1/4."""
    a, b = x-30*D, x+30*D
    assert 4*abs(a) <= b
    # For h=2*TERMS+1 the omitted absolute tail is at most
    # 2*D*4^(-h) / (h*(1-1/16)) < 1 in the scaled units.
    h = 2*TERMS+1
    assert 2*D*16 < h*15*4**h
    num, den = 2*D*a, b
    total = 0
    for j in range(1, h, 2):
        total += num//(j*den)  # floor, also for negative z
        num *= a*a
        den *= b*b
    return total-1, total+TERMS+1


def stretch(a, y, r):
    """Enclose -2*c*y-r in units of 1/(5D), with a=10*c."""
    lo, hi = -a*y[1]-5*r[1], -a*y[0]-5*r[0]
    assert lo <= hi and (hi < 0 or lo > 0)
    return lo, hi


def central_logs(block, sign):
    """Two central log weights minus 2*log(6) in the specified initial phase."""
    n = len(block)-2
    assert n % 2 == 0
    # The n-step cone starts at raw index 2. Group 0 supplies its preceding
    # bit for c_2 and sets the entering phase, even when n is zero.
    if block[0]:
        sign = -sign
    raw, params = [], []
    for i in range(1, len(block)):
        params.extend((60-block[i-1]*block[i], 60))
        if block[i]:
            raw.extend((sign, -sign))
            sign = -sign
        else:
            raw.extend((-1, -1))
    y = [(s*D//2, s*D//2) for s in raw]
    r = [(0, 0)]*len(raw)
    for _ in range(n):
        yy, rr = [], []
        for j in range(1, len(y)-1):
            left, right = y[j-1], y[j+1]
            lo = isqrt((D-left[1]-right[1])*10*D//params[j])
            hi = isqrt((D-left[0]-right[0])*10*D//params[j])+1
            yy.append((lo, hi) if raw[j] == 1 else (-hi, -lo))
            a, b = stretch(params[j-1], y[j-1], r[j-1])
            # Reciprocal decreases on each side of zero.
            rr.append((5*D*D//b, -((-5*D*D)//a)))
        y, r = yy, rr
        raw, params = raw[1:-1], params[1:-1]
    assert len(y) == 2
    lower = upper = 0
    for a, x, z in zip(params, y, r):
        lo, hi = stretch(a, x, z)
        if hi < 0:
            lo, hi = -hi, -lo
        lower += log_ratio(lo)[0]
        upper += log_ratio(hi)[1]
    return lower, upper


def certify(p):
    m, n = 15, p-3
    old = wheel(m)
    weights = coefficients(old, cuts(old, p), n+2)
    lower = upper = 0
    for block, count in weights.items():
        a, b = central_logs(block, 1)
        c, d = central_logs(block, -1)
        # The two 2*log(6) constants cancel. Respect negative weights.
        lo, hi = a-d, b-c
        lower += min(count*lo, count*hi)
        upper += max(count*lo, count*hi)
    den = 2*m*p*D
    # Add the analytic truncation radius (45/22)*(30/59)^n, rounded up.
    tail = -((-45*30**n*den)//(22*59**n))
    interval = lower-tail, upper+tail
    assert lower <= upper and (interval[0] > 0 or interval[1] < 0)
    print(f"M={m} p={p} n={n} nonzero blocks={len(weights)}")
    print("  local per step", display((lower, upper), den, 18))
    print("  true per step ", display(interval, den, 18))
    return 1 if interval[0] > 0 else -1


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O to enable all checks.")
    signs = [certify(p) for p in (17, 23, 31)]
    assert signs == [1, -1, 1]
