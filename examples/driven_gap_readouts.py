"""Section 6.9. Four window counts for the orbit and thinning law of section 6.7."""

import numpy as np

from nonautonomous_prime_gaps import (
    MAX_GAP, SEEDS, START, TRAIN, UC, WINDOWS, expected_bins, negative_visits,
    prime_bins, prime_flags, wheel_mask,
)


def word_counts(hit):
    """Expected counts conditional on this candidate path; starts stay in the window."""
    width = len(hit) - MAX_GAP
    start, middle2, middle4, end = [hit[j:j + width] for j in (0, 2, 4, 6)]
    ends6 = start * end
    return np.array([(start * middle2).sum(), ends6.sum(),
                     (ends6 * middle2).sum(), (ends6 * middle4).sum()])


def check_support(visits, screened):
    """The short odd lags vanish on these measured paths; the wheel excludes both middles."""
    width = len(visits) - MAX_GAP
    for j in (1, 3, 5):
        assert not np.any(visits[:width] & visits[j:j + width])
    assert not np.any(screened[:width] & screened[2:2 + width] & screened[4:4 + width])


def odd_wheel_factors():
    """Fraction of the fifteen common phases admitting each of the four words."""
    starts = np.arange(15)
    factors = []
    for offsets in ((0, 2), (0, 6), (0, 2, 6), (0, 4, 6)):
        allowed = np.ones(15, dtype=bool)
        for j in offsets:
            allowed &= wheel_mask(starts + j, 15)
        factors.append(allowed.sum() / 15)
    return np.array(factors)


def report(label, counts):
    two, six, left, right = counts
    assert two > 0
    ratios = np.array([six, left, right, six - left - right]) / two
    numbers = " ".join(f"{val:.8f}" for val in ratios)
    print(f"{label:19s} {two:13.6f} {numbers}")


def main():
    stop = WINDOWS[-1][1] + MAX_GAP
    times = np.arange(stop)
    mask = wheel_mask(times, 15)
    factors = odd_wheel_factors()
    prime = prime_flags(stop)
    print("For each window: W02 per seed, W06/W02, W026/W02, W046/W02, G6/G2.")
    for lo, hi in WINDOWS:
        counts = word_counts(prime[lo:hi + MAX_GAP])
        bins, pairs, left, right = prime_bins(prime, lo, hi)
        assert np.array_equal(counts, [bins[2], pairs, left, right])
        assert counts[1] - counts[2] - counts[3] == bins[6]
        report(f"primes {lo}", counts)

    for strength in (0.0, 1.0, 5.0):
        parameters = UC - strength / np.log(times[START:] + 2.0)**2
        signs = [negative_visits(parameters, seed, stop) for seed in SEEDS]
        screened = [row & mask for row in signs]
        density = np.mean([row[slice(*TRAIN)].mean() for row in screened])
        print(f"kappa={strength:g}, training density={density:.9f}.")
        for lo, hi in WINDOWS:
            span = slice(lo, hi + MAX_GAP)
            keep = 1.0 / (density * np.log(times[span]))
            assert np.all((keep > 0) & (keep <= 1))
            natural, averaged = [], []
            for seed, visits, candidates in zip(SEEDS, signs, screened):
                check_support(visits[span], candidates[span])
                hit = candidates[span] * keep
                weights = word_counts(hit)
                first = expected_bins(hit)
                np.testing.assert_allclose([weights[0], weights[1] - weights[2:].sum()],
                                           first[[2, 6]], rtol=1e-12, atol=1e-10)
                natural.append(weights)
                # Keep the fitted density unchanged while averaging the common mod-15 phase.
                averaged.append(factors * word_counts(visits[span] * keep))
                if strength == 5 and (lo, hi) == WINDOWS[-1]:
                    phase8 = visits[lo:hi].reshape(-1, 8).sum(axis=0)
                    raw = word_counts(visits[span])
                    print(f"seed {seed:g}: negative visits by mod-8 phase {phase8.tolist()},"
                          f" unthinned 02,06,026,046 {raw.tolist()}")
            report(f"natural {lo}", np.mean(natural, axis=0))
            report(f"phase mean {lo}", np.mean(averaged, axis=0))


if __name__ == "__main__":
    main()
