"""Section 6.16. Check the oscillation using the frozen entropy itself.

For u=c-(c-v_m)/q the interval calculation determines the first 112
endpoint signs and encloses exp(-h(u)). Only the final normalization and
display use Decimal transcendental functions.
"""

from decimal import Decimal, localcontext

from critical_entropy import C, C_TICK, LAMBDA, TICK, rows
from driven_language_phase import BITS, ONE, row


def enclose_root(signs):
    """Find the unique root of the infinite series in [1/2, .51]."""
    assert signs[:8] == [-1] * 8
    assert len(signs) == 112

    def evaluate(z):
        low = high = 0
        for coeff in reversed(signs):
            low = coeff * ONE + ((low * z) >> BITS)
            high = coeff * ONE - ((-high * z) >> BITS)
        low, high = ONE + ((low * z) >> BITS), ONE - ((-high * z) >> BITS)
        # z <= .51. Bound the entire uncomputed tail, rounded up.
        err = -(-(51**113 * ONE) // (49 * 100**112))
        if low > err:
            return 1
        if high < -err:
            return -1
        raise ArithmeticError("Sign requires more terms.")

    left, right = ONE // 2, 51 * ONE // 100
    assert evaluate(left) == 1 and evaluate(right) == -1
    for _ in range(90):
        mid = (left + right) // 2
        if evaluate(mid) == 1:
            left = mid
        else:
            right = mid
    assert (right - left) * 10**29 < ONE
    return left, right


def main():
    with localcontext() as ctx:
        ctx.prec = 72
        b = C - 1
        coefficient = 1 + b*b / (1 + 2*C*b)
        gamma = Decimal(2).ln() / LAMBDA.ln()
        print("q   m   phase limit   first nonpositive   root midpoint   rescaled entropy deficit")
        for top, bot in ((13, 10), (5, 2)):
            q = Decimal(top) / bot
            phase = q.ln() / LAMBDA.ln()
            for data in rows():
                if data.m not in (8, 16, 24, 32, 40):
                    continue
                # Convex combination (1-1/q)c + v_m/q. Both brackets
                # have width 1/TICK. Convert outwards to binary intervals.
                v_tick = int(data.lo * TICK)
                value = C_TICK * (top - bot) + v_tick * bot
                denom = TICK * top
                param = value * ONE // denom, -(-(value + top) * ONE // denom)
                signs, first = row([param] * 225, 0, 112)
                assert first == data.m + 1
                left, right = enclose_root(signs)
                z = Decimal(left + right) / (2 * ONE)
                gap = data.delta / q
                value = 2 * (2*z).ln() / (coefficient * gap)**gamma
                print(f"{q} {data.m:2d} {phase:.9f} {first:2d} {z:.30f} {value:.10f}")


if __name__ == "__main__":
    main()
