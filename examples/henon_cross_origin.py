"""Two successive sieve layers, two-channel reference spectrum, K=0, nu=1.

Run with Python 3.10+ and NumPy. The fair packet check enumerates all
coarse words at d=4, with the preceding ranks fixed. The origin experiment
instead fixes every prime hole. Neither calculation estimates an asymptote.
"""
from itertools import combinations, product
from math import comb

import numpy as np

from henon_anticorrelation import omega, primes_after, refine
from henon_deterministic import reference
from henon_sharing import children, families
from henon_shear import direct_count


RULES = ("ind", "P", "S")


def reuse(signs, rule):
    """Input shape (packets, 2, d), left side x first, then right side y.

    Output order is packet, parent a, child j. A positive physical sign
    sends the left row into the left child regardless of sieve ranking.
    """
    packets, sides, d = signs.shape
    assert sides == 2 and d >= 4 and d % 2 == 0 and rule in ("P", "S")
    a, j = np.arange(d)[:, None], np.arange(2)
    e = (a+j-1) % d
    b = (a+2*j-1) % d
    side = e % 2
    same = (rule == "S") & (j == 0) & (side == 0)
    target = np.where(same, side, 1-side)
    z = (1-2*j)*(1-2*side)*signs[:, side, b]*signs[:, target, a]
    assert z.shape == (packets, d, 2)
    return z


def origin_blocks():
    """Generate ranks up to M=256. Unused fine prime pairs stay reserved."""
    blocks = {1: {rule: np.array([0]) for rule in RULES}}
    last = 0
    for depth in range(1, 9):
        m = 2**depth
        hits = np.array([sum(comb(omega(4*n+e), 2) for e in (-1, 1))
                         for n in range(m, 2*m)])
        primes = primes_after(max(8*m+1, m**4, last), depth*m)
        last = primes[-1]
        bits = np.array([((p*r-1)//2) % 2
                         for p, r in zip(primes[::2], primes[1::2], strict=True)])
        layers = bits.reshape(depth, m//2)
        blocks[m] = {}
        for rule in RULES:
            cells = np.zeros(m, dtype=np.int64)
            pending = None
            for ell, layer in enumerate(layers, 1):
                D = 2**ell
                pairs = families(cells, D)
                if pending is None:
                    left, right = pairs.T
                    swaps = layer ^ (hits[left] < hits[right])
                    if rule != "ind" and ell % 2 and ell < depth and D//2 >= 4:
                        signs = (1-2*swaps).reshape(-1, 2, D//2)
                        pending = reuse(signs, rule)
                else:
                    assert ell % 2 == 0 and D == 4*pending.shape[1]
                    # The sign is already physical. Do not sort these rows again.
                    swaps = (pending.ravel() < 0).astype(np.int64)
                    pending = None
                nxt = children(cells, pairs, D, swaps)
                if rule == "ind":
                    assert np.array_equal(nxt, refine(cells, D, layer, hits))
                cells = nxt
            assert pending is None
            blocks[m][rule] = cells
            if m < 16:
                assert np.array_equal(cells, blocks[m]["ind"])
    return blocks


def walsh_check(prefix, rule):
    """Check all 64 x 64 covariances for arbitrary tables on 16 x 4 cells.

    Columns index a row and one of its four possible grandchildren. A, B
    are the coarse and fine increments of the corresponding indicator,
    multiplied by four. The expected mixed matrix has one signed outer
    product for every donor. Masks are built separately in edge order.
    """
    d = 4
    seeds = np.array(list(product((-1, 1), repeat=2*d)), dtype=np.int64)
    paths = len(seeds)
    pairs = families(prefix, 2*d)
    signs = seeds.reshape(paths, 2, d)
    z = reuse(signs, rule)
    ranks = []
    for coarse, fine in zip(seeds, z, strict=True):
        mid = children(prefix, pairs, 2*d, (1-coarse)//2)
        final = children(mid, families(mid, 4*d), 4*d, (1-fine.ravel())//2)
        assert np.array_equal(final//4, prefix)
        ranks.append(final % 4)
    selected = np.array(ranks)[:, :, None]
    label = np.arange(4)
    exact = (selected == label).reshape(paths, -1)
    assert np.all(exact.sum(axis=0) == paths//4)
    A = 2*(selected//2 == label//2).reshape(paths, -1)-1
    B = 4*exact-1-A
    assert np.all(A.sum(axis=0) == 0) and np.all(B.sum(axis=0) == 0)

    # Basis responses H (coarse), C and D (constant and linear parts of
    # the two finer differences). All entries are integers at this scale.
    dim = 16*4
    H = np.zeros((2, d, dim), dtype=np.int64)
    C = np.zeros((d, 2, dim), dtype=np.int64)
    D = np.zeros((2, d, 2, dim), dtype=np.int64)
    for side, a in product(range(2), range(d)):
        for i, row in enumerate(pairs[side*d+a]):
            H[side, a, 4*row:4*row+4] = (1-2*i)*np.array([1, 1, -1, -1])
            for j in range(2):
                k = 4*row+2*j
                C[a, j, k:k+2] = (1-2*side)*np.array([1, -1])
                D[side, a, j, k:k+2] = (1-2*i)*np.array([1, -1])

    def gram(table):
        flat = table.reshape(-1, dim)
        return flat.T @ flat

    mixed = np.zeros((dim, dim), dtype=np.int64)
    characters = []
    for edge in range(d):
        side = edge % 2
        for j in range(2):
            b, a = (edge+j) % d, (edge+1-j) % d
            target = side if rule == "S" and j == 0 and side == 0 else 1-side
            donor, own = signs[:, side, b], signs[:, target, a]
            assert np.array_equal(z[:, a, j], (-1)**(side+j)*donor*own)
            characters.extend([donor, donor*own, donor*signs[:, 0, a]*signs[:, 1, a]])
            mixed += (-1)**(side+target)*np.outer(H[side, b], D[target, a, j])
    chars = np.array(characters)
    assert np.all(chars.sum(axis=1) == 0)
    assert np.array_equal(chars @ chars.T, paths*np.eye(6*d, dtype=np.int64))
    assert np.array_equal(A.T @ A, paths*gram(H))
    assert np.array_equal(B.T @ B, paths*(gram(C)+gram(D)))
    assert np.array_equal(A.T @ B, paths*mixed)
    print(rule, "d=4 paths", paths, "hits per row and grandchild", paths//4,
          "orthogonal fine characters", len(chars), "mixed nonzeros", np.count_nonzero(mixed))

    # Contract the same matrices on finite spectral rows at integer heights.
    x = np.arange(1, 513)
    _, bits = reference(16, np.arange(16, 32), x)
    table = bits[:, np.arange(16)[:, None], 4*prefix[:, None]+label].reshape(len(x), dim)
    u, v = table @ A.T, table @ B.T
    cov16 = (table*(table @ mixed)).sum(axis=1)
    assert np.array_equal((u*v).sum(axis=1), paths*cov16)
    histogram = tuple(np.count_nonzero(np.sign(cov16) == k) for k in (-1, 0, 1))
    assert histogram == {"P": (55, 402, 55), "S": (52, 408, 52)}[rule]
    print(rule, "mixed signs (-,0,+)", *histogram)
    for k in (cov16.argmin(), cov16.argmax()):
        print(rule, "X", x[k], "16 times (coarse variance, fine variance, covariance)",
              (u[k] @ u[k])//paths, (v[k] @ v[k])//paths, cov16[k])


def origin_counts(blocks):
    """Compare the rank-table and integer-endpoint counts for every height."""
    x = np.arange(1, 513, dtype=np.int64)
    counts = {rule: np.zeros_like(x) for rule in RULES}
    for m, ranks in blocks.items():
        assert 16*m*m*(len(x)*8*m)**2 < 2**63
        for heights in np.split(x, 16):
            k, bits = reference(m, np.arange(m, 2*m), heights)
            whole = (k//m).sum(axis=1)
            for rule, order in ranks.items():
                values = whole + bits[:, np.arange(m), order].sum(axis=1)
                direct = [direct_count(m, order, int(t)) for t in heights]
                assert np.array_equal(values, direct)
                counts[rule][heights-1] += values
    sample = {16, 32, 64, 128, 188, 256, 384, 512}
    for r, s in combinations(RULES, 2):
        diff = x[counts[r] != counts[s]]
        assert (len(diff), diff[0]) == {
            ("ind", "P"): (342, 39), ("ind", "S"): (360, 39), ("P", "S"): (238, 41)
        }[r, s]
        print(r, "vs", s, "different heights", len(diff), "first six", diff[:6].tolist())
        t = int(diff[0])
        sample.add(t)
        crossed = []
        for m, ranks in blocks.items():
            k, bits = reference(m, np.arange(m, 2*m), np.array([t]))
            for row, (a, b) in enumerate(zip(ranks[r], ranks[s], strict=True)):
                if bits[0, row, a] != bits[0, row, b]:
                    crossed.append((m+row, a, b, k[0, row]))
                    print("X", t, "n", m+row, "ranks", a, b, "k", k[0, row])
        assert crossed == ([(16, 9, 8, 23)] if r == "ind" else [(18, 13, 12, 19)])
    print("X", *RULES)
    for t in sorted(sample):
        print(t, *(counts[rule][t-1] for rule in RULES))
    return counts


if __name__ == "__main__":
    blocks = origin_blocks()
    for rule in RULES:
        print(rule, "M=16 origin ranks", blocks[16][rule].tolist())
        assert np.array_equal(blocks[16][rule]//4, blocks[16]["ind"]//4)
    for rule in ("P", "S"):
        walsh_check(blocks[16]["ind"]//4, rule)
    origin_counts(blocks)
