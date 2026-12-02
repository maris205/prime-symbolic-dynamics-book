"""Count the five interior prime triples and the matching light-drift observables."""

from math import gcd

import numpy as np

from nonautonomous_prime_gaps import (
    MAX_GAP, SEEDS, START, TRAIN, UC, WINDOWS, negative_visits, prime_bins,
    prime_flags, wheel_mask,
)


def triple_counts(hit, width, h):
    endpoints = hit[:width] * hit[h:h + width]
    return np.array([(endpoints * hit[j:j + width]).sum() for j in range(2, h, 2)])


def wheel_counts(h, modulus):
    return np.array([
        sum(all(gcd(i + offset, modulus) == 1 for offset in (0, j, h))
            for i in range(modulus))
        for j in range(2, h, 2)
    ])


def profile(twelve, six):
    return twelve / six.sum()


def display(label, components):
    cols = " ".join(f"{x:.6f}" for x in components)
    print(f"{label:18s} {cols}  total={components.sum():.6f}")


def exclusive_visits(paths, lo, hi):
    """Count conditional starts and their two exclusive return events before sieving."""
    counts = np.zeros(3, dtype=np.int64)
    for path in paths:
        pair = path[lo:hi] & path[lo + 2:hi + 2]
        six, twelve = path[lo + 6:hi + 6], path[lo + 12:hi + 12]
        counts += (pair.sum(), (pair & twelve & ~six).sum(), (pair & six & ~twelve).sum())
    return counts


def main():
    wheel_two = wheel_counts(6, 30)
    wheel_five = wheel_counts(12, 30)
    assert wheel_two.tolist() == [2, 2] and wheel_five.tolist() == [3, 2, 4, 2, 3]
    display("complete wheel", profile(wheel_five, wheel_two))
    stop = WINDOWS[-1][1] + MAX_GAP
    times = np.arange(stop)
    primes = prime_flags(stop)
    odd_sieve = wheel_mask(times, 15)
    params = UC - 1.0 / np.log(times[START:] + 2.0)**2
    signs = [negative_visits(params, seed, stop) for seed in SEEDS]
    trained = slice(*TRAIN)
    density = np.mean([(s[trained] & odd_sieve[trained]).mean() for s in signs])
    for lo, hi in WINDOWS:
        width = hi - lo
        span = slice(lo, hi + MAX_GAP)
        prime_six = triple_counts(primes[span], width, 6)
        prime_twelve = triple_counts(primes[span], width, 12)
        starts = np.flatnonzero(primes[lo:hi] & primes[lo + 12:hi + 12]) + lo
        interiors = sum(primes[starts + j].astype(int) for j in range(2, 12, 2))
        histogram = np.bincount(interiors, minlength=4)
        assert len(histogram) == 4 and histogram[0] == prime_bins(primes, lo, hi)[0][12]
        assert sum(k * count for k, count in enumerate(histogram)) == prime_twelve.sum()
        print(f"[{lo}, {hi}) triples6={prime_six.tolist()} triples12={prime_twelve.tolist()}")
        print("Gap-12 pair counts by the number of interior primes, 0 to 3:", histogram.tolist())
        truth = profile(prime_twelve, prime_six)
        display("primes", truth)
        keep = 1.0 / (density * np.log(times[span]))
        assert np.all((0 < keep) & (keep <= 1))
        screened = [s[span] * odd_sieve[span] * keep for s in signs]
        raw = [s[span] * keep for s in signs]
        actual = {h: sum(triple_counts(s, width, h) for s in screened) for h in (6, 12)}
        endpoint_mass = sum((s[:width] * s[12:width + 12]).sum() for s in screened)
        for label, triplets, endpoints in (("primes", prime_twelve, len(starts)),
                                           ("light drift", actual[12], endpoint_mass)):
            edge_rates = triplets[[0, -1]] / endpoints
            print(f"Given both gap-12 endpoints, {label}, hits at 2 and 10: "
                  f"{edge_rates[0]:.8f}, {edge_rates[1]:.8f}")
        phase_mean = {
            h: wheel_counts(h, 15) / 15 * sum(triple_counts(s, width, h) for s in raw)
            for h in (6, 12)
        }
        fitted = profile(actual[12], actual[6])
        display("light drift", fitted)
        display("mean of 15 phases", profile(phase_mean[12], phase_mean[6]))
        difference = fitted - truth
        print(f"Outside two positions' share of total excess: "
              f"{(difference[0] + difference[-1]) / difference.sum():.6f}")
        quarters = [exclusive_visits(signs, start, start + width // 4)
                    for start in range(lo, hi, width // 4)]
        total = sum(quarters)
        assert np.array_equal(total, exclusive_visits(signs, lo, hi))
        print("Raw conditional counts [02, twelve only, six only]:", total.tolist())
        for k, (pair, plus, minus) in enumerate([total, *quarters]):
            print(f"  {'whole' if k == 0 else f'quarter {k}'}: "
                  f"twelve only {plus / pair:.8f}, six only {minus / pair:.8f}, "
                  f"difference {(plus - minus) / pair:+.8f}")


if __name__ == "__main__":
    main()
