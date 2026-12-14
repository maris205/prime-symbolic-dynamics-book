"""Isolated two-prime gap kernels and a separate natural-window comparison.

The kernel intervals at u=1 use directed integers and an exact rational tail.
Only the final window comparison uses floats. There the odd lattice index i
means the ordinary integer 2*i+1, and the first odd prime (3) has phase +1.
Python 3.10+, standard library and the sibling Hénon examples.
"""

from collections import Counter
from fractions import Fraction
from math import fsum, isqrt

from henon_primorial_certificate import gap
from henon_sieve_local import log_steps
from henon_sieve_local_certificate import D
from henon_twin_multiplier import display


DEPTHS = (48, 60)
DISTANCES = range(1, 9)
DEN = 2*D


def stencil(k, d):
    """Coefficients of 2*K_d[k-2]. The leftmost group is the high bit."""
    weights = Counter()
    for i in range(k-d):
        x = 1 << (k-1-i)
        y = x >> d
        weights[x | y] += 1
        weights[x] -= 1
        weights[y] += 1
    return weights


def finite(n, d):
    k = n+2
    weights = stencil(k, d)
    # Passing to the middle k-2 sites changes phase if bit 0 is one.
    # The boundary terms then cancel. The all-zero block has G=0.
    projected = Counter()
    lo = hi = 0
    for word, count in weights.items():
        inner = (word >> 1) & ((1 << (k-2))-1)
        if inner:
            projected[inner] += -count if word >> (k-1) else count
        if count:
            a, b = gap(word, k)
            lo += min(count*a, count*b)
            hi += max(count*a, count*b)
    assert projected == stencil(k-2, d)
    return lo, hi


def tail(n):
    """Sum (135/22)*(j+2)*(q^j+q^(j-2)) over j=n+2,n+4,..."""
    q = Fraction(30, 59)
    r = q*q
    return Fraction(135, 22)*q**n*(1+r)*((n+4)/(1-r)+2*r/(1-r)**2)


def certify():
    previous = {}
    for n in DEPTHS:
        radius = tail(n)*DEN
        error = -((-radius.numerator)//radius.denominator)
        print(f"n={n}   tail in {display((0, error), DEN, 22)}")
        bounds = {}
        for d in DISTANCES:
            lo, hi = finite(n, d)
            assert lo <= hi
            if d in previous:
                a, b = previous[d]
                # Cross-check the two finite computations before adding tails.
                assert max(hi-a, b-lo)*10**20 < DEN
            previous[d] = lo, hi
            bounds[d] = lo-error, hi+error
            print(f"  d={d}  integer gap={2*d:2}  K_d {display(bounds[d], DEN, 18)}")
        assert bounds[1][1] < 0
        assert all(bounds[d][0] > 0 for d in range(2, 9))
        assert all(bounds[d][0] > bounds[d+1][1] for d in range(2, 8))
    return bounds


def odd_sieve(length):
    bits = bytearray([1])*length
    bits[0] = 0
    for p in range(3, isqrt(2*length-1)+1, 2):
        if bits[p//2]:
            start = p*p//2
            bits[start::p] = bytes((length-1-start)//p+1)
    return bits


def compare(bounds):
    """No fit. Both endpoints of a counted gap must lie inside [X,2X)."""
    kernels = {d: (lo+hi)/(2*DEN) for d, (lo, hi) in bounds.items()}
    windows = [2**j for j in range(10, 16)]
    rounds = 70
    pad = rounds//2+2
    # The raw-step dependency cone cannot reach the wraparound. A final O
    # separates the endpoints even if the number of primes is odd.
    assert min(windows) > pad
    bits = odd_sieve(2*max(windows)+pad)
    bits.append(0)
    plus, minus = (log_steps(bits, sign, rounds) for sign in (1, -1))
    print("Floating comparison on odd sites, no periodic gap across a window")
    print("X      direct          kernel sum      direct - sum    signed counts (d=1..8)")
    for x in windows:
        direct = fsum(plus[j]-minus[j] for j in range(2*x, 4*x))/(2*x)
        e = (-1)**sum(bits[:x])
        last = None
        counts = Counter()
        for i in range(x, 2*x):
            if bits[i]:
                if last is not None:
                    counts[i-last] += -e  # phase at the left prime
                last = i
                e = -e
        approx = fsum(kernels[d]*counts[d] for d in DISTANCES)/x
        print(f"{x:5}  {direct:+.8e}  {approx:+.8e}  {direct-approx:+.8e}  "
              f"{tuple(counts[d] for d in DISTANCES)}")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O to enable all checks.")
    compare(certify())
