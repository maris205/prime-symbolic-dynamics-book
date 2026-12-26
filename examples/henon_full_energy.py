"""§12.145. Exact prefix variances for the paired-bit mask, g=0, nu=1.

All heights are integers. The mask uses H3=1, H5=2. Only final decimal
formatting is approximate. The same input prefix drives every block.
"""
from fractions import Fraction

import numpy as np

from henon_fold import cutoff, read_rank
from henon_full import tri
from henon_full_pairs import direction, wheel_table


def block(m, stop):
    """Count for each height X < stop and each m-bit input word."""
    M = 1 << m
    seeds = np.arange(M, dtype=np.int64)
    events = np.zeros((stop, M), dtype=np.int64)
    target_sum = np.zeros(stop, dtype=np.int64)
    target_sign = np.zeros(stop, dtype=np.int64)
    table = wheel_table(m)
    for r in range(M):
        n = M+r
        # No row n can contribute below 2n, since m_n lies in (2n-1, 2n).
        k = np.fromiter((cutoff(M, n, x) for x in range(2*n, stop)),
                        dtype=np.int64, count=stop-2*n)
        target_sum[2*n:] += k
        if m:
            q, h = divmod(k, M)
            sign = (-1)**(r+table[0, r >> 1, 0])
            target_sign[2*n:] += sign*(1-2*(q % 2))*np.minimum(h, M-h)
        # The paired mask is independent of the angle prefix a.
        rank = np.zeros(M, dtype=np.int64)
        prev = 0
        for ell in range(1, m+1):
            b = (seeds >> (m-ell)) & 1
            d = direction(m, ell, r >> ell) ^ b ^ ((rank & 1) & prev)
            rank = 2*rank+(((r >> (ell-1)) & 1) ^ d)
            prev = b
        assert rank[r] == tri(m, r, r, table)
        inv = np.argsort(rank)
        assert np.array_equal(rank[inv], seeds)
        # The j-th extra event sweeps ranks alternately up and down.
        j = np.arange(k[-1])
        whole, pos = divmod(j, M)
        word = inv[np.where(whole % 2, M-1-pos, pos)]
        height = 2*n+np.searchsorted(k, j, side="right")
        np.add.at(events, (height, word), 1)
        assert np.count_nonzero(word == r) == read_rank(M, int(k[-1]), int(rank[r]))
    np.cumsum(events, axis=0, out=events)
    assert np.array_equal(events.sum(axis=1), target_sum)
    if m:
        assert np.array_equal(events[:, :M//2].sum(axis=1)
                              - events[:, M//2:].sum(axis=1), target_sign)
    return events


def all_counts(T):
    """Use one table of T/2 seeds for every integer height below 2T."""
    assert 4 <= T <= 2048 and T & (T-1) == 0
    Y = np.zeros((2*T, T//2), dtype=np.int64)
    for m in range(T.bit_length()-1):
        M = 1 << m
        Y.reshape(2*T, M, -1)[:] += block(m, 2*T)[:, :, None]
    return Y


def layers(Y, T):
    """Variance contributions, averaged on [T, 2T), in exact rational form."""
    window = Y[T:2*T]
    N = window.shape[1]
    # A row fluctuates by at most one as U changes. Centering first keeps
    # both integer second moments and all scaled layer energies in int64.
    A = window-window[:, :1]
    assert np.max(abs(A)) < T and T**3*N**2 < 2**63
    total = N*(A*A).sum(axis=1)-A.sum(axis=1)**2
    energies = []
    while A.shape[1] > 1:
        left, right = A[:, ::2], A[:, 1::2]
        # At depth j, a parent contains 2*N/2^j words. The conditional
        # mean jump has magnitude |left-right| divided by that size.
        energies.append((A.shape[1]//2)*((left-right)**2).sum(axis=1))
        A = left+right
    assert np.array_equal(sum(energies), total)
    result = [Fraction(int(e.sum()), T*N*N) for e in reversed(energies)]
    assert not any(result[T.bit_length()-2:])
    return result[:T.bit_length()-2]


if __name__ == "__main__":
    Y = all_counts(2048)
    print("T, total variance, first layer, fraction of total, largest layer")
    for j in range(6, 12):
        T = 1 << j
        row = layers(Y, T)
        v = sum(row)
        print(T, float(v), float(row[0]), float(row[0]/v), row.index(max(row))+1)
        print("exact", v, *row)
