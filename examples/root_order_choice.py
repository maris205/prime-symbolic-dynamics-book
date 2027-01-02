"""Conditional choice of packet orders in §§12.539–12.540.

Phi adds the energies of the two boundary fragments separately. Hence it
splits by packet and is a quadratic form in the root phases. Propagating
its matrix backwards through each fair swap averages every suffix exactly
up to floating-point roundoff. Each swap costs O(H) arithmetic operations
in either direction. --check also enumerates the two smaller trees.
The cap 2 is the book rule. Cap 1 is a stricter comparison.
"""
from argparse import ArgumentParser
from itertools import product
from math import log
import numpy as np

CASES = ((5, 11, 2), (7, 5, 1), (15, 11, 1))  # H, G, n


def mask(h, g, n):
    """Balanced floor increments on columns 0,...,G*H-1."""
    a = np.arange(1, h*g+1)
    return np.flatnonzero(a*n//g > (a-1)*n//g).reshape(n, h)


def multiplicities(pos):
    h = pos.shape[1]
    primes = [p for p in range(2, h+1)
              if h % p == 0 and all(p % q for q in range(2, p))]
    return sum(((2*pos+1) % p == 0).astype(int) for p in primes)


def wiring(counts):
    """Preorder. Slots describe wires and stay fixed when the labels swap."""
    switches = []

    def visit(wires, start):
        r = len(wires)
        if r == 1:
            return wires
        cut = start+(r+1)//2
        for a in range(r//2):
            bit = int(counts[start+a] > counts[cut+a])
            switches.append((wires[2*a], wires[2*a+1], bit))
        return visit(wires[::2], start)+visit(wires[1::2], cut)

    leaves = visit(list(range(len(counts))), 0)
    return switches, leaves


def fragment_matrices(pos, length):
    """Matrix entry (a,b) counts co-occurrences in the same partial packet."""
    n, h = pos.shape
    w = np.zeros((n, h+1, h+1))
    # Unwrapped packet numbers: the two boundary fragments can belong to
    # the same physical packet. Whole packets between them contribute zero.
    active = np.zeros(length, dtype=int)
    active[pos] = 1
    rank = np.cumsum(np.r_[0, active, active])
    for b in range(length.bit_length()):
        y = 1 << b
        weight = 1/(length*np.sqrt(y))
        for lo, hi in zip(rank[:length], rank[y:y+length]):
            if lo == hi:
                continue
            left, right = lo//h, (hi-1)//h
            for block in ([left] if left == right else [left, right]):
                a = max(0, lo-block*h)
                r = min(h, hi-block*h)
                if r-a == h:
                    continue
                # Difference array for adding weight to [a,r) x [a,r).
                q = w[block % n]
                q[a, a] += weight
                q[r, r] += weight
                q[a, r] -= weight
                q[r, a] -= weight
    return w[:, :-1, :-1].cumsum(axis=1).cumsum(axis=2)


def kernel(h):
    k = np.arange(1, h)
    weights = k**(-1.5)/log(2*h) + h**(-1.5)
    freq = np.r_[0., weights]
    return np.fft.fft(freq).real


def charge(matrix, labels, coeff):
    d = (labels[:, None]-labels) % len(labels)
    return np.sum(matrix*coeff[d])


def prepare(w, counts, coeff):
    """Backward pass. Each swap updates two rows and two columns in O(H)."""
    switches, leaves = wiring(counts)
    a = np.zeros_like(w)
    a[np.ix_(leaves, leaves)] = w
    a = (a+a.T)/2
    rows = []
    for i, j, _ in reversed(switches):
        # A <- (A + S A S)/2. Keep only the row difference needed on
        # the forward pass. Diagonal and (i,j) terms never change the cost.
        diff = a[i]-a[j]
        diff[[i, j]] = 0
        rows.append(diff)
        avg = (a[i]+a[j])/2
        avg[[i, j]] = (a[i, i]+a[j, j])/2
        cross = a[i, j]
        a[i] = a[j] = avg
        a[:, i] = a[:, j] = avg
        a[i, j] = a[j, i] = cross
    mean = charge(a, np.arange(len(counts)), coeff)
    return switches, leaves, rows[::-1], mean


def choose(plans, coeff, cap):
    """Choose one direction at a time using the same global budget throughout."""
    mean = sum(row[3] for row in plans)
    ceiling = cap*mean
    current = mean
    history, orders = [], []
    for packet, (switches, leaves, rows, _) in enumerate(plans):
        labels = np.arange(len(leaves))
        for i, (a, b, preferred) in enumerate(switches):
            # The two conditional costs are current +/- half of their
            # difference. Only terms involving a or b change.
            delta = rows[i] @ (coeff[labels[b]-labels]-coeff[labels[a]-labels])
            offer = current + (2*preferred-1)*delta
            forced = offer > ceiling
            bit = preferred ^ int(forced)
            current += (2*bit-1)*delta
            history.append((packet, i, preferred, bit, offer, current))
            if bit:
                labels[a], labels[b] = labels[b], labels[a]
        orders.append(labels[leaves])
    return np.array(orders), history, current


def relabel(order, counts):
    """Whole-packet reflection and shift in formula (4)."""
    signs = (-1)**counts[:, :1]
    shifts = counts @ np.arange(1, order.shape[1]+1)
    return (signs*order+shifts[:, None]) % order.shape[1]


def direct(pos, order, length):
    """Literal D_v from cyclic physical windows, using complex prefix sums."""
    n, h = pos.shape
    v = np.arange(1, h)
    steps = np.exp(2j*np.pi*order[:, :, None]*v/h)
    prefix = np.cumsum(np.pad(steps, ((0, 0), (1, 0), (0, 0))), axis=1)
    d = np.zeros(h-1)
    # Duplicate the physical mask in time and split at each packet boundary.
    cols = np.r_[pos.ravel(), pos.ravel()+length].reshape(2*n, h)
    for b in range(length.bit_length()):
        y = 1 << b
        for idx, row in enumerate(cols):
            starts = np.arange(length)
            left = np.searchsorted(row, starts)
            right = np.searchsorted(row, starts+y)
            terms = prefix[idx % n, right]-prefix[idx % n, left]
            d += np.sum(abs(terms)**2, axis=0)/(length*np.sqrt(y))
    return d, np.dot(v**(-1.5), d)/log(2*h) + h**(-1.5)*sum(d)


def compute(h, g, n):
    pos = mask(h, g, n)
    counts = multiplicities(pos)
    coeff = kernel(h)
    w = fragment_matrices(pos, h*g)
    plans = [prepare(mat, row, coeff) for mat, row in zip(w, counts)]
    return pos, counts, coeff, plans


def tree(roots, bits):
    """Literal pair splitting to check the alternative fixed-wire algorithm."""
    if len(roots) == 1:
        return roots
    left, right = [], []
    for i in range(0, len(roots)-1, 2):
        b = next(bits)
        left.append(roots[i+b])
        right.append(roots[i+1-b])
    if len(roots) % 2:
        left.append(roots[-1])
    return tree(left, bits)+tree(right, bits)


def enumerate_costs(pos, length, size):
    n, h = pos.shape
    values = []
    for word in product(range(2), repeat=size):
        bits = iter(word)
        order = np.array([tree(list(range(h)), bits) for _ in range(n)])
        assert next(bits, None) is None
        values.append(direct(pos, order, length)[1])
    return np.array(values)


def forward_mean(w, plans, coeff, prefix):
    """Independent full-matrix check of a prefix, including the 28-bit case."""
    h = len(coeff)
    value = 0.
    bits = iter(prefix)
    for mat, (switches, leaves, _, _) in zip(w, plans):
        cov = coeff[np.subtract.outer(np.arange(h), np.arange(h))]
        for i, j, _ in switches:
            bit = next(bits, None)
            ix = np.arange(h)
            ix[i], ix[j] = j, i
            other = cov[np.ix_(ix, ix)]
            if bit is None:
                cov = (cov+other)/2
            elif bit:
                cov = other
        value += np.sum(mat*cov[np.ix_(leaves, leaves)])
    return value


def run(h, g, n, check):
    pos, counts, coeff, plans = compute(h, g, n)
    size = sum(len(row[0]) for row in plans)
    mean = sum(row[3] for row in plans)
    print(f"H={h} G={g} n={n} bits={size} outcomes={2**size} mean={mean:.12f}")
    print("  multiplicities:", counts.tolist())
    worst = 0.
    if check and size <= 10:
        full = enumerate_costs(pos, h*g, size)
        worst = abs(full.mean()-mean)
        print(f"  enumerated min={full.min():.12f} max={full.max():.12f}")
    elif check:
        w = fragment_matrices(pos, h*g)
        worst = abs(forward_mean(w, plans, coeff, [])-mean)
    for cap in (2, 1):
        orders, history, phi = choose(plans, coeff, cap)
        final = relabel(orders, counts)
        forced = [i+1 for i, step in enumerate(history) if step[2] != step[3]]
        print(f"  cap={cap} forced steps={forced} Phi={phi:.12f} ratio={phi/mean:.9f}")
        print("    final labels:", final.tolist())
        if not check:
            continue
        bits = iter(row[3] for row in history)
        literal = np.array([tree(list(range(h)), bits) for _ in range(n)])
        np.testing.assert_array_equal(literal, orders)
        np.testing.assert_array_equal(np.sort(final, axis=1), np.tile(np.arange(h), (n, 1)))
        d0, p0 = direct(pos, orders, h*g)
        d1, p1 = direct(pos, final, h*g)
        worst = max(worst, abs(p0-phi), abs(p1-phi), max(abs(d1-d0)))
        assert max(row[5] for row in history) <= cap*mean+1.e-11
        if size <= 10:
            # Lexicographic order puts the two possible completions in halves.
            subset = full
            for _, _, preferred, bit, offer, current in history:
                halves = subset.reshape(2, -1)
                subset = halves[bit]
                worst = max(worst, abs(offer-halves[preferred].mean()),
                            abs(current-subset.mean()))
        else:
            prefix = []
            for _, _, preferred, bit, offer, current in history:
                proposed = forward_mean(w, plans, coeff, prefix+[preferred])
                prefix.append(bit)
                final_mean = forward_mean(w, plans, coeff, prefix)
                worst = max(worst, abs(proposed-offer), abs(final_mean-current))
    if check:
        print(f"  max verification error={worst:.3g}")
        assert worst < 1.e-11


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    if args.check and not __debug__:
        parser.error("run --check without -O")
    for h, g, n in CASES:
        run(h, g, n, args.check)
    if args.check:
        print("Checks passed.")
