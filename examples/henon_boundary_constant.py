"""Certify C_end = sum_{j odd} f(j)^2/2 and B0 = sum_{j odd} f(j)/2.

At c=6 and u=1 the all-negative background receives a positive sign at zero.
Both sides of zero are computed, since the slope recurrence is directional.
Run with Python 3.10+ and the sibling examples. No floating-point bounds.
"""

from fractions import Fraction
from math import ceil

from henon_primorial_certificate import advance
from henon_sieve_local_certificate import D, log_ratio, stretch
from henon_twin_multiplier import display


Q = Fraction(30, 59)
ERROR = Fraction(45, 22)
DEN = 2*D*D


def log_weight(state):
    """D times log(|g|/6). The constant cancels against the background."""
    lo, hi = stretch(*state)
    if hi < 0:
        lo, hi = -hi, -lo
    return log_ratio(lo)[0], log_ratio(hi)[1]


def profile(n):
    # Start on [-2n-1,2n+1]. Shrinking one site at each end per iteration
    # leaves [-n-1,n+1], with two extra sites to check finite propagation.
    bg = (60, (-D//2,)*2, (0, 0))
    states = [bg]*(4*n+3)
    states[2*n+1] = (60, (D//2,)*2, (0, 0))
    for _ in range(n):
        bg = advance(bg, bg, bg)
        states = [advance(states[j-1], states[j], states[j+1])
                  for j in range(1, len(states)-1)]
    assert states[0] == states[-1] == bg
    a, b = log_weight(bg)
    radius = ceil(D*ERROR*Q**n)
    for j in range(-n+1, n, 2):
        lo, hi = log_weight(states[n+1+j])
        yield j, lo-b-radius, hi-a+radius


def certify(n):
    assert n > 0 and n % 2 == 0
    lower = upper = 0
    left = right = 0
    for j, a, b in profile(n):
        assert a <= b
        lower += max(0, a, -b)**2
        upper += max(abs(a), abs(b))**2
        left += a
        right += b
        if abs(j) == 1:
            print(f"  f({j:+d})", display((a, b), D, 24))
    # The omitted sites have |j|=n+1+2t on both sides. Their multiplicity
    # cancels the factor 1/2. Bound |f(j)| by ERROR*Q^(|j|-1).
    upper += ceil(DEN*(ERROR*Q**n)**2/(1-Q**4))
    # For B0 the omitted terms can have either sign. Bound their absolute
    # sum after the factor 1/2, and use the common denominator 2D.
    tail = ceil(2*D*ERROR*Q**n/(1-Q**2))
    left -= tail
    right += tail
    assert 0 < lower <= upper
    assert left <= right < 0
    square = right**2, left**2
    print(f"  C_end at depth {n}", display((lower, upper), DEN, 24))
    print(f"  B0    at depth {n}", display((left, right), 2*D, 24))
    print(f"  B0^2  at depth {n}", display(square, (2*D)**2, 24))
    return (lower, upper), (left, right), square


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O to enable all checks.")
    for (a, b), (c, d), (e, f) in zip(certify(60), certify(80), certify(96)):
        assert a <= c <= e <= f <= d <= b
