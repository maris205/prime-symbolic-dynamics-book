"""Recover the missing lags from one additional spectral statistic."""
from math import isqrt, prod

from natural_square_refill import primes_through
from refill_column_gram import active_gram, left_from_groups, lift_groups, old_offsets
from refill_jump_gram import gram, jump_matrix


def second_moment(symmetric):
    return sum(entry * entry for row in symmetric for entry in row)


def shifted_moment(matrix, support):
    columns = list(zip(*matrix))
    last = columns[support[-1] - 1]
    assert last[-1] == 0
    shifted = (0,) + last[:-1]
    active_columns = [columns[s - 1] for s in support]
    return second_moment(gram(active_columns + [shifted]))


def from_new_correlations(q, support, known, next_lag):
    residual = q * q - known[0] - 2 * (sum(known[1:]) + next_lag)
    assert residual >= 0 and residual % 2 == 0
    correlations = known + [next_lag, residual // 2]
    while correlations[-1] == 0:
        correlations.pop()
    return left_from_groups(lift_groups(q, correlations)), support


def recover_from_moment(q, support, active, moment):
    """Recover when d >= 2 and the left count is known to be at most d+1."""
    assert len(support) >= 2
    known = [active[1][1]] + active[0][1:]
    contribution = second_moment(active) + known[0] ** 2
    contribution += 2 * sum(c ** 2 for c in known[1:])
    difference = moment - contribution
    assert difference >= 0 and difference % 2 == 0
    lag = isqrt(difference // 2)
    assert lag * lag == difference // 2
    return from_new_correlations(q, support, known, lag)


def recover_from_rank_projection(q, support, active, value):
    """The extra eigenvalue is the squared norm of row 2d; zero if m <= d."""
    last_group = isqrt(value)
    assert last_group * last_group == value
    if len(support) == 1:
        group1_square = active[0][0] - value
        group1 = isqrt(group1_square)
        assert group1 * group1 == group1_square
        groups = [q - group1 - last_group, group1]
        if last_group:
            groups.append(last_group)
        return left_from_groups(groups), support

    known = [active[1][1]] + active[0][1:]
    first_group_square = known[0] - active[0][0]
    first_group = isqrt(first_group_square)
    assert first_group * first_group == first_group_square
    residual = q * q - known[0] - 2 * sum(known[1:])
    next_lag = residual // 2 - first_group * last_group
    return from_new_correlations(q, support, known, next_lag)


def check(q, r, wheel, center):
    matrix = jump_matrix(q, r, wheel, center)
    _, support, active = active_gram(matrix)
    expected = old_offsets(center, wheel, q)
    m, d = map(len, expected)
    assert 1 <= m <= d + 1 and support == expected[1]
    row_index = 2 * d - 1
    projected = sum(entry * entry for entry in matrix[row_index]) if row_index < len(matrix) else 0
    groups = [a - b for a, b in zip([-1] + expected[0], expected[0] + [-q - 1])]
    assert projected == (groups[-1] ** 2 if m == d + 1 else 0)
    assert recover_from_rank_projection(q, support, active, projected) == expected
    moment = None
    if d >= 2:
        moment = shifted_moment(matrix, support)
        assert recover_from_moment(q, support, active, moment) == expected
    return active, projected, moment


if __name__ == "__main__":
    first = check(23, 29, 9699690, 4342147)
    second = check(23, 29, 9699690, 4357097)
    assert first[0] == second[0] == [[140, 82], [82, 165]]
    assert first[1:] == (100, 105946) and second[1:] == (36, 110746)
    print(f"q=23 pair: (rank projection, bordered moment) = {first[1:]}, {second[1:]}")
    for q in (7, 13, 31, 101):
        primes = primes_through(2 * q)
        i = primes.index(q)
        _, projected, moment = check(q, primes[i + 1], prod(primes[:i]), q * q)
        print(f"q={q} square: rank projection={projected}, bordered moment={moment}")
