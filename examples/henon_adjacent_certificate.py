"""§12.100. Exhaust all four-input sign tables balanced after one bit is fixed.

Only integers enter comparisons. Keep sqrt(k) in a square-free basis so
exact cancellations do not depend on the interval width. Python >= 3.10.
"""
from collections import Counter
from itertools import product
from math import isqrt

SCALE = 10**20
ROOTS = (1, 2, 3, 5, 6, 7)
BITS = list(product((0, 1), repeat=4))
PAIRS = ((0, 2, 1), (1, 3, 1), (0, 3, -1), (1, 2, -1))


def coefficients(bits, power):
    """Coefficients of the unscaled contrast, gamma=power/2."""
    result = dict.fromkeys(ROOTS, 0)
    for i, j, sign in PAIRS:
        k = 2*(j-i) + bits[j]-bits[i]
        for h, w in ((k-1, 1), (k, -2), (k+1, 1)):
            if h:
                q = 2 if h % 4 == 0 else 1
                result[h//(q*q)] += sign*w*q*h**((power+3)//2)
    return tuple(result.values())


def sqrt_bounds(k):
    a = isqrt(k*SCALE**2)
    return a, a+int(a*a != k*SCALE**2)


def linear_bounds(vector):
    lo = hi = 0
    for v, k in zip(vector, ROOTS, strict=True):
        a, b = sqrt_bounds(k)
        lo += min(v*a, v*b)
        hi += max(v*a, v*b)
    assert not any(vector) or lo > 0 or hi < 0
    return lo, hi


def gain_bounds(vector, power):
    """Enclose gain * SCALE, rounding outwards at the very end."""
    a, b = linear_bounds(vector)
    # r=2^gamma. Prefactor (1/2-1/(4r))/(16*r*(4r-2)) = 1/(128*r^2).
    factor = 128 * 2**power
    return a//factor, -((-b)//factor)


def certificate():
    columns = {p: tuple(zip(*(coefficients(bits, p) for bits in BITS)))
               for p in (1, 3)}
    splits = [sum(1 << k for k, x in enumerate(BITS) if x[i])
              for i in range(4)]
    signs = Counter()
    good = []
    for mask in range(2**16):
        if mask.bit_count() != 8 or any((mask & s).bit_count() != 4 for s in splits):
            continue
        rho = [2*((mask >> k) & 1)-1 for k in range(16)]
        vectors = [tuple(sum(x*y for x, y in zip(rho, col)) for col in columns[p])
                   for p in (1, 3)]
        bounds = [gain_bounds(v, p) for v, p in zip(vectors, (1, 3))]
        assert all(lo > 0 or hi < 0 or (lo == hi == 0) for lo, hi in bounds)
        key = tuple('+' if lo > 0 else '-' if hi < 0 else '0' for lo, hi in bounds)
        signs[key] += 1
        if key == ('+', '+'):
            good.append(mask)
            print(f"mask=0x{mask:04X}; radical basis={ROOTS}")
            for p, v, (lo, hi) in zip((1, 3), vectors, bounds):
                print(f"gamma={p}/2: {v}; gain * {SCALE} in [{lo}, {hi}]")
            print("sign rows", [rho[i:i+4] for i in range(0, 16, 4)])
    print("admissible", sum(signs.values()), "gain signs", sorted(signs.items()))
    assert sum(signs.values()) == 222 and good == [0x3A5C]


if __name__ == "__main__":
    certificate()
