"""Old-wheel Hénon monodromy and phase history after an odd sieve step.

Run with Python 3.10+ and no external dependencies. All geometric bounds
use integer intervals. Parameters a_j are stored as 10*a_j. One odd
position corresponds to two Hénon steps. The history test recovers the
signed count in the new wheel's first-order splitting coefficient. Its
two-state block weights are separate from the new orbit's derivative.
"""

from fractions import Fraction
from math import gcd, isqrt

from henon_twin_multiplier import D, STEPS, display, enclose, lift, multiply, period, raw, trace


def word(m):
    return "".join("1" if gcd(2*i+1, m) == 1 else "0" for i in range(m))


def variable_box(signs, params):
    """Enclose the unique orbit of the four-box coding on this cycle."""
    n = len(signs)
    assert len(params) == n and all(59 <= a <= 61 for a in params)
    assert all(signs[j] != "+" or signs[(j+2) % n] != "+" for j in range(n))
    lo, hi = D // 3, 5*D // 8
    box = [(lo, hi) if s == "+" else (-hi, -lo) for s in signs]
    for _ in range(STEPS):
        new = []
        for j, (s, a) in enumerate(zip(signs, params)):
            left, right = box[j-1], box[(j+1) % n]
            lower = (D-left[1]-right[1])*10*D
            upper = (D-left[0]-right[0])*10*D
            assert 0 < lower <= upper
            low, high = isqrt(lower//a), isqrt(upper//a)+1
            if s == "-":
                low, high = -high, -low
            low, high = max(low, box[j][0]), min(high, box[j][1])
            assert low <= high
            new.append((low, high))
        box = new
    return box


def variable_trace(box, params):
    """Trace of M_(n-1)...M_0. The denominator after j steps is (5D)^j."""
    scale = 5*D
    a, b, c, d = (1, 1), (0, 0), (0, 0), (1, 1)
    for (x, y), u in zip(box, params):
        # -2*a_j*x_j has numerator -u*(D*x_j) in units of 1/(5D).
        left, right = multiply((-u*y, -u*x), a), multiply((-u*y, -u*x), b)
        a, b, c, d = (
            (left[0]-scale*c[1], left[1]-scale*c[0]),
            (right[0]-scale*d[1], right[1]-scale*d[0]),
            (scale*a[0], scale*a[1]), (scale*b[0], scale*b[1]),
        )
    return (a[0]+d[0], a[1]+d[1]), scale**len(box)


def enclose_multiplier(signs, params):
    box = variable_box(signs, params)
    tr, den = variable_trace(box, params)
    if set(params) == {60}:
        # Independent fixed-parameter certificate, at its own denominator.
        assert box == enclose(signs)
        assert tr == tuple(v * 5**len(box) for v in trace(box))
    lo, hi = tr if tr[0] > 0 else (-tr[1], -tr[0])
    assert 2*den < lo <= hi
    # For determinant 1, L=(|tr|+sqrt(tr^2-4))/2 > 1.
    low = lo + isqrt(lo*lo-4*den*den)
    high = hi + isqrt(hi*hi-4*den*den)+1
    return tr, (low, high), den


def scientific(interval, den):
    """Outward decimal mantissa with a common, exact power of ten."""
    power = max(abs(v) for v in interval)//den
    k = len(str(power))-1
    return display(interval, den * 10**k, 11) + f"e{k}"


def parameters(bits, schedule):
    """The pair drive uses the previous bit across the cyclic boundary too."""
    if schedule == "pair":
        hits = [int(bits[j-1])*int(b) for j, b in enumerate(bits)]
        m = len(bits)
        count = 1
        for q in range(3, m+1, 2):
            if m % q == 0:
                count *= q-2
                m //= q
                assert m % q != 0
        assert m == 1 and sum(hits) == count and count % 2 == 1
        # The two phases have opposite signs at every marked even step.
        group, closed = lift(bits, "II", 0)
        skew = sum(hit*(1 if g == "A" else -1) for hit, g in zip(hits, group))
        assert closed and skew % 2 == 1
        print(f"  adjacent pairs={count}, rule II signed excess in phase 0={skew}")
        return [a for hit in hits for a in (60-hit, 60)]
    if schedule == "driven":
        return [a for b in bits for a in (60, 59+2*int(b))]
    assert schedule == "H6"
    return [60]*(2*len(bits))


def geometry(m, schedule, rule):
    bits = word(m)
    assert period(bits) == m and bits.count("1") % 2 == 0
    pulls = 2 if rule == "I" else 1
    print(f"M={m} {bits} {schedule} rule {rule}, {2*m*pulls} steps")
    params = parameters(bits, schedule) * pulls
    signs = []
    bounds = []
    for phase in (0, 1):
        assert lift(bits, rule, phase)[1] == (rule == "II")
        groups, closed = lift(bits*pulls, rule, phase)
        assert closed and period(groups) == m*pulls
        s = raw(groups)
        signs.append(s)
        tr, values, den = enclose_multiplier(s, params)
        bounds.append(values)
        print(f"  phase {phase}: tr={scientific(tr, den)}  L={scientific(values, 2*den)}")
    a, b = bounds
    if rule == "I":
        assert signs[0][2*m:] + signs[0][:2*m] == signs[1]
        assert params[2*m:] + params[:2*m] == params
        assert max(a[0], b[0]) <= min(a[1], b[1])
        print("  equal by cyclic shift")
    else:
        assert a[1] < b[0] or b[1] < a[0]
        print("  strict order:", "L0 < L1" if a[1] < b[0] else "L1 < L0")


def recover(bits, readings):
    """Use only old mask and unsigned integer data proportional to |Delta|."""
    jumps = [abs(readings[j]-readings[j-1]) for j in range(len(bits))]
    # A constant |Delta| would force Delta = +/- the old phase sequence,
    # whose sum is bias. The actual sum is p*bias, with bias odd and p>1.
    assert max(jumps) > 0
    scale = Fraction(max(jumps), 2)
    assert all(y % scale == 0 for y in readings)
    magnitudes = [int(y/scale) for y in readings]
    assert all(t % 2 for t in magnitudes)
    signed = [magnitudes[0]]
    for j in range(1, len(bits)):
        candidates = [v for v in (magnitudes[j], -magnitudes[j])
                      if abs(v-signed[-1]) == 2*int(bits[j-1])]
        assert len(candidates) == 1
        signed.extend(candidates)
    assert abs(signed[0]-signed[-1]) == 2*int(bits[-1])
    old = [2*j+1 for j, v in enumerate(bits) if v == "1"]
    bias = len(bits)-sum(y-x for x, y in zip(old[::2], old[1::2]))
    if sum(signed)*bias < 0:
        signed = [-v for v in signed]
    return Fraction(sum(signed), bias), signed


def signed_pairs(m):
    """Read rule II directly, starting at A. Include the pair across zero."""
    previous = True  # the preceding odd integer is -1 modulo 2m
    phase = 1
    for i in range(m):
        now = gcd(2*i+1, m) == 1
        if previous and now:
            yield i, phase
        if now:
            phase = -phase
        previous = now
    assert previous and phase == 1


def pair_history(m, p, delta):
    """Compare the new signed pair sum with the formula using restored cuts."""
    old = old_count = twice_predicted = 0
    for s, sign in signed_pairs(m):
        old += sign
        old_count += 1
        # The old pair loses one copy at each endpoint. Averaging the
        # relative phases just before and after the pair cancels both.
        twice_predicted += sign*(delta[s-1] + delta[(s+1) % m])
    new = new_count = 0
    for _, sign in signed_pairs(m*p):
        new += sign
        new_count += 1
    assert old % 2 and new % 2 and twice_predicted == 2*new
    # Reflection s -> -s pairs all negative signs. The origin is positive.
    assert new_count == (p-2)*old_count
    assert (old-old_count) % 4 == (new-new_count) % 4 == (delta[0]-p) % 4 == 0
    correction = twice_predicted - 2*old*delta[0]
    assert correction % 8 == 4
    if (m, p) == (3, 5):
        assert (delta, old, new, correction) == ([-3, -1, -1], 1, -1, 4)
    print(f"  U={old} U'={new} twice reconstructed={twice_predicted}"
          f" 2(U'-U*Delta_0)={correction}")


def block_traces(flips, delta0):
    """Chronological X^flip W product at cut zero, W=diag(2,1)."""
    a, b, c, d = 1, 0, 0, 1
    for flip in flips:
        a, b = 2*a, 2*b
        if flip:
            a, b, c, d = c, d, a, b
    p = len(flips)
    assert b == c == 0
    assert (a, d) == (2**((p+delta0)//2), 2**((p-delta0)//2))
    x, y = Fraction(a, a+d), Fraction(d, a+d)
    second, third = x*x + y*y, x**3 + y**3
    assert 0 < second == 1-2*x*y < 1
    assert 0 < third == 1-3*x*y < 1
    print(f"  block diag=({a},{d}) normalized traces={second},{third}")
    return x, y


def history(m, p):
    """Compare direct chronological transitions, ranks and shifts of origin."""
    bits = word(m)
    assert gcd(m, p) == 1 and p % 2 == 1
    old = [2*j+1 for j, v in enumerate(bits) if v == "1"]
    assert len(old) % 2 == 0
    delta = [0]*m
    d = 1
    flips = []
    for r in range(p):
        before = d
        for j, bit in enumerate(bits):
            delta[j] += d
            if bit == "1" and (2*(r*m+j)+1) % p == 0:
                d = -d
        flips.append(int(d != before))
    assert d == 1
    visible = p + 2*sum((-1)**i*((p*a+2*m-1)//(2*m)) for i, a in enumerate(old))
    assert delta[0] == visible
    for i, a in enumerate(old, 1):
        j = ((p*a-1)//2) % m
        assert delta[(j+1) % m]-delta[j] == 2*(-1)**i
    assert all(x % 2 for x in delta)
    prime, restored = recover(bits, [17*abs(t) for t in delta])
    assert (prime, restored) == (p, delta)
    print(f"M={m} p={p} flips={''.join(map(str, flips))} Delta_0={delta[0]}"
          f" sum={sum(delta)} min={min(delta)} max={max(delta)}")
    pair_history(m, int(prime), restored)
    return block_traces(flips, restored[0])


def main():
    if not __debug__:
        raise RuntimeError("Run without -O to enable all checks.")
    for m in (3, 5, 7, 15, 105):
        for schedule in ("pair", "H6", "driven"):
            for rule in (("II",) if m == 105 else ("I", "II")):
                geometry(m, schedule, rule)
    blocks = {}
    for m, p in ((3, 5), (5, 3), (5, 7), (7, 11), (15, 7), (105, 11),
                 (1155, 13), (15015, 17), (255255, 19)):
        blocks[m, p] = history(m, p)
    # Identify both phase bases at zero on the consecutive layers 3 -> 15 -> 105.
    x, y = blocks[3, 5]
    z, w = blocks[15, 7]
    mixed = x*z + y*w
    assert mixed == Fraction(17, 27) > 0
    print("Normalized mixed trace for p=5, q=7:", mixed)


if __name__ == "__main__":
    main()
