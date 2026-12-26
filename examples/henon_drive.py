"""Certified three-channel Floquet test for two periodic sieve words.

Run with Python 3.10+ (standard library only). Complex numbers are pairs
of integers in units 1/B. Only drive_values() converts to plotting floats.
The computed products concern the 3 x 3 model at period 105 alone.
"""
from fractions import Fraction
from functools import lru_cache
from math import factorial, gcd, isqrt


OFFSETS = {"T": (0, 3, 4, 7), "S": (0, 1, 3, 7)}
PERIOD = 105
B = 10**60
ERR = 10**8  # Operator-norm error in units 1/B, including every rotation.
D_ERR = 6*ERR*B  # Two squared moduli, in units 1/B**2.


def word(name):
    """Sieve 2(t+s)+1 simultaneously for all offsets s."""
    return tuple(int(all(gcd(2*(t+s)+1, PERIOD) == 1 for s in OFFSETS[name]))
                 for t in range(PERIOD))


def pi_approx():
    """Machin, using 48 terms of each alternating arctangent series."""
    def atan_inv(n):
        return sum(Fraction((-1)**j, (2*j+1)*n**(2*j+1)) for j in range(48))

    assert 20*B < 97*5**97  # |pi - p| < 1/B, hence |pi² - p²|/300 < 1/B.
    p = 16*atan_inv(5)-4*atan_inv(239)
    assert 3 < p < 4
    return p


def phase(angle):
    """Compute exp(i angle) with absolute error <= 10000/B.

    The argument before division by 64 has input error < 1/B. The
    reduced argument has error < 2/B after flooring. Horner floors cost
    < (2/B) sum_j 1/j! < 6/B, Taylor's remainder < 1/B. Each squaring
    then sends an error e/B to at most (3e+2)/B.
    """
    assert abs(angle) < 60 and factorial(51) > B
    a = (angle*B)//64
    assert abs(a) < B
    x, y = B, 0
    for j in range(50, 0, -1):
        x, y = B + (-a*y)//(j*B), (a*x)//(j*B)
    e = 10
    for _ in range(6):
        x, y = (x*x-y*y)//B, (2*x*y)//B
        e = 3*e+2
    assert e <= 10_000
    return x, y


def product(a, b):
    """Matrix product, each component floored once (norm cost < 6/B)."""
    def dot(row, col):
        u = v = 0
        for (x, y), (s, t) in zip(row, col, strict=True):
            u += x*s-y*t
            v += x*t+y*s
        return u//B, v//B

    cols = tuple(zip(*b))
    return tuple(tuple(dot(row, col) for col in cols) for row in a)


@lru_cache(maxsize=1)
def steps():
    """K = P + rho (I-P), P the orthogonal projection onto constants."""
    r, s = phase(-pi_approx()**2/300)

    def kinetic(i, j):
        c = 3*int(i == j)-1
        return (B+c*r)//3, (c*s)//3

    grid = (-1, 0, 1)
    k = tuple(tuple(kinetic(i, j) for j in grid) for i in grid)

    def step(w):
        a = 1+Fraction(w, 50)

        def diagonal(x):
            v = -x+x*x+a*x**3/3+Fraction(x**4, 20)
            return phase(-v*Fraction(100, 3))

        d = tuple(tuple(diagonal(i) if i == j else (0, 0) for j in grid)
                  for i in grid)
        return product(product(k, d), k)

    return step(0), step(1)


@lru_cache(maxsize=2)
def rotations(name):
    """Return all fixed-point products U_k, with the first step on the right.

    Every exact factor is unitary. A kinetic or potential factor costs
    <= 10006/B in operator norm. Multiplying approximations with errors
    e/B, f/B costs <= (e+f+7)/B, since e*f <= ERR² < B. Each product
    tree has 315 such factors, 2 exact identities and 316 products.
    """
    assert ERR**2 < B and 3*PERIOD*10_006 + (3*PERIOD+1)*7 < ERR
    identity = tuple(tuple((B*int(i == j), 0) for j in range(3)) for i in range(3))
    matrices = [steps()[w] for w in word(name)]
    before = [identity]
    for u in matrices:
        before.append(product(u, before[-1]))
    after = [identity]*(PERIOD+1)
    for k in reversed(range(PERIOD)):
        after[k] = product(after[k+1], matrices[k])
    return tuple(product(before[k], after[k]) for k in range(PERIOD))


def norm2(z):
    return z[0]**2+z[1]**2


def defect(u):
    return norm2(u[0][1])-norm2(u[1][0])


def drive_values(name):
    """Plotting only. The period starting at t=k gives entry k."""
    return tuple(defect(u)/B**2 for u in rotations(name))


def interval(x, err, scale, places=20):
    """Round bounds outwards without floating-point conversion."""
    p = 10**places

    def decimal(n):
        sign = "-" if n < 0 else ""
        return f"{sign}{abs(n)//p}.{abs(n)%p:0{places}d}"

    lo = (x-err)*p//scale
    hi = -((-(x+err)*p)//scale)
    assert lo*scale <= (x-err)*p <= (x+err)*p <= hi*scale
    return f"[{decimal(lo)}, {decimal(hi)}]"


def check(name):
    w = word(name)
    pal = [k for k in range(PERIOD) if (w[k:]+w[:k]) == (w[k:]+w[:k])[::-1]]
    assert pal == ([49] if name == "T" else [])
    print(name, "ones", [t for t in range(PERIOD) if w[t]], "palindromes", pal)
    matrices = rotations(name)
    d = [defect(u) for u in matrices]
    print("d_0", interval(d[0], D_ERR, B**2))
    k = 49 if name == "T" else 61
    assert abs(d[k])+D_ERR < min(abs(v) for j, v in enumerate(d) if j != k)-D_ERR
    if name == "T":
        # Symmetric steps in palindromic order imply exact d_49 = 0.
        assert abs(d[k]) <= D_ERR
    else:
        assert 8*B**2 < (abs(d[k])-D_ERR)*10**6
        assert (abs(d[k])+D_ERR)*10**7 < 85*B**2
    print(f"d_{k} (minimum absolute value)", interval(d[k], D_ERR, B**2))
    low = min(isqrt(norm2(z)) for u in matrices for row in u for z in row)
    assert (low-ERR)*100 > B
    print("minimum entry modulus", interval(low, ERR+1, B))
    return tuple(sum(matrices[0][i][i][c] for i in range(3)) for c in (0, 1))


if __name__ == "__main__":
    t, s = check("T"), check("S")
    gap = isqrt(norm2((t[0]-s[0], t[1]-s[1])))
    # Six diagonal entries, plus a single integer square-root rounding.
    assert (gap-6*ERR-1)*10**5 > 5*B
    print("trace gap", interval(gap, 6*ERR+1, B))
