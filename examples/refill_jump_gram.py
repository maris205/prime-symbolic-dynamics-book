"""Check the two labeled Gram diagonals of the refill jump matrix."""
from math import gcd, isqrt, prod

from natural_square_refill import primes_through
from square_refill_decode import count_trace


def jump_matrix(q, r, wheel, center):
    matrix = []
    for k in range(1, q):
        counts = count_trace(q, r, wheel, k, center=center)
        matrix.append([after - before for before, after in zip(counts, counts[1:])])
    return matrix


def dot(left, right):
    return sum(a * b for a, b in zip(left, right))


def gram(rows):
    return [[dot(a, b) for b in rows] for a in rows]


def recover(q, row_norms, column_norms):
    right = [offset for offset, mass in enumerate(column_norms, 1) if mass]
    d = len(right)
    if d == 0:
        raise ValueError("both sides of the marker must be nonempty")
    m = max(k for k, mass in enumerate(row_norms, 1) if mass) - d + 1
    # Coefficients and row norms beyond the last nonzero entry are zero.
    squared_weights = [0] * (m + d + 1)
    norms = [0] + row_norms + [0]
    first_index = 0 if d >= 2 else 1
    for j in range(m, first_index - 1, -1):
        k = j + d - 1
        squared_weights[j] = norms[k] + squared_weights[j + d] - norms[k + 1]
    weights = [isqrt(value) for value in squared_weights[:m + 1]]
    assert all(weight * weight == value for weight, value in
               zip(weights, squared_weights[:m + 1]))
    if d == 1:
        weights[0] = q - sum(weights)
    assert sum(weights) == q
    left = []
    cursor = -1
    for weight in weights[:-1]:
        cursor -= weight
        left.append(cursor)
    return left, right


def observation(q, r, wheel, center):
    matrix = jump_matrix(q, r, wheel, center)
    column_norms = [dot(col, col) for col in zip(*matrix)]
    row_norms = [dot(row, row) for row in matrix]
    left, right = recover(q, row_norms, column_norms)
    assert left == [off for off in range(-1, -q - 1, -1)
                    if gcd(center + off, wheel) == 1]
    assert right == [off for off in range(1, q) if gcd(center + off, wheel) == 1]
    print(f"q={q} w={center}: left={left}, right={right}")
    return matrix, column_norms


if __name__ == "__main__":
    first, columns_143 = observation(11, 13, 210, 143)
    second, columns_341 = observation(11, 13, 210, 341)
    third, _ = observation(11, 13, 210, 671)
    assert gram(second) == gram(third)
    assert gram(second) != gram(first) and columns_143 == columns_341
    assert gram(second)[:3] == [
        [45, 30, 6] + [0] * 7,
        [30, 40, 12] + [0] * 7,
        [6, 12, 4] + [0] * 7,
    ]
    for q in (5, 7, 11, 13, 17, 23, 31, 47, 101):
        primes = primes_through(2 * q)
        r = primes[primes.index(q) + 1]
        wheel = prod(p for p in primes if p < q)
        observation(q, r, wheel, q * q)
    print("Both collisions and inversion on nine prime-square windows verified.")
