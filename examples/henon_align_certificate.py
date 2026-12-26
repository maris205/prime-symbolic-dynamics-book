"""§12.133. Variance gains. All comparisons use rational enclosures."""
from itertools import product
from functools import cache
from henon_shear_certificate import F, K0, A0, P
from henon_cross_certificate import angular
from henon_memory_certificate import angular as farther, spatial

MODES = tuple(product((0, 1), (1, -1), (1, -1)))
SIEVE = ((1, -1, -1), (0, 1, -1), (1, -1, -1))
WEIGHTS = (8, 6, 1)


@cache
def parts(mode):
    """First two entries cross layers; the third is within the receiving layer."""
    shift, e0, e1 = mode
    out = []
    for p, den, sibling in ((3, -64*K0, P[0]/4), (1, 24*A0, P[1]/4)):
        c = spatial(2, 4-p, shift)/den
        out.append((e0*angular(p)*c, e1*farther(p, 2)*c, e0*e1*sibling))
    return tuple(out)


def blend(rule, weights=WEIGHTS):
    return tuple(tuple(sum(w*parts(r)[i][j] for r, w in zip(rule, weights, strict=True))
                       /sum(weights) for j in range(3)) for i in range(2))


def gains(rule):
    return tuple(sum(row) for row in blend(rule))


def only_cross():
    return tuple(sum(row[:2]) for row in parts((1, -1, -1)))


def lower_of_two(x, y):
    if x.hi < y.lo:
        return x
    assert y.hi < x.lo
    return y


def positive(x):
    assert x.hi < 0 or x.lo > 0
    return x.lo > 0


def optimum():
    choices = []
    for rule in product(MODES, repeat=3):
        data = blend(rule)
        total = tuple(sum(row) for row in data)
        cross = tuple(sum(row[:2]) for row in data)
        both = all(map(positive, total))
        co = all(map(positive, cross))
        choices.append((rule, lower_of_two(*total), both, co))
    assert len(choices) == 512
    for required in (False, True):
        subset = [r for r in choices if not required or r[3]]
        winner, best, _, _ = max(subset, key=lambda x: x[1].lo)
        second = max(x[1].hi for x in subset if x[0] != winner)
        assert best.lo > second
        if required:
            assert winner == SIEVE
        print("cross constraint", required, "eligible", len(subset), "double gain",
              sum(x[2] for x in subset), "best", winner,
              "next upper in 1e-12", -((-second)*10**12//1))
        show("gains", gains(winner))
        show("cross", tuple(sum(row[:2]) for row in blend(winner)))


def show(label, xs):
    print(label, *(x.bounds() for x in xs))
    assert all(x.hi-x.lo < F(1, 10**23) for x in xs)


def report():
    print("Rational bounds times 10^12, gains are fractions.")
    for r in MODES:
        show(str(r), tuple(sum(row) for row in parts(r)))
    optimum()
    for k, row in enumerate(blend(SIEVE)):
        show(("point", "window")[k], row)
        show("cross, total", (sum(row[:2]), sum(row)))
    show("two sources (no same-layer term)", only_cross())
    show("base", (K0, A0))
    x, y = gains(SIEVE)
    show("updated", (K0*(1-x), A0*(1-y)))
    assert all(0 < v.lo < v.hi < 1 for v in (x, y, *only_cross()))
    # Changing the doubly hit label to the one-hit state.
    show("collapse hits", gains((SIEVE[0], SIEVE[1], SIEVE[1])))


if __name__ == "__main__":
    report()
