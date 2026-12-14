"""Natural odd sieve, saturated Hénon windows and periodic counts, section 6.18.

Run with Python 3.10+ and no external dependencies. At u=1 only a twin
ending at 2i+1 changes the first parameter of group i. The four-box
theorem supplies the bi-infinite orbits. Given this theorem, the integer
interval computation encloses their coordinates from finite signs alone;
neither end of the finite computation is closed periodically or reset.
"""

from collections import Counter
from itertools import product
from math import comb, gcd, isqrt


RAW = {"O": "--", "A": "+-", "B": "-+"}
D = 10**40
BUFFER = 64                    # groups at EACH end
FIRST, LAST = 1997, 2029       # also include the twins just outside 2003..2027


def natural(limit):
    """Odd positions i=1,...,limit. Activate each new prime at its square."""
    bits = [0] * (limit+1)
    active = []
    for i in range(1, limit+1):
        n = 2*i+1
        q = isqrt(n)
        if q*q == n and bits[q//2]:
            active.append(q)
        bits[i] = int(all(n % p for p in active))
    return bits


def trial(n):
    """Independent reference, testing all possible integer divisors."""
    return n >= 2 and all(n % d for d in range(2, isqrt(n)+1))


def parameters(bits, i):
    """Ten times the two coefficients, in chronological order."""
    return 60 - bits[i-1] * bits[i], 60


def check_prefixes():
    lengths = (1, 10, 100, 1000, 1013, 1014, 10000, 100000)
    bits = natural(lengths[-1])
    count = twins = switches = 0
    previous = False
    print("L   pi(2L+1)-1   twin endings = switches")
    for i in range(1, len(bits)):
        prime = trial(2*i+1)
        assert bits[i] == prime
        twin = previous and prime
        assert parameters(bits, i) == (59 if twin else 60, 60)
        switches += parameters(bits, i)[0] == 59
        twins += twin
        count += prime
        previous = prime
        if i in lengths:
            assert count == sum(bits[1:i+1]) and twins == switches
            print(i, count, twins)
    return bits


def encode(bits, phase):
    """Start at i=1, with the entire nonpositive past read as O."""
    out = []
    for bit in bits:
        out.append("AB"[phase] if bit else "O")
        phase ^= bit
    return "".join(out)


def enclose(signs, params):
    """Discard one raw step on each side per simultaneous interval update."""
    assert len(signs) == len(params)
    assert all(s != "+" or t != "+" for s, t in zip(signs, signs[2:]))
    low, high = D//3, 5*D//8
    box = [(low, high) if s == "+" else (-high, -low) for s in signs]
    for depth in range(1, 2*BUFFER+1):
        new = []
        for j in range(1, len(box)-1):
            # D^2 x_t^2 = (D - D*x_{t-1} - D*x_{t+1}) * 10D / (10 a_t)
            t = depth-1+j
            left, right = box[j-1], box[j+1]
            a = (D-left[1]-right[1])*10*D
            b = (D-left[0]-right[0])*10*D
            assert 0 < a <= b
            lo, hi = isqrt(a//params[t]), isqrt(b//params[t])+1
            if signs[t] == "-":
                lo, hi = -hi, -lo
            lo, hi = max(lo, box[j][0]), min(hi, box[j][1])
            assert lo <= hi
            new.append((lo, hi))
        box = new
    assert len(box) == LAST-FIRST+2
    for (lo, hi), s in zip(box, signs[2*BUFFER:-2*BUFFER]):
        if s == "+":
            assert 3*lo >= D and 8*hi <= 5*D
        else:
            assert 3*hi <= -D and 8*lo >= -5*D
    return box


def decimal_bounds(interval, places=10):
    """Outward-rounded decimal endpoints of a scaled integer interval."""
    scale = 10**places

    def render(x):
        units, frac = divmod(abs(x), scale)
        return f"{'-' if x < 0 else ''}{units}.{frac:0{places}d}"

    lo, hi = interval
    return f"[{render(lo*scale//D)}, {render(-((-hi*scale)//D))}]"


def window(bits):
    begin, end = 2003//2, 2027//2+1
    sub = bits[begin:end]
    marked = [2003+2*j for j, bit in enumerate(sub) if bit]
    assert marked == [2003, 2011, 2017, 2027]
    assert [y-x for x, y in zip(marked, marked[1:])] == [8, 6, 10]
    allowed = [w for w in product((0, 1), repeat=len(sub))
               if all(b <= bound for b, bound in zip(w, sub))]
    lifts = {encode(w, e) for w in allowed for e in (0, 1)}
    assert (len(allowed), len(lifts)) == (16, 31)
    print("2003..2027:", "".join(map(str, sub)), "words:", len(allowed), len(lifts))
    start, stop = FIRST//2-BUFFER, LAST//2+1+BUFFER
    params = [a for i in range(start, stop) for a in parameters(bits, i)]
    hits = [n for n in range(FIRST, LAST+1, 2) if parameters(bits, n//2)[0] == 59]
    assert hits == [1999, 2029]
    print("Twin endings in 1997..2029:", hits)
    for phase, expected in enumerate(("AOOOBOOAOOOOB", "BOOOAOOBOOOOA")):
        groups = encode(bits[:stop], phase)
        assert groups[begin:end] == expected
        signs = "".join(RAW[g] for g in groups[start:stop])
        box = enclose(signs, params)
        recovered = "".join("+" if lo > 0 else "-" for lo, _ in box)
        assert recovered == "".join(RAW[g] for g in groups[FIRST//2:LAST//2+1])
        width = max(hi-lo for lo, hi in box)
        assert width*10**25 < D
        print(f"phase {phase}: {expected}  max width {width}/{D}")
        # The target window has no twin endings, but the driven geometry
        # can still differ there. Keep precisely the same signs in H_6.
        j = 2003-FIRST
        control = enclose(signs, [60]*len(params))
        assert box[j][1] < control[j][0] or control[j][1] < box[j][0]
        print("H_6 control, same signs, x_2002:", decimal_bounds(control[j]))
        print("n  group 10*a_(n-1)  x_(n-1)  x_n")
        for n in (1999, 2003, 2011, 2017, 2027, 2029):
            j = n-FIRST
            print(n, groups[n//2], parameters(bits, n//2)[0],
                  decimal_bounds(box[j]), decimal_bounds(box[j+1]))


def check_returns():
    """Count actual periodic letter blocks by cyclic alternation of A and B."""
    print("M  l  k   coefficients of P_l(z) in ascending order")
    for m, repeats in ((1, 6), (3, 4), (5, 3), (7, 2), (15, 1), (21, 1)):
        mask = [gcd(2*i+1, m) == 1 for i in range(m)]
        h = sum(gcd(a, m) == 1 for a in range(m))
        assert h == sum(mask)
        for ell in range(1, repeats+1):
            # Each forbidden slot contributes a compulsory O. Delete those
            # slots while enumerating because O leaves the phase unchanged.
            k = h*ell
            actual = Counter()
            for word in product("OAB", repeat=k):
                nonzero = [a for a in word if a != "O"]
                if all(a != b for a, b in zip(nonzero, nonzero[1:]+nonzero[:1])):
                    actual[len(nonzero)] += 1
            coeff = [actual[j] for j in range(k+1)]
            assert coeff == [comb(k, j)*(1+(-1)**j)-(j == 0) for j in range(k+1)]
            print(m, ell, k, coeff)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O to keep the assertions enabled.")
    window(check_prefixes())
    check_returns()
