"""§11.22. Shared physical directions, finite variances and origin ranks.

Run with Python 3.10+ and NumPy. K=0, nu=1 throughout. Every variance
is an exact integer numerator over DEN. Counts use no random sampling.
"""
from fractions import Fraction
from itertools import product
from math import comb

import numpy as np

from henon_anticorrelation import (
    LEVELS, M, X, layer_formula, omega, primes_after, refine,
)
from henon_deterministic import reference


RULES = ("0", "+", "-", "*", "opt")
MASK = {"+": 0xF, "-": 0x0, "*": 0x6}
PATHS = 256
DEN = M*M*PATHS


def families(cells, D):
    """One (left row, right row) for every position block and parent cell."""
    d = D//2
    order = np.argsort(cells.reshape(-1, d), axis=1)
    assert np.all(np.sort(cells.reshape(-1, d), axis=1) == np.arange(d))
    rows = order + np.arange(len(order))[:, None]*d
    return rows.reshape(-1, 2, d).transpose(0, 2, 1).reshape(-1, 2)


def relative_signs(pairs, D, rule):
    """One lambda per pair of families, using physical row positions."""
    assert D >= 4
    # Row of the even parent in each half. First quarter within that half
    # means the previous physical sign was positive.
    d = D//2
    i, j = ((pairs[::2] % d)//(d//2)).T
    if rule == "opt" and D >= 8:
        # Sort the two families' four rows in position order p0,p1,q0,q1.
        rows = np.sort(pairs.reshape(-1, 4), axis=1) % D
        assert np.all(rows//(D//4) == np.arange(4))
        k = ((rows//(D//8)) % 2) @ np.array([8, 4, 2, 1])
        mask = np.where(i != j, 0xAAFA, 0x20B2)
        return 2*((mask >> (15-k)) & 1)-1
    mask = MASK.get(rule, rule) if rule != "opt" else MASK["*"]
    signs = 2*((mask >> (3-2*i-j)) & 1)-1
    if rule in ("*", "opt"):
        assert np.array_equal(signs, -(1-2*i)*(1-2*j))
    return signs


def children(cells, pairs, D, swaps):
    """A zero physical bit sends the left row to the left child."""
    nxt = 2*cells
    nxt[pairs[:, 0]] += swaps
    nxt[pairs[:, 1]] += 1-swaps
    assert np.array_equal(nxt//2, cells)
    assert np.all(np.sort(nxt.reshape(-1, D), axis=1) == np.arange(D))
    return nxt


def origin_blocks(max_m=128):
    """Keep all reserved prime indices. Read eta only for fresh directions."""
    blocks = {1: {rule: np.array([0]) for rule in RULES}}
    last = 0
    for j in range(1, max_m.bit_length()):
        m = 2**j
        eta = np.array([sum(comb(omega(4*n+e), 2) for e in (-1, 1))
                        for n in range(m, 2*m)])
        primes = primes_after(max(8*m+1, m**4, last), j*m)
        last = primes[-1]
        raw = np.array([((p*r-1)//2) % 2
                        for p, r in zip(primes[::2], primes[1::2], strict=True)])
        blocks[m] = {}
        for rule in RULES:
            cells = np.zeros(m, dtype=np.int64)
            for level, bits in enumerate(raw.reshape(j, m//2), start=1):
                D = 2**level
                pairs = families(cells, D)
                stride = 1 if D == 2 or rule == "0" else 2
                left, right = pairs[::stride].T
                swaps = np.empty(m//2, dtype=np.int64)
                swaps[::stride] = bits[::stride] ^ (eta[left] < eta[right])
                if stride == 2:
                    lam = relative_signs(pairs, D, rule)
                    swaps[1::2] = swaps[::2] ^ (lam < 0)
                nxt = children(cells, pairs, D, swaps)
                if rule == "0":
                    assert np.array_equal(nxt, refine(cells, D, bits, eta))
                cells = nxt
            blocks[m][rule] = cells
    return blocks


def origin_counts(blocks, x):
    """Full reference counts at the supplied heights, including n=1."""
    x = np.asarray(x, dtype=np.int64)
    assert x.min() >= 1 and x.max() <= 2*max(blocks)
    totals = {rule: np.zeros_like(x) for rule in RULES}
    for m, ranks in blocks.items():
        k, bits = reference(m, np.arange(m, 2*m), x)
        whole = (k//m).sum(axis=1)
        for rule, order in ranks.items():
            totals[rule] += whole + bits[:, np.arange(m), order].sum(axis=1)
    return totals


def tree(rule):
    """Parent rows, lambda and children in parent-major enumeration order."""
    states = np.zeros((1, M), dtype=np.int64)
    for D in LEVELS:
        free = M//2 if D == 2 else M//4
        choices = np.array(list(product((0, 1), repeat=free)), dtype=np.int64)
        parents, signs, following = [], [], []
        for cells in states:
            pairs = families(cells, D)
            parents.append(pairs)
            if D == 2:
                switches = choices
            else:
                lam = relative_signs(pairs, D, rule)
                signs.append(lam)
                switches = np.empty((len(choices), M//2), dtype=np.int64)
                switches[:, ::2] = choices
                switches[:, 1::2] = choices ^ (lam < 0)
            following.extend(children(cells, pairs, D, b) for b in switches)
        states = np.array(following)
        assert len(np.unique(states, axis=0)) == len(states)
        for col in states.T:
            assert np.all(np.bincount(col) == len(states)//D)
        yield D, np.array(parents), np.array(signs), states
    assert states.shape == (PATHS, M)


def check_rule(bits, rule):
    """Verify §12.89 (6) conditionally, then check every terminal count."""
    initial = bits.sum(axis=(1, 2))[:, None]
    prev, layers = initial, []
    for D, pairs, lam, states in tree(rule):
        # All current means and each half difference are multiplied by M.
        means = D*bits.reshape(len(bits), M, D, M//D).sum(axis=-1)
        half = (means[:, :, ::2]-means[:, :, 1::2])//2
        a = np.arange(M//2) % (D//2)
        f = half[:, pairs[:, :, 0], a] - half[:, pairs[:, :, 1], a]
        predicted = (f*f).sum(axis=-1)
        if D > 2:
            predicted += (2*lam*f[:, :, ::2]*f[:, :, 1::2]).sum(axis=-1)
            assert np.array_equal(predicted,
                                  ((f[:, :, ::2]+lam*f[:, :, 1::2])**2).sum(axis=-1))
        current = sum(means[:, n, col] for n, col in enumerate(states.T))
        delta = current.reshape(len(bits), len(pairs), -1)-prev[:, :, None]
        assert np.all(delta.sum(axis=-1) == 0)
        assert np.array_equal((delta**2).sum(axis=-1), delta.shape[-1]*predicted)
        layers.append((PATHS//len(pairs))*predicted.sum(axis=1))
        prev = current
    assert np.array_equal(((prev-initial)**2).sum(axis=1), sum(layers))
    return np.array(layers)


def variance_experiment():
    """Key 0 (string) uses fresh signs. Integer keys 0..15 are truth tables."""
    _, bits = reference(M, np.arange(M, 2*M), X)
    layers = {"0": PATHS*np.array([layer_formula(bits, D)[0] for D in LEVELS])}
    for rule in (*range(16), "opt"):
        layers[rule] = check_rule(bits, rule)
    # The four-input law of the physical signs is unchanged by the rule.
    # Check its affine prediction independently at each layer and height.
    steps = [layers[1 << i]-layers[0] for i in range(4)]
    for mask in range(16):
        expected = layers[0]+sum(steps[i] for i in range(4) if mask & (1 << i))
        assert np.array_equal(layers[mask], expected)
        assert np.array_equal(layers[mask]+layers[15-mask], 2*layers["0"])
    for label, mask in MASK.items():
        layers[label] = layers[mask]
    return layers


def report(layers, blocks):
    base = layers["0"].sum(axis=0)
    print(f"M={M}, X=1..{X[-1]}, {PATHS} paths/table, denominator={DEN}")
    print("rule: smaller equal larger, mean variance, first min/max difference at X")
    for rule in ("0", *range(16), "opt"):
        values = layers[rule].sum(axis=0)
        diff = values-base
        name = f"0x{rule:X}" if isinstance(rule, int) else rule
        print(f"  {name:>3}: {(diff<0).sum():4} {(diff==0).sum():4} {(diff>0).sum():4}"
              f"   {Fraction(int(values.sum()), DEN*len(X))}"
              f"   X={X[diff.argmin()]},{X[diff.argmax()]}")
    response = [Fraction(int((layers[bit]-layers[0]).sum()), 2*DEN*len(X))
                for bit in (8, 4, 2, 1)]
    print("  mean correction per sign (++,+-,-+,--), times 131072:",
          [str(v*131072) for v in response])
    indices = {31, 63, 127, 255}
    for rule in RULES[1:]:
        diff = layers[rule].sum(axis=0)-base
        indices.update((diff.argmin(), diff.argmax()))
    for i in sorted(indices):
        print(f"X={X[i]}: layers and total")
        for rule in RULES:
            v = layers[rule][:, i]
            print(f"  {rule:>3}: {v.tolist()} sum={v.sum()}  64*variance={Fraction(int(v.sum()), PATHS)}")
    for m in (8, 16):
        print(f"origin M={m}")
        for rule in RULES:
            print(f"  {rule:>3}: {blocks[m][rule].tolist()}")
    x = np.array([16, 32, 64, 128, 256])
    print(f"origin X={x.tolist()}")
    counts = origin_counts(blocks, x)
    assert counts["0"].tolist() == [50, 120, 280, 655, 1489]
    for rule in RULES:
        print(f"  {rule:>3}: {counts[rule].tolist()}")


if __name__ == "__main__":
    report(variance_experiment(), origin_blocks())
