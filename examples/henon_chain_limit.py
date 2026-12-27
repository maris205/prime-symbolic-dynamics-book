"""Reproduce §12.195–196. Standard library, Python 3.10+.

The bracket for C_11 uses rational arithmetic throughout. "frozen" denotes
the linear-height pair formula, not a numerical estimate at finite height.
"""
from fractions import Fraction as F
from math import ceil, floor, isqrt

BASE = F(1, 6)


def log_interval(x, terms=36):
    """Bound log(x) by the positive atanh series and a geometric tail."""
    assert 1 < x <= 2
    z = F(x-1, x+1)
    lo = 2*sum(z**(2*k+1)/(2*k+1) for k in range(terms))
    return lo, lo+2*z**(2*terms+1)/((2*terms+1)*(1-z*z))


def rotation():
    a, b = log_interval(F(11, 8))
    c, d = log_interval(2)
    return (3+a/d)/12, (3+b/c)/12


def step(j, u, omega):
    """Equation (6), at the *last* packet of a pair."""
    flips = min(j, 1+floor(u/omega))
    num = -BASE/2 if flips % 2 else BASE
    return num / (11**j * 2**ceil(j*omega-u))


def integral(j, omega):
    # Order these affine break points, keeping labels to detect crossings.
    assert F(1, 4) < omega < F(1, 3)
    cuts = [F(0), omega, 2*omega, 3*omega, j*omega % 1, F(1)]
    order = sorted(range(len(cuts)), key=cuts.__getitem__)
    points = [cuts[k] for k in order]
    value = sum((b-a)*step(j, (a+b)/2, omega)
                for a, b in zip(points, points[1:]) if b > a)
    return value, (floor(j*omega), order)


def bracket(J=16):
    """C_11 lies between the endpoints, including all distances > J."""
    assert J >= 1
    lo, hi = rotation()
    left = right = BASE
    for j in range(1, J+1):
        v, code = integral(j, lo)
        w, end = integral(j, hi)
        assert code == end  # no breakpoint crossed; integral is affine
        left += 2*v
        right += 2*w
    tail = F(1, 30*11**J)
    return min(left, right)-tail, max(left, right)+tail


def finite(length, u0=F(0), cutoff=12):
    """Sum (5) up to cutoff and check the phase rule against (6).

    The division by length is by packet count, not by edge count.
    Treat u0 as an exact starting phase and verify every floor.
    """
    lo, hi = rotation()
    assert 0 <= u0 < 1 and length > 0 and cutoff >= 1
    trace = []
    total = BASE*length
    for b in range(length):
        level = floor(u0+b*lo)
        assert level == floor(u0+b*hi)
        parity = (0 if not trace else
                  (2**(level-trace[-1][0])*trace[-1][1]+1) % 2)
        for j in range(1, min(b, cutoff)+1):
            old, bit = trace[-j]
            ratio = 2**(level-old)
            t = F(ratio*bit-11**j*parity, 2) % 1
            direct = (t*t-t+BASE)/(ratio*11**j)
            assert direct == step(j, (u0+b*lo) % 1, lo)
            total += 2*direct
        trace.append((level, parity))
    return total/length


def routing(last=18):
    """Enumerate first copies of blocks. Repeated copies are singletons."""
    incoming = {}
    heads = packets = edges = max_depth = 0
    for r in range(1, last+1):
        X, K = 1 << r, 1 << max(1, r//12)
        for left in range(X, 2*X, K):
            packets += 1
            if left in incoming:
                n, remaining, depth = incoming.pop(left)
                assert left <= n < left+K
                edges += 1
                max_depth = max(max_depth, depth)
            else:
                heads += 1
                n = left+K//2
                t = 2*n+1
                remaining = isqrt(r)+(t % 3 == 0)+(t % 5 == 0)
                depth = 0
            if remaining:
                child = 11*n+5
                s = child.bit_length()-1
                size = 1 << max(1, s//12)
                assert size in (K, 2*K) and s > r
                if s <= last:
                    key = child-child % size
                    assert key not in incoming
                    incoming[key] = (child, remaining-1, depth+1)
    assert not incoming and packets == heads+edges
    return packets, heads, edges, max_depth


def partial(J):
    omega = rotation()[0]
    return BASE+2*sum(integral(j, omega)[0] for j in range(1, J+1))


def main():
    print("routing packets, heads, edges, max depth:", *routing())
    for j in [1, 2, 3, 4, 6, 12]:
        v = partial(j)
        print(f"J={j:2}  per packet={float(v):.12f}  gain={float(1-6*v):.8%}")
    l, u = bracket()
    assert floor(l*10**15) == floor(u*10**15)
    print(f"C_11 in [0.{floor(l*10**15)}, 0.{ceil(u*10**15)}]")
    assert 0 < 1-6*u < 1-6*l < 1
    print("Frozen height law, rotation phases 0 and 1/7, distances <=12")
    for n in [4, 16, 64, 256, 1024]:
        print(f"{n:5}", *(f"{float(finite(n, v)):.10f}" for v in [F(0), F(1, 7)]))
    assert finite(4) == F(834, 4*1331)


if __name__ == "__main__":
    main()
