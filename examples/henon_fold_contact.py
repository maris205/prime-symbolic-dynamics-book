"""§11.28. Integer envelope contacts for the four-copy Hénon experiment."""
from collections import Counter
from itertools import product
from math import isqrt
from henon_fold import map_xy


def cycle():
    """M^2 joint probabilities for the four entries in Example 12.332."""
    dst = {(4, 0, 3): (3, 0, 2), (4, 0, 7): (3, 0, 0), (4, 0, 5): (2, 1, 0)}

    def path(row, rank):
        req = {}
        for ell in range(1, 5):
            d = 1 << (ell-1)
            g = (ell, row//(2*d), rank*d//16)
            seed = dst.get(g, g)
            assert seed not in req
            req[seed] = (row//d ^ (rank*2*d//16) ^ int(g in dst)) & 1
        return req

    joint = []
    for i, j in product((10, 11), (6, 7)):
        a, b = path(0, i), path(4, j)
        conflict = any(a[u] != b[u] for u in a.keys() & b.keys())
        joint.append(0 if conflict else 256 >> len(a.keys() | b.keys()))
    assert joint == [4, 0, 0, 0]
    print("M=16, 256 times joint probabilities", joint)


def multiplicity(r):
    # The second angle is the first kick minus the old angle modulo r.
    # Hence all input angles yield translates of the same histogram.
    return max(Counter(map_xy(i, 0, r)[1] for i in range(r)).values())


def experiment(r):
    """Count all closed angular cells hit between the first and last rows.

    s_n=2n, nu=1, d sqrt(X)/M=2, q=4. Fold integer bins of d*f(n)
    on the period 2d. Include both adjacent bins at exact grid boundaries.
    """
    assert r >= 4 and r & (r-1) == 0
    d = 2*r*r
    M = r*d*d
    X = 4*(M//d)**2
    N = M//(8*d)
    assert N % r == 0 and d*d*X == 4*M*M
    peak = (d*X)**2

    def envelope(start, length):
        n = start+length-1
        rad = peak-4*(d*n)**2
        lo = isqrt(rad)//n
        if (lo*n)**2 == rad:
            lo -= 1
        hi = isqrt(peak-4*(d*start)**2)//start
        return lo, hi

    def touches(lo, hi, b):
        return (b-lo) % (2*d) <= hi-lo or (2*d-1-b-lo) % (2*d) <= hi-lo

    def folded(lo, hi):
        return {min(t % (2*d), 2*d-1-t % (2*d)) for t in range(lo, hi+1)}

    tile = [[map_xy(i, y, r) for y in range(r)] for i in range(r)]
    source = both = control = 0
    for base in range(0, N, r):
        target = [envelope(M+8*d*(base+j), 8*d) for j in range(r)]
        if r <= 8:
            for lo, hi in target:
                assert folded(lo, hi) == {b for b in range(d) if touches(lo, hi, b)}
        for i in range(r):
            for a in folded(*envelope(M+8*d*(base+i)+2*d, 2*d)):
                if a % 8 not in (0, 2):
                    continue
                source += 1
                y, low = divmod(a//2, r)
                j, z = tile[i][y]
                b = 2*(r*z+low)+1
                assert b % 8 in (1, 3)
                both += touches(*target[j], b)
                control += touches(*target[i], a+1)
    assert 0 <= both <= source and 0 <= control <= source
    return N, source, both, control


if __name__ == "__main__":
    cycle()
    print("r, B_r, N, source contacts, both, both with identity")
    for r in [4, 8, 16, 32, 64, 128]:
        print(r, multiplicity(r), *experiment(r))
    print("r, B_r")
    for k in range(8, 15):
        print(2**k, multiplicity(2**k))
