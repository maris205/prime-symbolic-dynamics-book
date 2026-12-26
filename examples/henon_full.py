"""§11.30. Finite tests for two controllers and the natural sieve."""
import numpy as np
from henon_anticorrelation import primes_after
from henon_fold import read_rank
from henon_align_origin import counts


def rev(r, m):
    return int(format(int(r), f"0{m}b")[::-1], 2)


def folded(m, S, r):
    M = 1 << m
    t = (S+2*rev(r, m)) % (2*M)
    return min(t, 2*M-1-t)


def tri(m, U, r, mask=None):
    a = prev = 0
    for j in range(m):
        b = (U >> (m-1-j)) & 1
        shift = mask[j, r >> (j+1), a] if mask is not None else 0
        y = ((r >> j) & 1) ^ shift ^ b ^ ((a & 1) & prev)
        a, prev = 2*a+y, b
    return a


def decode(m, a, r, mask=None):
    out = prev = 0
    for j in range(m):
        z = a >> (m-1-j)
        shift = mask[j, r >> (j+1), z >> 1] if mask is not None else 0
        b = (z & 1) ^ ((r >> j) & 1) ^ shift ^ (((z >> 1) & 1) & prev)
        out, prev = 2*out+b, b
    return out


def middle_mask(m):
    k = m//2
    return {(j, p, a): ((p >> (k-1)) & 1 if j < k else 0)
            for j in range(m) for p in range(1 << (m-1-j)) for a in range(1 << j)}


def check(m):
    M = 1 << m
    circle = np.array([[folded(m, s, r) for r in range(M)] for s in range(2*M)])
    assert np.all(circle[:, ::2]+circle[:, 1::2] == M-1)
    assert np.all(np.sort(circle, axis=0) == np.repeat(np.arange(M), 2)[:, None])
    mask = {(j, p, a): ((3*p+5*a+j+7) % 11 < 5)
            for j in range(m) for p in range(M >> (j+1)) for a in range(1 << j)}
    for table in (None, mask, middle_mask(m)):
        angles = np.array([[tri(m, u, r, table) for r in range(M)] for u in range(M)])
        assert np.all(np.sort(angles, axis=0) == np.arange(M)[:, None])
        for u in range(M):
            assert all(decode(m, int(a), r, table) == u for r, a in enumerate(angles[u]))
        for d in (1 << j for j in range(1, m+1)):
            for A in (angles, circle):
                cells = (A//(M//d)).reshape(-1, d)
                assert np.all(np.sort(cells, axis=1) == np.arange(d))
            assert np.all(angles//(M//d) == np.repeat(angles[::M//d]//(M//d), M//d, axis=0))
    if m == 3:
        print("M=8 raw zero-mask table")
        print([[tri(m, u, r) for r in range(M)] for u in range(M)])
    print("verified all ranks, permutations, streams and three masks for M =", M)


def conditional(m=5):
    M = 1 << m
    max_choices = []
    for j in range(1, m+1):
        D = 1 << j
        byrow = np.array([[folded(m, s, r)//(M//D) for s in range(2*M)]
                          for r in range(M)])
        largest = 0
        for row in byrow:
            for a in range(D):
                possible = byrow[:, row == a]
                largest = max(largest, max(len(set(x)) for x in possible))
        assert largest <= (2 if D == M else 4)
        max_choices.append(largest)
    print("circle maximum choices by depth", max_choices)


def natural(max_m=1024, bound=2300):
    """The circle reads one packet ahead, including at the largest block."""
    last = U = 0
    words = [0]
    totals = [counts(1, [0], bound) for _ in range(2)]
    raw = []
    for m in range(1, max_m.bit_length()+1):
        M = 1 << m
        pp = primes_after(max(8*M+1, M**4, last), m*M)
        last = pp[-1]
        p = sum(((p*r-1)//2) & 1 for p, r in zip(pp[::2], pp[1::2], strict=True)) % 2
        raw.append(str(p))
        U = (U << 1) | ((U & 1) ^ p)
        words.append(U)
    print("packet parities", ''.join(raw), "seed", format(U, f"0{len(raw)}b"))
    for m in range(1, max_m.bit_length()):
        M = 1 << m
        for i, func in enumerate((tri, folded)):
            order = [func(m, words[m+i], r) for r in range(M)]
            assert sorted(order) == list(range(M))
            totals[i] += counts(M, order, bound)
    delta = totals[0]-totals[1]
    diff = np.flatnonzero(delta)
    print("natural differences", len(diff), "first", diff[0], "range", delta.min(), delta.max())
    for X in sorted({int(diff[0]), 156, 512, 1024, 1500, 2048, bound}):
        print("X, triangle, circle", X, *(t[X] for t in totals))


def angular_check(m=5):
    """Compare every possible partial counting table with both analytic weights."""
    M = 1 << m
    omega = np.exp(-2j*np.pi*(np.arange(2*M)+.5)/(2*M))*np.sinc(1/(2*M))
    sigma = np.repeat([1, -1], M//2)
    mask = middle_mask(m)
    for r in range(M):
        phases = np.array([folded(m, s, r) for s in range(2*M)])
        ranks = np.array([tri(m, u, r) for u in range(M)])
        mid = np.array([tri(m, u, r, mask) for u in range(M)])
        for k in range(2*M+1):
            q, h = divmod(k, M)
            first = sigma @ np.array([read_rank(M, k, v) for v in ranks])
            assert first == (-1)**(r+q)*min(h, M-h)
            third = sigma @ np.array([read_rank(M, k, v) for v in mid])
            assert third == first*(-1)**(mask[0, r >> 1, 0])
            second = omega @ np.array([read_rank(M, k, v) for v in phases])/(2*M)
            target = np.exp(2j*np.pi*rev(r, m)/M)*np.sin(np.pi*k/M)/np.pi
            assert abs(second-target) < 2e-14


if __name__ == "__main__":
    for depth in range(1, 9):
        check(depth)
    conditional()
    angular_check()
    natural()
