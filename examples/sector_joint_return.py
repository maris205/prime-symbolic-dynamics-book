"""Finite joint construction of positions, roots and base angles (§11.68).

Two branches with constant envelope. No asymptotic claims or height average.
"""
from argparse import ArgumentParser
from cmath import exp
from math import cos, floor, sin, tau
from random import Random

G, SHIFT, P = 2017, 48, 1/8
CLASSES = ((1, 1), (1, -1), (-1, 1), (-1, -1))


def hits(n):
    return int(n % 3 == 0) + int(n % 5 == 0)


def bit(rng):
    while True:
        a, b = hits(rng.randrange(15)), hits(rng.randrange(15))
        if a != b:
            return int(a > b)


def tree(n, rng, mark):
    """Independent input subtree interchanges and output prefix scrambling."""
    size = 1 << (n-1).bit_length()

    def permute(start, length):
        if length == 1:
            return [start]
        half = length//2
        left = permute(start, half)
        right = permute(start+half, half)
        return left+right if bit(rng) else right+left

    coins, ys = {}, []
    for t in permute(0, size):
        bits = 0
        for i in range(42):
            node = i, t % (1 << i)
            if node not in coins:
                coins[node] = bit(rng) ^ ((mark % 2) if i == 0 else 0)
            bits = 2*bits + (((t >> i) & 1) ^ coins[node])
        ys.append((bits+.5)/2**42)
    assert sorted(floor(size*y) for y in ys) == list(range(size))
    return ys[:n]


def inverse(y, carrier, sign):
    # F(t)=t+sign*sin(2*pi*K*t)/(2*pi*K) has F(n/K)=n/K.
    n = floor(carrier*y)
    lo, hi = 0., 1.
    for _ in range(54):
        z = (lo+hi)/2
        if n+z+sign*sin(tau*z)/tau < carrier*y:
            lo = z
        else:
            hi = z
    z = (lo+hi)/2
    return n, z, (n+z)/carrier


def mask(h, mark):
    m = G//h
    mass = P*G/(h*m)
    debt = [0.]*5
    groups = [[] for _ in CLASSES]
    for v in range(m):
        c = cos(tau*(v+.5)/m)
        for i, (sign, _) in enumerate(CLASSES):
            debt[i] += mass*(1+sign*c)/4
        debt[-1] += 1-mass
        which = max(range(5), key=lambda i: (debt[i], -((i-mark) % 5)))
        debt[which] -= 1
        if which < 4:
            groups[which].append(v)
    return groups


def generate():
    rng = Random(20270102)
    mark = hits(2*G+1)
    colors = (2, 3, 5)[mark]
    print("G, simultaneous hits, colors:", G, mark, colors)
    positions, meta = [], {}
    for h, shift in [(7, SHIFT), (11, -SHIFT)]:
        m, k = G//h, (G+shift)//h
        assert k*h == G+shift
        groups = mask(h, mark)
        for s in range(h):
            for i, group in enumerate(groups):
                for v in group:
                    x = (s+(v+.5)/m)/h
                    positions.append((mark, s, v, h, i, x))
        meta[h] = (m, k, groups)

    # Lexicographic local choices are already collision-free for this example.
    used, physical = set(), {}
    for _, s, v, h, i, x in sorted(positions):
        start = floor(G*x)+mark
        options = [(start+r) % G for r in range(-6, 7)]
        u = min((u for u in options if u not in used),
                key=lambda u: (abs((u-start+G//2) % G-G//2), u))
        physical[h, s, v] = u
        used.add(u)
    assert len(used) == len(positions)

    for h, (m, k, groups) in meta.items():
        rows, err = {}, 0.
        for c in range(colors):
            for i, group in enumerate(groups):
                sign, _ = CLASSES[i]
                for v, y in zip(group, tree(len(group), rng, mark)):
                    n, z, eta = inverse(y, k, sign)
                    rows[c, v] = (n, z, eta)
                    err = max(err, abs(eta+sign*sin(tau*k*eta)/(tau*k)-y))
        real = []
        for _, s, v, branch, i, x in sorted(positions):
            if branch != h:
                continue
            c = (s+mark) % colors
            n, z, eta = rows[c, v]
            u = physical[h, s, v]
            real.append((s, v, c, u, n, z, eta, x))
        yield h, m, k, colors, real, err


def run(check):
    for h, m, k, colors, rows, err in generate():
        def distance(x):
            return abs(x-round(x))
        max_move = max(G*distance((u+.5)/G-x) for _, _, _, u, _, _, _, x in rows)
        print(f"H={h} m={m} K={k} active={len(rows)} max_move={max_move:.6f}"
              f" max_CDF_error={err:.3g}")
        print("  (h,v,color,physical,n,zeta,eta,x):", rows[0])
        if check:
            assert err < 5e-14 and max_move < 8
            assert all(0 <= n < k and 0 <= z < 1 and abs(k*eta-n-z) < 1e-12
                       for _, _, _, _, n, z, eta, _ in rows)
            by_sector = {(s, v): (c, n, z, eta) for s, v, c, _, n, z, eta, _ in rows}
            assert all(by_sector[s+colors, v] == by_sector[s, v]
                       for s, v in by_sector if s+colors < h)
        for side in (1, -1):
            virtual = sum(exp(1j*tau*(side*k*eta-h*x)) for *_, eta, x in rows)/G
            placed = sum(exp(1j*tau*(side*k*eta-h*(u+.5)/G))
                         for _, _, _, u, _, _, eta, _ in rows)/G
            ideal = sum(P/(4*h*m)*(1+sign*cos(tau*(v+.5)/m))*sign/2
                        *exp(-1j*tau*(v+.5)/m)
                        for sign, _ in CLASSES for v in range(m))*h
            print(f"  side={side:+} ideal={ideal.real:.8f} sample={virtual:.8f}"
                  f" physical={placed:.8f} displacement={abs(placed-virtual):.8f}")
            if check:
                assert abs(ideal-P/4) < 1e-13
                assert abs(placed-virtual) <= len(rows)/G*tau*h*max_move/G
    if check:
        print("Checks passed.")


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    if args.check and not __debug__:
        parser.error("run --check without -O")
    run(args.check)
