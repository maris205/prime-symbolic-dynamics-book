"""Integer sign certificate for the u=1 pair drive, old wheel M=15.

For odd l >= 51 coprime to 15 the new test deletes one residue mod l,
including for a composite l. The eight seeds and the common limit certify
the affine interpolation in the text. Smaller eligible primes are handled
by actual periodic derivative traces. The remaining square, 49, is treated
as a single modulus by the local formula. Python 3.10+, standard library.
"""

from collections import Counter
from functools import cache
from math import gcd, isqrt

from henon_sieve_local import cuts, phases, wheel, windows
from henon_sieve_local_certificate import D, central_logs, coefficients
from henon_sieve_monodromy import variable_box, variable_trace
from henon_twin_multiplier import display, lift, raw


M, N = 15, 20
K = N+2
ERROR_NUM, ERROR_DEN = 45*30**N, 22*59**N


@cache
def gap(block):
    a, b = central_logs(block, 1)
    c, d = central_logs(block, -1)
    return a-d, b-c


def weighted_sum(counts):
    lo = hi = 0
    for block, count in counts.items():
        a, b = gap(block)
        lo += min(count*a, count*b)
        hi += max(count*a, count*b)
    return lo, hi


def positive(name, bounds, den):
    lo, hi = bounds
    assert lo <= hi and lo*ERROR_DEN > den*ERROR_NUM and 10**4*lo > den
    print(f"{name:>5}  {display(bounds, den, 18)}")
    return 10**18*lo//den


def large_moduli():
    old = wheel(M)
    bias = sum(phases(old))
    assert bias == -1
    base = Counter()
    for e, block in zip(phases(old), windows(old, K)):
        base[block] += e

    print("E_20  ", display((ERROR_NUM, ERROR_NUM), ERROR_DEN, 18))
    seeds = [a for a in range(51, 51+2*M) if gcd(a, 2*M) == 1]
    assert len(seeds) == 8 and K <= min(seeds)
    lower = []
    for a in seeds:
        delta = cuts(old, a)
        counts = coefficients(old, delta, K)
        lower.append(positive(str(a), weighted_sum(counts), 2*M*a*D))

        # Each deletion time (a*v-1)/2 moves by M*v when a increases by
        # 2M. Residues mod M and jump signs are unchanged forever. The
        # first cut increases by 2*bias, hence so does every other cut.
        shifted = cuts(old, a+2*M)
        assert shifted == [v+2*bias for v in delta]
        # Opposite residue classes have opposite centered cuts. Check
        # the identity for every word, before introducing real weights.
        opposite = 51 + (-a-51) % (2*M)
        assert opposite in seeds and (a+opposite) % (2*M) == 0
        reflected = cuts(old, opposite)
        common = (a+opposite)*bias//M
        assert all(x+y == common for x, y in zip(delta, reflected))
        opposite_counts = coefficients(old, reflected, K)
        total = Counter(counts)
        total.update(opposite_counts)
        assert total == Counter({block: common*v for block, v in base.items()})

        expected = Counter(counts)
        for block, count in base.items():
            expected[block] += 2*bias*count
        assert Counter(coefficients(old, shifted, K)) == expected

    # For l=a+2Mt the weighted numerator grows by 2*t*bias times the
    # old numerator. Divide by 2Ml to get the convex weights a/l, 1-a/l.
    limit = {block: bias*count for block, count in base.items()}
    lower.append(positive("limit", weighted_sum(limit), 2*M*M*D))
    tail = -((-10**18*ERROR_NUM)//ERROR_DEN)
    floor = min(lower) - tail
    assert 0 < floor < 10**18
    print(f"True gap for every eligible l >= 51 is at least 0.{floor:018d}")


def square_49():
    # Testing divisibility by 49 removes fewer sites than sieving by 7.
    old = wheel(M)
    lo, hi = weighted_sum(coefficients(old, cuts(old, 49), K))
    den = 2*M*49*D
    tail = -((-den*ERROR_NUM)//ERROR_DEN)
    assert lo <= hi and hi+tail < 0
    print("49 local", display((lo, hi), den, 18))
    print("49 true ", display((lo-tail, hi+tail), den, 18))


def absolute_trace(bits, params, phase):
    groups, closed = lift(bits, "II", phase)
    assert closed
    box = variable_box(raw(groups), params)
    (lo, hi), den = variable_trace(box, params)
    if hi < 0:
        lo, hi = -hi, -lo
    assert 2*den < lo <= hi
    return lo, hi


def small_primes():
    negative = []
    composites = []
    print("p   |tr_0| / |tr_1|          sign of log L_0 - log L_1")
    for p in range(3, 51, 2):
        if gcd(M, p) != 1:
            continue
        if any(p % q == 0 for q in range(3, isqrt(p)+1, 2)):
            composites.append(p)
            continue
        bits = wheel(M*p)
        params = [a for j, b in enumerate(bits) for a in (60-b*bits[j-1], 60)]
        word = "".join(map(str, bits))
        a, b = absolute_trace(word, params, 0)
        c, d = absolute_trace(word, params, 1)
        # Both traces have the same denominator. On |tr|>2 the expanding
        # multiplier of a determinant-one return increases with |tr|.
        assert a > d or b < c
        if b < c:
            negative.append(p)
        scale = 10**9
        ratio = (a*scale//d, -((-b*scale)//c))
        print(f"{p:2}  {display(ratio, scale, 9)}  {'+' if a > d else '-'}")
    assert negative == [19, 23] and composites == [49]


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O to enable all checks.")
    large_moduli()
    square_49()
    small_primes()
