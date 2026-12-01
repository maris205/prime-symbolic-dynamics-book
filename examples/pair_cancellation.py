"""Count lag-2 and lag-6 survivors on the same starts [p, p²-6).

Run with Python 3.10 or later. Pass --all-layers to print every sieve layer.
All quantities are integers. The innovation column is q times the signed
one-step error relative to the common retention factor (q-2)/q for q >= 5.
"""
from argparse import ArgumentParser
from dataclasses import dataclass
from math import isqrt


@dataclass(frozen=True)
class Layer:
    prime: int
    lag2: int
    lag6: int
    contrast: int
    innovation_numerator: int | None


def primes_below(cutoff):
    """Enumerate the sieving primes by the sieve of Eratosthenes."""
    candidates = bytearray([1]) * cutoff
    for prime in range(2, cutoff):
        if candidates[prime]:
            yield prime
            for multiple in range(prime * prime, cutoff, prime):
                candidates[multiple] = 0


def losses_at_zero(live, starts, q, h):
    """Count old live pairs struck by the natural hole; q does not divide h."""
    losses = 0
    for residue in (0, (-h) % q):
        first = starts.start + (residue - starts.start) % q
        losses += sum(live[n] & live[n + h] for n in range(first, starts.stop, q))
    return losses


def square_window_layers(p):
    """Return counts after each prime q < p, with n and both endpoints < p²."""
    stop = p * p - 6
    starts = range(p, stop)
    # The index is an integer position, and its bit records single-point survival.
    live = bytearray([1]) * (stop + 6)
    layers = []
    for q in primes_below(p):
        innovation = None
        if q >= 5:
            previous = layers[-1]
            lost2 = losses_at_zero(live, starts, q, 2)
            lost6 = losses_at_zero(live, starts, q, 6)
            innovation = 2 * previous.contrast - q * (lost6 - 2 * lost2)
        for multiple in range(0, len(live), q):
            live[multiple] = 0
        n2, n6 = (sum(live[n] & live[n + h] for n in starts) for h in (2, 6))
        contrast = n6 - 2 * n2
        if q >= 5:
            if (n2, n6) != (previous.lag2 - lost2, previous.lag6 - lost6):
                raise AssertionError(f"Residue counts disagree at p={p}, q={q}")
            if innovation != q * contrast - (q - 2) * previous.contrast:
                raise AssertionError(f"Contrast update disagrees at p={p}, q={q}")
        layers.append(Layer(q, n2, n6, contrast, innovation))
    return layers


def prime_pair_counts(p):
    """Check terminal counts independently by trial division of each integer."""
    def prime(n):
        return n >= 2 and all(n % d != 0 for d in range(2, isqrt(n) + 1))

    upper = p * p
    primes = {n for n in range(p, upper) if prime(n)}
    # Keep the same upper limit for both lags, even when h = 2.
    return tuple(sum(n < upper - 6 and n + h in primes for n in primes)
                 for h in (2, 6))


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--all-layers", action="store_true")
    args = parser.parse_args()

    print("p  H  N2  N6  C  (terminal counts checked by trial division)")
    traces = {}
    # The neighboring cutoffs 59 and 61 illustrate opposite terminal signs.
    for p in (31, 59, 61, 127, 251):
        layers = square_window_layers(p)
        last = layers[-1]
        if (last.lag2, last.lag6) != prime_pair_counts(p):
            raise AssertionError(f"Terminal counts disagree at p={p}")
        traces[p] = layers
        print(p, p * p - 6 - p, last.lag2, last.lag6, last.contrast)

    print("\np  q  N2  N6  C  q*C_new-(q-2)*C_old")
    for p, layers in traces.items():
        for row in layers:
            if args.all_layers or (p == 31 and row.prime <= 13):
                value = row.innovation_numerator
                print(p, row.prime, row.lag2, row.lag6, row.contrast,
                      "-" if value is None else value)


if __name__ == "__main__":
    main()

