"""Section 6.10. Matched-parameter comparison of raw quadratic return words."""

import numpy as np

from nonautonomous_prime_gaps import SEEDS, START, UC, WINDOWS


LAGS = (0, 2, 4, 6, 10, 12)
WORD_NAMES = ("02", "026", "0,2,12", "46", "046", "10,12", "0,10,12")
STRATUM_PAIRS = 16
REFERENCE_STARTS = 64
WARMUPS = (2048, 4096)
RANDOM_SEED = 20261202
CONTROL_PAIRS = 8192
CONTROL_GROUPS = 256


def step(x, u):
    # Match the operation order in nonautonomous_prime_gaps.negative_visits.
    return 1.0 - u * x * x


def history(parameters, seed):
    states = np.empty(len(parameters))
    x = seed
    for j, u in enumerate(parameters):
        states[j] = x
        x = 1.0 - u * x * x
    return states


def sample_times(lo, hi, rng):
    """One uniformly drawn adjacent even/odd pair per equally large stratum."""
    assert lo % 2 == 0 and (hi - lo) % (2 * STRATUM_PAIRS) == 0
    strata = np.arange((hi - lo) // (2 * STRATUM_PAIRS))
    within = rng.integers(STRATUM_PAIRS, size=len(strata))
    even = lo + 2 * (strata * STRATUM_PAIRS + within)
    return np.column_stack((even, even + 1)).ravel()


def words(s0, s2, s4, s6, s10, s12):
    pair = s0 & s2
    tail6, tail12 = s4 & s6, s10 & s12
    return np.stack((pair, pair & s6, pair & s12, tail6, tail6 & s0, tail12, tail12 & s0))


def actual_words(states, lo, hi):
    start, stop = lo - START, hi - START
    return words(*(states[start + j:stop + j] < 0 for j in LAGS))


def frozen_words(states, lo, hi, u, seed):
    """Hold each starting parameter fixed and compare all twelve later signs."""
    start, stop = lo - START, hi - START
    x = states[start:stop]
    hits = [x < 0]
    mismatch = np.zeros(12, dtype=np.int64)
    changed_word = np.zeros(len(x), dtype=bool)
    for j in range(1, 13):
        x = step(x, u)
        negative = x < 0
        differs = negative != (states[start + j:stop + j] < 0)
        mismatch[j - 1] = np.count_nonzero(differs)
        if 0 < mismatch[j - 1] <= 3:
            for i in np.flatnonzero(differs):
                print(f"A/B sign change: seed={seed:g}, n={lo + i}, lag={j}, "
                      f"driven={states[start + i + j]:+.12e}, frozen={x[i]:+.12e}")
        changed_word |= differs
        if j in LAGS:
            hits.append(negative)
    return words(*hits), mismatch, np.count_nonzero(changed_word)


def reference_words(x, params, odd):
    """For each n and seed, collect equally many starts of the same band parity as n."""
    x = np.where(odd, step(x, params), x)
    length = 2 * (REFERENCE_STARTS - 1) + 13
    hits = np.empty((length, len(x)), dtype=bool)
    for j in range(length):
        hits[j] = x < 0
        x = step(x, params)
    events = words(*(hits[j:j + 2 * REFERENCE_STARTS:2] for j in LAGS))
    return events.sum(axis=1)


def matched_reference(times, parameters):
    params = parameters[times - START]
    odd = (times - START) % 2 != 0
    counts = {burn: np.zeros((len(WORD_NAMES), len(times)), dtype=np.int64) for burn in WARMUPS}
    for seed in SEEDS:
        x = np.full(len(times), seed)
        past = 0
        for burn in WARMUPS:
            for _ in range(burn - past):
                x = step(x, params)
            counts[burn] += reference_words(x, params, odd)
            past = burn
    return counts


def grouped_reference(params, odd, groups):
    """Same reset seeds and collection rule for either arm of the parameter control."""
    order = np.argsort(groups, kind="stable")
    parameters = params[order]
    parity = odd[order]
    ends = np.cumsum(np.bincount(groups, minlength=CONTROL_GROUPS))
    counts = np.zeros((len(WORD_NAMES), len(groups)), dtype=np.int64)
    for seed in SEEDS:
        x = np.full(len(groups), seed)
        for _ in range(WARMUPS[-1]):
            x = step(x, parameters)
        first = 0
        for end in ends:
            size = end - first
            counts[:, order[first:end]] += reference_words(
                x[:size], parameters[first:end], parity[first:end]
            )
            first = end
            if first < len(groups):
                x = x[size:]
                for _ in range(2 * REFERENCE_STARTS):
                    x = step(x, parameters[first:])
    return counts


def equal_protocol_control(times, parameters, sampled, rng):
    """The two arms differ only by the frozen parameter at the same sampled time."""
    pairs = rng.choice(len(times) // 2, CONTROL_PAIRS, replace=False)
    idx = np.column_stack((2 * pairs, 2 * pairs + 1)).ravel()
    at = times[idx]
    odd = (at - START) % 2 != 0
    group_per_pair = np.tile(np.arange(CONTROL_GROUPS), CONTROL_PAIRS // CONTROL_GROUPS)
    rng.shuffle(group_per_pair)
    groups = np.repeat(group_per_pair, 2)
    moving = grouped_reference(parameters[at - START], odd, groups)

    # At u_c the same (seed, group, parity) gives exactly the same sample.
    # Calculate each such column once and give it the multiplicity of its paired arm.
    group_key = np.repeat(np.arange(CONTROL_GROUPS), 2)
    parity_key = np.tile([False, True], CONTROL_GROUPS)
    fixed_key = grouped_reference(np.full(2 * CONTROL_GROUPS, UC), parity_key, group_key)
    # Consecutive groups cover one continuous block of distinct fixed-orbit starts.
    begin = WARMUPS[-1]
    end = begin + 2 * CONTROL_GROUPS * REFERENCE_STARTS
    unique_counts = np.zeros(len(WORD_NAMES), dtype=np.int64)
    for seed in SEEDS:
        orbit = history(np.full(end + max(LAGS), UC), seed)
        unique_counts += words(*(orbit[begin + j:end + j] < 0 for j in LAGS)).sum(axis=1)
    assert np.array_equal(fixed_key.sum(axis=1), unique_counts)
    fixed = fixed_key[:, 2 * groups + odd]
    assert np.array_equal(fixed.sum(axis=1),
                          (CONTROL_PAIRS // CONTROL_GROUPS) * fixed_key.sum(axis=1))
    print(f"Same-protocol control: {CONTROL_PAIRS} time pairs, {CONTROL_GROUPS} warmup groups; "
          f"{len(at) * len(SEEDS) * REFERENCE_STARTS} nominal starts per arm.")
    report("control historical A", sampled["A"][:, idx].sum(axis=1))
    report("control frozen u_n", moving.sum(axis=1))
    report("control frozen u_c", fixed.sum(axis=1))
    report("u_c distinct starts", fixed_key.sum(axis=1))
    for label, mask in (("all groups", np.ones(len(at), dtype=bool)),
                        ("early burn groups", groups < CONTROL_GROUPS // 2),
                        ("late burn groups", groups >= CONTROL_GROUPS // 2)):
        arms = moving[:, mask].sum(axis=1), fixed[:, mask].sum(axis=1)
        for direction, read in (("forward", conditional), ("reverse", reverse_conditional)):
            m, c = map(read, arms)
            print(f"{label:17s} {direction} Deltas: u_n {m[-1]:+.8f}, u_c {c[-1]:+.8f}; "
                  "u_n-u_c (P6, P12, P12-P6): " + " ".join(f"{d:+.8f}" for d in m - c))


def conditional(counts):
    two, six, twelve = counts[:3]
    if two == 0:
        raise ValueError("No shared negative pair at offsets 0 and 2")
    return np.array([six, twelve, twelve - six]) / two


def reverse_conditional(counts):
    tail6, triple6, tail12, triple12 = counts[3:]
    if tail6 == 0 or tail12 == 0:
        raise ValueError("No conditional sample at one of the right-hand pairs")
    p6, p12 = triple6 / tail6, triple12 / tail12
    return np.array([p6, p12, p12 - p6])


def report(name, counts):
    p6, p12, delta = conditional(counts)
    print(f"{name:22s} {counts[0]:9d} {counts[1]:9d} {counts[2]:9d} "
          f"{p6:.8f} {p12:.8f} {delta:+.8f}")
    p6, p12, delta = reverse_conditional(counts)
    print(f"reverse {name:22s} #46,#046,#10-12,#0-10-12: {counts[3:].tolist()}, "
          f"q6={p6:.8f} q12={p12:.8f} diff={delta:+.8f}")


def analyze_window(lo, hi, times, parameters, complete, sampled, disagreements,
                   sign_errors, word_errors, rng):
    print(f"\n[{lo},{hi}), {len(times)} matched n, "
          f"u range {parameters[lo - START]:.12f}..{parameters[hi - 1 - START]:.12f}")
    print("row                       #02       #026     #02,12       P6       P12    P12-P6")
    for label in complete:
        report(f"full {label}", complete[label])
    print("Full A/B discordant indicators:", dict(zip(WORD_NAMES, disagreements.tolist())))
    print("Full A/B discordant signs by lag 1..12:", sign_errors.tolist(),
          "distinct (seed, start) pairs with any change:", word_errors)
    for label in sampled:
        report(f"matched {label}", sampled[label].sum(axis=1))
    references = matched_reference(times, parameters)
    for burn, by_time in references.items():
        report(f"matched C burn {burn}", by_time.sum(axis=1))
    c = references[WARMUPS[-1]]
    counts = {label: by_time.sum(axis=1) for label, by_time in sampled.items()}
    counts["C"] = c.sum(axis=1)
    values = {label: conditional(row) for label, row in counts.items()}
    print("C and D use different prehistories and observation schedules.")
    for left, right in (("A", "B"), ("B", "C"), ("C", "D"), ("A", "D")):
        print(f"{left}-{right} differences (P6, P12, P12-P6): "
              + " ".join(f"{x:+.8f}" for x in values[left] - values[right]))
    strata = np.arange(len(times)) // 2
    for label, mask in (("even strata", strata % 2 == 0), ("odd strata", strata % 2 != 0)):
        delta_b = conditional(sampled["B"][:, mask].sum(axis=1))[-1]
        delta_c = conditional(c[:, mask].sum(axis=1))[-1]
        print(f"{label:11s} P12-P6: B {delta_b:+.8f}, C {delta_c:+.8f}, B-C {delta_b-delta_c:+.8f}")
    equal_protocol_control(times, parameters, sampled, rng)


def main():
    stop = max(hi for _, hi in WINDOWS) + max(LAGS)
    clock = np.arange(START, stop)
    parameters = UC - 1.0 / np.log(clock + 2.0)**2
    fixed_parameters = np.full(len(clock), UC)
    rng = np.random.default_rng(RANDOM_SEED)
    samples = {window: sample_times(*window, rng) for window in WINDOWS}
    complete = {w: {label: np.zeros(len(WORD_NAMES), dtype=np.int64) for label in "ABD"} for w in WINDOWS}
    sampled = {w: {label: np.zeros((len(WORD_NAMES), len(samples[w])), dtype=np.int64) for label in "ABD"}
               for w in WINDOWS}
    discordant = {w: np.zeros(len(WORD_NAMES), dtype=np.int64) for w in WINDOWS}
    sign_errors = {w: np.zeros(12, dtype=np.int64) for w in WINDOWS}
    word_errors = {w: 0 for w in WINDOWS}
    for seed in SEEDS:
        moving = history(parameters, seed)
        fixed = history(fixed_parameters, seed)
        for lo, hi in WINDOWS:
            w = (lo, hi)
            span = slice(lo - START, hi - START)
            a = actual_words(moving, lo, hi)
            b, mismatch, changed = frozen_words(moving, lo, hi, parameters[span], seed)
            sign_errors[w] += mismatch
            word_errors[w] += changed
            d = actual_words(fixed, lo, hi)
            discordant[w] += (a != b).sum(axis=1)
            sample = samples[w] - lo
            for label, row in (("A", a), ("B", b), ("D", d)):
                complete[w][label] += row.sum(axis=1)
                sampled[w][label] += row[:, sample]
    for w in WINDOWS:
        analyze_window(*w, samples[w], parameters, complete[w], sampled[w], discordant[w],
                       sign_errors[w], word_errors[w], rng)


if __name__ == "__main__":
    main()
