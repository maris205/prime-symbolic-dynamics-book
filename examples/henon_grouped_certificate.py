"""Integer enclosure of the three fundamental projections, §12.151.

No floating-point operations or third party libraries.  Run without -O.
The only finite search is over two permutations and 15 choices of holes.
"""
from fractions import Fraction as Q
from itertools import permutations
from math import factorial, isqrt

S = 10**15
PI_LO = 3141592653589793
PI_HI = PI_LO+1
MODES = (1, 2, 3, 5, 6, 10, 15, 30)
SIGNS = ((1, 1, -1, -1), (1, -1, 1, -1), (1, -1, -1, 1))
PERMS = tuple(permutations(range(4)))
ID = PERMS[0]
EXAMPLE = ((0, 3, 1, 2), (0, 2, 3, 1))
UNIT = 10**9
ERR = 1024
DEN = 900*S*S


def angles():
    """Bound pi and return sin(2*pi*j/240) to absolute error <2/S."""
    def atan(q):
        f = sum(Q((-1)**k, (2*k+1)*q**(2*k+1)) for k in range(24))
        return f, f+Q(1, 49*q**49)
    a, b = atan(5)
    c, d = atan(239)
    low, high = 16*a-4*d, 16*b-4*c
    assert Q(PI_LO, S) < low < high < Q(PI_HI, S)
    # Round the angle constant down to 25 decimals for shorter fractions.
    pi = Q(int(low*10**25), 10**25)
    assert high-pi < Q(2, 10**25)
    assert Q(2, 10**25)+Q(2**32, factorial(32)) < Q(1, S)
    quarter = []
    for j in range(61):
        x = pi*j/120
        f = sum((-1)**k*x**(2*k+1)/factorial(2*k+1) for k in range(16))
        quarter.append(min(S, max(0, int(S*f))))
    return [(1 if j < 120 else -1)*quarter[min(j % 120, 120-j % 120)]
            for j in range(240)]


def coefficients():
    """Integer table divided by DEN approximates pi times the row contribution."""
    sn = angles()
    W = []
    for n in range(60):
        row = []
        for y in range(4):
            j = y ^ (2*(n % 2)+(n//2) % 2)
            a = b = 0
            for h in MODES:
                k = (1-4*n)*(30//h)
                z = (30//h)*(sn[(30*h*(j+1)) % 240]-sn[(30*h*j) % 240])
                a += z*sn[(k+60) % 240]
                b += z*sn[k % 240]
            row.append((a, b))
        W.append(row)
    # 2 products per difference, each product has error <=4/S.
    assert 60*4*len(MODES)*30*2*4 <= ERR*900
    return W


def norm_bounds(z):
    """Outward integer endpoints in units 1/UNIT for the modulus."""
    a, b = z
    g = isqrt(a*a+b*b)
    # Each component has error <= ERR/S before division by pi.
    lo = (g*S-2*ERR*DEN)*UNIT//(DEN*PI_HI)
    hi = ((g+1)*S+2*ERR*DEN)*UNIT//(DEN*PI_LO)+1
    return max(lo, 0), hi


def basis(W, H3, H5):
    weights = [[[0, 0] for _ in range(4)] for _ in range(3)]
    for n in range(60):
        label = 8*(n//4)-1
        c = int(label % 3 == H3)+int(label % 5 == H5)
        for y, (a, b) in enumerate(W[n]):
            weights[c][y][0] += a
            weights[c][y][1] += b
    return [{p: tuple(tuple(sum(s[u]*rows[p[u]][k] for u in range(4))
                            for k in (0, 1)) for s in SIGNS)
             for p in PERMS} for rows in weights]


def values(B, p, q):
    return [tuple(sum(u) for u in zip(*v)) for v in zip(B[0][ID], B[1][p], B[2][q])]


def first(p):
    # The sign of the first output bit is one of the three signs up to parity.
    bits = tuple((1 if p[0] < 2 else -1)*SIGNS[0][y] for y in p)
    return SIGNS.index(bits)


def certify():
    W = coefficients()
    records = {1: [], 2: [], 3: []}
    example = []
    for a in range(3):
        for b in range(5):
            B = basis(W, a, b)
            example.append([norm_bounds(z) for z in values(B, *EXAMPLE)])
            for p in PERMS:
                for q in PERMS:
                    d = len({0, first(p), first(q)})
                    z = [norm_bounds(v) for v in values(B, p, q)]
                    records[d].append((max(l for l, _ in z), max(u for _, u in z),
                                       a, b, p, q))
    assert sum(map(len, records.values())) == 15*24**2
    for d, data in records.items():
        lo = min(r[0] for r in data)
        hi, a, b, p, q = min(r[1:] for r in data)
        assert lo//1000 == hi//1000 == (34002, 70933, 300434)[d-1]
        print("directions, cases, min enclosing units 1e-9, witness",
              d, len(data), lo, hi, a, b, p, q)
    for i in range(3):
        lo = min(z[i][0] for z in example)
        hi = min(z[i][1] for z in example)
        assert lo//1000 == hi//1000 == (926850, 345414, 384772)[i]
        print("example direction, min bounds, H3=1 H5=2 bounds", i, lo, hi, example[7][i])
    return records


if __name__ == "__main__":
    certify()
