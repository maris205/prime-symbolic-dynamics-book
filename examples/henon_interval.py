"""§11.21. Window increments, quadratic potential and linked feedback.

Run with Python 3.10+ and NumPy. Integer arithmetic is used for all counts,
coefficient identities and moment comparisons. The plotted smooth main term
is not used to identify coincident counts or to maximize a count difference.
"""
from contextlib import redirect_stdout
from io import StringIO
from itertools import product
from math import comb

import numpy as np

from henon_anticorrelation import layer_formula, omega, origin_blocks, primes_after, refine
from henon_deterministic import reference


X = np.arange(126, dtype=np.int64)
CUBES = np.array([1, 8, 27, 64, 125])
BATCH = (4, 8)
MAX_M = 32
LEFT, RIGHT = np.triu_indices(len(X), 1)
H = RIGHT - LEFT


def tables():
    """K=0, nu=1. The first omitted speed m_64 exceeds 125."""
    assert 4*MAX_M-1 > X[-1]
    with redirect_stdout(StringIO()):
        blocks = origin_blocks(MAX_M)
    g = {}
    for m in blocks:
        k, bits = reference(m, np.arange(m, 2*m), X)
        g[m] = k[:, :, None]//m + bits.astype(np.int64)
        assert np.all(np.diff(g[m], axis=0) >= 0)
    return g, {m: pair[0] for m, pair in blocks.items()}


def origin_data():
    """Recreate the scheduled origin signs; family order within a level is fixed."""
    eta, sigma = {}, {}
    last = 0
    for m in (2, *BATCH):
        j = m.bit_length()-1
        eta[m] = [sum(comb(omega(4*n+s), 2) for s in (-1, 1))
                  for n in range(m, 2*m)]
        primes = primes_after(max(8*m+1, m**4, last), m*j)
        last = primes[-1]
        bits = [((p*r-1)//2) % 2 for p, r in zip(primes[::2], primes[1::2])]
        sigma[m] = np.array(bits).reshape(j, m//2)
    return eta, sigma


def families(cells, D):
    """Indices in the concatenated array of active rows, in family order."""
    d, offset, groups = D//2, 0, []
    for m in BATCH:
        if m < D:
            continue
        for start in range(0, m, D):
            for a in range(d):
                pair = [offset+i for i in range(start, start+D) if cells[m][i] == a]
                assert len(pair) == 2
                groups.append(pair)
        offset += m
    k = len(groups)//2
    return np.array([groups[i] + groups[-i-1] for i in range(k)])


def step(cells, D, signs, eta, sigma):
    """Mirror the signs over all families of the active batch, across m."""
    flips = [int(s < 0) for s in signs]
    flips += flips[::-1]
    offset, out = 0, cells.copy()
    for m in BATCH:
        if m >= D:
            origin = sigma[m][D.bit_length()-2]
            flags = origin ^ flips[offset:offset+m//2]
            out[m] = refine(cells[m], D, flags, eta[m])
            offset += m//2
    assert offset == len(flips)
    return out


def enumerate_paths(g, origin, verify=None):
    """All 3+3+2 shared signs; other batches keep the natural angles."""
    eta, sigma = origin_data()
    states = [((), {m: np.zeros(m, dtype=np.int64) for m in BATCH})]
    for D in (2, 4, 8):
        following = []
        for path, cells in states:
            groups = families(cells, D)
            children = [(s, step(cells, D, s, eta, sigma))
                        for s in product((1, -1), repeat=len(groups))]
            if verify is not None:
                verify(D, cells, groups, children)
            following.extend((path+s, out) for s, out in children)
        states = following
    assert len(states) == 256
    assert all(np.array_equal(states[0][1][m], origin[m]) for m in BATCH)
    ranks = np.array([np.concatenate([state[m] for m in BATCH]) for _, state in states])
    assert len(np.unique(ranks, axis=0)) == len(states)
    fixed = sum(g[m][:, np.arange(m), origin[m]].sum(axis=1)
                for m in origin if m not in BATCH)
    counts = np.array([fixed + sum(g[m][:, np.arange(m), state[m]].sum(axis=1)
                                    for m in BATCH) for _, state in states])
    return [path for path, _ in states], ranks, counts


def endpoint_match(counts):
    """Maximize the interior gap for solutions agreeing at all five cubes."""
    i, j = np.triu_indices(len(counts), 1)
    cubes = counts[:, CUBES]
    eq = np.all(cubes[i] == cubes[j], axis=1)
    i, j = i[eq], j[eq]
    dist = abs(counts[i]-counts[j])
    peak = dist.max()
    u, t = np.nonzero(dist == peak)
    maxima = [dist[:, a:b].max() for a, b in zip(CUBES[:-1], CUBES[1:])]
    print("maximum gaps inside successive cube intervals:", [int(t) for t in maxima])
    k = u[0]
    print(f"pairs with identical counts at all cubes={len(i)},"
          f" max difference={peak}, number of maximizing pairs={len(set(u))}")
    for v, x in zip(u, t):
        print(f"  #{i[v]} vs #{j[v]} at X={x}")
    return i[k], j[k], t[0]


def potential(m, q):
    """q² V(m/q) with V(t)=t(2-t)."""
    return m*(2*q-m)


def initial_bound(g):
    """Check the initial potential on all 7,875 intervals, across all blocks."""
    q = MAX_M
    mean = np.zeros_like(X)
    start = np.zeros_like(H)
    for m, data in g.items():
        mean += (q//m)*data.sum(axis=(1, 2))
        for j in range(0, len(H), 256):
            batch = slice(j, j+256)
            shell = data[RIGHT[batch]]-data[LEFT[batch]]
            base = shell.min(axis=2)
            assert base.min() >= 0 and np.all(shell.max(axis=2)-base <= 2)
            residual = (q//m)*shell.sum(axis=2) - q*base
            start[batch] += potential(residual, q).sum(axis=1)
    unit = np.diff(mean)
    assert np.all((start >= 0) & (start <= 2*q*(mean[RIGHT]-mean[LEFT])))
    assert np.all(start <= 2*q*H*unit.max())
    # Locate a candidate with floats, then certify the maximum with integers.
    peak = np.argmax(start/H)
    assert np.all(start*H[peak] <= start[peak]*H)
    print(f"q={q}, intervals={len(H)}, maximum q times unit mean={unit.max()}"
          f" at ({unit.argmax()},{unit.argmax()+1}]")
    print(f"max V_start/h={start[peak]}/{q*q*H[peak]}"
          f" on ({LEFT[peak]},{RIGHT[peak]}]")


def prepare_checks(g):
    """Exact potential identities for the linked M=4,8 batch on every shell."""
    q = max(BATCH)
    by_cell = {}
    for m in BATCH:
        y = g[m][RIGHT] - g[m][LEFT]
        y -= y.min(axis=2, keepdims=True)
        for j in range(m.bit_length()):
            d = 2**j
            by_cell[m, d] = (q*d//m)*y.reshape(len(H), m, d, m//d).sum(axis=3)

    def read(D, d, state):
        return np.concatenate([by_cell[m, d][:, np.arange(m), state[m]]
                               for m in BATCH if m >= D], axis=1)

    checked = [0, 0]

    def verify(D, cells, groups, children):
        mid = read(D, D//2, cells)
        up = read(D, D, children[0][1])
        down = read(D, D, children[-1][1])
        assert np.array_equal(up+down, 2*mid)
        u = up-mid
        drift = (2*q-2*mid)*u
        v = potential(mid, q)
        for sign, child in [(1, up), (-1, down)]:
            assert np.array_equal(potential(child, q), v-u*u+sign*drift)
        # Capital F and C store q*f_i and q²*d_i respectively.
        F = u[:, groups].sum(axis=2)
        C = drift[:, groups].sum(axis=2)
        A = (u*u).sum(axis=1)
        assert np.max(abs(F)) <= 4*q and np.max(abs(C)) <= 8*q*q
        ff, cc, fc = ((F*F).sum(axis=1), (C*C).sum(axis=1), (F*C).sum(axis=1))
        assert np.all(ff <= 4*A) and np.all(cc <= 16*q*q*A)
        for signs, state in children:
            actual = read(D, D, state)
            assert np.array_equal((actual-mid).sum(axis=1), F @ signs)
            assert np.array_equal((potential(actual, q)-v).sum(axis=1), C @ signs - A)

        # §12.80 (11), after dividing by lambda² and multiplying by 4*h*q^4.
        # The two signs give core ± 8*q*sqrt(h)*fc. Both are <= 2*core.
        # Here q=8, h<=125 and there are at most three coefficients.
        # core < 4e8, so even its square fits in a signed 64-bit integer.
        core = 16*H*q*q*ff + cc
        assert np.all(64*q*q*H*fc*fc <= core*core)
        assert np.all(2*core <= (128*H+32)*q*q*A)
        assert np.all((128*H+32)*q*q*A <= 160*H*q*q*A)
        # lambda <= 1/256 and K=64 give |a_i| <= 1/16.
        assert np.all(4*q*abs(F) + abs(C) <= 64*q*q)
        if checked[0] == 0:
            for a, b in [(64, 88), (64, 125), (87, 88)]:
                k = np.flatnonzero((LEFT == a) & (RIGHT == b))[0]
                print(f"D={D}, ({a},{b}], scaled by q={q}: m={mid[k].tolist()}"
                      f" u={u[k].tolist()} F={F[k].tolist()} C={C[k].tolist()} A={A[k]}")
        checked[0] += 1
        checked[1] += len(children)

    return verify, checked


def interval_variance(g):
    """Independent fair family exchanges, without linked feedback."""
    widths = np.array([1, 2, 4, 8, 16, 32, 61])
    scale = MAX_M**2
    exchange = np.zeros_like(widths)
    independent = np.zeros_like(widths)
    for m, data in g.items():
        if m == 1:
            continue
        y = data[64+widths]-data[64]
        layers = [layer_formula(y, 2**j) for j in range(1, m.bit_length())]
        a, b = np.array(layers).sum(axis=0)
        direct = (m*(y*y).sum(axis=2) - y.sum(axis=2)**2).sum(axis=1)
        assert np.array_equal(b, direct) and np.all((0 <= a) & (a <= 2*b))
        exchange += (scale//(m*m))*a
        independent += (scale//(m*m))*b
    print(f"interval (64,64+h], common denominator {scale}")
    print(f"  h={widths.tolist()}\n  exchange={exchange.tolist()}"
          f"\n  independent={independent.tolist()}")
    return widths, exchange, independent


def experiment():
    g, origin = tables()
    initial_bound(g)
    verify, checked = prepare_checks(g)
    paths, ranks, counts = enumerate_paths(g, origin, verify)
    assert checked == [73, 328]
    print(f"{checked[0]} parent states, {checked[1]} transitions per interval")
    print(f"distinct cube-count vectors={len(np.unique(counts[:, CUBES], axis=0))}")
    i, j, t = endpoint_match(counts)
    for k in (i, j):
        signs = ''.join('+' if s == 1 else '-' for s in paths[k])
        print(f"  #{k} signs={signs}, ranks={ranks[k].tolist()},"
              f" counts={counts[k,CUBES].tolist()}, N({t})={counts[k,t]}")
    return counts[[i, j]], t, interval_variance(g)


if __name__ == "__main__":
    experiment()
