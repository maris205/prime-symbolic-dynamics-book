"""§12.95. Exact pruning of all 2**32 sign tables, Python 3.10+, stdlib only.

Each gain is an interval with rational endpoints. Only the final display
uses floats. Run with assertions enabled.
"""
from bisect import bisect_left
from dataclasses import dataclass
from fractions import Fraction as Q
from itertools import accumulate, product
from math import comb, isqrt


@dataclass(frozen=True)
class Interval:
    lo: Q
    hi: Q

    def __post_init__(self):
        assert isinstance(self.lo, Q) and isinstance(self.hi, Q)
        assert self.lo <= self.hi

    def __neg__(self):
        return Interval(-self.hi, -self.lo)

    def __add__(self, rhs):
        rhs = box(rhs)
        return Interval(self.lo + rhs.lo, self.hi + rhs.hi)

    __radd__ = __add__

    def __sub__(self, rhs):
        return self + (-rhs)

    def __rsub__(self, lhs):
        return lhs + (-self)

    def __mul__(self, rhs):
        rhs = box(rhs)
        ends = [x*y for x in (self.lo, self.hi) for y in (rhs.lo, rhs.hi)]
        return Interval(min(ends), max(ends))

    __rmul__ = __mul__

    def __truediv__(self, rhs):
        rhs = box(rhs)
        assert rhs.lo > 0
        return self * Interval(1/rhs.hi, 1/rhs.lo)


def box(x):
    if isinstance(x, Interval):
        return x
    assert isinstance(x, (int, Q))
    return Interval(Q(x), Q(x))


def root(x):
    x = Q(x)
    scale = 10**28
    z = isqrt((x.numerator * scale**2) // x.denominator)
    assert z*z <= x*scale**2 < (z+1)**2
    return Interval(Q(z, scale), Q(z+1, scale))


def power(x, k):
    """x**(k+1/2) for nonnegative rational x."""
    return root(x) * Q(x)**k


K0 = 16*(5*root(2)-6)/225
A0 = 64*(17*root(2)-12)/11025
J1 = 8*(9*root(6)-7*root(2)-12)/15
J3 = 16*sum((-1)**i * comb(4, i)*power(Q(i, 2), 3)
            for i in range(5))/105
CG = J1/(16*K0)
CH = -J3/(6*A0)


def moment(gap, k):
    """Distance moment in two quarter-length cells; exponent k+1/2."""
    t = Q(2*k+1, 2)
    second = power(gap+1, k+2)-2*power(gap, k+2)+power(gap-1, k+2)
    return second/((t+1)*(t+2)*2*4**k)


G = [CG * moment(gap, 0)/32 for gap in range(1, 8)]
H = [CH * moment(gap, 1)/32 for gap in range(1, 8)]


def histogram(e, bits):
    p, q, r, s = [2*i+b for i, b in enumerate(bits)]
    c, d = (r-p, s-q) if e == 1 else (s-p, r-q)
    return tuple((c, d).count(gap)-(q-p, s-r).count(gap) for gap in range(1, 8))


ROWS = [histogram(e, bits) for e in (1, -1) for bits in product((0, 1), repeat=4)]


def gains(counts):
    return tuple(sum(n*x for n, x in zip(counts, coeff, strict=True)) for coeff in (G, H))


def exact_counts(balanced, spread):
    mask = (balanced << 16) | spread
    return tuple(sum((2*((mask >> (31-i)) & 1)-1)*row[j] for i, row in enumerate(ROWS))
                 for j in range(7))


def certify_history_rules():
    # a is the average on same-order histories, b on opposite orders.
    # Each pattern of positions is averaged over both order pairs.
    same = [sum(r[j] for r in ROWS[16:]) for j in range(7)]
    opposite = [sum(r[j] for r in ROWS[:16]) for j in range(7)]
    winners = []
    for mask in range(16):
        signs = [2*((mask >> bit) & 1)-1 for bit in (3, 2, 1, 0)]
        a, b = Q(signs[0]+signs[3], 2), Q(signs[1]+signs[2], 2)
        g, h = gains([a*x+b*y for x, y in zip(same, opposite, strict=True)])
        assert g.hi < 1 and h.hi < 1
        if g.lo > 0 and h.lo > 0:
            winners.append(mask)
            print(f"history {mask:#03x}: g={float(g.lo):.12f} h={float(h.lo):.12f}")
        else:
            assert g.hi <= 0 or h.hi <= 0
    assert winners == [0x6]


SCALE = 10**15
CUT = Q(635, 100000)


def upper(x):
    """Ceiling in units of 1/SCALE, including negative contributions."""
    return -((-x.hi * SCALE) // 1)


def half(rows):
    # Column sums are integer upper bounds. Form both signs independently.
    out = [(0, 0, 0)]
    for row in rows:
        g, h = gains(row)
        choices = [(upper(s*g), upper(s*h), (s+1)//2) for s in (-1, 1)]
        out = [(x+a, y+b, 2*mask+bit) for x, y, mask in out for a, b, bit in choices]
    assert len(out) == 2**16
    return out


def candidates():
    left, right = half(ROWS[:16]), sorted(half(ROWS[16:]))
    floor_gain = CUT*SCALE
    assert floor_gain.denominator == 1
    floor_gain = int(floor_gain)
    max_h = list(accumulate((h for g, h, mask in reversed(right)), max))[::-1]
    for x, y, first in left:
        # A strict prefix of right is impossible even with the upper bounds.
        i = bisect_left(right, (floor_gain-x,))
        if i == len(right) or y+max_h[i] < floor_gain:
            continue
        for g, h, last in right[i:]:
            if y+h >= floor_gain:
                yield first, last


def main():
    if not __debug__:
        raise RuntimeError("Run without -O to verify the certificate")
    certify_history_rules()
    pairs = sorted(candidates())
    assert pairs == [(m, 0x20B2) for m in (0x22FF, 0x2AFB, 0xA2FE, 0xAAFA)]
    counts = {exact_counts(m, n) for m, n in pairs}
    assert len(counts) == 1
    counts, = counts
    g, h = gains(counts)
    assert CUT < Q("0.006392527331") < g.lo <= g.hi < Q("0.006392527332")
    assert Q("0.007068778758") < h.lo <= h.hi < Q("0.007068778759")
    print("winners:", [(hex(m), hex(n)) for m, n in pairs])
    print("signed distance histogram:", counts)
    print(f"g={float(g.lo):.14f}  h={float(h.lo):.14f}")
    print("Excluded", 2**32-len(pairs), "tables below", CUT)
    print("All rational checks passed.")


if __name__ == "__main__":
    main()
