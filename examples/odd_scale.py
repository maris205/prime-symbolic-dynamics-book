"""Two-scale cancellation of pre-existing sidebands at an odd spatial order.

Amplitudes are normalized Fourier polynomials, not sampled column masks.
The packet coefficients, angular frequencies and product frequencies are
rational. The separate Fejer check uses floating point on both sides.
"""
from argparse import ArgumentParser
from collections import defaultdict
from fractions import Fraction as F
from cmath import exp
from math import gcd, prod, sqrt, pi, sin

M, Z, EARLY = 3, 65, 3
PAIRS = ((5, 7), (11, 13))
P = prod(c for pair in PAIRS for c in pair)
G = prod((17, 19, 23, 29, 31, 37))
H = prod((41, 43, 47, 53, 59))
K = G*H
# Each row gives an even CRT representative for both receiver pairs.
SHIFTS = {G: (36608, 29330), K: (-8294, -9660)}
LAST = {G: 37, K: 59}
A = F(1, 2)
CENTER = (K, F(Z))


def combine(*tables):
    """Merge coincident lines before squaring. Drop *exact* zeros only."""
    result = defaultdict(F)
    for table in tables:
        for freq, value in table.items():
            result[freq] += value
    return {k: v for k, v in result.items() if v}


def convolve(left, right):
    result = defaultdict(F)
    for i, a in left.items():
        for j, b in right.items():
            result[i+j] += a*b
    return dict(result)


def packet(period):
    """The integer endpoint is built before either receiver pair is added."""
    fejer = {i: 1-F(abs(i), M) for i in range(1-M, M)}
    square = convolve(fejer, fejer)
    levels = [{2*P*i: x/square[0] for i, x in square.items()}]
    for d in SHIFTS[period]:
        levels.append(convolve(levels[-1], {0: 1, -d: F(-1, 2), d: F(-1, 2)}))
    return levels


def read(period, coeff, c=1, shift=0, lift=1):
    """Read at (k, Z*c). Lifting multiplies k and the period together."""
    q, rem = divmod(K*c, period*lift)
    if rem:
        raise ValueError("winding must be integral")
    result = {}
    for offset, x in coeff.items():
        k, rem = divmod(lift*(period+shift+offset), c)
        if rem:
            raise ValueError("missing angular order")
        freq = k*q, F(k*Z*c, lift*period)
        result[freq] = x*(A if c == 1 else A/2)
    return result


def receiver(levels, index, lift_first=False):
    pieces = []
    for period in (G, K):
        d = SHIFTS[period][index]
        for c, signed in zip(PAIRS[index], (d, -d)):
            lift = H if lift_first and period == G else 1
            pieces.append(read(period, levels[period][index], c, signed, lift))
    return combine(*pieces)


def power(table):
    return sum((x*x for x in table.values()), F(0))


def weighted(table):
    # Remove the common Z^(-3/2) from the physical product-frequency weight.
    return sum(float(x*x)*float(Z/delta)**1.5 for (_, delta), x in table.items())


def compute():
    levels = {period: packet(period) for period in (G, K)}
    merged = combine(*(read(g, v[-1]) for g, v in levels.items()))
    stages = []
    for depth in (2, 1, 0):
        residual = combine(merged, {CENTER: -1})
        # Separate endpoint energies do not include the cross term at Y=1.
        separate = sum(power(read(g, v[depth])) for g, v in levels.items())
        correction = receiver(levels, depth-1) if depth else {}
        stages.append(dict(depth=depth, merged=merged, residual=residual,
                           separate=separate, correction=correction))
        merged = combine(merged, correction)
    return levels, stages


def witness(stages):
    """An actual negative old coefficient and its positive partner."""
    d = SHIFTS[G][-1]
    c = PAIRS[-1][0]
    freq = H*(G+d), F((G+d)*Z, G)
    k = (G+d)//c
    return dict(freq=freq, k=k, lifted=H*k, j=Z*c,
                before=stages[0]["residual"][freq],
                addition=stages[0]["correction"][freq],
                after=stages[1]["residual"].get(freq, F(0)))


def addresses(stages):
    ratios = [F(omega, K) for omega, _ in stages[0]["merged"]]
    factor = F(5*4**EARLY, 4*Z)
    return sqrt(factor*min(ratios)), sqrt(2*factor*max(ratios))


def check_fejer():
    """Compare physical frequencies with the lifted positive-kernel test."""
    q0, period, center, order = 405, 7, 115, 6
    targets = {0: .031, 2: .11, 4: .57, 5: .91}
    weights = {0: .6, -1: .125, 1: .125, -2: .05j, 2: -.05j}

    def e(x):
        return exp(2j*pi*(x % 1))

    def kernel(n, x):
        x -= round(x)
        if abs(x) < 1e-14:
            return n
        return (sin(n*pi*x)/sin(pi*x))**2/n

    checks = []
    hits = 0
    # Include a nonintegral ratio which contributes at an off-centre v.
    atoms = [(q0, period, s, t) for s, t in targets.items()]
    atoms.extend([(135, 105, 6, .35), (407, 105, 3, .72),
                  (270, 105, 4, .14), (810, 105, 1, .65)])
    for q, m, s, phase in atoms:
        direct = 0.
        for n in range(1, order):
            for j in range(1-period, period):
                z = n*center*period+j
                target = sum(e(n*t-z*(i+.5)/period)
                             for i, t in targets.items())/period
                norm = 2*(1-n/order)*(1-abs(j)/period)
                for v, coeff in weights.items():
                    k, rem = divmod(n*q0+v, q)
                    jj, rem_j = divmod(z*m*q, q0*period)
                    if rem or rem_j:
                        continue
                    hits += v != 0
                    physical = e(k*phase-jj*(s+.5)/m)
                    direct += norm*(target.conjugate()*coeff*physical).real
        den = (q0*period)//gcd(q0*period, q*m)
        lifted = 0.
        for u in range(q):
            eta = (phase+u)/q
            w = sum(c*e(v*eta) for v, c in weights.items()).real
            for v in range(den):
                x = (s+.5)*q/(q0*period)+v/den
                for i, t in targets.items():
                    dx = x-(i+.5)/period
                    lifted += w*kernel(period, dx)*(
                        kernel(order, q0*eta-t-center*period*dx)-1)
        lifted /= q*den*period
        if q == q0:
            assert abs(lifted-(order-1)*weights[0]) < 1e-10
        else:
            assert lifted >= -weights[0]-1e-10
        checks.append(abs(direct-lifted))
    assert hits and max(checks) < 1e-10
    print("Fejer atoms, off-centre hits, max difference:", len(atoms), hits, max(checks))


def check(levels, stages):
    assert gcd(K, P) == 1 and gcd(G, H) == 1 and H % 2
    for g, ds in SHIFTS.items():
        for d, (cp, cm) in zip(ds, PAIRS):
            assert d % 2 == 0 and (g+d) % cp == (g-d) % cm == 0
            assert d % (P//(cp*cm)) == 0
        for depth, coeff in enumerate(levels[g]):
            assert len(coeff) == (4*M-3)*3**depth
            assert all(i % 2 == 0 and (i == 0 or i % LAST[g]) for i in coeff)
    low, high = addresses(stages)
    assert 1 < low < high < 2
    for idx, stage in enumerate(stages):
        depth = stage["depth"]
        ideal = combine(*(read(g, v[depth]) for g, v in levels.items()))
        assert stage["merged"] == ideal and ideal[CENTER] == 1
        assert len(stage["residual"]) == (160, 52, 16)[idx]
        for omega, delta in ideal:
            assert abs(omega-K)*200 < K and (omega-K) % 2 == 0
            assert delta == Z*F(omega, K)
        if depth:
            correction = stage["correction"]
            assert receiver(levels, depth-1, lift_first=True) == correction
            assert all(ideal[freq] == -v for freq, v in correction.items())
            assert power(stage["residual"]) == power(stages[idx+1]["residual"])+power(correction)
            assert stages[idx+1]["separate"] == stage["separate"]*F(2, 3)
    line = witness(stages)
    assert (line["before"], line["addition"], line["after"]) == (F(-1, 4), F(1, 4), 0)
    assert line["lifted"] == H*line["k"]
    # With the same C and the same fractional row j/C, Y_1=Y_2
    # demands k_2=H*k_1. In a complete residue period only 0 is eligible.
    c = PAIRS[0][0]
    for n in (1, 3, 101):
        for delta in (-1, 0, 1):
            k2 = n*H+delta
            assert (F(k2*c, K) == F(n*c, G)) == (k2 % H == 0)
    check_fejer()
    print("Checks passed.")


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    if args.check and not __debug__:
        parser.error("run --check without -O")
    levels, stages = compute()
    print("G H K P:", G, H, K, P)
    print("even shifts:", SHIFTS)
    print("address range:", addresses(stages))
    print("depth, side lines, separate power, merged power, residual power, weighted residual, removed")
    for stage in stages:
        print(stage["depth"], len(stage["residual"]), stage["separate"],
              power(stage["merged"]), power(stage["residual"]),
              weighted(stage["residual"]), len(stage["correction"]))
    print("witness:", witness(stages))
    print("eligible fraction at shared denominator:", F(1, H), float(F(1, H)))
    if args.check:
        check(levels, stages)
