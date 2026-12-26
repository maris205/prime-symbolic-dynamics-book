"""§12.145. Dyadic row-bit pairs and the sieve wheel at an address."""
import numpy as np
from henon_full import tri, decode


def direction(m, ell, p, H3=1, H5=2):
    """Vectorized in the horizontal address p. The vertical prefix is unused."""
    M, t = 1 << m, m//3
    left = 2*(M+(p << ell))-1
    double = ((left % 3 == H3) & (left % 5 == H5))
    if ell > t:
        return double * 1
    bit = double * 1
    for j in range(1 << (ell-1), t+1, 1 << ell):
        low = t+2*(j-1)-ell
        bit = bit ^ ((p >> low) & (p >> (low+1)) & 1)
    return bit


def wheel_table(m, H3=1, H5=2):
    return {(ell-1, p, a): direction(m, ell, p, H3, H5)
            for ell in range(1, m+1) for p in range(1 << (m-ell))
            for a in range(1 << (ell-1))}


def small():
    for m in range(1, 9):
        M = 1 << m
        table = wheel_table(m)
        ranks = np.array([[tri(m, u, r, table) for r in range(M)] for u in range(M)])
        for u in range(M):
            assert all(decode(m, int(a), r, table) == u for r, a in enumerate(ranks[u]))
        assert np.all(np.sort(ranks, axis=0) == np.arange(M)[:, None])
        assert np.all(np.sort(ranks, axis=1) == np.arange(M))
        for ell in range(1, m+1):
            d = 1 << ell
            assert np.all(np.sort((ranks//(M//d)).reshape(-1, d), axis=1) == np.arange(d))
    print("triangular pair tables verified through M = 256")


def compare(m):
    """Peak over the M discrete Fourier frequencies, first-layer mask signs."""
    M = 1 << m
    r = np.arange(M, dtype=np.int64)
    code = direction(m, 1, r >> 1)
    double = ((2*(M+2*(r >> 1))-1) % 15 == 7)
    bare = code ^ double
    middle = (r >> (m//2)) & 1

    def peak(a):
        z = abs(np.fft.rfft(1-2*a))/M
        return float(z.max())
    bound = 2.**(-((m//3+1)//2)/2)
    assert peak(bare) <= bound+1e-12
    return peak(middle), peak(code), peak(bare), bound


if __name__ == "__main__":
    small()
    print("log2(M), middle, sieve+pairs, pairs, full-block pair bound")
    for depth in (6, 9, 12, 15, 18, 21):
        print(depth, *compare(depth))
