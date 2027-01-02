"""Read a finite three-layer spectrum before and after lifting both circles.

The two designed phase tables agree on one ray at integral spatial orders.
One is periodic on the short table, the other uses the full physical grid.
The exponents panel is algebraic, not a fit or a proof of sharpness.
"""
from argparse import ArgumentParser
from math import lcm
import numpy as np

G, C = 13, 5
PREFIX = (1, 11, 77)
EXTRA = (1, 2, 6)
DIVISOR = (2, 3, 7)
P, Q = max(PREFIX), lcm(*EXTRA)
M = P*G
MODES = ("short", "physical")


def wave(t):
    return np.exp(2j*np.pi*t)


def classes():
    a = 2*(2**16+np.arange(15))+7
    return (a % 3 == 0).astype(int)+(a % 5 == 0)


def factors(level):
    return Q//EXTRA[level], P//PREFIX[level]


def table(level, mode):
    """Each layer has total mass one and one entry per physical column."""
    m = G*PREFIX[level]
    d = EXTRA[level]
    s = np.arange(m*d)
    x = (s+.5)/(m*d)
    if mode == "physical":
        eta = (x+classes()[s % 15])/DIVISOR[level]
    elif mode == "short":
        r = s % m
        eta = ((r+.5)/m+classes()[r % 15])/(d*DIVISOR[level])
    else:
        raise ValueError(mode)
    return x, eta


def lift(level, mode):
    x, eta = table(level, mode)
    u, v = factors(level)
    horizontal = (x[:, None, None]+np.arange(u)[None, :, None])/u
    angular = (eta[:, None, None]+np.arange(v)[None, None, :])/v
    return tuple(z.ravel() for z in np.broadcast_arrays(horizontal, angular))


def read(points, k, j):
    x, eta = points
    return wave(k*eta-j*x).mean()


def direct(level, points, k, j):
    u, v = factors(level)
    if j % u or k % v:
        return 0j
    return read(points, k//v, j//u)


def compute():
    j = np.arange(1, 19)
    j = j[j % C != 0]
    k = 7*j
    weight = (k*j/(Q*M))**(-1.5)
    result = dict(j=j, k=k, weight=weight)
    for mode in MODES:
        layers = [lift(level, mode) for level in range(3)]
        result[mode] = np.array([sum(read(grid, a, b) for grid in layers)
                                for a, b in zip(k, j)])
    return result


def powers(beta):
    return 1-3*beta, 1-2*beta


def check(data):
    np.testing.assert_array_equal(np.bincount(classes()), [8, 6, 1])
    assert 1.01 < 7*Q*C**2/M < 1.05
    # Independent probes include a surviving old coefficient, the two
    # coordinate axes, a single failed divisibility test, and signed modes.
    probes = list(zip(data["k"], data["j"])) + [
        (0, 0), (0, 6), (7, 0), (77, 6), (154, 6), (153, 6), (154, 5),
        (14, 3), (15, 3), (14, 4), (-14, -3), (-77, 12), (21, -6)]
    worst = 0.
    for mode in MODES:
        for level in range(3):
            original = table(level, mode)
            lifted = lift(level, mode)
            assert len(lifted[0]) == len(lifted[1]) == Q*M
            for k, j in probes:
                error = abs(read(lifted, k, j)-direct(level, original, k, j))
                worst = max(worst, error)
    print("lifted/direct comparisons, max absolute error:", 6*len(probes), worst)
    assert worst < 1.e-12
    j = data["j"]
    np.testing.assert_allclose(data["physical"], 1+(j % 3 == 0), atol=1.e-12, rtol=0)
    np.testing.assert_allclose(data["short"], 2*(j % Q == 0), atol=1.e-12, rtol=0)
    # Repetition forces every fractional spatial mode to vanish, off the ray too.
    for level in range(3):
        lifted = lift(level, "short")
        for j0 in (1, 2, 3, 4, 5, 7, 9):
            for k0 in (1, 7, 14, 21, 77, 154):
                assert abs(read(lifted, k0, j0)) < 1.e-12
    np.testing.assert_allclose(powers(1/3), (0., 1/3))
    np.testing.assert_allclose(powers(.5), (-.5, 0.))
    print("Checks passed.")


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    if args.check and not __debug__:
        parser.error("run --check without -O")
    data = compute()
    print("G C P Q M:", G, C, P, Q, M)
    print("physical size, spatial lifts, angular lifts, expanded size:")
    for level in range(3):
        print(G*PREFIX[level]*EXTRA[level], *factors(level), Q*M)
    print("j k j/Q short and physical moduli")
    for j, k, short, physical in zip(data["j"], data["k"], data["short"], data["physical"]):
        print(j, k, j/Q, round(abs(short), 10), round(abs(physical), 10))
    for mode in MODES:
        power = abs(data[mode])**2
        cost = data["weight"]*power
        frac = data["j"] % Q != 0
        print(mode, "unweighted integer/fractional:", power[~frac].sum(), power[frac].sum())
        print(mode, "weighted integer/fractional/share:", cost[~frac].sum(),
              cost[frac].sum(), cost[frac].sum()/cost.sum())
    if args.check:
        check(data)
