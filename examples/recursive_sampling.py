"""Exact finite checks for the two independent tree randomizations in §12.428.

Use a toy mean-zero step function on 16 quantile bins. Integrate out its
last output bit. Enumerate every swap in both depth-three trees. This does
not sample the actual asymptotic phase densities or the full spectrum.
"""
from fractions import Fraction as Q
from itertools import product


def trees(n):
    """All permutations built by swapping dyadic children of n leaves."""
    if n == 1:
        return [(0,)]
    half = n // 2
    parts = trees(half)
    return [x + y for left, right in product(parts, repeat=2)
            for x, y in [(left, tuple(t+half for t in right)),
                         (tuple(t+half for t in left), right)]]


def check():
    # Value of g on two halves of each output stratum.
    values = (1, 1, -1, 1, 1, 1, -1, -1, 1, -1, 1, -1, -1, -1, -1, 1)
    n = 8
    assert sum(values) == 0 and len(values) == 2*n
    means = [(x+y)//2 for x, y in zip(values[::2], values[1::2])]
    permutations = trees(n)
    assert len(set(permutations)) == len(permutations) == 128
    reverse = [int(f'{t:03b}'[::-1], 2) for t in range(n)]
    cov = [[0]*n for _ in range(n)]
    for pi, sigma in product(permutations, repeat=2):
        # Low input bits determine successive high output bits.
        row = [means[sigma[reverse[t]]] for t in pi]
        for i, j in product(range(n), repeat=2):
            # All remaining suffixes are independent conditional on the two trees.
            cov[i][j] += 1 if i == j else row[i] * row[j]
    denom = len(permutations)**2
    basis = [(n, [1]*n)]
    for length in (2, 4, 8):
        for start in range(0, n, length):
            h = [0]*n
            h[start:start+length] = [1]*(length//2) + [-1]*(length//2)
            basis.append((length, h))
    levels = {}
    for i, (length, x) in enumerate(basis):
        for j, (_, y) in enumerate(basis):
            v = sum(x[a]*cov[a][b]*y[b] for a, b in product(range(n), repeat=2))
            if i != j:
                assert v == 0
                continue
            variance = Q(v, denom*length)
            width = len(values)//length
            projected = sum(sum(values[t:t+width])**2 for t in range(0,len(values),width))
            tail = 1-Q(projected, length*width**2)
            assert tail <= variance <= 2
            key = str(length) if i else 'constant'
            assert levels.setdefault(key, (variance, tail)) == (variance, tail)
    assert sum(Q(cov[i][i],denom) for i in range(n)) == n
    print(denom, 'tree pairs,', n*(n-1), 'zero off-diagonal Haar moments')
    for key, (variance, tail) in levels.items():
        print('level', key, 'variance', variance, 'conditional lower bound', tail)


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Do not use -O for exact checks.')
    check()
