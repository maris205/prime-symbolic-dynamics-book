"""Test the fixed quadratic drive for one sieve step (Python 3.10+).

Run with --details to print counts for every old phase and every new hole.
Arithmetic reference words are generated independently from the lifted starts.
"""
from argparse import ArgumentParser
from collections import Counter
from fractions import Fraction
from math import gcd
from typing import NamedTuple


PULSE = Fraction(1, 2)
AFTER_SURVIVOR = Fraction(4, 3)


def predict(old_word, q, hole, feedback, *, active_only=False, after_survivor=AFTER_SURVIVOR):
    """If active_only, skip the hole pulse at positions already removed."""
    x = Fraction(1)
    kept = set()
    for j, alive in enumerate(old_word):
        if j % q == hole and (alive or not active_only):
            u = PULSE
        elif feedback and j > 0 and old_word[j - 1]:
            u = after_survivor
        else:
            u = 2
        x = 1 - u * x * x
        if alive and x < 0:  # A boundary hit x = 0 does not survive.
            kept.add(j)
    return kept


class Sample(NamedTuple):
    hole: int
    sieve_deletions: int
    truth: set
    driven: set
    control: set
    active: set
    reset_reference: set


def compare_phase(modulus, q, width, c):
    old_word = [gcd(c + j, modulus) == 1 for j in range(width)]
    old_count = sum(old_word)
    rows = []
    for t in range(q):
        start = c + modulus * t
        hole = -start % q
        truth = {j for j in range(width) if gcd(start + j, modulus * q) == 1}
        driven = predict(old_word, q, hole, feedback=True)
        control = predict(old_word, q, hole, feedback=False)
        active = predict(old_word, q, hole, feedback=True, active_only=True)
        reset_reference = predict(old_word, q, hole, feedback=True,
                                  active_only=True, after_survivor=0)
        # Every model pulses on an old survivor at the hole, forcing its deletion.
        assert driven <= truth and control <= truth and active <= truth
        if modulus % 2 == 0:  # An intervening old R gives the reset its own step.
            assert reset_reference == truth
        rows.append(Sample(hole, old_count - len(truth), truth, driven, control,
                           active, reset_reference))
    return sorted(rows, key=lambda row: row.hole)


def summarize(by_phase, model):
    exact_counts = exact_words = exact_histograms = 0
    predicted_total = true_total = samples = 0
    for rows in by_phase.values():
        predicted_counts = []
        true_counts = []
        for row in rows:
            prediction = getattr(row, model)
            predicted_counts.append(len(prediction))
            true_counts.append(len(row.truth))
            exact_counts += len(prediction) == len(row.truth)
            exact_words += prediction == row.truth
        exact_histograms += Counter(predicted_counts) == Counter(true_counts)
        predicted_total += sum(predicted_counts)
        true_total += sum(true_counts)
        samples += len(rows)
    print(f"  {model}: counts {exact_counts}/{samples}, words {exact_words}/{samples}, "
          f"phase histograms {exact_histograms}/{len(by_phase)}, "
          f"survivor total {predicted_total}/{true_total}, "
          f"missed {true_total - predicted_total}")


def run(modulus, q, width, phases, details):
    print(f"M={modulus}, q={q}, H={width}")
    by_phase = {c: compare_phase(modulus, q, width, c) for c in phases}
    if details:
        print("  counts by hole a=0,...,q-1")
        for c, rows in by_phase.items():
            print(f"  c={c}: truth={[len(r.truth) for r in rows]}, "
                  f"driven={[len(r.driven) for r in rows]}, "
                  f"control={[len(r.control) for r in rows]}, "
                  f"active={[len(r.active) for r in rows]}")
    summarize(by_phase, "driven")
    summarize(by_phase, "control")
    summarize(by_phase, "active")
    summarize(by_phase, "reset_reference")
    rows = [row for group in by_phase.values() for row in group]
    copy_hits = sum(row.sieve_deletions == 0 for row in rows)
    print(f"  copying the old word: words {copy_hits}/{len(rows)}")
    for index, label in enumerate(("none", "one", "at least two")):
        group = [row for row in rows if min(row.sieve_deletions, 2) == index]
        driven_exact = sum(row.driven == row.truth for row in group)
        active_exact = sum(row.active == row.truth for row in group)
        print(f"  old points hit ({label}): {len(group)} cases, "
              f"whole words correct: driven {driven_exact}, active {active_exact}")


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--details", action="store_true", help="also show each q=7 phase")
    args = parser.parse_args()
    run(6, 5, 11, (1, 3), details=True)
    for width in (11, 15):
        run(30, 7, width, range(30), details=args.details)
