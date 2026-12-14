"""Integer certificates for two forbidden even-time words of a Hénon map.

Suppose x[0],...,x[16] are real and
    x[j-1] + x[j+1] = 1 - u[j]*x[j]**2,  j = 1,...,15,
with arbitrary u[j] in [7/5, 8/5]. No boundedness or periodicity is assumed.
Even the weak signs (- means <= 0, + means >= 0) at 0,2,...,16 cannot be
-+++-+++-. In particular this excludes the strict word. Odd coordinates
are unconstrained: both closed half-lines include zero.

Why all 17 coordinates start with |x| <= 8:
* At j = 3,5,11,13 both neighbours are nonnegative. Their sum is <= 1,
  so each is in [0,1] and |x[j]| <= 1.
* At j = 2,6,10,14 the right side is in [-1,1] and one neighbour has
  modulus <= 1. This bounds |x[1]|,|x[7]|,|x[9]|,|x[15]| by 2.
* At j = 1,7,15 the right side is >= -7 and the positive neighbour is
  <= 1. Thus x[0],x[8],x[16] all lie in [-8,0].
These starting bounds only require 1 <= u[j] <= 2.

For the second word -+++-++-++++- the original times are 0,...,24.
Its weak signs give the same bounds by the same three steps, using
    j = 3,5,11,17,19,21      (nonnegative neighbours),
    j = 2,6,10,12,16,22      (remaining odd coordinates),
    j = 1,7,13,23            (nonpositive even coordinates).
The program also verifies that this is the actual word of prime
indicators on 2003,2005,...,2027 if a minus sign denotes a prime.

Each update encloses every solution of the local equation remaining in
the current boxes. Empty intersection proves infeasibility. A surviving
box alone would not prove feasibility. Python 3.10+, standard library.
"""

from collections import Counter
from itertools import product
from math import isqrt


WORD = "-+++-+++-"
PRIME_WORD = "-+++-++-++++-"
D = 10**6
PASSES = 32


def signed(interval, sign):
    """Convert a modulus interval to signed coordinates or conversely."""
    low, high = interval
    return (low, high) if sign == "+" else (-high, -low)


def contract(box, signs, j):
    """Update the triple at j. All endpoints are in units of 1/D."""
    left, right = j - 1, j + 1
    m, big_m = signed(box[left], signs[left])
    n, big_n = signed(box[right], signs[right])
    if m + n > D:
        return False

    # D^2*x[j]^2 = D*(D - D*x[left] - D*x[right])/u[j].
    # isqrt(floor(z)) = floor(sqrt(z)) for z >= 0.
    low = isqrt(max(0, D - big_m - big_n) * 5 * D // 8)
    high = isqrt((D - m - n) * 5 * D // 7) + 1

    # Enclose the signed sum D*(x[left] + x[right]) using the OLD
    # modulus interval [a,b]. Python // rounds towards minus infinity.
    a, b = box[j]
    sum_low = D + (-8 * b * b) // (5 * D)
    sum_high = D - (7 * a * a) // (5 * D)
    updates = (
        (left, signed((sum_low - big_n, sum_high - n), signs[left])),
        (right, signed((sum_low - big_m, sum_high - m), signs[right])),
        (j, (low, high)),
    )
    for index, (lo, hi) in updates:
        old_lo, old_hi = box[index]
        new_lo, new_hi = max(old_lo, lo), min(old_hi, hi)
        if new_lo > new_hi:
            return False
        box[index] = (new_lo, new_hi)
    return True


def first_contradiction(odd):
    signs = [""] * 17
    signs[::2], signs[1::2] = WORD, odd
    box = [(0, 8 * D)] * 17
    for sweep in range(1, PASSES + 1):
        for j in range(1, 16):
            if not contract(box, signs, j):
                return sweep, j
    raise ArithmeticError(f"Unresolved odd signs {''.join(odd)}")


def nine_letters():
    rejected = Counter()
    for odd in product("-+", repeat=8):
        sweep, j = first_contradiction(odd)
        rejected[sweep] += 1
    print(f"Even signs {WORD}, rho=1, every u[j] in [7/5, 8/5]")
    print("sweep   rejected   remaining")
    remaining = 2**8
    for sweep in range(1, PASSES + 1):
        remaining -= rejected[sweep]
        if rejected[sweep] or sweep in (1, 2, 3, 4, 8, 16, 32):
            print(f"{sweep:5d} {rejected[sweep]:10d} {remaining:11d}")
    if remaining != 0:
        raise ArithmeticError("Incomplete certificate")
    print("All 256 odd sign assignments excluded by integer bounds.")


def bisect_and_exclude(box, signs, depth, nodes, rejected):
    """Propagate for at most 32 sweeps per box, then bisect if necessary."""
    nodes[depth] += 1
    for _ in range(PASSES):
        previous = box.copy()
        for j in range(1, len(signs) - 1):
            if not contract(box, signs, j):
                rejected[depth] += 1
                return
        if box == previous:
            break
    if depth >= 3:
        raise ArithmeticError(f"Unresolved box for {''.join(signs)}: {box}")

    # Widest magnitude interval among positions 3,...,21. Break ties by
    # smallest index. The two closed children cover the whole real interval.
    i = max(range(3, 22), key=lambda j: box[j][1] - box[j][0])
    lo, hi = box[i]
    mid = (lo + hi) // 2
    for interval in ((lo, mid), (mid, hi)):
        child = box.copy()
        child[i] = interval
        bisect_and_exclude(child, signs, depth + 1, nodes, rejected)


def is_prime(n):
    return n >= 2 and all(n % d != 0 for d in range(2, isqrt(n) + 1))


def thirteen_letters():
    primes = [n for n in range(2003, 2028) if is_prime(n)]
    word = "".join("-" if n in primes else "+" for n in range(2003, 2028, 2))
    if word != PRIME_WORD:
        raise ArithmeticError("Prime word mismatch")
    print(f"Even signs {word}, primes {primes}")
    nodes, rejected = Counter(), Counter()
    for odd in product("-+", repeat=12):
        signs = [""] * 25
        signs[::2], signs[1::2] = PRIME_WORD, odd
        bisect_and_exclude([(0, 8 * D)] * 25, signs, 0, nodes, rejected)
    print("depth     boxes   rejected   split")
    pending = 2**12
    for depth in sorted(nodes):
        if nodes[depth] != pending:
            raise ArithmeticError("Incomplete subdivision")
        split = nodes[depth] - rejected[depth]
        print(f"{depth:5d} {nodes[depth]:9d} {rejected[depth]:10d} {split:7d}")
        pending = 2 * split
    if pending:
        raise ArithmeticError("Unresolved boxes")
    print("All 4096 odd sign assignments excluded by integer bounds.")


if __name__ == "__main__":
    nine_letters()
    thirteen_letters()
