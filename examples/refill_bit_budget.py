"""Find an entire Gram fibre on a small wheel and decode it by comparisons."""
from collections import defaultdict
from math import gcd, isqrt, prod

from natural_square_refill import primes_through
from refill_column_gram import active_gram, old_offsets
from refill_jump_gram import jump_matrix
from refill_weighted_spectrum import weighted_eigenvalue


def groups(q, left):
    edges = [-1] + left + [-q - 1]
    return [a - b for a, b in zip(edges, edges[1:])]


def single_column_fibres(q, wheel, m):
    """Enumerate one full q# period, storing each distinct left offset word."""
    fibres = defaultdict(dict)
    for phase in range(wheel):
        if gcd(phase, wheel) != 1:
            continue
        center = q * phase
        left, right = old_offsets(center, wheel, q)
        if len(left) != m or len(right) != 1:
            continue
        group_weights = groups(q, left)
        signature = (right[0], sum(n ** 2 for n in group_weights[1:]))
        fibres[signature].setdefault(tuple(left), center)
    return fibres


def search_by_threshold(sorted_readings, compare):
    lo, hi = 0, len(sorted_readings)
    used = 0
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if compare(sorted_readings[mid][0]):
            lo = mid
        else:
            hi = mid
        used += 1
    return sorted_readings[lo][1], used


if __name__ == "__main__":
    q, r, m = 17, 19, 4
    wheel = prod(p for p in primes_through(q) if p < q)
    fibre = single_column_fibres(q, wheel, m)[(14, 60)]
    assert len(fibre) == 4
    predictions = []
    measured = {}
    for left, center in fibre.items():
        weights = groups(q, list(left))
        expected = sum(n * (q + 1) ** i for i, n in enumerate(weights[2:]))
        predictions.append((expected, left))
        matrix = jump_matrix(q, r, wheel, center)
        _, support, actual_gram = active_gram(matrix)
        assert support == [14] and actual_gram == [[60]]
        eig = weighted_eigenvalue(q, matrix, support, m)
        measured[left] = eig
        assert isqrt(eig) == expected and expected ** 2 == eig
    predictions.sort()
    assert len({reading for reading, _ in predictions}) == len(fibre)
    for expected, left in predictions:
        result, bits = search_by_threshold(predictions,
                                           lambda threshold: measured[left] >= threshold ** 2)
        assert result == left and bits == 2
        print(f"center={fibre[left]} weighted root={expected} left={left} bits={bits}")
    print("Exact two-bit decoding for the entire four-element Gram fibre.")
