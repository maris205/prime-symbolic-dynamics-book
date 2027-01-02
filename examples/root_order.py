"""Root packet order on a balanced physical mask and a 12-shift polynomial.

Finite nonmultiples use 1 <= k <= 4H and all nonzero signed spatial modes.
The coefficient is for one angular side before the outer cosine factor.
Independent permutations use reproducible fair bits in each packet.
"""
from argparse import ArgumentParser
from math import gcd, sqrt
from random import Random
import numpy as np

G, COUNT = 17, 5
H_VALUES = (5, 11, 23, 43, 83, 163)
TRIALS, SEED, CYCLES = 12, 2026, 4
ETA = np.array([1, 5, 11, 19, 0])/29
TAPS = (0, 2, 8, 14, 20, 26, 1, 11, 21, 3, 13, 23)


def wave(x):
    return np.exp(2j*np.pi*x)


def split_pairs(roots, bit):
    """Split each sorted adjacent pair. Give the final odd root to the left."""
    if len(roots) < 2:
        return roots
    left, right = [], []
    for i in range(0, len(roots)-1, 2):
        b = bit()
        left.append(roots[i+b])
        right.append(roots[i+1-b])
    if len(roots) % 2:
        left.append(roots[-1])
    return split_pairs(left, bit)+split_pairs(right, bit)


def columns(h):
    """nH ones in GH positions. Rows are consecutive active ranks."""
    s = np.arange(1, G*h+1)
    return np.flatnonzero(s*COUNT//G > (s-1)*COUNT//G).reshape(COUNT, h)


def shifts():
    return wave(-np.outer(np.arange(30), TAPS)/30).sum(axis=1)


def physical(order):
    """Fourier transform on half-cells, including empty columns."""
    h = order.shape[1]
    period = G*h
    pos = columns(h)
    j = np.arange(period)
    j[j > period//2] -= period
    spatial = (np.abs(j[1:])/period)**(-1.5)
    half = wave(-.5*j/period)
    cost = packet_error = multiple_error = 0.
    probe = 0j
    for start in range(1, CYCLES*h+1, 64):
        k = np.arange(start, min(start+64, CYCLES*h+1))
        phases = k[:, None, None]*((ETA[:, None]+order)/h)
        values = wave(phases)
        table = np.zeros((len(k), period), dtype=complex)
        table[:, pos] = values
        coeff = np.fft.fft(table, axis=1)*half/period
        nz = k % h != 0
        if np.any(nz):
            packet_error = max(packet_error, np.max(abs(values[nz].mean(axis=2))))
            power = np.sum(abs(coeff[nz, 1:])**2*spatial, axis=1)
            cost += np.sum(k[nz]**(-1.5)*power)
        if np.any(~nz):
            base = np.zeros_like(table[~nz])
            base[:, pos] = wave((k[~nz]//h)[:, None, None]*ETA[None, :, None])
            ref = np.fft.fft(base, axis=1)*half/period
            multiple_error = max(multiple_error, np.max(abs(coeff[~nz]-ref)))
        if start == 1:
            probe = coeff[0, 1]
    return dict(cost=cost, packet=packet_error, multiple=multiple_error, probe=probe)


def compute():
    rows = []
    for h in H_VALUES:
        rng = Random(SEED+h)
        ordered = physical(np.tile(np.arange(h), (COUNT, 1)))
        runs = []
        for _ in range(TRIALS):
            order = np.array([split_pairs(list(range(h)), lambda: rng.getrandbits(1))
                              for _ in range(COUNT)])
            if not runs:
                example = order.copy()
            runs.append(physical(order))
        costs = np.array([z["cost"] for z in runs])
        rows.append(dict(h=h, ordered=ordered["cost"], mean=costs.mean(),
                         low=costs.min(), high=costs.max(), example=example,
                         probe=runs[0]["probe"],
                         packet=max(z["packet"] for z in [ordered]+runs),
                         multiple=max(z["multiple"] for z in [ordered]+runs)))
    return rows


def check(rows):
    for row in rows:
        h = row["h"]
        assert gcd(G, h) == 1 and G*h % 2 == 1
        np.testing.assert_array_equal(np.sort(row["example"], axis=1),
                                      np.tile(np.arange(h), (COUNT, 1)))
        assert max(row["packet"], row["multiple"]) < 1.e-11
        assert abs(row["probe"]) > 1.e-10
        # An independent direct half-grid sum at k = j = 1.
        main = wave((ETA[:, None]+row["example"])/h-(columns(h)+.5)/(G*h))
        assert abs(row["probe"]-main.sum()/(G*h)) < 1.e-13
        assert 0 < row["low"] <= row["mean"] <= row["high"]
    # For H=5 check both signed modes and all k in the plotted range
    # independently of the FFT implementation.
    h = H_VALUES[0]
    j = np.arange(1, G*h//2+1)
    k = np.arange(1, CYCLES*h+1)
    k = k[k % h != 0]
    angles = ((rows[0]["example"]+ETA[:, None])/h).ravel()
    space = (columns(h).ravel()+.5)/(G*h)
    cost = 0.
    for sign in (1, -1):
        coeff = wave(k[:, None]*angles) @ wave(-sign*space[:, None]*j)/(G*h)
        cost += np.sum(abs(coeff)**2*(k[:, None]*j/(G*h))**(-1.5))
    direct = physical(rows[0]["example"])["cost"]
    assert abs(cost-direct) < 1.e-12
    p = shifts()
    primitive = [j for j in range(30) if gcd(j, 30) == 1]
    assert len(set(TAPS)) == 12
    assert sum((-1)**u for u in TAPS) == 0
    assert p[0] == 12 and abs(p[15]) < 1.e-12
    np.testing.assert_allclose(p[primitive], 1, atol=1.e-12, rtol=0)
    # Exact check at primitive roots: the nonconstant powers are one
    # complete five-cycle and two complete three-cycles.
    assert set(TAPS[1:]) == ({2+6*t for t in range(5)} |
                             {i+10*t for i in (1, 3) for t in range(3)})
    print("H=5 direct/FFT error:", abs(cost-direct))
    print("primitive j, max |P-1|:", primitive, max(abs(p[primitive]-1)))
    print("Checks passed.")


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    if args.check and not __debug__:
        parser.error("run --check without -O")
    rows = compute()
    print("G n trials cycles:", G, COUNT, TRIALS, CYCLES)
    print("H sorted recursive_mean min max mean/(sqrt(p) log(2H))")
    for row in rows:
        print(row["h"], row["ordered"], row["mean"], row["low"], row["high"],
              row["mean"]/(sqrt(COUNT/G)*np.log(2*row["h"])))
    print("max packet / multiple errors:",
          max(r["packet"] for r in rows), max(r["multiple"] for r in rows))
    example = rows[2]
    print("H, first packet, |Z(1,1)|:", example["h"], example["example"][0],
          abs(example["probe"]))
    print("P(1), P(-1):", shifts()[[0, 15]])
    if args.check:
        check(rows)
