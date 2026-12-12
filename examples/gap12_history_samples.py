"""Section 6.11. Finite histories for the two exclusive return events in W2."""

import numpy as np

from gap12_critical_word import SWITCH, WORD_SPLIT
from gap12_matched_freeze import history, step
from gap12_triplet_profile import exclusive_visits
from nonautonomous_prime_gaps import SEEDS, START, UC, WINDOWS


LO, HI = WINDOWS[1]
RADIUS = 0.54
STRATA = 224
X_CELLS = 16_384
RANDOM_SEED = 20261212
DISPLAY = (*range(17), 20, 24, 32, 64, 128, 256)
TAIL = tuple(range(225, 257))
HISTORIES = sorted(set(DISPLAY) | set(TAIL))
MAX_K = max(HISTORIES)


def events(now, two, six, twelve):
    pair = now & two
    return pair, pair & twelve & ~six, pair & six & ~twelve


def partition(visits, past_word, central, magnitude):
    """Split by the five-sign word B and compare with |x_(n-12)| <= .01."""
    pair, plus, minus = visits
    assert not np.any(pair & central & ~past_word)
    assert not np.any(minus & past_word)
    counts = np.array([[np.count_nonzero(event & mask) for event in visits]
                       for mask in (past_word, ~past_word, central)])
    sides = np.array([np.count_nonzero(plus & past_word & mask)
                      for mask in (magnitude < .31, magnitude > .31)])
    assert sides.sum() == counts[0, 1]
    return counts, sides


def historical_partition(path, lo, hi):
    def x(lag):
        return path[lo - START + lag:hi - START + lag]

    visits = events(x(0) < 0, x(2) < 0, x(6) < 0, x(12) < 0)
    past_word = (x(-8) > 0) & (x(-6) > 0) & (x(-4) > 0) & (x(-2) > 0)
    assert np.all(x(-10)[visits[0] & past_word] < 0)
    counts, sides = partition(visits, past_word, np.abs(x(-12)) <= .01, -x(0))
    selected = past_word & visits[1]
    assert np.all(x(4)[selected] < 0) and np.all(x(6)[selected] > 0)
    near = selected & (x(8) < 0)
    assert np.array_equal(near, selected & (-x(0) < .31))
    words = np.array([np.count_nonzero(near & (x(10) < 0)),
                      np.count_nonzero(near & (x(10) > 0))])
    assert words.sum() == sides[0]
    return counts, sides, words


def show_partition(label, counts, sides):
    print(f"{label}: B and E+ split at magnitude .31:", sides.tolist())
    total = counts[0] + counts[1]
    for group, values in zip(("B", "outside B", "central", "all"), (*counts, total)):
        print(f"  {group:10s} {values.tolist()}   rates {rates(values)}")
    print("  Delta minus Delta outside B:", rates(total)[-1] - rates(counts[1])[-1])


def historical_reference(params):
    """Compare the full window with the reading windows shifted by 2k."""
    signs = []
    breaks = (LO, SWITCH, WORD_SPLIT, HI)
    branch = np.zeros((3, 3, 3), dtype=np.int64)
    sides = np.zeros((3, 2), dtype=np.int64)
    words = np.zeros((3, 2), dtype=np.int64)
    for seed in SEEDS:
        path = history(params, seed)
        signs.append(path < 0)
        # C and the past word B cannot occur together in the first window.
        early, _, _ = historical_partition(path, *WINDOWS[0])
        assert early[0, 0] == 0
        for i, (lo, hi) in enumerate(zip(breaks, breaks[1:])):
            counts, split, word_counts = historical_partition(path, lo, hi)
            branch[i] += counts
            sides[i] += split
            words[i] += word_counts
    assert sides[0, 0] == 0 and words[1, 1] == 0
    print("Historical W1 has no C with B.")
    show_partition("Historical W2", branch.sum(axis=0), sides.sum(axis=0))
    show_partition(f"n < {SWITCH}", branch[0], sides[0])
    show_partition(f"n >= {SWITCH}", branch[1:].sum(axis=0), sides[1:].sum(axis=0))
    for i, (lo, hi) in enumerate(zip(breaks, breaks[1:])):
        print(f"[{lo}, {hi}): near words (minus, plus) {words[i].tolist()}, "
              f"far {sides[i, 1]}, B and C {branch[i, 0, 0]}")
    # The sign arrays use index zero for START.
    full = exclusive_visits(signs, LO - START, HI - START)
    assert np.array_equal(full, branch[:, :2].sum(axis=(0, 1)))
    counts = []
    for k in HISTORIES:
        left = exclusive_visits(signs, LO - START, LO - START + 2 * k)
        right = exclusive_visits(signs, HI - START - 2 * (MAX_K - k), HI - START)
        counts.append(full - left - right)
    return full, np.array(counts)


def rates(counts):
    pair, plus, minus = np.moveaxis(counts, -1, 0)
    assert np.all(pair > 0)
    return np.stack((plus / pair, minus / pair, (plus - minus) / pair), axis=-1)


def one_start(m, params, rng):
    """Use one randomized point per x-cell and the same orbit for both laws."""
    size = X_CELLS
    z = (np.arange(size) + rng.random(size)) * (2.0 / size) - 1.0
    x = RADIUS * z
    central = np.abs(x) <= .01
    past_word = np.ones(size, dtype=bool)
    weights = 0.5 + 1.5 * z**2
    counts = np.empty((len(HISTORIES), 2, 3))
    # At time m+2j, the seven latest even signs cover k=j-6 through k+6.
    signs = np.empty((7, size), dtype=bool)
    signs[0] = x < 0
    pos = 0
    for j in range(1, MAX_K + 7):
        index = m - START + 2 * (j - 1)
        x = step(step(x, params[index]), params[index + 1])
        signs[j % 7] = x < 0
        if j == 1:
            first_negative = x < 0
        elif j <= 5:
            past_word &= x > 0
        elif j == 6:
            magnitude = -x
        k = j - 6
        if k != HISTORIES[pos]:
            continue
        visits = events(signs[k % 7], signs[(k + 1) % 7], signs[(k + 3) % 7], signs[j % 7])
        if k == 6:
            assert np.all(first_negative[visits[0] & past_word])
            branch, sides = partition(visits, past_word, central, magnitude)
        for col, event in enumerate(visits):
            counts[pos, 0, col] = np.count_nonzero(event)
            counts[pos, 1, col] = np.sum(weights * event)
        pos += 1
    assert pos == len(HISTORIES)
    return counts, branch, sides


def replicate(params, seed):
    """Sample the same number of initial states in each equal time stratum."""
    rng = np.random.default_rng(seed)
    width, remainder = divmod(HI - LO - 2 * MAX_K, STRATA)
    assert remainder == 0
    starts = LO + width * np.arange(STRATA) + rng.integers(width, size=STRATA)
    counts = np.zeros((len(HISTORIES), 2, 3))
    branch = np.zeros((3, 3), dtype=np.int64)
    sides = np.zeros(2, dtype=np.int64)
    for m in starts:
        values, by_word, by_side = one_start(m, params, rng)
        counts += values
        branch += by_word
        sides += by_side
    assert np.array_equal(counts[HISTORIES.index(6), 0], branch[:2].sum(axis=0))
    return counts, branch, sides


def main():
    params = UC - 1.0 / np.log(np.arange(START, HI + 12) + 2.0)**2
    full, matched = historical_reference(params)
    print("Three seeds in W2, counts (C,E+,E-):", full.tolist())
    print("Historical P(+|C), P(-|C), Delta:", rates(full))
    print("Max absolute historical change from narrowing to matching windows:",
          np.abs(rates(matched) - rates(full)).max(axis=0))
    seeds = np.random.SeedSequence(RANDOM_SEED).spawn(2)
    samples = [replicate(params, seed) for seed in seeds]
    trials, branches, sides = (np.stack(parts) for parts in zip(*samples))
    show_partition("Uniform, k=6", branches.sum(axis=0), sides.sum(axis=0))
    total = branches[:, :2].sum(axis=(0, 1))
    without_center = total - branches[:, 2].sum(axis=0)
    print("Uniform, k=6, outside central interval:", rates(without_center))
    pooled = trials.sum(axis=0)
    print(f"{2 * STRATA} starts times {X_CELLS} states per k. "
          "Columns for each law: P(+|C), P(-|C), Delta.")
    print("      k          uniform [-.54,.54]             quadratic weighting")
    for k in DISPLAY:
        row = rates(pooled[HISTORIES.index(k)])
        print(f"{k:7d}  " + " ".join(f"{v:.8f}" for v in row.flat))
    tail = trials[:, -len(TAIL):].sum(axis=1)
    merged = rates(tail.sum(axis=0))
    print("225-256  " + " ".join(f"{v:.8f}" for v in merged.flat))
    print("Tail minus W2 (rows: uniform, quadratic):\n", merged - rates(full))
    print("Tail split difference (replicate 1 minus 2):\n", rates(tail[0]) - rates(tail[1]))
    print("Ranges across individual k in the tail:")
    by_k = rates(pooled[-len(TAIL):])
    print("min\n", by_k.min(axis=0), "\nmax\n", by_k.max(axis=0))


if __name__ == "__main__":
    main()
