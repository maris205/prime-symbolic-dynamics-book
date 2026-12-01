"""Check the path decomposition and enumerate small two-column Gram fibres."""
from collections import defaultdict
from math import gcd, isqrt, prod

from natural_square_refill import primes_through
from refill_bit_budget import groups
from refill_column_gram import active_gram, correlation, old_offsets
from refill_jump_gram import jump_matrix


def verify_partition(values, pairs, singles):
    free = {i for pair in pairs for i in pair} | set(singles)
    edges = list(zip(range(len(values) - 1), range(1, len(values))))
    assert len(free) == 2 * len(pairs) + len(singles) and 0 not in free
    assert all((i, j) in pairs for i, j in edges if i in free and j in free)

    linear = 0
    energy = 0
    first_lag = 0
    for i, j in pairs:
        assert j == i + 1 and i > 0
        x, y = values[i], values[j]
        l = values[i - 1]
        r = values[j + 1] if j + 1 < len(values) else 0
        u, v = x + y, x - y
        linear += u
        energy += u * u + v * v
        first_lag += u * u - v * v + 2 * (l + r) * u + 2 * (l - r) * v
    for i in singles:
        z = values[i]
        l = values[i - 1]
        r = values[i + 1] if i + 1 < len(values) else 0
        linear += z
        energy += 2 * z * z
        first_lag += 4 * (l + r) * z

    assert linear + sum(values[i] for i in range(1, len(values)) if i not in free) == sum(values[1:])
    assert energy + 2 * sum(values[i] ** 2 for i in range(1, len(values)) if i not in free) == (
        2 * sum(n * n for n in values[1:]))
    assert first_lag + 4 * sum(values[i] * values[j] for i, j in edges
                               if i not in free and j not in free) == 4 * correlation(values, 1)


def four_group_candidates(n0, linear, energy, first_lag):
    result = set()
    for u in range(4, linear - 3, 2):
        v = linear - u
        product = first_lag - u * v
        if product == 0:
            continue
        magnitude = abs(product)
        for small in range(1, isqrt(magnitude) + 1):
            if magnitude % small:
                continue
            for x1 in {small, magnitude // small}:
                x4 = n0 - product // x1
                candidate = (x1, v - x4, u - x1, x4)
                if all(x > 0 and x % 2 == 0 for x in candidate):
                    if sum(x * x for x in candidate) == energy:
                        result.add(candidate)
    return result


def verify_wheel(q, r, m):
    wheel = prod(p for p in primes_through(q) if p < q)
    fibres = defaultdict(dict)
    for phase in range(wheel):
        if gcd(phase, wheel) != 1:
            continue
        center = q * phase
        left, right = old_offsets(center, wheel, q)
        if len(left) == m and len(right) == 2:
            weights = groups(q, left)
            key = (tuple(right), weights[0], correlation(weights, 0), correlation(weights, 1))
            fibres[key].setdefault(tuple(left), center)

    if m == 4:
        for (_, n0, c0, c1), fibre in fibres.items():
            candidates = four_group_candidates(n0, q - n0, c0 - n0 ** 2, c1)
            assert all(tuple(groups(q, list(left))[1:]) in candidates for left in fibre)
    key, largest = max(fibres.items(), key=lambda pair: len(pair[1]))
    (right, n0, c0, c1) = key
    for center in largest.values():
        _, support, active = active_gram(jump_matrix(q, r, wheel, center))
        assert support == list(right) and active == [[c0 - n0 ** 2, c1], [c1, c0]]
    print(f"q={q} t={m - 1}: maximum over full wheel={len(largest)}, "
          f"bits={(len(largest) - 1).bit_length()}, centers={list(largest.values())}")


if __name__ == "__main__":
    for seed in range(30):
        for m in (14, 15, 19):
            values = [1 + 2 * seed] + [2 * (1 + (j * j + seed * j) % 11) for j in range(1, m + 1)]
            if m == 14:
                verify_partition(values, [(1, 2), (4, 5), (7, 8), (10, 11), (13, 14)], [])
            else:
                verify_partition(values, [(1, 2), (4, 5), (7, 8), (10, 11)], [13, 15])
    print("Verified both path decompositions on 90 integer vectors.")
    verify_wheel(17, 19, 4)
    verify_wheel(19, 23, 5)
