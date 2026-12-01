"""Compare one exact weighted eigenvalue with several unweighted projections."""
from math import isqrt, prod

from natural_square_refill import primes_through
from refill_border_moment import second_moment
from refill_column_gram import active_gram, correlation, left_from_groups, lift_groups, old_offsets
from refill_jump_gram import gram, jump_matrix


def recover_middle(q, support, active, tail):
    """The tail contains N_(d+1),...,N_m, in that order."""
    d = len(support)
    if d == 1:
        first_square = active[0][0] - sum(n * n for n in tail)
        first = isqrt(first_square)
        assert first * first == first_square
        return [q - first - sum(tail), first] + tail

    n0_square = active[1][1] - active[0][0]
    n0 = isqrt(n0_square)
    assert n0 * n0 == n0_square
    residues = [1] + [0] * (d + len(tail))
    modulus = 2
    while modulus <= q:
        bits = [n0 // modulus % 2] + [0] * d
        bits.extend(n // modulus % 2 for n in tail)
        for lag in range(1, d):
            residual = active[0][lag] - correlation(residues, lag)
            assert residual % modulus == 0
            bits[lag] = residual // modulus % 2
        total_residual = q - sum(residues)
        assert total_residual % modulus == 0
        bits[d] = (total_residual // modulus - sum(bits)) % 2
        residues = [n + modulus * bit for n, bit in zip(residues, bits)]
        modulus *= 2
    assert residues[0] == n0 and residues[d + 1:] == tail and sum(residues) == q
    assert all(correlation(residues, lag) == active[0][lag] for lag in range(1, d))
    return residues


def weighted_eigenvalue(q, matrix, support, missing):
    d = len(support)
    base = q + 1
    # A rows are numbered from k=1. Group j appears at row j+d-1.
    linear_readout = sum(base ** offset * matrix[2 * d + offset - 1][support[-1] - 1]
                         for offset in range(missing - 1))
    return linear_readout ** 2


def unpack_tail(q, eigenvalue, missing):
    reading = isqrt(eigenvalue)
    assert reading * reading == eigenvalue
    tail = []
    for _ in range(missing - 1):
        reading, weight = divmod(reading, q + 1)
        tail.append(weight)
    assert reading == 0
    return tail


def unweighted_tail(matrix, d, m):
    squares = [0] * (m + 1)
    for group in range(m, d, -1):
        row = matrix[group + d - 2]
        squares[group] = sum(x * x for x in row) - sum(squares[group + 1:group + d])
    tail_squares = squares[d + 1:]
    tail = [isqrt(x) for x in tail_squares]
    assert all(n * n == x for n, x in zip(tail, tail_squares))
    return tail


def read_shifted_moments(matrix, support, steps):
    columns = list(zip(*matrix))
    active = [columns[offset - 1] for offset in support]
    last = active[-1]
    for shift in range(1, steps + 1):
        zeroes = (0,) * shift
        yield second_moment(gram([column + zeroes for column in active] + [zeroes + last]))


def recover_from_shifts(q, active, moments):
    d = len(active)
    correlations = [active[1][1]] + active[0][1:]
    fixed = second_moment(active) + correlations[0] ** 2
    for step, moment in enumerate(moments, 1):
        contribution = fixed + 2 * sum(c * c for c in correlations[step:step + d - 1])
        remainder = moment - contribution
        assert remainder >= 0 and remainder % 2 == 0
        lag = isqrt(remainder // 2)
        assert lag * lag == remainder // 2
        correlations.append(lag)
    final = q * q - correlations[0] - 2 * sum(correlations[1:])
    assert final >= 0 and final % 2 == 0
    return left_from_groups(lift_groups(q, correlations + [final // 2]))


def verify(q, r, wheel, center):
    matrix = jump_matrix(q, r, wheel, center)
    full_gram, support, active = active_gram(matrix)
    left, right = old_offsets(center, wheel, q)
    m, d = len(left), len(right)
    missing = m - d + 1
    assert missing >= 3 and right == support
    spectral_readout = weighted_eigenvalue(q, matrix, support, missing)
    tail = unpack_tail(q, spectral_readout, missing)
    assert tail == unweighted_tail(matrix, d, m)
    result = left_from_groups(recover_middle(q, support, active, tail))
    assert result == left
    if d >= 2:
        assert recover_from_shifts(q, active, read_shifted_moments(
            matrix, support, missing - 1)) == left
    print(f"q={q}, w={center}: m={m}, d={d}, missing={missing}, "
          f"eigenvalue={spectral_readout}, tail={tail}, left={result}")
    return full_gram, spectral_readout


if __name__ == "__main__":
    first = verify(17, 19, 30030, 57443)
    second = verify(17, 19, 30030, 75293)
    assert first[0] == second[0] and (first[1], second[1]) == (1764, 1600)
    for q in (17, 71, 137, 149):
        primes = primes_through(2 * q)
        i = primes.index(q)
        verify(q, primes[i + 1], prod(primes[:i]), q * q)
