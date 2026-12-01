"""Decode prime neighbors of q^2 from counts of starts requiring a refill.

Only the verifier sees the prime list. The decoders take either a fixed-rank
trace or the all-rank totals and the rank counts at their first jump.
"""
from bisect import bisect_left, bisect_right
from math import gcd, prod

from natural_square_refill import primes_through
from refresh_frequency import record


def count_trace(q, r, old_wheel, k, *, center=None):
    """Count at a prime square, or around another old survivor struck by q."""
    w = q * q if center is None else center
    units = [x for x in range(w - q, w + q) if gcd(x, old_wheel) == 1]
    left_indices = [bisect_left(units, n) for n in range(w - q, w)]
    cache = {}
    trace = []
    for e in range(w, w + q):
        end = bisect_right(units, e)
        hits = 0
        for start in left_indices:
            if (start, end) not in cache:
                old = units[start:end]
                middle = [x for x in old if x % q]
                carry = {x for x in record(old, q, k) if x % q}
                missing = record(middle, r, k) - carry
                assert len(missing) <= 1
                cache[start, end] = bool(missing)
            hits += cache[start, end]
        trace.append(hits)
    return trace


def jumps(q, trace):
    assert len(trace) == q and trace[0] == 0
    changes = []
    for j in range(1, q):
        step = trace[j] - trace[j - 1]
        assert step >= 0
        if step:
            changes.append((q * q + j, step))
    return changes


def decode(q, k, trace):
    steps = jumps(q, trace)
    if len(steps) != k + 1 or trace[-1] == q:
        return None
    left = []
    cursor = q * q - 1
    for _, step in reversed(steps):
        cursor -= step
        left.append(cursor)
    return left, [p for p, _ in steps]


def decode_all(q, total_trace, counts_at_first_jump):
    """Use only all-rank totals and the rank counts at the first jump."""
    steps = jumps(q, total_trace)
    if not steps or steps[0][1] == q:
        return None
    first_height = steps[0][1]
    assert 0 < first_height < q
    assert all(step == q for _, step in steps[1:])
    assert sum(counts_at_first_jump) == first_height
    left = []
    cursor = q * q - 1 - (q - first_height)
    for count in counts_at_first_jump:
        if count == 0:
            break
        left.append(cursor)
        cursor -= count
    assert cursor == q * q - q - 1
    return left, [p for p, _ in steps]


def verify(q, ranks):
    w = q * q
    primes = primes_through(w + q)
    r = primes[bisect_right(primes, q)]
    wheel = prod(p for p in primes if p < q)
    left = [p for p in reversed(primes) if w - q <= p < w]
    right = [p for p in primes if w < p < w + q]
    all_traces = [count_trace(q, r, wheel, k) for k in range(1, q)]
    total_trace = [sum(counts) for counts in zip(*all_traces)]
    total_steps = jumps(q, total_trace)
    if total_steps:
        first_offset = total_steps[0][0] - w
        first_counts = [trace[first_offset] for trace in all_traces]
    else:
        first_counts = []
    result = decode_all(q, total_trace, first_counts)
    assert result == ((left, right) if left and right else None)
    if left and right and q in (11, 101):
        print(f"q={q}: total jumps={total_steps}, full left={left}, full right={right}")

    for k in ranks:
        trace = all_traces[k - 1] if k < q else [0] * q
        assert all(count % 2 == (bisect_right(right, w + j) >= k + 1)
                   for j, count in enumerate(trace))
        result = decode(q, k, trace)
        full = min(len(left), len(right)) >= k + 1
        assert (result is not None) == full
        if full:
            assert result == (left[:k + 1], right[:k + 1])
        if (q, k) in ((11, 1), (101, 3)):
            print(f"q={q}, k={k}: jumps={jumps(q, trace)}, final={trace[-1]}, decoded={result}")


if __name__ == "__main__":
    for stage in (5, 7, 11, 13, 17, 23, 31, 47, 101):
        verify(stage, range(1, 8))
    print("Verified the count-only certificate and decoded lists on 63 stage/rank pairs.")
    print("Verified the full inversion on nine square windows.")
