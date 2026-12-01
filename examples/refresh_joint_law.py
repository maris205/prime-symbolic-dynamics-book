"""Joint counts for the two consecutive refreshes in Chapter 7, Section 7.10.

Run with Python 3.8+ from any directory. A single integer start determines
both stages. Each cache stores one complete intermediate wheel.
"""
from collections import Counter
from itertools import product
from math import gcd

from refresh_frequency import record


def stage_results(old_modulus, q, r):
    width = 6 * r + 3
    results = [None] * (old_modulus * q)
    good_phases = 0
    for phase in range(old_modulus):
        old = [j for j in range(width) if gcd(phase + j, old_modulus) == 1]
        good = len(old) >= 5 and old[4] < 2 * q
        good_phases += good
        labels = {j % q for j in old[:4]} if good else set(range(4))
        assert len(labels) == 4
        stored = record(old, q)
        for n in range(phase, len(results), old_modulus):
            hole = -n % q
            middle = [j for j in old if j % q != hole]
            carry = {j for j in stored if j % q != hole}
            missing = record(middle, r) - carry
            forecast = int(hole in labels)
            if good:
                assert missing == ({old[4]} if forecast else set())
            results[n] = (forecast, len(missing))
    print(f"{q} -> {r}, H={width}, good old phases={good_phases}/{old_modulus}")
    return results


def main():
    first = stage_results(210, 11, 13)
    second = stage_results(2310, 13, 17)
    proxy = Counter()
    actual_positive = Counter()
    for n, (y2, d2) in enumerate(second):
        y1, d1 = first[n % len(first)]
        proxy[y1, y2] += 1
        actual_positive[int(d1 > 0), int(d2 > 0)] += 1
    print("hit11 hit13   proxy   actual_positive")
    for i, j in product(range(2), repeat=2):
        expected = 210 * (4 if i else 7) * (4 if j else 9)
        assert proxy[i, j] == expected
        print(f"{i:5} {j:5} {proxy[i, j]:7} {actual_positive[i, j]:17}")
    assert sum(actual_positive.values()) == 30030


if __name__ == "__main__":
    main()
