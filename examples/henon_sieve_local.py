"""Section 12.13: the rule-II local log multiplier after adding a sieve prime.

Python 3.10+, standard library.  The signed block counts are compared exactly.
The Hénon iteration at u=1 uses ordinary floats and only illustrates the
analytic estimates.  Neither its residuals nor its signs are certificates.
"""

from collections import Counter
from functools import cache
from math import fsum, gcd, log, sqrt


CASES = ((3, 5), (5, 3), (15, 7), (105, 11), (15, 17), (15, 23), (15, 31))
REFERENCE = 70


def wheel(m):
    return tuple(int(gcd(2*i+1, m) == 1) for i in range(m))


def phases(bits):
    """Phase before each group, with A at the origin."""
    e = 1
    for bit in bits:
        yield e
        if bit:
            e = -e
    assert e == 1


def cuts(old, p):
    """Compute all Delta_s in O(M) directly from the ordered old survivors."""
    m = len(old)
    jump = [0]*m
    first, d = p, 1
    for i, bit in enumerate(old):
        if not bit:
            continue
        # All new deletions are the odd numbers p*(2*i+1), in this order.
        # Between a pair of deletions at t,u the negative cuts lie in (t,u].
        t = (p*(2*i+1)-1)//2
        first += 2*d*(t//m)
        jump[t % m] = -2*d
        d = -d
    assert d == 1
    delta = [first]
    for step, bit in zip(jump, old):
        assert abs(step) == 2*bit
        delta.append(delta[-1]+step)
    assert delta.pop() == first
    return delta


def log_steps(bits, sign, rounds):
    """Cyclic raw-step log weights. Both Jacobi updates read the old arrays."""
    raw, c = [], []
    for i, bit in enumerate(bits):
        c.extend((6.0-0.1*bits[i-1]*bit, 6.0))
        if bit:
            raw.extend((sign, -sign))  # A=+-, B=-+
            sign = -sign
        else:
            raw.extend((-1, -1))      # O=--
    size = len(raw)
    y = [s/2 for s in raw]
    r = [0.0]*size
    for _ in range(rounds):
        yy = [raw[j]*sqrt((1-y[j-1]-y[(j+1) % size])/c[j]) for j in range(size)]
        rr = [1/(-2*c[j-1]*y[j-1]-r[j-1]) for j in range(size)]
        y, r = yy, rr
    return [log(abs(-2*a*x-z)) for a, x, z in zip(c, y, r)]


@cache
def G(block):
    """Difference for one central group, with the phases fixed at block start."""
    n = len(block)-2
    assert n >= 0 and n % 2 == 0
    j = 2*(1+n//2)
    # Dependency range [j-n, j+1+n] = [2, 2*k-1].  c_2 uses bit 0.
    # One cyclic O pad separates the ends and never enters this range.
    padded = block + (0,)
    a = log_steps(padded, 1, n)
    b = log_steps(padded, -1, n)
    return fsum((a[j], a[j+1], -b[j], -b[j+1]))


def windows(bits, k):
    m = len(bits)
    cyclic = bits*((m+k-2)//m+1)
    for i in range(m):
        yield cyclic[i:i+k]


def predict(old, delta, k):
    """Old-wheel formula and exact coefficients of its signed block sum."""
    m = len(old)
    coefficients = Counter()
    terms = []
    for s, (e, block) in enumerate(zip(phases(old), windows(old, k))):
        base = G(block)
        coefficients[block] += e*delta[s]
        terms.append(e*delta[s]*base)
        for j, bit in enumerate(block):
            if bit:
                t = (s+j) % m
                weight = e*(delta[t]-delta[(t+1) % m])//2
                assert abs(weight) == 1
                changed = block[:j] + (0,) + block[j+1:]
                coefficients[block] -= weight
                coefficients[changed] += weight
                terms.append(weight*(G(changed)-base))
    return fsum(terms), coefficients


def check(m, p):
    assert m > 1 and m % 2 and p % 2 and gcd(m, p) == 1
    n, k = p-3, p-1
    old = wheel(m)
    delta = cuts(old, p)
    predicted, weights = predict(old, delta, k)

    # Independent full new wheel. Check cuts and all block multiplicities.
    new = wheel(m*p)
    before = tuple(phases(new))
    assert delta == [e*sum(before[s::m]) for s, e in enumerate(phases(old))]
    observed = Counter()
    local = []
    for e, block in zip(before, windows(new, k)):
        observed[block] += e
        local.append(e*G(block))
    assert observed == weights
    raw_steps = 2*m*p
    direct = fsum(local)/raw_steps
    predicted /= raw_steps
    assert abs(predicted-direct) < 1e-14

    # Compare every central contribution to the same n updates without pads.
    a, b = (log_steps(new, phase, n) for phase in (1, -1))
    for t, value in enumerate(local):
        j = 2*((t+1+n//2) % (m*p))
        assert abs(value-fsum((a[j], a[j+1], -b[j], -b[j+1]))) < 1e-14

    a, b = (log_steps(new, phase, REFERENCE) for phase in (1, -1))
    reference = fsum(x-y for x, y in zip(a, b))/raw_steps
    error = abs(predicted-reference)
    bound = (45/22)*((30/59)**n + (30/59)**REFERENCE)
    assert error <= bound
    print(f"{m:3} {p:2} {n:2} {predicted:+.12e} {direct:+.12e} "
          f"{reference:+.12e} {error:.4e} {bound:.4e}")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O to enable all checks.")
    print("  M  p  n  old prediction      new local           periodic (70)"
          "        error      bound")
    for case in CASES:
        check(*case)
