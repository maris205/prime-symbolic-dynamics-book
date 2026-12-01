"""Part II, section 6.7. Compare consecutive gaps on common integer starts."""

from math import gcd, isqrt

import numpy as np


UC = 1.5436890126920764
START = 1_000
SEEDS = (0.1, -0.4, 0.8)
TRAIN = (100_000, 1_000_000)
WINDOWS = ((1_000_000, 2_000_000), (4_000_000, 5_000_000))
MAX_GAP = 30
REPORTED = (6, 10, 12, 14, 18, 30)


def prime_flags(stop):
    flags = np.ones(stop, dtype=bool)
    flags[:2] = False
    for p in range(2, isqrt(stop - 1) + 1):
        if flags[p]:
            flags[p * p::p] = False
    return flags


def prime_bins(flags, lo, hi):
    # The last start may have a successor beyond the padded window.
    seen = np.flatnonzero(flags[lo:hi + MAX_GAP]) + lo
    counts = np.zeros(MAX_GAP + 2, dtype=np.int64)
    gaps = np.diff(seen)[seen[:-1] < hi]
    counts[1:MAX_GAP + 1] = np.bincount(
        gaps[gaps <= MAX_GAP], minlength=MAX_GAP + 1
    )[1:]
    counts[-1] = np.count_nonzero(seen < hi) - counts.sum()
    start = flags[lo:hi]
    endpoints = start & flags[lo + 6:hi + 6]
    trip2 = endpoints & flags[lo + 2:hi + 2]
    trip4 = endpoints & flags[lo + 4:hi + 4]
    assert not np.any(trip2 & trip4)
    assert counts[6] == endpoints.sum() - trip2.sum() - trip4.sum()
    return counts, int(endpoints.sum()), int(trip2.sum()), int(trip4.sum())


def expected_bins(hit):
    """Conditional on the candidate list, sum over independent thinning exactly."""
    hit = np.asarray(hit, dtype=np.float64)
    width = len(hit) - MAX_GAP
    assert hit.ndim == 1 and width > 0 and np.all((0 <= hit) & (hit <= 1))
    waiting = hit[:width].copy()
    starts = waiting.sum()
    counts = np.zeros(MAX_GAP + 2)
    for h in range(1, MAX_GAP + 1):
        first_return = waiting * hit[h:h + width]
        counts[h] = first_return.sum()
        waiting -= first_return
    counts[-1] = waiting.sum()
    assert np.isclose(counts.sum(), starts, rtol=1e-12)
    return counts


def wheel_mask(times, modulus):
    unit = np.array([gcd(i, modulus) == 1 for i in range(modulus)])
    return unit[times % modulus]


def negative_visits(parameters, seed, stop):
    visits = np.zeros(stop, dtype=bool)
    x = seed
    for n, u in enumerate(parameters, START):
        visits[n] = x < 0
        x = 1.0 - u * x * x
    return visits


def report(name, bins, truth, width):
    mass = bins / bins.sum()
    tv = 0.5 * np.abs(mass - truth / truth.sum()).sum()
    ratios = " ".join(f"{bins[h] / bins[2]:.4f}" for h in REPORTED)
    print(f"{name:16s} rate={bins.sum() / width:.6f}  TV={tv:.5f}  {ratios}")


def main():
    stop = WINDOWS[-1][1] + MAX_GAP
    times = np.arange(stop)
    primes = prime_flags(stop)
    truth = {}
    models = {window: {} for window in WINDOWS}
    for lo, hi in WINDOWS:
        window = (lo, hi)
        truth[window], pairs, trip2, trip4 = prime_bins(primes, lo, hi)
        print(f"[{lo},{hi}) actual starts={truth[window].sum()}, "
              f"N2={truth[window][2]}, endpoints6={pairs}, "
              f"triples={trip2}+{trip4}, N6={truth[window][6]}, N12={truth[window][12]}")
        local = times[lo:hi + MAX_GAP]
        for modulus in (6, 30, 210):
            density = wheel_mask(np.arange(modulus), modulus).mean()
            hit = wheel_mask(local, modulus) / (density * np.log(local))
            models[window][f"wheel {modulus}"] = expected_bins(hit)

    masks = (("", None), ("3,5", wheel_mask(times, 15)), ("3,5,7", wheel_mask(times, 105)))
    train = slice(*TRAIN)
    for name, strength in (("fixed", 0.0), ("drift 1", 1.0), ("drift 5", 5.0)):
        parameters = UC - strength / np.log(times[START:] + 2.0) ** 2
        signs = [negative_visits(parameters, seed, stop) for seed in SEEDS]
        for lo, hi in WINDOWS:
            counts12 = [int(np.count_nonzero(x[lo:hi] & x[lo + 12:hi + 12])) for x in signs]
            print(f"{name} [{lo},{hi}) unthinned lag-12 pairs per seed: {counts12}")
        for extra, mask in masks:
            series = signs if mask is None else [x & mask for x in signs]
            density = np.mean([s[train].mean() for s in series])
            label = f"{name} + {extra}" if extra else name
            print(f"{label}: training candidate density={density:.7f}")
            for lo, hi in WINDOWS:
                local = slice(lo, hi + MAX_GAP)
                keep = 1.0 / (density * np.log(times[local]))
                models[lo, hi][label] = np.mean(
                    [expected_bins(s[local] * keep) for s in series], axis=0
                )

    print("Ratios N_h/N_2 in order:", REPORTED)
    for window in WINDOWS:
        lo, hi = window
        print(f"[{lo},{hi})")
        actual = truth[window]
        report("primes", actual, actual, hi - lo)
        for label, bins in models[window].items():
            report(label, bins, actual, hi - lo)


if __name__ == "__main__":
    main()
