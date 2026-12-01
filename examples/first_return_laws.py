"""Exact finite checks for Part II, section 6.8. Python standard library."""

from collections import Counter
from fractions import Fraction
from itertools import combinations
from math import comb, gcd, isqrt, prod


def primes_to(limit):
    flags = bytearray(b"\1") * (limit + 1)
    flags[:2] = b"\0\0"
    for p in range(2, isqrt(limit) + 1):
        if flags[p]:
            flags[p * p::p] = b"\0" * ((limit - p * p) // p + 1)
    return [p for p in range(2, limit + 1) if flags[p]]


def relative_coefficients(h):
    primes = primes_to(h)
    leading = prod(Fraction(p - 1, p - 2) for p in primes if p > 2 and h % p == 0)
    correction = Fraction()
    for j in range(2, h, 2):
        weight = Fraction(3 - len({0, j % 3, h % 3}))
        for p in primes:
            if p >= 5:
                weight *= Fraction(p - len({0, j % p, h % p}), p - 3)
        correction += weight
    return leading, correction / 2


def gap_six_constant(limit):
    scale = 10**16
    low = high = 6 * scale
    for p in primes_to(limit):
        if p >= 5:
            den = (p - 1) * (p - 2)
            low = low * (den - 2) // den
            high = (high * (den - 2) + den - 1) // den
    # Over all subsequent integers the factor deficits sum to 2/(limit-1).
    return Fraction(low * (limit - 3), scale * (limit - 1)), Fraction(high, scale)


def check_changing_depth(depths):
    primes = primes_to(max(depths))
    moduli = [prod(p for p in primes if p <= z) for z in depths]
    densities = [prod(Fraction(p - 1, p) for p in primes if p <= z) for z in depths]
    masses = [Fraction(1, 13 + j) for j in range(7)]
    keep = [a / s for a, s in zip(masses, densities)]
    total = {2: Fraction(), 6: Fraction()}
    for phase in range(moduli[-1]):
        hits = [keep[j] if gcd(phase + j, m) == 1 else 0 for j, m in enumerate(moduli)]
        for h in total:
            total[h] += hits[0] * hits[h] * prod(1 - x for x in hits[1:h])
    half_coefficient = 3 * prod(
        1 - Fraction(2, (p - 1) * (p - 2)) for p in primes if 5 <= p <= depths[0]
    )
    interior = Fraction()
    for j in (2, 4):
        factor = prod(1 - Fraction(1, (p - 1)**2) for p in primes if depths[0] < p <= depths[j])
        interior += factor * masses[j]
    assert total[6] / total[2] == masses[6] / masses[2] * (2 - half_coefficient * interior)


def check_conditioned_wheel():
    primes = (2, 3, 5, 7)
    wheel = prod(primes)
    phases = range(wheel)
    density = Fraction(sum(gcd(a, wheel) == 1 for a in phases), wheel)

    def local_product(offsets):
        factors = []
        for p in primes:
            occupied = len({j % p for j in offsets})
            factors.append(Fraction(p - occupied, p) / Fraction(p - 1, p)**len(offsets))
        return prod(factors)

    for h in (6, 10, 12, 18):
        endpoints = (0, h)
        endpoint_factor = local_product(endpoints)
        allowed = [a for a in phases if gcd(a, wheel) == gcd(a + h, wheel) == 1]
        assert endpoint_factor == Fraction(len(allowed), wheel) / density**2
        interior_counts = [sum(gcd(a + j, wheel) == 1 for j in range(1, h)) for a in allowed]
        for k in (1, 2, 3):
            # Use unordered subsets on both sides, dividing falling moments by k!.
            by_phases = Fraction(sum(comb(m, k) for m in interior_counts), len(allowed)) / density**k
            by_subsets = sum(local_product(endpoints + js) for js in combinations(range(1, h), k))
            assert by_subsets / endpoint_factor == by_phases


def check_driven_six():
    # Each word has hits on a single parity. Their mixture has varying marginals.
    paths = (("1010101", 2), ("1000100", 4), ("0010001", 1),
             ("0101010", 2), ("1010000", 2))
    weights = sum(weight for _, weight in paths)
    depths = (3, 3, 5, 5, 7, 7, 7)
    odd_primes = (3, 5, 7)
    moduli = [prod(p for p in odd_primes if p <= z) for z in depths]
    densities = [prod(Fraction(p - 1, p) for p in odd_primes if p <= z) for z in depths]
    masses = [Fraction(1, 30 + j) for j in range(7)]

    def joint(offsets):
        return Fraction(sum(w for word, w in paths if all(word[j] == "1" for j in offsets)), weights)

    marginals = [joint((j,)) for j in range(7)]

    def gamma(*offsets):
        return joint(offsets) / prod(marginals[j] for j in offsets)

    keep = [m / (s * a) for m, s, a in zip(masses, densities, marginals)]
    assert all(0 < r <= 1 for r in keep)
    total = {2: Fraction(), 6: Fraction()}
    for phase in range(moduli[-1]):
        for word, weight in paths:
            hits = [keep[j] if word[j] == "1" and gcd(phase + j, m) == 1 else 0
                    for j, m in enumerate(moduli)]
            for h in total:
                total[h] += weight * hits[0] * hits[h] * prod(1 - x for x in hits[1:h])
    endpoint_ratio = gamma(0, 6) / gamma(0, 2)
    assert endpoint_ratio != 1 and gamma(0, 2, 6) != gamma(0, 4, 6)
    penalty = Fraction()
    for j in (2, 4):
        added = prod(1 - Fraction(1, (p - 1)**2) for p in odd_primes if depths[0] < p <= depths[j])
        penalty += added * masses[j] * gamma(0, j, 6) / gamma(0, 2)
    # The initial depth is 3, so the truncated C_z is exactly 6.
    prediction = masses[6] / masses[2] * (2 * endpoint_ratio - Fraction(6, 4) * penalty)
    assert total[6] / total[2] == prediction


def prime_window_counts():
    primes = primes_to(5_000_030)
    prime_set = set(primes)
    for lo, hi in ((1_000_000, 2_000_000), (4_000_000, 5_000_000)):
        starts = [p for p in primes if lo <= p < hi]
        gaps = Counter(q - p for p, q in zip(primes, primes[1:]) if lo <= p < hi)
        pairs = [p for p in starts if p + 6 in prime_set]
        left = sum(p + 2 in prime_set for p in pairs)
        right = sum(p + 4 in prime_set for p in pairs)
        assert len(pairs) == gaps[6] + left + right
        print("Prime window", (lo, hi), "gap 2, pair 6, triples 026/046, gap 6:",
              gaps[2], len(pairs), left, right, gaps[6])
        if lo == 4_000_000:
            forbidden = [gaps[h] for h in (4, 12, 20, 28)]
            assert forbidden == [5679, 6433, 2258, 1348] and len(starts) == 65367
            print("Gaps 4, 12, 20, 28:", forbidden, "mass:", Fraction(sum(forbidden), len(starts)))


def eight_step_boxes():
    scale = 10**9
    limits = [[scale, -scale] for _ in range(9)]
    inward = [scale, scale]
    for i in range(625):
        u = 1_522_050_000 + 1000 * i
        radius = 5_500_000 + 22_600 * i
        lo, hi = -radius, radius
        for j in range(9):
            limits[j][0] = min(limits[j][0], lo)
            limits[j][1] = max(limits[j][1], hi)
            if j < 8:
                near = 0 if lo <= 0 <= hi else min(abs(lo), abs(hi))
                far = max(abs(lo), abs(hi))
                lo = scale - ((u + 1010) * far**2 + scale**2 - 1) // scale**2
                hi = scale - u * near**2 // scale**2
        inward = [min(inward[0], lo + radius), min(inward[1], radius - hi)]
    assert inward == [318273, 171767]
    assert limits[2][1] < 0 and all(limits[j][0] > 0 for j in (1, 3, 4, 5, 6, 7))
    return limits, inward


def exp_interval(x):
    term = total = Fraction(1)
    for j in range(1, 101):
        term = term * x / j
        total += term
    return total, total + (term * x / 101) / (1 - x / 102)


def check_drift_schedule():
    lower_log, upper_log = Fraction("15.2018"), Fraction("15.425")
    assert exp_interval(lower_log)[1] < 4_000_002
    assert exp_interval(upper_log)[0] > 5_000_032
    lo, hi = Fraction("1.54368901269"), Fraction("1.54368901270")

    def cubic(u):
        return ((u - 2) * u + 2) * u - 2

    assert cubic(lo) < 0 < cubic(hi)
    assert lo - 5 / lower_log**2 > Fraction("1.522050")
    assert hi - 5 / upper_log**2 < Fraction("1.522675")
    assert 10 / (4_000_002 * lower_log**3) < Fraction(1, 10**9)


if __name__ == "__main__":
    for h in (2, 4, 6, 10, 12, 18, 30):
        print(h, *relative_coefficients(h))
    low, high = gap_six_constant(1_000_000)
    assert Fraction("4.32960") < low < high < Fraction("4.32963")
    print("C(6) bounds (integer units of 1e-8):", low * 10**8 // 1, -(-high * 10**8 // 1))
    for depths in ((3, 3, 5, 5, 7, 7, 7), (5, 5, 5, 7, 7, 11, 11), (7,) * 7):
        check_changing_depth(depths)
    print("Changing-depth identity verified by full CRT phase enumeration.")
    check_conditioned_wheel()
    print("Conditioned factorial moments verified by full wheel and subset counts.")
    check_driven_six()
    print("Driven six-step identity verified with variable orbit marginals and sieve depth.")
    prime_window_counts()
    print("Eight-step enclosures and inward margins:", *eight_step_boxes())
    check_drift_schedule()
    print("The entire strong-drift window satisfies the certified parameter bounds.")
