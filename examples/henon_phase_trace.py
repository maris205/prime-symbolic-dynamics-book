"""Finite check of the two Hénon phase lifts in sections 6.17 and 12.9.

Enumerate actual O/A/B blocks, not pairs of bits and hidden states.
O projects to zero; A and B project to one. T shifts by one two-step
group, and tau exchanges A and B. A tau*T^n fixed point is extended by
its swapped block after n positions. The all-O sequence occurs once in
each fixed set, even though it has two descriptions by hidden states.

Python 3.10+, standard library. The finite check is independent of the
closed counting formulas. It does not certify the geometric realization.
"""

from collections import Counter
from itertools import product


SWAP = str.maketrans("OAB", "OBA")
PROJECT = str.maketrans("OAB", "011")


def fixed_sets(n):
    """Return ordinary and twisted fixed blocks for each rule.

    Consecutive non-O letters must differ exactly when the number of
    state changes between them is odd. Rule I changes on each step,
    rule II only on a one. Also test the join to the first mark of the
    next block. These checks repeat to the left and right, including
    when every second copy is swapped.
    """
    sets = {rule: (set(), set()) for rule in ("I", "II")}
    for letters in product("OAB", repeat=n):
        marks = [i for i, ch in enumerate(letters) if ch != "O"]
        if not marks:
            for ordinary, twisted in sets.values():
                ordinary.add("O" * n)
                twisted.add("O" * n)
            continue

        first, last = marks[0], marks[-1]
        for rule, pair in sets.items():
            if any((letters[i] != letters[j]) != ((j-i) % 2 if rule == "I" else 1)
                   for i, j in zip(marks, marks[1:])):
                continue
            need_change = (n + first - last) % 2 if rule == "I" else 1
            # Swap the next copy precisely when the ordinary seam fails.
            twist = need_change ^ (letters[last] != letters[first])
            pair[twist].add("".join(letters))
    return sets


def check_projection(n, ordinary, twisted):
    """Check the half-sum point by point on every projected block."""
    zero = "O" * n
    assert ordinary & twisted == {zero}
    mass = Counter()
    for blocks in (ordinary, twisted):
        mass.update(block.translate(PROJECT) for block in blocks)
    assert len(mass) == 2**n and set(mass.values()) == {2}
    return set(mass)


def mu(n):
    """Möbius function by trial division."""
    sign = 1
    for p in range(2, n + 1):
        if n % p == 0:
            n //= p
            if n % p == 0:
                return 0
            sign *= -1
    return sign


def primitive_cycles(blocks, n, apply_swap, history):
    """Count exact n-cycles by permutation and verify Möbius inversion.

    For S=tau*T the boundary is swapped when n is odd, since S^n=tau^n*T^n.
    The isolated sequence #Fix(tau*T^n) is not used as an iterate count.
    """
    history[n] = len(blocks)
    seen = set()
    direct = 0
    for start in blocks:
        if start in seen:
            continue
        current = start
        length = 0
        while current not in seen:
            assert current in blocks
            seen.add(current)
            tail = current[0]
            if apply_swap and n % 2:
                tail = tail.translate(SWAP)
            current = current[1:] + tail
            if apply_swap:
                current = current.translate(SWAP)
            length += 1
        assert current == start and n % length == 0
        direct += length == n
    total = sum(mu(n // d) * history[d] for d in range(1, n + 1) if n % d == 0)
    assert total % n == 0 and total == n * direct
    return direct


def main():
    if not __debug__:
        raise RuntimeError("Run without -O to enable all checks.")
    cycles = {"base": {}, "I": {}, "II": {}, "tauI": {}, "tauII": {}}
    print("I: swap every step; II: swap on each one")
    print("F=Fix(T^n), G=Fix(tau*T^n), P=primitive T cycles, Q=primitive tau*T cycles")
    print(" n    I:F   I:G   I:P   I:Q    II:F  II:G  II:P  II:Q    mean baseP")
    for n in range(1, 13):
        actual = fixed_sets(n)
        high = 2**(n+1) - 1
        expected = {"I": (1, high) if n % 2 else (high, 1),
                    "II": (2**n - 1, 2**n + 1)}
        row = []
        base = None
        for rule, (ordinary, twisted) in actual.items():
            f, g = len(ordinary), len(twisted)
            assert (f, g) == expected[rule]
            projected = check_projection(n, ordinary, twisted)
            assert base is None or projected == base
            base = projected
            assert f + g == 2 * len(base)
            p = primitive_cycles(ordinary, n, False, cycles[rule])
            q = primitive_cycles(twisted if n % 2 else ordinary, n, True,
                                 cycles["tau" + rule])
            row.extend((f, g, p, q))
        base_cycles = primitive_cycles(base, n, False, cycles["base"])
        row.extend((len(base), base_cycles))
        print(f"{n:2d}", *(f"{v:5d}" for v in row))
    print("All projection, cycle and divisibility checks passed.")


if __name__ == "__main__":
    main()
