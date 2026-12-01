"""Invert complete refill autocorrelations and verify a truncated collision."""
from math import gcd, isqrt, prod

from natural_square_refill import primes_through
from refill_jump_gram import gram, jump_matrix


def correlation(weights, lag):
    return sum(a * b for a, b in zip(weights, weights[lag:]))


def lift_groups(q, correlations):
    """Recover odd N0 and even N1,...,Nm from the integer autocorrelations."""
    residues = [1] + [0] * (len(correlations) - 1)
    modulus = 2
    while modulus <= q:
        correction = [0]
        for lag in range(1, len(correlations)):
            residual = correlations[lag] - correlation(residues, lag)
            assert residual % modulus == 0
            correction.append((residual // modulus) % 2)
        total_residual = q - sum(residues)
        assert total_residual % modulus == 0
        correction[0] = (total_residual // modulus - sum(correction)) % 2
        residues = [a + modulus * bit for a, bit in zip(residues, correction)]
        modulus *= 2
    assert all(correlation(residues, i) == target for i, target in enumerate(correlations))
    assert sum(residues) == q
    return residues


def active_gram(matrix):
    columns = list(zip(*matrix))
    support = [offset for offset, col in enumerate(columns, 1) if any(col)]
    full = gram(columns)
    active = [[full[a - 1][b - 1] for b in support] for a in support]
    return full, support, active


def recover(q, support, active, *, left_bound=None):
    """Use column labels and the active Gram. An optional bound fills one lag."""
    d = len(support)
    if d == 0:
        return None
    if d == 1:
        if left_bound != 1:
            return None
        last_weight = isqrt(active[0][0])
        assert last_weight * last_weight == active[0][0]
        return [last_weight - q - 1], support
    autocorrelations = [active[1][1]] + active[0][1:]
    twice_tail = q * q - autocorrelations[0] - 2 * sum(autocorrelations[1:])
    assert twice_tail >= 0 and twice_tail % 2 == 0
    if twice_tail:
        if left_bound is None or left_bound > d:
            return None
        autocorrelations.append(twice_tail // 2)
    while autocorrelations[-1] == 0:
        autocorrelations.pop()
    return left_from_groups(lift_groups(q, autocorrelations)), support


def left_from_groups(weights):
    left = []
    cursor = -1
    for n in weights[:-1]:
        cursor -= n
        left.append(cursor)
    return left


def old_offsets(w, wheel, q):
    return ([j for j in range(-1, -q - 1, -1) if gcd(w + j, wheel) == 1],
            [j for j in range(1, q) if gcd(w + j, wheel) == 1])


def check_square(q):
    w = q * q
    primes = primes_through(2 * q)
    index = primes.index(q)
    wheel = prod(primes[:index])
    expected = old_offsets(w, wheel, q)
    _, support, active = active_gram(jump_matrix(q, primes[index + 1], wheel, w))
    m, d = map(len, expected)
    assert support == expected[1]
    assert recover(q, support, active) == (expected if d >= max(2, m + 1) else None)
    if m == d:
        assert recover(q, support, active, left_bound=d) == expected
        if d >= 2:
            print(f"q={q}: one missing lag recovered using m <= d = {d}")
    if q == 31:
        print(f"q={q}: active Gram={active}, decoded={recover(q, support, active)}")


if __name__ == "__main__":
    q = 23
    wheel = 9699690
    centers = (4342147, 4357097)
    data = [active_gram(jump_matrix(q, 29, wheel, w)) for w in centers]
    assert data[0] == data[1]
    assert data[0][1:] == ([6, 12], [[140, 82], [82, 165]])
    results = [old_offsets(w, wheel, q) for w in centers]
    assert results == [([-6, -8, -14], [6, 12]), ([-6, -16, -18], [6, 12])]
    print(f"Identical labeled Gram at {centers}: offsets={results}")
    for q in (5, 7, 11, 13, 17, 23, 31, 47, 101):
        check_square(q)
    print("Checked the criterion on nine square windows.")
